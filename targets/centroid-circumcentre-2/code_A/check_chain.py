# Curated by Paata Ivanisvili
"""End-to-end floating point check (evidence only) of constructor_A_part2.md, Sections 5-7, for random d, sigma, a:
(1) the weight w of Section 7 is built from the closed formulas, w' by the stated right sides;
(2) F(u,rho)<=Phi_u(rho) is tested on a grid of all rays u and all rho in [0,1] (Lemma 3, all cases);
(3) the flux inequality (5.3), including the jump term, is tested for random convex polygons K_omega in the unit half disc that contain (0,0) and (1,0);
(4) int F(u,rho(u)) cos^m u du <= 0 for the same polygons."""
import sys, numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.spatial import ConvexHull
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 0); T=int(sys.argv[2]) if len(sys.argv)>2 else 200; NG=int(sys.argv[3]) if len(sys.argv)>3 else 1500
def consts(d):
    e=lambda t: quad(lambda p:(np.cos(p)-np.cos(t))*np.cos(p)**(d-2),0,t,epsabs=1e-14)[0]-np.cos(t)**d/(d*(d-1)); t=brentq(e,.05,1.4,xtol=1e-14); return np.cos(t),np.sin(t)
C={d:consts(d) for d in range(3,10)}
def cum(f,us):      # cumulative integral of f on the grid us (Simpson on each step)
    h=np.diff(us); mid=(us[:-1]+us[1:])/2; return np.r_[0,np.cumsum(h/6*(f(us[:-1])+4*f(mid)+f(us[1:])))]
def weight(d,sg,a,plain,n=None):
    """grid u on each piece, values w and w', and the jump at u2"""
    n=n or NG
    eta,kap=C[d]; m=d-2; k=((d-1)*kap+1)/eta; tau=np.sqrt(a*a-sg*sg); u0=np.arcsin(sg/a); hs=eta-sg/d; dd=d*(d-1)
    Y=lambda u:sg*np.sin(u)+tau*np.cos(u); W=(lambda u:np.ones_like(u)) if plain else (lambda u:1+(np.sin(u)-sg*Y(u))/np.sqrt(np.maximum(1-Y(u)**2,1e-300)))
    f=1. if plain else 1-k*sg; th=np.arccos(eta/a); u1,u2=u0-th,u0+th; Ws=1. if plain else float(W(np.array(u2))); g=lambda u:(Y(u)-eta)*np.cos(u)**m; l=lambda u:(Y(u)-eta)/np.cos(u)
    P=[]      # pieces: (grid, w, w')
    def add(us,w,wp): P.append((us,w,wp))
    us=np.linspace(-np.pi/2+1e-9,u1,n); add(us,0*us,0*us)
    if sg>=0:
        us=np.linspace(u1,u2,n); w=(Y(us)/np.cos(us))**(d-1)*dd/hs**d*f*cum(g,us); add(us,w,(dd/hs**d*Y(us)**(d-1)*f*(Y(us)-eta)+(d-1)*sg*w/Y(us))/np.cos(us)); wl=w[-1]
        uR=u0+np.arccos(hs/a); us=np.linspace(u2,uR,n)
        if sg>0:
            G=cum(lambda u:-g(u),us); z=(Y(us)/np.cos(us))**(d-1)*((np.cos(uR)/hs)**(d-1)+dd/hs**d*(G[-1]-G)); add(us,Ws*z,Ws*(dd/hs**d*Y(us)**(d-1)*(Y(us)-eta)+(d-1)*sg*z/Y(us))/np.cos(us)); wr=Ws*z[0]
        else: wr=Ws
        us=np.linspace(uR,np.pi/2-1e-9,n); add(us,0*us+Ws,0*us)
    else:
        vs=-sg
        def edge(ua,ub,w0):
            us=np.linspace(ua,ub,n); w=f-(f-w0)*np.exp(-dd/hs*cum(l,us)); add(us,w,dd/hs*(f-w)*(Y(us)-eta)/np.cos(us)); return w[-1]
        if a<=hs: wl=edge(u1,u2,0.)
        else:
            t2=np.arccos(hs/a); v1,v2=u0-t2,u0+t2; w=edge(u1,v1,0.); us=np.linspace(v1,v2,2*n); wI=(Y(us)/np.cos(us))**(d-1)*(w*(np.cos(v1)/hs)**(d-1)+dd/hs**d*f*cum(g,us))
            wp=(dd/hs**d*Y(us)**(d-1)*f*(Y(us)-eta)-(d-1)*vs*wI/Y(us))/np.cos(us); bad=np.nonzero(wp<0)[0]
            if len(bad): i=bad[0]; wI[i:]=wI[max(i-1,0)]; wp[i:]=0
            add(us,wI,wp); wl=wI[-1]
            if wl>=f: us=np.linspace(v2,u2,n); add(us,0*us+wl,0*us)
            else: wl=edge(v2,u2,wl)
        us=np.linspace(u2,np.pi/2-1e-9,n); add(us,0*us+Ws,0*us); wr=Ws
    return dict(eta=eta,k=k,m=m,Y=Y,W=W,f=f,hs=hs,P=P,jump=wr-wl,u2=u2,c=d*eta/(d+1),d=d,sg=sg,plain=plain)
def Fphi(q,us,w,wp,r):      # arrays broadcast: us (n,1), r (n,k)
    d,eta,c,hs,Y=q['d'],q['eta'],q['c'],q['hs'],q['Y'](us); h=lambda r:r**d*(r*Y-eta); rs=np.where(Y>0,np.minimum(r,hs/np.where(Y>0,Y,1)),r); A=rs**(d-1)*(hs/(d-1)-rs*Y/d); Phi=w*h(rs)+np.cos(us)*wp*A
    if q['plain']: return h(r),Phi
    W=q['W'](us); chi=W-1; hm=-(c/np.where(Y>eta,Y,1))**d*eta/(d+1); M=np.where((Y>eta)&(r*Y>c),(h(r)-hm)/np.where(Y>eta,Y-eta-hm,1),0.); return W*h(r)-(chi+q['k']*q['sg'])*np.where(Y>eta,Y-eta,0)*M,Phi
def polygon():
    n=int(rng.integers(1,8)); an=rng.uniform(-np.pi/2,np.pi/2,n); rr=1-np.abs(rng.normal(size=n))*rng.choice([.01,.1,.5]); rr=np.clip(rr,.02,1); return np.vstack([[0,0],[1,0],np.c_[rr*np.sin(an),rr*np.cos(an)]])
def radial(V,us):
    H=ConvexHull(V); N=H.equations; D=np.c_[np.sin(us),np.cos(us)]@N[:,:2].T; b=np.maximum(-N[:,2],0)
    with np.errstate(divide='ignore',invalid='ignore'): return np.where(D>1e-13,b/D,np.inf).min(1)
r=np.linspace(0,1,201)[None,:]; worst=dict(ray=9.,flux=-9.,F=-9.,jump=9.); cnt=0
for t in range(T):
    d=int(rng.integers(3,10)); eta,kap=C[d]; k=((d-1)*kap+1)/eta; s1=.36 if d<9 else .27; plain=rng.random()<.25
    sg=-rng.uniform(s1,d*(1-eta)) if plain else (rng.uniform(-s1,1/k) if rng.random()<.6 else rng.normal()*.03)
    if not plain and not -s1<=sg<1/k: continue
    a=rng.uniform(eta,1) if rng.random()<.6 else 1-abs(rng.normal())*.01*kap**2
    if not eta<a<1: continue
    q=weight(d,sg,a,plain); cnt+=1; worst['jump']=min(worst['jump'],q['jump'])
    for us,w,wp in q['P']:
        i=np.arange(0,len(us),7); F,Phi=Fphi(q,us[i,None],w[i,None],wp[i,None],r); worst['ray']=min(worst['ray'],(Phi-F).min())
    for _ in range(6):
        V=polygon(); I=J=vol=0.
        for us,w,wp in q['P']:
            rho=np.minimum(radial(V,us),1)[:,None]; F,Phi=Fphi(q,us[:,None],w[:,None],wp[:,None],rho); cm=np.cos(us)**q['m']; h=us[1]-us[0]; wt=np.full(len(us),h); wt[[0,-1]]/=2
            I+=(F[:,0]*cm*wt).sum(); J+=(Phi[:,0]*cm*wt).sum(); vol+=(rho[:,0]**d*cm*wt).sum()
        u2=q['u2']; r2=min(1,radial(V,np.array([u2+1e-9]))[0]); y2=q['Y'](u2); r2=min(r2,q['hs']/y2); J+=q['jump']*np.cos(u2)**(q['m']+1)*r2**(d-1)*(q['hs']/(d-1)-r2*y2/d)
        worst['flux']=max(worst['flux'],J/vol); worst['F']=max(worst['F'],I/vol)
print('Curated by Paata Ivanisvili')
print('%d random (d,sigma,a), 6 polygons each. min over all rays of Phi-F: %.2e (must be >= 0 up to rounding); smallest jump at u2: %.2e (> 0);'%(cnt,worst['ray'],worst['jump']))
print('largest value of the flux expression (5.3) with the jump term, divided by int rho^d cos^m: %.2e (must be <= 0 up to quadrature errors); largest int F cos^m / int rho^d cos^m: %.2e (must be <= 0)'%(worst['flux'],worst['F']))
