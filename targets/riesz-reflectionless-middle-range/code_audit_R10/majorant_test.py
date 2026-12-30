# Curated by Paata Ivanisvili
# Stress test of condition (M) for the two terms G_2, G_5 of the kernel (extended precision): sup |G_i|/MM over random triples, corrected regions,
# exponents eta=0.405, e_0=s'-1, theta=s+1+e-tau_1, tau=tau_1=0.86. A bound that fails would show up as growth with the separation of the scales.
import sys, numpy as np
ld=np.longdouble; L=open(sys.argv[1]).read().strip().split('\n'); s,s1,e,m=[ld(int(x))/1000 for x in L[1].split()[:4]]
HT=[(ld(int(w[2]))/1000,ld(int(w[3]))/1000,ld(int(w[6]))/10**9) for w in (l.split() for l in L[2:]) if w[0]=='H']
n0=1-(s1-s)/2; sg=(s+s1)/2; A=s+s1+2*e; b=2*e; tau=ld('0.86'); eta=ld('0.405'); e0=s1-1; th=s+1+e-tau
rng=np.random.default_rng(4); nrm=lambda v:np.sqrt((v*v).sum(-1))
def rnd(n): v=rng.normal(size=(n,3)); return (v/np.linalg.norm(v,axis=1)[:,None]).astype(ld)
h1=lambda r,R:n0*r**(-s-1)+sum(c*r**l*R**j for l,j,c in HT)
def HHv(X,Y,r): return X**(-s-1)*Y**(-e)*h1(r/X,Y/X)
def g(n,sep):                      # moduli and close pairs with logarithmic separations up to sep
    def pts():
        R=np.exp(-rng.uniform(0,sep,size=(n,3))).astype(ld); R[:,0]=1; p=np.stack([rnd(n)*R[:,[i]] for i in range(3)],1)
        k=rng.integers(0,4,size=n); d=np.exp(-rng.uniform(0,min(sep,14),size=n)).astype(ld)[:,None]
        c=k==1; p[c,1]=p[c,0]+rnd(n)[c]*d[c]*nrm(p[c,0])[:,None]; c=k==2; p[c,2]=p[c,1]+rnd(n)[c]*d[c]*nrm(p[c,1])[:,None]
        c=k==3; p[c,1]=p[c,0]+rnd(n)[c]*d[c]*nrm(p[c,0])[:,None]; p[c,2]=p[c,0]+rnd(n)[c]*(d[c]*np.exp(-rng.uniform(-8,4,size=n))[c][:,None])*nrm(p[c,0])[:,None]; return p
    p=pts(); per=np.argsort(rng.random((n,3)),axis=1); p=np.take_along_axis(p,per[:,:,None],1); return p[:,0],p[:,1],p[:,2]
K=lambda v,q:v*(nrm(v)**(-q-1))[:,None]
def dphi(v,w):                     # |v|^{1-s'}-|w|^{1-s'} without cancellation
    a,c=nrm(v),nrm(w); t=((v-w)*(v+w)).sum(-1)/(c*c); far=(a<c/2)|(a>2*c); t=np.where(far,0,t); return np.where(far,a**(1-s1)-c**(1-s1),c**(1-s1)*np.expm1((1-s1)/2*np.log1p(t)))/(s1-1)
def test(n,sep):
    x,y,z=g(n,sep); X,Y,Z=nrm(x),nrm(y),nrm(z); rxy,ryz,rxz=nrm(x-y),nrm(y-z),nrm(x-z)
    G2=.5*(ryz**(-s1-1)*Y**-e*Z**-e)*((y-z)*(K(y-x,s)-K(z-x,s))).sum(-1)
    H12=HHv(X,Y,rxy); H21=HHv(Y,X,rxy); G5=Z**-e*(H12*dphi(y-z,x-z)+(H12-H21)*rxz**(1-s1)/(s1-1))
    M=np.sort(np.stack([X,Y,Z],1),1); R1,R2,R=M[:,0],M[:,1],M[:,2]; D=np.sort(np.stack([rxy,ryz,rxz],1),1); r1,r2=D[:,0],D[:,1]
    o=np.argsort(np.stack([X,Y,Z],1),1); d=np.stack([ryz,rxz,rxy],1); d23=np.take_along_axis(d,o[:,[0]],1)[:,0]; d12=np.take_along_axis(d,o[:,[2]],1)[:,0]
    I=(R2>=R/8)&(R1>=R/16); IIa=(R2>=R/8)&~I; IIb=R2<R/8
    q=np.where(R1>=R2/8,(R2/d12)**e0,(R2/R1)**tau); MM=np.where(I,R**-b*(r1*r2)**-sg*(r1/r2)**eta,np.where(IIa,R**-A*(R/R1)**tau*(R/d23)**e0,R**-th*R2**(th-A)*q))
    ok=np.isfinite(G5)&np.isfinite(G2)&(rxy>1e-9*X)&(r1>0); return [[float(np.abs(G/MM)[c&ok].max()) for c in (I,IIa,IIb)] for G in (G2,G5)]
for sep in (3,7,14,28): r=[test(400000,sep) for _ in range(3)]; print('separation e^%-3d sup|G_2|/MM (I),(IIa),(IIb): %s   sup|G_5|/MM: %s'%(sep,' '.join('%8.3f'%max(q[0][i] for q in r) for i in range(3)),' '.join('%8.3f'%max(q[1][i] for q in r) for i in range(3))))
