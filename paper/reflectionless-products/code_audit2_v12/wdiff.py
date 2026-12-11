import difflib, subprocess, sys
old = subprocess.run(['git', 'show', '21a17d1f:paper/reflectionless-products/main.tex'], capture_output=True, text=True, cwd='/workspace').stdout.splitlines()
new = open('/workspace/paper/reflectionless-products/main.tex').read().splitlines()
sm = difflib.SequenceMatcher(None, old, new, autojunk=False)
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag == 'equal':
        continue
    if j2 - j1 > 100:
        print(f'=== {tag} old {i1+1}-{i2} new {j1+1}-{j2}: large insert (Section 19), skipped; first new line: {new[j1][:120]}')
        continue
    print(f'=== {tag} old {i1+1}-{i2} new {j1+1}-{j2}')
    a = ' '.join(old[i1:i2]).split(' ')
    b = ' '.join(new[j1:j2]).split(' ')
    s2 = difflib.SequenceMatcher(None, a, b, autojunk=False)
    for t, a1, a2, b1, b2 in s2.get_opcodes():
        if t == 'equal':
            continue
        ctx = ' '.join(a[max(0, a1-6):a1])
        print(f'  ...{ctx[-80:]} || -[{" ".join(a[a1:a2])}] +[{" ".join(b[b1:b2])}]')
