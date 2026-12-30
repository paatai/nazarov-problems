# Curated by Paata Ivanisvili
# Integrator's check of the normalization of the limit energies (paper/simon-one-critical-point, remarks after Prop. 5.2 and 8.4).
# (1/2pi) int xi^{2m} log|a(xi;q)|^2 dxi  against the local densities for m=1,2 (Zakharov-Shabat), and
# int_0^oo k^6 log|a(k;V)|^2 dk against (pi/128) int (V''^2+10 V V'^2+5 V^4) dx for V>=0 (Schroedinger, no eigenvalues).
import numpy as np
X=7.0; n=3000; h=2*X/n; x=-X+h*np.arange(n+1)
def rk4_left(f,Y):                      # integrate from +X to -X ; f(xpos,Y) = Y'
    for i in range(n,0,-1):
        xi=x[i]; k1=f(xi,Y); k2=f(xi-h/2,Y-h/2*k1); k3=f(xi-h/2,Y-h/2*k2); k4=f(xi-h,Y-h*k3)
        Y=Y-h/6*(k1+2*k2+2*k3+k4)
    return Y
q =lambda t: 0.9*np.exp(-t*t)*(1+0.6j*t)+0.4*np.exp(-(t-1.5)**2)
s=np.linspace(-14,14,561); ds=s[1]-s[0]
Y=np.array([0*s,0*s+1],dtype=complex)
Y=rk4_left(lambda t,Y: np.array([-q(t)*np.exp(1j*s*t)*Y[1],-np.conj(q(t))*np.exp(-1j*s*t)*Y[0]]),Y)
la=np.log(np.abs(Y[1])**2)
Q=q(x); d=lambda u: np.gradient(u,h,edge_order=2)
hh=h; D1=lambda t: (q(t+1e-3)-q(t-1e-3))/2e-3; D2=lambda t: (q(t+1e-3)-2*q(t)+q(t-1e-3))/1e-6
Q1=D1(x); Q2=D2(x); r1=2*np.real(np.conj(Q)*Q1)
E1=np.sum(np.abs(Q1)**2+np.abs(Q)**4)*h
E2=np.sum(np.abs(Q2)**2+6*np.abs(Q)**2*np.abs(Q1)**2+r1**2+2*np.abs(Q)**6)*h
print("ZS  m=1:",np.sum(s**2*la)*ds/(2*np.pi),E1)
print("ZS  m=2:",np.sum(s**4*la)*ds/(2*np.pi),E2)
# Schroedinger equation: exact solution on cells with constant potential (so |a|^2-|b|^2=1 up to rounding)
V0=lambda t: 0.9*np.exp(-t*t)+0.7*np.exp(-2*(t-1.4)**2)
n=4000; h=2*X/n; xm=-X+h*(np.arange(n)+0.5); x=-X+h*np.arange(n+1)
k=np.linspace(0.0125,10,800); dk=k[1]-k[0]
def scat(s):
    p=np.exp(-1j*k*X); d=-1j*k*p
    for i in range(n-1,-1,-1):
        kap=np.sqrt((k*k-s*V0(xm[i])).astype(complex)); c=np.cos(kap*h); sn=np.sin(kap*h)/kap
        p,d=c*p-sn*d, kap*kap*sn*p+c*d
    b=(1j*k*p+d)/(2j*k)*np.exp(1j*k*X)
    return np.sum(k**6*np.log1p(np.abs(b)**2))*dk*128/np.pi
S=np.array([0.25,0.5,0.75,1.0]); v=np.array([scat(t) for t in S])
c=np.linalg.lstsq(np.vander(S,5,increasing=True)[:,2:5],v,rcond=None)[0]
V=V0(x); V1=np.gradient(V,h,edge_order=2); V2=np.gradient(V1,h,edge_order=2)
J=np.array([np.sum(V2**2)*h,np.sum(V*V1**2)*h,np.sum(V**4)*h])
print("KdV: coefficients of V''^2, V V'^2, V^4 fitted from the scattering side:",c/J,"(expected 1, 10, 5)")
