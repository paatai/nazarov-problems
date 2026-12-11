# Audit 2 (paper v9, revision 2): markers in the statements and proofs of the results that
# Section 16 lists as used (start of Section 16).
import re

TEX = '/workspace/paper/reflectionless-products/main.tex'
lines = open(TEX, encoding='utf-8').read().split('\n')
MARK = re.compile(r'\\(onepass|newinpaper|numerical)\b|\\textdagger')
ENV = r'(lemma|theorem|corollary|proposition)'
LABELS = ['lem:local', 'lem:periodic', 'lem:potential', 'lem:periodiccrit', 'lem:rearr', 'lem:nomerge',
          'lem:countable', 'cor:periodic', 'prop:minrefl', 'thm:IPs', 'thm:ND']


def block(start, begin_pat, end_pat):
    """Lines [s, e] of the environment that contains line `start` (0-based)."""
    s = start
    while not re.search(begin_pat, lines[s]):
        s -= 1
    e = start
    while not re.search(end_pat, lines[e]):
        e += 1
    return s, e


def report(kind, s, e):
    found = []
    for i in range(s, e + 1):
        for m in MARK.finditer(lines[i]):
            if i == 0:
                continue
            ctx = lines[i][max(0, m.start() - 70):m.end() + 70].replace('\n', ' ')
            found.append(f"      line {i + 1}: \\{m.group(1) or 'textdagger'}: ...{ctx}...")
    print(f"   {kind} lines {s + 1}-{e + 1}: {len(found)} marker(s)")
    for f in found:
        print(f)


for lab in LABELS:
    li = next(i for i, l in enumerate(lines) if '\\label{' + lab + '}' in l)
    s, e = block(li, r'\\begin\{' + ENV + r'\}', r'\\end\{' + ENV + r'\}')
    print(f"== {lab}")
    report('statement', s, e)
    # proof: an explicit [Proof of ...ref{lab}...] proof, else the proof right after the statement
    explicit = [i for i, l in enumerate(lines) if re.search(r'\\begin\{proof\}\[[^\]]*\\ref\{' + re.escape(lab) + r'\}', l)]
    if explicit:
        for p in explicit:
            ps, pe = block(p, r'\\begin\{proof\}', r'\\end\{proof\}')
            report('proof (explicit)', ps, pe)
    else:
        j = e + 1
        while j < len(lines) and lines[j].strip() == '':
            j += 1
        if lines[j].startswith('\\begin{proof}'):
            ps, pe = block(j, r'\\begin\{proof\}', r'\\end\{proof\}')
            report('proof', ps, pe)
        else:
            print(f"   no proof right after the statement (next line {j + 1}: {lines[j][:80]!r})")
