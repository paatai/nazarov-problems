"""Paper audit 2 (version 4): confirmation of revision 1.
(1) md5 of main.tex and of the working-tree main.pdf;
(2) the 7 replacements of STATUS.md 'Version 4, revision 1', applied to the audited source (commit db560640, read with
    'git show'), each Old occurring exactly once, reproduce the new main.tex byte for byte (so nothing else changed);
(3) a fresh four-pass pdflatex build: errors, warnings, bad boxes, undefined references, '??', pages, and the text of the
    fresh PDF against the text of the working-tree main.pdf (pdftotext).
Run: python3 confirm_rev1.py   (read-only on the repository; builds under /tmp)"""
import hashlib
import os
import re
import subprocess
import tempfile

PAPER = "/workspace/paper/busemann-petty-5"
REPLACEMENTS = [
    ("abstract, linear map (audit 1 R3)",
     r"With the even-dimensional form of the equation they show that at an accumulation point of crossings inside the"
     r" quadrant the support function agrees with that of the ellipsoid to order $k$,",
     r"With the even-dimensional form of the equation, after a linear map that takes the ellipsoid to the ball, they show"
     r" that at an accumulation point of crossings inside the quadrant the support function agrees with that of the ball"
     r" to order $k$,"),
    ("abstract, R^4 sentence (audit 2 fix 2)",
     r"excludes interior accumulation points near which the support function is twice continuously differentiable.",
     r"excludes interior accumulation points near which and near whose mirror images the support function is twice"
     r" continuously differentiable."),
    ("introduction (audit 2 fix 3 = audit 1 R5)",
     r"there it excludes interior accumulation points near which $h$ is twice continuously differentiable"
     r" (Proposition~\ref{prop:n4}(a))",
     r"there it excludes an interior accumulation point $a$ if $h$ is twice continuously differentiable near $a$ and"
     r" near $\frac\pi2-a$ (Proposition~\ref{prop:n4}(a))"),
    ("Remark 7.14, windows (audit 1 R2)",
     r"on the window of radius $\nu$ about $a$, then",
     r"on the windows of radius $\nu$ about $a$ and about $\frac\pi2-a$, then"),
    ("Remark 7.14, polar normal (audit 1 R1)",
     r"At the equatorial normal it inverts the Euler form",
     r"At the polar normal it inverts the Euler form"),
    ("Section 8.9, polygons (audit 2 fix 1 merged with audit 1 R7)",
     r"For $300$ random convex polygons with $6$ to $60$ vertices near the unit circle and $20$ random arcs each,",
     r"For $299$ random convex polygons near the unit circle (convex hulls of $6$ to $59$ random points, with $5$ to $37$"
     r" vertices; one further sample, whose hull did not contain the origin in its interior, was discarded) and $20$"
     r" random arcs each,"),
    ("Section 9, normalization (audit 1 R6)",
     r"would accumulate at the pole or at the equator, or at points near which,",
     r"would accumulate at the pole or at the equator, or, after the normalization $R=Z=1$, at points near which,"),
]


def md5(path):
    return hashlib.md5(open(path, "rb").read()).hexdigest()


def pdftext(path):
    return subprocess.run(["pdftotext", path, "-"], capture_output=True, text=True).stdout


def main():
    tex_path, pdf_path = os.path.join(PAPER, "main.tex"), os.path.join(PAPER, "main.pdf")
    print("main.tex md5", md5(tex_path), "(expected c1c14d99784884c5e6d1a36a5f6b6eda)")
    print("main.pdf md5", md5(pdf_path), "(expected 6709cbc4092937bf2e577fa73c372658)")
    old = subprocess.run(["git", "-C", "/workspace", "show", "db560640:paper/busemann-petty-5/main.tex"],
                         capture_output=True, text=True, check=True).stdout
    new = open(tex_path).read()
    print("audited source md5", hashlib.md5(old.encode()).hexdigest(), "(expected e6e9db53a299e2647c5aa483623dec59)")
    rebuilt = old
    for name, o, n in REPLACEMENTS:
        print(f"  {name}: Old in db560640 {old.count(o)}x, New in revision 1 {new.count(n)}x, Old left in revision 1"
              f" {new.count(o)}x")
        assert rebuilt.count(o) == 1
        rebuilt = rebuilt.replace(o, n, 1)
    print("db560640 + 7 replacements == revision 1 byte for byte:", rebuilt == new)

    d = tempfile.mkdtemp(prefix="bp5_audit2_v4_rev1_")
    with open(os.path.join(d, "main.tex"), "w") as f:
        f.write(new)
    for _ in range(4):
        subprocess.run(["pdflatex", "-interaction=nonstopmode", "-halt-on-error", "main.tex"], cwd=d,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=300)
    log = open(os.path.join(d, "main.log"), encoding="latin-1").read()
    pages = re.search(r"Output written on main\.pdf \((\d+) pages", log)
    fresh = pdftext(os.path.join(d, "main.pdf"))
    work = pdftext(pdf_path)
    print(f"fresh build in {d}: errors {len(re.findall(r'^! ', log, re.M))}, 'Warning' {len(re.findall('Warning', log))},"
          f" 'warning' lines {[l for l in log.splitlines() if 'warning' in l.lower()]},"
          f" overfull {log.count('Overfull')}, underfull {log.count('Underfull')},"
          f" 'undefined' {len(re.findall('undefined', log, re.I))}, pages {pages.group(1) if pages else 'NONE'}")
    print("'??' in fresh text:", fresh.count("??"), "; text of fresh PDF == text of working-tree main.pdf:", fresh == work,
          "; fresh PDF bytes", os.path.getsize(os.path.join(d, "main.pdf")), "working-tree bytes", os.path.getsize(pdf_path))
    flat = re.sub(r"\s+", " ", fresh)
    for probe in ("after a linear map that takes the ellipsoid to the ball", "near whose mirror images the support",
                  "excludes an interior accumulation point", "about a and about", "At the polar normal",
                  "For 299 random convex polygons", "after the normalization R = Z = 1"):
        print(f"  probe '{probe}' in fresh PDF text: {probe in flat}")


if __name__ == "__main__":
    main()
