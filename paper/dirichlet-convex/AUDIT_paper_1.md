# Paper audit 1 — paper/dirichlet-convex

Referee 1 of 2. Audited files: `main.tex` (md5 36407df22aa9c1a7f324f26256a20af2, 802 lines) and `main.pdf` (md5 a70506fb7003e310676a7630e3c5a90d,
19 pages). Line numbers below refer to `main.tex`. Scratch code: `paper/dirichlet-convex/code_audit1/`.

Status of this file: **in progress** (first save 2026-12-07 09:31 UTC: independent derivations only; second save 09:40 UTC: comparison for
items 1, 2, 3, 6).

## 1. Independent derivations (STATUS items 6, 1, 2, 3), written before reading the paper's proofs

I read only the statements (Theorem 1.2, Theorem 1.6, Lemma 2.1, Lemma 6.1, and the description of the √2 example in `STATUS.md`) and the
cited facts (F1)–(F5) of §2.2, then wrote the derivations below. The comparison with the paper's proofs is in §2 of this report.

### 1.1 Item 6: Lemma 2.1 (zero sets of real-analytic functions)

Claim: U ⊂ R² connected and open, F: U → R real-analytic, F ≢ 0. Then Z = {F = 0} is a null set.

Derivation.
1. The set U₀ of points of U at which all partial derivatives of F (of all orders, including order 0) vanish is closed in U (by continuity of each
   derivative) and open (at such a point the Taylor series of F is 0, and F equals its Taylor series on a neighbourhood, so F ≡ 0 there, and then
   all derivatives vanish there too). U is connected and U₀ ≠ U (F ≢ 0), so U₀ = ∅.
2. Fix ξ₀ ∈ U and an order m with ∂^αF(ξ₀) ≠ 0 for some |α| = m (it exists by step 1). For a unit vector e, ∂_e^m F(ξ₀) =
   Σ_{|α|=m} (m!/α!) ∂^αF(ξ₀) e^α is a homogeneous polynomial of degree m in e whose coefficients are not all 0, so it is not identically zero
   on R², hence (by homogeneity) not on the unit circle: pick e with ∂_e^m F(ξ₀) ≠ 0. (Taking m least is not needed, but harmless.)
3. By continuity ∂_e^m F ≠ 0 on an open rectangle V ∋ ξ₀ with one pair of sides parallel to e. On every segment of V parallel to e the function
   s ↦ F(ξ + se) has nonvanishing m-th derivative; by Rolle's theorem (applied m times) it has at most m zeros. By Fubini's theorem in
   coordinates (s along e, t along e⊥), |Z ∩ V| = ∫ #(zeros on the t-segment)·0 … = ∫ |{s: F = 0}|₁ dt = 0.
4. U is covered by countably many such rectangles (Lindelöf), so |Z| = 0. ∎

### 1.2 Item 1: Theorem 1.2 for a centred ellipse of arbitrary orientation

Setting. E = {x: xᵀMx ≤ 1}, M symmetric positive definite with eigenvalues a⁻², b⁻² (a ≥ b), eigenvectors u (major axis) and v (minor axis).
By (F3), h(η) = h_E(η) = |M^{−1/2}η| = (a²(η·u)² + b²(η·v)²)^{1/2}, |E| = πab, and since h(−η) = h(η),
D̃_λ(ξ) = λ² 1̂_E(−λξ) = λ ab J₁(2πλh(ξ))/h(ξ). By (F2): |D̃_λ(ξ)| ≤ C_J ab λ^{1/2}(2π)^{−1/2} h(ξ)^{−3/2} = C λ^{1/2} A(ξ) for all ξ ≠ 0, and,
when 2πλh(ξ) ≥ 1, D̃_λ(ξ) = λ^{1/2}A(ξ)[cos(2πλh(ξ) − 3π/4) + r(2πλh(ξ))] with |r(z)| ≤ C_J/z. Here A = (ab/π)h^{−3/2} exactly as in the statement.

Step 0 (amplitudes). b|η| ≤ h(η) ≤ a|η|. For ξ ∈ Q, n ≠ 0: h(ξ+n) ≥ b|ξ+n| ≥ b/2, and Σ_{n≠0} A(ξ+n)² ≤ (ab/π)² b^{−3} Σ_{n≠0}|ξ+n|^{−3} ≤ C_E
uniformly on Q. A ∈ L¹(Q) (A(ξ) ≤ (a/π) b^{−1/2}|ξ|^{−3/2}). So (Σ_n A(ξ+n)²)^{1/2} ≤ A(ξ) + C_E is integrable on Q; for ξ ≠ 0 the random series
X(ξ) = Σ_n A(ξ+n) cos 2πθ_n converges in L²(P) with E X² = ½ Σ_n A(ξ+n)².

Step 1 (smoothing). Let φ ∈ C_c^∞(R²) be radial, φ ≥ 0, ∫φ = 1, supp φ ⊂ {|x| ≤ 1}, φ_ε = ε^{−2}φ(·/ε), g = 1_{λE} ∗ φ_ε ∈ C_c^∞. Then φ̂ is real,
even, Schwartz, |φ̂| ≤ 1 = φ̂(0). Poisson summation (F1) and the evenness of 1̂_{λE} and φ̂ give
Σ_k g(k)e(k·ξ) = Σ_n ĝ(n − ξ) = Σ_n D̃_λ(ξ+n) φ̂(ε(ξ+n)) =: P_λ(ξ). By Parseval on the torus,
‖D_λ − P_λ‖²_{L²(Q)} = Σ_k |1_{λE}(k) − g(k)|² ≤ N_ε(λ) := #{k ∈ Z²: dist(k, ∂(λE)) ≤ ε}, because g(k) = 1_{λE}(k) unless dist(k, ∂(λE)) ≤ ε, and
0 ≤ g ≤ 1.

Lattice count (any orientation). Since bB ⊂ E, {x: dist(x, ∂(λE)) ≤ ε} ⊂ (λ + ε/b)E ∖ int((λ − ε/b)E). The classical lattice-point theorem for
a convex domain with smooth boundary of positive curvature (van der Corput), #(Z² ∩ tE) = t²|E| + O_E(t^{2/3}), and the same for int(tE), give
N_ε(λ) ≤ 4|E|λε/b + O_E(λ^{2/3}) for 0 < ε ≤ 1 ≤ λ. Hence λ^{−1/2}‖D_λ − P_λ‖_{L²(Q)} ≤ C_E(ε + λ^{−1/3})^{1/2}, and, as |Q| = 1,
|λ^{−1/2}L_λ(E) − λ^{−1/2}∫_Q|P_λ|| ≤ C_E(ε + λ^{−1/3})^{1/2}. Nothing here depends on the orientation of E.

Step 2 (fixed ε; truncation in n). Pointwise on Q ∖ {0}: Σ_{|n|>N} |D̃_λ(ξ+n) φ̂(ε(ξ+n))| ≤ Cλ^{1/2} Σ_{|n|>N} A(ξ+n)|φ̂(ε(ξ+n))| ≤ λ^{1/2} τ_ε(N),
with τ_ε(N) → 0 as N → ∞ uniformly in ξ ∈ Q (φ̂ is Schwartz). For |n| ≤ N, n ≠ 0, and λ ≥ 1/(πb), the Bessel remainder costs
≤ λ^{1/2}A(ξ+n)·C_J/(2πλh(ξ+n)) = O_{E,N}(λ^{−1/2}). For n = 0 split Q into {h(ξ) < δ} and {h ≥ δ}: on the first set both λ^{−1/2}|D̃_λ| and the main
term are ≤ C A, with ∫_{h<δ} A ≤ C_E δ^{1/2}; on the second the remainder is O_{E,δ}(λ^{−1/2}). Hence, with
G_N(ξ, θ) = |Σ_{|n|≤N} A(ξ+n) φ̂(ε(ξ+n)) cos(2πθ_n − 3π/4)|,
limsup_λ |λ^{−1/2}∫_Q|P_λ| − ∫_Q G_N(ξ, λΦ_N(ξ)) dξ| ≤ τ_ε(N) + C_E δ^{1/2}, where Φ_N(ξ) = (h(ξ+n))_{|n|≤N} ∈ T^{S_N}, S_N = {|n| ≤ N}.

Step 3 (equidistribution). Claim: if for every c ∈ Z^{S_N} ∖ {0} the critical set {ξ ∈ Q ∖ (−S_N): ∇(c·Φ_N)(ξ) = 0} is null, then
∫_Q G(ξ, λΦ_N(ξ)) dξ → ∫_Q ∫_{T^{S_N}} G(ξ, θ) dθ dξ for every Carathéodory G with sup_θ|G(ξ,θ)| ≤ w(ξ) ∈ L¹(Q).
Proof: G ∈ L¹(Q; C(T^{S_N})) (Bochner; C(T^S) is separable), and finite sums Σ_j w_j(ξ) e(c_j·θ) with w_j ∈ L¹(Q) are dense there (simple functions,
then Fejér/Stone–Weierstrass). So it suffices that ∫_Q w(ξ) e(λ F(ξ)) dξ → 0 for w ∈ L¹(Q), F = c·Φ_N, c ≠ 0. Given η > 0 choose δ > 0 so that
K_δ = {ξ ∈ Q: dist(ξ, ∂Q ∪ (−S_N)) ≥ δ, |∇F(ξ)| ≥ δ} satisfies ∫_{Q∖K_δ}|w| < η (|Q ∖ K_δ| → 0 as δ → 0 because the critical set, ∂Q and −S_N
are null), and w̃ ∈ C_c^∞(U), U = {ξ ∈ int Q ∖ (−S_N): |∇F| > δ/2} ⊃ K_δ, with ‖w1_{K_δ} − w̃‖₁ < η. Integration by parts,
∫ w̃ e(λF) = −(2πiλ)^{−1} ∫ e(λF) div(w̃ ∇F/|∇F|²), gives O_{w̃,F}(λ^{−1}). So limsup |∫_Q w e(λF)| ≤ 2η. The shift θ_n ↦ θ_n − 3/8 preserves Haar
measure, so the limit of ∫_Q G_N(ξ, λΦ_N(ξ))dξ is Λ_{ε,N} := ∫_Q E|Σ_{|n|≤N} A(ξ+n) φ̂(ε(ξ+n)) cos 2πθ_n| dξ.

Step 4 (non-degeneracy, every orientation). Let S ⊂ Z² be finite, c ∈ Z^S with c_n ≠ 0 for n ∈ S (drop zero coefficients), S ≠ ∅, and
F = Σ_{n∈S} c_n h(·+n) on U = R² ∖ (−S), which is open and connected. h(·+n) is real-analytic on R² ∖ {−n} (square root of a positive definite
quadratic form), so |∇F|² is real-analytic on U. If its zero set had positive measure, Lemma 2.1 would give ∇F ≡ 0 on U, so F ≡ const on U.
Fix n₀ ∈ S. Near −n₀, F = c_{n₀}h(·+n₀) + R with R real-analytic near −n₀; so h = (const − R(· − n₀))/c_{n₀} near 0 would be differentiable at 0.
But h is positively homogeneous of degree 1 and even: its one-sided directional derivatives at 0 are ∂_{+e}h(0) = h(e) > 0 and ∂_{−e}h(0) = h(−e) =
h(e) > 0, whereas differentiability would force ∂_{−e}h(0) = −∂_{+e}h(0). Contradiction. So the critical set is null for every c ≠ 0, for
every M, i.e. for every orientation. (Only "centred" is used: h_E is even.)

Step 5 (limits). E|X_{ε,N}(ξ) − X(ξ)| ≤ (½ Σ_{|n|≤N} A(ξ+n)²(1 − φ̂(ε(ξ+n)))² + ½ Σ_{|n|>N} A(ξ+n)²)^{1/2}, dominated by (2Σ_n A(ξ+n)²)^{1/2} ∈
L¹(Q) and tending to 0 pointwise as N → ∞ and ε → 0 (in either order). With Steps 1–3:
limsup_λ |λ^{−1/2}L_λ − Λ(E)| ≤ C_E ε^{1/2} + τ_ε(N) + C_E δ^{1/2} + |Λ_{ε,N} − Λ(E)|. Let δ → 0, N → ∞ (ε fixed), then ε → 0. This proves (ii).

(i): only n = 0; the phase λh(ξ) is equidistributed in the sense of Step 3 because ∇h(ξ) ≠ 0 on Q ∖ {0} (Euler: ξ·∇h(ξ) = h(ξ) > 0), and
∫_T |cos(2πθ − 3π/4)| dθ = 2/π. The remainder near 0 is handled as in Step 2.

(iii): For X = Σ a_n cos 2πθ_n (Σ a_n² < ∞, a_n ≥ 0): E X² = ½Σa_n², E X⁴ = 3(½Σa_n²)² − (3/8)Σa_n⁴ ≤ ¾(Σa_n²)². Cauchy–Schwarz gives
E|X| ≤ (Σa_n²/2)^{1/2}; Hölder (E X² ≤ (E|X|)^{2/3}(E X⁴)^{1/3}) gives E|X| ≥ (E X²)^{3/2}(E X⁴)^{−1/2} ≥ (Σa_n²)^{1/2}/√6. Integrate over Q.
Strictness of Λ > Λ̃: with Y = X − a₀cos2πθ₀ independent of θ₀ and symmetric, E|a + Y| = E(|a+Y| + |a−Y|)/2 ≥ |a|, with strict inequality iff
P(|Y| > |a|) > 0. Here P(|Y| > R) > 0 for every R because Σ_{n≠0} A(ξ+n) = ∞ (the event {cos 2πθ_n > ½ for 0 < |n| ≤ K} has positive probability and
the independent tail is symmetric). So E|X(ξ)| > (2/π)A(ξ) for every ξ ∈ Q ∖ {0}, and Λ − Λ̃ = ∫_Q (E|X| − (2/π)A) > 0; Λ ≤ S/√2 < ∞ by Step 0.

Conclusion of my derivation: Theorem 1.2 holds for every centred ellipse; the orientation enters nowhere (the lattice count holds for every
ellipse; the non-degeneracy uses only that h_E is even, homogeneous, positive and real-analytic off 0).

### 1.3 Item 2: Theorem 1.6(a) and the bounds (6.1), (6.2)

Polar coordinates: h(rω) = r h(ω), so for R > 0, ∫_{|ξ|≤R} h^{−3/2} = 2R^{1/2} I, where I = ∫_{S¹} h(ω)^{−3/2} dω.
With ω at angle s from u, h(ω)² = a²cos²s + b²sin²s.

(a) Lower bound for I. h ≥ b gives h^{−3/2} = h^{−2}h^{1/2} ≥ b^{1/2}h^{−2}, and ∫_{S¹} h^{−2} = 2|E°| = 2π/(ab) (E° = {h ≤ 1}, semi-axes 1/a, 1/b).
So ab·I ≥ 2π b^{1/2}, with equality for the disc.

(b) Upper bound for I. On (0, π) substitute w = (a/b)cot s: a²cos²s + b²sin²s = b² sin²s (1 + w²), ds = −(b/a) sin²s dw, sin²s = (1 + (b/a)²w²)^{−1}.
Then ab·∫_0^π h^{−3/2} ds = b^{1/2} ∫_R (1 + (b/a)²w²)^{−1/4}(1 + w²)^{−3/4} dw ≤ b^{1/2} B(½, ¼). So ab·I ≤ 2B₀ b^{1/2}, B₀ = B(½, ¼) = 5.244115.

Since {|ξ| ≤ ½} ⊂ Q ⊂ {|ξ| ≤ 2^{−1/2}} and Λ̃ = (2ab/π²)∫_Q h^{−3/2}:
- Λ̃ ≥ (2ab/π²)·√2·I ≥ (2/π²)√2·2π b^{1/2} = (4√2/π) b^{1/2} = 1.800633 b^{1/2} (this is (6.1)'s lower bound, every orientation);
- Λ̃ ≤ (2ab/π²)·2^{3/4}·I ≤ 2^{11/4}B₀π^{−2} b^{1/2} = (8B₀/(2^{1/4}π²)) b^{1/2} = 3.574415 b^{1/2} ≤ 3.5745 b^{1/2} ((6.2)).

Upper bound for ρ. By Theorem 1.2(iii), Λ ≤ S/√2, and (x + y)^{1/2} ≤ x^{1/2} + y^{1/2} gives S ≤ ∫_Q A + ∫_Q (Σ_{n≠0}A(ξ+n)²)^{1/2}. The first
term is (π/2)Λ̃. For the second, Cauchy–Schwarz on Q and the tiling of R² by Q + n give
∫_Q (Σ_{n≠0}A(ξ+n)²)^{1/2} ≤ (∫_{R²∖Q} A²)^{1/2} ≤ (ab/π)(∫_{|η|≥1/2} h^{−3})^{1/2} = (ab/π)(2 I₃)^{1/2}, I₃ = ∫_{S¹} h^{−3}.
The same substitution gives ab²·∫_0^π h^{−3} ds = ∫_R (1 + (b/a)²w²)^{1/2}(1 + w²)^{−3/2} dw ≤ ∫_R (1 + w²)^{−1} dw = π, so I₃ ≤ 2π/(ab²) (numerically
ab²I₃ decreases from 2π at a = b to 4; `code_audit1/my_checks.py`). Hence the second term is ≤ (ab/π)(4π/(ab²))^{1/2} = 2(a/π)^{1/2}, and
ρ = Λ/Λ̃ ≤ π/(2√2) + √2 (a/π)^{1/2}/Λ̃ ≤ π/(2√2) + (√π/4)(a/b)^{1/2} = 1.110721 + 0.443113 (a/b)^{1/2},
which implies the stated 1.12 + 0.60(a/b)^{1/2}. The lower bound ρ > 1 is Theorem 1.2(iii) for E (item 1).

### 1.4 Item 3: Lemma 6.1, Theorem 1.6(b), the example β = √2

Lemma 6.1 (my proof of the stated form). q = 1 gives γ ≤ ‖β‖ ≤ ½ (so β is irrational). Let J ∈ N, y ∈ R. Dirichlet's theorem (pigeonhole with the
J + 2 points 0, {β}, …, {Jβ}, 1 in J + 1 intervals of length 1/(J+1)) gives integers p, q, 1 ≤ q ≤ J, |qβ − p| ≤ 1/(J+1); dividing by gcd(p, q) keeps
this, so take gcd(p, q) = 1. Bad approximability: γ/q ≤ ‖qβ‖ ≤ 1/(J+1), so q ≥ γ(J+1). Write qβ = p + δ, |δ| ≤ 1/(J+1). The points jp/q (0 ≤ j < q)
are all residues j'/q mod 1, so some j ∈ {0, …, q−1} ⊂ {0, …, J−1} has ‖jp/q − y‖ ≤ 1/(2q). Then
‖jβ − y‖ ≤ 1/(2q) + j|δ|/q < 1/(2γ(J+1)) + 1/(J+1) ≤ 1/(γ(J+1)) < 1/(γJ), using 1 ≤ 1/(2γ). ∎
(For J = 1 the claim is trivial since 1/γ ≥ 2.)

Theorem 1.6(b) (my proof). Let u = (−v₂, v₁) (major axis), β = v₂/v₁, t = (a/b)^{1/2}. By Theorem 1.2(iii) and (6.2), ρ = Λ/Λ̃ ≥ S/(√6·3.5745 b^{1/2}).
For each ξ, (Σ_n A(ξ+n)²)^{1/2} ≥ max_n A(ξ+n) = (ab/π)(min_n h(ξ+n))^{−3/2}, so S ≥ (ab/π)H^{−3/2} with H = sup_{ξ∈Q} min_{n∈Z²} h(ξ+n).
Bound for H: fix ξ ∈ Q, y = ξ₂ − βξ₁, J = ⌈|v₁|t⌉ ∈ N, j₀ = ⌊(J−1)/2⌋. Lemma 6.1 applied to y + j₀β gives k = j − j₀ ∈ Z with |k| ≤ J/2 and
‖kβ − y‖ < 1/(γJ); choose m ∈ Z with |y + m − kβ| = ‖kβ − y‖ and put η = ξ + (k, m). Then η·u = v₁(η₂ − βη₁) = v₁(y + m − kβ), so
|η·u| < |v₁|/(γJ); |η₁| ≤ (J+1)/2; and from η₁ = (η·v)v₁ − (η·u)v₂, |η·v| ≤ ((J+1)/2 + |v₁|/(γJ))/|v₁|. With |v₁|t ≤ J < |v₁|t + 1:
a|η·u| < (ab)^{1/2}/γ, and b|η·v| < (ab)^{1/2}(½ + 1/(|v₁|t) + 1/(γ|v₁|t²)). Under the hypothesis |v₁|t ≥ 4 (i.e. (a/b)^{1/2} ≥ 4/|v₁|):
h(η) ≤ a|η·u| + b|η·v| < (ab)^{1/2}(1/γ + ¾ + 1/(16γ)) ≤ (ab)^{1/2}(1 + C_v), C_v = 3/(γ|v₁|) ≥ 3/γ.
Hence S ≥ (ab)^{1/4}/(π(1 + C_v)^{3/2}) and ρ ≥ (a/b)^{1/4}/(π√6·3.5745·(1 + C_v)^{3/2}) = (a/b)^{1/4}/(27.507(1 + C_v)^{3/2}) ≥ (a/b)^{1/4}/(28(1+C_v)^{3/2}).
(My argument in fact gives the stronger H ≤ (ab)^{1/2}(¾ + 17/(16γ)), i.e. γ-dependence (1 + 1/γ)^{3/2} without the factor |v₁|^{−3/2}.)

Example. For q ∈ N let p be the integer nearest to q√2. Then 2q² − p² is a nonzero integer, so ‖q√2‖ = |2q² − p²|/(q√2 + p) ≥ 1/(2√2 q + ½) ≥
1/((2√2 + ½)q); so γ = (2√2 + ½)^{−1} = 0.300442 works (numerically min_{q ≤ 2·10⁵} q‖q√2‖ = 0.34315 at q = 2). For v = (1, √2)/√3 (unit, β = √2,
|v₁| = 3^{−1/2}) the hypothesis (a/b)^{1/2} ≥ 4√3 is a/b ≥ 48. Then C_v = 3√3(2√2 + ½) = 17.295 and the bound reads ρ ≥ (a/b)^{1/4}/2191.

## 2. Comparison with the paper's proofs (items 6, 1, 2, 3)

### 2.1 Item 6 — Lemma 2.1 (lines 238–244): **VALID**
Same route as §1.1: at each p some partial derivative is nonzero (connectedness), the least-order directional derivative ∂_e^kF(p) is a nonzero
homogeneous polynomial in e, Rolle on segments parallel to e in a square S_p, Fubini, countably many squares. The parenthesis "the set of points
near which F vanishes would be open, closed in U and nonempty" is compressed (closedness uses that all derivatives vanish at a limit point, hence F
vanishes near it by analyticity), but correct. Lemma 2.2 (lines 246–259, verified core) re-checked: both one-sided comparisons and the special
case ∫(α² + b²y²)^{−3/2}dy = 2/(bα²) are right.

### 2.2 Item 1 — Theorem 1.2 for centred ellipses of every orientation (§§3–4, lines 261–421): **VALID**
The paper's proof is written for a general centred ellipse (u, v arbitrary orthonormal; line 313) and I found no step that uses axis-parallelism:
- Lemma 3.1 is stated for every compact convex W with C² boundary of curvature in [κ₋, κ₊] ⊂ (0, ∞); an ellipse with semi-axes a ≥ b has curvature
  in [b/a², a/b²]. The count (c) is proved directly by four arcs of slope ≤ 1, (F5) with the two intervals [0, 2ε), [1−2ε, 1), and (F4) with
  r = hκ₋/λ, κ = 2^{3/2}κ₊/κ₋ (constant sign of F″ noted, line 280). I re-derived every inequality, including the two exceptional columns near
  λx_± (at most one n each since 3ε < ½) and the choice H = ⌈λ^{1/3}⌉. My derivation used instead the classical lattice-point theorem
  #(Z² ∩ tE) = t²|E| + O(t^{2/3}) with (λ ± ε/b)E; both give N_ε(λ) ≤ C_E(ελ + λ^{2/3}).
- Lemma 4.2 (non-degeneracy) uses only that h is even, positively homogeneous, positive and real-analytic off 0 — exactly my Step 4. The remark
  on c₀ = 0 (line 351) is correct.
- Steps 1–8 of the proof of (ii) coincide with my Steps 1–5 (smoothing at a fixed scale ε, truncation |n| ≤ N₀ using the rapid decay ψ_ε of φ̂,
  the set Q_η near the singularity, Lemma 3.2(b) on the compact set Q_η with U_η avoiding every −n). I checked the bookkeeping of Step 6 and
  the count 6δ + 2δ + δ = 9δ in Step 8, and that U_η ⊂ Ω so that Lemma 4.2 gives the hypothesis of Lemma 3.2(a) on K = Q_η.
- (iii): Jensen, the symmetrisation E|c+Y| = E max(|c|, |Y|), P(Y > t) > 0 from Σ_{n≠0}A(ξ+n) = ∞, E X⁴ = ¾(Σa²)² − ⅜Σa⁴ ≤ 3σ⁴, Hölder: all
  as in my §1.2.
Difference from my derivation: none of substance (the paper proves the lattice count itself, and truncates sharply at |n| ≤ N₀ as I did).

### 2.3 Item 2 — Theorem 1.6(a), (6.1), (6.2) (lines 481–502): **VALID**
- (6.1): T(Q) ⊃ {|ζ| ≤ b/2} because h(ξ) ≥ b|ξ| — the same disc argument as my §1.3; constant 4√2/π = 1.800633.
- (6.2): the paper uses the strip T(Q) ⊂ R × [−b/√2, b/√2] instead of my disc of radius 2^{−1/2}; both give exactly 8B₀/(2^{1/4}π²) = 3.574415.
- (a): the paper bounds ∫_{R²∖Q} h^{−3} by splitting {|y|≥½} into {|y₁| ≥ c} ∪ {|y₂| ≥ c}, c = 1/(2√2), and integrating out the other variable:
  (4/c)(1/(ba²) + 1/(ab²)) ≤ 16√2/(ab²). Checked; (16√2/π²)^{1/2} = 1.514146 ≤ 1.5142, 1.5142/(√2·1.8006) = 0.594636 ≤ 0.5947, π/(2√2) = 1.110721.
  My bound 4π/(ab²) (exact angular integral) gives the sharper 1.1108 + 0.4432(a/b)^{1/2}; the stated 1.12 + 0.60(a/b)^{1/2} follows from either.

### 2.4 Item 3 — Lemma 6.1, Theorem 1.6(b), the √2 example (lines 505–531): **VALID**
- Lemma 6.1 (lines 506–516): the proof is the one I wrote (Dirichlet with J intervals, reduction to coprime p, q, q > γJ, residues jp mod q, and
  1/J ≤ 1/(2γJ) from γ ≤ ½). Every inequality checked; the strict inequality < 1/(γJ) holds.
- (b) (lines 518–530): J = ⌊R|v₁|⌋ − 1 ≥ R|v₁|/2 under R|v₁| ≥ 4; ‖(j+ξ₁)β − ξ₂‖ < 1/(γJ) ≤ C_v/R; ζ = ξ + n − tv = (0, ξ₂ + m − (j+ξ₁)β),
  |t| ≤ (J − ½)/|v₁| < R; h(ξ+n) ≤ b|t| + a|ζ| ≤ (1 + C_v)(ab)^{1/2}; S ≥ (ab)^{1/4}/(π(1+C_v)^{3/2}); and with (6.2),
  ρ ≥ (a/b)^{1/4}/(3.5745·√6·π·(1 + C_v)^{3/2}) with 3.5745√6π = 27.50685 < 27.51 ≤ 28. All checked. The paper takes J ≈ R|v₁|/1 with the
  one-sided range j ∈ {0, …, J−1} and keeps the slack factor 3/2 in C_v; my centred choice of j gives H ≤ (ab)^{1/2}(¾ + 17/(16γ)), which also implies
  the stated bound. The weakening relative to the hostile-checked (28(2C_v+2)^{3/2})^{−1} is in the right direction: (1 + C_v)^{3/2} < (2C_v + 2)^{3/2}.
- Example (line 532): |q√2 − p|(q√2 + p) = |2q² − p²| ≥ 1 and q√2 + p < (2√2 + ½)q (p < q√2 + ½ strictly, as q√2 + ½ is irrational); so
  γ = (2√2 + ½)^{−1} = 0.300442. v = (1, √2)/√3 is a unit vector with β = √2 and 4/|v₁| = 4√3, so the hypothesis is a/b ≥ 48. Checked
  numerically: min_{q≤2·10⁵} q‖q√2‖ = 0.343146 > γ.
