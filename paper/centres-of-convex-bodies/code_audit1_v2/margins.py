# Curated by Paata Ivanisvili
# Paper audit 1 (N121, version 2): margins of (9.11), (9.12), Lemma 9.3(a) and of the hand estimates in Section 9.5
# (vectorised random search with local refinement; evidence only).
import numpy as np, math
rng=np.random.default_rng(7); A=np.arctan; pi=math.pi
S=lambda D:0.5*np.sqrt(np.maximum(D*D-1,0))+0.5*D*D*np.arcsin(1/D); lam=lambda D:pi/(3*S(D))
def Psi(V,t): return np.where(t>0,t*A(V/np.where(t>0,t,1)),0)
def Phi(m,l):
    c=np.where(l<1,np.sqrt(np.maximum(1/l-1,0)),0); M=np.maximum(m,c); return A(M)-l*M
def F11(D,m,t,V): l=lam(D); return Phi(m,l)+Psi(V,t)-Psi(V+m,1-t)-l*(t*t*V-(1-t*t)*m)-pi/3*(D-1)
def F12(m,t,V): return Psi(V,t)-Psi(V+m,1-t)+A(m)-t*t*(V+m)-pi/3*(np.sqrt(1+m*m)-1)
def Lam(t,V): return A(t*t*V)+Psi(V,1-t)-Psi(V,t)
def search(f,samp,clip,n=400000,rounds=60):
    X=clip(*samp(n)); v=f(*X); idx=np.argsort(-v)[:400]; X=[x[idx] for x in X]; v=v[idx]; st=0.2
    for r in range(rounds):
        Y=[np.repeat(x,200)+st*rng.normal(size=400*200)*np.maximum(np.ptp(x),1e-3) if i<len(X) else x for i,x in enumerate(X)]
        Y=clip(*Y); w=f(*Y).reshape(400,200); j=w.argmax(1); k=np.arange(400)*200+j; w=w[np.arange(400),j]
        better=w>v; X=[np.where(better,y[k],x) for x,y in zip(X,Y)]; v=np.maximum(v,w); st*=0.85
    i=v.argmax(); return v[i],[float(x[i]) for x in X]
U=lambda a,b,n:a+(b-a)*rng.random(n)
def s11(lo,hi):
    def samp(n): D=U(lo,hi,n); return [D,U(0,1,n)*np.sqrt(D*D-1),U(0,1,n),np.where(rng.random(n)<.5,U(0,3,n),10**U(-3,4,n))]
    def clip(D,m,t,V): D=np.clip(D,lo,hi); return [D,np.clip(m,0,np.sqrt(D*D-1)),np.clip(t,0,1),np.maximum(V,0)]
    return samp,clip
print("(9.11) sup of LHS-RHS, 1.2<=D<=3, all V:",search(F11,*s11(1.2,3.0)))
print("2Phi(0)-(pi/3)(D-1), max on [1.2,3]:",max(2*Phi(np.zeros(1),lam(np.array([D])))[0]-pi/3*(D-1) for D in np.linspace(1.2,3,20001)))
def samp12(n): return [U(0,85/128,n),U(0,1,n),np.where(rng.random(n)<.5,U(0,3,n),10**U(-3,3,n))]
def clip12(m,t,V):
    m=np.clip(m,0,85/128); V=np.maximum(V,0); c=(m<=1/64)&(V<=3/32); return [m,np.clip(t,0,1),np.where(c,3/32,V)]
print("(9.12) sup of LHS-RHS outside of the corner, all V:",search(F12,samp12,clip12))
def sampc(n): return [U(0,1/64,n),U(0,1,n),U(0,3/32,n)]
def clipc(m,t,V): return [np.clip(m,1e-4,1/64),np.clip(t,0,1),np.clip(V,0,3/32)]
print("(9.12) in the corner: sup of S/m^2 with (pi/3)(sqrt(1+m^2)-1)/m^2 subtracted:",search(lambda m,t,V:F12(m,t,V)/m**2,lambda n:clipc(*sampc(n)),clipc))
print("Lambda, inf over t in [0,1), V in [1e-3,1e4], of Lambda/min(V,1):",[-1*x if i==0 else x for i,x in enumerate(search(lambda t,V:-Lam(t,V)/np.minimum(V,1),lambda n:[U(0,1,n),10**U(-3,4,n)],lambda t,V:[np.clip(t,0,1-1e-12),np.clip(V,1e-3,1e4)]))])
print("Lambda, inf on 1/2<=t<=.9, 3/64<=V<=.9:",search(lambda t,V:-Lam(t,V),lambda n:[U(.5,.9,n),U(3/64,.9,n)],lambda t,V:[np.clip(t,.5,.9),np.clip(V,3/64,.9)]))
print("lambda(1.2)=%.8f lambda(3)=%.8f  1/60+pi^2/(240 lambda(3))=%.5f  pi/15=%.5f"%(lam(np.array([1.2]))[0],lam(np.array([3.]))[0],1/60+pi**2/(240*lam(np.array([3.]))[0]),pi/15))
print("A(10)=%.5f A(85/128)=%.5f A(7)=%.5f A(.745)/.745=%.5f  1/(3*.87^2)=%.5f  (7/64)^2*4/3=%.6f .13^2=%.6f"%(A(10),A(85/128),A(7),A(.745)/.745,1/(3*.87**2),(7/64)**2*4/3,.13**2))
