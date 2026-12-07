"""S1/S4 evidence: inviscid SQG from Theta0 = (1/2)(f(x1)-f(x2)) (||Theta0||_inf = 1) versus the rescaled critical equation
Theta_s + U.grad Theta + (1/M) Lambda Theta = 0 (same datum).  Checks Lemma 1: ||Theta^eps(s)-Theta(s)||_{L2} <= eps*int_0^s ||grad Theta|| e^{int ||grad Theta||_inf},
and the convergence of the gradient ratio, which is a lower bound for G_T(M) (F5)."""
import numpy as np
from spec import Grid, rk4, gradmax

N = 128
g = Grid(N)
area = (2 * np.pi) ** 2
f = lambda x: np.sin(x) + 0.25 * np.cos(2 * x)
th0 = 0.5 * (f(g.x1) - f(g.x2))
F0 = g.fft(th0)
G0 = gradmax(g, F0, refine=4 * N)
dt, every, T = 1e-3, 50, 2.0
nb = int(round(T / (dt * every)))


def l2(F):
    return np.sqrt(area * np.sum(np.abs(F) ** 2)) / N ** 2


def grad_l2(F):
    return np.sqrt(area * np.sum(g.kk ** 2 * np.abs(F) ** 2)) / N ** 2


# inviscid reference, with the quantities of Lemma 1 accumulated by the trapezoid rule
Finv = [F0]
F = F0
for b in range(nb):
    F = rk4(g, F, dt, every, kappa=0.0)
    Finv.append(F)
s = np.arange(nb + 1) * dt * every
gi = np.array([gradmax(g, Fk, refine=2 * N) for Fk in Finv])
gl2 = np.array([grad_l2(Fk) for Fk in Finv])
Lcum = np.concatenate([[0], np.cumsum(0.5 * (gi[1:] + gi[:-1]) * np.diff(s))])
# bound(s) = int_0^s ||grad Theta(tau)|| exp(L(s)-L(tau)) dtau
bound = np.array([np.trapezoid(gl2[:k + 1] * np.exp(Lcum[k] - Lcum[:k + 1]), s[:k + 1]) if k > 0 else 0.0 for k in range(nb + 1)])
tail = np.sum(np.abs(Finv[-1])[(g.kk > N / 3 - 8) & g.dealias] ** 2) / np.sum(np.abs(Finv[-1]) ** 2)
print(f"inviscid: ratio ||grad Theta(s)||/||grad Theta0|| at s=0.5,1,1.5,2: "
      f"{[round(gi[np.argmin(abs(s - q))] / G0, 4) for q in (0.5, 1, 1.5, 2)]}; spectral tail fraction at s=2: {tail:.2e}")
for M in [10.0, 100.0, 1000.0]:
    F = F0
    worst = 0.0
    for b in range(nb):
        F = rk4(g, F, dt, every, kappa=1.0 / M)
        err = l2(F - Finv[b + 1])
        worst = max(worst, err / (bound[b + 1] / M))
    ratio = gradmax(g, F, refine=2 * N) / G0
    print(f"M={M:7.1f}: ratio at s=2 (lower bound for G_T(M)) = {ratio:.4f} (inviscid {gi[-1]/G0:.4f});"
          f"  max_s ||w(s)|| / Lemma-1 bound = {worst:.3f} (must be <= 1)")
