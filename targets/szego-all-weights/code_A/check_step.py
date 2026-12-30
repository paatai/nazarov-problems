# Curated by Paata Ivanisvili
# Check of (2.3)/Lemma II.4: Lambda_A(J)=t(w)+Lambda_A(J^(1)) and D(J)=sum F_A(b)-sum F_A(a), for matrices with eigenvalues outside [-2,2]
from line_lib import *
from numpy.polynomial.legendre import leggauss
def m_real(co,x):   # m(x) for real x, |x|>2; co=(q0,p1,q1,...,p_n) then free
    r=np.sqrt(x*x-4)*np.sign(x); m=(-x+r)/2
    for i in range(len(co)//2-1,-1,-1): m=-1/(x-co[2*i]+co[2*i+1]**2*m)
    return m
def m_cut(co,x):
    m=(-x+1j*np.sqrt(4-x*x))/2
    for i in range(len(co)//2-1,-1,-1): m=-1/(x-co[2*i]+co[2*i+1]**2*m)
    return m
def FA(Wt,y):
    X,W=leggauss(80); s=np.sqrt(abs(y)-2)/2*(X+1); w=np.sqrt(abs(y)-2)/2*W; t=2+s*s
    return (w*Po.polyval(np.sign(y)*t,Wt.A)*s*np.sqrt(4+s*s)*2*s).sum()
def Lam(Wt,co):
    ok=np.abs(Wt.x)<2-1e-11; x=Wt.x[ok]; im=m_cut(co,x).imag; F0=(np.log(np.sqrt(4-x**2)/(2*im))*Wt.nu[ok]).sum()
    n=len(co)//2; N=n+1500; q=np.zeros(N); p=np.ones(N); q[:n]=co[0::2]; p[:n]=co[1::2]
    ev=np.linalg.eigvalsh(np.diag(q)+np.diag(p[:-1],1)+np.diag(p[:-1],-1)); ex=[e for e in ev if abs(e)>2+1e-7]
    return F0+sum(FA(Wt,e) for e in ex),ex
rng=np.random.default_rng(4)
for name,z in (("(2-x)^2",[2,2]),("x^4",[0]*4),("(2-x)^4(2+x)^2",[2]*4+[-2]*2),("(x-1)^2(2+x)^2",[1,1,-2,-2])):
    Wt=Weight([float(v) for v in z])
    for _ in range(3):
        co=np.array([v for i in range(3) for v in (rng.normal()*0.8,np.exp(0.25*rng.normal()))]); full=np.r_[co,[0,1.0]*(Wt.k+1)]
        L0,e0=Lam(Wt,co); L1,e1=Lam(Wt,co[2:]); t=tlocal(Wt,full[:2*Wt.k+2])
        print(name,"Lam(J)=%.8f  t+Lam(J1)=%.8f  ev(J):%s ev(J1):%s"%(L0,t+L1,np.round(e0,3),np.round(e1,3)))
