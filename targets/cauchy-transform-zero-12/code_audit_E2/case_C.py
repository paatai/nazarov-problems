# Curated by Paata Ivanisvili
# Audit of constructor_A_ends, Section 6: Proposition 12 (cubic (6.2)) and Proposition 11 (a) on the outside of |w-1|<r (and of two discs), q_1 = w, q_2 = 1/w.
import numpy as np
from two_discs import Dom
for discs in ([(1+0j,.8)],[(1+0j,.6)],[(1+0j,.5)],[(1+.3j,.9),(-1.1-.2j,1.0)]):
    D=Dom(discs); cP,_=D.solve(0); cQ,_=D.solve(1); N=D.N
    def inf(c):                                                                 # h = h0 + h1/w + .. at oo
        h0=1+sum((-(r/(-a))**n)*c[k*N+n-1] for k,(a,r) in enumerate(discs) for n in range(1,N+1)); h1=sum(r*c[k*N] for k,(a,r) in enumerate(discs)); return h0,h1
    p,pp=D.dh0(cP),D.dh0(cQ); cs,R=-(p+pp),(p-pp).real; (e1,g1),(e2,g2)=inf(cP),inf(cQ); eS,eK,gS,gK=(e1+e2)/2,(e1-e2)/2,(g1+g2)/2,(g1-g2)/2
    pol=np.polyadd(np.polymul([-2*R,2*cs],[gK,gS]),-np.poly1d([eK,eS])**3); ro=np.roots(pol); print(discs,'roots |lam| of (6.2):',np.round(abs(ro),4))
    th=np.exp(2j*np.pi*np.arange(400)/400); J=np.concatenate([2*(cs-l*R)*(gS+l*gK)/(eS+l*eK)**3 for l in (s*th for s in np.linspace(0,1,40))]); print('    J on the family |lam|<=1: max|J| = %.4f, max Re J = %.4f, min Re J = %.4f'%(abs(J).max(),J.real.max(),J.real.min()))
    lam=ro[np.argmin(abs(ro))]
    if abs(lam)<=1:
        c=(cP*(1+lam)+cQ*(1-lam))/2; Z=lambda w:w/D.h(c,w)**2; c1=cs-lam*R; a=-1/c1        # L = 1/(z-a), a = a_1 = a_2
        t=2*np.pi*(np.arange(64)+.5)/64; s=.02*np.exp(1j*t); F1=1/(Z(s)-a); F2=1/(Z(1/s)-a); co=lambda F,n:(F*np.exp(-1j*n*t)).mean()/.02**n
        print('    lam=%s: a=%s; second/first Taylor coefficient of L o Z at x_1: %.1e, at x_2: %.1e'%(np.round(lam,5),np.round(a,5),abs(co(F1,2)/co(F1,1)),abs(co(F2,2)/co(F2,1))))
