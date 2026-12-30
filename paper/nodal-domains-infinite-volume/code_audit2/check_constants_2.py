# Curated by Paata Ivanisvili
# Independent checks of the constants of the paper and of the field of Section 8 (evidence only).
from fractions import Fraction as Fr
from math import log, sqrt, ceil
import sympy as sp, numpy as np
# --- Lemma 5.3, 5.4 (exact) ---
tau=Fr(1,48); assert 4*tau/(1-8*tau)==Fr(1,10) and (2*4-1)**2==49 and (2*2-1)**2==9 and 48**49>=16**9
# 9*pi_2 + (n+2)^2 8^M 16^-M <= pi*   for all n >= n0, M = ceil(n/4): exact integer comparison (n+2)^2 * 2 * 48^49 <= 2^M
ok=lambda n: (n+2)**2*2*48**49 <= 2**(-(-n//4))
n0=max(n for n in range(2,6000) if not ok(n))+1
print('Lemma 5.4: (n+2)^2 2^(-M) <= pi*/2 for all n >=',n0,'(checked up to 6000; the quotient decreases afterwards)')
# --- Section 3 ---
for m in range(2,8):
    d=m-1; eps=sp.Rational(1,3); g=(eps/(2*m+2))**2
    assert sp.simplify((2*m*g)/sp.sqrt(g)+2*sp.sqrt(g)-eps)==0                    # 2m sqrt(gamma)+2 sqrt(gamma)=eps
    assert g*(sp.Rational(1,3)+d*sp.Rational(1,3))*g<1
    assert d-(d-1)-(d+2)<=-1 and (d-1)-1-(d-1)==-1
assert Fr(1,16)+Fr(1,16)+2*Fr(1,16)==Fr(1,4) and Fr(1,2)-Fr(1,4)==Fr(1,4) and -1+Fr(1,4)==-Fr(3,4)
# --- Section 8: covariance of F_0 and of psi, variances, independence at a point ---
s,y,t1,t2=sp.symbols('s y t1 t2',real=True)
k0=sp.exp(-s**2)*(1+sp.cos(y)/4)
at0=lambda f: sp.simplify(f.subs({s:0,y:0}))
print('Var F0, dF0/ds, dF0/dy =',at0(k0),at0(-sp.diff(k0,s,2)),at0(-sp.diff(k0,y,2)),'; mixed covariances',at0(sp.diff(k0,s)),at0(sp.diff(k0,y)),at0(sp.diff(k0,s,y)))
kpsi=k0.subs({s:(t1-t2)/sp.sqrt(2),y:(t1+t2)/sp.sqrt(2)},simultaneous=True)
assert sp.simplify(kpsi-sp.exp(-(t1-t2)**2/2)*(1+sp.cos((t1+t2)/sp.sqrt(2))/4))==0
print('k_psi(t,-c) - k_psi(t,c) at t=c=1:',sp.N((kpsi.subs({t1:1,t2:-1})-kpsi.subs({t1:1,t2:1})),6),'(not 0: no invariance under the reflections in the axes)')
# --- psi restricted to the lattice hZ^2: infinite occupied and vacant staircases ---
# F_0(s,.)>0 for all y  iff  g0(s)>q(s).  If this holds for s=h*j/sqrt2 and for s=h*(j+1)/sqrt2, then the lattice points on
# these two lines form an infinite occupied nearest-neighbour staircase; the same for F_0<0 (vacant).
rng=np.random.default_rng(8); h=0.5; T=400.; ds=0.02; x=np.arange(0,T,ds)
w=np.exp(-2*(np.arange(-4,4,ds))**2); w/=np.sqrt((w**2).sum())                     # w*w = exp(-s^2)
G=[np.convolve(rng.standard_normal(len(x)+len(w)-1),w,'valid') for _ in range(3)]
q=.5*np.hypot(G[1],G[2]); j=np.arange(0,int(T*sqrt(2)/h)-1)
# lattice points t=(h a,h b) have s=h(a-b)/sqrt2; the staircase uses the two lines a-b=j and a-b=j+1
idx=np.round(h*j/sqrt(2)/ds).astype(int); idy=np.round(h*(j+1)/sqrt(2)/ds).astype(int); keep=idy<len(x); idx,idy=idx[keep],idy[keep]
up=(G[0]-q>0); dn=(-G[0]-q>0); a=up[idx]&up[idy]; b=dn[idx]&dn[idy]
st=np.where(a,1,np.where(b,-1,0)); st=st[st!=0]
print('h = %.2f, s in [0,%d]: pairs of lines with an occupied staircase %d, with a vacant staircase %d, alternations %d (each kind infinitely often on the whole line)'%(h,T,a.sum(),b.sum(),(st[1:]!=st[:-1]).sum()))
# --- Section 6: sum of a_i, i>=1 ---
assert sum(Fr(1,2**i) for i in range(1,60))<1
