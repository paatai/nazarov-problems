# Curated by Paata Ivanisvili
"""Rounds the multipliers of certificate.json to 4 (auxiliary) and 5 (main) significant digits, recomputes the dependent constants (floating point) and writes
certificate_short.json, which is then checked by verify_certificate.py."""
import json, numpy as np, math
from find_certificate import common, J2, B, jj
g=lambda z,n=4: float('%.*g'%(n,z)) if abs(z)>1e-7 else 0.0
up=lambda z,k: math.ceil(z*10**k)/10**k
dn=lambda z,k: math.floor(z*10**k)/10**k
out=[]
for d in json.load(open('certificate.json')):
    R1,R2=d['R1'],d['R2']; r1,x,y,X,W,a,Q,G=common(R1,R2,20001); e=dict(R1=R1,R2=R2,first=d['first'])
    al,b1,b2=[g(t) for t in d['M'][1:]]; e['M']=[up((x**4-al*y-G@[b1,b2]).max()+3e-5,5),al,b1,b2]
    al,b1,b2=[g(t) for t in d['Q'][1:]]; e['Q']=[up((Q-al*y-G@[b1,b2]).max()+2e-5,5),al,b1,b2]
    c,c0,al,b1,b2=[g(t) for t in d['V'][1:]]; e['V']=[up((y*y/25+16/225*(y-c*X-c0)**2-al*y-G@[b1,b2]).max()+2e-5,5),c,c0,al,b1,b2]
    zm=up(B*min(1,e['M'][0]/math.sqrt(2*R1))+1e-6,5); e['zm']=zm; vv,JJ=J2(zm,20000)
    if d['first']: C=up(jj(zm-1),4); e['J']=[0.0,C]; e['Jcap']=[0.0,C]
    else:
        for k in ('J','Jcap'): C=g(d[k][1],3); e[k]=[up((JJ-C*vv).max()+2e-6,5),C]
    LV=.75*math.log(e['M'][0])+e['Jcap'][0]+e['Jcap'][1]*e['V'][0]; e['Dm']=up(math.expm1(LV)+1e-6,5); e['ka']=dn(math.log1p(e['Dm'])/e['Dm']-1e-7,4)
    e['c']=[g(t,5) for t in d['c']]; e['d']=[g(t,5) for t in d['d']]; e['M0']=g(d['M0'],5); e['mu']=g(d['mu'],5); e['b']=[0.0,g(d['b'][1],5)]
    A,C=e['J']; k1,k0=e['c']; d1,d0=e['d']
    F=e['ka']*(24*W*W-24*e['Q'][0]*Q-16*(W-k1*X-k0)**2)-.75*(x**4/e['M0']-1+math.log(e['M0']))-A-C*(y*y/25+16/225*(y-d1*X-d0)**2)-e['mu']*y+G@e['b']
    ok=abs(x-1)>1e-3; e['minF']=float('%.3g'%((F[ok]/(x[ok]-1)**2).min() if d['first'] else F.min())); out.append(e); print(R1,R2,'min F' if not d['first'] else 'min F/(x-1)^2',e['minF'])
json.dump(out,open('certificate_short.json','w'),indent=0)
f=lambda z:('%.6g'%z)
with open('certificate_table.md','w') as h:
    h.write('| $[R_1,R_2]$ | $\\kappa$ | $\\bar Q$ | $A$ | $C$ | $k$ | $k_0$ | $d$ | $d_0$ | $M_0$ | $\\mu$ | $b$ | $\\min F$ |\n|'+'---|'*13+'\n')
    for e in out: h.write('| [%s, %s] | '%(e['R1'],e['R2'])+' | '.join(f(z) for z in [e['ka'],e['Q'][0],e['J'][0],e['J'][1],*e['c'],*e['d'],e['M0'],e['mu'],e['b'][1],e['minF']])+' |\n')
    h.write('\n| $[R_1,R_2]$ | $M_4$; $\\alpha,b_1,b_2$ | $\\bar Q$; $\\alpha,b_1,b_2$ | $v$; $c,c_0;\\alpha,b_1,b_2$ | $z_m$ | $A\',C\'$ | $D_m$ |\n|'+'---|'*7+'\n')
    for e in out: h.write('| [%s, %s] | '%(e['R1'],e['R2'])+' | '.join(', '.join(f(z) for z in e[k]) for k in ('M','Q','V'))+' | %s | %s | %s |\n'%(f(e['zm']),', '.join(f(z) for z in e['Jcap']),f(e['Dm'])))
