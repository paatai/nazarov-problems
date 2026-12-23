# Curated by Paata Ivanisvili
# Test of Lemma 3 and of the weights of Section 7 of constructor_A_part2.md (N121).  No proof uses this file.
# The weight is the solution of the differential equation Phi_u(1) = f(Y-eta) (respectively W_*(Y-eta)), w' >= 0, integrated numerically (order 5(4)); the closed forms of the text are not used.
# For random (d,sigma,a): min over rays u and radii rho of (Phi_u(rho)-F(u,rho)), and the jump of w at u_2.
import numpy as np
from scipy.integrate import solve_ivp, quad
from scipy.optimize import brentq
def const(d):
    f=lambda t: quad(lambda p:(np.cos(p)-np.cos(t))*np.cos(p)**(d-2),0,t,epsabs=1e-14)[0]-np.cos(t)**d/(d*(d-1)); t=brentq(f,.05,1.4,xtol=1e-15); return np.cos(t),np.sin(t)
C={d:const(d) for d in range(3,11)}
def test(d,sg,a,plain,rng):
    eta,kap=C[d]; k=((d-1)*kap+1)/eta; c=d*eta/(d+1); h=eta-sg/d; u0=np.arcsin(sg/a); tau=np.sqrt(a*a-sg*sg); th=np.arccos(eta/a); u1,u2=u0-th,u0+th; f=1. if plain else 1-k*sg
    Y=lambda u: a*np.cos(u-u0); W=(lambda u: 1.+0*u) if plain else (lambda u: 1+(np.sin(u)-sg*Y(u))/np.sqrt(1-Y(u)**2)); H=lambda y,r: r**d*(r*y-eta); A=lambda y,r: r**(d-1)*(h/(d-1)-r*y/d)
    r1=lambda y: np.minimum(1,h/y)
    wp=lambda u,w: max(0.,(f*(Y(u)-eta)-w*H(Y(u),r1(Y(u))))/A(Y(u),r1(Y(u)))/np.cos(u))          # smallest w'>=0 with Phi_u(1)>=f(Y-eta)
    s=solve_ivp(lambda u,w:[wp(u,w[0])],(u1,u2),[0.],rtol=1e-9,atol=1e-11,dense_output=True,max_step=(u2-u1)/200); Ws=float(W(np.array(u2))); wl=s.y[0,-1]; wr=Ws; pieces=[(lambda u: s.sol(u)[0],lambda u,w: wp(u,w),u1,u2,False)]
    if sg>0:
        uR=u0+np.arccos(h/a); z=solve_ivp(lambda u,w:[(Ws*(Y(u)-eta)-w[0]*H(Y(u),h/Y(u)))/A(Y(u),h/Y(u))/np.cos(u)],(uR,u2),[Ws],rtol=1e-10,atol=1e-12,dense_output=True); wr=z.y[0,-1]
        pieces.append((lambda u: z.sol(u)[0],lambda u,w:(Ws*(Y(u)-eta)-w*H(Y(u),h/Y(u)))/A(Y(u),h/Y(u))/np.cos(u),u2,uR,True))
    r=np.r_[np.linspace(0,1,300),1-np.geomspace(1e-6,.1,40)]; worst=9; wneg=0
    for w,dw,x,y,_ in pieces:
        for u in np.r_[x+(y-x)*rng.random(60),x+(y-x)*np.array([1e-6,1e-3,.5,1-1e-3,1-1e-6])]:
            ww=float(w(u)); d1=float(dw(u,ww)); wneg=min(wneg,d1); yu=Y(u); rs=np.minimum(r,h/yu); Phi=ww*H(yu,rs)+np.cos(u)*d1*A(yu,rs); hh=H(yu,r); F=float(W(np.array(u)))*hh
            if yu>eta: q=r*yu>c; hm=(c/yu)**d*(c-eta); F[q]=F[q]-(float(W(np.array(u)))-f)*(yu-eta)*(hh[q]-hm)/(yu-eta-hm)
            worst=min(worst,(Phi-F).min())
    return worst,wr-wl,wneg
rng=np.random.default_rng(1); print('Curated by Paata Ivanisvili')
for d in (3,4,5,6,7,8,9,10):
    eta,kap=C[d]; k=((d-1)*kap+1)/eta; s1=.36 if d<9 else .27; dl=d*(1-eta); w=9; j=9; n=0; wn=0; jp=9; wpn=9
    for i in range(120):
        a=1-(1-eta)*rng.random()**rng.choice([1,3,8]); 
        if not eta<a<1-1e-9: continue
        sg=rng.uniform(-s1,1/k) if i%3 else rng.normal()*.03
        if abs(sg)<1e-4: sg=1e-4
        if sg>-s1 and sg<1/k: x=test(d,sg,a,False,rng); w=min(w,x[0]); j=min(j,x[1]); wn=min(wn,x[2]); n+=1
        sg=-rng.uniform(s1,dl); x=test(d,sg,a,True,rng); wpn=min(wpn,x[0]); jp=min(jp,x[1]); n+=1
    print('d=%d: %d half-planes; min(Phi-F) weighted %.1e, unweighted %.1e; smallest jump at u_2: %.1e, unweighted %.1e; min of dw/du in (u_2,u_R): %.1e%s'%(d,n,w,wpn,j,jp,wn,'   (d=10 is not claimed in the text)' if d==10 else ''),flush=True)
