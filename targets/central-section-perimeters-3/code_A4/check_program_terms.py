# Curated by Paata Ivanisvili
# End-to-end test of the functions used by verify_q.py (terms, basis, xfun) against Proposition 3 of constructor_A4.md, identity (2.6), for a body without symmetry:
# left side = int {(1+mu)(rho-1)^2 + X[...]} with the coefficients of a certificate, right side = int per (k - Delta k + mu k) - (1+mu) int w.
import io, os, sys, contextlib, numpy as np
H=os.path.dirname(os.path.abspath(__file__)); os.chdir(H); sys.path.insert(0,H)
src=open('verify_identities.py').read().split('# end-to-end test of the reduced formulas')[0]
with contextlib.redirect_stdout(io.StringIO()): exec(src)
import verify_q as V
def test(fn):
    ce=V.Cert(fn); z,l=V.terms(ce); ev=lambda p:sum(k*rho**a*y**b_ for (a,b_),k in p.c.items())
    q=np.broadcast_to(c*c,(len(U),N)); Xa=np.broadcast_to(X[:,None],(len(U),N)); fb=V.basis(V.R(Xa),V.R(q),ce.gj); fb={k:np.broadcast_to(v.m,q.shape) for k,v in fb.items()}
    Z=[np.zeros((len(U),N)) for _ in range(5)]; Lo=[np.zeros(len(U)) for _ in range(5)]; XR=V.R(X); one=V.R(np.ones_like(X))
    for r_,p,nm in z: Z[r_]+=ev(p)[:,None]*fb[nm]*((s*c) if (nm in('b12','h12') or nm.startswith('g12')) else 1.)
    for r_,p,nm in l: Lo[r_]+=ev(p)*(fb[nm[2:]].mean(1) if nm.startswith('m:') else (1+X)*fb[nm[7:]].mean(1) if nm.startswith('(1+X)m:') else V.xfun(nm,XR,one).m)
    v_=[Lo[k]+(Ath*(Z[k]@Mop.T)).sum(1)*np.pi/N/np.pi for k in range(5)]
    left=avg((1+ce.mu)*(rho-1)**2+X*(v_[0]+v_[1]*Q11+v_[2]*Q22+v_[3]*Q12+v_[4]*det)); right=avg(per*(kf-dk))+ce.mu*avg(per*kf)-(1+ce.mu)*avg(w)
    print('%-40s left %.15f  right %.15f  difference %.1e'%(fn,left,right,left-right))
for fn in ('certificate_Q.txt','../code_Q2/certificate_56a.txt','../code_Q2/certificate_56b.txt','../code_Q2/certificate_56c.txt'): test(fn)
