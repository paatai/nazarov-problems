# Blind reconstruction (level 1) — target dilation-lifting, claims C1–C5

**Status (2026-12-07, COMPLETE). Level 1 (statements only). Verdicts: C1 VALID · C2 VALID · C3 VALID, with one precision
(the last clause holds only for non-trivial extremal configurations, 0 < |A_δ| < |K|) · C4 VALID · C5 VALID.**

Reconstructor: blind reconstructor, level 1. Read: `targets/ROLES.md`, `blind_statements.md`, `NOTE.md` lines 1–103 (§§1–5) only,
`data/pdf/P051_bobkov.txt` (cited [BN], Zapiski page numbers). `data/pdf/P051.txt` does not exist in the repository. Not opened:
`constructor_A.md`, `NOTE.md` §§6–7, any audit file, `code_A/`, any other agent's work. So no comparison with the written proofs was
made (§7). Code: `code_blind/check_blind.py` (single-threaded, about 25 s; evidence only, §6).

---

## 0. Conventions and four elementary lemmas

**Core.** For a convex set C ⊂ ℝ^d, a Borel set E ⊂ C and δ ∈ (0,1) let
E_δ^C = {x ∈ E : mes(E ∩ Δ) ≥ (1−δ) mes Δ for every segment Δ = [a,b] with a, b ∈ C and x ∈ Δ}
(NOTE §2, [BN p. 54, p. 57]). Here mes is the length measure on the line carrying Δ. A degenerate segment has mes = 0 and
imposes nothing. I write E_δ when C is clear. "Supporting convex set" of a probability μ means a convex K with μ(K) = 1
([BN Lemma 3.1]: a full-dimensional κ-concave μ lives on an open convex set where it has a positive density). (K_κ) carries the
hypothesis μ(A_δ) > 0 [BN Thm 1.1, p. 55]. I read (1.3) with the same hypothesis |A_δ| > 0. With no hypothesis at all, (1.3) is
false (A = ∅).

**(L0) Endpoint reduction** [BN p. 57]. x ∈ E_δ^C ⟺ x ∈ E and mes(E ∩ [x,y]) ≥ (1−δ)|y − x| for every y ∈ C.
*Proof.* ⇒: [x,y] is an admissible segment through x. ⇐: if Δ = [a,b] ∋ x with a, b ∈ C, then [a,x] and [x,b] are admissible
(x ∈ E ⊂ C) and meet in one point, so mes(E∩Δ) = mes(E∩[a,x]) + mes(E∩[x,b]) ≥ (1−δ)(|x−a| + |b−x|) = (1−δ) mes Δ. ∎

**(L1) Parametrization.** For a ≠ b: mes(E ∩ [a,b]) = |b − a| · λ{t ∈ [0,1] : a + t(b − a) ∈ E} (λ = Lebesgue measure on
[0,1]). This is the definition of the length measure, so ratios mes(E∩Δ)/mes Δ are invariant under affine maps that are injective
on Δ. In particular cores commute with affine bijections, and the choice of norm is irrelevant.

**(L2) Monotonicity in the ambient set.** If C ⊂ C′ are convex and E ⊂ C′, then E_δ^{C′} ∩ C ⊂ (E ∩ C)_δ^C: fewer segments are
tested, and on segments inside C the sets E and E ∩ C coincide. Hence if μ(C) = 1 and (K_κ) holds for (μ, C), it holds for (μ, C′):
μ(E) = μ(E∩C) ≥ φ_κ(μ((E∩C)_δ^C)) ≥ φ_κ(μ(E_δ^{C′})), because φ_κ is increasing.

**(L3) Interior points and closure.** Let C ⊂ ℝ^N be bounded and convex with int C ≠ ∅, and E ⊂ C Borel. Then
E_δ^C ∩ int C ⊂ E_δ^{cl C}, and |E_δ^{cl C}| ≥ |E_δ^C|.
*Proof.* Let x ∈ E_δ^C ∩ int C, y ∈ cl C, y ≠ x. Then y_k := x + (1 − 1/k)(y − x) ∈ int C [Rockafellar, *Convex Analysis*,
Thm 6.1], so mes(E∩[x,y]) ≥ mes(E∩[x,y_k]) ≥ (1−δ)(1 − 1/k)|y − x|. Let k → ∞ and apply (L0) in cl C. For the measure statement,
|∂C| = 0: if 0 ∈ int C then ∂C ⊂ (1+ε) int C ∖ (1−ε) int C (Thm 6.1 again), whose volume is ((1+ε)^N − (1−ε)^N)|int C| → 0. ∎

---

## 1. C1 (cylinder liftings are exact) — **VALID**

*Claim.* P affine (in particular linear), K̃ convex, P(K̃) = K, A ⊂ K Borel, Ã = K̃ ∩ P^{−1}A. Then Ã_δ^{K̃} = K̃ ∩ P^{−1}(A_δ^K).
Surjectivity of P onto ℝⁿ is not needed.

*Proof.* Fix x̃, ỹ ∈ K̃ and put ℓ(t) = x̃ + t(ỹ − x̃). Then ℓ(t) ∈ K̃ for t ∈ [0,1], and P ℓ(t) = Px̃ + t(Pỹ − Px̃). Hence
T := {t ∈ [0,1] : ℓ(t) ∈ Ã} = {t ∈ [0,1] : Px̃ + t(Pỹ − Px̃) ∈ A}. (∗)

(⊇) Let x̃ ∈ K̃ with Px̃ ∈ A_δ. Since A_δ ⊂ A, x̃ ∈ Ã. Let ỹ ∈ K̃, ỹ ≠ x̃.
- If Pỹ = Px̃, then T = [0,1] by (∗), since Px̃ ∈ A. So mes(Ã ∩ [x̃,ỹ]) = |ỹ − x̃|.
- If Pỹ ≠ Px̃, then [Px̃, Pỹ] is a segment with endpoints in P(K̃) = K containing Px̃. By (L1) and (∗),
  mes(Ã∩[x̃,ỹ])/|ỹ−x̃| = λ(T) = mes(A ∩ [Px̃,Pỹ])/|Pỹ − Px̃| ≥ 1 − δ.

By (L0) in K̃, x̃ ∈ Ã_δ.

(⊂) Let x̃ ∈ Ã_δ. Then x̃ ∈ Ã, so x̃ ∈ K̃ and Px̃ ∈ A. Let y ∈ K, y ≠ Px̃. Since P(K̃) = K, pick ỹ ∈ K̃ with Pỹ = y. The segment
[x̃, ỹ] ⊂ K̃ contains x̃, so by (L1) and (∗), 1 − δ ≤ λ(T) = mes(A ∩ [Px̃, y])/|y − Px̃|. By (L0) in K, Px̃ ∈ A_δ. ∎

*Remarks.*
1. The endpoint reduction (L0) is essential for (⊂). Take K̃ = conv{(0,0),(2,0),(1,1)}, P(x,y) = x, K = [0,2] and x̃ = (1,1). Then
   Px̃ = 1 lies inside [0,2], but x̃ is an extreme point of K̃: every segment of K̃ through x̃ has x̃ as an endpoint. So no segment of
   K̃ through x̃ projects onto [0,2]. Lifting *every* segment through Px̃ is impossible, but lifting the segments with endpoint Px̃
   is always possible.
2. (⊇) uses only "P affine and P(K̃) ⊂ K". This is the inclusion (K_θ ∩ P_θ^{−1}A)_δ ⊇ K_θ ∩ P_θ^{−1}(A_δ) allowed in (Lin), so
   that inclusion is a true statement. (⊂) uses P(K̃) ⊇ K.

---

## 2. C2 (reduction across dimensions) — **VALID**

**(a)** Let ν be a log-concave probability with supporting convex set K̃, P as in C1, K = P(K̃), μ = P_#ν. Then μ is log-concave
(affine images of log-concave measures are log-concave, by Prékopa–Leindler or Borell), and μ(K) ≥ ν(K̃) = 1. For Borel A ⊂ K:
- ν(Ã) = ν(K̃ ∩ P^{−1}A) = ν(P^{−1}A) = μ(A), using ν(K̃) = 1;
- ν(Ã_δ) = ν(K̃ ∩ P^{−1}(A_δ)) = μ(A_δ), by C1.

P^{−1}(A_δ) is ν-measurable: A_δ is universally measurable [BN p. 57], so there are Borel sets B₁ ⊂ A_δ ⊂ B₂ with
μ(B₂∖B₁) = 0, and then ν(P^{−1}B₂ ∖ P^{−1}B₁) = 0. So the instance ν(Ã) ≥ ν(Ã_δ)^δ of (LC) is, number for number, the instance
μ(A) ≥ μ(A_δ)^δ of (LC) for (μ, K). Cylinder liftings neither gain nor lose. ∎

**(b)** Precise form, for each fixed N ≥ 1:
- (1.3)_N: for every convex body K ⊂ ℝ^N, Borel A ⊂ K and δ ∈ (0,1) with |A_δ^K| > 0,
  |A|^{1/N} ≥ δ|A_δ|^{1/N} + (1−δ)|K|^{1/N}.
- (K)_N: for every n ≤ N and every 1/N-concave probability μ on ℝⁿ with supporting convex set K, Borel A ⊂ K and δ ∈ (0,1) with
  μ(A_δ^K) > 0, μ(A) ≥ φ_{1/N}(μ(A_δ)).

Claim: (1.3)_N ⟺ (K)_N. The "every N" version follows. The restriction n ≤ N is harmless, since a 1/N-concave measure has
dimension at most N [BN p. 59].

*(K)_N ⇒ (1.3)_N.* The normalized volume on a convex body K ⊂ ℝ^N is 1/N-concave (Brunn–Minkowski; [BN p. 55]) with supporting
convex set K. (K)_N with n = N gives |A|/|K| ≥ (δ(|A_δ|/|K|)^{1/N} + 1 − δ)^N. Take N-th roots.

*(1.3)_N ⇒ (K)_N.* Let μ, K, A, δ be as in (K)_N.

*Step 0 (normal form).*
- By Borell [BN §3, p. 59], μ lives on an affine subspace E of dimension d where it is absolutely continuous, and d ≤ N.
- If d = 0, μ is a Dirac mass, so μ(A_δ) > 0 forces μ(A) = 1 = φ(1).
- Let d ≥ 1. K ∩ E is convex with μ(K∩E) = 1, so by (L2) it suffices to treat (μ, K∩E, A∩E).
- Transport everything to ℝ^d by an affine bijection α: ℝ^d → E. Cores commute with α by (L1), and κ-concavity is
  affine-invariant. So we may assume μ is full-dimensional on ℝ^d and 1/N-concave, with 1/N ≤ 1/d.
- By [BN Lemma 3.1], μ has a positive density p on an open convex K₀. If m := N − d ≥ 1, then (3.1) holds with
  κ_d = (1/N)/(1 − d/N) = 1/m, i.e. f := p^{1/m} is concave on K₀. If m = 0, p is constant [BN pp. 59–60].
- K₀ is bounded, since κ > 0 forces compact support [BN p. 60].
- The given supporting set satisfies K ⊇ K₀. Indeed, if x ∈ K₀ ∖ K, a supporting half-space of the convex set K at x (K is
  full-dimensional, since μ(K) = 1) misses an open half-ball around x inside K₀. That half-ball has positive μ-measure,
  contradicting μ(K) = 1.
- By (L2) again it suffices to treat (μ, K₀, A₀) with A₀ := A ∩ K₀.

*Step 1 (Borell lifting).*
- If m = 0, put K̃ = K₀ and P = id.
- If m ≥ 1, let Q = [−½, ½]^m and K̃ = {(x,y) ∈ ℝ^d × ℝ^m : x ∈ K₀, y ∈ f(x)Q}, with P(x,y) = x.
- K̃ is convex: t y₁ + (1−t) y₂ ∈ (t f(x₁) + (1−t) f(x₂)) Q ⊂ f(t x₁ + (1−t) x₂) Q, because Q is convex and contains 0, and f is
  concave.
- K̃ is bounded (f is bounded above on the bounded set K₀, via a supergradient), and int K̃ ≠ ∅ (f is continuous and positive
  on K₀).
- P(K̃) = K₀. By Fubini, the fibre over x has volume f(x)^m = p(x), so |K̃| = ∫_{K₀} p = 1 and P_# of the normalized volume
  on K̃ is μ. (For m = 0, |K̃| = |K₀| and p ≡ 1/|K₀|, so again P_# of the normalized volume is μ.)

*Step 2.* Apply (1.3)_N to the convex body K̄ = cl K̃ and the Borel set Ã = K̃ ∩ P^{−1}A₀ ⊂ K̄. Then |K̄| = |K̃| by (L3), and
|Ã| = |K̃| μ(A₀) = |K̃| μ(A). Using (L3), then C1 (⊇ suffices), then Fubini:
|Ã_δ^{K̄}| ≥ |Ã_δ^{K̃}| = |K̃ ∩ P^{−1}((A₀)_δ^{K₀})| = |K̃| μ((A₀)_δ^{K₀}) ≥ |K̃| μ(A_δ^K) > 0.
So the hypothesis of (1.3)_N holds. Dividing (1.3)_N by |K̃|^{1/N} gives μ(A)^{1/N} ≥ δ μ((A₀)_δ)^{1/N} + 1 − δ, i.e.
μ(A) ≥ φ_{1/N}(μ((A₀)_δ)) ≥ φ_{1/N}(μ(A_δ)). ∎

*Remark.* Direction ⇒ needs only C1(⊇), Borell's characterization and the closure lemma (L3). Part (a) needs both inclusions of C1.

---

## 3. C3 (Jensen barrier for (Lin)) — **VALID**, with one precision

*Formalization of (Lin)*, taken verbatim from NOTE §2, with the normalizations that are forced:
- a probability space (Θ, π);
- measurably in θ, log-concave *probability* measures ν_θ with supporting convex sets K_θ ⊂ ℝ^{N_θ}, and affine P_θ with
  P_θ(K_θ) ⊂ K;
- such that μ = ∫ μ_θ π(dθ), where μ_θ := (P_θ)_#ν_θ.

π and the ν_θ must be probabilities, because (LC) is stated for probability measures and μ(ℝⁿ) = 1. The output is
L = ∫ μ_θ(A_δ)^δ π(dθ), with A_δ computed in K. θ ↦ μ_θ(A_δ) is π-measurable, by the same universal-measurability argument as in
C2(a).

*Soundness.* Write Ã_θ := K_θ ∩ P_θ^{−1}A. By C1(⊇) (Remark 2), (Ã_θ)_δ^{K_θ} ⊇ K_θ ∩ P_θ^{−1}(A_δ). So
μ_θ(A) = ν_θ(Ã_θ) ≥ ν_θ((Ã_θ)_δ)^δ ≥ μ_θ(A_δ)^δ, and integrating gives μ(A) ≥ L.

L is also the strongest consequence of the allowed inputs. These inputs are the per-θ inequalities, the inclusions and
μ(A) = ∫ μ_θ(A) dπ, and they are all satisfied with equality by the assignment ν_θ((Ã_θ)_δ) = μ_θ(A_δ), μ_θ(A) = μ_θ(A_δ)^δ.
So identifying "derivation" with "output L" loses nothing.

*Jensen.* u ↦ u^δ is strictly concave on [0,1], so L ≤ (∫ μ_θ(A_δ) dπ)^δ = μ(A_δ)^δ. Equality holds iff μ_θ(A_δ) = μ(A_δ) for
π-a.e. θ: equality in Jensen for a strictly concave function forces an a.s. constant argument (supporting-line argument; the
endpoint cases c ∈ {0,1} are trivial since 0 ≤ μ_θ(A_δ) ≤ 1). ∎

*Strictness against φ_κ.* For κ ∈ (0,1] and u ∈ (0,1), strict concavity of log gives
log φ_κ(u) = κ^{−1} log(δ u^κ + (1−δ)·1) > κ^{−1}(δ log u^κ + 0) = δ log u.
So L ≤ u^δ < φ_κ(u) whenever 0 < μ(A_δ) < 1.

*(1.3).* Take K ⊂ ℝ^N a convex body, μ the normalized volume and κ = 1/N. Configurations with 0 < |A_δ| < |K| exist in every
dimension. For example, K = [0,1]^N and A = {x₁ ≤ a} with 1 − δ < a < 1 give A_δ = {x₁ ≤ (a − 1 + δ)/δ}, by (L0) and (L1). For
these configurations every (Lin) output is < φ_{1/N}(|A_δ|/|K|), so no (Lin) derivation yields (1.3).

At the extremal configurations of (1.3) with 0 < |A_δ| < |K|, such as the cones of [BN §6, pp. 71–72] (K = cone, A = K minus a
slab at the base, A_δ = [a/δ, c_κ) in the axial coordinate), we have L ≤ u^δ < φ_{1/N}(u) = |A|/|K|.

**Precision (needed).** The clause "at the extremal configurations of (1.3) the output is strictly smaller than |A|/|K|" is false
for the *trivial* extremal configurations |A_δ| = |K| (e.g. A = K, where A_δ = K). There (1.3) is an equality, and the trivial
(Lin) derivation (Θ a point, ν = μ, P = id; it belongs to (Lin) because μ is log-concave) outputs L = 1 = |A|/|K|. Read as an "in
particular" of the preceding sentence, i.e. restricted to 0 < μ(A_δ) < 1, the clause is correct. Extremal configurations with
|A_δ| = 0 are excluded by the hypothesis of (1.3). If they were admitted they would give L = 0 < (1−δ)^N = |A|/|K|.

### Is C3 a meaningful statement under the NOTE §2 definition of (Lin)? What exactly is excluded?

**Answer: it is true and well-posed, but its content is essentially definitional.** Under (Lin), for κ ≥ 0 it says only that no
(Lin) derivation beats applying (LC) to μ itself.

1. *Equivalent description of (Lin).* Each instance's output, μ_θ(A) ≥ μ_θ(A_δ)^δ, is exactly (LC) for the log-concave
   probability μ_θ (an affine image of ν_θ) with supporting convex set K. This is a valid instance of (LC) by (L2), since
   μ_θ(K) = 1. Conversely, that instance is the (Lin) instance with ν_θ = μ_θ, P_θ = id. So (Lin) is exactly: *decompose μ into
   log-concave probabilities μ_θ on K (any decomposition, e.g. into point masses), apply (LC) to (μ_θ, A) with the global core
   A_δ, and average.* The mixture
   representation constrains nothing, since every μ is a mixture of point masses. The κ-concavity of μ can enter only through
   the choice of decomposition, and Jensen shows that no decomposition beats the trivial one when μ is log-concave.
2. *Consequently, for κ > 0*, where μ is log-concave, the best (Lin) output is exactly μ(A_δ)^δ, attained by the trivial
   derivation. C3 then reduces to the power-mean inequality u^δ < φ_κ(u). The name "Jensen barrier" is slightly misleading: the
   loss is in (LC) itself on each component, and Jensen only shows that mixing cannot repair it.
3. *What the class excludes, precisely.*
   - (i) **Relative cores.** Only the inclusion (Ã_θ)_δ ⊇ K_θ ∩ P_θ^{−1}(A_δ) may be used. By C1 this costs nothing for
     cylinder liftings, but when P_θ(K_θ) ⊊ K (convex sub-bodies, needles, fibres) the true core is the lift of the core of A
     *relative to* P_θ(K_θ), which can be much larger. The class lists "restriction to convex sub-bodies" yet discards its only
     possible gain. Example: K = [0,1] with Lebesgue measure (κ = 1), A = [0,a], 1 − δ < a < 1. Then A_δ = [0,u], u = (a−1+δ)/δ,
     and μ(A) = a = φ₁(u), an extremal configuration. With the partition [0,a] ∪ [a,1], the true relative cores are [0,a] and ∅,
     and averaging (LC) with them gives a·1 + 0 = a, which is sharp. With the allowed inclusion it gives a^{1−δ}u^δ ≤ u^δ < a.
     A derivation of (K_κ) must eventually express relative cores through A_δ. The interval/gap arguments of [BN §4] (sparsity of
     B on gaps of A_δ, (4.6)–(4.7)) do this, by non-linear means, and are excluded here (the class (1D+) admits them).
   - (ii) **Other sets and other parameters.** (LC) may be applied only to lifts of A itself, at the same δ. Excluded are
     complements B = K ∖ A and enlargements B^δ, gaps of A_δ, iterated cores, product/tensor sets, and instances at δ′ ≠ δ.
   - (iii) **Non-linear aggregation.** The output is by definition a π-average. Excluded: the superadditivity-over-gaps step
     [BN Lemma 4.2, (4.5)], contradiction/selection arguments that use more than linear constraints, and optimization over
     auxiliary parameters. Localization in the style of [BN Lemma 3.3], but with (LC) instead of the 1D (K_κ) on the needles, only
     reproduces (LC)-strength conclusions, so excluding it costs nothing.
   - (iv) **Non-affine maps** (class (Push)) and limits of such constructions.
   - (v) **Every analytic input other than (LC)**: Brunn–Minkowski, Borell's characterization, and monotonicity of densities as
     in [BN (4.6)–(4.7)].
4. So C3 is a correct no-go for the natural naive strategy "lift/partition/mix, then apply (LC) to the trace of A". It says
   nothing about the classes (Push), (1D+), or arguments of types (i)–(iii), which is where a derivation of (1.3) from (LC), if
   one exists, would have to live. For κ < 0 (Lin) is not trivial, because μ is not log-concave, so the trivial derivation is
   unavailable; C4 and C5 are about its natural member.

---

## 4. C4 (gamma mixture lossless at the model, κ = −1/m < 0) — **VALID**

Let V(ξ) = 1 + ξ/m on K = (0,∞).
- **Model.** The tail of ν_κ is S_κ(ξ) = (1 − κξ)^{1/κ} = (1 + ξ/m)^{−m}, so its density is −S_κ′ = (1 + ξ/m)^{−(m+1)} = V^{−(m+1)},
  which is already normalized.
- **Laplace identity.** V^{−(m+1)} = Γ(m+1)^{−1} ∫₀^∞ s^m e^{−sV} ds for V > 0.
- **Components.** ν_s ∝ e^{−sV}. Since e^{−sV(ξ)} = e^{−s} e^{−(s/m)ξ}, ν_s is the exponential law with rate s/m on (0,∞). It is
  log-concave with supporting convex set (0,∞), and Z(s) = ∫₀^∞ e^{−sV} = m e^{−s}/s.
- **Mixing measure.** V^{−(m+1)} = ∫ (e^{−sV}/Z(s)) π(ds) with π(ds) = Γ(m+1)^{−1} s^m Z(s) ds = Γ(m)^{−1} s^{m−1} e^{−s} ds,
  i.e. π = Gamma(m, 1) (shape m, rate 1), of total mass 1.
- **Core.** For A = (a,∞), a > 0, in K = (0,∞): segments to the right of x lie in A. For y ∈ (0,a], the condition
  x − a ≥ (1−δ)(x − y) for all such y is equivalent to x − a ≥ (1−δ)x, i.e. x ≥ a/δ (supremum as y ↓ 0). So A_δ = [a/δ, ∞),
  as in NOTE §2 and [BN p. 72].
- **Each (LC) instance is an equality.** ν_s(A) = e^{−sa/m} and ν_s(A_δ)^δ = (e^{−sa/(mδ)})^δ = e^{−sa/m}. Here P = id, so the
  lifted-core inclusion is also an equality.
- **Mixing step is an equality.** ∫ ν_s(A_δ)^δ π(ds) = E e^{−(a/m)S} with S ~ Gamma(m,1), which equals (1 + a/m)^{−m} = ν_κ(A).
  Moreover ν_κ(A_δ) = (1 + a/(mδ))^{−m}, so φ_κ(ν_κ(A_δ)) = (δ(1 + a/(mδ)) + 1 − δ)^{−m} = (1 + a/m)^{−m}.
- **Conclusion.** The mixture output equals ν_κ(A) = φ_κ(ν_κ(A_δ)) exactly, i.e. the mixture passes through the equality case.
  Consistency with C3: here L = φ_κ(u) < u^δ strictly, as it must be, because s ↦ ν_s(A_δ) is not constant. ∎

---

## 5. C5 (Lemma M is false) — **VALID** (both sides computed exactly)

Data: m = 1 (κ = −1), V(x) = 1 + |x| on K = ℝ, δ = ½, b = −2. The hypotheses of Lemma M hold: V > 0 is convex and
∫ V^{−2} = 2 < ∞.

- **Components.** ν_s ∝ e^{−s} e^{−s|x|} is the Laplace law with rate s, and Z(s) = 2e^{−s}/s.
- **Mixing measure.** π(ds) ∝ s·Z(s) ds = 2e^{−s} ds, so π = Exp(1).
- **Check.** ∫ ν_s π(ds) has density ∫₀^∞ (s/2) e^{−s(1+|x|)} ds = ½(1+|x|)^{−2} = μ, the normalized V^{−2}.
- **G_s and G.** G_s(−2) = ν_s((−2,∞)) = 1 − ½e^{−2s}. Then G(−2) = ∫₀^∞ (1 − ½e^{−2s}) e^{−s} ds = 1 − 1/6 = **5/6**. Directly:
  μ((−2,∞)) = 1 − ½∫₂^∞ (1+x)^{−2} dx = 5/6.
- **Right side.** φ_{−1}(5/6) = (½·(6/5) + ½)^{−1} = (11/10)^{−1} = **10/11**.
- **Left side.** Substitute t = e^{−s}, then t = √2 sin θ:
  ∫₀^∞ (1 − ½e^{−2s})^{1/2} e^{−s} ds = ∫₀¹ (1 − t²/2)^{1/2} dt = √2 ∫₀^{π/4} cos²θ dθ = √2(π/8 + 1/4) = **√2(π + 2)/8**.
- **Strict inequality, with rigorous decimal bounds.** π < 3.1416 and √2 < 1.41422 give
  √2(π+2)/8 < 1.41422 · 5.1416/8 < 0.90892 < 0.90909 < 10/11. So ∫ G_s(b)^δ π(ds) = √2(π+2)/8 ≈ 0.9089138 < 10/11 ≈ 0.9090909.
  The gap is 1.7715…·10⁻⁴.

So Lemma M fails for this (V, b, δ). ∎

This is a failure of the mixing step only, not of (K_{−1}). μ ∝ (1+|x|)^{−2} is (−1)-concave (p^{κ₁} = p^{−1/2} ∝ 1 + |x| is
convex, with κ₁ = −1/2), so (K_{−1}) holds for it by [BN Thm 1.1].

---

## 6. Numerics (evidence only): `code_blind/check_blind.py`

- **C5.** sympy gives π(ds) = e^{−s} ds, G(−2) = 5/6 (both ways), φ = 10/11, and the left side exactly √2(2+π)/8. 50-digit
  quadrature of the s-integral agrees to 3·10⁻⁵¹; 10/11 − lhs = 1.77151227839547831…·10⁻⁴.
- **C4.** sympy gives ∫ e^{−sa/m} dGamma(m,1) = (m/(a+m))^m symbolically. For (m, a, δ) = (1, 0.7, 0.3), (2.5, 3, 0.8) and
  (0.4, 0.2, 0.5), φ_κ(ν_κ(A_δ)) = ν_κ(A) to 15 digits, and the Laplace identity and Z(1) = m/e hold to ≤ 2·10⁻¹⁷.
- **C1.** Triangle conv{(0,0),(2,0),(1,1)}, P(x,y) = x, A = [0,1.1] ∪ [1.3,2], δ = 0.6, exact 1D core
  [0, 0.96667] ∪ [1.43333, 2]. I tested 400 points, every 10th being the apex. Each point was tested by brute force on 40
  random segments through it inside the triangle (the point as an endpoint or interior point) and on the lifted endpoint
  segments, with the 2D Riemann sum done independently of the projection identity. Brute force and the lifted 1D core
  agreed at all 400 points.

---

## 7. Comparison with the written proofs

Not performed: the blindness rule forbids opening `constructor_A.md`, `NOTE.md` §§6–7 and the audit files. The coordinator should
check that the written proofs (i) use the endpoint reduction for C1(⊂) (Remark 1 above shows it cannot be avoided), (ii) handle
non-closed supports and lower-dimensional measures in C2(b) (Step 0 and (L3) above), and (iii) restrict the last clause of C3 to
non-trivial extremal configurations.
