# Curated by Paata Ivanisvili
# Paper audit 1, Theorem 1.3: the function T(a) of Section 7 by quadrature, its zeros, the tail (7.1), and T(1) = -2/(2-s) for m = 2 (Remark 8.6). Tests only.
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
def T(a,m,s):
    # own line: pv int_0^inf [k0(t)+k0(-t)] t^a dt
    k0=lambda t: np.sign(1-t)*abs(1-t)**(-s)+(1+t)**(-s)
    f=lambda v: (v**(-s)*((1-v)**a-(1+v)**a))
    A=quad(f,0,.5,limit=200)[0]                       # pv part near 1
    A+=quad(lambda t:(1-t)**(-s)*t**a,0,.5,limit=200)[0]+quad(lambda t:(1+t)**(-s)*t**a,0,1.5,limit=200)[0]
    A+=quad(lambda t:((1+t)**(-s)-(t-1)**(-s))*t**a,1.5,50,limit=400)[0]
    # tail 50..inf by substitution t=1/x
    A+=quad(lambda x:((1+x)**(-s)-(1-x)**(-s))*x**(s-a-2),0,1/50,limit=400)[0]
    for l in range(1,m):
        c=np.cos(np.pi*l/m); k=lambda t:(1-t*c)/(1-2*t*c+t*t)**((s+1)/2)
        A+=quad(lambda t:(k(t)+k(-t))*t**a,0,50,limit=400,points=[.5,1,2])[0]
        kk=lambda x:((x-c)/(1-2*x*c+x*x)**((s+1)/2)+(x+c)/(1+2*x*c+x*x)**((s+1)/2))*x**(s-a-2)
        A+=quad(kk,0,1/50,limit=400)[0]
    return A
if __name__=='__main__':
    for m in (2,3,4,6):
        row=[]
        for s in (1.05,1.1,1.3,1.42505,1.5,1.7,1.9,1.95):
            z=brentq(lambda a:T(a,m,s),1e-6,s-1e-3); row.append((s,round(z,4)))
        print('m',m,row)
    print('T(s-1), m=2, s=1.42505:',T(.42505,2,1.42505)); 
    # number of zeros of T on (0,s)
    for m in (2,3,5):
        for s in (1.1,1.5,1.9):
            aa=np.linspace(0,s-.01,60); v=np.array([T(a,m,s) for a in aa]); print(m,s,'T(0)=%.4f'%v[0],'sign changes',int((np.diff(np.sign(v))!=0).sum()))
    for m,s in ((2,1.3),(3,1.5),(5,1.8)):
        g=lambda t:sum((1-t*c)/(1-2*t*c+t*t)**((s+1)/2)+(1+t*c)/(1+2*t*c+t*t)**((s+1)/2) for c in np.cos(np.pi*np.arange(m)/m))
        print('m %d s %.1f: g(t) t^(s+1) at t = 10, 100, 1000: %.5f %.5f %.5f; -m(s-1) = %.5f; T(1) = %.6f'%(m,s,g(10)*10**(s+1),g(100)*100**(s+1),g(1000)*1000**(s+1),-m*(s-1),T(1.0,m,s)),('; -2/(2-s) = %.6f'%(-2/(2-s))) if m==2 else '')
