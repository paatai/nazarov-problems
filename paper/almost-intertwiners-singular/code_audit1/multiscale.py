# Independent multi-scale check of Theorem 4 (gluing) from the definitions of Section 3 only.
# X is the truncated operator with kernel kappa/(zeta-zeta'); all phases in high precision.
import sys, itertools, time
import mpmath as mp, numpy as np
mp.mp.dps = 330
I = mp.mpc(0, 1)

def block_star():
    D = [mp.mpf(a) for a in (-7, -1, 1, 7)]
    s = [1, -1, -1, 1]
    B = [[(a + 5) * t for a, t in zip(D, s)]]; G = [[(a - 5) * t for a, t in zip(D, s)]]
    De = [mp.mpf(5) / 3 * a - a * a / 2 for a in D]
    return D, B, G, De
def block_cauchy(n):
    D = [-mp.cot(mp.pi * (k - mp.mpf(1) / 2) / n) for k in range(1, n + 1)]
    v = [(b + I) / (b - I) for b in D]
    B = [[a * mp.conj(w) for a, w in zip(D, v)], [-mp.conj(w) for w in v]]
    G = [list(v), [a * w for a, w in zip(D, v)]]
    De = [-a / (n - 1) for a in D]
    return D, B, G, De

def data(blk):
    D, B, G, De = blk; n = len(D); m = len(B)
    kap = [[sum(B[i][p] * (G[i][q] - G[i][p]) for i in range(m)) + De[q] - De[p] for q in range(n)] for p in range(n)]
    M = [[kap[p][q] / (D[p] - D[q]) if p != q else mp.mpf(0) for q in range(n)] for p in range(n)]
    L = max([1] + [abs(t) for t in D] + [abs(t) for r in B for t in r] + [abs(t) for r in G for t in r] + [abs(t) for t in De]
            + [abs(t) for r in M for t in r] + [1 / abs(D[p] - D[q]) for p in range(n) for q in range(n) if p != q])
    return kap, M, L

def run(blocks, scale_rule, name, rho_list):
    J = len(blocks); m = len(blocks[0][1]); c = 20 * (m + 1)
    dat = [data(b) for b in blocks]
    Ls = []
    for d in dat: Ls.append(max([d[2]] + Ls[-1:]))
    w = [mp.mpf(1)]
    for b in blocks: w.append(w[-1] / len(b[0]))
    ell = []; eta = []
    prev = mp.mpf(1)
    for j in range(1, J + 1):
        etamax = mp.mpf(2) ** (-j) * prev / (c * Ls[j - 1] ** 2)
        lmax = w[j - 1] * etamax ** 2
        N = scale_rule(lmax)            # integer N_j with ell_j = numer/N_j <= lmax
        l = N[0] / N[1]
        assert l <= lmax
        ell.append(l); eta.append(mp.sqrt(l / w[j - 1])); prev = l
    print(name, "scales", [mp.nstr(t, 3) for t in ell], "L", [mp.nstr(t, 4) for t in Ls])
    Om = list(itertools.product(*[range(len(b[0])) for b in blocks])); P = len(Om)
    th = []; be = []; ga = []; de = []; thj = []
    for om in Om:
        th.append(sum(ell[k] * blocks[k][0][om[k]] for k in range(J)))
        thj.append([sum(ell[k] * blocks[k][0][om[k]] for k in range(j)) for j in range(J)])
        bpart = [mp.mpf(0)] * m; d = mp.mpf(0)
        for k in range(J):
            d += eta[k] ** 2 * blocks[k][3][om[k]] - eta[k] * sum(bpart[i] * blocks[k][2][i][om[k]] for i in range(m))
            bpart = [bpart[i] + eta[k] * blocks[k][1][i][om[k]] for i in range(m)]
        be.append(bpart); de.append(d)
        ga.append([sum(eta[k] * blocks[k][2][i][om[k]] for k in range(J)) for i in range(m)])
    ze = [mp.expjpi(t / mp.pi) for t in th]
    kap = [[sum(be[p][i] * (ga[q][i] - ga[p][i]) for i in range(m)) + de[q] - de[p] for q in range(P)] for p in range(P)]
    first = [[next((j for j in range(J) if Om[p][j] != Om[q][j]), None) for q in range(P)] for p in range(P)]
    t_ = [sum(Ls[k] * eta[k] for k in range(j + 1, J)) for j in range(J)]
    r1max = [mp.mpf(0)] * J; r2max = [mp.mpf(0)] * J; Xi = [[mp.mpc(0)] * P for _ in range(P)]; dXi = [mp.mpf(0)] * J
    for p in range(P):
        for q in range(P):
            j = first[p][q]
            if j is None: continue
            a, b = Om[p][j], Om[q][j]; Dj = blocks[j][0]
            r1 = abs(kap[p][q] - eta[j] ** 2 * dat[j][0][a][b])
            Xi[p][q] = kap[p][q] / (ze[p] - ze[q])
            lead = -I * mp.expjpi(-thj[p][j] / mp.pi) / (ell[j] * (Dj[a] - Dj[b]))
            r2 = abs((1 / (ze[p] - ze[q])) / lead - 1)
            r1max[j] = max(r1max[j], r1 / t_[j] if t_[j] else r1); r2max[j] = max(r2max[j], r2 / (12 * Ls[j] ** 3 * ell[j]))
            Xij = -I * mp.expjpi(-thj[p][j] / mp.pi) / w[j] * dat[j][1][a][b]
            dXi[j] = max(dXi[j], abs(Xi[p][q] - Xij))
    print("  max r1/t_j per level (bound %d; last level: absolute error):" % (5 * m + 2), [mp.nstr(t, 3) for t in r1max])
    print("  max r2/(12 L^3 l_j) (bound 1):", [mp.nstr(t, 3) for t in r2max], "  max|Xi-Xi_j| (bound 2^-j):", [mp.nstr(t, 3) for t in dXi])
    X = np.array([[complex(Xi[p][q]) for p in range(P)] for q in range(P)]) / P
    Lam = max(np.linalg.norm(np.array([[complex(d[1][a][b]) for a in range(len(d[1]))] for b in range(len(d[1]))]) / len(d[1]), 2) for d in dat)
    print("  ||X|| =", np.linalg.norm(X, 2), " Lambda =", Lam)
    scal = mp.mpf(1) / max(abs(kap[p][q]) for p in range(P) for q in range(P))
    # rank of kappa: exact elimination in high precision
    A = [[kap[p][q] * scal for q in range(P)] for p in range(P)]; rk = 0; piv = []
    rows = list(range(P)); cols = list(range(P))
    for step in range(m + 4):
        best = max(((abs(A[p][q]), p, q) for p in rows for q in cols), key=lambda t: t[0])
        piv.append(best[0])
        if best[0] < mp.mpf(10) ** (-250): break
        _, p0, q0 = best; rk += 1
        rows.remove(p0); cols.remove(q0)
        for p in rows:
            f = A[p][q0] / A[p0][q0]
            for q in cols: A[p][q] -= f * A[p0][q]
    print("  rank kappa =", rk, " pivots", [mp.nstr(t, 3) for t in piv])
    rng = np.random.default_rng(1)
    zc = np.array([complex(z) for z in ze])
    def avg(N, sign, f, g):
        # (A_N^{sign} f, g), kernel times Dirichlet-type mean
        s = mp.mpc(0)
        N = mp.mpf(N)
        for p in range(P):
            for q in range(P):
                if first[p][q] is None: continue
                y = sign * (th[p] - th[q])
                D = (mp.expjpi(N * y / mp.pi) - 1) / (mp.expjpi(y / mp.pi) - 1) / N
                s += Xi[p][q] * D * f[p] * mp.conj(g[q])
        return s / P ** 2
    return dict(ell=ell, Ls=Ls, dat=dat, blocks=blocks, w=w, th=th, avg=avg, P=P, J=J, zc=zc, rng=rng, first=first, Om=Om)

def e_prof(M, D, x):
    n = len(D)
    return sum(M[a][b] * mp.expjpi(x * (D[a] - D[b]) / mp.pi) for a in range(n) for b in range(n) if a != b) / n ** 2
def a_exact(R, j, N, sign):
    # a_j^{sign}(N) = double integral of M_j times the mean of exp(+-i n (theta_{>=j}-theta'_{>=j})), truncated product
    D = R['blocks'][j][0]; M = R['dat'][j][1]; n = len(D)
    # enumerate later digits
    later = [R['blocks'][k][0] for k in range(j + 1, R['J'])]
    tails = [sum(R['ell'][j + 1 + i] * t for i, t in enumerate(c)) for c in itertools.product(*later)]
    s = mp.mpc(0); N = mp.mpf(N)
    for a in range(n):
        for b in range(n):
            if a == b: continue
            for t1 in tails:
                for t2 in tails:
                    y = sign * (R['ell'][j] * (D[a] - D[b]) + t1 - t2)
                    s += M[a][b] * (mp.expjpi(N * y / mp.pi) - 1) / (mp.expjpi(y / mp.pi) - 1) / N
    return s / n ** 2 / len(tails) ** 2

if __name__ == "__main__":
    t0 = time.time()
    # Theorem 1, ell_j = pi/(6 N_j)
    J = int(sys.argv[1]) if len(sys.argv) > 1 else 2
    rule = lambda lmax: (mp.pi / 6, mp.ceil(mp.pi / 6 / lmax))
    R = run([block_star()] * J, rule, "Theorem 1", None)
    P = R['P']
    one = [mp.mpf(1)] * P; z = [mp.expjpi(t / mp.pi) for t in R['th']]
    for j in range(J):
        N = mp.nint(mp.pi / 6 / R['ell'][j])
        for mult in (1, 2):
            d = R['avg'](mult * N, -1, z, one) - R['avg'](mult * N, 1, z, one)
            print("  j=%d N=%d*N_j: ((A^- - A^+)z,1) = %s" % (j + 1, mult, mp.nstr(d, 12)), " target", mp.nstr(-9 / (2 * mp.pi) if mult == 1 else mp.mpf(0), 12))
    print("time", time.time() - t0)
