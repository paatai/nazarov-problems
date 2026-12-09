"""Constructor D: the bilinear symbol of D^2 Phi_lambda at the disc, and the no-go ratio (evidence only).

(1) Lemma D.10: for g = cos(j t), g~ = cos(l t), the mixed second difference
        [Phi(1+e g+e g~) - Phi(1+e g-e g~) - Phi(1-e g+e g~) + Phi(1-e g-e g~)]/(4 e^2)
    is compared with the symbol formula
        D^2Phi[g,g~] = 1/4 sum_{+-,+-} b(+-j,+-l) e^{i(+-j+-l)t},
        b(j,l) = (1/cos b0)[i^j cos(j b0) + i^l cos(l b0) - i^k cos(k b0) - lam^2] + i^k (jl+1) sin(k b0)/(k lam),  k = j+l.
(2) Proposition D.11 (no-go for the duality step on the C^3 ball): for v = a(cos K t + cos (K-6) t) with
    a = gamma / sum_{j<=3}(K^j + (K-6)^j) (so d_3(v) <= gamma), the low-mode response f_6 = -N_6/m_6 of the
    quadratic remainder has |f_6| / ||v||_{L^2} = |b(K,6-K)| a/(4 m_6).  Its sup over K grows like gamma/lambda;
    with the C^{3,alpha} norm in place of d_3 like gamma lambda^(alpha-1); with d_4 it stays bounded.
    A nonlinear evaluation (FFT of Phi_lam(1+v) - Phi_lam(1) - L_lam v) checks the quadratic prediction.
"""
import sys
import os
import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'code_B'))
from nb import Body, m_k  # noqa: E402

out = []


def say(s):
    print(s, flush=True)
    out.append(s)


def ipow(k):
    return 1j ** (k % 4)


def bsym(j, l, lam):
    b0 = np.arcsin(lam)
    c = np.cos(b0)
    k = j + l
    first = (ipow(j) * np.cos(j * b0) + ipow(l) * np.cos(l * b0) - ipow(k) * np.cos(k * b0) - lam ** 2) / c
    if k == 0:
        second = ipow(0) * (j * l + 1) * b0 / lam
    else:
        second = ipow(k) * (j * l + 1) * np.sin(k * b0) / (k * lam)
    return first + second


def D2_pred(j, l, lam, t):
    s = 0
    for sj in (1, -1):
        for sl in (1, -1):
            s = s + bsym(sj * j, sl * l, lam) * np.exp(1j * (sj * j + sl * l) * t)
    return (s / 4).real


say("=" * 100)
say("(1) bilinear symbol vs mixed second differences of Phi_lambda, steps eps = 1e-4 and 5e-5 (error should drop ~4x)")
t = np.array([0.13, 0.7, 1.9, 2.6])
for lam in (0.4, 0.1):
    for (j, l) in ((2, 2), (4, 2), (6, 4), (8, 14), (20, 14), (30, 24)):
        def Phi(a1, a2):
            coef = {}
            coef[j] = (coef.get(j, (0, 0))[0] + a1, 0.0)
            coef[l] = (coef.get(l, (0, 0))[0] + a2, 0.0)
            return Body(coef).Phi(lam, t)
        pr = D2_pred(j, l, lam, t)
        errs = []
        for eps in (1e-4, 5e-5):
            fd = (Phi(eps, eps) - Phi(eps, -eps) - Phi(-eps, eps) + Phi(-eps, -eps)) / (4 * eps ** 2)
            errs.append(np.max(np.abs(fd - pr)))
        say("    lambda = %.2f (j,l) = (%2d,%2d): max|FD - symbol| = %.2e, %.2e ; max|symbol| = %.3e"
            % (lam, j, l, errs[0], errs[1], np.max(np.abs(pr))))
say("    b(2,2) - m_4 at lambda = 0.4, 0.1: %.2e, %.2e   (ellipse family: must vanish)"
    % (abs(bsym(2, 2, 0.4) - m_k(0.4, 4)), abs(bsym(2, 2, 0.1) - m_k(0.1, 4))))

say("=" * 100)
say("(2) no-go ratio rho = |f_6|/||v||_{L^2} for v = a(cos K t + cos(K-6) t) at the edge of the C^3 ball (gamma = 0.01),")
say("    K restricted to K >= 1/lambda, so that d_2(v) <= lambda d_3(v) (the output of Proposition D.7 up to its constant)")
gamma = 0.01
say("    %-8s %-12s %-6s %-12s %-12s %-14s %-12s" % ("lambda", "sup_K rho_C3", "K*", "lam*rho/gam", "rho_C3.5", "lam^.5 rho/gam", "rho_C4/gam"))
for lam in (0.2, 0.1, 0.05, 0.025, 0.0125, 0.00625):
    m6 = m_k(lam, 6)
    best = (0, 0)
    b35 = b4 = 0
    Kmin = 2 * int(np.ceil(0.5 / lam))
    for K in range(max(Kmin, 10), int(8 / lam), 2):
        bb = abs(bsym(K, 6 - K, lam))
        n3 = sum(K ** j + (K - 6) ** j for j in range(4))
        n35 = n3 + 2 ** 0.5 * (K ** 3.5 + (K - 6) ** 3.5)     # C^{3,1/2}: [cos(K.)''']_{1/2} <= 2^{1/2} K^{3.5}
        n4 = n3 + K ** 4 + (K - 6) ** 4
        rho3 = bb * (gamma / n3) / (4 * m6)
        best = max(best, (rho3, K))
        b35 = max(b35, bb * (gamma / n35) / (4 * m6))
        b4 = max(b4, bb * (gamma / n4) / (4 * m6))
    say("    %-8.5f %-12.5f %-6d %-12.5f %-12.5f %-14.5f %-12.5f" % (lam, best[0], best[1], lam * best[0] / gamma, b35,
                                                                     lam ** 0.5 * b35 / gamma, b4 / gamma))
say("    asymptotics (Prop. D.11): b(K,6-K) = K^2 + O(K), m_6 = (16/3) lambda^2 (1 + O(lambda^2)), a ~ gamma/(2K^3), so at K = 1/lambda")
say("    lambda rho/gamma -> 3/128 = 0.0234 (C^3), and rho/gamma stays bounded (C^4)")

say("    nonlinear check of the quadratic prediction N_6 = b(K,6-K) a^2/4:")
for lam, K in ((0.1, 34), (0.05, 64)):
    n3 = sum(K ** j + (K - 6) ** j for j in range(4))
    a = gamma / n3
    Bv = Body({K: (a, 0.0), K - 6: (a, 0.0)})
    Nn = 1024
    tt = np.arange(Nn) * np.pi / Nn
    B0 = Body({4: (0.0, 0.0)})
    Phiv = Bv.Phi(lam, tt)
    Phi1 = B0.Phi(lam, tt)
    Lv = m_k(lam, K) * a * np.cos(K * tt) + m_k(lam, K - 6) * a * np.cos((K - 6) * tt)
    N = Phiv - Phi1 - Lv
    c6 = 2 * np.mean(N * np.exp(-6j * tt))            # coefficient of cos 6t is 2 Re N_6
    pred = 2 * (bsym(K, 6 - K, lam) * a ** 2 / 4)
    say("      lambda = %.2f, K = %d: coefficient of cos 6t in N: nonlinear %.6e, bilinear prediction %.6e (rel. diff %.1e)"
        % (lam, K, c6.real, pred.real, abs(c6.real - pred.real) / abs(pred.real)))
open(__file__.replace('.py', '_output.txt'), 'w').write("\n".join(out) + "\n")
