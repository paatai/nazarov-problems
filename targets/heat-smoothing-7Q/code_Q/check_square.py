# Curated by Paata Ivanisvili
# N213, Line Q: check of the "sum of squares" formula (Q4) for b'' of the scalar two-level functional in the drift model (code: drift1.py)
import numpy as np, drift1 as d
M=d.M
def full(par,s,r,r2,rho,H):
    m0=len(par)//3; A,cc,w=par[:m0],par[m0:2*m0],np.exp(par[2*m0:]); c=r2-1; R=rho*s; V=w*w+2*s; cen=cc-2*H*s
    y=np.linspace((cen-9*np.sqrt(V)).min(),(cen+2*H*V/r+9*np.sqrt(V)).max(),900); VK=V.max()/r+2*R
    x=np.linspace(cen.min()-2*H*R-7*np.sqrt(VK/r2),cen.max()-2*H*R+2*H*VK/r2+7*np.sqrt(VK/r2),900)
    Z=(y[:,None]-cen)/np.sqrt(V); lg=A+np.log(w)-.5*np.log(V)-.5*Z*Z; mx=lg.max(1,keepdims=True); p=np.exp(lg-mx); tot=p.sum(1); p/=tot[:,None]; logg=mx[:,0]+np.log(tot)
    b=(p*(-Z/np.sqrt(V))).sum(1); g2=(p*(Z*Z-1)/V).sum(1); La=g2-b*b
    lk=-(x[:,None]+2*H*R-y)**2/(4*R)+r*logg; mk=lk.max(1,keepdims=True); T=np.exp(lk-mk); S=T.sum(1); T/=S[:,None]; logK=mk[:,0]+np.log(S)
    P=np.exp(r2*logK+2*H*x-(r2*logK+2*H*x).max()); P/=P.sum(); E=lambda f:(P*f).sum(); mu=lambda f:T @ f
    B=r*mu(b); KK=mu(r*g2+r*(r-1)*b*b); LK=KK-B*B; ph=mu(b*b); trK=LK+2*H*B; q=2*(La+2*H*b)+r*b*b; m=trK+r2*B*B; yK=-c*(2*trK+r2*B*B); lh=rho+1; z=lh*yK+r2*r*(r-1)*ph; a=(r-1)/r
    Q=q[None,:]+2*c*b[None,:]*B[:,None]; VQ=(T*Q*Q).sum(1)-(T*Q).sum(1)**2; X=z-2*a*m
    return E(X*X)-E(X)**2+r2*(r-1)**2*E(VQ)+2*r2*(r-1)*(2-r)*E(mu(La*La))+(2*lh**2*c*(1-c)-8*a*c*lh+4*a*a*(2*c+c*c))*E(LK*LK)-4*c*r2*(r-1)**2/r*E(LK*mu(La))
rng=np.random.default_rng(3)
for (r1,r2,rho,H,s) in [(1.5,1.5,8,1,.3),(1.3,1.8,2,0,.2),(1.8,1.2,.5,2,.4),(1.5,1.5,0.3,0,.1),(2.5,1.7,1,1,.2),(1.4,2.6,3,.5,.3)]:
    p=d.start(rng); print(r1,r2,rho,H,s,' direct b\'\' %.8f   squares %.8f'%(d.allq(p,s,r1,r2,rho,H)[0],full(p,s,r1,r2,rho,H)))
