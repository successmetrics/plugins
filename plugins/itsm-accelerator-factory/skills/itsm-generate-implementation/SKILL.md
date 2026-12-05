---
name: itsm-generate-implementation
description: "Stand up an IT service desk on Salesforce's Agentforce IT Service for one customer — desk foundation (queue, routing, statuses that close, sharing so employee answers are saved), incidents and service requests, a service catalog on an employee portal, service targets — proven as the employee and the desk agent. Use when the user shares an IT department's requirements (RFP, account-executive notes, discovery notes, a list of what employees ask IT for, an existing org) and says 'build an IT service desk', 'stand up ITSM', 'new IT help desk', 'ITSM starter pack for a customer', 'replace ServiceNow with Salesforce', or 'onboard a client' for an IT desk. Orchestrates the org check, module scope, licences, the foundation, the contract, catalog items, the portal and the gate."
playbook_version: "1.2.0"
playbook_digest: "aa5963866d065e49"
---
<!-- served-playbook -->
# itsm-generate-implementation

This skill's procedure is **served, not shipped**. Call `sm_playbook` with
`{"plugin": "itsm-accelerator-factory", "skill": "itsm-generate-implementation"}` and follow the playbook it returns
exactly — it carries the steps, the gates and this skill's reference documents,
at your key's tier. Re-fetch it at the start of each session; pass the `digest`
back as `known_digest` to be told when it changed.

No `sm_playbook` in your tool list means this plugin's `sm-agent-core` connector
is not yet authorized. Open Settings → Plugins, pick **Itsm accelerator factory**, open its
Connectors tab, connect `sm-agent-core` with your engagement key, and begin a new
session so the tool list refreshes. Never proceed from memory or from an older
copy of this skill.
