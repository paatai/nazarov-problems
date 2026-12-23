Curated by Paata Ivanisvili

# Constructor A, target zygmund-union-2: Nazarov's union question for sets of measure larger than one half

Problem N132 (F. L. Nazarov, Algebra i Analiz 5 (1993), §3.4, remark after Corollary 3.7). Second pass on N132. Started 22 December 2026,
04:06 PT; this version: see `MAIN_READY.txt`.

**Status: PARTIAL.** For a union Λ of two spectra with R ≤ R, the constant C(E,Λ) is bounded by a function of R and μ(E) for every set E
with μ(E) > 1/2. More generally, for a union of J such spectra it is bounded for μ(E) > 1 − 1/J (for J = 1 this is Nazarov's theorem). In
small-ball form: a function with spectrum in a union of two Zygmund spectra cannot be uniformly small on more than half of the circle.
The threshold 1 − 1/J is the best possible for the properties of the pieces that the proof uses (Proposition 3).
*Not claimed:* anything for μ(E) ≤ 1/2, which is the remaining open part of Nazarov's question (by monotonicity of the bound in μ(E), the
question is now exactly the case μ(E) ≤ 1/2). Also not claimed: anything for N127 (i) beyond what follows from these statements.

## 1. Claims

> **Notation** (as in `paper/zygmund-union`). 𝕋 = ℝ/ℤ with Lebesgue measure μ, e_r(x) = e^{2πirx}. For Λ ⊂ ℤ: L²_Λ = {f ∈ L²(𝕋) :
> f̂(k) = 0 for k ∉ Λ}; N_Λ(r) = #{(λ,λ') ∈ Λ² : λ − λ' = r}; R(Λ) = sup_{r≠0} N_Λ(r). For measurable E with μ(E) > 0, C(E,Λ) ∈ [1,∞] is the
> best constant in ‖f‖²_{L²(𝕋)} ≤ C(E,Λ) ∫_E |f|² dμ for all f ∈ L²_Λ.
>
> **Theorem 1.** For all integers J ≥ 1, R ≥ 1 and every m ∈ (1 − 1/J, 1] there is a number F_{R,J}(m) < ∞ with the following property.
> If Γ_1, …, Γ_J ⊂ ℤ satisfy R(Γ_j) ≤ R, Λ ⊂ Γ_1 ∪ … ∪ Γ_J, and E ⊂ 𝕋 is measurable with μ(E) ≥ m, then C(E,Λ) ≤ F_{R,J}(m).
> In particular (J = 2): if R(Λ_1), R(Λ_2) ≤ R, then C(E, Λ_1 ∪ Λ_2) ≤ F_{R,2}(μ(E)) for every E with μ(E) > 1/2.
>
> **Corollary 2 (small-ball form).** For all J, R ≥ 1 and ε ∈ (0, 1/J) there is δ = δ(J,R,ε) > 0 such that
> μ{x ∈ 𝕋 : |f(x)| < δ‖f‖₂} < 1 − 1/J + ε for all Λ as in Theorem 1 and all f ∈ L²_Λ. For J = 2: μ{|f| < δ‖f‖₂} < 1/2 + ε.
>
> **Proposition 3 (the threshold 1 − 1/J is sharp for the method).** Let J ≥ 2 and let Γ ⊂ Jℤ be infinite with R(Γ) ≤ R. Put
> σ_j(x) = e^{2πi j⌊Jx⌋/J} (x ∈ [0,1)) and H_j = σ_j·L²_Γ, j = 1, …, J. Then: (a) H_1, …, H_J are mutually orthogonal closed subspaces of
> L²(𝕋); (b) each H_j has the uniform equidistribution property of a Zygmund space: for every measurable E and η > 0 there is a subspace
> V ⊂ H_j with dim V ≤ R/(4η²) and |∫_E |u|² − μ(E)‖u‖²| ≤ η‖u‖² for u ∈ H_j ⊖ V; (c) H_1 + … + H_J contains the infinite-dimensional space
> {J·1_{[0,1/J)}·g : g ∈ L²_Γ}, whose elements vanish on the arc [1/J, 1) of measure 1 − 1/J.
>
> **Proposition 4 (separated unions in the cube model).** Let n ≥ 2, 0 < κ ≤ 1, r ≥ 1, R ≥ 1, and let F = Λ_1 ∪ Λ_2 ⊂ {0,…,n−1}^r with
> R(Λ_1), R(Λ_2) ≤ R (differences taken in ℤ^r), such that any two distinct points of F differ in at least κr coordinates. Let
> f(z) = Σ_{k∈F} c_k z^k on 𝕋^r with Haar probability P and ‖f‖₂ = 1. Then P(|f| ≤ ε) ≤ 32(1+R) ε^γ for 0 < ε ≤ 1, with
> γ = κ/(4(n−1) log 3); consequently ‖f‖₂² ≤ (2/P(E)) (64(1+R)/P(E))^{2/γ} ∫_E |f|² dP for every measurable E ⊂ 𝕋^r with P(E) > 0.

## 2. Claim ledger

| # | Claim | Tag |
|---|---|---|
| 1 | Theorem 1 (all J ≥ 1; for J = 1 it is Nazarov's theorem, re-proved) | [proved] Sections 4–5 |
| 2 | Lemma 4.1 (the counting hypothesis for sets of measure > 1 − 1/J, uniform in the set) | [proved] Section 4 |
| 3 | Proposition 4.2 (Nazarov's expansion with intersected sets of almost full relative measure) | [proved] Section 4, from Nazarov's Corollary 3.5′ |
| 4 | Corollary 2 | [proved] Section 5 |
| 5 | Proposition 3 (sharpness of 1 − 1/J for equidistributed orthogonal pieces) | [proved] Section 6 |
| 6 | Proposition 4 | [proved] Section 7, from the verified item (6b) of sheet N127 |
| 7 | Nazarov's question for μ(E) ≤ 1/2 | open; not claimed |

## 3. The idea

Write f = g_1 + … + g_J with g_j ∈ L²_{Λ_j}, the Λ_j disjoint. The J functions f_s = Σ_j ζ^{js} g_j (ζ = e^{2πi/J}, s = 0, …, J−1) all lie in
L²_Λ, have the same norm as f, and satisfy the pointwise identity Σ_s |f_s|² = J Σ_j |g_j|². Nazarov's Hilbert–Schmidt count gives
∫_E |g_j|² ≥ (μ(E) − η)‖g_j‖² outside a subspace whose dimension depends only on R and η, uniformly in E. Since ∫_E |f_s|² ≤ ‖f‖² for
s ≠ 0, we get ∫_E |f|² ≥ (Jμ(E) − (J−1) − Jη)‖f‖² outside that subspace. This is the counting hypothesis of Nazarov's scheme for all sets
of measure larger than 1 − 1/J. Nazarov's expansion step can be run so that the intersections of translates it uses keep almost all of
the measure of the current set; then the counting hypothesis is only needed above the threshold. For J = 2 the identity is the
parallelogram law ∫_E |g+h|² + ∫_E |g−h|² = 2∫_E |g|² + 2∫_E |h|²: if g + h is small on E, then g − h carries 2μ(E)‖f‖² on E, which is
impossible when μ(E) > 1/2.

## 4. The counting lemma and the expansion

**4.1 Facts used.** All are stated and proved, or quoted with line numbers from Nazarov's paper, in `paper/zygmund-union/main.tex`
(final, two audits); we quote them with their labels there.

- (Lemma 2.1(a),(b) = `lem:elem`.) C(E,Λ) is nonincreasing in E and nondecreasing in Λ; sup{C(E,Λ) : μ(E) ≥ m} = sup{C(E,Λ) : μ(E) = m};
  R(Λ) is nondecreasing in Λ.
- (Lemma 2.2(b) = `lem:L4`.) If Λ ⊂ Γ_1 ∪ … ∪ Γ_J with R(Γ_j) ≤ R, then C(E,Λ) ≤ 2 whenever μ(𝕋∖E) ≤ 1/(4J²(1+R)).
- (Lemma 2.5 = `lem:HS`.) Let Q be a bounded self-adjoint operator on a Hilbert space with orthonormal basis (u_i) and
  Σ_{i,k} |⟨Qu_i,u_k⟩|² ≤ H. For η > 0 let V be the closed span of the eigenvectors of Q with eigenvalues of absolute value > η. Then
  dim V ≤ H/η², and |⟨Qg,g⟩| ≤ η‖g‖² for g ⊥ V.
- (Definition 3.1 = `def:EP`, Nazarov's lines 2916–2927, 3879–3885.) f ∈ EP^n_loc(τ,κ) if for every t ∈ (0,τ) there are a_0(t), …, a_n(t)
  ∈ ℂ with Σ_k |a_k(t)|² = 1 and ‖Σ_k a_k(t) f(· + kt)‖ ≤ κ.
- (Theorem 3.2 = `thm:cor35` = Nazarov's Corollary 3.5′, lines 3889–3900.) There is an absolute constant A''' ≥ 1 such that: if n ∈ ℕ,
  0 < τ ≤ 1, κ, κ̃ > 0, Ẽ ⊂ 𝕋 with 0 < μ(Ẽ) < 1 and ν := μ(Ẽ ∖ (Ẽ + nτ)) > 0, f ∈ EP^n_loc(τ,κ) and ∫_{𝕋∖Ẽ} |f|² ≤ κ̃², then there is
  Ẽ' ⊂ Ẽ with μ(Ẽ') ≥ ν/2 and ∫_{(𝕋∖Ẽ)∪Ẽ'} |f|² ≤ (A''' n³ μ(Ẽ)²/ν²)^{2n} (κ̃² + κ²).
- (Proof of Proposition 3.4 = `prop:N`, three bullets.) For measurable G ⊂ 𝕋 and ψ(s) := μ(G ∖ (G+s)), s ∈ [0,1]: ψ is continuous,
  ψ(0) = 0, μ(G ∖ (G − s)) = ψ(s), μ(Ẽ ∖ (Ẽ + s)) = ψ(s) for Ẽ = 𝕋∖G, and ∫_0^1 ψ(s) ds = μ(G) − μ(G)².
- (Remark 3.5 = `rem:nazarov`, Nazarov's lines 3911–4011.) If R(Γ) ≤ R and μ(E') = m', the operator Q = P_Γ χ_{E'}|_{L²_Γ} − m'I on L²_Γ
  has matrix entries ⟨Qe_λ, e_{λ'}⟩ = χ̂_{E'}(λ' − λ) for λ ≠ λ' and 0 for λ = λ', so Σ |entries|² = Σ_{r≠0} N_Γ(r)|χ̂_{E'}(r)|²
  ≤ R Σ_{r≠0} |χ̂_{E'}(r)|² = R m'(1 − m') (Parseval).

**Lemma 4.1 (counting hypothesis above 1 − 1/J).** Let J, R ≥ 1, let Λ_1, …, Λ_J ⊂ ℤ be pairwise disjoint with R(Λ_j) ≤ R, Λ = ∪_j Λ_j,
let E' ⊂ 𝕋 be measurable with μ(E') = m' ∈ (0,1), and let η > 0. Then there is a subspace V ⊂ L²_Λ with dim V ≤ J R m'(1−m')/η² such that
  ∫_{E'} |f|² dμ ≥ (J m' − (J − 1) − J η) ‖f‖²   for all f ∈ L²_Λ ⊖ V.

*Proof.* For each j let Q_j = P_{Λ_j} χ_{E'}|_{L²_{Λ_j}} − m'I on L²_{Λ_j}. By Remark 3.5 and Lemma 2.5 (basis (e_λ)_{λ∈Λ_j}, H = R m'(1−m')),
the closed span V_j of the eigenvectors of Q_j with eigenvalues of absolute value > η satisfies dim V_j ≤ R m'(1−m')/η², and for
g ∈ L²_{Λ_j} ⊖ V_j
  ∫_{E'} |g|² = ⟨χ_{E'} g, g⟩ = ⟨P_{Λ_j} χ_{E'} g, g⟩ = m'‖g‖² + ⟨Q_j g, g⟩ ≥ (m' − η)‖g‖².        (4.1)
Put V = V_1 ⊕ … ⊕ V_J. Let f ∈ L²_Λ ⊖ V and write f = g_1 + … + g_J with g_j ∈ L²_{Λ_j}; the spaces L²_{Λ_j} are mutually orthogonal, so
‖f‖² = Σ_j ‖g_j‖², and ⟨g_j, v⟩ = ⟨f, v⟩ = 0 for v ∈ V_j; thus g_j ⊥ V_j. Let ζ = e^{2πi/J} and f_s = Σ_{j=1}^J ζ^{js} g_j for
s = 0, 1, …, J−1. Then f_s ∈ L²_Λ, ‖f_s‖² = Σ_j ‖g_j‖² = ‖f‖², f_0 = f, and almost everywhere
  Σ_{s=0}^{J−1} |f_s|² = Σ_{j,k=1}^J g_j ḡ_k Σ_{s=0}^{J−1} ζ^{(j−k)s} = J Σ_{j=1}^J |g_j|²,
because for j ≠ k we have 0 < |j − k| < J, so ζ^{j−k} ≠ 1 is a J-th root of unity and the inner sum vanishes. Integrating over E' and
using (4.1),
  ∫_{E'} |f|² = J Σ_j ∫_{E'} |g_j|² − Σ_{s=1}^{J−1} ∫_{E'} |f_s|² ≥ J(m' − η)‖f‖² − (J − 1)‖f‖²,
since ∫_{E'} |f_s|² ≤ ‖f_s‖² = ‖f‖². ∎

For J = 1 this is Nazarov's count; for J = 2 the identity is the parallelogram law |g+h|² + |g−h|² = 2|g|² + 2|h|².

**Proposition 4.2 (expansion with almost full intersections).** Let Λ ⊂ ℤ, 0 < m_0 < μ_* < 1, K_* ≥ 1, N ∈ ℤ_{≥0}, K ≥ 1, and suppose:
- (N1) C(E,Λ) ≤ K_* for every measurable E with μ(E) ≥ μ_*;
- (N2) for every measurable E' with m_0 ≤ μ(E') < 1 there is a subspace V ⊂ L²_Λ with dim V ≤ N and ‖g‖² ≤ K ∫_{E'} |g|² for all
  g ∈ L²_Λ ⊖ V.

Let E be measurable with m := μ(E) ∈ (m_0, μ_*). Put
  n = max{N, ⌈1/(m(1 − μ_*))⌉},  ν_0 = (m − m_0)/(2n),  W = (A''' n³/ν_0²)^{2n} (1 + (n+1)K),  L = ⌈2/ν_0⌉.
Then C(E,Λ) ≤ K_* W^L.

*Proof.* (This is Nazarov's argument, Proposition 3.4 of the paper, with the shift chosen by a smaller threshold.) Note n ≥ 1, because
m(1 − μ_*) < 1. Fix f ∈ L²_Λ and η > 0. We construct measurable sets E = E_0 ⊂ E_1 ⊂ … ⊂ E_I with I ≤ L, μ(E_I) ≥ μ_* and, for i < I,
  μ(E_{i+1}) ≥ μ(E_i) + ν_0/2,   ∫_{E_{i+1}} |f|² ≤ W (∫_{E_i} |f|² + η).        (4.2)
Since the measure grows by at least ν_0/2 at each step, we reach μ_* after at most ⌈2(μ_* − m)/ν_0⌉ ≤ L steps. As W ≥ 1, induction gives
∫_{E_i} |f|² ≤ W^i (∫_E |f|² + iη), and (N1) gives ‖f‖² ≤ K_* W^L (∫_E |f|² + Lη). Letting η → 0 proves the claim.

*The step.* Let G = E_i with m_i := μ(G) ∈ [m, μ_*) be constructed, κ̃² := ∫_G |f|² + η, and ψ(s) = μ(G ∖ (G+s)). By 4.1, ψ is continuous,
ψ(0) = 0, and ∫_0^1 ψ = m_i(1 − m_i) ≥ m(1 − μ_*) ≥ 1/n > ν_0 (because ν_0 < 1/(2n)). So σ := min{s ∈ [0,1] : ψ(s) ≥ ν_0} exists,
σ > 0, ψ(σ) = ν_0, and ψ(s) < ν_0 for 0 ≤ s < σ. Put τ = σ/n ∈ (0,1].

*Near linear dependence.* Let t ∈ (0,τ) and G_t = ∩_{k=0}^n (G − kt). For 1 ≤ k ≤ n we have kt < σ, so μ(G ∖ (G − kt)) = ψ(kt) < ν_0, and
μ(G ∖ G_t) < nν_0 = (m − m_0)/2. Hence μ(G_t) > m_i − (m − m_0)/2 ≥ (m + m_0)/2. Choose E' ⊂ G_t with μ(E') = (m + m_0)/2 ∈ (m_0, 1)
and let V be given by (N2) for E'. The functions f_k = f(· + kt), 0 ≤ k ≤ n, lie in L²_Λ; since n + 1 > N ≥ dim V, there is a ∈ ℂ^{n+1} with
Σ_k |a_k|² = 1 and g := Σ_k a_k f_k ⊥ V. By the Cauchy–Schwarz inequality |g|² ≤ Σ_k |f_k|² pointwise, and ∫_{G_t} |f_k|² =
∫_{G_t + kt} |f|² ≤ ∫_G |f|² because G_t + kt ⊂ G. Therefore
  ‖g‖² ≤ K ∫_{E'} |g|² ≤ K ∫_{G_t} |g|² ≤ K (n+1) κ̃² =: κ²,
so f ∈ EP^n_loc(τ, κ).

*Expansion.* Apply Theorem 3.2 to Ẽ = 𝕋 ∖ G: 0 < μ(Ẽ) = 1 − m_i < 1, τ ≤ 1, ν = μ(Ẽ ∖ (Ẽ + nτ)) = ψ(nτ) = ψ(σ) = ν_0 > 0, and
∫_{𝕋∖Ẽ} |f|² = ∫_G |f|² ≤ κ̃². We get Ẽ' ⊂ Ẽ with μ(Ẽ') ≥ ν_0/2 and, using μ(Ẽ) ≤ 1,
  ∫_{G∪Ẽ'} |f|² ≤ (A''' n³/ν_0²)^{2n} (κ̃² + κ²) = (A''' n³/ν_0²)^{2n} (1 + (n+1)K) κ̃² = W (∫_G |f|² + η).
Since Ẽ' ∩ G = ∅, E_{i+1} := G ∪ Ẽ' satisfies (4.2). ∎

The only change with respect to Nazarov's proof is the threshold ν_0 for ψ: it makes the intersections G_t keep all but (m − m_0)/2 of the
measure of the current set, so that (N2) is needed only for sets of measure at least m_0. The price is a smaller increment ν_0/2.

## 5. Proof of Theorem 1 and Corollary 2

*Proof of Theorem 1.* Fix J, R ≥ 1 and m ∈ (1 − 1/J, 1]. Let Λ ⊂ Γ_1 ∪ … ∪ Γ_J with R(Γ_j) ≤ R and μ(E) ≥ m. By Lemma 2.1(a) we may
replace E by a subset of measure m; so let μ(E) = m. Put Λ_j = (Λ ∩ Γ_j) ∖ (Γ_1 ∪ … ∪ Γ_{j−1}); these sets are pairwise disjoint, their union
is Λ, and R(Λ_j) ≤ R(Γ_j) ≤ R. Let μ_* = 1 − 1/(4J²(1+R)) and K_* = 2; by Lemma 2.2(b), (N1) of Proposition 4.2 holds. If m ≥ μ_*, then
C(E,Λ) ≤ 2. Let m < μ_*, and put
  θ = (Jm − J + 1)/4 > 0,  m_0 = (m + 1 − 1/J)/2,  η = θ/J,
so that 1 − 1/J < m_0 < m and J m_0 − J + 1 = 2θ. If m_0 ≤ μ(E') = m' < 1, Lemma 4.1 gives V with dim V ≤ JR/(4η²) = J³R/(4θ²) and
∫_{E'} |f|² ≥ (Jm' − J + 1 − θ)‖f‖² ≥ θ‖f‖² for f ⊥ V. So (N2) holds with N = ⌊J³R/(4θ²)⌋ and K = 1/θ, and Proposition 4.2 gives
C(E,Λ) ≤ 2W^L, where n, ν_0, W, L are computed from m, m_0, μ_*, N, K, that is, from J, R and m only. Let F_{R,J}(m) be this number
(and F_{R,J}(m) = 2 if m ≥ μ_*). ∎

For J = 1 the threshold is 0, and the proof is Nazarov's proof of the qualitative form of his Theorem 3.6 (with a worse bound).

*Proof of Corollary 2.* Let m = 1 − 1/J + ε ∈ (1 − 1/J, 1) and δ = (2F_{R,J}(m))^{−1/2}. If f ≠ 0 and F = {|f| < δ‖f‖} had μ(F) ≥ m, then
‖f‖² ≤ F_{R,J}(m) ∫_F |f|² ≤ F_{R,J}(m) δ² μ(F) ‖f‖² ≤ ‖f‖²/2, a contradiction. For f = 0 the set F is empty. ∎

In the notation of the paper, Φ_R(m) ≤ F_{R,2}(m) < ∞ for m > 1/2. As Φ_R is nonincreasing, Nazarov's question (S) is equivalent to
Φ_R(m) < ∞ for m ≤ 1/2, and (Theorem 1.1 of the paper) a counterexample, if it exists, lives on sets of measure at most 1/2.

## 6. Proof of Proposition 3

*(a)* Multiplication by a unimodular function is unitary on L²(𝕋), so H_j is closed. Let j ≠ l and φ = σ_j σ̄_l, that is,
φ(x) = e^{2πi(j−l)⌊Jx⌋/J} on [0,1). For x ∈ [0, 1−1/J) we have ⌊J(x+1/J)⌋ = ⌊Jx⌋ + 1; for x ∈ [1−1/J, 1) the point x + 1/J − 1 lies in
[0, 1/J), where ⌊J·⌋ = 0, while ⌊Jx⌋ = J − 1. In both cases φ(x + 1/J) = e^{2πi(j−l)/J} φ(x) (in the second case both sides are
1, because e^{2πi(j−l)J/J} = 1). Hence φ̂(k) e^{2πik/J} = e^{2πi(j−l)/J} φ̂(k), and φ̂(k) = 0 unless k ≡ j − l (mod J); since
0 < |j − l| < J, φ̂ vanishes on Jℤ. For trigonometric polynomials g, g' ∈ L²_Γ the product g ḡ' has spectrum in Γ − Γ ⊂ Jℤ, so
⟨σ_j g, σ_l g'⟩ = ∫ φ g ḡ' = Σ_k φ̂(k) (g ḡ')^(−k) = 0. By density H_j ⊥ H_l.

*(b)* If u = σ_j g with g ∈ L²_Γ, then |u| = |g|, so ∫_E |u|² = ∫_E |g|² and ‖u‖ = ‖g‖. By 4.1 (Remark 3.5 and Lemma 2.5, H = Rμ(E)(1−μ(E)))
there is V_0 ⊂ L²_Γ with dim V_0 ≤ Rμ(E)(1−μ(E))/η² ≤ R/(4η²) and |∫_E |g|² − μ(E)‖g‖²| ≤ η‖g‖² for g ⊥ V_0; take V = σ_j V_0.

*(c)* For x ∈ [0,1) and l = ⌊Jx⌋, Σ_{j=1}^J σ_j(x) = Σ_{j=1}^J e^{2πijl/J}, which equals J if l = 0 and 0 if 1 ≤ l ≤ J − 1. So for g ∈ L²_Γ the
function Σ_j σ_j g = J·1_{[0,1/J)} g belongs to H_1 + … + H_J and vanishes on [1/J, 1). The map g ↦ J·1_{[0,1/J)} g is injective on L²_Γ,
since C([0,1/J), Γ) < ∞ by Zygmund's theorem, and L²_Γ is infinite-dimensional. ∎

*What this shows.* The proof of Lemma 4.1 uses only two properties of the pieces L²_{Λ_j}: they are mutually orthogonal, and each of them
has the uniform equidistribution property (b). By Proposition 3 these two properties alone are compatible with an infinite-dimensional
space of functions that vanish on a set of measure 1 − 1/J, so a counting statement like Lemma 4.1 for sets of measure at most 1 − 1/J
cannot follow from them. A proof for smaller sets has to use more about the pieces; for spectral subspaces this means controlling the
cross terms Σ_{a∈Λ_1,b∈Λ_2} f̂(a) conj(f̂(b)) χ̂_E(b − a) of ∫_E |f|² through the arithmetic of both spectra.

## 7. Proof of Proposition 4

By item (6b) of sheet N127 (verified, `targets/lambda-p-direction-two/AUDIT.md`), if F ⊂ {0,…,n−1}^r has pairwise distances at least κr
(number of coordinates in which two points differ), then P(|f| ≤ ε) ≤ 8 λ_4(F)^4 ε^γ for ‖f‖₂ = 1, 0 < ε ≤ 1, with γ = κ/(4(n−1) log 3), where
λ_4(F) is the best constant in ‖f‖_4 ≤ λ‖f‖_2 for f = Σ_{k∈F} c_k z^k on 𝕋^r. It remains to see that λ_4(F)^4 ≤ 4(1+R); this is the
computation of Lemma 2.2 of the paper in ℤ^r. Let F = Λ_1 ∪ Λ_2; we may assume Λ_1 ∩ Λ_2 = ∅ (replace Λ_2 by Λ_2 ∖ Λ_1). If g has
spectrum in Λ_i, then |g|² = Σ_v b_v z^v with b_0 = ‖g‖² and b_v = Σ_{k−k'=v} c_k c̄_{k'}, a sum of at most R terms for v ≠ 0; so
|b_v|² ≤ R Σ_{k−k'=v} |c_k|²|c_{k'}|² and ‖g‖_4^4 = Σ_v |b_v|² ≤ (1+R)‖g‖^4. For f = g_1 + g_2 with spec g_i ⊂ Λ_i,
‖f‖_4 ≤ (1+R)^{1/4}(‖g_1‖ + ‖g_2‖) ≤ (1+R)^{1/4} √2 ‖f‖, that is, λ_4(F)^4 ≤ 4(1+R). This gives P(|f| ≤ ε) ≤ 32(1+R)ε^γ.
For the second statement let p = P(E) and ε = (p/(64(1+R)))^{1/γ} ≤ 1; then P(|f| ≤ ε) ≤ p/2, so |f| > ε on a part of E of measure at
least p/2, and ∫_E |f|² ≥ (p/2) ε² = (p/2) (p/(64(1+R)))^{2/γ} for ‖f‖₂ = 1. ∎

*Remark (transfer to ℤ).* The digit map ψ(k) = Σ_j k_j N_j with integers N_j growing fast enough maps F injectively into ℤ and preserves
the multiplicities of differences, so R(ψ(Λ_i)) = R(Λ_i); and as N_1, N_2, … grow fast, the distribution of x ↦ (N_1x, …, N_rx) tends to
Haar measure on 𝕋^r. For each fixed F and each measure level m, the small-ball bound above carries over to L²_{ψ(F)} with constants
changed as little as we wish (compactness of the unit sphere of the finite-dimensional space L²_F and continuity), as in sheet N127,
item (5). So for a family of counterexamples to Nazarov's question built from digit sets in {0,…,n−1}^r (n, R and the measure level fixed),
the smallest proportion of coordinates in which two distinct points of the sets differ must tend to 0.

## 8. How this bears on the question, and what stays open

**Nazarov's question.** He asks whether C(E,Λ) can be bounded by a function of μ(E) when Λ = Λ_1 ∪ Λ_2 and R(Λ_1), R(Λ_2) < ∞. Theorem 1
answers this in the affirmative for sets of measure larger than 1/2, uniformly over all pairs with R(Λ_i) ≤ R. The previous uniform
result covered μ(E) ≥ 1 − 1/(16(1+R)) (Lemma 2.2 of the paper), a range that shrinks as R grows. The case μ(E) ≤ 1/2 is open, and by
monotonicity of C(E,Λ) in E it is now the whole question. Nothing is claimed about how F_{R,2}(m) grows as m ↓ 1/2 (our bound tends to
infinity there).

**The three questions of the task.**
1. *Two lacunary, two dissociate, two Sidon spectra.* Two q_0-lacunary sequences of positive integers: true for all μ(E) (paper,
   Corollary 1.4). Two quasi-independent sets: each has R ≤ 2 (three representations a_i − b_i = r force, for each pair, a_i = b_k or
   a_k = b_i, so the a_i differ pairwise by exactly r, which is impossible for three numbers); a dissociate set (coefficients in
   {−2,…,2}) has R ≤ 1. So Theorem 1 gives the uniform bound for μ(E) > 1/2. Below 1/2 the question is open; since the union of two
   Sidon sets (in the sense of harmonic analysis) is a Sidon set, with a Sidon constant bounded in terms of the two constants (Drury;
   Pisier), it would follow from a uniform Zygmund theorem for Sidon sets with constants depending on the Sidon constant, which is open (`targets/lambda-p-log-integrability-3/NOTE.md`, 2.8). Two sets with R ≤ 1 (B_2 sets): the smallest open case;
   Theorem 1 covers μ(E) > 1/2.
2. *A counterexample with exponentially small sets* (subsets of a cube {0,…,n−1}^r of exponentially small density). By Theorem 1 a
   counterexample lives on sets of measure ≤ 1/2; by Proposition 4 the relative Hamming distance of its closest pairs of
   points must tend to 0; and the cross differences with many representations must carry a fixed amount of the Fourier mass of χ_E: if a
   D-dimensional subspace of L²_Λ consists of functions with ∫_E |f|² ≤ ε‖f‖², then for μ(E) = m, η > 0 and m > η + ε
   Σ_r ρ_12(r) |χ̂_E(r)|² ≥ (D − 2Rm(1−m)/η²)(m − η − ε)², ρ_12(r) = #{(a,b) ∈ Λ_1 × Λ_2 : a − b = r},
   and the r with ρ_12(r) < K contribute less than Km. (Restrict the space to V^⊥ with V from Lemma 4.1 for J = 2; there, with
   X = P_{Λ_2} χ_E P_{Λ_1}, 2 Re⟨Xg,h⟩ ≤ −(m−η−ε)‖f‖² for f = g + h, so |X| has a spectral subspace of dimension at least
   D − 2Rm(1−m)/η² for the interval [m−η−ε, ∞), and ‖X‖²_HS = Σ_r ρ_12(r)|χ̂_E(r)|². By Theorem 1.7(b) of the paper, a negative answer to (S)
   gives such subspaces with D → ∞ and ε → 0 for one fixed m ≤ 1/2.) No mechanism that produces such configurations was found.
3. *A clean equivalent form.* By Theorem 1 the question (S) of the paper is equivalent to its restriction to μ(E) ≤ 1/2. At the
   borderline μ(E) = 1/2 put σ = 2χ_E − 1 = ±1: since P_{Λ_2}P_{Λ_1} = 0, the cross compression is X_E = ½ P_{Λ_2} M_σ P_{Λ_1}, so the
   counting condition (c) of Theorem 1.7 of the paper at m = 1/2 asks that multiplication by a function σ with values ±1 and mean 0 map
   only boundedly many directions of L²_{Λ_1} almost isometrically into L²_{Λ_2}. Proposition 3 with J = 2 is the example that shows why
   the arithmetic of Λ_2 must enter: for σ L²_Γ in place of L²_{Λ_2} this happens for all of L²_Γ.

**N127 (i).** Unions of J spectra with R ≤ R are Λ(4)-sets with constants depending on J and R, so (b)_4 ⇒ (c)_q for one q > 2 would give
Theorem 1 for all m > 0. Theorem 1 is consistent with N127 (i) and says nothing about it beyond sets of measure > 1 − 1/J.

## 9. Literature

*Searches (22 December 2026):* web searches for unions of lacunary or Zygmund spectra with constants depending only on the measure of E,
for thresholds of the form "measure > 1/2" or "1 − 1/n" for sums of orthogonal subspaces and annihilating pairs, and for uniform
Zygmund-type theorems for Sidon sets; the first pass (`targets/zygmund-union/NOTE.md`, `paper/zygmund-union`) covers the literature on
the question itself. Nothing on uniform constants for general unions was found. Related: O. Kovrizhkin, arXiv:math/0212129, Theorem 2: on the line, for
1-periodic E with |E ∩ [0,1]| = γ > 0 and spectra in ∪_i [n_i − ½, n_i + ½], where (n_i) is one integer sequence with R < ∞, the constant
depends only on γ and R (all γ > 0). This is a thickened single spectrum; on the circle, unions of translates of one spectrum are
Theorem 1.2 of the paper. The union theorem for Sidon sets: S. W. Drury, C. R. Acad. Sci. Paris Sér. A 271 (1970), 162–163.

| Claim | Verdict |
|---|---|
| Theorem 1 for J ≥ 2, Corollary 2 | NEW AS FAR AS WE CAN TELL (elementary once the averaging identity is seen) |
| Theorem 1 for J = 1 | KNOWN (Nazarov 1993, Theorem 3.6, with a better bound) |
| Lemma 4.1 | new as far as we can tell; its ingredients (Hilbert–Schmidt count: Nazarov; averaging over roots of unity) are standard |
| Proposition 4.2 | a variant of Nazarov's expansion step (Proposition 3.4 of the paper); not claimed as new |
| Proposition 3 | elementary example, new as far as we can tell |
| Proposition 4 | corollary of item (6b) of sheet N127 (verified) and of Lemma 2.2 of the paper |

*Credit.* The counting step for one spectrum and the expansion step are Nazarov's (Algebra i Analiz 5 (1993), no. 4, Theorem 3.6 and
Corollary 3.5′). The first-pass paper supplies the framework (Lemmas 2.1, 2.2, 2.5, Proposition 3.4).

*Numerical checks (evidence only).* `code_A/check_union.py` (output `code_A/check_union.txt`): Lemma 4.1 for 60 random configurations
(J = 2, 3; random spectra in [−300, 300]; E a random union of cells of size 2^{−12} or an arc; random η): the smallest eigenvalue of the
compression of χ_E to V^⊥ always exceeded Jm' − J + 1 − Jη (smallest margin 0.034), and dim V never exceeded the bound of the lemma.
Proposition 3 for J = 2, …, 5: Gram matrices equal to the identity up to 10^{−15}, and the sums vanish on [1/J, 1) up to 10^{−14}.

## 10. What an auditor should attack hardest

1. **Lemma 4.1**: that f ⊥ V implies g_j ⊥ V_j for the orthogonal decomposition; the pointwise identity for f_s (needs j, k ∈ {1,…,J}, so
   that 0 < |j−k| < J); that f_s ∈ L²_Λ with ‖f_s‖ = ‖f‖; the use of ∫_{E'} |f_s|² ≤ ‖f_s‖² for s ≠ 0 only.
2. **Proposition 4.2**: the choice of ν_0 and n (existence of σ, the measure of G_t, (N2) applied to E' of measure (m+m_0)/2 < 1), and
   the hypotheses of Nazarov's Corollary 3.5′ (τ ≤ 1, 0 < μ(Ẽ) < 1, ν > 0).
3. **Theorem 1**: dependence of all constants on J, R, m only; the disjoint decomposition Λ_j from the cover Γ_j.
4. **Proposition 3**: the periodicity φ(x+1/J) = e^{2πi(j−l)/J}φ(x) including the wrap-around interval, and φ̂ = 0 on Jℤ.
5. **Proposition 4**: λ_4 in ℤ^r and the exact hypotheses of item (6b) of N127.
6. **Overclaiming**: the result says nothing for μ(E) ≤ 1/2, and nothing about the growth of the bound as m ↓ 1/2.

## 11. Proposed sheet text (LaTeX)

```latex
\emph{Third pass.} \textbf{Sets of measure larger than $1/2$.} \emph{Theorem.} For $J,R\in\N$ there is a function
$F_{R,J}\colon(1-1/J,1]\to[1,\infty)$ such that $C(E,\Lambda)\le F_{R,J}(\mu(E))$ whenever
$\Lambda\subset\Gamma_1\cup\dots\cup\Gamma_J$ with $R(\Gamma_j)\le R$ and $\mu(E)>1-1/J$. For $J=1$ this is Nazarov's theorem;
for $J=2$: for every union of two spectra satisfying (3.1), the constant is bounded in terms of
$R$ and $\mu(E)$ for all $E$ with $\mu(E)>1/2$; equivalently, for every $\varepsilon>0$ there is $\delta(R,\varepsilon)>0$ with
$\mu\{|f|<\delta\|f\|_2\}<\frac12+\varepsilon$ for all $f$ with $\operatorname{spec}f\subset\Lambda_1\cup\Lambda_2$. So Nazarov's
question is now exactly the case $\mu(E)\le1/2$, which remains open.

\emph{Proof in brief.} Write $f=\sum_jg_j$ with $\operatorname{spec}g_j\subset\Lambda_j$ (disjoint) and
$f_s=\sum_je^{2\pi ijs/J}g_j$. Then $\sum_{s=0}^{J-1}|f_s|^2=J\sum_j|g_j|^2$ pointwise and $\|f_s\|=\|f\|$. By Nazarov's
Hilbert--Schmidt count, $\int_E|g_j|^2\ge(\mu(E)-\eta)\|g_j\|^2$ off a subspace of dimension at most $R/(4\eta^2)$, so
$\int_E|f|^2\ge(J\mu(E)-J+1-J\eta)\|f\|^2$ off a subspace of dimension at most $JR/(4\eta^2)$, uniformly in $E$. For $J=2$ this is the
parallelogram law. Nazarov's expansion step, with the shift chosen so that the intersections of translates keep almost all of the
measure, then gives the theorem. The threshold $1-1/J$ is sharp for the two properties of the pieces used in the counting step
(orthogonality and uniform equidistribution): for $\sigma_j(x)=e^{2\pi ij\lfloor Jx\rfloor/J}$ and $\Gamma\subset J\Z$ with
$R(\Gamma)<\infty$, the mutually orthogonal spaces $\sigma_jL^2_\Gamma$ have both properties, and their sum contains the functions
$J\mathbf 1_{[0,1/J)}g$, $g\in L^2_\Gamma$, which vanish on a set of measure $1-1/J$. In the cube model, unions whose points differ
pairwise in at least $\kappa r$ coordinates satisfy the power small-ball bound $\mathbf P(|f|\le\varepsilon)\le32(1+R)\varepsilon^\gamma$,
$\gamma=\kappa/(4(n-1)\log3)$ (from item (6b) of N127), so in a family of counterexamples in this model the smallest relative
Hamming distance between distinct points must tend to $0$.
```

## Errata after the audit (22 December 2026; added by the recorder, nothing above was changed)

The audited text has md5 16c6827c3ee398acfdde822c8d8754cb. The fixes are those of `audit_hostile_A.md`, Section 2. All are corrections of wording, credits and
notation; no proof changes.

- **E1 (F1), status paragraph and title of Proposition 3.** "The threshold 1 − 1/J is the best possible for the properties of the pieces that the proof uses" is too
  strong. Correct: it is the best possible for the two properties used in the counting step, Lemma 4.1 (orthogonality of the pieces and uniform equidistribution). The
  proof of Theorem 1 also uses that L²_Λ is invariant under translations, and the spaces H_j are not. A better example (audit, 3.4): on 𝕋 × ℤ/J Lemma 4.1 holds with
  the same proof; for an infinite set Γ with R(Γ) ≤ R the J spectra Γ × {j} satisfy its hypothesis, and the functions g(x)1_{p=0}, g ∈ L²_Γ, have spectrum in their union and
  vanish on a set of measure 1 − 1/J.
- **E2 (F2), Lemma 4.1 and the table in Section 9.** Lemma 4.1 is a combination of Nazarov's count with the standard inequality ‖A‖ ≤ Σ_j‖A_jj‖ for positive
  semidefinite block operators: R. A. Horn, C. R. Johnson, *Topics in Matrix Analysis* (1991), p. 217, Problem 22; K. M. R. Audenaert, Linear Algebra Appl. 413 (2006),
  155–176, inequality (5). A criterion of the same kind for the union of two Λ(2)-sets: J. J. F. Fournier, Colloq. Math. 51 (1987), Section 1, Remark 5 (p. 124).
- **E3 (F3), end of Section 7, Section 8 (item 2) and the sheet text in Section 11.** The statement on families of counterexamples is proved for the cube model on 𝕋^r, for
  fixed n, R and measure level, and for digit maps Σ_j k_jN_j whose N_j grow fast enough, depending on the set. It is not proved for a fixed base N_j = b^j.
- **E4 (F4), notation.** On the sheet the function of Theorem 1 is called M_{R,J}, because F_{R,J} is used there for translates of one spectrum.
- **E5 (F5), references.** S. W. Drury, C. R. Acad. Sci. Paris Sér. A-B 271 (1970), A162–A163. O. Kovrizhkin, Contemp. Math. 320 (2003), 249–257 (arXiv:math/0212129).
- **E6 (F6, optional), shorter arguments.** Lemma 4.1: apply the Cauchy–Schwarz inequality |f|² ≤ JΣ_j|g_j|² on 𝕋 ∖ E′. Proposition 3(a), (c): g ∈ L²_Γ with Γ ⊂ Jℤ has
  period 1/J.

The text proposed in Section 11 was not used. The sheet prints the proof of `blind_reconstruction_A.md`, which needs neither Nazarov's Corollary 3.5′ nor the lemmas of
`paper/zygmund-union`; the proof of this file is mentioned there as the second proof, with the better bound.
