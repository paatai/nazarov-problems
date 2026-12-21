"""Audit check of Claim S(b) on the explicit example (v) (paper section s:A with eps=1, gamma_0=1).

For t in I_k = (1-2a_k, 1-a_k) (a_k = 2^-k) we use the exact mode formulas:
  n < k: x_n' = -Lam*J*exp(-tau_n),  n = k: x_k' = Lam*(psi-Z)(tau_k),  n > k: 0;  x_0' = -a e^{-t};
  g'(t) = Lam*psi'(tau_k) e_k,  D(x(t)) = <., x'>|x'|^{-2} g'(t), so ||DG(x(t))|| = |g'|/|x'|  (lem:jet).
Printed for k: max over I_k of sqrt(k)*||DG(x(t))|| (should lie between positive constants),
   max over I_k of ||x(t)-x(1)|| / (2^-k sqrt(k)) (should be bounded; r_k = 4 C_x 2^-k sqrt k).
Then the two-point modulus along the curve: sup over sampled pairs s<t<1 near 1 of
   ||D(x(s))-D(x(t))|| * (log(1/||x(s)-x(t)||))^{1/2}   (bounded <=> two-point modulus <= C (log 1/r)^{-1/2}).
Run: nice -n 10 python3 check_claimS.py
"""
import numpy as np
from scipy.integrate import quad

psi = lambda v: np.where((v > 0) & (v < 1), np.exp(-1.0 / np.where((v > 0) & (v < 1), v * (1 - v), 1.0)), 0.0)


def dpsi(v):
    v = np.asarray(v, float)
    ok = (v > 0) & (v < 1)
    vv = np.where(ok, v, 0.5)
    return np.where(ok, np.exp(-1.0 / (vv * (1 - vv))) * (1 - 2 * vv) / (vv * (1 - vv)) ** 2, 0.0)


J = quad(lambda v: np.exp(v) * float(psi(np.array(v))), 0, 1, epsabs=1e-14)[0]
m1 = max(np.abs(dpsi(np.linspace(0, 1, 200001))))
a = 0.5
Lam = a / (np.e * m1)
NM = 60


def Zval(tau):
    tau = float(tau)
    if tau <= 0:
        return 0.0
    if tau >= 1:
        return J * np.exp(-tau)
    return quad(lambda v: np.exp(-(tau - v)) * float(psi(np.array(v))), 0, tau, epsabs=1e-15)[0]


def state(t):
    """x(t)-x(1) (accurate differences), x'(t), g'(t) for t < 1; modes 0..NM."""
    dx = np.zeros(NM + 1)
    xp = np.zeros(NM + 1)
    gp = np.zeros(NM + 1)
    dx[0] = a * (np.exp(-t) - np.exp(-1))
    xp[0] = -a * np.exp(-t)
    for n in range(1, NM + 1):
        tau = 2.0 ** n * (t - 1) + 2
        x1 = Lam * 2.0 ** (-n) * J * np.exp(-2.0)     # x_n(1), tau_n(1)=2
        z = Zval(tau)
        dx[n] = Lam * 2.0 ** (-n) * z - x1
        if tau >= 1:
            xp[n] = -Lam * J * np.exp(-tau)
        elif tau > 0:
            p = float(psi(np.array(tau)))
            xp[n] = Lam * (p - z)
            gp[n] = Lam * float(dpsi(np.array(tau)))
    return dx, xp, gp


if __name__ == "__main__":
    ks = [2, 4, 8, 12, 16, 20, 25, 30, 35, 40]
    taus = np.linspace(0.02, 0.98, 33)
    rows = []
    pts = []
    for k in ks:
        best = 0.0
        far = 0.0
        for tk in taus:
            t = 1 - (2 - tk) * 2.0 ** (-k)
            dx, xp, gp = state(t)
            nD = np.linalg.norm(gp) / np.linalg.norm(xp)
            best = max(best, nD)
            far = max(far, np.linalg.norm(dx))
            pts.append((t, dx, xp, gp))
        rows.append((k, best * np.sqrt(k), far / (2.0 ** (-k) * np.sqrt(k))))
    print("k : sqrt(k)*max||DG|| on I_k ; max||x(t)-x(1)||/(2^-k sqrt k)")
    for r in rows:
        print("%3d : %.4f ; %.4f" % r)
    # two-point modulus along the curve near x(1)
    worst = 0.0
    for i in range(len(pts)):
        for j in range(i + 1, len(pts)):
            _, dxi, xpi, gpi = pts[i]
            _, dxj, xpj, gpj = pts[j]
            r = np.linalg.norm(dxi - dxj)
            if r == 0 or r > 0.05:
                continue
            Di = np.outer(gpi, xpi) / (xpi @ xpi)
            Dj = np.outer(gpj, xpj) / (xpj @ xpj)
            worst = max(worst, np.linalg.norm(Di - Dj, 2) * np.sqrt(np.log(1 / r)))
    print("two-point modulus along curve: sup ||D(x(s))-D(x(t))||*(log 1/|x(s)-x(t)|)^(1/2) =", round(worst, 4))
