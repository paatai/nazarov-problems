# Curated by Paata Ivanisvili
"""Bookkeeping of the constants of constructor_A7.md: are the choices (3.1) and all later uses compatible, in the order n; theta; epsilon; (Lambda, N, K, tau_1, tau); kappa; kappa_2?
All computations with logarithms.  C_G, C_6, c_*, C_* and the constant 'A' are free inputs that depend on n (c_*, C_* also on Lambda); every inequality that the text uses is evaluated."""
import itertools, math
def L(x): return math.log(x)
bad = 0; count = 0
for n, CG, C6 in itertools.product((3, 4, 5, 8, 20), (1.0, 1e2, 1e6), (1.0, 1e3, 1e8)):
    q = 2/(n - 2); p = n/(n - 2); C0, C9 = 12, 61*12; c9 = 1/(4*C9); c8 = 1/(8*CG)
    lC13 = L(CG) + L((1 + 3*C0)**n + 1)
    lth = min((-L(8) - L(C6))/q, -L(2))                                               # C6 theta^q <= 1/8
    # places where A is used, as lower bounds for log(C1'' theta)
    lA = max(lC13 - (n - 2)*L(c9),                                                    # (P2)  C1'' c9^(n-2) theta > C13
             L(4) + (n - 2)*L(2*C9),                                                  # (P3)  2^(n-2) C9^(n-2)/(C1'' theta) <= 1/4
             L(4) + (n - 2)*L(3*C0),                                                  # (P4)
             (n - 2)*L(6*C0),                                                         # disjoint children: theta (3C0)^(2-n) C1'' > 2^(n-2)
             (n + 2)*L(2) + lC13 + (n - 2)*L(4)) + L(2)                               # children at the floor
    leps = min(L(c9), -(lA - lth - L(CG) - (2*n + 1)*L(2))/(n - 2))                   # epsilon <= c9 and C1'' theta = 2^(2n+1) C_G eps^(2-n) theta >= A
    lC1pp = (2*n + 1)*L(2) + L(CG) - (n - 2)*leps
    lLam = max((lC13 - lth + (n + 1)*L(2) + n*L(3))/(n - 2), 0)                       # C13 Lambda^(2-n)/theta <= eta_0
    Lam = math.exp(min(lLam, 600)); lLL = lLam + L(2*Lam + 1); lK = L(4) + lLL        # K = 4 L Lambda
    for cst in (1e-3, 1e-30):
        for Cst in (1e3, 1e30):
            lN = L(2 + lLam/L(2)) + max(-L(cst) - lth + L(1 + Cst) + (n + 2)*L(4) + n*L(3*C0), n*L(20*C0)); lt1 = L(C0) - (L(3) + lN + 1e-9); lt = lt1 - L(2) - lK
            lkap = min(-L(9) + 2*leps + q*lth + lth - L(2*CG), -L(8) - L(C6) + 2*leps, 0); lk2 = lkap + 2*lt - L(8)
            tests = {'C6 theta^q <= 1/8': L(C6) + q*lth <= -L(8) + 1e-9, 'eps <= c9 <= 1/2': leps <= L(c9) + 1e-12, 'C1pp theta >= A': lC1pp + lth >= lA - 1e-6,
                     'eps^2 C1pp^q depends on n only': abs(2*leps + q*lC1pp - q*((2*n + 1)*L(2) + L(CG))) < 1e-6*(1 + abs(leps)), 'kappa theta^-q <= 1 (Lemma 6)': lkap - q*lth <= 0,
                     'C_G kappa theta^-q <= theta/2 (Lemma 6)': L(CG) + lkap - q*lth <= lth - L(2) + 1e-9, 'kappa_2 <= tau^2': lk2 <= 2*lt, 'kappa_2 theta^q <= kappa (floor s=1)': lk2 + q*lth <= lkap,
                     '4 tau^-2 kappa_2 <= kappa/2 (5.2)': L(4) - 2*lt + lk2 <= lkap - L(2) + 1e-9, 'tau <= tau_1/2 (free annulus, (5.2))': lt <= lt1 - L(2), 'c8 < 1/4': c8 < .25, '2 C_G c8 < 1 (types)': 2*CG*c8 < 1,
                     '20 d = 60 C0 R inside Z': 60*C0 < C9, '3 C0 + 1 < C9': 3*C0 + 1 < C9, '3 C0 c9 < 1/2 (P2 at equal sizes)': 3*C0*c9 < .5, 'eps/2*3C0 <= 1': math.exp(leps)*1.5*C0 <= 1,
                     'c9 delta <= delta/4': c9 <= .25, '11 C0 <= C9 (Lemma 2 inside Z)': 11*C0 <= C9, 'C9 c9 <= 1/2 (P3)': C9*c9 <= .5, 'C0 >= 3 (P5)': C0 >= 3}
            count += len(tests)
            for k, v in tests.items():
                if not v: bad += 1; print('FAILS', n, CG, C6, k)
print(f"{count} inequalities checked, {bad} fail")
