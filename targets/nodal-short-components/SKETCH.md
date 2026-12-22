Curated by Paata Ivanisvili

# Sketch: short nodal components, unconditional variance of order n^2 log n and CLT (N088)

Started 03:00 PT, sketch written 03:32 PT, Tuesday 22 December 2026. Builds on the verified Theorem 1 of targets/nodal-small-components-clt (there: Var N_rho = 576 b_rho^2 n^2 log n + O(n^2), CLT if b_rho != 0; b_rho != 0 was open).

1. Count components by LENGTH just above the minimal length 2 pi j/n (weight chi_eta: 1 up to 2 pi j + eta/2, 0 from 2 pi j + eta). The variance theorem carries over; everything reduces to the sign of b_eta.
2. b_eta = (8/3) [T^4] of the density nu_eta(T) for g + T cos(y_1 + phi). Count components through their critical points with the index (Poincare-Hopf), Kac-Rice at a critical point p: explicit formula in the Fourier-Bessel modes at p.
3. Geometry: length <= 2 pi j + eta, area >= pi j^2 (Faber-Krahn), Bonnesen/Osserman: the component lies in an annulus of width C sqrt(eta). With a positivity trick for all modes: |a_k/a_0| J_k(j) small. Then length - 2 pi j = sum mu_k |a_k/a_0|^2 + O(eta^{1.3}), mu_k > 0 for k >= 2 (mu_1 = 0: translations).
4. So the modes have (up to small errors) the Gaussian law restricted to an ellipsoid in the ratios a_k/a_0; phases independent. Two exact scaling identities give 3 b_eta/nu_eta(0) = <-a^2 D_e + D_e^2 + D_o^2 + D_o + ...>, D_e, D_o = sums of 1 - |a_k|^2 over even, odd k.
5. About K = K(eta) ~ log(1/eta)/(2 log log(1/eta)) modes are pinned near 0, the rest free, O(1) in transition: the value is -K^2/2 + O(K) -> -infinity. So b_eta < 0 for small eta.

Numerics (evidence only, targets/nodal-small-components-clt/code_A/mcmc_length.txt): 3b/nu = -5.96 +- 0.45 at eta = 0.3, -8.49 +- 0.41 at eta = 0.1; identity of step 4: -5.94, -7.92.
