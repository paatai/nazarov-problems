# Curated by Paata Ivanisvili
"""Independent numerical test of Propositions III.10, III.11 and III.8 (no part of the proof): local maximization of the functionals
over all pairs (X,Y) carried by a grid of normals (n upper, n lower normals incl. +-pi/2), many random starts, SLSQP."""
import numpy as np
from scipy.optimize import minimize
from multiprocessing import Pool
lam=0.2549583471441; mu=.01; n=41
tu=np.linspace(-np.pi/2,np.pi/2,n); ps=np.linspace(-np.pi/2,np.pi/2,n)
k=lambda t:t*np.sin(t)+np.cos(t)
Gu=np.abs(np.sin(tu)[:,None]-np.sin(tu)[None])/4; q=np.array([np.mean(np.maximum(np.cos(p-np.linspace(0,1,2001)),0)) for p in ps])
def J(z): x,y=z[:n],z[n:]; return x @ Gu @ x-k(tu) @ x+k(ps) @ y-y @ Gu @ y
def dJ(z): x,y=z[:n],z[n:]; return np.concatenate([2*Gu @ x-k(tu),k(ps)-2*Gu @ y])
A=np.vstack([np.ones(2*n),np.concatenate([np.cos(tu),-np.cos(ps)]),np.concatenate([np.sin(tu),-np.sin(ps)])]); rhs=np.array([2*np.pi,0,0])
va=np.concatenate([np.cos(tu),np.zeros(n)]); vb=np.concatenate([np.sin(tu),np.zeros(n)]); qq=np.concatenate([np.zeros(n),q])
def run(a):
    mode,seed=a; rng=np.random.default_rng(seed); z=rng.gamma(.2+rng.random(),1,2*n)
    if seed%2: z*=np.concatenate([np.exp(-3*(tu-.3*rng.normal())**2),np.exp(-20*(ps-.8*rng.random())**2)+.02*rng.random(n)])
    z*=2*np.pi/z.sum(); m0=2.1 if mode=='B' else 2.044
    def F(w):                                   # variable w=(z,s), s>=max(m0,|V|)
        z=w[:-1]; f=J(z)-lam*w[-1]; g=np.append(dJ(z),-lam)
        if mode=='C': f-=mu*(qq @ z-2.1); g[:-1]-=mu*qq
        return -f,-g
    cons=[{'type':'eq','fun':lambda w:A @ w[:-1]-rhs,'jac':lambda w:np.hstack([A,np.zeros((3,1))])},
          {'type':'ineq','fun':lambda w:w[-1]**2-(va @ w[:-1])**2-(vb @ w[:-1])**2,'jac':lambda w:np.append(-2*(va @ w[:-1])*va-2*(vb @ w[:-1])*vb,2*w[-1])}]
    if mode=='C': cons.append({'type':'ineq','fun':lambda w:vb @ w[:-1],'jac':lambda w:np.append(vb,0)})
    bnd=[(0,None)]*(2*n)+[(m0,2.1 if mode=='C' else None)]
    if mode=='U': bnd=[(0,None)]+[(0,np.pi/(n-1))]*(n-2)+[(0,None)]*(n+1)+[(0,None)]
    if mode=='U':
        G=lambda w:(-J(w[:-1]),-np.append(dJ(w[:-1]),0)); cons=cons[:1]; F0=G
    else: F0=F
    r=minimize(F0,np.append(z,2.5),jac=True,method='SLSQP',bounds=bnd,constraints=cons,options=dict(maxiter=600,ftol=1e-11))
    z=np.maximum(r.x[:-1],0); e=np.abs(A @ z-rhs).max(); V=np.hypot(va @ z,vb @ z)
    if e>1e-6: return -9,0,0
    return -r.fun,V,vb @ z
if __name__=="__main__":
    for mode,name in (('B','F of III.7 (max 0 at K_5)'),('C','F+2.1 mu of III.8 (must be <0)'),('U','J on the class of III.8 (must be <1/2)')):
        with Pool(8) as p: v=sorted(p.map(run,[(mode,s) for s in range(160)]),reverse=True)
        out=[]
        for t in v:
            if not out or abs(out[-1][0]-t[0])>2e-5: out.append(t)
        print(name,'local maxima (value,|V|,b):',[tuple(round(float(c),5) for c in t) for t in out[:7]])
