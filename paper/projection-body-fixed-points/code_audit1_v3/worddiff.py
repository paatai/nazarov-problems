"""Word-level diff of the changed lines between version 2 and version 3 of main.tex."""
import difflib, sys
v2 = open('/tmp/a1v3/main_v2.tex').read().split('\n')
v3 = open('/workspace/paper/projection-body-fixed-points/main.tex').read().split('\n')
sm = difflib.SequenceMatcher(a=v2, b=v3, autojunk=False)
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag == 'equal':
        continue
    print(f"=== {tag} v2 {i1+1}-{i2} -> v3 {j1+1}-{j2}")
    if tag == 'replace' and (i2 - i1) == (j2 - j1):
        for a, b in zip(v2[i1:i2], v3[j1:j2]):
            wa, wb = a.split(' '), b.split(' ')
            s2 = difflib.SequenceMatcher(a=wa, b=wb, autojunk=False)
            for t, a1, a2, b1, b2 in s2.get_opcodes():
                if t != 'equal':
                    print(f"  [{t}] OLD: {' '.join(wa[a1:a2])}\n         NEW: {' '.join(wb[b1:b2])}")
    else:
        if (j2 - j1) < 15:
            for b in v3[j1:j2]:
                print("  +", b[:3000])
        else:
            print(f"  (block of {j2-j1} new lines)")
        for a in v2[i1:i2]:
            print("  -", a[:3000])
