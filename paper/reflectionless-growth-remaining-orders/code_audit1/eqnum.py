# Curated by Paata Ivanisvili
import re,sys
t=open(sys.argv[1]).read()
t='\n'.join(re.sub(r'(?<!\\)%.*','',l) for l in t.split('\n'))
sec=0; eq=0; out=[]
pat=re.compile(r'\\section\{|\\begin\{(equation|gather|align|multline)\}(.*?)\\end\{\1\}',re.S)
for m in pat.finditer(t):
    if m.group(0).startswith('\\section'): sec+=1; eq=0; continue
    env,body=m.group(1),m.group(2)
    if env in('equation','multline'):
        eq+=1; lab=re.findall(r'\\label\{([^}]*)\}',body); out.append((lab[0] if lab else '-', '%d.%d'%(sec,eq)))
    else:
        depth=0; cur=''; rows=[]
        i=0
        while i<len(body):
            if body.startswith('\\begin{',i): depth+=1
            if body.startswith('\\end{',i): depth-=1
            if body.startswith('\\\\',i) and depth==0: rows.append(cur); cur=''; i+=2; continue
            cur+=body[i]; i+=1
        if cur.strip(): rows.append(cur)
        for r in rows:
            if re.search(r'\\notag|\\nonumber',r): continue
            eq+=1; lab=re.findall(r'\\label\{([^}]*)\}',r); out.append((lab[0] if lab else '-', '%d.%d'%(sec,eq)))
for l,n in out: print(n,l,end=' | ')
print()
