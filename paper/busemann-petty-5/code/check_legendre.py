"""Sanity checks of the elementary Legendre-step inequalities of constructor D on synthetic support functions
(evidence only; the inequalities are elementary and are proved in the audit report).

D2 Step 2 (interior point c'):  h = 1 + eta, eta = eps (b-c')^(k+1) cos(log|b-c'|)  (C^k, zero k-jet at c').
  checks: psi(beta) = beta + atan(h'/h) increasing; |theta| <= 2|eta'|; |phi(psi(beta))| <= |eta| + eta'^2;
  for mu = nu - 2 nu^(k-1) F(nu): [c'-mu, c'+mu] is covered by psi([c'-nu, c'+nu]) and sup |phi| there <= 2 nu^k F(nu).
D3 (S2) equator: W_e(x) = eps x^k (1 + cos(log x)/2), x = sin^2 beta; eta_e = -W_e/(1+W_e).
  checks: |theta_e| <= 12 f sin^(2k-1) beta; for mu = nu (1 - 24 nu^(k-1) f): covering of sin^2 e <= mu, and
  sin beta <= sin e (1 + 24 nu^(k-1) f); a(mu) / f(nu) stays bounded (the constant c_2).
D3 (S4) pole: W_p(x) = eps x^k (1 + cos(log x)/2), x = sin^2 alpha; eta_p = -W_p/(1+W_p) = h - 1.
  checks: |eta_p'| <= 6 b sin^(2k-1) alpha, |eta_p''| <= C b sin^(2k-2) alpha; p(mu) <= 2(n-1)(2 b nu^k + 36 b^2 nu^(2k-1)).
Run: nice -n 10 python3 check_legendre.py   (writes check_legendre.txt)
"""
import os
import numpy as np
import sympy as sp

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "check_legendre.txt")
lines = []
B = sp.symbols('B', real=True)
X = sp.symbols('X', positive=True)


def report(s):
    lines.append(s)
    print(s, flush=True)


# ---------------- D2 Step 2 ----------------
for k in (2, 3):
    for eps in (0.3, 3.0):
        cp = 0.6
        d = B - cp
        eta_s = eps * d ** (k + 1) * sp.cos(sp.log(d ** 2) / 2)
        fs = [sp.lambdify(B, sp.diff(eta_s, B, j), 'numpy') for j in range(k + 1)]
        ok_mono = ok_theta = ok_phi = ok_cov = ok_sup = True
        worst_ratio = 0.0
        nwin = 0
        for nu in (0.2, 0.1, 0.05, 0.02, 0.01, 0.005):
            bb = cp + np.linspace(-nu, nu, 200001)
            bb = bb[np.abs(bb - cp) > 1e-12]
            e0, e1, e2 = fs[0](bb), fs[1](bb), fs[2](bb)
            ek = fs[k](bb)
            F = np.max(np.abs(ek))
            if max(np.max(np.abs(e0)), np.max(np.abs(e1)), np.max(np.abs(e2))) > 0.1:
                continue
            h, hp = 1 + e0, e1
            theta = np.arctan(hp / h)
            psi = bb + theta
            rho = np.sqrt(h * h + hp * hp)
            phi = rho - 1
            ok_mono &= bool(np.all(np.diff(psi) > 0)) and bool(np.all(h + e2 > 0))
            ok_theta &= bool(np.all(np.abs(theta) <= 2 * np.abs(e1) + 1e-15))
            ok_phi &= bool(np.all(np.abs(phi) <= np.abs(e0) + e1 ** 2 + 1e-15))
            mu = nu - 2 * nu ** (k - 1) * F
            if mu <= 0:
                continue
            ok_cov &= bool(psi.min() <= cp - mu and psi.max() >= cp + mu)
            sel = np.abs(psi - cp) <= mu
            s = np.max(np.abs(phi[sel]))
            ok_sup &= bool(s <= 2 * nu ** k * F)
            nwin += 1
            worst_ratio = max(worst_ratio, s / (nu ** k * F))
        report(f"D2 step 2, k={k}, eps={eps}: psi increasing & h+h''>0 {ok_mono}; |theta|<=2|eta'| {ok_theta}; "
               f"|phi|<=|eta|+eta'^2 {ok_phi}; window covering {ok_cov}; sup|phi| <= 2 nu^k F(nu) {ok_sup} "
               f"(max of sup|phi|/(nu^k F) = {worst_ratio:.3f}; {nwin} windows with |eta|,|eta'|,|eta''|<=1/10)")

# ---------------- D3 (S2) equator ----------------
for k in (2, 3):
    for eps in (0.5, 5.0):
        W = eps * X ** k * (1 + sp.cos(sp.log(X)) / 2)
        Wk = sp.lambdify(X, sp.diff(W, X, k), 'numpy')
        Wf = sp.lambdify(X, W, 'numpy')
        W1 = sp.lambdify(X, sp.diff(W, X), 'numpy')
        W2 = sp.lambdify(X, sp.diff(W, X, 2), 'numpy')
        ok_th = ok_cov = ok_w = True
        c2max = 0.0
        ntested = 0
        for nu in (0.05, 0.02, 0.01, 0.005, 1e-3, 2e-4):
            xx = np.geomspace(1e-14, nu, 400001)
            f = np.max(np.abs(Wk(xx)))
            beta = np.arcsin(np.sqrt(xx))
            We, dWe, d2We = Wf(xx), W1(xx), W2(xx)
            eta = -We / (1 + We)
            deta_dx = -dWe / (1 + We) ** 2
            dx_db = 2 * np.sin(beta) * np.cos(beta)
            etap = dx_db * deta_dx            # d/d beta
            theta = np.arctan(etap / (1 + eta))
            e = beta + theta
            ok_th &= bool(np.all(np.abs(theta) <= 12 * f * np.sin(beta) ** (2 * k - 1) + 1e-18))
            mu = nu * (1 - 24 * nu ** (k - 1) * f)
            if mu <= 0:
                continue
            ntested += 1
            ok_cov &= bool(np.sin(e.max()) ** 2 >= mu) and bool(np.all(np.diff(e) > 0))
            ok_w &= bool(np.all(np.sin(beta) <= np.sin(e) * (1 + 24 * nu ** (k - 1) * f) + 1e-18))
            rho = np.sqrt((1 + eta) ** 2 + etap ** 2)
            n = 2 * k + 2
            Ge = rho ** (n - 1) - 1
            xe = np.sin(e) ** 2
            sel = xe <= mu
            a_mu = np.max(np.abs(Ge[sel]) / xe[sel] ** k)
            c2max = max(c2max, a_mu / f)
        report(f"D3 (S2), k={k}, eps={eps}: |theta_e|<=12 f sin^(2k-1) {ok_th}; covering sin^2 e<=mu & e increasing {ok_cov}; "
               f"sin b <= sin e (1+24 nu^(k-1) f) {ok_w}; max a(mu)/f(nu) = {c2max:.3f} over {ntested} windows")

# ---------------- D3 (S4) pole ----------------
for k in (2, 3):
    for eps in (0.5, 5.0):
        W = eps * X ** k * (1 + sp.cos(sp.log(X)) / 2)
        th1 = sp.simplify(X * sp.diff(W, X))
        th2 = sp.simplify(X * sp.diff(th1, X))
        fW, f1, f2 = (sp.lambdify(X, ex, 'numpy') for ex in (W, th1, th2))
        ok1 = ok2 = okp = True
        C2 = 0.0
        ntp = 0
        for nu in (0.05, 0.02, 0.01, 1e-3, 2e-4):
            xx = np.geomspace(1e-14, nu, 400001)
            Wp, t1, t2 = fW(xx), f1(xx), f2(xx)
            b = np.max(np.maximum.reduce([np.abs(Wp), np.abs(t1), np.abs(t2)]) / xx ** k)
            al = np.arcsin(np.sqrt(xx))
            eta = -Wp / (1 + Wp)
            t_eta = -t1 / (1 + Wp) ** 2                                   # x d/dx eta
            tt_eta = -t2 / (1 + Wp) ** 2 + 2 * t1 ** 2 / (1 + Wp) ** 3     # (x d/dx)^2 eta
            cot = np.cos(al) / np.sin(al)
            etap = 2 * cot * t_eta
            etapp = -2 / np.sin(al) ** 2 * t_eta + 4 * cot ** 2 * tt_eta
            ok1 &= bool(np.all(np.abs(etap) <= 6 * b * np.sin(al) ** (2 * k - 1) + 1e-18))
            if np.max(np.abs(etapp_tmp := (-2 / np.sin(al) ** 2 * t_eta + 4 * cot ** 2 * tt_eta))) > 0.1:
                continue
            C2 = max(C2, np.max(np.abs(etapp) / (b * np.sin(al) ** (2 * k - 2))))
            psi = al + np.arctan(etap / (1 + eta))
            ok2 &= bool(np.all(np.diff(psi) > 0))
            rho = np.sqrt((1 + eta) ** 2 + etap ** 2)
            n = 2 * k + 2
            Gp = rho ** (n - 1) - 1
            mu = nu * (1 - 24 * nu ** (k - 1) * b)
            if mu <= 0:
                continue
            ntp += 1
            sel = np.sin(psi) ** 2 <= mu
            p_mu = np.max(np.abs(Gp[sel]))
            okp &= bool(p_mu <= 2 * (n - 1) * (2 * b * nu ** k + 36 * b * b * nu ** (2 * k - 1)))
        report(f"D3 (S4), k={k}, eps={eps}: |eta_p'|<=6 b sin^(2k-1) {ok1}; max |eta_p''|/(b sin^(2k-2)) = {C2:.2f}; "
               f"psi increasing {ok2}; p(mu) <= 2(n-1)(2b nu^k+36 b^2 nu^(2k-1)) {okp} over {ntp} windows")

# ---------------- constant in (2.2): |(1+phi)^(n-1)-1| <= 2(n-1)|phi| for |phi|<=1/5 ----------------
fails = [n for n in range(6, 41, 2) if (1.2) ** (n - 1) - 1 > 2 * (n - 1) * 0.2]
fails11 = [n for n in range(6, 41, 2) if (1.11) ** (n - 1) - 1 > 2 * (n - 1) * 0.11]
report(f"constant check: |(1+phi)^(n-1)-1| <= 2(n-1)|phi| fails at phi=1/5 for even n in {fails[:6]}...; at phi=0.11 for {fails11[:6]}...")
open(OUT, "w").write("\n".join(lines) + "\n")
