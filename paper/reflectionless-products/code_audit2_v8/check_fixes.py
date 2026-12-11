"""Paper audit 2, version 8: reproducibility checks for AUDIT_paper_2_v8.md.

1. md5 of the audited main.tex.
2. Each Old string of the required fixes occurs exactly once in main.tex, on the stated line, and each New string
   occurs zero times.
3. Clean builds (four pdflatex passes, SOURCE_DATE_EPOCH=1796791200, FORCE_SOURCE_DATE=1, fresh temporary directories)
   of main.tex as is and of a copy with all required fixes applied: errors, warnings, bad boxes, undefined references,
   pages, '??' in the text, and the md5 of the unpatched PDF against the committed main.pdf.
4. The numbers quoted in Remark 15.15 and item (s), read off the stored outputs in code/ (no new computation).

Run from paper/reflectionless-products/:  python3 code_audit2_v8/check_fixes.py
"""
import hashlib
import os
import re
import shutil
import subprocess
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
PAPER = os.path.dirname(HERE)
CODE = os.path.join(PAPER, "code")
TEX = os.path.join(PAPER, "main.tex")
PDF = os.path.join(PAPER, "main.pdf")
EXPECTED_TEX_MD5 = "c2aa5bf7b15e9ca65f338ca1a5cf8ab4"

FIXES = [
    ("F1", 2824,
     r"So, by Corollary~\ref{cor:structureH1free}, the statement (NS) of \S\ref{subsec:problems} is equivalent to $\nu(A'')=0$, with or without \eqref{eq:H1}.",
     r"So, by Corollary~\ref{cor:structureH1free}, with or without \eqref{eq:H1}, $\nu=\sum_{a\in A}\nu(\{a\})\delta_a+\rho\one_{\operatorname{int}S}\dd t$, with $\rho$ as there, if and only if $\nu(A'')=0$; the statement (NS) of \S\ref{subsec:problems} asserts this for every $\nu$ that satisfies \eqref{eq:H1}."),
    ("F2", 65,
     r"and whether the local integrability condition can fail near these hyperplanes remain open.",
     r"and whether the local integrability condition can fail near the hyperplanes at which weighted hyperplanes accumulate remain open."),
    ("F3", 3047,
     r"or can be singular, which would answer the remaining question after Problem~\ref{prob:mixed}.",
     r"or can have a nonzero singular continuous part; one whose non-atomic part has nonzero absolutely continuous and singular continuous parts would answer the remaining question after Problem~\ref{prob:mixed}."),
    ("F4", 3014,
     r"and gaps next to the heavy atoms that decrease with the weight.",
     r"and gaps next to the heavy atoms that increase with the weight."),
    ("F5", 3168,
     r"between $0.0071$ and $0.071$, decreasing with the weight.",
     r"between $0.0071$ and $0.071$, increasing with the weight."),
    ("F6", 3168,
     r"which reproduce the lengths and densities above)",
     r"which reproduce the slab lengths and maximal densities of the outputs of \texttt{qmin.py} at the levels they compute, $L\le5$ for $\beta=0.5$ and $L\le4$ for $\beta=0.3,0.8$)"),
]


def md5(path):
    with open(path, "rb") as f:
        return hashlib.md5(f.read()).hexdigest()


def build(tex_source):
    d = tempfile.mkdtemp(prefix="audit2_v8_")
    try:
        with open(os.path.join(d, "main.tex"), "w") as f:
            f.write(tex_source)
        env = dict(os.environ, SOURCE_DATE_EPOCH="1796791200", FORCE_SOURCE_DATE="1")
        codes = []
        for _ in range(4):
            r = subprocess.run(["pdflatex", "-interaction=nonstopmode", "-halt-on-error", "main.tex"],
                               cwd=d, env=env, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            codes.append(r.returncode)
        log = open(os.path.join(d, "main.log"), errors="replace").read()
        info = subprocess.run(["pdfinfo", "main.pdf"], cwd=d, capture_output=True, text=True).stdout
        text = subprocess.run(["pdftotext", "main.pdf", "-"], cwd=d, capture_output=True, text=True).stdout
        return {
            "exit codes": codes,
            "errors": len(re.findall(r"^!", log, re.M)),
            "warnings": len(re.findall(r"(LaTeX|Package \w+|Class \w+) Warning", log)),
            "overfull/underfull": len(re.findall(r"(Overfull|Underfull)", log)),
            "undefined": len(re.findall(r"undefined", log, re.I)),
            "pages": int(re.search(r"Pages:\s+(\d+)", info).group(1)),
            "author": re.search(r"Author:\s*(.*)", info).group(1).strip(),
            "'??'": text.count("??"),
            "pdf md5": md5(os.path.join(d, "main.pdf")),
        }
    finally:
        shutil.rmtree(d)


def fields(path, pattern):
    return [m.groups() for m in re.finditer(pattern, open(os.path.join(CODE, path)).read())]


def main():
    src = open(TEX).read()
    lines = src.split("\n")
    print(f"1. main.tex md5 {md5(TEX)} (expected {EXPECTED_TEX_MD5}): {'OK' if md5(TEX) == EXPECTED_TEX_MD5 else 'MISMATCH'}")

    print("2. Required fixes")
    patched = src
    for name, line, old, new in FIXES:
        print(f"   {name} (line {line}): Old count {src.count(old)}, on stated line {old in lines[line - 1]}, "
              f"New count {src.count(new)}")
        patched = patched.replace(old, new)

    print("3. Clean builds")
    for label, s in (("unpatched", src), ("patched", patched)):
        r = build(s)
        same = " (equal to committed main.pdf)" if r["pdf md5"] == md5(PDF) else ""
        print(f"   {label}: " + ", ".join(f"{k} {v}" for k, v in r.items()) + same)

    print("4. Stored outputs")
    runs = ["run2_b05_t05_K10.txt", "run3_b03_t05_K10.txt", "run3_b08_t05_K10.txt", "run3_b05_t05_K10_L7.txt",
            "run_b05_t05.txt"]
    res = [float(x[0]) for f in runs for x in fields(f, r"max\|F\| at pts=([0-9.e+-]+)")]
    print(f"   residual fields at the particles: {len(res)} runs, max {max(res):.1e}, "
          f"{sum(1 for x in res if 1e-11 <= x < 1e-9)} in [1e-11, 1e-9)")
    pat = r"L=(\d+) .*?\|S\|~([0-9.]+).*?density\[min,median-mid,max\]=\[[0-9.]+,[0-9.]+,([0-9.]+)\]"
    for f, beta in (("run3_b03_t05_K10.txt", 0.3), ("run3_b05_t05_K10_L7.txt", 0.5), ("run3_b08_t05_K10.txt", 0.8)):
        L, S, rho = fields(f, pat)[-1]
        print(f"   beta={beta}, L={L}: |S| {S}, max density {rho}")
    for f in ("pot_b05.txt", "pot_b08.txt"):
        E = [float(x[0]) for x in fields(f, r"E_H1=([0-9.]+)")]
        inc = [round(b - a, 4) for a, b in zip(E, E[1:])]
        print(f"   {f}: E_H1(L=6) {E[-1]:.4f}, increments {inc}")
    E10, E20 = [[float(v) for v in x[1].split(",")] for x in fields("check_field_energy_b05.txt", r"K=(10|20): E_L \(L=1\.\.5\) = (.*)")]
    print(f"   K=20 minus K=10, L=1..5: {[round(b - a, 4) for a, b in zip(E10, E20)]}")
    ab = [float(x[0]) for x in fields("check_JB_JD.txt", r"\|A-B\|=([0-9.e+-]+)")]
    bc = [float(x[0]) for x in fields("check_JB_JD.txt", r"\|B-C\|=([0-9.e+-]+)")]
    print(f"   check_JB_JD: max|A-B| {max(ab):.1e}, max|B-C| {max(bc):.1e}, max(|A-B|+|B-C|) "
          f"{max(a + b for a, b in zip(ab, bc)):.2e}")
    fl = {}
    for f in ("finite_levels_b05.txt", "finite_levels_b03_b08.txt"):
        beta = None
        for line in open(os.path.join(CODE, f)):
            m = re.match(r"beta=([0-9.]+)", line)
            if m:
                beta = m.group(1)
            m = re.match(r"L=(\d+) .*len\(S_L\)=([0-9.]+) rho_max=([0-9.]+)", line)
            if m:
                fl[(beta, int(m.group(1)))] = (m.group(2), float(m.group(3)))
    q = {}
    for f, beta in (("run2_b05_t05_K10.txt", "0.5"), ("run3_b03_t05_K10.txt", "0.3"), ("run3_b08_t05_K10.txt", "0.8")):
        for L, S, rho in fields(f, pat):
            q[(beta, int(L))] = (S, float(rho))
    agree = all(fl[k][0] == q[k][0] and abs(fl[k][1] - q[k][1]) <= 6e-4 for k in fl)
    levels = {b: max(L for (bb, L) in fl if bb == b) for b in ("0.3", "0.5", "0.8")}
    print(f"   finite_levels: levels computed up to {levels}; lengths equal and max densities within 6e-4 of qmin.py "
          f"at those levels: {agree}")
    gaps, wfield = [], []
    for f in ("rearr_min_run0.log", "rearr_min_run_a.log", "rearr_min_run_b.log"):
        txt = open(os.path.join(CODE, f)).read()
        wfield += [float(x) for x in re.findall(r"max\|field\|=([0-9.e+-]+)", txt)]
        for block in re.split(r"(?=beta=)", txt):
            g = [(float(w), float(m)) for w, m in re.findall(r"weight ([0-9.]+), gaps left/right mean ([0-9.e+-]+)", block)]
            if g:
                gaps.append(g)
    allg = [m for g in gaps for _, m in g]
    increasing = all(all(a[1] > b[1] for a, b in zip(g, g[1:])) and all(a[0] > b[0] for a, b in zip(g, g[1:]))
                     for g in gaps)
    print(f"   rearr_min: {len(wfield)} runs, max field {max(wfield):.2e}; mean gaps from {min(allg):.4f} to "
          f"{max(allg):.4f}; in every run the gap is larger next to the heavier atom: {increasing}")


if __name__ == "__main__":
    main()
