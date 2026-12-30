# Curated by Paata Ivanisvili
# check of the mechanism of Theorem 10 on true extremal functions: S=[-l1,0] u [h,h+l2], Sigma = union of intervals
import mpmath as mp, numpy as np, sys, time
mp.mp.dps=60
def gl(n):
    x,w=np.polynomial.legendre.leggauss(n); X=[];WW=[]
    for x0 in x:
        z=mp.mpf(float(x0))
        for _ in range(4):
            p0=mp.mpf(1);p1=z
            for k in range(2,n+1): p0,p1=p1,((2*k-1)*z*p1-(k-1)*p0)/k
            d=n*(z*p1-p0)/(z*z-1); z-=p1/d
        p0=mp.mpf(1);p1=z
        for k in range(2,n+1): p0,p1=p1,((2*k-1)*z*p1-(k-1)*p0)/k
        d=n*(z*p1-p0)/(z*z-1); X.append(z);WW.append(2/((1-z*z)*d*d))
    return X,WW
def extremal(l1,l2,h,Sg,n1,n2):
    X1,W1=gl(n1);X2,W2=gl(n2)
    x=[-l1+l1*(t+1)/2 for t in X1]+[h+l2*(t+1)/2 for t in X2]; w=[l1*t/2 for t in W1]+[l2*t/2 for t in W2]; n=n1+n2
    # 1-K via complement is not available: use K directly with high precision
    A=mp.matrix(n,n); s=[mp.sqrt(t) for t in w]
    def k(d):
        if d==0: return mp.mpc(sum(b-a for a,b in Sg))
        return sum((mp.expjpi(2*b*d)-mp.expjpi(2*a*d))/(2j*mp.pi*d) for a,b in Sg)
    for i in range(n):
        for j in range(i+1):
            v=k(x[i]-x[j])*s[i]*s[j]; A[i,j]=v; A[j,i]=mp.conj(v)
    # largest eigenvalue by inverse iteration on (1-A)
    M=mp.eye(n)-A; LU=mp.LU_decomp(M) if False else None
    v=mp.matrix([mp.mpc(1) for _ in range(n)])
    Minv=mp.inverse(M)
    for _ in range(12):
        v=Minv*v; nn=mp.sqrt(sum(abs(t)**2 for t in v)); v=v/nn
    dl=1/nn
    f=[v[i]/s[i] for i in range(n)]
    return x,w,f,dl,n1
def F(x,w,f,xi,rng): return sum(w[i]*f[i]*mp.expjpi(-2*x[i]*xi) for i in rng)
if __name__=="__main__":
    l1,l2,h=[mp.mpf(t) for t in sys.argv[1:4]]; Sg=eval(sys.argv[4]); Sg=[(mp.mpf(a),mp.mpf(b)) for a,b in Sg]
    W=sum(b-a for a,b in Sg); L=l1+l2; T=L*W
    t0=time.time(); x,w,f,dl,n1=extremal(l1,l2,h,Sg,int(12+3.2*l1*max(abs(Sg[0][0]),abs(Sg[-1][1]))*2),int(12+3.2*l2*max(abs(Sg[0][0]),abs(Sg[-1][1]))*2))
    E=-mp.log(dl); print('T=%.3f E=%.4f E/(pi T)=%.4f (interval value approx %.4f)'%(T,E,E/(mp.pi*T),1-(mp.log(4*mp.sqrt(mp.pi)*mp.sqrt(mp.pi*T/2))/(mp.pi*T))),'time',round(time.time()-t0,1))
    sc=1/mp.sqrt(dl) # normalise int_{Sigma^c}|F|^2=1
    n=len(x); R=float(max(abs(Sg[0][0]),abs(Sg[-1][1])))
    xs=np.arange(-4*R-3,4*R+3,0.05); 
    out=[]
    for t in xs:
        a=F(x,w,f,mp.mpf(float(t)),range(n1))*sc; b=F(x,w,f,mp.mpf(float(t)),range(n1,n))*sc; out.append((float(mp.log(abs(a)+1e-30)),float(mp.log(abs(b)+1e-30)),float(mp.log(abs(a+b)+1e-30))))
    out=np.array(out); insig=np.array([any(float(a)<=t<=float(b) for a,b in Sg) for t in xs])
    for lev in (1.,2.,3.):
        g=(~insig)&(out[:,0]>lev)&(out[:,1]>lev); print('level e^%.0f: |B|=%.3f  bound L W/(2h)=%.3f  2W=%.3f'%(lev,g.sum()*.05,float(L*W/(2*h)),float(2*W)),'max log|F1| off Sigma %.3f, max log|F1|,|F2| on Sigma %.3f %.3f (E/2=%.3f)'%(out[~insig,0].max(),out[insig,0].max(),out[insig,1].max(),float(E/2)))
