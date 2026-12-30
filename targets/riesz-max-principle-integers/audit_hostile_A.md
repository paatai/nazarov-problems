Curated by Paata Ivanisvili

# N047 – hostile audit of `older_texts/n047_integers_text.md` (Theorem T, Theorem M, additions M1, M2)

Start: Tuesday 29 December 2026, 11:04 PM PT. End: 11:25 PM PT. Status: **finished**.

Object: md5 9f222f735fb066ed0fc2282d99a30613, 68 KB, read completely. Sources opened for comparison: `paper/reflectionless-cubic-identity/main.tex` (CI), `paper/riesz-square-function/main.tex` (RSF), `paper/riesz-max-principle/main.tex`, sheet N047; arXiv:1612.04754 (JNT), arXiv:1612.08052 (ENV), arXiv:1409.8556 (Jaye–Nazarov I).

## 0. Verdict

| Statement | Verdict |
|---|---|
| **Theorem T** (1 < s ≤ d−2 real, (H); reflectionless, θ ≤ 1, finite weighted square function for all κ < 2 ⇒ μ = 0) | **VALID** (one exponent in an auxiliary bound to correct, Section 7, item 1) |
| **Theorem M** (maximum principle for integers 2 ≤ n ≤ d−2 under (H)) | **VALID WITH FIXES**: two small additions to the text, items 2 and 3 of Section 7; the statement does not change |
| **(M1)** = [R4]: n ≤ s < n+η | **VALID**; it even gives one constant for the whole interval |
| **(M2)** = [R5]: (H) may be replaced by "(n,d) is good": n = 4, d−4 for d ≤ 15; n = 5, 7 for d = 12 | **VALID**; the list was recomputed and is complete |
| Formulas (M1), (M2), (14) in [R2]; Lemma L = (M3), and (M4) | **VALID** |

No gap and no wrong step was found. The result is conditional on two manuscripts of this project (CI, RSF), which have passed the internal audits but are not refereed, and on two published theorems. No other report on this target was opened. Sections 1–4: proof; 5: quoted statements; 6: compactness, role of the integer, additions; 7: issues with exact text; 8: meaning for the sheet.

## 1. Theorem T (own derivation)

| Step | What I checked | Result |
|---|---|---|
| (9) | I_1 = ½∬K_{s′}(y−z)·D(y,z)dρdρ, I_2 with the factor a/(s′−1); absolute integrability: r < t gives (r/t)^a f(r)f(t), t < 3r gives (t/r)^{min{a,κ/2}}f(r)f(t) (the text has (t/r)^{κ/2}, see remark (1) below), f = r^{−κ/2}θ; far x: O(\|x\|^{−s−1}); the splitting of I_2 into two equal halves (P and 𝓛W are in L²(μ) on balls for fixed κ < 2) | correct. The Schur constants blow up like 1/a, but only finiteness is used |
| D = 0 | ∫_0^1θ dt/t < ∞ a.e. by (8); 𝒯_δ → 𝒯_0 a.e. and boundedly (CI, Lemma 2.1(a),(b)); 𝒯_0 = 0 a.e. by (c), which holds for *all* Lipschitz f, not only for mean 0 | correct |
| (10) | k_0 = −2(a+iξ)^{−1}G(a,ξ), G(0,0) > 0 real, G real at ξ = 0: ξIm k_0 = 2ξ²(G+O(a+ξ²))/(a²+ξ²); compact part: 0 < Θ_0 < π also at κ = 2 under (H), M_2 = (d−1−s)/2 ≥ ½; Stirling for large ξ | correct, uniform on [1,2) |
| (11) | s′−1 = σ−a; at ≤ a·log 10 < 3 for a ≤ ½; Ê(0) = 0; scaling ξ = au gives the factor a | correct |
| Step 3 | 𝒬 < ∞ by (9); ‖𝓛W‖_{L²(μ\|B(0,8))} independent of κ; 𝒬 ≤ C(a𝒬)^{1/2}+Ca | correct |
| Step 4 | û = ξ²(a²+ξ²)^{−1}ĝ, ∫gu = ∫u²+a^{−2}∫\|g_a′\|²; g ∈ L² by (8); g_a ≤ CaP(x) on bounded intervals; subsequence κ_i → 2, one null set | correct |
| [R6] | (α), (β); averaging over the group of dilations and rotations about x; \|B_x\| ≤ C_δ(1+\|y−z\|^{1−s′}); convergence in 𝓗 and pointwise | correct |

*Hypotheses.* 1 < s ≤ d−2 is needed for s′ < d for all κ < 2. (H) is used for κ near 2 only, in the form of CI, Theorem 7(c). No lower density bound, no compact support is used. *Where θ ≤ 1 at large scales enters:* CI, Lemma 2.1, and ∫_{\|x\|>1}\|x\|^{−s−1}dμ < ∞. *Tests on examples:* ℋ^{s+1} on an (s+1)-plane (s an integer) satisfies (8), but it is not nice, the tail diverges, and the proof stops there, as it must. The reflectionless measure (x·e)_+^{(s−m+1)/2}ℋ^m on an m-plane, m−1 < s < m, is not nice for large balls and violates (8) for κ ≥ 2(m−s). A measure with bounded density cannot be reflectionless for s < d−1 by an elementary argument (∇p = 0 on the support gives Δp = 0 a.e. there, but Δp ≠ 0 has a fixed sign), in agreement with Theorem T. No contradiction. **Theorem T: VALID** (given CI, Theorem 7 and Lemma 2.1).

*Two remarks on Theorem T (both harmless).* (1) In the proof of (9) the bound for t < 3r is given as (t/r)^{κ/2}f(r)f(t). After symmetrization in y, z there is also the term \|r^{1−s′}−t^{1−s′}\|q^{−s−1} ≤ Ct^{1−s′}r^{−s−1}, which gives (t/r)^{a}f(r)f(t); for κ > 1 this is larger. *Fix:* write (t/r)^{min\{a,κ/2\}}. Schur's test works for every fixed κ < 2, and only finiteness is needed. (2) Since the positivity is used only for κ near 2 and CI, Theorem 7(c), needs s+κ ≥ d−3, the condition "s ≥ d−3" in Theorem T may be weakened to s > d−5. (Not for Theorem M, where all κ ∈ [0,κ_1] are used.)

## 2. [R1]: CI for s = n (own derivation, place by place)

| Place | What I checked with k = n+1, κ_1 < 2, γ = (2−κ_1)/4, w(t) = min{t^{1/2},t^{−γ}} | Result |
|---|---|---|
| (2.2), (2.5) | s′ < n+2 ≤ d; 1−κ/2 ≥ 2γ; ∫w dt/t = 2+1/γ | correct; n ≤ d−2 is needed here |
| Lemma 3.1 | a_0 ∈ [−½,−γ], a_l ≥ 0 for l ≥ 1; at κ = 0, l = 0 the bracket in (3.6) is 0 and Ξ_0/η → f(0) > 0 (strict under (H)) | correct, c_l uniform on [0,κ_1] |
| Lemma 4.1 | kernel (ε/t)(t/r)^{κ/2}min{1,t/r} ≤ (ε/t)^{γ/2}(ε/r)^{γ/2}min{t/r,r/t}^{c_0}, c_0 = min{3γ/2,½}; diagonal part by Cauchy–Schwarz with (r/ε)^{1/2} | correct, uniform |
| Lemmas 5.1, 5.2 | identity for V_δ(x)−V_δ(z) recomputed; (5.6) with η = 1, m ≤ (2R)^n | correct, uniform |
| Lemma 6.1, 6.2, Prop. 6.3 | σ ∈ [n+κ_2/2,n+κ_1/2] contains no integer; steps 1–4 with the new w | correct for κ ∈ [κ_2,κ_1], constant depends on κ_2 |
| Prop. 7.2 | ∫_0^{ε_1}ε^τw(r/ε)dε/ε ≤ (3+1/γ)min{r,ε_1}^τ for τ ≤ 1/8 (8/3 ≤ 3); start E_r ≤ mr^{−κ}; step τ_0 fixed | correct; needs C_0 uniform on (0,κ_1] |

So (8) follows for all κ < 2 once Proposition B is proved. The constants in (8) may depend on κ; Theorem T needs only finiteness for each κ (Section 1, Step 3 uses (8) with one fixed κ, e.g. κ = 1, for the norm of 𝓛W). This answers attack point 2, last part.

## 3. Proposition B, Steps 1–4 (own derivation)

| Step | What I checked | Result |
|---|---|---|
| Classes of pairs | trivial pairs: ∫_0^R r^{−κ}(r/R)^{1/2}dr/r ≤ 4R^{−κ}, r ≥ δR: C_δR^{−κ}; upper bad CA_0^{−2}H_ε; lower bad: ∫_{max(t,ε)}^∞(t/r)^{1/2}dr/r = 2w(t/ε) for t < ε, so CA_0^{−2}(H_ε+Ω_ε). A_0 does not depend on δ, N, κ_2 | correct; this is the reason for w(t) = t^{1/2}, t < 1 |
| Step 1 | negation of the Claim with N = i, δ = κ_2 = η_0 = 1/i; λ_i(B(0,t)) ≤ A_0t^{σ_i+1/4}; point mass excluded by the lower-good inequality (the integral is ≥ (c/2)³∫_{2ϱ}^1τ^{1/2−2σ}dτ/τ → ∞); λ(∂B(0,1)) = 0, so λ(B(0,1)) = 1 and c is bounded | correct |
| Step 2 | ψ = χ^{1/8} is Lipschitz: \|∇χ_i^{1/8}\| ≤ Cr_i/R_i, χ_i^{1/8} ≥ (r_i/R_i)^{1/32} at one point, so the ratio → 1 on \|y\| ≤ (R_i/r_i)^{1/2}; G_i = χ_i(0)/θ_ν ≤ (R_i/r_i)^{1/4}; both parts of (12); scaling of the approximating measures m_{ij} | correct |
| (4), (5), (13) | (5) from ∫φR(φν)dν = 0; (13): I_1 = ∫W(K_n∗(Wm))·(K_n∗m)dm, I_2 with factor 1/(2(n−1)); first term ≤ e_{ij}∫W\|K_n∗(Wm_{ij})\|dm_{ij} ≤ C(i)e_{ij} | correct |
| [R7] | integrand ≤ Ct^{1−n}r^{−n} in both cases; shells give tθ(y,t)θ(y,r); the common point of the two short sides lies in B(0,7) because two of the three points lie in B(0,4) | correct up to one omitted region (Section 7, item 3) |
| (14), [R2] | (a)–(c) recomputed: symbols 2π^{(n+1)/2}Γ((n−1)/2)^{−1}\|k\|^{−1} and b\|k\|, so T2(λ) = b²c³∫W²; (M1): value and norm of P_m^{(α,β′)} recomputed, μ_{l,j} as stated, 1+2α = d−n−1; (M2) from Stirling and 0 < Θ_l ≤ C\|ξ\|/(l²+ξ²); domination by Σl^{−4}min{1,ξ^{−2}} | correct |
| Step 4 | weak convergence against β_l^{−1/2}g̃_{lm}, density of these vectors, energies converge by Step 3, hence limsup ∫‖T_x(Wm_i)−g‖²dm_i ≤ δ²; β_1(0) > 0, so the kernel of the square function needs no cancellation; (15) | correct; one reference to repair (Section 7, item 2) |

*Independent numerical test of (14)* (evidence only; `flat14.py`). For W = plane wave the constant of the sum of squares is Σ_l∫β_l(ξ)Σ_jμ_{l,j}π^n dim_j\|S^{n−1}\|^{−1}\|Γ((j−iξ)/2)/Γ((n+j+iξ)/2)\|²dξ. For (n,d) = (2,4), (2,5), (3,5), (3,6), (4,6) and l ≤ 32, 64, 128 the values divided by b² extrapolate to 0.99997–0.99999. So the flat limit carries exactly the energy b²c³∫W², as claimed. *The multiplier formula* of CI, Theorem 7(b), was tested directly for 7 parameter sets (l = 0,1,2,3; κ up to 1.8; relative difference ≤ 10^{−7}), and (10) holds numerically with a constant that does not degenerate up to κ = 1.99999 (`mult2.py`; a first version of this program failed by a division by zero and was replaced).

## 4. Step 5: the two published theorems (both texts opened)

**Jaye–Nazarov–Tolsa, arXiv:1612.04754.** Theorem 3.2: for every measure with sup_QD(Q) < ∞, Σβ²D²I ≤ CΣS^A. φ is constant on [0,1) (their Section 1.3), S^A as quoted. Lemma L is not in their paper; I re-derived it from their statements:
- *(i)* "Q′ dominates Q from above" requires ½B_{Q′} ⊃ B_Q, so ℓ(Q) = 2^{−m}ℓ(P), m ≥ 1. For Q ∈ 𝒟_0 only m with 2^{−m} ≤ ℓ_0/ℓ(P) occur, and Σ_m2^{−2εm} ≤ C min{1,(ℓ_0/ℓ(P))^{2ε}}. **Correct.**
- *(ii), (iii)* Proposition 9.1 and Alternative 8.2 are statements on *one* cube and *every* measure (they are proved by blow-up of single cubes). In (b) of 8.2 the dominating cubes satisfy 3B_{Q_j} ⊂ 3B_P, so they stay in 𝒟_0. **Correct.**
- *(iv)* A bunch in 𝒟_M(μ) that dominates Q ∈ 𝒟_0 lies in 𝒟_0; hence 𝒢_down = 𝒟_{M,down}∩𝒟_0, and Lemmas 6.2 and 7.2 apply. **Correct.** Order of the constants: M (7.1), then Λ, α (9.1), then A, Δ (8.2). No circle.

"Finite measure" in their Proposition 7.1 and Corollary 8.3 is satisfied here. I read the proofs of their Lemmas 5.5, 6.2, 6.3, 6.4, 7.2, 8.1 and of Alternative 8.2; Proposition 9.1 is used as a published statement (its hypotheses were checked, its proof was not re-derived). The same holds for the theorem of Edelen, Naber and Valtorta.

**Edelen–Naber–Valtorta, arXiv:1612.08052, Theorem 2.11 (U).** The statement is quoted exactly (μ(B_1) ≤ c(n)(ε̄_β+b+M)+Γ; truncation (2.1); Remark 2.2 allows ε̄_β = 0; density with r_x/50 for 𝒞 = 𝒞_+ and finite μ). It is homogeneous under μ → tμ, as it must be. The five hypotheses in [R3c] hold: r_x > 0 because μ*(B(x,r)) ≤ C_ir^d and d > n; r_x is upper semicontinuous; for r_x < r ≤ 1 the density is > δ′; 1 ≤ r ≤ 2 gives at most η_i log 2; Chebyshev with (M4) gives Γ_i ≤ 2C𝔅_i/(δ′M) → 0. (M4): B(x,r) ⊂ B(x_Q,2√d ℓ(Q)) since √d/2+1 ≤ 2√d. **Correct.**

**The large cubes in [R3b]:** β²D²I ≤ ℓ^{−2n−2}ρ_i(ℝ^d)²∫dist(·,V)²ϕ_Pdρ_i, summed over ℓ(P) > ℓ_0: ≤ Cℓ_0^{−2n−2}ρ_i(ℝ^d)²η_i → 0. **Correct.** So 𝔅_i → 0 and ρ_i(B̄(0,ϱ_0)) ≤ ⅛+Γ_i, against λ(B(0,ϱ_0)) ≥ ½.

## 5. Where the quoted statements are used (attack point 1)

| Quoted | Hypotheses there | Needed here | Result |
|---|---|---|---|
| CI, Lemma 2.1 (Jaye–Nazarov I, Def. 3.4, (3.16), (3.18), (4.1), Lemmas 5.2, 7.1; text opened) | 1 < s < d real, μ ≠ 0 Λ-nice reflectionless; the bound is uniform over all such μ; (4.1) for all f ∈ Lip_0 | s = n; no lower density bound, no compact support | same |
| CI, Lemma 2.2 | s_n → s in (1,d) | s = n and s_j ↓ n | same |
| CI, Theorem 7 | 1 < s < d, 0 < κ < 2, s+κ < d; (c) under (H) | s = n ≤ d−2 | same |
| CI, Sections 3–7 | stated for s ∉ ℤ | s = n | needs [R1]; checked in Section 2 |
| RSF, Theorem 1.1 | all real 1 < s < d, bounded densities | κ = 0, measures Wm_i | same; for Wλ the limit s ↑ n in [R2] is needed and given |
| RSF, Lemma 4.5 | good pairs; b_0 ≥ κ_0τ⁴ only | β_0 ≥ cξ² | **citation to repair**, Section 7, item 2 |
| `paper/riesz-max-principle`, Theorem E | (a) 0 < s < d, (b) 0 < s < d−1 | s = n ≤ d−2 and s near n | same; I re-derived both parts (Cotlar-type argument with the first doubling scale; divergence theorem) |

All 24 passages copied from the three manuscripts were compared by program with the files of the repository: identical (`quotes.py`).

## 6. Theorem M and the two additions (attack points 2–5)

**From Theorem T to Theorem M.**
- *Limits exist and are not 0.* By Theorem E the normalized measures have growth ≤ 1 and ν_j(B(0,1)) ≥ c(d,n) > 0; a subsequence converges weakly, ν(closed B(0,1)) ≥ c.
- *The limit is reflectionless in the weak sense.* \|⟨R(fν_j),1⟩\| = \|∫f·K_n∗ν_j dν_j\| ≤ C T^{n+1}/j; CI, Lemma 2.2 (proof re-read: tail O(1/T), diagonal O(τ), off-diagonal weak convergence).
- *(8) for all κ < 2.* Constants uniform in κ are not needed for (8); they are needed inside the induction on every interval (0,κ_1], and there C_0 is uniform (Prop. B for κ ≤ κ_2, CI, Prop. 6.3 for κ ∈ [κ_2,κ_1]). θ_ν = θ_μ at small scales inside B(0,R), so h_κ(R) < ∞ for all R gives (8).
- *What a "general" reflectionless measure would give.* The text says correctly that Proposition B is false with a uniform constant for flat μ; membership in 𝓕_n is used in Step 3 (small field) and Step 5 (bounded density).

**Where the integer order enters (attack point 3).** (a) CI, Lemma 6.1: only for σ = n can the limit λ be cℋ^n on an n-plane; (b) formula (14); (c) Theorem 3.2 of Jaye–Nazarov–Tolsa for s ∈ ℤ and the k = n version of Edelen–Naber–Valtorta. There is *no* harmonic extension and *no* statement on the density near the boundary of the support. Of the density only boundedness is used (μ*(B(x,r)) ≤ C_ir^d, for fixed i). Zeros of the density of any order are harmless: they make r_x larger.

**(M1) in your list, [R4]: n ≤ s < n+η. VALID.** Checked: Theorem E has explicit constants, bounded for s near n < d−1; the limit has the exponent n, so [R1] and Theorem T are used only for s = n; m_{ij} has growth ≤ G_ir_i^{s_j−n}t^{s_j} ≤ 2G_it^{s_j} for j ≥ j(i); (13) for s_j, first term ≤ C(i)e_{ij}, triples with a distance < τ ≤ C(i)τ^{1/2} uniformly in j, tail ≤ C(i)/T; (G) is strict at s = n, hence β_l^{(s)} ≥ c_l min{ξ²,\|ξ\|^{−d}} and β_1^{(s)} ≥ c min{1,\|ξ\|^{−d}} uniformly for s near n; test vectors converge in norm, and ∫‖T_x^{(s_i)}(Wm_i)‖²dm_i is bounded, so the weak convergence survives; t^{−n} ≤ t^{−s_i} for t < 1 needs s_i ≥ n. For s ↑ n this inequality fails, in agreement with C*(d,s) → ∞.

**(M2) in your list, [R5]: additional pairs. VALID.** f′(κ) = ¼{[ψ′(p_1)−ψ′(σ/2)]+[ψ′((d−σ)/2)−ψ′(p_2)]} > 0 recomputed (p_1 < σ/2 iff s > 3; (d−σ)/2 < p_2 always). Recomputed with 30 digits (`good.py`, `good2.py`): every integer pair with 2 ≤ n ≤ d−2 is strictly good for d ≤ 11 (minimum of f(0) for d = 11 over real s: 0.1048 = 4log2−π+199/420); d = 12: all except n = 6; d = 13: exactly n ≤ 4 and n ≥ 9; d = 14: n ≤ 4, n ≥ 10; d = 15: n ≤ 4, n ≥ 11; d ≥ 16: only n ≤ 3 and n ≥ d−3 (tested to d = 80; RSF has a proof for all d). f(4,15) = 0.0183, f(4,16) = −0.0123, f(5,12) = 0.0231, f(6,12) = −0.0162, f(5,13) = −0.05. So the list "n = 4, d−4 for d ≤ 15; n = 5, 7 for d = 12" is right. The formulas (M1), (M2) *inside* [R2] are also right (Section 3).

## 7. Issues

No fatal and no major issue. Items 1–3 should be put into the text; 4–6 are recommendations.

1. *(Small error, harmless.)* Proof of (9), Step 1 of Theorem T. **Replace** "C∫∫∫_{t<3r}(t/r)^{κ/2}f(r)f(t)…" **by** "C∫∫∫_{t<3r}(t/r)^{min{a,κ/2}}f(r)f(t)…". Reason: Section 1, remark (1).
2. *(Citation that does not give what is used.)* Section 5.7, Step 4. RSF, Lemma 4.5, states only b_0(τ) ≥ κ_0τ⁴ for \|τ\| ≤ 1. For l = 0 the vectors β_0^{−1/2}g̃ with a simple zero of g̃ at 0 are in 𝓗 only if β_0 ≥ cξ². **Add after "RSF, Lemma 4.5":** "For l = 0 we use β_0(ξ) ≥ c_0min{ξ²,|ξ|^{−d}}. This holds because the inequality (G) is strict for all pairs considered here; see the row 'Lemma 3.1' of [R1] with κ = 0, or the strict case in the proof of RSF, Lemma 4.5."
3. *(Small omission.)* [R7] treats small distances only for r ≤ 16. **Add:** "If |x| > 16 and |y−z| < τ, the integrand is at most C|y−z|^{1−n}|x|^{−n−1}. By (12) and the Cauchy–Schwarz inequality ∬_{|y−z|<τ; |y|,|z|<4}|y−z|^{1−n}dm dm ≤ C∫_{B(0,4)}∫_0^{2τ}θ(y,t)dt dm(y) ≤ Cτ^{3/4}, and ∫_{|x|>16}|x|^{−n−1}dm ≤ C. So this part is at most Cτ^{3/4}."
4. *(Recommended.)* [R4] in fact gives one constant: there are η > 0 and C with C*(d,s) ≤ C for all s ∈ [n,n+η). Write the constant in Theorem M as C(d,n).
5. *(Recommended.)* Theorem T holds in a larger range by the same proof, because positivity is needed only for κ near 2: also for s > d−5, and for all 1 < s ≤ d−2 if d ≤ 15 (as in [R5]; f(2) ≥ ψ(2)+ψ(d/2)−2ψ(d/4), which is 0.0045 for d = 15 and negative for d = 16).
6. *(Recommended, for a paper.)* State the lemmas of CI with the parameters (k,κ_1,γ,w) = (n+1,κ_1,(2−κ_1)/4,min{t^{1/2},t^{−γ}}) once, so that a reader does not have to translate; name Lemma L as a localized form of a published theorem.

## 8. What this gives for the sheet N047, novelty

The conjecture of Eiderman and Nazarov is true for s = n, 2 ≤ n ≤ d−2, under (H) or (G): so for s = 2 in every ℝ^d, d ≥ 4; for all integers s if d ≤ 11; and in a right neighbourhood of each of these integers. Together with s = 1 (Theorem F of `paper/riesz-max-principle`) and the classical case s = d−1, all integer orders are settled in ℝ^d for d ≤ 11. *Open:* non-integers in [4/3+η_d, d−1) outside these neighbourhoods; integers 4 ≤ n ≤ d−4 for d ≥ 12 that are not good, the first being n = 6, d = 12. The sheet stays **partial**. *By-product (the Remark in Section 4, correct):* for these n a non-zero nice reflectionless measure has, for every κ > 0, a ball B with ∫_B∫_0^1θ²r^{−κ}(dr/r)dμ = ∞.

*Novelty.* The sheet's check of December 2026 and two searches on 29 December 2026 found no proof for any integer 2 ≤ n ≤ d−2 (Eiderman's abstract of 7 December 2026 calls the general case open). *Credit:* the blow-up scheme is due to Eiderman and Nazarov; Step 5 rests on Jaye–Nazarov–Tolsa and Edelen–Naber–Valtorta. *Dependence:* CI and RSF are manuscripts of this project that are not refereed; I re-derived the parts used (CI, Sections 2–7; the multipliers were tested numerically), but not all of RSF.
