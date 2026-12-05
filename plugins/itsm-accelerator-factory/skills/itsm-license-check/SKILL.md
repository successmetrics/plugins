---
name: itsm-license-check
description: "Detect the licences an IT service desk scope triggers on Salesforce — the desk agent seat and the employee requester seat, the employee agent, knowledge authors, Slack or Microsoft Teams, an identity-system integration (effort, not a licence) — and what the scope does not need. Use when the user says 'what licences does the IT desk need', 'ITSM licensing', 'how many employee seats', 'is password reset a licence', 'IT Service pricing', or before pricing an IT service desk."
playbook_version: "1.1.0"
playbook_digest: "05be7148c32b59a0"
---
<!-- served-playbook -->
# itsm-license-check

This skill's procedure is **served, not shipped**. Call `sm_playbook` with
`{"plugin": "itsm-accelerator-factory", "skill": "itsm-license-check"}` and follow the playbook it returns
exactly — it carries the steps, the gates and this skill's reference documents,
at your key's tier. Re-fetch it at the start of each session; pass the `digest`
back as `known_digest` to be told when it changed.

No `sm_playbook` in your tool list means this plugin's `sm-agent-core` connector
is not yet authorized. Open Settings → Plugins, pick **Itsm accelerator factory**, open its
Connectors tab, connect `sm-agent-core` with your engagement key, and begin a new
session so the tool list refreshes. Never proceed from memory or from an older
copy of this skill.
