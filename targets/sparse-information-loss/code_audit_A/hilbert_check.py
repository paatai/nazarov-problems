# Curated by Paata Ivanisvili
# Dimension 1, Hilbert transform H f(x) = p.v. int f(y)/(x-y) dy.
# (A) the pair (sigma_N,w_N) of Section 4, tree truncated after J levels: norm of f -> H(f sigma),
#     L^2(sigma)->L^2(w), on functions f that are constant on the pieces; and |H sigma| on P_N.
# (B) the auditor's modified pair: chain of m = 2^r cubes, cells of side 2^-r dist(.,o) around the
#     point o = p + l/4, so consecutive cubes of the sparse family have ratio at most 2^(r+2).
#     Lipschitz kernels should not see the chain although m = 2^r is much larger than r.
import numpy as np
a = 4.0


def report_block(p, l, N):
    K = 2**N; s = l / K; q = p + s * np.arange(K); pN = p + l / 4
    core = np.abs(q - pN) < 1.5 * s
    c = np.stack([q[core], q[core] + s], 1); g = q[~core]
    return c, np.stack([g + s / 4, g + s / 2], 1), (pN, pN + s)


def modified_block(p, l, r, m):
    o = p + l / 4; G = []
    s = l * 2.0**-r
    G += [(x, s) for x in p + l / 2 + s * np.arange(2**(r - 1))]                 # P \ P_1
    for i in range(2, m):                                                       # D_i \ D_{i+1}
        s = l * 2.0**(-r - i); h = l * 2.0**(-i - 1)
        G += [(x, s) for x in o + h + s * np.arange(2**(r - 1))] + [(x, s) for x in o - 2 * h + s * np.arange(2**(r - 1))]
    G = np.array(G); d = l * 2.0**-m
    c = np.array([[o - d, o], [o, o + d]])
    return c, np.stack([G[:, 0] + G[:, 1] / 4, G[:, 0] + G[:, 1] / 2], 1), (o, o + d / 2)


def build(block, J):
    src, dens, tgt = [], [], []; P = [(0.0, 1.0)]
    for j in range(J):
        nxt = []
        for p, l in P:
            c, g, e = block(p, l)
            src += list(c); dens += [a**j] * len(c); tgt.append((e[0], e[1], a**-j)); nxt += [(x, y - x) for x, y in g]
        P = nxt
    src += [(p, p + l) for p, l in P]; dens += [a**J] * len(P)
    return np.array(src), np.array(dens), np.array(tgt)


def test(block, J, nq=6):
    S, sg, E = build(block, J)
    x, wt = np.polynomial.legendre.leggauss(nq); x = (x + 1) / 2; wt = wt / 2
    X = (E[:, :1] + (E[:, 1:2] - E[:, :1]) * x).ravel(); W = ((E[:, 1:2] - E[:, :1]) * wt * E[:, 2:3]).ravel()
    lev = np.repeat(1 / E[:, 2], nq); L = S[:, 1] - S[:, 0]
    Hs = np.zeros(len(X)); B = np.zeros((len(X), len(X)))
    for k in range(0, len(S), 20000):
        A = np.log(np.abs((X[:, None] - S[None, k:k + 20000, 0]) / (X[:, None] - S[None, k:k + 20000, 1])))
        Hs += A @ sg[k:k + 20000]
        A *= np.sqrt(W)[:, None] * np.sqrt(sg[k:k + 20000] / L[k:k + 20000])[None, :]; B += A @ A.T
    return np.sqrt(np.linalg.eigvalsh(B)[-1]), np.sqrt(np.sum((Hs / lev)**2 * W * lev) / np.sum(W * lev)), len(S)


print("(A) pair (sigma_N, w_N); the chain has N+1 cubes")
for J, top in ((1, 10), (2, 6)):
    for N in range(3, top + 1):
        n, h, c = test(lambda p, l: report_block(p, l, N), J)
        print(f"  J={J} N={N:2d}: norm of H {n:6.3f}   quadratic mean of |H sigma|/a^j on P_N {h:6.3f}   (sparse sum {N+1}; {c} pieces)")
print("(B) modified pair, chain of m cubes, ratio of consecutive cubes at most 2^(r+2)")
for J, r, m in ((1, 3, 8), (1, 4, 16), (1, 5, 32), (2, 3, 8), (2, 4, 16)):
    n, h, c = test(lambda p, l: modified_block(p, l, r, m), J)
    print(f"  J={J} r={r} m={m:3d}: norm of H {n:6.3f}   quadratic mean of |H sigma|/a^j on E_P {h:6.3f}   (sparse sum >= {m}; {c} pieces)")
print("    the same with m much larger than 2^r: |H sigma| grows like m/2^r")
for r, m in ((3, 8), (3, 16), (3, 24), (3, 32), (3, 40), (4, 40), (5, 40)):
    n, h, c = test(lambda p, l: modified_block(p, l, r, m), 1)
    print(f"  J=1 r={r} m={m:3d}: quadratic mean of |H sigma|/a^j on E_P {h:6.3f}   m/2^r = {m/2**r:.2f}")
