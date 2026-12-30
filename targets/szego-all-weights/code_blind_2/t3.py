# Curated by Paata Ivanisvili
"""Lemma G: |a_x(e^{-i(theta+t xi)})| against the Zakharov-Shabat coefficient |a(2 xi; q_*)|"""
import numpy as np
from scipy.integrate import solve_ivp
def f(X): return 0.8*np.exp(-(X-0.3)**2)*np.cos(3*X)
def zeta(X): return (0.7+0.4j)*np.exp(-X**2/1.5)*np.exp(0.7j*X)
def trans(theta,xi,t):
    J=int(9/t)//2*2+4
    j=np.arange(-J,J+3)
    x=t*(f(t*j)+2*np.real(zeta(t*j)*np.exp(-1j*theta*j)))
    X=lambda m: x[m+J]
    phi=theta+t*xi; y=2*np.cos(phi)
    n1=J//2; n0=-J//2+1
    un1=np.exp(-1j*phi*(n1+1)); un=np.exp(-1j*phi*n1)
    n=n1
    while n>n0:
        p=1+X(2*n)/2; pp=1+X(2*n+2)/2; q=X(2*n+1)
        um=((y-q)*un-pp*un1)/p
        un1,un=un,um; n-=1
    # un=u_n, un1=u_{n+1}: u=a e^{-i phi n}+b e^{i phi n}
    M=np.array([[np.exp(-1j*phi*n),np.exp(1j*phi*n)],[np.exp(-1j*phi*(n+1)),np.exp(1j*phi*(n+1))]])
    a,b=np.linalg.solve(M,np.array([un,un1]))
    return abs(a),abs(a)**2-abs(b)**2
def zs(theta,xi):
    ct=0.5/np.tan(theta/2)
    # F(X)=int_{-inf}^X f(2s) ds
    def rhs(X,Y):
        A,B,F=Y
        qs=-(1j/np.sin(theta))*np.exp(-1j*theta)*zeta(2*X)*np.exp(2j*ct*np.real(F))
        return [qs*np.exp(2j*xi*X)*B, np.conj(qs)*np.exp(-2j*xi*X)*A, f(2*X)]
    # F needs value at right end
    s=np.linspace(-6,6,200001); FR=np.trapezoid(f(2*s),s)
    sol=solve_ivp(rhs,[6,-6],[1+0j,0j,FR+0j],rtol=1e-10,atol=1e-12)
    return abs(sol.y[0,-1])
for theta in [1.1,2.0,np.pi/2,0.6]:
    for xi in [-1.0,0.0,0.7]:
        print(round(theta,3),xi,'ZS',round(zs(theta,xi),6),[tuple(np.round(trans(theta,xi,t),6)) for t in [0.02,0.005,0.00125]])
