# Curated by Paata Ivanisvili.  Checks for finding M1: volumes of permutation-invariant bodies of constant width 2, and the first variation for M_2, M_3.
import numpy as np
from math import pi,sqrt,acos
from scipy.special import gammaln
def volM(n,N=200001):
    # |M_n| = sum_j binom(n,j) 2^-n * j kappa_j * int_0^{sqrt2} a^{j-1} kappa_{n-j} b(a)^{n-j} da,   b(a)=sqrt(4-a^2)-sqrt2
    k=lambda m: np.exp(m/2*np.log(pi)-gammaln(m/2+1))
    a=np.linspace(0,sqrt(2),N); b=np.maximum(np.sqrt(4-a*a)-sqrt(2),0); s=0
    from math import comb
    for j in range(n+1):
        if j==0: v=k(n)*(2-sqrt(2))**n
        else:
            y=j*k(j)*a**(j-1)*k(n-j)*b**(n-j); v=np.trapezoid(y,a)
        s+=comb(n,j)*2.0**-n*v
    return s
print("|M_2|=%.5f  Reuleaux triangle %.5f"%(volM(2),2*(pi-sqrt(3))))
print("|M_3|=%.5f  Meissner bodies  %.5f"%(volM(3),8*pi*(2/3-sqrt(3)/4*acos(1/3))))
print("|M_4|=%.5f"%volM(4))
# n=2: area of K_eps = (1/2) int (h_eps^2-h_eps'^2) dtheta, phi a bump symmetric about pi/4 supported in (0.2,pi/2-0.2)
N=400000; th=(np.arange(N)+0.5)*2*pi/N
def hM(th):
    c,s=np.cos(th),np.sin(th); h=np.full(N,-9.0)
    for A in np.linspace(0,1,2001):   # points (a,b) on a^2+(b+sqrt2)^2=4, put in all sign patterns: h = max over the curve of a|x_+|+b|x_-|
        a=sqrt(2)*A; b=sqrt(4-a*a)-sqrt(2); xp=np.sqrt(np.maximum(c,0)**2+np.maximum(s,0)**2); xm=np.sqrt(np.maximum(-c,0)**2+np.maximum(-s,0)**2)
        h=np.maximum(h,a*xp+b*xm)
    return h
h=hM(th)
def bump(x):
    y=np.zeros_like(x); m=np.abs(x)<1; y[m]=np.exp(-1/(1-x[m]**2)); return y
r=pi/4-0.2; ph=lambda t: bump(((t+pi)%(2*pi)-pi-pi/4)/r)
f=ph(th)-ph(th+pi); d=2*pi/N
print("width of M_2: max |h(u)+h(-u)-2| = %.1e"%np.max(np.abs(h+np.roll(h,N//2)-2)))
def area(H): Hp=(np.roll(H,-1)-np.roll(H,1))/(2*d); return 0.5*np.sum(H*H-Hp*Hp)*d
for e in (0.02,0.01,0.005): print("eps=%.3f  (area(K_eps)-area(M_2))/eps = %.5f   predicted -(sqrt2-(2-sqrt2)) int phi = %.5f"%(e,(area(h-e*f)-area(h))/e,-(2*sqrt(2)-2)*np.sum(ph(th))*d))
