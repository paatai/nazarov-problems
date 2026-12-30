# Curated by Paata Ivanisvili
"""Corrected tail kernels F_k+p, F_k(s)=s^{k/2}(1-3s/4)/(1-s)^{5/2} (SYSTEM.md, Section 7). The polynomials p and lam0, lam1 are read from data/kernels.json (found by
linear programming) and verified here:  (a) all multipliers of F_k+p in degrees 0,2,..,k-2 on S^{n-1} are nonnegative (exact rationals);
(b) |F_k+p| <= F_k [1-(1-s)^m]^3+lam0+lam1 s on [0,1) (exact polynomials, certified root isolation).  Scale: p=n^{-k/2} sum c_l (n s)^l, lam0=l0 n^{-k/2}, lam1=l1 n^{1-k/2}."""
import json, os
from flint import arb, fmpq, fmpq_poly, fmpz_poly
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def mean_pow(n, j):          # <t^{2j}> on S^{n-1}
    r = fmpq(1)
    for i in range(j): r *= fmpq(2*i+1, n+2*i)
    return r
def mult(n, j, i):           # multiplier of t^{2j} in degree 2i
    if i > j: return fmpq(0)
    r = mean_pow(n, j)
    for p in range(i): r *= fmpq(2*j-2*p, n+2*j+2*p)
    return r
def fcoef(i):                # coefficient of s^i in (1-3s/4)/(1-s)^{5/2} = (3/2)_i/i! (1+i/6)
    r = fmpq(1)
    for l in range(i): r *= fmpq(2*l+3, 2*(l+1))
    return r*fmpq(6+i, 6)

def rat(z): return fmpq(*[int(q) for q in z.split('/')])
_data = None
def stored(n, k):
    """list of (m, c, l0, l1) for dimension n"""
    global _data
    if _data is None: _data = json.load(open(os.path.join(HERE, 'data', 'kernels.json')))['kernels']
    return [(m, [rat(z) for z in c], rat(l0), rat(l1)) for m, c, l0, l1 in _data[str(n)][str(k)]]

def verify(n, k, m, c, l0, l1):
    h = k//2; assert len(c) == h
    # multipliers of n^h(F+p): sum over powers <=40 (all positive, truncation is a lower bound)
    for i in range(h):
        t = sum((fcoef(j)*mult(n, h+j, i) for j in range(0, 40)), fmpq(0))*fmpq(n)**h
        t += sum((c[l]*fmpq(n)**l*mult(n, l, i) for l in range(h)), fmpq(0))
        if t < 0:
            return False
    # sign conditions on [0,1): exact polynomials in z=sqrt(1-s); certified root isolation
    z = fmpq_poly([0, 1]); one = fmpq_poly([1]); s_ = one-z*z; ns = s_*n; w = z**(2*m)
    P = fmpq_poly([0])
    for l in range(h-1, -1, -1): P = P*ns+fmpq_poly([c[l]])
    lam = fmpq_poly([l0])+ns*l1; base = ns**h*(one-s_*fmpq(3, 4))
    f1 = (lam+P)*z**5+base*(one+(one-w)**3)
    f2 = lam-P-base*z**(2*m-5)*(one*3-w*3+w*w)
    for ff in (f1, f2):
        if not (ff(fmpq(1, 2)) > 0 and ff(fmpq(1)) > 0 and ff(fmpq(0)) >= 0): return False
        num = ff.numer(); k0 = 0
        while num[k0] == 0: k0 += 1
        num = fmpz_poly([num[i] for i in range(k0, num.degree()+1)])     # factor z^k0 removed
        for r, mu in num.complex_roots():
            if r.imag.contains(0) and bool(r.real > -arb(1)/10**6) and not bool(r.real > 1):
                return False
    return True
