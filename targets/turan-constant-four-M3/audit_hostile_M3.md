Curated by Paata Ivanisvili

# Hostile audit of constructor_M3.md (N129, line M3), Sections 0-3 and 5

Target: n129_M3_audit_version/constructor_M3.md, md5 180826aaf330334bb6a371dc3e1143e4. Started 2026-12-30 11:42 PT, verdict 2026-12-30 11:57 PT.
Read besides the target: the sources of its quotations ([C2] = targets/turan-constant-four-C2/constructor_C2b.md, [T] = targets/turan-constant-four-T/constructor_T.md), constructor C5, the sheet and the project papers for question (4). No other report on M3 was read.

## Verdict: no fatal gap. Theorem 1 and Theorem 2 are correct as stated (Theorem 2 is conditional on Z(s_1)); one lemma that is not used in them (Lemma 2) is false as printed in degenerate cases.

| statement | verdict | remark |
|---|---|---|
| Inputs (0.1), (0.2) | VALID | quoted correctly; (0.2) holds for every real b, not only b <= min E |
| Lemma 1 (a), (b), (1.3) | VALID | also for repeated lambda and repeated zeros; (1.3) is already in text C5 (credit, F5) |
| **Theorem 1 (phase criterion)** | **VALID** | more than m zeros in E are excluded by (Ph1), i.e. by the hypothesis; only ONE maximal state with (Ph) is needed (F3) |
| Remarks (1), (3), (4) after Theorem 1 | VALID | |
| Remark (2), supremum also over b <= min E | VALID WITH FIXES | the set of b is not compact; missing argument written out in F2 |
| Lemma 2 | VALID WITH FIXES | needs a hypothesis; explicit counterexample and correct form in F1; not used elsewhere |
| Lemma 3 (i), (ii) | VALID | numbers checked in ball arithmetic |
| Case m = 1; "all zeros at one point" | VALID | the second one is a computation in the limit, as the text says |
| **Theorem 2 (stability)** | **VALID (conditional on Z(s_1))** | constants in a consistent order; uniform in m, E, b; no loss of the additive error; quantitative form in Section 4 |
| Remark after Theorem 2 | not a claim | heuristic, not checked |

## 1. Issues and complete fixes

**F1 (to be fixed). Lemma 2 is false as printed if g is constant.** Trivially so for alpha = beta. Also for alpha != beta: Lambda_0 = {0, 2 pi}, T_0 = {0,1}, alpha = 5, beta = 1, y = .4. Here I(Lambda';T) != 0 and all q'(t_k) != 0 (values 1.82; 3.55, 5.19, 2.49),
so R exists, but phi_alpha and phi_beta are both multiples of e^{2 pi i x}-1 and g is constant. Reason: I(Lambda_0;T_0) = 0. *Correct form:* "Let phi_beta span {p in H_{Lambda minus alpha} : p = 0 on T_0}, let f in H_Lambda vanish on T_0, f not a multiple of phi_beta, and g = f/phi_beta.
Then R(x) = g'(y)/(g(x)-g(y)). If alpha != beta and I(Lambda_0;T_0) != 0, one can take f = phi_alpha." Proof as in the text: f(x)phi_beta(y)-f(y)phi_beta(x) is in H_Lambda, vanishes on T and is not 0 (phi_beta(y) != 0 because I(Lambda';T) != 0).
(For I(Lambda_0;T_0) != 0 no p != 0 in H_{Lambda_0} vanishes on T_0; so phi_alpha, phi_beta exist, are unique up to factors, and are not proportional, as H_{Lambda_0 u alpha} n H_{Lambda_0 u beta} = H_{Lambda_0}.) The corrected formula was checked with 60 digits.

**F2 (to be fixed if Remark (2) is used).** For the supremum over b <= min E "the proof does not change" is not enough: b -> -infinity must be excluded before a maximal state exists. *Add:* let W_m(b) = sup_{Lambda,q}(D_E(q;b)-m l(b)). Then limsup_{b -> -infinity} W_m(b) <= max(0, sup_b W_{m-1}(b)-0.13), so if
sup_b W_m > max(0, sup_b W_{m-1}), the supremum is attained. Proof: take b_i -> -infinity, L_i = max E - b_i, maximisers q_i with m zeros in E, spreads S_i. If S_iL_i >= K(0.1)m for infinitely many i, [C2, Proposition B] gives D_E(q_i;b_i) <= D_E(q~_i;b_i)+l-0.13 with q~_i of order m-1. Otherwise S_iL_i <= K(0.1)m along a subsequence;
map [b_i,max E] to [0,1]: E becomes a set that shrinks to the point 1, the lists converge (after a translation) to a list Lambda*, all m zeros tend to 1, and by (0.1) and |b-t_k| <= L_i the limit of D_E-ml is <= log|phi(1)|-log|phi(0)| <= 0, phi(r) = I(Lambda*;0^m,r) up to a phase, |phi| <= 1 = phi(0). QED
For the goal of the section (V_m <= 0 for every fixed b) no supremum over b is needed at all.

**F3 (cosmetic, but useful). Theorem 1.** (a) If h_k(b) = 0, arg h_k(b) is not defined; put cos^+ arg h_k(b) := 0. (b) The proof uses (Ph) for one maximal state only. So the hypothesis can be weakened to "SOME maximal state of order m satisfies (Ph)"; one may choose, for example, a maximal state of smallest spread.

**F4 (cosmetic). Theorem 2, (iii).** Lemma D2 of [C2] is not needed; Lemma D1 (few different frequencies) is enough and gives more (Section 4). The names: [C2] is `constructor_C2b.md`, its kappa_0 is not the kappa_0 of Z(s_1). In (T4) "extremal b, the part of I on one side of b" is superfluous: Theorem 2 holds for every b in [0,1], so I need not be divided.
**F5 (credit).** Formula (1.3) is Remark (3) at the end of Section 5 of constructor C5 (there with the comment "checked, error 1e-9"). Lemma 1 (b) gives a proof and the additive term i lambda x + C. New in Section 2 is the USE of (1.3) at a maximiser.
**F6 (precision). Z(s_1)** is false also for s_1 = 1: the list (0^m,S), S = 2j_{m/2,1} = m(1+O(m^{-2/3})), is within kappa_0m of [0,m] for large m and has a p != 0 with m+1 zeros in {0,1}. So Theorem 2 is a statement for s_1 < 1 only. (S/m recomputed: 1.997, 1.701, 1.432, 1.325, 1.165, 1.103 for m = 7, 11, 21, 31, 81, 161.)

## 2. Line by line

| step | what I checked | result |
|---|---|---|
| (0.2) | subharmonicity of eps -> D_E(q+eps f;b); f/q regular near E because the zeros of q in E are exactly the r common ones; boundary point eps_1 != eps_0; eps_1 = infinity; f(b) = 0 | correct, for every list and every real b |
| 1.1, definition | I(Lambda;T,.) not identically 0 gives dim = 1; h_k(t_k) = 1; residue 1; T_k = T minus ONE copy | correct |
| Lemma 1 (a) | evaluation on T is an isomorphism of H_{Lambda'} because I(Lambda';T) != 0; coinciding zeros by continuity (all conditions are open) | correct |
| Lemma 1 (b) | dim{p = 0 on T_k} = 2: a third dimension would give p != 0 with zeros T and t_k once more, against I(Lambda;T,t_k) != 0; c'(0) = -q'(t_k); chain rule for q_{Lambda,theta T}(theta x) | correct |
| maximal state | the set {(Lambda,q): Lambda in [0,S]^{m+1}, q in H_Lambda, norm 1} is compact also at coinciding lambda; D_E is upper semicontinuous; (0.2) for the optimal Lambda | correct |
| Theorem 1, step 1 | Lambda' in [0,S]^m, order m-1; (0.1) for t_k; Jensen; h_k(b) = 0 iff p_k(b) = 0 | correct |
| Theorem 1, step 2 | both cases; strictness from (2.1) or from h_k(t_k) = 1, t_k in the support of w_E | correct |
| Theorem 1, step 3 | contraction to lambda stays in [0,S]; translation factor e^{icx} does not change D_E; (1.3) needs the zeros T fixed: yes; sign of the derivative: D_E increases when theta decreases | correct |
| Lemma 3 | x >= t: (1-t)(1-g^2(1-t)/2) >= 0; x <= t: min <= (a+u)/2; expansion of the cosines: coefficients 3/40, -1/4, 3/8, remainder with a <= 1; minimum of the polynomial 0.01605 > 0 | correct |
| one point, limit | variance identity a^2+Var = a/y, branch a >= 1/(2y), t(s-t) decreasing; trigonometric identity for the integrand | correct |
| Theorem 2 (i) | P = prod(1-i lambda_jJ)p is a polynomial of degree <= m (D^{m+1}J^k = D^{m+1-k}); growth; maximum principle on N'; \|F(w,y)\| >= M; Harnack constant depends on kappa_0 only | correct |
| Theorem 2 (ii) | G_x holomorphic in w since F != 0; G_x(0) = 0; same factor prod(x-t_k) for all w | correct |
| Theorem 2 (iii) | at most s_1/kappa+2 different elements; q_kappa(b) != 0; D1/D2 for b in [0,1]; m+1 versus m terms absorbed for large m | correct |

## 3. Question (4): is Theorem 2 contained in earlier results?

Notation: kappa_* = absolute constant of Theorem Q (seventh paper, Theorem 4.1; not explicit, kappa_* <= 1/4 by F6), c := 4kappa_*.

| result | range | needs | factor | sets |
|---|---|---|---|---|
| seventh paper, Theorems 1.1(b), 1.2 ([T], Theorem S) | S\|I\| <= kappa(n-1), kappa absolute, much smaller than c | nothing | none; canonical mean, all b in I | all |
| C5, Theorem 1.4 | S\|I\| <= .64 cm | (Z_c): <= m zeros in DISCS, real lists; known for c = 4kappa_* | n | all |
| C5, Theorem 5.1 | S\|I\| <= .44 cm | the same | Cn, cap E in place of \|E\|/4 | capacity > 0 |
| zero count in strips ([C]; sheet (g)) | all gaps <= 2.19/\|I\| | nothing | n | all |
| Theorem 5 of line C (C3; seventh paper, Theorem 1.1(c)) | all lists | nothing | constant 9 | all |
| **M3, Theorem 2** | S\|I\| <= s_1m | Z(s_1): <= m zeros in a THIN neighbourhood of I, COMPLEX lists near [0,s_1m]; known for s_1 < 4kappa_* = c | e^{eps n} | \|E\| >= delta_0\|I\| |

(Z(s_1) follows from Theorem Q if (1/2+kappa_0)(s_1/2+kappa_0) <= kappa_*, which is possible for every s_1 < 4kappa_*.) **Answer.**
- *Unconditional content:* for s_1 <= .64c Theorem 2 is contained in C5, Theorem 1.4 (better factor, all E). Only the window .64c < s_1 < c is new, with an absolute c that is not explicit. This is marginal; Theorem 2 should not be announced as a new unconditional case of (T4).
- *Conditional content (new):* the zero count in an arbitrarily thin neighbourhood of I is enough, without the phase condition (A2), without univalence in a larger disc, without removal of frequencies. From the best possible disc count (c = 1) Theorem 1.4 gives only s <= .64;
  Theorem 2 turns the whole range s < 1 into a pure zero-count problem. Price: complex lists within kappa_0m of [0,s_1m], and a factor e^{o(n)}. I see no way to derive Z(s_1) from the count for REAL lists, even for s_1 < c.
- *Not contained in the results for few frequencies or atomic limits* (M2, M4, D2): Theorem 2 covers lists with n different frequencies, a continuous limit distribution and arbitrary gaps, e.g. n random points in [0,.9n]/|I| (if Z(.95) is true); (g) does not cover them, because gaps > 2.19/|I| occur.
- *No conflict with the sheet's sentence "for interior points the inequality is false":* the examples have S|I| > 2 pi m (C5, Section 5, Remark (2)), Theorem 2 has S|I| < m.

## 4. Theorem 2 in quantitative form (no eps, no delta_0; replaces step (iii))

**Theorem 2'.** Suppose Z(s_1). There are C and m_1 depending only on kappa_0, m_0, s_1 such that for m >= m_1, all Lambda, E, b, q as in Theorem 2 with log(m/|E|) <= kappa_0^2m/9:  D_E(q;b) <= m log(4/|E|) + C( m log(m/|E|) )^{1/2}.
*Proof.* delta = |E|, kappa := (log(m/delta)/m)^{1/2} <= kappa_0/3. By (i), (ii) D_E(q;b) <= D_E(q_kappa;b)+2C_1m kappa/kappa_0. q_kappa has nu <= m+1 terms, k <= s_1/kappa+2 different frequencies, spread <= (s_1+2)m. [C2, Lemma D1] with rho = delta/(4m^2) gives
D_E(q_kappa;b) <= m log(4/delta) + (s_1/kappa+1) log( C(s_1+2)m^3/delta ) + C(s_1+3). Insert kappa. QED
So for |E| >= delta_0|I| the factor is e^{C(n log n)^{1/2}} instead of e^{eps n}; and since (T4) holds without a factor for |E| <= delta_0|I|, delta_0 absolute (seventh paper, Theorem 1.1(a)), one n_0 = n_0(kappa_0,m_0,s_1) serves ALL measurable E.

## 5. The points to attack first: answers

**(1) Maximiser, more than m zeros, multiple zeros.** The supremum over (Lambda,q) is a maximum (compactness), and for the optimal Lambda (0.2) gives a maximiser with at least m zeros in E. If it has more than m zeros in E, choose any m of them as T: then I(Lambda;T,x) = 0 at a further zero x in E, so (Ph1) fails and Theorem 1 says nothing.
This is a hypothesis of the theorem, not a gap; but whoever wants to apply Theorem 1 has to exclude additional zeros at (one) maximal state. Multiple zeros and multiple frequencies are covered: Lemma 1 extends by continuity because all its conditions are open, and T_k means T minus one copy (tested with 60 digits).
**(2) Only lists where the maximum is attained.** Correct in Theorem 1: [0,S]^{m+1} is compact, Lambda_theta stays in it, Lambda' is in [0,S]^m, E and b are fixed. Remark (1) (gaps <= g) needs lambda = an extreme element, as the text says. The only place where attainment is missing is the supremum over b in Remark (2) (F2).
**(3) Theorem 2, constants.** Order: kappa_0, m_0 (from Z(s_1)); C_1 = C_1(kappa_0,s_1); kappa = min(kappa_0/3, eps kappa_0/(4C_1)); n_1(kappa,s_1,delta_0,eps); n_0 = max(m_0,n_1). C_1 does not depend on m, w, T, E, b, Lambda. There is no compactness step: the approximation costs exactly 2C_1m kappa/kappa_0 <= eps m/2, and D1 costs o(m) for fixed kappa. Nothing is lost.

**Theorem 1 in my words.** At a maximal state (i) contraction of Lambda with fixed zeros gives Re sum_k h_k(b) >= int Re sum_k h_k dw_E; (ii) if V_m > max(0,V_{m-1}), removal gives |h_k(b)| < tau_k int|h_k|dw_E, tau_k = (t_k-b)/L. (Ph2) says exactly that (ii) implies Re h_k(b) < int Re h_k dw_E for each k, which contradicts (i). Nothing else is used.

## 6. Own tests

| test | result |
|---|---|
| Lemma 1 (a), (1.3), 60 digits, m = 4; different, repeated lambda, repeated zeros, both; three choices of lambda | errors <= 5e-58 and <= 1e-32 (difference quotient) |
| Lemma 2: generic case; counterexample of F1; corrected form | error 7e-58; g constant to all digits; error 2e-60 |
| Lemma 3 (i): ball arithmetic on 4000 cells | polynomial >= 0.01605; true quotient >= 0.0279 |
| Theorem 1, chain of the proof: about 8,200 random states, m <= 5, s <= 1.6, 1-3 intervals, exact canonical measure | derivative formula confirmed (double precision: deviations up to 8e-3 in badly conditioned cases with m = 5 and clustered zeros, they shrink with a better difference scheme; the 60 digit test above decides); (Ph2) true in all of them for a randomly chosen EXTREME lambda; in the 22 states with (2.1) for all k the derivative was < 0 |
| maximal states, m = 1, 2; 3 sets E, s = .5, 1, 1.42, 2.5 | always Lambda constant, all zeros at max E, V_m <= 0; so (Ph) holds there trivially (h_k = 1) |
| Theorem 2, step (ii): same zeros, Lambda rounded to kappa mZ, m = 3, 5, 7, s = .3, .6, .9 | \|difference\|/(m kappa) between .003 and .025 for kappa from .3 to .01 |

## 7. The question of the sheet; novelty

The two theorems do not settle a new case of the question of N129. Theorem 1 is a correct criterion whose hypothesis is proved only for m = 1, SL <= pi; Theorem 2 is a correct reduction whose hypothesis is known only for small s_1. (T4) for all lists stays open; the text says so.
New, as far as I can see: the combination of the removal inequality with the contraction Lambda -> theta Lambda at a maximiser (Theorem 1), and the passage from a zero count to the constant 4 by a holomorphic path to few different frequencies (Theorem 2). The device itself (zero-free region, Harnack, Schwarz' lemma in the parameter) is standard.
Literature on Z(s_1), short search: Tijdeman 1971, Hayman 1973 (radius 0.025/Delta); Goulden-Guay-Paquet-Novak (arXiv:1107.1015) and Novak (arXiv:2006.04304, 2203.10746) discuss the non-vanishing of the same integral for small coupling. I found no explicit constant in print that would make Theorem 2 unconditional for a given s_1.

## 8. Not checked

Section 4 (numerical) except the Bessel zeros in F6; Section 6; the remark on the identification of the limit; the proofs of the quoted Theorem Q, Theorem S, Lemma D1 and Proposition B (statements compared, D1 re-derived from [M], Proposition P); the programs in code_M.

## Log
- 2026-12-30 11:42 PT skeleton saved.
- 11:46 PT md5 180826aaf330334bb6a371dc3e1143e4 checked. First complete reading. [C2] of the text = constructor_C2b.md (= n129_C2b_audit_version.md), [T] = turan-constant-four-T/constructor_T.md. Inputs (0.1), (0.2), D1, D2, Theorem Q, Theorem S read at the source.
  First impression: Theorem 1 and Theorem 2 (conditional on Z(s_1)) logically correct. Small points so far: Lemma 2 needs alpha != beta and I(Lambda_0;T_0) != 0; Remark (2) takes a supremum over the non compact set b <= min E;
  (Ph2) needs a convention if h_k(b) = 0; Theorem 1 needs only ONE maximal state with (Ph). To do: own derivation, numerical tests, comparison with the published results.
- 11:49 PT Second reading of 0-3 and 5 against the sources finished; no logical gap in Theorem 1 and Theorem 2. Comparison: formula (1.3) is already Remark (3) at the end of Section 5 of constructor C5 (there "checked numerically");
  Theorem 1.4 of C5 (verified): S|I| <= .64cm with factor n under the DISC count (Z_c) for real lists; Theorem 5.1 of C5: .44cm with capacity; sheet (d): small spread without factor; sheet (g): gaps <= 2.19/|I| (strips). Theorem 2 is not contained in them (details to be written).
  Observation: Theorem 2 needs only Lemma D1 (not D2) and then becomes quantitative: error C(m log(m/|E|))^{1/2} in place of eps m, no delta_0. To be written out. Next: numerical tests with own programs.
- 11:58 PT final text assembled; own programs in /tmp only.
