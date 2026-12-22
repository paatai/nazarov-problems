# Curated by Paata Ivanisvili
import numpy as np
# direct check: concentric circles r_i=phi^{-2 i}, density 1: field of K at points of circle 0 (average of both sides) and p.v.
phi=(1+5**.5)/2; x=phi**-2
N=4000
def K(d): return np.conj(d)/d**2
for th0 in (0.3,1.1):
    z=np.exp(1j*th0); u=0
    for i in range(0,40):
        r=x**i
        if i==0:
            th=th0+2*np.pi*(np.arange(N)+0.5)/N
        else: th=2*np.pi*np.arange(N)/N
        w=r*np.exp(1j*th); u+=K(z-w).sum()*2*np.pi*r/N
    print("field on outermost circle",u)
    # field at a point on circle index 3 including outer circles
    z=x**3*np.exp(1j*th0); u=0
    for i in range(0,45):
        r=x**i
        th=(th0 if i==3 else 0)+2*np.pi*(np.arange(N)+0.5)/N
        w=r*np.exp(1j*th); u+=K(z-w).sum()*2*np.pi*r/N
    print("field on circle 3",u)
