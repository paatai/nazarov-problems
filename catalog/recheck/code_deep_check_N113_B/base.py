# Curated by Paata Ivanisvili
"""Dimensional constants of arXiv:2612.41857v1 (Sections 2-5) in Arb arithmetic."""
from fractions import Fraction as Fr
from functools import lru_cache
from flint import arb, ctx, fmpq
ctx.prec = 192

def A(x):
    if isinstance(x, arb): return x
    if isinstance(x, (int, fmpq)): return arb(x)
    x = Fr(x); return arb(fmpq(x.numerator, x.denominator))
def lt(a, b): return bool(A(a) < A(b))
def gt(a, b): return bool(A(a) > A(b))
PI = arb.pi()
ell = lambda x: x - 1 - x.log()
emm = lambda x: x*x.log() - x + 1

@lru_cache(None)
def kappa(n):
    return PI**(A(Fr(n, 2)))/(A(Fr(n, 2))+1).gamma()
@lru_cache(None)
def M(n):                         # M = n kappa_n / (2 kappa_{n-1})
    return n*kappa(n)/(2*kappa(n-1))
@lru_cache(None)
def g(n):                         # g_n = g(1/M)
    q = 1/M(n); return (1+A(Fr(1, n)))*ell(q)/emm(q)
def Lent(n): return 10/(1+g(n)) - 1
def astar(n, d):
    d = A(d); G = g(n); return n*(1+G)*d/(4-G+G*d)
def dn(n):
    for lo, hi, d in ((23,46,'0'),(47,47,'.0098'),(48,50,'.0115'),(51,51,'.0135'),(52,54,'.0155'),(55,57,'.019'),(58,98,'.026'),(99,474,'.027')):
        if lo <= n <= hi: return Fr(d)
def un(n): return M(n)*(A(2)/(n+1)).sqrt()
def Bn(n):
    u = un(n); return (u**n*(u**2-1)-2*(u-1))/(u**n-1-n*(u-1))
def Rn(n): return A(3).sqrt()/2*M(n)*(n+1)/(n*A(n+2).sqrt())
def cminus(n): return A(Fr(1, (n+1)*(n+3)))
def cplus(n): return A(Fr(3, (n+1)*(n+3)*(n+5)))
def Amin(n):
    e = (2*PI*A(1).exp()).log()/2 - A(Fr('.18934'))
    return (n*e).exp()/(A(n+2)**A(Fr(n, 2))*kappa(n))
def F(n, t):
    S = sum((A((n+1-i))*t**i for i in range(n+1)), A(0))
    return (cminus(n)*t**(n+2)/(t+1) + cplus(n)*((t+1)*S + n+2 + 1/(t+1)))/4
def zeta(n, choice):
    B = Bn(n); e = n*B/2-1
    return 1/(n*e) if choice == 1 else 5/(n*(1+g(n))*e)
