"""Hostile audit A, script h5: Example 3.3 of constructor_A.md (f_X = gamma (1 + delta e^{-2 pi i X x})).

Checks:
 1. r_delta with gamma(r_delta) = 3/4 does not depend on delta: r0 = sqrt(log(4/3)/pi).
 2. X0(delta) = r0 + sqrt(log(4/delta)/pi) gives gamma <= delta/4 and |fhat_X| >= delta/2 on J = (-X-r0, -X+r0).
 3. Psi(t) = 2 exp(-pi t^2/9) is a distribution majorant of fhat_X on R_- for ALL t > 0 (the text only treats levels s < 1),
    and the asymptotic distributional constant is exactly pi/9 (no better), uniformly in X.
 4. The kappa lower bound needs L >= 1/(2 r0): for small L the choice lambda = 0 gives sigma <= L|Sigma| < 1.
fhat_X = gamma(xi) + delta gamma(xi + X) is real and positive, so |fhat_X| is this sum; all levels are handled in logs.
"""
import numpy as np

PI = np.pi
r0 = np.sqrt(np.log(4 / 3) / PI)
print(f"1. r0 = sqrt(log(4/3)/pi) = {r0:.6f}; gamma(r0) = {np.exp(-PI*r0*r0):.6f}; 1/(2 r0) = {1/(2*r0):.4f}")


def log_fhat(xi, X, d):
    return np.logaddexp(-PI * xi * xi, np.log(d) - PI * (xi + X) ** 2)


def measure_above(logs, X, d, h=2e-5, pad=9.0):
    xi = np.arange(-X - pad, 0.0, h) + h / 2
    lf = log_fhat(xi, X, d)
    return np.array([h * np.count_nonzero(lf > ls) for ls in logs])


print("2. X0(delta) and the lower bound on J:")
for d in [0.01, 0.1, 0.5]:
    X0 = r0 + np.sqrt(np.log(4 / d) / PI)
    worst = np.inf
    for X in [X0, X0 + 0.5, 5.0 + X0, 50.0]:
        xi = np.linspace(-X - r0, -X + r0, 20001)
        g = np.exp(-PI * xi * xi)
        fh = g + d * np.exp(-PI * (xi + X) ** 2)
        assert g.max() <= d / 4 * (1 + 1e-12)
        worst = min(worst, fh.min() / (d / 2))
    print(f"   delta={d}: X0={X0:.4f}; min over J of |fhat|/(delta/2) = {worst:.4f} (>= 1)")

print("3. distribution majorant Psi(t) = 2 exp(-pi t^2/9), all t in (0, 12]:")
ts = np.concatenate([np.linspace(0.01, 1.5, 150), np.linspace(1.5, 12, 200)])
logs = np.log(2.0) - PI * ts ** 2 / 9
for d in [0.01, 0.1, 0.5]:
    X0 = r0 + np.sqrt(np.log(4 / d) / PI)
    for X in [X0, 5.0, 50.0, 300.0]:
        if X < X0:
            continue
        m = measure_above(logs, X, d)
        slack = np.max(m - ts)
        # effective constant: level s with measure t, B'_eff(t) = log(1/s)/t^2
        tt = np.array([4.0, 8.0, 16.0, 64.0])
        lev = []
        for t in tt:
            lo, hi = -PI * t * t * 1.01, 0.0
            for _ in range(50):
                mid = 0.5 * (lo + hi)
                if measure_above([mid], X, d, h=2e-4, pad=t + 2.0)[0] > t:
                    lo = mid
                else:
                    hi = mid
            lev.append(-0.5 * (lo + hi) / t ** 2)
        print(f"   delta={d:4}, X={X:7.2f}: max_t (|{{|fhat|>Psi(t)}}| - t) = {slack: .2e};"
              f" B'_eff at t=4,8,16,64: {np.round(lev,4)}")
print("   (B'_eff = pi/9 = %.4f while the bump lies outside the main superlevel interval, i.e. t < (3/2) X roughly;"
      " for fixed X it tends to pi = %.4f: the bump is absorbed, so for each fixed f_X (H2) holds with every B' < pi;"
      " only the X-uniform constant is pi/9.)" % (PI / 9, PI))

print("4. the restriction L >= 1/(2 r0) in the kappa bound is needed:")
d, X, s = 0.1, 50.0, 1e-6
xi = np.arange(-X - 9, 0, 1e-5)
inS = log_fhat(xi, X, d) > np.log(s)
b = 1e-5 * np.count_nonzero(inS)
beta = 1e-5 * np.sum(np.exp(2 * log_fhat(xi[~inS], X, d)))
L = 1 / (7 * b)
print(f"   Sigma = {{|fhat| > {s}}}: |Sigma| = {b:.4f}, beta_Sigma = {beta:.2e}; L = 1/(7|Sigma|) = {L:.4f} < 1/(2 r0) = {1/(2*r0):.4f},"
      f" lambda = 0: sigma <= L|Sigma| = 1/7, kappa <= 1/6, although lambda = 0 <= X - r0.")
