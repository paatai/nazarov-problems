Curated by Paata Ivanisvili

# Hostile audit of part 3 — target `lattice-lebesgue-general-2` (problem N223), claims B1–B7

22 December 2026, 10:10–10:55 PT. Audited: `constructor_B.md`, md5 a3f5df876c4e772825d642c6ba7633c4 (the same at the end). All verdicts were saved at 10:48 PT, before any `blind_*` file of the target was opened; after that only this line, the numbers for n = 2 at the end of 5.2 and the wording of the example in 5.3 were changed. Own programs: `code_audit_B/` (evidence, not proof). [I] is `paper/lattice-lebesgue/main.tex` (version 4), A2 is `constructor_A2.md` (my audit: `audit_hostile_A2.md`), "the sheet" is the sheet N223.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| **B1** (transfer: typical translates decide, any T ∈ GL_n(ℝ)) | **VALID** |
| **B2** (‖·‖/ln N → ∞ uniformly in the translation) | **VALID**; the comparison with [I, Theorem 1.8] needs fix F2 |
| **B3** (one direction, rational or not) | **VALID**; the hypothesis can be simplified (Section 5.1) |
| **B4** (one arc or corner in arbitrary position) | **VALID** (given Y′ of A2) |
| **B5** (several frequencies), (a) and (b) | **VALID** |
| **B6** (tame windows) | **VALID**; the examples after it need fix F3 |
| **B7** (one supporting line) | **VALID**; "domain" is not needed; wording F1 and credit F6 are required |
| Section 6 (counterexamples) | not a claim; two sentences are wrong or inexact (F5, F7) |

**Overall: VALID WITH FIXES. All fixes concern wording, scope and credit. I found no gap in a proof.** N223 stays partial.

**Auditor's additions** (Section 5; mine, one reader so far): for sets with a regular boundary (N) is *equivalent* to the continuous inequality ∫_{[−N,N]ⁿ}|1̂_W| ≥ c lnⁿN (Theorem E), and B7 holds at every locally exposed point of W and of its complement (Theorem L).

## 2. The points of the order

### 2.1 Theorem B1: (2.1), x₀ and b″

- *The matrix.* A = HT⁻¹ + Δ with |Δ_ij| ≤ ½, so A = HT⁻¹(I+F), F = TΔ/H. Then A⁻¹ = (I+F)⁻¹T/H and NA⁻¹ = (N/H)(I+F)⁻¹T = λ(I+F)⁻¹T. The order of the factors is right. From x₀+Am ∈ NW+b we get m ∈ NA⁻¹W + A⁻¹(b−x₀) = λ(I+F)⁻¹V + b_{x₀}. So (2.1) is an identity, for every x₀.
- *x₀ for given b″.* {b_{x₀}} = A⁻¹b − A⁻¹ℤⁿ. The lattice A⁻¹ℤⁿ has the basis A⁻¹e_i, |A⁻¹e_i| ≤ C₃/H, so every b″ ∈ ℝⁿ has a point b_{x₀} at distance ≤ C₄/H. Nothing about N, W or arithmetic of T is used. x₀ depends on b, b″ and N, which does no harm.
- *Equality of the sets.* p_m − p′_m = F(m−b_{x₀})/λ + (b″−b_{x₀})/λ. For |p′_m| < 2D+2 both terms are ≤ C/H. If |p′_m| ≥ 2D+2, then |p_m| ≥ (1−C/H)|p′_m| − C/H > D, so both points are outside V. If p′_m ∉ (∂V)_{C₅/H}, the closed segment [p_m,p′_m] lies in the ball B(p′_m,C₅/H), which does not meet ∂V, so it is in V or in the complement.
- *b″ is chosen before x₀, and independently of b.* Both exceptional sets of b″ depend only on N, W, T. This is why N₀ does not depend on b. The first has measure ≤ C₇N^{nκ−γ(1−κ)}, which tends to 0 exactly for κ < γ/(n+γ). The second is o(1) by hypothesis, because λ ≥ N^κ → ∞. There is no problem of measurability: for b″ ∈ [0,1)ⁿ the set ℤⁿ∩(λV+b″) has finitely many values, each of them on a measurable set.
- *Size of the claim.* f(λ) ≥ f(N^κ) uses that f is nondecreasing. For f = c lnⁿ the loss is κⁿ.
- *Numbers* (`transfer_all_b.py`): W a snowflake polygon with 768 edges, T generic, κ = 0.2, N = 10⁶,…,10¹¹, 20 random pairs (b,b″) for each N, b in a box of side 2¹⁰: the two sets are equal in all 120 cases (255 to 25522 points each).

### 2.2 Theorem B5, Step 4

- |(a−b)/N| ≤ CN^{−1/2}, ‖E‖·|m|/λ ≤ CN^{−7/16}, the distance of Θa+σ₀ from σ_* is ≤ Cϱ, and |Σm_id_i| ≤ Cλϱ = CN^{−2β}. As 2β ≤ ⅛, all terms are ≤ C₃λ^{−2}. Correct.
- The metric on ℝⁿ×𝕋^d is the flat one. A shortest segment between a point of 𝒰 and a point of the complement meets ∂𝒰, because the segment is connected. Correct.
- (m/λ,σ_*) ∈ (∂𝒰)_{C₃λ^{−2}}, and the cube at m/λ has diameter √n/λ, so the slice {x : (x,σ_*) ∈ (∂𝒰)_{C₄/λ}} contains the cube. Disjoint cubes give #{m} ≤ λⁿC_{σ_*}(C₄/λ)^{γ/2}. Correct. Here the *slice of the neighbourhood* is needed, not the neighbourhood of the slice; Step 3 is about the first one. This is the point where one could go wrong, and it is right.
- σ_* is fixed once for all, before N, b and σ₀. So C_{σ_*} and the constant c₁ of the slice are constants. In (a) the set of good σ only has positive outer measure; it is enough, because the set in Step 3 has full measure.
- m = 0 and |m| > 2Dλ are treated correctly; D ≥ 1 is no restriction.
- *Numbers* (`almost_periods.py`, n = d = 2, a window with corners and strips): for N = 10⁵,…,10⁸ and λ = 8, 12, 18, 26 the sets S and S_* differ in at most 3, 4, 12, 21 points of 97, 219, 493, 1038. The differences lie inside of the count that Step 4 allows.

### 2.3 B2 against [I, Theorem 1.8]

Neither theorem contains the other. [I, Theorem 1.8] treats every bounded W with interior points for which cl π_ξ(W)∖π_ξ(int W) is null for one primitive ξ. It has no condition on ∂W; domains are a special case. B2 has no condition on projections, but needs dim ∂W < n. (With a regular boundary |W| > 0 implies that W has interior points.) A set for B2 only: disjoint balls B(x_j,r_j) ⊂ B(0,1) in the plane with r_j ≤ 2^{−j}, 1−|x_j| ≤ 2r_j, Σ2r_j < 2, whose centres accumulate at every point of the unit circle. Then |(∂W)_η| ≤ Cη: the balls with r_j < η lie within the distance 4η of the unit circle, and the others contribute ≤ CηΣr_j+Cη². For every ξ the closure of π_ξ(W) contains an interval of length 2|ξ|, while |π_ξ(W)| ≤ |ξ|Σ2r_j < 2|ξ|. So the status paragraph must be more exact (F2). (For this particular W more is known, because its boundary contains clean arcs.)

### 2.4 B7: what a counterexample has to look like

1. **"Domain" is not used.** Only the columns with 0 < (k₁−b₁)/N − u_− < h are needed. They come first, because u_− is the infimum. The bad ones among them are at most N^{1−γ′/4} with probability 1−o(1), and Σ1/j over N^{1−γ′/4} < j ≤ hN−1 is ≥ (γ′/4)ln N − C. So B7 holds for *every bounded W with a regular boundary*. The middle part, the connectedness and the lower semicontinuity of ϱ_ν there are superfluous.
2. **For primitive ν the example is known.** The case ϱ_ν(t) ≥ ct^A for all small t, ν a multiple of a primitive vector, is item (ix)(a) of the sheet (version 3.2 of [I]): for arbitrary bounded W, without any condition on ∂W, for all translates and with an explicit constant. New in B7 are irrational ν and exceptional t.
3. **"Every supporting line touches the domain in a tip that is thinner than every power" is too strong.** What follows is: for every ν and all h, C′, γ′ > 0 there is δ with |{0<t<h : ϱ_ν(t) < δ}| > C′δ^{γ′}. This gives liminf ϱ_ν(t)t^{−A} = 0 for all A, as stated in Section 1. For other small t the section may be long: a chain of discs joined by thin necks is allowed. By 5.1 one may replace ϱ_ν(t) by the length of the section.
4. **The condition is not rare by itself.** A star with three exponentially thin tips satisfies it for all ν, and also τ_ω(δ) ≥ c/ln(1/δ) for all ω. If its sides are smooth arcs, B4 gives (N). If they are fractal, B3, B4 and B7 give nothing, but Theorem L below (and [I, Theorem 1.4]) applies at the corners of a snowflake-like side.
5. **The "model case" of Section 6.1 needs cusps in both directions.** There cusps are only *attached*. If the complement of a set is exposed at q in the sense of (E) in Theorem L, then so is the complement of every larger set, because (E) passes to smaller V. So attached cusps only shorten the sections of the complement. Therefore, if S is a snowflake domain, q the foot of one of its bumps, and W ⊃ S arises by attaching cusps that cover at most half of the length of the sections of ℝ²∖S near q, and if ∂W is regular, then Theorem L with V = ℝ²∖W gives (N), whatever happens elsewhere. In a counterexample of this type attached cusps have to spoil all exposed points of W, and cusps that are cut out have to spoil all exposed points of the complement (or the attached ones cover almost all of the sections there).

## 3. Line-by-line check

| Item | Result |
|---|---|
| Section 1, definitions; "holds for some γ iff upper Minkowski dimension < n" | correct |
| Section 2 | correct, see 2.1; (∂V)_η ⊂ T((∂W)_{‖T⁻¹‖η}) gives C₁ |
| Section 3 | correct. The norm of a set of m points of ℤ^{n−1} is ≥ C₀ln(m+1): for large M the frequencies Σl_iM^{i−1} are distinct. Order of the constants: ζ, then δ, then N. Riemann sums: L¹ convergence for each fixed u, then dominated convergence in u |
| B4 | correct; constant 10⁻³κ² |
| B3 | correct. Markov with Nτ^{1/2}; both cases of the second logarithm; c = c₁κ^{1+a} |
| B7 | correct, see 2.4 |
| B5, Step 1 | correct. Σ_{l≠0}\|ψ̂(l)\|\|l\|^s ≤ Cϱ^{−(s+d)}, because the decay exponent is s+d+1; ϱ^{−(s+d)} = N^{3/8} |
| Step 2 | correct; ‖E‖ ≤ CN^{β−1/2} ≤ CN^{−7/16} |
| Step 3 | correct (Fubini, Chebyshev, Borel–Cantelli, monotonicity in η) |
| Step 4 | correct, see 2.2 |
| Step 5 | correct; C₂λ^{n−γ/2} ≤ λ^{n−γ/4} for large λ, so ε = γ/4 in [I, Theorem 1.5] |
| Step 6 | correct; ∂(𝒰^σ)×{σ} ⊂ ∂𝒰; Hⁿ exceeds the number of wrong points; B2 is uniform in the translation, which is needed |
| B6 | correct; [I, Lemma 6.1] and [I, Theorem 1.7(2)] are used within their hypotheses, also for n = 1 |
| Remarks 1–3 after B6 | correct |
| Section 7 | correct as far as I can check; add F6 |
| `paper_addition_B.diff` (n = 2) | the proofs of its Theorem "transfer" and of (1)–(4) of its corollary are the ones checked here and are correct; its last sentence needs F1, and (4) needs F6. I did not check the results of the paper that it cites in (2) |

## 4. Required fixes (wording, scope, credit)

- **F1 (status, READY_B, Section 1 after B7, Section 6.1, diff).** Replace "every supporting line touches the domain in a tip that is thinner than every power" by: "for every ν ∈ S¹ and every γ′ > 0 the measure of the t ∈ (0,h) for which the section at the distance t from the supporting line contains no segment of length δ is not O(δ^{γ′}); in particular liminf_{t→0} ϱ_ν(t)t^{−A} = 0 for all A".
- **F2 (status, Section 7).** Replace "this was known for domains ([I], Theorem 1.8)" by: "this was known, without a condition on the boundary, for sets with interior points for which cl π_ξ(W)∖π_ξ(int W) is a null set for one primitive ξ, in particular for domains ([I], Theorem 1.8). Neither theorem contains the other."
- **F3 (examples after B6).** Add: F_i ≥ 0 with compact support and not all ≡ 0; in (3) the P_i are bounded.
- **F4 (sheet text (xvi)).** Add "with some c₀ > 0 and s ≥ 1", and "uniformly for all translates".
- **F5 (Section 6.1, first sentence).** The failure of (N) is a statement about a sequence N_j and special b. Say: "if ‖ℤ²∩(NW+b)‖ ≤ ε ln²N for one b, then at the scale λ = N/⌊N^{1−κ}⌋ all translates of all linear images TW, except a set of small measure, have norm at most ε ln²N".
- **F6 (B7, Section 7, diff, sheet).** Credit: for primitive ν and ϱ_ν(t) ≥ ct^A this is item (ix)(a) of the sheet, where ∂W is arbitrary. Drop "domain": the statement holds for all bounded W with a regular boundary.
- **F7 (Section 6.1).** "One exponentially thin cusp makes the first condition true for all directions except the direction of its axis, and two cusps with different axes for all directions" is false. A line through the cusp may also cross the body in a long segment. Example: Q = (0,1)² with exponentially thin cusps of length ≤ ¼ at the middles of its four sides. Every line x₂ = x₁+c that meets a cusp has |c| < 0.8, so it meets Q in a segment of length √2(1−|c|) > ¼. So τ_ω(δ) = O(δ) for ω = (1,1)/√2, and B3 gives (N). Correct: "for all directions ω for which the lines parallel to ω near the tip meet W only in the cusp".

## 5. Auditor's additions (mine; each needs a second reader)

Notation: W ⊂ ℝⁿ is bounded, |W| > 0, and |(∂W)_η| ≤ C_Wη^γ for 0 < η ≤ 1.

### 5.1 A simpler hypothesis in B3 and B7

*For sets with a regular boundary "contains a segment of length δ" may be replaced by "has length at least δ".* In B3 it is enough that the set of the lines ℓ parallel to ω with 0 < |W∩ℓ| < δ has measure O(δ^{γ′}).

*Proof.* Let 0 < η ≤ 1. By Fubini's theorem |(∂W)_η∩ℓ_u| ≤ C_Wη^{γ/2} for all u outside of a set of measure ≤ η^{γ/2}. If for such a u |W∩ℓ_u| > C_Wη^{γ/2}, then there is x ∈ W∩ℓ_u outside of (∂W)_η, and the segment of ℓ_u with centre x and length 2η lies in W. Hence τ_ω(2η) ≤ η^{γ/2} + |{u : 0 < |W∩ℓ_u| ≤ C_Wη^{γ/2}}|. ∎

*Remark.* The direction ω in B3 may depend on δ: it is enough that for every δ ∈ (0,1] there is ω with τ_ω(δ) ≤ C′δ^{γ′}, with fixed C′, γ′. In B1 let T = T_N be a rotation that depends on N; the constants depend only on ‖T‖ and ‖T⁻¹‖. With G = {u : the section has positive length and contains a segment of length δ}, |G| ≥ |W|/(3D) for small δ, the number of the k₁ with u(k₁) ∈ G has the mean λ|G| and is at most 3Dλ. So it is ≥ ½λ|G| with a probability ≥ p₀(W) > 0. All other exceptional sets have measure o(1), uniformly in ω. One good b″ is enough.

### 5.2 The continuous transform decides

Let I_N = ∫_{[−N,N]ⁿ}|1̂_W(ξ)|dξ, m_λ(W) = ∫_{[0,1)ⁿ}‖ℤⁿ∩(λW+z)‖dz and ℓ_N = inf_b‖ℤⁿ∩(NW+b)‖.

**Theorem E.** (a) m_λ ≥ I_{λ/2} for all λ > 0. (This is (3.2) of A2 and holds for all bounded measurable W.)
(b) m_λ ≤ I_N + CλⁿN^{−γ} for all N, λ ≥ 1, with C = C(W). (The same proof gives ∫_{[0,1)ⁿ}‖ℤⁿ∩(ΛW+z)‖dz ≤ I_N + C|det Λ|N^{−γ} for all Λ ∈ GL_n(ℝ).)
(c) Let 0 < κ < 2γ/(3n+2γ) and K ≥ 1. There is N₀ such that for all real N ≥ N₀, all T ∈ GL_n(ℝ) with ‖T‖, ‖T⁻¹‖ ≤ K, and λ = N/⌊N^{1−κ}⌋: ℓ_N ≥ ½m_λ(TW).
*Hence the following are equivalent, each with some positive constant: (N) for W; typical translates of W satisfy a bound c lnⁿN; I_N ≥ c lnⁿN for all large N.* The lattice disappears from the problem for these sets, and (N) is invariant under GL_n(ℝ).

*Proof of (b).* Let χ ∈ C_c^∞((−1,1)ⁿ), 0 ≤ χ ≤ 1, χ(0) = 1, let k be its inverse Fourier transform; k is a Schwartz function and ∫k = 1. Let g = 1_W * Nⁿk(N·), so ĝ(ξ) = χ(ξ/N)1̂_W(ξ) and ∫|ĝ| ≤ I_N; g decreases rapidly, because W is bounded. For z ∈ ℝⁿ let Φ_z(t) = λⁿΣ_{l∈ℤⁿ}ĝ(λ(t+l))e(−z·(t+l)), t ∈ 𝕋ⁿ. Its Fourier coefficients are ∫_{𝕋ⁿ}Φ_z(t)e(j·t)dt = ∫ĝ(ξ)e(ξ·(j−z)/λ)dξ = g((j−z)/λ). So Φ_z(t) = Σ_jg((j−z)/λ)e(−j·t), and ‖Φ_z‖₁ ≤ ∫|ĝ| ≤ I_N. Therefore ‖ℤⁿ∩(λW+z)‖ ≤ I_N + Σ_j|g−1_W|((j−z)/λ). Integration over z gives m_λ ≤ I_N + λⁿ∫|g−1_W|. If 1_W(x−h) ≠ 1_W(x), then x ∈ (∂W)_{|h|}; so ∫|1_W(x−h)−1_W(x)|dx ≤ C|h|^γ for all h (for |h| > 1 trivially), and ∫|g−1_W| ≤ ∫|k(y)|C(|y|/N)^γdy ≤ C′N^{−γ}. ∎

*Proof of (c).* Let V = TW and g(z) = ‖ℤⁿ∩(λV+z)‖. By Cauchy–Schwarz and Parseval g ≤ C₁λ^{n/2}. Let μ = ∫g = m_λ(V). By (a) μ ≥ c₀ > 0 for large λ. Since μ ≤ ½μ + C₁λ^{n/2}|{g ≥ ½μ}|, the set {g ≥ ½μ} ⊂ [0,1)ⁿ has measure ≥ c₂λ^{−n/2} ≥ c₃N^{−nκ/2}. The z = b″ for which the comparison in the proof of B1 fails have measure ≤ C₇N^{nκ−γ(1−κ)}. This is smaller for large N, because κ(3n/2+γ) < γ. So there is a b″ in the first set and not in the second one, and for every b the proof of B1 gives x₀ with ‖ℤⁿ∩(NW+b)‖ ≥ g(b″) ≥ ½μ. All constants depend on T only through K. ∎

*Equivalence.* If (N) holds, or if typical translates satisfy the bound, then m_λ ≥ c lnⁿλ, and (b) with λ = N^{γ/n} gives I_N ≥ c′lnⁿN. If I_N ≥ c lnⁿN, then (a) and (c) give (N). ∎

*Consequences.* (1) (N) for sets with a regular boundary does not change if W is changed on a null set (as long as the boundary stays regular). For general W null sets decide ([I, Theorem 1.11]). (2) By [I, Theorem 1.1] and (b), ∫_{[−N,N]ⁿ}|1̂_W| ≥ c lnⁿN for all bounded John domains and Hölder domains; their boundaries have dimension < n. (3) For n = 1: ∫_{−N}^{N}|1̂_E| ≥ c ln N for every bounded E ⊂ ℝ with |E| > 0 whose boundary has upper Minkowski dimension < 1. By Theorem M of A2 this is false without the condition on the boundary. (4) There is no conflict with Theorem M. On the contrary: by (b) the sets W in it that satisfy (N) must have a boundary of upper Minkowski dimension n. (5) In (b) only |W△(W+h)| ≤ C|h|^γ is used. (6) The open problem of Section 6 is equivalent to: *is ∫_{[−N,N]²}|1̂_W| ≥ c ln²N, c = c(W) > 0, for every bounded W ⊂ ℝ² with |W| > 0 and upper Minkowski dimension of ∂W less than 2?* This contains no lattice and is invariant under linear maps.

*Numbers* (`continuous_vs_lattice.py`, n = 1, E = the middle thirds removed at even generations of the Cantor construction, γ = 0.369): I_{λ/2} = 1.82, 2.35, 2.98 ≤ m_λ = 2.30, 2.96, 3.78 for λ = 16, 32, 64; I_N = 11.6 for N = 4096 > 16^{1/γ}. `continuous_vs_lattice_2d.py`, W a distorted snowflake polygon with 192 edges: I_{λ/2} = 2.21, 3.40, 5.39, 8.29, 12.37 ≤ m_λ = 2.74, 4.36, 6.82, 10.36, 15.46 for λ = 4, 8, 16, 32, 64.

### 5.3 B7 at locally exposed points

**Theorem L.** Let W ⊂ ℝ² be bounded, V = W or V = ℝ²∖W, q ∈ ℝ², r₁ > 0, ν ∈ S¹, and
(E) ν·(x−q) > 0 for all x ≠ q in the closure of V∩B(q,r₁).
Let V_t = V∩B(q,r₁)∩{x : ν·(x−q) = t}.
(a) If W has a regular boundary and |{t ∈ (0,h) : |V_t| < δ}| ≤ C′δ^{γ′} for 0 < δ ≤ 1, with some h, C′, γ′ > 0, then W satisfies (N).
(b) If ν is a multiple of a vector of ℤ² and V_t contains a segment of length ≥ ct^A for all t ∈ (0,h), with some c, A, h > 0, then W satisfies (N). Here ∂W is arbitrary.

Part (b) is the local form of item (ix)(a) of the sheet. It overlaps with [I, Theorem 1.4], where V satisfies the corkscrew or horn condition near q; here nothing is assumed about the points of V near q except the sections.

*Proof.* By (E) and compactness there is h′ ∈ (0,h] with V_t ⊂ B(q,r₁/4) for 0 < t < h′. Let φ = φ_{r₁} be the window of [I, Lemma 2.4]: φ > 0 exactly in B(0,r₁), φ ≥ 9/16 in B(0,r₁/4), and multiplication of the coefficients by φ((k−b)/N−q) does not increase the norm. Let R = ℤ²∩(NW+b), and let P be the polynomial with the coefficients φ((k−b)/N−q) for (k−b)/N ∈ V and 0 otherwise. Then ‖P‖ ≤ 1+‖R‖; for V = ℝ²∖W use also [I, Lemma 2.4(2)].

(b) We may assume A ≥ 1. By a matrix in GL₂(ℤ) we may assume that ν = e₁; this changes r₁, h and c. The coefficients of P vanish for (k₁−b₁)/N < q₁. For t = (k₁−b₁)/N−q₁ ∈ (0,h′) all coefficients in the column k₁ are 0 or ≥ 9/16, and at least cNt^A−1 of them are not 0. The place of this column among the nonzero columns is at most Nt+2. If t ≥ N^{−1/(2A)}, the column has norm ≥ (9/16)C₀ln(cN^{1/2}) by McGehee, Pigno and Smith. Their inequality in the first variable gives ‖P‖ ≥ (9/16)C₀² ln(cN^{1/2}) Σ1/j over N^{1−1/(2A)}+3 ≤ j ≤ h′N−1, which is ≥ c′ln²N for large N and all b, with c′ = C₀²/(8A).

(a) By 5.1, applied to the lines ν·(x−q) = t with 0 < t < h′, the hypothesis implies that the measure of the t ∈ (0,h′) for which V_t contains no segment of length δ is O(δ^{γ″}) for some γ″ > 0. (A point of V_t outside of (∂W)_η with small η is the centre of a segment of length 2η in V∩B(q,r₁).) By B1 with a rotation T, Tν = e₁, it is enough to show that typical translates of W satisfy a bound c ln²N if ν = e₁. The expected number of the k₁ with t ∈ (0,h′) whose section contains no segment of length N^{−1/2} is O(N^{1−γ″/2}), so with probability 1−o(1) there are at most N^{1−γ″/4} of them. The other columns with t ∈ (0,h′) have at least N^{1/2}−1 coefficients ≥ 9/16. As in (b), ‖P‖ ≥ (9/16)C₀²ln(N^{1/2}−1)·Σ1/j over N^{1−γ″/4}+2 < j ≤ h′N−1. ∎

*Example.* Let S be a snowflake domain and q the foot of a bump of its boundary. Near q the complement of S lies in a sector with vertex q and angle 120°, and it contains a sector of angle 60° with the same axis. Attach to the sides near q thin cusps parallel to this axis, about t^{−a} of them (0 < a < ½) with length t/4 at distances between t/2 and t from q, for t = 2^{−i}, such that they cover at most half of each section. This W satisfies (N) by (a), and W may be changed away from q as long as its boundary stays regular. Near q there is no arc and no corner as in B4, and for suitable positions of the cusps the complement of W satisfies neither the corkscrew nor the horn condition of [I, Theorem 1.4] near q: the gaps between the cusps have width about t^{1+a}, and cusps of the next larger scale stand in front of some of them.

### 5.4 Exact list for a counterexample with a regular boundary (n = 2)

If (N) fails for every constant, then for all C′, γ′ > 0: (1) there is δ such that τ_ω(δ) > C′δ^{γ′} for *all* ω ∈ S¹ at once; (2) at every point q at which W or its complement is exposed as in (E), and for all h > 0, there is δ with |{t ∈ (0,h) : |V_t| < δ}| > C′δ^{γ′}; the same holds at every global supporting line; (3) no linear image has an arc or a corner as in B4; (4) liminf ∫_{[−N,N]²}|1̂_W|/ln²N = 0.

## 6. Novelty

Searches of 22 December 2026, 10:14–10:28 PT (arXiv, 19 queries: Lebesgue constants with translates, lattice, dilates, boundary, Minkowski dimension; L¹ norms with Bohr sets, model sets, quasicrystals, residue classes; Littlewood problem in higher dimensions; indicator functions): nothing closer than the references in Section 7 of the constructor. The abstract of arXiv:2609.26619 agrees with his description. Restriction to classes modulo H and almost periods are standard tools. As far as I can tell B1, B2 (outside [I, Theorem 1.8]), B3 for irrational directions, B5 for d ≥ 2 or general windows, and B7 for irrational directions are new. The comparison of Lebesgue constants with ∫|1̂_W| at the *same* scale, with an error O(N^{(n−1)/2}) for sets whose boundary has finite upper Minkowski measure, is standard (E. Liflyand, arXiv:funct-an/9501003, (1.3), (1.4) and Section 1.2, after A. Yudin). For 5.2(b), with polynomially separated scales and an error o(1), I found no source; it is simple, and I would not claim more than "we could not find it".

## 7. Wording that I accept for the sheet

```latex
\item[(xv)] \emph{Sets with a boundary of dimension less than $n$.} Let $W\subset\R^n$ be bounded, $|W|>0$, and let the upper Minkowski dimension of $\partial W$ be less than $n$. (a) If for some $T\in GL_n(\R)$ and some $c>0$ typical translates of $TW$ satisfy the bound $c\ln^nN$, then $W$ satisfies (N). So for these sets typical translates decide. (b) If $n\ge2$, then $\inf_b\|\Z^n\cap(NW+b)\|/\ln N\to\infty$. For the sets in (vi) this holds without a condition on the boundary. (c) Let $n=2$. If for one direction, rational or not, the lines of this direction that meet $W$ in a set of positive length, but not in almost all points of any segment of length $\delta$, have measure $O(\delta^{\gamma'})$ for some $\gamma'>0$, then $W$ satisfies (N). (d) Let $n=2$. If for one $\nu\in S^1$ the sections of $W$ by the lines $\nu\cdot x=\inf_W\nu\cdot x+t$ contain segments of length at least $ct^A$ for all small $t>0$, with some $c,A>0$, then $W$ satisfies (N). For primitive $\nu$ this is (ix)(a), where $\partial W$ is arbitrary. \emph{Idea:} the lattice points of $NW+b$ in a class $x_0+H\Z^n$ form in suitable coordinates the set $\Z^n\cap(\frac NHW+\frac{b-x_0}H)$. This is a translate of the same set at a smaller scale, and if the boundary has dimension less than $n$, then the available translates represent almost all translates.
\item[(xvi)] \emph{Quasi-periodic sets with several frequencies.} Let $\theta_1,\dots,\theta_d\in\R^n$ satisfy $\operatorname{dist}(l_1\theta_1+\dots+l_d\theta_d,\Z^n)\ge c_0|l|^{-s}$ for all $l\in\Z^d\setminus\{0\}$, with some $c_0>0$ and $s\ge1$, and let $\mathcal U\subset\R^n\times[0,1)^d$ be bounded, semialgebraic or subanalytic, with interior points. Then there is $c>0$ such that for all large real $N$, all $b\in\R^n$ and all $\sigma\in\R^d$ the set of all $k\in\Z^n$ with $(\frac{k-b}N,\{k\cdot\theta_1+\sigma_1\},\dots,\{k\cdot\theta_d+\sigma_d\})\in\mathcal U$ has norm at least $c\ln^nN$. If $n\ge2$ and $\mathcal U$ is an arbitrary bounded set of positive measure whose boundary has upper Minkowski dimension less than $n+d$, then these norms divided by $\ln N$ tend to infinity, uniformly in $b$ and $\sigma$.
```

"Typical translates" is defined in item (xii) of the accepted text for part 2. After a second reading, Theorem E and Theorem L could be added as (xv)(e) and (xv)(f).
