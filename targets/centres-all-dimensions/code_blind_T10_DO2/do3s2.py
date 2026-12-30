# Curated by Paata Ivanisvili
# constants for statement 2 of DO3
import numpy as np
from math import *
from scipy.integrate import quad
from do3b import S
c=0.6896416352122605; s0=1.25*c; t0=sqrt(1-s0*s0); T=lambda t: sqrt(1-t*t) if t<=t0 else s0*(1-t)/(1-t0)
q=lambda f: 2*(quad(f,0,t0)[0]+quad(f,t0,1)[0])
m=q(lambda t:T(t)**3/3); print('J check',q(lambda t:T(t)**4/4-c*T(t)**3/3),'mass',m)
E1=q(lambda t:T(t)**2/2)/m; E2=q(lambda t:(1+t*t)*T(t))/m; print('E[1/s]',E1,'E[(1+t^2)/s^2]',E2)
h=1e-3; S0=S(0,0,0)[0]; d=(S(h,0,0)[0]-S(-h,0,0)[0])/(2*h); b1=1-d; print('dS/dh',d,'b1',b1)
k=(c/2*(E2+1)-b1*E1)/4; print('kappa*',k,'4kappa*',4*k,'c/2',c/2)
# direct check of the w-coefficient with S(0,w,0): (b1^2/(2c)-c/2) w^2
print((b1*b1/(2*c)-c/2), (S(0,.02,0)[0]-S0)/.0004)
