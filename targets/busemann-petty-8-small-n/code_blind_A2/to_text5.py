# Curated by Paata Ivanisvili
"""Writes certificate5.json as plain text (decimal numbers) in the order in which verify5.cpp reads it."""
import json,sys
z=json.load(open(sys.argv[1] if len(sys.argv)>1 else 'certificate5.json')); S,Cc=z['strips'],z['cells']; r=repr
print(len(S),len(Cc))
for s in S: print(r(float(s['l1'])),r(float(s['l2'])),0 if s['lo'] is None else 1,*[r(float(v)) for v in (s['lo'] or [0,0,0,0])],*[r(float(v)) for v in s['hi']])
for c in Cc:
    h=[c['kind'],r(float(c['l1'])),r(float(c['l2'])),r(float(c['N1'])),r(float(c['N2'])),r(float(c['ra'])),1 if c['rb'] else 0,r(float(c['rb'] or 0))]
    if c['kind']=='empty': d=c['E']
    elif c['kind']=='cell': d=[c['Nh'],*c['g'],c['w0'],c['hh'],*c['Q'],*c['P'],*c['F']]
    else: d=[c['Cs'],*c['Q'],*c['F']]
    print(*h,*[r(float(v)) for v in d])
