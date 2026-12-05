---
name: itsm-test
description: "Gate an IT service desk build on Agentforce IT Service before anyone tests by hand — who can reach what as the employee and the desk agent, routing and defaults, statuses that close, form answers saved from a real portal submission, service targets, the signed behaviour contract and the persona tests — one gate that blocks on failure and names what it did not check. Use when the user says 'run the ITSM tests', 'test the IT desk', 'gate the desk', 'is the desk green', 'check the basics on the service desk', or after any change to a desk and before UAT."
playbook_version: "1.2.0"
playbook_digest: "da05c19363f7e934"
---
<!-- served-playbook -->
# itsm-test

This skill's procedure is **served, not shipped**. Call `sm_playbook` with
`{"plugin": "itsm-accelerator-factory", "skill": "itsm-test"}` and follow the playbook it returns
exactly — it carries the steps, the gates and this skill's reference documents,
at your key's tier. Re-fetch it at the start of each session; pass the `digest`
back as `known_digest` to be told when it changed.

No `sm_playbook` in your tool list means this plugin's `sm-agent-core` connector
is not yet authorized. Open Settings → Plugins, pick **Itsm accelerator factory**, open its
Connectors tab, connect `sm-agent-core` with your engagement key, and begin a new
session so the tool list refreshes. Never proceed from memory or from an older
copy of this skill.
