# Curated by Paata Ivanisvili
"""Claim F: e_A(x)/n(x) per site for A=(2-y)^4, x_j=eta*(shape)(mu j), at the critical scaling eta=c mu^2."""
import mpmath as mp
from t2 import energy
from hA import poly_from_factors
mp.mp.dps=50
A=poly_from_factors([[2,-1]]*4)
def fourth(x):
    n=len(x); d=[x[j] for j in range(n)]
    for _ in range(4): d=[d[(j+1)%n]-d[j] for j in range(n)]
    return mp.fsum(v*v for v in d)
def test(shape,N,c):
    mu=mp.pi/N; eta=c*mu**2
    x=[eta*shape(mu*j) for j in range(2*N)]
    e=energy(x,A)*N
    n=fourth(x)+mp.fsum(abs(v)**6 for v in x)
    return e/n
shapes={'cos':lambda s: mp.cos(s),'1+cos':lambda s:1+mp.cos(s),'-1-cos':lambda s:-1-mp.cos(s),'cos+cos2':lambda s:mp.cos(s)+mp.cos(2*s),'alt pi: cos +(-1)^j c.':None}
for name,sh in shapes.items():
    if sh is None: continue
    row=[]
    for c in ['0.1','0.5','1','2','3','4','6','10','30']:
        row.append(mp.nstr(test(sh,60,mp.mpf(c)),4))
    print(name,row)
