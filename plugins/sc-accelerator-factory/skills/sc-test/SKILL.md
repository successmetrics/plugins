---
name: sc-test
description: "Test-first quality gate for a Service Cloud engagement. Asserts the things a service build fails in ways a permit build does not — a closed-reading status that does not close, two owners of assignment, a Case queue with nobody in it, an entitlement process nobody is accountable for, a Help Center whose contact form bypasses assignment — plus the shared basics (list views, related lists, quick actions, persona access) via sm-gates. Use when the user says 'run the tests', 'gate the deploy', 'check the basics', 'is the build green', 'full test suite', 'before pushing', or before ANY deploy, push, PR or sc-add-delta, product or engagement. Also answers 'what tests does this engagement need' and 'test plan for this build' for a SALESFORCE build specifically — persona and channel contexts, flow branch and fault paths, refusal paths, money invariants, portal run-as. Testing strategy for a non-Salesforce build is not this skill."
playbook_version: "1.6.1"
playbook_digest: "d73df2e49aa9b60b"
---
<!-- served-playbook -->
# sc-test

This skill's procedure is **served, not shipped**. Call `sm_playbook` with
`{"plugin": "sc-accelerator-factory", "skill": "sc-test"}` and follow the playbook it returns
exactly — it carries the steps, the gates and this skill's reference documents,
at your key's tier. Re-fetch it at the start of each session; pass the `digest`
back as `known_digest` to be told when it changed.

No `sm_playbook` in your tool list means this plugin's `sm-agent-core` connector
is not yet authorized. Open Settings → Plugins, pick **Sc accelerator factory**, open its
Connectors tab, connect `sm-agent-core` with your engagement key, and begin a new
session so the tool list refreshes. Never proceed from memory or from an older
copy of this skill.
