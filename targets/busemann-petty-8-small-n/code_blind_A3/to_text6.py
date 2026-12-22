# Curated by Paata Ivanisvili
"""Writes certificate6.json as plain text in the order in which verify6.cpp reads it (decimal numbers are copied exactly).
usage: python3 to_text6.py certificate6.json > cert6.txt"""
import json,sys
z=json.load(open(sys.argv[1]),parse_float=str,parse_int=str); o=[]; w=lambda *a:o.extend(str(v) for v in a); S,C,K=z['strips'],z['cells'],z['K']; P=['1','3','4','6','8','12','20']
w(len(S),len(C),len(K['1']))
for p in P:
    for a in K[p]: w(*a)
for s in S: w(s['l1'],s['l2'],*s['lo'],*s['hi'],*s['ki'])
for r in C:
    w(r['kind'],r['l1'],r['l2'],r['N1'],r['N2'],*r['ki'])
    if r['kind']=='empty': w(*r['E']); continue
    if r['kind']=='cell': w(r['Nh'],*r['g'],r['w0'],r['hh'],*r['F'],*r['b'],*r['cu'],*r['cd'])
    else: w(r['C'],r['k'],r['t0'],*r['cd'])
    w(len(r['z']),*r['z'],*r['gl'],r['x1'],r['ep'],*r['cX'],r['x2'],r['dd'],r['ey'],*r['cY'],len(r['lev']))
    for x,m,c in zip(r['lev'],r['om'],r['cM']): w(x,m,*c)
print('\n'.join(o))
