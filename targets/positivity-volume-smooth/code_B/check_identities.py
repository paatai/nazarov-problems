# Curated by Paata Ivanisvili
# Sanity checks (not used in any proof) for constructor_B.md:
#  A. Section 11: identities (11.2), (11.5), conductivity lemma, relation d = q^{n/(n-2)} for n = 3, 4, 5 (exact rational jets at a point)
#  B. (Lemmas 6.1 and 6.3 are tested in check_saddle.py)
#  C. Lemma 5.3, Step 1: phase Hessian with small margin mu stays bounded, the gap is ~ mu; least singular value ~ (mu/K)^{1/2}
import sympy as sp, numpy as np, random
random.seed(3)

def part_A(n):
    x = sp.symbols('x1:%d' % (n+1))
    rp = lambda deg: sum(sp.Rational(random.randint(-4, 4), 7)*sp.prod([x[random.randrange(n)] for _ in range(k)]) for k in range(deg+1) for _ in range(3))
    # curved background: conformally perturbed diagonal metric
    g = sp.diag(*[1+sp.Rational(1, 5)*x[i]*x[(i+1) % n]+sp.Rational(1, 7)*x[i]**2 for i in range(n)])
    vol = sp.sqrt(g.det()); gi = g.inv()
    grad = lambda f: [gi[i, i]*sp.diff(f, x[i]) for i in range(n)]
    div = lambda X: sum(sp.diff(vol*X[i], x[i]) for i in range(n))/vol
    U = 1+rp(3); Lam = sp.Integer(7*(7+n-1)); N = 7
    lap = div(grad(U)); R = lap+Lam*U
    gu2 = sum(gi[i, i]*sp.diff(U, x[i])**2 for i in range(n))
    D = N**2*U**2+gu2; f = R/D
    b = 1-f*U
    s = 1-(N**2*f*U-div([f*c for c in grad(U)]))/Lam
    pt = {x[i]: sp.Rational(random.randint(1, 5), 11) for i in range(n)}
    e1 = div([b*c for c in grad(U)])+Lam*s*U
    r1 = sp.N(e1.subs(pt), 30)
    # division by a positive factor
    v = 1+sp.Rational(1, 9)*rp(2)**2
    q = b*v**2; d = s*v**2+v*div([b*c for c in grad(v)])/Lam
    e2 = div([q*c for c in grad(U/v)])+Lam*d*U/v
    r2 = sp.N(e2.subs(pt), 30)
    # relation of exponents
    bb, vv, ss = sp.symbols('bb vv ss', positive=True)
    ps = sp.Rational(n+2, n-2); qs = sp.Rational(n, n-2)
    r3 = sp.simplify(sp.powsimp(vv*bb**qs*vv**ps/(bb*vv**2)**qs, force=True))
    print('n=%d: (11.2) %s, (11.5) %s, d/q^{n/(n-2)} = %s' % (n, sp.nstr(r1, 5) if hasattr(sp, 'nstr') else r1, r2, r3))

for n in (3, 4, 5):
    part_A(n)

# ---------- C ----------
rng = np.random.default_rng(0)
for mu in (1e-1, 1e-2, 1e-3):
    K = mu**-3*1e3; nn = 4
    maxQ = 0; gapmin = 1e9; smin = 1e9
    for _ in range(300):
        O, _x = np.linalg.qr(rng.normal(size=(nn, nn))); H = rng.normal(size=(nn, nn)); H = H+H.T; H /= np.linalg.norm(H, 2)
        e, vv = O[:, 0], O[:, 1]; beta = rng.random()*3
        tr = e @ H @ e+(1+beta**2)*vv @ H @ vv
        H = H+(mu-tr)/(2+beta**2)*np.eye(nn)      # margin exactly mu
        dK = np.sqrt(mu/K); eta = 0.02*mu
        ps = [(1.0, vv)]+[(1.0, (vv+eta*O[:, j])/np.sqrt(1+eta**2)) for j in range(2, nn)]+[(1+dK, vv)]
        cols = []
        for a, w in ps:
            q = np.sqrt(a*a+beta**2); m = a*a*e @ H @ e+q*q*w @ H @ w; al = m/(a*a+q*q)
            U = H-al*np.eye(nn); B = np.column_stack([e, w]+[c for c in np.linalg.svd(np.column_stack([e, w]).T)[2][2:]])
            u = B.T @ U @ B; D = np.zeros((nn, nn))
            D[0, 0] = -(q/a)*u[1, 0]; D[1, 1] = (a/q)*u[0, 1]; D[0, 1] = D[1, 0] = (a/q)*u[0, 0]
            D[0, 2:] = D[2:, 0] = -(q/a)*u[1, 2:]; D[1, 2:] = D[2:, 1] = (a/q)*u[0, 2:]
            Q = U+1j*B @ D @ B.T; p = a*e+1j*q*w
            assert np.linalg.norm(Q @ p) < 1e-9
            maxQ = max(maxQ, np.linalg.norm(Q, 2)); gapmin = min(gapmin, np.linalg.eigvalsh(H-Q.real)[0]/mu)
            cols += [np.r_[1, p.real], np.r_[0, p.imag]]
        smin = min(smin, np.linalg.svd(np.array(cols).T)[1][-1]/np.sqrt(mu/K))
    print('mu=%g: max|Q| = %.2f, min gap/mu = %.3f, min sigma/(mu/K)^(1/2) = %.3f' % (mu, maxQ, gapmin, smin))
