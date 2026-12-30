Curated by Paata Ivanisvili

# N129, third text of constructor C (Theorem 5 and Theorems 1, 3, 4, Lemmas 2, 3, errata): hostile audit

**VERDICT: VALID WITH FIXES.** Theorem 5 is VALID as printed. One paragraph has to be added in the proof of Theorem 4 (F1, complete text below); the other four points are cosmetic or credit. No gap, no counterexample. Object: EX/n129_C3_audit_version.md, md5 89993c4977e9698914aa4023a967def5. Start: Wednesday 30 December 2026, 06:23 PT; end: 06:42 PT. Automated reader.

## 1. Verdict per claim

| Claim | Verdict |
|---|---|
| **Theorem 5** (constant 9 for all lists, all n, all E, logarithmic mean) | **VALID** |
| Lemma 3 (transition inequality, polynomials, complex points) | VALID (rests on [M], Theorem W, as audited) |
| Theorem 3 (runs of a progression) | VALID |
| Theorem 4 (mixture theorem, improved form) | VALID WITH FIXES (F1: the choice of kappa_0 has to be written) |
| Theorem 1 and its Corollary (small gaps, every base point) | VALID |
| Lemma 2 (few changes of the list) | VALID |
| Section 5 (the canonical functional is not enough) | VALID |
| Errata to texts 1 and 2 | VALID; they agree with the issues of the audit of text 2 |

## 2. Table: step, what I checked, result

| Step | What I checked | Result |
|---|---|---|
| Thm 5, notation: V_0 = 0, V_m < infinity, Claim implies (6.0) | layer cake with Nazarov's lemma; Jensen for theta_+-; one empty side | OK |
| Step 1, near-optimal quadruple | approximation by m+1 different frequencies (uniform integrability of log abs(p_i)); G bounded above; sup G not attained: G(t) >= G(t_k)+eps log(t_k/t); one-sided derivative if h_* jumps; h(a_1) <= h_* ; phi(a_1) < phi(b_0); maximum of phi exists since p is bounded on R; b < a_1, so delta < 1 | OK (F2 cosmetic) |
| Step 2, (6.2), (6.3) | three ranges of x; base point is always an end point; intervals with 0 inside are split | OK |
| Step 3, (6.4) | Re p'(0)/p(0) = -m; extreme frequency at distance >= S/2; g not 0, order m-1; m = 1 included | OK |
| Step 4 (a)-(c) | Hadamard product with symmetric indicator; signs of Im; outer part (no exponential factor, since the limit at -i infinity is not 0); derivative in the lower half plane; zero count N <= n-1+SW/(2 pi) derived again (argument principle, Descartes) | OK |
| Step 5, (6.5) | K_1, K_2, all six integrals recomputed by hand; layer cake with (6.3); both signs | OK (numbers: own program, Section 5) |
| Step 6, (6.6) | M_1 = m mu; partial summation; 3.976, 1.1474 | OK |
| Step 7, (6.7) | F_1+iS maps C_- into Im w > S; pi Y'U(-iY') >= int U; y > S needed and true; convex X, equality on (0,delta) | OK |
| Step 8 | delta <= 1 monotone; T_A, T_L; s >= 8 scaling; case v > log 21 | OK, given (6.8) |
| Lemma 3 (limit eps -> 0, complex points) | [M], Sections 3, 4 read: (3.1) there extends to complex x (both sides entire); A = U(aI+(b))U* is normal for complex a, b; abs(e^{i tr(MA)}) <= e^{eps C}; deg w_eps = sum deg f_j, so exactly k(k-1)/2 zeros escape and contribute factor 1 and 0; D_l/Wr(a) does not depend on the normalisation; Cramer, Cauchy | OK |
| Thm 3 (1), (3.2) | J continuous on the sphere, subharmonic off X(E) (also at infinity), maximum on X(E); s concave because gamma <= pi | OK |
| Thm 3 (2), zero X = 0 of the Wronskian | order sum a_g - k(k-1)/2 (different a_g, P_g(0) not 0); distance of Z(0) = i/gamma from every Z_a is exactly 1/gamma: factor 1, contribution N_0 gamma <= k s_1 n to L; other zeros <= sum deg P_g <= abs(B')-k; sum in (3.1) <= (C s_1 n/rho)^{k-1} by k^j/j! <= e^k; abs(z-a) <= 1.65 rho | OK |
| Thm 3, end | doubling of [C2], D1 with radius 2 rho <= 1/4; order rho, kappa, n_3 | OK |
| Thm 1 (i)(a), moving zeros | cot formula for Y_0 with a general base point; n(s,b) <= N(alpha), n(s,x) <= N(beta) from abs(u+u') <= H-abs(u-u'); three orders of b, x, s; derivative of R at s = x | OK |
| Thm 1 (i)(b), end position | F_T for T = 1^m (both sides of b); d/ds F_T = -Re(Y-Y_pol); kappa' = f(x-s)+f(b-s)-f(x-b) as a double integral of f''; constants 0.2784, 0.0851, 0.1542, 0.4307; passage of s through b is smooth; last line >= 0.42 m_1 | OK |
| Thm 1 (ii), Corollary | Lemma C4 for any b, zero count, (0.1) | OK |
| Lemma 2 | kernel and image of the operator for multisets; iterated Cauchy; N log(en/N) monotone; lower bound beta_0; order rho, eta, n_2 (delta_2 depends on eps, delta_0 only) | OK |
| Thm 4, order of the constants | eps, delta_0 -> s_0 = K_0 (absolute) -> eta (Lemma 2) -> rho, kappa of Theorem 3 with eta eps in place of eps, D1 -> kappa_0 <= eta eps -> kappa_1(q) -> n_0(q_max); hypothesis of Lemma 2 with n' = abs(B_J)+2 kappa_0 n | order possible; F1: write it |
| Errata (1) to text 2 | n = J+s_1+abs(B_J); -0.13*0.99+0.07 = -0.0587 | OK |
| Numbers of Theorem 5, own program (`code_n129_C3_hostile/const9.py`) | Step 5: 1.0219, 1.9912; 1.2377; 1.5726 (exact values, below the printed bounds 1.992, 1.67, 1.782); norm 2.673; Step 6: 3.9755, 1.1474; (6.8): cell bound 2.19136 at s = 2.09, e = 0, against 2.19222; s >= 8: 2.114; Section 5: 1.506059 | OK |
| (6.0) for n = 2,...,5, search for a counterexample (`small_n.py`) | largest Psi_m/m = 1.675, below log(2e) = 1.693 (a coarse grid gives false values above; they disappear on a fine grid) | no counterexample; agrees with the conjecture 2e |

## 3. Issues with complete texts

No issue is fatal, and no statement changes.

**F1 (to be added; proof of Theorem 4).** The only condition on kappa_0 in the text is kappa_0 log(4/delta_0) <= eps. This is not enough: Lemma 2 needs |B_J \ B'| <= eta n', and its hypothesis needs an error <= eta n' for H_{B'}. The missing choice is possible without a circle. *Add before "QED":*
"Choice of the constants. |E_1| >= delta_0/2. Let eta be the number of Lemma 2 for s_0 = K_0, delta_0/2 and eps; it does not depend on kappa_0. Choose first rho and then kappa_0 so small that kappa_0 <= eta eps, kappa_0 log(8/delta_0) <= eps, that the error in [C2], D1, for k <= kappa_0n and S <= K_0n is <= eta eps n, that kappa_0 is at most the number kappa of Theorem 3 for s_1 = K_0, delta_0/2 and eta eps in place of eps, and that [C2], D2, can be used for the list B_J. Since n' = |B_J|+2kappa_0n >= eps n, we get |B_J \ B'| <= eta n', |B'| <= n' and D_E(g;b) <= n'log(4/|E|)+eta n' on H_{B'} in all three cases (G), (F), (P). (If B' has at most one element, D_E(g;b) = 0 on H_{B'}.) At last kappa_1(q) is chosen by D2 for every q, and then n_0, depending on q_max."

**F2 (cosmetic; Theorem 5, Step 1).** The level h_*(t) can jump, so G need not be differentiable. *Add after "h_*(t) its level":* "(h_*(t) = ess sup of h on E^t). As t avg_{E^t}h = int_0^t h_*(u)du, G is continuous and has at every t the left derivative G'(t) = (avg_{E^t}h-h_*(t)+m)/t; at a maximum it is >= 0." *And after "G would be unbounded near 0":* "(if G(t_k) >= sup G-eps and t_k is small, then G increases as t decreases from t_k, so G(t) >= G(t_k)+eps log(t_k/t) for all t < t_k)".

**F3 (cosmetic; Theorem 5, Step 4).** *Add the reference for the product formula:* "(B. Ya. Levin, Lectures on Entire Functions, Lecture 17; there is no exponential factor, because the indicator diagram of p_c is symmetric)".

**F4 (credit; Theorem 5).** *Replace "Before: 316 [Nazarov 1993]; 21 in [C1], Theorem U." by:* "Before: 316 [Nazarov 1993]; for integer frequencies and I a full period Nazarov has the constant 16e/pi < 14, even for the sum of the |c_j|; 21 in [C1], Theorem U. The form with the logarithmic mean over E, for complex exponents and with an unspecified absolute constant, is in O. Friedland, arXiv:2606.24823, Theorem 1.2." (The value for the full period is quoted from memory and from the introduction of arXiv:2607.17505; check it in Nazarov's paper before it is printed.)

**F5 (cosmetic; Theorem 3, (2)).** The multiplicity of the zero X = 0 is exactly sum a_g - k(k-1)/2, because the a_g are different and P_g(0) is not 0. *Write this in place of "N_0 <= sum a_g"*, with the consequence N_0 <= k s_1n/gamma.

## 4. Points that decide the validity (own derivation)

**(1) Theorem 5, the critical base point.** Let Psi(x) = h(x)-avg_Eh-m log((e-x)/|E|) for x <= a_1 = ess inf E. For every such x this is Psi_m of an admissible quadruple, so Psi <= V_m. The optimisation over sublevel sets gives h(a_1) <= avg_Eh+m+eps, so Psi(a_1) <= m+eps. As V_m > m log 9 > m+3eps, the maximum of Psi over (-infinity,a_1] is not at a_1, and it exists, because p is bounded on the real line (different real frequencies). So there is an interior critical point b, and it is an exact maximum of Psi. This gives h'(0) = -m after normalisation, and h(x) <= h(0)+m log(1-x) for x <= 0 without an error. For x > 0 one uses V_m for the base point x (always an end point of the interval that is used). All later information on p comes from these inequalities, the zero count and V_{m-1}.

**(2) The removal.** Re(p'/p)(0) = -m makes |g(0)/p(0)| >= m(1+s^2/4)^{1/2} for one extreme frequency. So one step costs avg_E log(delta|g/p|/m)-(1/2)log(1+s^2/4), and it must cost at least V_m-V_{m-1}. The inequality |g/p| <= |F~| is an equality of real parts and an inequality of imaginary parts, term by term; so complex zeros and zeros on E or on I do no harm (log|F~| is integrable). F~-iS is small at the depth Y = 5 by (6.2), (6.3), and the far zeros are counted by m+Sr/pi. The near zeros are majorised by the case in which all of them coincide: F_1+iS maps the lower half plane into {Im w > S}, and the Poisson majorant of log^+|w|/y vanishes near iS for y > S. This is needed only for y >= a(delta) > S. 

**(3) Lemma 3.** In [M] the integrand is a tensor product of operators A-t_s, A = U(aI+(b))U*. A is normal also for complex a, b, so ||A-t_s|| = max(|a-t_s|,|b-t_s|). Reality is used in [M] only for |e^{i tr(MA)}| = 1, and here this number is <= e^{C eps}. The Wronskian of V_eps has degree sum deg f_j, the one of V has k(k-1)/2 less; the superfluous zeros escape and contribute max(1,|b-t|/|a-t|) -> 1 and 1/m_s -> 0.

**(4) Theorem 3, the zero X = 0.** In the variable Z = (X-1)/(i gamma) it is the point i/gamma, and |Z_a-i/gamma| = |X_a|/gamma = 1/gamma for all real a. So its factor in the product of (3.1) is 1, whatever its multiplicity N_0 is; it enters only L, with N_0/m_s = N_0 gamma <= k s_1n. This costs k log(C s_1n/rho), which is o(n) for k <= kappa n/log n. The count of the other zeros, <= |B'|-k, gives the constant 4 without loss.

## 5. Attempts to refute (`code_n129_C3_hostile/`, numerical, no proofs)

- `const9.py`: all numbers of Steps 5, 6 and (6.8) recomputed. The largest value in (6.8) is 2.19136 (cell bound, s = 2.09, e = 0) against log 9-0.005 = 2.19222; the exact integral T has a maximum of about 2.181, so there is more room than the table shows. For s >= 8: 2.114.
- `small_n.py`: search for a quadruple with a large Psi_m/m, m = 1,...,4, with the best set E: at most 1.675 < log(2e) = 1.693 < log 9 = 2.197. (On a coarse grid one sees values up to 5.7; they come from grid points next to zeros and disappear on a fine grid.)
- `major.py`, `major_fine.py`: (6.7) for random zeros and the worst set E: the negative part goes to 0 with the grid step (-6e-4, -3e-4, -4e-5); Step 4: |F~(x-0.05i)| against max|g/p|; Lemma 3 for 3000 random spaces of polynomials with complex a, b: largest ratio 1.0000 (equality occurs); Theorem 1(i): minimum 0.034 > 0 in 4000 cases.
- Degenerate cases: n = 1 (|p| constant), n = 2 (V_0 = 0, g is one exponential), one of the sets E n I_+- empty, zeros of p at the end points of E, M_1 = 0, B' empty, k = 1 in Theorem 3, gamma -> 0: nothing breaks.

## 6. Question, novelty, not checked

**The question (sheet N129).** It asks for the best constant A_n in sup_I|p| <= (A|I|/|E|)^{n-1}sup_E|p| and whether 4 is the limit. Theorem 5 gives A_n^meas <= 9 for all n and all lists of REAL frequencies; before, the project had 21. Whether 4 is right for measurable sets stays open. The inequality (*) of the source has also complex frequencies, with the factor e^{|I|max|Im lambda|}; Theorem 5 does not treat them. Theorem 4 enlarges the class of lists with 4^{1+o(1)}, for a fixed ratio |E|/|I|.

**Novelty.** A short search found no constant between 4 and 14 for measurable sets and general lists; see F4 for the two items to be cited.

**Not checked:** the list of cases "by other methods" in Section 7 (quoted from other lines), the remarks (2) and (3) after Theorem 5 (5.9, 6.3, (V')), and the numerical claims of Section 5 on 'progw2.py'. The statements of [C2] that are used (B, C1, C2, C4, D0-D2) and Theorem W of [M] were read, but not audited again.

## 7. Log

06:23 start; Theorem 5 and its numbers until 06:29; Lemma 3, Theorem 3, Theorems 1, 4, Lemma 2 saved before 06:29; numerical tests until 06:42; 06:42 PT final text.
