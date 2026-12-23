Curated by Paata Ivanisvili

# Paper audit 2 — "One force, one solution in weak disorder: global solutions of the random Hamilton–Jacobi equation in dimensions three and higher"

22 December 2026; first version 04:00 PT, final version 04:15 PT, Section 5 corrected 04:16 PT (what was and was not opened). Audited file: `main.tex`, 760 lines, 19 pages, md5 88484f9aa789c6062d1587f9d00fdb3f (the same at the start and at the end). The report of the first auditor was not opened.

## 1. Verdict

**ACCEPT WITH FIXES: 0 FATAL, 0 MAJOR, 10 MINOR.**

- **Every proof was read line by line and every step was derived again. All proofs are complete and correct.**
- This includes the statements that had no second check before: **Theorem 2 for all 0 < β < β_c (Section 6): proof complete and correct**; Theorem 1(i) with one constant m(d) (Lemma 5.4): proof complete and correct.
- The main theorem answers the source question for this class of forcings (Section 4 below).
- No earlier work contains the results. One credit is missing: the existence of the one-sided polymers in (vii) for a fixed velocity is in the preprint of Li that the paper cites for solutions (issue 1).
- All fixes are in `code_audit2/fixes.diff` (md5 1e8d42ce9ac8039f1d2d6653fac775f9; `patch -p1` in the paper folder). Tested on a copy: three runs of pdflatex, no warning, no overfull or underfull box, 19 pages; the changed pages were looked at.

## 2. Issues (all MINOR; exact old and new texts in the diff)

| No. | Place | Issue | Fix |
|---|---|---|---|
| 1 | 1.4, "The conjecture" and the last paragraph | (ii)–(vii) are called new. But Li, arXiv:2611.08355, Theorem 3.5, proves in every dimension, for each fixed velocity, the existence of consistent one-sided polymers with that asymptotic velocity. Only the uniqueness, the list of all one-sided polymers, and "all velocities on one event" in (vii) are new | cite Theorems 3.1 and 3.5 of Li; claim "(ii)–(vi), the uniqueness and the description of all one-sided polymers in (vii)" |
| 2 | Abstract | "Let β be below the critical value" includes β = 0, where the claim "for some Ψ almost sure convergence fails" is false (heat equation) | "Let 0 < β < β_c, where …" |
| 3 | 1.1, last paragraph | "Gaussian potentials that are white in time and of finite range in space" is wider than the theorem, which needs a bounded kernel φ ≥ 0 of compact support. The mode of convergence as t → ∞ is not mentioned there | name the kernel; one sentence that points to the discussion after Theorem 1 and to Theorem 2 |
| 4 | after Theorem 3; 1.4, "Factorization" | In the source the two factors are limits for infinitely long paths; in (W2) they belong to time intervals of length √T. The difference matters: with the infinite limits the formula fails in L¹ between the L² threshold and β_c (see Section 6). Also missing: the factorization formula for the parabolic Anderson model, Hurth–Khanin–Navarro Lameda, arXiv:2605.09377 | say it; add the reference |
| 5 | 1.4, "Moments" | The theorem of He is for smooth radial φ | add these words |
| 6 | 1.6 | "Sections 4 and 5 use only (W1)–(W3), …": Lemma 4.1 also uses Lemma 2.1 (bounded time intervals) | add it |
| 7 | 2.1 and the strong Markov property in 2.3 | The Chapman–Kolmogorov equation is used at stopping times in Section 3, but is announced for all times only in Lemma 4.1, whose proof uses Section 3. No gap: Lemma 2.1 and dominated convergence already give it for all s < r < t, x, y at once (the suprema of the two kernels over unit balls in the middle variable have L² norms ≤ Ce^{−c\|z\|²}) | say this in 2.1 |
| 8 | Proof of Theorem 2, construction of a | "r\|a′(r)\| ≤ Ck^{−2} on [R_k,2R_k]" makes no sense for k = 0 | "for k ≥ 1" |
| 9 | Remark 7.1, (W3) | "E[F_β²𝒪_β] is bounded" uniformly in n is not clear for an arbitrary basis; it is true for n ≥ n(𝖰), because the expression converges as n → ∞ to the one with ∫R(X_r−X′_r)dr, and this is enough | say it |
| 10 | Remark 7.3 | "interior of the L² region" is not defined; Reitzner's theorem is stated for finite intensity measures | give the condition of the sheet; "applied to the points in a large ball" (partition functions increase with the ball, so negative moments pass to the limit) |

## 3. The proofs

| Statement | Verdict | What was derived again |
|---|---|---|
| (2.1)–(2.8), Lemma 2.1 | correct | Second moments, shears, Mehler operators and Nelson's inequality; the bridges to (y,t) and (y′,t′) up to the time t_* have total variation distance ≤ Cδ^{1/2}, removing the noise after t_* costs δ^{1/4}; Kolmogorov in dimension 2d+2 |
| Proposition 3.1 (p* ≥ 1+2/d; strict below β_c) | correct | Step 1 (h_T tends to 0 at infinity); Step 2 (a_{j+1} ≤ ℓ_j+a_j/8 and p′ < 3); Step 3 (P(E_1) ≥ ℓ_j/4 ≥ U^{−p}; w_1 can be chosen measurably); Steps 4–5 (size-biased law; G_j are independent with equal probabilities because they depend on W⁰ in disjoint time intervals and on increments of X; ϱ ≥ cu^{1−p}); Step 6 (ε does not depend on m); Step 7 (1−e^{−2}−9/30 ≥ ½; exponent 1−(p−1)d/2 > 0). The second claim follows by hypercontractivity |
| (W1) | correct | Splitting by the event that the two bridges stay apart in ((½−δ)T, T/2); the claim limsup{…} ≤ ε(δ): first k → ∞, then Λ → ∞, then δ → 0; g_T ≤ C_δ+½g_{T/2} |
| Lemma 3.2, (W2) | correct | Step 1: Z and H_r are independent, ‖sup q_r(Q_z)‖_p ≤ C(k′)^{−d/2}e^{−\|z\|²/(Ck′)}, sum ≤ Cτ^{1−χ}; Step 2: density of the two ends; Step 3: Cameron–Martin; θ = min{(χ−1)/(2p), ½} |
| (W3) | correct | G′ = γE𝒪_γ by integration by parts; Poincaré and Chebyshev give −(1/G)′ ≥ ρ/(4β′) on [β₁,β′]; choice of γ ∈ [β,β₁]; Jensen, isoperimetry, Mehler, Fatou; all constants independent of n and 𝖰 |
| Lemma 4.1 | correct | Shears reduce every unit cube of parameters to ≤ C⟨z_Q⟩² normalized cubes; m₀ = 2d+5 suffices |
| Proposition 4.2 (main step) | correct | Step 1: both conditions with conditional probability ≤ δ/2. Step 2: overlap e^{−3C_*²}/16. Step 3: (4.4) block by block, Gaussian bound for the far points, at most 4^{n+1} pairs of sets, supermartingale, 1/200−(1−1/e)/32 ≤ −1/100. Step 4: conditional mean of G_i is 1−κo_i, second moment ≤ 1; no assumption on bad levels is needed. Step 5: moments of r̂, truncation at λ = T^{c₃/2}. The order C_*, δ, q, i₀, T₁ is consistent (c₃ depends on C_* only) |
| Lemma 4.3 | correct | Lattice of polynomial size, C₀ chosen after its size, Borel–Cantelli over T = 2^k; dyadic chain of distances for the general case |
| Lemmas 5.1–5.4 | correct | ∑2^{−i/4} < 7; in 5.4 the errors are O(L^{−2}·L²) = O(1) in the exponent with D₀ = C₁L⁸, and all parameters are ≤ CL⁹, so m depends on d only |
| Theorem 1 (i)–(vii) | correct | (i), (ii) and the passage to the limit that gives (5.1); (iii) tightness by Lemma 5.3 with t₂ > max(t,t₁), uniqueness by the law of large numbers (5.2); (iv) every v₀ in the support equals b; (v) Gaussian exponents and the choice of ε after η; (vi) 2γ−1 > σ, γ(2−σ) > 1, T₁ = ¼t^{2(1−γ)}; (vii) h is a positive solution, law of X_s/s. Arbitrary dependence of u on the noise is allowed: all arguments are for one fixed realization |
| Convergence in probability as t → ∞ (after Theorem 1) | correct | (v) and stationarity of the noise in time; the event of (v) serves all Ψ |
| **Lemma 6.1** (new, not seen before) | **complete and correct** | Step 1: the cross ratio (6.1), both cases (v a positive multiple of y or not). Step 2: density of the functions φ∗h in C₀ (the Fourier transform of φ is real analytic and not zero). Step 3: Cameron–Martin shift; the shifted ϱ_v(0) converges in probability to the quotient with e^{g_h}; the laws are equivalent |
| **Lemma 6.2, Theorem 2** | **complete and correct** | Almost independent times (choose n, then L); t_k depends on Ψ in B(0,2R_{k−1}) only, R_k is chosen after t_k; exceptional probabilities 5·2^{−k}; distance to the profile of 𝒦_{v_k} at most 3/2 |
| Remarks 7.1–7.3 | outlines, plausible; no error found | second moments, T^{−(d−2)/8}, the rates of tilted walks, H(λ), exponential local time on ℤ^d, the Poisson second moment |

`code_audit2/check_identities.py` checks the algebraic identities and numerical constants used above (all tests pass).

## 4. Does the main theorem answer the source question?

Source: Hurth, Khanin, Navarro Lameda, Nazarov, J. Stat. Phys. 190 (2023), Section 1; the quotation in the paper is verbatim. It names neither a class of potentials nor a mode of convergence.

**Yes, for Gaussian forcing that is white in time and mollified by a bounded φ ≥ 0 of compact support, for every β < β_c:** existence and uniqueness for all b at once and for fixed realizations of the noise; attraction of all data b·x+Ψ(x), Ψ sublinear, in probability as t → ∞, almost surely in the pullback form, and almost surely as t → ∞ for |Ψ| ≤ A(1+|x|)^σ, σ < 1. The remaining reading (almost sure convergence as t → ∞ for all sublinear Ψ) is false by Theorem 2. Forcing that is correlated in time, which belongs to the general Conjecture 1 of Bakhtin and Khanin, stays open; the paper says so. The paper claims no more than the sheet N214, except for the extension of Theorem 2 to all β < β_c, which is proved.

## 5. Citations

**Opened and compared (statement, numbering, hypotheses):** HKNN (quotation; role of the factorization formula); BCK (Theorem 3.1, pullback attraction); BL19 (Theorem 3.1); BK18 (Conjecture 1; Conjecture 2 (1)–(3); Section 2, "also can be proved" and "real meaning"; Section 3); HKN26 (Theorems 2, 3, class of data, expected extensions, "At present there are only few mathematical results supporting this conjecture"); Li26 (Theorems 3.1, 3.2, 3.5); Ch26 (Theorems 1.2, 1.7, Conjecture 1.16 in Section 1.3); JKKM26 (Theorem 4.3); BLM24 (Theorem 2.3, Remark 4); CCM20 (Theorem 1.3); CNN22 (Section 1.2, Theorem B.1); MSZ16 (Theorems 2.1, 2.2, Corollary 2.3); Dun20 (Theorem 1.1); Jun25 (Corollary 1.3); JL25 (Theorem 2.1, Corollary 2.8); JunJ (Theorem 1.2, Corollary 1.5); JL26 (Section 1.3); JL26b (Proposition 1.1, Section 1.4); JN25 (Theorem 1.2); Sin (Theorem 2: L² region, |y−x| ≤ A√n); Var06 (Theorem 2.3); LZ19 (Theorem 1.1); Rei13 (Theorem 1.1); He26 (Theorem 1; the number 1+2/d does not occur there); He26b (Theorem 1, conditional on existence at the boundary points).

**Abstract and introduction only:** DGRZ21, RAS26, BK07 (each cited in one general sentence).

**Bibliographic data:** all 22 published items agree with Crossref; the paper numbers 61 (MSZ16) and 96 (Rei13), which Crossref does not give, agree with zbMATH. The titles and numbers of the preprints agree with arXiv or with the files.

**Not opened, because the publisher or the repository refused access:** Kif (the content agrees with the description in HKN26; the number "Theorem 2.7" is not confirmed); Wid63 (attribution as in LZ19); Nel (standard theorem); NL20 (the link resolves to the repository of the University of Toronto, but only an access check was shown, so neither the title nor the content is confirmed by me). I propose no change for these four; the writer should confirm the number in Kif and the record of NL20.

## 6. Novelty

Searched on 22 December 2026: arXiv (21 queries: directed polymers and weak disorder, one force–one solution, global/stationary solutions and invariant measures of the stochastic heat equation, random Hamilton–Jacobi equation, infinite-volume and semi-infinite polymers, negative moments, Martin boundary, factorization formula, KPZ in d ≥ 3, authors), Crossref, zbMATH, HAL, DataCite with Zenodo, the full index of World Research State (12,195 titles, and a search for works that start from one of the 17 cited arXiv papers), Hexagon (6,064 works).

- Nothing found on uniqueness or attraction for d ≥ 3 beyond the works that the paper cites. (W3) for all β < β_c in this model: not found; for polymers on ℤ^d some negative moment is known (Junk; Bazaes–Mukherjee, arXiv:2212.06029), and all of them under a concentration property (JN25, cited).
- Missing references: only arXiv:2605.09377 (issue 4).
- *Optional, for the writer:* `targets/polymer-uniqueness-weak-disorder/remark_L1_failure.md` (second reading: VALID) shows that between the L² threshold and β_c the factorization formula with the two infinite limits fails in L¹. One sentence after (W2) could say so. It is not in my diff, because it belongs to N215.

## 7. House style

Author line and pdfauthor are exactly "Curated by Paata Ivanisvili"; the disclosure sentence occurs exactly once, in the unnumbered Acknowledgments; no other product, company, model or assistant names, no e-mail addresses, no internal jargon. "As far as we know … are new" stands where novelty is claimed. No unused or missing references. Compiled from the source: no warnings, no overfull or underfull boxes.
