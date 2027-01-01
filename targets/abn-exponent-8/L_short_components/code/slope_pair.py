# Curated by Paata Ivanisvili
# One pair (S,T) for which two inequalities fail that working texts of 31 December 2026 treat as possible.
# Numerical, no proof. See ../../AUDIT.md, part L, note on Section 0 of GAPS_audited.md.
#
# The pair is the one of remark (b), section "Remarks on two general sets", of the sheet N131 (there Sigma = S, E = T).
# eps(S,T) = 1-||P_S Q_T||^2, F = the function with spectrum in T that is best concentrated on S, ||F|| = 1.
#   slope = (sum over all ends e of S of |F(e)|^2/phi'(e)) / (2 pi |T| eps),  phi = Boole's map of S
#         = (d/ds) log(1/eps(S_s,T)) / (2 pi |T|)  at s = |S|/2,  where S_s = {|phi| < s}, |S_s| = 2s
#   outer = (|F(a)|^2+|F(b)|^2) / (2 pi |T| eps),  a, b = the two ends of the hull of S
#         = the same derivative if only a and b move outwards
# Both numbers are computed from F and, as a check, as difference quotients of log(1/eps).
# Double precision is enough for this pair: eps is about 1.4e-7.
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.optimize import brentq

S = [(-1.4583, -.2362), (-.2358, .7634), (.7641, 1.4583)]
T = [(-1.4578, .0005), (.0006, 1.4578)]


def measure(X):
    return sum(b-a for a, b in X)


def nodes(X, n):
    x, w = leggauss(n)
    return (np.concatenate([(a+b)/2+(b-a)/2*x for a, b in X]), np.concatenate([(b-a)/2*w for a, b in X]))


def top(S, T, n=50):
    """eps(S,T) and the function F"""
    y, v = nodes(S, n)
    t, w = nodes(T, n)
    A = np.sqrt(v)[:, None]*np.exp(2j*np.pi*np.outer(y, t))*np.sqrt(w)[None, :]
    _, s, Vh = np.linalg.svd(A)
    c = np.conj(Vh[0])
    return 1-s[0]**2, lambda x: np.sum(c*np.sqrt(w)*np.exp(2j*np.pi*x*t))


def phi_prime(X, i, right):
    """derivative of Boole's map of X at the right (left) end of the component i"""
    a, b = [p for p, _ in X], [q for _, q in X]
    p, o = (b, a) if right else (a, b)
    same = np.prod([abs(p[i]-p[k]) for k in range(len(X)) if k != i])
    return measure(X)*same/np.prod([abs(p[i]-o[k]) for k in range(len(X))])


def quotients(S, T, n=50):
    eps, F = top(S, T, n)
    m = 2*np.pi*measure(T)*eps
    slope = sum(abs(F(S[i][r]))**2/phi_prime(S, i, r == 1) for i in range(len(S)) for r in (0, 1))
    return slope/m, (abs(F(S[0][0]))**2+abs(F(S[-1][1]))**2)/m, eps


def flow(X, s):
    """S_s = {|phi| < s}: q = prod (x-b)/(x-a) = (phi-h)/(phi+h), h = |X|/2"""
    h = measure(X)/2
    log_q = lambda x: sum(np.log(abs(x-b))-np.log(abs(x-a)) for a, b in X)
    poles = [-np.inf]+[brentq(log_q, X[i][1]+1e-12, X[i+1][0]-1e-12, xtol=1e-16) for i in range(len(X)-1)]+[np.inf]
    phi = lambda x: (lambda q: h*(1+q)/(1-q))(np.prod([(x-b)/(x-a) for a, b in X]))
    out = []
    for i, (a, b) in enumerate(X):
        lo = poles[i]+1e-9 if i else a-.5
        hi = poles[i+1]-1e-9 if i < len(X)-1 else b+.5
        out.append((brentq(lambda x: phi(x)+s, lo, (a+b)/2, xtol=1e-16), brentq(lambda x: phi(x)-s, (a+b)/2, hi, xtol=1e-16)))
    return out


if __name__ == '__main__':
    n = measure(S)*measure(T)
    print('|S| = %.4f, |T| = %.4f, |S||T| = %.5f, exp(-pi|S||T|) = %.3e' % (measure(S), measure(T), n, np.exp(-np.pi*n)))
    for k in (30, 50):
        print('%d nodes per interval: slope %.6f, outer %.6f, eps %.6e' % ((k,)+quotients(S, T, k)))
    print('S and T exchanged:          slope %.6f, outer %.6f' % quotients(T, S)[:2])
    I = [(-np.sqrt(n)/2, np.sqrt(n)/2)]
    print('two intervals, same |S||T|: slope %.2f, outer %.2f' % quotients(I, I, 60)[:2])   # here eps is about 6e-11
    s0 = measure(S)/2
    for h in (1e-3, 3e-4):
        e = [-np.log(top(flow(S, s0+k*h), T)[0]) for k in (-1, 1)]
        o = [-np.log(top([(S[0][0]-k*h, S[0][1]), S[1], (S[2][0], S[2][1]+k*h)], T)[0]) for k in (-1, 1)]
        print('difference quotients, step %g: slope %.5f, outer %.5f' % (h, (e[1]-e[0])/(4*np.pi*h*measure(T)), (o[1]-o[0])/(4*np.pi*h*measure(T))))
