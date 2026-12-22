Curated by Paata Ivanisvili

# constructor_A — N139: U(𝕋) is large with respect to every Bessel system with ∫|ψ_j| ≥ β

Problem: N139 (source: F. L. Nazarov, The Bang solution of the coefficient problem, 1997, Part 3 "How about U(𝕋)?" and Part 5). Times (PT, Tuesday 22 December 2026): started 22:05 on Monday, proof found about 23:50, written from 00:15.

**STATUS: PROVED (full affirmative answer to the question of the sheet).** For every finite or countable system of real functions ψ_j ∈ L²(𝕋) with
‖Σc_jψ_j‖_2 ≤ (Σc_j²)^{1/2} and ∫|ψ_j| ≥ β > 0, and for all a_j ≥ 0 with Σa_j² ≤ 1, there is a real F ∈ U(𝕋) with |(F,ψ_j)| ≥ a_j for all j and ‖F‖_U ≤ C_0β^{−3}log(2/β), C_0 absolute.
Infinite systems are treated directly, and F has a uniformly convergent Fourier series (not only bounded partial sums). The only deep input is Kislyakov's correction theorem (1995).
Not claimed: the best power of β; anything about general Banach spaces with Nazarov's dual condition (N141), about N142, or about closed subspaces such as H².

---------------------------------------------------------------------------------------------------------------------------

## 1. Claims (self-contained)

**Notation.** 𝕋 is the unit circle with normalized Lebesgue measure m, f̂(n) = ∫ f z^{−n} dm, S_{k,l}f = Σ_{n=k}^{l} f̂(n)z^n (k ≤ l), ‖f‖_U = sup_{k≤l}‖S_{k,l}f‖_∞, U^∞ = {f ∈ L²(𝕋): ‖f‖_U < ∞},
U = U(𝕋) = closure of the trigonometric polynomials in ‖·‖_U (functions with uniformly convergent Fourier series). (T,μ) is a probability space, L² = L²(T,μ) (real functions), (F,ψ) = ∫Fψ dμ.
{ψ_j}_{j∈J} is a finite or countable system of real functions in L². Hypotheses:

(B) ‖Σ_jc_jψ_j‖_2 ≤ (Σ_jc_j²)^{1/2} for all finitely supported real (c_j);  (N_β) ∫|ψ_j|dμ ≥ β for all j, 0 < β ≤ 1.

> **Theorem 1.** There is an absolute constant C_0 such that for T = 𝕋, every system with (B) and (N_β), and all a_j ≥ 0 with Σa_j² ≤ 1 there is a real F ∈ U(𝕋) with |(F,ψ_j)| ≥ a_j for all j ∈ J and
> ‖F‖_U ≤ C_0β^{−3}log(2/β). In particular U(𝕋) is large with respect to {ψ_j}.
>
> **Corollary.** For a system with (B) on 𝕋: U(𝕋) is large with respect to {ψ_j} if and only if inf_j∫|ψ_j|dm > 0.
>
> **Theorem 2.** For β ∈ (0,1] and θ ∈ (0,1) there is C(β,θ) with the following property. Let X be a real Banach space, X ⊂ L² a linear subspace, ‖f‖_2 ≤ ‖f‖_X on X. Suppose that, for some A ≥ 1,
> (A_θ) for all real f with ‖f‖_∞ ≤ 1 and δ ∈ (0,1/2] there is g ∈ X with ‖f − g‖_2 ≤ δ and ‖g‖_X ≤ Aδ^{−θ}.
> Then for every system with (B) and (N_β) and all a_j ≥ 0 with Σa_j² ≤ 1 there is F ∈ X with |(F,ψ_j)| ≥ a_j for all j ∈ J and ‖F‖_X ≤ C(β,θ)A.
>
> **Complex version.** The same for complex-valued ψ_j, F, f, g and complex X ⊂ L²(T,μ;ℂ), if (B) holds for all finitely supported complex (c_j) (with |c_j|²); (F,ψ) = ∫Fψ dμ without conjugation.

## 2. Claim ledger

| # | Claim | Tag |
|---|---|---|
| L1 | Dual form of (B); L(F) = Σa_j\|(F,ψ_j)\| is 1-Lipschitz on L² and weakly continuous on bounded sets | [proved] |
| L2 | U(𝕋) is a Banach space with ‖f‖_2 ≤ ‖f‖_U; bounded functions are approximated by functions of U at the cost C_K log(1/δ) | [proved from Ki95, Theorem 4] |
| L3 | Maximum lemma: at a maximum point of L − (quadratic penalty) on a set {\|F − H\| ≤ w} all coefficients with a_j ≤ βρ/8 are at least a_j | [proved] |
| T2 | Theorem 2 | [proved] |
| T1 | Theorem 1 | [proved, using Ki95, Theorem 4] |
| C | Corollary | [proved] |
| Cx | Complex version | [proved, §7] |
| S | Numerical simulation of the scheme (`code_A/check_scheme.py`) | [numerical], sanity check only, not used |

---------------------------------------------------------------------------------------------------------------------------

## 3. Preliminaries

**Lemma 1.** Assume (B), and let a_j ≥ 0, Σ_ja_j² ≤ 1.
(a) Σ_j(h,ψ_j)² ≤ ‖h‖_2² for every h ∈ L²; in particular ‖ψ_j‖_2 ≤ 1.
(b) L(F) := Σ_ja_j|(F,ψ_j)| is finite, |L(F) − L(F')| ≤ ‖F − F'‖_2 for F, F' ∈ L², L(F) ≤ ‖F‖_2, and L is weakly continuous on bounded subsets of L².

*Proof.* (a) Let J' ⊂ J be finite and c_j = (h,ψ_j) for j ∈ J'. Then Σ_{J'}c_j² = (h, Σ_{J'}c_jψ_j) ≤ ‖h‖_2(Σ_{J'}c_j²)^{1/2} by (B), so Σ_{J'}c_j² ≤ ‖h‖_2². Take the supremum over J'. Taking c = e_j in (B) gives ‖ψ_j‖_2 ≤ 1.
(b) By the triangle inequality, Cauchy–Schwarz and (a), |L(F) − L(F')| ≤ Σa_j|(F − F',ψ_j)| ≤ (Σa_j²)^{1/2}‖F − F'‖_2 ≤ ‖F − F'‖_2; F' = 0 gives L(F) ≤ ‖F‖_2. For finite J' ⊂ J the function
L_{J'}(F) = Σ_{J'}a_j|(F,ψ_j)| is weakly continuous, and 0 ≤ L − L_{J'} ≤ (Σ_{j∉J'}a_j²)^{1/2}‖F‖_2, which tends to 0 uniformly on bounded sets as J' increases to J. A uniform limit of weakly continuous functions on a bounded set is weakly
continuous on it. ∎

**Lemma 2.** (a) ‖f‖_2 ≤ ‖f‖_∞ ≤ ‖f‖_U for f ∈ U^∞, and (U(𝕋),‖·‖_U) is a Banach space. The real functions in U(𝕋) form a real Banach space X_U.
(b) There is an absolute constant C_K ≥ 1 such that for every real f with ‖f‖_∞ ≤ 1 and every δ ∈ (0,1/2] there is a real g ∈ U(𝕋) with ‖f − g‖_2 ≤ δ and ‖g‖_U ≤ C_K log(1/δ). For complex f the same holds with complex g.

*Proof.* (a) S_{−n,n}f → f in L², hence a.e. along a subsequence, and |S_{−n,n}f| ≤ ‖f‖_U; so |f| ≤ ‖f‖_U a.e. Let (f_p) ⊂ U be a Cauchy sequence in ‖·‖_U. It is Cauchy in L²; let f be its L²-limit. For fixed k ≤ l the operator S_{k,l} is bounded from L²
to L^∞, so ‖S_{k,l}(f_p − f)‖_∞ = lim_q‖S_{k,l}(f_p − f_q)‖_∞ ≤ limsup_q‖f_p − f_q‖_U. The right side does not depend on k, l and tends to 0 as p → ∞. So ‖f_p − f‖_U → 0, and f ∈ U because U is by definition closed under such limits. The last sentence holds since
real-valuedness is preserved under L²-convergence.
(b) Published theorem [Ki95, §2.5, Theorem 4; p. 183]: *for every F ∈ L^∞(𝕋) with ‖F‖_∞ ≤ 1 and every 0 < ε ≤ 1 there is G ∈ U^∞ with |G| + |F − G| = |F|, m{F ≠ G} ≤ ε‖F‖_1, ‖G‖_{U^∞} ≤ C(1 + log ε^{−1})*; the norm of U^∞ in [Ki95, §2.5] is
sup{|Σ_{k≤n≤l}f̂(n)ζ^n| : ζ ∈ 𝕋, k ≤ l}, which is ‖·‖_U. Apply it to F = f with ε = δ²/4. Since |f − G| ≤ |f| ≤ 1 and f = G outside a set of measure ≤ ε, ‖f − G‖_2 ≤ δ/2. For 0 < r < 1 let G_r = P_r∗G, Ĝ_r(n) = r^{|n|}Ĝ(n). The Fourier series of G_r converges absolutely, so
G_r ∈ U; S_{k,l}G_r = P_r∗S_{k,l}G and P_r ≥ 0, ∫P_r = 1 give ‖G_r‖_U ≤ ‖G‖_U; and ‖G_r − G‖_2 → 0 as r → 1. Choose r with ‖G_r − G‖_2 ≤ δ/2 and put g = G_r. Then ‖f − g‖_2 ≤ δ and ‖g‖_U ≤ C(1 + log(4/δ²)) ≤ C_K log(1/δ), because log(1/δ) ≥ log 2.
If f is real, replace g by Re g: |f − Re g| ≤ |f − g|, and S_{k,l}(ḡ) is the complex conjugate of S_{−l,−k}g, so ‖ḡ‖_U = ‖g‖_U and ‖Re g‖_U ≤ ‖g‖_U; conjugation preserves trigonometric polynomials, hence Re g ∈ U. ∎
(This is the form of the theorem quoted in [N97, Part 3].)

**Lemma 3 (maximum lemma).** Assume (B), (N_β), a_j ≥ 0, Σ_ja_j² ≤ 1. Let i ≥ 1, let H, G_0, …, G_{i−1} ∈ L², κ_1, …, κ_i ≥ 0 with Σ_lκ_l ≤ β²/16, let ρ > 0, and let w: T → [0,ρ] be measurable. Put
C = {F ∈ L² : |F − H| ≤ w a.e.},  𝓛(F) = L(F) − Σ_{l=1}^{i}κ_l‖F − G_{l−1}‖_2².
(a) 𝓛 attains its maximum on C.
(b) Let F_* be a maximum point of 𝓛 on C, and let 𝒜 = {x : w(x) = ρ, |F_*(x) − H(x)| ≤ ρ/2}. If μ(T∖𝒜) ≤ β²/4, then |(F_*,ψ_j)| ≥ a_j for every j ∈ J with a_j ≤ βρ/8.

*Proof.* (a) C contains H, is convex, closed and bounded in L², hence weakly compact. By Lemma 1(b), L is weakly continuous on C; F ↦ ‖F − G_{l−1}‖_2² is weakly lower semicontinuous. So 𝓛 is weakly upper semicontinuous on a nonempty weakly compact set and attains its maximum.
(b) If a_j = 0 there is nothing to prove. Let 0 < a_j ≤ βρ/8, s = 4a_j/β ≤ ρ/2, and τ = 1_𝒜 sgn ψ_j (sgn 0 = 0). On 𝒜, |F_* ± sτ − H| ≤ ρ/2 + s ≤ ρ = w; outside 𝒜, F_* ± sτ = F_*. So F_* ± sτ ∈ C, and by maximality
 0 ≥ 𝓛(F_* + sτ) + 𝓛(F_* − sτ) − 2𝓛(F_*).   (3.1)
By the parallelogram law ‖F_* + sτ − G‖² + ‖F_* − sτ − G‖² − 2‖F_* − G‖² = 2s²‖τ‖_2² ≤ 2s² for every G, so the penalty terms contribute at least −2s²Σ_lκ_l ≥ −s²β²/8 to the right side of (3.1).
For real numbers |y + x| + |y − x| − 2|y| = 2(|x| − |y|)_+ ≥ 0. So every term of L contributes a nonnegative amount (the three series converge, Lemma 1(b)), and the term with index j contributes at least 2a_j(s|(τ,ψ_j)| − |(F_*,ψ_j)|).
Here (τ,ψ_j) = ∫_𝒜|ψ_j|dμ ≥ β − ∫_{T∖𝒜}|ψ_j|dμ ≥ β − μ(T∖𝒜)^{1/2}‖ψ_j‖_2 ≥ β/2. Inserting all this in (3.1),
 2a_j(sβ/2 − |(F_*,ψ_j)|) ≤ s²β²/8.
With s = 4a_j/β this reads 2a_j(2a_j − |(F_*,ψ_j)|) ≤ 2a_j², that is |(F_*,ψ_j)| ≥ a_j. ∎

*Remark.* 𝓛 is not concave, and F_* is not unique in general; only maximality is used. No signs are chosen in advance: they are the signs of (F_*,ψ_j).

---------------------------------------------------------------------------------------------------------------------------

## 4. The construction (proof of Theorem 2)

**Idea.** Lemma 3 with one constraint |F| ≤ ρ_1 gives a bounded solution F_1. Replace it by G_1 ∈ X, very close to F_1 in L². The coefficients with very small a_j may be spoiled, but G_1 is still an *almost maximum point*. Now maximize the same functional minus a small
multiple of ‖F − G_1‖², in the small box |F − G_1| ≤ ρ_2 = ρ_1/2. Since G_1 is almost maximal, the new maximum point F_2 is L²-close to G_1 — so close that the box is not felt on most of T — and Lemma 3 says that *all* small coefficients are good again. Only the bounded function F_2 − G_1
of height ρ_2 has to be returned to X. Iterating, one pays ρ_i ≈ 2^{−i} times the cost of an approximation with relative error ≈ 2^{−i}i^{−4}; for U(𝕋) this is ≈ i2^{−i}. (An iteration of penalties as in the variational principles of Ekeland and of Borwein and Preiss.)

**Constants** (i = 1, 2, …), depending only on β:
κ_i = β²/(32i²),  η_i = β/(100i),  ρ_1 = 3200/β³,  ρ_i = 2^{1−i}ρ_1,  M = 1 + β²ρ_1/8 = 1 + 400/β,  δ_i = κ_{i+1}η_{i+1}²ρ_{i+1}²/(2M).
They satisfy:
(4.1) Σ_iκ_i = β²π²/192 < β²/16;  κ_1η_1ρ_1 = (β²/32)(β/100)(3200/β³) = 1.
(4.2) δ_i/ρ_i = κ_{i+1}η_{i+1}²ρ_i/(8M) ≤ κ_{i+1}η_{i+1}²ρ_1/(β²ρ_1) = η_{i+1}²/(32(i+1)²) ≤ η_i/100. In particular δ_i ≤ ρ_i/2.
(4.3) ρ_i/δ_i ≤ 320800·β^{−2}·2^{i−1}(i+1)⁴, because M ≤ 401/β.
(4.4) 16Σ_iη_i² = 16(β²/10⁴)(π²/6) < β²/4.

**Objects.** Let G_0 = 0 and let w_1 be the constant function ρ_1. Suppose that i ≥ 1 and that G_0, …, G_{i−1} ∈ X and a measurable w_i: T → [0,ρ_i] are given. Let
 C_i = {F ∈ L² : |F − G_{i−1}| ≤ w_i a.e.},  𝓛_i(F) = L(F) − Σ_{l=1}^{i}κ_l‖F − G_{l−1}‖_2²,
let F_i be a maximum point of 𝓛_i on C_i (Lemma 3(a)), and f_i = F_i − G_{i−1}, so that |f_i| ≤ w_i ≤ ρ_i. By (A_θ), applied to f_i/ρ_i and δ_i/ρ_i ∈ (0,1/2], there is f_i' ∈ X with
 ‖f_i − f_i'‖_2 ≤ δ_i,  ‖f_i'‖_X ≤ Aρ_i(ρ_i/δ_i)^θ.   (4.5)
Put G_i = G_{i−1} + f_i' ∈ X and w_{i+1} = min(ρ_{i+1}, (w_i − |f_i'|)_+). This defines all objects for all i.

**Step 1.** *‖f_i‖_2 ≤ η_iρ_i for every i ≥ 1.*

i = 1: 0 ∈ C_1 and 𝓛_1(0) = 0, so 0 ≤ 𝓛_1(F_1) = L(F_1) − κ_1‖F_1‖_2² ≤ ‖F_1‖_2 − κ_1‖F_1‖_2². Hence ‖f_1‖_2 = ‖F_1‖_2 ≤ 1/κ_1 = η_1ρ_1.

Let i ≥ 1 and suppose that ‖f_l‖_2 ≤ η_lρ_l for all l ≤ i. We prove it for i + 1.
(α) *Sizes.* By (4.5) and (4.2), ‖f_l'‖_2 ≤ η_lρ_l + δ_l ≤ 2η_lρ_l for l ≤ i. Hence ‖G_b − G_a‖_2 ≤ Σ_{l≤i}2η_lρ_l ≤ 4η_1ρ_1 ≤ ρ_1/25 for 0 ≤ a ≤ b ≤ i. Let 𝒦 be the set of all F ∈ L² with ‖F − G_{l−1}‖_2 ≤ ρ_1 for l = 1, …, i. Then
F_i ∈ 𝒦 (as F_i − G_{l−1} = f_i + (G_{i−1} − G_{l−1})), G_i ∈ 𝒦, and every F with |F − G_i| ≤ ρ_{i+1} + d, ‖d‖_2 ≤ δ_i, belongs to 𝒦, since ρ_{i+1} + δ_i + ρ_1/25 ≤ ρ_1/2 + ρ_1/100 + ρ_1/25 < ρ_1. For F, F' ∈ 𝒦, by Lemma 1(b) and
|‖u‖² − ‖v‖²| ≤ ‖u − v‖(‖u‖ + ‖v‖),
 |𝓛_i(F) − 𝓛_i(F')| ≤ ‖F − F'‖_2(1 + 2ρ_1Σ_lκ_l) ≤ M‖F − F'‖_2.   (4.6)
(β) *G_i is almost maximal.* Since F_i − G_i = f_i − f_i', (4.6) gives 𝓛_i(G_i) ≥ 𝓛_i(F_i) − Mδ_i.
(γ) *The new box is almost contained in the old one:* 𝓛_i(F) ≤ 𝓛_i(F_i) + Mδ_i for every F ∈ C_{i+1}. Let F ∈ C_{i+1}, and let F^♭(x) be the point of the interval [G_{i−1}(x) − w_i(x), G_{i−1}(x) + w_i(x)] closest to F(x). Then F^♭ is measurable, F^♭ ∈ C_i, and
|F − F^♭| = (|F − G_{i−1}| − w_i)_+ ≤ (w_{i+1} + |f_i'| − w_i)_+. At points where |f_i'| ≤ w_i we have w_{i+1} ≤ w_i − |f_i'|, and the right side is 0. At points where |f_i'| > w_i we have w_{i+1} = 0, and the right side is |f_i'| − w_i ≤ |f_i'| − |f_i| ≤ |f_i − f_i'|. So
|F − F^♭| ≤ |f_i − f_i'| a.e. and ‖F − F^♭‖_2 ≤ δ_i. By (α), F ∈ 𝒦 and F^♭ ∈ 𝒦 (|F^♭ − G_i| ≤ ρ_{i+1} + |f_i − f_i'|). By (4.6) and the maximality of F_i on C_i, 𝓛_i(F) ≤ 𝓛_i(F^♭) + Mδ_i ≤ 𝓛_i(F_i) + Mδ_i.
(δ) *Conclusion.* G_i ∈ C_{i+1}, and 𝓛_{i+1}(G_i) = 𝓛_i(G_i), because the new penalty vanishes at G_i. So 𝓛_{i+1}(F_{i+1}) ≥ 𝓛_{i+1}(G_i) = 𝓛_i(G_i), and by (β) and (γ)
 κ_{i+1}‖f_{i+1}‖_2² = 𝓛_i(F_{i+1}) − 𝓛_{i+1}(F_{i+1}) ≤ 𝓛_i(F_i) + Mδ_i − 𝓛_i(G_i) ≤ 2Mδ_i = κ_{i+1}η_{i+1}²ρ_{i+1}².
Hence ‖f_{i+1}‖_2 ≤ η_{i+1}ρ_{i+1}. □

From now on ‖f_i‖_2 ≤ η_iρ_i and ‖f_i'‖_2 ≤ 2η_iρ_i for all i.

**Step 2.** *Let 𝒜_i = {x : w_i(x) = ρ_i, |f_i(x)| ≤ ρ_i/2}. Then μ(T∖𝒜_i) ≤ β²/4.*
If w_l(x) = ρ_l and |f_l'(x)| ≤ ρ_l/2, then w_l(x) − |f_l'(x)| ≥ ρ_l/2 = ρ_{l+1}, so w_{l+1}(x) = ρ_{l+1}. As w_1 = ρ_1, the set {w_i ≠ ρ_i} is contained in ∪_{l<i}{|f_l'| > ρ_l/2}. By Chebyshev's inequality its measure is at most Σ_{l<i}4‖f_l'‖_2²/ρ_l² ≤ 16Σ_{l<i}η_l², and
μ{|f_i| > ρ_i/2} ≤ 4η_i². Now use (4.4). □

**Step 3.** *|(F_i,ψ_j)| ≥ a_j for every i ≥ 1 and every j with a_j ≤ βρ_i/8.*
This is Lemma 3(b) with H = G_{i−1}, w = w_i, ρ = ρ_i; its hypotheses hold by (4.1) and Step 2. □

**Step 4 (the limit).** By (4.5) and (4.3),
 Σ_i‖f_i'‖_X ≤ A Σ_iρ_i(ρ_i/δ_i)^θ ≤ Aρ_1Σ_i2^{1−i}(320800·β^{−2}2^{i−1}(i+1)⁴)^θ =: ½C(β,θ)A < ∞,
because θ < 1. X is complete, so G_i = f_1' + … + f_i' converges in X to some F ∈ X, ‖F‖_X ≤ ½C(β,θ)A, and also in L², as ‖·‖_2 ≤ ‖·‖_X.
Let j ∈ J, a_j > 0. Since a_j ≤ 1 ≤ 400/β² = βρ_1/8 and ρ_i → 0, there is a largest index i with a_j ≤ βρ_i/8. For it, a_j > βρ_{i+1}/8 = βρ_i/16. By Step 3, |(F_i,ψ_j)| ≥ a_j. Moreover F − F_i = (f_i' − f_i) + Σ_{l>i}f_l', so by (4.2) and Σ_{l>i}ρ_l = ρ_i
 ‖F − F_i‖_2 ≤ δ_i + Σ_{l>i}2η_lρ_l ≤ η_iρ_i/100 + 2η_{i+1}ρ_i ≤ βρ_i/10⁴ + βρ_i/100 < βρ_i/50 < a_j/2,
where η_i ≤ β/100 and η_{i+1} ≤ β/200 were used, and 16/50 < 1/2. As ‖ψ_j‖_2 ≤ 1, |(F,ψ_j)| ≥ a_j − a_j/2 = a_j/2. For a_j = 0 this is trivial. So 2F ∈ X satisfies |(2F,ψ_j)| ≥ a_j for all j ∈ J and ‖2F‖_X ≤ C(β,θ)A. ∎ (Theorem 2)

*Order of the choices.* β is given; κ_i, η_i, ρ_i, M, δ_i are fixed explicitly in advance and depend only on β; then the objects F_i, f_i', G_i, w_{i+1} are chosen one after the other. A and θ enter only in (4.5) and in the sum in Step 4.

---------------------------------------------------------------------------------------------------------------------------

## 5. Proof of Theorem 1

Take T = 𝕋, X = X_U. By Lemma 2, X_U is a real Banach space with ‖f‖_2 ≤ ‖f‖_U, and in (4.5) we may choose f_i' ∈ X_U with ‖f_i − f_i'‖_2 ≤ δ_i and
 ‖f_i'‖_U ≤ C_Kρ_i log(ρ_i/δ_i) ≤ C_K·2^{1−i}ρ_1·(log 320800 + 2log(1/β) + (i−1)log 2 + 4log(i+1)).
Steps 1–3 and the lower bound in Step 4 do not depend on the bound for ‖f_i'‖_X. (Formally, log(1/δ) ≤ 2δ^{−1/2}, so X_U satisfies (A_{1/2}) with A = 2C_K; the logarithm only gives a better final bound.) Summation gives
 ‖2F‖_U ≤ 2Σ_i‖f_i'‖_U ≤ C·C_K·ρ_1(1 + log(1/β)) ≤ C_0β^{−3}log(2/β)
with absolute constants. 2F is real, belongs to U(𝕋), and |(2F,ψ_j)| ≥ a_j for all j. If Σa_j² = 1, a_j > 0, this is the definition of "large". ∎

## 6. Proof of the Corollary

"If": let inf_j∫|ψ_j| > 0 and put β = min(1, inf_j∫|ψ_j|); apply Theorem 1. (By (B), ∫|ψ_j| ≤ ‖ψ_j‖_2 ≤ 1 anyway.)
"Only if" (the trivial necessary condition of [N97, Part 2]): suppose U(𝕋) is large with respect to {ψ_j}, but inf_j∫|ψ_j| = 0. No ψ_j has ∫|ψ_j| = 0, since then (F,ψ_j) = 0 < a_j. So J is infinite and there are distinct j_1, j_2, … with ∫|ψ_{j_n}| ≤ 4^{−n}. Choose positive a_j with Σa_j² = 1 and a_{j_n} ≥ c2^{−n}, c > 0
(for example a_{j_n}² proportional to 4^{−n} and the other a_j² positive and summable). A function F ∈ U with |(F,ψ_j)| ≥ a_j has c2^{−n} ≤ ‖F‖_∞4^{−n} for all n, which is impossible. ∎

## 7. The complex version

Assume (B) for complex coefficients, and let all functions be complex-valued, (F,ψ) = ∫Fψ dμ. The changes are:
* Lemma 1(a): for finite J' and c_j the complex conjugate of (h,ψ_j), Σ_{J'}|(h,ψ_j)|² = (h,Σ_{J'}c_jψ_j) ≤ ‖h‖_2(Σ_{J'}|c_j|²)^{1/2}. Lemma 1(b): no change (|·| is the modulus; L_{J'} is weakly continuous).
* Lemma 3(b): τ = 1_𝒜·(complex conjugate of ψ_j)/|ψ_j| where ψ_j ≠ 0, τ = 0 elsewhere; (τ,ψ_j) = ∫_𝒜|ψ_j|. For complex x, y: |y + x| + |y − x| ≥ 2max(|x|,|y|), because 2x and 2y are the difference and the sum of y + x and y − x. So each term of L contributes at least 0, and the j-th at least
 2a_j(s|(τ,ψ_j)| − |(F_*,ψ_j)|), as before. The parallelogram law holds in L²(ℂ).
* Step 1(γ): F^♭(x) is the point of the closed disc with centre G_{i−1}(x) and radius w_i(x) closest to F(x) (measurable, since it is given by an explicit formula: F if |F − G_{i−1}| ≤ w_i, otherwise G_{i−1} + w_i(F − G_{i−1})/|F − G_{i−1}|). The formula |F − F^♭| = (|F − G_{i−1}| − w_i)_+ is the same.
* Lemma 2(b) for complex f is contained in its statement. Everything else is unchanged. ∎

---------------------------------------------------------------------------------------------------------------------------

## 8. Checks and edge cases

1. *Where each hypothesis is used.* (B): Lemma 1 (Lipschitz bound for L, hence almost-maximality of G_i after an L²-small change; existence of F_i for infinite systems; ‖F_1‖_2 ≤ 1/κ_1). (N_β) and ‖ψ_j‖_2 ≤ 1: (τ,ψ_j) ≥ β/2 in Lemma 3(b). (A_θ): only (4.5).
2. *Infinite systems.* All indices j are treated at each stage. No passage from finite to infinite systems and no weak limit of solutions is used; F is a norm limit in X. This is why one gets U(𝕋) and not only U^∞.
3. *a_j = 0, finite J, J empty:* covered. β = 1: then |ψ_j| = 1 a.e.; covered.
4. *Consistency with lower bounds.* Nazarov's example (T a two-point space, n vectors with β ≈ n^{−1/2}, a_j = n^{−1/2}) forces ‖F‖_2 ≥ cβ^{−2}; our bound for X = L^∞ (where (A_θ) holds trivially with g = f, and only the first stage is needed) is of order β^{−3}. No contradiction, and no claim of sharpness.
5. *The hypothesis (A_θ) cannot be dropped.* X = L² with the norm sup_n(1+|n|)^{1/4}|f̂(n)| + ‖f‖_2 (functions on 𝕋 where it is finite) is not large for the characters; it violates (A_θ) for every θ, since f = cos Nx, δ = 1/2 forces ‖g‖_X ≥ cN^{1/4}.
6. *Why the logarithm is harmless.* In [N97, Part 3] all truncations P_B(f_ε) are approximated at every precision δ_k with weights w_k; the index j needs precision ≈ a_j², so Σw_k log(1/δ_k) < ∞ costs a factor (log 1/a_j)^{γ/2}. Here the function that is returned to U(𝕋) at stage i has sup norm ρ_i ≈ 2^{−i} and is approximated
   with relative error ≈ 2^{−i}i^{−4}; the cost is ≈ i2^{−i}, and the sum over i converges. What makes the later corrections small is the stability of almost maximum points under a penalty (Step 1).
7. *The obstructions recorded in the project's earlier notes do not apply:* no uniform approximation of all truncations is needed; no functional on U(𝕋) with a second-order bound is needed (ties of |S_{k,l}F| play no role, because the second-order argument is made in L^∞ and L² only); minor corrections in the sense of de Leeuw–Kahane–Katznelson, which fail for
   non-orthogonal systems, are replaced by a new maximization over all indices at each stage.
8. *Numerical simulation* (`code_A/check_scheme.py`, output `code_A/out_check_scheme.txt`; evidence only, not used). On a probability space of 400 points, for random Bessel systems of 6 to 10 functions (Gaussian, spiky, nearly parallel, overlapping, orthogonal), the maximum points F_i were computed exactly for
   i ≤ 17 (enumeration of all signs; for fixed signs the problem is separable and is solved by truncation). The constants were the ones above, except that η_i = β/(20i) and accordingly ρ_1 = 1/(κ_1η_1) = 640/β³ (a harder case). Instead of an approximation theorem, errors of L²-norm δ_i were subtracted from f_i: random ones, tall spikes, and errors chosen to make as many
   coefficients of G_i as possible equal to zero. In all 30 runs ‖f_i‖_2 ≤ η_iρ_i, μ(T∖𝒜_i) ≤ β²/4, |(F_i,ψ_j)| ≥ a_j for all j with a_j ≤ βρ_i/8, and the final inequality held; in the runs with orthogonal systems 7 to 30 coefficients were destroyed by the errors and repaired at the next stage.

---------------------------------------------------------------------------------------------------------------------------

## 9. Match with the sheet

The question of N139 (Part 5 of the source): "to get the result that U(𝕋) is large with respect to a system {ψ_j} satisfying the same a priori assumption ‖Σa_jψ_j‖_2 ≤ (Σa_j²)^{1/2} and the trivial necessary condition ∫|ψ_j|dμ ≥ β > 0". The precise restatement on the sheet has the same hypotheses
(real ψ_j ∈ L²(𝕋), (B), (N_β)), the same norm (supremum over all two-sided intervals of frequencies) and the same definition of "large" (index set countable, a_j > 0, Σa_j² = 1). Theorem 1 is exactly the affirmative answer, with a norm bound that depends only on β (which the sheet lists as unknown even for finite systems).
It contains all earlier partial results on the sheet (spectral blocks, uniformly minimal systems, orthonormal bounded systems, the version with a logarithmic loss), except for their explicit constants.
*What stays open:* the best power of β; Nazarov's general duality conjecture (N141) and N142 for general spaces. For X = U(𝕋) the dual condition is now known to be equivalent to largeness for systems with (B): it implies inf_j‖ψ_j‖_{U*} > 0 and ‖ψ_j‖_{U*} ≤ ∫|ψ_j|.

## 10. Literature and novelty

*Read:* [N97] (author's text: Parts 1–5), [Ki95] (full text; Theorems 1, 4, 6, §2.5), sheet N139, the project's folders `u-large-bang`, `u-large-bessel`, `hinf-large` (paper), the N139–N142 blocks of the literature sweep of 21 December 2026.
*Searched on 22 December 2026:* web search (three phrasings: Nazarov's coefficient problem for U(𝕋) and Bessel systems; coefficient problem with variational principles and plank theorems; Kislyakov's correction theorem with non-orthogonal systems); arXiv: "coefficient problem" with "Fourier" and "Bessel" (0), "uniformly convergent Fourier series" (6, none relevant),
"plank" with "Fourier coefficients" (0), "correction theorem" with "Fourier" (4, none relevant), Bang's plank theorem in Banach spaces (1, Ball 1990), "variational principle" with "Fourier coefficients" (0). The sweep of 21 December had found no work on the question after 1997, and Verreault's survey of plank theorems (Bull. LMS 58 (2026), §5.3) reports none.
*Verdict:* Theorem 1, the Corollary and Theorem 2: NEW AS FAR AS WE CAN TELL.
*Credit.* The maximization of Σa_j|(F,ψ_j)| minus a quadratic functional is Bang's argument in the form given to it by Nazarov (his functional Φ_B is the maximum over F for fixed signs); Lemma 3 is a localized version of his proof for L^∞. The correction theorem is Kislyakov's (weak type inequality: Vinogradov; Carleson, Hunt). Adding small penalties centred at almost maximum
points is the idea of the variational principles of Ekeland (1974) and Borwein–Preiss (1987); we use no statement from there. New is the combination: the penalized maximization inside shrinking boxes, which makes the losses in the correction theorem summable.

References.
[N97] F. L. Nazarov, The Bang solution of the coefficient problem, Algebra i Analiz 9 (1997), no. 2, 272–287; English transl. St. Petersburg Math. J. 9 (1998), no. 2, 407–419.
[Ki95] S. V. Kisliakov, A sharp correction theorem, Studia Math. 113 (1995), no. 2, 177–196, DOI 10.4064/sm-113-2-177-196.
[BP] J. M. Borwein, D. Preiss, A smooth variational principle with applications to subdifferentiability and to differentiability of convex functions, Trans. Amer. Math. Soc. 303 (1987), 517–527 (only for comparison).

## 11. Steps an auditor should attack hardest

1. **Step 1(γ).** The new box C_{i+1} is not contained in C_i, because f_i' may be larger than w_i; check the pointwise inequality |F − F^♭| ≤ |f_i − f_i'| in both cases, and that F_{i+1} may be compared with F_i through it.
2. **Step 1(δ).** The identity κ_{i+1}‖f_{i+1}‖² = 𝓛_i(F_{i+1}) − 𝓛_{i+1}(F_{i+1}) and the role of G_i ∈ C_{i+1}. The loss 2Mδ_i is of first order in δ_i; δ_i is chosen so small that this is enough.
3. **Lemma 3(b).** F_* ± sτ must stay in the box: this needs w = ρ and |F_* − H| ≤ ρ/2 on the support of τ, hence Step 2, hence ‖f_i‖_2 ≪ ρ_i with constants η_i that are square summable in i.
4. **Step 4.** Each j is handled at the *last* stage at which a_j ≤ βρ_i/8; afterwards F changes by less than a_j/2.
5. **Lemma 2(b).** Norm and hypotheses in [Ki95, Theorem 4]; passage from U^∞ to U by Poisson means.

## 12. Proposed sheet text (LaTeX; replaces the section "Our progress" of N139)

```latex
\textbf{Answer: yes.} \emph{Theorem.} Let real $\psi_j\in L^2(\mathbb T)$, $j\in J$ ($J$ finite or countable), satisfy $\|\sum_jc_j\psi_j\|_2\le(\sum_jc_j^2)^{1/2}$ for all finitely supported real
$(c_j)$ and $\int_{\mathbb T}|\psi_j|\,d\mu\ge\beta$ for all $j$, where $0<\beta\le1$. Then for all $a_j\ge0$ with $\sum_ja_j^2\le1$ there is a real $F\in U(\mathbb T)$ with
\[
|(F,\psi_j)|\ge a_j\ \text{ for all }j\in J,\qquad \|F\|_U\le C_0\,\beta^{-3}\log\tfrac2\beta ,
\]
$C_0$ an absolute constant. So for a system with this Bessel inequality, $U(\mathbb T)$ is large if and only if $\inf_j\int_{\mathbb T}|\psi_j|\,d\mu>0$. The same holds for complex-valued $\psi_j$ and complex coefficients.

More generally, let $X\subset L^2(T,\mu)$ be a Banach space with $\|f\|_2\le\|f\|_X$ on a probability space, and suppose that for some $A$ and some $\theta<1$ every $f$ with $\|f\|_\infty\le1$ can be approximated in $L^2$ with any error
$\delta\le\frac12$ by some $g\in X$ with $\|g\|_X\le A\delta^{-\theta}$. Then $X$ is large with respect to every system with the Bessel inequality and $\int|\psi_j|\,d\mu\ge\beta$. For $X=U(\mathbb T)$ the hypothesis is Kislyakov's correction theorem \cite{Ki95}, with $\log\frac1\delta$ in place of $\delta^{-\theta}$.

\emph{Proof in brief.} Let $L(F)=\sum_ja_j|(F,\psi_j)|$; by the Bessel inequality $|L(F)-L(F')|\le\|F-F'\|_2$. \emph{(a)} Let $F_*$ maximize $L(F)-\sum_l\kappa_l\|F-G_{l}\|_2^2$, $\sum_l\kappa_l\le\beta^2/16$, over the functions with $|F-H|\le\rho$, and suppose that
$|F_*-H|\le\rho/2$ outside a set of measure $\le\beta^2/4$. Then $|(F_*,\psi_j)|\ge a_j$ for all $j$ with $a_j\le\beta\rho/8$: compare $F_*$ with $F_*\pm s\tau$, where $s=4a_j/\beta$ and $\tau=\operatorname{sgn}\psi_j$ on the set $\{|F_*-H|\le\rho/2\}$. This is Nazarov's argument for $L^\infty$. \emph{(b)} Let $F_1$ be the maximum
point for $H=0$ and a large $\rho_1=\rho_1(\beta)$. Approximate $F_1$ in $L^2$ by $G_1\in U(\mathbb T)$ with a very small error $\delta_1$. By the Lipschitz property $G_1$ is almost a maximum point. Now subtract the penalty $\kappa_2\|F-G_1\|_2^2$ from the functional and maximize over $|F-G_1|\le\rho_2=\rho_1/2$. The new maximum point
$F_2$ satisfies $\kappa_2\|F_2-G_1\|_2^2\le C\delta_1$, so $|F_2-G_1|\le\rho_2/2$ on most of $\mathbb T$, and by (a) all coefficients with $a_j\le\beta\rho_2/8$ are good for $F_2$, also those that were spoiled in the passage from $F_1$ to $G_1$. Approximate $F_2-G_1$, a function bounded by $\rho_2$, by an element of $U(\mathbb T)$ with error $\delta_2$, and
so on. (The boxes $|F-G_i|\le\rho_{i+1}$ have to be diminished on small sets, so that they are essentially nested.) \emph{(c)} It is enough to take $\delta_i/\rho_i=c_\beta2^{-i}i^{-4}$; by Kislyakov's theorem the $i$-th correction has norm at most $C\rho_i\log(\rho_i/\delta_i)\le C_\beta\,i\,2^{-i}$ in $U(\mathbb T)$. So the sum converges in $U(\mathbb T)$, and it changes the
coefficients with $a_j>\beta\rho_{i+1}/8$ after the $i$-th step by less than $a_j/2$.

\emph{What was known.} \cite{N97}: the same with a factor $|\log a_j|^{\gamma/2}$, $\gamma>2$, lost in the coefficients; orthonormal systems bounded in $L^s$, $s>2$ (Kislyakov). \emph{Credit.} Step (a) is Bang's method in Nazarov's form; the correction theorem is Kislyakov's; penalties centred at almost maximum points are used in the variational principles of Ekeland and of
Borwein and Preiss. The theorem is new as far as we can tell.

\emph{What remains open.} The best power of $\beta$; the analogous general question N141.
```

## 13. Errata after the audit (22 December 2026; wording only, no statement and no formula is changed)

The hostile audit (`audit_hostile_A.md`) and the blind reconstruction (`blind_reconstruction_A.md`) found Theorem 1, the Corollary, Theorem 2 and the complex version correct as stated.

**F1 (Sections 1 and 12).** "Uniformly convergent" means: S_{k,l}f → f uniformly as k → −∞ and l → +∞ independently of each other. For symmetric partial sums S_{−n,n} the space is larger and the norm is smaller, so the theorem holds for that reading too.

**F2 (Section 12, "This is Nazarov's argument for L^∞").** Read "a variant of Nazarov's argument": Nazarov changes one sign in Σε_ja_jψ_j and compares the two projections; here the maximum point F_* itself is moved by ±sτ.

**F3 (Sections 9 and 12, "What stays open").** Read: the best power of β (for real F between β^{−2} and β^{−3}log(2/β)); the general questions N141 and N142. For X = U(𝕋) and systems with (B) both have a positive answer. The restriction θ < 1 in Theorem 2 is not needed: see `blind_reconstruction_A.md`, Section 7.

**F4 (Section 8, item 7).** This item compares the proof with earlier notes of the project; it is not meant for a public text.
