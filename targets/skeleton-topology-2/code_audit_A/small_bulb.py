"""Hostile audit A, check 3d: a loop saddle whose bulb contains exactly n zeros, n small (addition of the audit).

General form of the construction of Theorem 3(b).  Phi(zeta) = sum phi_j zeta^j (real coefficients) univalent on the closed
disc, S = sum j phi_j^2 = n + 1/2, zeros beta_j in the disc (conjugate pairs), T_m = sum_b (2b+m) phi_{b+m} phi_b,
    G0(zeta) = (zeta-1) prod (zeta-beta_j)(1-conj(beta_j) zeta) exp(sum T_m zeta^m/m),   g = G0 o Phi^{-1}.
Then u = log|G0| - |Phi|^2/2 = U_g o Phi has zero normal derivative on |zeta| = 1 (zeta != 1) and
    d_theta u(e^{i theta}) = sin(theta) G(x), x = cos(theta),
    G(x) = 1/(2(1-x)) - 2 sum c_m U_{m-1}(x) + sum_pairs 4(A a - 2 s x)/(A^2 - 4 A a x + 4 s x^2 + 4 a^2 - 4 s),
    c_m = sum_j j phi_{j+m} phi_j, a = Re beta, s = |beta|^2, A = 1+s;     d_rr u(-1) = G(-1) - 2 Phi'(-1)^2.
So G > 0 on [-1,1), G(-1) > 2 Phi'(-1)^2 and univalence give a nondegenerate loop saddle Phi(-1) at the simple zero Phi(1)
of g, with bulb Phi(D) containing exactly the zeros Phi(beta_j).  g is holomorphic near the closed bulb; by Runge's theorem
and stability the same holds for some entire function.
Part 1: exact verification in rational arithmetic (Sturm) for a rational example; univalence by a grid with a Lipschitz bound.
Part 2: an entire function g1 = (z-a) prod (z-b_j) e^{p(z)}, p a polynomial fitted to log(g/...), separatrices traced directly.
Part 3: f = c g1 + eta*(GEF sample)."""
import sys, json
import numpy as np
from fractions import Fraction as Fr
import sympy as sp
from scipy.integrate import solve_ivp
st = json.load(open(sys.argv[1])); dig = 4
phi0 = [Fr(round(v*10**dig), 10**dig) for v in st['phi']]
bet = [complex(r*np.cos(p), r*np.sin(p)) for r, p in zip(st['r'], st['ph'])]
B = [(Fr(round(b.real*10**dig), 10**dig), Fr(round(b.imag*10**dig), 10**dig)) for b in bet]; n = 2*len(B)
d = len(phi0); S0 = sum(j*phi0[j-1]**2 for j in range(1, d+1)); lam2 = Fr(2*n+1, 2)/S0            # Phi = sqrt(lam2) * Phi_0
print("n =", n, " Phi_0 coefficients:", [str(v) for v in phi0], " beta (upper half):", [(str(a), str(b)) for a, b in B], " scale^2 =", float(lam2))
x = sp.symbols('x'); c = [lam2*sum(j*phi0[j+m-1]*phi0[j-1] for j in range(1, d-m+1)) for m in range(1, d)]
R = lambda v: sp.Rational(v.numerator, v.denominator)
U = [sp.Integer(1), 2*x]
while len(U) < d: U.append(sp.expand(2*x*U[-1]-U[-2]))
dens = []; nums = []
for (a, b) in B:
    s = a*a+b*b; A = 1+s; assert s < 1
    dens.append(R(A*A+4*a*a-4*s)-R(4*A*a)*x+R(4*s)*x**2); nums.append(R(4*A*a)-R(8*s)*x)
P = sp.Integer(1)
for D in dens: P = P*D
poly = sp.expand(P-4*(1-x)*P*sum(R(c[m-1])*U[m-1] for m in range(1, d))+2*(1-x)*sum(nums[i]*sp.cancel(P/dens[i]) for i in range(len(B))))
pol = sp.Poly(poly, x)
nr = pol.count_roots(-1, 1); v0 = pol.eval(0)
print("1. 2(1-x)*prod(denominators)*G(x): degree", pol.degree(), "; roots in [-1,1] (Sturm):", nr, "; value at 0:", float(v0), "; denominators positive:", all(sp.Poly(D, x).count_roots(-1, 1) == 0 and D.subs(x, 0) > 0 for D in dens))
G1 = pol.eval(-1)/(4*sp.Poly(P, x).eval(-1)); dphi = sum(j*phi0[j-1]*(-1)**(j-1) for j in range(1, d+1)); rhs = 2*lam2*dphi**2
print("   G(-1) - 2 Phi'(-1)^2 =", float(G1-R(rhs)), ">0:", bool(G1 > R(rhs)))
phi = np.array([float(v) for v in phi0])*np.sqrt(float(lam2)); jj = np.arange(1, d+1)
N = 4000; th = 2*np.pi*np.arange(N)/N; Z = np.exp(1j*th); Lip = np.sum(np.abs(phi)*jj*(jj-1)/2); mn = 9
pw = Z[:, None]**np.arange(d)
for i in range(0, N//2+1):                                           # D(z,w) = sum phi_j sum_{k<j} z^k w^{j-1-k}
    w = Z[i]; Dv = np.zeros(N, complex)
    h = np.zeros(N, complex)
    for j in range(1, d+1): h = h*w+pw[:, j-1]; Dv += phi[j-1]*h
    mn = min(mn, np.abs(Dv).min())
print("   univalence: min |(Phi(z)-Phi(w))/(z-w)| on the grid %.4f, Lipschitz error %.4f -> %s" % (mn, Lip*2*np.pi/N*1.0001, "univalent on the closed disc" if mn > Lip*2*np.pi/N*1.001 else "not decided"))
ok = nr == 0 and v0 > 0 and G1 > R(rhs) and mn > Lip*2*np.pi/N*1.001
print("   VERIFIED: loop saddle with exactly %d zeros in the bulb" % n if ok else "   NOT VERIFIED")
# ---------------- part 2
b = np.array([complex(float(p), float(q)) for p, q in B]); bz = np.concatenate([b, b.conj()])
Phi = lambda t: np.polyval(np.concatenate([[0], phi])[::-1], t)
T = np.array([np.sum((2*np.arange(1, d-m+1)+m)*phi[m:]*phi[:d-m]) for m in range(1, d)])
def Dq(t, w):
    D = np.zeros(np.shape(t), complex); h = np.zeros(np.shape(t), complex)
    for j in range(1, d+1): h = h*w+t**(j-1); D = D+phi[j-1]*h
    return D
def clog(v): return np.log(np.abs(v))+1j*np.unwrap(np.angle(v))
M = 6000; t = np.exp(1j*(2*np.pi*np.arange(M)/M)); zb = Phi(t)
H = sum(T[m-1]*t**m/m for m in range(1, d))+sum(np.log(1-np.conj(q)*t) for q in bz)-clog(Dq(t, 1.0))-sum(clog(Dq(t, q)) for q in bz)
az = Phi(1.0).real; bzz = Phi(bz)
def arnoldi(zz, deg):
    Q = np.zeros((len(zz), deg+1), complex); Hs = np.zeros((deg+1, deg), complex); Q[:, 0] = 1
    for k in range(deg):
        q = zz*Q[:, k]
        for _ in range(2):
            for l in range(k+1): h = np.vdot(Q[:, l], q)/len(zz); q = q-h*Q[:, l]; Hs[l, k] += h
        Hs[k+1, k] = np.linalg.norm(q)/np.sqrt(len(zz)); Q[:, k+1] = q/Hs[k+1, k]
    return Q, Hs
deg = int(sys.argv[2]) if len(sys.argv) > 2 else 60
Q, Hs = arnoldi(zb, deg); co = np.linalg.lstsq(Q, H, rcond=None)[0]
print("2. polynomial p of degree %d: max |p - log g + ...| on the boundary of the bulb %.2e" % (deg, np.abs(Q@co-H).max()))
def pev(zz):
    q = np.zeros(deg+1, complex); dq = np.zeros(deg+1, complex); ddq = np.zeros(deg+1, complex); q[0] = 1
    for k in range(deg):
        q[k+1] = (zz*q[k]-np.dot(Hs[:k+1, k], q[:k+1]))/Hs[k+1, k]
        dq[k+1] = (q[k]+zz*dq[k]-np.dot(Hs[:k+1, k], dq[:k+1]))/Hs[k+1, k]
        ddq[k+1] = (2*dq[k]+zz*ddq[k]-np.dot(Hs[:k+1, k], ddq[:k+1]))/Hs[k+1, k]
    return q@co, dq@co, ddq@co
allz = np.concatenate([[az], bzz]); K = 90; rng = np.random.default_rng(5); lf = np.concatenate([[1.0], np.cumprod(1/np.sqrt(np.arange(1, K)))])
eta = 0.0; xi = np.zeros(K, complex); logc = 0.0
def gvals(zz):
    p0, p1, p2 = pev(zz); r = zz-allz; g = np.prod(r)*np.exp(p0-logc); s = np.sum(1/r)+p1; g1 = g*s; g2 = g*(s*s-np.sum(1/r**2)+p2)
    if eta:
        ck = xi*lf; q = ck[::-1]; F = np.polyval(q, zz); F1 = np.polyval(np.polyder(q), zz); F2 = np.polyval(np.polyder(q, 2), zz); g, g1, g2 = g+eta*F, g1+eta*F1, g2+eta*F2
    return g, g1, g2
logc = 0.0; logc = max(np.log(abs(gvals(v)[0]))-abs(v)**2/2 for v in np.concatenate([Phi(0.97*t[::40]), Phi(.6*t[::60])]))
def crit(z0):
    for _ in range(80):
        g, g1, g2 = gvals(z0); L = g1/g; w = g2/g-L*L; F = L-np.conj(z0); D = abs(w)**2-1; dz = (-F*np.conj(w)-np.conj(F))/D      # F(z+dz) = F + w dz - conj dz
        if abs(dz) > .1: dz *= .1/abs(dz)
        z0 = z0+dz
        if abs(dz) < 1e-13: break
    return z0, w
def zero(z0):
    for _ in range(60):
        g, g1, _2 = gvals(z0); dz = -g/g1; z0 = z0+dz
        if abs(dz) < 1e-14: break
    return z0
def trace(z0, sg, stop):
    def rhs(tt, y):
        zz = y[0]+1j*y[1]; g, g1, _2 = gvals(zz); a = abs(g)**2; q = sg*(a*zz-g*np.conj(g1))/(a+abs(g1)**2); return [q.real, q.imag]
    ev = lambda tt, y: stop(y[0]+1j*y[1]); ev.terminal = True
    s = solve_ivp(rhs, (0, 200), [z0.real, z0.imag], events=ev, rtol=1e-9, atol=1e-11, max_step=.25); return s.y[0]+1j*s.y[1]
def report(tag):
    zs = np.array([zero(q) for q in allz]); s, w = crit(Phi(-1.0)); aw = np.angle(w); eu = np.exp(1j*(np.pi-aw)/2); es = np.exp(-1j*aw/2)
    paths = [trace(s+g*1e-4*eu, 1, lambda q: np.abs(q-zs).min()-1e-3) for g in (1, -1)]; ends = [int(np.abs(p[-1]-zs).argmin()) if np.abs(p[-1]-zs).min() < 2e-3 else -1 for p in paths]
    msg = "%s saddle %.5f%+.5fi |w| %.4f, descending separatrices end at zeros no. %s" % (tag, s.real, s.imag, abs(w), ends)
    if ends[0] == ends[1] >= 0:
        P = np.concatenate([[s], paths[0], [zs[ends[0]]], paths[1][::-1]]); inside = sum(abs(np.sum(np.angle((np.roll(P, -1)-q)/(P-q))))/(2*np.pi) > .5 for k, q in enumerate(zs) if k != ends[0]); msg += "  LOOP SADDLE, zeros in the bulb: %d; max distance of the curve to the boundary of Phi(D): %.1e" % (inside, max(np.abs(zb-q).min() for q in P[::7]))
    up = [trace(s+g*1e-4*es, -1, lambda q: abs(q-s)-.12) for g in (1, -1)]
    print(msg+"; ascending branches leave s towards %s" % [str(np.round(u[-1]-s, 3)) for u in up]); sys.stdout.flush()
report("   g1 (entire):")
print("3. f = c*g1 + eta*(GEF sample), c such that max |c g1| exp(-|z|^2/2) = 1 on the bulb")
for et in (1e-6, 1e-5, 1e-4, 1e-3, 1e-2):
    for r in range(2):
        eta = et; xi = (rng.normal(size=K)+1j*rng.normal(size=K))/np.sqrt(2)
        try: report("   eta %.0e #%d:" % (et, r))
        except Exception as e: print("   eta %.0e: %s" % (et, e))
