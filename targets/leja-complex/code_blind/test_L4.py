"""L4 check: Leja sequence on the closed unit disc with x_0 = a, |a|<1.

x_k (k>=1) maximises |prod_{j<k}(z-x_j)| over the disc, hence over the circle (maximum principle); we maximise over a fine
grid of the circle and refine by golden-section search. We report Lambda_n (sup over the circle = sup over the disc),
Lambda'_{n-1} (nodes x_1..x_{n-1}, sup over the circle), the claimed bound
  (1+L')^{1+4|a|/(1-|a|^2)} + L'/tau_a
and the sharper bound of the reconstruction
  (1+L')^{(1+|a|)/(1-|a|)} + L'/tau_a ,
and the tau_a-Leja ratio of (x_1,x_2,...) on the circle.
"""
import numpy as np

M = 1 << 15
TH = np.linspace(0, 2 * np.pi, M, endpoint=False)
Z = np.exp(1j * TH)


def logabs_omega(z, nodes):
    return np.sum(np.log(np.abs(z[:, None] - nodes[None, :])), axis=1)


def refine(theta0, nodes, h):
    f = lambda t: -np.sum(np.log(np.abs(np.exp(1j * t) - nodes)))
    a, b = theta0 - h, theta0 + h
    g = (np.sqrt(5) - 1) / 2
    c, d = b - g * (b - a), a + g * (b - a)
    for _ in range(60):
        if f(c) < f(d):
            b = d
        else:
            a = c
        c, d = b - g * (b - a), a + g * (b - a)
    return (a + b) / 2


def leja_disc(a, n):
    x = [complex(a)]
    for k in range(1, n):
        nodes = np.array(x)
        la = logabs_omega(Z, nodes)
        i = int(np.argmax(la))
        t = refine(TH[i], nodes, 2 * np.pi / M)
        x.append(np.exp(1j * t))
    return np.array(x)


def lebesgue_circle(nodes):
    """sup over the circle grid of sum_k |L_k| (log-domain)."""
    n = len(nodes)
    LZ = np.log(np.abs(Z[:, None] - nodes[None, :]))  # M x n
    tot = LZ.sum(axis=1)
    lam = np.zeros(M)
    for k in range(n):
        dk = np.sum(np.log(np.abs(nodes[k] - np.delete(nodes, k))))
        with np.errstate(divide="ignore", invalid="ignore"):
            lk = tot - LZ[:, k] - dk
        lam += np.exp(lk)
    return float(np.max(lam))


def tau_ratio(x):
    """min over k>=2 of prod_{1<=j<k}|x_k-x_j| / max_circle prod_{1<=j<k}|z-x_j| for the shifted sequence."""
    worst = 1.0
    for k in range(2, len(x)):
        nodes = x[1:k]
        la = logabs_omega(Z, nodes)
        i = int(np.argmax(la))
        mx = -refine_val(TH[i], nodes)
        val = np.sum(np.log(np.abs(x[k] - nodes)))
        worst = min(worst, np.exp(val - mx))
    return worst


def refine_val(theta0, nodes):
    t = refine(theta0, nodes, 2 * np.pi / M)
    return -np.sum(np.log(np.abs(np.exp(1j * t) - nodes)))


if __name__ == "__main__":
    for a in [0.0, 0.3, 0.6, 0.3 + 0.5j, 0.9]:
        n_max = 40
        x = leja_disc(a, n_max)
        assert np.allclose(np.abs(x[1:]), 1)
        ta = (1 - abs(a)) / (1 + abs(a))
        tr = tau_ratio(x)
        print(f"a={a}: tau_a={ta:.4f}, observed min Leja ratio of (x_1,x_2,..) on circle = {tr:.4f} (>= tau_a: {tr >= ta - 1e-9})")
        for n in [2, 3, 5, 8, 13, 20, 30, 40]:
            Ln = lebesgue_circle(x[:n])
            Lp = lebesgue_circle(x[1:n]) if n >= 2 else 0.0
            claimed = (1 + Lp) ** (1 + 4 * abs(a) / (1 - abs(a) ** 2)) + Lp / ta
            sharper = (1 + Lp) ** ((1 + abs(a)) / (1 - abs(a))) + Lp / ta
            print(f"   n={n:3d}  Lambda_n={Ln:10.4f}  Lambda'_(n-1)={Lp:8.4f}  sharper={sharper:12.4g}  claimed={claimed:12.4g}  ok={Ln <= sharper * (1 + 1e-6)}")
