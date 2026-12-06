"""Hostile audit of constructor_A.md: numerical sanity checks of Props N and V (evidence only)."""
import numpy as np

rng = np.random.default_rng(7)


def prof(l, k, L):
    q = 1 - k
    p = np.pi / 4 * (1 - np.cos(np.pi * l / L))
    eta = np.pi**2 / (4 * L) * np.sin(np.pi * l / L)
    s, c = np.sin(p), np.cos(p)
    sig = s * c
    a = 1 - k * s**2
    return c, s, -s * (k * sig + eta) / a, c * (k * sig + q * eta) / a


# ---------------- Prop N: midpoints vs nodes (B1 data) ----------------
print("=== Prop N (B1 data): ||G(w_n)||/||w_n|| at midpoints, G = 0 at nodes ===")
for g0 in [1.0, 0.25]:
    k = g0 / 8
    L = np.pi**2 / (4 * k)
    c, s, P1, P2 = prof(np.array([L / 2, 0.0, L]), k, L)
    print(f"gamma0={g0}: ||P(L/2)||/k = {np.hypot(P1[0], P2[0])/k:.4f} (doc >= 0.5); "
          f"||P(0)||={np.hypot(P1[1], P2[1]):.1e}, ||P(L)||={np.hypot(P1[2], P2[2]):.1e}")

# ---------------- Prop V ----------------
print("\n=== Prop V: variable ratios k_n = 3/(n+N0) ===")
for gamma in [1.0, 0.5]:
    N0 = int(np.ceil(72 / gamma))
    nmax = 2_000_000
    n = np.arange(nmax, dtype=float)
    kn = 3 / (n + N0)
    Ln = np.pi**2 / (4 * kn)
    log_alpha = np.concatenate([[0.0], np.cumsum(np.log1p(-kn))[:-1]])
    alpha = np.exp(log_alpha)
    dur = alpha * Ln * (1 - kn / 2)
    tp = dur.sum()
    tail_est = (np.pi**2 * N0**3 / 12) / (nmax + N0)     # bound on the neglected tail
    bound = np.pi**2 * N0**3 / 12 * np.sum(1 / (n + N0)**2) + tail_est
    ok_alpha = np.all(log_alpha <= 3 * np.log(N0 / (n + N0)) + 1e-12)
    ratio_r = np.max(np.exp(-Ln))
    print(f"gamma={gamma}: N0={N0}, k_0={kn[0]:.5f} (<= gamma/24={gamma/24:.5f}); "
          f"t' ~ {tp:.2f} (+tail <= {tail_est:.2f}); doc bound {bound:.1f}; "
          f"alpha_n <= (N0/(n+N0))^3: {ok_alpha}; max r_(N+1)/r_N = {ratio_r:.2e}")

    # per-epoch Lemma P constant with L_n = pi^2/(4 k_n)
    worst = 0
    for nn in [0, 1, 10, 100, 1000, 10**5]:
        k = 3 / (nn + N0)
        L = np.pi**2 / (4 * k)
        l = np.linspace(0, L, 200001)
        c, s, P1, P2 = prof(l, k, L)
        dl = l[1] - l[0]
        dP1, dP2 = np.gradient(P1, dl), np.gradient(P2, dl)
        worst = max(worst, np.max(np.hypot(P1 - dP1, P2 - dP2)) / k)
    print(f"   sup_n sup ||Gamma - dGamma|| / k_n = {worst:.4f} (doc uses 3)")

    # tail Lipschitz: pairs in S_N have ratio <= 3 k_N ; sample in Theta-epochs N..N+6
    Theta_nodes = np.concatenate([[0.0], np.cumsum(Ln[:200])])
    for N in [0, 5, 50]:
        M = 100000
        e1 = rng.integers(N, N + 6, M)
        e2 = e1 + rng.integers(0, 4, M)
        l1 = rng.uniform(0, 1, M) * Ln[e1]
        l2 = rng.uniform(0, 1, M) * Ln[e2]
        T1 = Theta_nodes[e1] + l1
        T2 = Theta_nodes[e2] + l2
        sw = T2 < T1
        T1[sw], T2[sw] = T2[sw], T1[sw]
        e1[sw], e2[sw] = e2[sw], e1[sw]
        l1, l2 = T1 - Theta_nodes[e1], T2 - Theta_nodes[e2]
        c1, s1, P11, P12 = prof(l1, kn[e1], Ln[e1])
        c2, s2, P21, P22 = prof(l2, kn[e2], Ln[e2])
        lam = np.exp(-(T2 - T1))
        d = e2 - e1

        def dn(a0, a1, b0, b1):
            out = np.sqrt(a0**2 + a1**2 + b0**2 + b1**2)
            m0, m1 = d == 0, d == 1
            out[m0] = np.hypot(a0[m0] - b0[m0], a1[m0] - b1[m0])
            out[m1] = np.sqrt(a0[m1]**2 + (a1[m1] - b0[m1])**2 + b1[m1]**2)
            return out

        num = dn(P11, P12, lam * P21, lam * P22)
        den = dn(c1, s1, lam * c2, lam * s2)
        good = den > 0
        print(f"   tail S_{N}: max ratio / k_N = {np.max(num[good]/den[good])/kn[N]:.4f} (doc: <= 3)")

    # modulus along the curve: ||Gamma(Theta)|| <= 17 Theta^{-1/2} for Theta >= Theta_1
    worstm = 0
    for nn in [1, 2, 10, 100, 199]:
        l = np.linspace(0, Ln[nn], 20001)
        c, s, P1, P2 = prof(l, kn[nn], Ln[nn])
        Th = Theta_nodes[nn] + l
        worstm = max(worstm, np.max(np.hypot(P1, P2) * np.sqrt(Th)))
    print(f"   max_Theta>=Theta_1 ||Gamma|| sqrt(Theta) = {worstm:.3f} (doc modulus constant 17)")
