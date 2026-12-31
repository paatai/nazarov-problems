# Curated by Paata Ivanisvili
# N053, hostile audit 1: formula (A) and (6.2): random cases, two critical points with the same critical value, a critical point of order 3 with positive weights.
# usage: python3 test_formula_A.py kind seed   (kind = random | twin | order3)
import numpy as np, sys
from scipy.optimize import linprog
from test_highest_pass import run, cost
kind,seed=sys.argv[1],int(sys.argv[2]); rng=np.random.default_rng(seed)
def show(tag,r):
    print(tag,"M0 %.4f"%r["M0"],"orders",r["orders"],"ends",r["ends"],"n",r["n"],"eps %.3g"%r["eps"],"(6.2): %.4f"%r["sign"])
    for q in r["res"]: print("    F=%-8s r=%5.0f  D/e^{tw0} = %.8f%+.8fi  formula = %.8f%+.8fi  rel.diff %.1e  (e^{-r eps} = %.1e)"%(q[0],q[1],q[2].real,q[2].imag,q[3].real,q[3].imag,q[4],q[5]))
while True:
    phi=rng.uniform(0,2*np.pi); n=np.exp(1j*rng.uniform(0,2*np.pi))
    if kind=="random":
        k=rng.integers(4,8); P=[complex(*v) for v in rng.uniform(-1,1,(k,2))]; A=list(rng.uniform(0.2,1,k)); a0=np.median([(np.conj(n)*p).real for p in P])+1e-3; ok=lambda r:r["eps"]>0.05
    elif kind=="twin":      # C(z)=sum c_j/(z^2-q_j): even, the critical points come in pairs +-z with the same critical value
        k=rng.integers(2,4); q=rng.uniform(-1,1,k)+1j*rng.uniform(-1,1,k); cc=rng.uniform(0.3,1,k)*np.exp(1j*rng.uniform(0,2*np.pi,k)); s=np.sqrt(q); P=list(s)+list(-s); A=list(cc/(2*s))+list(-cc/(2*s)); a0=rng.uniform(-0.3,0.3); ok=lambda r:len(r["orders"])==2 and r["eps"]>0.03
    else:                   # order 3 at z=0: sum a_j q_j^2 = sum a_j q_j^3 = 0, q_j=1/p_j, a_j>0
        k=9; p=np.exp(2j*np.pi*rng.random(k))*rng.uniform(0.6,1.4,k); q=1/p; M=np.array([(q**2).real,(q**2).imag,(q**3).real,(q**3).imag,np.ones(k)]); L=linprog(rng.random(k),A_eq=M,b_eq=[0,0,0,0,1],bounds=[(0.02,None)]*k)
        if L.status: continue
        x=L.x; b=np.array([0,0,0,0,1.])
        for _ in range(3): x=x+np.linalg.lstsq(M,b-M@x,rcond=None)[0]      # the solver satisfies the equations only up to 1e-7
        P=list(p); A=list(x); w0=-(x*q).sum(); phi=-np.angle(w0)+rng.uniform(-0.3,0.3); a0=rng.uniform(-0.2,0.2); ok=lambda r:3 in r["orders"] and r["eps"]>0.003
    try: r=run(P,A,phi,n,a0,[])
    except Exception as e: continue
    if not r or not ok(r): continue
    gap,dM,fr=cost(P,A,phi,n,a0,r["M0"])
    if gap<0.15 or 25/r["eps"]*dM>1200 or 75/r["eps"]*fr>60000: continue
    r=run(P,A,phi,n,a0,[10/r["eps"],25/r["eps"]]); show(kind+" (seed %d):"%seed,r); break
