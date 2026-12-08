"""Re-review of revision 1 (evidence only): rebuild the revised main.tex from the audited one (commit fd9acd3) by applying
exactly the replacement texts of AUDIT_paper_1.md (fixes A-E, read from the report) and the line-90 text quoted in
REVISIONS.md, and compare with the revised main.tex character by character."""
import re
import subprocess
import sys

ROOT = "/workspace/paper/flotation-homothety"
old = subprocess.run(["git", "-C", ROOT, "show", "fd9acd3:paper/flotation-homothety/main.tex"],
                     capture_output=True, text=True, check=True).stdout
new = open(f"{ROOT}/main.tex", encoding="utf-8").read()

report = open(f"{ROOT}/AUDIT_paper_1.md", encoding="utf-8").read()
sec = report.split("## Required fixes (exact text)")[1].split("## Optional fixes")[0]
quoted = [s for s in re.findall(r"`([^`]+)`", sec) if len(s) > 30]
names = ["A_old", "A_new", "B_old", "B_new", "C_old", "C_new", "D_old", "D_new", "E_anchor", "E_insert"]
assert len(quoted) == len(names), (len(quoted), quoted)
q = dict(zip(names, quoted))

rebuilt = old


def rep(text, a, b):
    n = text.count(a)
    assert n == 1, (n, a[:80])
    return text.replace(a, b)


rebuilt = rep(rebuilt, q["A_old"], q["A_new"])
rebuilt = rep(rebuilt, q["B_old"], q["B_new"])
rebuilt = rep(rebuilt, q["C_old"], q["C_new"])
rebuilt = rep(rebuilt, q["D_old"], q["D_new"])
rebuilt = rep(rebuilt, q["E_anchor"], q["E_anchor"] + " " + q["E_insert"])
# line 90, as quoted in REVISIONS.md (change 1)
rebuilt = rep(rebuilt,
              r"does not exclude this, because its neighbourhood of the disc is not uniform as $D\to\frac12$",
              r"does not exclude this: it concerns densities in a fixed compact subinterval of $(0,\frac12)$, and its "
              r"proof does not give a neighbourhood of the disc that is uniform as $D\to\frac12$")

print("audited lines:", old.count("\n"), " revised lines:", new.count("\n"))
print("revised main.tex == audited main.tex + (fixes A-E of AUDIT_paper_1.md) + (REVISIONS change 1):", rebuilt == new)
if rebuilt != new:
    for i, (a, b) in enumerate(zip(rebuilt.split("\n"), new.split("\n")), 1):
        if a != b:
            j = next(k for k in range(min(len(a), len(b))) if a[k] != b[k]) if a[:len(b)] != b[:len(a)] else min(len(a), len(b))
            print(f"line {i} differs at column {j}:\n  expected ...{a[max(0, j - 60):j + 60]}\n  found    ...{b[max(0, j - 60):j + 60]}")
    sys.exit(1)
