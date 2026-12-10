"""Apply the required fixes of AUDIT_paper_2_v3.md to a copy of main.tex and build the copy.

Usage: python3 apply_fixes.py [path/to/main.tex]
Checks that each Old string occurs exactly once in main.tex (and still exactly once when the
earlier fixes have been applied), writes the patched copy to a fresh directory under /tmp,
runs pdflatex four times there and reports errors, warnings, undefined references,
over/underfull boxes, '??' in the extracted text, and the page count. main.tex is not modified.
"""
import os
import re
import subprocess
import sys
import tempfile

FIXES = [
    (
        "R1 DLMF pointer in the proof of Lemma 8.1",
        r"\cite[8.7.1 and 8.2.7]{DLMF}",
        r"\cite[8.7.1 and 8.2.6]{DLMF}",
    ),
    (
        "R2 Section 1.6: Proposition 8.12 is used for Theorem I",
        r"(Proposition~\ref{prop:iii}), and the other is false as stated (Proposition~\ref{prop:iifalse}); neither is needed for Theorem~\ref{thm:I}.",
        r"(Proposition~\ref{prop:iii}), which is used in the proof of Theorem~\ref{thm:I}; the other is false as stated (Proposition~\ref{prop:iifalse}) and is not needed.",
    ),
    (
        "R3 Remark 7.4(d): ranges and ratio as in check_Fprime_out.txt",
        r"$x$ from $0.6$ to $1.5$ and $10^{-3}\le u\le10$, the computed $e^{H(x)}q_u(x,x)$ is at most $0.217$ times",
        r"between six and eight values of $x$ in $[0.6,1.5]$ (in $[r_1,1]$ for $\gamma=10^3$ and in $[r_1,0.8]$ for $\gamma=10^4$) and five values of $u$ from $10^{-3}$ to $10$, the computed $e^{H(x)}q_u(x,x)$ is at most $0.218$ times",
    ),
    (
        "R4 credits: two of the thirteen changes concern material not reproduced here",
        r"required thirteen minor changes, all incorporated:",
        r"required thirteen minor changes, all incorporated except the two that concern only material not reproduced here (the six constants and the script mentioned below):",
    ),
    (
        "R5 proof of Proposition 8.12: value of epsilon(400)",
        r"$\varepsilon(400)=0.0148$",
        r"$\varepsilon(400)=0.0147$",
    ),
]


def apply(text):
    ok = True
    for name, old, new in FIXES:
        n0 = ORIG.count(old)
        n = text.count(old)
        print(f"{name}: Old occurs {n0} time(s) in main.tex, {n} time(s) at application")
        if n0 != 1 or n != 1:
            ok = False
            continue
        text = text.replace(old, new)
    return text, ok


def build(tex):
    d = tempfile.mkdtemp(prefix="audit2v3_fixed.")
    with open(os.path.join(d, "main.tex"), "w", encoding="utf-8") as f:
        f.write(tex)
    for k in range(4):
        r = subprocess.run(["pdflatex", "-interaction=nonstopmode", "-halt-on-error", "main.tex"],
                           cwd=d, capture_output=True, text=True)
        print(f"pass {k + 1}: rc={r.returncode}")
        if r.returncode:
            break
    log = open(os.path.join(d, "main.log"), encoding="latin-1").read()
    errors = len(re.findall(r"^! ", log, re.M))
    warnings = [l for l in log.splitlines() if re.search(r"Warning", l) and "infwarerr" not in l]
    undefined = len(re.findall(r"undefined", log, re.I))
    boxes = len(re.findall(r"^(Over|Under)full", log, re.M))
    txt = subprocess.run(["pdftotext", "main.pdf", "-"], cwd=d, capture_output=True, text=True).stdout
    info = subprocess.run(["pdfinfo", "main.pdf"], cwd=d, capture_output=True, text=True).stdout
    pages = re.search(r"Pages:\s+(\d+)", info)
    print(f"dir {d}")
    print(f"errors={errors} warnings={len(warnings)} undefined={undefined} over/underfull={boxes} "
          f"'??'={txt.count('??')} pages={pages.group(1) if pages else '?'}")
    for l in warnings[:10]:
        print("  ", l)
    return errors == 0 and not warnings and undefined == 0 and boxes == 0 and "??" not in txt


if __name__ == "__main__":
    src = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), "..", "main.tex")
    ORIG = open(src, encoding="utf-8").read()
    patched, ok = apply(ORIG)
    print("all Old strings unique:", ok)
    clean = build(patched) if ok else False
    print("patched copy builds cleanly:", clean)
    sys.exit(0 if ok and clean else 1)
