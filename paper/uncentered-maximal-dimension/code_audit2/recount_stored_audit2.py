"""Audit 2: recount the stored LP/MILP outputs in ../code (read only) against Table 1 of main.tex.
Output: recount_stored_audit2.txt."""
import ast, json, re, os
C = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "code")
out = []
n = milp = part = 0; mx = 0.0; groups = {}
for line in open(os.path.join(C, "fpl_lp_nd_stdout.txt")):
    m = re.match(r"(\S+)\s+(\{.*\})\s*$", line.strip())
    if not m:
        continue
    d = ast.literal_eval(m.group(2)); n += 1
    g = m.group(1).split(":")[0]; groups[g] = groups.get(g, 0) + 1
    mx = max(mx, abs(d.get("excess", 0)))
    if "partition" in d:
        milp += 1; part += d["partition"] is True
for line in open(os.path.join(C, "fpl_lp_2d_stdout.txt")):
    d = json.loads(line); n += 1; groups["2d24"] = groups.get("2d24", 0) + 1
    mx = max(mx, abs(d["excess"])); milp += 1; part += d["exact_partition_found"] is True
out.append(f"original: sets={n} groups={groups} MILP runs={milp} partitions={part} max|tau-1|={mx:.2e}")


def jl(fn):
    return [json.loads(l) for l in open(os.path.join(C, fn)) if l.strip().startswith("{")]


tot = 0; tot_part = 0
for fn in ["fpl_adversarial.txt", "fpl_deep.txt", "trotter_test.txt"]:
    rs = [r for r in jl(fn) if "vol" in r]  # skip the STOPPED placeholder of sq64_two_holes_gap32
    p = sum(r.get("partition") is True for r in rs)
    none = [r["name"] for r in rs if r.get("partition") is None]
    mxe = max(abs(r.get("excess") or 0) for r in rs)
    out.append(f"hostile {fn}: records={len(rs)} partitions={p} no-partition={none} max|tau-1|={mxe:.2e}")
    tot += len(rs); tot_part += p
out.append(f"hostile total (finished runs): {tot} sets, {tot_part} integer partitions")
v = jl("verify_partitions.txt")
out.append("verify_partitions (stored): " + ", ".join(f"{r['name']}:{r['verified_exact']}" for r in v))
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "recount_stored_audit2.txt"), "w").write("\n".join(out) + "\n")
print("\n".join(out))
