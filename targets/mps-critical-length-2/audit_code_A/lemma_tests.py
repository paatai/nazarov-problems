# Curated by Paata Ivanisvili
# Hostile audit of N138, constructor A: numerical tests of Lemma 1 and Lemma 2 (own code, independent of the constructor's scripts).
# Composite Gauss-Legendre quadrature; panels are cut at the zeros of E_L and are shorter than half of the width 1/(nP) of the peaks of D_n.
import numpy as np, itertools, math
from fractions import Fraction as Fr
pi = math.pi
X, Wt = np.polynomial.legendre.leggauss(12)

def absD(n, y):
    y = y - np.round(y)
    s = np.sin(pi*y)
    r = np.where(np.abs(s) < 1e-13, float(n), np.sin(pi*n*y)/np.where(np.abs(s) < 1e-13, 1.0, s))
    return np.abs(r)**4/n**3

def absE(L, t):
    s = np.sin(pi*t)
    return np.abs(np.where(np.abs(s) < 1e-13, float(L), np.sin(pi*L*t)/np.where(np.abs(s) < 1e-13, 1.0, s)))

def integ(F, a, b, h, cuts=()):
    if b <= a: return 0.0
    pts = np.unique(np.concatenate(([a, b], np.arange(1, int((b-a)/h)+1)*h + a, [c for c in cuts if a < c < b])))
    pts = pts[(pts >= a) & (pts <= b)]
    tot = 0.0
    for s in range(0, len(pts)-1, 20000):
        p = pts[s:s+20001]
        m = (p[1:]+p[:-1])/2; r = (p[1:]-p[:-1])/2
        T = m[:, None] + r[:, None]*X[None, :]
        tot += float(np.sum(F(T)*Wt[None, :]*r[:, None]))
    return tot

def lemma1():
    worst = dict(a1=0, a2=0, b=0, c=0)
    for n in (1, 2, 3, 4, 7, 16, 50, 200):
        h = 1/(4*n)
        a1 = integ(lambda y: absD(n, y), 0, 1, h); a2 = integ(lambda y: absD(n, y)**2, 0, 1, h)
        b = integ(lambda y: absD(n, y)*np.abs(np.sin(pi*y)), 0, 1, h)
        assert abs(a1 - (2*n**3+n)/(3*n**3)) < 1e-9
        worst['a1'] = max(worst['a1'], a1); worst['a2'] = max(worst['a2'], a2/n); worst['b'] = max(worst['b'], b*n/4)
        for eta in (0.001, 0.01, 0.05, 0.1, 0.25, 0.4):
            c = integ(lambda y: absD(n, y), eta, 1-eta, h)
            worst['c'] = max(worst['c'], c*24*(n*eta)**3)
    print('Lemma 1: max of (left side)/(right side):', {k: round(v, 4) for k, v in worst.items()})

def lemma2(L, n, a, deltas):
    P = L+1-a; eta = a/2; h = 1/(2*n*P)
    g = lambda t: absD(n, P*t+eta)*absE(L, t)
    cuts = np.arange(1, L)/L
    out = {}
    rng = np.random.default_rng(1); t = rng.random(2000)
    out['sym'] = float(np.max(np.abs(g(1-t)-g(t))))/n
    out['first'] = integ(g, 0, 1/(2*P), h, cuts)*3*(n*a)**3
    t = np.linspace(1/(2*P), 0.5, 200001)
    out['point'] = float(np.max(absE(L, t)/((np.abs(np.sin(pi*(P*t+eta)))+pi*eta)/(2*t)+pi/2)))
    um = 0.0; m = 1
    while (m-0.5)/P < 0.5:
        if m <= 40 or m % max(1, int(P//40)) == 0:
            um = max(um, integ(g, (m-0.5)/P, min(0.5, (m+0.5)/P), h, cuts)/((4/n+pi*eta)/(2*m-1)+pi/(2*P)))
        m += 1
    out['Um'] = um
    r3 = r4 = 0.0
    for d in deltas:
        I = integ(g, 0, d, h, cuts); r3 = max(r3, I/(8*(d+1/L+(a+1/n)*math.log(L+1)+(n*a)**-3)))
        if d < 0.5:
            J = 2*integ(lambda t: g(t)**2, d, 0.5, h, cuts); r4 = max(r4, J*3*d*d/n)
    out['(3)'] = r3; out['(4)'] = r4; out['L1(0,1)'] = 2*integ(g, 0, 0.5, h, cuts)
    return out

def exact_freq(L, n, a):
    P = L+1-a
    fr = sorted(i*P+l for i in range(4*n-3) for l in range(L))
    gaps = {fr[j+1]-fr[j] for j in range(len(fr)-1)}
    c = np.array([1]);
    for _ in range(4): c = np.convolve(c, np.ones(n, dtype=object))
    assert len(fr) == len(set(fr)) == (4*n-3)*L and gaps <= {Fr(1), 2-a} and min(gaps) >= 1
    assert sum(c) == n**4 and len(c) == 4*n-3 and min(c) > 0
    return gaps

if __name__ == '__main__':
    lemma1()
    for L, n, a in itertools.product((2, 3, 5, 8), (1, 2, 3, 6), (Fr(1, 2), Fr(1, 3), Fr(1, 100))): exact_freq(L, n, a)
    print('Lemma 2(1): exact rational check ok (48 cases)')
    keys = ('sym', 'first', 'point', 'Um', '(3)', '(4)')
    W = {k: 0.0 for k in keys}
    print('   L    n     a   ' + '  '.join(f'{k:>8s}' for k in keys) + '   L1(0,1)')
    for L in (2, 3, 4, 8, 32, 128, 512):
        for n in (1, 2, 4, 16, 64):
            for a in (0.5, 0.25, 0.1, 0.02):
                r = lemma2(L, n, a, (0.003, 0.03, 0.1, 0.3, 0.5))
                for k in keys: W[k] = max(W[k], r[k])
                if (L in (2, 32, 512)) and n in (1, 16, 64) and a in (0.5, 0.1):
                    print(f'{L:5d} {n:4d} {a:6.2f} ' + '  '.join(f'{r[k]:8.4f}' for k in keys) + f'  {r["L1(0,1)"]:8.4f}')
    print('maxima over all 140 cases:', {k: float(f'{v:.4g}') for k, v in W.items()})
