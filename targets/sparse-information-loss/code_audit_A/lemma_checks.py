# Curated by Paata Ivanisvili
# Dimension 1. (1) Lemma 6 / Theorem 4: the pointwise kernel inequality and T_k 1 = 0 for random families.
# (2) Lemma 7: averages over shifted lattices of martingale transforms with ARBITRARY coefficients eps_I(u)
#     have kernels with |K||x-y| and Lipschitz constants bounded independently of the number of scales.
# (3) Section 8.3: A_2 characteristic of the example over ALL intervals with end points on the grid.
import numpy as np
rng = np.random.default_rng(3)


# ---------- (1)
def bump(t):                       # 1 on |t|<=3/4, 0 for |t|>=1
    return np.clip((1 - np.abs(t)) * 4, 0, 1)


def hat(t):                        # supported in |t|<1/2
    return np.clip(1 - 2 * np.abs(t), 0, 1)


def lemma6(r, gens, depth):
    # random family: every cube Q gets a few children of side 2^-t l_Q, 1<=t<=r, of total measure <= |Q|/4
    fam = [(0.0, 1.0)]; cur = fam[:]
    for _ in range(gens):
        nxt = []
        for p, l in cur:
            used, tot = [], 0.0
            for _ in range(rng.integers(1, 5)):
                t = rng.integers(2, r + 1); s = l * 2.0**-t; q = p + s * rng.integers(0, 2**t)
                if tot + s <= l / 4 and all(q + s <= u or v <= q for u, v in used) and s >= 2.0**-(depth - r - 2):
                    used.append((q, q + s)); tot += s; nxt.append((q, s))
        fam += nxt; cur = nxt
    n = 2**depth; x = (np.arange(-n, 2 * n) + 0.5) / n   # midpoints on [-1,2)
    phi = []; bad = np.zeros((3, len(x)), bool)
    for p, l in fam:
        inside = [(u, v) for u, v in fam if (u, v) != (p, l) and u >= p and u + v <= p + l]
        g = l * 2.0**-r
        holes = [p + g * i for i in range(2**r) if all(p + g * (i + 1) <= u or u + v <= p + g * i for u, v in inside)]
        assert len(holes) * g >= l / 2
        base = bump((x - p - l / 2) / l); fk = []
        for k in range(3):
            z = np.zeros(len(x))
            for h in holes:
                c = h + g / 4 * (k + 0.5); z += hat((x - c) / (g / 4))
                bad[k] |= (x > h + g / 4 * k) & (x < h + g / 4 * (k + 1))
            fk.append(base - base.sum() / z.sum() * z)
        phi.append((p, l, fk))
    # check the kernel inequality on random pairs and all diagonal points
    I = rng.integers(n, 2 * n, 4000); J = rng.integers(n, 2 * n, 4000)
    near = np.clip(I + rng.integers(-40, 41, 4000), n, 2 * n - 1); worst = np.inf; can = 0.0
    for A, B in ((I, J), (I, near), (I, I)):
        lhs = np.zeros(4000); rhs = np.zeros(4000)
        for p, l, fk in phi:
            ind = (x >= p) & (x < p + l); lhs += ind[A] * ind[B] / l
            for k in range(3): rhs += (~bad[k][A]) * (~bad[k][B]) * fk[k][A] * fk[k][B] / l
        worst = min(worst, float(np.min(rhs - lhs)))
    for p, l, fk in phi: can = max(can, max(abs(f.sum() / n) / l for f in fk))
    return len(fam), worst, can


print("(1) Lemma 6: min over sampled (x,y) of [sum_k 1_E 1_E K_k - sparse kernel] (must be >= 0), and max |int phi_Q^k|/|Q|")
for r in (3, 4, 5):
    for _ in range(3): print("   r=%d: %d cubes, min difference %.3f, cancellation error %.1e" % ((r,) + lemma6(r, 4, 17)))


# ---------- (2)
def lemma7(i1, wild, fine=4):
    # lattices u+2^i Z, 0<=i<=i1, u in (1/fine)Z cap [0,2^i1); T^u = sum eps_I(u) Delta_I
    U = 2**i1 * fine; pts = (np.arange(3 * U) + 0.5) / fine - 2**i1; m = min(40, U // 2); K = np.zeros((m, len(pts)))
    ys = np.sort(rng.choice(np.arange(U + U // 4, 2 * U - U // 4), m, replace=False)); Y = pts[ys]
    for u in np.arange(U) / fine:
        for i in range(1, i1 + 1):
            L = 2.0**i; c = np.floor((pts - u) / L); cy = np.floor((Y - u) / L); h = np.floor((pts - u) / (L / 2)); hy = np.floor((Y - u) / (L / 2))
            mode = i % 3                                    # coefficients that depend on u in a wild way
            for a in range(m):
                left = u + cy[a] * L                          # left end point of the interval that contains y
                if wild: e = rng.choice([-1, 1]) if mode else np.sign(np.sin(1 + 7.3 * u * (i + 1) + cy[a]))
                else: e = 1 if np.sin(12.9898 * left + 78.233 * i) * 43758.5453 % 1 > 0.5 else -1   # depends on I only
                K[a] += e * ((h == hy[a]) * 2 / L - (c == cy[a]) / L)
    K /= U
    D = np.abs(pts[None] - Y[:, None]); size = np.max(np.where(D > 0, np.abs(K) * D, 0)); lip = 0
    for s in (1, 2, 5, 11):
        d = s / fine; dK = np.abs(K[:, s:] - K[:, :-s]); D0 = np.minimum(D[:, s:], D[:, :-s])
        lip = max(lip, np.max(np.where(D0 >= 2 * d, dK * D0**2 / d, 0)))
    return size, lip, np.max(np.abs(K.sum(1) / fine))


print("(2) Lemma 7: sup |K||x-y|, sup |K(x,y)-K(x',y)||x-y|^2/|x-x'|, max |int K dx|")
for wild in (True, False):
    print("   coefficients", "that change with u" if wild else "that depend on the interval only")
    for i1 in (3, 4, 5, 6, 7): print("   %d scales: %.3f  %.3f  %.1e" % ((i1,) + lemma7(i1, wild)))


# ---------- (3)
def a2(N, J):
    K = 2.0**N; a = 4.0; xs, sg = [], []

    def go(p, l, j):
        if j == J: xs.append(p); sg.append(a**j); return
        s = l / K
        for i in range(2**N):
            q = p + i * s; d = i - 2**N // 4
            if d == 0: xs.extend([q, q + s / 2]); sg.extend([a**j, a**j / K**2])
            elif abs(d) == 1: xs.append(q); sg.append(a**j)
            else:
                xs.append(q); sg.append(a**j / K); go(q + s / 4, s / 4, j + 1); xs.append(q + s / 2); sg.append(a**j / K)
    xs.extend([-3.0, -1.0, -0.25]); sg.extend([1 / K] * 3); go(0.0, 1.0, 0); xs.extend([1.0, 1.25, 2.0]); sg.extend([1 / K] * 3); xs.append(4.0)
    xs = np.array(xs); sg = np.array(sg); L = np.diff(xs)
    S = np.concatenate([[0], np.cumsum(sg * L)]); W = np.concatenate([[0], np.cumsum(L / sg)]); best = 0
    for i in range(len(xs) - 1):
        d = xs[i + 1:] - xs[i]; best = max(best, np.max((S[i + 1:] - S[i]) * (W[i + 1:] - W[i]) / d**2))
    return best / K**2, len(xs)


print("(3) A_2 characteristic of the example of Section 8.3 divided by 4^N (all intervals between break points)")
for N, J in ((3, 1), (3, 2), (3, 3), (4, 1), (4, 2), (5, 1), (5, 2), (6, 1)): print("   N=%d, %d levels: %.3f  (%d break points)" % ((N, J) + a2(N, J)))
