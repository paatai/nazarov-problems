"""Hostile audit A, check 3f: a loop saddle whose bulb contains exactly ONE zero (addition of the audit).

Phi(zeta) = lam * sum_{j<=d} phi_j zeta^j, complex coefficients, univalent on the closed disc; n = 1, zero beta = i y, sink a = Phi(1)
with angle pi, so S = sum j|phi_j|^2 lam^2 = 3/2.  General form of G0 (see small_bulb.py, now with complex coefficients):
   G0(zeta) = (zeta-1)(zeta-beta)(1-conj(beta) zeta) exp(sum T_m zeta^m/m),  T_m = sum_b (2b+m) phi_{b+m} conj(phi_b) lam^2,
g = G0 o Phi^{-1}; U_g has zero normal derivative on the boundary of the bulb, and
   q(th) = d_th U_g(Phi(e^{i th})) = (1/2)cot(th/2) - 2 Im sum c_m e^{i m th} + Im (1+conj(beta)z)/(1-conj(beta)z),
   c_m = sum_l c_{l+m} conj(c_l)/(l+m+1), Phi' = sum c_k zeta^k.
If q has exactly one zero sigma in (0,2 pi), simple, with q > 0 before and q < 0 after it, and
   v_rr(sigma) = -2|Phi'(e^{i sigma})|^2 - q'(sigma) > 0,
then Phi(e^{i sigma}) is a nondegenerate loop saddle at the simple zero a with bulb Phi(D), containing exactly the zero Phi(beta).
Verification: with z = (t+i)/(t-i), t = cot(th/2), q is a rational function of t with rational coefficients; its real zeros are
isolated rigorously (FLINT); v_rr is enclosed at the zero in ball arithmetic; univalence: grid with a Lipschitz bound."""
import sys, numpy as np
from fractions import Fraction as Fr
from flint import fmpq, fmpq_poly, fmpz_poly, arb, acb, ctx
ctx.prec = 256
st = np.load(sys.argv[1]) if sys.argv[1].endswith('.npy') else None
if st is not None:
    c = st[:-2]; y = st[-1].real; D = 10**6
    crat = [(int(round(v.real*D)), int(round(v.imag*D))) for v in c]; yr = int(round(y*D))
    with open(sys.argv[2], 'w') as F: F.write('%d %d\n' % (D, yr)+''.join('%d %d\n' % v for v in crat))
else:
    L = [tuple(int(v) for v in l.split()) for l in open(sys.argv[1])]; D, yr = L[0]; crat = L[1:]
d = len(crat); q_ = lambda a: fmpq(a, D); cr = [(q_(a), q_(b)) for a, b in crat]; y = q_(yr)
S0 = sum((a*a+b*b)/(k+1) for k, (a, b) in enumerate(cr)); lam2 = fmpq(3, 2)/S0
print("degree of Phi:", d, "; y = %.6f ; lam^2 = %.9f" % (float(Fr(int(y.p), int(y.q))), float(Fr(int(lam2.p), int(lam2.q)))))
cm = []
for m in range(1, d):
    R = I = fmpq(0)
    for l in range(d-m):
        a, b = cr[l+m]; u, v = cr[l]; R += (a*u+b*v)/(l+m+1); I += (b*u-a*v)/(l+m+1)
    cm.append((R*lam2, I*lam2))
# z^m = (t+i)^{2m}/(t^2+1)^m ; write (t+i)^{2m} = P_m + i Q_m with rational polynomials
t = fmpq_poly([0, 1]); one = fmpq_poly([1]); w = t*t+1
P, Q = [one], [fmpq_poly([0])]
sr, si = t*t-1, 2*t                                        # (t+i)^2
for m in range(1, d): P.append(P[-1]*sr-Q[-1]*si); Q.append(P[-2]*si+Q[-1]*sr)
W = [one]
for m in range(1, d+1): W.append(W[-1]*w)
# Im k_beta(z), beta = i y: conj(beta) = -i y; k = (1 - i y z)/(1 + i y z); with z = (t+i)^2/(t^2+1):  Im k = -2 y Re z/|1+i y z|^2, |1+i y z|^2 = 1+y^2-2 y Im z
den = (1+y*y)*w-2*y*si; num_k = -2*y*sr                   # Im k = num_k/den   (common factor 1/w cancels)
# q = t/2 - 2 sum Im(c_m z^m) + num_k/den ; multiply by 2 w^{d-1} den > 0
Sg = fmpq_poly([0])
for m in range(1, d):
    R, I = cm[m-1]; Sg += (R*Q[m]+I*P[m])*W[d-1-m]
N = (t*W[d-1]-4*Sg)*den+2*num_k*W[d-1]
lc = 1
for i in range(N.degree()+1): lc = lc*int(N[i].q)//__import__('math').gcd(lc, int(N[i].q))
Z = fmpz_poly([int(N[i].p)*(lc//int(N[i].q)) for i in range(N.degree()+1)])
dd = den; print("denominator 1+y^2-2y Im z positive:", bool((1+y*y)-2*y > 0))
roots = [r for r, mult in Z.complex_roots() if r.imag == 0 or r.imag.contains(0)]
real = [r.real for r in roots]
print("q = N(t)/(positive), degree of N: %d, leading coefficient positive: %s, number of real zeros: %d" % (N.degree(), bool(N[N.degree()] > 0), len(real)))
for r in real: print("   zero at t = %s" % r.str(20))
ok = len(real) == 1 and N[N.degree()] > 0 and N.degree() % 2 == 1
if ok:
    T0 = real[0]; z = acb(T0, 1)/acb(T0, -1); lam2a = arb(lam2.p)/arb(lam2.q); f = lambda q: arb(q.p)/arb(q.q)
    dphi = acb(0); zz = acb(1)
    for (a, b) in cr: dphi += acb(f(a), f(b))*zz; zz *= z
    s2 = (T0*T0+1)                                          # csc^2(th/2) = 1+t^2
    dq = -s2/4; zz = z
    for m in range(1, d): dq -= 2*m*(acb(f(cm[m-1][0]), f(cm[m-1][1]))*zz).real; zz *= z
    bc = acb(0, -f(y)); dq += (2*bc*z/(1-bc*z)**2).real
    vrr = -2*lam2a*(dphi.real**2+dphi.imag**2)-dq
    print("   at s: theta - pi = %.6f, |Phi'(s)|^2 = %s, q'(s) = %s, v_rr(s) = %s" % (float(-2*(T0.atan()).mid()), (lam2a*(dphi.real**2+dphi.imag**2)).str(8), dq.str(8), vrr.str(8))); ok = bool(vrr > 0)
# univalence
C = np.array([complex(a, b)/D for a, b in crat]); phi = C/np.arange(1, d+1); j = np.arange(1, d+1); Lip = np.sum(np.abs(phi)*j*(j-1)/2)
M = int(sys.argv[3]) if len(sys.argv) > 3 else 8000; zg = np.exp(2j*np.pi*np.arange(M)/M); mn = 1e9; B = 250
zp = zg[:, None]**np.arange(d)                              # z^k
# D(z,w) = sum_j phi_j sum_{k<j} z^k w^{j-1-k} = sum_k z^k A_k(w), A_k(w) = sum_{j>k} phi_j w^{j-1-k}
A = np.zeros((M, d), complex)
A[:, d-1] = phi[d-1]
for k in range(d-2, -1, -1): A[:, k] = phi[k]+zg*A[:, k+1]
for i in range(0, M, B): mn = min(mn, np.abs(A[i:i+B]@zp.T).min())
err = Lip*2*np.pi/M*1.0001; print("univalence of Phi/lam: min |(Phi(z)-Phi(w))/(z-w)| on a %dx%d grid = %.5f, Lipschitz error %.5f: %s" % (M, M, mn, err, "univalent on the closed disc" if mn > err else "NOT DECIDED")); ok = ok and mn > err
print("VERIFIED: loop saddle with exactly one zero in the bulb" if ok else "NOT VERIFIED")
