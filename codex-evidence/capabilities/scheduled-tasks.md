# Scheduled maintenance capability

The current Codex desktop environment exposes an automation tool for local schedules. Discovery verified the tool interface only. Account entitlements and any usage or cost impact were not verified. No recurring task was created, enabled or executed.

The [operations runbook](../../docs/operations-runbook.md) proposes weekly dependency, repository, regression, documentation and evidence checks with monthly manual hosting quota verification. If local scheduling cannot meet the zero-cost requirement, use an owner-approved weekly GitHub Actions schedule on the public repository's standard runner, with no cloud secrets, deploy hooks or keep-alive traffic. No scheduled workflow is included or enabled.

Before enabling any recurrence obtain approval for cadence, scope and execution mechanism. Record its actual configuration and run history only after observing them.
