# Paper audit 1 — paper/dirichlet-convex

Referee 1 of 2. Audited files: `main.tex` (md5 36407df22aa9c1a7f324f26256a20af2, 802 lines) and `main.pdf` (md5 a70506fb7003e310676a7630e3c5a90d,
19 pages). Line numbers below refer to `main.tex`. Scratch code: `paper/dirichlet-convex/code_audit1/`.

Status of this file: **complete** (saves 2026-12-07 09:31 UTC: independent derivations only; 09:40 UTC: comparison for items 1, 2, 3, 6;
09:59 UTC: §§3–7 and the verdict).

**Verdict: PASS WITH MINOR REVISIONS** (required changes R1–R4 in §7). Independent derivations: item 1 VALID, item 2 VALID, item 3 VALID,
item 6 VALID.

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
  ρ ≥ (a/b)^{1/4}/(3.5745·√6·π·(1 + C_v)^{3/2}) with 3.5745√6π = 27.50685 < 27.51 ≤ 28. All checked. The paper takes J = ⌊R|v₁|⌋ − 1 ≥ R|v₁|/2
  with the one-sided range j ∈ {0, …, J−1}, and absorbs the resulting factor 2 (1/(γJ) ≤ 2/(γ|v₁|R)) with slack into C_v = 3/(γ|v₁|); my centred
  choice of j gives H ≤ (ab)^{1/2}(¾ + 17/(16γ)), which also implies the stated bound. The weakening relative to the hostile-checked (28(2C_v+2)^{3/2})^{−1} is in the right direction: (1 + C_v)^{3/2} < (2C_v + 2)^{3/2}.
- Example (line 532): |q√2 − p|(q√2 + p) = |2q² − p²| ≥ 1 and q√2 + p < (2√2 + ½)q (p < q√2 + ½ strictly, as q√2 + ½ is irrational); so
  γ = (2√2 + ½)^{−1} = 0.300442. v = (1, √2)/√3 is a unit vector with β = √2 and 4/|v₁| = 4√3, so the hypothesis is a/b ≥ 48. Checked
  numerically: min_{q≤2·10⁵} q‖q√2‖ = 0.343146 > γ.

## 3. Line-by-line check of the other proofs

### 3.1 §2, preliminaries (lines 194–259): VALID
- (2.1), the normalisation D̃_λ(ξ) = λ²1̂_W(−λξ) and the translation invariance of L̃ (line 169): correct.
- (F1)–(F5) (lines 206–233) are stated with exactly the hypotheses used later: Poisson summation for g ∈ C_c^∞(R²); |J₁(z)| ≤ C_J z^{−1/2} and
  |J₁(z) − (2/(πz))^{1/2}cos(z − 3π/4)| ≤ C_J z^{−3/2} for z ≥ 1; (F3) 1̂_E(η) = |E|J₁(2πh(η))/(πh(η)) (re-derived from the disc by the linear change
  of variables, |det| = ab, h(η) = |M^{−1/2}η|); van der Corput's second-derivative estimate; the Erdős–Turán inequality.
- Lemma 2.2: see §2.1 above.

### 3.2 §3, smoothing and equidistribution (lines 262–309): VALID
- Lemma 3.1(a), (b): Parseval with 0 ≤ g ≤ 1 and g(k) = 1_{λW}(k) outside the ε-neighbourhood of ∂(λW); L¹ ≤ L² because |Q| = 1. (c): see §2.2.
- Lemma 3.2(a), (b): density of trigonometric polynomials in θ with L¹(Q) coefficients, then integration by parts on a compact set where the
  gradient is bounded below. The hypotheses (critical sets null; the compact set avoids the singular points −n) are verified at each use
  (Lemma 4.2 for Theorem 1.2(ii); ∇h ≠ 0 off 0 for (i)).

### 3.3 §4, Theorem 1.2 (lines 311–421): VALID
- (4.1), (4.2), §4.1 (pointwise bounds for A and Σ_{n≠0}A(ξ+n)² on Q), Lemma 4.1 with C₁ = C_J/(π√(2π)) and C₂ = C_J/(2π³) (re-derived),
  Lemma 4.2, Steps 1–8, (i), (iii): see §2.2.
- Remark 4.3 (off-centre ellipses, where the evenness used in Lemma 4.2 is lost; Problem 10.4) and Remark 4.4: consistent with the proofs.

### 3.4 §5, Theorem 1.3 and Corollaries 1.4, 1.5 (lines 423–477): VALID
- Line 434: 4√2B₀/π² = 3.0057127 ≤ 3.0058. Line 438: 4√2/π = 1.8006326 ≥ 1.8006.
- Lower bound (lines 440–452): re-derived; the final constant is (2/(π√6))/(4√2B₀/π²) = π/(4√3B₀) = 0.0864683 (line 452), and
  2/(π√6) = 0.2598989 is the constant quoted in line 184.
- Upper bound (lines 455–472): 16ζ(3)/π² = 1.9487013 ≤ 1.9488 (line 461); √(16/3) + 2√1.9488 = 2.3094011 + 2.7919878 = 5.1013889 ≤ 5.1014 and
  2√3/π = 1.1026578 ≤ 1.1027 (lines 466–468); π/(2√2) = 1.1107207 ≤ 1.1108, 5.1014/(√2·1.8006) = 2.0033514 ≤ 2.0034,
  1.1027/(√2·1.8006) = 0.4330371 ≤ 0.4331 (line 470); 1.1108 + 2.0034 = 3.1142 ≤ 3.12 and 0.4331 ≤ 0.434 (line 472). The statement (line 112) uses
  log⁺(a/(2b)) throughout, consistently with the proof and the abstract (line 49).
- Corollary 1.4 (lines 116–118, 475): a > 2e^{C/0.0864} gives ρ(a,1) ≥ 0.0864·log(a/2) > C, and ρ(a,1) is a limit, so L_λ > C·L̃_λ for large λ.
- Corollary 1.5 (lines 124–130) and line 178: Theorem 1.2(ii) for the unit disc. The lattice points on the circle |k| = λ change the L¹(Q) norm by
  at most their number, which is λ^{o(1)}; so the weight given to them and the open/closed distinction do not affect the limit. The
  normalisation identity in line 178 is a change of variables.

### 3.5 §7, Theorem 1.7 (lines 534–636): VALID
(The independent derivations of items 7 and 8 belong to referee 2; I checked the proof as written.) (7.1); the signs and phases in the
two-term asymptotics (F6), which for the disc reduce to 1̂_D(rω) ≈ cos(2πr − 3π/4)/(πr^{3/2}); the constants c±; parts (a)–(c) and the ratio
bound 1 + (ρ_max/(πρ_min))^{1/2}.

### 3.6 §8, Proposition 1.8 (lines 638–646): VALID.

### 3.7 §9, numerics (lines 648–685)
- Table 2 agrees with `code/direct.txt` to within 2·10⁻⁴ (rounding). The disc products 0.584, 0.583, 0.584 and the values of (2.0705 − ·)λ^{1/2}
  lie in [0.543, 0.582] as stated. The ratios 1.6900 and 1.9114 are right. The increments 0.722, 0.710, 0.707, 0.705, 0.705 give
  0.705/log 4 = 0.5086 per unit of log t. The ratio increments per unit of log t are 0.0438 (t = 1 → 4) and 0.1597 (t = 256 → 1024).
  The heuristic constants are 2√2/π^{3/2} = 0.5079491 and √π/(2B₀) = Γ(¾)/(2Γ(¼)) = 0.1689946. The rotated-ellipse ratios 1.164 and 1.424 are right.
- One sentence of line 681 is false as worded (R1): the increment 0.04 lies outside [0.0864, 0.434], and that window bounds
  liminf/limsup of ρ(t,1)/log t as t → ∞ (as line 714 says correctly), not the increments at finite t.

## 4. Wording, credits, novelty, open problems

### 4.1 Wording and status
Theorems 1.2, 1.3, 1.6, 1.7, Proposition 1.8 and Corollaries 1.4, 1.5 are stated unconditionally and are proved in full (§§2–3 of this report).
The value 0.16899 appears only as a question (Problem 10.3) and as "A heuristic (not a proof)" (line 681). The numerics are presented as
numerics, and Theorem 1.2(i), the moment bounds and Proposition 1.8 are called routine or elementary (line 186). Nothing is overstated apart
from the sentence in R1.

### 4.2 The reading of the question (lines 66–89; Remark 1.9, line 172)
The quotation is verbatim (§5.1). The argument for the absolute-constants reading is faithful to the source:
- the W-dependent comparison was known for polygons before [NP] (items 1) and 2) of §0), so "In particular …" adds the absoluteness, and
  "the same" refers to it;
- λ₀ may depend on W, as in [NP];
- the reformulation through inf_W liminf and sup_W limsup is equivalent.

Remark 1.9 lists the other readings and says correctly what is and is not decided under each.

### 4.3 Credits
All the required credits are present:

| Credit | Where |
|---|---|
| Babenko 1971 preprint and 2018 translation | line 176 (quote from [Ba, §2, Remark 2]); [Ba] |
| Shapiro 1975 | line 176; [Sh] |
| Liflyand 2006 survey, 2018 preface | line 176; [Li06], [Li18] |
| Il'in 1968; Il'in–Alimov 1971 | line 176 |
| Podkorytov 1977; A. A. and V. A. Yudin 1977; Liflyand–Podkorytov–Skopina 2026 | line 184 |
| Podkorytov 1984 | line 699 |
| Yudin 1975; Liflyand–Ramm–Zaslavsky 1996 | lines 176, 184 |
| Hlawka 1950, Herz 1962 (F6) | line 184 |
| Erdős–Turán, van der Corput, Bessel asymptotics, Poisson summation | line 184 and (F1)–(F5) |

Two credits need precision:
- **R2:** the location of the remark in [LPS] is wrong.
- **R3:** the hypothesis of Yudin's theorem is missing.

One relevant known result is missing: the Gutierrez Gonzales 1993 lower bound (R4).

### 4.4 Novelty (lines 178, 186)
"As far as we can tell, the following are new …" is justified:
- The existence of the limit for circular partial sums is called the main open problem in [Li06] (§0.6 and after Theorem 2.2) and in
  [Li18] (2018); I checked these quotes.
- [LPS] (2026) leave the sharp lower estimate for diagonal dilations open.
- The literature search in `targets/dirichlet-convex/audit_hostile.md` §6 found nothing later, and nothing in the full texts I read
  (`kkr.tex`, [Ba], [Li06], [Li18], [LPS]) contradicts the claim.
- The Gutierrez Gonzales bound (R4) has order λ^{1/2}, with no factor log(a/b), so it does not affect the novelty of the lower bound in
  Theorem 1.3.
- For Theorem 1.7 the paper claims only the comparison constants as new, which is appropriately modest.

### 4.5 Open problems (§10)
- Problem 10.1 (the lower inequality) and Problem 10.5 (Babenko–Shapiro for m ≥ 3 or α > 0) are presented as open, and line 724 says "we
  make no claim beyond Corollary 1.5". Line 714 states correctly what Theorem 1.3 gives for Problem 10.3.
- The discussion after Problems 10.1 and 10.2 omits a known result. By [Li06, Theorem 1.4], Gutierrez Gonzales proved
  L_N(W) ≥ C·N^{1/2}∫₀^{2π}ρ(φ)^{1/2}dφ for every planar convex set and all large N. Here ρ(φ) is the radius of curvature at the boundary
  point with outer normal (cos φ, sin φ), and liminf N^{−1/2}L_N = 0 forces ρ = 0 a.e. ([Li06] normalises W ⊂ [−π, π]²; scaling removes
  this for integer N.) Two consequences:
  - For every convex W with ρ not a.e. zero and L̃_λ(W) = O_W(λ^{1/2}), [Gu] gives liminf_{N→∞} L_N(W)/L̃_N(W) > 0 along integers N.
    That is the lower half of Problem 10.2 for such W, including domains outside the three classes named in line 708 and
    Remark 1.9(1) (for example {x₁⁴ + x₂⁴ ≤ 1}, if L̃_λ = O(λ^{1/2}) there).
  - For domains such as {x₁⁴ + x₂⁴ ≤ 1} (line 699) positivity of liminf L/L̃ is then not open; what is open is the constant 1 (and
    uniformity). This is R4; see also O8.

## 5. Citations and the source quotation

### 5.1 The quotation of [NP] (lines 70–80)
- The quotation is identical (up to whitespace) to `NOTE.md` §1 and to `kkr.tex` lines 1555–1567 (archived file, 1573 lines,
  md5 cb6810181e5f0008c6c37b22b01bcee4).
- The misprint ∬_{[−1/2,1/2]} is in line 1559 of the source and is flagged in line 80.
- The locations are right: §0 starts at line 409, items 1) and 2) are at lines 443–460, the §6 title "What to do with an arbitrary polygon"
  is at line 1206, and Proposition 2 is at line 1503 with parts I–III; the quoted paragraph follows part III.
- The paraphrase in line 66 is faithful.

### 5.2 Other quotations
- [Ba, §2, Remark 2] (English translation): exact.
- [Li06, §0.6]: exact, including "(see discussion after Theorem 2.2)" and "(see Section 1)". The quote after Theorem 2.2 is exact too, and
  [Ba2] there is Babenko's preprint.
- [Li18]: both quotations are exact, except that the second drops its final "?" (O4). [8] is Shapiro's paper and (3.1) is the two-sided
  bound. [Li18] attributes the lower estimate to [3] (Il'in) and the upper one to [4] (Il'in–Alimov) and Babenko's preprint, as line 176 does.

### 5.3 Theorem numbers and hypotheses
- [Li06, Theorem 1.1] (two-sided bound for spherical sums, constants depending on n) and [Li06, Theorem 2.2] ([I, Ba2, IA]; Bochner–Riesz
  means, 0 ≤ α < (n−1)/2): correct.
- [Li06, Theorem 1.2] is Podkorytov's bound O(√(N₂⋯N_n)(1 + ln(N₁/N₂))) for sets with interval sections. [Li06] attributes it to [P0],
  which is Podkorytov, Vestnik LGU 1977 no. 7, 79–84, i.e. [Po77]: correct. As printed it allows N₂ ≥ 0, but it needs N₂ ≥ 1, which is
  the 1 ≤ R₁ of [LPS, Corollary 2] (O6).
- [Li06, Theorem 6.1] ([P5] = [Po84]): convex domains with Lebesgue constants of order log^p for every p > 2. Correct.
- [YY, Corollary 2]: [LPS] cite "[15, Cor.2]" ([15] = A. A. and V. A. Yudin 1977) for the same bound. Consistent.
- [LPS, Corollary 2]: B ⊂ [0,R₁]×⋯×[0,R_d] with 1 ≤ R₁ ≤ ⋯ ≤ R_d and interval sections; in dimension two L_B ≤ C√R₁(1 + ln(R₂/R₁)); [LPS] say
  it is proved in their [11] = Podkorytov 1977. Correct.
- [LPS, Proposition 1]: the integral over |x_j| ≤ 2πR_j of |∫_{|u|≤1}e^{i⟨x,u⟩}du| is ≍ √(R₁⋯R_{d−1}) with absolute constants. Correct.
- **"At the end of §2 of [LPS]" (line 184) is not a valid location.** The sections of [LPS] are not numbered: Introduction; Upper estimates
  (with subsections Known results and Main result); Sharpness: analysis and discussion. The remark is the penultimate paragraph of the last
  section: "On the other hand, the logarithmic factor in the latter may be necessary. … Hence, a sharp lower estimate is open even for the
  case where B is the unit ball, and as R, we consider the family of diagonal matrices in Example 2." The paraphrase is faithful, the
  location is not (R2). `STATUS.md` lines 34, 98 and 119 repeat "end of §2".
- **Yudin [Yu75] (line 184).** [Li06, §1.2] and [LPS, Theorem 3] both record the theorem for balanced sets (δx ∈ B whenever x ∈ B and
  |δ| ≤ 1) whose boundary has finite upper Minkowski measure. The domains of Theorem 1.7 need not be balanced (no central symmetry is
  assumed). [Li06, Theorem 4.1] (Colzani and Soardi, Trans. Amer. Math. Soc. 266 (1981), 617–627) has no such restriction: it covers every
  open bounded S with ∂S of finite upper Minkowski measure. For the indicator (m = 0, γ = ½, p = 1 < p_c = 4/3) it gives
  ‖L_N‖₁ ≤ C·N^{1/2} (R3).
- [LRZ]: the [LRZ] lower bound is [Li06, Theorem 4.2] in §4; §1 contains the earlier Theorem 1.3 ([L2,3]) with a pointer to Theorem 4.2.
  "see [Li06, §1]" is acceptable; O7.
- [CP, Corollary 7.8] and [CP, Lemma 6.5] (line 697), checked against `paper/polygon-lebesgue/main.pdf` (status FINAL):
  - Corollary 7.8 holds for every polygon and every real λ ≥ 3, with remainder O_W(log λ log log λ).
  - Lemma 6.5 gives (2s/π³)log²λ + O_W(log λ) for s sides, no two of them parallel.

  Both correct; the title of [CP] matches.
- Bibliographic data: [Il], [IA], [Sh], [Yu75], [YY], [Po77], [Po84] and [LRZ] agree with the reference list of [Li06], and [Po77], [Yu75], [YY]
  also with that of [LPS]. [Li06] is "Online Journal of Analytic Combinatorics, Issue 1 (2006), # 5". The five DOIs ([Ba], [Li18], [LPS],
  [Sh], [Li06]) resolve to the right articles (checked 2026-12-07).

## 6. Build, metadata, code
- **Build:** three pdflatex passes on a copy in `/tmp/audit1_build` exit with status 0. The final log has no warning, no undefined
  reference or citation, and no overfull or underfull box. Auxiliary files exist only in `/tmp`; the paper directory has none.
- **The committed PDF is current.** With SOURCE_DATE_EPOCH set to 2026-12-07 09:19:08 UTC and FORCE_SOURCE_DATE=1 the rebuild is
  bit-identical to `main.pdf` (md5 a70506fb…). Without them the extracted text is identical.
- **Metadata:** pdfinfo gives Title = the paper's title, Author = "Curated by Paata Ivanisvili", empty Creator and Producer, and 19 pages.
  - Line 43 is `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, with no address, e-mail or affiliation.
  - The PDF shows the author line exactly so on page 1 and in the running heads: 11 occurrences, never upper-cased.
- **Acknowledgment (line 727):** identical, character for character, to the closing line of all 41 other papers in `paper/`.
  `main.tex` contains no other company or product names.
- **Code:** `code/constants.py` and `code/direct.py` were rerun single-threaded (taskset -c 0; OMP/OPENBLAS/MKL threads = 1) from copies in
  `/tmp`. Both outputs are identical to `constants.txt` and `direct.txt`; `direct.py` takes 18 s.
- **My own checks:**
  - Going from oversampling 8 to 16 changes L_λ by 1.4·10⁻⁴ and 1.7·10⁻⁵ (relative), consistent with "at most 1.5·10⁻⁴ in relative
    terms" (line 652).
  - The brute-force value differs from oversampling 8 by 9.4·10⁻⁵ relative but 4.4·10⁻⁴ absolute, so "agrees to 10⁻⁴" holds only in
    relative terms (O3).
  - Oversampling 4 vs 8 differs by up to 6·10⁻⁴.
- **Hygiene:** `code/` contains only the four committed files; scratch files are in `/tmp` and `code_audit1/` (one file, 1.2 kB).

## 7. Verdict

**PASS WITH MINOR REVISIONS.**

Independent derivations: item 1 (Theorem 1.2 for every orientation) **VALID**; item 2 (Theorem 1.6(a), (6.1), (6.2)) **VALID**; item 3
(Theorem 1.6(b), Lemma 6.1, the √2 example) **VALID**; item 6 (Lemma 2.1) **VALID**. The verified core and §§5, 7, 8 are correct as written.

### Required changes
- **R1 (line 681).**
  - Replace: "The increments of the ratio per unit of $\log t$ increase from $0.04$ (between $t=1$ and $t=4$) to $0.16$ (between $t=256$
    and $t=1024$), well inside the window $[0.0864,0.434]$ of Theorem~\ref{thm:axis}."
  - With: "The increments of the ratio per unit of $\log t$ increase from $0.04$ (between $t=1$ and $t=4$) to $0.16$ (between $t=256$ and
    $t=1024$); the last value lies well inside the window $[0.0864,0.434]$ that Theorem~\ref{thm:axis} gives for the $\liminf$ and the
    $\limsup$ of $\rho(t,1)/\log t$ as $t\to\infty$."
- **R2 (line 184).**
  - Replace: "At the end of \S2 of \cite{LPS} the authors remark"
  - With: "At the end of the last section of \cite{LPS} (``Sharpness: analysis and discussion''; the sections of \cite{LPS} are not
    numbered) the authors remark".
  - Also update `STATUS.md` (lines 34, 98, 119) accordingly.
- **R3 (line 184).**
  - Replace: "(upper bounds: Yudin \cite{Yu75}; lower bounds:"
  - With: "(upper bounds: Yudin \cite{Yu75} for balanced domains, that is, $\delta x\in W$ whenever $x\in W$ and $|\delta|\le1$, and
    Colzani and Soardi \cite{CoS} for every bounded open set whose boundary has finite upper Minkowski content, see \cite[\S1.2 and
    Theorem~4.1]{Li06}; lower bounds:"
  - Add between [Ba] and [CP]:
    `\bibitem[CoS]{CoS} L.~Colzani and P.~M.~Soardi, \emph{$L^p$ norms of certain kernels on the $N$-dimensional torus}, Trans. Amer.
    Math. Soc. \textbf{266} (1981), no.~2, 617--627, \url{https://doi.org/10.1090/S0002-9947-1981-0617555-7}.`
    (data from the DOI metadata record; scope as recorded in [Li06, Theorem 4.1]).
  - Acceptable alternative without a new reference: "(upper bounds: Yudin \cite{Yu75} for balanced domains, see \cite[\S1.2]{Li06};
    for the other domains of Theorem~\ref{thm:smooth} they follow from (F6) and Theorem~\ref{thm:smooth}(c); lower bounds:". In that
    case also delete "In Theorem~\ref{thm:smooth} the orders are classical, as said above;" in line 186 or qualify it "for balanced
    domains".
- **R4 (lines 697, 699, 708, bibliography): cite the Gutierrez Gonzales lower bound.**
  - (a) In line 697, after "In all our computations $L_\lambda>\tL_\lambda$ (Section~\ref{sec:numerics})." insert: "Gutierrez Gonzales
    \cite{Gu} proved that $L_N(W)\ge CN^{1/2}\int_{S^1}\rho(\omega)^{1/2}\dd\omega$ for every convex body $W$ and all sufficiently large
    $N$, with a constant $C>0$, where $\rho(\omega)$ is the radius of curvature of $\partial W$ at the point with outer normal $\omega$,
    defined for almost every $\omega$ (see \cite[Theorem~1.4]{Li06}). This bounds $L_N(W)$ below by a multiple of $N^{1/2}$ unless
    $\rho=0$ almost everywhere, but it does not compare $L_N(W)$ with $\tL_N(W)$."
  - (b) In line 699, replace "The simplest open cases are" with "The simplest cases in which the inequality with $c=1$ is open are".
  - (c) In line 708, after "with $C^\infty$ boundary of positive curvature." insert: "For the lower half see also the bound of \cite{Gu}
    quoted after Problem~\ref{prob:lower}."
  - (d) Add after [DLMF]:
    `\bibitem[Gu]{Gu} E.~Gutierrez Gonzales, \emph{A lower bound for two-dimensional Lebesgue constants}, Vestnik S.-Peterburg. Univ.
    Ser.~I Mat. Mekh. Astronom. 1993, no.~2, 119--121 (Russian); English transl. in Vestnik St. Petersburg Univ. Math. \textbf{26}
    (1993), no.~2, 69--71.`
    (data: zbMATH 0831.42004 and the reference list of [Li06]; the spelling "Gonzales" is as in both; I could not consult the paper itself.)

### Optional suggestions
- **O1 (Theorem 1.6(a), line 137; proof ending at line 502).** The exact angular integral ∫_{S¹}h^{−3} ≤ 2π/(ab²) (§1.3) gives the sharper
  ρ ≤ 1.1108 + 0.4432(a/b)^{1/2}.
- **O2 (Theorem 1.6(b), lines 518–530).** A centred range of j, with J = ⌈|v₁|(a/b)^{1/2}⌉, gives H ≤ (ab)^{1/2}(¾ + 17/(16γ)) (§1.4).
  This removes the factor |v₁|^{−3/2} from the constant, under the same hypothesis.
- **O3 (line 652).** "agrees to $10^{-4}$" → "agrees to $10^{-4}$ in relative terms"; the absolute difference is 4.4·10⁻⁴.
- **O4 (line 176).** End the second [Li18] quotation with its "?": "…of $\Lambda(N,\alpha)/N^{\frac{m-1}2-\alpha}$?''".
- **O5 (line 243).** Say why the set is closed: "(closed in $U$ because all derivatives of $F$ vanish at a limit point of such points,
  so that $F$ vanishes near it by analyticity)".
- **O6 (line 184).** Podkorytov's bound needs $\lambda b\ge1$ (as in [LPS, Corollary 2], 1 ≤ R₁). As stated it fails when λb → 0 with λa
  fixed, although the consequence for ρ(a,b) is unaffected.
- **O7 (line 184).** "see \cite[\S1]{Li06}" → "see \cite[Theorems~1.3 and 4.2]{Li06}".
- **O8 (§10).** It may be worth checking whether [Gu] settles part of Problem 10.1 for some classes of domains. If its constant is
  absolute and L̃_λ(W) ≤ C′λ^{1/2}∫ρ^{1/2}(1 + o(1)) with an absolute C′, the two together would give the lower inequality with the
  absolute constant C/C′. For domains such as {x₁⁴ + x₂⁴ ≤ 1} the second bound should follow from (F6) away from the flat points.
  Podkorytov's 1991 almost-everywhere asymptotics for convex curves ([P7] in [Li06]) may be relevant.

## Re-review (round 1)

Re-reviewed files: `main.tex` (md5 000ea833fd9f7934056fb1c0faf75301, 816 lines), `main.pdf` (md5 eabbffc6cd6d582d819e1cd70a422479,
19 pages), `REVISIONS.md` and `STATUS.md`. I compared `main.tex` with the audited version (md5 36407df2…) by a line diff. Line numbers in
this section refer to the new `main.tex`. Of referee 2's report I read only its list of changes (§8), not its re-review. Scratch work is
in `/tmp/rr1/`.

**Verdict: PASS.** No required change remains. The strengthened Theorem 1.6(a) is fully justified (VALID). The bound of [Gu] is quoted
in the form that [Li06, Theorem 1.4] prints, with the integral squared, and the paper uses it consistently.

### R.1 Theorem 1.6(a) with 0.45 instead of 0.60: VALID
The strengthening is my optional suggestion O1, which rests on §1.3 of this report. I re-derived the key estimate before reading the new
proof.

*Own derivation.* Let E be a centred ellipse with semi-axes a ≥ b along orthonormal directions u, v. Let
h(ξ) = (a²(ξ·u)² + b²(ξ·v)²)^{1/2} and A = (ab/π)h^{−3/2}.
1. Pointwise √(x+y) ≤ √x + √y and the Cauchy–Schwarz inequality on Q (|Q| = 1) give 𝒮(E) ≤ ∫_Q A + (∫_{R²∖Q} A²)^{1/2}, because the
   squares Q + n, n ≠ 0, tile R²∖Q up to null sets. Here ∫_Q A = (π/2)Λ̃(E).
2. Key estimate. If ξ ∉ Q, then |ξ| ≥ |ξ|_∞ > ½. In polar coordinates ξ = r(cos s·u + sin s·v) (Jacobian r), h = r·g(s) with
   g(s)² = a²cos²s + b²sin²s. Hence
   ∫_{R²∖Q} h^{−3} ≤ ∫_{1/2}^∞ r^{−2} dr · ∫_0^{2π} g^{−3} ds = 2∫_0^{2π} g^{−3} ds.
   Since a ≥ b, g ≥ b. Moreover ∫_0^{2π} g^{−2} ds = 4∫_0^∞ dt/(a² + b²t²) = 2π/(ab), with t = tan s. Hence ∫_0^{2π} g^{−3} ≤ 2π/(ab²)
   and ∫_{R²∖Q} h^{−3} ≤ 4π/(ab²). (Exactly, ab²∫_0^{2π} g^{−3} = 4E(k) with k² = 1 − b²/a², and E(k) ≤ π/2.) Therefore
   ∫_{R²∖Q} A² = (ab/π)²∫_{R²∖Q} h^{−3} ≤ 4a/π.
3. By Theorem 1.2(iii), Λ(E) ≤ 𝒮(E)/√2. By (6.1), Λ̃(E) ≥ (4√2/π)b^{1/2} for every orientation (verified in §1.3). So
   ρ(E) = Λ/Λ̃ ≤ π/(2√2) + (4a/π)^{1/2}/(√2·(4√2/π)b^{1/2}) = π/(2√2) + (√π/4)(a/b)^{1/2} = 1.110721… + 0.443113…·(a/b)^{1/2},
   which is at most 1.12 + 0.45(a/b)^{1/2}.

*Comparison with the new proof (lines 491–506).* The structure and every constant agree. The paper proves ∫_0^π g^{−3} ≤ π/(ab²) with the
substitution w = (a/b)cot s. I checked each step:
- the substitution maps (0, π) onto R;
- g² = b²sin²s·(1 + w²), sin²s = (1 + b²w²/a²)^{−1} and ds = −(b/a)sin²s dw;
- the resulting integrand is (ab²)^{−1}(1 + b²w²/a²)^{1/2}(1 + w²)^{−3/2};
- its bound by (ab²)^{−1}(1 + w²)^{−1} uses b ≤ a, and is the inequality g ≥ b written in the new variable.

All roundings go in the safe direction:
- 2/√π = 1.1283792 ≤ 1.1284;
- 1.8006 ≤ 4√2/π = 1.8006326, a lower bound used in a denominator;
- 1.1284/(√2·1.8006) = 0.4431297 ≤ 0.4432;
- π/(2√2) = 1.1107207 ≤ 1.1108.

The proof uses only Theorem 1.2(iii) and (6.1), both verified in round 0.

*Numerics (mpmath, 25 digits).*
- For a/b = 1, 1.5, 2, 4, 16, 64, 1024, the values of ab²∫_0^{2π} g^{−3} are 6.2831853, 5.28848, 4.84422, 4.28921, 4.02862, 4.00246 and
  4.0000149. They equal 4E(k) and are at most 2π.
- Without enlarging R²∖Q to {|ξ| ≥ ½}, the values of ab²∫_{R²∖Q} h^{−3}, maximised over seven orientations, are 11.3137, 9.6148, 8.9443,
  8.2462, 8.0156, 8.00098 and 8.000004. All are below 4π = 12.566.
- The new §6 lines of `code/constants.py` print the same angular values for a/b = 1, 4, 64, 1024.

*Consistency.* The constant appears only in the statement (line 137). No "0.60", "0.5947" or "1.5142" remains in `main.tex`, and the row
for Theorem 1.6(a) in `STATUS.md` is updated. No reversion is needed.

### R.2 The bound of Gutierrez Gonzales [Gu]: the squared form is correct, and its use is consistent
I read [Li06, Theorem 1.4] (p. 19) on the rendered page image, not only in the text layer. It says: "Assume that a convex set B is
included into T². Then for sufficiently large N the inequality ‖S_{NB}‖ ≥ CN^{1/2}(∫_T √ρ(φ) dφ)²". The integral is squared.

My report quoted the bound with the first power (§4.5 and R4(a)) and said that scaling removes the hypothesis B ⊂ T². That was a
misquotation, and the reviser's text is right.
- The squared form is not scale-invariant. Replacing W by tW multiplies (∫ρ^{1/2})² by t, while L_N(tW) = L_{tN}(W) grows like t^{1/2}.
  That is why the hypothesis B ⊂ T² is needed. Scaling by an integer factor recovers only the qualitative bound L_N(W) ≥ c_W N^{1/2} for
  larger W.
- For B ⊂ T² the squared form is the weaker one. Indeed ∫ρ^{1/2} ≤ (2π∫ρ)^{1/2} ≤ (2π·8π)^{1/2} = 4π, because ∫ρ dφ is at most the
  perimeter of ∂B, which is at most 8π. So the paper's statement is true whichever form [Gu] itself contains. I could not consult [Gu]
  itself.

Use in §10:
- Lines 701–705, after Problem 10.1, quote the bound "according to [Li06, Theorem 1.4]". They restrict it to convex bodies
  W ⊂ (−π,π)² with 0 ∈ int W, which is a special case of the survey's hypothesis. They keep "for all sufficiently large N", "a constant
  C > 0", the survey's definition of ρ, and the absence of smoothness assumptions. ‖S_{NB}‖ is L_N(B) in the paper's normalisation
  (checked in round 0).
- "This bounds L_N(W) from below by a multiple of N^{1/2} unless ρ = 0 almost everywhere" is correct, because (∫ρ^{1/2})² > 0 exactly
  when ρ is not a.e. zero.
- "It does not compare L_N(W) with L̃_N(W)" is correct. Because the bound is not scale-invariant, it cannot give the absolute constant
  asked for in Problem 10.1.
- Line 716, under Problem 10.2 ("For the lower half see also the bound of [Gu] quoted after Problem 10.1"), is a pointer and adds no
  claim.
- Line 707 ("The simplest cases in which the inequality with c = 1 is open are") is as in my R4(b).

My optional suggestion O8 assumed the first-power form with an absolute constant, so it lapses. Declining it was right.

### R.3 New and corrected references
- **[CoS]** (lines 742–744): Trans. Amer. Math. Soc. 266 (1981), no. 2, 617–627. This agrees with the DOI record of
  10.1090/S0002-9947-1981-0617555-7 and with zbMATH 0503.42019, including the title "L^p norms of certain kernels on the N-dimensional
  torus". I checked the citation in the article itself, using an archived copy of the publisher's PDF (10 pages, kept in `/tmp`):
  - The introduction (p. 617) says that Yudin [12] proved ‖F_R‖₁ = O(R^{(N−1)/2}) "if f is the characteristic function of a closed
    balanced set C, whose boundary has finite upper Minkowski measure". This supports line 184, "Yudin for balanced sets … with boundary
    of finite upper Minkowski measure".
  - Example 1 (p. 619): if S is open and bounded and its boundary has finite upper Minkowski measure, then 1_S satisfies (3)–(6) with
    n = α = β = 0 ("This example corresponds to the case considered by Yudin [12]"). Condition (7) is imposed only when n ≥ 1.
  - Theorem 1(a) has γ = min(1, α + ½, β + 3/2) = ½ and, for N = 2, p_f = 2N/(N + 2(n + γ)) = 4/3. For p = 1 it gives
    ‖F_R‖₁ ≤ A·R^{1/2}.
  - So "[CoS, Theorem 1 and Example 1] for all bounded open sets" is exact.
- **[Gu]** (lines 750–752) agrees with zbMATH 0831.42004 and with the reference list of [Li06].
- **[Yu75]** (line 809): the DOI 10.1007/BF01149012 resolves to V. A. Yudin, "Behavior of Lebesgue constants", Math. Notes 17, no. 3,
  233–235 (1975). zbMATH 0321.42016 and reference [12] of [CoS] give the same pages. [Li06] gives 369–374 for the translation, which is
  wrong, and the same Russian pages, 401–405, as the paper. The correction is right.

### R.4 Checks (a)–(e)
**(a) Required changes of both reports.** All are applied correctly and completely.
- A1-R1 (line 685) is applied verbatim.
- A1-R2 and A2-R1 (line 184) are merged into one sentence in referee 2's wording, with "in the penultimate paragraph of its last
  section". This matches the text of [LPS], checked in round 0.
- A1-R3 (line 184) gives Yudin's bound for balanced sets, with the definition, and [CoS] for all bounded open sets (see R.3).
- A2-R2 (line 184) adds "for a ≥ b and λb ≥ 1" and "with an absolute constant C".
- A1-R4(a)–(d) (lines 701–707, line 716 and the new bibitem) is applied with the correct squared form (see R.2).

**(b) Applied optional changes.** All are correct, and the only new mathematical claim is Theorem 1.6(a) (R.1).
- A1-O3 (line 656) is supported by `code/direct.txt`: 4.646572 against 4.646136 is 0.94·10⁻⁴ in relative terms.
- A1-O4 (line 176) is applied.
- A1-O5 (line 243): the argument is now complete, since the set of points near which F vanishes is open, nonempty and closed in the
  connected set U.
- A1-O6 is applied as part of A2-R2.
- A1-O7 is applied in referee 2's form, "see [Li06, §1 and Theorem 4.2]". The reason is sound: [Li06, Theorem 1.3] is Liflyand's own
  result, and the sentence does not name him.
- A2-O1 (lines 160 and 701), A2-O2 (line 477) and A2-O3 (lines 160 and 420) are applied.
- A2-O4 (lines 117 and 475) is correct: for C ≥ 0, a > 2e^{C/0.0864} ≥ 2 > b = 1, and the proof gives ρ(a,1) ≥ 0.0864·log(a/2) > C.
- A2-O7 (line 184), "for convex W also Podkorytov's bound above", is correct: the sections of a convex set are intervals, and λb ≥ 1 for
  large λ.

**(c) Declined items.** The reasons are sound.
- A1-O2 would improve only a constant, at the cost of rewriting a statement and its proof.
- A1-O8 rests on a wrong premise (see R.2).
- A2-O5 would replace a verified argument with no gain.
- A2-O6 would add a statement that no result needs.

**(d) Build and metadata.**
- Three pdflatex passes on a copy in `/tmp` all exit with status 0. The log has no warnings, no undefined references and no overfull or
  underfull boxes. The PDF has 19 pages.
- A rebuild with SOURCE_DATE_EPOCH set to the committed CreationDate (2026-12-07 10:35:07 UTC) and FORCE_SOURCE_DATE=1 is bit-identical
  to the committed `main.pdf` (md5 eabbffc6…). So the committed PDF is current.
- pdfinfo shows Author "Curated by Paata Ivanisvili" and an empty Creator and Producer. The `\author` line (line 43) is unchanged.
- The paper directory contains no auxiliary files.
- The writing rule of `targets/ROLES.md` holds. Apart from the standard acknowledgment (line 735), which is unchanged and identical in 41
  other papers, `main.tex`, `STATUS.md` and `REVISIONS.md` name no company or product. A publisher in a bibliographic entry and the DOI
  registry named in `STATUS.md` are not technology companies, AI labs or their products.

**(e) Code.** I reran `code/constants.py` single-threaded (taskset -c 0, OMP/OPENBLAS/MKL_NUM_THREADS=1) from a copy in `/tmp`.
- It exits with status 0 after about 1 s, and its output is byte-identical to `code/constants.txt`.
- The new §6 lines give 6.28318530718, 4.28921088758, 4.00246366504 and 4.00001491121 for a/b = 1, 4, 64, 1024, together with
  2/√π = 1.1283791671 and 1.1284/(√2·1.8006) = 0.443129674492. These agree with my independent values in R.1.

**Note for the curator (not a change to the paper).** `STATUS.md` line 82 still says "to be re-checked" for the strengthened constant.
This re-review has checked it.
