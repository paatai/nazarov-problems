# Blind reconstruction (level 1) — wat-conjecture, claims W1–W4

STATUS (2026-12-08 02:15 UTC, blind reconstructor, level 1; COMPLETE). Independent reconstruction from the statements succeeded for
all four claims: W1 VALID, W2 VALID, W3 VALID, W4 VALID WITH FIXES (wording only: "locally bounded density" holds locally in the
source, ψ_*(m|_{E∩K}) ≤ C_K m for compact K ⊂ O_>, and fails locally in the target). By the proof below W1 has no counterexample.
Numerics (§9) are consistency evidence only.
Read: `ROLES.md`, `blind_statements.md`, `NOTE.md` §§1–5, published literature (statements of classical theorems only).
Not read: `constructor_A.md`, `code_A/`, NOTE §6, any audit file (`AUDIT.md`, `audit_hostile.md`, `code_audit/` exist; not opened).

## Verdict table (level 1, statements only; proofs below are my own)

| Claim | Verdict | Key idea of the reconstruction |
|---|---|---|
| W2 (critical set null) | **VALID** | Julia–Carathéodory gives at EVERY ζ ∈ E_fin the angular limit φ′(ζ) = ζ̄φ(ζ)β(ζ), so g = zφ′ − φ = z²(φ/z)′ has angular limit φ(ζ)(β(ζ) − 1). If m{β = 1} > 0, Lusin–Privalov gives g ≡ 0, so φ = cz with \|c\| = 1. |
| W3 (ψ_*(m\|_{E_fin}) ≪ m) | **VALID** | Egorov + Lusin give compacta K ⊂ E_fin (exhausting E_fin up to a null set) on which φ′ → φ′(ζ) uniformly in Stolz angles and φ′\|_K is continuous. A three-piece path (radius, circle of radius 1 − s, radius) shows ψ\|_K is differentiable RELATIVE TO K with \|derivative\| = \|β − 1\|. Off {β = 1} (null by W2) this gives inverse-Lipschitz pieces, hence the inverse null-set property. |
| W4 (part where β > 1) | **VALID WITH FIXES** (wording only) | β (unrestricted lim inf) is lower semicontinuous, so J > c > 1 on a lens G = 𝔻 ∩ D(ζ_0, δ) at each ζ_0 ∈ O_>; there \|φ(z)\| < \|z\|, so ψ = φ/z maps G into 𝔻. Löwner's lemma for ψ∘Λ (Λ: 𝔻 → G an explicit conformal map, analytic across the arc), proved with open sets + outer regularity, gives ψ_*(m\|_{E∩K}) ≤ C_K m for compact K ⊂ O_>. Fix: "locally bounded density" must mean this (local in the SOURCE); the density of ψ_*(m\|_{E∩O_>}) itself can be unbounded near points of 𝕋 (automorphism example, Remark 6.4). |
| W1 (main theorem) | **VALID** | E ⊂ E_fin ∪ (E ∩ O_>) because E ∖ E_fin ⊂ {β = ∞}; W3 + W4 give λ_0 ≪ m; \|λ_k\| ≤ λ_0; Riemann–Lebesgue; the part 𝕋 ∖ E contributes o(1) by dominated convergence; Rajchman's lemma makes WAT(k) ⟺ λ_k Rajchman. |

**Proof in brief.** β (unrestricted lim inf of J) is lower semicontinuous, so 𝕋 = {β ≤ 1} ⊔ O_> with {β ≤ 1} closed and O_> open, and
every point with β < ∞ (in particular every point of {β ≤ 1}) is a Julia–Carathéodory point. (1) On E_fin the boundary map ψ has, relative
to large compacta, derivative of modulus |β − 1| (formally Θ′ = β − 1); this is ≠ 0 off the null set {β = 1} (Lusin–Privalov), and a map
with nonzero relative derivative pulls null sets back to null sets. (2) Near each point of O_>, J > c > 1 on a whole lens, so |φ| < |z|
there and ψ = φ/z is a holomorphic self-map of the lens; Löwner's lemma bounds the push-forward by harmonic measure. Every point of E
with β = ∞ lies in O_>, so (1) and (2) cover E.

Consequence (if the audit agrees): the WAT conjecture of Nazarov–Shapiro and Shapiro's question hold for every holomorphic self-map of 𝔻
that is not a rotation. Level 1 sufficed (no lemma statements were requested). Comparison with the constructor's written proof is not
possible for me (forbidden file); the mechanisms agree with the outline in NOTE §4 (allowed reading): J–C + Lusin–Privalov on E_fin with
{β = 1} null; \|φ\| < \|z\| on a full neighbourhood where β > 1 and Löwner after a conformal map (NOTE: "polar box"; here: a lens — immaterial).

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

## 6. W4 (the part where β > 1) — VALID WITH FIXES (wording of "locally bounded density")

**Lemma 6.1 (a lens on which ψ is a self-map).** Let ζ_0 ∈ O_>. There are c > 1 and δ ∈ (0, 1/2] such that J(z) > c for all
z ∈ G := 𝔻 ∩ D(ζ_0, δ). On G: |z| > 1/2 and |φ(z)| < 1 − c(1 − |z|) < |z|; hence ψ(z) := φ(z)/z is holomorphic on G and |ψ| < 1 on G.

*Proof.* Lemma 3.1 with any c ∈ (1, β(ζ_0)) gives δ; shrink it to δ ≤ 1/2 (then |z| > 1 − δ ≥ 1/2 on G). For z ∈ G,
1 − |φ(z)| > c(1 − |z|) > 1 − |z|. ∎

This is where the UNRESTRICTED lim inf matters: it controls J on a full neighbourhood 𝔻 ∩ D(ζ_0, δ), including the tangential directions
at every boundary point of the arc 𝕋 ∩ D(ζ_0, δ). (A lower bound for J along radii, or in Stolz angles, would not give |φ| < |z| on an
open set whose boundary contains an arc.)

**Lemma 6.2 (explicit conformal map of the lens).** Let G = 𝔻 ∩ D(ζ_0, δ) with 0 < δ ≤ 1/2, L := 𝕋 ∩ D(ζ_0, δ) (open arc) and
L′ := 𝕋 ∩ \bar D(ζ_0, δ/2) (compact subarc of L). There are a biholomorphic map Λ: 𝔻 → G and an open arc J ⊂ 𝕋 such that Λ extends
holomorphically and injectively to a neighbourhood of J, Λ(J) = L and Λ′ ≠ 0 on J. Consequently:
(a) Λ|_J is a real-analytic diffeomorphism J → L; M := max_{Λ^{−1}(L′)} |Λ′| < ∞; and m(S) = ∫_{Λ^{−1}(S)} |Λ′| dm ≤ M m(Λ^{−1}(S)) for
every measurable S ⊂ L′ (normalized measure on both circles);
(b) for every t ∈ J the curve r ↦ Λ(rt) tends to Λ(t) nontangentially (it lies in Γ_2(Λ(t)) for r close to 1).

*Proof.* The circles 𝕋 and ∂D(ζ_0, δ) are distinct and meet at two points p, q, crossing transversally; G is convex, bounded by two
circular arcs with corners at p, q of interior angle α ∈ (0, π). The Möbius map M_0(z) = (z − p)/(z − q) sends both circles (they pass
through its pole q) to lines through 0 = M_0(p), each of the two open discs onto an open half-plane, so G onto an open sector
S = {θ_1 < arg w < θ_1 + α}, and L onto one boundary ray of S (without 0, ∞); points just outside 𝔻 near L go to points just outside S
across that ray. The branch w ↦ (e^{−iθ_1} w)^{π/α} is holomorphic and injective on {θ_1 − ε < arg w < θ_1 + α + ε} (ε > 0 small), maps
S onto the upper half-plane ℍ, the boundary rays onto (0, ∞) and (−∞, 0), and the points just outside S into the lower half-plane
(the image arguments lie in (−επ/α, π + επ/α), an interval of length < 2π, which gives injectivity). The Cayley map
s ↦ (s − i)/(s + i) maps ℍ onto 𝔻, ℝ ∪ {∞} onto 𝕋 and the lower half-plane outside 𝔻̄. Let h be the composite, W the M_0-preimage of
{w ≠ 0 : θ_1 − ε < arg w < θ_1 + α + ε}, and U := W ∩ D(ζ_0, δ). Then h is holomorphic and injective on W ⊃ G ∪ L, h(G) = 𝔻, U is an open
neighbourhood of L with U ∩ 𝔻 ⊂ G and U ∩ 𝕋 ⊂ L, h(U ∖ 𝔻̄) ⊂ ℂ̂ ∖ 𝔻̄, and J := h(L) is an open arc (the image of a half-line under the
Cayley map). Define Λ := h^{−1} on 𝔻 and Λ := (h|_U)^{−1} on h(U); the two agree on h(U) ∩ 𝔻 = h(U ∩ 𝔻). By injectivity Λ′ ≠ 0 on J.
(a) is the change-of-variables formula for the C¹ diffeomorphism Λ|_J.
(b) Write Λ(e^{iτ}) = e^{iΘ_Λ(τ)} near τ_0, t = e^{iτ_0}, ζ = Λ(t). Differentiating, Λ′(t)t = Θ_Λ′(τ_0) ζ with Θ_Λ′(τ_0) real and ≠ 0. By
Taylor's formula Λ(rt) = ζ − Θ_Λ′(τ_0) ζ (1 − r) + O((1 − r)²); since |Λ(rt)| < 1 for r < 1, κ := Θ_Λ′(τ_0) = |Λ′(t)| > 0. Hence
|Λ(rt) − ζ| = κ(1 − r) + O((1 − r)²) and 1 − |Λ(rt)| = κ(1 − r) + O((1 − r)²), so |Λ(rt) − ζ|/(1 − |Λ(rt)|) → 1 < 2. ∎

(Equivalently one may take any Riemann map 𝔻 → G: Carathéodory's theorem for Jordan domains plus the Schwarz reflection principle across
the analytic arc L give the same properties. The explicit map avoids citing either.)

**Lemma 6.3 (local Löwner bound).** Let ζ_0 ∈ O_>, let c, δ, G be as in Lemma 6.1 and L, L′, Λ, M as in Lemma 6.2, and g := ψ∘Λ. Then
g: 𝔻 → 𝔻 is holomorphic and, for every Borel B ⊂ 𝕋,

  m(E ∩ L′ ∩ ψ^{−1}(B)) ≤ M · (1 + |g(0)|)/(1 − |g(0)|) · m(B).

*Proof.* |g| < 1 by Lemma 6.1. Let ζ ∈ E^♮ ∩ L. A Stolz angle at ζ, truncated near ζ, lies in G (as |ζ − ζ_0| < δ), so ψ = φ/z has
nontangential limit ζ̄φ(ζ) = ψ(ζ) at ζ within G. For t := Λ^{−1}(ζ) ∈ J, Lemma 6.2(b) gives g(rt) = ψ(Λ(rt)) → ψ(ζ) as r → 1. Therefore
Λ^{−1}(E^♮ ∩ L′ ∩ ψ^{−1}(B)) ⊂ g^{−1}(B) (notation of (Lö)). By Lemma 6.2(a) and (Lö),
m(E^♮ ∩ L′ ∩ ψ^{−1}(B)) ≤ M m(g^{−1}(B)) ≤ M P_{g(0)}(B) ≤ M (1 + |g(0)|)/(1 − |g(0)|) m(B).
Finally m(E ∖ E^♮) = 0 (Fatou). ∎

*Where tangential approach and Borel sets are handled.* (1) Inside (Lö): g(rt) → g*(t) possibly tangentially, harmless for open B, and
outer regularity passes to Borel B (§1.1). (2) In Lemma 6.2(b): radial approach at t ∈ J corresponds to nontangential approach at Λ(t),
so only Fatou's nontangential limits of φ are used at points of L. (3) The values of ψ on the inner boundary arc ∂D(ζ_0, δ) ∩ 𝔻 are
irrelevant: Löwner only uses u∘g ≥ 0 there.

**Theorem W4.** For every holomorphic φ: 𝔻 → 𝔻:
(a) for every compact K ⊂ O_> there is C_K < ∞ with ψ_*(m|_{E∩K}) ≤ C_K · m (bounded density, local in the SOURCE);
(b) ψ_*(m|_{E∩O_>}) ≪ m.

*Proof.* (a) Every ζ_0 ∈ K has the open arc 𝕋 ∩ D(ζ_0, δ_{ζ_0}/2) ⊂ L′_{ζ_0} around it; finitely many of these cover K; add the bounds of
Lemma 6.3. (b) O_> is open (Cor. 3.2), hence a countable union of compact arcs K_i; if m(B) = 0 then
m(E ∩ O_> ∩ ψ^{−1}(B)) ≤ Σ_i m(E ∩ K_i ∩ ψ^{−1}(B)) = 0 by (a). ∎

No hypothesis on φ is needed: for a rotation O_> = ∅. Sanity check against the classical case: if φ(0) = 0 and φ is not a rotation, then
ψ = φ/z is a self-map of 𝔻, J_φ(z) = 1 + |z| J_ψ(z) (because 1 − |z||ψ| = (1 − |z|) + |z|(1 − |ψ|)), so β = 1 + β_ψ ≥ 1 + (1 − |ψ(0)|)/(1 + |ψ(0)|)
> 1 everywhere (Schwarz–Pick: 1 − |ψ(z)| ≥ (1 − |z|)(1 − |ψ(0)|)/(1 + |ψ(0)|)). Thus O_> = 𝕋, and one may take G = 𝔻 in Lemma 6.3 — this is
the argument of Nazarov–Shapiro Prop. 2.1.

**Remark 6.4 (the fix: what "locally bounded density" can mean).** Statement (a) is the correct content. The stronger reading — "the
density of ψ_*(m|_{E∩O_>}) is bounded near every point of 𝕋" — is FALSE. Example: φ(z) = (z − a)/(1 − az), 0 < a < 1 (not a rotation;
analytic across 𝕋 with |φ| = 1 there, so E = 𝕋 and β(ζ) = |φ′(ζ)| = (1 − a²)/|1 − aζ|²). Then O_> = {Re ζ > a}, an open arc
θ ∈ (−θ_+, θ_+), θ_+ = arccos a, with β = 1 at its endpoints. With ψ(e^{iθ}) = e^{iΘ(θ)}, Θ′(θ) = β(e^{iθ}) − 1, and
d/dθ β(e^{iθ}) = −2a(1 − a²) sin θ/(1 − 2a cos θ + a²)², which is < 0 at θ_+ (sin θ_+ = (1 − a²)^{1/2} > 0). So for θ ↑ θ_+,
Θ′(θ) = κ(θ_+ − θ) + O((θ_+ − θ)²) with κ > 0, Θ(θ_+) − Θ(θ) ≈ (κ/2)(θ_+ − θ)², and the density of ψ_*(m|_{O_>}) at e^{iΘ} is at least
1/Θ′(θ) ≈ (2κ(Θ(θ_+) − Θ))^{−1/2} → ∞ as Θ ↑ Θ(θ_+). The density is integrable (as it must be) but unbounded near ψ(e^{iθ_+}). So
"locally bounded" must be read as in (a): local in the source variable. This does not affect W1. (Numerical confirmation: §9.)

## 7. W1 (main theorem) — VALID

**Theorem W1.** If φ is not a rotation, then λ_0 = ψ_*(m|_E) ≪ m. Consequently every λ_k ≪ m, every λ_k is Rajchman, and
\widehat{φ^n}(n − k) → 0 as n → ∞ for every fixed k ∈ ℤ (WAT conjecture; k = 0 is Shapiro's question). Equivalently S^{*n}C_φS^n → 0 in the
weak operator topology.

*Proof.* E = E_fin ∪ (E ∖ E_fin) and E ∖ E_fin ⊂ E ∩ O_> (Cor. 3.2). For a Borel N with m(N) = 0,
λ_0(N) = m(E ∩ ψ^{−1}(N)) ≤ m(E_fin ∩ ψ^{−1}(N)) + m(E ∩ O_> ∩ ψ^{−1}(N)) = 0 + 0
by W3 and W4(b). The consequences are §2: |λ_k| ≤ λ_0 gives λ_k ≪ m, (RL) gives Rajchman, (R1) gives WAT(k) — the part 𝕋 ∖ E
contributes o(1) by dominated convergence — and boundedness of S^{*n}C_φS^n gives the operator statement. ∎

**Dependency graph.** W1 ⟸ W3 + W4(b) + §2. W3 ⟸ W2 + Lemmas 5.1–5.3 + (JC) + (Eg) + (Lu). W2 ⟸ (JC) + (LP). W4 ⟸ Lemma 3.1 +
Lemmas 6.1–6.3 + (Lö) + (F). "φ is not a rotation" enters only through W2. A counterexample to W1 would have to break one of these; in
particular "Cantor-staircase" constructions in which ψ collapses a set of positive measure to a null set are excluded on E_fin by
W2 + Lemma 5.3 and on O_> by Lemma 6.3.

## 8. Hostile self-check (the points flagged in the task, and others)

1. **Form of Julia–Carathéodory.** β is the unrestricted lim inf, which is exactly hypothesis (a) of (JC); the conclusion used is (c)
   (angular limit of φ′ at EVERY point of E_fin) with value ζ̄φ(ζ)β(ζ). Lemma 3.1 (lower semicontinuity, J > c on a full disc
   neighbourhood) needs the unrestricted lim inf by its very definition; a radial or nontangential lim inf would not control J
   tangentially. (They coincide anyway, by (JC), but this is not used.)
2. **Uniqueness theorem.** (LP) is applied to g = zφ′ − φ, holomorphic in 𝔻, on the Borel set C = {β = 1} where g has angular limit 0
   at every point. No bounded-type hypothesis is needed for (LP), and none is available (φ′ need not be in the Nevanlinna class).
   Radial uniqueness (false in general) is never used.
3. **From angular information to differentiability relative to a compact set.** Lemma 5.1. Without restriction to K the boundary map
   can be discontinuous at every point (inner functions with singular set 𝕋); this does not matter, since only a countable compact
   exhaustion of E_fin up to a null set is needed. Both Egorov (uniform Stolz convergence, for the moving radial piece at ζ′) and Lusin
   (continuity of φ′|_K, for the cancellation of the two radial terms) are used; I checked that dropping either leaves only an O(s) error.
4. **Löwner on a subdomain whose boundary contains an arc of 𝕋.** Lemma 6.3: transfer to 𝔻 by the explicit conformal map Λ (analytic
   across the arc, so radial approach at t ∈ J ↔ nontangential approach at Λ(t)); then (Lö) proved for open sets (unrestricted limit of
   P[1_B] at points of the open set B, so the possibly tangential approach of g(rt) to g*(t) is harmless) and extended to Borel sets by
   outer regularity of the right-hand side.
5. **Exceptional null sets.** E ∖ E^♮ (Fatou), Z = E_fin ∖ ⋃_j K_j (Egorov/Lusin exhaustion), C (W2). All null; countably many unions.
   Lemma 5.3 is proved for outer measure, so no measurability of the pieces K_{j,k} is needed.
6. **The pole of ψ at 0.** Never an issue: W2 uses g = z²ψ′ (holomorphic); W3 uses only boundary values; in W4, G ⊂ {|z| > 1/2}.
7. **Where "not a rotation" enters.** Only W2; it is sharp (rotation: C = 𝕋, λ_0 = δ_ω, \widehat{φ^n}(n) = ω^n).
8. **Covering of E.** E = E_fin ∪ (E ∩ {β = ∞}), and {β = ∞} ⊂ O_>. The set {β ≤ 1} is closed and contained in E_fin; on it only W2/W3
   are used. Points of E with 1 < β < ∞ are covered twice (harmless).
9. **Consistency with known cases.** φ(0) = 0: O_> = 𝕋 and Lemma 6.3 with G = 𝔻 is NS Prop. 2.1. |φ| < 1 a.e.: E null, trivial.
   Analytic continuation across an arc (NS Prop. 2.3, Cor. 2.4): the boundary map is real-analytic there with Θ′ = β − 1, which has
   isolated zeros unless φ is a rotation — a special case of W2/W3.
10. **Reading of W4.** "Locally bounded density" is true locally in the source (Theorem W4(a)) and false locally in the target
    (Remark 6.4, confirmed numerically in §9). The a.c. statement W4(b), which is what W1 needs, is unaffected.
11. **Things I looked for and did not find:** a positive-measure set of E on which neither (JC) nor the lens applies (impossible: a
    point outside O_> has β ≤ 1 < ∞, so it lies in E_fin); a dependence of the constants in Lemma 6.3 on ζ_0 that would spoil
    countable additivity (only finiteness per compact arc is used); a hidden use of continuity of φ on 𝕋 (none — only nontangential
    limits, (JC) at points of E_fin, and the lens where β > 1).

## 9. Numerics (evidence only; `code_blind/wat_numerics.py`, output in `code_blind/wat_numerics_output.txt`)

Method: b_n(k) := \widehat{φ^n}(n − k) = [z^{n−k}] φ^n computed by the Cauchy integral on |z| = 1 − 1/n with an N-point FFT, N ≥ 32n.
Because every Taylor coefficient of φ^n has modulus ≤ 1, the aliasing error is ≤ r^N/(1 − r^N) ≈ 6·10^{−15}, a rigorous bound that does
not depend on how irregular φ is near 𝕋; only floating-point error remains. Single-threaded, about 1 minute in total.

| map φ | {β ≤ 1} on 𝕋 | observed b_n(0), b_n(±3), n = 250 … 4000 |
|---|---|---|
| rotation e^{i}z (control) | all of 𝕋 | \|b_n(0)\| = 1.000 for all n (no decay, as it must be) |
| automorphism (z − ½)/(1 − ½z) | arc, β = 1 at 2 points | ≈ 0.2–0.7 · n^{−1/2} (two stationary points) |
| S(z) = e^{−(1+z)/(1−z)} | half circle | ≈ 0.03–0.7 · n^{−1/2} |
| singular inner, 64 random atoms, w_j = 0.2/j² | m(β < 1) ≈ 0.23 | ≈ 0.2–0.8 · n^{−1/2} |
| non-inner e^{−0.3(1+z)/(1−z)} · O, \|O\| = ½ on an arc of length 0.5 | m(β < 1) ≈ 0.60 on E | ≈ 0.1–0.6 · n^{−1/2} |
| singular inner, 64 atoms, w_j = 1/j² | empty (min β ≈ 2.05) | ≤ 6·10^{−16} (machine zero) |
| non-inner S · O, \|O\| = ½ on the left half circle | empty (β ≥ 2.16 on E, β = ∞ off E) | ≤ 4·10^{−16} (machine zero) |

Closed-form test. For S_w(z) = exp(−w(1+z)/(1−z)) = e^{−w} exp(−2wz/(1−z)) the Laguerre generating function gives exactly
[z^n] S_w^n = e^{−nw} L_n^{(−1)}(2nw) (checked against the FFT to ≈ 10^{−15}). On 𝕋, β = 2w/|1 − ζ|² ≥ w/2, so {β ≤ 1} = ∅ iff w > 2:

| w | 1.0 | 1.9 | 2.0 | 2.1 | 3.0 |
|---|---|---|---|---|---|
| \|b_n(0)\|, n = 100, 200, 400, 800 | .077, .054, .0092, .027 | .127, .071, .043, .019 | .121, .096, .076, .061 | .019, .0031, 1.2e−4, 2.4e−7 | 4.9e−20, 3.3e−38, 2.0e−74, 1.1e−146 |

The transition from power decay to exponential decay happens exactly at min β = 1 (the Plancherel–Rotach turning point 2w = 4 of the
Laguerre polynomials). At w = 2, where β = 1 only at ζ = −1, the decay is ≈ n^{−1/3} (ratio 0.794 ≈ 2^{−1/3} per doubling): slower,
but still → 0, as W1 predicts for a non-rotation.

**Remark 9.1 (proved; explains the machine zeros).** If β > 1 at every point of 𝕋, then |b_n(k)| ≤ r^k q^n for some r < 1, q < 1 and all
n ≥ max(0, k). *Proof:* by Lemma 3.1 and compactness of 𝕋 there are c > 1 and r_0 < 1 with J > c on {r_0 < |z| < 1}. Fix r ∈ (r_0, 1).
By Cauchy's formula on |z| = r, b_n(k) = [z^{n−k}]φ^n = ∫ φ(rζ)^n (rζ)^{−(n−k)} dm(ζ) = r^k ∫ ψ(rζ)^n ζ^k dm(ζ), and
|ψ(rζ)| ≤ (1 − c(1 − r))/r =: q < 1 because c > 1. ∎ (For φ(0) = 0 this recovers exponential decay; NS Prop. 2.1 gives b_n(0) = φ′(0)^n.)

Density check for Remark 6.4 (automorphism, a = ½, κ = −β′(θ_+) = 2/√3): the average density of ψ_*(m|_{O_>}) over the window
(Θ_+ − ε, Θ_+) times √ε equals 1.177, 1.268, 1.301, 1.311 for ε = 10^{−1}, …, 10^{−4}, converging to the predicted 2/√(2κ) ≈ 1.316.
So the density blows up like (Θ_+ − Θ)^{−1/2}.

What the numerics do NOT show: they cannot test the infinite-singularity cases on which the proof is really new (any finite truncation
is analytic off finitely many points); they are consistency checks of the mechanism (β − 1 as the derivative of the boundary map,
critical set {β = 1}, exponential decay when O_> = 𝕋), not evidence for the measure-theoretic steps.

## 10. Comparison with the written proof

At level 1 I may not read `constructor_A.md`, so a line-by-line comparison is for the coordinator/auditor. From NOTE §4 (allowed), the
constructor's mechanisms are the same as mine: J–C + Lusin–Privalov on E_fin with the critical set {β = 1} null; on {β > 1}, |φ(z)| < |z|
on a full neighbourhood ("polar box"), ψ = φ/z a self-map there, and Löwner after a Riemann map. Differences that a comparison should
check in the written proof: (i) that the passage from angular limits to differentiability relative to a set uses BOTH uniform Stolz
convergence and continuity of φ′ on the compact set (Lemma 5.1); (ii) that Löwner is proved first for open target sets (§1.1); (iii) that
the box/lens neighbourhood comes from the unrestricted lim inf (Lemma 3.1); (iv) the wording of "locally bounded density" (Remark 6.4).
