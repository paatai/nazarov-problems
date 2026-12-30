# Curated by Paata Ivanisvili
# (1) identity (8.3): v_j=e_j+2g_j, g_j'=c g_j+e_j; (2) integrated form of (4.3) against (8.3) for a random flow line X'=X(1-conj c);
# (3) e^{2i Im(xi q)}[Im(conj e e') - i Re(xi X)|e|^2] for e_xi = e^{xi q} e.
import numpy as np
rng=np.random.default_rng(0)
def cr(): return rng.normal()+1j*rng.normal()
m=0
for _ in range(2000):
    c,e1,e2,g1,g2,de1,de2=[cr() for _ in range(7)]
    dg1,dg2=c*g1+e1,c*g2+e2; v1,v2=e1+2*g1,e2+2*g2; dv1,dv2=de1+2*dg1,de2+2*dg2; C=np.conj
    L=(C(v1)*dv2-v2*C(dv1))/2j
    R=(C(e1)*de2-e2*C(de1))/2j+4*c.imag*C(g1)*g2+(2/1j)*((1-C(c))*C(g1)*e2-(1-c)*g2*C(e1))+(1/1j)*(C(dg1)*e2+C(g1)*de2-dg2*C(e1)-g2*C(de1))
    m=max(m,abs(L-R))
print("identity (8.3), max error",m)
m=0
for _ in range(2000):
    xi,q,X,e,de=[cr() for _ in range(5)]; C=np.conj
    ep,em=np.exp(xi*q)*e,np.exp(-xi*q)*e; dep,dem=np.exp(xi*q)*(de+xi*X*e),np.exp(-xi*q)*(de-xi*X*e)
    L=(C(em)*dep-ep*C(dem))/2j; R=np.exp(2j*(xi*q).imag)*((C(e)*de).imag-1j*(xi*X).real*abs(e)**2)
    m=max(m,abs(L-R)/(1+abs(L)))
print("frequency factor, max relative error",m)
# (2) v' = c v + e^r Vdot/conj X and the integrand of (4.3)
m=0
for _ in range(2000):
    X,c,V1,V2,dV1,dV2=[cr() for _ in range(6)]; r=rng.normal(); C=np.conj; w=np.exp(2*r)/abs(X)**2
    v1,v2=np.exp(r)*V1/C(X),np.exp(r)*V2/C(X); dv1=c*v1+np.exp(r)*dV1/C(X); dv2=c*v2+np.exp(r)*dV2/C(X)
    L=w*(C(V1)*dV2-V2*C(dV1)+2j*c.imag*C(V1)*V2)/2j; R=(C(v1)*dv2-v2*C(dv1))/2j
    m=max(m,abs(L-R)/(1+abs(L)))
print("integrand of (4.3) in v, max relative error",m)
