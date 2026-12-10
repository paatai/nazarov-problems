"""Paper audit 1 (version 5): check the Old/New pairs of AUDIT_paper_1_v5.md.

For each pair, Old occurs exactly once in main.tex, and still exactly once after the earlier pairs
have been applied. Then three copies are built in fresh temporary directories with four pdflatex
passes each: (a) main.tex as is, (b) with the required fixes, (c) with the required and optional
fixes. For each build it reports errors, warnings, overfull/underfull boxes, undefined references,
rerun requests, '??' in the extracted text, the page count, and whether the new wording reaches the
PDF text. It also checks the formalities of main.tex. main.tex itself is only read.
"""
import hashlib
import os
import re
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
TEX = os.path.normpath(os.path.join(HERE, '..', 'main.tex'))
EXPECTED_MD5 = '2f9adb5f0206ed7afa21ea501c9e490f'
# The acknowledgment sentence prescribed by targets/ROLES.md, identified by its md5 so that its
# wording is not repeated outside the paper.
ACK_MD5 = '0084edea2352a0044a70c8f461a3b4b6'

REQUIRED = [
    ("R1 credits (version 5): the proof of Lemma G2 is the blind reconstruction's",
     r"We adopt from it this formula, Lemma~\ref{lem:mono}(b) with its proof, and its proof of Theorem~\ref{thm:n4ends}, which bounds the angle between a normal near the equatorial normal and its support point by Lemma~\ref{lem:n4est}(a); the proofs of Lemmas~\ref{lem:G1}, \ref{lem:G2} and~\ref{lem:n4est} and of Theorem~\ref{thm:n4interior} follow the write-up,",
     r"We adopt from it this formula, Lemma~\ref{lem:mono}(b) with its proof, its proof of Lemma~\ref{lem:G2}, in which Lemma~\ref{lem:G1}(b) replaces a mean value inequality for one-sided derivatives, and its proof of Theorem~\ref{thm:n4ends}, which bounds the angle between a normal near the equatorial normal and its support point by Lemma~\ref{lem:n4est}(a); the proofs of Lemmas~\ref{lem:G1} and~\ref{lem:n4est} and of Theorem~\ref{thm:n4interior} follow the write-up,",
     "replaces a mean value inequality for one-sided derivatives"),
    ("R2 dependency list for n=4: Theorem 6.x (crossings) also uses Lemma intform",
     r"Theorem~\ref{thm:crossings} for $k=1$, through Lemmas~\ref{lem:normals}, \ref{lem:crossing}, \ref{lem:quadrant} and~\ref{lem:rolle}",
     r"Theorem~\ref{thm:crossings} for $k=1$, through Lemmas~\ref{lem:normals}, \ref{lem:crossing}, \ref{lem:quadrant}, \ref{lem:intform} and~\ref{lem:rolle}",
     None),
    ("R3 credits (version 5): the hostile report does not record a rerun of the write-up's script",
     r"the side used by every ingredient of the proof of Theorem~\ref{thm:n4interior}, reran the script of the write-up, and tested",
     r"the side used by every ingredient of the proof of Theorem~\ref{thm:n4interior}, checked the numerics of the write-up, and tested",
     "checked the numerics of the write-up"),
]

OPTIONAL = [
    ("O1 credits (version 5): the write-up also states the exact formula of Lemma G1(a)",
     r"and found the exact formula of Lemma~\ref{lem:G1}(a) for the one-sided derivatives.",
     r"and found the exact formula of Lemma~\ref{lem:G1}(a) for the one-sided derivatives, which the write-up also states, through the maximum and the minimum of $\tan(\beta-\psi)$ over $B(\psi)$.",
     "which the write-up also states"),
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
    d = tempfile.mkdtemp(prefix=f'audit1v5_{tag}_')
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
           f"rerun requests {len(rerun)}; '??' in text {txt.count('??')}",
           f"  acknowledgment sentence in PDF text: {flat.count(ACK)}x"]
    for k in keys:
        out.append(f"  new wording in PDF text: {k!r}: {'yes' if k in flat else 'NO'}")
    clean = (all(r == 0 for r in rcs) and not errors and not real_warnings and not overfull
             and not underfull and not undef and not rerun and txt.count('??') == 0
             and all(k in flat for k in keys))
    out.append(f"  clean: {clean}")
    return out, clean


with open(TEX, encoding='utf-8') as f:
    ORIG = f.read()
md5 = hashlib.md5(ORIG.encode('utf-8')).hexdigest()
_ack_lines = ORIG.split('\\subsection*{Acknowledgments}', 1)[1].strip().splitlines()
ACK = _ack_lines[0].strip() if _ack_lines else ''
ACK_OK = hashlib.md5(ACK.encode('utf-8')).hexdigest() == ACK_MD5
report = [f"main.tex md5 {md5} (expected {EXPECTED_MD5}): {'match' if md5 == EXPECTED_MD5 else 'MISMATCH'}"]

form = [
    ("author line", ORIG.count(r"\author{\NoCaseChange{Curated by Paata Ivanisvili}}") == 1),
    ("pdfauthor", ORIG.count(r"pdfauthor={Curated by Paata Ivanisvili}") == 1),
    ("acknowledgment sentence (by md5) after \\subsection*{Acknowledgments}", ACK_OK),
    ("acknowledgment sentence exactly once in main.tex", ACK_OK and ORIG.count(ACK) == 1),
    ("no URL, \\url, \\href, e-mail, \\thanks, \\address",
     not re.search(r'https?://|www\.|\\url|\\href|\\thanks|\\address|\\email|[A-Za-z0-9._-]+@[A-Za-z0-9-]+\.', ORIG)),
]
report.append("formalities: " + "; ".join(f"{k}: {'OK' if v else 'FAIL'}" for k, v in form))
ok_form = all(v for _, v in form)

report.append("required fixes:")
fixed, ok_req = apply(ORIG, REQUIRED, report)
report.append("optional fixes (applied on top of the required ones):")
fixed_all, ok_opt = apply(fixed, OPTIONAL, report)
report.append(f"all Old strings unique and non-overlapping: {ok_req and ok_opt}")

clean_all = True
for tag, text, keys in [('original', ORIG, []),
                        ('required', fixed, [p[3] for p in REQUIRED if p[3]]),
                        ('required_optional', fixed_all, [p[3] for p in REQUIRED + OPTIONAL if p[3]])]:
    lines, clean = build(text, tag, keys)
    report.extend(lines)
    clean_all &= clean

ok = ok_req and ok_opt and clean_all and ok_form and md5 == EXPECTED_MD5
report.append(f"RESULT: uniqueness {'OK' if ok_req and ok_opt else 'FAIL'}; "
              f"formalities {'OK' if ok_form else 'FAIL'}; builds {'clean' if clean_all else 'NOT clean'}")
print("\n".join(report))
sys.exit(0 if ok else 1)
