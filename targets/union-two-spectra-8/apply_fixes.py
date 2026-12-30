# Curated by Paata Ivanisvili
# Makes the corrected texts constructor_A5_v2.md and constructor_A4_v2.md from the audited ones.  Usage: python3 apply_fixes.py <folder with the audited texts> <output folder>
# The audited texts stay unchanged.  Every old text must occur exactly once.
import sys,hashlib,os
H=os.path.dirname(os.path.abspath(__file__)); S,O=sys.argv[1:3]; md=lambda b:hashlib.md5(b).hexdigest()
ns={}
for f in ('fixes_A5.py','fixes_A4.py'): exec(open(os.path.join(H,f),encoding='utf-8').read(),ns)
for name,L in (('constructor_A5',ns['A5']+ns['M']),('constructor_A4',ns['A4'])):
    b=open(os.path.join(S,name+'.md'),'rb').read(); t=b.decode('utf-8'); k=0
    for n,o,w in L:
        assert t.count(o)==1,(name,n,t.count(o)); t=t.replace(o,w); k+=1
    if name=='constructor_A5':
        i=t.index(ns['i']); j=t.index(ns['j'],i)+len(ns['j']); t=t[:i]+ns['P4']+t[j:]; k+=1
    head='Curated by Paata Ivanisvili\n'; assert t.startswith(head)
    t=head+'\n*(Version 2, 30 December 2026: `'+name+'.md`, md5 '+md(b)+', with the corrections of the hostile audit `audit_hostile_A5_A4.md`. The audited version is kept unchanged.)*\n'+t[len(head):]
    open(os.path.join(O,name+'_v2.md'),'w',encoding='utf-8').write(t); print(name,md(b),k,'changes ->',md(t.encode('utf-8')))
