# Curated by Paata Ivanisvili
# Lemma 5.7(b) on the curved letter T: int psi_z |dw| = 0 and int f_X psi_z |dw| = R_z(X), by a double quadrature
# (psi_z from its definition as a principal value). As int psi_z = 0, f_X is normalized by f_X(z)=0; this removes the
# quadrature defect of int psi_z near z. Also (R_z - q_z)(X) <= 0, the sign used in Lemma 5.8(b).
import warnings; warnings.filterwarnings('ignore')
from curved_T import *
zp=pole(); cs,c1=0.05,0.02; pois=lambda ph: (abs(zp)**2-1)/np.abs(np.exp(1j*ph)-zp)**2/(2*np.pi)
worst=0
for k,r in ((0,0.05),(1,0.02),(2,0.01)):
    s=Z(r,k,cs,c1); S,L=feat(s); t,w=mesh(S,L,0,2*np.pi); X,q,chi,Sg=s.parts(t); mu=pois(t)
    s.a=s.d**2*(w*mu*chi*(np.where(chi>0,q,0)-c1*Sg)).sum()/(w*mu*(1-chi)).sum()
    XS=[]                                                          # test points: (edge, |z|-parameter)
    for kk in range(3): XS+=[(kk,r*x) for x in (0.2,0.9,2.5,8.0)]
    S2=[a for a in th]+[2*np.pi]+list(s.ph);L2=[30]*(len(th)+1)+[int(np.ceil(np.log2(np.pi*j/(cs*s.d))))+3 for j in s.jac]
    for q0,j in zip(s.ph,s.jac):
        for v in np.linspace(-1.2,1.2,7): S2.append(q0+v*cs*s.d/j);L2.append(int(np.ceil(np.log2(np.pi*j/(cs*s.d))))+3)
    for kk,rx in XS:
        for q0 in pre(rx,kk)[0]: S2.append(q0);L2.append(26)
    t,w=mesh(S2,L2,0,2*np.pi); keep=np.min([np.abs(t-a) for a in list(th)+[2*np.pi]],axis=0)>1e-9; t,w=t[keep],w[keep]
    dens=np.array([halfder(s,p,s.R) for p in t])/(2*np.pi); Fw=F(t)[0]
    scale=(w*np.abs(dens)).sum()
    print(f'edge {k}, d={s.d:.4f}, outer nodes {len(t)}: int psi / int |psi| = {(w*dens).sum()/scale:.2e}')
    for kk,rx in XS:
        P0=frame(rx,kk)[0]; lhs=(w*dens*np.log(np.abs(Fw-P0)/abs(s.z-P0))).sum(); ph=np.array([pre(rx,kk)[0][0]]); rhs=s.R(ph)[0]; _,q,chi,Sg=s.parts(ph)
        err=abs(lhs-rhs)*s.d**2; worst=max(worst,err); sg=(rhs-q[0])*s.d**2
        print(f'   X on edge {kk}, |X|/|z|={rx/r:4.1f}: int f_X psi d^2 = {lhs*s.d**2: .5f}, R_z(X) d^2 = {rhs*s.d**2: .5f}, (R_z-q_z)(X) d^2 = {sg:.2e}')
        assert sg<=1e-9
print('largest error (times d^2): %.2e'%worst)
