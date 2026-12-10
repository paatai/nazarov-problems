"""Paper audit 2, version 7: confirmation of revision 1 (commit 8c376f5e; pre-revision commit cc260dd5).

1. md5 of the revised main.tex and of the pre-revision main.tex (read with `git show`, read-only).
2. Reconstruction: the 15 replacements listed in STATUS.md ("Version 7, revision 1"), in its numbering, are applied in
   order to the pre-revision main.tex. Eleven are my pairs, imported unchanged from check_fixes.py (R1-alt, R2(a)-(d),
   O2-O7); the other four are written out below from the word-level diff. Each Old string must occur exactly once when it
   is applied, each New string exactly once in the revised file, and the result must equal the revised main.tex byte for
   byte. The changed lines are listed.
3. References added by the revision: for each \\ref in a New string that is not in its Old string, whether the cited
   statement is marked (its body starts with \\onepass or \\newinpaper) and whether a marker precedes the citation in the
   same sentence (after the last ". " within 160 characters). The same test is applied to all citations in Section 15
   (from \\section{Open problems...} to the acknowledgments) of both versions.
4. Added text: capitalized words and URLs in the New strings; the acknowledgment line (the line after
   \\subsection*{Acknowledgments}) is unchanged and occurs once (its text is not printed).
5. Build of the revised main.tex: four pdflatex passes in a fresh temporary directory (SOURCE_DATE_EPOCH=1796791200,
   FORCE_SOURCE_DATE=1, as in STATUS.md); errors, warnings, undefined references, over/underfull boxes in the log; '??'
   in pdftotext; main.aux and main.out unchanged by the fourth pass; pages, Author, Creator, Producer; md5 against the
   committed main.pdf.
6. The optional pairs C1 and C2 of the confirmation: Old once and New zero times in the revised main.tex, and the same
   build of the revised main.tex with both applied.

Run from any directory: python3 check_rev1.py  (about 10 s; output in check_rev1_output.txt next to this file).
"""
import os
import re
import shutil
import subprocess
import sys
import tempfile

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import check_fixes as cf  # noqa: E402

PAPER = cf.PAPER
TEX = cf.TEX
PDF = os.path.join(PAPER, "main.pdf")
PRE_COMMIT = "cc260dd5"
PRE_MD5 = cf.EXPECTED_MD5
POST_MD5 = "dba85253df4256a2d16c12f68c498253"
PDF_MD5 = "0786e93f6478e2487e9b0a417ccc0cbf"

MINE = {name.split(" ")[0]: (old, new) for name, old, new in cf.REQUIRED + cf.OPTIONAL + cf.ALTERNATIVE}
OTHER = {
    "line 121": (
        r"Without \eqref{eq:H1}, every $k$-reflectionless measure satisfies an integrated form of this identity on"
        r" intervals with admissible endpoints (Proposition~\ref{prop:WI}).",
        r"Without \eqref{eq:H1}, every nonzero $k$-reflectionless measure that is not a single atom satisfies an"
        r" integrated form of this identity on intervals with admissible endpoints (Proposition~\ref{prop:WI}); for a"
        r" single atom such an identity holds trivially."),
    "line 582 defect": (
        r"including the exact defect $\Theta g(0)$, is matched",
        r"including the exact defect of Lemma~\ref{lem:defect}, is matched"),
    "line 2791 g": (
        r"three of which contain $0$, and $g\in\{1,t,t^2\}$.",
        r"three of which contain $0$, $g=1$, and in some cases also $g(t)=t$ and $g(t)=t^2$ (item~(r))."),
    "line 2847": (
        r"Without \eqref{eq:H1}, the field need not be constant $\nu$-almost everywhere, but",
        r"Without \eqref{eq:H1}, the field is known to be constant $\nu$-almost everywhere only off $A'$"
        r" (Remark~\ref{rem:FEfield}), but"),
}
# STATUS.md numbering (1)-(15), with the source of each pair.
REVISION = [
    ("(1)", "mine R1-alt", MINE["R1-alt"]),
    ("(2)", "mine R2(a)", MINE["R2(a)"]),
    ("(3)", "mine R2(b)", MINE["R2(b)"]),
    ("(4)", "mine R2(c)", MINE["R2(c)"]),
    ("(5)", "mine R2(d)", MINE["R2(d)"]),
    ("(6)", "mine O2", MINE["O2"]),
    ("(7)", "other, line 121", OTHER["line 121"]),
    ("(8)", "other, line 582", OTHER["line 582 defect"]),
    ("(9)", "mine O7", MINE["O7"]),
    ("(10)", "other, line 2791", OTHER["line 2791 g"]),
    ("(11)", "other, line 2847", OTHER["line 2847"]),
    ("(12)", "mine O3", MINE["O3"]),
    ("(13)", "mine O4", MINE["O4"]),
    ("(14)", "mine O5", MINE["O5"]),
    ("(15)", "mine O6", MINE["O6"]),
]
CONFIRMATION_OPTIONAL = [
    ("C1 (line 2847)",
     r"only off $A'$ (Remark~\ref{rem:FEfield}), but",
     r"only off $A'$ (\onepass\ Remark~\ref{rem:FEfield}), but"),
    ("C2 (line 2816)",
     r"by Lemma~\ref{lem:Asecond}, the two forms are equivalent",
     r"by \onepass\ Lemma~\ref{lem:Asecond}, the two forms are equivalent"),
]


def lineno(text, pos):
    return text.count("\n", 0, pos) + 1


def marked_labels(text):
    out = {}
    for m in re.finditer(r"\\label\{([^}]+)\}", text):
        body = text[m.end():m.end() + 40].lstrip()
        if body.startswith("\\onepass") or body.startswith("\\newinpaper"):
            out[m.group(1)] = lineno(text, m.start())
    return out


def has_marker_before(text, pos):
    window = text[max(0, pos - 160):pos]
    if ". " in window:
        window = window[window.rfind(". ") + 1:]
    return "\\onepass" in window or "\\newinpaper" in window


def section15_unmarked(text):
    start = text.index(r"\section{Open problems")
    end = text.index(r"\subsection*{Acknowledgments}")
    marked = marked_labels(text)
    rows = []
    for m in re.finditer(r"\\ref\{([^}]+)\}", text[start:end]):
        pos = start + m.start()
        if m.group(1) in marked and not has_marker_before(text, pos):
            rows.append("%d %s" % (lineno(text, pos), m.group(1)))
    return rows


def build(src_text, label):
    d = tempfile.mkdtemp(prefix="audit2_v7_rev1_%s_" % label)
    with open(os.path.join(d, "main.tex"), "w") as f:
        f.write(src_text)
    env = dict(os.environ, SOURCE_DATE_EPOCH="1796791200", FORCE_SOURCE_DATE="1")
    sums, codes = [], []
    for _ in range(4):
        r = subprocess.run(["pdflatex", "-interaction=nonstopmode", "-halt-on-error", "main.tex"], cwd=d, env=env,
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        codes.append(r.returncode)
        sums.append((cf.md5(os.path.join(d, "main.aux")), cf.md5(os.path.join(d, "main.out"))))
    log = open(os.path.join(d, "main.log"), encoding="latin-1").read()
    txt = subprocess.run(["pdftotext", os.path.join(d, "main.pdf"), "-"], capture_output=True, text=True).stdout
    info = subprocess.run(["pdfinfo", os.path.join(d, "main.pdf")], capture_output=True, text=True).stdout
    field = lambda k: (re.search(r"^%s:[ \t]*(.*)$" % k, info, re.M) or [None, ""])[1].strip()
    pdf_md5 = cf.md5(os.path.join(d, "main.pdf"))
    print("  directory %s, pdflatex exit codes %s" % (d, codes))
    print("  errors=%d warnings=%d undefined=%d over/underfull=%d '??'=%d"
          % (len(re.findall(r"^!", log, re.M)),
             len(re.findall(r"LaTeX Warning|Package \w+ Warning|Class \w+ Warning|pdfTeX warning", log)),
             len(re.findall(r"undefined", log, re.I)), len(re.findall(r"Overfull|Underfull", log)), txt.count("??")))
    print("  main.aux and main.out unchanged by the fourth pass: %s" % (sums[2] == sums[3]))
    print("  pages=%s Author=%r Creator=%r Producer=%r" % (field("Pages"), field("Author"), field("Creator"),
                                                             field("Producer")))
    if label == "revised":
        print("  pdf md5 %s, committed main.pdf %s (expected %s): %s"
              % (pdf_md5, cf.md5(PDF), PDF_MD5, "IDENTICAL" if pdf_md5 == cf.md5(PDF) == PDF_MD5 else "DIFFERENT"))
    else:
        print("  pdf md5 %s" % pdf_md5)
    shutil.rmtree(d)


def main():
    post = open(TEX).read()
    pre = subprocess.run(["git", "-C", PAPER, "show", "%s:paper/reflectionless-products/main.tex" % PRE_COMMIT],
                         capture_output=True, text=True, check=True).stdout
    tmp = tempfile.mkdtemp(prefix="audit2_v7_rev1_pre_")
    pre_path = os.path.join(tmp, "main.tex")
    open(pre_path, "w").write(pre)
    print("1. md5")
    print("  revised main.tex %s (expected %s): %s" % (cf.md5(TEX), POST_MD5, cf.md5(TEX) == POST_MD5))
    print("  pre-revision main.tex (%s) %s (expected %s): %s"
          % (PRE_COMMIT, cf.md5(pre_path), PRE_MD5, cf.md5(pre_path) == PRE_MD5))
    shutil.rmtree(tmp)

    print("\n2. Reconstruction from the 15 replacements")
    cur, ok = pre, True
    for num, src, (old, new) in REVISION:
        n_old, n_new = cur.count(old), post.count(new)
        where = lineno(cur, cur.index(old)) if n_old else None
        good = n_old == 1 and n_new == 1
        ok &= good
        cur = cur.replace(old, new, 1)
        print("  %-5s %-18s Old x%d at application (line %s), New x%d in revised file: %s"
              % (num, src, n_old, where, n_new, "OK" if good else "FAIL"))
    print("  all pairs: %s; result equals the revised main.tex byte for byte: %s" % ("OK" if ok else "FAIL", cur == post))
    a, b = pre.split("\n"), post.split("\n")
    changed = [i + 1 for i in range(max(len(a), len(b))) if i >= len(a) or i >= len(b) or a[i] != b[i]]
    print("  lines: %d before, %d after; changed lines (%d): %s" % (len(a), len(b), len(changed), changed))

    print("\n3. References added by the revision")
    marked = marked_labels(post)
    for num, src, (old, new) in REVISION:
        added = [r for r in re.findall(r"\\ref\{([^}]+)\}", new) if r not in re.findall(r"\\ref\{([^}]+)\}", old)]
        for r in added:
            pos = post.index(new) + new.index("\\ref{%s}" % r)
            print("  %-5s \\ref{%s} at line %d: cited statement marked: %s; marker before the citation: %s"
                  % (num, r, lineno(post, pos), "yes (line %d)" % marked[r] if r in marked else "no",
                     has_marker_before(post, pos)))
    print("  Section 15, citations of marked statements with no marker before them in the same sentence:")
    print("    pre-revision: %s" % ", ".join(section15_unmarked(pre)))
    print("    revised:      %s" % ", ".join(section15_unmarked(post)))

    print("\n4. Added text")
    caps = sorted({w for _, _, (old, new) in REVISION for w in re.findall(r"(?<![\\\w])[A-Z][A-Za-z]+", new)})
    print("  capitalized words in the New strings: %s" % ", ".join(caps))
    print("  'http' or 'www' in the New strings: %d"
          % sum(new.count("http") + new.count("www") for _, _, (_, new) in REVISION))
    i_pre = pre.split("\n").index(r"\subsection*{Acknowledgments}")
    i_post = post.split("\n").index(r"\subsection*{Acknowledgments}")
    ack_pre, ack_post = a[i_pre + 1], b[i_post + 1]
    print("  acknowledgment line: line %d, unchanged: %s, occurrences in the revised main.tex: %d"
          % (i_post + 2, ack_pre == ack_post, post.count(ack_post)))

    print("\n5. Build of the revised main.tex (four pdflatex passes)")
    build(post, "revised")

    print("\n6. Optional pairs of the confirmation")
    patched = post
    for name, old, new in CONFIRMATION_OPTIONAL:
        print("  %-15s Old x%d (line %d), New x%d" % (name, post.count(old), lineno(post, post.index(old)),
                                                     post.count(new)))
        patched = patched.replace(old, new, 1)
    print("  Section 15 with C1 and C2, citations of marked statements with no marker before them: %s"
          % ", ".join(section15_unmarked(patched)))
    print("  build of the revised main.tex with C1 and C2 (four pdflatex passes)")
    build(patched, "C1C2")


if __name__ == "__main__":
    main()
