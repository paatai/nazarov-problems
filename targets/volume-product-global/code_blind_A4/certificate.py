"""Curated by Paata Ivanisvili
Exact check (rational arithmetic) of the criterion of blind_reconstruction_A4.md, Section 5, for the numbers of Theorem 6.
Notation of the report: q = R^(n-1), tau = log R, C = R*tau/(1-1/R), A1 = (q-1)*C, A3 = (n-1)^2*(R+(n-1)*C)/(1-n*tau), a = A1+lam*A3/(n-1), E_k = k(k+n-2), |mu_k| = prod (2i-1)/(n+2i-3).
(C1)  B_k = 1-(n-1)|mu_k|-a*E_k|mu_k|+lam*E_k > 0                                                      for k = 6, 10, 14, ...
(C2)  D_k = 1-q(n-1)|mu_k|(1+(q-1)(R/2)|mu_k|)-(q-1)*lam*E_k|mu_k|*A3/(n-1) > 0                         for the same k as long as q*a*|mu_k| > lam (for the other k no condition)
(C3)  (q-1)(R/2)*mu_4 <= 1 and n*tau < 1.
Tail: |mu_k| decreases; if q*a*|mu_k| <= lam, then B_k >= 1-(n-1)|mu_k| > 0 for this and all larger k.
log R is replaced by the rational upper bound d-d^2/2+d^3/3, d = R-1 (all conditions are monotone in tau)."""
from fractions import Fraction as F
PI_LOW = F(314159265, 10**8)
def mu(n, k):
    p = F(1)
    for i in range(1, k//2+1): p *= F(2*i-1, n+2*i-3)
    return p
def part_a(n, R, lam):
    d = R-1; tau = d-d**2/2+d**3/3; q = R**(n-1); C = R**2*tau/d; A1 = (q-1)*C; A3 = (n-1)**2*(R+(n-1)*C)/(1-n*tau); a = A1+lam*A3/(n-1)
    assert n*tau < 1 and (q-1)*R/2*mu(n, 4) <= 1
    k = 6; rows = []; m = mu(n, 6)
    while True:
        E = k*(k+n-2); B = 1-(n-1)*m-E*m*a+lam*E; D = 1-q*(n-1)*m*(1+(q-1)*R/2*m)-(q-1)*lam*E*m*A3/(n-1); assert B > 0, (n, k, float(B))
        if lam > 0 and q*a*m <= lam: assert 1-(n-1)*m > 0; break
        assert D > 0, (n, k, float(D)); rows.append((k, float(B), float(D)))
        for i in (k//2+1, k//2+2): m *= F(2*i-1, n+2*i-3)
        k += 4; assert k < 4000
    return float(q), k, rows
def part_b(n, R, eps):                                  # Lemma 9 with e^{tau_0} = 1+eps, e^{tau_0+x_0} = R
    lhs = 1-((1+eps)/R)**2; rhs = F(2*(n+2))/(PI_LOW*(n-1))*((1+eps)**(n-1)-1); assert R > 1+eps and lhs > rhs; return float(lhs), float(rhs)
def part_b7(n):                                         # R^(n-1) = 1+n^2/140, eps = 3/(5n^2); compare the (n-1)-th powers of e^{-2x_0} and 1-rhs
    eps = F(3, 5*n*n); Q = 1+F(n*n, 140); p = (1+eps)**(n-1); rhs = F(2*(n+2))/(PI_LOW*(n-1))*(p-1); assert Q > p and (p/Q)**2 < (1-rhs)**(n-1); return float(rhs)
if __name__ == "__main__":
    for n, R, lam, eps in ((3, F(10036, 10000), F(282, 100000), F(13, 10000)), (4, F(10185, 10000), F(3185, 1000000), F(62, 10000)), (5, F(10335, 10000), F(69, 100000), F(99, 10000))):
        q, k1, rows = part_a(n, R, lam); l, r = part_b(n, R, eps); mk = min(rows, key=lambda t: t[1]); mD = min(rows, key=lambda t: t[2])
        print(f"n={n}: R={float(R)}, q={q:.5f}, lam={float(lam)}: conditions hold for k = 6..{rows[-1][0]}, tail from k = {k1}; min B_k = {mk[1]:.5f} at k={mk[0]}, min D_k = {mD[2]:.4f} at k={mD[0]};  (b) eps={float(eps)}: {l:.6f} > {r:.6f}")
        print("     k:B_k ", ", ".join(f"{k}:{b:.4f}" for k, b, _ in rows))
    n, R = 6, F(1044, 1000); d = R-1; tau = d-d**2/2+d**3/3; q = R**5; A1 = (q-1)*R**2*tau/d; m6 = mu(6, 6); assert 3*A1 < 1; B6 = 1-5*m6-60*m6*A1; c1 = 1-q*5*m6*(1+(q-1)*R/2*m6); assert B6 > 0 and c1 > 0 and (q-1)*R/2*mu(6, 4) <= 1
    l, r = part_b(6, R, F(116, 10000)); print(f"n=6: R=1.044, q={float(q):.5f}, lam=0: B_6 = {float(B6):.5f} (smallest B_k, since 3*A1 = {float(3*A1):.4f} < 1), D_6 = {float(c1):.4f};  (b) eps=0.0116: {l:.6f} > {r:.6f}")
    for n in range(7, 301): part_b7(n)
    print("n=7..300: the inequality of Lemma 9 holds for R_n^(n-1) = 1+n^2/140, eps_n = 3/(5n^2) (exact; for n >= 8 also proved in the report)")
    # (C1) for 7 <= n <= 300 with lam = 0, exact, C <= e^{3 tau/2}: compare (n-1)-th powers squared
    for n in range(7, 301):
        Q = 1+F(n*n, 140); m6 = mu(n, 6); s = 1-(n-1)*m6; t = (Q-1)*6*(n+4)*m6            # need t*e^{3tau/2} < s, i.e. t^(2(n-1)) Q^3 < s^(2(n-1))
        assert s > 0 and t**(2*(n-1))*Q**3 < s**(2*(n-1)), n
    print("n=7..300: (C1) holds with lam = 0 (exact; for n >= 8 also proved in the report)")
