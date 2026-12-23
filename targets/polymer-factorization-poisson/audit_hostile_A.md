Curated by Paata Ivanisvili

# Hostile audit A — polymer-factorization-poisson/constructor_A.md (problem N215)

Audited file: `constructor_A.md`, md5 c832a5ddd3b8c1b1b715716abd0c6fbd (checked). Audit of this target started 22:43 PT, 21 December 2026.
No blind file was read. Third-party papers were read in /tmp. Code: `code_audit_A/`.

## 0. Verdicts

| claim | verdict |
|---|---|
| **Theorem 1** (tilted factorization at all endpoints, L¹ error ≤ C(t−s)^{−(d−2)/(d+2)}) | **VALID** |
| **Theorem 2** (untilted, ≤ C(t−s)^{−(d−2)/(d+2)}+C(\|y−x\|/(t−s))^{(d−2)/d}) | **VALID** |
| **Theorem 3** (failure along ballistic rays, c(a) > 0) | **VALID** |
| Sections 8, 10, 13 (match, credit, sheet text) | VALID WITH FIXES G1–G4 (wording and credit only) |

I checked every line of Sections 2–7 and found no mathematical error. The exponents are not optimal; a half-page argument improves both (Appendix; mine, unaudited).

## 1. Required fixes

**G1 (scope).** Section 8, last sentence: "This removes the item 'non-Gaussian fields, for instance rates for the Poisson environment' … for fields that are independent in time." Too much. The theorems treat one environment: the Poisson measure with unit intensity and the indicator of a ball. Other non-Gaussian fields occur only in Remark 9, which is explicitly not claimed. Write: "This settles the Poisson environment; other non-Gaussian fields independent in time (marked shot noise, Remark 9) should follow by the same proof but are not written out." Keep
"other non-Gaussian fields" in the list "Still open" on the sheet. Also say once that ξ(x,t)dt = η(dt×U(x)) is a generalized field (a point measure in time), not a random function of t.

**G2 (credit).** The statements without a rate do not depend on the unrefereed deposit. Vargas 2006, Theorem 2.9 (L¹ form with infinite factors, applied with y = x), the shear invariance of the Poisson measure (Comets–Cosco, (4.1.3)–(4.1.5)) and a Cameron–Martin estimate give, in a few lines, the tilted factorization at all endpoints and the untilted one for |y−x| = o(t−s), in the whole L² region (this derivation is in `catalog/recheck/sweep2_F.md`, N215). Section 10, "**Not new**", and the paragraph *Credit* on the sheet must say this.
Also: a polynomial rate at the diffusive scale with an exponent depending on β is implicit in Vargas's proof (his (3.15), Hölder's inequality and P^{br}(overlap in the middle window) ≤ Cℓ^{−(d−2)/2}); Cosco–Nakajima–Nakashima say of their Gaussian Theorem B.1 that its new points are exponents which do not depend on β and the larger range. So "new" are the β-independent rates in the Poisson case and Theorem 3, and the step from the Gaussian case is routine, because all second moments coincide after β²R → λ²v.

**G3 (sheet, "Proof in brief").** "the L² error is an expectation of e^{λ²·overlap} … which is O(τ^{−(d−2)/2})": this is the *square* of the L² error.

**G4 (sheet, "Still open … the optimal exponents").** Replace by "the exponents were not optimized", or use the Appendix after an audit.

## 2. The points to be attacked

**(1) Lemma 5.** *Expansion:* e^{Γ(A_{0,τ}+A_{T−τ,T})} is the sum over configurations with all r_i ∈ (0,τ]∪[T−τ,T), so the difference is the sum over configurations with some r_i ∈ (τ,T−τ); all terms are ≥ 0. *Reflection* maps this set to itself and interchanges the cases r_i ≤ T/2, r_i ≥ T/2; factor 2 is right. *Long gaps:* the i gaps to the left of r_i > τ contain one ≥ τ/i ≥ τ/n; the n+1−i ≤ n gaps to the right have the sum ≥ T/2, so one is ≥ T/(2n). As j ≤ i < k, the gap j lies in the first chain.
*Factorization:* eliminating ρ_k has Jacobian 1; the first chain has k−1 ≥ 1 points (Lemma 3 applies with n → k−1), the second is 𝒦^{n−k+1}1(0) (equal to 1 for k = n+1); the powers of γ add up to −(n−1); T^{−d/2} cancels with q_T(0). At most n²(n+1) ≤ 2n³ triples. The sum over n converges because Γ < γ. Correct.
*Numerics* (`overlap_d3.py`, d = 3): τ^{1/2}·E^{br}_T[…] stays bounded for T = 40, 160, 640 and all τ ≤ T/4 (≤ 0.77 for Γ = 0.3γ₃, ≤ 95 for Γ = 0.8γ₃), and E^{br}_Te^{ΓA} → (E₀e^{ΓA_∞})², as it must.

**(2) Proposition 6(a), (b); the L² region.** 𝒴 = E[e_{0,τ}(B)e_{T−τ,T}(B)] is the conditional expectation: the factor e_{τ,T−τ}(B) is independent of 𝒢 and has mean 1 for each path. ⟨(𝒳_T−𝒴)²⟩ = ⟨𝒳_T²⟩−⟨𝒴²⟩, and both second moments are as stated (difference of two standard bridges = bridge of X). (b): the density h is right; given the endpoints the pieces are independent bridges. Hölder with κ₀ = γ/Γ gives exactly E e^{γ(N+N′)} ≤ M²; the other factor is E|h−1|^{2κ₁} by Cauchy–Schwarz. |h−1| ≤ C(τ+|W_τ−W′_τ|²)/T, and Gaussian moments of order 4κ₁ are finite. Correct.
*Openness.* γ_d is finite (E₀e^{γA_∞} ≥ e^{(cγ−C)t} for all t) and positive (Khas'minskii). γ_d itself is excluded, and {λ² < γ_d} is exactly the set where the martingale is bounded in L²: if E₀e^{γA_∞} < ∞, then u = Σγ^n𝒦^n1 is bounded by Lemma 2 and continuous, the partial sums converge uniformly on supp v by Dini's theorem, so γ^n‖𝒦^n1‖_∞ → 0, and since ‖𝒦^{n+m}1‖ ≤ ‖𝒦^n1‖‖𝒦^m1‖ the expectation is finite for some larger γ. So "whole L² region" is justified. For d = 3, γ₃ ≈ 8.642 (numerical), i.e. all β < log(1+2.94) ≈ 1.37, in particular all β < 0.

**(3) Lemma 7.** S is a translation in each time slice, so tubes go to tubes. Backward path: ω′_r = y−a(T−r)+W_{T−r}−x−ar = W_{T−r} since y−x = aT. The identities hold for every η and all truncation times, so they pass to the limits. Correct. The same constant for all endpoints is legitimate, because Theorem 1 is a statement about one-point laws.

**(4) Theorem 3.** The two truncated forward variables use η in (s,s+T/2], the two backward ones η in (s+T/2,t]; the *pairs* are independent and their joint laws are translation invariant; so ⟨ℋ_T⟩ is the truncated c(a). (d−2)/4 ≥ (d−2)/(d+2) since d ≥ 2. Constants do not depend on a. Step 2: Jensen's inequality conditionally on (F₁,F₂) needs only E G₁ = E G₂ = 1. ⟨e(ω)η(𝒜)⟩ = |𝒜|+λ|𝒜∩V(ω)| (exponential change of the Poisson measure). The first moment in z gives ar = 0. So c(a) > 0 strictly, for every a ≠ 0, β ≠ 0. Correct.

**(5) Lemma 8.** S = |a|^{−4/d}: S^{−(d−2)/4} = |a|^{(d−2)/d} and |a|S^{1/2} = |a|^{(d−2)/d}. D and D̃ are independent, so the second Hölder factor is (E|D−1|^{κ₁})^{2/κ₁}. The reflection maps drift a to −a. Correct.

**Other lines.** Lemma 1 (N(e^{2β}−2e^β+1) = λ²N), right continuity and domination, (2.1), (2.2), Lemma 2 (q₁(z−x) ≤ 2^{d/2}e^{R₀²/4}q₂(z) for |x| ≤ R₀; strong Markov property outside), (2.3), Lemma 3, Lemma 4 (numerically confirmed), choice of τ (≤ T/4 for all T ≥ 1), (6.1), consequences (a), (b): correct. β < 0 and β = 0 are covered.

**(6) Match with the question.** The source asks for the factorization "in the fully continuous case" for a field with sufficiently fast decaying correlations; the sheet makes this precise with sup_{|x−y|<(t−s)^σ} outside the expectation. For the Poisson environment the answer is yes in this precise form, for every σ < 1 and all small β. Not answered: fields correlated in time (shear invariance fails), general non-Gaussian fields, weak disorder beyond L². So the result is a second example, not a solution of the problem.

**(7) Credit, checked against the texts.** Vargas, Theorem 2.9: |y−x| ≤ A√t; L² with windows ℓ_t = o(t^a), a < 1/2; L¹ with infinite factors; condition λ(2β)−2λ(β) < λ(d), which is λ² < γ_d. Quoted correctly. Comets–Cosco, Theorem 4.3.1 and (4.1.3)–(4.1.5): correct. Deposit (DOI 10.5281/zenodo.24847035, 4 December 2026): Theorem 1.3 (L^p, 1 < p < q ≤ 2, disjoint windows, tilted for all x, untilted for |x| ≤ ε_tt), Corollary 1.4 (infinite factors, only E|…|^{p/2}), Theorem 1.5 (failure of the L¹ form at some points outside the L² region); no rates; it declares itself AI-made. Quoted correctly. Cosco–Nakajima–Nakashima, Theorem B.1: correct.

**(8) Novelty.** Searches (21 December, 22:44–22:50 PT): arXiv API (directed/Brownian polymer with Poisson/Poissonian, 13 entries; polymer with "local limit theorem"/factorization; polymer and stochastic heat equation postings since 1 November 2026, 22 entries), full texts of the four works above, of Junk–Lacoin (arXiv:2611.02998) and of the source. I found no rate for the point-to-point function in the Poisson case and no statement like Theorem 3. *Verdict:* rates and Theorem 3 new as far as I can tell; modest, since the proof is the Gaussian one with second moments instead of chaos kernels (it is simpler). The qualitative part is not new (G2).

## 3. Wording accepted for the sheet

> **Poisson environment: yes, with rates.** [Setting as in Section 13 of the target.] Let λ² < γ_d (this is exactly the L² region; it contains all small |β|). Then for t−s ≥ 1 and |y−x| ≤ t−s: ⟨|δ^{y,t}_{x,s}|⟩ ≤ C(t−s)^{−(d−2)/(d+2)}+C(|y−x|/(t−s))^{(d−2)/d}. So for this environment the formula of the Question holds for every σ < 1 with every θ < min{(d−2)/(d+2),(1−σ)(d−2)/d}. With point-to-line limits tilted by the velocity (y−x)/(t−s) the first term alone bounds the error at all endpoints. If β ≠ 0, the untilted formula fails along every ray y−x = a(t−s), a ≠ 0. The exponents were not optimized.
> *Credit.* Without a rate: Vargas (2006), Theorem 2.9, for |y−x| = O(√(t−s)); together with the shear invariance of the Poisson measure this gives the range |y−x| = o(t−s) (also claimed, with a version in the whole weak-disorder region, in an unrefereed deposit). New as far as we can tell: the rates, and the failure along ballistic rays. The proof is that of the Gaussian case.
> *Still open:* fields correlated in time; other non-Gaussian fields (marked shot noise that is independent in time should be similar); weak disorder outside the L² region.

---

## Appendix (the auditor's; not part of the audited claims; needs its own audit). Better exponents

Put ℓ_d(T) := T^{−(d−2)/4} for d = 3, 4, 5, T^{−1}(log(2+T))^{1/2} for d = 6, T^{−1} for d ≥ 7; κ_d(r) := r^{1/2} for d = 3, r(log(2/r))^{1/2} for d = 4, r for d ≥ 5 (0 < r ≤ 1).

**Proposition.** Let λ² < γ_d. In Theorem 1 the bound C(t−s)^{−(d−2)/(d+2)} can be replaced by Cℓ_d(t−s), and in Theorem 2 the bound can be replaced by Cℓ_d(t−s)+Cκ_d(|y−x|/(t−s)).

For d = 3 the exponents become 1/4 and 1/2 instead of 1/5 and 1/3. The proof uses only Lemma 1(i) and Lemma 4, so it holds for the Gaussian environment of the project's earlier paper on N215 as well (replace λ²v by β²R).

*(A) Tilt.* Claim: ⟨(Z^{∞,(a)}_{0,0}−Z^∞_{0,0})²⟩ ≤ Cκ_d(|a|)² for 0 < |a| ≤ 1. By Lemma 1(i) the left side equals 2E₀e^{ΓA_∞}−2E₀exp(Γ∫_0^∞v(X_r+ar)dr), since the difference of a path with drift a and an independent one without drift is X_r+ar. The density of X_r+ar at the times r₁ < … < r_n is ∏q_{ρ_i}(z_i−z_{i−1})·exp(a·z_n/2−|a|²r_n/4). By the symmetry z ↦ −z the factor exp(a·z_n/2) may be replaced by cosh(a·z_n/2) ≥ 1. Hence
 E₀e^{ΓA_∞}−E₀exp(Γ∫v(X_r+ar)dr) ≤ Σ_{n≥1}Γ^n∫_{r₁<…<r_n}E₀[∏v(X_{r_i})](1−e^{−|a|²r_n/4})dr = ∫_0^∞(|a|²/4)e^{−|a|²τ/4}E₀[e^{ΓA_∞}−e^{ΓA_{0,τ}}]dτ,
because 1−e^{−cr} = ∫_0^rce^{−cτ}dτ and the terms with r_n > τ sum up to the last bracket. By Lemma 4 this is ≤ C|a|²∫_0^∞e^{−|a|²τ/4}min{1,τ^{−(d−2)/2}}dτ ≤ Cκ_d(|a|)². ∎ (In d = 3 the order |a| of the square is exact: `tilt_d3.py` gives 2(E₀e^{ΓA_∞}−…)/|a| → 0.039, 0.46, 17.4 for Γ/γ₃ = 0.05, 0.3, 0.8.)

*(B) Decoupling.* Take τ := T/4 in Proposition 6. Claim: Q := ⟨(𝒴−Z(τ)Ẑ(τ))²⟩ ≤ CT^{−2}∫_0^T(1+u)min{1,u^{−(d−2)/2}}du ≤ Cℓ_d(T)². As in 6(b), Q = E[(h−1)(h̃−1)e^{Γ(N+N′)}]. Expand e^{ΓN}, e^{ΓN′} into chains with times r₁ < … < r_n < τ and r′₁ < … < r′_{n′} < τ (r₀ = r′₀ = 0; absolute convergence, as h is bounded). Conditionally on the four paths up to their last chain times, (W_τ,W′_τ) and (W̃_τ,W̃′_τ) are independent, and by the semigroup property
 E[h(W_τ,W′_τ) | …] = H := p_{T−r_n−r′_{n′}}(W′_{r′_{n′}}−W_{r_n})/p_T(0), |H−1| ≤ C(r_n+r′_{n′}+|W_{r_n}|²+|W′_{r′_{n′}}|²)/T, and the same for the second copy.
Write W = (S+X)/2, W̃ = (S−X)/2 with independent S, X of covariance 2·Id. On ∏v ≠ 0 we have |X_{r_n}| ≤ R₀, and S is independent of the chain weights; so the conditional mean of |H−1||H̃−1| given X, X′ is ≤ C(1+r_n+r′_{n′})²/T². Therefore
 Q ≤ CT^{−2}Σ_{n,n′}Γ^{n+n′}∫∫(1+r_n+r′_{n′})²E₀[∏v(X_{r_i})]E₀[∏v(X_{r′_i})] ≤ CMT^{−2}(M+∫_0^τ2(1+u)E₀[e^{ΓA_{0,τ}}−e^{ΓA_{0,u}}]du),
and Lemma 4 gives the claim. The other two errors at τ = T/4 are ≤ CT^{−(d−2)/4} by Lemmas 5 and 4. ∎ (Numerics, `decoupling_d3.py`, d = 3: QT²/(1+τ)^{3/2} is bounded in τ and T, and Q(T/4)T^{1/2} → 0.044 for Γ = 0.3γ₃ and ≈ 7 for 0.8γ₃. As ⟨(𝒳_T−𝒴)²⟩ ≥ ΓE^{br}_TA_{τ,T−τ} ≥ cT^{−(d−2)/2} at τ = T/4, the exponent (d−2)/4 is the natural L² order for d ≤ 5.)
