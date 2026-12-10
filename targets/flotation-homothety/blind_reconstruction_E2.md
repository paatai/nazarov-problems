# Blind reconstruction E2 — flotation-homothety (N123), statement R3 only

Level: **2** (statement R3 of `blind_statements_E.md` plus the constructor's one-line strategy, no proof).
Read: `targets/ROLES.md`, `blind_statements_E.md`, `NOTE.md`, the paper `paper/flotation-homothety/main.tex`
(Lemma lem:multipliers, §ss:setup, Remarks rem:multipliers, rem:conditional). Not read: `constructor_E.md`, `code_E/`,
`audit_hostile_E.md`, `code_hostile_E/`, `blind_reconstruction_E.md`, `code_blind_E/`, the fifth and later passes of `AUDIT.md`.
Code: `code_blind_E2/` (`certify.py` rigorous, `explore.py` and `evidence.py` evidence only).

**Result: R3 PROVED (VALID), no extra hypotheses.** C_L(κ) = 2/cos(κ/16) + B₀(κ) + B₂(κ) (explicit integrals, §3);
closed form C_L(κ) ≤ 9.557/κ² on (0, ½], κ²C_L^{cf}(κ) → 8.44116 (§4); **C_L(0.091) ≤ 1016.58** (ball arithmetic, §5),
below the claimed 4478.3. Lower bound: every admissible constant is ≥ 1/(1 − sinc κ) ≥ 6/κ² (724.85 at κ = 0.091, §6);
numerically the optimal constant at κ = 0.091 is ≈ 870–930 (§7).

## 0. Statement (R3)
For 0 < κ ≤ ½ and 0 < λ ≤ sin(κ/16), let N₀ = ⌈κ/λ⌉. If G ∈ C(T) is π-periodic with Ĝ_k = 0 for |k| ≤ N₀, then
‖G‖_∞ ≤ C_L(κ)‖L_λ G‖_∞, with C_L(κ) explicit and of order κ⁻² as κ → 0. (Claimed: C_L(0.091) ≤ 4478.3.)

Here β₀ = arcsin λ ∈ (0, κ/16], and (Lemma lem:multipliers(c))
L_λ f(θ) = cos β₀ · f(θ) + (1/(2λ)) ∫_{θ+π/2−β₀}^{θ+π/2+β₀} f(β) dβ.

## 1. Plan (my route; differs from the level-2 hint)
1. Write L_λ = c·I + s·S∘A_{β₀} with c = cos β₀, s = β₀/sin β₀, S = translation by π/2, A_{β₀} = average over [θ−β₀, θ+β₀].
   For even k: m_k = c + (−1)^{k/2} s sinc(kβ₀).
2. Split a π-periodic function into its k ≡ 0 and k ≡ 2 (mod 4) parts with P₀ = (I+S)/2, P₂ = (I−S)/2 (sup-norm ≤ 1).
3. On each class the inverse multiplier is 1/c + ψ_j(kβ₀) with ψ_j ∈ H¹(R) (after modifying ψ₂ on |x| < κ, where no
   frequency of G lives). Poisson summation (transference) + Carlson's inequality ‖ψ̌‖_{L¹(R)} ≤ (‖ψ‖₂‖ψ′‖₂)^{1/2}
   bound the sup-norm operator norms. No Neumann series is needed: the tail of ψ_j is O(1/x) and is in H¹.
4. Uniformity in β₀ ∈ (0, κ/16] via pointwise majorants of |ψ_j|, |ψ_j′| that do not depend on β₀.
5. Lower bound: single modes give C_L(κ) ≥ 1/(1 − sinc κ) ≥ 6/κ².

## 2. Notation and elementary facts
Throughout, 0 < κ ≤ ½, 0 < λ ≤ sin(κ/16), β₀ = arcsin λ ∈ (0, κ/16], and
- c = cos β₀, s = β₀/sin β₀ ≥ 1; c_κ = cos(κ/16) ≤ c ≤ 1, s̄_κ = (κ/16)/sin(κ/16) ≥ s (x/sin x is increasing on (0, π/2));
- σ(x) = sin x / x (σ(0) = 1), g(x) = sin x − x cos x, so σ′(x) = −g(x)/x²;
- δ_κ = κ²/384, D_κ(x) = 1 − σ(x) − δ_κ.

Facts used (all elementary):
- **(F1)** σ is even, σ ≤ 1, σ is decreasing on [0, π] with σ(π) = 0, |σ(x)| ≤ 1/|x|, and 1 − σ(x) ≥ x²/6 − x⁴/120,
  1 − σ(x) ≤ x²/6 (from x − x³/6 ≤ sin x ≤ x − x³/6 + x⁵/120 for x ≥ 0).
- **(F2)** g(0) = 0 and g′(x) = x sin x, so g is increasing on [0, π] and g ≥ 0 there; and
  |g(x)| ≤ ∫_0^x t|sin t|dt ≤ x³/3 for x ≥ 0. Hence |σ′(x)| = |g(x)|/x² ≤ x/3 for all x > 0.
- **(F3)** For x > 0: σ′ = cos x/x − sin x/x², σ″ = −sin x/x − 2cos x/x² + 2 sin x/x³, so
  |σ′(x)| ≤ 1/x + 1/x² and |σ″(x)| ≤ 1/x + 2/x² + 2/x³.
- **(F4)** For 0 ≤ δ < 1 the map t ↦ t²/(1 − t − δ)² is increasing on [0, 1 − δ).

**Lemma 1 (multipliers).** For f ∈ C(T) and even k, (L_λ f)^_k = m_k f̂_k with
m_k = c + (−1)^{k/2} s σ(kβ₀).

*Proof.* Lemma lem:multipliers (a), (c) of the paper: m_k = cos β₀ + (−1)^{k/2} sin(kβ₀)/(k sin β₀), and
sin(kβ₀)/(k sin β₀) = (β₀/sin β₀)·sin(kβ₀)/(kβ₀) = s σ(kβ₀). (Directly: (1/(2λ))∫_{π/2−β₀}^{π/2+β₀} e^{ikβ}dβ =
i^k sin(kβ₀)/(kλ), and i^k = (−1)^{k/2}.) The identity for general f ∈ C(T) is Fubini (L_λ is translation invariant and
bounded on C(T)). ∎

So on k ≡ 0 (mod 4) the multiplier is m⁽⁰⁾(kβ₀), and on k ≡ 2 (mod 4) it is m⁽²⁾(kβ₀), where
m⁽⁰⁾(x) = c + sσ(x), m⁽²⁾(x) = c − sσ(x).

**Lemma 2 (lower bound on the degenerate class).** For |x| ≥ κ: m⁽²⁾(x) ≥ s·D_κ(x) and D_κ(x) > 0.

*Proof.* s − c = (β₀ − sin β₀ cos β₀)/sin β₀ = (2β₀ − sin 2β₀)/(2 sin β₀) ≤ (2β₀)³/(12 sin β₀) = (2/3)β₀² s ≤ δ_κ s,
using sin y ≥ y − y³/6 and β₀ ≤ κ/16 (so (2/3)β₀² ≤ κ²/384). Hence m⁽²⁾ = s(1 − σ) − (s − c) ≥ s(1 − σ − δ_κ).
Positivity: for κ ≤ |x| ≤ π, by (F1), 1 − σ(x) ≥ 1 − σ(κ) ≥ κ²/6 − κ⁴/120 ≥ κ²(1/6 − 1/480) > κ²/384 (κ ≤ ½);
for |x| ≥ π, 1 − σ(x) ≥ 1 − 1/π > δ_κ. ∎

On the other class, for x ∈ [0, π] we have σ ≥ 0 and m⁽⁰⁾ ≥ c > 0; for |x| ≥ π, m⁽⁰⁾ ≥ c − s/π ≥ c_κ − s̄_κ/π > 0.6.

**Lemma 3 (Carlson's inequality + transference).** Let ψ : R → C be continuous, absolutely continuous on compact
intervals, with ψ, ψ′ ∈ L²(R), and let ε > 0. There is K ∈ L¹(T) with K̂(k) = ψ(kε) for every k ∈ Z and
(1/2π)∫_0^{2π}|K| ≤ (‖ψ‖₂‖ψ′‖₂)^{1/2} (L² norms on R with Lebesgue measure). Hence T_ψ F := K∗F
((K∗F)(θ) = (1/2π)∫K(θ−φ)F(φ)dφ) maps C(T) to C(T), has (T_ψF)^_k = ψ(kε)F̂_k, and ‖T_ψF‖_∞ ≤ (‖ψ‖₂‖ψ′‖₂)^{1/2}‖F‖_∞.

*Proof.* Let g ∈ L²(R) with ψ = ĝ, ĝ(ξ) = ∫g(t)e^{−iξt}dt in the Plancherel sense; then ‖g‖₂² = (2π)⁻¹‖ψ‖₂². Since
ψ ∈ H¹(R), the Plancherel transform of −it·g(t) is ψ′, so ‖tg‖₂² = (2π)⁻¹‖ψ′‖₂². By Cauchy–Schwarz with the weight
a + bt² (a, b > 0), using ∫_R dt/(a + bt²) = π/√(ab),
∫|g| ≤ (π/√(ab))^{1/2}(a‖g‖₂² + b‖tg‖₂²)^{1/2}; with b = 1, a = ‖tg‖₂²/‖g‖₂² this is (2π‖g‖₂‖tg‖₂)^{1/2}
= (‖ψ‖₂‖ψ′‖₂)^{1/2} (if ψ′ = 0 then ψ = 0). So g ∈ L¹(R); its Fourier integral is continuous and agrees a.e., hence
everywhere, with the continuous function ψ. Put K(θ) = (2π/ε)Σ_{j∈Z} g((θ + 2πj)/ε). The series converges in L¹(T),
(1/2π)∫_0^{2π}|K| ≤ ε⁻¹∫_R|g(θ/ε)|dθ = ‖g‖₁, and K̂(k) = ε⁻¹∫_R g(θ/ε)e^{−ikθ}dθ = ∫_R g(u)e^{−ikεu}du = ψ(kε)
(Poisson summation in its trivial L¹ form). The statements on T_ψ are Young's inequality and the convolution theorem. ∎

**Lemma 4 (residue classes).** For π-periodic F ∈ C(T) let (SF)(θ) = F(θ + π/2), P₀ = (I + S)/2, P₂ = (I − S)/2.
Since (SF)^_k = i^k F̂_k and i^k = (−1)^{k/2} for even k, P_j keeps exactly the coefficients with k ≡ j (mod 4);
‖P_jF‖_∞ ≤ ‖F‖_∞; P_j commutes with L_λ and with every Fourier multiplier; P₀ + P₂ = I. ∎

## 3. The theorem

Fix the even extension profile φ(y) = cosh(μy)/cosh μ on [−1, 1], μ = 21/20, and
a_φ = ∫_{−1}^{1}φ² = (1 + sinh(2μ)/(2μ))/cosh²μ ∈ [1.13335, 1.13336],
b_φ = ∫_{−1}^{1}φ′² = μ²(sinh(2μ)/(2μ) − 1)/cosh²μ ∈ [0.39226, 0.39227].
Define (all integrands are explicit elementary functions; D_κ > 0 on [κ, ∞) by Lemma 2):
- M_κ = σ(κ)/(c_κ D_κ(κ));
- I₂(κ) = M_κ² κ a_φ + (2/c_κ²)∫_κ^∞ σ(x)²/D_κ(x)² dx,  J₂(κ) = M_κ² b_φ/κ + 2∫_κ^∞ σ′(x)²/D_κ(x)⁴ dx;
- p_κ(x) = s̄_κσ/(c_κ(c_κ + s̄_κσ)), q_κ(x) = s̄_κ|σ′|/(c_κ + σ)² where σ = σ(x) ≥ 0, and
  p_κ(x) = s̄_κ|σ|/(c_κ(c_κ − s̄_κ|σ|)), q_κ(x) = s̄_κ|σ′|/(c_κ − s̄_κ|σ|)² where σ(x) < 0;
- I₀(κ) = 2∫_0^∞ p_κ², J₀(κ) = 2∫_0^∞ q_κ²;
- B_j(κ) = (I_j(κ)J_j(κ))^{1/4} (j = 0, 2), and **C_L(κ) = 2/cos(κ/16) + B₀(κ) + B₂(κ).**

**Theorem (R3).** Let 0 < κ ≤ ½, 0 < λ ≤ sin(κ/16), N₀ = ⌈κ/λ⌉. If G ∈ C(T) is π-periodic with Ĝ_k = 0 for |k| ≤ N₀,
then ‖G‖_∞ ≤ C_L(κ)‖L_λG‖_∞. Moreover:
- (i) (closed form) C_L(κ) ≤ C_L^{cf}(κ) (formula in §4), κ²C_L^{cf}(κ) is increasing in κ, and
  **C_L(κ) ≤ 9.557 κ⁻² for all κ ∈ (0, ½]**; lim_{κ→0} κ²C_L^{cf}(κ) = K((a_φ + 2/3)(b_φ + (8/5)(64/63)²))^{1/4} ≈ 8.4411
  with K = 128/21;
- (ii) **C_L(0.091) ≤ 1016.58** (rigorous ball arithmetic, §5); the closed form gives C_L(0.091) ≤ 1023.41;
- (iii) (lower bound, §6) every admissible constant satisfies C_L(κ) ≥ 1/(1 − sinc κ) ≥ 6/κ²; at κ = 0.091 this is
  ≥ 724.85. So the order κ⁻² is necessary, and the constant in (ii) is within a factor 1.41 of optimal.

*Proof of the main inequality.* Let F = L_λG ∈ C(T). Define
ψ₀(x) = 1/m⁽⁰⁾(x) − 1/c (x ∈ R);
ψ₂(x) = 1/m⁽²⁾(x) − 1/c for |x| ≥ κ, and ψ₂(x) = ψ₂(κ)φ(x/κ) for |x| < κ.
Both are even, continuous, and C¹ off {±κ} (m⁽⁰⁾ > 0 everywhere, m⁽²⁾ > 0 on |x| ≥ κ by Lemma 2); the L² bounds
below show ψ_j, ψ_j′ ∈ L²(R). With ε = β₀ let T_j = c⁻¹I + T_{ψ_j} (Lemma 3). Then
‖T_j‖_{C→C} ≤ 1/c + (‖ψ_j‖₂‖ψ_j′‖₂)^{1/2}.

Coefficients: if k ≡ 0 (mod 4), the symbol of T₀ at k is c⁻¹ + ψ₀(kβ₀) = 1/m_k. If k ≡ 2 (mod 4) and |k| > N₀, then
|k|β₀ > N₀β₀ ≥ (κ/λ)β₀ ≥ κ (because β₀ ≥ sin β₀ = λ), so the symbol of T₂ at k is c⁻¹ + ψ₂(kβ₀) = 1/m_k.
Since Ĝ_k = 0 for |k| ≤ N₀, the continuous functions T₀P₀F and P₀G have the same Fourier coefficients
((1/m_k)·m_kĜ_k for k ≡ 0 (mod 4), |k| > N₀, and 0 otherwise), so T₀P₀F = P₀G; likewise T₂P₂F = P₂G. Hence
G = T₀P₀F + T₂P₂F and, by Lemma 4,
‖G‖_∞ ≤ (‖T₀‖ + ‖T₂‖)‖F‖_∞ ≤ (2/c + (‖ψ₀‖₂‖ψ₀′‖₂)^{1/2} + (‖ψ₂‖₂‖ψ₂′‖₂)^{1/2})‖F‖_∞.
Since 1/c ≤ 1/c_κ, it remains to show ‖ψ_j‖₂² ≤ I_j(κ) and ‖ψ_j′‖₂² ≤ J_j(κ) for every β₀ ∈ (0, κ/16].

*Class 2.* For |x| ≥ κ: 1/m⁽²⁾ − 1/c = (c − m⁽²⁾)/(c m⁽²⁾) = sσ/(c m⁽²⁾) and (1/m⁽²⁾)′ = sσ′/(m⁽²⁾)². By Lemma 2,
c ≥ c_κ and s ≥ 1:
|ψ₂(x)| ≤ s|σ|/(c·sD_κ) ≤ |σ(x)|/(c_κD_κ(x)),  |ψ₂′(x)| ≤ s|σ′|/(s²D_κ²) ≤ |σ′(x)|/D_κ(x)².
In particular |ψ₂(κ)| ≤ M_κ, and on |x| < κ (substituting x = κy) ∫_{−κ}^{κ}ψ₂² ≤ M_κ²κa_φ and
∫_{−κ}^{κ}ψ₂′² ≤ M_κ²b_φ/κ. By evenness, ‖ψ₂‖₂² ≤ I₂(κ) and ‖ψ₂′‖₂² ≤ J₂(κ).

*Class 0.* ψ₀ = −sσ/(c m⁽⁰⁾), ψ₀′ = −sσ′/(m⁽⁰⁾)², m⁽⁰⁾ = c + sσ. Where σ ≥ 0: sσ/(c(c + sσ)) is increasing in s and
decreasing in c, so |ψ₀| ≤ p_κ; and c + sσ ≥ c_κ + σ, so |ψ₀′| ≤ s̄_κ|σ′|/(c_κ + σ)² = q_κ. Where σ < 0 (so x > π,
|σ| < 1/π): s|σ|/(c(c − s|σ|)) is increasing in s, decreasing in c, and c − s|σ| ≥ c_κ − s̄_κ|σ| > 0, so |ψ₀| ≤ p_κ,
|ψ₀′| ≤ q_κ. Hence ‖ψ₀‖₂² ≤ I₀(κ), ‖ψ₀′‖₂² ≤ J₀(κ). ∎

Remarks. (1) No frequency of G lies in |x| = |k|β₀ < κ, which is why ψ₂ may be modified there. The profile φ
(cosh, μ = 21/20) is the Euler–Lagrange optimum, to two digits, of the model quantity ((2/3 + a)(8/5 + b))^{1/4} for the
symbol 1/x² on |x| ≥ 1 (value 1.3761, versus 1.4372 for the constant extension); any other profile with φ(±1) = 1 is
also admissible. (2) The majorants depend on κ only, not on λ; this is where λ ≤ sin(κ/16) enters (through δ_κ).
Any β₀ ≤ ϑκ with (2/3)ϑ² < 1/6 − κ²/120 (e.g. ϑ ≤ 0.49) would also work, with δ = (2/3)ϑ²κ² and worse constants
(not used). (3) The level-2 hint's Neumann series / Bohr–Favard step is not needed: ψ_j(x) = O(1/|x|) and
ψ_j′(x) = O(1/|x|) as |x| → ∞, so ψ_j ∈ H¹(R) and one Carlson bound per residue class covers all frequencies at once.
The residue-class split is essential: the two classes have different symbols (m⁽⁰⁾ and m⁽²⁾), and only m⁽²⁾
degenerates (at x = 2β₀, i.e. k = ±2).

## 4. Closed form for all κ ∈ (0, ½]

Let K = 128/21 = 6·(64/63), K′ = 12(64/63)², γ = 0.0536, and D_*(x) = 1 − σ(x) − 1/1536.

**Lemma 5.** For every β₀ ∈ (0, κ/16]:
(a) for κ ≤ x ≤ 1: |ψ₂(x)| ≤ (K/c_κ)(x⁻² + γ) and |ψ₂′(x)| ≤ K′(x⁻³ + 2γx⁻¹ + γ²x); also M_κ ≤ K(1 + γκ²)/(c_κκ²);
(b) for x ≥ 1: D_κ(x) ≥ D_*(x) > 0.

*Proof.* (a) By (F1), 1 − σ(x) ≥ (x²/6)(1 − x²/20), and δ_κ = κ²/384 ≤ x²/384 = (x²/6)/64, so
D_κ(x) ≥ (x²/6)q(x) with q(x) = 63/64 − x²/20 ≥ 0.934. Write 1/q = (64/63)/(1 − u), u = (64/1260)x² ≤ 64/1260; then
1/(1 − u) = 1 + u/(1 − u) ≤ 1 + (64/1196)x² ≤ 1 + γx² (64/1196 = 0.053512…). So 1/D_κ(x) ≤ K(1 + γx²)/x². With σ ≤ 1 and
|σ′| ≤ x/3 (F2), the class-2 majorants of §3 give |ψ₂| ≤ 1/(c_κD_κ) ≤ (K/c_κ)(x⁻² + γ) and
|ψ₂′| ≤ (x/3)/D_κ² ≤ (x/3)·K²(1 + γx²)²/x⁴ = K′(1 + γx²)²/x³, since K²/3 = 12(64/63)² = K′. The bound for M_κ is the
first bound at x = κ. (b) δ_κ ≤ 1/1536 for κ ≤ ½, and D_* > 0 on [1, ∞) (as in Lemma 2). ∎

Expanding the squares and integrating over [κ, 1] (and using (b) on [1, ∞)) gives I₂(κ) ≤ I₂^{cf}(κ), J₂(κ) ≤ J₂^{cf}(κ):
- I₂^{cf}(κ) = (K²/c_κ²)[a_φ(1 + γκ²)²κ⁻³ + 2(κ⁻³/3 + 2γκ⁻¹ + γ²)] + 2E₁/c_κ²,
- J₂^{cf}(κ) = (K²/c_κ²)(1 + γκ²)²b_φκ⁻⁵ + 2K′²(κ⁻⁵/5 + (4/3)γκ⁻³ + 6γ²κ⁻¹ + 4γ³ + γ⁴/3) + 2E₂,

where E₁ ≥ ∫_1^∞ σ²/D_*² and E₂ ≥ ∫_1^∞ σ′²/D_*⁴; rigorously **E₁ ≤ 7.2891, E₂ ≤ 28.995** (§5). (Here
(x⁻³ + 2γx⁻¹ + γ²x)² = x⁻⁶ + 4γx⁻⁴ + 6γ²x⁻² + 4γ³ + γ⁴x².) For class 0, p_κ and q_κ increase with κ (c_κ decreases,
s̄_κ increases), so B₀(κ) ≤ B₀(½) ≤ **0.96349** (§5). Put
**C_L^{cf}(κ) = 2/cos(κ/16) + 0.96349 + (I₂^{cf}(κ)J₂^{cf}(κ))^{1/4}.**

*Monotonicity.* κ³I₂^{cf} and κ⁵J₂^{cf} are sums of products of non-negative non-decreasing functions of κ (1/c_κ is
increasing), so κ²(I₂^{cf}J₂^{cf})^{1/4} = (κ³I₂^{cf}·κ⁵J₂^{cf})^{1/4} is increasing, and so is κ²(2/c_κ + 0.96349).
Hence κ²C_L(κ) ≤ κ²C_L^{cf}(κ) ≤ ¼C_L^{cf}(½) ≤ 9.5562 on (0, ½], and κ²C_L^{cf}(κ) → K((a_φ + 2/3)(b_φ + (2/5)(K′/K)²))^{1/4}
= 8.4411… as κ → 0 ((K′/K)² = 4(64/63)²).

| κ | C_L^{cf}(κ) ≤ | κ²C_L^{cf}(κ) ≤ |
|---|---|---|
| 0.5 | 38.225 | 9.5562 |
| 0.25 | 139.23 | 8.7016 |
| 0.1 | 848.19 | 8.4819 |
| 0.091 | 1023.41 | 8.4749 |
| 0.01 | 84415.6 | 8.4416 |
| 0.001 | 8.44117·10⁶ | 8.4412 |

## 5. Rigorous evaluation at κ = 0.091 (`code_blind_E2/certify.py`, output `certify_output.txt`)

All integrals in I_j, J_j, E_j are bounded above by upper Riemann sums whose cell suprema are justified as follows; all
arithmetic is arb ball arithmetic (python-flint 0.9.0, 120-bit), and the printed numbers are upper endpoints of balls.
- Class 2 on [κ, P], P = 201/64 < π: geometric cells of ratio ≈ 1 + 2·10⁻⁵ (≈ 1.8·10⁵ cells). On a cell [a, b]:
  σ²/D_κ² ≤ σ(a)²/D_κ(a)² by (F1), (F4) (σ decreasing and positive); σ′²/D_κ⁴ ≤ (g(b)/a²)²/D_κ(a)⁴ by (F2) and since
  D_κ is increasing there.
- On [P, 2000]: cells of width 0.01, with sup|σ| ≤ S := |σ(a)| + (b − a)(1/a + 1/a²) and
  sup|σ′| ≤ S′ := |σ′(a)| + (b − a)(1/a + 2/a² + 2/a³) (mean value theorem and (F3)); then σ²/D² ≤ S²/(1 − S − δ)² and
  σ′²/D⁴ ≤ S′²/(1 − S − δ)⁴ (the code asserts 1 − S − δ > 0).
- On [2000, ∞): |σ| ≤ 1/x, |σ′| ≤ 1/x + 1/x², D ≥ 1 − 1/2000 − δ, integrated in closed form.
- Class 0 on [0, P]: cells of width 2·10⁻⁴; p_κ is increasing in σ ≥ 0, so its supremum is at the left end; q_κ ≤
  s̄_κ(g(b)/a²)/(c_κ + σ(b))² (first cell: |σ′| ≤ b/3). On [P, 2000] and the tail: p_κ ≤ s̄_κS/(c_κ(c_κ − s̄_κS)),
  q_κ ≤ s̄_κS′/(c_κ − s̄_κS)².

Results (κ = 91/1000):

| quantity | rigorous upper bound |
|---|---|
| ∫_κ^∞ σ²/D_κ² | 16139.598 |
| ∫_κ^∞ σ′²/D_κ⁴ | 4828599.02 |
| M_κ | 735.3567 |
| I₂(κ), J₂(κ) | 88050.66, 11988172.81 |
| B₂(κ) | 1013.6112 |
| I₀, J₀, B₀ (at κ = 0.091) | 1.28984, 0.66535, 0.96249 |
| B₀ at κ = ½ (uniform) | 0.96349 |
| 2/c_κ | 2.000033 |
| **C_L(0.091)** | **1016.574** |

So **C_L(0.091) ≤ 1016.58 < 4478.3**. A coarser run (`--fast`) gives 1016.99, so the grid error is below 0.5.
Without majorants (exact ψ₂ at the worst case β₀ = κ/16, non-rigorous quadrature in `explore.py`) one gets
B₂ ≈ 1013.57, so the β₀-uniform majorants cost almost nothing.

## 6. Lower bounds: the order κ⁻² is necessary

**Proposition 6.** (a) For fixed λ, the best constant C*(κ, λ) in R3 satisfies C*(κ, λ) ≥ 1/m_{k*}, where k* is the
least k ≡ 2 (mod 4) with k > N₀. (b) Any constant C_L(κ) valid for all λ ∈ (0, sin(κ/16)] satisfies
C_L(κ) ≥ 1/(1 − sinc κ) ≥ 6/κ². At κ = 0.091: C_L(0.091) ≥ 724.85.

*Proof.* (a) G = cos(k*θ) is admissible, ‖G‖_∞ = 1 and L_λG = m_{k*}G with m_{k*} > 0 (Lemma 2). (b) Let
λ_n = κ/(4n + ½) (≤ sin(κ/16) for n large). Then κ/λ_n = 4n + ½, N₀ = 4n + 1 and k* = 4n + 2, so
k*β₀ = (4n + 2)arcsin(λ_n) → κ and m_{k*} = c − sσ(k*β₀) → 1 − σ(κ) as n → ∞ (c, s → 1). By (a),
C_L(κ) ≥ 1/(1 − σ(κ)), and 1 − σ(κ) ≤ κ²/6 by (F1). Numerically 1/(1 − sinc 0.091) ≥ 724.8502 (ball arithmetic). ∎

So 6/κ² ≤ C_L^{best}(κ) ≤ 9.557/κ² on (0, ½], and at κ = 0.091 the optimal constant lies in [724.85, 1016.58].

## 7. Numerical evidence (not used in the proof; `code_blind_E2/evidence.py`, output `evidence_output.txt`)
- **How much Carlson loses.** The L¹(R) norm of the kernel ψ̌₂ of the symbol used in §3, computed by FFT after
  subtracting the explicit part (s/c²)·sinc (whose inverse transform is (s/(2c²))1_{|t|<1}), is ≈ 927.7 for
  β₀ = κ/16 and ≈ 911.9 for β₀ = 10⁻⁶ (κ = 0.091; estimated error ±2 from the truncation in t). Carlson's bound for the
  same symbol (adaptive quadrature, exact ψ₂) is ≈ 1013.57 and ≈ 996.16. So Carlson loses about 9%, and
  ‖T₀‖ + ‖T₂‖ ≲ 931 for this choice of inverse.
- **Lower bounds for the optimal constant (linear programming).** For λ_n = κ/(4n + ½), maximise (TF)(0) over
  F = Σ b_k cos kθ (admissible k ≤ 10N₀) subject to |F| ≤ 1 on a grid of [0, π/2], then recompute sup|F| and sup|TF| on a
  20 times finer grid; the ratio is ‖G‖_∞/‖L_λG‖_∞ for the explicit trigonometric polynomial G = TF.

  | λ | N₀ | 1/m_{k*} (single mode) | LP ratio ‖G‖/‖L_λG‖ |
  |---|---|---|---|
  | 2.247·10⁻³ | 41 | 675.55 | 817.33 |
  | 9.055·10⁻⁴ | 101 | 703.97 | 850.78 |
  | 4.539·10⁻⁴ | 201 | 714.20 | 863.24 |
  | 2.272·10⁻⁴ | 401 | 719.47 | 869.67 |

  Adding the k ≡ 0 (mod 4) frequencies does not change the LP value (checked for N₀ = 41, 101). The single-mode value
  tends to 724.85 as λ → 0, and the LP ratios increase with N₀; so the optimal C_L(0.091) is ≈ 870–930 (numerically):
  single modes are not extremal (≈ 20% gap), and the rigorous constant 1016.58 is within about 17% of the optimum.

## 8. Comparison with the claim, verdict
- **R3 is proved** (independent reconstruction at level 2), with no extra hypotheses:
  C_L(κ) = 2/cos(κ/16) + B₀(κ) + B₂(κ) (§3), C_L(κ) ≤ 9.557κ⁻² on (0, ½] (closed form, §4), lim κ²C_L^{cf} = 8.44116,
  and **C_L(0.091) ≤ 1016.58** (§5; 1023.41 from the closed form). Lower bound C_L(κ) ≥ 1/(1 − sinc κ) ≥ 6/κ² (§6), so
  κ⁻² is the correct order, with 6 ≤ κ²C_L^{best}(κ) ≤ 9.557.
- **Claimed C_L(0.091) ≤ 4478.3**: consistent, and implied by my bound (4.4 times larger than 1016.58, and about 5 times
  the numerically optimal ≈ 870–930). No discrepancy in the direction that would matter. If the written proof uses a
  smooth frequency cut-off, a Neumann series above |k|β₀ = 3 and Carlson only on the band (as in the hint), the extra
  cut-off norms plausibly explain the larger constant; I did not read the written proof (protocol), so this is not a
  comparison of arguments.
- **Route.** Same ingredients as the hint (residue classes mod 4, Poisson summation, the Carlson inequality
  ‖φ̌‖_{L¹} ≤ (‖φ‖₂‖φ′‖₂)^{1/2}), but applied on the whole line to ψ_j = 1/m⁽ʲ⁾ − 1/cos β₀; the Neumann series /
  Bohr–Favard step is unnecessary because ψ_j ∈ H¹(R). Uniformity in λ comes from β₀-free majorants (Lemma 2:
  m⁽²⁾ ≥ (β₀/sin β₀)(1 − sinc x − κ²/384) for |x| ≥ κ).
- **Use downstream.** Since L_λ commutes with differentiation, R3 applied to G = g‴ gives
  ‖g‴‖_∞ ≤ C_L(κ)‖(L_λg)‴‖_∞ for g ∈ C³ with ĝ_k = 0 for |k| ≤ N₀, which is hypothesis (T2b) of Remark rem:conditional,
  but only in the range λ ≤ sin(κ/16) of R3 (Remark rem:conditional allows λ ≤ κ/2). Sketch, not checked in detail:
  for λ ≤ κ/2 one has N₀ ≥ 2, so the admissible class-2 frequencies satisfy |k| ≥ 6 and |k|β₀ ≥ x₀ := max(6β₀, κ);
  on |x| ≥ x₀, (2/3)β₀² ≤ x²/54 gives m⁽²⁾ ≥ s(x²/6)(8/9 − x²/20), and the same scheme (extension below x₀) should give
  a constant of the same order, with 6·9/8 in place of 6·64/63 in the main term.
- **Verdict for AUDIT.md (R3 only): VALID** (reconstruction succeeded; constant claimed is implied by a better one).
