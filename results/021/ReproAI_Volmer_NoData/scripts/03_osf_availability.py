"""Availability + preregistration snapshot (OSF API v2, public, unauthenticated). Re-run to reproduce.
Writes ../osf_snapshot/*.json. Run: python -I 03_osf_availability.py"""
import json, os, urllib.request, urllib.error
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "osf_snapshot"); os.makedirs(OUT, exist_ok=True)
def get(u):
    try:
        with urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "reproai"})) as r: return r.status, json.loads(r.read())
    except urllib.error.HTTPError as e: return e.code, None
for ep in ["registrations/ajrnm/", "registrations/ajrnm/files/osfstorage/", "registrations/ajrnm/wikis/", "registrations/ajrnm/linked_nodes/",
           "registrations/ajrnm/children/", "nodes/3xab8/", "nodes/3xab8/files/", "registrations/3xab8/", "registrations/zvktc/"]:
    st, d = get("https://api.osf.io/v2/" + ep)
    print(st, ep, (d or {}).get("links", {}).get("meta", "") if isinstance(d, dict) else "")
    if ep == "registrations/ajrnm/" and d:
        a = d["data"]["attributes"]
        print("  date_registered", a["date_registered"], "embargo_end", a["embargo_end_date"], "public", a["public"], "has_data", a["has_data"],
              "has_analytic_code", a["has_analytic_code"], "has_materials", a["has_materials"])
        print("  registered_from", d["data"]["relationships"]["registered_from"]["data"])
        json.dump(a["registered_meta"], open(os.path.join(OUT, "ajrnm_registered_meta.json"), "w", encoding="utf8"), ensure_ascii=False, indent=1)
