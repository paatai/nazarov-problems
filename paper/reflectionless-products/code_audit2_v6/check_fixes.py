"""Paper audit 2, version 6: mechanical checks of the proposed replacements, and the stored numbers they rest on.

1. Every Old string of AUDIT_paper_2_v6.md occurs exactly once in main.tex, and every New string occurs zero times.
2. Copies of main.tex with the required fixes only, and with all replacements, are built with four pdflatex passes in fresh
   temporary directories; the logs are checked for errors, warnings, undefined references and over/underfull boxes, and
   pdftotext for '??'.
3. Arithmetic on stored outputs in code/ (no new computation):
   (a) check_window_thmJ_output.txt: the minimal margins of the signed form Psi(r) >= r^-b - (c + C_F), and the same margins
       for C_1 = |c| + C_F, which exceed them by 2|c|;
   (b) check_hostile_F_output.txt, part C: the minimal margin in Lemma window(b);
   (c) check_block_balance_output.txt: the value c of the field changes under translation.

Run from any directory: python3 check_fixes.py  (about 10 s; output in check_fixes_output.txt next to this file).
"""
import hashlib
import os
import re
import subprocess
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
PAPER = os.path.join(HERE, "..")
TEX = os.path.join(PAPER, "main.tex")
CODE = os.path.join(PAPER, "code")
EXPECTED_MD5 = "75687543f9021192f3158b7f7343d3bc"

REQUIRED = [
    ("R1 (line 477)",
     r"and $C_1$ depends only on $\beta$, $c$ and $\nu$ outside $[p-\frac12,p+\frac12]$ (Remark~\ref{rem:gapbound}).",
     r"and $C_1$ depends only on $\beta$, on $\nu$ outside $[p-\frac12,p+\frac12]$ and on the value of the field of the "
     r"translate $\nu(\cdot+p)$ on its support (Remark~\ref{rem:gapbound}, applied to this translate, whose atom is at $0$)."),
    ("R2 (line 2510)",
     r"Lemma~\ref{lem:window}(b) holds on a grid of $20$ points of $(g,\frac14]$ with minimal margins between $1.20$ and $13.3$;",
     r"Lemma~\ref{lem:window}(b) holds on a grid of $20$ points of $(g,\frac14]$ even with $C_1=|c|+C_F$ replaced by the "
     r"smaller $c+C_F$ (here $c<0$), with minimal margins in this sharper form between $1.20$ and $13.3$;"),
]
OPTIONAL = [
    ("O1 (line 506)",
     r"the first statement of Corollary~\ref{cor:ACp} together with",
     r"the statement of Corollary~\ref{cor:ACp} that no atom lies in the interior of the support, together with"),
    ("O2 (line 510)",
     r"\newinpaper\ marks an addition made in writing this version that neither check saw;",
     r"\newinpaper\ marks an addition made in writing up a pass that neither check of that pass saw;"),
    ("O3 (line 2230)",
     r"the decomposition of the field and the division by the mass of the window are the same in the write-up of the sixth "
     r"pass and in both blind reconstructions",
     r"the decomposition of the field and the division by the mass of the window are the same, up to the radii of the "
     r"windows, in the write-up of the sixth pass and in both blind reconstructions"),
    ("O4 (line 2397)",
     r"and~\ref{thm:IA} and Corollary~\ref{cor:Xpp} describe and construct",
     r"and~\ref{thm:IA} and \onepass\ Corollary~\ref{cor:Xpp} describe and construct"),
    ("O5 (line 2510)",
     r"the margins in Lemma~\ref{lem:window}(b) are at least $34.0$",
     r"the margins in Lemma~\ref{lem:window}(b) are at least $33.9$"),
]


def line_of(text, s):
    return text[: text.index(s)].count("\n") + 1


def build(src, label, out):
    d = tempfile.mkdtemp(prefix="refl_audit2_v6_fix_")
    with open(os.path.join(d, "main.tex"), "w") as fh:
        fh.write(src)
    env = dict(os.environ, SOURCE_DATE_EPOCH="1796791200", FORCE_SOURCE_DATE="1")
    for _ in range(4):
        subprocess.run(["pdflatex", "-interaction=nonstopmode", "-halt-on-error", "main.tex"], cwd=d, env=env,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    log = open(os.path.join(d, "main.log"), errors="replace").read()
    txt = subprocess.run(["pdftotext", "main.pdf", "-"], cwd=d, capture_output=True, text=True).stdout
    errors = len(re.findall(r"^!", log, re.M))
    warnings = len([l for l in log.splitlines() if re.search(r"warning", l, re.I) and "infwarerr" not in l])
    undefined = len(re.findall(r"undefined", log, re.I))
    boxes = len(re.findall(r"^(Overfull|Underfull)", log, re.M))
    pages = re.search(r"Output written on main\.pdf \((\d+) pages", log)
    out.append(f"  build [{label}]: errors {errors}, warnings {warnings}, undefined {undefined}, "
               f"over/underfull {boxes}, '??' {txt.count('??')}, pages {pages.group(1) if pages else '?'}")


def stored_numbers(out):
    s = open(os.path.join(CODE, "check_window_thmJ_output.txt")).read()
    out.append("3(a) check_window_thmJ_output.txt: margins of Lemma window(b), signed form and with C_1 = |c| + C_F")
    signed, paper = [], []
    for blk in re.split(r"(?=^beta=)", s, flags=re.M):
        m = re.match(r"beta=([\d.]+), g=([\d.]+): c = W\(0\) = (\S+)", blk)
        if not m:
            continue
        c = float(m.group(3))
        mar = float(re.search(r"\(3\) min over grid of Psi\(r\) - \(r\^-b - c - C_F\) = (\S+)", blk).group(1))
        signed.append(mar)
        paper.append(mar + abs(c) - c)
        out.append(f"  beta={m.group(1)}, g={m.group(2)}: c = {c:+.4f}; signed margin {mar:.4f}; "
                   f"margin with |c|+C_F {mar + abs(c) - c:.4f}")
    out.append(f"  range signed: {min(signed):.4f} .. {max(signed):.4f};  range with |c|+C_F: "
               f"{min(paper):.4f} .. {max(paper):.4f}")

    s = open(os.path.join(CODE, "check_hostile_F_output.txt")).read()
    partC = s[s.index("check_hostile_F.py C"):]
    mars = [float(x) for x in re.findall(r"min\[P-\(w r\^-b - C_1\)\]=([\d.]+)", partC)]
    out.append(f"3(b) check_hostile_F_output.txt, part C: margins in Lemma window(b): {mars}; minimum {min(mars)}")

    s = open(os.path.join(CODE, "check_block_balance_output.txt")).read()
    out.append("3(c) check_block_balance_output.txt: value c of the field, untranslated and translated measures")
    for blk in re.split(r"(?=^=== )", s, flags=re.M):
        h = re.match(r"=== (.*)", blk)
        c = re.search(r";\s+c = (\S+)", blk)
        if h and c:
            out.append(f"  {h.group(1).strip()}: c = {c.group(1)}")


def main():
    raw = open(TEX, "rb").read()
    md5 = hashlib.md5(raw).hexdigest()
    text = raw.decode()
    out = [f"main.tex md5 {md5} ({'as audited' if md5 == EXPECTED_MD5 else 'NOT the audited file'})"]
    out.append("1. Occurrences (Old must occur once, New zero times):")
    ok = True
    for label, old, new in REQUIRED + OPTIONAL:
        n_old, n_new = text.count(old), text.count(new)
        ok &= n_old == 1 and n_new == 0
        where = line_of(text, old) if n_old else "-"
        out.append(f"  {label}: Old x{n_old} (line {where}), New x{n_new}")
    out.append(f"  all pairs valid: {ok}")
    out.append("2. Builds (four pdflatex passes each):")
    req = text
    for _, old, new in REQUIRED:
        req = req.replace(old, new)
    build(req, "required fixes only", out)
    full = req
    for _, old, new in OPTIONAL:
        full = full.replace(old, new)
    build(full, "required and optional", out)
    stored_numbers(out)
    res = "\n".join(out) + "\n"
    with open(os.path.join(HERE, "check_fixes_output.txt"), "w") as fh:
        fh.write(res)
    print(res, end="")


if __name__ == "__main__":
    main()
