"""Lemma 7.4, n=2: for theta in supp nu, |theta|=1, int log|w| k(theta,w) dnu(w) summed over the cone equals (n-1) int (U-U(0)) dsigma,
k(theta,w)=|theta-w|^{-1}-|w|^{-1}+theta.(theta-w)/|theta-w|^3.
(A) w in the flat plane R^2 containing theta: value 0.   (B) w in the orthogonal plane (two orthogonal planes in R^4): value gamma_2=2 pi.
In (A) the angular average of k over |w|=q is 2J+q J'-1/q, J(q)=average of |theta-w|^{-1}=2/(pi(1+q)) K(4q/(1+q)^2)."""
import warnings
import numpy as np
warnings.simplefilter('ignore')
from scipy.special import ellipk
from scipy.integrate import quad
J = lambda q: 2/(np.pi*(1+q))*ellipk(4*q/(1+q)**2)
def dJ(q):
    h = 1e-5*min(q, abs(q-1)); return (J(q-2*h)-8*J(q-h)+8*J(q+h)-J(q+2*h))/(12*h)
f = lambda q: np.log(q)*(2*J(q)+q*dJ(q)-1/q)*2*np.pi*q
pts = [(1e-9, .1), (.1, .5), (.5, .9), (.9, .99), (.99, 1-1e-7), (1+1e-7, 1.01), (1.01, 1.1), (1.1, 2), (2, 10), (10, 100), (100, 2000)]
A = sum(quad(f, a, b, limit=200)[0] for a, b in pts)
tailA = -np.pi/2*(np.log(2000.)+1)/2000.        # integrand ~ -(pi/2) log q/q^2 for q>2000
print("(A) same plane:       %.5f   (expected 0)" % (A+tailA))
g = lambda q: q*np.log(q)*((1+q*q)**-0.5-1/q+(1+q*q)**-1.5)
B = 2*np.pi*sum(quad(g, a, b, limit=200)[0] for a, b in [(0, 1), (1, 10), (10, 100), (100, 1e4)])
tailB = np.pi*(np.log(1e4)+1)/1e4                # integrand ~ pi log q/q^2 for q>10^4
print("(B) orthogonal plane: %.5f   (expected gamma_2 = 2 pi = %.5f)" % (B+tailB, 2*np.pi))
