# Curated by Paata Ivanisvili
# Floating-point check (evidence only) of the vertex model M(w) = e^w (1 + 2 e^{3w} cos(r w + i lam)).
import numpy as np
from scipy.optimize import brentq
def M(w,r,l): return np.exp(w)*(1+2*np.exp(3*w)*np.cos(r*w+1j*l))
def dl(w,r,l):
    c,s=np.cos(r*w+1j*l),np.sin(r*w+1j*l); N=1+2*np.exp(3*w)*c
    return 1+2*np.exp(3*w)*(3*c-r*s)/N
for r in (0.90,2**-0.1,0.96,1.0):
    K=lambda x:1+np.exp(3*x)*(8*np.cos(r*x)-2*r*np.sin(r*x)); xs=brentq(K,np.arctan(4/r)/r,np.pi/2/r)
    xb=brentq(lambda x:1+2*np.exp(3*x)*np.cos(r*x),np.pi/2/r,np.pi/r*.9)
    Ee=np.exp(3*xs)*np.cos(r*xs); a1=-(1+8*Ee)/(r*(1+2*Ee)); p=(7+(32+2*r*r)*Ee)/(1+2*Ee)
    out=[]
    for lam in (0.02,-0.02):
        w=xs+0j
        for _ in range(50):                       # Newton for M'=0
            h=1e-6; f=dl(w,r,lam); w-=f/((dl(w+h,r,lam)-dl(w-h,r,lam))/(2*h))
        s=w; z=s-1e-4                              # follow the descending separatrix downwards
        g=np.conj(dl(z,r,lam))
        while z.real>-4:
            g=np.conj(dl(z,r,lam)); k=-g/abs(g); g2=np.conj(dl(z+.0005*k,r,lam)); z+=.001*(-g2/abs(g2))
        out.append(z.imag/lam)
    # ascending separatrix to the right side
    z=xs+1e-4j; mx=0; ok=True
    while z.imag<4 and mx<200000:
        g=np.conj(dl(z,r,0)); ok&=(g.imag>0 and z.real>=xs-1e-9); z+=.001*g/abs(g); mx+=1
    print('r=%.4f x_s=%.4f x_b=%.4f  V_yy(s)=%.3f  alpha\'(0)=%.4f  measured y(-4)/lambda = %.4f, %.4f  right separatrix ok:%s ends at x=%.2f'%(r,xs,xb,p,a1,out[0],out[1],ok,z.real))
