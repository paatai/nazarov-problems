import difflib,sys
a=open('/tmp/v12_main_a2.tex').read().split('\n'); b=open('/workspace/paper/reflectionless-products/main.tex').read().split('\n')
sm=difflib.SequenceMatcher(None,a,b,autojunk=False)
for tag,i1,i2,j1,j2 in sm.get_opcodes():
    if tag=='equal': continue
    if j1>=3945 and j2<=4173 and tag=='insert': print('[Section 20 insert %d-%d]'%(j1+1,j2)); continue
    A=' '.join(a[i1:i2]).split(' '); B=' '.join(b[j1:j2]).split(' ')
    s=difflib.SequenceMatcher(None,A,B,autojunk=False)
    print('=== v12 %d-%d -> v13 %d-%d'%(i1+1,i2,j1+1,j2))
    for t,x1,x2,y1,y2 in s.get_opcodes():
        if t!='equal': print('  -[%s]\n  +[%s]'%(' '.join(A[x1:x2]),' '.join(B[y1:y2])))
