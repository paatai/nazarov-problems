Curated by Paata Ivanisvili

# Paper audit 2: `paper/almost-centered-lower-bounds`, draft 1

- Audited file: `main.tex`, md5 `f7157c844c52eacd46ab63b4855bbe1e` (06:48 PT, 22 December 2026; 18 pages, 938 lines).
- Written 06:58–07:20 PT, 22 December 2026, before the report of audit 1 was opened.
- `code_audit2/fixes.diff`: md5 at the end of this file. It was tested: `patch -p1` applies, three runs of pdflatex without warnings, 18 pages.

## Verdict: ACCEPT WITH FIXES — 0 FATAL, 0 MAJOR, 4 MINOR

All proofs were derived again by hand, line by line. All of them are complete and correct. No constant, exponent or sign is wrong. The four fixes concern the description of the problem sheet, one credit, and the constants in the abstract.

## 1. Statements that had fewer than two checks

| Statement | Proof |
|---|---|
| Theorem 3(b), every K | **Complete and correct.** a+rK ⊂ x+(1+λ)rK if ‖x−a‖_K ≤ λr, so M_λf ≤ (1+λ)^n M_0f, and the two lines follow for every K. The case p = n/(n−2) for balls: ∫u_R^p = \|B\|(1+n log R); far part ≤ C R^(2p+n−np) = C, since (n−2)p = n. |
| Theorem 5 (inradius ϱ_K, μ = min(1, λϱ_K)) | **Complete and correct.** The shift has the length μr; its K-norm is at most μr/ϱ_K ≤ λr. In Proposition 3.1 the bounds \|v\| ≤ μr ≤ √t and μ ≤ 1 are all that is used, and Proposition 4.1 does not contain λ. ε = μ/(2C_p) gives μ²/(4C_p). |
| Proposition 9.1 | **Complete and correct.** Lower bound: μ² = min(1,(n+2)λ²). Upper bound: α = ½(1+3/p) for p > 3 and α = 5/6 for p = 3, n ≥ 4; in both cases α(n−2)p > n. If nλ² > c, Theorem 2 gives a function with a bounded quotient. Only n = p = 3 is excluded. |
| Lemma 9.2 | **Complete and correct**, details in Section 2. The numerical test agrees with the order nλ² and, for large n, with the constant α/(2(1−α)) that one expects from Taylor's formula. |
| Remark 5.1(a), (b), (c) | **Correct.** (b): for x = 1+s the best interval has its left end at 0; M_λf = (1+λ)/(2(1+s)), and the difference of the p-th powers is (2/(p−1))((1+λ)/2)^p. (c): ‖M_λq−q‖_3^3 ≤ ‖M_λf−f‖_p^p with q = f^(p/3), hence the power λ^(6/p). |
| Remark 8.6 (p_0(K) ≤ n/β for bodies close to a ball) | **Complete and correct.** For r ≤ s_0 Taylor's formula with ΔF < 0; for r ≥ s_0 comparison with the averages over balls, which decrease with r; the difference of the two averages is at most r^(−β) times a quantity that tends to 0 with η. min(1,F) is then a fixed point of M_0 in L^p, p > n/β. |

## 2. Line by line

**Section 2.** ϱ_K² = n+2, 3 and (n+1)(n+2)/(2n) for ball, cube and cross-polytope: correct (second moments R²/(n+2), a²/3, 2R²/((n+1)(n+2))). Lemma 2.1: Borell's lemma for the seminorm |Sw|, then Minkowski and a shift of x for fixed w. Lemma 2.2: 2ψ(0)/|ξ| by the second mean value theorem; ψ(0) is bounded because 1 ≤ Cψ(0)s_0³ and s_0 ≤ e/(2ψ(0)). Lemma 2.3: (i) Gaussian integration by parts; (ii) duality; (iii) the exponent is 4|z|²/t − 2|z|²/t ≤ 2, the root gives e. Lemma 2.4: time reversal of (X_s) under the product measure; sup over t of P_{2t}f is a mean over β of the maximal function of the martingale; (iii) by the Burkholder–Davis–Gundy inequality and Jensen's inequality for q/2 ≥ 1; no constant depends on n. Lemma 2.5: (ii) t(t/2)^(−1/2) = 2(t/2)^(1/2); (iii) a(4^k) ≤ 2a(t) on [4^(k−1), 4^k] and log 4 > 1.

**Section 3 (Proposition 3.1).** Inequality (3.1) holds for every fixed v and every x, so v may depend on x and t. I_1: replacing w by −w and then x by x+rw gives the symmetric formula; the elementary inequality for |ξ|^(p−1) has the factor p−1; Hölder with p/(p−2), p, p. I_2: W⟨v,∇A_ru⟩ = με|F|^(p−2)⟨F,A_rF⟩, error C_pμε²a(t)^(p−1)a(t/2). I_3: D²A_ru = P_{t/2}(A_rD²u_{t/2}); ½μ²ε²t · e · (4/t) = 2eμ²ε². Integration over dt/t: the measure is invariant under dilations; 𝓑 is finite by Lemma 2.5(i), so the terms may be subtracted. Right side: exponents p, p/(p−3), p/2 (p = 3 included). No use of a maximal theorem for the averages A_r.

**Section 4 (Proposition 4.1).** Step 1: {m* > α} ⊂ {σ_α < T} ⊂ {m* ≥ α}; optional stopping gives equality outside countably many α; the integral over α gives E[(m*)^(p−1)(m*−m_T)] = (1/p)(E(m*)^p − m_0^p); (4.1) uses that s − c s^(1−p) increases. Step 2: the four differences add up; the hypothesis is used for r = 2^k only. Step 3: σ = 3·4^(k−1). Step 4: s = 2σ; the L² norm of R_σ is at most C√σ/ρ by Lemma 2.2, the L^(2p) norm at most C_p by Lemma 2.3(ii); 1/p = (1−θ)/(2p)+θ/2 gives θ = 1/(p−1); the sum over k converges geometrically. P_Tf → 0 in L^p.

**Section 5.** The two cases C_p𝓑 ≤ ½‖f‖ and C_p𝓑 > ½‖f‖; (α+β)^p ≥ α^p+β^p; the case p < 3 by f^(p/3). Correct.

**Section 6 (Theorem 2).** Lemma 6.1(i): limits of S_i with r = 0 and r > 0. (ii): the integral of 1_{P_δ}−θ over an interval is at most δ; for every S and x' at most L intervals; the sets {M1_G ≥ s'} are bounded, so the limit δ → 0 gives the level s. Lemma 6.2: k applications, then (i). Proof of the theorem: θ^(−k) ≤ 1/(θt) for θ^k ≤ t < θ^(k−1); the part t < θ^N is C p θ^(N(p−q))/(p−q). Slabs in one direction suffice, because only convexity of S is used.

**Section 7.** (7.1): position of maximal determinant; B ⊂ K ⊂ nB. Lemma 7.1: gain (4/s)^nδ, Taylor estimate with C(s)r², r = √η λ gives |∇u| ≤ C(s)√η; (iv) uses A_sg ≤ M_λg twice and |g−m| = (g−m)+2(m−g)_+. Theorem 3(a): x+rK ⊂ y+5rK for y ∈ x+4rK; the sum over 2^k ≤ F(y)/c_0; |P_k∩(x+2rK)| ≤ 8κ|2rK| and |(x+2rK)∖Q_k| ≤ 16κ|2rK|; 16κ5^n = ½(5/16)^p ≤ ½; at the end 2^p·16κ5^n(8/5)^p = ½. Both uses of Vitali's lemma are correct (the radii r(x) are bounded for fixed k). Lemma 7.2: case λ > ¼ by Jensen; Poisson kernel (7.5); Hölder with 1/α and 1/(1−α); first-order term vanishes since ∫e = 0; n ≥ 3 is used for ∫s^(n−3)ds and for (3ρ)^n ≤ 9ρ². Theorem 3(c), (7.8): correct; for every p ≥ 3 the dimension n = 4 is admissible, so λ² in (1.4) is best possible.

**Section 8 (Theorem 4).** Lemma 8.1: mollification, F̂ = the superharmonic representative. (8.2)–(8.3): K_t increases because 0 ∈ v+λK. Lemma 8.2: signs checked with Green's formula; for polytopes at most one term of Ψ_t is different from 0 (Hoffman's bound), |∇Ψ_t| ≤ Cλ, |ΔΨ_t| ≤ Cλ/D, and the cut-off near the (n−2)-faces costs C λ s^(−1) s² → 0, so there is no singular part there. Lemma 8.3: ∫Ψ_tΔF ≤ 0; the passage to general F uses Lemma 8.4, which does not use Lemma 8.3. Lemma 8.4: 1/D_t ≤ 1/|y''| for the (n−2)-plane through the nearest face; potential bound C s log(2/s) uniformly in ξ; comparison with the potential of a uniform measure on B(0,R). Proposition 8.5: the case m ≤ 1 by Jensen; for m > 1 the strict concavity term c_θQ absorbs CλQ^(1/2); for polytopes Λ is chosen after the constants, then λ_0. Theorem 4: F_j is relatively compact in L¹(RK), because ∫φ(F_j−A_sF_j) = ∫(φ−A_sφ)F_j ≤ C s²; the limit F satisfies A_sF ≤ F, F̂(0) ≤ 1 and A_1(F^θ)(v) ≥ 1+2Cω(λ), a contradiction to Proposition 8.5. The order of the constants is correct, and the range λ_0 < λ ≤ 1 is covered by Theorem 2.

**Section 9 (Lemma 9.2).** Moments of ζ: 1·3⋯(2k−1)/(n(n+2)⋯(n+2k−2)) ≤ (2k)!/(2^k k! n^k). (1−α)(1+β) = 1 and (1−α)β = α, so the exponent is at most (1+β/2)nτ². J_1 ≤ 9ρ² ≤ 3ν; J_2 ≤ 1+3C_2ν; J_3 = 0 for n ≤ 4; for n ≥ 5 the function s^n e^(C_1ν/s²) has its maximum on [2ρ,√ν] at an end point, the values are (4e^(C_1/2)ν/n)^(n/2) and e^(C_1)ν^(n/2), and (bν)^(n/2) ≤ bν 2^(2−n) for bν ≤ ¼. Correct; c = 1/(4b) ≤ 1/16.

**Numerical test** (`check_joint.py`, `check_joint.txt`; evidence only): the supremum of (A_R(u^α)(a)/u^α(x) − 1)/(nλ²) over a finite set of balls, n = 3, 5, 10, 40, 160, nλ² = 0.001, 0.01, 0.05, two superharmonic functions u: between 1.2 and 2.0 for α = 0.7, between 2.6 and 4.0 for α = 5/6, between 10.0 and 12.1 for α = 0.95; no growth with n.

## 3. Points named in the task

1. **Part A5 of the target (endpoint p = n/(n−2)).** The draft does not contain it and does not name it. On the sheet it is item (xv): for radial non-increasing functions the order is λ, and for all f there is a quantitative form of Korry's theorem. Fix m1 names both as not included, with the reference to the sheet.
2. **Abstract against the sheet.** Compared with items (ix), (xii), (xiv) and (xvi). All statements agree: the bound (1+c_pλ^(2max(p,3))), the bound c_pλ² for p ≥ 3 and its optimality, c(n,p)λ² for every K, p_0(K) = n/(n−2) for balls and n ≥ 3, no decay for p < p_0(K), order λ² for C³ bodies and at most Cλ² log(2/λ) for polytopes if p > p_0(K). One precision is missing: for general bodies the constants depend on K (the sheet says so, the abstract does not); fix m4. That the statement for p > p_0(K) is empty if p_0(K) = ∞ is said in the introduction directly after Theorem 4, not in the abstract; this is acceptable. Length of the abstract with the fix: 1751 characters.

## 4. Fixes (all MINOR; exact texts in `code_audit2/fixes.diff`)

- **m1, Section 10, (2).** After "It lies between λ² and λ." add: item (xv) of the sheet has two partial results which are not included (radial functions that do not increase with |x|: the order is λ; all f: a quantitative form of Korry's theorem). Add also that the order is not known for other bodies with p_0(K) < ∞ and p = p_0(K); the sheet lists this as open, the draft does not.
- **m2, Section 1.3, last paragraph.** "The problem sheet contains the first three of them" is outdated: since 06:53 PT the sheet also contains Theorem 4 (item (xvi)). New: "contains Theorems 1–4". The list of new results should name Theorem 5, too.
- **m3, Section 1.3, "The centered operator".** For n ≥ 3 and p close to 1 the inequality for M_0 was known before [CLI]: it follows from the lower bound for M_1, as noted in Section 1 of Ivanisvili–Zbarsky and in Section 1 of Zbarsky. Credit added.
- **m4, abstract.** "with constants that depend on K and p" added to the sentence on p > p_0(K).

## 5. Credits, citations, form

- Quotation from the source: identical with the arXiv version. Theorem 1, Section 2, Lemma 1, Theorem 2, Corollary 1 of the source have these numbers and contents.
- Zbarsky: Theorem 1 (n ≤ 2, all K, all p) and the definition of p_0(K): correct. Lerner 2026: restricted reverse weak-type bound for cubes: correct. Pan–Dong: metric measure spaces with the Besicovitch property: correct.
- Companion texts: [CLI] Theorems 1 and 2 (ellipsoids, p ≥ n/(n−2)), Proposition 4; [UMD] Theorem A, Theorem I (order λ), Section 11, Section 12 (item 5); (i)–(iv) of Section 1.3 agree with Theorem E, item (vi) of the sheet, Theorem F(c) and Theorem F(d). Item (ix) of the sheet: correct.
- Bibliographic data: 16 entries compared with Crossref, 3 with arXiv; no error found. Korry, Hoffman, Stein (1982), Burkholder–Davis–Gundy and the books were not looked up again.
- Form: author line, PDF author, one disclosure sentence, no other names, no working files or internal words; every reference is cited; no undefined label; the text of `main.pdf` is that of `main.tex`. Pages 1–4, 13, 16 and 17 were looked at as images: no fault.

No stronger statement is proposed; there is no optional diff.

md5 of `code_audit2/fixes.diff`: `5169e2b21d8ff4dd3317a0d46e904995`
