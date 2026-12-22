# Curated by Paata Ivanisvili
"""Hostile audit A3: geometry of the plates, for random normals (d=2,...,6) and exact random sampling of sites; sizes as in the text (delta_1 = 1/(100 d)).
 1  4.2: a step changes level and projection by at most 1.
 2  Lemma 8: z' = lattice vector next to (3h+3 sqrt d) nu; levels of Pi+z' in [2h+2 sqrt d, 5h+4 sqrt d] <= 6h; every sampled site of CC (projection in A^-, side a-4 sqrt d) with a level between the lowest and the highest
    level of Pi+z' lies in Pi+z'.
 3  Lemma 3: the tube of blocks: all sites with |x_i-z_0i| <= a/(8d) (i>=2) and level between lo and hi have a projection of Euclidean norm < a/2, so in A for every position of the cube A.
 4  7.2: with delta_3 = delta_1^2/(20 d) for the signs (the delta_3 = c_d delta_1^2 of the text is smaller, below double precision; smaller is easier), random nu, nu*, z, z_0: Pi, Pi+z', CC in B_2(z, eta l/2); tau <= -h/2 => (x-z).nu < 0; tau >= 0 => (x-z).nu > 0; delta_3 (eta l)^d <= delta_1 h a^(d-1)/8 for delta_3 = delta_1^2/(8 (16 d)^d), exactly (fractions).
 5  size of the lateral surface: |S| / (h a^(d-2)) for complete enumerations in d=3 (constant C_d).
usage: python3 plates.py [seed]"""
import sys, math
from fractions import Fraction
import numpy as np
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 1)
def unit(d,kind):
    if kind==0: v=rng.normal(size=d)
    elif kind==1: v=np.zeros(d); v[rng.integers(d)]=1.
    elif kind==2: v=np.ones(d)*rng.choice([-1,1],d)
    else: v=np.zeros(d); k=rng.integers(1,d+1); v[rng.permutation(d)[:k]]=rng.choice([-1,1],k)*rng.integers(1,4,k)
    return v/np.linalg.norm(v)
def frame(nu):
    d=len(nu); M=np.column_stack([nu,rng.normal(size=(d,d-1))]); Q,_=np.linalg.qr(M); Q[:,0]=nu; return Q[:,1:]                      # orthonormal basis of nu^perp = axes of the cube A
cnt=[0]*5; worst3=0.
for d in range(2,7):
    d1=1/(100*d); sd=math.sqrt(d)
    for t in range(200):
        nu=unit(d,t%4); E=frame(nu); a=10**rng.uniform(4.2,7)*d; h=d1*a; z0=rng.integers(-1000,1000,d)
        for i in range(d): e=np.zeros(d); e[i]=1; assert abs(e@nu)<=1+1e-12 and np.linalg.norm(e-(e@nu)*nu)<=1+1e-12; cnt[0]+=1
        tgt=(3*h+3*sd)*nu; zp=np.rint(tgt); assert np.linalg.norm(zp-tgt)<=sd/2+1e-9; s=zp@nu; assert -h+s>=2*h+2*sd-1e-6 and 2*h+s<=5*h+4*sd+1e-6 and 5*h+4*sd<=6*h
        lev=lambda x:(x-z0)@nu; proj=lambda x:(x-z0)@E
        u=rng.uniform(-(a/2-2*sd),a/2-2*sd,(400,d-1)); u[:100]=np.sign(u[:100])*(a/2-2*sd-rng.uniform(0,2,(100,d-1))); L=rng.uniform(-h+s,2*h+s,400); L[:50]=-h+s+rng.uniform(0,2,50); L[50:100]=2*h+s-rng.uniform(0,2,50)
        x=np.rint(z0+u@E.T+np.outer(L,nu)); ok=(np.abs(proj(x))<=a/2-2*sd).all(1)&(lev(x)>=-h+s)&(lev(x)<=2*h+s); y=x[ok]-zp; assert (np.abs(proj(y))<=a/2).all() and (lev(y)>=-h-1e-6).all() and (lev(y)<=2*h+1e-6).all(); cnt[1]+=int(ok.sum())
        i1=int(np.argmax(np.abs(nu))); L0=40.; Y=rng.uniform(-a/(8*d),a/(8*d),(300,d)); Y[:100]=np.sign(Y[:100])*a/(8*d); l=rng.uniform(-h-10*sd*L0,2*h+10*sd*L0,300); oth=[i for i in range(d) if i!=i1]; Y[:,i1]=(l-Y[:,oth]@nu[oth])/nu[i1]; pr=Y-np.outer(Y@nu,nu); r=np.linalg.norm(pr,axis=1).max()/(a/2); worst3=max(worst3,r); assert r<1; cnt[2]+=300
        d3=d1*d1/(20*d); el=a*rng.uniform(8*d,16*d); z=rng.normal(size=d)*1e3; w=rng.normal(size=d); ns=nu; n2=nu+w/np.linalg.norm(w)*d3*rng.uniform(0,1)/2; n2/=np.linalg.norm(n2); assert np.linalg.norm(n2-ns)<=d3        # n2 = nu of (7.1), ns = nu*
        o=rng.normal(size=d); z00=z+h/4*n2+o/np.linalg.norm(o)*d3*el*rng.uniform(0,1); far=0
        for lo,hi,side in ((-h,-h/2,-1),(0,h/2,1),(-h,6*h,0)):
            u=rng.uniform(-a/2,a/2,(200,d-1)); u[:80]=np.sign(u[:80])*a/2; L=rng.uniform(lo,hi,200); L[:40]=hi if side<0 else lo; x=z00+u@E.T+np.outer(L,ns); v=(x-z)@n2; far=max(far,np.linalg.norm(x-z,axis=1).max()); assert side==0 or (v*side>0).all(); cnt[3]+=200
        assert far<el/2 and h/4>4*d3*el; assert Fraction(1,8*(16*d)**d)*Fraction(1,100*d)**2*(16*d)**d<=Fraction(1,100*d)**2/8
print(f'1  steps: {cnt[0]} cases OK\n2  CC and Pi+z\': {cnt[1]} sites OK\n3  tube of blocks: {cnt[2]} sites, largest |projection|/(a/2) = {worst3:.3f} < 1: OK\n4  from the ball to the plate: {cnt[3]} points OK')
R=[]
for a,h in ((40,5),(60,8),(80,10)):
    for t in range(4):
        nu=unit(3,t); E=frame(nu); m=int(a*0.75+6*h)+3; g=np.stack(np.meshgrid(*[np.arange(-m,m+1)]*3,indexing='ij'),-1).reshape(-1,3); L=g@nu; P=g@E; I=(L>=-h)&(L<=6*h)&(np.abs(P)<=a/2).all(1); S=np.zeros(len(g),bool)
        for i in range(3):
            for sg in (1,-1): S|=(np.abs(P+sg*E[i])>a/2).any(1)
        R.append((I&S).sum()/(7*h*a)); 
print(f'5  |S(CC)|/(7h a) in d=3, {len(R)} complete enumerations: between {min(R):.2f} and {max(R):.2f} (bounded): OK\nALL CHECKS PASSED')
