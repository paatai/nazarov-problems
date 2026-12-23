# Curated by Paata Ivanisvili
# Limits of n^p E_n(p) (family I) and of the scaled alternation points n*tau_j (families I and II), by Richardson
# extrapolation in 1/n^2, n = 2m.  To be compared with the solution of the limit equation (solve_eq.py, second_branch.py).
import sys
from mpmath import mp, mpf, matrix, lu_solve, cos, pi, sqrt, sin
mp.dps = 45

def horner(c, t):
    s = c[-1]
    for a in reversed(c[:-1]):
        s = s * t + a
    return s

def remez(al, deg, cc=None, top=None, X=None, its=25):
    f = (lambda t: (t ** al if t > 0 else mpf(0))) if cc is None else (lambda t: (t ** al if t > 0 else mpf(0)) - cc * t ** top)
    n = deg + 2
    if X is None:
        X = [((1 - cos(pi * j / (n - 1))) / 2) for j in range(n)]
    for it in range(its):
        A = matrix(n, n); b = matrix(n, 1)
        for i in range(n):
            q = mpf(1)
            for j in range(deg + 1):
                A[i, j] = q; q = q * X[i]
            A[i, deg + 1] = (-1) ** i
            b[i] = f(X[i])
        sol = lu_solve(A, b)
        c = [sol[j] for j in range(deg + 1)]; E = sol[deg + 1]
        err = lambda t: f(t) - horner(c, t)
        zs = []
        for i in range(n - 1):
            a, bb = X[i], X[i + 1]; sa = err(a) > 0
            for _ in range(45):
                m = (a + bb) / 2
                if (err(m) > 0) == sa: a = m
                else: bb = m
            zs.append((a + bb) / 2)
        ends = [mpf(0)] + zs + [mpf(1)]
        newX = [mpf(0)]
        g = (sqrt(5) - 1) / 2
        for i in range(1, n - 1):
            lo, hi = sqrt(ends[i]), sqrt(ends[i + 1]); sg = 1 if err(X[i]) > 0 else -1
            x1, x2 = hi - g * (hi - lo), lo + g * (hi - lo)
            f1, f2 = sg * err(x1 ** 2), sg * err(x2 ** 2)
            for _ in range(80):
                if f1 < f2: lo, x1, f1 = x1, x2, f2; x2 = lo + g * (hi - lo); f2 = sg * err(x2 ** 2)
                else: hi, x2, f2 = x2, x1, f1; x1 = hi - g * (hi - lo); f1 = sg * err(x1 ** 2)
            newX.append(((lo + hi) / 2) ** 2)
        newX.append(mpf(1))
        mx = max(abs(err(t)) for t in newX); X = newX
        if abs(mx - abs(E)) < mpf(10) ** (-26) * mx: break
    return c, abs(E), X

def richardson(ns, vals):
    # polynomial extrapolation in 1/n^2
    x = [1 / mpf(n) ** 2 for n in ns]; T = list(vals)
    for k in range(1, len(x)):
        T = [(x[i + k] * T[i] - x[i] * T[i + 1]) / (x[i + k] - x[i]) for i in range(len(T) - 1)]
    return T[0]

if __name__ == "__main__":
    ms = [6, 8, 10, 12, 14, 16, 18]
    for p in ("0.5", "1", "1.5", "3", "4.5"):
        al = mpf(p) / 2; lam = []; pts = []
        for m in ms:
            c, E, X = remez(al, m)
            lam.append((2 * mpf(m)) ** mpf(p) * E); pts.append([2 * m * sqrt(X[j]) for j in range(1, 5)])
        a = richardson([2 * m for m in ms], lam); b = richardson([2 * m for m in ms[1:]], lam[1:])
        print("family I  p=%s  mu(p)=%s (last two extrapolants differ by %s)  x_1..x_4 = %s" % (p, mp.nstr(a, 11), mp.nstr(abs(a - b), 2),
              " ".join(mp.nstr(richardson([2 * m for m in ms], [q[j] for q in pts]), 8) for j in range(4))), flush=True)
    p, L = mpf(1), mpf(1) / 2
    al = p / 2; pts = []
    for m in ms:
        M = L * abs(sin(pi * p / 2)) / (2 * mpf(m)) ** p
        c0, E0, X = remez(al, m - 1)
        s = (-1) ** m
        a, fa = mpf(0), E0 - M
        b = mpf(s) * 1
        while True:
            q, E, X = remez(al, m - 1, b, m); 
            if E > M: break
            b *= 2
        fb = E - M; lo, flo, hi, fhi = a, fa, b, fb
        for _ in range(40):
            cc = hi - fhi * (hi - lo) / (fhi - flo)
            q, E, X = remez(al, m - 1, cc, m, X)
            fc = E - M
            if fc > 0:
                hi, fhi = cc, fc; flo = flo / 2 if _ % 2 else flo
            else:
                lo, flo = cc, fc; fhi = fhi / 2 if _ % 2 else fhi
            if abs(fc) < mpf(10) ** (-22): break
        pts.append([2 * m * sqrt(X[j]) / pi for j in range(1, 5)])
        print("family II m=%d residual %s  y_j/pi: %s" % (m, mp.nstr(fc, 2), " ".join(mp.nstr(t, 8) for t in pts[-1])), flush=True)
    print("family II p=1, L=1/2 extrapolated y_j/pi:", " ".join(mp.nstr(richardson([2 * m for m in ms], [q[j] for q in pts]), 8) for j in range(4)))
