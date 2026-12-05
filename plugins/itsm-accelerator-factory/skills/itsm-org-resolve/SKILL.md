---
name: itsm-org-resolve
description: "Check whether a Salesforce org is ready for an IT service desk on Agentforce IT Service, and list what is missing — features switched on, status codes linked so Closed closes, sharing so employees can read the catalog and their form answers are saved, employee and desk agent permission sets, portal login, queue members, service targets — and whether an org that already runs something needs the existing-org assessment first. Use when the user says 'check the org for ITSM', 'is this org ready for an IT service desk', 'IT desk readiness', 'why can't the employee see the catalog', 'why are form answers not saved', or before the first desk build in an org."
playbook_version: "1.1.0"
playbook_digest: "74f65ace65fe1f1e"
---
<!-- served-playbook -->
# itsm-org-resolve

This skill's procedure is **served, not shipped**. Call `sm_playbook` with
`{"plugin": "itsm-accelerator-factory", "skill": "itsm-org-resolve"}` and follow the playbook it returns
exactly — it carries the steps, the gates and this skill's reference documents,
at your key's tier. Re-fetch it at the start of each session; pass the `digest`
back as `known_digest` to be told when it changed.

No `sm_playbook` in your tool list means this plugin's `sm-agent-core` connector
is not yet authorized. Open Settings → Plugins, pick **Itsm accelerator factory**, open its
Connectors tab, connect `sm-agent-core` with your engagement key, and begin a new
session so the tool list refreshes. Never proceed from memory or from an older
copy of this skill.
