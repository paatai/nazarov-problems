"""Audit 1 of version 6, confirmation of revision 1: string and build checks (no mathematics, no numerics).

1. The twelve replacements of revision 1, applied in order to main.tex of commit 3579d589 (each Old occurring exactly once and
   each New not at all before its replacement), must reproduce the revised main.tex byte for byte.
2. The revised main.tex and, for comparison, that of 3579d589 are built with four pdflatex passes each in fresh directories
   under /tmp (SOURCE_DATE_EPOCH as in the writer's build).  For each build: errors, warnings, undefined references and
   overfull or underfull boxes in the log; '??' and the acknowledgment in the text; pages, author, creator and producer from
   pdfinfo.  The revised build is compared byte for byte with the committed main.pdf, and the labels of the two builds
   (.aux) are compared.

    python3 check_revision1.py
"""
import hashlib
import os
import re
import shutil
import subprocess
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
PAPER = os.path.normpath(os.path.join(HERE, ".."))
TEX = os.path.join(PAPER, "main.tex")
PDF = os.path.join(PAPER, "main.pdf")
PRE_COMMIT = "3579d589"
MD5 = {"pre_tex": "75687543f9021192f3158b7f7343d3bc", "tex": "9c8ce8e3147f69194a8a59a2bc0d4460",
       "pdf": "e786678a5f3414a9f48ece75f9f53493"}

REVISION_1 = [
    ("(1) RF1, other wording",
     r"and $C_1$ depends only on $\beta$, $c$ and $\nu$ outside $[p-\frac12,p+\frac12]$ (Remark~\ref{rem:gapbound}).",
     r"and $C_1$ depends only on $\beta$, on $\nu$ outside $[p-\frac12,p+\frac12]$ and on the value of the field of the "
     r"translate $\nu(\cdot+p)$ on its support (Remark~\ref{rem:gapbound}, applied to this translate, whose atom is at $0$)."),
    ("(2) RF2, other wording",
     r"Lemma~\ref{lem:window}(b) holds on a grid of $20$ points of $(g,\frac14]$ with minimal margins between $1.20$ and $13.3$",
     r"Lemma~\ref{lem:window}(b) holds on a grid of $20$ points of $(g,\frac14]$ even with $C_1=|c|+C_F$ replaced by the "
     r"smaller $c+C_F$ (here $c<0$), with minimal margins in this sharper form between $1.20$ and $13.3$"),
    ("(3) RF3, verbatim",
     r"it states that this happened after its own proofs had been derived and that nothing was taken from these lines.",
     r"it states that this happened after its proofs of Theorem~\ref{thm:IP} and of the gap bound had been derived and that "
     r"nothing was taken from these lines."),
    ("(4) O1a, verbatim", r"the margins in Lemma~\ref{lem:window}(b) are at least $34.0$",
     r"the margins in Lemma~\ref{lem:window}(b) are at least $33.9$"),
    ("(5) O1b, verbatim", r"the self-interaction of the window sums to at most $7.1\cdot10^{-15}$",
     r"the self-interaction of the window sums to at most $7.2\cdot10^{-15}$"),
    ("(6) O1c, verbatim", r"and the self-interaction sums to at most $7.1\cdot10^{-15}$",
     r"and the self-interaction sums to at most $7.2\cdot10^{-15}$"),
    ("(7) O2, verbatim", r"of slabs and half-spaces with continuous positive densities on their interiors",
     r"of slabs and half-spaces, or of the whole space, with continuous positive densities on their interiors"),
    ("(8) O3, verbatim", r"and its remarks on where the hypotheses enter (Remark~\ref{rem:IPhyp}) are used here",
     r"and its remarks on where the hypotheses enter (Remark~\ref{rem:IPhyp}(a)) are used here"),
    ("(9) O4, other wording",
     r"the first statement of Corollary~\ref{cor:ACp} together with the conclusions of Theorem~\ref{thm:AC}",
     r"the statement of Corollary~\ref{cor:ACp} that no atom lies in the interior of the support, together with the "
     r"conclusions of Theorem~\ref{thm:AC}"),
    ("(10) definition of the double dagger",
     r"\newinpaper\ marks an addition made in writing this version that neither check saw;",
     r"\newinpaper\ marks an addition made in writing up a pass that neither check of that pass saw;"),
    ("(11) radii of the windows",
     r"the division by the mass of the window are the same in the write-up of the sixth pass",
     r"the division by the mass of the window are the same, up to the radii of the windows, in the write-up of the sixth pass"),
    ("(12) dagger on Corollary X''",
     r"\ref{thm:Z} and~\ref{thm:IA} and Corollary~\ref{cor:Xpp} describe and construct",
     r"\ref{thm:Z} and~\ref{thm:IA} and \onepass\ Corollary~\ref{cor:Xpp} describe and construct"),
]


def md5(data):
    return hashlib.md5(data).hexdigest()


def line_of(src, s):
    return src[:src.index(s)].count("\n") + 1


def build(src, label, ack):
    d = tempfile.mkdtemp(prefix=f"a1v6_rev1_{label}_", dir="/tmp")
    with open(os.path.join(d, "main.tex"), "w") as fh:
        fh.write(src)
    env = dict(os.environ, SOURCE_DATE_EPOCH="1796791200", FORCE_SOURCE_DATE="1")
    for _ in range(4):
        subprocess.run(["pdflatex", "-interaction=nonstopmode", "-halt-on-error", "main.tex"], cwd=d, env=env,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
    log = open(os.path.join(d, "main.log"), encoding="latin-1").read()
    subprocess.run(["pdftotext", "main.pdf", "main.txt"], cwd=d, check=True)
    txt = open(os.path.join(d, "main.txt")).read()
    flat = " ".join(txt.split())
    info = subprocess.run(["pdfinfo", "main.pdf"], cwd=d, capture_output=True, text=True).stdout
    field = lambda k: (re.search(rf"^{k}:[ \t]*(.*)$", info, re.M) or [None, "(absent)"])[1].strip() or "(empty)"
    res = {
        "dir": d,
        "errors": len(re.findall(r"^!", log, re.M)),
        "warnings": len(re.findall(r"(LaTeX|Package|pdfTeX)( \w+)? [Ww]arning", log)),
        "undefined": len(re.findall(r"undefined", log, re.I)),
        "boxes": len(re.findall(r"(Overfull|Underfull) \\[hv]box", log)),
        "qq": txt.count("??"),
        "ack": flat.count(ack),
        "pages": field("Pages"), "author": field("Author"), "creator": field("Creator"), "producer": field("Producer"),
        "dagger": flat.count("(\u2020)"), "ddagger": flat.count("(\u2021)"),
        "labels": sorted(l for l in open(os.path.join(d, "main.aux")).read().split("\n") if l.startswith("\\newlabel")),
        "pdf_md5": md5(open(os.path.join(d, "main.pdf"), "rb").read()),
        "flat": flat,
    }
    print(f"  build [{label}] in {d}: errors {res['errors']}, warnings {res['warnings']}, undefined {res['undefined']}, "
          f"over/underfull {res['boxes']}, '??' {res['qq']}, pages {res['pages']}, author '{res['author']}', "
          f"creator {res['creator']}, producer {res['producer']}, acknowledgment {res['ack']}x, "
          f"(dagger) {res['dagger']}x, (double dagger) {res['ddagger']}x, pdf md5 {res['pdf_md5']}")
    shutil.rmtree(d)
    return res


if __name__ == "__main__":
    tex = open(TEX, "rb").read()
    pre = subprocess.run(["git", "show", f"{PRE_COMMIT}:paper/reflectionless-products/main.tex"], cwd=PAPER,
                         capture_output=True, check=True).stdout
    print(f"main.tex md5 {md5(tex)} (expected {MD5['tex']}); main.pdf md5 {md5(open(PDF, 'rb').read())} "
          f"(expected {MD5['pdf']}); main.tex of {PRE_COMMIT} md5 {md5(pre)} (expected {MD5['pre_tex']})")
    assert md5(tex) == MD5["tex"] and md5(open(PDF, "rb").read()) == MD5["pdf"] and md5(pre) == MD5["pre_tex"]

    print("the twelve replacements, applied in order to the source of", PRE_COMMIT)
    src = pre.decode()
    for name, old, new in REVISION_1:
        n_old, n_new = src.count(old), src.count(new)
        print(f"  {name}: line {line_of(src, old)}; Old {n_old}x, New {n_new}x before replacement")
        assert n_old == 1 and n_new == 0, name
        src = src.replace(old, new)
    same = src.encode() == tex
    print(f"  result identical to the revised main.tex: {same}")
    assert same

    ack = tex.decode().split("\\subsection*{Acknowledgments}\n", 1)[1].split("\n", 1)[0].strip()
    print("builds (four pdflatex passes each):")
    r_new = build(tex.decode(), "revised", ack)
    r_pre = build(pre.decode(), "pre_revision", ack)
    print(f"  revised build identical to the committed main.pdf: {r_new['pdf_md5'] == MD5['pdf']}")
    print(f"  labels (.aux) identical in the two builds: {r_new['labels'] == r_pre['labels']} "
          f"({len(r_new['labels'])} labels)")
    print(f"  (dagger) in the text: {r_pre['dagger']} -> {r_new['dagger']}; (double dagger): {r_pre['ddagger']} -> "
          f"{r_new['ddagger']}")
    phrases = ["applied to this translate, whose atom is at 0", "in this sharper form between 1.20 and 13.3",
               "and of the gap bound had been derived", "writing up a pass that neither check of that pass saw",
               "up to the radii of the windows", "or of the whole space, with continuous positive densities",
               "that no atom lies in the interior of the support, together with", "33.9", "7.2 \u00b7 10\u221215"]
    for p in phrases:
        print(f"  rendered text contains '{p}': {r_new['flat'].count(p)}x")
    clean = all(r_new[k] == 0 for k in ("errors", "warnings", "undefined", "boxes", "qq")) and r_new["ack"] == 1 \
        and r_new["pages"] == "72" and r_new["author"] == "Curated by Paata Ivanisvili"
    print("revised build clean, 72 pages, author as required:", clean)
