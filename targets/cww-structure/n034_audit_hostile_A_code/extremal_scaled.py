# Curated by Paata Ivanisvili
"""Audit: extremal splittings for the level 3 arcs of zone 2 (tau too small for the unscaled test): scaled defect E/(c phi(root3) T^5) = V(a)+V(b)-2V(m)-2psih, all points in the gap zone [r_2,q_3] and the integer arcs next to it."""
import numpy as np
from cand2 import *
C=Cand(3,8); i=2; z=C.zones[i]; T=z['T']; th=z['th']; N=z['N']; f=z['f']; br=z['br']
arcs={i+k/N:(th[k-1][1],th[k][0]) for k in range(1,N)}; arcs[2.0]=(th[0][0],1.01); arcs[3.0]=(0.25,th[-1][1])     # theta-intervals (left,right reversed)
L=C.leftf(i)
from scipy.optimize import brentq
def V(t):
    if t<0.2425 or t>1.0045: return np.inf
    if t>=th[0][0]: l=brentq(lambda l:float(L(l)[0])-t,0.03,0.6); return float(L(l)[1])
    if t<=th[-1][1]: l=brentq(lambda l:float(f[N](l)[0])-t,0.0061,0.1079); return float(f[N](l)[1])
    return C.V(i,t)[0]
def defect(tm,ta):
    tb=2*tm-ta
    for _ in range(60): tb-= (float(TMh(T,ta,tb))-tm)/0.5
    p=float(psih(T,np.array([ta]),np.array([tb]))[0]); return (V(ta)+V(tb)-2*V(tm)-2*p)/(2*p),tb
def lab(t):
    for s,(a,b) in arcs.items():
        if s*8==int(s*8) and min(a,b)-1e-9<=t<=max(a,b)+1e-9: return s
for s in (2.125,2.375,2.625,2.875,2.25,2.5,2.75):
    a,b=sorted(arcs[s]); w=b-a; out=[]
    for fr in (0.05,0.5,0.95,-0.1,-0.5,1.1,1.5):
        tm=a+fr*w; ts=tm+np.geomspace(0.01,0.45,160); ts=ts[ts<0.9999]; best=None
        for rep in range(4):
            v=[defect(tm,x)[0] for x in ts]; j=int(np.argmin(v)); lo,hi=ts[max(j-1,0)],ts[min(j+1,len(ts)-1)]; ts=np.linspace(lo,hi,25)
        ta=ts[j]if j<len(ts) else lo; ta=float(ta); d,tb=defect(tm,ta); out.append((fr,d,lab(ta),lab(tb)))
    print(s,' | '.join('%+.2f: %.1e (%s,%s)'%o for o in out))
