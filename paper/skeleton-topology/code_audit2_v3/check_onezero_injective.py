"""Injectivity of Phi (Remark 5.8), second method (not Kaplan's criterion): Phi' has no zero on the closed disk (winding number), and
Phi is one-to-one on the unit circle: arcs i, j (length h, centres at grid points) are disjoint if |P_i-P_j| > r_i+r_j with local
Lipschitz radii r_i; the remaining pairs lie on a common arc on which the direction of the tangent varies by less than pi, so the
curve is one-to-one there.  Then Phi is one-to-one on the closed disk (Darboux).  Double precision with margins >> rounding."""
import numpy as np, sys
rows=[tuple(map(int,l.split())) for l in open(sys.argv[1]) if l.strip()]
(D,Y),rows=rows[0],rows[1:]; c=np.array([complex(a,b) for a,b in rows])/D; d=len(c)
phi=np.concatenate([[0],c/np.arange(1,d+1)])
L2=(np.arange(d)*np.abs(c)).sum()
N=1<<16; h=2*np.pi/N; z=np.exp(1j*h*np.arange(N))
P=np.polyval(phi[::-1],z); dP=np.polyval(c[::-1],z); a=np.abs(dP)
assert (a-h*L2).min()>1e-3
w=np.angle(np.roll(dP,-1)/dP); assert np.abs(w).max()<1.2 and abs(w.sum())<1e-9
print("min |Phi'| on the circle >= %.4f, winding number 0"%(a-h/2*L2).min())
r=(a+h/2*L2)*h/2*(1+1e-9)+1e-12
psi=np.concatenate([[0],np.cumsum(h+w)]); psi=np.concatenate([psi[:-1],psi[:-1]+2*np.pi])   # tangent angle at grid points, two periods
er=np.arcsin(h/2*L2/a)+h/2; er=np.concatenate([er,er])                                          # variation inside one arc
hi,lo=(psi+er)[:N].copy(),(psi-er)[:N].copy()
kmax=0; osc=0; far=1e9
for k in range(1,N//2+1):
    idx=np.arange(N)+k
    np.maximum(hi,(psi+er)[idx],out=hi); np.minimum(lo,(psi-er)[idx],out=lo)
    j=idx%N; gap=np.abs(P[j]-P)-(r+r[j]); bad=gap<=0
    if bad.any(): kmax=k; osc=max(osc,(hi-lo)[bad].max())
    if (~bad).any() and k>1: far=min(far,(gap/(r+r[j]))[~bad].min())
print('pairs of arcs that are not separated by the disk test: at most %d steps apart; the tangent varies there by at most %.4f*pi'%(kmax,osc/np.pi))
assert osc<np.pi*(1-1e-3)
print('Phi is one-to-one on the circle, hence on the closed disk')
