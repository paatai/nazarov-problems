# Curated by Paata Ivanisvili
# Numerical tests, NOT part of the proof.
# (1) Value of the explicit extremal set M_3(beta, chi_*) by polar quadrature of its boundary against E(s).
# (2) Random convex sets M in the upper half disc with [0,1]x{0} in M that satisfy the direction condition
#     xi >= (1+rho) s l(xi,y) whenever l(xi,y) >= h |(xi,y)|, random tau: the normalized value must be <= 0.
# (3) The cone lemma for random P and v in dimension d.
import numpy as np, math
from ballfun import Fixed
rng = np.random.default_rng(5)
def polar_value(poly_r, phi, s, tau, d, h):
    """(d+1) J(M) from r(phi)"""
    l = s*np.cos(phi) + tau*np.sin(phi)
    f = np.sin(phi)**(d - 2)*poly_r**d*(poly_r*l - h)
    return float(((f[1:] + f[:-1])/2*np.diff(phi)).sum())
def radial(points, phi):
    """radial function of conv(points) cut with the unit disc; points contain 0 and (1,0)"""
    from scipy.spatial import ConvexHull
    H = ConvexHull(points).equations                     # a.x + b <= 0
    c, s_ = np.cos(phi), np.sin(phi); r = np.ones_like(phi)
    for a1, a2, b in H:
        t = a1*c + a2*s_; m = t > 1e-14
        r[m] = np.minimum(r[m], np.maximum(-b, 0)/t[m])
    return r
for d in (3, 4, 7, 20):
    P = Fixed(d); h, rho = float(P.h.mid()), float(P.rho.mid()); n = d - 1; eps = d*(1 - h); r0 = math.sqrt(1/h**2 - 1); sp = r0/math.hypot(r0, rho)
    phi = np.linspace(0, math.pi, 200001); worst = -9; err = 0; cnt = 0
    for s in np.linspace(-eps*.98, sp*.98, 9):
        q = s/math.sqrt(1 - s*s)/float(P.E.mid()); 
        F = float(P.F(q, 0)[0].mid()) if q > -1/float(P.rhohat.mid()) else float(P.F(q, 0, x0const=-1)[0].mid())
        E = F*(1 - s*s)**((n - 1)/2)                      # = n d (d+1) J_1(M_3)
        p0 = math.acos(s); de = max(math.atan(rho*s/math.sqrt(1 - s*s)), -math.acos(h)); chi = p0 - math.acos(h - s/d); beta = p0 - de
        r = np.zeros_like(phi); m = phi <= beta; r[m] = 1.0
        m2 = phi < chi; psi = (math.pi - chi)/2; r[m2] = math.sin(psi)/np.sin(psi + phi[m2])   # chord from (1,0) to e_chi
        val = n*d*polar_value(r, phi, s, math.sqrt(1 - s*s), d, h)
        err = max(err, abs(val - E))
        for _ in range(150):
            tau = math.sqrt(1 - s*s)*rng.uniform(.6, 1)**rng.integers(0, 2)
            k = rng.integers(1, 7); ang = rng.uniform(0, math.pi, k); rad = rng.uniform(0, 1, k)**.2*1.15
            if rng.random() < .5: ang = np.clip(rng.normal((chi + beta)/2, .3, k), 1e-3, math.pi - 1e-3)
            pts = np.vstack([[0, 0], [1, 0], np.c_[rad*np.cos(ang), rad*np.sin(ang)]])
            # direction condition: remove directions that violate it (cut by the ray of the largest admissible direction)
            l = s*np.cos(phi) + tau*np.sin(phi); badd = (l >= h) & (np.cos(phi) < (1 + rho)*s*l)
            r = radial(pts, phi); amax = ang.max(); r[phi > amax] = 0
            if (badd & (phi <= amax)).any(): r[phi >= phi[badd].min()] = 0
            v = n*d*polar_value(r, phi, s, tau, d, h); worst = max(worst, v); cnt += 1
    print('d', d, ' extremal set: max |quadrature - E(s)| = %.1e;  random admissible sets: %d, largest value %.2e' % (err, cnt, worst))
# (3) cone lemma by random trials
from scipy.optimize import linprog
def cones(P, v, rho):
    """points p_j and vectors n_j of Lemma 2 (generic case: conv P meets the interior of the cone, or not)"""
    d = P.shape[1]; Bm = np.eye(d) - (1 + rho)*np.outer(v, v); G = P@Bm@P.T; m = len(P)
    # maximize -lam^T G lam over the simplex within the past cone by projected ascent on lam (small sizes): active sets
    import itertools
    best = (0, None)
    for k in range(1, min(m, d + 1) + 1):
        for I in itertools.combinations(range(m), k):
            g = G[np.ix_(I, I)]; A = np.block([[g, -np.ones((k, 1))], [np.ones((1, k)), np.zeros((1, 1))]])
            try: sol = np.linalg.solve(A, np.r_[np.zeros(k), 1])
            except np.linalg.LinAlgError: continue
            lam = sol[:k]
            if (lam <= 1e-12).any(): continue
            x = lam@P[list(I)]; qx = -x@Bm@x
            if x@v < 0 and qx > best[0] and ((P@Bm@x) >= x@Bm@x - 1e-9).all(): best = (qx, (I, lam, x))
    return Bm, best[1]
for d in (3, 4, 5):
    Pq = Fixed(d); h, rho = float(Pq.h.mid()), float(Pq.rho.mid()); nA = 0; viol = 0; tests = 0
    while nA < 60:
        P = rng.normal(size=(d + 2, d)); P /= np.linalg.norm(P, axis=1)[:, None]
        if linprog(np.zeros(len(P)), A_eq=np.vstack([P.T, np.ones(len(P))]), b_eq=np.r_[np.zeros(d), 1]).status != 0: continue
        v = rng.normal(size=d); v /= np.linalg.norm(v)
        if rng.random() < .6: v = -P[0] + rng.normal(size=d)*.5; v /= np.linalg.norm(v)
        Bm, res = cones(P, v, rho)
        if res is None: continue                          # case B
        I, lam, x = res; nA += 1; pj = P[list(I)]
        if len(I) == 1: nj = None
        else: a = pj - x; nj = a/np.sqrt(np.einsum('ij,jk,ik->i', a, Bm, a))[:, None]
        U = rng.normal(size=(4000, d))*.25 + v*rng.uniform(.5, 1.5, 4000)[:, None]; U /= np.linalg.norm(U, axis=1)[:, None]; U = U[U@v >= h]
        j = np.zeros(len(U), int) if nj is None else np.argmax(U@Bm@nj.T, axis=1)
        w = np.einsum('ij,jk,ik->i', pj[j], Bm, U); viol += (w < -1e-9).sum(); tests += len(U)
        if nj is not None: assert (np.argmax(pj@Bm@nj.T, axis=1) == np.arange(len(I))).all()
    print('d', d, ' cone lemma: %d configurations with conv P meeting the open cone, %d directions, violations %d' % (nA, tests, viol))
