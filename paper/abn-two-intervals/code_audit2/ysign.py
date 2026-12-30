# Curated by Paata Ivanisvili
"""N131 paper audit 2: the function Y of Step 2 of Section 5: sign, equation (5.6), derivative at 0, and monotonicity of delta/X (Step 3)."""
import numpy as np
from ident import *
for c,be in ((.5,.05),(.5,.3),(.5,1.),(1.,.9)):
    o=Obj(c,be); om=2*pi*be; M=(o.w*o.t**2*o.pt).sum()/(o.w*o.pt).sum(); p0=o.psi(np.array([0.]))[0]; dirf=lambda z: np.array([np.sum(o.wy*o.Psi*e(-c*(v-o.y))/(v-o.y)) for v in z])/(2j*pi*o.lam)
    def Z(z): z=np.asarray(z,complex); return o.lam*np.where(abs(z)>.5*be,dirf(z),o.bt(np.where(abs(z)>.5*be,0,z)))-(1-o.lam)*o.b(z)
    s=np.concatenate([np.linspace(.02,3,150),np.linspace(3.1,60,200)]); Y=Z(-1j*s/2/pi).real; h=2e-3; F=[Z(-1j*(s+j*h)/2/pi).real for j in (-2,-1,0,1,2)]; d1=(F[0]-8*F[1]+8*F[3]-F[4])/(12*h); d2=(-F[0]+16*F[1]-30*F[2]+16*F[3]-F[4])/(12*h*h)
    r=(om**2+s**2)*d2+2*s*d1-(c*c*s*s+om**2*M)*Y-(1-o.lam)*c*c*p0*s; y=np.linspace(1e-4,be*(1-1e-5),4000)+1e-9; X=o.b(y).real; S=-o.b(y).imag; R=-o.bt(y).imag; de=o.lam*R-(1-o.lam)*S; q=de/X
    print("c=%.1f beta=%.2f: max Y=%.2e (<0), Y'(0)=%.4f, relative residual of (5.6) %.1e, min increment of delta/X %.1e (>0), min delta %.1e"%(c,be,Y.max(),(8*Z(np.array([-1j*h/2/pi]))[0].real-Z(np.array([-2j*h/2/pi]))[0].real)/(6*h),(abs(r)/(abs((c*c*s*s+om**2*M)*Y)+(1-o.lam)*c*c*p0*s)).max(),np.diff(q).min(),de.min()))
