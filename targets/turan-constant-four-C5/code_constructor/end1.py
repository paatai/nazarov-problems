# Curated by Paata Ivanisvili
# (END1*): E = [a1,b1] u E_+ in (0,1], x* = maximum point of K_E(x,x) on [0,a1], k = K_E(.,x*).  Moving the first component to the right increases M(E) = max_{[0,a1]}K_E(x,x) iff |k(a1)| >= |k(b1)|.
# output: smallest value of (|k(a1)|^2-|k(b1)|^2)/(m K(x*,x*)) and the smallest value of log|k(a1)|/|k(b1)|
import numpy as np, flint, sys, time
from flint import acb, acb_mat, arb
from dec import gram
flint.ctx.prec=int(sys.argv[3]); rng=np.random.default_rng(int(sys.argv[1])); t0=time.time(); st={}; ms=eval(sys.argv[4])
def lst(m,t):
    n=m+1; j=np.arange(n); e=1e-3
    if t==0: return np.sort(rng.random(n))
    if t==1: return np.where(j<n//2,0,1)+e*j/n
    if t==2: return np.where(j<rng.integers(1,n),0,1)+e*j/n
    if t==3: return j+0.
    if t==4: return np.sort(np.round(rng.random(n)*3)+e*j/n)
    return .5*(1-np.cos(np.pi*(j+.5)/n))
while time.time()-t0<float(sys.argv[2]):
    m=int(rng.choice(ms)); n=m+1; t=int(rng.integers(0,6)); lam=lst(m,t)
    if lam[-1]-lam[0]<.1: continue
    lam=(lam-lam[0])/(lam[-1]-lam[0]); K=int(rng.integers(2,4)); c=np.sort(rng.random(2*K)); c[-1]=1.
    if rng.random()<.5: c=1-(1-c)*rng.random(); 
    if np.min(np.diff(c))<.01 or c[0]<.02: continue
    E=[(c[2*i],c[2*i+1]) for i in range(K)]
    for s in (1.,1.5,2.,2.5,3.,4.,5.,6.):
        L=lam*s*m; Gi=gram(L,E).inv(); xs=np.linspace(0,c[0],25)
        ev=lambda x: acb_mat([[(acb(0,1)*acb(arb(float(l))*arb(repr(float(x))))).exp()] for l in L])
        def ker(x,y): return (ev(x).transpose()*(Gi*ev(y).conjugate()))[0,0]
        d=[float(ker(x,x).real.log()) for x in xs]; i=int(np.argmax(d)); x0=xs[i]
        if 0<i<24:
            den=d[i-1]-2*d[i]+d[i+1]; x0=xs[i]+(xs[1]-xs[0])*.5*(d[i-1]-d[i+1])/den if den<0 else xs[i]
        kk=float(ker(x0,x0).real.log()); la=float(abs(ker(c[0],x0)).log()); lb=float(abs(ker(c[1],x0)).log()); g=(np.exp(2*la-kk)-np.exp(2*lb-kk))/m; r=st.setdefault(s,[0,9,None,9,None]); r[0]+=1
        if g<r[1]: r[1]=g; r[2]=(m,t,np.round(c,2).tolist(),"x*=%.2f"%x0,"logK/2m=%.2f vs %.2f"%(kk/2/m,np.log(4/sum(b-a for a,b in E))))
        if la-lb<r[3]: r[3]=la-lb; r[4]=(m,t,np.round(c,2).tolist())
for s in sorted(st): r=st[s]; print("s=%.1f (%d): min (|k(a1)|^2-|k(b1)|^2)/(mK) %.4f %s | min log|k(a1)/k(b1)| %.4f %s"%(s,r[0],r[1],r[2],r[3],r[4]))
