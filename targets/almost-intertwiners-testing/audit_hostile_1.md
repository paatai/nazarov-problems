Curated by Paata Ivanisvili

# N013, hostile audit 1 of `targets/almost-intertwiners-testing/constructor_S.md` (md5 2de598d17cc224bfc84319bb083f2712)

Auditor 1. Started Tuesday 29 December 2026, 20:26 PT, finished 20:46 PT. No other n013_* file was opened.

## Verdicts

| Claim | Verdict |
|---|---|
| Theorem 1 (‖T_ρ‖ ≤ C(r)(𝒜+𝔗_ρ+𝔗_ρ*), all r < ∞, all matrix measures, uniform in ρ) | **VALID** |
| Theorem 2 (criterion for XU₁−U₂X = BA*, constants 6 and C(r)) | **VALID** |
| Lemmas 1, 2, 3, 4, 5, 6; Propositions 7, 8; 7.1 (adjoint) | **VALID** |
| 9.1 (atoms), 9.2 (r = 1, indicators suffice), 9.3 | VALID (9.2 is brief; I filled in the details; it is not used) |

No fatal issue and no necessary fix. Three cosmetic remarks and one supplement (the A₂ condition in Theorem 2 (b) is superfluous) are at the end.

## Table: step – what I checked – result

| Step | What I checked | Result |
|---|---|---|
| 2.1 | (2.1); summation by parts for Y_ρ; bound 2‖X‖; WOT cluster points, sign X = −Y | correct |
| 2.2 | J_A, J_B isometric, reducing subspaces, J_B*Y_ρJ_A = T_ρ, so ‖Y_ρ‖ = ‖T_ρ‖ | correct |
| 2.3 | C_i unitary, (1−\|z\|²)(U−z)^{-1} = C+z̄, resolvent identity, G_i*G_i = Poisson integrals, polar decomposition, constant 2+2+2 = 6 | correct |
| (3.1)–(3.4) | order of the products; trace ≤ r·norm²; z = (1−\|S\|)c_S; \|S\| > ½ separately; v = σ(E)^{1/2}v′ | correct |
| 4.1, 4.2 | projections, density uniform in ω, half-open arcs, J in exactly one P_k(J), probability (4.2) | correct |
| (5.1)–(5.5) | V, ι, 𝔛, m̂ invertible on 𝔛, recursion m̂_P = σ̂(P)+¼m̂_{P̂}, case P = P₀ (g_{P̂₀} = 0) | correct |
| Lemma 1 | J_C = ‖1_C(φ−p)‖²+¼J_P, Z(P), 𝒵_{j+1} ≥ ½𝒱_j, telescoping, 𝒮₀ = ‖φ‖²−𝒱₀ | correct |
| 5.3 | adjugate degree ≤ 2r−1, 1 ≤ det ≤ 4^r, X₁ ≤ X₀ is what is needed | correct |
| Lemma 2 | (5.8) needs an exponent > 2 in the weight; Λ_P only on 𝒫_n; extra generation n+1 | correct |
| Lemma 3 | (5.9), (5.10), test vector Y_Pz_P, (5.11), singular σ̂(P), independence of the choice of φ_P | correct |
| Lemma 4 | θ may depend on J (only ΣN_C[x_C] enters); ΣN_C ≤ 3m̂_P; (5.14); factor (i+1)² | correct |
| 6.1, 6.2 | ratio ≤ ¼, two cancelled terms, separation of c_J and P∖P[Q] by an end point of P_{k+1}(J), (6.4) with γ = 1/6 | correct |
| Lemma 5, 6 | squares summed over J with tr(w(J)·); weight (\|S\|/\|A\|)³; discretization starts at i ≥ 1, so all arcs lie in E; i₀ depends on n, κ only | correct |
| Prop. 7 | (7.2); hypotheses of Lemmas 2 and 3; (7.1) with P₀ = S and the global m̂_P; every test is 1_S p_c with S ∈ 𝒟, a half-open arc, p_c = c₀+ζ̄c₁ | correct |
| Prop. 8 | Σb_{P,Q}(f_P−f_{P̂}) = Σa_{P,Q}f_P; (7.3) with arcs G, G*, also G* = 𝕋 | correct |
| 8 | E over the other grid; near pairs with the global norm of T(1_Cp); far pairs (ratio π/8); (II), (III); N < ∞ for fixed ρ, so the term 2δ_κ^{1/2}N is absorbed; M → ∞ uniformly in the grids | correct |
| constants | order γ, κ absolute → C_r; nothing depends on ρ, σ, w, n, M, grids | correct |

## The three points that decide the validity (own derivations)

**D1. Lemma 3 (the only place where the unweighted averages f_P enter).** Put u_P = φ_P−g_{P̂}. Then δ_P = (1−Y_P)u_P and y_P = Y_Pu_P. For the functional 𝒬_P = min_z{‖1_P(φ−p_{g_{P̂}}−p_z)‖²+s𝕃_P[z]} the step from P to its children shifts the function by p_{δ_P}. If z_P is optimal at P, the vector Y_Pz_P is admissible at both children, and the error u_P−z_P becomes u_P−δ_P−Y_Pz_P = Y_P(u_P−z_P). In the coordinates v = m̂_P^{1/2}x, σ̂(P) = m̂^{1/2}Km̂^{1/2} and Y_P = m̂^{-1/2}(1−K)m̂^{1/2} are functions of **the same** self-adjoint K, 0 ≤ K ≤ 1; so σ̂(P)[Y_Px] = ⟨K(1−K)²v,v⟩ ≤ σ̂(P)[x]. This is the point where a non-commuting pair could have destroyed the argument; it does not, because Y_P is built from σ̂(P) and m̂_P only. The definition of 𝕃_P gives 𝕃_P[z_P]−Σ_C𝕃_C[Y_Pz_P] = Λ_P[Y_Pz_P], hence ΣsΛ_P[Y_Pz_P(s)] ≤ ‖φ‖². The passage to s = 0 needs only 𝕃_P ≤ σ̂(P) on ran σ̂(P). Correct for every rank.

**D2. No circularity between Lemma 3 and the tests.** For φ = 1_Sp_z one has φ_P = z for all P ⊆ S, so the full sum Σa_{P,Q}φ_P is b_{S,Q}z = B[Q]T(1_Sp_z), which is controlled by one test. (7.1) for this φ (it uses only 𝒜, 𝔗, Lemmas 1, 2, 5, 6, not Lemma 3) shows that Σ_{Q⊆S}‖a_{Q,Q}y_Q‖² ≤ C_rHσ̂(S)[z], and by y_P = Y_Py_{P̂} the left side is exactly 𝕃_S[z]. So the hypothesis of Lemma 3 is a consequence of one test per arc. Correct.

**D3. Why no energy condition appears.** For good J, |J|²/R³ ≈ |Q|^{3/2}|P|^{-5/2}. After squaring and one use of A₂ the tail of an arc S costs Σ_{A⊋S}(|S|/|A|)³σ̂(A), and the exponent 3 > 2 is dominated by m̂_S (exponent 2) with room for (5.8). With projections on constants only the exponent would be 2−4γ < 2, and the argument would fail; this is why the tests with e₁ ≠ 0 enter. Correct.

## Numerical attacks (programs in `n013_audit1_code/`)

- `lemmas123.py`: random trees with r = 1, 2, 3, rank-one atoms, directions rotating with the scale, clusters down to 2^{-10}: Lemma 1, largest eigenvalue of the form 1.000000 (attained, never larger); Lemma 2, quotient ≤ 1.34; identity (5.5) confirmed.
- `lemma3_adversarial.py`, `lemma3_check_outlier.py`: Lemma 3 with optimized Λ_P: quotient ≤ 1.22; one double-precision outlier 3.17 disappears in 60-digit arithmetic (120 trials, ≤ 0.94).
- `theorem1.py`, `theorem1_tests_vs_norm.py`: hill climbing over positions, masses and directions, up to 12+12 atoms: N/(𝒜+𝔗+𝔗*) ≤ 0.302 and N/max(𝔗,𝔗*,𝒜/4) ≤ 1.15 for r = 1 and ≤ 1.08 for r = 2; no growth with the number of atoms, r = 2 is not worse than r = 1.

- `check_identities.py` (second pass): with the true kernel of T_ρ, random matrix measures (r ≤ 3) and random arcs P₀ = S: the decomposition behind (7.1), (7.2), formula (5.13) and Σa_{P,Q}φ_P = b_{S,Q}z hold up to a relative error 4·10^{-13}.

I also tried to build a counterexample from vector-singular pairs (σ = μ₂pp*+μ₁nn*, w = νpp*, p = (1,ζ̄), n = (1,−ζ̄)): the mixed kernel is then bounded, T is a scalar two-weight operator plus an operator of rank one, and the affine tests see every failure. No contradiction.

## Supplement (auditor's addition, with proof; to be checked by a second reader): in Theorem 2 (b) the A₂ condition is superfluous

**Claim.** Let t be the supremum, over ρ < 1, arcs I and constant vectors e, of ‖T_ρ(1_Ie)‖_w/‖1_Ie‖_σ and ‖T_ρ*(1_Ie)‖_σ/‖1_Ie‖_w. Then 𝒜 ≤ C_r t. So (a) of Theorem 2 is equivalent to sup_ρ(𝔗_ρ+𝔗_ρ*) < ∞ alone, and m ≤ C(r)sup_ρ(𝔗_ρ+𝔗_ρ*). (Theorem 1 for a single ρ still needs 𝒜.)

*Proof.* **(S1)** *Atoms.* Let half-open arcs I_n shrink to {ζ₀}. Then T_ρ(1_{I_n}e)(ζ₀) → σ({ζ₀})e/(ζ₀(1−ρ)), so |w({ζ₀})^{1/2}σ({ζ₀})e| ≤ (1−ρ)t σ(𝕋)[e]^{1/2} for all ρ < 1, i.e. w({ζ₀})σ({ζ₀}) = 0.
**(S2)** *Tails.* Let |I| ≤ 1/8, c = c_I, F = {d(·,c) ≥ 4|I|}, Σ_F = ∫_F|c−ζ|^{-2}dσ(ζ), X = ‖Σ_F^{1/2}w(I)^{1/2}‖ < ∞. Then X ≤ (4/3)t. For ρ → 1, T_ρ*(1_Ie) → Σ_{l≥0}(−1)^l(c̄−ζ̄)^{−l−1}v_l uniformly on F, v_l = ∫_I(ξ̄−c̄)^ldw(ξ)e, because |ξ−c| ≤ π|I| on I and |ζ−c| ≥ 16|I| on F. By (3.4), v_l = w(I)^{1/2}v_l′ with |v_l′| ≤ (π|I|)^lw(I)[e]^{1/2}. So the l-th term has the norm ≤ (16|I|)^{−l}|Σ_F^{1/2}v_l| ≤ (π/16)^lX w(I)[e]^{1/2} in L²(σ|_F), and the term l = 0 has the norm |Σ_F^{1/2}w(I)e|. Hence |Σ_F^{1/2}w(I)e| ≤ (t+X/4)w(I)[e]^{1/2} for all e, that is, X ≤ t+X/4. The same holds with σ, w exchanged (T_ρ instead of T_ρ*).
**(S3)** *Local part: tr(w(G)σ(G)) ≤ C_rt²|G|² for every arc G.* Let |G| ≤ ½, and let 𝒢_k be the division of G into 2ᵏ equal arcs. For ξ ≠ ζ in G let k be the first index for which the arcs I ∋ ξ, I′ ∋ ζ of 𝒢_k have an index difference ≥ 5; it is then ≤ 9, |I| ≤ 1/16, and I′ ⊂ {4|I| ≤ d(·,c_I) ≤ 10|I|}. By (S2), tr(w(I)σ(I′)) ≤ (20π|I|)²rX² ≤ C_rt²4^{−k}|G|². For given k there are ≤ 10·2ᵏ such pairs. tr(dw(ξ)dσ(ζ)) is a positive measure on 𝕋×𝕋, and its mass on the diagonal is Σtr(w({ζ})σ({ζ})) = 0 by (S1). Sum over k. If |G| > ½, divide 𝕋 into 64 equal arcs; pairs with cyclic index difference ≥ 5 are estimated by (S2), the other pairs lie in an arc of length 5/64.
**(S4)** *Poisson integrals.* Let z = (1−s)c, 0 < s ≤ 1. Then (1−|z|²)|ζ−z|^{−2} ≤ Cs(s+d(ζ,c))^{−2}. With A₀ = {d(·,c) < s}, A_i = {2^{i−1}s ≤ d(·,c) < 2ⁱs}: tr(P_z[w]P_z[σ]) ≤ CΣ_{i,j}s^{−2}4^{−i−j}tr(w(A_i)σ(A_j)). For |i−j| ≤ 4 both sets lie in an arc of length C2ⁱs (or in 𝕋), and (S3) gives the term ≤ C_rt²4^{−i}. For j ≥ i+5 put I = {d(·,c) < 2ⁱs}, |I| ≤ 1/8; A_j ⊂ {d(·,c) ≥ 8|I|}, and s^{−2}4^{−j} ≤ C|ζ−c|^{−2} on A_j, so the sum over these j is ≤ C4^{−i}tr(w(I)Σ_F) ≤ C_rt²4^{−i}. The case i ≥ j+5 is symmetric. Hence 𝒜² ≤ sup_z tr(P_z[w]P_z[σ]) ≤ C_rt². ∎
Numerically (`a2_from_tests.py`, hill climbing, r = 1, 2): 𝒜/t never exceeds 2.000.

## Issues (all cosmetic)

1. *Credit.* B[Q], a_{P,Q}, b_{S,Q}, the identity Σ_Pb_{P,Q}(f_P−f_{P̂}) = Σ_Pa_{P,Q}f_P, the estimate (6.3), the goodness condition with U = 2^{−κ/2}, and the reduction of the last term to functions 1_Sp with a matrix Carleson embedding are those of Li, Shen, Volberg and Wick, arXiv:2612.32079, (3.2)–(3.6) and Section 4 (Lemma 4.1 there, after Culiuc and Treil). Text to add in Section 10 (ii): "The notation B[Q], a_{P,Q}, b_{S,Q}, formula (3.5) and estimate (3.6) of that paper, and its treatment of the last term by functions 1_Sp (Section 4 there), are used here for vector functions, with proofs." New are the Poisson averages g_P, Lemmas 1, 2, 4, the form of Lemma 3 with the products Y_Q⋯Y_P, and the matrix setting.
2. *6.1 and 8 (I).* In 8 (I) the hypothesis R ≥ 2π|J| of 6.1 need not hold (R = D/2 > 4s). The text says so and uses the ratio π/8, which is enough. Clearer: state 6.1 under the hypothesis π|J| ≤ (π/8)·2R and add "for R ≥ 2π|J| the ratio is ≤ ¼".
3. *9.2.* Add: "J denotes an arc in I that contains all ζ with d(ζ,ξ) < θs(ξ) for the points ξ of the arc of length θ2^{−m}; the difference between T1_J(ξ) and the truncated integral is ≤ Cσ(J)/|J|", and quote Hardy's inequality for two measures (Muckenhoupt). Then the sentence "Nothing else is quoted" in Section 10 should be restricted to Theorems 1 and 2.

If the supplement is accepted, item (1) of the proposed sheet text can be replaced by the remark "(2) implies the matrix Poisson-A₂ condition, and M_B({ζ})M_A({ζ}) = 0 for every ζ".

## Does the theorem answer the question of the sheet?

The source asks "what can be said about Z if it almost intertwines two singular unitary operators", names the case of rank one, and says that this "leads again to two-weight Hilbert transform and to the critirea of its boundedness". It fixes no target, so no theorem settles it completely. The sheet names as open: "for commutators of rank ≥ 2, conditions on the spectral measures for the existence of the operator that can be tested". Theorem 2 removes exactly this item: for every finite rank and all unitary U₁, U₂ (in particular singular ones) the solvability of ZU₁−U₂Z = BA* is decided by tests on arcs for the two matrix spectral measures, the analogue of the two-weight theorem to which the source refers. Still open: a testing criterion for compact commutators of infinite rank (C(r) grows with r), the true dependence on r, and whether constant test vectors suffice for r ≥ 2. (I tried to refute the latter with nearly orthogonal rotating directions; the A₂ condition for the mixed part excluded the examples that I tried.)

## Novelty and credit

Searches (29 December 2026; web and arXiv; full texts of arXiv:2612.32079, 2612.37913 and 2302.13920v14 searched for matrix or vector-valued versions): no two-weight theorem of this type for the Hilbert or Cauchy transform with two matrix measures was found; known are the scalar case, well localized (dyadic) operators with matrix measures (Bickel, Culiuc, Treil, Wick 2019), and one matrix weight (Treil, Volberg 1997). So Theorems 1 and 2 are new as far as I can tell for r ≥ 2; for r = 1 they are known in substance. Credit for the scheme: see issue 1.

## Not checked

The numerical claims of the constructor (72 examples); the history of the panels; the quoted literature beyond the papers named above.
