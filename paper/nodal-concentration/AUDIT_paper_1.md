# Paper audit 1 — `paper/nodal-concentration/main.tex` (independent referee report)

Status: IN PROGRESS (saved incrementally).

## Checked so far (line by line)
- Sec. 2 (notation, cap areas, M(r) values 22/61/199/890, (Hmink)/(Hshift)/(Hnorm), (sumH), (Ind) incl. E|grad f|^2 = n(n+1),
  (smallvalues), (Iso) with c_L = 1/2 incl. the numeric case split, (GC)): correct.
- Lemma 2.1 (regular harmonics): correct.
- Lemma 3.1 (local stability) and Corollary 3.2: correct.
- Lemma 4.1 (disk), Lemma 4.2 (counting, C_N = 9/(4c_FK) + C_1/2; k >= n^2 case; (s+2)^2 <= 9 s^2), Lemma 4.3: correct.
- Proposition 5.1 (exceptional set): all constants re-derived (k_0, Psi 1-Lipschitz, E Psi <= sqrt2 e^{-5/4} delta' <= 0.41 delta',
  |J_1| < c_2 delta n^2/4, |J_2| <= c_2 delta n^2/4, A <= lambda^2/K, B <= 2 lambda, AB^2 <= (2/9) c_3 delta s_0^2): correct.
- Lemma 6.1 (concentration from one-sided stability; 4e^{-c_L rho^2 n/4} + 4P(E)), Lemma 6.2, proof of Theorem 1.2 (prefactor 16): correct.
- Lemma 6.3 (median -> a): correct.
- Lemma 7.1 (two constants in a strip; Poisson kernel of the strip, Phragmen-Lindelof via w = Re cosh, half-circle sub-mean value,
  W >= 2 l s e^{-pi(D+l+s)/beta}/(pi beta^2)): correct. Lemma 7.2 (Jensen on D(a_j, beta), cover by 2p+1 intervals): correct.
- Lemma 7.3 (|d_e P| <= 3/(2t) max |P|; integral of |e.nu| = 2 pi t^2): correct.
- Constants (L7params/L7consts) recomputed by hand: q = 0.91389, R_* = 35.958, log C_M = 31.156, C_J = 1.0528e4, C_J log C_M = 3.28e5: correct.
- Lemma 7.4 (local Bezout bound): X, Y decomposition, |X|^2 = 1 + sin^2 r sinh^2 y, angle arctan(cosh y tan r) <= r cosh y (concavity),
  exact Taylor expansion along Y, Cauchy estimate with t = kappa/n, k^k/k! <= e^k, homogeneity bound, angle <= arcsin(kappa/n),
  n arcsin(kappa/n) <= 100 arcsin(kappa/100) for n >= 100, radius R_* < 36; type (a)/(b) split ('meets the circle'): correct.
- Lemma 7.6 (small ball; spherical law of cosines, Mehler-Heine, Jacobi-Anger via DLMF 10.12.1 with t = i e^{i theta},
  0 < J_l(5/2) <= (5/4)^l/l!, Vandermonde) and Remark 7.7 (circulant eigenvalues, log C_m >= (1/4 - o(1)) m^2 log m): correct.
- Lemma 7.8 (E_small; Markov <= 1/2; perturbation count theta' n^2/2 via M(4)): correct.
- Lemma 7.9 (E_big; R = 38 = 1 + 36 + 1; Psi is R/2-Lipschitz; E(H-K/2)_+^2 <= (R^2/2)(theta'/45)^2; 63.6 > 20 pi): correct.
- Proposition 7.10 (i), (ii) (log(45/theta^3) <= 3.81 log(e/theta); K_3(theta^3) <= 187 sqrt(log(e/theta))): correct.
- Proof of Theorem 1.1 (theta = eps/(AL); log(e/theta) <= (2 + log A)L; rho^2 >= c eps^3/L^5; prefactor 4+12+12 = 28;
  small n absorbed in C'_m = max(28, e^{c_m n_*}); passage to gamma and to a via Lemma 6.3): correct.
- Proof of Corollary 1.3 (q = 3 + 6/m + 9 gamma/4; tail for 1 <= eps <= 1/c_FK; 4 - 2/q <= 10/3 + gamma): correct.
