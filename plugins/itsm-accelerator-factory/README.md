# sm-itsm

SuccessMetrics IT service line (`it_service`, engine decision 46): an IT service desk on Salesforce's
Agentforce IT Service. This repo holds configuration as source, so a desk can be rebuilt in a clean org.
It ships no package.

- First build: AE Starter Pack 14, "Demo City IT Help".
- Demo org: https://smcemo2-dev-ed.develop.my.salesforce.com (CLI alias `smcemo2`).
- Scope and design: `/Users/guru2/Downloads/SMC Marketing/AE-Starter-Packs/Design-Packs/Pack-14_IT-Service-Desk-Quick-Start/`
- Line record and findings: https://github.com/successmetrics/sm-agent-core/blob/main/docs/it-service-line.md (after PR 289 merges)

## Plugin
This repo is the source of the `itsm-accelerator-factory` plugin: `.claude-plugin/plugin.json` and six skill stubs under `.claude/skills/`. Each stub fetches its procedure from the engine with `sm_playbook`; the procedures are edited in the engine, not here.

## Layout
- `force-app/main/default/` — metadata deployed to the org
- `tests/` — checks run against a live org; they must be seen red before a build and green after

## Setup steps that are not source
- Service Request Picklist Values Mapping (Setup screen): see `docs/desk-setup-learnings.md`, item 1.
- Service targets data (one account and one entitlement): `sf apex run -o <alias> -f scripts/apex/create_service_targets.apex`, after the deploy.

## Learnings
- `docs/desk-setup-learnings.md` (requests, status, form answers)
- `docs/portal-setup-learnings.md` (portal, sign-in, catalog access)

## Deploy and check
    sf project deploy start -d force-app -o <alias>
    python3 tests/check_request_routing.py --org <alias>
