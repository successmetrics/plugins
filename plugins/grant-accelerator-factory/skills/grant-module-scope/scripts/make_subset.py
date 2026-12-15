#!/usr/bin/env python3
"""
Emit a tailored package.xml (and a deploy plan) containing ONLY the modules a
client enabled in modules.yaml. Resolves module dependencies automatically.

Usage:
  python3 make_subset.py [--modules modules.yaml] [--out subset-package.xml]
  python3 make_subset.py --enable core,permitting,inspections,portal
"""
import argparse, sys
try:
    import yaml
except ImportError:
    sys.exit("pip install pyyaml")

API="62.0"

def resolve(enabled, mods):
    seen=set()
    def add(m):
        if m in seen: return
        seen.add(m)
        for dep in mods[m].get("depends_on",[]) or []:
            add(dep)
    for m in enabled: add(m)
    # always-on modules
    for m,v in mods.items():
        if v.get("always"): add(m)
    return seen

# Manifest key -> package.xml type. Kept in step with sm-agent-core's MEMBER_TYPES (tools/module_scope.py):
# a key missing here silently drops that metadata from the subset (it once dropped fields, LWCs, flows,
# flexipages; 2026-12-14 also triggers, pages and metadata types). `optional_layer` is never rendered —
# it deploys only where the org has the feature (deploy.sh decides).
TYPES = {
    "objects": "CustomObject", "standard_objects": "CustomObject", "custom_objects": "CustomObject",
    "custom_settings": "CustomObject", "cmdt": "CustomObject", "custom_metadata": "CustomObject",
    "fields": "CustomField", "record_types": "RecordType", "tabs": "CustomTab", "app_pages_tabs": "CustomTab",
    "apps": "CustomApplication", "applications": "CustomApplication", "quick_actions": "QuickAction",
    "list_views": "ListView", "flexipages": "FlexiPage", "custom_permissions": "CustomPermission",
    "permission_sets": "PermissionSet", "components": "LightningComponentBundle", "lwc": "LightningComponentBundle",
    "apex": "ApexClass", "triggers": "ApexTrigger", "pages": "ApexPage",
    "message_channels": "LightningMessageChannel", "named_credentials": "NamedCredential",
    "custom_metadata_records": "CustomMetadata", "form_definitions": "CustomMetadata",
    "flows": "Flow", "flows_pack": "Flow", "validation_rules": "ValidationRule",
    "notification_types": "CustomNotificationType", "labels": "CustomLabel", "layouts": "Layout",
    "report_types": "ReportType", "reports": "Report", "queues": "Queue", "sharing_sets": "SharingSet",
    "participant_roles": "ParticipantRole", "briefcases": "BriefcaseDefinition",
}

def collect(enabled, mods):
    buckets = {}
    manual = []
    for m in sorted(enabled):
        d = mods[m] or {}
        for key, mtype in TYPES.items():
            value = d.get(key)
            if not value:
                continue
            items = ([f"{o}.{f}" for o, fs in value.items() for f in (fs or [])]
                     if isinstance(value, dict) else [str(v) for v in value])
            buckets.setdefault(mtype, set()).update(items)
        steps = d.get("manual_steps")
        if steps:
            for step in (steps if isinstance(steps, list) else [steps]):
                manual.append((m, " ".join(str(step).split())))
        if isinstance(d.get("optional_layer"), dict):
            layer = d["optional_layer"]
            manual.append((m, f"optional layer {layer.get('path', '')}: " + " ".join(str(layer.get("condition", "")).split())))
    return buckets, manual

def package_xml(buckets):
    out=['<?xml version="1.0" encoding="UTF-8"?>',
         '<Package xmlns="http://soap.sforce.com/2006/04/metadata">']
    for name in sorted(buckets):
        members=sorted(buckets[name])
        if not members: continue
        out.append("    <types>")
        for mem in members: out.append(f"        <members>{mem}</members>")
        out.append(f"        <name>{name}</name>")
        out.append("    </types>")
    out.append(f"    <version>{API}</version>")
    out.append("</Package>")
    return "\n".join(out)+"\n"

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--modules",default="modules.yaml")
    ap.add_argument("--enable",default=None,help="comma list to override modules.yaml 'enabled'")
    ap.add_argument("--out",default="subset-package.xml")
    a=ap.parse_args()
    doc=yaml.safe_load(open(a.modules))
    mods=doc["modules"]
    enabled=a.enable.split(",") if a.enable else doc.get("enabled",[])
    enabled=[e.strip() for e in enabled]
    for m in enabled:
        if m not in mods: sys.exit(f"unknown module '{m}'")
    full=resolve(enabled, mods)
    buckets, manual=collect(full, mods)
    open(a.out,"w").write(package_xml(buckets))
    print("enabled (with deps):", ", ".join(sorted(full)))
    print("package types:")
    for k,v in buckets.items():
        if v: print(f"  {k}: {len(v)} -> {', '.join(sorted(v))}")
    if manual:
        print("\nMANUAL STEPS (no manifest can do these):")
        for m, step in manual:
            print(f"  - {m}: {step}")
    print("\nwrote",a.out)

if __name__=="__main__":
    main()
