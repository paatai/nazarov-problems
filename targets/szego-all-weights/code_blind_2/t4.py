# Curated by Paata Ivanisvili
"""Step 4a: H_A(x)/t^{2k+1} for x=t[f_nu(tj)+2g(tj)cos(theta j)], theta=pi/3, k=2, A=(y^2-1)^4(4-y^2)^4,
against c1*int xi^4 log|a(2xi;q_*)|^2 dxi (Lemma 9)."""
import numpy as np, mpmath as mp, time
from scipy.integrate import solve_ivp
from hA import *
mp.mp.dps=40
A=poly_from_factors([[-1,0,1]]*4+[[4,0,-1]]*4)
th=np.pi/3
def fnu(X,nu): return np.exp(-(X/2.0)**4)*np.cos(nu*X)
def g(X): return 0.6*np.exp(-X**2)
def run(nu,t):
    J=int(6.5/t)//2*2
    j=np.arange(-J,J+1)
    xs=[]
    T=mp.mpf(t)
    for jj in j:
        X=T*int(jj)
        c=[2,1,-1,-2,-1,1][int(jj)%6]  # 2cos(pi j/3)
        xs.append(T*(mp.e**(-(X/2)**4)*mp.cos(nu*X)+c*mp.mpf('0.6')*mp.e**(-X*X)))
    H=HA(xs,-J,A)
    return float(H/T**5)
def zs_energy(nu):
    ct=0.5/np.tan(th/2)
    s=np.linspace(-4,4,80001); fs=fnu(2*s,nu); F=np.concatenate([[0],np.cumsum((fs[1:]+fs[:-1])/2*np.diff(s))])
    q=g(2*s)*np.exp(2j*ct*F)/np.sin(th)
    # discretised ZS: product of exact steps
    xis=np.linspace(-14,14,1401); h=s[1]-s[0]
    st=8; qq=q[::st]; ss=s[::st]; hh=h*st
    a=np.ones(len(xis),complex); b=np.zeros(len(xis),complex)
    for i in range(len(ss)-1,0,-1):
        qm=q[i*st-st//2]; sm=ss[i]-hh/2
        k=np.abs(qm)*hh; ph=qm/abs(qm) if abs(qm)>0 else 1
        e=np.exp(2j*xis*sm)
        ch,sh=np.cosh(k),np.sinh(k)
        a,b=ch*a+ph*e*sh*b, np.conj(ph*e)*sh*a+ch*b
    I=np.trapezoid(xis**4*np.log(np.abs(a)**2),xis)
    A0=float((2.0)**4*(4-1)**4)  # A=(y-1)^4 (y+1)^4 (4-y^2)^4 near 1
    c1=(1/(2*np.pi))*4*np.sin(th)**2*A0*(2*np.sin(th))**4
    return c1*I
for nu in [0,2,4,6]:
    t0=time.time()
    print('nu',nu,'limit value',round(zs_energy(nu),4),' H/t^5:',[ (t,round(run(nu,t),4)) for t in [0.04,0.02,0.01]],round(time.time()-t0,1),'s')
