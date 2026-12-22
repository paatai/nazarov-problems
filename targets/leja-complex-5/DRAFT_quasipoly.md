Curated by Paata Ivanisvili

# Working draft: quasi-polynomial bound for doubling equilibrium measure (07:50 PT, 22 December 2026)

**Theorem (draft).** K uniformly perfect, mu doubling on Gamma = dOmega (mu(D(y,2r)) <= B mu(D(y,r)), y in Gamma, r <= diam K), kappa >= 0. Nodes x_j in Gamma (j >= 1), x_0 in K, |w_j(x_j)| >= (j+1)^{-kappa} ||w_j||. Then |w_n'(x_k)| >= ||w_n|| exp(-C log^C n), Lambda_n <= exp(C log^C n).

Normalize cap K = 1. V_t = log|w_t|, h_t = M_t + t g - V_t = M_t - U^{sigma_t} >= 0 on C, sigma_t = sum delta - t mu.
Scales: Delta_n separation; delta_1 = n^{-C_1} (n G(10 delta_1) <= 1, 100 delta_1 <= Delta_n, n delta_1 << smallest ell_q); delta = n^{-C_0} << delta_1^2/n. L = log(D_0^2/delta^2) ~ log n. m_r = uniform measure on |z| = r.
Lambda = max_{t<=n} sup_C h_t * m_{delta_1}. Lambda' = Lambda + log n.

1. **Window law.** I = [a,b), q = b-a, tau_I = sum_I delta_{x_i} - q mu: U^{tau_I} = (M_b-M_a) - (h_b-h_a), so |U^{tau_I} * m_{delta_1}| <= 2 Lambda (value 0 at infinity gives |M_b-M_a| <= Lambda). Test function: N_I(D(z,r)) <= q mu(D(z,2r)) + C_2 Lambda and N_I(D(z,2r)) >= q mu(D(z,r)) - C_2 Lambda for r >= 10 delta_1, all z.
2. **(I)** y near Gamma, |y-x_j| >= 2 delta for j <= m, j != k. E_m = B(x_m,delta), E_j = E_{j+1} u B(x_j,delta) u K_q, nu_j = harmonic measure of C^ \ E_j at y. Then
 M_m - V_m^{(k)}(y) <= sum_j g_j + sum_j p_j (log 1/tau_n + 2) + sum_q theta_q (Lambda+1) + C log n; g_j = g_{E_{j+1}}(y,x_j) (0 if x_j in K_q), p_j = nu_j(B(x_j,delta)), theta_q = mass that moves to K_q when K_q is added.
3. **(II)** g_j <= p_j L (mean value over |z-x_j| = delta); Robin constant gamma(E) at y: gamma(E_{j+1}) - gamma(E_j) >= p_j g_j/3; total drop <= 2L. So sum g_j^2 <= 6 L^2. Also p_j <= C g_j/log n.
4. **Choice of K_q.** ell_q = radius with q mu(D(y_*,ell_q)) = C_3 Lambda'; rho_q in [2^S ell_q, 2^{S+1} ell_q] with no node in | |z-y| - rho_q | <= 3 delta_1; K_q = closed delta_1-neighbourhood of Gamma \ D(y,rho_q), used for m-2q <= j < m-q. On dK_q all nodes are at distance >= delta_1, so M_j - V_j <= Lambda there (mean value). Near nodes: N_{J_q}(D(y,rho_q)) <= C B^S Lambda'.
5. **Absorption.** In each annulus R < |z-y| < MR, R = M^s ell_q, the nodes of the last q steps have a measure with potential <= C + C log n M^{-beta s}. So the probability to pass is <= 1-c for s >= C log log n, and theta_q <= C (1-c)^{S - C log log n}. Take S = C log log n with sum theta_q <= 1/8.
6. **Close.** Lambda <= Lambda/8 + C (log n B^S Lambda')^{1/2} L + C log n, hence Lambda <= C log^C n. Off the delta_1-neighbourhood of Gamma: maximum principle for h_t.
7. x_0 not in Gamma: drop it; the rest is an n^{-C}-Leja sequence (log 1/tau_n = C log n is allowed, because p_j <= C g_j/log n).
