# Curated by Paata Ivanisvili
# Conjecture M*: I[B]=int Bx.R exp(-|x|^2/2)dnu with B=1+kap(1-C), C=covariance at the global maximum of Theta.
# Family: sum of Ncomp block Gaussians (variance S1 in k directions, S2 in n-k directions), all centred at 0,
# masses may be negative for the pair (removed, smeared) as in smear_test.py, plus free positive components.
import sys, numpy as np, warnings; warnings.filterwarnings("ignore")
k=int(sys.argv[1]); n=int(sys.argv[2]); s=float(sys.argv[3]); seed=int(sys.argv[4]); kapf=float(sys.argv[5]); rng=np.random.default_rng(seed)
lt=np.linspace(-18,18,721); taus=np.exp(lt); wt=taus*(lt[1]-lt[0]); mult=np.array([k,n-k]); kap=kapf*(s-1)/2
ZX,ZY,ZT=[g.ravel() for g in np.meshgrid(np.r_[0,np.geomspace(.05,40,18)],np.r_[0,np.geomspace(.03,30,8)],np.geomspace(1e-5,1e5,81),indexing='ij')]
TS=np.geomspace(1e-3,1e3,1201)
def Thv(X,Y,T,m,S):
    out=np.zeros(len(T))
    for mi,(a,b) in zip(m,S):
        v0=T+a; v1=T+b; out+=mi*np.exp(0.5*mult[0]*np.log(T/v0)+0.5*mult[1]*np.log(T/v1)-0.5*(X**2/v0+Y**2/v1)-0.5*s*np.log(T))
    return out
def evalI(m,S,t0,val):
    S=S/t0; m=m/(val*t0**(s/2)); tot=np.zeros((2,len(taus))); q11,q12,q22=1+1/taus,-1/taus,1/taus
    w=m*np.prod((1+S)**(-mult/2),1); C=np.sum(w[:,None]*S/(1+S),0)/w.sum()
    for i in range(len(m)):
        for j in range(len(m)):
            ex=np.zeros(len(taus)); va=[]
            for l in range(2):
                A,B=S[i,l],S[j,l]; det=(1+A*q11)*(1+B*q22)-A*B*q12**2; ex-=0.5*mult[l]*np.log(det); va.append(((1+B*q22)*A+A*q12*B)/det)
            for l in range(2): tot[l]+=m[i]*m[j]*np.exp(ex)*va[l]*mult[l]
    g=wt*tot*taus**(-(s+3)/2); B=1+kap*(1-C); h=B[:,None]*g
    return h.sum(),np.abs(h).sum(),g.sum(1),C
def build(x):      # x: unconstrained parameters -> positive measure
    L2=10**(1+7/(1+np.exp(-x[0]))); c0=1-0.5/(1+np.exp(-x[1])); a=c0/(1+np.exp(-x[2])); a2=a*np.exp(np.clip(x[3],-2,2)*0.3); b2=min(np.exp(np.clip(x[4],-4,6)),0.9*L2)
    e2=np.exp(np.clip(x[5],-8,4)); w0=0.0 if fl else np.exp(np.clip(x[6],-9,3))
    S=[[L2,w0],[b2,w0],[b2,w0+e2]]; dens=[c0,-a,a2]; sc=[1,1,1]
    for q in range((len(x)-7)//3):
        u=x[7+3*q:10+3*q]; S.append([np.exp(np.clip(u[0],-6,8)),np.exp(np.clip(u[1],-8,8))]); dens.append(np.exp(np.clip(u[2],-12,2)))
    S=np.array(S); f=np.array(dens)*S[:,0]**(k/2); f[3:]*=np.maximum(S[3:,1],1e-3)**((s-k)/2) if s>k else 1
    return f,S
def score(x):
    m,S=build(x); V=Thv(0*TS,0*TS,TS,m,S); i=V[1:-1].argmax()+1; v,t0=V[i],TS[i]
    if not 2e-3<t0<5e2: return 9,None
    if Thv(ZX,ZY,ZT,m,S).max()>v*(1+1e-6): return 9,None
    val,ab,parts,C=evalI(m,S,t0,v); return val/ab,(val,parts,C,S,m,t0)
import time; T=float(sys.argv[6]); fl=(abs(s-k)<1e-9); best=9; t1=time.time(); data=None
while time.time()-t1<T:
    x=rng.normal(size=7+3*rng.integers(0,4))*2; f,d=score(x)
    if f>8: continue
    for it in range(250):
        y=x+(rng.random(len(x))<0.4)*rng.normal(size=len(x))*0.6*np.exp(rng.normal()); g,e=score(y)
        if g<f: x,f,d=y,g,e
    if f<best: best,data=f,d
print("k",k,"n",n,"s",s,"kappa %.2f"%kap,"best ratio %.4f"%best,"I[B] %.5f"%data[0],"parts",data[1].round(4).tolist(),"C",data[2].round(3).tolist()); print("    S",data[3].round(3).tolist(),"m",data[4].round(3).tolist(),"t0 %.3f"%data[5])
