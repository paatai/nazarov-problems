# Curated by Paata Ivanisvili
# n017 B, example with a known answer: n=2, k=(x1-y1)/|x-y|^3, sigma on the x1-axis, w on the x2-axis. Then k((0,t),(s,0)) = -s/(s^2+t^2)^(3/2), a positive kernel after f -> -sgn(s)f,
# comparable to two Hardy operators; Muckenhoupt: N^2 ~ A_H = sup_t w(|x|<=t) int_{|s|>=t} s^-4 dsigma + sup_t int_{|x|>=t}|x|^-6 dw int_{|s|<=t} s^2 dsigma.
# Compared: N^2 (largest singular value), A_H, A_P (the condition of the text, exponent 2n+2m=6), the tests B^2+B*^2 (intervals = traces of squares, polynomials of degree <= n+2 = 4), and the classical A_2.
import numpy as np
rng=np.random.default_rng(5)
def tests(M,mass,u,deg):                      # sup over intervals I of the points u (sorted), deg<=4: ||M(1_I q)||^2/||1_I q||^2, M acts on functions times sqrt(mass)
    K=len(u); best=0; G=M.T @ M
    for i in range(K):
        for j in range(i,K):
            I=np.arange(i,j+1); c=(u[i]+u[j])/2; h=max((u[j]-u[i])/2,1e-300); V=np.vander((u[I]-c)/h if j>i else np.zeros(1),min(deg+1,len(I)))*np.sqrt(mass[I])[:,None]
            Q,R=np.linalg.qr(V); best=max(best,np.linalg.eigvalsh(Q.T @ G[np.ix_(I,I)] @ Q)[-1])
    return best
def one(s,sg,t,w):
    M=np.sqrt(w)[:,None]*(-s/(s[None,:]**2+t[:,None]**2)**1.5)*np.sqrt(sg)[None,:]; N2=np.linalg.norm(M,2)**2; T=np.unique(np.abs(np.concatenate([s,t]))); a,b=np.abs(s),np.abs(t)
    AH=max(w[b<=x].sum()*(sg[a>=x]*a[a>=x]**-4.).sum() for x in T)+max((w[b>=x]*b[b>=x]**-6.).sum()*(sg[a<=x]*a[a<=x]**2).sum() for x in T); AP=[0,0]; A2=0
    for c in np.concatenate([[0.],s,t]):
        for ax in ((0,1) if c else (0,)):
            for l in 2.**np.arange(-24,4):
                cx,cy=(c,0.) if ax==0 else (0.,c); inw=(np.abs(t-cy)<=l/2)&(abs(cx)<=l/2); ins=(np.abs(s-cx)<=l/2)&(abs(cy)<=l/2)
                AP[0]=max(AP[0],w[inw].sum()*(sg*s**2/(l+np.hypot(s-cx,cy))**6).sum()); AP[1]=max(AP[1],(sg[ins]*s[ins]**2).sum()*(w/(l+np.hypot(t-cy,cx))**6).sum()); A2=max(A2,w[inw].sum()*sg[ins].sum()/l**4)
    o=np.argsort(s); p=np.argsort(t); B=tests(M[:,o],sg[o],s[o],4); Bs=tests(M.T[:,p],w[p],t[p],4); return N2,AH,sum(AP),B+Bs,A2
print('kind: N^2; A_H/N^2; A_P/N^2; (B^2+B*^2)/N^2; A_2/N^2')
for kind in ('critical masses','critical, random factors','random masses','sigma near the other axis'):
    R=[]
    for _ in range(12):
        K=22; js=rng.uniform(0,14,K); jt=rng.uniform(0,14,K); s=2.**-js*rng.choice([-1,1],K); t=2.**-jt*rng.choice([-1,1],K); sg=s*s; w=t*t
        if kind=='critical, random factors': sg=sg*np.exp(rng.normal(0,1.5,K)); w=w*np.exp(rng.normal(0,1.5,K))
        if kind=='random masses': sg=np.exp(rng.normal(0,4,K))*s**2; w=np.exp(rng.normal(0,4,K))*t**2
        if kind=='sigma near the other axis': s=s*2.**-6; sg=1/s**2; w=np.where(np.abs(t)>.05,w,0)+1e-300
        a=one(s,sg,t,w); R.append([a[0]]+[x/a[0] for x in a[1:]])
    R=np.array(R); print('  %-28s N^2 %.2g..%.2g;  A_H %.2f..%.2f;  A_P %.2f..%.2f;  tests %.2f..%.2f;  A_2 %.2g..%.2g'%((kind,)+tuple(x for c in R.T for x in (c.min(),c.max()))))
