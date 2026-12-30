Curated by Paata Ivanisvili

# Hostile audit: growth of reflectionless measures for all large radii, non-integer 3/2 <= s < 3 (N055, constructor G)

**Verdict: VALID.** One index slip in Lemma 6.1 (F1) and one missing credit (F2) have to be corrected; no estimate, hypothesis or conclusion changes. Started Wed Dec 30 12:51:20 AM PST 2026.

Text: `targets/riesz-growth-all-radii/constructor_G.md`, md5 b310cdc00297e49d5ea6b9a956a3f375.

## Verdict per claim

| Claim | Verdict |
|---|---|
| Theorem G: 3/2 <= s < 3, s not an integer, d > s+1, every g < g_1(s), ALL large R | VALID (after F1) |
| Proposition 6.3 (thinness) | VALID |
| Proposition 7.1 (Liouville theorem on R^k, k-1 < s < k) | VALID |
| Remark 9.1 (non-integer s < 1+2k/3 with (P)) | VALID: every use of s < 3 was checked; g_1 <= 2k/3 holds because 3s-2k <= 3s/2 |

*Independence.* I am the author of `constructor_H.md` in the same folder. The idea that the cluster is nearly flat came from there, and Lemma 6.1 is Lemma H1 there. The text of Sections 4 to 8 was new to me. For Section 6 a reader without this link is desirable.

## Table: step, what I checked, result

| Step | What I checked | Result |
|---|---|---|
| Section 1, g_1 | 2g_1-s = (8-3s)/(6s-5) and (4-s)/(2s-3); g_1 <= 2k/3: 9s^2-36s+32 <= 0 on [4/3, 8/3], (s-2)(s-4) <= 0 | OK |
| Section 3, quotations | compared with [Ref] 4.0 to 4.5, 6.1 to 6.3, (7.1): hypotheses (P) (s <= 3), (NI) (s+t/2 < k for t <= kappa_0 < 2(k-s)), s+kappa_0 < d (k <= d-1) hold | OK |
| (4.1) | all five facts, constants depend on s only | OK |
| Prop. 4.1, Step 1 | bracket of (4.5) in [Ref] with S_varrho(z) = S_R(0)+O(tail); Hardy with weights r^{2-kappa}, r^{-kappa}; constant terms give (D^2+S_R(0)^2) m R^{-kappa}; (4.2) with C independent of eta | OK |
| Prop. 4.1, Step 2 | first doubling index exists because Q > 4^s; symmetrization of the integral of S_{R_j}; S_R(0)-S_{R_j}(0) summed geometrically; (4.3) | OK |
| Prop. 4.1, Step 3 | the sum G is finite by (Q2); absorption factor C Q eta^2 2 4^lambda; Q before eta | OK |
| Cor. 4.2 | (a) exponent -(s+4)+2+(s+1) = -1; (b) holds for every centre p in B(0,R); (c) all R >= R_mu | OK |
| 5.1, scales | a > 0; (5.1) with the split 2^j rho <= T; case t >= T^{1-eps_0} excluded by 4.2(c) since g < g_1 <= 2k/3; t_+ <= T_1; eps_1 < eps_0/3 because s < 3 | OK |
| Lemma 5.1 | Prop. 4.1 at every radius t <= rho' <= T^{1-eps_1/2}; far terms T^{s-eps_1(lambda-s)/2} against (a rho')^2 M rho'^{-kappa_0} >= c T^{-2s-2}; (5.2) for all centres, (5.3) needs A < 1 | OK |
| 5.2, (5.4) | cut-offs to the indicator of B(0,T/8), sign of F, vector q, Taylor remainder C(a/T) abs(x)^2 | OK |
| Lemma 5.2 | first radius with quotient <= T^{eps_3} after at most C s/eps_3 doublings, so rho_i <= C t | OK |
| 6.1, splitting | trace >= (k-s)a for k+1 eigenvalues, needs k+1 <= d; one of d+1 intervals is free; eta bounded below by a number depending on d, s; dim L_0 <= k | OK |
| Lemma 6.1 | split of the pairs, distances of the shells, exponents; the induction hypothesis must read m_l <= delta_0 2^{-2sl} for l >= 0 (m_0 <= delta_0 is all that is known at the start) | OK after F1 |
| Lemma 6.2 | gain (t/r)^{(s+1)/3} <= T^{-eps_2(s+1)/3} per step, I steps give any power; then 6.1; lower bound a r >= c T^{-s} | OK |
| Prop. 6.3, (i), (ii) | convexity inequalities for g_1, g_2; far charges with 4^i Ybar and s > 1; charges beyond T_1/2 by eps_1 = eps_0(s-1)/(2s) | OK |
| Prop. 6.3, (iii), (iv) | drift term C_2 eta^2 a against 2 eta a, C_2 absolute; numbers 2^{-41} = theta_0^2/8, 4^{m+1} theta_0 = 1/2; downward iteration; w = C T^{eps_1+2eps_2-1} t^2 | OK |
| 7.1 | orders alpha, alpha-kappa of the Riesz kernels; (7.1); 0 < kappa' < 2-alpha because s > k-1; W is a principal value (s+kappa > k) | OK |
| 7.2, identity | Q_x = Qtilde_x + q(x) I_x; partial integration gives the factor s-k+kappa/2 = kappa'/2; exponent (s+1-k)-(alpha-kappa) = kappa'; both signs negative, so c_6 > 0; constant of (-Delta)^{kappa'/2} is of size kappa' | OK |
| 7.2, (7.3) | [Ref, (3.7)] in R^{k+1}: s >= (k+1)-3 and s+kappa_* < k+1; every harmonic of S^{k-1} is a restriction; 2s+kappa = 2k+kappa'; replacement of q by q-q(x) uses s+kappa > k; integrability of the three majorants | OK |
| 7.3, kappa' >= 1/4 | (q(x)+q(y))(q(x)-q(y))^2 >= abs(q(x)-q(y))^3; Jensen for grad p_sigma | OK |
| Lemma 7.2 | absorption of bad pairs; no atoms; [Ref, 5.1] with sigma = k gives c H; T_infinity smooth, gradient 0, constant; uniform convergence on the class F with the gain t^2 t^{-1/4}; constants independent of kappa' | OK |
| 7.3, kappa' <= 1/4 | lambda_i = O(kappa'), error kappa'^2 E/c(k,kappa') = O(kappa') E is covered by the second term of (7.2); I_kappa <= C W with r = sigma^{1/2} | OK |
| 7.4 | derivative formula, limit delta -> 0 by uniform integrability (A < 1), norms of grad V_u and W[omega_{2tau-u}], m_1+m_2+m_3 = 1, exponents of the weight bounded below for all kappa in the range | OK |
| 7.5 (a), (b) | algebra with chi^2 X; (L2) at rho = 1, 16 gives norm(omega_sigma)_3 <= C sigma^{-zeta} with 3 zeta = k-s-kappa_0/2; gradient of V^chi in L^3 by the heat representation of abs(v)^{-s} | OK |
| 7.5 (c), (d) | formula for Z_sigma; bound sigma^{-2zeta}; integral over v converges because 2 zeta < (alpha-kappa)/2; bound uniform in tau <= 1 | OK |
| 7.6 | I_kappa[omega_tau] >= c I_kappa(2tau); C_11 depends on k, s, kappa_* only; absorption with gamma_0; start kappa' <= gamma_0 needs zeta < gamma_0/6; steps of size 2 gamma_0 | OK |
| 7.7 | density in L^3; (7.8) with the right sign; 1-m_1-2m_2 = 0; gamma_1 = gamma_1(k,s), then kappa_*, then gamma_0, then kappa_0^*: no circle | OK |
| 7.8 | scaling of (L1), (L2) for nu^rho; V = V^chi a.e. on {n_1 > 0}; both limits (Fatou for the monotone part, L^1 for the other part, 2 beta < 1); pointwise inequality in the three cases | OK |
| 7.9 | mean value inequality for (-Delta)^beta u <= 0; mean over R; exponent s-a'-k < 0 | OK |
| 8.1, parameters | h_+ <= T^{-5 eps_0/12} t; t^2/T >= T^c because 3-s+kappa_0 > 0; order g, a', kappa_0, eps_0, (eps_1, eps_2, eps_3, lambda, I), eps_4, T | OK |
| Prop. 8.1, choice of r_j | t/r_j -> infinity by (5.1); (8.1) from 4.2(b), 4.2(a), (4.1) after scaling; mass in a fixed ball (i_0 = 2) | OK |
| Prop. 8.1, limit | thickness w/h_+ <= C T^{-eps_2}; L_0 inside a k-plane, rotation; (L1), (L2) lower semicontinuity of the triple integral | OK |
| Prop. 8.1, (L3) | equation at every radius n r_j, near diagonal uniformly small because A < 1, vectors q_j^n bounded, q = 0 from (L1) with doubling radii | OK |
| 8.2 | 4.2(c) at h_+ (h_+ -> infinity); E(tau) decreasing; (s+1)E = (2g'+1-s)(s-kappa_0)-3(1-a')(s-g'); limit fraction = g_1(s) for k = 2, 3 | OK |
| Logic, all R | contradiction for EVERY sequence T with mu(B(0,T)) <= C_* T^g, so R^{-g} mu(B(0,R)) -> infinity | OK |

## Decisive points, derived again

**1. All large R.** One radius T is fixed with mu(B(0,T)) <= C_* T^g; no assumption at other radii is made. The far charges enter only through a = ∫_{|y|>=T/8}|y|^{-s-1}dmu <= C/T and the matrix A. Everything is proved at this T with constants that do not depend on T, and the contradiction appears for T large. So no sequence with mu(B(0,T_j)) <= C_* T_j^g exists, that is, R^{-g}mu(B(0,R)) -> infinity. Lower bounds are used only through 4.2(c), which holds for every R >= R_mu.

**2. The k-plane, k = ceil(s).** The k+1 smallest eigenvalues of A have the sum >= (k-s)a > 0, because k+1 > s+1. So at most k directions are not strongly expanding, and in the others only the quadratic part a|x|^2/T of the field can hold a charge: |x_N| <= T^{o(1)}t^2/T. The barrier |x_N-b|^2-l|x_L|^6 works for three reasons: along L_0 the field expands at most at the rate eta^2 a against eta a; the potential (5.3) is small for EVERY point of the support, since A < 1 in (5.2); charges between |x| and T enter with the factor 4^i against 2^{-i(s+1)}. For integer s the plane has dimension s+1; this is why integers are not covered.

**3. Compactness.** h_+/t <= T^{-c}, w/h_+ <= T^{-eps_2}, t/r_j -> infinity and h_+ -> infinity (here 3-s+kappa_0 > 0). The limit nu is not zero (mass in a fixed ball), lies in R^k, and satisfies the growth bound at all scales 0 < r <= rho, rho >= 1. The equation passes to the limit because the part near the diagonal is <= C tau^{1-A}, uniformly. A constant field q could survive; it is 0 since the density decays like R^{-a'}.

**4. Liouville theorem.** For kappa' = kappa-2(k-s) > 0 the form T_kappa is a sum of two non-negative terms on R^k, with a lower bound that does not degenerate as kappa' -> 0 (Lemma 7.2). Absorption gives a density in L^3 with I_e(0) finite (smoothness 2 beta/3 in L^3), which is what the limit tau_j -> 0 in 7.8 uses; then (-Delta)^beta n <= 0, beta = (s+1-k)/2 in (0,1/2), and the mean value inequality with growth s-a' < k gives n = 0.
Own test (`n055_G_audit_code/check_Tkappa.py`, k = 2, s = 1.55, 1.8, 1.95, kappa' = 0.001, 0.05, 0.3, random Gaussian mixtures): T_kappa/I_kappa >= 18.8 in all cases, no decay as kappa' -> 0. This is evidence only.

**5. The losses.** g < g_1 is fixed; then a' and 2(k-s)-kappa_0 small (kappa_0 >= kappa_0^*(k,s)); then eps_0; eps_1, eps_2, eps_3, lambda, I are functions of it; then eps_4; then T. In 8.2 they enter additively, C(eps_0+eps_4)+o(1), with C independent of T, against the fixed gap g_1-g. No loss is multiplied by a power of T.

## Order of constants
d, s, k; gamma_1(k,s); kappa_*; gamma_0(k,s,kappa_*); kappa_0^*(k,s); eta_*(d,s) | g, mu; a', kappa_0; eps_0; eps_1, eps_2, eps_3; lambda; I, Lambda_0; eps_4; T. There is no circle.

## Tests
No non-zero nice reflectionless measure with non-integer s is known, so the theorem cannot be tested on an example. Limits: g_1(4/3) = 4/3 = s; g_1 -> 8/7 (s -> 2 from below) and 5/3 (s -> 3), the values s(s+2)/(2s+3) of the cluster picture. g_1 <= min(s, 2k/3) on the whole range, so there is no conflict with niceness or with the bound along sequences. Planes (integer s) are not in the range.

## Issues

**F1 (to be fixed, Lemma 6.1).** At the start only m_{-1} = delta_0 and m_0 <= delta_0 are known, so the hypothesis "m_l <= delta_0 2^{-2s(l+1)} for l <= i" is not true for l = 0. Replace the last two sentences of the proof by: "If m_{-1} = delta_0 and m_l <= delta_0 2^{-2sl} for 0 <= l <= i, the bracket is <= C(rho^{-1}delta_0^{1/s}+rho^{-s}delta_0) <= C(c_1^{1/s}+c_1)E_0 (rho for the radius of the ball), so m_{i+1} <= 2^{-2s}m_i if c_1 is small. As m_0 <= delta_0, induction gives m_i -> 0."

**F2 (to be fixed, credit, 9.2).** Add: "For nice measures, that is A = 0 in (L1), Proposition 7.1 is known: [JN19, Proposition 3.3], s in (k-1,k) in R^k. New is that only the weaker bound (rho/r)^A r^s at small scales is assumed."

**F3 (cosmetic, Theorem G).** The proof works for 4/3 <= s < 3 (needed: 2(k-s) <= s and g_1 <= 2k/3); 3/2 can be replaced by 4/3.

**F4 (cosmetic, 8.1).** In the definition of X^ the function chi is the cut-off on R^{d-k}; say so.

**F5 (cosmetic, 8.1).** (8.1) with |p| = rho: use 4.2(b) at the radius 2 rho r_j.

## What remains open of the question on the sheet

The question (sheet, "Precise restatement"): d >= 3, 1 < s < d-1, mu nice, reflectionless, not zero; is there eps > 0 with mu(B(0,R)) >= R^{s/2+eps} for ALL large R; ideally eps = s/2.

- **Settled (first form):** all non-integer s in (1,3) with s < d-1, every d. Sheet: 1 < s < 1.808. Theorem G: 3/2 <= s < 3. All large R; eps depends on s only, eps < (8-3s)/(2(6s-5)) for s < 2 and eps < (4-s)/(2(2s-3)) for 2 < s < 3; the radius from which the bound holds depends on mu. With Remark 9.1 also 3 < s < 11/3 and 4 < s < 13/3, if d <= 11 (the alternative s >= d-3 gives d <= 7 here).
- **Open (first form):** every integer s, 2 <= s < d-1; for d <= 11 the non-integer s in [11/3,4), [13/3,5) and s > 5; for d >= 12 all non-integer s > 3.
- **Open (strong form eps = s/2):** all s for which a non-zero measure exists. g_1(s) < s for s > 4/3.
- For non-integer s it is not known whether there is any non-zero mu (problem N052); if there is none, the statement is empty.

**d = 2:** the range 1 < s < d-1 is empty, nothing is asked. **d = 3:** the range is 1 < s < 2, no integer. So the text together with the sheet settles the first form of the question completely for d = 3 (answer YES, all large R). The strong form stays open for d = 3. **d = 4:** only s = 2 is left.

## Novelty
One web search of today and three of 29 December gave no result on Question 10.4; the known neighbours are [JN19, Proposition 3.3] (F2) and arXiv:2609.32179, which assumes lower growth. The search is short.

## Text for the sheet N055, if the result is accepted (after a blind reconstruction)
Line 38: "the answer to Question 10.4 is yes for all non-integer $s\in(1,3)$ (with $s<d-1$), and, if $d\le11$, also for $3<s<\frac{11}3$ and $4<s<\frac{13}3$." First item of "What remains open": "An exponent above $\frac s2$ for all large $R$, for the integers $s\in(1,d-1)$ and for the non-integer $s>3$ that are not covered above."

## Log
Pacific time, 30 December 2026: 0:51 start; 1:01 all sections derived again, search made; 1:02 report finished. No blind report was opened; the repository was only read. Not checked: the proofs in [Ref] (verified earlier), of which I read Sections 3, 4, 6, 7 and 5.1, 5.2 for the statements used here. Automated reader.
