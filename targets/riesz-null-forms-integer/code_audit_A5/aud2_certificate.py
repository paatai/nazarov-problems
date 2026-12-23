"""The certificate (iii) of Proposition 5.1 as stated: Pi(160+X,e) [(9X+1440+e)(3X^2+960X+76800+10e)]^40 has only non-negative
coefficients and a positive constant term.  (The exponent 35 is enough, 30 is not.)"""
import json, os
from fractions import Fraction as Fr
from math import factorial
from flint import fmpq, fmpq_mpoly_ctx, Ordering
data = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'code_A5', 'form15.json'))); H, K = 8, 3
ctx = fmpq_mpoly_ctx.get(('X', 'e'), Ordering.lex); X, e = ctx.gens()
def Pi(x):
    out = 0*X
    for k, v in data['beta'].items():
        u, w = map(int, k.split(',')); b = Fr(v)
        if u+w < 2: continue
        A, B = X**0, 0*X
        for j in range(w, u): A, B = A*(x+j)-e*B, A+B*(x+j)
        for j in range(-K, w): B = B*((x+j)**2+e)
        q = b*factorial(H-2)/factorial(u+w-2); out = out+fmpq(q.numerator, q.denominator)*B
    return out
g = (9*X+1440+e)*(3*X**2+960*X+76800+10*e); p = Pi(X+160)
def test(k):
    f = p*g**k; c = f.coeffs(); return len(c), min(c) >= 0, f.leading_coefficient() > 0, dict(f.terms()).get((0, 0), 0) > 0
for k in (40, 35, 30): print('k=%d: number of terms, all coefficients >= 0, (leading > 0), constant term > 0:' % k, test(k))
