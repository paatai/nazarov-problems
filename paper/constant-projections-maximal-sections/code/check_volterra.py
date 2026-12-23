# Curated by Paata Ivanisvili
# Section 4 from end to end for d = 5, 7, 10: kernel, right side f (without the correction c), solution of (4.9), variance by an independent quadrature. Evidence only; no proof in the paper uses it.
# end-to-end test of Section 4 (evidence only): kernel K of (4.11), start G_sigma, right side f, step-by-step solution of G W = f + R, variance by independent quadrature
import numpy as np, sys
from scipy.special import gamma, gammaln, roots_legendre
from scipy.interpolate import CubicSpline
def cd(d): return 2*gamma((d-1)/2)/(np.sqrt(np.pi)*gamma((d-2)/2))
def mu(d,a): return cd(d)*.5*np.exp(gammaln((a+1)/2)+gammaln((d-2)/2)-gammaln((a+d-1)/2))
xs,ws=roots_legendre(48); ps=.5*np.pi*(xs+1); wp=.5*np.pi*ws
def st(x):
    x=np.clip(x,0,1); a=np.where(x>0,np.exp(-1/np.maximum(x,1e-9)),0); b=np.where(x<1,np.exp(-1/np.maximum(1-x,1e-9)),0); return a/(a+b)
def run(d,h,sig=.03,dl=.05,b1=.9):
    rho=lambda u: cd(d)*np.maximum(1-u*u,0)**((d-4)/2)
    s=np.arange(np.log(b1),np.log(sig/2)-h,-h)[::-1]; n=len(s); z=np.exp(s)          # increasing grid
    al=np.exp(-(np.arange(n)+.5)*h); A,B=al[:,None,None],al[None,:,None]             # midpoints in log variables
    c=np.sqrt((1-A*A)*(1-B*B)); K=np.sum(wp*rho(A*B+c*np.cos(ps))*(1-B*np.sqrt(1-A*A)/(A*np.sqrt(1-B*B))*np.cos(ps)),axis=2)/np.pi
    M=K*al[:,None]*al[None,:]*h*h                                                     # K dalpha dbeta = K alpha beta ds ds'
    tt,wt=roots_legendre(400); T=.5*(tt+1); P=np.array([np.sum(.5*wt*a*rho(a*T)) for a in al]); PW=P*h   # P(alpha) dalpha/alpha
    A0=1/np.sqrt(np.sum(1.0*0+np.array([0]))+varlog(d)); G0=lambda x: A0*st((x/sig-.5)*2)
    mid=lambda G,i: .5*(G[i::-1][:-1]+G[i::-1][1:]) if i>0 else np.zeros(0)           # values at S*alpha_k, k=0..i-1
    G=np.zeros(n); f=np.zeros(n)
    q=lambda S: sum(S**(2*j)/mu(d,2*j) for j in range(0,220)); dq=lambda S: sum(2*j*S**(2*j)/mu(d,2*j) for j in range(1,220))
    z1=st((z/dl-1)); dz1=CubicSpline(s,z1).derivative()(s); extra=.5*(dz1*(q(z)-1)+z1*dq(z))
    Gs=G0(z)
    for i in range(1,n):
        g=mid(Gs,i); k=len(g); f[i]=Gs[i]*(g@PW[:k])-g@M[:k,:k]@g
    f+=extra; mn=np.inf
    for i in range(1,n):
        if z[i]<=dl: G[i]=Gs[i]; continue
        x=G[i-1]
        for _ in range(60):
            G[i]=x; g=mid(G,i); k=len(g); W=g@PW[:k]; xn=(f[i]+g@M[:k,:k]@g)/W
            if abs(xn-x)<1e-13: break
            x=xn
        G[i]=xn; mn=min(mn,W)
    gg=np.concatenate([[0],np.cumsum(.5*(G[1:]+G[:-1])*h)]); gf=CubicSpline(s,gg); gv=lambda x: np.where(x>z[0],gf(np.log(np.maximum(x,z[0]))),0)
    xt,wq=roots_legendre(3000); th=.25*np.pi*(xt+1); wq=.25*np.pi*wq; t=np.sin(th); wr=wq*np.cos(th)*rho(t)
    # prediction: var = V_sigma + A[zeta1(q-1)]
    gsig=np.concatenate([[0],np.cumsum(.5*(Gs[1:]+Gs[:-1])*h)]); gsf=CubicSpline(s,gsig); gsv=lambda x: np.where(x>z[0],gsf(np.log(np.maximum(x,z[0]))),0)
    out=[]
    for S in (.2,.4,.6,.8,.88):
        v=gv(S*t); V=np.sum(wr*v*v)-np.sum(wr*v)**2; u=gsv(S*t); Vs=np.sum(wr*u*u)-np.sum(wr*u)**2
        pr=Vs+np.sum(wr*st(S*t/dl-1)*(q(S*t)-1)); out.append((S,V,pr,1/(1-S*S)))
    print("d=%d h=%.3f: min f on (0,b1] %.2e, min G beyond delta %.3f, min W %.3f, int int K = %.4f (= -E log t = %.4f)"%(d,h,f.min(),G[z>dl].min(),mn,M.sum(),-elog(d)))
    print("   S: Var g(St), prediction, 1/(1-S^2):"," | ".join("%.2f: %.5f %.5f %.5f"%o for o in out),flush=True)
def elog(d):
    x,w=roots_legendre(4000); th=.25*np.pi*(x+1); w=.25*np.pi*w; t=np.sin(th); r=cd(d)*np.cos(th)**(d-3); return np.sum(w*r*np.log(t))
def varlog(d):
    x,w=roots_legendre(4000); th=.25*np.pi*(x+1); w=.25*np.pi*w; t=np.sin(th); r=cd(d)*np.cos(th)**(d-3); m=np.sum(w*r*np.log(t)); return np.sum(w*r*np.log(t)**2)-m*m
for d in (5,7,10):
    for h in (.02,.01): run(d,h)
