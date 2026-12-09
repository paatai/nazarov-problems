"""Evidence only: the per-window L^2 inequalities used in R3 (Theorem P) and R5 (Theorem G).

R3: on a period W=[a,a+T], T=2pi/D, where ||h'|| <= K||h|| with K T = theta:
     int_W |P|^2 >= (1-2 theta) int_W ||h||^2           (Lemma PP + regularity)
R5: on a window W=[a,a+T], T=15pi/gamma, regular with K T = theta:
     int_W |P|^2 >= (0.8 - 1.6 theta e^theta) T ||h(a)||^2  (Lemma hilbert + regularity)
We test these on random data (arbitrary frequency sets per cluster), reporting the minimum of
LHS/RHS over all regular windows (must be >= 1).
"""
import numpy as np

rng = np.random.default_rng(2026)


def rand_h(m, s, Lam):
    fr = rng.uniform(0, Lam, (m, s))
    co = (rng.standard_normal((m, s)) + 1j * rng.standard_normal((m, s))) * np.exp(rng.uniform(-2, 2, (m, 1)))
    return fr, co


def eval_h(fr, co, t):
    E = np.exp(1j * fr[:, :, None] * t[None, None, :])
    return np.einsum("js,jst->jt", co, E), np.einsum("js,jst->jt", co * 1j * fr, E)


def trap(y, t):
    return np.sum((y[1:] + y[:-1]) * np.diff(t)) / 2


def test_R3(m, s, Lam, D, theta, npts=801):
    fr, co = rand_h(m, s, Lam)
    T = 2 * np.pi / D
    K = theta / T
    worst, nreg, nper = np.inf, 0, int(np.floor(1 / T))
    for i in range(nper):
        t = np.linspace(i * T, (i + 1) * T, npts)
        h, dh = eval_h(fr, co, t)
        nh2 = np.sum(np.abs(h) ** 2, 0)
        nd = np.sqrt(np.sum(np.abs(dh) ** 2, 0))
        if np.all(nd <= K * np.sqrt(nh2)):
            nreg += 1
            P = np.sum(np.exp(1j * np.arange(m)[:, None] * D * t[None, :]) * h, 0)
            ratio = trap(np.abs(P) ** 2, t) / ((1 - 2 * theta) * trap(nh2, t))
            worst = min(worst, ratio)
    return worst, nreg, nper


def test_R5(k, s, w, gamma, theta, kappa_gap=3.0, npts=801):
    gaps = gamma * (1 + rng.uniform(0, kappa_gap - 1, k - 1))
    om = np.concatenate([[0.0], np.cumsum(gaps)])
    fr, co = rand_h(k, s, w)
    T = 15 * np.pi / gamma
    K = theta / T
    worst, nreg, nper = np.inf, 0, int(np.floor(1 / T))
    for i in range(nper):
        t = np.linspace(i * T, (i + 1) * T, npts)
        h, dh = eval_h(fr, co, t)
        nh = np.sqrt(np.sum(np.abs(h) ** 2, 0))
        nd = np.sqrt(np.sum(np.abs(dh) ** 2, 0))
        if np.all(nd <= K * nh):
            nreg += 1
            P = np.sum(np.exp(1j * om[:, None] * t[None, :]) * h, 0)
            ratio = trap(np.abs(P) ** 2, t) / ((0.8 - 1.6 * theta * np.exp(theta)) * T * nh[0] ** 2)
            worst = min(worst, ratio)
    return worst, nreg, nper


if __name__ == "__main__":
    print("R3: min over regular periods of int|P|^2 / ((1-2theta) int||h||^2)  (should be >= 1)")
    for (m, s, Lam, D, theta) in [(20, 3, 5.0, 400.0, 0.25), (60, 4, 8.0, 900.0, 0.25), (200, 3, 3.0, 2000.0, 0.25),
                                  (60, 4, 8.0, 900.0, 0.1)]:
        wst, nreg, nper = test_R3(m, s, Lam, D, theta)
        print(f"  m={m} s={s} Lam={Lam} D={D} theta={theta}: min ratio={wst:.4f}  regular {nreg}/{nper}")
    print("R5: min over regular windows of int|P|^2 / ((0.8-1.6 theta e^theta) T ||h(a)||^2)  (should be >= 1)")
    for (k, s, w, gamma, theta) in [(20, 3, 5.0, 600.0, 0.125), (20, 3, 5.0, 20000.0, 0.125),
                                    (60, 4, 8.0, 1500.0, 0.125), (60, 4, 8.0, 30000.0, 0.125),
                                    (150, 2, 2.0, 3000.0, 0.125), (60, 4, 8.0, 1500.0, 0.25)]:
        wst, nreg, nper = test_R5(k, s, w, gamma, theta)
        print(f"  k={k} s={s} w={w} gamma={gamma} theta={theta}: min ratio={wst:.4f}  regular {nreg}/{nper}")
