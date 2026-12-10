"""Paper audit 1 (version 4): check the Old/New pairs of AUDIT_paper_1_v4.md.

For each pair, Old occurs exactly once in main.tex, and still exactly once after the earlier pairs
have been applied. Then three copies are built in fresh temporary directories with four pdflatex
passes each: (a) main.tex as is, (b) with the required fixes, (c) with the required and optional
fixes. For each build it reports errors, warnings, overfull/underfull boxes, undefined references,
'??' in the extracted text, the page count, and whether the new wording reaches the PDF text.
main.tex itself is only read.
"""
import hashlib
import os
import re
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
TEX = os.path.normpath(os.path.join(HERE, '..', 'main.tex'))
EXPECTED_MD5 = 'e6e9db53a299e2647c5aa483623dec59'

REQUIRED = [
    ("R1 Remark 7.14: resolvents are used at the polar normal",
     r"At the equatorial normal it inverts the Euler form through the resolvents",
     r"At the polar normal it inverts the Euler form through the resolvents",
     "At the polar normal it inverts"),
    ("R2 Remark 7.14: F(nu) is taken over both windows",
     r"if $F(\nu)$ is the supremum of $|h^{(k)}|$ on the window of radius $\nu$ about $a$,",
     r"if $F(\nu)$ is the supremum of $|h^{(k)}|$ on the windows of radius $\nu$ about $a$ and about $\frac\pi2-a$,",
     "on the windows of radius"),
    ("R3 abstract: the mirror symmetry holds after the normalization",
     r"With the even-dimensional form of the equation they show that at an accumulation point of crossings inside the quadrant the support function agrees with that of the ellipsoid to order $k$, both there and at the mirror image in the bisector of the quadrant,",
     r"With the even-dimensional form of the equation, after a linear map that takes the ellipsoid to the ball, they show that at an accumulation point of crossings inside the quadrant the support function agrees with that of the ball to order $k$, both there and at the mirror image in the bisector of the quadrant,",
     "after a linear map that takes the ellipsoid to the ball"),
    ("R4 abstract: n=4 statement needs C^2 near the mirror point too",
     r"In $\R^4$ the same argument excludes interior accumulation points near which the support function is twice continuously differentiable.",
     r"In $\R^4$ the same argument excludes interior accumulation points if the support function is twice continuously differentiable inside the quadrant.",
     "twice continuously differentiable inside the quadrant"),
    ("R5 introduction: same as R4",
     r"there it excludes interior accumulation points near which $h$ is twice continuously differentiable (Proposition~\ref{prop:n4}(a))",
     r"there it excludes an interior accumulation point $a$ if $h$ is twice continuously differentiable near $a$ and near $\frac\pi2-a$ (Proposition~\ref{prop:n4}(a))",
     "excludes an interior accumulation point"),
    ("R6 Section 9: mirror images after the normalization",
     r"or at points near which, or near whose mirror images, $h$ is not twice continuously differentiable;",
     r"or, after the normalization $R=Z=1$, at points near which, or near whose mirror images, $h$ is not twice continuously differentiable;",
     "after the normalization"),
    ("R7 Section 8.9: 299 polygons (300 x 20 is not 5980)",
     r"For $300$ random convex polygons with $6$ to $60$ vertices near the unit circle and $20$ random arcs each,",
     r"For $299$ random convex polygons near the unit circle (convex hulls of $6$ to $59$ random points; one further sample, whose hull did not contain the origin in its interior, was discarded) and $20$ random arcs each,",
     "one further sample"),
]

OPTIONAL = [
    ("O1 Section 8.9: the grid values are floating point",
     r"with $h$ and $\rho$ exact at $2\times10^5$ equally spaced directions,",
     r"with $h$ and $\rho$ computed from closed forms in double precision at $2\times10^5$ equally spaced directions,",
     "double precision"),
    ("O2 Remark 7.2(2): the disc argument is the hostile audit's shorter proof",
     r"near such a point $M$ contains the part of the disc of radius $|x|$ about $0$, so that $h_M(x/|x|)=|x|<1$.",
     r"then $h_M(x/|x|)=|x|<1$, which the write-up shows through the tangent cone of $M$ at $x$, and the hostile audit, more briefly, by noting that near $x$ the body $M$ contains the part of the disc of radius $|x|$ about $0$.",
     "through the tangent cone"),
]


def apply(text, pairs, report):
    ok = True
    for label, old, new, _ in pairs:
        c0 = ORIG.count(old)
        c1 = text.count(old)
        report.append(f"  {label}: Old occurs {c0}x in main.tex, {c1}x in the partly fixed copy")
        if c0 != 1 or c1 != 1:
            ok = False
            continue
        text = text.replace(old, new)
    return text, ok


def build(text, tag, keys):
    d = tempfile.mkdtemp(prefix=f'audit1v4_{tag}_')
    with open(os.path.join(d, 'main.tex'), 'w', encoding='utf-8') as f:
        f.write(text)
    rcs = []
    for _ in range(4):
        p = subprocess.run(['pdflatex', '-interaction=nonstopmode', '-halt-on-error', 'main.tex'],
                           cwd=d, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=900)
        rcs.append(p.returncode)
    with open(os.path.join(d, 'main.log'), encoding='latin-1') as f:
        lines = f.read().splitlines()
    errors = [l for l in lines if l.startswith('!')]
    warnings = [l for l in lines if 'warning' in l.lower()]
    real_warnings = [l for l in warnings if not l.startswith('Package: infwarerr')]
    overfull = [l for l in lines if l.startswith('Overfull')]
    underfull = [l for l in lines if l.startswith('Underfull')]
    undef = [l for l in lines if re.search(r'(Reference|Citation).*undefined|undefined references', l)]
    rerun = [l for l in lines if re.search(r'Rerun to get|may have changed|has changed', l)]
    subprocess.run(['pdftotext', 'main.pdf', 'main.txt'], cwd=d, check=True)
    with open(os.path.join(d, 'main.txt'), encoding='utf-8', errors='replace') as f:
        txt = f.read()
    flat = re.sub(r'-\n', '', txt)
    flat = re.sub(r'\s+', ' ', flat)
    info = subprocess.run(['pdfinfo', 'main.pdf'], cwd=d, capture_output=True, text=True).stdout
    pages = re.search(r'Pages:\s+(\d+)', info).group(1)
    author = re.search(r'Author:\s*(.*)', info)
    title = re.search(r'Title:\s*(.*)', info)
    out = [f"build {tag} in {d}",
           f"  pdflatex return codes {rcs}; pages {pages}",
           f"  pdfinfo title: {title.group(1).strip() if title else ''}",
           f"  pdfinfo author: {author.group(1).strip() if author else ''}",
           f"  errors {len(errors)}; log lines containing 'warning' {len(warnings)} "
           f"(other than the infwarerr package banner: {len(real_warnings)}); "
           f"overfull {len(overfull)}; underfull {len(underfull)}; undefined refs {len(undef)}; "
           f"rerun requests {len(rerun)}; '??' in text {txt.count('??')}"]
    for k in keys:
        out.append(f"  new wording in PDF text: {k!r}: {'yes' if k in flat else 'NO'}")
    clean = (all(r == 0 for r in rcs) and not errors and not real_warnings and not overfull
             and not underfull and not undef and not rerun and txt.count('??') == 0)
    out.append(f"  clean: {clean}")
    return out, clean


with open(TEX, encoding='utf-8') as f:
    ORIG = f.read()
md5 = hashlib.md5(ORIG.encode('utf-8')).hexdigest()
report = [f"main.tex md5 {md5} (expected {EXPECTED_MD5}): {'match' if md5 == EXPECTED_MD5 else 'MISMATCH'}"]

report.append("required fixes:")
fixed, ok_req = apply(ORIG, REQUIRED, report)
report.append("optional fixes (applied on top of the required ones):")
fixed_all, ok_opt = apply(fixed, OPTIONAL, report)
report.append(f"all Old strings unique and non-overlapping: {ok_req and ok_opt}")

clean_all = True
for tag, text, keys in [('original', ORIG, []),
                        ('required', fixed, [p[3] for p in REQUIRED]),
                        ('required_optional', fixed_all, [p[3] for p in REQUIRED + OPTIONAL])]:
    lines, clean = build(text, tag, keys)
    report.extend(lines)
    clean_all &= clean

report.append(f"RESULT: uniqueness {'OK' if ok_req and ok_opt else 'FAIL'}; builds {'clean' if clean_all else 'NOT clean'}")
print("\n".join(report))
sys.exit(0 if (ok_req and ok_opt and clean_all and md5 == EXPECTED_MD5) else 1)
