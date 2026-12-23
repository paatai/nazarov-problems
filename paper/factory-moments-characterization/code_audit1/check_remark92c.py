# Curated by Paata Ivanisvili
# Independent control of Remark 9.2(c) and Proposition 1.9(a) (evidence only)
import numpy as np, math, sys
def cheb_nodes(q): 
    k=np.arange(q+1); return np.cos((2*k+1)*np.pi/(2*q+2))
def bn(f,m,y,q,G=161):
    """upper estimate of b_m(f;y): error of interpolation at Chebyshev nodes (within the Lebesgue constant of the best error)"""
    v=y*(1-y); D=np.maximum(np.sqrt(v/m),1/m); lo=np.maximum(0,y-D); hi=np.minimum(1,y+D)
    c=(lo+hi)/2; h=(hi-lo)/2; t=np.cos(np.linspace(0,np.pi,G)); nd=cheb_nodes(q)
    F=f(c[:,None]+h[:,None]*nd[None,:]); T=np.polynomial.chebyshev.chebvander(nd,q); co=np.linalg.solve(T,F.T)
    P=np.polynomial.chebyshev.chebvander(t,q)@co
    return np.max(np.abs(f(c[:,None]+h[:,None]*t[None,:]).T-P),axis=0)
th=lambda p:np.arcsin(np.sqrt(p))
def bnd(f,dq,m,y,q):
    """b_m(f;y) from above: derivative bound if m*y>=64, else direct interpolation error"""
    v=y*(1-y); D=np.maximum(np.sqrt(v/m),1/m); lo=np.maximum(y-D,1e-300); hi=np.minimum(1,y+D); h=(hi-lo)/2
    A=np.maximum(np.abs(dq(lo)),np.abs(dq(hi)))*h**(q+1)/(2**q*math.factorial(q+1))
    out=np.where(m*y>=64,A,0.0); k=m*y<64
    if k.any(): out[k]=bn(f,m,y[k],q)
    return out
def Ssum(f,dq,alpha,q,p,c=1.0,extra=40,ny=81):
    s=0; v=p*(1-p); n0=max(0,math.ceil(math.log2(1/v))); tp=th(p); e=n0
    while True:
        n=2.0**e; best=0
        for i in range(0,extra):
            m=n*2.0**i; r=c*math.sqrt(math.log(5+i)/n)
            t=np.linspace(max(tp-r,1e-15),min(tp+r,math.pi/2-1e-9),ny); y=np.sin(t)**2; y=y[n*y*(1-y)>=1]
            if len(y): best=max(best,bnd(f,dq,m,y,q).max())
        x=n**alpha*best; s+=x; e+=1
        if (n*v>1e3 and x<1e-4*s) or e>n0+120: return s
def dpow(a,k):
    c=1.0
    for j in range(k): c*=(a-j)
    return lambda x:.5*c*x**(a-k)
def dlog(k): # derivative of order k>=2 of x(1-log x)/2
    return lambda x:.5*(-1)**(k-1)*math.factorial(k-2)*x**(1.0-k)*1.0
tests=[("x^0.3/2",lambda x:.5*x**.3,.3,0),("x^0.5/2",lambda x:.5*x**.5,.5,1),("x^0.8/2",lambda x:.5*x**.8,.8,1),
 ("x^1.5/2",lambda x:.5*x**1.5,1.5,3),("x^2.3/2",lambda x:.5*x**2.3,2.3,4),("x^3.7/2",lambda x:.5*x**3.7,3.7,7)]
for name,f,a,q in tests:
    print(f"{name:10s} alpha {a} q {q}",[f"{p:.0e}:{Ssum(f,dpow(a,q+1),a,q,p):.3f}" for p in (3e-1,3e-2,1e-3,1e-5,1e-7,1e-10)],flush=True)
f=lambda x:.5*x*(1-np.log(np.maximum(x,1e-300)))
print("x log(e/x)/2 alpha 1 q 2",[f"{p:.0e}:{Ssum(f,dlog(3),1.0,2,p):.3f}" for p in (3e-1,3e-2,1e-3,1e-5,1e-7,1e-10)])
