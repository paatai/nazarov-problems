# Curated by Paata Ivanisvili
# Audit check 7: Lemma 8.1 and (8.4) for m=1,2,3 with Gaussian profiles: H_A(x^t)/t^(4m+3) against the KdV energy
# (1/2)4^{2m} * 4 * sum_pm E_m(V_pm), V=-u/2, E_m normalised by int (V^{(2m)})^2 (E_m from the recursion of check 6).
import os; HERE=os.path.dirname(os.path.abspath(__file__))
import numpy as np, importlib.util, sys, io, contextlib
from numpy.polynomial import polynomial as P
src=open(HERE+'/t6_kdv_min.py').read().split("# test: m=1 density")[0]
ns={}; exec(src,ns); E_and_grad=ns['E_and_grad']; xg=ns['x']
src=open(HERE+'/t3_line.py').read().split("bump=lambda")[0]
ns3={}; exec(src,ns3); HA=ns3['HA']
up=lambda X:2.0*np.exp(-X**2)*np.sin(1.2*X+.4); um=lambda X:-1.5*np.exp(-(X-.2)**2)
for m in [1,2,3]:
    A=P.polypow([4,0,-1],2*m)
    lim=0.5*4**(2*m)*4*sum(E_and_grad(-u(xg)/2,m)[0] for u in [up,um])
    out=[]
    for t in [1/5,1/10,1/20]:
        M=int(5.6/t)//2*2; J=np.arange(-M,M+2); x=t*t*(up(t*J)+(-1.0)**J*um(t*J))
        h,I,s=HA(1+0.5*x[0::2],x[1::2],A,150); out.append(h/t**(4*m+3))
    r1=[(4*b-a)/3 for a,b in zip(out[:-1],out[1:])]
    print(f"m={m}: H_A/t^{4*m+3} = "+', '.join(f"{v:.5f}" for v in out)+"; extrapolated in t^2: "+', '.join(f"{v:.4f}" for v in r1)+f"; KdV energy: {lim:.5f}")
