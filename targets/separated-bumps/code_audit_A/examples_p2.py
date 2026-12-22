# Curated by Paata Ivanisvili
# Hostile audit A: extremal examples for p = 2, exact worst v, everything in logarithms.
# usage: nice -n 10 python3 examples_p2.py cantor | rt | weak | cen
import sys
import numpy as np


def log_phi(lt, eps):
    """log Phi(t), Phi(t) = t (1+log t)(1+log(1+log t))^{1+eps} (t >= 1), Phi(t) = t (t <= 1); lt = log t"""
    l = 1 + np.maximum(lt, 0.0)
    return lt + np.log(l) + (1 + eps) * np.log1p(np.log(l))


def log_phi_inv(L, eps):
    """solve log_phi(x) = L (L >= 0) by bisection (log_phi is increasing and log_phi(x) >= x)"""
    L = np.array(L, float)
    a, b = np.zeros_like(L), L.copy()
    for _ in range(60):
        c = (a + b) / 2
        big = log_phi(c, eps) > L
        b = np.where(big, c, b)
        a = np.where(big, a, c)
    return b


def cantor():
    """u = normalised Lebesgue measure on the M-th generation of a Cantor set (r of 2^n children, theta = r/2^n),
    S = all cubes meeting it; v = the maximal v under ||u||_{Phi,Q} v_Q <= 1.  For this u everything is explicit:
    rho_j = e^L/Phi^{-1}(e^L), L = (M-j) log(1/theta); int H^2 v/u(R) = sum_j (s_j^2-s_{j-1}^2) theta^{2j}/rho_j."""
    print('Cantor sets: testing constant int H^2 v / u(R) and Carleson constant sum u(Q)/(rho_Q u(R))')
    for th in (0.5, 0.25):
        for eps in (0.0, 0.1, 0.5, 1.0):
            row = []
            for M in (10, 100, 1000, 10 ** 4, 10 ** 5):
                j = np.arange(M + 1)
                L = (M - j) * np.log(1 / th)
                lr = L - log_phi_inv(L, eps)
                # s_j theta^j = (1-theta^{j+1})/(1-theta)
                a = (1 - th ** (j + 1.0)) / (1 - th)
                b = np.concatenate([[0.0], a[:-1]]) * th
                row.append((float(((a ** 2 - b ** 2) * np.exp(-lr)).sum()), float(np.exp(-lr).sum())))
            print('theta=%.2f eps=%.1f  M=10..10^5:' % (th, eps), '  '.join('%.3f/%.3f' % t for t in row))
    print('(eps = 0 is outside the theorem: slow divergence expected; eps > 0: bounded, limit ~ 1/eps)')


def rt():
    """Reguera-Thiele weights (form used by Wu, arXiv:2612.24322, Section 3), p = 2:
    u = sum_j r^{j+1} 1_{P_K}, v = 1/u on the platforms, delta = 3^-k, D = 3^{k-1}, r = 3/(1+3 delta).
    Known: |H u| >= (k/3) u on a third of every platform, so int |H(u)|^2 v >= (k/3)^2 u(R)/3 and N^2 >= k^2/27.
    Compared with: lower bounds of K_1 (true Orlicz bump of u) on I = P_K u K' (K' a neighbour canonical interval of the same
    length), Li's quotient lam_Q(u) = u_Q/||u^{1/2}||_{A,Q}^2, A(t) = t^2/log(e+t)^alpha, on the same intervals."""
    print(' k   k^2/27     K1(I) loglog(0.1)  K1(I) t(1+log t)^1.1   uKvK*rhoK(loglog)  lam_K\'     lam_I   uIvI*lam_I  superadd. defect of lam')
    for k in range(3, 13):
        d = 3.0 ** (-k)
        D = 3.0 ** (k - 1)
        r = 3 / (1 + 3 * d)
        # nodes: i = 0..1999 exactly, then a graded grid with integer gaps as weights
        top = 60 * 3 ** k
        i = np.arange(0, min(2000, top), dtype=float)
        wt = np.ones_like(i)
        if top > 2000:
            e = np.unique(np.round(np.exp(np.linspace(np.log(2000), np.log(top), 20001))))
            i = np.concatenate([i, (e[:-1] + e[1:] - 1) / 2])
            wt = np.concatenate([wt, np.diff(e)])
        # relative to K' : average 1, value r^{i+1} on the relative measure D^i delta^{i+1}
        lval = (i + 1) * np.log(r)
        lmes = i * np.log(D) + (i + 1) * np.log(d) + np.log(wt)

        def lux(half, lphi):
            a, b = 0.0, 200.0
            for _ in range(80):
                c = (a + b) / 2          # c = log lambda
                x = lmes - np.log(half) + lphi(lval - c)
                tot = np.exp(x).sum()
                if tot > 1:
                    a = c
                else:
                    b = c
            return np.exp(b)
        f1 = lambda lt: log_phi(lt, 0.1)
        f2 = lambda lt: lt + 1.1 * np.log(1 + np.maximum(lt, 0.0))
        rho1 = lux(1.0, f1)
        K1a = 0.5 * lux(2.0, f1)         # v_I >= 1/2 r^{-(j+1)}, u restricted to K' (half of I)
        K1b = 0.5 * lux(2.0, f2)
        uv = d / (r * (1 - 1 / (3 * r)))
        alpha = 1.5

        def quot(with_platform):
            # ||u^{1/2}||_A^2 on K' alone or on I = P_K u K' (P_K: value 1 (relative), measure 1/2)
            lA = lambda lt: 2 * lt - alpha * np.log(np.log(np.e + np.exp(np.minimum(lt, 600.0))) + np.maximum(lt - 600, 0))
            a, b = -30.0, 30.0
            for _ in range(100):
                c = (a + b) / 2
                w = 0.5 if with_platform else 1.0
                tot = w * np.exp(lmes + lA(lval / 2 - c)).sum() + (0.5 * np.exp(lA(np.array(0.0) - c)) if with_platform else 0)
                if tot > 1:
                    a = c
                else:
                    b = c
            return np.exp(2 * b)
        lamK = 1 / quot(False)
        lamI = 1 / quot(True)
        uIvI = 0.5 * (1 + uv)
        print('%2d  %7.3f   %14.4g   %14.4g   %14.4g    %10.4g  %7.3f  %8.3f   %10.4g' %
              (k, k * k / 27, K1a, K1b, uv * rho1, lamK, lamI, uIvI * lamI, (0.5 * lamK + 0.5) / lamI))
    print('last column: sum_{children} u(Q\')lam_{Q\'} / (u(I) lam_I): superadditivity of u(Q)lam_Q fails by this factor')


def weak():
    """Theorem 3, p = 2: one condition gives weak type, not strong type.  u = 1_[0,1), v(x) = x on [1,2^M), S = {[0,2^k)}.
    K_2 = sup u_Q ||v||_{L^inf(Q)} <= 1 (every bump of v).  A_S(u) on [2^{j-1},2^j) is sum_{k>=j} 2^-k."""
    print('  M   K_2(L^inf bump)  strong: int (A_S u)^2 v / u(R)   weak: sup lam^2 v{A_S u > lam} / u(R)   K_1 (L^1, no bump)')
    for M in (5, 10, 20, 40, 80, 160, 320):
        j = np.arange(1, M + 1)
        H = 2.0 ** (-j) * 2 * (1 - 2.0 ** (-(M - j + 1.0)))
        vm = 0.5 * (4.0 ** j - 4.0 ** (j - 1))
        strong = (H ** 2 * vm).sum()
        cum = np.cumsum(vm)
        weakc = max((H[i] * (1 - 1e-12)) ** 2 * cum[i] for i in range(M))
        print('%4d   %6.3f   %12.4f   %12.4f        %.3f' % (M, 1.0, strong, weakc, max((2.0 ** -i) * 0.5 * (4.0 ** i - 1) * 2.0 ** -i for i in range(1, M + 1))))


if __name__ == '__main__':
    {'cantor': cantor, 'rt': rt, 'weak': weak}[sys.argv[1]]()
