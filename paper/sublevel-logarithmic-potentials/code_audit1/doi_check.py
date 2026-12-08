import json, urllib.request, time
dois = {
 "An1": "10.1080/17476930108815367",
 "BNS": "10.7146/math.scand.a-14448",
 "Br": "10.2307/120973",
 "ELS": "10.1137/S0036141092234888",
 "KL": "10.1016/S1385-7258(79)80004-9",
 "Lo": "10.1016/B978-0-12-614150-4.50031-9",
 "MS": "10.1007/BF01890023",
 "Ra": "10.1017/CBO9780511623776",
 "ST": "10.1007/978-3-662-03329-6",
 "SV": "10.1090/S0002-9947-1979-0526316-X",
}
for key, doi in dois.items():
    req = urllib.request.Request("https://doi.org/" + doi,
                                 headers={"Accept": "application/vnd.citationstyles.csl+json", "User-Agent": "paper-audit-check"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            m = json.load(r)
        auth = "; ".join((a.get("given", "") + " " + a.get("family", "")).strip() for a in m.get("author", []) + m.get("editor", []))
        year = (m.get("issued", {}).get("date-parts") or [[None]])[0][0]
        print(f"[{key}] {doi}\n  title: {m.get('title')}\n  authors/editors: {auth}\n  container: {m.get('container-title')}\n"
              f"  volume: {m.get('volume')}  issue: {m.get('issue')}  page: {m.get('page')}  year: {year}  type: {m.get('type')}")
    except Exception as e:
        print(f"[{key}] {doi}  ERROR {e}")
    time.sleep(0.5)
