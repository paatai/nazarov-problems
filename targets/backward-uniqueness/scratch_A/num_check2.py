"""More sanity checks (evidence only).
(1) sup ||Gamma'|| / k and sup ||Gamma - Gamma'|| / k for L = pi^2/(4k), several k <= 1/8.
(2) Variable-ratio variant (Prop V): k_n = 3/(n+N0), L_n = pi^2/(4 k_n): finiteness of t',
    local Lipschitz ratio on the curve per epoch, decay of ||Gamma|| (differentiability at 0).
"""
import numpy as np


def prof(ell, k, L):
    q = 1 - k
    phi = np.pi / 4 * (1 - np.cos(np.pi * ell / L))
    eta = np.pi**2 / (4 * L) * np.sin(np.pi * ell / L)
    etad = np.pi**3 / (4 * L**2) * np.cos(np.pi * ell / L)
    s, c = np.sin(phi), np.cos(phi)
    sig = s * c
    a = 1 - k * s**2
    G = np.array([-s * (k * sig + eta) / a, c * (k * sig + q * eta) / a])
    Gd1 = -(eta * c * (k * sig + eta) + s * (k * eta * np.cos(2 * phi) + etad)) / a \
        - 2 * k * sig * eta / a**2 * s * (k * sig + eta)
    Gd2 = (-eta * s * (k * sig + q * eta) + c * (k * eta * np.cos(2 * phi) + q * etad)) / a \
        + 2 * k * sig * eta / a**2 * c * (k * sig + q * eta)
    return G, np.array([Gd1, Gd2]), phi, eta, a


print("=== (1) Lemma P constants, L = pi^2/(4k) ===")
for k in [1 / 8, 1 / 16, 1 / 64, 1 / 1000]:
    L = np.pi**2 / (4 * k)
    ell = np.linspace(0, L, 400001)
    G, Gd, phi, eta, a = prof(ell, k, L)
    print(f"k={k:.5f}: sup|G|/k={np.max(np.linalg.norm(G,axis=0))/k:.4f} (bound 12/7=1.7143), "
          f"sup|G'|/k={np.max(np.linalg.norm(Gd,axis=0))/k:.4f} (bound 0.8178), "
          f"sup|G-G'|/k={np.max(np.linalg.norm(G-Gd,axis=0))/k:.4f} (bound 3), "
          f"|G(L/2)|/k={np.linalg.norm(prof(np.array([L/2]),k,L)[0])/k:.4f} (lower bound 0.5)")

print("\n=== (2) Variable-ratio variant ===")
for gamma in [1.0, 0.25]:
    N0 = int(np.ceil(72 / gamma))
    nmax = 200000
    n = np.arange(nmax)
    kn = 3.0 / (n + N0)
    Ln = np.pi**2 / (4 * kn)
    alpha = np.concatenate([[1.0], np.cumprod(1 - kn)])[:-1]
    epoch_time = alpha * Ln * (1 - kn / 2)
    partial = np.cumsum(epoch_time)
    tail_bound = np.pi**2 * N0**3 / 12 * np.sum(1.0 / (n[-1000:] + N0)**2)  # crude look at tail size
    print(f"gamma={gamma}: N0={N0}, k_0={kn[0]:.5f} (<= gamma/24={gamma/24:.5f}), "
          f"t' partial sums: n=1e3 -> {partial[999]:.6e}, n=1e5 -> {partial[99999]:.6e}, n=2e5 -> {partial[-1]:.6e}")
    print(f"   alpha_n * (n+N0)^3 / N0^3 at n=1e5: {alpha[99999]*(99999+N0)**3/N0**3:.4f} (<=1 claimed)")
    # local Lipschitz bound on curve per epoch: sup|Gamma-Gamma'| <= 3 k_n
    worst = 0
    for j in [0, 1, 10, 100, 1000]:
        k = kn[j]; L = Ln[j]
        ell = np.linspace(0, L, 100001)
        G, Gd, *_ = prof(ell, k, L)
        worst = max(worst, np.max(np.linalg.norm(G - Gd, axis=0)) / k)
    print(f"   max over sampled epochs of sup|Gamma-Gamma'|/k_n = {worst:.4f} (claimed <= 3)")
    Theta = np.concatenate([[0.0], np.cumsum(Ln)])
    for N in [10, 100, 1000, 10000]:
        print(f"   N={N}: k_(N-1)={kn[N-1]:.3e}, log(eps/r_N)=Theta_N={Theta[N]:.3e}, "
              f"k_(N-1)*sqrt(Theta_N)={kn[N-1]*np.sqrt(Theta[N]):.4f}")
