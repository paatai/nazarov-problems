import subprocess, difflib, re, sys
old = subprocess.run(['git','show','b99f5342:paper/reflectionless-products/main.tex'],capture_output=True,text=True,cwd='/workspace').stdout.split('\n')
new = subprocess.run(['git','show','24864869:paper/reflectionless-products/main.tex'],capture_output=True,text=True,cwd='/workspace').stdout.split('\n')
sm = difflib.SequenceMatcher(None, old, new, autojunk=False)
for tag,i1,i2,j1,j2 in sm.get_opcodes():
    if tag=='equal': continue
    if tag=='insert' and (j2-j1)>20:
        print(f'== INSERT new lines {j1+1}-{j2} ({j2-j1} lines) [new section]'); continue
    print(f'== {tag} old {i1+1}-{i2} new {j1+1}-{j2}')
    a=' '.join(old[i1:i2]).split(' '); b=' '.join(new[j1:j2]).split(' ')
    s2=difflib.SequenceMatcher(None,a,b,autojunk=False)
    for t,a1,a2,b1,b2 in s2.get_opcodes():
        if t=='equal': continue
        ctx=' '.join(a[max(0,a1-6):a1])
        print(f'  [{t}] ...{ctx[-80:]} | OLD: {" ".join(a[a1:a2])[:600]} | NEW: {" ".join(b[b1:b2])[:1500]}')
