"""Constructor D: numerical checks (evidence only, not used in any proof).

(a) transport identity  d_theta b = -b d_u b - u                          (Lemma D.2(i))
(b) Y + 1 = -U/(P S^3),  Y = d_u(b d_u b)                                 (Lemma D.3)
(c) closed form of V = d_u^2(b^2 d_u b) + 2 d_u b + u d_u^2 b             (Lemma D.3)
(d) exact formulas for M = lambda^2 E' = Phi_lam' - F' and for M'         (Lemma D.2(iv), D.3)
(e) the ratios ||lambda^2 E''|| / (lambda d_3) and osc(E - Psi_2)/(lambda d_3) on random bodies and on single
    modes, against the certified constants C_E3' <= 1.6348, C_E4' <= 1.7023 (lambda_0 = 2/5)
Double precision; chord endpoints by Newton (code_B/nb.py), Gauss-Legendre quadrature.
"""
import sys
import os
import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'code_B'))
from nb import Body  # noqa: E402

GLX, GLW = np.polynomial.legendre.leggauss(40)
out = []


def say(s):
    print(s, flush=True)
    out.append(s)


def chord(B, th, u):
    be = B.beta_plus(th, u)
    al = be - th
    S, C = np.sin(al), np.cos(al)
    P, P1 = B.r(be), B.r(be, 1)
    b = B.h(be) * S + B.h(be, 1) * C
    U = b - P * S
    E = P * C - u
    return dict(b=b, S=S, C=C, P=P, P1=P1, U=U, E=E,
                bu=-C / S, buu=-1 / (P * S ** 3), buuu=-(P1 * S + 3 * P * C) / (P ** 3 * S ** 5))


def Vclosed(q):
    P, P1, S, C, U, E = q['P'], q['P1'], q['S'], q['C'], q['U'], q['E']
    return -P1 / (P * S ** 2) + E / (P * S ** 3) - 2 * U * P1 / (P ** 2 * S ** 3) - U ** 2 * (P1 * S + 3 * P * C) / (P ** 3 * S ** 5)


def d3norm(B):
    t = np.linspace(0, np.pi, 4001)
    return sum(np.max(np.abs(B.h(t, j) - (1.0 if j == 0 else 0.0))) for j in range(4))


def Mformula(B, lam, th):
    h, h1 = B.h(th), B.h(th, 1)
    u1 = lam * h
    qp, qm, q0 = chord(B, th, u1), chord(B, th, -u1), chord(B, th, 0 * th)
    ell1, ell0 = qp['b'] + qm['b'], 2 * q0['b']
    G1 = (qp['b'] ** 2 - qm['b'] ** 2) / 2
    Gu0 = 2 * q0['b'] * q0['bu']
    return h1 / 2 * (ell1 - ell0) - (G1 - u1 * Gu0) / (2 * lam)


def Mprime_formula(B, lam, th):
    h, h1, h2 = B.h(th), B.h(th, 1), B.h(th, 2)
    u1 = lam * h
    qp, qm, q0 = chord(B, th, u1), chord(B, th, -u1), chord(B, th, 0 * th)
    ell1, ell0 = qp['b'] + qm['b'], 2 * q0['b']
    Gu1 = qp['b'] * qp['bu'] + qm['b'] * qm['bu']
    Gu0 = 2 * q0['b'] * q0['bu']
    ellu1 = qp['bu'] - qm['bu']
    # J = (1/(2 lam)) int_0^{u1} (u1 - s) [V(s) - V(-s)] ds
    s = 0.5 * (GLX[None, :] + 1) * u1[:, None]
    w = 0.5 * GLW[None, :] * u1[:, None]
    T = np.repeat(th[:, None], len(GLX), axis=1)
    Vd = Vclosed(chord(B, T, s)) - Vclosed(chord(B, T, -s))
    J = ((u1[:, None] - s) * Vd * w).sum(axis=1) / (2 * lam)
    return h2 / 2 * (ell1 - ell0) - h1 * (Gu1 - Gu0) + lam * h1 ** 2 / 2 * ellu1 + J


def Psi2(B, th):
    return B.h(th) ** 3 * B.Xi(th, 0 * th) / 6


rng = np.random.default_rng(20261209)


def random_body(d3target, kmax=12):
    coef = {k: tuple(rng.normal(size=2) / k ** 3.2) for k in range(4, kmax + 1, 2)}
    B = Body(coef)
    s = d3target / d3norm(B)
    return Body({k: (a * s, b * s) for k, (a, b) in coef.items()})


say("=" * 100)
B = random_body(0.01)
say("test body: random modes 4..12, d_3 = %.4f" % d3norm(B))
th = rng.uniform(0, np.pi, 7)
u = rng.uniform(-0.4, 0.4, 7)
dl = 1e-5
# (a)
bth = (B.bfun(th + dl, u) - B.bfun(th - dl, u)) / (2 * dl)
q = chord(B, th, u)
say("(a) max |d_theta b + b d_u b + u| (central differences, step 1e-5) = %.2e" % np.max(np.abs(bth + q['b'] * q['bu'] + u)))
# (b) Y + 1 = -U/(P S^3), with d_u(b b_u) by differences of the closed-form b b_u
f = lambda uu: chord(B, th, uu)['b'] * chord(B, th, uu)['bu']
Y = (f(u + dl) - f(u - dl)) / (2 * dl)
say("(b) max |Y + 1 + U/(P S^3)| = %.2e   (max |U/(PS^3)| = %.2e)" % (np.max(np.abs(Y + 1 + q['U'] / (q['P'] * q['S'] ** 3))),
                                                               np.max(np.abs(q['U'] / (q['P'] * q['S'] ** 3)))))
# (c) V from its definition, phi = b^2 b_u differentiated twice numerically
dl2 = 1e-4
phi = lambda uu: chord(B, th, uu)['b'] ** 2 * chord(B, th, uu)['bu']
phi2 = (phi(u + dl2) - 2 * phi(u) + phi(u - dl2)) / dl2 ** 2
Vdef = phi2 + 2 * q['bu'] + u * q['buu']
say("(c) max |V_def - V_closed| = %.2e   (max |V| = %.2e)" % (np.max(np.abs(Vdef - Vclosed(q))), np.max(np.abs(Vclosed(q)))))
# (d) M and M'
for lam in (0.4, 0.1):
    th = np.linspace(0.1, 3.0, 9)
    Dfun = lambda t: B.Phi(lam, t) - B.Phi0(t)
    d1 = 1e-4
    M_fd = (Dfun(th + d1) - Dfun(th - d1)) / (2 * d1)
    d2 = 2e-3
    Mp_fd = (Dfun(th + d2) - 2 * Dfun(th) + Dfun(th - d2)) / d2 ** 2
    M_f, Mp_f = Mformula(B, lam, th), Mprime_formula(B, lam, th)
    say("(d) lambda = %.2f: max|M_fd - M_formula| = %.2e (max|M| = %.2e);  max|M'_fd - M'_formula| = %.2e (max|M'| = %.2e)"
        % (lam, np.max(np.abs(M_fd - M_f)), np.max(np.abs(M_f)), np.max(np.abs(Mp_fd - Mp_f)), np.max(np.abs(Mp_f))))

say("=" * 100)
say("(e) ratios R3 = ||lambda^2 E''||/(lambda d_3) and R4 = osc(E - Psi_2)/(lambda d_3); certified bounds 1.6348, 1.7023")
grid = np.linspace(0, np.pi, 257)[:-1]
worst3 = worst4 = 0.0
for trial in range(12):
    B = random_body(0.01)
    d3 = d3norm(B)
    for lam in (0.4, 0.2, 0.1):
        R3 = np.max(np.abs(Mprime_formula(B, lam, grid))) / (lam * d3)
        e = B.E(lam, grid) - Psi2(B, grid)
        R4 = (e.max() - e.min()) / (lam * d3)
        worst3, worst4 = max(worst3, R3), max(worst4, R4)
say("    12 random bodies (modes 4..12, d_3 = 0.01), lambda in {0.4,0.2,0.1}: max R3 = %.4f, max R4 = %.5f" % (worst3, worst4))
for lam in (0.4, 0.2, 0.1, 0.05):
    best3 = (0, 0)
    best4 = (0, 0)
    kmax = int(2.2 * np.pi / lam)
    for k in range(4, kmax + 1, 2):
        a = 0.01 / (1 + k + k * k + k ** 3)
        B = Body({k: (a, 0.0)})
        g = np.linspace(0, 2 * np.pi / k, 65)[:-1]
        R3 = np.max(np.abs(Mprime_formula(B, lam, g))) / (lam * 0.01)
        e = B.E(lam, g) - Psi2(B, g)
        R4 = (e.max() - e.min()) / (lam * 0.01)
        best3 = max(best3, (R3, k))
        best4 = max(best4, (R4, k))
    say("    single modes h = 1 + a cos k theta, d_3 = 0.01, lambda = %.2f: sup_k R3 = %.4f (k = %d, pi/lambda = %.1f), sup_k R4 = %.5f (k = %d)"
        % (lam, best3[0], best3[1], np.pi / lam, best4[0], best4[1]))
say("(the paper's Remark rem:m3, linear level: sup_k R3 ~ 0.317 (leading term 1/pi at k ~ pi/lambda);")
say(" sup_k R4 ~ 0.047 (the value at k ~ pi/lambda has leading term 2(pi^2/6-1)/pi^3 = 0.0416; the sup is attained at larger k))")
open(__file__.replace('.py', '_output.txt'), 'w').write("\n".join(out) + "\n")
