# Independent check of the statements of main.tex as printed (evidence, not a proof).
#  T3  : one-sided theorem, non-symmetric chains, formula for C_0(K,rho), formulas (9)-(11) for Phi
#  SM  : supermartingale property of e^{A_t} Phi(Z_t), continued by e^{A_zeta}, in generator form
#  T2a : symmetric chains, Doob transform with h = G(.,y), K = 4 kappa^2
#  T2b : exit version, norm of the killed operator, |T| > 1 allowed
#  L4  : metrization lemma for non-symmetric d
#  S7  : second proof: Holder splitting, constant C'
#  T4  : the example, exact rational arithmetic for the Green function
import numpy as np
from fractions import Fraction as Fr
rng = np.random.default_rng(20261221)
INF = float('inf')


def quasi_const(d):
    """smallest K >= 2 with d(u,w) <= K max(d(u,v), d(v,w)) for all u,v,w"""
    m = np.maximum(d[:, :, None], d[None, :, :]).min(axis=1)
    return max(2.0, float((d / m).max()) * (1 + 1e-12))


def chain_metric(e):
    D = e.copy()
    for k in range(len(D)):
        D = np.minimum(D, D[:, k:k + 1] + D[k:k + 1, :])
    return D


def C0(K, rho):
    lk = np.log2(K)
    return (1 + rho) / (1 - rho) * K**2 * (1 - ((1 + rho) / 2)**(1 / lk))**(-2 * lk)


def phi_function(U, d, mu, K, rho, x):
    """Phi, Psi of the paper, formulas (9)-(11); U = matrix of the potential operator"""
    n = len(mu)
    beta = 2 * np.log2(K)
    D = chain_metric(d**(1 / beta))
    assert (D**beta <= d * (1 + 1e-9)).all() and (d <= K**2 * D**beta * (1 + 1e-9)).all()
    gam = 2 / (1 + rho)
    delta = 2 * np.log(gam)
    c = (1 - gam**(-2 / beta))**(-beta)
    xi = beta * np.log(D[x])
    f = np.exp(-xi / 2)
    # sum gamma^k U^k f ; spectral radius of gamma U is < 1
    phi = np.linalg.solve(np.eye(n) - gam * U, f)
    psi = phi / f
    nu = c * f**2 * psi * mu
    lev = np.unique(xi)
    Psi = np.empty(n)
    for w in range(n):
        s = np.concatenate(([xi[w]], lev[lev >= xi[w]]))       # the infimum is attained at a level
        Psi[w] = psi[w] * min(np.exp(0.5 * (t - xi[w]) + nu[xi > t].sum()) for t in s)
    Phi = 1 + U @ Psi
    return Phi, Psi, nu.sum()


def norm_mu(U, mu):
    s = np.sqrt(mu)
    p = mu > 0
    M = (s[:, None] * U / np.where(p, s, 1)[None, :])[np.ix_(p, p)]
    return np.linalg.norm(M, 2) if p.any() else 0.0


def random_generator(n, sym):
    r = np.exp(rng.normal(0, rng.uniform(.2, 2.5), (n, n))) * (rng.random((n, n)) < rng.uniform(.4, 1))
    r += 1e-3
    if sym:
        r = (r + r.T) / 2
    np.fill_diagonal(r, 0)
    kill = np.exp(rng.normal(-1, 1.5, n)) * (rng.random(n) < .6) + 1e-3
    return np.diag(r.sum(1) + kill) - r, kill        # B = -generator


worst = {}


def rec(name, v):
    worst.setdefault(name, [0, -INF])
    worst[name][0] += 1
    worst[name][1] = max(worst[name][1], float(v))


# ---------- T3, SM, S7 : one-sided, not symmetric ----------
for it in range(3000):
    n = int(rng.integers(2, 8))
    B, kill = random_generator(n, False)
    q = np.exp(rng.normal(0, 1.5, n))
    G = np.linalg.inv(B)
    mu = np.exp(rng.normal(0, 1, n))
    U = G * q[None, :]
    nr = norm_mu(U, mu)
    t = rng.uniform(.02, .97) / nr
    q, U = q * t, U * t
    rho = norm_mu(U, mu)
    slack = 1 + rng.exponential(.5, (n, n)) * (rng.random() < .7)     # only an upper bound for the kernel
    d = mu[None, :] / (U * slack)
    K = quasi_const(d)
    x = int(rng.integers(n))
    gauge = np.linalg.solve(B - np.diag(q), kill)                     # E_w exp(A_zeta)
    Phi, Psi, N = phi_function(U, d, mu, K, rho, x)
    I = (mu / d[x]).sum()
    rec('T3  Phi/Psi - 1                     (<= 0)', (Phi / Psi).max() - 1)
    rec('T3  E e^A / Phi - 1                 (<= 0)', (gauge / Phi).max() - 1)
    rec('T3  log Phi(x) - nu(E)              (<= 0)', np.log(Phi[x]) - N)
    rec('T3  nu(E) - C_0 int mu/d            (<= 0, relative)', N / (C0(K, rho) * I) - 1)
    # generator form: (L + q) Phi + kill*1 <= 0
    drift = -(B @ Phi) + q * Phi + kill
    rec('SM  drift / scale                   (<= 0)', (drift / (np.abs(B) @ Phi)).max())
    # second proof
    gam = 2 / (1 + rho)
    NN = max(2, int(np.ceil(gam / (gam - 1) - 1e-12)))
    k = np.ceil(np.log(d[x]) / np.log(K) - 1e-12).astype(int)
    prod = 1.0
    ok = True
    for i in range(NN):
        qi = gam * q * ((k - i) % NN != 0)
        M = B - np.diag(qi)
        g = np.linalg.solve(M, kill)
        if (np.linalg.eigvals(M).real <= 0).any() or (g <= 0).any():
            ok = False
            break
        prod *= g[x]**(1 / NN)
        rec('S7  log E e^{gamma A^{F_i}} - C\' u   (<= 0, relative)',
            np.log(g[x]) / (4 / 3 * gam * K**NN / (1 - gam * rho) * I) - 1)
    rec('S7  all exponential moments finite  (0 = yes)', 0 if ok else 1)
    if ok:
        rec('S7  E e^A / product - 1             (<= 0)', gauge[x] / prod - 1)

# ---------- T2a, T2b : symmetric chains and the Doob transform ----------
big = 0
for it in range(3000):
    n = int(rng.integers(3, 9))
    B, kill = random_generator(n, True)
    m = np.exp(rng.normal(0, 1, n))                                   # density of the measure m
    # chain symmetric w.r.t. m: generator m^{-1} * (symmetric form)
    G = np.linalg.inv(B)                                              # Green function w.r.t. m
    q = np.exp(rng.normal(0, 1.5, n))
    y, x = rng.choice(n, 2, replace=False)
    Vset = rng.random(n) < .7
    Vset[x] = True
    w = q * m
    T = np.sqrt(w)[:, None] * G * np.sqrt(w)[None, :]
    BV = B[np.ix_(Vset, Vset)]
    GV = np.linalg.inv(BV)
    wV = w[Vset]
    TV = np.sqrt(wV)[:, None] * GV * np.sqrt(wV)[None, :]
    exit_mode = it % 2 == 1
    t = rng.uniform(.05, .97) / np.linalg.norm(TV if exit_mode else T, 2)
    q, w, wV = q * t, w * t, wV * t
    nT = np.linalg.norm(T, 2) * t
    nTV = np.linalg.norm(TV, 2) * t
    big += exit_mode and nT > 1
    h = G[:, y]
    mm = np.exp(rng.normal(0, .5, n))                                 # some modifier
    vr = mm[:, None] * mm[None, :] / G
    kap = max(1.0, float((vr / (vr[:, :, None] + vr[None, :, :]).min(axis=1)).max()) * (1 + 1e-12))
    d = h[:, None] * h[None, :] / G
    mu = h**2 * w
    K = 4 * kap**2
    rec('T2  K(d) / (4 kappa^2) - 1          (<= 0)', quasi_const(d) / K - 1)
    if not exit_mode:
        U = mu[None, :] / d
        mean = U[x].sum()
        # conditioned chain: killing at y only, gauge = calG(x,y)/G(x,y)
        gauge = np.linalg.solve(B - np.diag(w), np.eye(n)[:, y])[:] / h
        Phi, Psi, N = phi_function(U, d, mu, K, nT, x)
        rec('T2a gauge / Phi - 1                 (<= 0)', (gauge / Phi).max() - 1)
        rec('T2a log Phi(x) - C mean             (<= 0, relative)', np.log(Phi[x]) / (C0(K, nT) * mean) - 1)
    else:
        idx = np.where(Vset)[0]
        hV = h[idx]
        # E^h_x exp(int_0^{tau_V} q) = h^{-1} (B_V - q)^{-1} (B_V h_V)
        lhs = np.linalg.solve(BV - np.diag(wV), BV @ hV) / hV
        mean = (mu[idx] / d[np.ix_([x], idx)][0]).sum()
        rec('T2b log lhs - C(kappa,|T_V|) mean   (<= 0, relative)',
            np.log(max(lhs[list(idx).index(x)], 1.0)) / (C0(K, nTV) * mean) - 1)
rec('T2b cases with |T| > 1', big)

# ---------- L4 : metrization ----------
for it in range(3000):
    n = int(rng.integers(2, 9))
    d = np.exp(rng.normal(0, rng.uniform(.1, 4), (n, n)))
    if rng.random() < .3:
        np.fill_diagonal(d, 0)
    mx = np.maximum(d[:, :, None], d[None, :, :]).min(axis=1)
    K = max(2.0, float((d[mx > 0] / mx[mx > 0]).max()))
    beta = 2 * np.log2(K)
    D = chain_metric(d**(1 / beta))
    p = d > 0
    rec('L4  d / (K^2 D^beta) - 1            (<= 0)', (d[p] / (K**2 * D[p]**beta)).max() - 1)

for k, v in worst.items():
    print(f'{k:62s} cases {v[0]:6d}   max {v[1]: .3e}')


# ---------- T4 : exact ----------
def example(L):
    n = L + 3                                # x, v_0..v_L, y
    R = [[Fr(0)] * n for _ in range(n)]

    def edge(a, b, r):
        R[a][b] = R[b][a] = Fr(r)
    edge(0, 1, 1)
    for i in range(L):
        edge(1 + i, 2 + i, 2**(i + 1))
    edge(1 + L, n - 1, 2**L)
    edge(0, n - 1, L)
    Lam = Fr(2**(L + 1) * L)
    B = [[-R[a][b] for b in range(n)] for a in range(n)]
    for a in range(n):
        B[a][a] = sum(R[a]) + (Lam if a == n - 1 else 0)
    r = Fr(L, L + 1)
    G = [[None] * n for _ in range(n)]
    for a in range(n):
        G[a][n - 1] = G[n - 1][a] = 1 / Lam
    g0 = lambda i, j: Fr(1, 2**max(i, j)) - r / (1 + r) * Fr(1, 2**(i + j))
    for i in range(L + 1):
        for j in range(L + 1):
            G[1 + i][1 + j] = g0(i, j) + 1 / Lam
        G[0][1 + i] = G[1 + i][0] = g0(0, i) / (L + 1) + 1 / Lam
    # G(x,x) is not given in the paper: solve from the row of x
    G[0][0] = (1 + R[0][1] * G[1][0] + R[0][n - 1] * G[n - 1][0]) / B[0][0]
    ident = all(sum(B[a][k] * G[k][b] for k in range(n)) == (1 if a == b else 0)
                for a in range(n) for b in range(n))
    return ident, G, float(Lam)


print()
for L in (1, 2, 3, 5, 8, 13, 21, 34, 55):
    ident, G, Lam = example(L)
    v = range(1, L + 2)
    S = np.array([[float(G[a][b]) * 2.0**((a + b - 2) / 2) for b in v] for a in v])
    nb = np.linalg.norm(S, 2)                # |T| / b
    line = f'T4  L={L:3d}  B G = 1 exactly: {ident};  |T|/b = {nb:.4f}'
    for rho in (.1, .5, .9):
        b = rho / nb
        mean = sum(float(G[0][a]) * b * 2.0**(a - 1) for a in v)
        # gauge from the resolvent restricted to the v_i, symmetrized
        M = np.eye(L + 1) - b * S
        rhs = np.array([2.0**((a - 1) / 2) * b for a in v])           # sqrt(omega) times 1
        y_ = np.linalg.solve(M, rhs / np.sqrt(b))
        gx = 1 + sum(float(G[0][a]) * 2.0**((a - 1) / 2) * np.sqrt(b) * y_[a - 1] for a in v)
        low = np.exp(rho * (L + 1) / 14) / (L + 1)
        assert rho / 7 <= b <= 2 * rho and mean <= 4 * rho and gx >= low * (1 - 1e-9)
        line += f';  rho={rho}: mean {mean:.3f}, gauge {gx:.3g}'
    print(line)
