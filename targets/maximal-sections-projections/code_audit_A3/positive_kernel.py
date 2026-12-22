# Curated by Paata Ivanisvili
"""Tests for Section 6 of audit_hostile_A3.md (Lemma K): for g with G=theta g, W=g-A_d g,
   1/2 theta B_d Var g(St) = W G - R,   R(S) = int int G(S al) G(S be) r(al,be) dal dbe,   r = F + (be/al)(1-al^2) Kh,
   F = mean over psi of rho(u),  Kh = mean over psi of -rho'(u) sin^2 psi,  u = al be + sqrt((1-al^2)(1-be^2)) cos psi,  rho = c_d (1-u^2)^{(d-4)/2}.
(1) even d: the symmetrized r against the polynomial kernel obtained from the algebra theta x_i=r_i(x_{i+1}-x_i) (exact coefficients), at random points;
(2) all d=4..13: int int al^a be^b (r(al,be)+r(be,al))/2 = 1/2[(1/a+1/b) mu_a mu_b/mu_{a+b} - mu_a/a - mu_b/b], mu_a = E t^a (this is the identity for powers of S);
(3) the second formula  (1-al^2)(1-be^2) Kh = (1/pi) int_0^1 (-rho'(s)) [sqrt(D_s)_+ - sqrt(D_{-s})_+] ds,  D_s = 1-al^2-be^2-s^2+2 al be s;
(4) sup of r on a grid (boundedness, d>=6) and min of Kh (>=0)."""
import sys
import numpy as np
from fractions import Fraction as Q
from math import gamma, pi, sqrt
from positive_kernel_core import gl, rng, cd, mu, psi, FK


def r(d, al, be): F, K = FK(d, al, be); return F+be/al*(1-al**2)*K


def poly_kernel(d):                                    # exact coefficients M[i][j] of v_i v_j, v_i=A_{d-2i}G
    b = (d-4)//2; rr = [d-3-2*i for i in range(b+1)]; st = {('x', 0, 0): Q(1)}
    def add(D, k, c):
        if k[0] == 'v' and k[1] > k[2]: k = ('v', k[2], k[1])
        D[k] = D.get(k, Q(0))+c
    for q in rr:
        new = dict(st)
        for (t, i, j), c in st.items():
            c = c/q
            if t == 'x': add(new, ('v', i, j), c); add(new, ('x', i, j+1), c*rr[j]); add(new, ('x', i, j), -c*rr[j])
            else:
                for a, o in ((i, j), (j, i)): add(new, ('v', a+1, o), c*rr[a]); add(new, ('v', a, o), -c*rr[a])
        st = {k: v for k, v in new.items() if v}
    M = np.zeros((b+1, b+1))
    for (t, i, j), c in st.items():
        if t == 'x': assert i == 0                    # x_0-c vanishes at S
        else: M[i, j] += float(c)/2; M[j, i] += float(c)/2
    return M


for d in range(6, 21, 2):
    M = poly_kernel(d); b = (d-4)//2; al, be = rng.uniform(.02, .98, 40), rng.uniform(.02, .98, 40)
    V = lambda t: np.array([cd(d-2*i)*(1-t*t)**(b-i) for i in range(b+1)]); ex = np.einsum('ik,ij,jk->k', V(al), M, V(be)); my = (r(d, al, be)+r(d, be, al))/2
    print("(1) d=%2d: max difference %.1e, min of the kernel at 40 points %.3f" % (d, np.abs(ex-my).max(), ex.min()))
x = (gl[0]+1)/2; w = gl[1]/2; X = x*x*(3-2*x); Wt = w*6*x*(1-x)                  # nodes clustered at 0 and 1
A, B = np.meshgrid(X, X, indexing='ij'); W2 = np.outer(Wt, Wt)
for d in range(5, 14):
    Rk = r(d, A, B); e = 0
    for a in (.5, 1, 2, 3.7, 6):
        for b in (.5, 1, 2, 5):
            I = (W2*Rk*(A**a*B**b+A**b*B**a)).sum()/2; e = max(e, abs(I/(.5*((1/a+1/b)*mu(d, a)*mu(d, b)/mu(d, a+b)-mu(d, a)/a-mu(d, b)/b))-1))
    al, be = rng.uniform(0, 1, 30), rng.uniform(0, 1, 30); K = FK(d, al, be)[1]*(1-al**2)*(1-be**2); s = (np.arange(200000)+.5)/200000; e3 = 0
    for a1, b1, k in zip(al, be, K):
        D = lambda t: np.sqrt(np.maximum(1-a1**2-b1**2-t*t+2*a1*b1*t, 0)); e3 = max(e3, abs(np.mean((d-4)*cd(d)*s*(1-s*s)**((d-6)/2)*(D(s)-D(-s)))/pi-k))
    g = np.linspace(.002, .998, 250); GA, GB = np.meshgrid(g, g, indexing='ij'); F, Kh = FK(d, GA, GB, pi*(np.arange(120)+.5)/120); rr = F+GB/GA*(1-GA**2)*Kh
    print("(2) d=%2d: relative error of the moments %.1e;  (3) %.1e;  (4) min Kh %.1e, r between %.3g and %.3g (c_d=%.3g)" % (d, e, e3, Kh.min(), rr.min(), rr.max(), cd(d)), flush=True)
