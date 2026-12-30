# Curated by Paata Ivanisvili
"""Reads the pairs (old text, new text) from Section 6 of AUDIT_paper_3.md and applies them to a copy.

usage: python3 apply_fixes.py main.tex output.tex [numbers of the fixes, for example 1 2 3]
Without numbers all fixes are applied.  main.tex is not changed.  Every old text must occur exactly once.
"""
import os
import re
import sys

src, dst = sys.argv[1], sys.argv[2]
want = set(sys.argv[3:])
assert os.path.abspath(src) != os.path.abspath(dst)
rep = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'AUDIT_paper_3.md'), encoding='utf-8').read()
rep = rep[rep.index('\n## 6. '):rep.index('\n## 7. ')]
tex = open(src, encoding='utf-8').read()
total = 0
for part in re.split(r'\n(?=### Fix )', rep)[1:]:
    num = re.match(r'### Fix (\d+)', part).group(1)
    blocks = re.findall(r'```latex\n(.*?)\n```', part, flags=re.S)
    assert len(blocks) % 2 == 0 and blocks, 'Fix %s: odd number of blocks' % num
    if want and num not in want:
        continue
    for old, new in zip(blocks[::2], blocks[1::2]):
        n = tex.count(old)
        assert n == 1, 'Fix %s: the old text occurs %d times: %s' % (num, n, old[:80])
        tex = tex.replace(old, new)
        total += 1
    print('Fix %-2s: %d replacement(s), each old text found exactly once' % (num, len(blocks) // 2))
open(dst, 'w', encoding='utf-8').write(tex)
print('total: %d replacements' % total)
