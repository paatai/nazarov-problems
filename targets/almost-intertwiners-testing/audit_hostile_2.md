Curated by Paata Ivanisvili

# N013, hostile audit 2 of constructor_S.md (testing conditions for commutators of finite rank)

Text: `targets/almost-intertwiners-testing/constructor_S.md`, md5 2de598d17cc224bfc84319bb083f2712 (checked). Started Tuesday 29 December 2026, 20:26 PT. I have not opened any other n013_* file.

**FINAL, Tuesday 29 December 2026, 21:34 PT.** One check is unfinished: the numerical search of part (C) for r = 2 with many atoms (gradient continuation, and self-similar families with two sequences per measure). I stopped it. The verdicts do not depend on it; they rest on the derivations in A and B. What it showed beyond C1 and C2: in self-similar families N/(𝒜+𝔗+𝔗*) does grow with the number of scales, with shrinking increments: from 3 to 40 scales 0.30 → 0.44 for r = 1, where the theorem is known, and 0.29 → 0.36 for r = 2 (one sequence per measure). The largest value found for r = 2 is 0.395 (gradient ascent, 8+8 atoms). No sign of unbounded growth, but this part is not conclusive.

## Verdict table
| Claim | Verdict |
|---|---|
| Theorem 1 | **VALID** (Sections 3-8 re-derived by hand for all r; no gap) |
| Theorem 2 | **VALID** (Section 2 re-derived; necessity with the constant 6, sufficiency from Theorem 1) |
| Lemmas 1-6 | **VALID** |
| Propositions 7, 8 | **VALID** (no circularity) |
| 9.1 (atoms) | **VALID** |
| 9.2 (r = 1, indicators suffice; known) | **VALID**; one cosmetic fix, issue 1 |
| 9.3 (uniformity, C(r) ≤ e^{Cr}) | **VALID** |
| Section 11, novelty | Section 11 is correct: Theorem 2 is item (a) of the list "Open" on the sheet, for every finite rank. r = 1 is known; "new as far as we can tell" for r ≥ 2 is justified, by a search that was not exhaustive |

## Plan
(A) own derivation for r = 1, comparison with the published theorem, the decisive place; (B) matrix steps; (C) numerical attempt at a counterexample; (D) Section 11 and literature.

## A. Own derivation for r = 1 and comparison with the published theorem

**A.1 No conflict with the published theorem.** For r = 1 Theorem 1 is weaker than the theorem of Lacey-Sawyer-Shen-Uriarte-Tuero, Lacey, Hytönen: its tests (affine functions times indicators, norms over the whole circle) contain the published tests. So r = 1 cannot give a counterexample. The question is only whether the short proof is correct.

**A.2 Where the known proofs are difficult.** Fix a good J with Q = Q(J) ⊂ P[Q] ⊊ P, R = dist(J, ∂P[Q]) ≥ c|Q|^γ|P|^{1−γ}. Expand the kernel on J around c_J. With Haar functions the first surviving term is |J|/R². Squared and summed over Q ∈ ch_n(S) with A₂ this gives (my computation)
 Σ_Q‖e_{S,Q}c‖² ≤ C𝒜² 2^{−n(2−4γ)} Σ_{A⊋S}(|S|/|A|)^{2−4γ} σ(A)|c|².
The exponent is < 2 for every γ > 0. The averaging argument needs an exponent > 2 (see A.3), so this term cannot be handled by A₂ alone. It is the term of the energy inequality, which the known proofs obtain from the positivity of the derivative of the kernel, followed by functional energy and the recursion for the stopping form.

**A.3 What replaces this here.** (i) The projections contain the affine functions, so the linear term is annihilated and the first surviving term is |J|²/R³. The exponent becomes 4−6γ = 3 for γ = 1/6; it is > 2 iff γ < 1/3. (ii) The tail Σ_A(|S|/|A|)³σ̂(A) may be much larger than σ̂(S): there is still no Carleson packing with respect to σ, and this is the real remaining difficulty. It is removed by the splitting f_P = g_P + y_P.
 *The sum with g:* one needs Σ_{P⊆A⊆A'}(|P|/|A|)²(|A|/|A'|)^β ≤ C(|P|/|A'|)², which holds iff β > 2. This is (5.8) with β = 3. *Another weight does not save the Haar version.* If m̂_P is formed with (|P|/|A|)^b, then Lemma 1 holds for every b > 0, and (5.8) holds iff b < β. But (5.14), which Lemmas 4 and 6 need, is a consequence of A₂ only for b ≥ 2, because the Poisson kernel gives (|P|/(|P|+d))² and nothing better (example: w = one point mass in P, σ(A) ≈ |A|²/(w(P)k²) for the k-th ancestor A of P; then 𝒜 ≤ C, but Σ_A(|P|/|A|)^bw(P)σ(A)/|P|² ≈ Σ_k2^{(2−b)k}k^{−2} is unbounded for b < 2). So one needs 2 ≤ b < β. This is empty for β = 2−4γ and possible for β = 4−6γ > 2. **This is the exact place where the known difficulty is overcome.**
 *The sum with y off the diagonal:* it is not true that Σ_Pσ̂(P)[y_P] ≤ C‖f‖². The proof uses instead, for each small arc C ⊂ P, the identity σ̂(C)y_P = m̂_Cδ_C − σ̂(C)(f_C−f_P) + Σσ̂(C)δ_{C_t}: each term is a difference, and Σm̂_C[δ_C] ≤ ‖f‖² (Lemma 1). The matrices m̂_C, not σ̂(C), appear, and Σ_Cm̂_C ≤ 3m̂_P because 2·¼ < 1.
 *The diagonal terms:* here the tests are used through Lemma 3.

**A.4 The decisive places, derived independently (all r; r = 1 is the case of 2×2 matrices).**
1. *Lemma 1.* V(P) = min J_P. J_C(c) = ‖1_C(φ−p_c)‖²+¼J_P(c) for a child C. With c = g_P: Σ_C(V(C)+m̂_C[δ_C]) = (V(P)−Z(P))+½V(P). Since Z(C) = ¼J_P(g_C) ≥ ¼V(P), the two children give 𝒵_{j+1} ≥ ½𝒱_j, and the sum telescopes: Σ_{j=1}^n𝒮_j ≤ 𝒱_0−𝒱_n+𝒵_n−𝒵_0 ≤ 𝒱_0; 𝒮_0 = ‖φ‖²−𝒱_0. Correct, with constant 1. No doubling is used. (The same computation works with any weight λ in place of ¼.)
2. *Lemma 2.* Same computation for J^s; the term −sΛ_P appears because Σ_CL_C = L_P−Λ_P. Correct.
3. *Lemma 3.* From φ^C = 1_C(φ^P−p_{δ_P}) and u_P−(δ_P+Y_Pz_P) = Y_P(u_P−z_P); (5.11) is ⟨K(1−K)²v,v⟩ ≤ ⟨Kv,v⟩. So Σ_C𝒬_C ≤ 𝒬_P−sΛ_P[Y_Pz_P]. Correct. The hypothesis concerns only φ = 1_Sp_z: this is the "T1" step.
4. *No circularity.* (7.1) uses Lemmas 1, 2, 5, 6 only and holds for every P₀; Lemma 3 is applied after (7.1) has been proved for P₀ = S, φ = 1_Sp_z.
5. *Lemma 4 (off-diagonal terms with y_P).* For C ∈ ch_i(P) with the chain P = C₀ ⊃ ... ⊃ C_i = C: φ_P−g_P = (φ_C−g_{C_{i−1}})−(φ_C−φ_P)+(g_{C_{i−1}}−g_P), and m̂_Cδ_C = σ̂(C)(φ_C−g_{C_{i−1}}). First term: |w(J)^{1/2}ι*Σ_Cθ_Cm̂_Cδ_C|² ≤ tr(w(J)ι*(Σ_Cm̂_C)ι)·Σ_Cm̂_C[δ_C]. Sum over the disjoint J ⊂ P: ≤ 3tr(w(P)ι*m̂_Pι)Σ_Cm̂_C[δ_C] ≤ C_r𝒜²|P|²Σ_Cm̂_C[δ_C], by (3.2). Divide by |P|² and sum over P: every C occurs once, so Lemma 1 gives C_r𝒜²‖φ‖². The other terms are smaller (σ̂(C) ≤ m̂_C) or orthogonal martingale differences. Here the full Poisson form of A₂ is used, not only w(P)σ(P) ≤ C|P|².
**Result of (A): no gap.** The proof is short because the energy term is removed by the choice of the test functions, and the packing by the exact telescoping identities.

## D (first part). Consistency with known sharp examples, and recent papers
* **Matrix A₂ counterexample** (Domelevo, Petermichl, Treil, Volberg, arXiv:2402.06961; with Poisson-A₂: arXiv:2605.19637). There r = 2, σ = W^{-1}dx, w = Wdx and ‖H‖ ≥ c𝒜³. Theorem 1 then *forces* 𝔗+𝔗* ≥ c𝒜³. It would be refuted if the tests were known to grow more slowly. They do not: for the dyadic shift the lower bound is proved in that paper with f = 1_{I⁰}W^{-1}e, e a constant vector (Theorem 6.7 there), that is, with a test T(1_{I⁰}e) in the two-weight notation. For the Hilbert transform the paper uses the quasi-periodization f̃ of f and a "remodeled" weight W̃; f̃ = 1_{I⁰}W̃^{-1}e outside the "exceptional" intervals, whose total length is arbitrarily small. My remark: for fixed 𝒜 the weights W̃^{±1} are bounded uniformly in the frequencies, so ‖f̃−1_{I⁰}W̃^{-1}e‖_{L²(W̃)} → 0, and since ‖H‖ is finite, the test function 1_{I⁰}W̃^{-1}e itself gives ≥ c𝒜³. So the theorem is consistent with this example.
* **arXiv:2612.37913** (Li, Sawyer, Shen, Wick, 22 December 2026, quadratic tests in L^p) and **arXiv:2302.13920v14** (Sawyer): I searched the full texts for "matrix"; both treat positive scalar measures only (matrices occur only as moment matrices). They do not contain the case r ≥ 2.

## B. Step table (all r). Every formula below was derived again by hand.
| Step | What I checked | Result |
|---|---|---|
| 2.1, 2.2 | (2.1); Abel summation, ‖Y_ρ‖ ≤ 2‖X‖; J_A isometry, 𝒵_A reduces U₁ and contains ran A; kernel ξ^{-1}/(1−ρζ/ξ); order dσ f, then dw | correct |
| 2.3 | C_i unitary; (1−\|z\|²)(U−z)^{-1} = C+z̄; G₂G₁* = C₂X−XC₁; ‖G₂G₁*‖ = ‖P_z[w]^{1/2}P_z[σ]^{1/2}‖ | correct, constants 2+2+2 = 6 |
| (3.1)-(3.4) | monotonicity of ‖X^{1/2}Y^{1/2}‖ in both matrices; trace ≤ r·norm; z = (1−\|S\|)c_S; v = σ(E)^{1/2}v′ (Douglas) also for singular σ(E) | correct |
| 4.1, 4.2 | nested ranges; (4.1); convergence uniform in ω; (4.2): union bound over k ≤ j, geometric series in 2^{−γ} | correct |
| 5.1, (5.2)-(5.5) | ι*V(ζ)* = 1; everything lives on 𝔛 = ran σ̂(𝕋), m̂_P invertible there; (5.5) independent of the choice of φ_P modulo ker σ̂(P) | correct |
| Lemma 1 | see A.4; the sums are over all P ⊆ P₀, with g_{P̂₀} = 0 but the global m̂_P | correct, constant 1 |
| (5.6), (5.7) | adj(1+sD₀) has degree ≤ 2r−1; 1 ≤ det ≤ 4^r; needs X₁ ≤ X₀ | correct |
| Lemma 2 | (5.8) with weight 3 > 2; −sΛ_P from Σ_CL_C = L_P−Λ_P; generation n+1 with L = 0; 𝓛_P ≤ m̂_P | correct |
| Lemma 3 | (5.9), (5.10), (5.11); minimizer unique only on ran σ̂(P): the free component n ∈ ker σ̂(P) satisfies Y_Pn = n and is not seen by σ̂(C), 𝕃_C (C ⊂ P), so the test vector is legitimate; inverse on ran σ̂(P) in (5.7) | correct |
| Lemma 4 | z_J = (ΣN_C)^{1/2}z′ with θ depending on J; Σ_Cm̂_C ≤ 3m̂_P (2^{−(i−t)} and 2^{−i}); each C has one ancestor P; ℓ² telescoping gives i, not i² | correct |
| 6.1 | \|c_J−ρζ\| ≥ ½\|c_J−ζ\| (uses 1−ρ ≤ \|c_J−ρζ\|): uniform in ρ; terms l = 0, 1 are affine in ξ | correct |
| (6.3), (6.4) | b_{S,Q} = Σa_{P,Q}; global tests; exponents 2−3γ = 3/2, 3(1−γ) = 5/2 | correct |
| Lemmas 5, 6 | Cauchy-Schwarz with \|P\|^{−2}·\|P\|^{−3}; E = P∖P[Q] is one arc of ch_1(P); centres of C and Ĉ at distance 2^{−i−1}\|P\|; the factors depend on n, l, κ only, so Lemma 4 applies for fixed (l,i) | correct |
| Prop. 7 | (7.2) by g_P = g_Q−Σδ_S; hypothesis of Lemma 2 from b_{P₀,Q} = b_{S,Q}+e_{S,Q}; Step 2 uses (7.1) for P₀ = S only | correct, no circularity |
| Prop. 8 | summation by parts Σ_Pb_{P,Q}(f_P−f_{P̂}) = Σa_{P,Q}f_P; (7.3): annuli, arcs G*, exponent 2(1−γ) = 5/3 ≥ 1; orthogonality for fixed j−k | correct |
| 7.1 | expansion in ζ̄−c̄_I, \|ξ̄−ρc̄_I\| ≥ 2d; roles of ζ̄ and ξ | correct |
| Section 8 | (8.1) needs δ_κ for the arcs of one grid with the other grid random: independent; (I) near pairs use global tests; far pairs ratio π/8; (II) Π₀f^{good} = 0; absorption since N < ∞ for fixed ρ | correct |

*Order of the factors.* v = ∫ψ dσ u = σ(E)^{1/2}v′ is measured in L²(w) by w(J)^{1/2}v, so ‖w^{1/2}σ^{1/2}‖ appears, which is the matrix A₂ constant. The conditions are invariant under (A,B) → (AC^{−*},BC), as they must be, because BA* does not change.
*Dependence on r.* Traces cost powers of r, (5.6) a power of r, the determinants 16^r in each of Lemmas 2 and 3. So C(r) ≤ e^{Cr} is correct.
*Order of constants.* γ = 1/6; κ absolute (2^{κ/2} ≥ 2π, 2δ_κ^{1/2} ≤ ½); then C_r; then M → ∞. Consistent.

*Numerical control* (`n013_audit2_code/lemma_checks.py`, 120 random trees, r ≤ 3, also rank-deficient measures): (5.5) to 1e-16, (5.13) to 2e-9; Lemma 1 ≤ 1.0000; (5.8) ≤ 0.57; (5.11) ≤ 1.0000; the inequalities before (5.7) in Lemmas 2 and 3 ≤ 0.27 and ≤ 0.15 (must be ≤ 1); Lemma 4 far below its bound.

## Section 9 (atoms, r = 1, uniformity)
* **9.1** correct: the Poisson kernel at ζ₀ is (1+t)/(1−t), so 𝒜 < ∞ forces w({ζ₀})σ({ζ₀}) = 0; necessity also directly: E₂(XU₁−U₂X)E₁ = 0 for the eigenprojections at ζ₀. The example diag(1,0), diag(0,1) gives T_ρ = 0.
* **9.2** (brief proof that indicators suffice for r = 1) correct; I filled in: (i) for d(ζ,ξ) ≥ θs(ξ) the kernel is ≤ C_θ min(1/d(ξ,z),1/d(ζ,z)); Muckenhoupt's conditions sup_tσ{d ≤ t}∫_{d≥t}dw/d² ≤ C𝒜² and the dual one follow from (3.2) for the arcs centred at z, also with atoms (let the arc shrink to z), and {ξ = ζ = z} has product measure 0 by 9.1. (ii) dist(ξ,I) ≥ s(ξ) for ξ ∉ I; on J the oscillation of p is ≤ Cθ|p|, because |ξ−a| ≥ ½|ξ−ζ₀|; the remaining errors are ≤ C sup_J|p|σ(J)/|J|. Bounded overlap: correct.
* **9.3** correct (see B). The remark that sup_ρ is needed in (b) is trivial and correct.

## D (second part). Does the theorem answer the printed question?
* The source asks "what can be said about Z if it almost intertwines two singular unitary operators?", says that the case of rank one is already interesting, and points to the two-weight Hilbert transform "and to the criteria of its boundedness". It fixes no target. Theorem 2 is the criterion of exactly this kind for every finite rank. Item (a) of the list "Open" on the sheet asks for "testing conditions, or other local conditions on the spectral measures, for the existence of a bounded X with XU₁−U₂X = Σ(·,a_j)b_j, for singular U₁, U₂ and r ≥ 2". With Ae_j = a_j, Be_j = b_j this is Theorem 2; the answer is complete. (Singularity is not needed.)
* *Is the condition really stated in terms of the spectral measures?* Yes. M_A(E) = (⟨1_E(U₁)a_j,a_i⟩) and M_B are the matrix spectral measures; 𝒜 and the tests use nothing else, and they do not depend on the choice of A, B for a given commutator BA* (invariance checked in B). As for r = 1, the tests contain the operator and a supremum over ρ; it is a testing theorem, not a condition on the masses of arcs alone.
* The three status panels: panel 2 names as missing "conditions on the two matrix spectral measures (for instance a matrix Poisson-A₂ condition with testing conditions) that are necessary and sufficient"; panels 1 and 3 say the same in one line. Section 11 quotes them correctly.
* *What stays open:* infinite rank; whether constant vectors suffice for r ≥ 2; whether A₂ follows from the tests; the growth of C(r); items (b), (c) of the sheet.
* *Places on the sheet that must be changed besides item (a)* (Section 13 of the text names only the list "Open"): the status paragraph at the top ("Open: testing conditions for commutators of rank ≥ 2"); Section 2, bullet "Any finite rank" ("for r ≥ 2 we know of no such characterization") and bullet "Status"; the Summary ("What is open: ..."); the paragraph "What this says about the question" ("For rank two or more a criterion ... is still missing").

## Novelty and credit (searches of 29 December 2026, 20:45-20:55 PT; not exhaustive; the arXiv interface refused my queries, so I used a web search and full texts)
* Matrix measures and tests, dyadic operators only: Bickel-Wick (arXiv:1407.3819), Bickel-Culiuc-Treil-Wick (Trans. AMS 371 (2019)). One matrix weight: Treil-Volberg (1997), Bickel-Petermichl-Wick. Kerr: a sufficient condition for two matrix weights, not a characterization (Treil-Volberg, Bickel-Petermichl-Wick and Kerr quoted from memory, not looked up again). Culiuc-Treil: the embedding theorem. Li-Liang-Shen-Wick (arXiv:2609.17054, September 2026): commutators between two matrix A_p weights, no testing theorem. Scalar measures: Li-Shen-Volberg-Wick (arXiv:2612.32079), Li-Sawyer-Shen-Wick (arXiv:2612.37913), Sawyer (arXiv:2302.13920v14).
* I found no characterization for the Hilbert or Cauchy transform with two matrix measures and no testing criterion for commutators of rank ≥ 2. "New as far as we can tell for r ≥ 2" is justified.
* *Credit.* I read Sections 3.4, 3.5 and the beginning of Section 4 of arXiv:2612.32079 (not its Sections 5-11) and searched its full text. There the main sum is done with ordinary averages and "regular cubes", chosen by the size of ρ_Q = σ(Q)/m_Q; polynomials enter afterwards through the Culiuc-Treil embedding, tested on f = p1_S. I found no averages of the type g_P (minimizers with the tail m_P) and nothing like Lemmas 1, 3, 4. The estimates (3.9), (3.10) there are the scalar form of Lemma 5. The credit in Section 10 is fair.

## C. Attempts to refute Theorem 1 numerically
All measures are finite sums of atoms, σ and w without common atoms, so ρ → 1 is included. N = ‖T‖.
* **C1, matrix cascades** (`cascades.py`): σ, w on 2^d + 2^d interlaced atoms with masses from positive matrix martingales; σ = w^{-1} ("dual"), independent, or with directions that rotate with the scale ("rot", like the matrix A₂ counterexample); relative jumps 0.5 and 0.85. Only a part of the arcs is tested, so the ratios are upper bounds. For r = 1, 2, 3 and 8, 16, 32, 64 atoms, N/(𝒜+𝔗+𝔗*) lies between 0.25 and 0.33 in all 18 families, although 𝒜 grows up to 62. No growth with the number of atoms, and no visible difference between r = 1 (known theorem) and r = 2, 3.
* **C2, direct test of Proposition 8** (`prop8_check.py`): κ = 6, γ = 1/6, arcs good exactly as in 4.2, one cluster of 4 atoms of w in a good arc for almost every Q of generation ≤ n. K = norm of f ↦ (Δ′_JTΠ_jf)_J. For r = 1, 2, two sizes of fluctuation and n = 1,...,5 (up to 59 arcs J) the largest K/(𝒜+𝔗) is 0.40, at n = 3; the values at n = 5 are at most 0.14. No growth with the depth. (𝔗* is not used, in agreement with the claim that the lower half needs only 𝔗.)

## Issues (nothing fatal, nothing that must be fixed for the validity)
| No. | Place | Kind | Text of the fix |
|---|---|---|---|
| 1 | 9.2, "after the Cayley transform" | cosmetic | With ζ = (y−i)/(y+i) one has 1/(ξ−ζ) = (x+i)(y+i)/(2i(x−y)). So f = 1_I on the circle corresponds to F = 1_I/(y−i) on the line (with dσ′ = \|y+i\|²dσ), not to 1_I. Add: "Since 1/(y−i) is constant up to small relative errors on intervals of length θ(1+\|y\|), the argument below shows that the two families of tests are equivalent, up to C𝒜." This concerns only the remark that r = 1 is known, not the theorem. |
| 2 | Theorem 2 | cosmetic | Add: "The conditions do not depend on the choice of A, B: if BA* = B′A′* with A′ = AC^{−*}, B′ = BC, then M_{A′} = C^{−1}M_AC^{−*}, M_{B′} = C*M_BC, and 𝒜, 𝔗_ρ, 𝔗_ρ* do not change." |
| 3 | Section 10 | cosmetic | Add the matrix A₂ counterexample (Domelevo, Petermichl, Treil, Volberg, arXiv:2402.06961): there ‖H‖ ≥ c𝒜³ for r = 2; in the dyadic model the bound is attained on f = 1_IW^{−1}e, that is, on a test of Theorem 1, and for H on a small perturbation of such a function (see part D). So for matrices 𝒜 alone is far from sufficient even for one weight, and the tests see the full growth. Add also arXiv:2612.37913 (scalar measures) and arXiv:2609.17054 (commutators, two matrix weights). |
| 4 | Section 13 | for the integration | The four further places on the sheet listed in part D must be changed together with item (a). |

## What I did not check
Sections 5-11 of arXiv:2612.32079 (not used in the proof); the papers of Kerr, Treil-Volberg and Bickel-Petermichl-Wick (quoted from memory); the true size of C(r); the constructor's own numerical examples.
