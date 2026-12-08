"""Numerical spot checks for Section 8 of paper/sphere-skeletons/main.tex (v2).

Evidence only. Single-threaded. Run:  python3 check_sec8.py
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np

rng = np.random.default_rng(20261208)
OM = np.exp(2j * np.pi / 3)
ZETA = np.array([1.0 + 0j, OM, OM ** 2])


# ---------------------------------------------------------------- sphere <-> chart
def W(w):
    if w is None or (isinstance(w, complex) and not np.isfinite(w)) or w == np.inf:
        return np.array([0.0, 0.0, 1.0])
    w = complex(w)
    d = abs(w) ** 2 + 1
    return np.array([2 * w.real / d, 2 * w.imag / d, (abs(w) ** 2 - 1) / d])


def Winv(x):
    if 1 - x[2] < 1e-14:
        return np.inf
    return complex(x[0], x[1]) / (1 - x[2])


def P(x, y):
    return y - np.dot(x, y) * x


def rand_sphere(n=1):
    v = rng.normal(size=(n, 3))
    return v / np.linalg.norm(v, axis=1)[:, None]


def rand_rot():
    q, r = np.linalg.qr(rng.normal(size=(3, 3)))
    q = q * np.sign(np.diag(r))
    if np.linalg.det(q) < 0:
        q[:, 0] = -q[:, 0]
    return q


# ---------------------------------------------------------------- potential, field, Laguerre map
def XA(x, A):
    """X_A = -grad_S U_A, U_A = sum log|x-a|."""
    g = np.zeros(3)
    for a in A:
        g += (x - a) / np.dot(x - a, x - a)
    return -P(x, g)


def hA(x, A):
    """Laguerre centre of mass of A w.r.t. x, computed in a random generic chart."""
    rho = rand_rot()
    z = Winv(rho @ x)
    a = [Winv(rho @ ai) for ai in A]
    s = sum(1 / (z - ai) for ai in a) / len(A)
    y = np.inf if abs(s) < 1e-300 else z - 1 / s
    return rho.T @ W(y)


def check_gradient_formula():
    worst = 0.0
    worst_antipode = 0.0
    worst_inf_formula = 0.0
    for N in (3, 4, 5, 7):
        for _ in range(300):
            A = rand_sphere(N)
            x = rand_sphere(1)[0]
            y = hA(x, A)
            rhs = N / 2 * P(x, y) / (1 - np.dot(x, y))
            lhs = XA(x, A)
            worst = max(worst, np.linalg.norm(lhs - rhs) / (1 + np.linalg.norm(lhs)))
            # the case -x in A (not covered by the reduction in the written proof)
            x2 = -A[0]
            y2 = hA(x2, A)
            rhs2 = N / 2 * P(x2, y2) / (1 - np.dot(x2, y2))
            worst_antipode = max(worst_antipode,
                                 np.linalg.norm(XA(x2, A) - rhs2) / (1 + np.linalg.norm(rhs2)))
            # direct formula h = z - N p/p' with p over the finite points when a point is at infinity:
            # rotate so that x2 is the south pole (z = 0); then -x2 = A[0] is the north pole (infinity)
            # build a rotation sending x2 to -e3
            e = -np.array([0, 0, 1.0])
            v = np.cross(x2, e)
            s, cth = np.linalg.norm(v), np.dot(x2, e)
            if s < 1e-12:
                Rm = np.eye(3)
            else:
                k = v / s
                K = np.array([[0, -k[2], k[1]], [k[2], 0, -k[0]], [-k[1], k[0], 0]])
                Rm = np.eye(3) + s * K + (1 - cth) * K @ K
            Ar = [Rm @ a for a in A]
            fin = [Winv(a) for a in Ar[1:]]          # A[0] -> north pole
            pp = np.poly(fin)                         # monic, degree N-1
            p0 = np.polyval(pp, 0)
            dp0 = np.polyval(np.polyder(pp), 0)
            h0 = -N * p0 / dp0
            ytrue = Rm @ y2
            worst_inf_formula = max(worst_inf_formula, np.linalg.norm(W(h0) - ytrue))
    print(f"[8.1] gradient formula, random x:          max rel err {worst:.2e}")
    print(f"[8.1] gradient formula, x = -a_1:          max rel err {worst_antipode:.2e}")
    print(f"[8.1] h_A = z - Np/p' with infinity in A: max err     {worst_inf_formula:.2e}")


# ---------------------------------------------------------------- Mobius maps, parameter c
def mobius_from_points(a):
    """Matrix M (det 1) of the Mobius map with M(zeta_k) = a_k (a_k finite complex)."""
    z1, z2, z3 = ZETA
    w1, w2, w3 = a

    def cr_matrix(p1, p2, p3):  # map p1->0, p2->1, p3->inf
        return np.array([[p2 - p3, -p1 * (p2 - p3)], [p2 - p1, -p3 * (p2 - p1)]], dtype=complex)

    M = np.linalg.inv(cr_matrix(w1, w2, w3)) @ cr_matrix(z1, z2, z3)
    M = M / np.sqrt(np.linalg.det(M))
    return M


def mob(M, w):
    if w == np.inf:
        return np.inf if abs(M[1, 0]) < 1e-300 else M[0, 0] / M[1, 0]
    den = M[1, 0] * w + M[1, 1]
    return np.inf if abs(den) < 1e-300 else (M[0, 0] * w + M[0, 1]) / den


def c_of(M):
    al, be, ga, de = M[0, 0], M[0, 1], M[1, 0], M[1, 1]
    X0 = 0.5 * (abs(al) ** 2 + abs(be) ** 2 + abs(ga) ** 2 + abs(de) ** 2)
    X3 = 0.5 * (abs(be) ** 2 + abs(de) ** 2 - abs(al) ** 2 - abs(ga) ** 2)
    X12 = -(np.conj(al) * be + np.conj(ga) * de)
    return np.array([X12.real, X12.imag, X3]) / X0


def Uc(xi, c):
    return sum(np.log(np.linalg.norm(xi - W(z))) for z in ZETA) - 1.5 * np.log(1 - np.dot(c, xi))


def UA(x, A):
    return sum(np.log(np.linalg.norm(x - a)) for a in A)


def check_conjugacy_and_ball():
    e_conj = e_U = e_sharp = 0.0
    for _ in range(300):
        A3 = rand_sphere(3)
        a = [Winv(p) for p in A3]
        M = mobius_from_points(a)
        c = c_of(M)
        assert np.linalg.norm(c) < 1
        # conjugacy h_A(mu(w)) = mu(1/w^2)
        for _ in range(3):
            w = complex(*rng.normal(size=2))
            lhs = hA(W(mob(M, w)), A3)
            rhs = W(mob(M, 1 / w ** 2))
            e_conj = max(e_conj, np.linalg.norm(lhs - rhs))
        # U_A o mu - U_c constant
        vals = []
        for _ in range(5):
            w = complex(*rng.normal(size=2))
            vals.append(UA(W(mob(M, w)), A3) - Uc(W(w), c))
        e_U = max(e_U, np.ptp(vals))
        # chordal identity |mu xi - mu eta|^2 = mu#(xi) mu#(eta) |xi - eta|^2
        w1, w2 = complex(*rng.normal(size=2)), complex(*rng.normal(size=2))
        xi, eta = W(w1), W(w2)
        sh = lambda p: np.sqrt(1 - c @ c) / (1 - c @ p)
        lhs = np.linalg.norm(W(mob(M, w1)) - W(mob(M, w2))) ** 2
        e_sharp = max(e_sharp, abs(lhs - sh(xi) * sh(eta) * np.linalg.norm(xi - eta) ** 2))
    print(f"[8.3] conjugacy h_A = mu h_0 mu^-1:       max err {e_conj:.2e}")
    print(f"[8.4b] U_A o mu_A - U_c constant:          max spread {e_U:.2e}")
    print(f"[8.4a] chordal identity with mu#:          max err {e_sharp:.2e}")


# ---------------------------------------------------------------- critical points of U_c
def Rc(w, c):
    ch = complex(c[0], c[1])
    return (np.conj(ch) - (1 + c[2]) * w ** 2) / ((1 - c[2]) - ch * w ** 2)


def dRc(w, c):
    ch = complex(c[0], c[1])
    num = np.conj(ch) - (1 + c[2]) * w ** 2
    den = (1 - c[2]) - ch * w ** 2
    return (-2 * (1 + c[2]) * w * den + 2 * ch * w * num) / den ** 2


def crit_points(c, tol=1e-9):
    """Fixed points of w -> conj(R_c(w)) in C (plus infinity if c_h = 0)."""
    ch = complex(c[0], c[1])
    # R_c = P/Q with P = conj(ch) - (1+c3) w^2, Q = (1-c3) - ch w^2
    Pc = np.array([-(1 + c[2]), 0, np.conj(ch)])   # highest first
    Qc = np.array([-ch, 0, (1 - c[2])])
    # R* has conjugated coefficients
    Ps, Qs = np.conj(Pc), np.conj(Qc)
    # R*(P/Q) = z  ->  Ps2 P^2 + Ps1 P Q + Ps0 Q^2 = z (Qs2 P^2 + Qs1 P Q + Qs0 Q^2)
    PP, PQ, QQ = np.polymul(Pc, Pc), np.polymul(Pc, Qc), np.polymul(Qc, Qc)
    lhs = np.polyadd(np.polyadd(Ps[0] * PP, Ps[1] * PQ), Ps[2] * QQ)
    rhs = np.polyadd(np.polyadd(Qs[0] * PP, Qs[1] * PQ), Qs[2] * QQ)
    poly = np.polysub(lhs, np.polymul([1, 0], rhs))
    roots = np.roots(poly)
    out = []
    for z in roots:
        # polish with Newton on F(z) = conj(R(z)) - z as a real 2D map
        for _ in range(30):
            Fz = np.conj(Rc(z, c)) - z
            d = dRc(z, c)
            # d/dz conj(R) = 0, d/dzbar conj(R) = conj(R'); F = conj(R) - z
            # real Jacobian of (x,y) -> F: use complex: dF = conj(R') dzbar - dz
            # solve conj(d) * conj(dz) - dz = -Fz
            a_, b_ = -1.0, np.conj(d)
            # dz = (conj(b) * conj(-Fz)... ) solve linear: a dz + b conj(dz) = r
            r = -Fz
            denom = abs(a_) ** 2 - abs(b_) ** 2
            if abs(denom) < 1e-14:
                break
            dz = (np.conj(a_) * r - b_ * np.conj(r)) / denom
            z = z + dz
            if abs(dz) < 1e-15 * (1 + abs(z)):
                break
        if abs(np.conj(Rc(z, c)) - z) < tol * (1 + abs(z)) ** 2 and np.isfinite(z):
            if all(abs(z - u) > 1e-7 * (1 + abs(z)) for u, _ in out):
                out.append((z, abs(dRc(z, c))))
    if abs(ch) < 1e-14:
        out.append((np.inf, 0.0))
    return out  # list of (w, |R_c'(w)|): max iff < 1


def region(w):
    if w == np.inf:
        return "inf"
    ang = np.angle(w) % (2 * np.pi)
    j = int(ang // (np.pi / 3))
    return f"S{j}{'in' if abs(w) < 1 else 'out'}"


def rand_in_ch(n):
    out = []
    while len(out) < n:
        c = rng.uniform(-1, 1, size=3)
        if c @ c < 1 and c[2] > 0 and c[1] > 0 and np.sqrt(3) * c[0] - c[1] > 0:
            out.append(c)
    return out


def check_critical_points(n=3000):
    bad = 0
    counts = {}
    nOmega = 0
    for c in rand_in_ch(n):
        cps = crit_points(c)
        regs = sorted((region(w), 'max' if k < 1 else 'sad') for w, k in cps)
        key = tuple(regs)
        counts[key] = counts.get(key, 0) + 1
        ok = (('S0out', 'max') in regs and ('S2in', 'sad') in regs and ('S5in', 'sad') in regs)
        for w, k in cps:
            if region(w) == 'S2in' and not (5 * np.pi / 6 < np.angle(w) < np.pi):
                ok = False
            # chord property: c on the open segment (xi, h0(xi)), lambda < 1/(1+k) for maxima
            xi, eta = W(w), W(1 / w ** 2)
            lam = np.dot(c - xi, eta - xi) / np.dot(eta - xi, eta - xi)
            if np.linalg.norm(c - ((1 - lam) * xi + lam * eta)) > 1e-7 or not (0 < lam < 1):
                ok = False
            kk = 2 * abs(w) * (1 + abs(w) ** 2) / (1 + abs(w) ** 4)
            nu = kk * lam / (1 - lam)
            if abs(nu - k) > 1e-6 * (1 + k):
                ok = False
        if len(cps) == 5:
            nOmega += 1
            if not (('S0in', 'max') in regs and ('S0in', 'sad') in regs):
                ok = False
        elif len(cps) != 3:
            ok = False
        bad += (not ok)
    print(f"[8.8/8.14] {n} random c in Ch: {bad} violations; {nOmega} with five critical points")
    for k, v in sorted(counts.items(), key=lambda t: -t[1]):
        print("     ", v, k)


def check_fold(n=20000):
    bad = 0
    for _ in range(n):
        w = complex(*rng.normal(size=2)) * rng.choice([0.3, 1, 3])
        if min(abs(w - z) for z in ZETA) < 1e-6 or abs(w) < 1e-9:
            continue
        xi, eta = W(w), W(1 / w ** 2)
        kk = 2 * abs(w) * (1 + abs(w) ** 2) / (1 + abs(w) ** 4)
        cs = (kk * xi + eta) / (1 + kk)
        inch = cs[2] > 0 and cs[1] > 0 and np.sqrt(3) * cs[0] - cs[1] > 0
        ins0 = (abs(w) < 1) and (0 < np.angle(w) < np.pi / 3)
        bad += (inch != ins0)
    print(f"[8.10] fold: c*(w) in Ch <=> w in S0in, {n} samples: {bad} violations")


# ---------------------------------------------------------------- gradient flow of U_c
def h0vec(x):
    d = 1 + x[2] ** 2
    return np.array([x[0] ** 2 - x[1] ** 2, -2 * x[0] * x[1], -2 * x[2]]) / d


def Xc(x, c):
    eta = h0vec(x)
    return 1.5 * (P(x, eta) / (1 - x @ eta) - P(x, c) / (1 - x @ c))


def check_Xc_formula(n=500):
    err = 0.0
    Zv = [W(z) for z in ZETA]
    for _ in range(n):
        c = rand_in_ch(1)[0] * rng.uniform(0.2, 1.0)
        x = rand_sphere(1)[0]
        g = np.zeros(3)
        for z in Zv:
            g += (x - z) / np.dot(x - z, x - z)
        g = P(x, g) + 1.5 * P(x, c) / (1 - c @ x)  # grad_S U_c
        err = max(err, np.linalg.norm(Xc(x, c) + g) / (1 + np.linalg.norm(g)))
    print(f"[8.8] X_c = 3/2 (F(eta) - F(c)):           max rel err {err:.2e}")


def check_crossing(n=3000):
    bad = 0
    normals = {'C': np.array([0, 0, 1.0]), '0': np.array([0, 1.0, 0]),
               '60': np.array([-np.sqrt(3) / 2, 0.5, 0]), '120': np.array([-np.sqrt(3) / 2, -0.5, 0])}
    for _ in range(n):
        c = rng.uniform(-1, 1, size=3)
        if c @ c >= 1:
            continue
        for name, nv in normals.items():
            # random point on L = plane cap S^2
            u = rng.normal(size=3)
            u = u - (u @ nv) * nv
            u /= np.linalg.norm(u)
            if min(np.linalg.norm(u - W(z)) for z in ZETA) < 1e-3:
                continue
            lhs = nv @ Xc(u, c)
            rhs = -1.5 * (nv @ c) / (1 - c @ u)
            bad += abs(lhs - rhs) > 1e-9 * (1 + abs(rhs))
    print(f"[8.9] crossing formula n.X_c on mirror circles: {bad} violations")


def tangent_basis(x):
    a = np.array([1.0, 0, 0]) if abs(x[0]) < 0.9 else np.array([0, 1.0, 0])
    e1 = a - (a @ x) * x
    e1 /= np.linalg.norm(e1)
    e2 = np.cross(x, e1)
    return e1, e2


def lin_Xc(x, c, h=1e-6):
    e1, e2 = tangent_basis(x)
    J = np.zeros((2, 2))
    for j, e in enumerate((e1, e2)):
        xp = x + h * e
        xp /= np.linalg.norm(xp)
        xm = x - h * e
        xm /= np.linalg.norm(xm)
        d = (Xc(xp, c) - Xc(xm, c)) / (2 * h)
        J[0, j], J[1, j] = d @ e1, d @ e2
    return J, e1, e2


def flow_to_end(x0, c, sign=+1.0, tmax=200.0, ds=2e-3, crits=()):
    """Follow the (normalized) field sign*X_c from x0; return label of the end point."""
    x = x0.copy()
    Zv = [W(z) for z in ZETA]
    s = 0.0
    while s < tmax:
        def f(y):
            v = sign * Xc(y, c)
            nv = np.linalg.norm(v)
            return v / nv if nv > 0 else v
        k1 = f(x)
        k2 = f(x + 0.5 * ds * k1)
        k3 = f(x + 0.5 * ds * k2)
        k4 = f(x + ds * k3)
        x = x + ds / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        x /= np.linalg.norm(x)
        s += ds
        for j, z in enumerate(Zv):
            if np.linalg.norm(x - z) < 3e-3:
                return ("Z", j)
        for j, (cp, _) in enumerate(crits):
            if np.linalg.norm(x - cp) < 3e-3:
                return ("crit", j)
    return ("none", -1)


def separatrix_endpoints(c, w_s, eps=1e-4):
    x = W(w_s)
    J, e1, e2 = lin_Xc(x, c)
    ev, V = np.linalg.eig(J)
    i = int(np.argmax(ev.real))  # unstable direction of X_c = descending direction of U_c
    v = V[0, i].real * e1 + V[1, i].real * e2
    v /= np.linalg.norm(v)
    ends = []
    for sg in (+1, -1):
        y = x + sg * eps * v
        y /= np.linalg.norm(y)
        ends.append(flow_to_end(y, c))
    return ends


def check_separatrices(n=40):
    names = {0: '1', 1: 'om', 2: 'om2'}
    stats = {}
    bad25 = 0
    tested = 0
    for c in rand_in_ch(20 * n):
        cps = crit_points(c)
        if len(cps) != 5:
            continue
        tested += 1
        for w, k in cps:
            if k > 1:
                ends = separatrix_endpoints(c, w)
                lab = tuple(sorted(names.get(e[1], '?') if e[0] == 'Z' else e[0] for e in ends))
                r = region(w)
                stats.setdefault(r, {}).setdefault(lab, 0)
                stats[r][lab] += 1
                if r == 'S2in' and lab != ('om', 'om2'):
                    bad25 += 1
                if r == 'S5in' and lab != ('1', 'om2'):
                    bad25 += 1
        if tested >= n:
            break
    print(f"[8.17/8.24] descending separatrices, {tested} parameters in Omega: s2/s5 violations {bad25}")
    for r, d in stats.items():
        print("     ", r, d)


def check_walls():
    # wall Pi_60: c = (t cos 60, t sin 60, c3)
    nb = 0
    nfive = 0
    for _ in range(4000):
        t = rng.uniform(0, 1)
        c3 = rng.uniform(0, 1)
        c = np.array([t * 0.5, t * np.sqrt(3) / 2, c3])
        if c @ c >= 1:
            continue
        cps = crit_points(c)
        if len(cps) != 5:
            continue
        nfive += 1
        on = [(abs(w), 'max' if k < 1 else 'sad') for w, k in cps
              if abs(np.angle(w) - np.pi / 3) < 1e-6]
        on.sort()
        pattern = [p for _, p in on]
        if pattern != ['max', 'sad', 'max'] or not (on[0][0] < 1 and on[1][0] < 1 and on[2][0] > 1):
            nb += 1
    print(f"[8.23c] wall Pi_60: {nfive} parameters with five critical points; order m',s',m0 violated in {nb}")
    # wall Pi_C: c3 = 0
    nb = 0
    nfive = 0
    for _ in range(4000):
        c = np.array([rng.uniform(0, 1), rng.uniform(0, 1), 0.0])
        if c @ c >= 1 or not (np.sqrt(3) * c[0] - c[1] > 0):
            continue
        cps = crit_points(c)
        if len(cps) != 5:
            continue
        nfive += 1
        sad = [w for w, k in cps if k > 1]
        if not all(abs(abs(w) - 1) < 1e-6 for w in sad):
            nb += 1
    print(f"[8.23a] wall Pi_C: {nfive} parameters with five critical points; saddles off C0 in {nb}")


def check_dipole_axis():
    err = 0.0
    for t in np.linspace(0.05, 0.95, 19):
        c = np.array([0, 0, t])
        cps = crit_points(c)
        r2 = (1 - t) / (1 + t)
        want = [r2 * np.exp(1j * np.pi / 3), -r2, r2 * np.exp(-1j * np.pi / 3), 0.0]
        for wv in want:
            err = max(err, min(abs(w - wv) for w, _ in cps if w != np.inf))
        assert any(w == np.inf for w, _ in cps)
    print(f"[8.14 ii] dipole axis critical points: max err {err:.2e}")


if __name__ == "__main__":
    check_gradient_formula()
    check_conjugacy_and_ball()
    check_Xc_formula()
    check_crossing()
    check_fold()
    check_dipole_axis()
    check_critical_points()
    check_walls()
    check_separatrices()
