"""Revision 2.1 confirmation checks for paper/nonsmooth-decay (audit 3).

1. Word-level diff of the rendered text (pdftotext) of the Revision 2 PDF
   (git show adc1efd3:paper/nonsmooth-decay/main.pdf) against the working-tree
   main.pdf. Line-end hyphenation is undone, hyphens are ignored when
   comparing, and running heads and page numbers are dropped, so that reflow
   alone produces no differences except extraction-order artifacts of
   superscripts and displayed headers.
2. Cross-section references made from Sections 8-12 of main.tex, with the
   enclosing environment, to check the dependency sentence at l. 150.

Run from paper/nonsmooth-decay:
    PYTHONDONTWRITEBYTECODE=1 nice -n 10 python3 code_audit3/check_rev21.py
"""
import difflib
import hashlib
import re
import subprocess
import tempfile

REV2 = "adc1efd3"
PATH = "paper/nonsmooth-decay/"


def md5(data):
    return hashlib.md5(data).hexdigest()


def git_show(rev, name):
    return subprocess.run(["git", "show", f"{rev}:{PATH}{name}"], capture_output=True, check=True).stdout


def tokens(pdf):
    txt = subprocess.run(["pdftotext", pdf, "-"], capture_output=True, text=True, check=True).stdout
    lines = [l for l in txt.splitlines()
             if not re.fullmatch(r"\s*\d+\s*", l)
             and "FAILURE OF SMOOTHING FOR LIPSCHITZ NONLINEARITIES" not in l
             and "CURATED BY PAATA IVANISVILI" not in l]
    raw = " ".join(lines).split()
    out, i = [], 0
    while i < len(raw):
        t = raw[i]
        while t.endswith("-") and i + 1 < len(raw):
            i += 1
            t += raw[i]
        out.append(t)
        i += 1
    return out, [t.replace("-", "") for t in out]


def pdf_diff(old_pdf, new_pdf):
    a, an = tokens(old_pdf)
    b, bn = tokens(new_pdf)
    sm = difflib.SequenceMatcher(None, an, bn, autojunk=False)
    n = 0
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == "equal":
            continue
        n += 1
        print(f"[{n}] {op}: ...{' '.join(a[max(0, i1 - 8):i1])}")
        print("   OLD: " + " ".join(a[i1:i2]))
        print("   NEW: " + " ".join(b[j1:j2]))
    print(f"{n} differing segments; tokens old={len(a)} new={len(b)}")


def dependencies(tex):
    L = tex.split("\n")
    sec_of_line, sec = [], 0
    for l in L:
        if l.startswith("\\section"):
            sec += 1
        sec_of_line.append(sec)
    label_sec = {}
    for i, l in enumerate(L):
        for m in re.finditer(r"\\label\{([^}]*)\}", l):
            label_sec[m.group(1)] = sec_of_line[i]
    allowed = {8: {1, 2, 3, 8}, 9: {1, 2, 3, 9}, 10: {1, 2, 3, 10}, 11: {1, 2, 3, 11}, 12: {1, 2, 8, 12}}
    skip = {"document", "enumerate", "itemize", "equation", "equation*", "align", "align*"}
    stack = []
    for i, l in enumerate(L):
        for m in re.finditer(r"\\(begin|end)\{([a-zA-Z*]+)\}", l):
            if m.group(1) == "begin":
                stack.append(m.group(2))
            elif stack and stack[-1] == m.group(2):
                stack.pop()
        s = sec_of_line[i]
        if s not in allowed:
            continue
        for m in re.finditer(r"\\(?:eq)?ref\{([^}]*)\}", l):
            t = label_sec.get(m.group(1))
            if t is not None and t not in allowed[s]:
                env = [e for e in stack if e not in skip] or ["(plain paragraph)"]
                print(f"l.{i + 1} Section {s} -> {m.group(1)} (Section {t}) in {env}")


def main():
    old_pdf, old_tex = git_show(REV2, "main.pdf"), git_show(REV2, "main.tex")
    new_pdf, new_tex = open("main.pdf", "rb").read(), open("main.tex", "rb").read()
    print(f"Revision 2 ({REV2}): main.tex {md5(old_tex)}, main.pdf {md5(old_pdf)}")
    print(f"working tree: main.tex {md5(new_tex)}, main.pdf {md5(new_pdf)}")
    nl = b"\n"
    print(f"lines: {old_tex.count(nl)} -> {new_tex.count(nl)}")
    print("\n== 1. rendered-text diff, Revision 2 -> working tree ==")
    with tempfile.NamedTemporaryFile(suffix=".pdf") as f:
        f.write(old_pdf)
        f.flush()
        pdf_diff(f.name, "main.pdf")
    print("\n== 2. references from Sections 8-12 outside Sections 1-3 / own section"
          " (Section 12: outside 1, 2, 8) ==")
    dependencies(new_tex.decode("utf-8"))


if __name__ == "__main__":
    main()
