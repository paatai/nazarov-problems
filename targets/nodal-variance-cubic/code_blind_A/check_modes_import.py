# Tests (not proofs) of the two quantitative inputs on the sphere:
#  (i)  lambda_m = int_{B(x,C1 M/n)} e_m^2 dsigma >= c M/n^2 for |m|<=M  (mass of low modes)
#  (ii) ||Pi_x^M Pi_y^M||^2 <= C M^2/(n sin b), and |e_m| <= sqrt2 (r/2)^m/m!, r=(n+1/2) sin(theta)
import numpy as np
from math import lgamma,log,pi
def R_all(n,th):
    """R_m(theta), m=0..n: normalised so that R_0=P_n and R_0^2+2 sum R_m^2=1"""
    s=np.sin(th); c=np.cos(th); out=np.zeros((n+1,len(th)))
    for m in range(n+1):
        # start: sqrt((2m)!)/(2^m m!) s^m, then upward recurrence in degree, normalised by sqrt((l-m)!/(l+m)!)
        a=np.exp(.5*lgamma(2*m+1)-m*log(2)-lgamma(m+1)+m*np.log(np.maximum(s,1e-300))); b=np.zeros_like(a)
        for l in range(m,n):
            a,b=((2*l+1)*c*a-np.sqrt(max(l*l-m*m,0))*b)/np.sqrt((l+1)**2-m*m),a
        out[m]=a
    return out
