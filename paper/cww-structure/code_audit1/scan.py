# Curated by Paata Ivanisvili
"""N034 paper audit 1: E(a,b)=2B(M)-B(a)-B(b) for the function B-hat of the own model, over all pairs 1<=a<b (b beyond sqrt3, too), a in zone i=0..5.
Unit of the printed values: c_* phi(sqrt3) T_i^5.  Expected: E>=0 (up to the error of the dyadic approximation), zero only for the extremal pairs."""
from sec11 import *
DEP=6
def pieces(i):
    """points (Y,t,G) of B-hat in zone i in the unit T_i: arcs sampled, affine in Phi between them"""
    Z=Zs[i]; lp=[.1686,.1468,.1341,.13][min(i,3)]; lm=[.1525,.119,.0985,.0922,.0906,.0902][min(i,5)]; xg,keys,cr=arcs(Z,DEP,lm-.012,lp+.012); N=Z.N; Y=[];G=[];u=Z.u
    def add(k,xi): x=np.atleast_1d(xi); y=np.atleast_1d(Z.S[k][0](x)); Y.append(y); G.append(u.lch(x)*u.th(y)-np.atleast_1d(Z.S[k][1](x)))
    if i>0: add(0,np.linspace(.4795,cr[0],4000))
    else: Y.append(np.array([1.])); G.append(np.array([Z.G1]))
    for k in range(1,N): add(k,np.linspace(cr[k-1],cr[k],60))
    m=(Z.x<=float(Z.S[N][0](cr[N-1])))&(Z.lam>.092*(T[i+1]/T[i])**4); add(N,cr[N-1]); Y.append(Z.x[m]); G.append(Z.G[m])
    return np.concatenate(Y),np.concatenate(G)
xs=[];gs=[]; f3=exp(-1.5)
NZ=7
for i in range(NZ): Y,g=pieces(i); xs.append(S3-T[i]*Y); gs.append(g*f3*T[i]**5)
# glue: zone i is used on [l_i,r_{i+1}); the next zone starts at its l_{i+1}
X=[];GG=[]
for i in range(NZ):
    lo=xs[i].min(); hi=xs[i+1].min() if i<NZ-1 else 9; k=xs[i]<hi; X.append(xs[i][k]); GG.append(gs[i][k])
X=np.concatenate(X); GG=np.concatenate(GG); o=np.argsort(X); X=X[o]; GG=GG[o]
from scipy.special import erfc as Erfc
P=lambda x: np.sqrt(np.pi/2)*Erfc(x/np.sqrt(2)); tX=P(X)-P(S3)
# interpolation in the variable Phi: refine by local affine formula
def Gf(x):
    x=np.asarray(x,float); j=np.clip(np.searchsorted(X,x)-1,0,len(X)-2); t=P(x)-P(S3); f=(t-tX[j])/(tX[j+1]-tX[j]); v=GG[j]*(1-f)+GG[j+1]*f; return np.where(x>=S3,0.,np.where(x>X[-1],np.nan,v))
FAR=[]
if __name__=="__main__":
    for i in range(NZ-1):
        U0=Unit(T[i],16); a=np.concatenate([S3-T[i]*np.linspace(1,1.0*T[i+1]/T[i]*1.0005,700)]); a=a[a>=1]; res=[]
        for aa in a:
            Ya=(S3-aa)/T[i]; bmax=min(aa+2/aa,S3+T[i]*1.35 if i==0 else S3+T[i]*1.1); b=np.concatenate([np.linspace(aa,S3,900)[3:],np.linspace(S3,bmax,700)[1:]]); Yb=(S3-b)/T[i]
            ym=U0.yM(Ya,Yb); m=S3-T[i]*ym; sc=f3*T[i]**5; E=(Gf(aa)+Gf(b)-2*Gf(m))/sc-2*U0.psih(np.full_like(Yb,Ya),Yb); E=np.where(m>=S3,np.nan,E); k=np.nanargmin(E); res.append((E[k],aa,b[k],m[k])); far=np.where((b-aa)>.08*T[i],E,np.nan); q=np.nanargmin(far); FAR.append((far[q],aa,b[q],m[q],i))
        res=np.array(res); k=res[:,0].argmin(); print("zone %d: min E/(c phi T^5) = %.2e at a=%.6f b=%.6f m=%.6f"%(i,*res[k]),flush=True)
    for x in (1.05,1.1,1.2,1.3,1.4,1.5,1.6,1.7): print("B(%.2f) = %.8f"%(x,cs*(P(x)-float(Gf(x)))))
    F=np.array(FAR)
    # pairs that are not close to the diagonal: E is (nearly) zero only for m in an arc
    for i in range(NZ-1):
        f=F[F[:,4]==i]; z=f[f[:,0]<3e-6]; print("zone %d, pairs with b-a>0.08T and E<3e-6: %d ; their m lie in [%s]"%(i,len(z)," ".join("%.4f"%q for q in np.unique(np.round(z[:,3],4))[:24])))
