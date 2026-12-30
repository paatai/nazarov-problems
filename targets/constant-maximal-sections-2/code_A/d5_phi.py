# Curated by Paata Ivanisvili
# Phi(X,s,sigma) = sum_{j>=1} [P_{j-1}(X)-P_{j+1}(X)] P_j(s) P_{3j+1}(sigma)  versus  Phi_0 + v1 e1 + v2 e2 and the remainder bound.
import numpy as np
K0=2/(np.pi*np.sqrt(3))
def P(n,x):
    a,b=np.ones_like(x),x
    if n==0: return a
    for l in range(1,n): a,b=b,((2*l+1)*x*b-l*a)/(l+1)
    return b
def G(X,z):
    y=np.abs(z); return np.sign(z)*((1+X)*np.sin(y/2)-np.sqrt(2)*np.sqrt(np.maximum(X-np.cos(y),0)))
def Phi0(X,a,eta): return K0/np.sqrt(np.cos(a)*np.cos(eta))*(G(X,a+3*eta)-G(-X,3*eta-a))
def main(j,a,eta):
    N=j+0.5; return K0/N*np.cos(N*(np.pi/2-a)-np.pi/4)*np.cos(3*N*(np.pi/2-eta)-np.pi/4)/np.sqrt(np.cos(a)*np.cos(eta))
def e(j,a,eta): return P(j,np.sin(a))*P(3*j+1,np.sin(eta))-main(j,a,eta)
def v(j,X): return P(j-1,X)-P(j+1,X)
def series(X,a,eta,J=6000,Jd=None):
    # sum with main parts removed (absolutely convergent), plus Phi_0
    s=np.sin(a); sg=np.sin(eta); tot=Phi0(X,a,eta); 
    Xa,Xb=np.ones_like(X),X*1.0; sa,sb=np.ones_like(s),s*1.0; ga,gb=np.ones_like(sg),sg*1.0
    # recurrences: X-Legendre up to J+1, s up to J, sigma up to 3J+1
    PX=[Xa,Xb]; n=1
    Ps_prev,Ps=sa,sb; g_prev,g=ga,gb; m=1
    for j in range(1,J+1):
        while m<3*j+1: g_prev,g=g,((2*m+1)*sg*g-m*g_prev)/(m+1); m+=1
        PX.append(((2*j+1)*X*PX[1]-j*PX[0])/(j+1)); vj=PX[0]-PX[2]; PX.pop(0)
        tot=tot+vj*(Ps*g-main(j,a,eta)); Ps_prev,Ps=Ps,((2*j+1)*s*Ps-j*Ps_prev)/(j+1)
    return tot
def Rbound(a,eta,S3=0.2025): return K0/np.sqrt(np.cos(a)*np.cos(eta))*S3*((np.tan(a)+np.tan(np.abs(eta))/3)/4+5/72*np.maximum(a,3*np.abs(eta)))
if __name__=="__main__":
    rng=np.random.default_rng(1); M=4000
    Psi=rng.uniform(0.02,np.pi-0.02,M); a=rng.uniform(0.002,1.5,M); eta=rng.uniform(-1,1,M)*np.arcsin(2*np.sin(a/3)); X=np.cos(Psi)
    F=series(X,a,eta,J=400); A=Phi0(X,a,eta); B=A+v(1,X)*e(1,a,eta)+v(2,X)*e(2,a,eta); R=Rbound(a,eta)
    print("max |Phi-Phi0|/(K0 scale)",np.max(np.abs(F-A)/(K0*np.tan(a))),"max |Phi-B|/R",np.max(np.abs(F-B)/R)," max|Phi-A|/A typical",np.median(np.abs(F-A)/np.abs(A)))
    # direct check against the plain series at a few points
    for i in range(3):
        x,aa,ee=X[i:i+1],a[i:i+1],eta[i:i+1]; J=3000; tot=0; s=np.sin(aa); sg=np.sin(ee)
        PX=[np.ones(1),x]; p0,p1=np.ones(1),s; g0,g1=np.ones(1),sg; m=1
        for j in range(1,J+1):
            while m<3*j+1: g0,g1=g1,((2*m+1)*sg*g1-m*g0)/(m+1); m+=1
            PX.append(((2*j+1)*x*PX[1]-j*PX[0])/(j+1)); tot=tot+(PX[0]-PX[2])*p1*g1*np.exp(-(j/(0.6*J))**4); PX.pop(0); p0,p1=p1,((2*j+1)*s*p1-j*p0)/(j+1)
        print("Psi %.3f a %.3f eta %.3f plain %.6f  accelerated %.6f  Phi0 %.6f"%(Psi[i],aa[0],ee[0],tot[0],F[i],A[i]))
