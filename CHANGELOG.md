<!--
 // Copyright Amazon.com, Inc. or its affiliates. All Rights Reserved.
 // SPDX-License-Identifier: MIT-0
 
 Copyright Amazon.com, Inc. or its affiliates. All Rights Reserved.
 SPDX-License-Identifier: MIT-0
-->

# Changelog

All notable changes to this project will be documented in this file.

## [Unreleased]

- N/A

## [1.5.0] - 2026-11-28

### Added
- Amazon ECS support: `AWS/ECS` CPU and memory utilization plus `ECS/ContainerInsights` task counts and ephemeral storage, keyed by `ClusterName` and `ServiceName`.
  - PR: https://github.com/aws-samples/aws-cloudwatch-dashboard-generator/pull/16 (@KazuhoShibutani)
- EC2 template: `StatusCheckFailed_AttachedEBS` widget; the status-check row is now three 6-column widgets.
  - PR: https://github.com/aws-samples/aws-cloudwatch-dashboard-generator/pull/12 (@KazuhoShibutani)
- S3 template: section header text widget, consistent with the other services.
  - PR: https://github.com/aws-samples/aws-cloudwatch-dashboard-generator/pull/15 (@KazuhoShibutani)
- `ROADMAP.md` describing the AI-agent-first direction for 2.0.

### Changed
- Replaced `pandas` and `numpy` with the standard library `csv` module. The CLI now depends only on `click` and `PyYAML`, and runs on Python 3.9 through 3.13 (the old `numpy` pin stopped at 3.11).
- CSV rows with an unknown region or without a first dimension are skipped with a warning instead of silently dropped or crashing; a UTF-8 BOM and surrounding whitespace in the header are tolerated.
- README and `--help` text describe the project as a general-purpose CloudWatch dashboard generator; the CLI is declared to be in maintenance mode.

### Fixed
- Blank or comma-only lines in the input CSV no longer raise `KeyError: nan`.
  - Issue: https://github.com/aws-samples/aws-cloudwatch-dashboard-generator/issues/7
- Removed a link to a non-public document from `resources.py`.

## [1.4.1] - 2024-08-20

### Changed
- Default Y axis for S3 widgets.

## [1.4.0] - 2024-08-16

### Added
- Support for Amazon S3, Amazon MQ (RabbitMQ) and Amazon MSK.

## [1.3.0] - 2023-10-06

### Changed
- corrected the service name in both source code and the doc to use ElastiCache consistently 
- modified README 

### Fixed
- Minor bug fixes
- PR: simplify project name to avoid confusion - https://github.com/aws-samples/aws-cloudwatch-dashboard-generator/pull/2
- PR: Update Regions list - https://github.com/aws-samples/aws-cloudwatch-dashboard-generator/pull/3
- Update supported Python version to 3.8 to 3.11. Re-generate requirements.txt.
  - PR: https://github.com/aws-samples/aws-cloudwatch-dashboard-generator/pull/4

## [1.2.0] - 2022-06-07

### Added
- Initial release.
