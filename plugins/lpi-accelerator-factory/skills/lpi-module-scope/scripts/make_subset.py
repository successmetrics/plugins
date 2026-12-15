#!/usr/bin/env python3
"""
Emit a tailored package.xml (and a deploy plan) containing ONLY the modules a
client enabled in modules.yaml. Resolves module dependencies automatically.

Usage:
  python3 make_subset.py [--modules modules.yaml] [--out subset-package.xml]
  python3 make_subset.py --enable core,permitting,inspections,portal
"""
import argparse, os, sys
try:
    import yaml
except ImportError:
    sys.exit("pip install pyyaml")

API="62.0"

# yaml key on a module  ->  metadata type in package.xml. Kept in step with sm-agent-core's
# MEMBER_TYPES (tools/module_scope.py): a key missing here silently drops that metadata from the
# subset (2026-12-14: standard_objects, app_pages_tabs and form_definitions were dropped).
KEYS=[
    ("objects","CustomObject"), ("standard_objects","CustomObject"), ("custom_objects","CustomObject"),
    ("custom_settings","CustomObject"), ("cmdt","CustomObject"), ("custom_metadata","CustomObject"),
    ("fields","CustomField"),      # a list of Object.Field, or a dict {Object: [Field, ...]}
    ("record_types","RecordType"),
    ("tabs","CustomTab"), ("app_pages_tabs","CustomTab"),
    ("permission_sets","PermissionSet"),
    ("apps","CustomApplication"), ("applications","CustomApplication"),
    ("custom_permissions","CustomPermission"),
    ("quick_actions","QuickAction"),
    ("list_views","ListView"),
    ("flexipages","FlexiPage"),
    ("components","LightningComponentBundle"), ("lwc","LightningComponentBundle"),
    ("apex","ApexClass"), ("triggers","ApexTrigger"), ("pages","ApexPage"),
    ("message_channels","LightningMessageChannel"),
    ("named_credentials","NamedCredential"),
    ("custom_metadata_records","CustomMetadata"),
    ("form_definitions","CustomMetadata"),   # written Type.Record, e.g. LPI_Form_Definition.BuildingPermit
    ("flows","Flow"), ("flows_pack","Flow"),
    ("validation_rules","ValidationRule"),
    ("notification_types","CustomNotificationType"),
    ("labels","CustomLabel"), ("layouts","Layout"),
    ("queues","Queue"), ("sharing_sets","SharingSet"), ("participant_roles","ParticipantRole"),
    ("briefcases","BriefcaseDefinition"),
    ("report_types","ReportType"),
    ("reports","Report"),          # include the folder itself as a member (e.g. LPI_Reports)
    ("dashboards","Dashboard"),    # include the folder itself as a member (e.g. LPI_Dashboards)
]
# order types are written to package.xml
ORDER=sorted({t for _,t in KEYS})

def resolve(enabled, mods):
    seen=set()
    def add(m):
        if m in seen: return
        seen.add(m)
        for dep in mods[m].get("depends_on",[]) or []:
            add(dep)
    for m in enabled: add(m)
    for m,v in mods.items():
        if v.get("always"): add(m)
    return seen

# Keys whose members exist only if THIS project holds their source. LPI lists the standard objects a
# module USES (most have no source here) and custom metadata records that ship from pss-platform;
# naming those in package.xml fails the deploy ("named in package.xml, but was not found"). They are
# reported as "not in this project", never silently dropped.
SOURCE_CHECKED={
    "standard_objects": lambda root,m: os.path.isdir(os.path.join(root,"objects",m)),
    "custom_metadata_records": lambda root,m: os.path.isfile(os.path.join(root,"customMetadata",m+".md-meta.xml")),
    "form_definitions": lambda root,m: os.path.isfile(os.path.join(root,"customMetadata",m+".md-meta.xml")),
}

def collect(enabled, mods, source=None):
    buckets={t:set() for _,t in KEYS}
    manual=[]
    skipped=[]
    for m in sorted(enabled):
        d=mods[m] or {}
        for key,typ in KEYS:
            value=d.get(key)
            if not value: continue
            items=([f"{o}.{f}" for o,fs in value.items() for f in (fs or [])]
                   if isinstance(value,dict) else [str(v) for v in value])
            if source and key in SOURCE_CHECKED:
                here=[i for i in items if SOURCE_CHECKED[key](source,i)]
                skipped.extend((m,typ,i) for i in items if i not in here)
                items=here
            buckets[typ].update(items)
        steps=d.get("manual_steps")
        if steps is True:   # flag form: the step is the Experience site
            site=d.get("experience_site")
            manual.append((m, f"Experience site '{site}' is not a clean CLI deploy — see 04_Experience_Cloud_and_Deployment_Runbook.md"
                           if site else "has Setup steps — see 04_Experience_Cloud_and_Deployment_Runbook.md"))
        elif steps:
            for step in (steps if isinstance(steps,list) else [steps]):
                manual.append((m, " ".join(str(step).split())))
    return buckets, manual, skipped

def package_xml(buckets):
    out=['<?xml version="1.0" encoding="UTF-8"?>',
         '<Package xmlns="http://soap.sforce.com/2006/04/metadata">']
    for name in ORDER:
        members=sorted(buckets.get(name,set()))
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
    ap.add_argument("--source",default=None,help="package source root (default: ../sfdx/force-app/main/default next to modules.yaml)")
    a=ap.parse_args()
    doc=yaml.safe_load(open(a.modules))
    mods=doc["modules"]
    enabled=a.enable.split(",") if a.enable else doc.get("enabled",[])
    enabled=[e.strip() for e in enabled]
    for m in enabled:
        if m not in mods: sys.exit(f"unknown module '{m}'")
    full=resolve(enabled, mods)
    source=a.source or os.path.join(os.path.dirname(os.path.abspath(a.modules)),"..","sfdx","force-app","main","default")
    if not os.path.isdir(source):
        print(f"note: no source at {source} — standard objects and metadata records are rendered unchecked")
        source=None
    buckets, manual, skipped=collect(full, mods, source)
    open(a.out,"w").write(package_xml(buckets))
    print("enabled (with deps):", ", ".join(sorted(full)))
    print("package types:")
    for k in ORDER:
        v=buckets.get(k,set())
        if v: print(f"  {k}: {len(v)} -> {', '.join(sorted(v))}")
    if manual:
        print("\nMANUAL STEPS (no manifest can do these):")
        for m,step in manual: print(f"  - {m}: {step}")
    if skipped:
        print("\nNOT IN THIS PROJECT (left out of package.xml; deploy them from where they live, e.g. pss-platform,")
        print("or they are standard objects this module uses without adding fields):")
        for m,typ,i in skipped: print(f"  - {m}: {typ} {i}")
    print("\nwrote",a.out)

if __name__=="__main__":
    main()
