# Curated by Paata Ivanisvili
"""
Rigorous local criterion in covariance position (l.309-340 and l.1765-1776 of main.tex), arb arithmetic.
Input: dimension n, bound V0 for V=<(f-1)^2> in the normalisation <f>=<rho^m>=1, and cmax >= c = h*Funk(f) >= 1.
Steps:  (i) long axis: c/R > B ;  (ii) short axis: r/c > Lr ;  hence Lr <= rho,h <= Hh:=cmax/B ;
        (iii) |Y|^2 <= d2 V with d2 = 9 m V0/(2(n+2)) (covariance position, (two)), |t|^2 <= T^2 V ;
        (iv) Gamma + Hh^2 J T^2/(4 l) < A_0  =>  the body is a ball (Proposition 'contract').
usage: python3 local.py    prints for n=16..25 the largest V0 = 10^-k*{1,2,5} that passes and the printed parameters of the paper.
"""
from flint import arb, fmpq, ctx
import rig
from rig import Q


def ratio_M(n, k):
    """M_{2k}/M_k^2 - 1 , M_i = prod_{j<i} (n-1+2j)/(n+2j)"""
    a = arb(1); b = arb(1)
    for j in range(2 * k):
        a = a * (n - 1 + 2 * j) / (n + 2 * j)
        if j == k - 1: b = a
    return a / b ** 2 - 1


def admissible(B, Lr, *ks):
    """range of the parameters of the axis bounds c/R > B, r/c > Lr (9.2): B > 0, 0 < Lr < 1, moment orders integers >= 1.  Outside of it the tests below prove nothing: B enters by its square, and for a negative order
    the bound can exceed 1"""
    return B > 0 and 0 < Lr < 1 and all(type(k) is int and k >= 1 for k in ks)


def axes(n, V0, k, B, Lr):
    """True if V<=V0 implies c/R > B and r/c > Lr"""
    if not admissible(B, Lr, k): return False
    eps = (arb(V0) * ratio_M(n, k)).sqrt()
    if not (eps < 1): return False
    if not ((1 - eps) * (arb(2 * k - 1) / (n + 2 * k - 2)).sqrt() > arb(B)): return False
    y = arb(fmpq(2 * k + 1, n + 2 * k)); B = arb(B); Lr = arb(Lr)
    if not (y > B * B * Lr * Lr): return False
    G = Lr * y.sqrt() + ((1 / B ** 2 - Lr ** 2) * (1 - y)).sqrt()
    return bool(1 / G > 1 + eps)


def contraction(n, L, H, V0, balanced=False):
    """ratio (left side)/(right side) of the test of Proposition 'contract' as a ball; needs 0<L<1<H, otherwise 9 (refused) is returned"""
    if not (0 < L < 1 and H > 1): return arb(9)
    m = n - 1; L = arb(L); H = arb(H)
    Dm = lambda z: 1 / sum((z ** i for i in range(1, m + 1)), arb(0))
    A0 = Dm(H)
    PL = -((1 / L - 1) - (1 - L ** (m - 1)) / (m - 1))         # int_1^L (1-u^m) u^-2 du
    J = -PL / (1 - L ** m)
    l = (Dm(L) - A0) / J
    rj = rig.rj(n, 8)
    d2 = fmpq(0) if balanced else fmpq(9 * m, 2 * (n + 2)) * V0
    Gam = abs(rj[6]) + (abs(rj[2]) - abs(rj[6])) * d2
    t4 = 4 * (n + 2) * rj[4]
    T2 = t4 * t4 + fmpq(2 * n, m) ** 2 * d2                    # |t_j| decreasing for even j>=2, n>=7
    return (arb(Gam) + H ** 2 * J * arb(T2) / (4 * l)) / A0


def eps_entropy(n, H, k):
    """|<Phi z>-1| through the entropy: for Z=F Phi-1, <f Z> <= sqrt(2 Var H)+max(Z) H/3 (l.2039; Bernstein + Gibbs), H>=<f log f>, <f>=1.
    returns (eps_minus, eps_plus):  1-eps_minus <= <Phi z> <= 1+eps_plus"""
    Mk = arb(1)
    for j in range(k): Mk = Mk * (n - 1 + 2 * j) / (n + 2 * j)
    s = (2 * ratio_M(n, k) * arb(H)).sqrt()
    return s + arb(H) / 3, s + (1 / Mk - 1) * arb(H) / 3


def axes_entropy(n, H, B, Lr, kB, kL):
    """True if <f log f><=H implies c/R > B (moment order kB) and r/c > Lr (moment order kL)"""
    if not admissible(B, Lr, kB, kL): return False
    em, _ = eps_entropy(n, H, kB); B = arb(B); Lr = arb(Lr)
    if not ((1 - em) * (arb(2 * kB - 1) / (n + 2 * kB - 2)).sqrt() > B): return False
    _, ep = eps_entropy(n, H, kL); y = arb(fmpq(2 * kL + 1, n + 2 * kL))
    if not (y > B * B * Lr * Lr): return False
    G = Lr * y.sqrt() + ((1 / B ** 2 - Lr ** 2) * (1 - y)).sqrt()
    return bool(1 / G > 1 + ep)


KSET = (10, 15, 25, 40, 60, 100, 150, 250, 400, 700, 1200, 2000)
def best_axes_entropy(n, H):
    """search: (B, Lr, kB, kL) rational, as good as possible"""
    best = None
    for k in KSET:
        em, _ = eps_entropy(n, H, k); v = (1 - em) * (arb(2 * k - 1) / (n + 2 * k - 2)).sqrt()
        if best is None or v > best[0]: best = (v, k)
    B = rig.rdown(best[0], 10 ** 4) - fmpq(1, 10 ** 4); kB = best[1]
    if B <= fmpq(1, 2): return None
    for q in range(995, 500, -5):
        for kL in KSET:
            if axes_entropy(n, H, B, fmpq(q, 1000), kB, kL): return B, fmpq(q, 1000), kB, kL
    return B, None, kB, None


def local_ok_entropy(n, H, cmax, B, Lr, kB, kL, info=None):
    """<f log f><=H (normalisation <f>=1), 1<=c<=cmax: the axis bounds give f<=Fm, V<=H (Fm-1)^2/(Fm log Fm-Fm+1), then the contraction test"""
    if Lr is None or not axes_entropy(n, H, B, Lr, kB, kL): return False
    Hh = rig.rup(arb(cmax) / arb(B), 10 ** 4); Fm = arb(Hh) ** (n - 1)
    V0 = rig.rup(arb(H) * (Fm - 1) ** 2 / (Fm * Fm.log() - Fm + 1), 10 ** 9)          # the quotient increases in Fm>=1 and is <=2 for f<=1
    ra = contraction(n, Lr, Hh, V0)
    if info is not None: info.update(B=str(B), L=str(Lr), H=str(Hh), V0=float(arb(V0)), ratio=float(ra.mid()))
    return bool(ra < 1)


PAR = {}   # (n) -> list of (k,B,L)
def local_ok(n, V0, cmax, info=None):
    """search a few rational parameters; True if every solution with V<=V0, 1<=c<=cmax is a ball"""
    for k in (100, 150, 250, 350, 500, 800):
        eps = (arb(V0) * ratio_M(n, k)).sqrt()
        if not (eps < 1): continue
        b = (1 - eps) * (arb(2 * k - 1) / (n + 2 * k - 2)).sqrt()
        B = rig.rdown(b, 10 ** 4) - fmpq(1, 10 ** 4)
        if B < fmpq(1, 2): continue
        Lr = None
        for q in range(960, 700, -5):
            if axes(n, V0, k, B, fmpq(q, 1000)): Lr = fmpq(q, 1000); break
        if Lr is None: continue
        H = rig.rup(arb(cmax) / arb(B), 10 ** 4)
        ra = contraction(n, Lr, H, V0)
        if ra < 1:
            if info is not None: info.update(k=k, B=str(B), L=str(Lr), H=str(H), ratio=float(ra.mid()))
            return True
    return False
