# Curated by Paata Ivanisvili
"""Consistency test with a local functional.  From the samples of mc_square.py: E = N_ES - (number of holes) = 2 N_ES - N_LS, which differs from the
Euler characteristic of {g >= l} in W only by a boundary term.  Its density is explicit, e(l) = l phi(l)/(4 pi), so the scaling rule of Theorem 1
predicts the slope -(l/2) e'(l) = -(l/2)(1-l^2) phi(l)/(4 pi) and Var E/(2H)^3 -> c0 l^2 (1-l^2)^2 phi(l)^2/(8 pi^3), c0 = log(1+sqrt2)+(1-sqrt2)/3.
usage: python3 ec_check.py file.npz H"""
import sys
import numpy as np
z = np.load(sys.argv[1]); H = float(sys.argv[2]); lev = z['lev']; Q = z['Q']; q = Q-Q.mean(); E = 2*z['NE']-z['NL']; S = len(Q)
phi = lambda u: np.exp(-u*u/2)/np.sqrt(2*np.pi); c0 = np.log(1+np.sqrt(2))+(1-np.sqrt(2))/3
print("level   mean E/area   e(l)      slope (+-se)          -(l/2)e'(l)    Var E/(2H)^3   predicted limit   (the same with pi^2 for pi^3)")
for l in (0.25, 0.5, 0.75, 1.0, 1.5, 2.0):
    i = int(np.argmin(abs(lev-l))); y = E[:, i]-E[:, i].mean(); b = (y*q).mean()/(q*q).mean(); r = y-b*q; se = np.sqrt((q*q*r*r).mean()/S)/(q*q).mean()
    v = c0*l*l*(1-l*l)**2*phi(l)**2/(8*np.pi**3)
    print(f"{l:5.2f}   {E[:, i].mean()/(4*H*H):9.5f}   {l*phi(l)/(4*np.pi):8.5f}   {b:9.5f}+-{se:.5f}   {-(l/2)*(1-l*l)*phi(l)/(4*np.pi):9.5f}   {y.var()/(2*H)**3:.3e}   {v:.3e}   {v*np.pi:.3e}")
