STATUS: FINAL (2026-12-07 14:55 UTC). Two self-audit passes done. Verdicts (§7): A1(a)–(e) VALID, A2(a)–(c) and its consequences VALID, A3 VALID; Question Q is answered negatively for every p ∈ (1,∞). Blind reconstructor A, level 1.

# Blind reconstruction A — target rough-burgers (claims A1–A3)

Sources used: `blind_statements_A.md`; `NOTE.md` §§1–5 only; KNS source `data/src/P046/main.tex` (§1 definition of weak solution,
TeX l. 211–229; §5); the companion paper `paper/burgers-continuity/main.tex` (Prop. 4.2, Lemmas 2.2, 2.6, 3.5, 4.4, Theorem A);
standard Hardy-space theory. Not opened: `constructor_A.md`, `NOTE.md` §§6–7, any audit file, `blind_statements_B.md`, `code_A/`.
Level: 1 (statements only). No git write command was run.

## 0. Conventions and standard facts

𝕋 = ℝ/ℤ, f̂(k) = ∫_𝕋 f e^{−2πikx} dx, m = Lebesgue measure on 𝕋 (identified with normalized arc length on ∂𝔻 via x ↦ e^{2πix}).
H̃ has symbol −i sgn k; Λ has symbol 2π|k|; Λ = ∂_x H̃ = H̃ ∂_x. For real f, g ∈ L²: ∫ f H̃g = −∫ (H̃f) g (Parseval, the symbol is odd and
purely imaginary), H̃² f = −f + f̂(0), and ∫ H̃f = 0. The p.v. formula H̃f(x) = p.v.∫_0^1 f(y) cot π(x−y) dy has this symbol
(∫_0^1 sin 2πs cot πs ds = 1, so H̃ sin 2πx = −cos 2πx); the numerics below use that formula, so they test the stated sign.

Hardy spaces on 𝔻 (references: P. L. Duren, *Theory of H^p spaces*, 1970, Thms 1.1–1.2, 2.2, 3.1, 3.2; equivalently Rudin, *Real and
Complex Analysis*, Ch. 11, 17).
- (H1) If F(z) = Σ_{k≥0} a_k z^k with Σ|a_k|² < ∞ (F ∈ H²), then F(re^{2πix}) → F*(x) in L²(𝕋) and for a.e. x radially, F* has
  Fourier coefficients a_k (k ≥ 0) and 0 (k < 0). If F extends continuously to a boundary point, F* equals that value there (a.e.).
- (H2) *Conjugate relation in H².* If F ∈ H² and a = Re F*, b = Im F*, then b = H̃a + Im F(0) and â(0) = Re F(0).
  Proof: â(k) = ½(F̂*(k) + conj F̂*(−k)), b̂(k) = (2i)^{−1}(F̂*(k) − conj F̂*(−k)). For k ≥ 1 this gives â(k) = ½a_k, b̂(k) = −i·½a_k
  = −i â(k); for k ≤ −1, â(k) = ½ conj a_{|k|}, b̂(k) = i â(k); in both cases b̂(k) = −i sgn(k) â(k). For k = 0: â(0) = Re a_0,
  b̂(0) = Im a_0. ∎
- (H3) If F ∈ H¹ then F is the Poisson integral of F* (Duren Thm 3.1). A bounded harmonic function in 𝔻 has radial limits a.e. and
  is the Poisson integral of them (Duren Thm 1.1–1.2 / Fatou).
- (H4) If F is analytic in 𝔻 with Re F > 0, then F ∈ H^p for every p < 1 (Kolmogorov; Duren Ch. 3). Proof: for 0 < p < 1,
  F^p = exp(p Log F) is analytic with |arg F^p| < pπ/2, so |F|^p ≤ Re(F^p)/cos(pπ/2), and the mean value property gives
  ∫|F(re^{2πix})|^p dx ≤ Re(F(0)^p)/cos(pπ/2) for all r < 1. ∎
- (H5) *Löwner's lemma* (proved here). Let I be a non-constant inner function, a = I(0), P_a(ζ) = (1−|a|²)/|ζ−a|². Then the
  image of m under I* is P_a dm: m(I* ∈ B) = ∫_B P_a dm for every Borel B ⊂ ∂𝔻. In particular m(I* = 1) = 0 and
  m(I* ∈ J) ≥ ((1−|a|)/(1+|a|)) m(J) > 0 for every non-degenerate arc J.
  Proof: |I| < 1 in 𝔻 (maximum principle), |I*| = 1 a.e. For g ∈ C(∂𝔻) let G be its Poisson integral, continuous on the closed
  disc and harmonic inside. G∘I is bounded and harmonic (locally G = Re of an analytic function). At a.e. ζ, I(rζ) → I*(ζ) ∈ ∂𝔻,
  so G(I(rζ)) → g(I*(ζ)). By (H3), G(a) = G(I(0)) = ∫ g∘I* dm; also G(a) = ∫ g P_a dm. Riesz representation gives the claim. ∎

## 1. The map q

Let A(ζ) = artanh ζ = Σ_{j≥0} ζ^{2j+1}/(2j+1) = ½ Log((1+ζ)/(1−ζ)) on 𝔻 (principal Log; Re((1+ζ)/(1−ζ)) = (1−|ζ|²)/|1−ζ|² > 0).
A is odd, so A(ζ)² = Σ_{n≥1} c_n ζ^{2n} with

  c_n = Σ_{j+l=n−1} 1/((2j+1)(2l+1)) = (1/2n) Σ_{j+l=n−1} (1/(2j+1) + 1/(2l+1)) = h_n/n,  h_n := Σ_{j=0}^{n−1} 1/(2j+1),

using (2j+1)+(2l+1) = 2n. Comparison with ∫dx/(2x+1) gives ½ log(2n+1) ≤ h_n ≤ 1 + ½ log(2n−1). Put
E(z) := Σ_{n≥1} c_n z^n and q(z) := 1 + (8/π²) E(z) (z ∈ 𝔻). Then E(ζ²) = A(ζ)², i.e. q(z) = 1 + (8/π²)(artanh √z)² for either
choice of √z. Since Σ c_n² < ∞, E ∈ H² (indeed q ∈ H^p for all p < ∞, Lemma Q(iv)).

Let Ω := {X + iY : X > ½(1 + Y²)} (the convex side of the parabola X = ½(1+Y²)).

**Lemma Q.** (i) q is a conformal bijection of 𝔻 onto Ω, q(0) = 1.
(ii) q extends continuously to 𝔻̄ \ {1}; for 0 < x < 1, q(e^{2πix}) = ½(1 + V(x)²) + iV(x), where V(x) = (2/π) log cot(πx/2).
Hence q maps ∂𝔻 \ {1} bijectively onto ∂Ω, and |q(z)| → ∞ as z → 1 in 𝔻̄ \ {1}.
(iii) q: 𝔻̄ \ {1} → Ω̄ is a homeomorphism.
(iv) |q(ζ)| ≤ C (1 + log²|1−ζ|) for ζ ∈ 𝔻 (absolute C). Consequently, for every non-constant inner function I, q∘I ∈ H^p for
all p < ∞, and (q∘I)* = q(I*) a.e.

*Proof.* (i) tanh maps the strip S = {|Im w| < π/4} conformally onto 𝔻 (w ↦ e^{2w} maps S onto the right half plane, and
ξ ↦ (ξ−1)/(ξ+1) maps that onto 𝔻); its inverse is A. The map w ↦ tanh² w from S onto 𝔻 identifies exactly w and −w (tanh is
odd and injective on S), and so does w ↦ w². Hence E(tanh² w) = w² defines E as a bijection of 𝔻 onto S² := {w² : w ∈ S}.
For w = a + ib ∈ S: Re w² − (4/π²)(Im w²)² + π²/16 = (1 − 16b²/π²)(a² + π²/16) > 0, so S² ⊂ {X' > (4/π²)Y'² − π²/16}.
Conversely, let X' > (4/π²)Y'² − π²/16; then X' > −π²/16, so X' + π²/8 > 0. A square root w = a+ib of X'+iY' has
b² = ½(√(X'²+Y'²) − X'), and b² < π²/16 ⟺ √(X'²+Y'²) < X' + π²/8 ⟺ (squaring, both sides positive) Y'² < (π²/4)X' + π⁴/64, which is
the hypothesis; so w ∈ S. Hence S² = {X' > (4/π²)Y'² − π²/16}, and X = 1 + (8/π²)X', Y = (8/π²)Y' turns this into X > ½(1 + Y²).
(ii) The formula ½Log((1+ζ)/(1−ζ)) is continuous on 𝔻̄ \ {±1}, because there (1+ζ)/(1−ζ) lies in the closed right half plane minus
{0}. Near z₀ ∈ ∂𝔻 \ {1} choose a continuous branch of √z; √z₀ ≠ ±1, so E = A(√z)² is continuous at z₀. For z = e^{2πix}, 0<x<1,
take √z = e^{iθ}, θ = πx ∈ (0,π): (1+e^{iθ})/(1−e^{iθ}) = i cot(θ/2) with cot(θ/2) > 0, so A(e^{iθ}) = ½ log cot(πx/2) + iπ/4
= (π/4)(V(x) + i), E = (π²/16)(V² − 1 + 2iV), q = ½(1+V²) + iV. Since V: (0,1) → ℝ is a bijection (A1(a)), q maps ∂𝔻 \ {1}
bijectively onto ∂Ω. If z → 1 in 𝔻̄ \ {1}, the root s of z with Re s ≥ 0 tends to 1, and |A(s)| ≥ Re A(s) = ½ log(|1+s|/|1−s|) → ∞.
(iii) By (i), (ii) and Ω ∩ ∂Ω = ∅, q is a continuous bijection 𝔻̄ \ {1} → Ω̄. It is proper: if K ⊂ Ω̄ is compact, |q| > max_K |w|
near 1, so q^{−1}(K) is a closed subset of {z ∈ 𝔻̄ : |z−1| ≥ δ}. A proper continuous bijection of locally compact Hausdorff spaces is
a homeomorphism.
(iv) Let s be the root of ζ with Re s ≥ 0. Then |1+s| ∈ [1,2), |1−s| = |1−ζ|/|1+s| ∈ [|1−ζ|/2, |1−ζ|], and
|arg((1+s)/(1−s))| < π/2, so |A(s)| ≤ ½(log 2 + |log|1−ζ|| + log 2 + π/2), which gives the bound. Let I be a non-constant inner
function and F = 1 − I. Then Re F > 0 and Re(1/F) = Re F/|F|² > 0 in 𝔻, so F, 1/F ∈ H^{1/2} by (H4). For m ≥ 1,
log^{2m} t ≤ C_m (t^{1/2} + t^{−1/2}) (t > 0), so ∫|q(I(re^{2πix}))|^m dx ≤ C(1 + ‖F‖^{1/2}_{H^{1/2}} + ‖1/F‖^{1/2}_{H^{1/2}}) uniformly in
r < 1. Finally, at a.e. x, I(re^{2πix}) → I*(x) ∈ ∂𝔻 \ {1} (H5), and q is continuous on 𝔻̄ \ {1}, so (q∘I)* = q(I*) a.e. ∎

## 2. Claim A1

### A1(a) — VALID
θ = πx/2 runs over (0, π/2) as x runs over (0,1); cot is a decreasing bijection (0,π/2) → (0,∞) and log is an increasing
bijection (0,∞) → ℝ, so V is a strictly decreasing bijection (0,1) → ℝ, V(0+) = +∞, V(1−) = −∞. V(1−x) = (2/π) log cot(π/2 − πx/2)
= (2/π) log tan(πx/2) = −V(x). The function θ cot θ decreases on (0, π/2) (its derivative is (½ sin 2θ − θ)/sin²θ < 0) from 1 to
π/4 at θ = π/4; hence for 0 < x ≤ ½

  1/(2x) ≤ cot(πx/2) ≤ 2/(πx),  so 0 ≤ V(x) ≤ (2/π) log(2/(πx))  (cot(πx/2) ≥ 1 on (0, ½]).

By the antisymmetry, ∫_𝕋 |V|^p = 2∫_0^{1/2} V^p ≤ 2(2/π)^p ∫_0^{1/2} log^p(2/(πx)) dx < ∞ for every p < ∞. V is continuous on (0,1) and
V(x) → ∞ as x → 0+, so {V > M} contains an interval for every M: V ∉ L^∞. For c ≥ 0, ∫_𝕋 e^{c|V|} = 2∫_0^{1/2} cot(πx/2)^{2c/π} dx,
and the integrand lies between (2x)^{−2c/π} and (πx/2)^{−2c/π}; it is integrable iff 2c/π < 1. For c < 0 the integrand is ≤ 1.
So ∫ e^{c|V|} < ∞ iff c < π/2. Finally V ∈ L¹ and x ↦ 1−x preserves m, so V̂(0) = ∫V = −∫V = 0. ∎

### A1(b) — VALID. V̂(k) = −(4i/π²) sgn(k) h_{|k|}/|k| (k ≠ 0), i.e. V(x) = (8/π²) Σ_{k≥1} (h_k/k) sin 2πkx.
By Lemma Q(ii) and (H1), the boundary function of E ∈ H² is E*(x) = (π²/16)(V(x)² − 1 + 2iV(x)) for a.e. x, and Ê*(k) = c_k (k ≥ 1),
Ê*(k) = 0 (k ≤ 0). Hence V = (8/π²) Im E*, and by the formula for b̂ in (H2), V̂(k) = (8/π²)(2i)^{−1}c_k = −(4i/π²) h_k/k for
k ≥ 1, V̂(−k) = conj V̂(k). (Numerically confirmed to 12 digits for k = 1, 2, 3, 5, 10; see §6.) Therefore

  ‖V‖²_{H^s} = Σ_{k≠0} |k|^{2s} |V̂(k)|² = (32/π⁴) Σ_{k≥1} k^{2s−2} h_k²,  with 1 ≤ h_k ≤ 1 + ½ log(2k).

If s < ½, k^{2s−2}(1 + ½ log 2k)² is summable (2 − 2s > 1). If s ≥ ½, the terms are ≥ k^{−1}, and the series diverges. So
V ∈ H^s iff s < ½ (for s ≤ 0 trivially, since V ∈ L²). ∎
By-product: Ê*(0) = E(0) = 0 gives ∫V² = 1 (also = (32/π⁴) Σ h_k²/k² = 1, i.e. Σ h_k²/k² = π⁴/32, checked numerically).

### A1(c) — VALID (sign checked)
Let G := −(8i/π²) E ∈ H², G(0) = 0. By Lemma Q(ii), G* = −(8i/π²)(π²/16)(V² − 1 + 2iV) = V + i(1 − V²)/2 a.e. By (H2) with
Im G(0) = 0: (1 − V²)/2 = H̃V a.e., i.e. ½V² + H̃V = ½ a.e. ∎
Sign check: at x = ½, V = 0 and the p.v. integral ∫ V(y) cot π(½ − y) dy = ∫ V(y) tan πy dy has positive integrand on both halves, so
H̃V(½) > 0, consistent with H̃V(½) = ½. With the opposite convention (symbol +i sgn k) the identity would hold for −V instead.
Numerically, ½V² + H̃V (p.v. quadrature, 30 digits) equals 0.5 to all printed digits at x = 0.03, 0.1, 0.25, 0.5, 0.77, 0.95.

### A1(d) — VALID
Let φ ∈ C_c^∞(𝕋 × [0,∞)) and T₁ with φ = 0 for t ≥ T₁. Since V ∈ L¹, Fubini gives ∫_0^∞∫ V φ_t = ∫ V(x)(φ(x,T₁) − φ(x,0)) dx = −∫ Vφ(·,0).
For each t, with Λφ = H̃(φ_x), the skew-adjointness of H̃ on L² (V ∈ L², φ_x smooth) and A1(c):

  ∫_𝕋 (½V² φ_x − V Λφ) dx = ∫_𝕋 (½V² + H̃V) φ_x dx = ½ ∫_𝕋 φ_x dx = 0.

Hence ∫_0^∞∫(Vφ_t + ½V²φ_x − VΛφ) + ∫Vφ(·,0) = 0, and V ∈ L²_loc(𝕋 × [0,∞)): u ≡ V satisfies Definition D with T = ∞.
KNS sense (TeX l. 211–229, α = ½, (−Δ)^{1/2} = Λ after the harmless rescaling of the period): v ≡ −V lies in L²([0,T],L²) ∩
C_w([0,T],L²), dv/dt = 0 ∈ L¹([0,T],H^{−1}), (v,φ)(0) = (−V,φ), and for every smooth periodic φ and every t,
(v,φ)_t = 0 = −[∫(½V²φ_x − VΛφ)] = −½(v²,φ_x) − (v,Λφ). So −V is a stationary weak solution of (79) on every [0,T], with mean-zero
real datum −V as KNS require. ∎

### A1(e) — VALID (in a stronger form: for every t > 0 and every h ∈ (0,1) the inequality fails on an interval of x)
Fix t > 0 and h ∈ (0,1). For x ∈ (1−h, 1): x + h − 1 ∈ (0,h) and 1 − x ∈ (0,h), so by periodicity, antisymmetry and monotonicity,
V(x+h) − V(x) = V(x+h−1) + V(1−x) > V(h) + V(1−x) → +∞ as x → 1−. Hence V(x+h) − V(x) > h/t on an interval (1−δ, 1). ∎
(V jumps from −∞ to +∞ at x = 0: an increasing, i.e. non-entropic, discontinuity for (B).)

## 3. Claim A2 (uses only the listed known facts (S1)–(S5), the semigroup property and companion Theorem A)

Write w(s) := S(s)V. V is real, has mean zero and lies in every L^p, p < ∞ (A1(a)); ‖V‖₂ = 1.

**Lemma W.** (i) w ∈ C([0,∞); L^p) for every p ∈ [1,∞), and w ∈ C([0,∞); H^s) for every s ∈ (0,½).
(ii) w is a distributional solution of (B) with datum V (Definition D, T = ∞).
(iii) For every s > 0, w(s) ∈ H¹(𝕋) ⊂ C(𝕋); in particular ‖w(s)‖_∞ < ∞.

*Proof.* (iii) is (S3). (i) At s = 0: (S4) applied to the mean-zero datum V ∈ L^p gives w(s) → V in L^p for every p ∈ (1,∞), hence
also in L¹. At s₀ > 0: by (S3), w is smooth (in particular continuous) on the compact set 𝕋 × [s₀/2, 2s₀], hence uniformly continuous
there, so s ↦ w(s) ∈ C(𝕋) is continuous at s₀ in the sup norm, hence in every L^p. H^s-continuity: V ∈ H^s for 0 < s < ½ by A1(b);
companion Theorem A gives w ∈ C([0,∞); H^s).
(ii) Let ψ ∈ C_c^∞(𝕋 × [0,∞)), supp ψ ⊂ 𝕋 × [0,T₁), and 0 < ε < T₁. On 𝕋 × [ε, T₁], w is classical (S3): w_t = −w w_x − Λw with
continuous derivatives. Integrating by parts in t (Fubini on the compact set) and in x,

  ∫_ε^{T₁}∫_𝕋 w ψ_t = −∫_𝕋 w(ε) ψ(·,ε) + ∫_ε^{T₁}∫_𝕋 (w w_x + Λw) ψ,  ∫ w w_x ψ = −½∫ w² ψ_x,  ∫ (Λw) ψ = ∫ w Λψ,

so ∫_ε^∞∫ (wψ_t + ½w²ψ_x − wΛψ) = −∫ w(ε)ψ(·,ε). By (S2), ‖w(s)‖₂ ≤ 1, so the integral over (0,ε) is bounded by
ε sup_s (‖ψ_t‖₂ + ½‖ψ_x‖_∞ + ‖Λψ‖₂) → 0; and ∫ w(ε)ψ(·,ε) → ∫ Vψ(·,0) because w(ε) → V in L² and ψ(·,ε) → ψ(·,0) uniformly.
Hence ∫_0^∞∫(wψ_t + ½w²ψ_x − wΛψ) + ∫ Vψ(·,0) = 0. Also w ∈ C([0,∞);L²) ⊂ L²_loc(𝕋 × [0,∞)). ∎

### A2(a) — VALID
t₀ = ∞: A1(d), A1(a), A1(b) (u^∞ ≡ V is constant in t, V ∈ L^p ∩ H^s). t₀ = 0: Lemma W. Let 0 < t₀ < ∞ and φ ∈ C_c^∞(𝕋 × [0,∞)).
On [0,t₀], u = V: ∫_0^{t₀}∫ Vφ_t = ∫ V(φ(·,t₀) − φ(·,0)) and ∫_0^{t₀}∫(½V²φ_x − VΛφ) = 0 (computation of A1(d)). On (t₀,∞),
substitute t = t₀ + s and ψ(x,s) := φ(x, t₀+s), which belongs to C_c^∞(𝕋 × [0,∞)); Lemma W(ii) gives
∫_{t₀}^∞∫(uφ_t + ½u²φ_x − uΛφ) = −∫ Vψ(·,0) = −∫ Vφ(·,t₀). Adding the datum term ∫ Vφ(·,0), the total is 0. Continuity: u^{t₀} is
constant on [0,t₀] and equals w(· − t₀) on [t₀,∞), with w(0) = V; by Lemma W(i) it lies in C([0,∞);L^p) (p ∈ [1,∞)) and in
C([0,∞);H^s) (s ∈ (0,½)). In particular u^{t₀} ∈ L²_loc(𝕋 × [0,∞)). ∎

### A2(b) — VALID
Let t₀ < t₁ ≤ ∞ and t ∈ (t₀, t₁] (t ∈ (t₀,∞) if t₁ = ∞). Then u^{t₁}(t) = V, which is not essentially bounded (A1(a)), while
u^{t₀}(t) = w(t − t₀) with t − t₀ > 0 is bounded (Lemma W(iii)). So u^{t₀}(t) ≠ u^{t₁}(t) as elements of L¹. ∎

### A2(c) — VALID (given the known facts)
By the convention of `NOTE.md` §2, the KNS solution of (B) with datum V is S(·)V = u⁰. Concretely, by (S4) applied to the mean-zero
datum −V, −S(·)V is the solution of KNS Theorem 5.3 for (79) with datum −V; KNS Theorem 5.3 asserts that it is real analytic for
t > 0. (Independent route for t > τ > 0: S(τ)V ∈ H¹ (S3) has mean zero; KNS Theorem 3.1 (α = ½, s = 1, TeX l. 798–805) gives a
solution v of (79) with datum −S(τ)V in C([0,∞),H¹) ∩ C((0,∞),C^∞), real analytic for every t > 0 by KNS Theorem 3.2 (TeX l. 808–810);
−v is then a smooth solution of (B) for t > 0 (as in the proof of companion Lemma 2.6), so −v = U_{S(τ)V} by the uniqueness part
of companion Lemma 4.1, and S(τ + t)V = S(t)S(τ)V = U_{S(τ)V}(t) by Prop. 4.2(a),(b).) Boundedness for t > 0 is Lemma W(iii)
(quantitatively, KNS (96)).
u^∞ ≡ V is unbounded at every time by A1(a). ∎

### Consequences stated in A2 — VALID
Fix p ∈ (1,∞) and T ∈ (0,∞). A test function in C_c^∞(𝕋 × [0,T)), extended by 0, lies in C_c^∞(𝕋 × [0,∞)); so the restriction of
each u^{t₀} to [0,T] satisfies Definition D on [0,T) with datum V ∈ L^p. It lies in C([0,T];L^p) ∩ C([0,T];L²) ⊂ 𝒲_p(T) (A2(a)).
For 0 ≤ t₀ < t₁ ≤ T the restrictions differ at t = t₁ (A2(b)). Hence {u^{t₀}|_{[0,T]} : t₀ ∈ [0,T]} is a continuum of pairwise distinct
elements of 𝒲_p(T) with the same datum V; S(·)V = u⁰ is only one of them. So Question Q has a negative answer for every
p ∈ (1,∞) and every T > 0 (the datum V is real, mean zero, in ∩_{p<∞} L^p, i.e. within KNS's own setting).
(If T = ∞ is admitted in 𝒲_p(T), t₀ ∈ [0,∞) still works: w(s) has mean zero for s > 0 (the mean is conserved by smooth solutions
and w(s) → V in L¹ as s → 0), and for mean-zero smooth solutions d/dt‖u‖₂² = −2Σ2π|k||û(k)|² ≤ −4π‖u‖₂²; so ‖w(s)‖₂ ≤ e^{−2πs}, and
u^{t₀} ∈ L²(𝕋 × (0,∞)); only u^∞ is excluded. Not needed for the claim.)

For (79): u ↦ −u maps distributional solutions of (B) with datum u₀ to those of (79) (Definition D with −½u²φ_x) with datum −u₀
(the identity just changes sign). For KNS's notion on [0,T], let v := −u^{t₀}|_{[0,T]}:
- v ∈ L²([0,T],L²) ∩ C([0,T],L²) ⊂ C_w([0,T],L²).
- dv/dt ∈ L¹([0,T],H^{−1}): put g(s) := −∂_x(½w(s)²) − Λw(s), s > 0. On [s₁,s₂] ⊂ (0,∞), w_t = g pointwise with w_t continuous, so
  w(s₂) − w(s₁) = ∫_{s₁}^{s₂} g in C(𝕋), and g is continuous into H^{−1}. With ‖∂_x f‖_{H^{−1}}, ‖Λf‖_{H^{−1}} ≤ 2π‖f‖₂, (S5) (q = 4)
  and (S2): ‖g(s)‖_{H^{−1}} ≤ π‖V‖₄² + 2π. Letting s₁ → 0 (w(s₁) → V in L² ⊂ H^{−1}) gives w(s) = V + ∫_0^s g in H^{−1}, so w is
  absolutely continuous into H^{−1} with derivative g ∈ L^∞(0,T;H^{−1}). Hence v(t) = −V + ∫_0^t ĝ with ĝ = 0 on (0,t₀) and
  ĝ(σ) = −g(σ − t₀) on (t₀,T).
- For smooth periodic φ, (v,φ) is absolutely continuous; for t < t₀, (v,φ)_t = 0 = −½(V²,φ_x) + (V,Λφ) (A1(d)); for t > t₀,
  (v,φ)_t = −(w_t(t−t₀),φ) = (∂_x(½w²) + Λw, φ) = −½(v²,φ_x) − (v,Λφ); and (v,φ)(0) = (−V,φ).
So the −u^{t₀}|_{[0,T]}, t₀ ∈ [0,T], are pairwise distinct weak solutions of (79) in the sense of KNS §1 with datum −V, all in
C([0,T];L^p) for every p < ∞. ∎ (This does not contradict KNS Theorem 1.2: its uniqueness class needs L^{3/(2δ)}([0,T],H^δ),
δ > ½, and V ∉ H^δ by A1(b).)

What A1–A2 do not touch: for t₀ > 0, u^{t₀} ∉ 𝒲^b_p(T) (unbounded on (0, min(t₀,T)]) and u^{t₀} ∉ ℰ(T) (V ∉ H^{1/2}, A1(b)); so
Q-b, Q-E, Q-∞ are not addressed.

## 4. Claim A3 — VALID

Let u ∈ L²(𝕋) be real.

**(ii) ⟹ (i).** From ½u² + H̃u = C, u² = 2C − 2H̃u ∈ L², so u ∈ L⁴. Λu and ∂_x(H̃u) have the same Fourier coefficients 2π|k|û(k), so
in 𝒟′(𝕋): (½u²)_x + Λu = ∂_x(½u² + H̃u) = ∂_x C = 0. Integrating (ii) over 𝕋 and using ∫H̃u = 0: C = ½∫u².

**(i) ⟹ (ii).** D := ½u² + H̃u ∈ L¹(𝕋) and D′ = 0 in 𝒟′(𝕋), so 2πik D̂(k) = 0, i.e. D̂(k) = 0 for k ≠ 0; by uniqueness of Fourier
coefficients in L¹, D = D̂(0) a.e.

**(iii) ⟹ (ii).** Constants satisfy (ii). Let I be a non-constant inner function and u = Im q(I*) (defined a.e. since I* ≠ 1 a.e.,
(H5)). By Lemma Q(iv), Φ := q∘I ∈ H^p for every p < ∞ and Φ* = q(I*) ∈ ∂Ω a.e., i.e. Φ* = ½(1 + u²) + iu; in particular
u ∈ ∩_{p<∞} L^p. Let G := i(1 − Φ) ∈ H². Then G* = u + i(1 − u²)/2, and (H2) gives (1 − u²)/2 = H̃u + Im G(0) = H̃u + 1 − Re q(I(0)), i.e.

  ½u² + H̃u = C := Re q(I(0)) − ½,  and ∫u = Re G(0) = Im q(I(0)).

**(ii) ⟹ (iii).** Let F(z) := û(0) + 2Σ_{k≥1} û(k) z^k ∈ H². Its boundary function has coefficients û(0), 2û(k) (k ≥ 1), 0 (k < 0),
which are those of u + iH̃u; so F* = u + iH̃u a.e. Put P := iF + C + ½ ∈ H². By (ii), P* = iu − H̃u + C + ½ = ½(1 + u²) + iu ∈ ∂Ω a.e.
By (H3), P is the Poisson integral of P*. If H = {w : Re(e^{iα}w) ≥ β} is a closed half plane containing Ω̄, then
Re(e^{iα}P(z)) = ∫ Re(e^{iα}P*) P_z dm ≥ β. Ω̄ is closed and convex, hence the intersection of such half planes, so P(𝔻) ⊂ Ω̄.
If P is constant, u = Im P* is constant. Otherwise P(𝔻) is open, so P(𝔻) ⊂ int Ω̄ = Ω, and I := q^{−1}∘P is an analytic non-constant
map 𝔻 → 𝔻 (Lemma Q(i)). At a.e. ζ ∈ ∂𝔻, P(rζ) → P*(ζ) ∈ ∂Ω, and q^{−1}: Ω̄ → 𝔻̄ \ {1} is continuous (Lemma Q(iii)), so
I(rζ) → q^{−1}(P*(ζ)) ∈ ∂𝔻. Thus |I*| = 1 a.e., I is inner, q(I*) = P* a.e., and u = Im P* = Im q(I*). (If u is non-constant, P and
hence I are non-constant.)

**Bounded solutions are constant.** Let u ∈ L^∞ satisfy (i) and suppose u is not constant. Then u = Im q(I*) with I non-constant
inner, a := I(0). Given M > 0, pick δ ∈ (0,1) with V > M on (0,δ) (A1(a)), and let J = {e^{2πix} : 0 < x < δ}. On J, Im q = V > M
(Lemma Q(ii)). By (H5), m({u > M}) ≥ m(I* ∈ J) ≥ δ(1−|a|)/(1+|a|) > 0 for every M, contradicting u ∈ L^∞. ∎

**Examples.** I(z) = z: I*(x) = e^{2πix} and Im q(I*) = V by Lemma Q(ii). I(z) = z^n: I*(x) = e^{2πinx}, so Im q(I*) = V(nx) (V is
1-periodic). Translates x ↦ V(x − a) come from I(z) = e^{−2πia}z.

**By-products (proved above, not claimed in A3).** (1) By (H5), every non-constant stationary u ∈ L² has the distribution of Im q
under P_{I(0)} dm; since P_a is bounded above and below, ∫ e^{c|u|} < ∞ iff c < π/2 for all of them (as for V). If I(0) = 0, u is
equimeasurable with V. (2) C = ½∫u² = Re q(I(0)) − ½ and ∫u = Im q(I(0)); since Im q(𝔻) = ℝ, stationary solutions with every
real mean exist (e.g. I(z) = (z − a)/(1 − āz) with a ∉ ℝ), consistent with the numerics of §6.

## 5. Points checked with particular care

- *Sign of H̃ and orientation.* The boundary of 𝔻 is parametrized by x ↦ e^{2πix}; then boundary values of H² functions have
  non-negative frequencies and Im F* = H̃(Re F*) + Im F(0) with the symbol −i sgn k ((H2), proved from scratch). With the
  opposite orientation or symbol, the stationary profile would be −V (= V(−x)) instead of V. The numerical checks evaluate H̃ by
  the p.v. cot formula, which has symbol −i sgn k (§0), and confirm ½V² + H̃V = ½ with the stated sign.
- *Which square root.* (artanh √z)² is even in √z, so q is a single-valued power series on 𝔻 (Lemma Q); on ∂𝔻 \ {1} its continuous
  extension is computed with √(e^{2πix}) = e^{iπx}, 0 < x < 1.
- *Hardy class of q∘I.* Needed for the conjugate relation in A3 (iii) ⟹ (ii). A function with positive real part need not be in H¹
  (its Herglotz measure may have a singular part); this is why Lemma Q(iv) proves q∘I ∈ ∩_{p<∞} H^p via the logarithmic growth of q
  and (H4) for 1 − I and 1/(1 − I).
- *No boundary term at t₀* in the glued solutions: handled by splitting the time integral at t₀ and using u^{t₀} ∈ C([0,∞);L²).
- *Near t = 0 for S(·)V*: only L²-continuity (S4) and the L²-bound (S2) are needed; no uniform bound near t = 0 is used.
- *KNS notion*: the requirement dv/dt ∈ L¹([0,T],H^{−1}) is verified, using (S5) with q = 4 for ‖w²‖₂.
- *Consistency with known uniqueness theorems* (each must exclude u^∞ ≡ V, and does): KNS Thm 2.8 / Thm 3.1 (`NOTE.md` K2) need
  data in H^s, s > ½, or solutions in L^{3/(2δ)}(H^δ), δ > ½; by A1(b), V sits exactly at the critical threshold, V ∈ H^s iff s < ½
  (Σ_k k^{−1}h_k² diverges only logarithmically). The natural class 𝒮 (K3) needs smoothness for t > 0; V is not continuous.
  The energy class ℰ needs L²(0,T;H^{1/2}); V ∉ H^{1/2}. The Oleinik bound holds for S(t)V (companion Lemma 4.4(ii)) and fails
  for V (A1(e)), which gives a second proof of A2(b) for t₀ < t ≤ t₁.

## 6. Numerical evidence (evidence only; code in `code_blindA/`, outputs reproduced in seconds, single thread)

- `check_stationary.py` (mpmath, 30 digits): ½V² + H̃V = 0.5 to all printed digits at x = 0.03, 0.1, 0.25, 0.5, 0.77, 0.95 (H̃ by
  p.v. quadrature); V̂(k) from quadrature agrees with −(4i/π²)h_k/k to 12 digits for k = 1, 2, 3, 5, 10; ∫V² = 1.0;
  Σ h_k²/k² ≈ 3.04403414 vs π⁴/32 = 3.04403410 (partial sum to 2·10⁴ plus an asymptotic tail).
- `check_blaschke.py`: u = Im q(B*) for Blaschke products B of degree 1, 2, 3 with B(0) ≠ 0 complex. In all cases
  ½u² + H̃u is constant to 12 digits at 4 points, the constant equals Re q(B(0)) − ½ = ½∫u², and ∫u = Im q(B(0)) ≠ 0
  (e.g. B(z) = (z − a)/(1 − āz), a = 0.3 + 0.45i: C = 0.240888349164, ∫u = −0.241982179923).
- `evolve_V.py`: pseudo-spectral (integrating factor RK4, 2/3 dealiasing) evolution of (B) from the Fourier truncation V_K,
  K = N/3, N = 2048, 4096, 8192 (results agree to 3 digits across N, so they approximate S(t)V; by (S1),
  ‖S(t)V_K − S(t)V‖₁ ≤ ‖V_K − V‖₁):

  | t | ‖u‖_∞ | max u_x | 1/t | ‖u − V_K‖₁ | ‖u‖₂ |
  |---|---|---|---|---|---|
  | 0 | 5.80 (grows like log K) | 6·10⁴ | ∞ | 0 | 0.998 |
  | 0.002 | 2.53 | 396 | 500 | 0.034 | 0.917 |
  | 0.01 | 1.68 | 72 | 100 | 0.103 | 0.792 |
  | 0.1 | 0.57 | 5.0 | 10 | 0.413 | 0.374 |

  So the KNS solution from V is bounded immediately, satisfies the Oleinik bound u_x ≤ 1/t, and leaves V at once (in particular
  ‖S(t)V‖₂ < ‖V‖₂ = 1 for t > 0), while V itself is stationary: two different solutions with the same datum, as A2 asserts.

## 7. Verdicts

| claim | verdict | key idea of the proof |
|---|---|---|
| A1(a) | VALID | elementary: cot(πx/2) ≍ 1/x on (0,½], antisymmetry V(1−x) = −V(x) |
| A1(b) | VALID | V = (8/π²) Im E*, E = (artanh √z)² = Σ (h_n/n) zⁿ; V̂(k) = −(4i/π²) sgn k · h_{|k|}/|k| ~ log k / k |
| A1(c) | VALID | q = 1 + (8/π²)E ∈ H² has boundary values ½(1+V²) + iV on a parabola; conjugate relation for G = i(1 − q), G(0) = 0 |
| A1(d) | VALID | ∫(½V²φ_x − VΛφ) = ∫(½V² + H̃V)φ_x = ½∫φ_x = 0; same identity gives KNS's weak form for −V |
| A1(e) | VALID | V jumps from −∞ to +∞ at 0: V(x+h) − V(x) → ∞ as x → 1⁻, for every h ∈ (0,1) |
| A2(a) | VALID | S(·)V is classical for t > 0, L²-continuous at 0 (S2, S4) ⇒ distributional solution; glue at t₀ by splitting the time integral; continuity from (S3), (S4), Theorem A, A1(b) |
| A2(b) | VALID | S(τ)V ∈ H¹ ⊂ C(𝕋) is bounded for τ > 0, V is not |
| A2(c) | VALID | definition of the KNS solution + (S4) + KNS Thm 5.3 (analyticity) + (S3) (boundedness) |
| consequences in A2 | VALID | the restrictions of u^{t₀} to [0,T], t₀ ∈ [0,T]: a continuum of distinct elements of 𝒲_p(T) with datum V; −u^{t₀} are KNS weak solutions of (79) (dv/dt ∈ L^∞(H^{−1}) via (S2), (S5)) |
| A3 | VALID | (i)⇔(ii): integrate once on 𝕋. (ii)⇒(iii): P = iF + C + ½ ∈ H² has boundary values on ∂Ω, maps into the convex Ω (Poisson), I = q^{−1}∘P is inner. (iii)⇒(ii): q∘I ∈ ∩H^p by log growth of q and positivity of Re(1 − I). Bounded ⇒ constant: Löwner's lemma, I* charges every arc near 1, where Im q is unbounded |

**Question Q.** Yes: if A1 and A2 hold (and I find that they do, given the listed known facts), Question Q of `NOTE.md` §2 is
answered negatively for every p ∈ (1,∞) and every T > 0: the datum V lies in ∩_{p<∞} L^p (real, mean zero), and 𝒲_p(T) contains
the pairwise distinct solutions u^{t₀}|_{[0,T]}, t₀ ∈ [0,T], all with datum V, of which only u⁰ = S(·)V is the KNS solution. The
counterexamples are unbounded for t ∈ (0, t₀] and are not in ℰ(T), so Q-b, Q-E and Q-∞ remain open; by A3 no bounded stationary
solution can replace V there.

Comparison with the written proof: not performed (the blindness rule forbids opening `constructor_A.md`).
