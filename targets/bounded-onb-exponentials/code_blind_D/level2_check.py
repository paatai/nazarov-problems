"""Blind reconstruction D, level 2: constants and numerical sanity checks (evidence only, not proofs).

Below regime: n >= 2, L = 1.24, theta = 0.7254, 0 < Lambda <= theta (n+1).
Checks Lemma R1 (d_j, e_j bounds), Lemma E (Lambda^2 (eps_{k+1}-eps_k) in [-a_-, 1]), Lemma T(a) (node spacing),
and Proposition HD_3: the dual vectors v^(i) (v_{n+j} = delta_ij) and T_i = sum_{k>=n+3} |v^(i)_k|,
computed in two independent ways (Bessel coefficient matrix of V, and the node form of Lemma S/Z).
"""
import numpy as np
from scan_V import bessel_rel

th = 0.7254
r = (1 - np.sqrt(1 - th ** 2)) / th
beta = th / r
cp = 2 / (beta ** 2 - th ** 2)
cD = cp * th ** 2
kap = r * r
cpp = (2 + cp * th ** 2) * (4 + 2 * cp * th ** 2) * beta ** -3 / (1 - kap)
am = cp * th ** 2 + r * cpp * th ** 3 + cp ** 2 * th ** 4 - 1
print(f"theta={th} r={r:.7f} beta=theta/r={beta:.6f} (2-theta r={2 - th * r:.6f}) c'={cp:.6f} c_Delta=c'theta^2={cD:.6f} "
      f"2r^2/(1-r^2)={2 * r * r / (1 - r * r):.6f}")
print(f"kappa=r^2={kap:.6f}  c''={cpp:.6f}  a_-={am:.6f} (claimed 0.160706)  rho_max=(1-theta)/2={(1 - th) / 2:.5f}")

worst = dict(dR1a=0, dR1b=0, Emin=0, Emax=-9, tau_lo=9, tau_hi=0, dpos=9, epos=9)
Tnum = np.zeros(3)
Tnum2 = np.zeros(3)
maxdiff = 0.0
for n in [2, 3, 4, 6, 10, 20, 50, 100, 300, 1000]:
    lams = np.unique(np.concatenate([np.geomspace(1e-3, th * (n + 1), 12), np.linspace(0.5 * th * (n + 1), th * (n + 1), 10)]))
    for lam in lams:
        K = n + 260
        lo = max(0, n - 2)
        Jv, _ = bessel_rel(lam, lo, K + 10)
        J = np.zeros(K + 11)
        J[lo:] = Jv
        nu = np.arange(n + 1, K + 4)
        q = J[nu + 1] / J[nu]                       # q_nu, nu = n+1..
        ok = np.isfinite(q) & (J[nu + 1] > 1e-280 * J[n + 1])
        q = q[: np.argmin(ok) if not ok.all() else len(q)]
        d = q[:-1] - q[1:]
        e = d[:-1] - d[1:]
        jj = nu[: len(d)]
        worst["dR1a"] = max(worst["dR1a"], np.max(d * (jj + 1) * (jj + 2) / lam) / cp)
        worst["dpos"] = min(worst["dpos"], np.min(d / q[:-1]))
        je = jj[: len(e)]
        me = min(120, len(e))
        worst["epos"] = min(worst["epos"], np.min(e[:me] / d[:me]))
        worst["dR1b"] = max(worst["dR1b"], np.max(e * (je + 1) * (je + 2) * (je + 3) / lam) / cpp)
        # nodes x_k = tau(k) = k - lam q_{k+1}, y_k = lam^2 eps_k = k + lam q_{k+1} + lam^2 q_{k+1} d_{k+1}, k = n..
        kk = np.arange(n, n + len(e))
        qk = q[: len(kk)]                           # q_{k+1}
        dk = d[: len(kk)]                           # d_{k+1}
        x = kk - lam * qk
        y = kk + lam * qk + lam ** 2 * qk * dk
        dx = np.diff(x)
        dy = np.diff(y)
        worst["tau_lo"] = min(worst["tau_lo"], dx.min())
        worst["tau_hi"] = max(worst["tau_hi"], dx.max())
        worst["Emin"] = min(worst["Emin"], dy.min())
        worst["Emax"] = max(worst["Emax"], dy.max())
        # HD_3 via node form: G_i(k) in span{1, X, X^2 - Y}, X = x - x_n, Y = y - y_n; v_k = (gamma_k/gamma_{n+i}) G_i(k)
        L = min(len(kk), 200)
        X = x[:L] - x[0]
        Y = y[:L] - y[0]
        Bm = np.stack([np.ones(L), X, X ** 2 - Y], axis=1)
        absg = (kk[:L] + 1) * J[kk[:L] + 1]            # |gamma_k| up to a common factor
        for i in range(3):
            coef = np.linalg.solve(Bm[:3], np.eye(3)[i])
            G = Bm @ coef
            v = absg / absg[i] * G
            Tnum[i] = max(Tnum[i], np.abs(v[3:]).sum())
        # independent check via the coefficient matrix of V (moderate n only)
        if n <= 100:
            c = lambda j: (1j) ** (abs(j) % 4) * J[abs(j)]
            A = np.array([[c(k - l) - c(k + l + 2) for l in range(3)] for k in kk[:L]])
            for i in range(3):
                z = np.linalg.solve(A[:3], np.eye(3)[i])
                v2 = A @ z
                Tnum2[i] = max(Tnum2[i], np.abs(v2[3:]).sum())
                coef = np.linalg.solve(Bm[:3], np.eye(3)[i])
                v = absg / absg[i] * (Bm @ coef)
                maxdiff = max(maxdiff, np.abs(np.abs(v2[:60]) - np.abs(v[:60])).max())
print(f"R1(a): max d_j (j+1)(j+2)/(c' Lambda) = {worst['dR1a']:.4f} (<=1);  min d_j/q_j = {worst['dpos']:.3e} (>0)")
print(f"R1(b): max e_j (j+1)(j+2)(j+3)/(c'' Lambda) = {worst['dR1b']:.4f} (<=1); min e_j/d_j (first 120) = {worst['epos']:.3e} (>0)")
print(f"Lemma T(a)/R1(a): tau(k+1)-tau(k) in [{worst['tau_lo']:.5f}, {worst['tau_hi']:.5f}]  (claimed [1, {1 + cD:.4f}])")
print(f"Lemma E: Lambda^2 (eps_(k+1)-eps_k) in [{worst['Emin']:.5f}, {worst['Emax']:.5f}]  (claimed [-{am:.6f}, 1])")
print(f"HD_3 numerical sup T_i (node form)      = {Tnum.round(4)}   (claimed <= 21.976, 91.913, 96.472)")
print(f"HD_3 numerical sup T_i (Bessel matrix)  = {Tnum2.round(4)}   (n <= 100; cross-check of Lemma S)")
print(f"max | |v^(i)_k| (matrix) - |v^(i)_k| (node form) | over n <= 100, first 60 k: {maxdiff:.2e}")

# explicit HD_3 bound of the blind proof (section L2.6 of the report)
yb = lambda u: (u - 2) * ((1 + cD + am) + (1 + am) / 2 * (1 + cD) ** 2 * (u - 1))
den = (1 - am) / 2
lag = [lambda u: (1 + cD) ** 2 * (u - 1) * (u - 2) / 2, lambda u: (1 + cD) ** 2 * u * (u - 2), lambda u: (1 + cD) ** 2 * u * (u - 1) / 2]
b2 = [0.5 / den, 1 / den, 0.5 / den]
Tb = [sum(r ** (u - i) * (lag[i](u) + b2[i] * yb(u)) for u in range(3, 400)) for i in range(3)]
print(f"blind explicit bound: 1-[y] >= (1-a_-)/2 = {den:.6f};  T_i <= {np.round(Tb, 4)}")
bL = (1 - 1.24 ** -2) ** -0.5
mm = 2 / np.sqrt(np.pi * 1.24) * (1 - 1.24 ** -2) ** 0.125
BV = bL * np.sqrt(sum((1 + t) ** 2 for t in Tb))
print(f"below regime m=3: B_V = b_1.24 (sum (1+T_i)^2)^(1/2) = {BV:.4f};  C = max(b^(1/2), B_V (mM)^(1/4)) = {max(bL ** 0.5, BV * mm):.4f}")
BVc = bL * np.sqrt((1 + 21.976) ** 2 + (1 + 91.913) ** 2 + (1 + 96.472) ** 2)
print(f"(with the claimed T_i: B_V = {BVc:.3f}, C = {BVc * mm:.3f})")
