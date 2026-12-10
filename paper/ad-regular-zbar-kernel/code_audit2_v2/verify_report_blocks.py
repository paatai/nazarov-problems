#!/usr/bin/env python3
"""Check that every OLD block in AUDIT_paper_2_v2.md occurs exactly once in main.tex and
that every OLD/NEW pair in the report is one of the pairs tested by check_fixes.py."""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import check_fixes  # noqa: E402

tex = open(os.path.join(HERE, '..', 'main.tex'), encoding='utf-8').read()
rep = open(os.path.join(HERE, '..', 'AUDIT_paper_2_v2.md'), encoding='utf-8').read()
pairs = re.findall(r'OLD:\n```latex\n(.*?)\n```\nNEW:\n```latex\n(.*?)\n```', rep, re.S)
tested = {(o, n) for _, o, n in check_fixes.FIXES + check_fixes.OPTIONAL}
lines = []
for i, (o, n) in enumerate(pairs, 1):
    lines.append(f'pair {i}: OLD count in main.tex = {tex.count(o)}; identical to a tested pair: {(o, n) in tested}')
lines.append(f'{len(pairs)} OLD/NEW pairs found in the report')
open(os.path.join(HERE, 'verify_report_blocks.txt'), 'w').write('\n'.join(lines) + '\n')
print('\n'.join(lines))
