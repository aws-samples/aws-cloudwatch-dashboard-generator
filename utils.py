# Copyright Amazon.com, Inc. or its affiliates. All Rights Reserved.
# SPDX-License-Identifier: MIT-0

import csv
from io import TextIOWrapper
from json import dump as json_dump
from json import load as json_load

from click import Abort, secho
from yaml import safe_load as yaml_safe_load

import get_filepath

SERVICE = "service"
REGION = "region_code"
FIRST_DIM_NAME = "dim1_name"
FIRST_DIM_VALUE = "dim1_value"
SECOND_DIM_NAME = "dim2_name"
SECOND_DIM_VALUE = "dim2_value"
REQUIRED_COLUMNS = (
    SERVICE,
    REGION,
    FIRST_DIM_NAME,
    FIRST_DIM_VALUE,
    SECOND_DIM_NAME,
    SECOND_DIM_VALUE,
)


def yaml_to_dict(input_file: TextIOWrapper) -> dict:
    input_file = yaml_safe_load(input_file)
    return input_file


def json_to_dict(input_file_path: str) -> dict:
    with open(input_file_path, "r") as stream:
        input_file = json_load(stream)
    return input_file


def read_csv(input_file: TextIOWrapper) -> dict:
    """
    Reads the resource CSV file and converts it to the same dictionary
    structure that the YAML input produces:

        {service: {"Resources": {region: [{dim1_name: dim1_value, ...}, ...]}}}

    Rows are grouped by service and region in order of first appearance.
    Blank rows and rows without a service are skipped (GitHub issue #7).
    Rows whose region is not in definitions/Regions.json are skipped with a
    warning, as the previous implementation silently did.
    """
    rows = _read_csv_rows(input_file)
    return _csv_resources_to_dict(rows)


def write_json_file(output_file: TextIOWrapper, payload: dict):
    json_dump(payload, output_file)


def has_key(target: dict, key: str) -> bool:
    if key in target.keys():
        return True
    return False


def _read_csv_rows(input_file: TextIOWrapper) -> list:
    """
    Parses the CSV with the standard library and returns a list of dicts with
    stripped keys and values. Validates that the required columns exist.
    """
    reader = csv.DictReader(input_file, skipinitialspace=True)
    if reader.fieldnames is None:
        secho("[Input file format error] The CSV file is empty", fg="red", err=True, bold=True)
        raise Abort

    # Normalise header names: strip whitespace and a UTF-8 BOM left by spreadsheet exports.
    reader.fieldnames = [name.strip().lstrip("\ufeff") for name in reader.fieldnames]
    missing = [column for column in REQUIRED_COLUMNS if column not in reader.fieldnames]
    if missing:
        error_msg = "[Input file format error] Missing CSV column(s): {}. Expected columns: {}"
        secho(error_msg.format(", ".join(missing), ", ".join(REQUIRED_COLUMNS)), fg="red", err=True, bold=True)
        raise Abort

    rows = []
    for row in reader:
        cleaned = {
            key: (value or "").strip()
            for key, value in row.items()
            if key is not None  # extra unnamed trailing columns are ignored
        }
        rows.append(cleaned)
    return rows


def _csv_resources_to_dict(rows: list) -> dict:
    """
    Converts parsed CSV rows to the resource dictionary.
    args:
        rows: list of dicts, one per CSV row, as returned by _read_csv_rows.
    """
    region_list = json_to_dict(get_filepath.ROOT_DIR + "/definitions/Regions.json")

    input_file = {}
    for line_number, row in enumerate(rows, start=2):  # line 1 is the header
        service = row[SERVICE]
        if not service:
            if any(row.values()):
                secho(
                    "[Input warning] Line {}: no service given, row skipped".format(line_number),
                    fg="yellow",
                    err=True,
                )
            continue  # blank row (e.g. a trailing empty line), see issue #7

        region = row[REGION]
        if region not in region_list:
            secho(
                '[Input warning] Line {}: unknown region "{}", row skipped'.format(line_number, region),
                fg="yellow",
                err=True,
            )
            continue

        if not row[FIRST_DIM_NAME] or not row[FIRST_DIM_VALUE]:
            secho(
                "[Input warning] Line {}: dim1_name/dim1_value missing, row skipped".format(line_number),
                fg="yellow",
                err=True,
            )
            continue

        res_dict = {row[FIRST_DIM_NAME]: row[FIRST_DIM_VALUE]}
        if row[SECOND_DIM_NAME]:
            # The second dimension is stored as a list; some templates render one
            # widget line per value (e.g. target groups behind a load balancer).
            res_dict.setdefault(row[SECOND_DIM_NAME], []).append(row[SECOND_DIM_VALUE])

        resources = input_file.setdefault(service, {"Resources": {}})["Resources"]
        resources.setdefault(region, []).append(res_dict)

    return input_file
