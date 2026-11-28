# Roadmap

Last updated: November 2026. Discussion happens in [GitHub issues](https://github.com/aws-samples/aws-cloudwatch-dashboard-generator/issues).

## Why this project still matters

AI assistants and the CloudWatch console can draw a dashboard on request today. What they do not have is the opinion: which metrics a support engineer actually watches for a given service, with which statistic and period (1-minute `Sum` on load balancer 5xx, `Maximum` CPU, `Minimum` `CPUCreditBalance`, headroom signals that trend toward a hard limit such as `ErrorPortAllocation`, `SurgeQueueLength` or `FreeStorageSpace`). That opinion lives in this repository's `templates/`, as data. The second thing they do not have is exactness: a dashboard for dozens of resources across regions and accounts is hundreds of metric lines, and a language model writing them one token at a time is slow and occasionally wrong about dimensions, regions and account IDs. A renderer is not.

So the direction is: **the agent is the user interface, the templates are the knowledge, the renderer makes the result exact.**

## 1.5.0 (this release)

- Merged community contributions: S3 section header (#15), EC2 `StatusCheckFailed_AttachedEBS` widget (#12), Amazon ECS support (#16). Thank you, @KazuhoShibutani.
- Blank or malformed CSV rows no longer crash the tool (#7); they are skipped with a warning.
- Dropped the `pandas` and `numpy` dependencies. The CLI now needs only `click` and `PyYAML`, and runs on Python 3.9 through 3.13.
- Documentation refreshed; the project is described as a general-purpose dashboard generator.

## 2.0 (next)

AI-agent-first, same repository, no new names.

- **Agent skill** (`skills/aws-cloudwatch-dashboard-generator/SKILL.md`) for coding agents such as Kiro, Claude Code, Cursor and Codex. It tells the agent to list the resources with the AWS tooling it already has (AWS CLI or the AWS MCP Server, your credentials), confirm the list with you, generate the dashboard, and deploy it only after you approve.
- **MCP server** exposing a deterministic renderer: `list_services`, `get_template(service)` (with a one-line reason and a documentation link per metric, so the agent can explain the dashboard), `generate_dashboard(input)` and `validate_dashboard(json)`. The server holds no AWS credentials and makes no network calls; discovery and `put-dashboard` stay with the agent's own AWS tools. Planned invocation: `uvx --from git+https://github.com/aws-samples/aws-cloudwatch-dashboard-generator aws-cloudwatch-dashboard-generator mcp`.
- **Template-driven renderer.** Each template declares its own dimension rules in a small header, and one generic algorithm renders every service. Adding a service becomes one JSON file plus one golden test, with no Python changes (#5).
- **Packaging**: `pyproject.toml`, a console script named after the repository, tests on Python 3.9 through 3.13 in CI.
- The CLI (`iemcwd.py`) remains as a fallback for people who prefer not to use an AI agent. It is in maintenance mode: bug fixes, no new features.

## Later

- A `why` and documentation link for every metric in every template.
- More templates, by demand: API Gateway (#17), Lambda, DynamoDB, EKS, SQS/SNS, OpenSearch, WAF, Global Accelerator, Direct Connect and VPN.
- Cross-account input (`account_id` per resource, rendered as `accountId` per metric) (#6).
- Optional CloudFormation output (`AWS::CloudWatch::Dashboard`) for teams that deploy through reviewed pipelines.

## What this project will not do

- Resource discovery with its own credentials. Your agent, the AWS CLI, the AWS MCP Server and CloudWatch's tag-based explorer widgets already do this well.
- Incident investigation, root-cause analysis or chat. Use the tools built for that.
- Alarm threshold recommendations. The CloudWatch MCP server from AWS Labs already derives them from your data.

## Contributing

The most valuable contribution is a template: the metrics you would put in front of an on-call engineer for a service we do not cover yet, with the statistic and period you would choose and a sentence on why. See [CONTRIBUTING.md](CONTRIBUTING.md).
