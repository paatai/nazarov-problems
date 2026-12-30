Curated by Paata Ivanisvili

# N132 (union of two Zygmund spectra), target union-two-spectra-3: constructor report A
New classes of pairs for which Nazarov's question has a positive answer (all sets of positive measure, or all sets of measure > 1/3), and why the general count of bad
directions does not follow from flatness. Tuesday 29 December 2026, started 07:56 PT; first complete version 17:23 PT; date of this version: end of Section 10.

**Status: PARTIAL.** For Λ_1, Λ_2 ⊂ ℤ with R(Λ_1), R(Λ_2) ≤ R let M(k) be the number of representations k = a−b, a∈Λ_1, b∈Λ_2. The uniform theorem for Λ_1∪Λ_2 is proved here
for ALL sets E of positive measure if the k < 0 with M(k) > R lie in boundedly many dyadic intervals (−2^{s+1},−2^s]; there is no condition on the k > 0 (Theorem 1; there is a version for J sets).
This contains all separated pairs (Λ_1 ⊂ ℕ, Λ_2 ⊂ −ℕ), unions of J consecutive blocks, and all pairs for which the differences of large multiplicity have sizes in one interval [δL,L]. If only
min(M(k),M(−k)) ≤ R for all k ≥ 1, for example if a+a' = b+b' has no solution with a,a'∈Λ_1, b,b'∈Λ_2, the uniform theorem is proved for μ(E) > 1/3 (Theorem 2). So what remains of the question,
μ(E) ≤ 1/2, concerns pairs with differences of unbounded multiplicity at unboundedly many dyadic scales on both sides of 0.
Method: Nazarov's averaging over many bad functions turns the problem into a statement about one bounded function g, the averaged product of the two parts, with g ≈ −1/2 on E. Differences of
small multiplicity do not contribute to g. In Theorem 1 the function 1/2+g has the value 1/2 at the frequency 0, and one shows with Jensen's formula and an induction over the scales of its negative
frequencies that it is not small on E. In Theorem 2 two moments of g vanish and a Fejér kernel bounds μ(E) by 1/3.
Second part (obstructions): the count of bad directions would follow from a purely arithmetic statement (ARITH) (Lemma A), but (ARITH) is false (Proposition B), and so is
the compactness of the cross matrix for bounded multipliers with small Fourier coefficients; exact grids are rigid without torsion (Proposition C) but approximate ones exist
in ℤ. Section 5 gives the smallest missing lemma in exact form.
**Not claimed:** the question for general pairs when μ(E) ≤ 1/2; any counterexample; optimal thresholds or explicit constants.

## 1. Claims (self-contained)
Notation. 𝕋 = ℝ/ℤ with normalized Lebesgue measure μ, e_k(x) = e^{2πikx}, f̂(k) = ∫f e_{−k}dμ. For Λ ⊂ ℤ: R(Λ) = sup_{r≠0}#{(λ,λ')∈Λ²: λ−λ' = r},
L²_Λ = {f∈L²(𝕋): f̂ = 0 off Λ}, P_Λ the orthogonal projection onto L²_Λ, C(E,Λ) the best constant in ‖f‖² ≤ C∫_E|f|²dμ, f∈L²_Λ.

> **Theorem 1.** For all J, R∈ℕ and D∈ℕ∪{0} there is a function G_{J,R,D}: (0,1] → [1,∞) with the following property. Let Λ ⊂ ℤ be contained in a union of J sets Γ_ν with R(Γ_ν) ≤ R, and
> let Λ = Λ^{(1)}∪…∪Λ^{(J)} be a disjoint union (some of the sets may be empty) such that
> (∗) for all 1 ≤ i ≤ j ≤ J the integers k < 0 which have more than R representations k = λ'−λ with λ∈Λ^{(i)}, λ'∈Λ^{(j)} lie in at most D of the intervals (−2^{s+1},−2^s], s = 0,1,2,…
> Then C(E,Λ) ≤ G_{J,R,D}(μ(E)) for every measurable E ⊂ 𝕋 with μ(E) > 0.
>
> *Special cases.* For Λ_1, Λ_2 ⊂ ℤ and k∈ℤ let M(k) = #{(a,b)∈Λ_1×Λ_2: a−b = k}. In (a)–(c) and (e) let R(Λ_1), R(Λ_2) ≤ R. The bounds hold for all E with μ(E) > 0.
> (a) If {k ≥ 1: M(−k) > R} meets at most D of the intervals [2^s,2^{s+1}), or {k ≥ 1: M(k) > R} meets at most D of them, then C(E,Λ_1∪Λ_2) ≤ G_{2,R,D}(μ(E)).
> (b) This holds with D = 0 if one spectrum lies to the left of the other (b < a for all b∈Λ_2, a∈Λ_1, or a < b for all a, b), for example if Λ_1 ⊂ ℕ and Λ_2 ⊂ −ℕ.
> (c) Let 0 < δ ≤ 1 ≤ L. If all k ≠ 0 with M(k) > R satisfy δL ≤ |k| ≤ L, then C(E,Λ_1∪Λ_2) is bounded by a function of R, δ and μ(E).
> (d) If Λ is a union of J consecutive blocks (λ < λ' for λ∈Λ^{(i)}, λ'∈Λ^{(j)}, i < j) with R(Λ^{(j)}) ≤ R, then C(E,Λ) ≤ G_{J,R,0}(μ(E)).
> (e) Let Λ_1∩Λ_2 = ∅, and let 𝒮 be a set of at most D integers s ≥ 0. Call (a,b)∈Λ_1×Λ_2 an essential pair if M(a−b) > R and |a−b| lies in no interval [2^s,2^{s+1}), s∈𝒮. Let J ≥ 2, and
> suppose that there is no sequence λ_0 < λ_1 < … < λ_J in Λ_1∪Λ_2 in which any two consecutive elements form an essential pair. Then C(E,Λ_1∪Λ_2) ≤ G_{J,4R,D}(μ(E)).
>
> **Theorem 2 (no large multiplicity at both k and −k).** For R∈ℕ and m∈(1/3,1] there is H_R(m) < ∞ such that C(E,Λ_1∪Λ_2) ≤ H_R(m) for every measurable E with μ(E) ≥ m and all
> Λ_1, Λ_2 ⊂ ℤ with R(Λ_1), R(Λ_2) ≤ R and min{M(k),M(−k)} ≤ R for all k ≥ 1, M as above. The last condition holds, for example, if there is no relation
> a+a' = b+b' with a,a'∈Λ_1 and b,b'∈Λ_2 (repetitions allowed).
>
> **Proposition 3 (all pairs).** Let R∈ℕ, let Λ_1, Λ_2 ⊂ ℤ be finite and disjoint with R(Λ_1), R(Λ_2) ≤ R, let N ≥ R, let γ_1,…,γ_N ∈ L²_{Λ_1∪Λ_2} be orthonormal, and let E ⊂ 𝕋 be
> measurable with N^{-1}Σ_i∫_E|γ_i|²dμ ≤ ε. Put g = N^{-1}Σ_iP_{Λ_1}γ_i·conj(P_{Λ_2}γ_i) and ρ(a,b) = N^{-1}Σ_iγ̂_i(a)·conj γ̂_i(b). Then
> μ(E) ≤ 1/3 + (8/9)Re∫g² dμ + 6(ε^{1/2}+(R/N)^{1/2}), and ∫g² dμ = Σρ(a,b)ρ(a',b') over all a,a'∈Λ_1, b,b'∈Λ_2 with a+a' = b+b'.

> **Proposition 4 (bad families for sets of measure close to ½).** In the situation of Proposition 3 let m = μ(E) ≤ ½ and η² = 1−2m+2ε+4(R/N)^{1/2}. For t∈𝕋 let s(t) be the measure of the set of
> all x such that exactly one of the points x, x+t lies in E, and let A_t be the N×N matrix with the entries ⟨(P_{Λ_1}γ_i)(·+t),P_{Λ_1}γ_j⟩. Then
> min{s(t),1−s(t)}·N^{-1}‖A_t‖_{S_1} ≤ η+(R/N)^{1/2} for all t∈𝕋, where ‖·‖_{S_1} is the trace norm. The same holds for Λ_2.

> **Proposition 5 (bad families have energy at small scales).** For every m∈(0,1) there is c(m) > 0 such that for all R∈ℕ and δ∈(0,1] there are N_0∈ℕ and ε_0 > 0 with the following property. In the
> situation of Proposition 3 let L ≥ 1 be such that M(k) ≤ R for all k < −L, and let N ≥ N_0, μ(E) ≥ m and ε ≤ ε_0. Then Σ_{−δL<k<0}|ĝ(k)|² ≥ c(m). The same holds for the sum over 0 < k < δL if
> M(k) ≤ R for all k > L.

The exact form of what is missing for N132 is Lemma E in Section 5.

For the second part: for disjoint finite Λ_1, Λ_2 ⊂ ℤ a *state* is a positive semidefinite matrix ρ = (ρ(a,b))_{a,b∈Λ_1∪Λ_2} with trace 1; ‖ρ‖ is its operator norm, ρ_a = ρ(a,a), and
D_k(ρ) = Σ_{a∈Λ_1,b∈Λ_2,a−b=k}ρ(a,b). (For ρ = N^{-1}Σγ̂_i⊗conj γ̂_i with γ_i orthonormal, D_k(ρ) = ĝ(k) and ‖ρ‖ = 1/N.)

> **(ARITH_R)** For every ε > 0 there is η > 0 such that Σ_{k:|D_k(ρ)|≤η}|D_k(ρ)|² ≤ ε for all disjoint finite Λ_1, Λ_2 ⊂ ℤ with R(Λ_1), R(Λ_2) ≤ R
> and all states ρ with ‖ρ‖ ≤ η.
>
> **Lemma A.** If (ARITH_R) holds, there is F_R: (0,1] → (0,∞) with C(E,Λ_1∪Λ_2) ≤ F_R(μ(E)) for all Λ_1, Λ_2 ⊂ ℤ with R(Λ_1), R(Λ_2) ≤ R and all
> measurable E ⊂ 𝕋 with μ(E) > 0.
>
> **Proposition B.** (a) (ARITH_R) is false for every R ≥ 1. More precisely, for every η > 0 there are disjoint finite Λ_1, Λ_2 ⊂ ℤ with
> R(Λ_1), R(Λ_2) ≤ 1 and a state ρ with ‖ρ‖ ≤ η, max_k|D_k(ρ)| ≤ η and Σ_k|D_k(ρ)|² ≥ 1/33.
> (b) For every M ∈ ℕ there are a trigonometric polynomial Φ: 𝕋 → [0,1] with |Φ̂(r)| ≤ 1/M for all r ≠ 0, and disjoint finite Λ_1, Λ_2 ⊂ ℤ with
> R(Λ_1), R(Λ_2) ≤ 1, such that the matrix (Φ̂(b−a))_{a∈Λ_1,b∈Λ_2} (the matrix of P_{Λ_2}M_ΦP_{Λ_1}) has at least M singular values ≥ 1/140.
>
> **Proposition C.** Let Γ be a torsion-free abelian group, K ⊂ Γ finite with |K| ≥ 2, and V_i, U_i ⊂ Γ (1 ≤ i ≤ N) finite with |V_i| = |U_i| = |K|^{1/2}
> such that (1) for each i the map V_i×U_i → K, (v,u) ↦ v−u, is a bijection, and (2) for i ≠ j every d∈Γ has at most one representation d = v−v'
> with v∈V_i, v'∈V_j and at most one representation d = u−u' with u∈U_i, u'∈U_j. Then N ≤ 2. In F_p³, p an odd prime, there are such families with N = p−1.
>
> **Proposition D.** Let Λ_1, Λ_2 ⊂ ℤ be finite and disjoint with R(Λ_1), R(Λ_2) ≤ R, let ρ be a state with ‖ρ‖ ≤ 1/N, and for m: Λ_1 → ℂ let
> D^m_k = Σ_{a∈Λ_1,b∈Λ_2,a−b=k}m(a)ρ(a,b). There is a self-adjoint operator K on ℓ²(Λ_1), depending only on ρ, with ‖K‖_HS ≤ R, such that for all m
> |Σ_k|D^m_k|² − ⟨K(ρ_1^{1/2}m), ρ_1^{1/2}m⟩| ≤ ‖m‖²_∞/N, where (ρ_1^{1/2}m)(a) = ρ_a^{1/2}m(a). Hence for every η > 0 there is a subspace 𝒲 ⊂ ℓ²(Λ_1) of
> dimension ≤ (R/η)² such that Σ_k|D^m_k|² ≤ ηΣ_aρ_a|m(a)|² + ‖m‖²_∞/N whenever ρ_1^{1/2}m ⊥ 𝒲.

## 2. Claim ledger
| # | Claim | Tag |
|---|---|---|
| 1 | Theorem 1 and its special cases (a)–(e) | [proved] Section 3.2 (uses Lemma P, i.e. the expansion argument of `paper/zygmund-union-large-sets`, Section 2) |
| 2 | Theorem 2, Proposition 3, Remark 2′ | [proved] Section 3.3 (same) |
| 3 | Lemma A | [proved] Section 3.4 (uses Theorem 1.7 and Prop. 3.4 of `paper/zygmund-union`, hence Nazarov's Corollary 3.5′) |
| 4 | Proposition B (a), (b) | [proved] Section 3.5; numerical check of the construction for p = 7, 11, 13, 31 (`code_A/check_prop_B.py`) |
| 5 | Propositions C, D | [proved] Sections 3.6, 3.7 |
| 6 | Lemma E (exact form of the missing lemma, equivalent to N132) | [proved] Section 5 (uses Theorem 1.7 of the paper) |
| 7 | Propositions 4, 5 (structure of bad families) | [proved] Sections 5.1, 5.2 |
| 8 | N132 for general pairs, μ(E) ≤ 1/2 | open; no claim |
| 9 | A counterexample to N132 from the grids of Prop. B | [failed] Section 4: the common product has a spread phase |

## 3. Proofs
References: P1 = `paper/zygmund-union` (Lemma 2.1: monotonicity, finite sets suffice, disjoint pieces; Lemma 2.2(b): C(E,Λ) ≤ 2 if Λ lies in a union of J sets with R ≤ R and
μ(𝕋∖E) ≤ 1/(4J²(1+R)); Lemma 2.3: |χ̂_E(r)| ≤ sin(πm)/π for r ≠ 0, μ(E) = m, and β(m) := m−sin(πm)/π ≥ π²m³/12; Theorem 1.7; Proposition 3.4), P2 = `paper/zygmund-union-large-sets`
(Section 2.2, the self-contained proof of its Theorem 1.1, Steps 1–3), P3 = `paper/sidon-spectra-uniform` (only for comparison). The papers passed two independent audits. For finite Λ, T_E is the operator f ↦ P_Λ(χ_Ef) on L²_Λ, so ⟨T_Ef,f⟩ = ∫_E|f|²dμ.

### 3.1. Two tools
**Lemma P (few bad directions ⟹ bound).** Let J, R, N∈ℕ, 0 < m' < m < 1 and 0 < c_0 ≤ 1. There is F_0 = F_0(J,R,N,m,m',c_0) < ∞ with the following property. Let Λ ⊂ ℤ be finite and contained in
a union of J sets with R ≤ R, and suppose that T_{E'} has at most N eigenvalues < c_0 (with multiplicity) for every E' with μ(E') = m'. Then C(E,Λ) ≤ F_0 for all E with μ(E) ≥ m.
*Proof.* If μ(E') ≥ m', choose E'' ⊂ E' with μ(E'') = m'; then T_{E'} ≥ T_{E''}, so by the min-max principle T_{E'} has at most N eigenvalues < c_0. Let W be its spectral subspace for
[0,c_0). Then dim W ≤ N and, since T_{E'} commutes with P_W, ∫_{E'}|f|²dμ = ⟨T_{E'}f,f⟩ ≥ c_0‖f−P_Wf‖² for f∈L²_Λ. By P1, Lemma 2.2(b), C(E,Λ) ≤ 2 if μ(E) ≥ 1−κ, κ = 1/(4J²(1+R)).
These are exactly the two facts about Λ used in Steps 1–3 of P2, Section 2.2 (there with special values of m', N, c_0, κ). Take c = min{(m−m')/(2N), m'κ} in Step 1; then
Nc < m−m' and c ≤ m'κ, as needed there, and Steps 2 and 3 apply without change. They give C(E,Λ) ≤ 1/θ_* with θ_* > 0 depending only on N, c_0, c and κ. ∎
*Infinite spectra.* The hypotheses of Theorems 1 and 2 pass to subsets. So by P1, Lemma 2.1(b) it is enough to prove these theorems for finite sets.

**Bad families.** Let Λ_1, Λ_2 ⊂ ℤ be finite and disjoint, R(Λ_1), R(Λ_2) ≤ R, Λ = Λ_1∪Λ_2, and let γ_1,…,γ_N∈L²_Λ be orthonormal. Put ρ(a,b) = N^{-1}Σ_iγ̂_i(a)·conj γ̂_i(b) (a,b∈Λ),
F_j = N^{-1}Σ_i|P_{Λ_j}γ_i|², F = N^{-1}Σ_i|γ_i|², g = N^{-1}Σ_iP_{Λ_1}γ_i·conj(P_{Λ_2}γ_i), X = F_1+F_2−1. The matrix (ρ(a,b)) is N^{-1} times a projection of rank N, so
Σ_{a,b}|ρ(a,b)|² = 1/N. We have F = 1+X+2Re g ≥ 0 and:
(F1) p_1+p_2 = 1 for p_j = ∫F_j dμ, and ‖F_j−p_j‖ ≤ (R/N)^{1/2}, so ‖X‖ ≤ 2(R/N)^{1/2};
(F2) |g| ≤ ½(1+X) and |g+½|² ≤ ½F+¼X² at every point;
(F3) if N^{-1}Σ_i∫_E|γ_i|²dμ ≤ ε, then ∫_E|g+½|²dμ ≤ ½ε+R/N;
(F4) for s ≥ 1, ∫g^s dμ = Σρ(a_1,b_1)⋯ρ(a_s,b_s), summed over all a_i∈Λ_1, b_i∈Λ_2 with a_1+…+a_s = b_1+…+b_s. In particular ∫g dμ = 0.
*Proof.* (F1) F̂_j(r) = Σ_{a,a'∈Λ_j,a−a'=r}ρ(a,a') has at most R terms if r ≠ 0, so ‖F_j−p_j‖² ≤ RΣ_{a≠a'}|ρ(a,a')|² ≤ R/N. (F2) By Cauchy–Schwarz |g| ≤ (F_1F_2)^{1/2} ≤ ½(F_1+F_2)
= ½(1+X). Hence |g+½|² = |g|²+Re g+¼ ≤ ¼(1+X)²+½(F−1−X)+¼ = ½F+¼X². (F3) ∫_EF dμ ≤ ε and ∫X²dμ ≤ 4R/N. (F4) g = Σ_{a∈Λ_1,b∈Λ_2}ρ(a,b)e_{a−b}, and
a_1−b_1+…+a_s−b_s = 0 means a_1+…+a_s = b_1+…+b_s; for s = 1 there is no such pair, since Λ_1∩Λ_2 = ∅. ∎

### 3.2. Theorem 1
We call the intervals (−2^{s+1},−2^s], s = 0,1,2,…, the negative dyadic intervals, and write e(ζ) = e^{2πiζ} for ζ∈ℂ.
**Lemma J.** Let 0 < m' < 1, B ≥ 1 and D∈ℕ∪{0}. For n∈ℕ let H_n be a trigonometric polynomial with ‖H_n‖ ≤ B whose negative frequencies lie in at most D negative dyadic intervals (which may depend
on n), and let E_n ⊂ 𝕋 with μ(E_n) ≥ m'. If ∫_{E_n}|H_n|dμ → 0, then Ĥ_n(0) → 0.
*Proof.* Induction on D. Let D = 0. Then H_n(x) = P_n(e(x)) with a polynomial P_n, P_n(0) = Ĥ_n(0). Let τ_n = ∫_{E_n}|H_n|dμ and let n be so large that 2τ_n ≤ m'. By Chebyshev's inequality
|H_n| ≤ 2τ_n/m' on a part of E_n of measure ≥ m'/2. By Jensen's formula and log^+|H_n| ≤ |H_n| we get log|Ĥ_n(0)| ≤ ∫_𝕋log|H_n|dμ ≤ B+(m'/2)log(2τ_n/m') → −∞.
Let D ≥ 1, and let (−2W_n,−W_n], W_n = 2^{s_n}, be the lowest of the D intervals for H_n.
*Step 1: H_n is small above many points.* For Im z ≥ 0 let h_x(z) = Σ_kĤ_n(k)e(k(x+z/W_n)); so h_x(t) = H_n(x+t/W_n) for real t. All frequencies satisfy k/W_n > −2. Hence q_x(z) = e(2z)h_x(z) is a
finite linear combination of functions e(κz) with κ ≥ 0; it is analytic for Im z > 0, bounded and continuous for Im z ≥ 0. So, with p_y(t) = π^{-1}(1+(t−y)²)^{-1},
log|q_x(y+i)| ≤ ∫_ℝlog|q_x(t)|p_y(t)dt (y∈ℝ), and |q_x(t)| = |h_x(t)|, |q_x(y+i)| = e^{−4π}|h_x(y+i)|.
Let S_x = {t∈[−1,1]: x+t/W_n∈E_n}, η(x) = ∫_{S_x}|h_x(t)|dt and N(x) = ∫_ℝ|h_x(t)|(1+t²)^{-1}dt. By Fubini's theorem ∫_𝕋|S_x|dμ = 2μ(E_n) ≥ 2m', ∫_𝕋N dμ = π∫_𝕋|H_n|dμ ≤ πB and
∫_𝕋η dμ = 2∫_{E_n}|H_n|dμ =: η_n² → 0. Since |S_x| ≤ 2, we have |S_x| ≥ m'/2 on a set of measure ≥ 3m'/4. So by Chebyshev's inequality the set
E'_n = {x: |S_x| ≥ m'/2, N(x) ≤ 8πB/m', η(x) ≤ η_n} has measure ≥ 3m'/4−m'/8−η_n ≥ m'/2 for large n.
Let x∈E'_n, Y ≥ 1 and |y| ≤ Y. By Chebyshev's inequality |h_x| ≤ 4η_n/m' on a set S'_x ⊂ S_x with |S'_x| ≥ m'/4. For t∈[−1,1] we have p_y(t) ≥ c_Y := π^{-1}(1+(Y+1)²)^{-1}, and
p_y(t) ≤ 2(1+Y²)π^{-1}(1+t²)^{-1} for all t∈ℝ, because 1+t² ≤ 2(1+y²)(1+(t−y)²). Therefore, if 4η_n ≤ m',
log|q_x(y+i)| ≤ ∫_ℝ|h_x(t)|p_y(t)dt+∫_{S'_x}log|h_x(t)|p_y(t)dt ≤ 16(1+Y²)B/m'+c_Y(m'/4)log(4η_n/m').
The right side tends to −∞ as n → ∞. So δ_n(Y) := sup{|h_x(y+i)|: x∈E'_n, |y| ≤ Y} → 0 (n → ∞) for every fixed Y ≥ 1.
*Step 2: removal of the lowest interval.* Let χ ≥ 0 be a C^∞ function on ℝ with support in [−1,1] and ∫χ = 1, and χ̂(ξ) = ∫χ(t)e(−ξt)dt; so |χ̂| ≤ 1, χ̂(0) = 1 and χ̂(ξ) → 0 as |ξ| → ∞. Put
K_n(x) = ∫_ℝh_x(Yt+i)χ(t)dt = Σ_kĤ_n(k)e^{−2πk/W_n}χ̂(−kY/W_n)e_k(x).
By Step 1, |K_n| ≤ δ_n(Y) on E'_n. The constant term of K_n is Ĥ_n(0). The factor e^{−2πk/W_n} is ≤ 1 for k > 0 and ≤ e^{4π} for −2W_n < k < 0. Let H'_n be the part of K_n with the frequencies
k ∉ (−2W_n,−W_n]. Then ‖H'_n‖ ≤ e^{4π}B, the negative frequencies of H'_n lie in at most D−1 negative dyadic intervals, Ĥ'_n(0) = Ĥ_n(0), and
∫_{E'_n}|H'_n|dμ ≤ δ_n(Y)+‖K_n−H'_n‖ ≤ δ_n(Y)+e^{4π}B·sup_{|ξ|≥Y}|χ̂(ξ)|.
We can choose Y = Y_n → ∞ so slowly that δ_n(Y_n) → 0; then the right side tends to 0. By the induction hypothesis, for D−1, m'/2 and e^{4π}B, we get Ĥ_n(0) = Ĥ'_n(0) → 0. ∎
*Proof of Theorem 1.* The hypotheses pass to subsets of Λ; so by 3.1 we may assume that Λ is finite. Let 0 < m' < 1.
**Claim.** There are N_1∈ℕ and c_1∈(0,1], depending only on J, R, D and m', such that T_E has fewer than N_1 eigenvalues < c_1 for all such Λ and all E with μ(E) = m'.
By Lemma P with m' = m/2 the claim gives C(E,Λ) ≤ F_0(J,R,N_1,m,m/2,c_1) if μ(E) = m < 1; for μ(E) = 1 the constant is 1. This is the theorem.
Suppose the claim is false for some J, R, D, m'. Then for every n∈ℕ there are a finite Λ with a decomposition as in the theorem, a set E with μ(E) = m' and orthonormal γ_1,…,γ_n∈L²_Λ with
∫_E|γ_i|²dμ < 1/n for all i. (All these objects depend on n; we do not show this in the notation.) Let n ≥ R, P_j = P_{Λ^{(j)}}, S_j = P_1+…+P_j, S_0 = 0, ρ(λ,λ') = n^{-1}Σ_iγ̂_i(λ)·conj γ̂_i(λ'), and for
1 ≤ j ≤ J
p_j = n^{-1}Σ_i‖P_jγ_i‖², σ_j = n^{-1}Σ_i∫_E|S_jγ_i|²dμ, B_j = n^{-1}Σ_iP_jγ_i·conj(S_jγ_i).
Then p_1+…+p_J = 1, Σ_{λ,λ'}|ρ(λ,λ')|² = 1/n and σ_J < 1/n. We show for j = J, J−1, …, 1: *if σ_j → 0 as n → ∞, then p_j → 0 and σ_{j−1} → 0.* It follows that all p_j → 0, which
contradicts Σ_jp_j = 1.
*(i)* We have B_j = Σρ(λ',λ)e_{λ'−λ}, summed over λ'∈Λ^{(j)} and λ∈Λ^{(i)}, i ≤ j. Since the sets Λ^{(i)} are disjoint, the frequency 0 comes only from λ = λ', so B̂_j(0) = p_j. Let 𝒦_j be the set of
all k < 0 which for some i ≤ j have more than R representations k = λ'−λ with (λ,λ')∈Λ^{(i)}×Λ^{(j)}. By (∗), 𝒦_j is contained in the union of at most JD negative dyadic intervals. Let B_j^− be the part
of B_j with the frequencies k < 0, k ∉ 𝒦_j. Each of its coefficients is a sum of at most JR terms, so ‖B_j^−‖² ≤ JRΣ|ρ(λ',λ)|² ≤ JR/n. Put H_j = B_j−B_j^−. Then Ĥ_j(0) = p_j, and the negative
frequencies of H_j lie in at most JD negative dyadic intervals.
By the Cauchy–Schwarz inequality |B_j| ≤ (n^{-1}Σ_i|P_jγ_i|²)^{1/2}(n^{-1}Σ_i|S_jγ_i|²)^{1/2}. On E this gives ∫_E|B_j|dμ ≤ p_j^{1/2}σ_j^{1/2} ≤ σ_j^{1/2}, hence ∫_E|H_j|dμ ≤ σ_j^{1/2}+(JR/n)^{1/2}. To
bound ‖H_j‖ ≤ ‖B_j‖ we write Λ as a disjoint union of sets Λ_ν ⊂ Γ_ν, 1 ≤ ν ≤ J. For S ⊂ Λ we have n^{-1}Σ_i|P_Sγ_i|² ≤ JΣ_νn^{-1}Σ_i|P_{S∩Λ_ν}γ_i|², and as in (F1) the L²-norm of the ν-th sum on the
right is at most 1+(R/n)^{1/2} ≤ 2. So ‖n^{-1}Σ_i|P_Sγ_i|²‖ ≤ 2J² for all S ⊂ Λ, and ‖B_j‖² ≤ 4J⁴.
*(ii)* If σ_j → 0, then ∫_E|H_j|dμ → 0, and Lemma J (B = 2J², at most JD intervals) gives p_j = Ĥ_j(0) → 0.
*(iii)* S_{j−1} = S_j−P_j, so by Minkowski's inequality σ_{j−1}^{1/2} ≤ σ_j^{1/2}+p_j^{1/2} → 0. ∎
*Remarks.* (i) *Special cases.* (a) Take Λ^{(1)} = Λ_2∖Λ_1, Λ^{(2)} = Λ_1 (first case) or Λ^{(1)} = Λ_1∖Λ_2, Λ^{(2)} = Λ_2 (second case); for i = j a number k ≠ 0 has at most R representations, because
R(Λ_1), R(Λ_2) ≤ R. In (b) and (d) no k < 0 has a representation with i < j, so D = 0. In (c) the k < 0 with δL ≤ |k| ≤ L meet at most log_2(1/δ)+2 negative dyadic intervals. (e) Let c(λ) be the largest
number l for which there is a sequence λ_1 < … < λ_l = λ in Λ_1∪Λ_2 in which consecutive elements form essential pairs; so 1 ≤ c(λ) ≤ J, and if λ < λ' form an essential pair, then c(λ) < c(λ'). Let
Λ^{(j)} = {λ: c(λ) = j}. Let i ≤ j, let k < 0 with |k|∉[2^s,2^{s+1}) for all s∈𝒮, and let k = λ'−λ with λ∈Λ^{(i)}, λ'∈Λ^{(j)}. Since λ' < λ and c(λ') = j ≥ i = c(λ), the elements λ', λ do not form
an essential pair. So either λ, λ' lie both in Λ_1 or both in Λ_2, or they form a pair (a,b)∈Λ_1×Λ_2 with a−b = ±k and M(a−b) ≤ R. Hence k has at most 4R such representations, and (∗) holds with 4R.
(ii) *The idea for J = 2.* In the notation of 3.1 the function g+½ is small on E and has the constant term ½. Negative frequencies of small multiplicity are negligible. If there are
no others, g+½ is analytic and Jensen's formula gives a contradiction. If there are others, at scales W_1 < … < W_D, one looks at g+½ at the height 1/W_D above the circle, where it is still small above most
points of E, and takes means over intervals of length Y/W_D; this kills the frequencies at the lowest scale −W_D and does not change the constant term. Then one goes on with W_{D−1}, and so on. Each
step costs a part of E and a power of the smallness, so the number D of scales has to be bounded.
(iii) *Separation and relations.* For disjoint nonempty Λ_1, Λ_2 ⊂ ℤ one of the sets lies to the left of the other if and only if there is no relation a_1+…+a_s = b_1+…+b_s, s ≥ 1, a_i∈Λ_1, b_i∈Λ_2
(repetitions allowed). Indeed, for separated sets the two sides are different. If neither set lies to the left of the other, there are a_−, a_+∈Λ_1 and b_−, b_+∈Λ_2 with a_− < b_+ and b_− < a_+.
Then the segments with the endpoints a_±, and b_±, intersect, and since the endpoints are integers, they have a common integer q = ta_−+(1−t)a_+ = t'b_−+(1−t')b_+ with rational t, t'∈[0,1].
Multiplication by a common denominator s gives a relation of length s.
(iv) *What remains.* Let R(Λ_1^{(n)}), R(Λ_2^{(n)}) ≤ R_0, μ(E_n) ≥ m > 0 and C(E_n,Λ_1^{(n)}∪Λ_2^{(n)}) → ∞. Then for all R and D, if n is large, the set of k > 0 with M(k) > R meets more than D dyadic
intervals [2^s,2^{s+1}), and so does the set of k > 0 with M(−k) > R; and by (e) there are, for all J, R and D, every choice of D exempted scales and all large n, sequences
λ_0 < … < λ_J in which consecutive elements form essential pairs.
(v) *An example without clusters, anchorings or few translates.* Let Γ = (V,𝓔) be a finite or countable graph without 4-cycles, let r_v∈ℕ (v∈V) grow at least by the factor 10 when listed in increasing
order, Λ_2 = {r_v}, Λ_1 = {r_u+r_v: uv∈𝓔}. Then Λ_1∩Λ_2 = ∅ and R(Λ_1), R(Λ_2) ≤ 1, and if the average degrees of finite subgraphs are unbounded, then Λ_1∪Λ_2 has no bounded clustering, no anchoring with
bounded multiplicities, and is not covered by boundedly many translates of a set with bounded R (`targets/union-two-spectra-2/constructor_A.md`, Theorem 1). Here M(k) ≤ 1 for all k < 0. Indeed, let
r_u+r_v−r_w = r_{u'}+r_{v'}−r_{w'} < 0. Then r_u, r_v < r_w and r_{u'}, r_{v'} < r_{w'}. If r_w > r_{w'}, then the left side is ≤ (1/10+1/100−1)r_w and the right side is ≥ −r_w/10, a contradiction;
so w = w' by symmetry, r_u+r_v = r_{u'}+r_{v'}, and {u,v} = {u',v'} because of the growth. So C(E,Λ_1∪Λ_2) ≤ G_{2,1,0}(μ(E)) for all these pairs and all E of positive measure. (The large multiplicities are
M(r_v) = deg v, at k = r_v > 0.) For these pairs the uniform theorem was proved shortly before by another method (P3, Corollary 1.5: products of two terms of a dissociate set, Bonami's inequality).

### 3.3. Theorem 2 and Proposition 3
*Proof of Proposition 3.* We use (F1)–(F4) and the function
Ψ(z) = 1/3−(8/9)Re z+(8/9)Re z² (z∈ℂ), which is (1/3)Re(1+(4/3)w+(2/3)w²) with w = −2z, i.e. a Fejér kernel in the variable −2z. It has these properties.
(a) Ψ(−½) = 1/3+4/9+2/9 = 1.
(b) Ψ(½e^{iθ}) = 1/3−(4/9)cos θ+(2/9)cos 2θ = (1/9)(1−2cos θ)² ≥ 0; since Ψ is harmonic, Ψ ≥ 0 for |z| ≤ ½.
(c) If z = re^{iθ} with ½ ≤ r ≤ ½(1+t), t ≥ 0, then, by (b), Ψ(z) ≥ Ψ(z)−Ψ(½e^{iθ}) ≥ −(8/9)[(r−½)+(r²−¼)] ≥ −(8/9)(t+¼t²).
(d) |Ψ(z)−1| = (8/9)|Re((z+½)(z−3/2))| ≤ (8/9)|z+½|(3/2+|z|), because z²−z−3/4 = (z+½)(z−3/2).
By (F2), |g| ≤ ½(1+X). So (b) and (c) give Ψ(g) ≥ −(8/9)(X_++¼X_+²) at every point, X_+ = max(X,0). Let q = (R/N)^{1/2} ≤ 1. By (F1), ∫(X_++¼X_+²)dμ ≤ 2q+q² ≤ 3q. Hence
∫_𝕋Ψ(g)dμ ≥ ∫_EΨ(g)dμ−(8/3)q. By (d), (F3) and ‖g‖ ≤ ½(1+‖X‖) ≤ ½+q ≤ 3/2,
∫_EΨ(g)dμ ≥ μ(E)−(8/9)(½ε+q²)^{1/2}(3/2+3/2) ≥ μ(E)−(8/3)(ε^{1/2}+q).
On the other hand ∫_𝕋Ψ(g)dμ = 1/3−(8/9)Re∫g dμ+(8/9)Re∫g²dμ = 1/3+(8/9)Re∫g²dμ by (F4). Together: μ(E) ≤ 1/3+(8/9)Re∫g²dμ+(16/3)(ε^{1/2}+q). The formula for ∫g²dμ is (F4) with s = 2. ∎
*Proof of Theorem 2.* The hypotheses pass to subsets of Λ_1 and Λ_2; so by 3.1 we may assume that Λ_1, Λ_2 are finite, and disjoint (replace Λ_2 by Λ_2∖Λ_1). First we estimate ∫g²dμ for
orthonormal γ_1,…,γ_N, N ≥ R. Let D_k = ĝ(k) = Σ_{a−b=k}ρ(a,b); D_0 = 0, so ∫g²dμ = 2Σ_{k≥1}D_kD_{−k}. For every k ≥ 1 choose ℓ(k)∈{k,−k} with M(ℓ(k)) ≤ R. By the Cauchy–Schwarz inequality
Σ_{k≥1}|D_{ℓ(k)}|² ≤ RΣ_{a,b}|ρ(a,b)|² ≤ R/N. Hence |∫g²dμ| ≤ 2(R/N)^{1/2}‖g‖ ≤ 3(R/N)^{1/2}, because ‖g‖ ≤ 3/2 (see the proof of Proposition 3).
Let first 1/3 < m < 1 and m' = ½(m+1/3) > 1/3. Choose c_1∈(0,1] and N_1 ≥ R, depending only on R and m, with 9(c_1^{1/2}+(R/N_1)^{1/2}) < m'−1/3. If μ(E) = m' and T_E had N_1 eigenvalues < c_1,
then orthonormal eigenfunctions γ_1,…,γ_{N_1} would satisfy N_1^{-1}Σ_i∫_E|γ_i|²dμ ≤ c_1, and Proposition 3 would give m' ≤ 1/3+9(c_1^{1/2}+(R/N_1)^{1/2}) < m'. So T_E has fewer than N_1
eigenvalues < c_1 whenever μ(E) = m', and Lemma P (J = 2) gives C(E,Λ) ≤ F_0(2,R,N_1,m,m',c_1) for μ(E) ≥ m. For m = 1 take H_R(1) = 1.
If M(k) ≥ 1 and M(−k) ≥ 1, then k = a−b and −k = a'−b', so a+a' = b+b'. So without such relations min{M(k),M(−k)} = 0 for all k. ∎
**Remark 2′ (what the threshold 1/3 means).** (i) Proposition 3 holds, with the same proof, on every compact abelian group with its Haar probability measure, and in this generality 1/3 is optimal:
on 𝕋×ℤ/3 with dual group ℤ×ℤ/3 let Γ ⊂ ℤ be infinite with R(Γ) ≤ R, Λ_1 = Γ×{0}, Λ_2 = Γ×{1}. A relation a+a' = b+b' would give 0 = 2 in ℤ/3. The functions
h(x)(1−e^{2πip/3}), h∈L²_Γ, have spectrum in Λ_1∪Λ_2 and vanish on 𝕋×{0}, a set of measure 1/3. On ℤ/2 in place of ℤ/3 there are relations of length 2, and the measure is ½.
(ii) So below ½ the relations of length 2 are the first obstruction: by Proposition 3, bad families (N → ∞, ε → 0) at the level μ(E) = m satisfy liminf Re∫g²dμ ≥ (9/8)(m−1/3).
As in the proof of Theorem 2, only the k ≥ 1 for which M(k) and M(−k) are both large contribute to the limit. If for some R one could show limsup Re∫g²dμ < 3/16 for bad families in ℤ, then the
uniform estimate would hold for all pairs on a range of measures below ½.
(The bound |∫g²dμ| ≤ ∫|g|²dμ ≤ ¼+o(1) is what (F2) gives; it leads back to the threshold 1/3+2/9 = 5/9, which is weaker than the known ½.)

### 3.4. Lemma A
Fix R and m∈(0,1). By Theorem 1.7 of P1 it is enough to find N_0 and c > 0, depending only on R and m, such that for all disjoint finite Λ_1, Λ_2 with
R(Λ_j) ≤ R and all E with μ(E) = m the operator T_E = P_Λχ_E|_{L²_Λ}, Λ = Λ_1∪Λ_2, has fewer than N_0 eigenvalues < c (with multiplicity).
(This gives hypothesis (N2) of Proposition 3.4 of P1 for every finite Λ, hence the bound for finite Λ, and Lemma 2.1(b) of P1 for all Λ. If Λ_1∩Λ_2 ≠ ∅, replace Λ_2 by Λ_2∖Λ_1.)
Let κ = β(m) > 0 and c = κ/2. Let γ_1,…,γ_N ∈ L²_Λ be orthonormal eigenfunctions of T_E with eigenvalues < c, and ρ = N^{-1}Σγ̂_i⊗conj γ̂_i.
Then ρ is N^{-1} times a projection of rank N, so ‖ρ‖ = 1/N, |ρ(a,b)| ≤ (ρ_aρ_b)^{1/2} ≤ 1/N and Σ|ρ(a,b)|² = 1/N. Put F = N^{-1}Σ|γ_i|²,
F_j = N^{-1}Σ|P_{Λ_j}γ_i|² and g = N^{-1}ΣP_{Λ_1}γ_i·conj(P_{Λ_2}γ_i). Then F = F_1+F_2+2Re g, ĝ(k) = D_k(ρ), and ∫_EF dμ = N^{-1}Σ⟨T_Eγ_i,γ_i⟩ < c.
(1) Let p_j = ∫F_j; p_1+p_2 = 1. For r ≠ 0, F̂_j(r) = Σ_{a,a'∈Λ_j,a−a'=r}ρ(a,a') has at most R terms, so ‖F_j−p_j‖² ≤ RΣ_{a≠a'}|ρ(a,a')|² ≤ R/N.
(2) By the Cauchy–Schwarz inequality |g| ≤ (F_1F_2)^{1/2} ≤ (F_1+F_2)/2, so ‖g‖ ≤ ½(1+2(R/N)^{1/2}) ≤ 1 if N ≥ 4R. Let ε > 0 and let η∈(0,1] be the number
given by (ARITH_R); let N ≥ 1/η. The set 𝒦 = {k: |D_k(ρ)| > η} has at most η^{-2} elements, and by (ARITH_R) ‖g−g_𝒦‖² ≤ ε for g_𝒦 = Σ_{k∈𝒦}D_k(ρ)e_k. Since μ(E) ≤ 1,
∫_EF ≥ ∫_E(1+2Re g_𝒦)dμ − 2(R/N)^{1/2} − 2ε^{1/2}.
(3) For k∈𝒦 let V_k = {a∈Λ_1: a−k∈Λ_2}. If k ≠ k', then |V_k∩V_{k'}| ≤ R (such a gives k'−k = (a−k)−(a−k') in Λ_2) and |(V_k−k)∩(V_{k'}−k')| ≤ R (b = a−k = a'−k' gives
k−k' = a−a' in Λ_1). Delete from V_k all a that lie in V_{k'} or for which a−k ∈ V_{k'}−k' for some k'∈𝒦, k' ≠ k; at most 2R|𝒦| elements are deleted, and the pairs
(a,a−k), a∈V_k° (the remaining set), k∈𝒦, are pairwise disjoint subsets of Λ. Since |ρ| ≤ 1/N, g_𝒦 differs from g° = Σ_{k∈𝒦}Σ_{a∈V_k°}ρ(a,a−k)e_k by at most
2R|𝒦|²/N ≤ 2Rη^{-4}/N in the sup norm. Let (a,b) be one of the pairs, k = a−b ≠ 0. Then |ρ(a,b)| ≤ ½(ρ_a+ρ_b) and |χ̂_E(k)| ≤ m−κ, so
∫_E(ρ_a+ρ_b+2Re ρ(a,b)e_k)dμ ≥ (ρ_a+ρ_b)(m−|χ̂_E(−k)|) ≥ κ(ρ_a+ρ_b); every element of Λ outside the pairs contributes mρ_a ≥ κρ_a to
∫_E1 dμ = mΣρ_a. So ∫_E(1+2Re g°)dμ ≥ κ, and
κ/2 = c > ∫_EF ≥ κ − 4Rη^{-4}/N − 2(R/N)^{1/2} − 2ε^{1/2}.
Take ε = (κ/16)², η = η(ε,R), and then N_0 ≥ max(4R,1/η) (depending on R and m) with 4Rη^{-4}/N_0 ≤ κ/8 and 2(R/N_0)^{1/2} ≤ κ/8. For N ≥ N_0 the
right side is ≥ 5κ/8, a contradiction. So T_E has fewer than N_0 eigenvalues < κ/2. ∎

### 3.5. Proposition B
Let p be an odd prime. For λ = 1,…,p−1 let v_λ(s) = (s,λs,λs²) and u_λ(t) = (−t,λt,λt²), reduced mod p to {0,…,p−1}³, and
V_λ = {v_λ(s): s∈F_p}, U_λ = {u_λ(t): t∈F_p∖{0}}; |V_λ| = p, |U_λ| = p−1.

**Lemma B1.** (i) If d∈ℤ³∖{0} and d = v−v' with v,v'∈V_λ, then d determines λ, v and v'. If λ ≠ μ, every d∈ℤ³ has at most one representation
d = v−v' with v∈V_λ, v'∈V_μ. The same holds for the sets U_λ. (ii) For every λ, (v,u) ↦ u−v is injective on V_λ×U_λ, and its values k satisfy
|k_j| < p, k ≠ 0 and k_3 ≡ −k_1k_2 (mod p).
*Proof.* Coordinates of differences of points of {0,…,p−1}³ lie in (−p,p), so a nonzero difference is nonzero mod p, and the representations of d in
ℤ³ are among the representations of d mod p in F_p³. So we compute in F_p³.
(i) d = (s−s', λs−μs', λs²−μs'²). If λ ≠ μ, the first two equations determine s, s' (determinant λ−μ). If λ = μ and d ≠ 0, then d_1 = s−s' ≠ 0 (otherwise d = 0),
λ = d_2/d_1 and s+s' = d_3/(λd_1). For U_λ, d = (t'−t, λt−μt', λt²−μt'²), and the same argument applies.
(ii) u−v = (−(s+t), λ(t−s), λ(t²−s²)). The numbers s+t and t−s determine s and t, and −k_1k_2 = λ(s+t)(t−s) = k_3. If u = v, then s ≡ −t and s ≡ t, so
t ≡ 0, which is excluded. ∎

**Transfer to ℤ.** Let T = p², Q = 10T, ψ(z) = z_1+Qz_2+Q²z_3 (z∈ℤ³); ψ is injective on {|z_j| ≤ 2T}. Let L = max{|ψ(z)|: |z_j| ≤ 2T} and N_λ = 10^{λ+1}L.
The numbers N_λ−N_μ, λ ≠ μ, are different, of modulus ≥ 90L, and any two of them differ by at least 10L. So the intervals N_λ−N_μ+[−L,L] (λ ≠ μ) are pairwise
disjoint and disjoint from [−2L,2L]. Put Λ_1 = ⋃_λ(N_λ+ψ(V_λ)), Λ_2 = ⋃_λ(N_λ+ψ(U_λ)).
- *R(Λ_1), R(Λ_2) ≤ 1.* Let r ≠ 0 and r = N_λ+ψ(v)−N_μ−ψ(v') with v∈V_λ, v'∈V_μ. Then r−(N_λ−N_μ) = ψ(v−v') ∈ [−L,L]. So r determines whether λ = μ, and if λ ≠ μ
also (λ,μ); then the injectivity of ψ gives v−v', and Lemma B1(i) gives v and v'. If λ = μ, r = ψ(v−v') gives v−v' ≠ 0, and Lemma B1(i) gives λ, v, v'. The proof for
Λ_2 is the same.
- *Λ_1∩Λ_2 = ∅*: N_λ+ψ(v) = N_μ+ψ(u) implies λ = μ and ψ(u−v) = 0, so u = v, contrary to Lemma B1(ii).

**Proof of (a).** Let w_λ = (2p)^{-1/2}1_{N_λ+ψ(V_λ)}+(2(p−1))^{-1/2}1_{N_λ+ψ(U_λ)}. These vectors are orthonormal, so ρ = (p−1)^{-1}Σ_λw_λ⊗w̄_λ is a
state with ‖ρ‖ = 1/(p−1). For a = N_λ+ψ(v)∈Λ_1 and b = N_μ+ψ(u)∈Λ_2, ρ(a,b) = 0 if λ ≠ μ and ρ(a,b) = (p−1)^{-1}(4p(p−1))^{-1/2} if λ = μ. By Lemma B1(ii) and the injectivity of
ψ, for every k each λ contributes at most one pair to D_k(ρ); so 0 ≤ D_k ≤ (4p(p−1))^{-1/2} ≤ 1/p. If D_k ≠ 0, then k = ψ(d) with d = v−u, |d_j| < p and d_3 ≡ d_1d_2
(mod p); each of the p² residue classes with d_3 ≡ d_1d_2 has at most 8 representatives with |d_j| < p, so there are at most 8p² such k. Moreover
Σ_kD_k = Σ_{a,b}ρ(a,b) = ½(p(p−1))^{1/2} ≥ (p−1)/2. By the Cauchy–Schwarz inequality Σ_kD_k² ≥ (p−1)²/(32p²) ≥ 1/33 if p ≥ 70. Take p ≥ 70 with p−1 ≥ 1/η. ∎

**Proof of (b).** For ξ∈F_p³ let w(ξ) = e^{2πiξ_1ξ_2ξ_3^{-1}/p} if ξ_3 ≠ 0 and w(ξ) = 0 if ξ_3 = 0. Summing first over ξ_1 and then over ξ_3 we get
p^{-3}Σ_ξw(ξ)e^{−2πik·ξ/p} = p^{-1}1[k_3 ≡ −k_1k_2] − p^{-2} =: ŵ(k), k∈F_p³.
Let W: 𝕋³ → ℂ be w(ξ) on the cube ξ/p+[−1/(4p),1/(4p))³ (ξ∈{0,…,p−1}³; these cubes are disjoint mod 1) and 0 elsewhere. Then |W| ≤ 1 and
Ŵ(k) = ŵ(k mod p)Π_{j≤3}½sinc(πk_j/(2p)), sinc z = z^{-1}sin z. Let W_T be the convolution of W with the product of three Fejér kernels with coefficients
(1−|k_j|/T)_+; then |W_T| ≤ 1 and Ŵ_T(k) = Ŵ(k)Π_j(1−|k_j|/T)_+. All these numbers are real, so φ = ½(1+Re W_T) takes values in [0,1] and, for k ≠ 0,
φ̂(k) = ¼(Ŵ_T(k)+Ŵ_T(−k)), |φ̂(k)| ≤ 1/(16p) (since |ŵ| ≤ 1/p and Π½|sinc| ≤ 1/8).
Let v∈V_λ, u∈U_λ, k = u−v. By Lemma B1(ii) |k_j| < p, so ½sinc(πk_j/(2p)) ≥ 1/π (sinc ≥ 2/π on [0,π/2]), Π_j(1−|k_j|/T) ≥ 1−3/p and ŵ(k) = p^{-1}−p^{-2}; also
Ŵ_T(−k) ≥ −p^{-2}/8. Hence φ̂(u−v) ≥ (4p)^{-1}(π^{-3}(1−3/p)(1−1/p) − 1/(8p)) ≥ 1/(130p) if p ≥ 172 (note 4π³ < 125).
Let Φ(x) = φ(x,Qx,Q²x) for x∈𝕋. This is a trigonometric polynomial with values in [0,1]; since ψ is injective, Φ̂(ψ(k)) = φ̂(k) for |k_j| < T and all its other
coefficients are 0, so |Φ̂(r)| ≤ 1/(16p) for r ≠ 0. Let a = N_λ+ψ(v)∈Λ_1, b = N_μ+ψ(u)∈Λ_2. If λ ≠ μ, then |b−a| > 2L and Φ̂(b−a) = 0, because the spectrum of Φ lies in
[−L,L]. If λ = μ, then Φ̂(b−a) = φ̂(u−v) ≥ 1/(130p). So the matrix is block diagonal with p−1 blocks of size p×(p−1) with entries ≥ 1/(130p), and each block has norm
≥ (p(p−1))^{1/2}/(130p) ≥ 1/140. Take p ≥ max(172,M+1). ∎
*Remark B2.* φ_0 = Φ−Φ̂(0) is real, |φ_0| ≤ 1, all its Fourier coefficients are ≤ 1/M, and its cross matrix is that of Φ (Λ_1∩Λ_2 = ∅). So the statement "for every δ > 0 there
are M and ε > 0 such that P_{Λ_2}M_φP_{Λ_1} has at most M singular values ≥ δ for all pairs with R ≤ R and all real φ with |φ| ≤ 1, |φ̂| ≤ ε" is false for R = 1, δ = 1/140.

### 3.6. Proposition C
Let n = |K|^{1/2}, let P be uniformly distributed on K, and for each i write P = X_i−Y_i with X_i∈V_i, Y_i∈U_i (possible in one way by (1)). By (1) the pair
(X_i,Y_i) is uniformly distributed on V_i×U_i, so X_i and Y_i are independent. Let i ≠ j and (v,v')∈V_i×V_j. The number of k∈K with X_i = v and X_j = v' is the
number of pairs (u,u')∈U_i×U_j with v−u = v'−u', i.e. u−u' = v−v'; by (2) it is at most 1. The sum of these numbers over V_i×V_j is |K| = n² = |V_i×V_j|, so all of them are
1 and X_i, X_j are independent. In the same way (now with (2) for the V's) Y_i and Y_j are independent.
The group generated by all V_i and U_i is finitely generated and torsion-free, hence ≅ ℤ^d; so there is a homomorphism ℓ of it into ℝ that is not constant on K (choose
k ≠ k' in K and a coordinate in which k−k' is not zero). Let z, a_i, b_i be the random variables ℓ(P), ℓ(X_i), ℓ(Y_i) minus their means. Then z = a_i−b_i with a_i, b_i
independent, so ‖z‖² = ‖a_i‖²+‖b_i‖², ⟨z,a_i⟩ = ‖a_i‖², ⟨z,b_i⟩ = −‖b_i‖² (norms in L² of the probability space). The a_1,…,a_N are pairwise orthogonal, so Bessel's
inequality gives Σ_i‖a_i‖² ≤ ‖z‖²; likewise Σ_i‖b_i‖² ≤ ‖z‖². Adding, N‖z‖² ≤ 2‖z‖², and ‖z‖ > 0. So N ≤ 2.
*The example.* In F_p³ let K = {(x,y,xy)}, V_λ = {(s,λs,λs²): s∈F_p}, U_λ = {(−t,λt,λt²): t∈F_p}, λ∈F_p^*. Then v_λ(s)−u_λ(t) = (s+t,λ(s−t),λ(s²−t²)) ∈ K, and (s,t) ↦
(s+t,λ(s−t)) is a bijection of F_p² (p odd), so (1) holds; |V_λ| = |U_λ| = p = |K|^{1/2}; (2) is the computation for λ ≠ μ in the proof of Lemma B1(i). So N = p−1. ∎
*Remarks.* (i) N = 2 occurs in every torsion-free group of rank ≥ 1: if A, B are finite, |A| = |B| ≥ 2, and all sums a+b are different, take K = A+B, V_1 = A, U_1 = −B, V_2 = B, U_2 = −A;
(2) holds because a−b = a'−b' implies a+b' = a'+b. (ii) Proposition C is not stable: Proposition B(a) gives, in ℤ, arbitrarily many grids V_λ−U_λ (all of size ≈ p) that
have all their difference sets V_λ−U_λ (each with p(p−1) elements) inside one set of at most 8p² integers.

### 3.7. Proposition D
Let a, a'∈Λ_1 with a ≠ a' and ρ_aρ_{a'} > 0, d = a'−a, and put L(a,a') = Σ_{b∈Λ_2, b+d∈Λ_2}ρ(a,b)·conj ρ(a',b+d) and K(a',a) = L(a,a')/(ρ_aρ_{a'})^{1/2}; let all other
entries of K be 0. Substituting b' = b+d we see L(a',a) = conj L(a,a'), so K is self-adjoint. Now
Σ_k|D^m_k|² = Σ m(a)·conj m(a')·ρ(a,b)·conj ρ(a',b'), summed over all a,a'∈Λ_1, b,b'∈Λ_2 with a−b = a'−b'.
The terms with a = a' (then b = b') sum to Σ_{a,b}|m(a)|²|ρ(a,b)|² ≤ ‖m‖²_∞Σ|ρ(a,b)|² ≤ ‖m‖²_∞‖ρ‖·tr ρ ≤ ‖m‖²_∞/N. In the terms with a ≠ a' we have b' = b+a'−a, and they sum to
Σ_{a≠a'}m(a)·conj m(a')·L(a,a') = ⟨K(ρ_1^{1/2}m), ρ_1^{1/2}m⟩ (terms with ρ_aρ_{a'} = 0 vanish because |ρ(a,b)|² ≤ ρ_aρ_b).
*Hilbert–Schmidt norm.* By |ρ(a,b)| ≤ (ρ_aρ_b)^{1/2}, |L(a,a')| ≤ (ρ_aρ_{a'})^{1/2}S(d), S(d) = Σ_{b,b+d∈Λ_2}(ρ_bρ_{b+d})^{1/2}. For d ≠ 0 the sum S(d) has at most R terms, so
S(d)² ≤ RΣ_{b,b+d∈Λ_2}ρ_bρ_{b+d}. Since every d ≠ 0 is a difference a'−a in Λ_1 at most R times,
‖K‖²_HS ≤ Σ_{a≠a'}S(a'−a)² ≤ RΣ_{d≠0}S(d)² ≤ R²Σ_{d≠0}Σ_{b,b+d∈Λ_2}ρ_bρ_{b+d} ≤ R²(Σ_{b∈Λ_2}ρ_b)² ≤ R².
*Second part.* Let 𝒲 be spanned by the eigenvectors of K with eigenvalues of modulus > η; dim 𝒲 ≤ ‖K‖²_HS/η² ≤ (R/η)², and |⟨Kx,x⟩| ≤ η‖x‖² for x ⊥ 𝒲. ∎

## 4. What the grids give, and why they do not give a counterexample
**4.1. The level sin(πm)/π is attained uniformly in groups with torsion** [proved]. Write e_p(x) = e^{2πix/p}. On F_p³ let f_λ = p^{-1/2}Σ_{v∈V_λ}e_v and
h_λ = p^{-1/2}Σ_{u∈U_λ}e_u, with V_λ, U_λ ⊂ F_p³ as in the example of Proposition C (now 0∈U_λ). By (1), f_λh̄_λ = φ := p^{-1}Σ_{k∈K}e_k for all λ, and as in the proof of B(b)
φ(ξ) = e_p(−ξ_1ξ_2ξ_3^{-1}) if ξ_3 ≠ 0. For ξ_3 ≠ 0, φ takes each value e_p(j), j ≠ 0, exactly (p−1)² times. Let J = {1,…,⌊mp⌋} and Z = {ξ: ξ_3 ≠ 0, φ(ξ) = e_p(j) for some j∈J}.
Then μ(Z) → m and |∫_Zφ| = p^{-3}(p−1)²|Σ_{j∈J}e_p(j)| → sin(πm)/π as p → ∞. Expanding 1_J in the characters e_p(cj) and using that 1_{ξ_3≠0}e_p(−cξ_1ξ_2ξ_3^{-1}), c ≠ 0, has
Fourier coefficients of modulus ≤ 1/p (same computation as in B(b)), one gets sup_{k≠0}|1̂_Z(k)| = O(p^{-1}log p). Now take the compact group F_p³×𝕋^{p−1}; its dual F_p³⊕ℤ^{p−1} has
torsion. Let h'_λ = h_λ − p^{-1/2} (remove the frequency 0), Λ_1 = ⋃_λV_λ×{ε_λ}, Λ_2 = ⋃_λ(U_λ∖{0})×{ε_λ} (ε_λ the unit vectors of ℤ^{p−1}). These sets are disjoint and
have R ≤ 1 (Lemma B1(i) in F_p³). The functions e(y_λ)f_λ are orthonormal, the e(y_λ)h'_λ are orthogonal of norm (1−1/p)^{1/2}, and ⟨1_Ze(y_λ)f_λ,e(y_μ)h'_μ⟩ = δ_{λμ}(∫_Zφ+O(p^{-1/2})).
So the cross compression of 1_Z has at least p−1 singular values ≥ sin(πm)/π − o(1), although all nonconstant Fourier coefficients of 1_Z tend to 0. This is the bound of the
bathtub principle for one frequency, and it is smaller than m. So this is consistent with a count at levels near m (Theorem 1.7(c), stated there for ℤ), and it shows that, uniformly over
the groups F_p³×𝕋^{p−1}, no count can hold at a level below sin(πm)/π.
**4.2. No counterexample from the grids** [observation]. Let γ_i = f_i−h_i (i ≤ N) be orthonormal, f_i∈L²_{Λ_1}, h_i∈L²_{Λ_2}, with (1/N)Σ∫_Z|γ_i|² ≤ ε, and g = −N^{-1}Σf_ih̄_i. By (F3) of
Section 3.1, ∫_Z|g+½|²dμ ≤ ½ε+R/N. So the bad directions need a common product whose phase is concentrated at one point on a set of measure m. In 4.1 the common
product φ is unimodular with equidistributed phase, so |φ+1| ≤ ε holds only on a set of measure ≈ ε/π. In the ℤ-versions of Proposition B the averaged common product is, heuristically
(not proved here), a smoothed version of φ, again without concentration of the phase.
In connected groups (for example ℤ-spectra as in Proposition B) I have no construction whose common product has a phase concentrated near one point on a set of fixed measure m
for all ε → 0; this is exactly what a counterexample to N132 needs.

## 5. The smallest missing lemma, in an exact form
**Lemma E** [proved]. For m∈(0,1) let (P_{R,m}) be the statement: there are δ∈(0,1) and N_0∈ℕ such that for all disjoint finite Λ_1, Λ_2 ⊂ ℤ with R(Λ_1), R(Λ_2) ≤ R,
all N ≥ N_0, all orthonormal γ_1,…,γ_N ∈ L²_{Λ_1∪Λ_2} and all E ⊂ 𝕋 with μ(E) = m,
Re∫_E g dμ ≥ −(1−δ)m/2, where g = N^{-1}Σ_iP_{Λ_1}γ_i·conj(P_{Λ_2}γ_i).
Then (P_{R,m}) for all m∈(0,1) is equivalent to the uniform theorem for R: for every m∈(0,1] there is Φ_R(m) < ∞ with C(E,Λ_1∪Λ_2) ≤ Φ_R(m) whenever μ(E) = m and R(Λ_1), R(Λ_2) ≤ R.
*Proof.* With F, F_1, F_2 as in Section 3.1, F = F_1+F_2+2Re g and, by (F1), |∫_E(F_1+F_2)dμ − m| ≤ 2(mR/N)^{1/2}.
(⇐) If C = Φ_R(m) < ∞, then ∫_EF dμ = N^{-1}Σ∫_E|γ_i|²dμ ≥ 1/C, so 2Re∫_Eg ≥ 1/C − m − 2(mR/N)^{1/2} ≥ −m+1/(2C) if N ≥ N_0 := 16mRC². So (P_{R,m}) holds with
δ = 1/(2mC); note δ < 1 because C ≥ 1/m (take f = e_a, a∈Λ).
(⇒) Let δ, N_0 be given by (P_{R,m}), and suppose that T_E (μ(E) = m) has N ≥ N_0 eigenvalues < δm/2, with orthonormal eigenfunctions γ_i. Then
2Re∫_Eg = ∫_EF − ∫_E(F_1+F_2) < δm/2 − m + 2(mR/N)^{1/2}, while 2Re∫_Eg ≥ −(1−δ)m. So δm/2 < 2(mR/N)^{1/2}, i.e. N < 16R/(δ²m). Hence T_E has fewer than
max{N_0, 16R/(δ²m)} + 1 eigenvalues < δm/2, uniformly in the pair and in E, and Theorem 1.7(b)⇒(a) of P1 gives the uniform theorem. ∎
*What is known about (P).* Trivially Re∫_Eg ≥ −½∫_E(F_1+F_2) ≥ −m/2 − (mR/N)^{1/2}; (P) asks for a fixed gain. It holds for m > ½ (the theorem of P2). It holds for all m if one restricts
it to pairs for which {k < 0: M(k) > R} meets at most D dyadic intervals, D fixed, and for m > 1/3 if one restricts it to pairs with min{M(k),M(−k)} ≤ R for all k ≥ 1 (Theorems 1 and 2;
the restriction passes through the proof of (⇐)).
*What a failure of (P_{R,m}), m ≤ ½, would need.* For every ε > 0: pairs with R(Λ_1), R(Λ_2) ≤ R and bad families with N ≥ 1/ε, for which g is ε-close to −½ in L² on a set of measure m (F3). By
Proposition 3 they satisfy Re∫g²dμ ≥ (9/8)(m−1/3)−o(1), and only differences k with M(k) → ∞ contribute to g in the limit. By Theorem 1, for every R' the number of dyadic intervals which contain
some k < 0 with M(k) > R' tends to infinity, and the same holds for k > 0. This is what one expects from the function g itself: if g ≈ ½−1_E for a set E with jumps, its Fourier coefficients decay
slowly and all scales above the scale of E carry some mass. What is not clear is whether averages of products of functions with spectrum in sets with R ≤ R can have this multi-scale structure.
*Evidence for (P):* Theorems 1 and 2; exact grid structures are rigid in torsion-free groups (Proposition C); one-sided multipliers act compactly (Proposition D); in every construction I found in
connected groups the common product has a spread phase. *Evidence against:* none in connected groups. *Limits on proofs:* (P) fails for 𝕋×ℤ/2 when m ≤ ½ (Λ_1 = Γ×{0}, Λ_2 = Γ×{1}, Γ
infinite with R(Γ) ≤ R, γ_i = g_i(x)(1+(−1)^y)/√2, the known example of P2, Section 2.4); for F_p³×𝕋^{p−1} it can hold, uniformly in p, only with δ ≤ 1−sin(πm)/(πm) (Section 4.1). So a proof must
use the absence of torsion quantitatively (order, as in Theorem 1, or small shifts), not only through exact algebraic structure (Proposition C is not stable), and must use that E is a set (the
level m), not only the smallness of Fourier coefficients (Proposition B).

**5.1. Just below the threshold ½.** The next statement describes bad families for sets E of measure close to ½. It shows two scales: on the scale on which E varies, the bad functions are already
decorrelated.
**Proposition 4** [proved]. In the situation of Proposition 3 let m = μ(E) ≤ ½ and η² = 1−2m+2ε+4(R/N)^{1/2}. For t∈𝕋 let s(t) be the measure of the set of all x such that exactly one of the points x,
x+t lies in E, and let A_t be the N×N matrix with the entries ⟨(P_{Λ_1}γ_i)(·+t),P_{Λ_1}γ_j⟩. Then, with the trace norm ‖·‖_{S_1},
min{s(t),1−s(t)}·N^{-1}‖A_t‖_{S_1} ≤ η+(R/N)^{1/2} for all t∈𝕋. The same holds for Λ_2.
*Proof.* Let f_i = P_{Λ_1}γ_i, h_i = P_{Λ_2}γ_i and φ = 1−2χ_E. Since ∫g = 0, we have ∫φg = −2∫_Eg, so N^{-1}Σ_i‖f_i−φh_i‖² = 1−2Re∫φg dμ = 1+4Re∫_Eg dμ = 1+2∫_E(F−1−X)dμ ≤ η². Let M be a complex
N×N matrix with operator norm ≤ 1, and put a(x) = N^{-1}ΣM_{ij}f_i(x+t)·conj f_j(x), b(x) = N^{-1}ΣM_{ij}h_i(x+t)·conj h_j(x), α = ∫a dμ, β = ∫b dμ. For r ≠ 0 the coefficient â(r) is a sum over at most R pairs
(λ,λ')∈Λ_1² with λ−λ' = r of the numbers e(λt)(C^⊤M·conj C)_{λλ'}/N, C = (f̂_i(λ)). As CC^* ≤ I, we get ‖a−α‖² ≤ RN^{-2}‖C^⊤M·conj C‖²_HS ≤ RN^{-2}‖M‖²_HS ≤ R/N, and in the same way ‖b−β‖² ≤ R/N. Moreover
a(x)−φ(x+t)φ(x)b(x) = N^{-1}ΣM_{ij}[(f_i−φh_i)(x+t)·conj f_j(x)+φ(x+t)h_i(x+t)·conj (f_j−φh_j)(x)],
so by the Cauchy–Schwarz inequality its L¹-norm is at most η(p_1^{1/2}+p_2^{1/2}) ≤ 2^{1/2}η. Hence ∫|α−φ(x+t)φ(x)β|dμ(x) ≤ 2^{1/2}η+2(R/N)^{1/2}. The left side is (1−s(t))|α−β|+s(t)|α+β| ≥
2min{s(t),1−s(t)}|α|. The supremum of |α| over all M is N^{-1}‖A_t‖_{S_1}. ∎
*What I tried with this* [not a proof]. For R = 1 and m → ½ a limit object of the bad families would be a function φ = ±1 which multiplies infinitely many independent functions with spectrum in Λ_2 to functions with
spectrum in Λ_1. If the matrices ρ(a,b) of such families split into complete blocks (as in Proposition B), the argument of Proposition C, applied to the variables e(tX_i) for small t, excludes this,
because 𝕋 is connected. In general one has to exclude families whose frequency blocks are much longer than the differences k that carry g. The only models I know for them are periodic
(λ and λ+M both belong to Λ_j for many λ), and they violate R(Λ_j) ≤ R. A proof of this would improve the threshold ½ for all pairs with R ≤ 1.

**5.2. Bad families have energy at arbitrarily small scales.**
**Proposition 5** [proved]. For every m∈(0,1) there is c(m) > 0 such that for all R∈ℕ and δ∈(0,1] there are N_0∈ℕ and ε_0 > 0 with the following property. Let Λ_1, Λ_2 ⊂ ℤ be finite and disjoint with
R(Λ_1), R(Λ_2) ≤ R, let L ≥ 1 be such that M(k) ≤ R for all k < −L, let N ≥ N_0, let γ_1,…,γ_N∈L²_{Λ_1∪Λ_2} be orthonormal, μ(E) ≥ m, N^{-1}Σ_i∫_E|γ_i|²dμ ≤ ε_0, and let g be as in Proposition 3. Then
Σ_{−δL<k<0}|ĝ(k)|² ≥ c(m). (If M(k) ≤ R for all k > L, then in the same way Σ_{0<k<δL}|ĝ(k)|² ≥ c(m); exchange Λ_1 and Λ_2.)
So a fixed amount of the L²-norm of g sits at frequencies which are arbitrarily small compared with the largest differences of large multiplicity, on both sides of 0.
*Proof.* Let c∈(0,1], τ = 3e^{2π}c^{1/2}, and choose c = c(m) so small that 4τ ≤ m and 5/2+(m/4)log(4τ/m) < −log 2. Suppose that the statement is false for this c and some R, δ. Then there are Λ_1, Λ_2, L, N,
γ_i, E, g as above, depending on n∈ℕ, with N → ∞ and N^{-1}Σ_i∫_E|γ_i|²dμ → 0, and with Σ_{−δL<k<0}|ĝ(k)|² < c. Let g^− be the part of g with the frequencies k < −L; as M(k) ≤ R for these k, ‖g^−‖ ≤ (R/N)^{1/2}. Let
H = ½+g−g^−. For large n, ‖H‖ ≤ ½+‖g‖ ≤ 2 (see the proof of Proposition 3), and ∫_E|H|dμ → 0 by (F3). All frequencies of H are ≥ −L. Step 1 of the proof of Lemma J uses only that all frequencies are ≥ −2W_n; so it applies
with W_n = L and m' = m, and gives sets E' with μ(E') ≥ m/2 such that δ_n(Y) = sup{|h_x(y+i)|: x∈E', |y| ≤ Y} → 0 for every fixed Y ≥ 1, where h_x(z) = Σ_kĤ(k)e(k(x+z/L)). With χ as in Step 2 let
K(x) = ∫_ℝh_x(Yt+i)χ(t)dt = Σ_kĤ(k)e^{−2πk/L}χ̂(−kY/L)e_k(x) = ½+P+Q+Q',
where P, Q, Q' are the parts with the frequencies k > 0, −δL < k < 0 and −L ≤ k ≤ −δL. The factor e^{−2πk/L} is ≤ 1 for k > 0 and ≤ e^{2π} for −L ≤ k < 0. So ‖P‖ ≤ 2, ‖Q‖ < e^{2π}c^{1/2} and
‖Q'‖ ≤ 2e^{2π}sup_{|ξ|≥δY}|χ̂(ξ)| ≤ c^{1/2}, if Y = Y(δ,c) is chosen large enough. We fix this Y. Then ∫_{E'}|½+P|dμ ≤ δ_n(Y)+‖Q‖+‖Q'‖ ≤ τ for large n. The function ½+P has no negative frequencies, its constant term is
½, and ∫_𝕋|½+P|dμ ≤ 5/2. As in the case D = 0 of Lemma J (now μ(E') ≥ m/2) we get −log 2 ≤ 5/2+(m/4)log(4τ/m), which contradicts the choice of c. ∎
*Remark.* This contains the special case (c) of Theorem 1. In the grids of Proposition B the part of the difference set below δ·(largest difference) is small for small δ; a counterexample needs families
for which this is not the case, for all δ at once.

## 6. Bearing on the question of N132
*Answered here:* all E of positive measure, if the differences a−b, a∈Λ_1, b∈Λ_2, of large multiplicity lie at boundedly many dyadic scales on one side of 0, in particular for separated spectra
and for pairs whose differences of large multiplicity have comparable sizes (Theorem 1); all E with μ(E) > 1/3, if no k ≥ 1 has large multiplicity both at k and at −k, in particular if a+a' = b+b' has
no solution (Theorem 2). *Still open:* general pairs, μ(E) ≤ ½. The classes are different from those of P1: there clusters or an anchoring bound the multiplicities of all differences outside a simple
set of pairs; here there may be unboundedly many k of unbounded multiplicity, and only their sizes and signs matter. Remark (v) in Section 3.2 gives a family of pairs
(from target union-two-spectra-2) for which all methods of P1 fail and Theorem 1 applies. The results of P3 (items (xiii)–(xv) of the sheet) are of a different kind: they assume that the Λ(q)-constants of
Λ_1∪Λ_2 are O(q), or that E is not rough; Theorems 1 and 2 have no such hypothesis, and for example the case Λ_1 ⊂ ℕ, Λ_2 ⊂ −ℕ with arbitrary B_2-sets Λ_1, Λ_2 is not contained in them. For the missing count this report shows:
1. *Splitting χ_E* into a part with few large Fourier coefficients and a part with small ones, and treating the second part as a compact perturbation, cannot work in general:
Proposition B(b).
2. *Using only the arithmetic of the pair* (a statement about all states, without E): it would suffice (Lemma A), but it is false (Proposition B(a)).
3. *Rigidity of exact configurations* in torsion-free groups is true (Proposition C) but not stable (Proposition B(a) again).
4. *Bad families are multi-scale:* a fixed amount of the energy of g sits at scales which are arbitrarily small compared with the largest scale of large multiplicity (Proposition 5).
5. What remains is Lemma E: a gain over the trivial bound for the common product g on sets E of measure m, for pairs with differences of large multiplicity at unboundedly many scales on both sides of 0.

## 7. Literature
*Read or searched on 29 December 2026.* The project's sources: sheet N132, `targets/zygmund-union`, `zygmund-union-2` (incl. `NOTE_below_half.md`), `union-two-spectra-2`,
`paper/zygmund-union`, `paper/zygmund-union-large-sets`, statements of `paper/sidon-spectra-uniform`, `catalog/recheck/reverse_audit_2.md`, and `catalog/recheck/sweep_2026_12_29_older` (Section 1.9 and Appendix A of `notes_A.md`: a uniform
theorem for sets with bounded Sidon constant, and for sets E well approximated by polynomials with controlled absolute coefficients; also a Salié-sum example in F_q² for one spectrum with R = 2).
Web searches: unions of Zygmund spectra with constants depending only on μ(E); separated positive and negative lacunary spectra, Jensen's formula and sets of positive measure; Sidon sets from
curves over finite fields, their truncation to boxes, and many Sidon sets with one difference set; stability of Piccard's theorem on homometric Golomb rulers; compactness of multiplication operators
compressed to sparse frequency sets. Nothing on the statements of Section 1 was found.
*Closest to Theorem 1.* (1) A. Zygmund's theorem for Hadamard lacunary series with frequencies ±n_k is classical, with constants depending on E. (2) J. J. F. Fournier, *Fourier coefficients after
gaps*, J. Math. Anal. Appl. 42 (1973), 255–270, Theorem 6: if P has frequencies ≤ 0 (no gaps are assumed), F has frequencies in {n_k : k ≥ K}, n_{k+1} ≥ (1+δ)n_k, and ‖P‖_2 ≤ ‖F‖_2, then
‖F‖_2 is bounded by a multiple of ∫_E|P+F|, where K depends on E (read in a scanned text with gaps). The proof is different (duality), only Hadamard gaps are treated, and the frequencies n_k with
small k, which make the dependence on E difficult, are excluded. (3) M. Saucedo and
S. Tikhonov, *A Logvinenko–Sereda theorem for lacunary spectra*, arXiv:2603.21950 (2026): their Theorem 1.4 assumes Λ ⊂ ℝ_+, and Theorem 3.1 (two-sided spectra) concerns only functions vanishing on
an open set. (4) Jensen's formula as a tool for functions with semibounded spectrum is standard (V. P. Havin, B. Jöricke, *The Uncertainty Principle in Harmonic Analysis*); its use for the averaged
product g seems to be new. H. J. Samuelsen, arXiv:2503.13122 (compactness of Fourier concentration operators for thin sets in ℝ^d) was checked and is different.
*Background for Section 3.5.* {(x,x²)} ⊂ F_q² is a Sidon set in the sense R ≤ 1 (classical, Erdős and Turán; see J. Cilleruelo, arXiv:1003.3576, Example 1); the sets V_λ are linear images of this
parabola. Passing from F_q^d to ℤ by representatives in a box is standard for Sidon sets (e.g. Singer's theorem for dense B_2 sets in intervals). Rigidity results for pairs of B_2 sets
with the same differences: S. Piccard (1939), with the six-mark counterexample of G. S. Bloom, J. Combin. Theory Ser. A 22 (1977), 378–379, and A. Bekir, S. W. Golomb, IEEE Trans.
Inform. Theory 53 (2007), 2864–2867; they concern two sets, not many grids over one difference set. (Checked and different: an unrefereed December 2026 preprint on sizes and windows of Sidon sets,
DOI 10.5281/zenodo.25058847.)
*Verdicts.* Theorem 1, Theorem 2, Proposition 3: NEW AS FAR AS WE CAN TELL (the ingredients are Nazarov's averaging, Jensen's formula in the disc and in the half-plane, and a Fejér kernel; Proposition 3 with the
polynomial of degree 1 instead of degree 2 is the known threshold ½). Even the case Λ_1 ⊂ ℕ, Λ_2 ⊂ −ℕ of Theorem 1, with a constant depending only on R and μ(E), was not found in the literature. Lemma A, Lemma E: NEW AS FAR AS WE CAN TELL, but they are short consequences of Theorem 1.7 of P1. Proposition B: NEW AS FAR AS
WE CAN TELL; the family in F_p³ with one common difference set was pointed out to me by the coordinator, the passage to ℤ and statements (a), (b) are new here. Propositions C, D: NEW AS FAR AS WE
CAN TELL (short arguments; the tool in C is Bessel's inequality, in D the Hilbert–Schmidt count of Nazarov's proof).

## 8. What an auditor should attack hardest
1. *Lemma J, Step 1:* that e(2z)h_x(z) is bounded and analytic in the upper half-plane because all frequencies are > −2W_n; the Poisson–Jensen inequality for log|q_x|; the measure of E'_n; that E'_n does
not depend on Y; the harmonic measure of [−1,1] seen from y+i, |y| ≤ Y.
2. *Lemma J, Step 2:* the multiplier e^{−2πk/W_n}χ̂(−kY/W_n) (bounded by e^{4π}, equal to 1 at k = 0, small on the lowest interval); that the number of intervals drops by one; the choice Y_n → ∞; that the
induction changes m' and B only by constants depending on D.
3. *Theorem 1:* B_j contains only pairs (λ',λ) with λ'∈Λ^{(j)}, λ∈Λ^{(i)}, i ≤ j, and its frequencies are λ'−λ (not λ−λ'); B̂_j(0) = p_j (disjointness); ‖B_j^−‖² ≤ JR/n; the bound for ‖H_j‖, which uses that Λ
lies in a union of J sets with R ≤ R; the descent j = J, J−1, …, 1; that N_1, c_1 depend only on J, R, D, m' (the proof by contradiction runs over all Λ and E at once). *Special case (e):* that the
levels c(λ) give (∗), also for i = j, with 4R.
4. *Lemma P:* that Steps 1–3 of P2, Section 2.2 use nothing about Λ except the two facts quoted, and that the resulting constant depends only on N, c_0, c, κ.
5. *Proposition 3:* the estimate (c) of the negative part of Ψ(g) where |g| > ½; that ∫g²dμ is a sum over relations with repetitions allowed; the constants 1/3 and 8/9.
6. *Theorem 2:* the estimate |∫g²dμ| ≤ 3(R/N)^{1/2} (for each k ≥ 1 only one of the two factors D_k, D_{−k} is known to be small); the reduction to disjoint sets.
7. *Proposition B(a):* the definition of D_k and the orientation a−b; that different λ add to the same D_k with the same sign; that each λ contributes at most one pair to each k; the
number 8p² of possible k (two representatives per coordinate in (−p,p)); ‖ρ‖ = 1/(p−1).
8. *Proposition B(b):* the coefficient formula for w and for the function W with cubes of half the lattice spacing; positivity of the entries (all |k_j| < p); that blocks λ ≠ μ do
not interact (gaps N_λ−N_μ versus the spectrum of Φ); that the matrix (Φ̂(b−a)) is that of P_{Λ_2}M_ΦP_{Λ_1}.
9. *Lemma B1* in ℤ³: a nonzero integer difference of points of {0,…,p−1}³ is nonzero mod p; "d determines λ" for differences inside one block.
10. *Lemma A:* the pairs (a,a−k) are disjoint after the deletions; the bathtub bound per pair. *Proposition C:* independence of X_i, X_j needs |V_i| = |U_i| = |K|^{1/2} and (2) for the U's.
11. *Proposition 5:* that c(m) does not depend on R, δ or the pair; that Y is fixed before n → ∞; that Step 1 of Lemma J is used with W_n = L.
12. *Overclaiming:* for general pairs nothing is claimed about C(E,Λ) when μ(E) ≤ ½; Theorem 1 needs a bound D for the number of scales; Proposition B does not refute Theorem 1.7(c) of P1, because its multipliers are not indicators and its singular
values are far below m.

## 9. Proposed sheet text (LaTeX), for the section "Our progress" of N132
Two items. In the status paragraph one could add: "The answer is yes for all $E$ if the differences $a-b$, $a\in\Lambda_1$, $b\in\Lambda_2$, of large multiplicity lie at boundedly many scales on one side
of $0$, for example if $\Lambda_1\subset\mathbb N$, $\Lambda_2\subset-\mathbb N$; see (xvi)." (The sheet has the items (i)–(xv) at the moment.)
```latex
\item[(xvi)] \emph{Large multiplicities at few scales on one side of $0$} (29 December 2026). For $\Lambda_1,\Lambda_2\subset\mathbb Z$ let $M(k)=\#\{(a,b)\in\Lambda_1\times\Lambda_2:a-b=k\}$.
(a) For all $R,D$ there is $G_{R,D}\colon(0,1]\to[1,\infty)$ such that $C(E,\Lambda_1\cup\Lambda_2)\le G_{R,D}(\mu(E))$ for \emph{all} $E$ with $\mu(E)>0$ whenever $R(\Lambda_1),R(\Lambda_2)\le R$ and
$\{k\ge1:M(-k)>R\}$ meets at most $D$ of the intervals $[2^s,2^{s+1})$, $s=0,1,\dots$. There is no condition on $M(k)$ for $k>0$, and one can exchange the roles of $k$ and $-k$.
So the answer to the question is \emph{yes for all sets of positive measure} for separated spectra, for example if $\Lambda_1\subset\mathbb N$ and $\Lambda_2\subset-\mathbb N$ $(D=0)$, and for all pairs whose
differences of large multiplicity satisfy $\delta L\le|k|\le L$ for some $L$, with a constant depending on $R$, $\delta$ and $\mu(E)$.
(b) More generally let $R(\Lambda^{(j)})\le R$ $(1\le j\le J)$, and suppose that for all $i<j$ the integers $k<0$ with more than $R$ representations $k=\lambda'-\lambda$, $\lambda\in\Lambda^{(i)}$,
$\lambda'\in\Lambda^{(j)}$, lie in at most $D$ of the intervals $(-2^{s+1},-2^s]$. Then $C(E,\bigcup_j\Lambda^{(j)})$ is bounded by a function of $J,R,D$ and $\mu(E)$ for all $E$ of positive measure. This
applies with $D=0$ to $J$ consecutive blocks $\Lambda^{(1)}<\dots<\Lambda^{(J)}$ with $R(\Lambda^{(j)})\le R$.
More generally, a bounded number $D$ of dyadic
scales can be exempted: if no sequence $\lambda_0<\dots<\lambda_J$ in $\Lambda_1\cup\Lambda_2$, $\Lambda_1\cap\Lambda_2=\emptyset$, has the property that any two consecutive elements form a pair
$(a,b)\in\Lambda_1\times\Lambda_2$ with $M(a-b)>R$ and $|a-b|$ outside the $D$ scales, then $C(E,\Lambda_1\cup\Lambda_2)$ is bounded by a function of $J$, $R$, $D$ and $\mu(E)$.
(c) If $R(\Lambda_1),R(\Lambda_2)\le R$ and $\min\{M(k),M(-k)\}\le R$ for all $k\ge1$, for example if $a+a'=b+b'$ has no solution with $a,a'\in\Lambda_1$, $b,b'\in\Lambda_2$, then
$C(E,\Lambda_1\cup\Lambda_2)$ is bounded by a function of $R$ and $\mu(E)$ for $\mu(E)>\frac13$.
\emph{Example.} Let $r_v$ $(v\in V)$ be positive integers which grow at least by the factor $10$, let $\mathcal E$ be the set of edges of a graph on $V$ without $4$-cycles, $\Lambda_2=\{r_v\}$ and
$\Lambda_1=\{r_u+r_v:uv\in\mathcal E\}$. Then $R(\Lambda_1),R(\Lambda_2)\le1$ and $M(k)\le1$ for all $k<0$, so (a) applies with one function $G$ for all graphs, although for graphs of
unbounded average degree there is no bounded clustering and no anchoring, see (x); by another method this is also contained in (xv).
\emph{Idea.} Let $\gamma_1,\dots,\gamma_N\in L^2_{\Lambda_1\cup\Lambda_2}$ be orthonormal and small on $E$, $\Lambda_1\cap\Lambda_2=\emptyset$, and $g=\frac1N\sum_iP_{\Lambda_1}\gamma_i\overline{P_{\Lambda_2}\gamma_i}$. Since
$\frac1N\sum_i|P_{\Lambda_j}\gamma_i|^2$ is nearly constant, $|g|\le\frac12+o(1)$, and $g=-\frac12+o(1)$ on $E$. The frequencies $k$ with $M(k)\le R$ contribute at most $(R/N)^{1/2}$ to
$\|g\|$. So $H=\frac12+g$ is small on $E$ and has the constant term $\frac12$. If $D=0$, then $H$ is, up to a small error, a polynomial in $e^{2\pi ix}$, and Jensen's formula gives a contradiction. If $D\ge1$ and
$-W$ is the lowest scale, then by the theorem on two constants $H$ is still small at the height $1/W$ above most points of $E$, and there one takes means over intervals of length $Y/W$ with a large constant $Y$.
This removes the lowest scale and keeps the constant term, and one uses induction on $D$. This bounds the number of bad directions, and the expansion argument of \cite{N93} gives (a); in (b) one splits off
$\Lambda^{(J)},\Lambda^{(J-1)},\dots$ one after another. For (c) one integrates $\frac13-\frac89\operatorname{Re}g+\frac89\operatorname{Re}g^2$, which is almost nonnegative and equals $1+o(1)$ on $E$, and
$\int g^2=2\sum_{k\ge1}\hat g(k)\hat g(-k)=o(1)$. In general compact groups (c) is sharp: on $\mathbb T\times\mathbb Z/3$ the functions $h(x)(1-e^{2\pi ip/3})$ vanish on a set of measure $\frac13$.
\emph{Open:} pairs with differences of unbounded multiplicity at unboundedly many scales on both sides of $0$, $\mu(E)\le\frac12$. In a sequence of
counterexamples, for every $\delta>0$ a fixed amount of $\|g\|^2$ (depending on $\mu(E)$ only) would sit at frequencies $0<|k|<\delta L$, where $L$ is the largest difference of large multiplicity.
```
```latex
\item[(xvii)] \emph{The count of bad directions does not follow from flatness} (29 December 2026). By (vi) the question for
$\mu(E)\le\frac12$ is a uniform count of the singular values of $P_{\Lambda_2}\chi_E|_{L^2_{\Lambda_1}}$ near $\mu(E)$. Two natural ways to it are
closed. Let $p\ge173$ be prime, $V_\lambda=\{(s,\lambda s,\lambda s^2)\}$, $U_\lambda=\{(-t,\lambda t,\lambda t^2):t\ne0\}$ ($1\le\lambda<p$; residues mod $p$ in
$\{0,\dots,p-1\}$), $\psi(z)=z_1+Qz_2+Q^2z_3$ with $Q=10p^2$, and $N_1<\dots<N_{p-1}$ growing fast enough. Then
$\Lambda_1=\bigcup_\lambda(N_\lambda+\psi(V_\lambda))$, $\Lambda_2=\bigcup_\lambda(N_\lambda+\psi(U_\lambda))$ satisfy $\Lambda_1\cap\Lambda_2=\emptyset$, $R(\Lambda_1)=R(\Lambda_2)=1$, and:
(a) there is a trigonometric polynomial $\Phi\colon\mathbb T\to[0,1]$ with $|\hat\Phi(r)|\le\frac1{16p}$ for $r\ne0$ such that $P_{\Lambda_2}\Phi|_{L^2_{\Lambda_1}}$ has at
least $p-1$ singular values $\ge\frac1{140}$. So splitting $\chi_E$ into a part with few large Fourier coefficients and a part with small ones does not reduce the
question to the first part.
(b) There are orthonormal $\gamma_1,\dots,\gamma_{p-1}\in L^2_{\Lambda_1\cup\Lambda_2}$ such that
$g=\frac1{p-1}\sum_\lambda P_{\Lambda_1}\gamma_\lambda\,\overline{P_{\Lambda_2}\gamma_\lambda}$ has $|\hat g(r)|\le\frac1p$ for all $r$ and $\|g\|\ge\frac16$; so the count
cannot follow from the arithmetic of the pair alone.
Mechanism: for every $\lambda$, $(v,u)\mapsto v-u$ maps $V_\lambda\times U_\lambda$ injectively into one set of at most $8p^2$ integers. Exact configurations of this
kind are rigid without torsion: if $V_i-U_i$ ($1\le i\le N$) is for every $i$ the same set $K$, each difference occurring once, $|V_i|=|U_i|=|K|^{1/2}\geq 2$, and differences between
different $V_i$ (and between different $U_i$) occur at most once, then $N\le2$; in $\mathbb F_p^3$, $N=p-1$ occurs.
\emph{What remains, in an equivalent form:} for all $R$ and $m\in(0,\frac12]$ there are $\delta>0$ and $N_0$ such that
$\operatorname{Re}\int_E\frac1N\sum_{i\le N}P_{\Lambda_1}\gamma_i\,\overline{P_{\Lambda_2}\gamma_i}\,d\mu\ge-(1-\delta)\frac m2$ whenever $R(\Lambda_1),R(\Lambda_2)\le R$, $\Lambda_1\cap\Lambda_2=\emptyset$,
$\mu(E)=m$, $N\ge N_0$ and $\gamma_1,\dots,\gamma_N\in L^2_{\Lambda_1\cup\Lambda_2}$ are orthonormal. The left side is always $\ge-\frac m2-o(1)$ $(N\to\infty)$, and in $\mathbb T\times\mathbb Z/2$ this
bound is attained up to $o(1)$ for $m\le\frac12$; so a proof has to use that $\mathbb Z$ has no torsion.
```
Bibliography entries for the sheet (if the items are used): J. Cilleruelo, \emph{Combinatorial problems in finite fields and Sidon sets}, arXiv:1003.3576 (Example~1: $\{(x,x^2)\}$ is a
Sidon set in $\mathbb F_q^2$); J. J. F. Fournier, \emph{Fourier coefficients after gaps}, J. Math. Anal. Appl. 42 (1973), 255--270.

## 10. Files
- `constructor_A.md`: this report. This version: Tuesday 29 December 2026, 19:12 PT.
- `blind_statements_A.md` (statements only), `blind_hints_A.md` (hints, level 2), `MAIN_READY.txt`.
- `code_A/check_prop_B.py`, output `code_A/check_prop_B.txt`: checks of Lemma B1, of the statistics in B(a) and of the coefficient formula and entries in B(b) for p = 7, 11, 13, 31.
- `code_A/arith_counterexample.py`, `code_A/arith_counterexample.txt`: an earlier version with box truncation (p = 509 and 1009).
- `code_A/working_log_2026-12-29.md`: working log of the day (ideas in the order tried, including failed ones and superseded versions of the proofs above). It is not part of the claims.
