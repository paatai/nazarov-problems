# Curated by Paata Ivanisvili
# Theorem 1 for DEGENERATE kernels (n=1, p=4 and p=2), atomic measures, hill climbing for
#   rho = N/(A_p + A*_p' + T_p + T*_p'),  k(x,y) = c_{sgn(x-y)}(log|x-y|)/|x-y|, c_+- random trigonometric sums (|c|,|c'|,|c''| <= 1), also c_- = 0 or c supported on few scales.
# All four constants in the denominator are computed from below (ascent), N from below as well: evidence only.
import numpy as np,sys
def pn(v,m,p): return np.sum(m*np.abs(v)**p)**(1/p)
def norm(K,s,w,p,rng,starts=4,it=50):
    best=0;m=len(s)
    if p==2:
        return np.linalg.norm(np.sqrt(w)[:,None]*K*np.sqrt(s)[None,:],2)
    for a in range(starts):
        f=rng.normal(size=m) if a else np.ones(m)
        for _ in range(it):
            f=f/pn(f,s,p); g=K @ (s*f); n=pn(g,w,p); best=max(best,n)
            if n==0: break
            g=g/np.abs(g).max(); h=K.T @ (w*np.abs(g)**(p-2)*g); 
            if np.abs(h).max()==0: break
            h=h/np.abs(h).max(); f=np.sign(h)*np.abs(h)**(1/(p-1))
    return best
def quad(K,s,w,e,I,rng,it=40):
    A=I*np.abs((I*s) @ K.T)**2; q=e/2; den=I @ s
    single=np.array([(np.sum(w*A[i]**q)/den[i])**(1/e) for i in range(len(I))]); best=single.max()
    if e==2 or best==0: return best
    for a in range(2):
        x=(single**2+1e-12)*np.exp(rng.normal(size=len(I))*a)
        for _ in range(it):
            u=x @ A; d=x @ I; U=np.sum(w*u**q); Dn=np.sum(s*d**q); best=max(best,(U/Dn)**(1/e))
            gu=A @ (w*np.where(u>0,np.maximum(u,1e-300),1)**(q-1)*(u>0))/U; gd=I @ (s*np.maximum(d,1e-300)**(q-1))/Dn
            x=x*np.clip(gu/np.maximum(gd,1e-300),1e-3,1e3)**.7; x/=x.max()
    return best
def muck(P,I,s,w,e,rng,it=40):
    # V f = (1_I int P_I f_I ds); P: intervals x points; norm L^e(s;l2)->L^e(w;l2)
    single=np.array([np.sum(w*I[i])**(1/e)*np.sum(s*P[i]**(e/(e-1)))**(1-1/e) for i in range(len(I))]); best=single.max()
    if e==2: return best
    f=P**(1/(e-1))*(single[:,None]+1e-9)
    for _ in range(it):
        F=np.sqrt(np.sum(f*f,0)); f=f/pn(F,s,e); c=(P*f) @ s; G=np.sqrt((c*c) @ I); n=pn(G,w,e); best=max(best,n)
        H=np.where(G>0,np.maximum(G,1e-300)**(e-2),0); d=c*(I @ (w*H)); h=P*d[:,None]; Hn=np.sqrt(np.sum(h*h,0)); Hm=Hn.max()
        if Hm==0: break
        h/=Hm; Hn/=Hm; f=h*np.where(Hn>0,np.maximum(Hn,1e-300)**(1/(e-1)-1),0)
    return best
def kern(z,c):
    d=z[:,None]-z[None,:]; r=np.abs(d)+(d==0); t=np.log(r); K=np.zeros_like(d)
    for sg,cc in ((1,c[0]),(-1,c[1])):
        v=sum(a*np.cos(om*t+ph) for a,om,ph in cc); K+=np.where(sg*d>0,v/r,0)
    return K
def rho(z,ls,lw,c,p,rng,full=False):
    s=np.exp(ls-ls.max()); w=np.exp(lw-lw.max()); M=len(z); K=kern(z,c); ii,jj=np.triu_indices(M)
    ar=np.arange(M); I=((ar[None,:]>=ii[:,None])&(ar[None,:]<=jj[:,None])).astype(float)
    L=z[jj]-z[ii]; cI=(z[jj]+z[ii])/2; P=(1-I)/(L[:,None]+np.abs(z[None,:]-cI[:,None])+I)
    pp=p/(p-1); N=norm(K,s,w,p,rng); a=(muck(P,I,s,w,p,rng),muck(P,I,w,s,pp,rng),quad(K,s,w,p,I,rng),quad(K.T,w,s,pp,I,rng))
    return (N/sum(a),N,a) if full else N/sum(a)
def randc(rng,kind):
    def one():
        n=3; om=rng.uniform(0,2.5,n); a=rng.normal(size=n); a/=np.sum(np.abs(a)*np.maximum(1,om**2)); return [(a[i],om[i],rng.uniform(0,6.28)) for i in range(n)]
    return [one(),[(0,0,0)] if kind==1 else one()]
if __name__=='__main__':
    p=float(sys.argv[1]); rng=np.random.default_rng(int(sys.argv[2])); steps=int(sys.argv[3])
    for M in [int(x) for x in sys.argv[4].split(',')]:
        top=0
        for r in range(4):
            z=np.cumsum(np.exp(rng.normal(size=M)*2)); ls=rng.normal(size=M)*2; lw=rng.normal(size=M)*2; c=randc(rng,r%2); b=rho(z,ls,lw,c,p,rng)
            for t in range(steps):
                z2,l2,m2,c2=z.copy(),ls.copy(),lw.copy(),[list(x) for x in c]; i=rng.integers(M); q=rng.integers(4); h=1.5 if t<steps/2 else .4
                if q==0: g=np.diff(z2,prepend=0); g[i]*=np.exp(h*rng.normal()); z2=np.cumsum(np.clip(g,1e-9,1e9))
                elif q==1: l2[i]+=2*h*rng.normal()
                elif q==2: m2[i]+=2*h*rng.normal()
                else:
                    sd=rng.integers(2); k=rng.integers(len(c2[sd])); a,om,ph=c2[sd][k]; c2[sd][k]=(a,om,ph+h*rng.normal())
                v=rho(z2,l2,m2,c2,p,rng)
                if np.isfinite(v) and v>b: b,z,ls,lw,c=v,z2,l2,m2,c2
            if b>top: top=b; info=rho(z,ls,lw,c,p,rng,True)
        print('p=%g M=%2d  largest N/(A+A*+T+T*) = %.3f   (N=%.3g; A,A*,T,T* = %s)'%(p,M,top,info[1],', '.join('%.3g'%x for x in info[2])),flush=True)
