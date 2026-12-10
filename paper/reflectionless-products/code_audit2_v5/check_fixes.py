"""Paper audit 2, version 5: check that every required Old string occurs exactly once in
main.tex, apply all fixes to a copy in a fresh temporary directory, build it with four
pdflatex passes and report errors, warnings, undefined references, '??' and bad boxes.

Usage: python3 check_fixes.py [path/to/main.tex]
"""
import os
import re
import shutil
import subprocess
import sys
import tempfile

FIXES = [
    # F1: Corollary T' was checked by the audit only (AUDIT.md, fifth pass, lists it in neither group).
    (r"Corollaries~\ref{cor:Wp} and~\ref{cor:Mp}, Theorems~\ref{thm:Vp} and~\ref{thm:Xp}, and Corollary~\ref{cor:Tp}; in particular",
     r"Corollaries~\ref{cor:Wp} and~\ref{cor:Mp}, and Theorems~\ref{thm:Vp} and~\ref{thm:Xp}; in particular"),
    (r"Proposition~\ref{prop:TH}, Corollary~\ref{cor:AC1}, Proposition~\ref{prop:FAT}, the uniqueness",
     r"Proposition~\ref{prop:TH}, Corollaries~\ref{cor:AC1} and~\ref{cor:Tp}, Proposition~\ref{prop:FAT}, the uniqueness"),
    # F2: the exterior mass repels the cloud.
    (r"which contains the attraction of the exterior mass",
     r"which contains the repulsion by the exterior mass"),
    # F3: [BHS, Theorem 4.4.8] is not the external-field / negative-exponent result; Section 4.4 is.
    (r"negative exponents \cite[Theorem~4.4.8]{BHS}",
     r"negative exponents \cite[\S4.4]{BHS}"),
    (r"Hardin and Saff \cite[Theorem~4.4.8]{BHS}",
     r"Hardin and Saff \cite[\S4.4]{BHS}"),
    # F4: check_thmJ_V.py sets mp.mp.dps = 30.
    (r"(blind reconstruction, $20$ digits)",
     r"(blind reconstruction, $30$ digits)"),
]


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "..", "main.tex")
    text = open(src, encoding="utf-8").read()
    ok = True
    for i, (old, new) in enumerate(FIXES, 1):
        n_old = text.count(old)
        n_new = text.count(new)
        print(f"fix {i}: Old occurs {n_old} time(s), New occurs {n_new} time(s) before applying")
        ok &= n_old == 1
    if not ok:
        print("FAIL: some Old string does not occur exactly once")
        sys.exit(1)
    fixed = text
    for old, new in FIXES:
        fixed = fixed.replace(old, new, 1)
    for i, (old, new) in enumerate(FIXES, 1):
        assert fixed.count(new) >= 1, i
    work = tempfile.mkdtemp(prefix="a2v5_fixed_")
    with open(os.path.join(work, "main.tex"), "w", encoding="utf-8") as f:
        f.write(fixed)
    for p in range(1, 5):
        r = subprocess.run(["pdflatex", "-interaction=nonstopmode", "-halt-on-error", "main.tex"],
                           cwd=work, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        print(f"pass {p}: exit code {r.returncode}")
    log = open(os.path.join(work, "main.log"), encoding="latin-1").read()
    errors = len(re.findall(r"^!", log, re.M))
    warnings = [l for l in log.splitlines() if re.search(r"warning", l, re.I) and "infwarerr" not in l]
    undefined = len(re.findall(r"undefined", log, re.I))
    overfull = log.count("Overfull")
    underfull = log.count("Underfull")
    subprocess.run(["pdftotext", "main.pdf", "main.txt"], cwd=work)
    qq = open(os.path.join(work, "main.txt"), encoding="utf-8", errors="replace").read().count("??")
    pages = subprocess.run(["pdfinfo", "main.pdf"], cwd=work, capture_output=True, text=True).stdout
    pages = re.search(r"Pages:\s+(\d+)", pages).group(1)
    print(f"errors {errors}, warnings {len(warnings)}, undefined {undefined}, overfull {overfull}, "
          f"underfull {underfull}, '??' {qq}, pages {pages}")
    for l in warnings:
        print("  ", l)
    shutil.rmtree(work)
    clean = errors == 0 and not warnings and undefined == 0 and overfull == 0 and underfull == 0 and qq == 0
    print("CLEAN" if clean else "NOT CLEAN")
    sys.exit(0 if clean else 2)


if __name__ == "__main__":
    main()
