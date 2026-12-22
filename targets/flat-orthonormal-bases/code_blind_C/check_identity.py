"""High precision checks (60 digits), small N.

Part 1.  Lemma 1.2(b):  int_J (x-a)|K(x,a)|^2 dx + int_J (b-x)|K(x,b)|^2 dx = N,
         for real and complex exponents with multiplicities; moments are computed exactly.
Part 2.  Lemma 1.2(a) at random points:  d/dx K(x,x) = |K(x,b)|^2 - |K(x,a)|^2.
Part 3.  Proposition 1.4: for the weight e^{-2|x|} on the real line every eigenfunction v of Re D on H(Xi), normalized in
         L^2(e^{-2|x|}dx), satisfies |v(x)| <= 2e e^{|x|}.  Printed: the largest value of e^{-|x|}|v(x)|.
"""
import random
import mpmath as mp

mp.mp.dps = 60


def funcs(Z):
    out, cnt = [], {}
    for z in Z:
        r = cnt.get(z, 0)
        cnt[z] = r + 1
        out.append((mp.mpc(z), r))
    return out


def moment(alpha, n, a, b):
    """int_a^b x^n e^{alpha x} dx"""
    if abs(alpha) * (abs(a) + abs(b)) < mp.mpf('1e-3'):
        s, t = mp.mpf(0), mp.mpf(1)
        for k in range(40):
            s += t * (b ** (n + k + 1) - a ** (n + k + 1)) / (n + k + 1)
            t *= alpha / (k + 1)
        return s
    ea, eb = mp.e ** (alpha * a), mp.e ** (alpha * b)
    v = (eb - ea) / alpha
    for m in range(1, n + 1):
        v = (b ** m * eb - a ** m * ea - m * v) / alpha
    return v


def identity(Z, a, b):
    F = funcs(Z)
    N = len(F)
    a, b = mp.mpf(a), mp.mpf(b)
    G, X = mp.matrix(N), mp.matrix(N)
    for i, (z, r) in enumerate(F):
        for j, (w, t) in enumerate(F):
            al = 1j * z + mp.conj(1j * w)
            G[i, j] = moment(al, r + t, a, b)
            X[i, j] = moment(al, r + t + 1, a, b)
    Gi = G ** -1

    def h(x):
        return mp.matrix([x ** r * mp.e ** (1j * z * x) for z, r in F])

    def coef(y):                                       # K(x,y) = sum_i coef(y)_i f_i(x)
        return (Gi * h(y)).apply(mp.conj)

    def K(x, y):
        c, f = coef(y), h(x)
        return sum(c[i] * f[i] for i in range(N))

    def quad(M, c):
        return mp.re(sum(c[i] * mp.conj(c[j]) * M[i, j] for i in range(N) for j in range(N)))

    ca, cb = coef(a), coef(b)
    left = quad(X, ca) - a * quad(G, ca)
    right = b * quad(G, cb) - quad(X, cb)
    err = mp.mpf(0)
    for _ in range(3):
        x = a + (b - a) * mp.mpf(random.random())
        e = mp.mpf('1e-15')
        der = mp.re(K(x + e, x + e) - K(x - e, x - e)) / (2 * e)
        rhs = abs(K(x, b)) ** 2 - abs(K(x, a)) ** 2
        err = max(err, abs(der - rhs) / (1 + abs(rhs)))
    return N, left, right, err


def proposition(Xi):
    F = funcs(Xi)
    N = len(F)

    def mom(d, k):                                     # int x^k e^{i d x} e^{-2|x|} dx
        return mp.factorial(k) * (1 / (2 - 1j * d) ** (k + 1) + (-1) ** k / (2 + 1j * d) ** (k + 1))

    G = mp.matrix(N)
    D = mp.matrix(N)
    pos = {(z, r): i for i, (z, r) in enumerate(F)}
    for k, (z, r) in enumerate(F):
        for l, (w, t) in enumerate(F):
            G[l, k] = mom(z - w, r + t)                # <f_k, f_l>
        D[k, k] = z
        if r:
            D[pos[(z, r - 1)], k] = -1j * r            # D(x^r e^{izx}) = z x^r e^{izx} - i r x^{r-1} e^{izx}
    A = (G * D + D.H * G) / 2
    L = mp.cholesky(G)
    Li = L ** -1
    lam, Y = mp.eighe(Li * A * Li.H)
    C = Li.H * Y
    worst = mp.mpf(0)
    R = 12 + 2 * N
    pts = [mp.mpf(i) / 20 for i in range(-20 * R, 20 * R + 1)] if N <= 6 else [mp.mpf(i) / 10 for i in range(-10 * R, 10 * R + 1)]
    for x in pts:
        f = [x ** r * mp.e ** (1j * z * x - abs(x)) for z, r in F]
        for j in range(N):
            worst = max(worst, abs(sum(C[k, j] * f[k] for k in range(N))))
    return N, worst


if __name__ == "__main__":
    random.seed(5)
    U = random.uniform
    print("Lemma 1.2: name, N, left term, right term, left+right-N, error of (a)")
    for name, Z, a, b in [
        ('one point', [0], -1, 2),
        ('two points', [0, 3.59], -1, 2),
        ('multiplicity 6', [0] * 6, -1, 2),
        ('two clusters', [0] * 4 + [7.3] * 4, -1, 2),
        ('AP, step 3.8', [3.8 * j for j in range(8)], -1, 2),
        ('AP, step 1', [1.0 * j for j in range(8)], -1, 2),
        ('random', [U(0, 25) for _ in range(10)], -1, 2),
        ('random, sparse', [U(0, 400) for _ in range(9)], -1, 2),
        ('powers of 2', [2 ** j for j in range(9)], -1, 2),
        ('another J', [U(0, 25) for _ in range(8)], 0.3, 1.7),
        ('complex', [complex(U(0, 12), U(-3, 3)) for _ in range(7)], -1, 2),
        ('real exponentials', [1j * U(-6, 6) for _ in range(6)], -1, 2),
        ('complex, mult.', [2 + 1j] * 3 + [-1 - 2j] * 2 + [0.5j], -1, 2),
    ]:
        N, le, ri, err = identity(Z, a, b)
        print('  %-20s %3d  %s  %s  %s  %s' % (name, N, mp.nstr(le, 12), mp.nstr(ri, 12), mp.nstr(le + ri - N, 2), mp.nstr(err, 2)), flush=True)
    print("Proposition 1.4 (weight e^{-2|x|}): name, N, max_j sup_x e^{-|x|}|v_j(x)|  (proved: <= 2e = 5.44)")
    for name, Xi in [
        ('one point', [0]),
        ('multiplicity 6', [0] * 6),
        ('multiplicity 12', [0] * 12),
        ('two clusters', [0] * 5 + [6] * 5),
        ('AP, step 1', [mp.mpf(j) for j in range(10)]),
        ('AP, step 4', [mp.mpf(4 * j) for j in range(10)]),
        ('random', [mp.mpf(U(0, 20)) for _ in range(10)]),
        ('powers of 2', [mp.mpf(2) ** j for j in range(8)]),
    ]:
        N, w = proposition(Xi)
        print('  %-20s %3d  %s' % (name, N, mp.nstr(w, 4)), flush=True)
