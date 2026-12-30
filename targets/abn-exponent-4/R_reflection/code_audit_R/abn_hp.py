# Curated by Paata Ivanisvili
# Hostile audit of n131_R: high precision values of delta(S,Sigma) = 1 - lambda_max(P_S P_Sigma P_S) for finite unions of intervals.
# Nystroem method with Gauss-Legendre nodes on the components of S (or of Sigma, whichever needs fewer nodes), ball arithmetic (python-flint),
# largest eigenvalue of (I-A)^{-1} by power iteration.  Phi = log(1/delta).  Reference: two intervals with the same product T = |S||Sigma|.
import sys, math
from flint import arb, acb, arb_mat, acb_mat, ctx

_cache = {}
def gl(n):
    key = (n, ctx.prec)
    if key not in _cache:
        r = [arb.legendre_p_root(n, k, weight=True) for k in range(n)]
        _cache[key] = ([a for a, b in r], [b for a, b in r])
    return _cache[key]

def A(x):  # exact conversion of a decimal string / rational / float
    if isinstance(x, tuple): return arb(x[0]) / arb(x[1])
    return arb(x)

def nodes_needed(len_comp, hull_other, digits):
    # exp(2 pi i x xi), x in a component of length l, xi in a hull of length H: product of two such functions has Legendre coefficients that
    # are negligible beyond n with (e pi H l/(4 n))^(2n)-type decay
    a = math.pi * hull_other * len_comp / 2
    n = max(8, int(a) + 4)
    while True:
        # Bessel-type decay of the coefficient of order 2n for the frequency pi*H*l (product of two functions)
        z = 2 * a; m = 2 * n
        val = m * math.log(max(1e-300, math.e * z / (2 * m))) if m > math.e * z / 2 else 1.0
        if val < -digits * math.log(10): return n
        n += 1

def delta(S, Sig, digits=None, extra=0, side=None, iters=60):
    """S, Sig: lists of (left, right) with entries convertible by A."""
    S = [(A(a), A(b)) for a, b in S]; Sig = [(A(a), A(b)) for a, b in Sig]
    lS = sum((b - a for a, b in S), arb(0)); lG = sum((b - a for a, b in Sig), arb(0)); T = float(lS * lG)
    if digits is None: digits = int(math.pi * T / math.log(10)) + 25
    ctx.prec = int(3.33 * digits) + 60
    hS = float(S[-1][1] - S[0][0]); hG = float(Sig[-1][1] - Sig[0][0])
    nS = [nodes_needed(float(b - a), hG, digits) + extra for a, b in S]; nG = [nodes_needed(float(b - a), hS, digits) + extra for a, b in Sig]
    if side is None: side = 'S' if sum(nS) <= sum(nG) else 'G'
    if side == 'S': X, Y, ns = S, Sig, nS
    else: X, Y, ns = Sig, S, nG
    xs = []; ws = []
    for (a, b), n in zip(X, ns):
        r, w = gl(n); h = (b - a) / 2; c = (a + b) / 2
        for k in range(n): xs.append(c + h * r[k]); ws.append((h * w[k]).sqrt())
    N = len(xs); pi = arb.pi(); cen = [(a + b) / 2 for a, b in Y]; hal = [(b - a) / 2 for a, b in Y]; Ltot = sum((b - a for a, b in Y), arb(0))
    shift = (Y[0][0] + Y[-1][1]) / 2; cen = [c - shift for c in cen]
    # phases: K(x,y) = sum_j e(c_j(x-y)) sin(2 pi h_j (x-y))/(pi (x-y)); separate variables for speed
    E = [[(acb(0, 1) * 2 * pi * c * x).exp() for x in xs] for c in cen]
    Sn = [[(2 * pi * h * x).sin() for x in xs] for h in hal]; Cs = [[(2 * pi * h * x).cos() for x in xs] for h in hal]
    M = acb_mat(N, N)
    for i in range(N):
        for j in range(i + 1):
            if i == j: v = acb(Ltot)
            else:
                d = 1 / (pi * (xs[i] - xs[j])); v = acb(0)
                for q in range(len(Y)):
                    s = Sn[q][i] * Cs[q][j] - Cs[q][i] * Sn[q][j]
                    v += E[q][i] * E[q][j].conjugate() * s
                v *= d
            v = v * ws[i] * ws[j]
            if i == j: M[i, i] = 1 - v
            else: M[i, j] = -v; M[j, i] = -v.conjugate()
    inv = M.inv()
    x = acb_mat(N, 1, [acb(1) / (1 + (k % 7)) + acb(0, 1) * (k % 3) for k in range(N)]); mu = None
    for it in range(iters):
        y = inv * x; nn = sum((abs(y[k, 0]) ** 2 for k in range(N)), arb(0)).sqrt(); m0 = sum((abs(x[k, 0]) ** 2 for k in range(N)), arb(0)).sqrt()
        new = float((nn / m0).log()); y = acb_mat(N, 1, [acb(y[k, 0].real.mid(), y[k, 0].imag.mid()) / arb(nn.mid()) for k in range(N)]); x = y
        if mu is not None and abs(new - mu) < 1e-11 * abs(new): mu = new; break
        mu = new
    return mu, T, N, side

def phi_int(T, digits=None):  # two intervals
    r = arb(T) if not isinstance(T, arb) else T
    return delta([(0, 1)], [(-r / 2, r / 2)], digits)[0]

if __name__ == "__main__":
    for T in (1, 2, 4, 8, 16, 24):
        v, _, N, side = delta([(0, 1)], [(0, T)]); c = math.pi * T / 2
        asy = 2 * c - math.log(4 * math.sqrt(math.pi) * math.sqrt(c) * 1.0) - math.log(1 - 3 / (32 * c))
        w = delta([(0, 1)], [(0, T)], extra=6)[0]
        print(f"T={T}: Phi={v:.12f} (more nodes: {w:.12f}), Fuchs asymptotics {asy:.6f}, nodes {N}, side {side}")
