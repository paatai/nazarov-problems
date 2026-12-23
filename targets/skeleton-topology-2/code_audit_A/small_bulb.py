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
Part 2: the invariance of the boundary, the monotonicity of U_g along it and the Hessian at the saddle, evaluated from g."""
import sys, json
import numpy as np
from fractions import Fraction as Fr
import sympy as sp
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
# ---------------- part 2: the same facts from g itself, by direct evaluation (no use of the formulas for G and c_m)
b = np.array([complex(float(p), float(q)) for p, q in B]); bz = np.concatenate([b, b.conj()])
cP = np.concatenate([[0], phi])[::-1]; cP1 = np.polyder(cP); cP2 = np.polyder(cP1)
T = np.array([np.sum((2*np.arange(1, d-m+1)+m)*phi[m:]*phi[:d-m]) for m in range(1, d)]); cH = np.concatenate([[0], T/np.arange(1, d)])[::-1]; cH1 = np.polyder(cH); cH2 = np.polyder(cH1)
def field(t):
    """grad U_g = conj(L) - z and w = L' at z = Phi(t), L = g'/g"""
    t = np.asarray(t); P1 = np.polyval(cP1, t); P2 = np.polyval(cP2, t); z = np.polyval(cP, t)
    A = 1/(t-1)+np.polyval(cH1, t); A1 = -1/(t-1)**2+np.polyval(cH2, t)
    for q in bz: A = A+1/(t-q)-np.conj(q)/(1-np.conj(q)*t); A1 = A1-1/(t-q)**2-(np.conj(q)/(1-np.conj(q)*t))**2
    return np.conj(A/P1)-z, (A1*P1-A*P2)/P1**3, P1
th = np.linspace(1e-3, np.pi, 200001); t = np.exp(1j*th); gr, w, P1 = field(t); nrm = t*P1/np.abs(P1); tau = 1j*nrm
print("2. boundary of the bulb, direct evaluation: max |normal derivative of U_g|/max |tangential derivative| = %.1e; tangential derivative (from s=Phi(-1) towards a) has constant sign: %s"
      % (np.abs((gr*np.conj(nrm)).real).max()/np.abs((gr*np.conj(tau)).real).max(), bool(np.all((gr*np.conj(tau)).real[:-1] > 0))))
g0, w0, p0 = field(np.array([-1.0+0j])); nn = -p0[0]/abs(p0[0])
print("   at s: |grad U| = %.1e, |w| = %.6f, second derivative of U in the normal direction %.6f, in the tangential direction %.6f" % (abs(g0[0]), abs(w0[0]), (w0[0]*nn**2).real-1, -(w0[0]*nn**2).real-1))
Up = np.concatenate([bz]); print("   zeros of g inside: images of beta; |Phi(beta)-Phi(1)| >= %.3f" % np.abs(np.polyval(cP, bz)-np.polyval(cP, 1.0)).min())
q = (gr*np.conj(tau)).real*np.abs(P1); vrr = -2*np.abs(P1)**2-np.gradient(q, th); m = (th < np.pi-2e-3)
lnA = np.sum((-vrr[m]/q[m])*(th[1]-th[0]))
print("   transversal amplification along each half of the boundary: exp(%.1f)  (the loop is structurally stable, but only for perturbations smaller than about the inverse of this factor)" % lnA)
