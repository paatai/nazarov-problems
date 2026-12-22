Curated by Paata Ivanisvili

# N023: hostile audit A of `constructor_A.md` (and, separately, of `constructor_A2.md`)

Started 20:16 PT, Monday 21 December 2026 (America/Los_Angeles).

Audited versions: `constructor_A.md`, md5 e2deacdf0179d8086d08aee151eef621 (Part I); `constructor_A2.md`, md5 7ede316cf8f14b9b45417c6c9f6b222d (Part II; this file was still being written when the audit began, only the version with this md5 is covered). No `blind_*` file was read. Code of this audit: `code_audit_A/`.

---

# Part I. The main claim (`constructor_A.md`)

## I.1 Verdicts

| claim | verdict |
|---|---|
| Theorem 1 (balls, n ≥ 3, 1 < p < n/(n−2)): ‖f‖_p ≤ C(n,p)‖M_0 f − f‖_p for all 0 ≤ f ∈ L^p | **VALID** |
| "For balls, n ≥ 3, 1 < p < ∞, Lerner's inequality holds if and only if p < n/(n−2)" | **VALID** (failure for p > n/(n−2) is in the source; for p = n/(n−2) it is re-proved correctly in Section 9(b)) |
| Lemma (sets), constants depending only on n | **VALID** |
| Theorem 2(a), (b): every centrally symmetric convex body, constant independent of the body; n = 1, 2 included | **VALID** |
| Section 10 (second proof of the key estimate: Dirichlet form, Sobolev inequality, discounting) | **VALID** |
| Remark 8.1 (lacunary set of radii) | **VALID** |
| Section 11 (numerics) | reproduced independently (I.6); evidence only |
| Section 15 (sheet text) and Sections 12, 13 (context, credit) | **VALID WITH FIXES** (editorial, I.7) |

I tried to break the proof at every step and found no gap. The result answers the question of the sheet completely (I.3, I.4). Novelty: **NEW AS FAR AS WE CAN TELL** (I.5).

## I.2 The proof, line by line

I re-derived every displayed formula. Notes on the points where an error could hide:

1. **Measurability and a.e. issues (3.1–3.4).** For bounded f with bounded support A_r f(x) is continuous in (x,r) because ∂(x+rK) is a null set; so M_0 f is a supremum of continuous functions, hence lower semicontinuous for every measurable f ≥ 0, and it depends only on the a.e. class of f. M_0 h ≥ h a.e. is the Lebesgue point theorem
with the ratio |RB|/|K|, which is allowed to depend on K because the statement is qualitative. The covariance M_0^{(K)}(f∘Φ) = (M_0^{(LK)}f)∘Φ is right (|rLK| = |det L||rK|). In the later use, "a.e." inequalities are always put under an average A_s, which turns them into inequalities everywhere. Correct.
2. **L^p bound (3.5), Vitali lemma (3.6).** Constants 3ⁿ and 5ⁿ are right for a general norm; the interchange of integrals gives 2·3ⁿ·p·2^{p−1}/(p−1) = 3ⁿ2^p p/(p−1). The Vitali lemma needs bounded radii; in Lemma 5.1 they are bounded by (M|E|/|K|)^{1/n}. Correct. The bound does not depend on K.
3. **Lemma 4.1.** The induction M_0^N f ≤ f + Σ_{i<N}M_0^i g uses only sublinearity, monotonicity and M_0 f = f + g a.e.; subtraction of ‖f‖_p is legitimate since ‖f‖_p < ∞. (a+b)^p ≥ a^p + b^p, p ≥ 1. Correct.
4. **Lemma 4.2.** Needs |{f > λ}| < ∞ for every λ > 0: true for f ∈ L^p. Correct. This is the only place where the function f enters; everything else is about sets.
5. **Lemma 5.1.** The largest ρ(x) with density ≥ 1/M exists because {r : d_x(r) ≥ 1/M} is nonempty (x is a density point and M > 1), closed in (0,∞) and bounded; continuity gives density *exactly* 1/M. |E ∩ 5B_i| < 5ⁿ|B_i|/M because 5ρ_i > ρ(x_i). Correct.
6. **Lemma 6.1, (6.1).** Auerbach basis; ω_n ρ^{n+2}/(n+2) is the second moment of ρB in a direction; a_n = n^{−n−1}/(n+2). Correct, also for n = 1 (then K = [−1,1] and a_1 = 1/3 is attained).
7. **Lemma 6.2.** The only imported theorem of the main proof is the Prékopa–Leindler inequality (hypotheses satisfied: bounded measurable functions with compact support); for the convolution powers of a uniform density the Brunn–Minkowski inequality is enough, as the author remarks. I checked: f(z) ≤ f(0) by evenness and log-concavity;
S = {f ≥ F/e} is a body; f ≤ Fe^{−‖x‖_S} off S (the limit t → ‖x‖_S is from below, so x/t ∉ S); ∫‖x‖_S²e^{−‖x‖_S} = |S|·n·(n+1)!; F|S| ≤ e; hence h_S ≥ c_2 j^{1/2} in *every* direction, and S ⊃ c_2 j^{1/2}B by separation. Then (U) and (L). All constants depend only on n. Correct. Numerically (random symmetric polygons in normal position, j ≤ 32) j·max k^{(j)} stays in [0.35, 1.05].
8. **Lemma 7.1.** This is the heart. Off E': V_{j+1} = TV_j, so V_{j+1}/D ≤ T M_0^j 1_{E'} ≤ M_0^{j+1}1_{E'}. On E': V_{j+1} ≤ V_N ≤ D, so V_{j+1}/D ≤ 1 ≤ M_0^{j+1}1_{E'} a.e. Correct. (Same thing by the strong Markov property: V_N(y) ≤ P_y(τ ≤ N)·sup_{E'}V_N.)
I also tested the abstract statement (two arbitrary Markov kernels, random sets, 4000 instances): no violation.
9. **Proposition 7.2.** Upper bound: Σ_j C_1 s^{−n}j^{−n/2}|E'| = C_1 ζ(n/2)|K| because s^{−n}m = 1; this is where n ≥ 3 and the choice s = m^{1/n} enter. Lower bound: |y−z| ≤ 2n^{1/2}, j ≥ 4n/(c_2 s)² makes (L) applicable; k_s^{(j)}(y−z) ≥ c_1(4C_*)^{−n/2} for J ≤ j ≤ 2J; the sum has J+1 ≥ C_*s^{−2} terms; s^{−2}m = m^{1−2/n}. N depends only on (n,m), not on E' or K. Correct.
10. **Proposition 7.3** (n = 1, 2). The quotient (H_N − H_J)/((m|K|)^{−1} + C_1H_N) → 1/C_1. Correct, uniform in K.
11. **Section 8.** Proposition 7.2 is applied to E ∩ B_i ⊂ B_i with density exactly 1/M, for all i with the same N; the B_i are disjoint, so the measures add up. For 1 ≤ M < 2 the claim is trivial. The exponent: (c_0M^{−(n−2)/n})^p·c_0M = c_0^{p+1}M^{1−p(n−2)/n}, positive exponent iff p < n/(n−2). The order of the quantifiers is right: first M = M(n,p), then N = N(n,M), then C = Σ_{i<N}B_{n,p}^i. Correct.
12. **Section 9.** u = min(1,|x|^{2−n}) is superharmonic, so A_r u ≤ u everywhere. In (b) I recomputed ‖f_R‖_p^p = ω_n(1 + n log R), the bound 2^{n−1}nR²|x|^{−n} for |x| > 2R, and the exponent 2p + n − np = 0 at p = n/(n−2). Correct.
13. **Section 10.** Checked completely: κ = ∫νu holds because u = 1 on supp ν; 𝓓(u) ≤ 2κ/θ ≤ 4κ; the Sobolev inequality is used for w = φ_s∗u ∈ W^{1,2}; both alternatives give κ ≥ cm for s = m^{1/n}; 1 − t ≥ 4^{−t} on [0,1/2]. Correct; it is not needed for the theorems.
14. **Remark 8.1.** Densities m_i ∈ [1/M,λⁿ/M); only dilations by factors in Λ are used. Correct.

## I.3 The five points of the task

**1. Class of functions and operator.** I compared with the source (2013 poster; the original address is dead, an archived copy was read) and with the later papers. Poster: K is any symmetric convex body, M_k f(x) = sup over the dilates S of K with kS ∋ x of ⟨f⟩_S, and M_0 is the case where S is centred at x; "Lerner's inequality" is ‖Mf‖_p ≥ A(n,p)‖f‖_p, A > 1, for all nonnegative f ∈ L^p.
This is exactly the class and the operator of Theorem 2. Open or closed bodies give the same averages. The papers of 2018–2020 on the centred operator use |f| in the definition; for signed or complex f one applies the theorem to |f|, and even the stronger form survives, because M_0|f| − |f| ≥ 0 a.e. and |M_0|f| − f| ≥ M_0|f| − |f|.
(If one took averages of f itself without the absolute value, then M_0 f = 0 for every f ≤ 0 in L^p, so the inequality would fail trivially; no source uses this convention.)
*p near 1:* the best constant tends to ∞ as p → 1, no problem. *Functions with M_0 f − f small on large sets:* the natural candidates are truncations of superharmonic functions. For p < n/(n−2) the L^p mass of a potential sits at its outermost scale, where the truncation destroys superharmonicity; the iterates see this. Numerically (I.6) inf‖M_0f − f‖_p/‖f‖_p over radial f in ℝ³
approaches a positive number for p < 3 when the support grows, and tends to 0 only for p ≥ 3. No counterexample is possible, since the proof is complete.

**2. Potential theory.** The main proof uses no superharmonicity, no fractional integration, no Riesz decomposition and no Hardy-type inequality. Superharmonicity occurs only in Section 9 (necessity), for the explicit continuous function min(1,|x|^{2−n}), in the pointwise sense for all x and all r. The Sobolev inequality occurs only in the redundant Section 10. There is no integrability issue at infinity: only averages of indicator functions of sets of finite measure occur.

**3. Known results at the source.** (a) Failure for p > n/(n−2): poster, Remark 1; also arXiv:1602.05895v1, p. 2; Korry, Collect. Math. 52 (2001), Theorem 1 (nonconstant fixed points in L^p iff n ≥ 3 and p > n/(n−2)); poster and Korry read completely, of the second paper the relevant pages. (b) p = n/(n−2): absence of fixed points is known, failure of the inequality is the project's earlier note; the proof in Section 9(b) is complete.
(c) n = 1: arXiv:1908.08425v2, Theorem 1.1, all 1 < p < ∞, balls; read. (d) n = 1, 2: arXiv:1908.08487v1, Theorem 1, all 1 < p < ∞, every K, constant ε(K,p); I read the proof and it is correct up to two slips that do not matter (on p. 4 "by Theorem 1" should be "by Theorem 3(1)"; the exceptional set should have measure δ_1|K|).
The published version (J. Geom. Anal. 31 (2021), 817–824) has the same abstract and the same main statement; I saw only its abstract, references and appendix. In any case Theorem 2(b) proves n = 1, 2 again, independently. (e) That paper says about the dependence on K: "It seems likely that the constant ε depends only on p and not K, but it is not clear how to show this". Theorem 2(b) settles this remark.

**4. Literature:** see I.5. **5. Numerics:** see I.6.

## I.4 Does the claim answer the sheet?

Yes. The question has three parts: n = 1 (known, two papers of 2019–2020), n = 2 (known, one paper), n ≥ 3 and 1 < p < n/(n−2) (Theorem 1/2(a): yes, for every K). It also gives the "full characterization of the pairs (p,n)" that arXiv:1807.04399v2 (Introduction) calls unknown: for balls Lerner's inequality holds iff n ≤ 2 or p < n/(n−2).
The statement is not trivial: before, for n ≥ 3 only p exponentially close to 1 was known, and absence of fixed points does not imply the inequality (p = n/(n−2) is an example).

## I.5 Novelty

Own searches (21 December 2026): two public citation databases (works citing Zbarsky; Ivanisvili–Zbarsky; Pérez Lázaro; Ivanisvili–Jaye–Nazarov; Lerner 2010, 35 works; Korry, 13; Martín–Soria, 6); arXiv listings by title and abstract ("centered maximal" with "lower bound", "fixed point(s)", "superharmonic", "convex body", "bounded below", "iterates", and all 36 + 17 papers with "centered (Hardy–Littlewood) maximal" in math.CA up to 19 December 2026);
general web searches; full texts of arXiv:2601.19272, 2609.12440, 2610.10247, 2509.13791, 2607.06041, 2611.15377, 2605.17663, 2610.35760, 2612.32660, 2210.00526, 2211.15147 searched for the relevant names and words. The recent papers on the centred operator determine *upper* norms. One citing work that is missing in Section 13: arXiv:2612.32660v1 (19 December 2026), on norms for radii in [1,1+h], cites both papers of Zbarsky only in passing
("For lower bounds on individual inputs, see …"). Nothing treats Lerner's inequality for the centred operator for n ≥ 3 beyond p close to 1.

**Verdict.** Theorem 1, Theorem 2(a), Lemma (sets): NEW AS FAR AS WE CAN TELL. Theorem 2(b): inequality known, uniformity in K for n = 2 new as far as we can tell (for n = 1 all bodies are intervals, so uniformity is trivial there; this should be said). Failure at p = n/(n−2): earlier note of the project.

## I.6 Independent numerics (n = 3, K = B; evidence only)

- `onestep.py`: ‖M_0f‖_p/‖f‖_p for two explicit functions from closed formulas with refined maximization in r. For 1_B: 1.0765, 1.0246, 1.0115, 1.0096, 1.0020 at p = 2, 2.5, 2.9, 3, 4 (table A of Section 11 has 1.0757, 1.0241, 1.0112, 1.0094, 1.0019, which are declared to be lower bounds). For min(1,1/|x|)1_{|x|<R} my values agree with table A up to 2·10^{−4}
(p = 3: 1.00183, 1.00095, 1.00048 for R = 10², 10⁴, 10⁸).
- `radial_audit.py`: numerical minimization over radial functions supported in |x| < R (shell functions with harmonic profile 1/|x|, exact averages, finitely many radii). c_p := sup_r A_r(|x|^{−3/p})(e_1) is an upper bound for the best constant, by truncation of |x|^{−3/p}.

| p | c_p | inf‖M_0f‖/‖f‖, R = 10⁴ | R = 10⁸ | R = 10^{16} | R = 10^{32} | inf‖M_0f−f‖/‖f‖, R = 10^{32} |
|---|---|---|---|---|---|---|
| 1.1 | 7.42 | 6.20 | 6.22 | | | (R = 10⁸) 5.45 |
| 1.5 | 1.611 | 1.321 | 1.321 | | | (R = 10⁸) 0.605 |
| 2.0 | 1.1464 | 1.043 | 1.043 | 1.043 | 1.044 | 0.1477 |
| 2.5 | 1.0382 | 1.0048 | 1.0052 | 1.0053 | 1.0060 | 0.0388 |
| 2.8 | 1.0112 | 1.0012 | 1.0010 | 1.0012 | 1.0012 | 0.0120 |
| 2.9 | 1.0051 | 1.0007 | 1.0004 | 1.0005 | 1.0005 | 0.0067 |
| 3.0 | 1 | 1.00037 | 1.00019 | 1.00011 | 1.00007 | 0.0029 |

For p < 3 the infimum does not decrease when the support grows; for p = 3 the excess halves when log R doubles. This is the picture of Theorem 1 and Section 9. (It also suggests that inf‖M_0f−f‖_p/‖f‖_p = c_p − 1 among radial functions; not claimed.)
- `lemma_checks.py`: (1) Lemma 7.1 for abstract Markov kernels, no violation in 4000 random instances; (2) Lemma (sets) in ℝ³ for non-radial sets (small cubes scattered in a ball with density 1/M, 10 ≤ M ≤ 192, by FFT, finitely many radii): the largest c with |{M_0^N1_E ≥ cM^{−1/3}}| ≥ cM|E| is 0.1–0.35 for N = 1 and grows to 1.2–1.9 for N = 32, for all seven sets;
for fixed N it decreases slowly in M, as it must, because N ~ M^{2/3} steps are needed; (3) Lemma 6.2 in the plane.

## I.7 Required fixes (all editorial)

- **F1.** The raw file contains 25 stray line-number prefixes ("    10|", "    20|", …) on lines 9, 20, 30, …, 250; several of them stand inside displayed formulas (Lemma 5.1, (6.1), (L), Proposition 7.2). Delete them. (The LaTeX block of Section 15 is not affected.)
- **F2.** "K other than balls" must be "K other than ellipsoids (n ≥ 3)" in the status paragraph, in Section 12 ("What stays open") and in the LaTeX text ("What remains"): by 3.4 everything proved for balls holds for all linear images of balls. If Part 2 is used, "What remains" has to be rewritten accordingly.
- **F3.** Section 13, credit: "the use of lim M_0^N1_B is in Zbarsky and Korry" is not correct for Korry, who does not iterate M_0; he uses superharmonicity and the maximum principle. The iteration to the least superharmonic majorant is in Kinnunen–Martio (who credit Koosis for continuous functions in the plane) and in Zbarsky.
- **F4.** Section 13: add arXiv:2612.32660v1 to the citing works (no overlap).
- **F5** (optional). State the result for all f ∈ L^p with M_0|f| (this is the form asked in arXiv:1807.04399); say that for n = 1 independence of K is trivial.
- **F6.** On the sheet, the status line and the sentences "the question itself remains open", "the range p_1(n) ≤ p < n/(n−2) is open", "the endpoint is not settled" have to be replaced.

## I.8 Wording accepted for the sheet

> **Solved.** Let K ⊂ ℝⁿ be a centrally symmetric convex body and let M_0 be the centred maximal operator of K. If n ≥ 3 and 1 < p < n/(n−2), or n ∈ {1,2} and 1 < p < ∞, then ‖f‖_p ≤ C(n,p)‖M_0f − f‖_p for all 0 ≤ f ∈ L^p(ℝⁿ); hence ‖M_0f‖_p ≥ A(n,p)‖f‖_p with A(n,p) > 1 independent of K. So the answer to all three parts of the question is yes.
> For n = 1 this is due to Pérez Lázaro and to Zbarsky, for n = 2 to Zbarsky (constants depending on K); the range n ≥ 3, 1 < p < n/(n−2), and for n = 2 the independence of K are new as far as we can tell. For balls (and ellipsoids) and n ≥ 3 the inequality fails for every p ≥ n/(n−2), so for balls it holds if and only if n ≤ 2 or p < n/(n−2).

The LaTeX text of Section 15 is accepted after F2. The label "verified" may be used only when the blind reconstruction is recorded as well.

---

# Part II. The optional file (`constructor_A2.md`, md5 7ede316cf8f14b9b45417c6c9f6b222d)

## II.1 Verdicts

Notation: K ⊂ ℝⁿ is a centrally symmetric convex body, p_0(K) the supremum of the exponents for which Lerner's inequality holds, q_0(K) the infimum of the exponents p for which M_0 has a nonzero fixed point in L^p, v_K = lim M_0^N1_K, a_K(R) = min of v_K over RK, α(K) the decay exponent of a_K.

| claim | verdict |
|---|---|
| Theorem 1 (monotonicity in p; v_K is the minimal fixed point; p_0 ≤ q_0) | **VALID** |
| Proposition 2 (indicator functions decide) | **VALID** |
| Theorem 3(a), (b): α(K) exists, q_0(K) = n/α(K), 1 + 2/α(K) = 1 + (2/n)q_0(K) ≤ p_0(K) | **VALID** |
| Theorem 3(c): the five equivalent conditions; cube and cross-polytope | **VALID** |
| Proposition 5 (products) | **VALID** |
| Theorem 4: for K = B^{n−1}×[−1,1], n ≥ 20000: p_0(K) ≤ (n−1)/(n−3) < q_0(K) | **VALID** |
| Section 9 (numerics: p_0 < q_0 for the cylinder from n = 13 on) | reproduced independently; evidence only |
| Section 13 (sheet text) | **VALID WITH FIXES** (II.4) |

## II.2 What was checked

1. **Theorem 1.** (a) A_r(f^θ) ≤ (A_rf)^θ for θ = p'/p < 1 (concavity), then integration of the p-th power. (b) The iterates increase *everywhere* from N = 1 on, so v_K is lower semicontinuous with A_rv ≤ v everywhere; a fixed point f ≠ 0 equals a.e. the lower semicontinuous positive function M_0f, so f ≥ c1_K a.e. and f ≥ cv_K a.e. (c) follows. Correct.
2. **Proposition 2.** The passage from a weak-type gain at p'' to a strong gain at p' < p'' by the double index (k,l) is right: for given (k,l) there is at most one i = k + l + 1, and the sum over l converges because p'' > p'. The constant depends on N only through R_N(p). Correct.
3. **6.1.** a(RR') ≥ a(R)a(R') by covariance; Fekete's lemma applies (φ ≥ 0 is monotone, hence locally bounded); α(K) is an infimum, so a(R) ≤ R^{−α} holds without a constant; α ≤ n − 2 by [A, Proposition 7.2]. Correct.
4. **Main lemma 6.4** (the new step behind p_0 ≥ 1 + 2/α). *Step 0:* 2^{2−n}m ≤ Z ≤ m^{2/n}. *Step 1:* with s² = m the bound T^j1_E ≤ CZ/(mj) uses only |E ∩ (x+ρK)| ≤ Zρ^{n−2}|K| and the exponential bound (6.2), which I checked; the logarithm comes from Σ1/j up to N ~ 1/m. *Step 2:* ρ ≤ 4 and ρ ≥ ρ_m; N_2(m) comes from compactness of (6/ρ_m)K and does not depend on E.
*Step 3:* I checked the four cases (they are exhaustive), the exponents 1 − 2γ/α' = γ − τ and γ − α'/2 = −θ, and that in the last case the factor c_52^{−α'/2}η^{−θ} is ≥ 1, so that **the constant c_♯ is not lost from step to step**; it is fixed by finitely many conditions that do not involve k. The induction hypothesis is applied to E ∩ (x+ρK) ⊂ x+ρK, whose density η > 2^{−k} is in the range already covered. Correct.
5. **Lemma 6.6** (discrete maximum principle). Checked line by line: existence and position of the contact points x_p (they are in G and W(x_p) > 0); A_r of an affine function is its value at the centre; D^− ≤ L_p − W on Ĝ; the part ¾z* + ¼K of K has proportion 4^{−n} and gives |q−p| ≤ C(n)e_p/r_p; the Vitali covering of the *points* x_p yields a covering of the ball of *slopes*;
the L^n bound of M_01_F. The lower bound r ≥ ς is needed for ϵς² ≤ e_p and is available. Correct, constant depends only on n.
6. **Lemma 6.7, Section 6.8.** The regularization u_ς (steps ≥ ς) is needed because the supremum in M_0v need not be attained; u_ς ≤ v a.e. and u_ς ↑ v off K are right; the supremum is attained since A_ru(x) → 0 as r → ∞, which uses α(K) > 0. In Case 2 the choice c_9² = 1/(8nC_7) cancels exactly λ/8. In 6.8 the count of scales gives b(2^k) ≤ C_7·2^{−nk}, which contradicts b ≥ cR^{−(n−2)}. Correct.
So q_0(K) = n/α(K).
7. **6.9, 6.10.** The truncation argument at p = n/(n−2) is the same as for balls and is correct. In 6.10 I recomputed the fourth-order term: κ_4 = E U_1⁴ − 3E U_1²U_2² (cube: 1/5 − 1/3; cross-polytope: ratio 24 : 4, so κ_4 > 0), and H(e_1) = (n−2)(n−1)n(n+1) + 3n(n−1)(n−2) > 0; the spherical means of H vanish by homogeneity −n−2 ∉ {0, 2−n}. Correct.
8. **Proposition 5.** The three regions of t; the measure m|K_2|ϱ^{m−1}dϱ; G(τ) → 0 by dominated convergence (this needs M_0u ∈ L^p, true for p > 1) and ∫_0^{2T}G = o(T). Correct. This is the reason why Lerner's inequality can fail without a fixed point: u(y)1_{|t|<T} is almost fixed in L^p although the limit T → ∞ leaves L^p.
9. **Theorem 4.** 8.1: the normalized cylinder is isotropic, g = v∗ϕ is smooth and superharmonic. 8.2: the facts (i)–(iii) about a uniform point of a ball whose boundary contains 0 are right (Monte Carlo in dimensions 3–5 agrees); all inequalities go in the needed direction. `a2_lemma82.py` computes A_rh by an independent one-dimensional quadrature: for n = 20000 the values with cut-off are 1.322, 1.681, 2.224 at z = 1.1, 1.3, 1.5
(claimed ≥ 1.2); interval evaluation of the constants at n = 20000 and 10⁶ confirms ≥ 0.23, 0.99, 0.93, 1.2, σ(I) ≥ 0.1, 0.6 and (n−1)δ_n ≥ 13. Each of these bounds is monotone in n in the right direction or, for (1+Λ^{−1})^{−n}, bounded below by its limit e^{−1/2}; so the case n ≥ 20000 follows. 8.3: exterior Poisson kernel (|x|²−1)|x−ξ|^{−n} for normalized measure, minimum principle on exterior domains, scaling to R = R_*. 8.4: n(n−3) = (n−1)(n−2) − 2. Correct.
The proof of Theorem 4 needs only Theorem 1, Proposition 5 and Section 8.
10. **Consistency tests that could have refuted the statements.** For balls all bounds become equalities. For the cylinder 1 + 2/α ≤ (n−1)/(n−3) is the same as α ≥ n − 3, which is proved separately. For product bodies p_0(K) ≤ min p_0(K_i) does not conflict with p_0(K) ≥ n/(n−2), because d/(d−2) > n/(n−2) for d < n.

**Numerics.** `a2_alpha.py`: own discretization of the max-linear problem for α(K) of the cylinder (jumps scaled with |x|, 17 radii). n − 2 − α ≈ 0.146, 0.179, 0.185, 0.190, 0.205 for n = 5, 11, 12, 13, 20; the bias measured on the ball is 0.002, 0.009, 0.016 for n = 5, 13, 20. The threshold 2/(n−1) is passed for n = 13 and 20 (also after subtracting the bias), not decided for n = 12. This agrees with Section 9.

## II.3 Novelty

The exponents p_0(K), q_0(K) are from arXiv:1908.08487v1 (Introduction). In the searches of I.5, and in additional ones for fixed points of maximal operators of convex bodies, nothing on p_0(K) for n ≥ 3, on a relation between p_0 and q_0, or on an interval of exponents without fixed points and without Lerner's inequality was found. **Theorem 3(a), (b), the equivalence with Lerner's inequality in 3(c), Proposition 5, Theorem 4: NEW AS FAR AS WE CAN TELL.**
Known or implicit: the function lim M_0^N1_B, that it is a fixed point and that it is minimal up to rescaling (Theorem 1(b)) are in Section 2 of that paper; condition (5) and (5) ⟹ (3) are implicit in its Section 3 (the author says so).

## II.4 Required fixes (all editorial)

- **G1.** Delete the 17 stray line-number prefixes (lines 10, 25, 34, 55, 68, 77, 89, 101, 112, 269, 278, 289, 298, 309, 319, 329, 339 of the raw file).
- **G2.** Credit Theorem 1(b) (limit of the iterates, minimality) to Zbarsky, Section 2; the "Verdict" in Section 11 calls it only "not found in the literature in this form".
- **G3.** Section 11, "the works citing Zbarsky's paper (two were found)": there is a third one, arXiv:2612.32660v1 (cites it in passing).
- **G4.** Sheet text: add "(q_0(K) = ∞ if there is no such p)" to the definition of q_0(K), because finiteness of q_0(K) for all K is not claimed (Section 10, item 4); replace "is open" in the last sentence by "is not known to us".
- **G5.** If Part 2 goes on the sheet, the paragraph "What remains" of `constructor_A.md`, Section 15, must be replaced (see F2).

## II.5 Wording accepted for the sheet (second item, after the item of I.8)

> **Other convex bodies.** For n ≥ 3 let p_0(K) be the supremum of the exponents p for which Lerner's inequality holds for M_0, and q_0(K) the infimum of the exponents p for which M_0 has a nonzero fixed point in L^p(ℝⁿ) (∞ if there is none). Then the inequality holds for all 1 < p < p_0(K), and 1 + (2/n)q_0(K) ≤ p_0(K) ≤ q_0(K), q_0(K) ≥ n/(n−2). In particular p_0(K) > n/(n−2) if and only if q_0(K) > n/(n−2),
> which holds for generic K by Zbarsky's theorem, for example for the cube. The two exponents can be different: for K = B^{n−1}×[−1,1] and all sufficiently large n (n ≥ 20000 suffices) p_0(K) ≤ (n−1)/(n−3) < q_0(K); so for (n−1)/(n−3) ≤ p < q_0(K) there are no nonzero fixed points in L^p and Lerner's inequality fails. We do not know whether p_0(K) = q_0(K) for all K ⊂ ℝ³, or for the cube.

The label "verified" may be used for this item only after a blind reconstruction of its main statements is recorded.

---

Completed 21:20 PT, Monday 21 December 2026.
