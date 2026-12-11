"""Auditor 2 (v10, revision 1): are the required fixes applied?  Old strings must be gone, new strings present once."""
import importlib.util
import sys

spec = importlib.util.spec_from_file_location("cf", sys.argv[2])
cf = importlib.util.module_from_spec(spec)
sys.argv_saved = list(sys.argv)
src = open(sys.argv[1], encoding="utf-8").read()

# load FIXES from check_fixes.py without executing its main part
code = open(sys.argv[2], encoding="utf-8").read().split("src = open(")[0]
ns = {}
exec(code, ns)
FIXES = ns["FIXES"]

REWORDED = {
    "R1e": r"and by dilation for every $P$; both checks of the twelfth pass confirmed these statements, the audit with the proof above and the blind reconstruction by convexity, as in the proof of Theorem~\ref{thm:discreteunique}.",
    "R1f": r"exist and are unique up to translation (Lemma~\ref{lem:equilibria} and Corollary~\ref{cor:uniqueness}). \onepass\ A comparison principle holds (Lemma~\ref{lem:comparison}).",
}
ok = True
for name, old, new in FIXES:
    target = REWORDED.get(name, new)
    n_old, n_new = src.count(old), src.count(target)
    tag = "reworded" if name in REWORDED else "verbatim"
    print(f"{name} ({tag}): old {n_old}, new {n_new}")
    old_only_inside_new = old in target and n_old == n_new
    ok &= (n_new == 1 and (n_old == 0 or old_only_inside_new))
EXTRA = [
    ("F7 abstract", r"each gap, divided by the period, is at least $(1-\beta)^{2/\beta}$ times the sum of the weights of its two hyperplanes divided by the total weight per period."),
]
for name, s in EXTRA:
    print(f"{name}: {src.count(s)}")
    ok &= (src.count(s) == 1)
print("ALL REQUIRED FIXES PRESENT" if ok else "PROBLEM")
