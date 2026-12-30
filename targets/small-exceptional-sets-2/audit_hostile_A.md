Curated by Paata Ivanisvili

# Hostile audit of N234, Theorem P and Corollary P (power rate x^{1/21})

Text audited: EX/n234_P_audit_version.md, md5 555644e2e06e909dec54ec42def3a648 (checked).
Started: Wednesday 30 December 2026, 09:04 PT; finished: Wednesday 30 December 2026, 09:30 PT. Role: hostile auditor. No blind reconstruction and no other report on Theorem P was read.
Inputs read: [OLD] = targets/small-exceptional-sets/constructor_A.md (md5 5f74b4980ed176cd2f65898b7b61f081, the audited version); N133: targets/zygmund-exponent-7/constructor_A.md (md5 4e0b47828af73574977476dee73b75b1), its Part III and errata; the final papers paper/zygmund-exponent-one and paper/small-exceptional-sets; the sheet N234.
Programs: folder n234_P_audit_hostile_code/ (check_parameters.py, check_parameters_variant.py, extremal_examples.py, outputs).

## 0. Verdict: VALID (no gap found, no step has to be changed)

| claim | verdict |
|---|---|
| Lemma A (Taylor polynomials), Lemma B (Remez inequality for a thin set) | VALID |
| Lemmas 1-2 (regular / not regular points) | VALID |
| Lemmas 3-4 (free points, at most m_0 relevant parts) | VALID |
| Lemma 5 (a critical step with M_b >= Y_0 loses only the factor 1-2eps) | VALID |
| Lemma 6 (early stage in one shot) | VALID (its conclusion also has an elementary proof with a worse power, see Point B) |
| Proposition 7 (lambda_0 < beta n) | VALID |
| Lemma 8, end of the proof, Theorem P | VALID (even with e^{4 beta n}) |
| Corollary P | VALID |
| quotations of N133, [OLD], Nazarov 1993, Halasz 1983 | correct; the final paper of N133 has other forms, see F2 |
| remarks in Section 4 and Section 7 of the text | TO BE FIXED (F1): Theorem P gives more than they say (Addition 1) |

## 1. Table: step - what I checked - result

(Every line was re-derived; two passes. The decisive derivations are in Section 3.)

| step | what I checked | result |
|---|---|---|
| 3.0 parameters, (0.0) | all orders in L, l_0 recomputed: sigma_0, kap ~ 1/L, H ~ L^2, r ~ L^-2, C_4 ~ l_0, N_0, D ~ L l_0, m_0 ~ L^2 l_0, n_0 ~ Q^2 L^6 l_0^4 | ok |
| [OLD] P0-P4, P6 with the new q, K, rho | which constants enter there: q >= 4, 1+C_6/(q-3) <= e^{kap/16}, K >= 2H(C_2+1)^2/r, rho <= 1/8, x <= rho | ok |
| Lemma A | Poisson majorant, Cauchy estimates | ok |
| Lemma B | cells, V + [-h,h] in S' + [-3h,3h], hypotheses of the N133 lemma | ok |
| Lemmas 1, 2 | all cases (l = 2, 3, >= 4; b < 2; |tau| > del_b; t+tau outside [0,1]) | ok |
| Lemma 3 | (a) constants 0.95/0.02, (b) degree count, (c) orders L^{1+4-14+8} = L^-1 | ok |
| Lemma 4 | tail integral, multiplicity 2, (2A)^{q_v}, #Rel <= 500 C_0 D/sigma_0 | ok |
| Lemma 5 | kernel tail, m = (m_0+1)N, m log(A/eps) <= kap M/2, covering | ok |
| Lemma 6 | transfer M -> M', M_{j_*} may be 1, m v_2 <= 2/Q | ok |
| Prop. 7 | three cases for a, (H) at every bad step, H_b <= y_b/4 | ok |
| Lemma 8, end | orders, (n2)-(n4), Halasz | ok |
| Corollary P | monotonicity of x(beta), solving for beta | ok |

*Attack point 1 (is there room for every "Q is large"; does n >= C beta^{-8} suffice).* I wrote out every inequality of Sections 3.0-3.7 (about 60, with explicit constants from my own derivation; C_10 = 101, C_11 = 14, C_12 = 202, C_7 = 1.42) and tested them simultaneously for L = 1/beta from 2 to 10^1000, for M from Y_0 to 10^300 Y_0 and for y at both ends of [sigma_0M/2, DM].
Program `n234_P_audit_hostile_code/check_parameters.py`, output next to it. Result: for each choice of the unknown constants C_6, C_8, C_9 (10 ... 10^12) one fixed Q (10^43 ... 10^56) satisfies all of them for all L, with n = Q^4 L^8. The last inequality to become true is the one of Lemma 6(3) (Theorem B, factor log^17); all others have much room. So the order "absolute constants C_1..C_12, then Q" is consistent, and no exponent of L or l_0 is wrong.

*Order of the constants (consistent).* A (Nazarov) -> C_0, C_1, C_2, C_6 -> for given beta: r, sigma_0, kap, H, C_4, N_0, D, eps, m_0 (none of them depends on q or Q) -> C_7 (Lemma A) -> C_10 (Lemma 1), C_11 (Lemma 2), C_12 (Lemma 5); C_8, C_9 (N133) -> Q (absolute, last) -> q, K, Y_0, n_0, Y_1, M', v_1, rho, v_2, x(beta) -> c = Q^{-9}, C = C(Q). C_10, C_11, C_12 are absolute, because "q is large" is used in their proofs only as an inequality for q.

*Attack point 2 (uniformity in the frequencies).* The frequencies enter only through numbers of frequencies in the bands 2w_j < |omega - omega_0| < w_{j+2} (z_j, sum z_j <= 2n) and through the fixed lattice partition 2v xi in 3.3. No gap, no size, no bound for the number J of scales is used; J depends on f, but only bad steps cost something, and good steps cost sum 2e^{-y_i/2} <= 1 because y_i >= max(C_4, sigma_0 k) for the k-th good step.

*Attack point 3 (measurable G).* G enters at three places: |I minus G| >= 3/4 in the a priori bound (4A(1+|t|))^n; {f > 1} in Omega has measure <= rho (lambda_J = 0); at the end Y_J is contained in G. No structure is used. All sets to which Nazarov's lemma, Vitali's lemma or the maximal theorem are applied are defined by continuous functions, so they are measurable.

*Attack point 4 (number of critical steps, total loss).* At most 1+N_0 critical steps, N_0 = 16C_2C_4/beta; those before a are covered by Lemma 6 together (loss v_2/6 once), the others lose (1-2eps)^{1+N_0} >= 3/4 together. No product of 1/beta many powers of beta occurs; this is the difference to the first proof.

*Attack point 5 (the step where the measure decreases).* Lemma 5: the intervals I_t have centre t in Y and a finite subfamily has multiplicity <= 2, so the bad part is <= 2eps|U| and |U| >= |Y_c|. Lemma 6: Vitali, factor v_2/6. Y' may leave [r',1-r'] by eta only, and (1+N_0)eta <= r/2.

*Attack point 6 (passage to B_inf).* x(beta) is continuous and increasing in beta on (0,1/2], x(beta) -> 0; for x <= x(1/2) the beta with x(beta) = x satisfies beta >= x^{1/21}, so log(e/beta) <= log(e/x) and beta <= C x^{1/21}log^{2/3}(e/x). For this fixed beta the theorem holds for all n >= C beta^{-8}, so the upper limit is <= 5 beta. For x(1/2) <= x <= 1/2 Nazarov's lemma gives B_inf <= log(2A). Correct.

## 2. Issues (fatal / to be fixed / cosmetic) with complete text of each fix

**Fatal: none. Mathematical errors: none.** No step of the proof has to be changed.

**To be fixed (text outside the proof).**
F1. Section 4, third bullet ("For all n at once ... remains the right order up to the factor (log log)^2; Theorem P needs n >= C beta^{-8}") and the last sentence in brackets of Section 7 (1) undersell the theorem: Theorem P removes this factor. Replace by Addition 1 below.
F2. Citations of N133. The inputs are quoted from the constructor's files (correctly). The final paper `paper/zygmund-exponent-one` has other forms: Theorem 1.4 has log^{14}(en) in place of log^{17}(en) (so (1.1) holds with 14; nothing else changes), and the linear Remez lemma is Proposition 4.3: the bound has the same order, C(log(em) + Lam + m v Lam^2/kap_0), but the hypothesis is different (the exceptional set is a union of cells, v <= 1/2, a slightly smaller cell length). If the paper is cited, Lemma B has to read as follows.
 *Lemma B'.* Let g in E*_m, m >= 1, J a bounded closed interval, 0 < kap_0 <= 1/4, 0 < h <= kap_0|J|/32, S' in J, |g| <= 1 on J minus S', |S' + [-3h,3h]| <= v|J|, v <= 1/2, Lam = log(|J|/h). Then log|g(t)| <= C_8(log(em) + Lam + m v Lam^2/kap_0) for t in J with dist(t, bd J) >= kap_0|J|.
 *Proof.* Cut J into closed intervals of equal length h' in [h,2h) and let B be the union of those that meet S'. Then |g| <= 1 on J minus B, |B| <= |S' + [-2h,2h]| <= v|J| and h' <= kap_0|J|/16. Proposition 4.3 with beta = h' gives the claim, since ceil(log_2(|J|/h')) <= 3 Lam. #
 (Lam >= log 128, so the last step is clear.) The two uses satisfy these hypotheses: Lemma 3: h/|J| <= D e^{-11q/4}, v <= C/Q; Lemma 8: h/|J| <= e^{-3q}, kap_0 = r/2, v <= CL^2 rho.

**Cosmetic.** K1. The letter Q is the large constant, Q_j a difference of filtered sums, and Q the ratio of scales in the final paper on the first theorem; eta is used in (0.1) and again in 3.4; eps is used in (0.0) before it is defined. K2. In Lemma 1 (1) say that for l = 2, 3 the factor e^l <= e^3 goes into C_10. K3. In Lemma 8 say "add exponentials so that the dimension is n". K4. "c = 1/21 up to a power of the logarithm" on page 1 means: every c < 1/21.
K5. If the proof is attached to the final paper `paper/small-exceptional-sets`, its filters can be used: there the ratio of the scales has only the lower bound 128/kappa and K has only a lower bound, so ratio e^q, K = e^{2q} are allowed; its growth condition with 2^i implies the one with e^i; Halasz's theorem can be replaced by its Lemma 2.1 with r = beta^2/(8C_*^2). Its constant Gamma is smaller than C_4; then the sum over the good steps in Proposition 7 has to be replaced by the bookkeeping of that paper (every active step lowers the level by kap M_i): H_b <= Y_1 + kap S_b <= y_b/16 + y_b/8 < y_b/4 for b >= b_1.

### Auditor's additions (consequences that the text missed; full proofs; they need one more reader)

**Addition 1 (all n at once; the factor (log log)^2 of the sheet is not needed).** *There is an absolute constant C' such that for all n >= 1, all n-term sums P, all 0 < x <= 1/10 and all measurable E in I with |E| <= x:*  sup_I|P| <= exp{C' n/log(1/x)} sup_{I minus E}|P|. *By formula (1.6) of paper/small-exceptional-sets this order is optimal (B(x) >= c/log(1/x) is necessary for an inequality without error term).*
Proof. Let c <= 1 <= C be the constants of Theorem P and c_1 the constant of Proposition 8.2 of that paper (for n <= c_1x^{-1/3} the exponent 144 n/log(1/x) is possible; I re-derived it: powers P^k, Nikolskii, log binom(n+K-1,K) <= 2 sqrt(nK)). Let M_0 = sup_{0<x<=1} x^{1/8} log^{14}(e x^{-1/24}) (finite), K = max{1, (C/c_1)^{1/8}, (M_0/c)^{1/21}}.
 (i) n <= c_1x^{-1/3}: Proposition 8.2. (ii) n > c_1x^{-1/3} and beta := K x^{1/24} <= 1/2: then C beta^{-8} = C K^{-8} x^{-1/3} <= c_1x^{-1/3} < n, and since beta >= x^{1/24}, c beta^{21} log^{-14}(e/beta) >= c K^{21} x^{7/8} log^{-14}(e x^{-1/24}) >= x c K^{21}/M_0 >= x >= |E|. So Theorem P gives the exponent 5K x^{1/24} n <= 45 K n/log(1/x), because x^{1/24} log(1/x) <= 24/e.
 (iii) K x^{1/24} > 1/2: then log(1/x) < 24 log(2K), and Nazarov's lemma gives sup_I|P| <= (2A)^n sup <= exp{24 log(2K) log(2A) n/log(1/x)} sup. #
The proof of Theorem 1.3 of that paper (L^q norms) works with psi(x) = 1/log(1/x) in place of (log log(1/x))^2/log(1/x): it uses only sqrt x <= C psi(x), psi(2x) <= 2 psi(x) for x <= 1/4, and psi(x)n >= c_q if (2A)^{qn} > x^{-1/2}; all three hold. So the exponent C_q n/log(1/x) is possible for every q in (0,infinity).

**Addition 2 (range of n).** *In Theorem P the condition n >= C beta^{-8} can be replaced by n >= C'' beta^{-1} log(e/beta) (with a smaller c).*
Proof. Let C'' beta^{-1} log(e/beta) <= n < C beta^{-8}. Then n^2|G| <= C^2 c beta^5 <= 2/pi^2 if c is small. The inequality sup_I|f| <= (pi n/2)||f||_{L^2(I)} (Erdelyi 2017, Theorem 2.1.3; quoted on the sheet, item (iv)) gives sup_I|f|^2 <= (pi n/2)^2(|G| sup_I|f|^2 + sup_{I minus G}|f|^2), so sup_I|f| <= (pi n/sqrt 2) sup_{I minus G}|f| <= e^{5 beta n} sup_{I minus G}|f|, if C'' is large. #
The condition n >= c/beta is necessary (n almost independent exponentials: quotient >= 2 with |E| <= 5e^{-n/8}). So the size condition on n in Theorem P is no weakness.
*Form without any condition on n:* for all n >= 1, 0 < x <= 1/2 and |E| <= x:  sup_I|P| <= C n exp{C x^{1/21} log^{2/3}(e/x) n} sup_{I minus E}|P|. [If n^2x <= 2/pi^2, the factor pi n/sqrt 2 suffices. Otherwise let c beta^{21}log^{-14}(e/beta) = x; then C beta^{-8} <= C'x^{-8/21} <= (sqrt 2/pi)x^{-1/2} < n for small x, and Theorem P applies. For x >= x_2 use Nazarov's lemma.]

**Addition 3 (L^q norms).** For 0 < q < infinity, |E| <= x with 2x <= c beta^{21}log^{-14}(e/beta) and n as in Theorem P: ||P||_{L^q(I)} <= 2^{1/q} e^{5 beta n} ||P||_{L^q(I minus E)}. So the bound of Corollary P holds for the L^q norms, with x replaced by 2x and a constant independent of q.
Proof. Let m be the norm over I minus E (m = 0 is trivial) and E' = {t in I minus E : |P| > x^{-1/q}m}; |E'| <= x by Chebyshev. Theorem P for E and E' together gives sup_I|P| <= e^{5 beta n}x^{-1/q}m, and int_I|P|^q <= m^q + x sup_I|P|^q <= 2e^{5 beta q n}m^q. #

**Addition 4 (optional: exponent 1/17 instead of 1/21).** *The factor Lam in the trace bound of the linear Remez lemma is not needed* (entry E7 of `targets/zygmund-exponent-7/constructor_A_errata.md`; re-derived here). Lemma 3*: under the hypotheses of Lemma 3 of Part III, kappa <= 1/8,  log|P(y)| <= C(1 + q v/kappa)Lam + C log(eq) if dist(y, bd I) >= 2 kappa|I|.
Proof. I = [0,1]. For v >= kappa/16 use (TN) as before. Let v < kappa/16, V' = V + [-w/2,w/2], l_0 = 1-kappa, K_a the reproducing kernel of V_q in L^2(a,a+l_0). As f -> f(.+a) maps V_q onto itself, K_a(y,y) = K_0(y-a,y-a), and int_0^{l_0}K_0(t,t)dt = q. So int_0^kappa int_{V' cap (a,a+l_0)} K_a(y,y)dy da <= q|V'| <= qv.
The a in [0,kappa-w] with a and a+l_0 not in V + [-w,w] form a set of measure >= kappa - kappa/8 - 2v >= 3kappa/4; so for one of them the trace int_{V' cap (a,b)}K_a(y,y)dy, b = a+l_0 <= 1-w, is <= (4/3)qv/kappa. Steps (2)-(5) of the old proof remain unchanged (m_1 <= 6qv/kappa). #
With kap_0 = 1/8 in Lemma 3 and kap_0 = r/4 in Lemma 8 one can take v_1 = Q^{-2}L^{-10}l_0^{-6}, rho = Q^{-3}L^{-10}l_0^{-6}, x(beta) = Q^{-8}L^{-17}l_0^{-11}, everything else unchanged: Lemma 3(c) needs D v q small against 1/L, v = C(D/sigma_0)^2v_1, and D v q L = C/Q; Lemma 8 needs n v q/r small against n/L, v = CL^2rho, and it is C Q^{-2}nL^{-2}l_0^{-3}. All other places use only rho/v_1 = 1/Q, v < 1/2 and x < v_2rho/8. Result: B_inf(x) <= C x^{1/17} log^{11/17}(e/x).
(Parameters tested: `check_parameters_variant.py`.) No constant chasing is intended; the integrator may ignore this.

## 3. The points that decide the validity, own derivation

Notation of the text. w = w_b, M = M_b, S = {t in Omega : u_{b+1} > lambda_{b+1}}, |S| <= rho, y = ell - lambda_{b+1}.

**Point A: why a critical step with M >= Y_0 keeps the part 1-2eps (Lemmas 3-5).** Everything rests on the two-sided relation (M): sigma_0M/2 <= y <= DM.
(A1) *Points.* By (G) and n <= DMe^b, every t either has growth u_{b+1}(t+tau) <= ell + CDM max(1,|tau|/del_*)^{1/4} on the whole line, or, for some l >= 2, P_{b-l} exceeds e^{ell+4DMe^l} near t; then P_{b-l} is a polynomial of degree < N ~ DMe^l/q on [t +- del_l] up to 2e^{ell}, and as (log(A/eps)) N <= DMe^l/2 (this needs only q >= C l_0), u_{b+1} > ell on 1-eps of this interval. So the exceptional points are harmless in Lemma 5, and in Lemma 3 they lie in {maximal function of 1_S >= 1-eps}.
(A2) *P_{b+1} is small at most points.* Let u be a point of growth type with |S cap [u +- 4del_2]| <= v_1del_2 (all u outside a set of measure C rho/v_1 = C/Q). On [u +- 2del_2] P_{b+1} is, up to e^{ell-y}, a function g with at most 26DM terms, because C_0 z_{b-i} <= y + DMe^i. By the mean value inequality with radius R = y/(50 w_{b+2}) the set S' = {u_{b+1} > ell - 0.95y} is "solid": |S' + [-R,R]| <= C(D/sigma_0)^2 v_1 del_2.
 So the linear Remez lemma applies with Lam <= 3q and loses C(q + DM v q^2), v = C(D/sigma_0)^2v_1. Orders: q/y <= C/Q because Y_0 = Q^2L^5l_0^3; D v q^2 = (L l_0)(L^4l_0^2 v_1)(Q^2L^8l_0^6) = Q^{-1}L^{-1} for v_1 = Q^{-3}L^{-14}l_0^{-9}. Both are small against y/M >= cL^{-1}. This fixes the exponent 14 of rho = v_1/Q.
(A3) *Few parts matter.* The part R_v (v not 0) with frequencies in an interval of length ~ xi = e^{-q/2}w is <= e^{ell-0.8y} at the points of (A2), a set of measure >= 3/4, because its kernel is negligible beyond del_2. So |R_v| <= e^{ell-0.8y+C_0q_v} on [0,1], and only the v with C_0q_v > 0.2y can matter; they need frequencies in w_{b-2}..w_{b+2}, and there are only 25DM of these. Number of v: <= C D/sigma_0 = m_0 ~ L^2l_0. No gap condition is used: the partition is the fixed lattice 2v xi, each frequency is in at most two parts.
(A4) *Few terms.* On [t +- Delta], Delta = e^{q/8}M/w, each R_v is e^{2iv xi tau} times a polynomial of degree < N ~ DM/q (its growth is CDM on the longer interval e^{q/4}M/w, and xi e^{q/4}M/w <= M). So P_{b+1} = g + O(e^{ell-y/2}), g with m = (m_0+1)N terms, and m log(A/eps) ~ L^2l_0 (L l_0/q) l_0 M = Q^{-1}L^{-1}M << kap M. This fixes q = QL^4l_0^3. The kernel of the filter from b+1 to b is negligible beyond Delta, so sup|g| >= e^{ell}/8 there, and Nazarov's lemma for g gives u_{b+1} > ell - kap M on 1-eps of [t +- Delta]. y/2 >= sigma_0M/4 = 2kap M, so the error is smaller than the level. The covering gives 1-2eps. The numbers of frequencies, not their positions, enter; G does not enter at all.

**Point B: the early stage (Lemma 6).** All bad steps b > j_* with M_b < Y_0 have S_b <= y_b/sigma_0 <= C_4M_b/sigma_0 < n_0, so they lie before b_1. Up to a at most S_a <= 2n_0 frequencies are met, all Theta_i <= mu + 2C_0n_0, and M_{j_*} <= 2n_0. Hence on an interval J_t of half length e^{3q/4}M'/w around a point t with u_{j_*}(t) > mu, P_a has at most 2M' terms up to e^{mu-DM'}, and it is >= e^{mu}/4 somewhere in the middle fifth, since e^{q/16} beats every power of QL (M_{j_*} = 1 is allowed).
If {u_a > mu - Y_1} had density < v_2 = 1/(QM') in J_t, the local theorem of N133 would give Y_1 <= C log^17(eM') + C <= CL log^17(eQ), against Y_1 = QL. So one gets a set of measure v_2 rho/6 ~ L^{-7-14}.
*This step does not depend on the deep part of N133.* Elementary replacement: let g in E*_m, |g| <= 1 on J minus S', |S'| <= v|J|, v <= c/m^2. For x in J and [x +- d] in J: |g(x)|^2 <= (11m/d) int_{x-d}^{x+d}|g|^2 (Lemma 4.2(a) of the N133 paper; Borwein-Erdelyi). With |J| = 1, A(s) = sup_{[centre +- s]}|g|, d = 2/(5m), s_i = 1/10 + id, i <= m: A(s_i)^2 <= 22m + (55/2)m^2v A(s_{i+1})^2 <= 22m + (2A)^{-2}A(s_{i+1})^2, if c is small.
Iterating m times and using A(1/2) <= (2A)^{m} gives sup over the middle fifth <= 5 sqrt m. So with v_2 = c/M'^2 the lemma holds with loss C log M' << Y_1, and the whole proof gives x(beta) ~ beta^{28}, i.e. still a power rate (1/28). Theorem B improves 28 to 21 only. The linear Remez lemma, however, is indispensable (Lemma 3 and Lemma 8).

**Point C: bookkeeping.** Bad steps in the path: b >= b_1, or b = a = b_1-1 with M_a >= Y_0. For b >= b_1: C_4M_b >= y_b >= sigma_0S_b >= C_4Y_0. (M) holds: y = y_{b+1} - H_b, H_b <= y_b/4 (three parts: Y_1 <= y_b/16 because y_b >= C_4Y_0; kap S_b <= y_b/8; good steps <= 1), y_{b+1} >= sigma_0S_{b+1} >= sigma_0M_b ([OLD], Lemma 5(i), re-derived: maximal theorem for the measure sum M_i delta_{lambda_{i+1}}, exceptional set of levels <= 2 sigma_0C_2n = beta n/16), y_{b+1} <= (C_4+1)M_b.
Good steps lose no measure. At most 1+N_0 steps lose the factor 1-2eps each, eps = 1/(8(N_0+2)): total >= 3/4. The interval shrinks by (1+N_0)C_2e^{-5q/4} only. So |{|f| > 1}| >= v_2rho/8 = Q^{-8}L^{-21}l_0^{-14}/8 > x(beta). The number J of scales (which depends on the spread of the frequencies) never enters.

## 4. Tests against known extremal examples

(a) *Chebyshev (one cluster).* All frequencies k eps: then J = 0, P_0 = f, lambda_0 = 0; the only loss of the proof is at the ends of I (Halasz with r ~ beta^2, exponent beta n/2). The example needs |E| = x with 2 sqrt x n; for x <= c beta^{21} this is far below 5 beta n. No contradiction: 2 sqrt x <= C x^{1/21}.
(b) *Almost independent exponentials* sum e^{2 pi i N^k t}: quotient >= 2 with |E| <= 5e^{-n/8}. Theorem P claims quotient <= e^{5 beta n}, which is >= 2 as soon as n >= 1/(7 beta). So n >= c/beta is necessary in the theorem and n >= C beta^{-8} is on the safe side; without a condition on n the statement would be false. (This is the only family that comes near to the statement.)
(c) *Peaky functions* ((1+cos wt)/2)^M: at the density rho they have size about -rho^2M only, so y <= C rho M; hypothesis (M) of Lemma 5 fails, as the text says, and indeed the conclusion of Lemma 5 is false for them (P_b is constant ~ M^{-1/2}, while u_{b+1} > ell - kap M only on a set of density ~ sqrt kap). In the proof such steps never occur as critical steps of large size, because (M) comes from y_{b+1} >= sigma_0S_{b+1}, not from the function.
(d) *Several scales, Cantor and quadratic frequencies.* In the limit of independent scales one can work on a torus.
 - Cantor type, frequencies sum eps_iN_i (eps_i = 0,1; N_i growing fast), n = 2^d: f = f(theta_1,..,theta_d) is affine in each e^{i theta_i}. log||a+bz|| is subharmonic, so its mean over |z| = 1 is >= log max(||a||,||b||) >= log(||a+bz||_{L^2}/sqrt 2); after d steps int log|f| >= log||f||_2 - (d/2)log 2, while sup|f| <= 2^{d/2}||f||_2. If |f| <= s off a set of measure x, then int log|f| <= (1-x)log s + x log sup|f|; hence sup|f|/s <= 2^{d/(1-x)} = n^{1/(1-x)}. So these sums contribute 0 to B_inf.
 - Sums over S scales, F = sum_s p_s(theta_s), n = sum n_s: there is a point theta* with |F(theta*)| <= 1 at which all S one-dimensional sections of E have measure <= 4Sx. Then p_s - p_s(theta*_s) + F(theta*) is an (n_s+1)-term sum, bounded by 1 off a set of measure 4Sx. So log sup|F| <= max_s B(4Sx)(n_s+1) + log(3S): the gains of different scales do not add, and nothing worse than the one-scale rate comes out.
 - Quadratic frequencies 2 pi k^2: P has the period 1 = |I|, and Nazarov's theorem on the circle gives even the linear rate e^{A(n-1)x} sqrt n. For other multiples of k^2 see the table.
(e) *Numerical search* (`n234_P_audit_hostile_code/extremal_examples.py`): for given frequencies alternate between the best P for fixed E (Lawson iteration) and the best E for fixed P; |E| = x arbitrary measurable on a grid of 6000 points; several starts. Entries: log(quotient found)/(n-1), n = 16 (local maxima, so only lower bounds).

| x | 0.2 | 0.1 | 0.05 | 0.02 | 0.01 |
|---|---|---|---|---|---|
| polynomials (search) | 0.916 | 0.609 | 0.409 | 0.238 | 0.154 |
| exact value log T_15((1+x)/(1-x))/15 | 0.916 | 0.609 | 0.409 | 0.239 | 0.155 |
| quadratic k^2 | 0.166 | 0.119 | 0.100 | 0.087 | 0.068 |
| quadratic 5k^2 | 0.064 | 0.061 | 0.057 | 0.055 | 0.037 |
| Cantor base 3, step 1 / step 7 | 0.798 / 0.074 | 0.533 / 0.062 | 0.358 / 0.049 | 0.207 / 0.045 | 0.133 / 0.012 |
| Cantor base 4, step 1 / step 7 | 0.363 / 0.082 | 0.236 / 0.053 | 0.218 / 0.032 | 0.139 / 0.028 | 0.088 / 0.024 |
| geometric 1.5^k | 0.419 | 0.275 | 0.187 | 0.118 | 0.090 |
| L(x) = log((1+sqrt x)/(1-sqrt x)) | 0.962 | 0.655 | 0.455 | 0.285 | 0.201 |

No family exceeds the polynomials. This is no proof of anything, but there is no sign of a contradiction to a power rate (nor to the order sqrt x).


## 5. Does it answer the question of the sheet; novelty and credit

(1) *The question.* The sheet says: "It is not even known whether B_inf(x) = O(x^c) for some c > 0." With the definition of the sheet (upper limit as n -> infinity of (1/n) log of the largest quotient, |E| <= x, all real frequencies, all measurable E) Theorem P answers this: yes, for every c < 1/21, more precisely B_inf(x) <= C x^{1/21}log^{2/3}(e/x), 0 < x <= 1/2. Quadratic and Cantor type frequencies and general measurable sets are included; nothing is assumed about gaps, size or number of clusters of the frequencies.
*What stays open:* (a) B_inf(x) = O(sqrt x)? The gap between 2 sqrt x and x^{1/21} is large, and 1/21 has no intrinsic meaning. (b) A linear rate at the centre for fixed |X| and n -> infinity; it would give x^{1/3}. (c) Complex exponents: the proof uses real frequencies in the mean value inequality and in the filters. (d) The constant A in Nazarov's lemma (N129). For all n at once without error term nothing stays open except the constant, if Addition 1 is confirmed: the order is 1/log(1/x).

(2) *Novelty and credit* (web search and arXiv, 30 December 2026; terms: Turan-Nazarov, Remez, exponential sums, real frequencies, small exceptional set, power of the measure). Found: arXiv 2606.24823 (constant (C|I|/|E|)^{m-1}, no gain for small exceptional sets), arXiv 2607.10501 (one interval beyond the end point, e^{O(k sqrt delta)}), arXiv 2607.17505 (integer frequencies, Hausdorff content), Borwein-Erdelyi 2000 (real exponents), Nazarov 2000 (circle, integer frequencies). None has a power rate for all measurable sets and all real frequencies.
So: new as far as I can tell. The question and the lemma for measurable sets are Nazarov's, the end point estimate is Halasz's; the framework (filters around one frequency, levels, choice of mu) is that of the first proof of N234, the two local tools (linear Remez lemma, local theorem) are from N133. New in the present text: large critical steps lose almost no measure (few relevant parts, each a short polynomial times an exponential), and the treatment of the early stage in one shot.

*Not checked here:* the proofs of Nazarov's Theorem 1.5, of Halasz's Theorem 1 and of the local theorem of N133 (they count as known). Re-derived here: [OLD] P0-P4, P6, end of P8, and Lemmas 1-3 of Part III of N133 (Nikolskii, two-sided extension, linear Remez lemma) completely.


## 6. Proposed sentences for the sheet N234

### Block I (uses only Theorem P; can go on the sheet now)

(I.1) First page, "Our progress". Replace "If a term $o(n)$ is admitted, the best order of $B$ remains open; it lies between $2\sqrt x$ and this function." by
```latex
If a term $o(n)$ is admitted, as in the question, then a power of $x$ is possible: one can take $B(x)=C\,x^{1/21}\log^{2/3}\frac ex$ for $x\le\frac12$ (29~December 2026). The best order of $B$ in this case remains open; it is at least $2\sqrt x$.
```
(I.2) After the outline of the proof of the theorem ("Checks", "Known and new") insert
```latex
\subsection*{A power rate}
For $0<x<1$ let $B_\infty(x)$ be the upper limit, as $n\to\infty$, of $\frac1n$ times the logarithm of the largest possible quotient $\sup_I|P|/\sup_{I\setminus E}|P|$ with $|E|\le x$.
\begin{theorem*}
There are absolute constants $c,C>0$ such that
\[
\sup_I|P|\ \le\ e^{5\beta n}\,\sup_{I\setminus E}|P|
\]
for all $0<\beta\le\frac12$, all $n\ge C\beta^{-8}$, all $P(t)=\sum_{k=1}^nc_ke^{i\rho_kt}$ with $c_k\in\C$ and $\rho_k\in\R$, and all measurable $E\subset I$ with $|E|\le c\,\beta^{21}\log^{-14}\frac e\beta$. Consequently
\[
\log\frac{1+\sqrt x}{1-\sqrt x}\ \le\ B_\infty(x)\ \le\ C\,x^{1/21}\log^{2/3}\frac ex\qquad\Bigl(0<x\le\frac12\Bigr).
\]
\end{theorem*}
\noindent So $B_\infty(x)=O(x^c)$ for every $c<\frac1{21}$. There is no condition on the frequencies or on the structure of $E$; quadratic and Cantor-type sets of frequencies are included. Some condition $n\ge c/\beta$ is necessary, by the second lower bound in Section~\ref{sec:prev}.

\noindent\emph{Idea of the proof.} The filters around one frequency, the levels $\lambda_j$ and the choice of $\mu$ are those of the first theorem, with a much larger ratio of consecutive scales. The measure of the level sets is no longer lost at every critical step. A critical step with $M_j\ge C\beta^{-5}\log^3\frac e\beta$ costs only a factor $1-O(\beta/\log\frac e\beta)$, so all these steps together cost a constant factor:
at most points the parts of $P_{j+1}$ with frequencies in short intervals are small (this uses the linear Remez inequality of problem N133), so by Nazarov's theorem a part that matters somewhere has many frequencies, and there are at most $C\beta^{-2}\log\frac e\beta$ of them; near a given point each part is a polynomial of low degree times an exponential, and Nazarov's theorem for these few terms shows that $|P_{j+1}|$ is large on almost the whole neighbourhood.
The critical steps of smaller size lie in an initial stage with at most $C\beta^{-7}\log^5\frac e\beta$ frequencies; there the local inequality of problem N133 (\texttt{paper/zygmund-exponent-one}, Theorem~1.4) is applied once. The exponent $\frac1{21}$ is not optimized.
```
(I.3) "Best known results now". Replace the first formula with the words in brackets after it by
```latex
$2\sqrt x\,(1+o(1))\le B_{\mathrm{opt}}(x)\le C\,x^{1/21}\log^{2/3}\frac ex$ for general $E$ and $x\le\frac12$, if a term $o(n)$ is admitted, by the second theorem of the next section (for an inequality without this term the bounds are $c/\log\frac1x$ and $C(\log\log\frac1x)^2/\log\frac1x$, $x\le\frac1{10}$)
```
(I.4) List of open points. Replace the whole item "The best order of $B$" (with the sentences "It is not even known whether ...", "The proof allows about ... this gives the logarithms." and "For quadratic and Cantor-type sets ... is known.") by
```latex
\item \emph{The best order of $B$.} For the upper limit $B_\infty(x)$ defined above we know $\log\frac{1+\sqrt x}{1-\sqrt x}\le B_\infty(x)\le C\,x^{1/21}\log^{2/3}\frac ex$. Is $B_\infty(x)=O(\sqrt x)$? The exponent $\frac1{21}$ comes from the method and is not optimized. No sums are known for which the quotient grows faster than for Chebyshev polynomials.
```
(I.5) Item "A linear rate at the centre": after "this would give $B_\infty(x)=O(x^{1/3})$" insert ", which is better than the exponent $\frac1{21}$ above". The items on complex exponents and on the constant $A$ remain.
(I.6) Paper `paper/small-exceptional-sets`, Section 9.1: the sentence "We do not know whether $B_\infty(x)=O(\sqrt x)$, and not even whether $B_\infty(x)=O(x^c)$ for some $c>0$" needs a note: "(Note added: $B_\infty(x)\le Cx^{1/21}\log^{2/3}\frac ex$, see ...)".

### Block II (only after one more reader has confirmed Additions 1 and 2)

(II.1) In the theorem under "The answer to the question" replace the exponent by $\frac{C}{\log\frac1x}\,n$, and in the text and on the first page "this rate is optimal up to the factor $(\log\log\frac1x)^2$" by "this order is optimal"; one can take $B(x)=C/\log\frac1x$ for $x\le\frac1{10}$. Proof to be added:
```latex
\noindent For $n\le c_1x^{-1/3}$ this is Proposition~8.2 of the paper. For $n>c_1x^{-1/3}$ one applies the theorem on the power rate with $\beta=Kx^{1/24}$, where $K$ is a large absolute constant: then $n\ge C\beta^{-8}$ and $x\le c\,\beta^{21}\log^{-14}\frac e\beta$, and $5\beta n\le Cn/\log\frac1x$. (If $Kx^{1/24}>\frac12$, Nazarov's theorem is sufficient.)
```
(II.2) After the second theorem add
```latex
\noindent In this form there is no condition on $n$: for all $n\ge1$, $0<x\le\frac12$ and $|E|\le x$ we have $\sup_I|P|\le Cn\exp\{C\,x^{1/21}\log^{2/3}(\frac ex)\,n\}\sup_{I\setminus E}|P|$, because for $n^2x\le2/\pi^2$ the Nikolskii inequality quoted in (iv) gives the factor $\pi n/\sqrt2$. The same exponent is possible for the $L^q$ norms, $0<q<\infty$.
```
Then, for all $n$ at once and without error term, the order of the best $B$ is known: it is $1/\log\frac1x$. What remains open: the best order of $B_\infty$, the linear rate at the centre, complex exponents, and the constant $A$.
