Curated by Paata Ivanisvili

# Hostile audit A of `constructor_A.md` (target `homogeneous-kernels-all-pairs`, problem N056)

Audited text: `constructor_A.md`, md5 c558f84e46bb3db41dce3f78f6366614 (`MAIN_READY.txt`). Audit: 22 December 2026, 08:12–08:33 PT. No `blind_*` file of the target was opened before this report was final. References as in the audited text: [I] = `targets/riesz-square-function/constructor_A.md`, [N2] = `targets/riesz-null-forms-integer/constructor_A2.md`, [JN16] = arXiv:1604.02014, [JNT18] = arXiv:1612.04754. Own programs: `code_audit_A/`.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Theorem 1 (N056 for every d and every non-integer s in (1,d)) | **VALID** |
| Theorem 2 (finitely many spherical harmonics suffice; equivalence) | **VALID** |
| Proposition 3 (the kernel A^(σ−s)B^(σ)) | **VALID** |
| Proposition 4 (no dual certificate for the homogeneous class) | **VALID**, given [N2], Lemmas 1 and 3 |
| "N056 is answered completely" | **yes**: the hypotheses are weaker than those of the question (Section 2) |
| Proposed sheet text (Section 17) | **VALID WITH FIXES** (Section 6, wording only) |

No gap was found. All points of Section 16 of the text were derived again by hand.

## 2. The question in the source

[JN16], p. 1–3 (read again). *Kernels:* K odd on ℝ^d∖{0}, |K(x)| ≤ |x|^(−s), |∇K(x)| ≤ |x|^(−s−1). *Measures:* non-atomic, locally finite, Borel, non-negative. *Bounded:* one constant C for all kernels, sup over ε > 0 of ∫|∫_(ℝ^d∖B(x,ε))K(x−y)f(y)dμ(y)|²dμ(x) ≤ C‖f‖², B(x,ε) open. *Question:* "An interesting intermediate problem would be to show that the L²(μ) boundedness of all *homogeneous* CZOs is enough to conclude that (1.2) holds", (1.2): W₂(μ,Q) ≤ Cμ(Q) for all cubes, with W₂ as in the text.
Theorem 1 assumes less: only Ω ∈ C¹(S), only f of bounded support, and by Theorem 2 only finitely many smooth kernels. So it also answers the version with a constant that depends on the kernel ([JN16], footnote 1). *Truncation:* {|x−y| > ε} is the increasing union of {|x−y| ≥ ε'}, ε' ↓ ε; for f ∈ L²(μ) of bounded support the truncated integrals converge pointwise, and Fatou's lemma gives the bound for the open truncation for every ε. So the remark at the end of Section 8 (almost every δ) is correct, and not even needed. For s < 1 and d−1 < s < d the answer was known.

## 3. Points of attack (Section 16 of the text), with my derivations

**3.1. Lemma 6.1.** *Cut-off.* D = G(1−χ), D̂ ≠ 0 only if |cos ξ| > 1−κ, so sin²ξ < 2κ. χ' ≠ 0 only for |cos ξ| ∈ [1−κ,1−κ/2]; there κ ≥ ½sin²ξ, so the derivative of the factor is ≤ C sin ξ/κ ≤ C/sin ξ. This gives (6.1) without κ. *(i)* p shortest, so r/2 ≤ q ≤ 2r and θ_z ≤ (π/2)sin θ_z ≤ π(p/q)sin θ_x; sin θ_y = (q/r)sin θ_x ≥ ½sin θ_x; on [θ_x,π−θ_y] the sine is at least the smaller of its values at the ends (concavity). So the first bracket is ≤ θ_z·C(sin θ_x)^(−2a−1) ≤ C(p/q)(sin θ_x)^(−2a), the second ≤ C(p/q)(sin θ_x)^(−2a), and T_D(z) = (qr)^(−s)O((r/p)^(2a)(sin θ_x)^(−2a)) = (pq)^(−s)O((p/r)^σ(sin θ_x)^(−2a)). Correct, constant independent of κ and M.
*(ii)* With p = 1 shortest there are two collinear orders: y between x and z (q ≥ 2, r = q−1), p_σ = (q(q−1))^(−σ)[(q−1)^σ+1−q^σ]; x between y and z (r = q+1), p_σ = (q(q+1))^(−σ)[q^σ+1−(q+1)^σ]. Both are < 0 because u^σ+v^σ < (u+v)^σ for σ > 1. The set 𝒦 is compact and p_σ is continuous on it, so η_M, c_M exist. For large q, p_σ(pq)^σ ~ −σp/q; so c_M must depend on M, as the text says. The three ranges of sin θ_x (≤ c√κ: N = 0; between c√κ and C_M√κ: N ≤ C_Mκ^(−a)(pq)^(−s); larger: N = 0) are correct. a > 0 is used for the first range.

**3.2. Lemma 7.1.** ϑ < 1/8: the sine of the angle between lines is a metric, so both points lie in the double cone 2ϑ about one e_i. Packing in a tube 5r × 5ϑr by balls of radius ϑr/2: ≤ C/ϑ points. ν(S)² ≤ (C/ϑ)Σν(B(w_k,ϑr))² ≤ (C/ϑ)Σ∫_(B(w_k,ϑr))ν(B(w,2ϑr))dν(w). For w ∈ B(w_k,ϑr): |w−x| ≥ 7r/8, orthogonal part ≤ 5ϑr, sine ≤ (40/7)ϑ ≤ 6ϑ < 3/4, so each w is counted ≤ C(d) times. After Fubini in x: J_r ≤ (C/ϑ)∫ν(B(w,2ϑr))ν(B(w,3r))dν(w) ≤ (C/ϑ)(ϑr)^s r^sE(r,ϑ). Correct. ϑ ≥ 1/8 is trivial, since 2r ≤ 16ϑr. **Lemma 7.2:** correct (at most 1+log₂(1/ϑ) scales below δ, each ≤ Λ²ν(ℝ^d)). **Proposition 7.3:** in Part I the exponent of 2^(−k) is s−1−2a = σ−1 > 0, the sum over i,j gives C/M, and the constant comes only from Lemma 6.1(i), Lemma 7.1 and Lemma 7.2; so C₂ does not depend on M or κ. In Part II κ^(−a)ϑ^(s−1) = C_Mκ^((s−1)/2−a) = C_Mκ^((σ−1)/2). Correct.

**3.3. Order of the constants (Section 9).** C₀, c₀ (from (I5) and (I3)): d, s only. C₂: d, s only. Then M with C₀C₂/(3M) ≤ 1/8; then κ ≤ κ_M with C₀C_Mκ^((σ−1)/2)/3 ≤ 1/8; then H and C(H); in Theorem 2 then ε₁ and D. No circle: C₀ is fixed before M and κ are chosen, and the hypothesis enters only through C(H)A². W_δ(ν) < ∞ for finite ν with growth, so the absorption is legitimate. W_(c₀δ) ≤ W_δ+Λ²log(1/c₀)ν(Q). ν ≥ 0 is used once, in ∭Σ_vT_G ≤ ∭Σ_vT_H+∭N; all three integrals over U converge absolutely (Lemma 4.2(iii), boundedness of T_H on U).

**3.4. Proposition 3(ii).** (3.2) is stated in [I], Lemma 4.9 for real densities of any sign in L¹∩L^∞, so it may be applied to λ_ε−λ_ε'. Domination: |B^(σ)| ≤ C(1+|y−z|^(1−σ)) for |y−x|,|z−x| ≥ δ/2, and |y−z|^(1−σ) is |λ|×|λ|-integrable by growth of order σ. The limit in ⊕L²(b_ldτ) is the pointwise limit, since b_l > 0 for τ ≠ 0. *Schur product:* A^(−2a) = (|u||u'|)^(−2a)Σc_k(ω·ω')^(2k), c_k ≥ 0, even powers, so the partial sums times |B^(σ)| are bounded by |B_x|, which is ν'×ν'-integrable (Lemma 4.2(ii)); dominated convergence applies. (ω·ω')^(2k) = Σ_α(2k)!/α! ω^αω'^α, so each term is a sum of forms of B^(σ) at signed measures λ_α, |λ_α| ≤ δ^(−2a)ν'. Growth of order σ of λ_α follows from growth of order s > σ and bounded support. The term k = 0 has |y−x|^(−σ−2a−iτ) = |y−x|^(−s−iτ). Correct.

**3.5. Lemma 4.2.** Near collinear triples A^(−2a) is integrated by Lemma 4.1(iv), which needs 2a = s−σ < s−1, that is σ > 1. Cases p ~ q with r ≤ p/2 (angle at y), r > p/2 (angle at x, sin θ_y ≥ c sin θ_x), p/q outside [1/e,e]: recomputed. r ≤ δ < p,q: 1/2 < p/q < 2, ∫_(r≤δ)|B_x|dν(z) ≤ Σ_(ρ≤δ)CΛp^(−s−1)ρ, then ∫_(p>δ)p^(−s−1)dν ≤ CΛ/δ. Correct.

**3.6. The import (I5).** I read [I], 6.1–6.4 again line by line for this purpose. *Goodness of (s,d) is used nowhere.* It enters [I], Theorem 4(a) only after the last display of 6.4, where the square functions are bounded by the Riesz transform (Theorem 3), and in the definition of "admissible" for l = 0 in the case of equality in (G); dropping this extra condition enlarges the family, and the rigidity lemma then has a stronger hypothesis. Rigidity (6.1): T_lm(φ) = c∫φt^(s−1)dt for l ≠ 1 and T_1m = 0, Stone–Weierstrass, homogeneity of degree s about every point of the support, no atoms, invariance under y'−y, so ν = cH^k on a k-plane with k = s: impossible for s ∉ ℤ. Compactness (6.3): only (i)–(iii), weak limits and 6.1. Domination (6.4): upper bad, lower bad, normal pairs; W_δ/2 is absorbed. The family ψ₁,…,ψ_N and the constant depend only on d, s and A₀ = A₀(d,s). δ < 1 is not used. So (3.3) holds for every 1 < s < d, s ∉ ℤ.
*Order of the moment condition:* φ̃_j(0) = ∫φ_jt^(s−1)dt with the order s, and the form in Proposition 3(ii) also has |y−x|^(−s−iτ); the multipliers are those of order σ. Needed is |φ̃_j(τ)|² ≤ Cb_(l_j)^(σ)(τ): for |τ| ≤ 1 by φ̃_j(0) = 0 (l_j ≠ 1) or b_1 ≥ c, for |τ| ≥ 1 by rapid decay. Correct.
*Second source:* [JNT18], Theorem 3.1 (refereed) is the same step for every s ∉ ℤ, with the single function uφ₀(|u|), l = 1, and without any condition on (s,d).

**3.7. Lemma 8.1.** H(ω·ω') is C^∞ on S×S, so its Funk–Hecke eigenvalues η_l decay faster than every power, and only odd l occur. Σ_mY_lm(ω)Y_lm(ω') is the zonal kernel; sup and gradient of the Y_lm grow like powers of l for any orthonormal basis (addition theorem). On {p,q > δ} everything is bounded, so sum and integral may be interchanged; K_lm is odd, so the form is Σ_lη_lΣ_m∫|T_(K_lm,δ)ν|²dν, of any sign, and at most C(H)A²μ(Q) in absolute value. The set {p,q > δ, r ≤ δ} costs C(H)Λ²μ(Q). Correct. This is the only place where the hypothesis is used, and it explains why coefficients of both signs do no harm.

**3.8. (I3) for σ ≤ 3.** Only σ = 3, d ≥ 4 is needed (for s ≤ 3 the theorem is [I], Theorem 4(b)). For σ = 3 I derived everything directly: with P,Q,R the squared sides, B^(3) = [2R(P²+Q²)−(P+Q)R²−(P−Q)²(P+Q)]/(P²Q²R²) = 4(P+Q)A²/(PQR)²−4/(PQR), and from k_l, by Γ(z+1) = zΓ(z),
b_l^(3)(τ) = π^(d/2−1)Γ(d/2−1)·((d−2)/8)·τ²(τ²+l²+(d−2)l+1)·|Γ((l−1+iτ)/2)/Γ((l+d+1+iτ)/2)|².
This is positive for τ ≠ 0, for all l ≥ 0 and all d ≥ 4; at τ = 0 it is positive for l = 1 (|Γ(iτ/2)|² ~ 4/τ²) and vanishes exactly to second order for l ≠ 1; for large τ it is comparable to |τ|^(−(d−2)). So (I3) for σ = 3 has a proof of a few lines, independent of the monotonicity arguments of [I].

**3.9. Theorem 2.** h = H−H₁ odd with |h|,|h'| ≤ ε₁: the argument of Lemma 6.1(i) without singular factors gives |Σ_vT_h| ≤ C₃ε₁(pq)^(−s)(p/q) for p shortest, and (7.1) with ϑ = 1 gives ∭_U|Σ_vT_h| ≤ C₄ε₁(W_δ+Λ²ν). ε₁ is chosen after C₀, C₄. The operators with l = 1 give growth (l = 1 is always in the family). D depends on d, s only. The converse is [JN16], Theorem 1.1. Correct.

**3.10. Proposition 4.** Integrability on the sphere of ℝ^(2d): exponents recomputed (s+2max a_j < d; s−1+2max a_j < d; 2a+2max a_j < d−σ; 2a < d−1). ⟨BΦ⟩ = ⟨T_GΦ⟩ by the three linear maps of determinant ±1; ⟨T_GΦ⟩ sees only the odd part of Ψ(c) = ∫ψ(t,c)dt, whose coefficients are ψ̂_l(0), l odd. On the other side ⟨BΦ⟩ is a sum of terms ≥ 0 whose first one is Σ_lN(l)∫β̂_lψ̂_l with β̂_l > 0. So ψ̂_l = 0 for all l. Correct. (B̃ satisfies the size condition of order s because r ≤ (1+e)p in the first region.)

**3.11. Consistency.** *Integers.* For s ∈ ℤ all steps except (I5) hold, and planes show that (I5) must fail. *Riesz kernel alone.* If only l = 1 is allowed, H must be a multiple of c, and N is not small on fat triangles; so there is no conflict with [N2] and with `riesz-forms-higher-degree`. *Small s.* For s ≤ 3 the text reduces to [I]. *s close to 3 from above:* the constant c_M'' in Lemma 6.1(ii) tends to 0 as a → 0; harmless for fixed s.

## 4. Numerical tests (own programs; evidence only)

- `aud1_triangles.py`: closed form of B^(3) and the vertex sum of A^(3−s)B^(3) for s = 3.5, 5.25, 17.3, 64.5 at 300 random triangles, 50 digits: relative error < 10⁻⁴⁶. Lemma 6.1 with an own cut-off, s = 3.5, 5.5, 9.5, 17.3, κ = 10⁻²,…,10⁻⁵, M = 5, 20: N(pq)^s(q/p)(sin θ_x)^(2a) ≤ 23.1, independent of κ and M; for q ≤ M, N > 0 only for 0.64√κ < sin θ_x < C_M√κ, and N(pq)^sκ^a is independent of κ.
- `aud2_multipliers.py`: the closed form of b_l^(3) against direct quadrature for d = 4, 7, 12: 10⁻¹³. Multipliers of A^(3−s)B^(3) for (s,d) = (3.5,4), (3.9,4), (4.5,6), (6.5,12), (9.5,11), (20.5,30), l ≤ 6: all at least 1.28 times those of B^(3).
- `aud3_measure.py`: two random Cantor measures of dimension s = 3.5 in ℝ⁴ (4096 points, three generations, 12 centres x each). (1/3)∭_UN dν³ divided by W_δ is 0.76, 0.15, 0.020, 0.004 (second measure 0.80, 0.13, 0.037, 0.003) for κ = 0.12, 0.03, 0.0075, 0.0019: it tends to 0 about like κ = κ^((σ−1)/2), as (7.2) says.

## 5. Novelty

*Searches* (22 December 2026, 08:16–08:28 PT): arXiv (ten queries: Wolff energy, non-integer dimension, antisymmetric or odd kernels, Mateu–Prat–Verdera, reflectionless), Crossref, DataCite, zbMATH, Hexagon; all works that Semantic Scholar lists as citing [JN16] (1), [JNT18] (8), Jaye–Nazarov–Reguera–Tolsa 2020 (11), Chousionis–Prat–Tolsa 2016 (2); two web searches, one with the words of the question. Nothing on the class of homogeneous kernels; no work on 1 < s < d−1 for the Riesz kernel alone. The source [JN16] is unpublished in a journal as far as I can see, one version of 2016. No text from a copy of this repository appeared.
**Verdict: Theorems 1 and 2, Proposition 3, the comparison of vertex sums with its error estimate (Lemmas 6.1, 7.1) and Proposition 4 are new as far as I can tell.** Known: the converse ([MPV05], [JN16]); the cases s < 1 and s > d−1 (already for the Riesz kernels); the step from square functions to the Wolff energy ([I]; [JNT18], Theorem 3.1). For min(s,d−s) ≤ 13 and d ≤ 51 the answer was already on the sheets, for the Riesz kernels alone.

## 6. Required fixes and accepted wording

No fix in the proofs. For the sheet:
- **F1.** In the proof sketch "(sides at v)^(−σ)" and "(sides at v)^(−s)" mean the *product* of the two sides at v. Write "(product of the sides at v)".
- **F2.** The macros `\provedrange`, `\openrange` with "no pair" give odd sentences on the sheet ("It remains open only for no pair"). Remove them and rewrite these sentences.
- **F3.** Say that one constant for all normalized kernels is the convention of the source and that, by the second part of the theorem, a constant that depends on the kernel is enough.
- **F4.** "for non-integer s these control the Wolff energy (problem N041)": add that this step holds for every non-integer s, without a condition on (s,d) (compactness and rigidity; also [JNT18], Theorem 3.1). Otherwise a reader of the sheet N041 will think that the pair has to be one of those settled there.
- **F5.** The earlier theorem of the sheet (Riesz kernels alone, for the pairs of N041) is not contained in the new one: its hypothesis is weaker. It should stay on the sheet as a second theorem, and "what remains" refers to N041.

*Accepted head line:* "verified (passed hostile audit and blind reconstruction) --- solved: **the answer is yes for every d and every non-integer s in (1,d)**; even finitely many homogeneous kernels, depending only on d and s, suffice."

*Accepted statement:* the theorem of Section 17 with F3. An immediate consequence may be added: *if μ is non-atomic, H^s(supp μ) < ∞, s ∈ (1,d)∖ℤ, and these operators are bounded on L²(μ), then μ = 0* (finite Wolff energy gives μ(Q∩B(x,r)) = o(r^s) almost everywhere; then the density theorem, as on the sheet N045).

*Sentences for the other sheets* (one each, the same fact): N041: "If all operators with homogeneous odd kernels of degree −s are bounded, and not only the Riesz transform, then the Wolff energy bound holds for every d and every non-integer s ∈ (1,d) (problem N056)." N045: the consequence above. N058: "For non-integer s the conditions (i)–(iv) are equivalent to the boundedness of finitely many operators with homogeneous odd kernels (problem N056); that proof passes through (iv)." N050 is about integers; there the result says nothing, because step (I5) fails for planes.

## 7. Remarks (mine; not needed)

1. *Only σ = 3 is needed,* and then the kernel is elementary: B_x(y,z) = A^(3−s)·4[(P+Q)A²/(PQR)²−1/(PQR)] with the multipliers of 3.8 as a lower bound. A paper can start from this formula and avoid [I], Sections 3 and 4.
2. *A second route for (I5):* apply [JNT18], Theorem 3.1 to the smooth densities ν∗φ_ε, for which the Wolff energy is finite, and absorb before ε → 0. Then only l = 1 is needed in Proposition 4.4. I checked the outline only.
3. The size of the constants in Lemma 6.1 (first constant about 23 for all s that I tried, σ = 3) suggests that C₂ is moderate; the non-explicit constant is C₀.
