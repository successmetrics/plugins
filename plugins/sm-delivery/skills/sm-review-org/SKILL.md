---
name: sm-review-org
description: "INTERNAL. The analyst review of an existing Salesforce org, after sm-assess-org: an architect, a security reviewer and a business analyst look into the high and medium findings with read-only reads of the org; the engine judges them (verdicts, root causes, a roadmap by Well-Architected pillar) and a separate check keeps only what the evidence carries; Agentforce readiness only when asked. Use when the user says 'analyst review', 'review the org's findings', 'why are these findings happening', 'root causes of the assessment', 'design review of the existing org', or 'include Agentforce readiness in the review'."
playbook_version: "1.2.0"
playbook_digest: "65825d872572573f"
---
<!-- served-playbook -->
# sm-review-org

This skill's procedure is **served, not shipped**. Call `sm_playbook` with
`{"plugin": "sm-delivery", "skill": "sm-review-org"}` and follow the playbook it returns
exactly — it carries the steps, the gates and this skill's reference documents,
at your key's tier. Re-fetch it at the start of each session; pass the `digest`
back as `known_digest` to be told when it changed.

This file's frontmatter records the playbook version and digest it was
published against. To be served that exact version or refused, pass it as
`pin` — unlike `known_digest`, a mismatched `pin` refuses rather than warns.
Leave `pin` out to follow head.

No `sm_playbook` in your tool list means this plugin's `sm-agent-core` connector
is not yet authorized. Open Settings → Plugins, pick **Sm delivery**, open its
Connectors tab, connect `sm-agent-core` with your engagement key, and begin a new
session so the tool list refreshes. Never proceed from memory or from an older
copy of this skill.
