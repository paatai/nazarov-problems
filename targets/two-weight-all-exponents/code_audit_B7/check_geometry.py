# Curated by Paata Ivanisvili
# n017 B7, 2.2: the sets of the decomposition (2.4), n=2, checked on random points (many near the boundaries): distances of the separated pairs, unions of cells, and the exact identity (2.3)/(2.4) for a random matrix k.
import numpy as np
rng=np.random.default_rng(2); worst=dict(U2V=9.,U1V2=9.,U1nW_V1=9.,U1W_V1nW=9.,cells=9.,flat=9.); err=0; trials=0
def dcube(x,c,l):                       # distance to the boundary of the cube [c,c+l]^2 (Euclidean), sign ignored
    a=x-c; ins=np.all((a>=0)&(a<l),1); inn=np.minimum(a,l-a).min(1); out=np.sqrt((np.maximum(np.maximum(-a,a-l),0)**2).sum(1)); return np.where(ins,inn,out),ins
def dcell(G,h,c,l):                     # distance of the closed cell G+[0,h]^2 to the boundary of the cube: grid of points is enough for a lower/upper bound; exact by corners and projections
    t=np.linspace(0,1,9); P=(G[:,None,None,:]+h*np.stack(np.meshgrid(t,t,indexing='ij'),-1)[None]).reshape(-1,2); d,i=dcube(P,c,l); d=d.reshape(len(G),-1); i=i.reshape(len(G),-1); m=d.min(1)
    return np.where(i.any(1)&~i.all(1),0,m)
for _ in range(400):
    d=rng.choice([1/16.1,1/40.,1/100.]); lC,lD=2.**-rng.integers(0,3,2); s=min(lC,lD); a=int(np.ceil(np.log2(4*np.sqrt(2)/d))); eta=2.**-a; h=eta*s; assert d/(8*np.sqrt(2))<eta<=d/(4*np.sqrt(2))
    c=np.zeros(2); e=c+rng.uniform(-1,1,2)*max(lC,lD)*rng.choice([1.,.3,.02]); om=rng.uniform(0,1,2)
    def pts(c,l,o,m,n):                 # points in the cube c,l, half of them near the boundaries of both cubes
        P=c+rng.uniform(0,l,(n,2)); k=n//2; i=rng.integers(0,2,k); wall=np.where(rng.random(k)<.5,np.array([c[0],c[1]])[i],np.array([o[0],o[1]])[i])+rng.integers(0,2,k)*np.where(rng.random(k)<.5,l,m); P[np.arange(k),i]=wall+rng.normal(size=k)*2*d*s; return P[np.all((P>=c)&(P<c+l),1)]
    Y=pts(c,lC,e,lD,900); X=pts(e,lD,c,lC,900)
    def sets(P):
        G=np.floor((P-om)/h); g=G*h+om; dc=dcell(g,h,c,lC); de=dcell(g,h,e,lD); return G,g,dc,de,dcube(P,c,lC)[1],dcube(P,e,lD)[1]
    GY,gY,cY,eY,inC,inCp=sets(Y); GX,gX,cX,eX,xC,xCp=sets(X)
    U=eY>2*d*s; V=cX>2*d*s; W_Y=inCp&(cY>d*s)&(eY>d*s); W_X=xC&(cX>d*s)&(eX>d*s)
    U1=U&inCp;U2=U&~inCp;V1=V&xC;V2=V&~xC
    D=np.sqrt(((X[:,None]-Y[None])**2).sum(-1))/(d*s)
    def mn(b,a): return D[np.ix_(b,a)].min() if b.any() and a.any() else 9.
    worst['U2V']=min(worst['U2V'],mn(V,U2)); worst['U1V2']=min(worst['U1V2'],mn(V2,U1)); worst['U1nW_V1']=min(worst['U1nW_V1'],mn(V1,U1&~W_Y)); worst['U1W_V1nW']=min(worst['U1W_V1nW'],mn(V1&~W_X,U1&W_Y))
    k=rng.normal(size=D.shape); A=(U1&W_Y); B=(V1&W_X); same=np.all(GX[:,None]==GY[None],-1); nb=np.all(abs(GX[:,None]-GY[None])<=1,-1)&~same; far=~nb&~same
    BA=np.outer(B,A); fl=np.minimum(gY+h-Y,Y-gY).min(1)<=d*h
    if (BA&far).any(): worst['cells']=min(worst['cells'],(D*d*s/h)[BA&far].min())
    if (BA&nb&~fl[None]).any(): worst['flat']=min(worst['flat'],(D*d*s/(d*h))[BA&nb&~fl[None]].min())
    tot=k.sum(); part=k[:,~U].sum()+k[np.ix_(~V,U)].sum()+k[np.ix_(V,U2)].sum()+k[np.ix_(V2,U1)].sum()+k[np.ix_(V1,U1&~W_Y)].sum()+k[np.ix_(V1&~W_X,A)].sum()+(k*BA*(far|(nb&~fl[None]))).sum()+(k*BA*nb*fl[None]).sum()+(k*BA*same).sum()
    err=max(err,abs(tot-part)); trials+=1
print('trials',trials,'; identity error %.1e'%err); print('min distances / (delta s): U2-V %.2f (>=2), U1-V2 %.2f (>=2), U1\\W-V1 %.2f (>=0.75), U1&W-V1\\W %.2f (>=0.75)'%(worst['U2V'],worst['U1V2'],worst['U1nW_V1'],worst['U1W_V1nW'])); print('non-adjacent cells / (eta s): %.2f (>=1);  neighbours without the layer / (delta eta s): %.2f (>=1)'%(worst['cells'],worst['flat']))
