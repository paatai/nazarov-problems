# Curated by Paata Ivanisvili
# test (floating point, independent of the matrix M): at random points of K every block of the certificate is >= 0 and
# the sum of the blocks + residual gives  l*kappa + I_1/c - (y-eta)/c*kappa - D1*nrm  with I_1 from form.py
import numpy as np, form
from sym import *
Z=np.load('nodes.npz'); N=int(Z['N']); L,S=make_blocks(4); rng=np.random.default_rng(5)
def point():
    while True:
        A=rng.normal(size=(4,4)); w=np.exp(rng.normal(size=4)*1.5); Bm=(A*w) @ A.T; k=7*rng.random()
        Bm*= (7+k)/np.trace(Bm); T=1-Bm[0,0]; D=2*np.eye(3)-Bm[1:,1:]; p=Bm[0,1:]; kp=-T-np.trace(D)
        if 6+T-kp>=0 and kp*(1-T)>=0.5*p @ p: return T,D,p,kp
ev=lambda P,x: sum(float(a)*np.prod([x[i] for i in k]) for k,a in P.d.items())
mins={}; mx=0
for j in (0,60,138,300,512,700,900,1010,1024):
    v=Z['v'][j]; om=j/N; c=(1-om**2)/(1+om**2); s=2*om/(1+om**2)
    for _ in range(12):
        T_,D_,p_,kp=point(); x=np.array([T_,*p_,D_[0,0],D_[0,1],D_[0,2],D_[1,1],D_[1,2],D_[2,2]]); Bm=np.array([[ev(B[a][b],x) for b in range(4)] for a in range(4)])
        w,U=np.linalg.eigh(Bm); assert w[0]>-1e-12; tot=0; col=0
        for name,mult,G,ux in L:
            mv=ev(mult,x); assert mv>=-1e-12
            for irr,els in G.items():
                n=len(els); Gm=np.zeros((n,n))
                for a in range(n):
                    for b in range(a,n): Gm[a,b]=Gm[b,a]=v[col]; col+=1
                vecs=[np.append(x,np.sqrt(max(w[q],0))*U[:,q]) for q in range(4)] if ux else [np.append(x,np.zeros(4))]
                val=0
                for y in vecs:
                    for part in (0,1):
                        f=np.array([ev(e[part],y) for e in els]); val+=f @ Gm @ f
                mins[name]=min(mins.get(name,1e9),mv*val); tot+=mv*val
        for P in S: tot+=ev(P,x)*v[col]; assert ev(P,x)>=-1e-12; col+=1
        nr=T_**2+p_ @ p_+(D_**2).sum(); y=form.I1(np.array([T_]),D_[None],p_[None],np.array([.5*p_ @ p_]),np.array([max(c,1e-9)]),np.array([s]))[0]
        if c>1e-3:
            FP=.5*c*np.polynomial.polynomial.polyval(c,form.chi('phi'))+s*s*np.polynomial.polynomial.polyval(c,np.polynomial.polynomial.polyder(form.chi('phi'))); et=c*np.polynomial.polynomial.polyval(c,form.chi('eta1'))
            lhs=Z['l'][j]*kp+(y-(FP-et)*kp)/c-0.0085*nr; mx=max(mx,abs(lhs-tot)/(1+abs(lhs)))
print('largest relative difference %.1e'%mx,'smallest value of the blocks',{k:'%.1e'%u for k,u in mins.items()})
