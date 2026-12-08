# Blind reconstruction (level 1) — wat-conjecture, claims W1–W4

STATUS (2026-12-08 02:15 UTC, blind reconstructor, level 1; IN PROGRESS — §§0–3 written, §§4–9 being written).
Read: `ROLES.md`, `blind_statements.md`, `NOTE.md` §§1–5, published literature (statements of classical theorems only).
Not read: `constructor_A.md`, `code_A/`, NOTE §6, any audit file.

Working verdicts (provisional until the final pass): W1 VALID, W2 VALID, W3 VALID, W4 VALID WITH FIXES (wording only).

---

## 0. Conventions and measurability

- 𝔻 open unit disc, 𝕋 = ∂𝔻, m normalized arc length. D(a, r) is the open Euclidean disc. For ζ ∈ 𝕋 and α > 1, the Stolz angle is
  Γ_α(ζ) = {z ∈ 𝔻 : |z − ζ| < α(1 − |z|)}. "f has nontangential (= angular) limit L at ζ" means f(z) → L as z → ζ inside Γ_α(ζ), for every α > 1.
- P_w(ξ) = (1 − |w|²)/|ξ − w|² (w ∈ 𝔻, ξ ∈ 𝕋), P_w(B) = ∫_B P_w dm. Always P_w ≤ (1 + |w|)/(1 − |w|).
- φ: 𝔻 → 𝔻 holomorphic. The radial limit φ(ζ) = lim_{r→1} φ(rζ) exists on a Borel set R_φ of full measure (Fatou, §1(F)); φ is Borel on R_φ
  (pointwise limit of ζ ↦ φ((1 − 1/n)ζ)). R_φ is Borel because, φ(rζ) being continuous in r, the Cauchy criterion can be tested on rational r.
- E = {ζ ∈ R_φ : |φ(ζ)| = 1} (Borel), ψ(ζ) = ζ̄ φ(ζ) on E (Borel map E → 𝕋), λ_k(A) = ∫_{E ∩ ψ^{−1}(A)} ζ^k dm(ζ) for Borel A ⊂ 𝕋.
  λ_0 ≥ 0 and |λ_k| ≤ λ_0 (because |ζ^k| = 1). Fourier convention λ̂(j) = ∫ w̄^j dλ(w).
- E^♮ := {ζ ∈ E : φ has a nontangential limit at ζ}. By Fatou, m(E ∖ E^♮) = 0.
- J(z) = (1 − |φ(z)|)/(1 − |z|), a continuous positive function on 𝔻. β(ζ) = liminf_{z→ζ, z∈𝔻} J(z) = sup_{δ>0} inf{J(z) : z ∈ 𝔻 ∩ D(ζ, δ)} ∈ [0, ∞],
  the UNRESTRICTED lim inf. E_fin = {ζ ∈ E : β(ζ) < ∞}, O_> = {ζ ∈ 𝕋 : β(ζ) > 1}, C := {ζ ∈ E_fin : β(ζ) = 1} (the critical set of W2).

## 1. Classical theorems used, with their exact hypotheses

**(F) Fatou's theorem.** If u is a bounded harmonic function on 𝔻, then the nontangential limit u*(ζ) exists for m-a.e. ζ ∈ 𝕋 and
u(z) = ∫ P_z u* dm for every z ∈ 𝔻. In particular a bounded holomorphic function has nontangential limits m-a.e.
(Garnett, *Bounded Analytic Functions*, Ch. I.)

**(JC) Julia–Carathéodory theorem.** (Carathéodory 1929; Cowen–MacCluer, *Composition Operators on Spaces of Analytic Functions*, 1995,
Thm 2.44; J. H. Shapiro, *Composition Operators and Classical Function Theory*, 1993, Ch. 4.) Let φ: 𝔻 → 𝔻 be holomorphic and ζ ∈ 𝕋.
The following are equivalent:
(a) liminf_{z→ζ} (1 − |φ(z)|)/(1 − |z|) = β(ζ) < ∞, where z → ζ **unrestrictedly** in 𝔻;
(b) for some η ∈ 𝕋 the difference quotient (η − φ(z))/(ζ − z) has a finite nontangential limit at ζ;
(c) φ′ has a finite nontangential limit at ζ, and φ has a nontangential limit η ∈ 𝕋 at ζ.
When they hold: β(ζ) > 0, η is the same in (b) and (c), and both nontangential limits equal ζ̄ η β(ζ).
*Used:* (a) ⟹ (c) together with the value ζ̄ηβ(ζ) of the angular limit of φ′. The hypothesis (a) is exactly β(ζ) < ∞ with the
unrestricted lim inf used in the definition of β, so no translation between radial and unrestricted lim inf is needed.
(For the record: if β(ζ) < ∞ then by (JC) the radial limit of J at ζ is β(ζ); if β(ζ) = ∞ the radial lim inf is ≥ β(ζ) = ∞.
So the radial lim inf of J equals β everywhere — but nothing below depends on this.)

**(LP) Lusin–Privalov uniqueness theorem.** (Lusin–Privalov, Ann. Sci. ÉNS 42 (1925) 143–191; Privalov, *Randeigenschaften analytischer
Funktionen*, 1956; Collingwood–Lohwater, *The Theory of Cluster Sets*, 1966.) Let f be meromorphic in 𝔻 and let A ⊂ 𝕋 be Lebesgue
measurable with m(A) > 0. If f has angular (nontangential) limit 0 at every point of A, then f ≡ 0. No growth or bounded-type
hypothesis is needed. The statement is FALSE with "radial" in place of "angular" (Lusin–Privalov constructed holomorphic functions with
radial limit 0 a.e.). Below it is applied only to a function holomorphic in 𝔻, at points where (JC) provides the full angular limit.

**(Lö) Löwner's lemma (subordination of harmonic measure).** (Löwner 1923; Pommerenke, *Boundary Behaviour of Conformal Maps*, 1992,
Prop. 4.15.) Let g: 𝔻 → 𝔻 be holomorphic. For Borel B ⊂ 𝕋 put g^{−1}(B) := {t ∈ 𝕋 : lim_{r→1} g(rt) exists and belongs to B}. Then
m(g^{−1}(B)) ≤ P_{g(0)}(B) ≤ ((1 + |g(0)|)/(1 − |g(0)|)) m(B).
I prove it in §1.1, because the tangential-approach issue sits exactly here.

**(Lu) Lusin's theorem.** If A ⊂ 𝕋 is measurable and f: A → ℂ is measurable, then for every ε > 0 there is a compact K ⊂ A with
m(A ∖ K) < ε and f|_K continuous.

**(Eg) Egorov's theorem.** If A ⊂ 𝕋 is measurable, f_n: A → [0, ∞] are measurable and f_n → 0 pointwise on A, then for every ε > 0 there
is a measurable A′ ⊂ A with m(A ∖ A′) < ε and sup_{A′} f_n → 0.

**(RL) Riemann–Lebesgue.** If λ = h dm with h ∈ L¹(m), then λ̂(j) → 0 as |j| → ∞.

**(Ra) Rajchman's lemma.** If μ is a complex Borel measure on 𝕋 and μ̂(n) → 0 as n → +∞, then μ̂(n) → 0 as n → −∞. Proof in §1.2.

### 1.1 Proof of (Lö), with the open-set step made explicit

The set g^{−1}(B) is Borel and t ↦ g*(t) := lim_{r→1} g(rt) is Borel where it exists (same argument as in §0).

*Step 1: B open in 𝕋.* Put u(w) = P_w(B) (w ∈ 𝔻), harmonic with 0 ≤ u ≤ 1. For ξ ∈ B we have u(w) → 1 as w → ξ **unrestrictedly** in 𝔻,
because 1 − u(w) = P_w(𝕋 ∖ B) ≤ (1 − |w|²)/dist(w, 𝕋 ∖ B)² and dist(ξ, 𝕋 ∖ B) > 0 (B is open). The function u∘g is bounded harmonic, so by
(F) u(g(0)) = ∫ (u∘g)* dm, where (u∘g)*(t) = lim_{r→1} u(g(rt)) exists a.e. If t ∈ g^{−1}(B), then g(rt) → g*(t) ∈ B along SOME path
(possibly tangential to 𝕋), and the unrestricted limit of u at points of the open set B gives (u∘g)*(t) = 1. Since (u∘g)* ≥ 0,
P_{g(0)}(B) = u(g(0)) ≥ m(g^{−1}(B)).

*Step 2: B Borel.* μ(B) := m(g^{−1}(B)) is a finite Borel measure on 𝕋 (push-forward of m restricted to the Borel set {g* ∈ 𝕋}).
For every open V ⊃ B: μ(B) ≤ μ(V) ≤ P_{g(0)}(V). Taking the infimum over V and using outer regularity of the finite Borel measure
P_{g(0)} dm on the compact metric space 𝕋 gives μ(B) ≤ P_{g(0)}(B). ∎

*Why Step 1 is needed.* For a general Borel B, u = P[1_B] has nontangential limit 1 only at a.e. point of B, while g(rt) may approach
g*(t) tangentially; so (u∘g)*(t) = 1 cannot be read off directly. Open sets give an unrestricted limit; outer regularity does the rest.

### 1.2 Proof of (Ra)

Let |μ| be the total variation and u = dμ/d|μ| (|u| = 1 |μ|-a.e.). Let V = {f ∈ L¹(|μ|) : ∫ ζ̄^n f dμ → 0 as n → +∞}. Then 1 ∈ V;
f ∈ V ⟹ ζ^j f ∈ V for every j ∈ ℤ (shift of the index); V is closed in L¹(|μ|) since |∫ ζ̄^n (f − f′) dμ| ≤ ‖f − f′‖_{L¹(|μ|)}. So V contains
all trigonometric polynomials, which are uniformly dense in C(𝕋), which is dense in L¹(|μ|). Hence V = L¹(|μ|); with f = ū we get
\widehat{|μ|}(n) → 0 as n → +∞, and as |μ| ≥ 0, \widehat{|μ|}(−n) = conj(\widehat{|μ|}(n)) → 0 too. Now repeat with
W = {f ∈ L¹(|μ|) : ∫ ζ̄^n f d|μ| → 0 as |n| → ∞} ∋ 1, which is again shift-invariant and closed, hence = L¹(|μ|); f = u gives μ̂(n) → 0
as |n| → ∞. ∎

## 2. The reduction: WAT(k) ⟺ λ_k Rajchman (including the part 𝕋 ∖ E)

Fix k ∈ ℤ and n ≥ max(0, k). The boundary function of φ^n ∈ H^∞ is (φ|_𝕋)^n a.e., so
\widehat{φ^n}(n − k) = ∫_𝕋 φ^n ζ̄^{n−k} dm = ∫_E ψ^n ζ^k dm + ∫_{𝕋∖E} φ^n ζ̄^{n−k} dm.
On 𝕋 ∖ E we have |φ| < 1 at every point of R_φ ∖ E, i.e. a.e.; the integrand has modulus |φ|^n ≤ 1 and tends to 0 a.e., so the second
integral tends to 0 by dominated convergence. The first equals ∫ w^n dλ_k(w) = λ̂_k(−n). Hence

  (R1) WAT(k) [\widehat{φ^n}(n − k) → 0] ⟺ λ̂_k(−n) → 0 as n → +∞.

Next, λ_{−k} = \bar{λ_k} (conjugate measure), so λ̂_{−k}(n) = conj(λ̂_k(−n)). Therefore
WAT(k) ⟺ λ̂_{−k}(n) → 0 (n → +∞) ⟺ [by (Ra)] λ_{−k} is Rajchman ⟺ λ_k is Rajchman.
So **for each fixed k, WAT(k) ⟺ λ_k is Rajchman**; the contribution of 𝕋 ∖ E is always o(1). (Without (Ra) one gets the elementary
statement: λ_k Rajchman ⟺ WAT(k) and WAT(−k).)

If λ_0 ≪ m then every λ_k ≪ m (|λ_k| ≤ λ_0), so every λ_k is Rajchman by (RL), and WAT(φ) and Shapiro(φ) (k = 0) hold.
Operator form: ⟨S^{*n} C_φ S^n z^α, z^β⟩ = \widehat{φ^{n+α}}(n + β) (k = α − β), and ‖S^{*n} C_φ S^n‖ ≤ ‖C_φ‖ < ∞ (Littlewood), so entrywise
convergence to 0 on monomials gives S^{*n} C_φ S^n → 0 in the weak operator topology. For a rotation φ = ωz: ψ ≡ ω on 𝕋, λ_0 = δ_ω, and
\widehat{φ^n}(n) = ω^n ↛ 0, consistent with the exclusion of rotations.

## 3. Elementary facts about β and the angular derivative

**Lemma 3.1 (β is lower semicontinuous; neighbourhoods).** Let ζ_0 ∈ 𝕋 and c < β(ζ_0). Then there is δ > 0 with J(z) > c for all
z ∈ 𝔻 ∩ D(ζ_0, δ). Consequently β is lower semicontinuous on 𝕋, the sets {β > c} are open and {β ≤ c} are closed for every real c.

*Proof.* Pick c′ ∈ (c, β(ζ_0)). Since sup_{δ>0} inf_{𝔻∩D(ζ_0,δ)} J = β(ζ_0) > c′, some δ > 0 has inf_{𝔻∩D(ζ_0,δ)} J ≥ c′ > c. For
ζ ∈ 𝕋 ∩ D(ζ_0, δ/2) we have 𝔻 ∩ D(ζ, δ/2) ⊂ 𝔻 ∩ D(ζ_0, δ), so β(ζ) ≥ c′ > c. Thus {β > c} is open for each c, i.e. β is l.s.c. ∎

**Corollary 3.2.** O_> is open in 𝕋. {β < ∞} = ⋃_n {β ≤ n} is F_σ and {β = 1} = {β ≤ 1} ∖ ⋃_n {β ≤ 1 − 1/n} is Borel. By (JC)(a)⟹(c),
φ has a nontangential (hence radial) limit of modulus 1 at every ζ with β(ζ) < ∞, so {β < ∞} ⊂ E^♮ ⊂ E and E_fin = {ζ ∈ 𝕋 : β(ζ) < ∞},
C = {ζ ∈ 𝕋 : β(ζ) = 1}. Finally E ∖ E_fin = E ∩ {β = ∞} ⊂ O_>.

**Lemma 3.3 (angular data on E_fin).** For ζ ∈ E_fin let φ′(ζ) denote the nontangential limit of φ′ at ζ given by (JC)(c). Then
(i) φ′(ζ) = ζ̄ φ(ζ) β(ζ);
(ii) g(z) := z φ′(z) − φ(z), holomorphic in 𝔻, has nontangential limit φ(ζ)(β(ζ) − 1) at ζ;
(iii) ζ ↦ φ′(ζ) is a Borel function on E_fin (it is lim_n φ′((1 − 1/n)ζ), a pointwise limit of continuous functions).
*Proof.* (i) is the value in (JC); (ii) z φ′(z) − φ(z) → ζ · ζ̄φ(ζ)β(ζ) − φ(ζ) nontangentially. ∎

Note g(z) = z² (φ(z)/z)′, so g is "the derivative of ψ = φ/z, times z²". Formally, on 𝕋 with ζ = e^{iθ} and ψ(e^{iθ}) = e^{iΘ(θ)}, the
derivative of the boundary map is Θ′ = ζψ′(ζ)/ψ(ζ) = β(ζ) − 1. The whole proof consists in making this formal identity rigorous on
E_fin (where only angular information is available) and replacing it by a harmonic-measure argument on {β > 1} (where β may be ∞).

## 4. W2 (the critical set) — VALID

**Theorem W2.** If φ is not a rotation, then m(C) = 0, where C = {ζ ∈ E_fin : β(ζ) = 1}.

*Proof.* C is Borel (Cor. 3.2). Suppose m(C) > 0. By Lemma 3.3(ii) the function g = zφ′ − φ, holomorphic in 𝔻, has nontangential
limit φ(ζ)(β(ζ) − 1) = 0 at **every** ζ ∈ C. By (LP) with A = C, g ≡ 0. Then (φ(z)/z)′ = g(z)/z² = 0 on the connected set 𝔻 ∖ {0}, so
φ(z) = cz on 𝔻 ∖ {0}, hence on 𝔻. As C ⊂ E and m(C) > 0, |c| = |φ(ζ)| = 1 for ζ ∈ C. So φ is a rotation. ∎

*Hypothesis check.* (LP) needs: f meromorphic (here holomorphic) in 𝔻; a measurable set of positive measure; the **angular** limit 0 at each
of its points. The angular limit of g comes from the angular limit of φ′, i.e. from (JC)(c) — part (b) of (JC) alone (angular limit of
the difference quotient) would not give it, but (c) is part of the theorem. No radial-limit uniqueness is used. The hypothesis "not a
rotation" is sharp: for φ = ωz, J ≡ 1, β ≡ 1, C = 𝕋.

## 5. W3 (finite angular derivative) — VALID

**Lemma 5.1 (relative differentiability of the boundary map on good compacta).** Let K ⊂ E_fin be compact such that
(i) ζ ↦ φ′(ζ) (the angular derivative of Lemma 3.3) is continuous on K, and
(ii) ε_K(h) := sup_{ζ∈K} sup{|φ′(w) − φ′(ζ)| : w ∈ Γ_3(ζ), |w − ζ| < h} → 0 as h ↓ 0.
Let ϖ_K(s) := sup{|φ′(ξ) − φ′(ξ′)| : ξ, ξ′ ∈ K, arc distance ≤ s}, which → 0 as s ↓ 0 (uniform continuity on the compact K). Then for
all ζ, ζ′ ∈ K at arc distance s ∈ (0, 1/2):

  |φ(ζ′) − φ(ζ) − φ′(ζ)(ζ′ − ζ)| ≤ s [ϖ_K(s) + 3 ε_K(2s)].

Since s ≤ (π/2)|ζ′ − ζ|, the boundary function φ|_K is differentiable relative to K, uniformly on K, with complex derivative φ′(ζ):
(φ(ζ′) − φ(ζ))/(ζ′ − ζ) → φ′(ζ) as ζ′ → ζ, ζ′ ∈ K, uniformly in ζ ∈ K. (Here φ(ζ) is the radial = nontangential limit.)

*Proof.* Write ζ = e^{ia}, ζ′ = e^{ib} with |b − a| = s, and ρ := 1 − s ∈ (1/2, 1). Split
φ(ζ′) − φ(ζ) = [φ(ζ′) − φ(ρζ′)] + [φ(ρζ′) − φ(ρζ)] − [φ(ζ) − φ(ρζ)].

*Radial pieces.* For u ∈ [ρ, 1) the point w = uζ satisfies |w − ζ| = 1 − |w| < 3(1 − |w|) and |w − ζ| ≤ s < 2s, so w ∈ Γ_3(ζ) and
|φ′(uζ) − φ′(ζ)| ≤ ε_K(2s). In particular φ′ is bounded on the segment; since φ(ζ) = lim_{R→1} φ(Rζ) and φ(Rζ) − φ(ρζ) = ∫_ρ^R φ′(uζ)ζ du,
φ(ζ) − φ(ρζ) = ∫_ρ^1 φ′(uζ) ζ du = s ζ φ′(ζ) + R_1, |R_1| ≤ s ε_K(2s).
In the same way, because ζ′ ∈ K as well, φ(ζ′) − φ(ρζ′) = s ζ′ φ′(ζ′) + R_2 with |R_2| ≤ s ε_K(2s).

*Circular piece.* For θ between a and b, w = ρe^{iθ} has 1 − |w| = s and |w − ζ| ≤ |ρe^{iθ} − ρe^{ia}| + |ρζ − ζ| ≤ ρs + s < 2s = 2(1 − |w|).
So w ∈ Γ_3(ζ), |w − ζ| < 2s and |φ′(w) − φ′(ζ)| ≤ ε_K(2s). As ∫_a^b iρe^{iθ} dθ = ρ(ζ′ − ζ),
φ(ρζ′) − φ(ρζ) = ∫_a^b φ′(ρe^{iθ}) iρe^{iθ} dθ = ρ φ′(ζ)(ζ′ − ζ) + R_3, |R_3| ≤ ρ s ε_K(2s) ≤ s ε_K(2s).

*Sum.* With s + ρ = 1 and sζ′φ′(ζ′) − sζφ′(ζ) = sζ′(φ′(ζ′) − φ′(ζ)) + sφ′(ζ)(ζ′ − ζ):
φ(ζ′) − φ(ζ) = φ′(ζ)(ζ′ − ζ) + s ζ′(φ′(ζ′) − φ′(ζ)) + (R_2 + R_3 − R_1),
and |φ′(ζ′) − φ′(ζ)| ≤ ϖ_K(s). Finally |ζ′ − ζ| = 2 sin(s/2) ≥ 2s/π. ∎

*What the lemma does.* Two boundary points ζ, ζ′ approach each other tangentially (along 𝕋), where the angular information at ζ alone
says nothing. The three-piece path only visits points of Γ_3(ζ) ∪ Γ_3(ζ′) within distance 2s of ζ or ζ′. Uniformity (Egorov) controls the
radial piece at the MOVING point ζ′, and continuity of φ′|_K (Lusin) makes the two radial terms cancel to first order. Both are needed:
without (i) the error term sζ′(φ′(ζ′) − φ′(ζ)) is only O(s), not o(s).

**Corollary 5.2.** Under the hypotheses of Lemma 5.1 put ψ′(ζ) := ζ̄²(ζφ′(ζ) − φ(ζ)) = ζ̄² φ(ζ)(β(ζ) − 1) (Lemma 3.3(i)); thus
|ψ′(ζ)| = |β(ζ) − 1|. Then (ψ(ζ′) − ψ(ζ))/(ζ′ − ζ) → ψ′(ζ) as ζ′ → ζ in K, uniformly in ζ ∈ K.

*Proof.* Since ζ̄′ − ζ̄ = −ζ̄ ζ̄′ (ζ′ − ζ), we have ψ(ζ′) − ψ(ζ) = ζ̄′(φ(ζ′) − φ(ζ)) − φ(ζ) ζ̄ ζ̄′ (ζ′ − ζ). Dividing by ζ′ − ζ and using
Lemma 5.1, the quotient is ζ̄′(φ′(ζ) − ζ̄ φ(ζ)) + o(1) uniformly; and ζ̄′ = ζ̄ + O(|ζ′ − ζ|) with sup_K |φ′| < ∞. The limit is
ζ̄(φ′(ζ) − ζ̄φ(ζ)) = ψ′(ζ). ∎

(In angular coordinates ψ(e^{iθ}) = e^{iΘ}: the relative derivative of Θ along K is β − 1. So ψ preserves orientation where β > 1 and
reverses it where β < 1, with |Θ′| = 1 − β ∈ (0, 1) there.)

**Lemma 5.3 (inverse null-set property).** Let K ⊂ 𝕋 and F: K → 𝕋. Assume that for every ζ ∈ K there are c_ζ > 0 and r_ζ > 0 with
|F(ζ′) − F(ζ)| ≥ c_ζ |ζ′ − ζ| for all ζ′ ∈ K ∩ D(ζ, r_ζ). Then m*(F^{−1}(N)) = 0 for every N ⊂ 𝕋 with m*(N) = 0 (m* = outer measure).

*Proof.* Two elementary facts: (1) a set S ⊂ 𝕋 of chordal diameter d ≤ 1 lies in a closed arc of normalized length ≤ d/4 (its angular
diameter is σ = 2 arcsin(d/2) ≤ min(πd/2, π/3); fixing x_0 ∈ S, S lies in the arc of angular length 2σ < π centred at x_0, on which the
angular coordinate is isometric for the arc distance, so S lies in a subarc of angular length σ, i.e. normalized length ≤ d/4); (2) an arc
of normalized length ℓ has chordal diameter ≤ 2πℓ.
For j, k ∈ ℕ let K_{j,k} = {ζ ∈ K : |F(ζ′) − F(ζ)| ≥ |ζ′ − ζ|/k for all ζ′ ∈ K ∩ D(ζ, 1/j)}; by hypothesis K = ⋃_{j,k} K_{j,k}. Cover 𝕋 by
finitely many closed arcs of chordal diameter < 1/j and let P be the intersection of K_{j,k} with one of them. For ζ, ζ′ ∈ P we have
|ζ′ − ζ| < 1/j and ζ ∈ K_{j,k}, so |F(ζ′) − F(ζ)| ≥ |ζ′ − ζ|/k: F|_P is injective and (F|_P)^{−1}: F(P) → P is k-Lipschitz (chordal metric).
Given η > 0, cover N by countably many open arcs I_l with Σ_l m(I_l) < η and m(I_l) < 1/(2πk) for all l (subdivide if necessary). Then
P ∩ F^{−1}(N) ⊂ ⋃_l (F|_P)^{−1}(I_l ∩ F(P)); the l-th set has chordal diameter ≤ 2πk m(I_l) < 1, hence outer measure ≤ (πk/2) m(I_l) by
(1). So m*(P ∩ F^{−1}(N)) ≤ (πk/2)η for every η > 0, i.e. = 0. F^{−1}(N) is the countable union of the sets P ∩ F^{−1}(N). ∎

**Theorem W3.** If φ is not a rotation, then ψ_*(m|_{E_fin}) ≪ m.

*Proof.* *Step 1 (good compacta: Egorov and Lusin).* For n ∈ ℕ and ζ ∈ E_fin put
ε_n(ζ) := sup{|φ′(w) − φ′(ζ)| : w ∈ Γ_3(ζ), |w − ζ| < 1/n} ∈ [0, ∞].
Measurability: let {w_i} be a countable dense subset of 𝔻 and U_i = {ζ ∈ 𝕋 : |w_i − ζ| < 3(1 − |w_i|), |w_i − ζ| < 1/n} (open in 𝕋). By
continuity of φ′ and openness of the region, ε_n(ζ) = sup_i 1_{U_i}(ζ)|φ′(w_i) − φ′(ζ)|, a countable supremum of Borel functions
(Lemma 3.3(iii)). By (JC)(c), ε_n(ζ) → 0 for EVERY ζ ∈ E_fin. By (Eg), (Lu) and inner regularity of m, for each j ∈ ℕ there is a compact
K_j ⊂ E_fin with m(E_fin ∖ K_j) < 1/j, sup_{K_j} ε_n → 0 as n → ∞, and φ′|_{K_j} continuous. As ε_K(h) is nondecreasing in h, hypothesis
(ii) of Lemma 5.1 holds for K = K_j, and (i) holds too. Put Z := E_fin ∖ ⋃_j K_j; m(Z) = 0.

*Step 2 (the non-critical part of each K_j).* Fix j and let K′ := K_j ∖ C = K_j ∩ {β ≠ 1}. For ζ ∈ K′, |ψ′(ζ)| = |β(ζ) − 1| > 0, and by
Cor. 5.2 there is r_ζ > 0 such that |ψ(ζ′) − ψ(ζ) − ψ′(ζ)(ζ′ − ζ)| ≤ ½|ψ′(ζ)||ζ′ − ζ| for ζ′ ∈ K_j ∩ D(ζ, r_ζ); hence
|ψ(ζ′) − ψ(ζ)| ≥ ½|ψ′(ζ)||ζ′ − ζ| for ζ′ ∈ K′ ∩ D(ζ, r_ζ). Lemma 5.3 with F = ψ|_{K′} gives m(K′ ∩ ψ^{−1}(N)) = 0 for every Borel N with
m(N) = 0 (the set is Borel, and its outer measure is 0).

*Step 3.* For Borel N with m(N) = 0:
E_fin ∩ ψ^{−1}(N) ⊂ C ∪ Z ∪ ⋃_j ((K_j ∖ C) ∩ ψ^{−1}(N)).
m(C) = 0 by W2 (this is the only place where "φ is not a rotation" is used), m(Z) = 0, and each set in the union is null by Step 2.
Hence ψ_*(m|_{E_fin})(N) = m(E_fin ∩ ψ^{−1}(N)) = 0. ∎

*Remarks.* (a) W3 uses neither Löwner's lemma nor W4; it covers the orientation-reversing part {β < 1} and the part 1 < β < ∞ at once.
(b) Without W2 the argument would break exactly as it should: if F is differentiable relative to K with derivative 0 at every point of
K, then m*(F(K)) = 0, so m(C) > 0 would produce a singular part of λ_0 (as for rotations, λ_0 = δ_ω).
