---
name: itsm-add-delta
description: "Add one change to a live IT service desk on Agentforce IT Service without rebuilding it — a catalog item or a question on its form, a status, a target, routing, a permission, who is in the queue — with its check written first and the behaviour contract signed again when agreed behaviour changes. Use when the user says 'add a catalog item to the desk', 'change the SLA target', 'add a question to the laptop form', 'new status on service requests', 'add an agent to the desk', or 'incremental change to the IT desk'."
playbook_version: "1.0.0"
playbook_digest: "d6b2cb2d04738342"
---
<!-- served-playbook -->
# itsm-add-delta

This skill's procedure is **served, not shipped**. Call `sm_playbook` with
`{"plugin": "itsm-accelerator-factory", "skill": "itsm-add-delta"}` and follow the playbook it returns
exactly — it carries the steps, the gates and this skill's reference documents,
at your key's tier. Re-fetch it at the start of each session; pass the `digest`
back as `known_digest` to be told when it changed.

No `sm_playbook` in your tool list means this plugin's `sm-agent-core` connector
is not yet authorized. Open Settings → Plugins, pick **Itsm accelerator factory**, open its
Connectors tab, connect `sm-agent-core` with your engagement key, and begin a new
session so the tool list refreshes. Never proceed from memory or from an older
copy of this skill.
