# Curated by Paata Ivanisvili
import re,sys,collections
t=open(sys.argv[1]).read()
body='\n'.join(re.sub(r'(?<!\\)%.*','',l) for l in t.split('\n'))
lab=re.findall(r'\\label\{([^}]*)\}',body)
ref=set(re.findall(r'\\(?:eq)?ref\{([^}]*)\}',body))
bib=re.findall(r'\\bibitem\{([^}]*)\}',body)
cit=set(k.strip() for c in re.findall(r'\\cite(?:\[[^\]]*\])?\{([^}]*)\}',body) for k in c.split(','))
print('labels',len(lab),'dup',[k for k,v in collections.Counter(lab).items() if v>1])
print('undefined refs',sorted(ref-set(lab)))
print('unused labels',sorted(set(lab)-ref))
print('undefined cites',sorted(cit-set(bib)),'unused bib',sorted(set(bib)-cit))
mac=re.findall(r'\\newcommand\{\\(\w+)\}|\\DeclareMathOperator\{\\(\w+)\}',body)
for a,b in mac:
    n=a or b
    c=len(re.findall(r'\\'+n+r'(?![A-Za-z])',body))-1
    if c==0: print('unused macro',n)
