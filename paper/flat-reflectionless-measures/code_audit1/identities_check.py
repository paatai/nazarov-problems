# Curated by Paata Ivanisvili
# Paper audit 1 of paper/flat-reflectionless-measures: independent checks of identities and examples (not part of any proof).
import itertools, numpy as np, sympy as sp
ok = lambda name, val: print(f"{'ok  ' if val else 'FAIL'} {name}")

# --- symbolic identities -------------------------------------------------------------------------------------------------
for d in (2, 3, 4):
    X = sp.symbols(f'x1:{d+1}', real=True)
    # (4) div T[u] = 2 (Delta u) grad u, on a generic polynomial of degree 3
    mons = [m for k in range(4) for m in itertools.combinations_with_replacement(X, k)]
    cs = sp.symbols(f'c0:{len(mons)}'); u = sum(c*sp.prod(m) for c, m in zip(cs, mons))
    g = [sp.diff(u, a) for a in X]; lap = sum(sp.diff(u, a, 2) for a in X); q = sum(a**2 for a in g)
    T = lambda i, j: 2*g[i]*g[j]-(q if i == j else 0)
    ok(f"d={d}: div T[u] = 2 Delta u grad u", all(sp.expand(sum(sp.diff(T(i, j), X[j]) for j in range(d))-2*lap*g[i]) == 0 for i in range(d)))
    # Bochner: Delta|grad f|^2 = 2|D^2 f|^2 + 2 grad f . grad Delta f ; for harmonic f this is (5.2)
    ok(f"d={d}: Delta |grad u|^2 = 2|D^2u|^2 + 2 grad u.grad Delta u", sp.expand(sum(sp.diff(q, a, 2) for a in X)-2*sum(sp.diff(u, a, b)**2 for a in X for b in X)
        - 2*sum(sp.diff(u, a)*sp.diff(lap, a) for a in X)) == 0)
    # T[u]:DX for X = eta(|x|)x (used for (7.1)), eta = e(r)
    r = sp.sqrt(sum(a**2 for a in X)); s = sp.symbols('s', positive=True); eta = sp.Function('eta'); G = sp.symbols(f'g1:{d+1}', real=True)
    DX = sp.Matrix(d, d, lambda i, j: sp.diff(sp.exp(-r)*X[i], X[j])); TT = sp.Matrix(d, d, lambda i, j: 2*G[i]*G[j]-(sum(a**2 for a in G) if i == j else 0))
    lhs = sum(TT[i, j]*DX[i, j] for i in range(d) for j in range(d)); un = sum(a*b for a, b in zip(G, X))/r
    rhs = (2-d)*sp.exp(-r)*sum(a**2 for a in G)+r*(-sp.exp(-r))*(2*un**2-sum(a**2 for a in G))
    vals = [abs(sp.N((lhs-rhs).subs(dict(zip(X+G, np.random.default_rng(i).normal(size=2*d)))))) for i in range(5)]
    ok(f"d={d}: T[u]:D(eta x) = (2-d) eta |grad u|^2 + r eta' (2u_nu^2-|grad u|^2)", max(vals) < 1e-10)
s, t = sp.symbols('s t'); p = sp.Matrix(sp.symbols('p1:4')); qv = sp.Matrix(sp.symbols('q1:4'))
ok("(p-q).(s^2p-t^2q) = |sp-tq|^2-(s-t)^2 p.q  (Lemma 3.3)", sp.expand((p-qv).dot(s**2*p-t**2*qv)-(s*p-t*qv).dot(s*p-t*qv)+(s-t)**2*p.dot(qv)) == 0)
D, a, h, r, U = sp.symbols('D a h r U', positive=True)      # (7.4): U = int u_nu^2 replaced by its lower bound (D+a)^2/h
d = sp.symbols('d'); N, b = r*D/h, r*a/h
Dp = ((d-2)*D+2*r*U)/r; hp = ((d-1)*h+2*r*(D+a))/r; Np = sp.diff(N, r)+sp.diff(N, D)*Dp+sp.diff(N, h)*hp
ok("(7.4): N'/N = 2(U/D-(D+a)/h)", sp.simplify(Np/N-2*(U/D-(D+a)/h)) == 0)
ok("(7.4): with U=(D+a)^2/h, N' = 2b(N+b)/r", sp.simplify(Np.subs(U, (D+a)**2/h)-2*b*(N+b)/r) == 0)
ok("(7.5): (log h/r^(d+1))' = 2(N+b-1)/r", sp.simplify(hp/h-(d+1)/r-2*(N+b-1)/r) == 0)

# --- independence of E in (2.2), (2.3), definition (1.2) and the form with the heights (discrete measures, exact rationals are not needed) ---------------
rng = np.random.default_rng(1)
for (dd, n) in [(2, 1), (3, 1), (3, 2), (4, 2), (5, 3)]:
    P = rng.normal(size=(60, dd))*3; w = rng.random(60); K = lambda z: z/np.linalg.norm(z, axis=-1, keepdims=True)**(n+1)
    f = np.where(np.linalg.norm(P, axis=1) < 2.2, rng.normal(size=60), 0); f -= np.where(f != 0, (f*w).sum()/w[f != 0].sum(), 0)
    Z = P[:, None]-P[None]; np.einsum('iij->ij', Z)[:] = 1; KK = K(Z); KK[np.arange(60), np.arange(60)] = 0
    def total(R):
        E = np.linalg.norm(P, axis=1) < R; I = 0.5*np.einsum('x,y,xyk,xy->k', w*E, w*E, KK, f[None, :]-f[:, None]); return I+np.einsum('x,y,xyk,y->k', w*~E, w, KK, f)
    v = [total(R) for R in (2.3, 3, 5, 50)]; ok(f"(d,n)=({dd},{n}): the pairing does not depend on E", max(np.abs(x-v[0]).max() for x in v) < 1e-12)

# --- examples of Section 8.2 : both satisfy the second equation of (1.4), weak form int T[u]:DX = 0, also at the edge -------------------------------------
m = 1500; L = 1.0; g1 = (np.arange(m)+.5)/m*2*L-L; x, y = np.meshgrid(g1, g1, indexing='ij'); dA = (2*L/m)**2
def weak(ux, uy, cx, cy):
    e = np.where((x-cx)**2+(y-cy)**2 < .49, np.exp(-1/np.maximum(.49-(x-cx)**2-(y-cy)**2, 1e-12)), 0); fac = -1/np.maximum(.49-(x-cx)**2-(y-cy)**2, 1e-12)**2
    ex, ey = e*fac*2*(x-cx), e*fac*2*(y-cy); a, bb = ux**2-uy**2, 2*ux*uy      # T = [[a,b],[b,-a]]
    A = np.array([(a*ex+bb*ey).sum(), (bb*ex-a*ey).sum()])*dA                   # X = eta e_1, eta e_2
    B = np.array([(np.abs(a*ex)+np.abs(bb*ey)).sum(), (np.abs(bb*ex)+np.abs(a*ey)).sum()])*dA; return np.abs(A/B).max()
z = x+1j*y; gz = 1.5*np.sqrt(z); sg = np.sign((z*np.sqrt(z)).real)
r1 = max(weak(np.abs(y)*np.sign(x), np.abs(x)*np.sign(y), cx, cy) for cx, cy in [(0, 0), (.1, -.05), (.2, .1)])
r2 = max(weak(sg*gz.real, -sg*gz.imag, cx, cy) for cx, cy in [(0, 0), (.1, -.05), (.2, .1)])
bad = max(weak(np.where(x > 0, 1., -.5), 0*x, cx, cy) for cx, cy in [(0, 0), (.1, -.05)])
print(f"     relative size of int T[u]:DX : |x1x2| {r1:.1e}, |Re z^(3/2)| {r2:.1e}; control max(x,0)+max(-x,0)/2 (not stationary) {bad:.1e}")
ok("both examples are stationary, the control is not", r1 < 2e-3 and r2 < 2e-3 and bad > 1e-2)
# zero set of Re z^(3/2): three rays with angles 120 degrees; mass of balls at the edge ~ r^(d-1/2): 2|grad v| = 3 rho^(1/2) on three half-hyperplanes
th = np.linspace(0, 2*np.pi, 200001)[:-1]; c = np.cos(1.5*th); zer = th[np.nonzero(np.sign(c[:-1]) != np.sign(c[1:]))[0]]
ok("rays at 60, 180, 300 degrees", np.allclose(np.degrees(zer), [60, 180, 300], atol=1e-2))
