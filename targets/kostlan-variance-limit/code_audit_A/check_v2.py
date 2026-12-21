"""Version-2 checks for constructor_A.md (evidence for the confirmation section of audit_hostile_A.md).

1. The five LaTeX blocks quoted in section 13 of version 2 are compared byte for byte with the
   stated line ranges of the N094 sheet at the recorded commit.
2. Every labelled statement (bold label, up to the proof or remark) of version 1 is compared with
   the statement of the same label in version 2.

Usage: python3 check_v2.py V1 V2 SHEET OUTFILE
"""
import json
import re
import sys

RANGES = {'a': (163, 173), 'b': (157, 161), 'c': (244, 256), 'd': (308, 314), 'e': (317, 328)}

LABEL = re.compile(r'^\*\*((?:Theorem|Corollary|Proposition|Lemma|Definition)\s+[^*]*?)\*\*')
STOP = re.compile(r'^(\*Proof|\*Remark|\*Measurability|\*Second proof|\*Consequence|#|---|\*\*(?:Theorem|Corollary|Proposition|Lemma|Definition|BF Palm|Sphere Palm|9\.|Setting))')


def section13_blocks(lines):
    start = next(i for i, l in enumerate(lines) if l.startswith('## 13.'))
    end = next(i for i, l in enumerate(lines) if l.startswith('## 14.'))
    blocks, cur, inside = [], [], False
    for l in lines[start:end]:
        if l.startswith('```latex'):
            inside, cur = True, []
        elif l.startswith('```') and inside:
            inside = False
            blocks.append(cur)
        elif inside:
            cur.append(l)
    return blocks


def statements(lines):
    out = {}
    i = 0
    while i < len(lines):
        m = LABEL.match(lines[i])
        if m:
            key = re.sub(r'\s*\(.*$', '', m.group(1)).rstrip('.').strip()
            body = [lines[i]]
            j = i + 1
            while j < len(lines) and not STOP.match(lines[j]):
                body.append(lines[j])
                j += 1
            while body and not body[-1].strip():
                body.pop()
            out.setdefault(key, '\n'.join(body))
            i = j
        else:
            i += 1
    return out


def main(v1, v2, sheet, outfile):
    L1 = open(v1, encoding='utf-8').read().split('\n')
    L2 = open(v2, encoding='utf-8').read().split('\n')
    S = open(sheet, encoding='utf-8').read().split('\n')
    res = {'section13': {}, 'statements': {}}
    blocks = section13_blocks(L2)
    res['section13']['n_blocks'] = len(blocks)
    for (name, (a, b)), blk in zip(sorted(RANGES.items(), key=lambda kv: 'abcde'.index(kv[0])), blocks):
        res['section13'][name] = {'lines': [a, b], 'identical': blk == S[a - 1:b], 'n_lines': len(blk)}
    s1, s2 = statements(L1), statements(L2)
    res['statements']['n_v1'] = len(s1)
    res['statements']['n_v2'] = len(s2)
    res['statements']['only_in_v1'] = sorted(set(s1) - set(s2))
    res['statements']['only_in_v2'] = sorted(set(s2) - set(s1))
    res['statements']['changed'] = sorted(k for k in s1 if k in s2 and s1[k] != s2[k])
    res['statements']['labels'] = sorted(s1)
    with open(outfile, 'w', encoding='utf-8') as fh:
        json.dump(res, fh, indent=1)
    print(json.dumps(res, indent=1))


if __name__ == '__main__':
    main(*sys.argv[1:5])
