# Curated by Paata Ivanisvili
# (1) Lemma III.4: |a_x(e^{-i(th0+t eps)})| against the Zakharov-Shabat limit.  (2) A=(2-y)^4: H_A/N_6.
import numpy as np
def amat(x0,x,E):  # transfer: returns |a| for real energy E=2cos(phi), x = dict array x[j], j=0..len-1 (even length)
    n=len(x)//2; p=1+x[0::2]/2; q=x[1::2]; phi=np.arccos(E/2)
    # right: psi_n=e^{-i phi n} for n>=n ; equation p_n psi_{n-1}=(E-q_n)psi_n-p_{n+1}psi_{n+1}
    P=np.r_[p,1.0]
    a=np.exp(-1j*phi*n); b=np.exp(-1j*phi*(n+1)) if False else None
    psi1=np.exp(-1j*phi*(n)); psi0=np.exp(-1j*phi*(n-1))*1.0
    # at site n-1.. use unknown psi_{n-1} from equation at n: p_n(=1) psi_{n-1}=(E)psi_n-psi_{n+1}
    up=np.exp(-1j*phi*n); u=np.exp(-1j*phi*(n-1))   # psi_n, psi_{n-1} (free there)
    for m in range(n-1,-1,-1):
        um=((E-q[m])*u-P[m+1]*up)/P[m]; up,u=u,um
    # now up=psi_0, u=psi_{-1} : psi_m=A e^{-i phi m}+B e^{i phi m}
    M=np.array([[1,1],[np.exp(1j*phi),np.exp(-1j*phi)]]); A,B=np.linalg.solve(M,np.array([up,u])); return abs(A)
def bump(X): 
    y=np.zeros_like(X); k=np.abs(X)<1; y[k]=np.exp(-1/(1-X[k]**2)); return y*np.e
def zs(f,g,th0,eps,X):
    k0=1j*np.exp(1j*th0)/np.sin(th0); c=0.5/np.tan(th0/2); h=X[1]-X[0]; Y=np.array([0,1.0+0j])
    for i in range(len(X)-1,0,-1):
        xm=(X[i]+X[i-1])/2; ff=f(np.array([xm]))[0]; gg=g(np.array([xm]))[0]
        w=1j*(eps+c*ff); M=np.array([[w,k0*gg],[np.conj(k0*gg),-w]]); s=np.sqrt(M[0,0]**2+abs(M[0,1])**2+0j)
        s=s if abs(s)>1e-12 else 1e-12; Y=(np.cosh(h*s)*np.eye(2)-np.sinh(h*s)/s*M) @ Y
    return abs(Y[1])
f=lambda X:1.5*bump(X-0.2)*np.cos(4*X); g=lambda X:(0.9+0.4j)*bump(X)
X=np.linspace(-2,2,4001)
for th0 in (0.7,np.pi/2,2.0):
    for eps in (0.3,-1.0,2.0):
        lim=zs(f,g,th0,eps,X); r=[]
        for t in (0.02,0.005,0.00125):
            N=int(2/t); j=np.arange(-2*N,2*N); xx=t*(f(t*j/2)+2*np.real(g(t*j/2)*np.exp(1j*th0*j)))
            # reindex so that first index is even
            r.append(amat(0,xx,2*np.cos(th0+t*eps)))
        print("th0=%.3f eps=%.1f limit %.5f  t->0:"%(th0,eps,lim),np.round(r,5))
