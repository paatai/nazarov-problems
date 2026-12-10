"""Numerical evidence only.  Half-line lemma (HL): for all m and u with u(0)=0,
   int_0^inf D_m(m+u) phi <= int_0^inf |u'|^p phi,   D_m(y)=|y|^p-|m|^p-p|m|^{p-2} m (y-m).
Test 1: u = c*x (c=+1 or -1), m in a grid.   Test 2: optimize over piecewise-linear u for fixed m.
"""
import numpy as np
from scipy.integrate import quad
from scipy.optimize import minimize
import sys

def D(m, y, p):
    return np.abs(y)**p - abs(m)**p - p*abs(m)**(p-2)*m*(y-m) if m != 0 else np.abs(y)**p

phi = lambda x: np.exp(-x*x/2)/np.sqrt(2*np.pi)

def lin_ratio(p, m, c):
    f = lambda x: D(m, m + c*x, p)*phi(x)
    pts = [abs(m/c)] if m*c < 0 else None
    val = quad(f, 0, np.inf, points=None, limit=200)[0] if pts is None else (quad(f, 0, pts[0], limit=200)[0] + quad(f, pts[0], np.inf, limit=200)[0])
    return val/(abs(c)**p*0.5)

if __name__ == '__main__':
    for p in [1.99, 1.9, 1.7, 1.5]:
        worst = (0, None)
        for m in np.concatenate([np.linspace(-6, 6, 241)]):
            for c in [1.0, -1.0]:
                r = lin_ratio(p, m, c)
                if r > worst[0]:
                    worst = (r, (m, c))
        print(f"p={p}: linear u: max ratio {worst[0]:.6f} at (m,c)={worst[1]}", flush=True)
