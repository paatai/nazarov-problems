# Blind reconstruction C (level 1) — chemotaxis-bound (N178), third pass

Agent: fresh blind reconstructor, 2026-12-10, level 1 (statements R1–R6 of `blind_statements_C.md` only; notation of the paper v2).
Read: `ROLES.md`, `blind_statements_C.md`, `NOTE.md`, `paper/chemotaxis-bound/main.tex` (v2), `AUDIT.md`.
Not read: `constructor_C.md`, `code_C/`, `audit_hostile_C.md`, `code_hostile_C/`.
**Contamination disclosure.** I read `AUDIT.md` in one go and so saw its third-pass *claims summary* (lines 60–71: the list of
claims, the phrases "Poisson–Gamma mixture" for the Bessel bounds and "flux identity via Laplace transforms" for conj:F, and the
one-line status of conj:L(ii)). I saw no proof text. The method hints coincide with what the paper itself suggests (the series of
I_μ; the flux identity of Prop. Freduction). Everything below was derived by me; where I use the hints I say so.

Status: FINAL (written incrementally; time box about 100 min; at most 2 cores at nice 10).

---------------------------------------------------------------------------------------------------------------------------
## 0. Summary

| item | verdict | extra hypotheses | my constants | claimed |
|---|---|---|---|---|
| R1 (F2a), (F2b) | PROVED, all μ > 0 | none | 1/(2√(2πμ)), (2√e)^{−1}; exact sup of p₁ = ½μ^μe^{−μ}/Γ(μ+1) | same |
| R4 | PROVED, all γ, x, u > 0 | none (only H nonincreasing) | 4/x² + 2√2/(x√u) | 8/x² + 4/(x√u) |
| R2 (conj:F) | PROVED, γ ≥ 100 | none | C_F ≤ 0.655; ≤ 0.233 with optimized split (numerical outer sup) | C_F ≤ 0.655 |
| R5 | PROVED, γ ≥ 100, t ≥ 1 | none | sup D_t ≤ max{640π, 28.0 + 19.5γ^{1/4}}; ‖P_t‖^rad ≤ max{320, 4.46 + 3.10γ^{1/4}} | max{640π, 66.9 + 60.9γ^{1/4}}; max{320, 10.7 + 9.7γ^{1/4}} |
| R3 (conj:L(iii) strong) | PROVED for a ∈ [r₁,1) (wider than [a₁,1)) | none | density ≤ 570 (max at γ ≈ 420); 566 at γ = 400; → 0 superpolynomially | ≤ 51.4, decreasing, ≤ 0.015 at γ = 400 |
| R6 (conj:L(ii)) | FALSE as stated (for every C, c, at all γ > max{100, 8/c}, large a) | — | E(a²v) ≥ 4κ_γ(v)/a² (scaling) | — |

Discrepancies: (1) R3: my absolute constant is about 11 times the claimed 51.4, and I cannot reproduce the monotonicity or the value
0.015 at γ = 400 (numerically the true density is ≤ 3·10^{−63} there, so the claim is plausible). (2) R6: item (ii) with the
exponent H(0) − H(a) is false. The exponent H(a′) − H(a) passes the scaling test and fits the numerics with c = 1, C = 0.18 for
a ∈ [1.5, 32], γ ∈ {100, 200, 400}; it is not proved. (3) Paper l. 1002 (numerical remark): "sup √y p₁ ≤ 0.1962" is
false. The supremum is ≥ (2√(2π))^{−1} = 0.19947 (limit x = y → ∞), so "C₂′ = 0.197 would do" is wrong (§8). This is harmless,
since R2 holds with the proved C₂′. (4) R5 needs no part of conj:L. R4 at the target itself plus R2 (arrival law) and a
Girsanov/tail bound (annulus) suffice.

---------------------------------------------------------------------------------------------------------------------------
## 1. R1 — Bessel bounds. PROVED, as stated, for all μ > 0.

**Mixture formula.** With I_μ(z) = Σ_{k≥0} (z/2)^{2k+μ}/(k! Γ(k+μ+1)) (valid for all real μ > −1, z > 0),
(x/y)^{μ/2} (xy)^{k+μ/2} 2^{−2k−μ} = x^{k+μ} y^k 2^{−2k−μ}, hence for x, y > 0
  p₁(x,y) = Σ_{k≥0} π_k(x) g_k(y),  π_k(x) := e^{−x/2}(x/2)^{k+μ}/Γ(k+μ+1),  g_k(y) := ½ e^{−y/2}(y/2)^k/k!.   (1.1)
(g_k is the Gamma(k+1, scale 2) density; Σ_k g_k(y) = ½; Σ_k π_k(x) = P(G_μ ≤ x/2) ≤ 1, the regularized incomplete gamma
function, consistent with P_x(T₀ > 1) = P(G_μ < x/2) [GJY]. All terms are ≥ 0, so rearrangements are free.)

**Stirling (exact hypothesis).** For every real s > 0, Γ(s+1) = √(2πs) (s/e)^s e^{θ(s)/(12s)} with θ(s) ∈ (0,1)
(Abramowitz–Stegun 6.1.38; it follows from Binet's first formula, whose integrand (½ − 1/t + 1/(e^t−1))/t lies in (0, 1/12)).
Hence Γ(s+1) ≥ √(2πs)(s/e)^s for all s > 0.

**(F2a).** For every k ≥ 0, sup_{λ>0} e^{−λ}λ^{k+μ} = (k+μ)^{k+μ}e^{−(k+μ)}, so by Stirling with s = k+μ > 0,
π_k(x) ≤ (2π(k+μ))^{−1/2} ≤ (2πμ)^{−1/2}. By (1.1) and Σ_k g_k = ½:
  p₁(x,y) ≤ (2πμ)^{−1/2} · ½ = 1/(2√(2πμ))  for all μ > 0, x, y > 0.  □
*Exact supremum.* s ↦ s^s e^{−s}/Γ(s+1) is decreasing on (0,∞) (its log-derivative is log s − ψ(s+1) < 0, since
ψ(s+1) = ψ(s) + 1/s > log s for s > 0). Writing p₁(x,y) = ½ E[π_K(x)] with K ~ Poisson(y/2), we get
sup_{x,y} p₁ = ½ μ^μ e^{−μ}/Γ(μ+1), approached as y → 0, x = 2μ. It equals (2√(2πμ))^{−1} e^{−θ(μ)/(12μ)}, so the constant
1/(2√(2πμ)) is sharp in the sense that sup p₁ · 2√(2πμ) → 1 as μ → ∞ (for fixed μ the sup is strictly smaller). This matches
the claim "sharp, as x = 2μ, y → 0" (asymptotically in μ).

**(F2b).** Since Σ_k π_k(x) ≤ 1, p₁(x,y) ≤ sup_k g_k(y). With λ = y/2: √y g_k(y) = 2^{−1/2} e^{−λ}λ^{k+1/2}/k!
≤ 2^{−1/2} a_k, a_k := (k+½)^{k+½}e^{−(k+½)}/k!. The sequence a_k is nonincreasing:
log(a_{k+1}/a_k) = ∫_{k+1/2}^{k+3/2}(log s + 1) ds − 1 − log(k+1) ≤ 0 by concavity of log (Jensen on an interval centred at k+1).
So √y p₁(x,y) ≤ 2^{−1/2} a₀ = 2^{−1/2}(½)^{1/2}e^{−1/2} = (2√e)^{−1} ≈ 0.30327, for all μ > 0, x, y > 0.  □
(The constant is attained in the limit μ → 0, x → 0, y = 1, so it cannot be improved uniformly in μ > 0. For every μ > 0,
sup √y p₁ ≥ (2√(2π))^{−1} = 0.19947, the limit of √x p₁(x,x) as x → ∞. So the paper's numerical value 0.1962 is wrong; see §8.)

Constants: mine = claimed ((2√(2π))^{−1} ≈ 0.19947 and (2√e)^{−1} ≈ 0.30327). Hypotheses: μ > 0 only.

---------------------------------------------------------------------------------------------------------------------------
## 2. R4 — on-diagonal bound. PROVED, with the better bound D_u(x,x) ≤ 4/x² + 2√2/(x√u) (for every γ > 0, x > 0, u > 0).

Used facts (paper §6.1): (D1) R has a jointly continuous, symmetric, positive transition density q_t w.r.t. m(dr) = re^{H(r)}dr,
with Chapman–Kolmogorov [IM §4.11]; (D2) P^R_t is a strongly continuous symmetric Markov semigroup on L²(m) with Dirichlet form
E(f,f) = ∫ f′² m dr, domain {f ∈ L²(m) loc. abs. cont., E(f,f) < ∞} [Fu, Thm 2.4: no killing, both ends non-approachable,
which holds because s(0+) = −∞, s(∞) = +∞ for every γ > 0]. Also ∫ q_t(x,y) m(dy) = 1 (no killing, no explosion).

**Resistance inequality.** For f ∈ D(E), |f(x) − f(y)|² ≤ |s(x) − s(y)| E(f,f) (Cauchy–Schwarz). (Same as Lemma resistance.)

**One ball, linear averaging + total mass.** Fix x, θ > 0, B := {y: |s(y) − s(x)| < θ}. Let f_t := q_t(x,·), ψ(t) := ‖f_t‖²_{L²(m)}
= q_{2t}(x,x). As in the paper, f_t ∈ D(generator) ⊂ D(E) for t > 0, ψ is nonincreasing, differentiable, ψ′ = −2E(f_t,f_t)
(spectral theorem). For y ∈ B: f_t(x) ≤ f_t(y) + (θE(f_t,f_t))^{1/2}. Averaging over B w.r.t. m/m(B) and using ∫_B f_t dm ≤ 1:
  ψ(t) ≤ ψ(t/2) = f_t(x) ≤ 1/m(B) + (−θψ′(t)/2)^{1/2}.
If ψ(t*) > 2/m(B), then on (0, t*], ψ − 1/m(B) > ψ/2 > 0, so ψ²/4 < −θψ′/2, i.e. (1/ψ)′ > 1/(2θ); integrating on [ε, t*]
and letting ε → 0 gives ψ(t*) < 2θ/t*. Hence **q_{2t}(x,x) ≤ max{2/m(B), 2θ/t}** for all t > 0 (the paper has 4/m(B)).

**Application.** H is nonincreasing on (0,∞) (H′ ≤ 0 everywhere by (eq:Hprime)). For 0 < y ≤ x: m(y) = ye^{H(y)} ≥ ye^{H(x)}, so
s(x) − s(y) ≤ e^{−H(x)} log(x/y). With θ := e^{−H(x)}λ the ball B contains (xe^{−λ}, x], and
m(B) ≥ e^{H(x)} ∫_{xe^{−λ}}^x r dr = ½ e^{H(x)} x²(1 − e^{−2λ}). With u = 2t:
  D_u(x,x) = e^{H(x)} q_u(x,x) ≤ max{4/(x²(1−e^{−2λ})), 4λ/u} ≤ max{4/x² + 2/(x²λ), 4λ/u}
(using 1/(1−e^{−z}) ≤ 1 + 1/z). With λ = √u/(√2 x) both 2/(x²λ) and 4λ/u equal 2√2/(x√u), so
  **D_u(x,x) ≤ 4/x² + 2√2/(x√u) ≤ 8/x² + 4/(x√u).**  □
Only monotonicity of H is used (not the flat top), so this holds for every x > 0 and γ > 0; Theorem F is the case x ≤ r₁.
Sanity: as u → ∞, D_u(x,x) → e^{H(x)}/m((0,∞)) ≤ e^{H(x)}/(½e^{H(x)}x²) = 2/x² (γ > 8), below 4/x². Numerics: §8.

---------------------------------------------------------------------------------------------------------------------------
## 3. R2 — Conjecture conj:F. PROVED for γ ≥ 100 (in fact for μ ≥ 1 in the flux step) with C_F ≤ 0.655 (same as claimed).

Setting: Y = BESQ of dimension 2 − 2μ, μ = γ/8 ≥ 12.5, Y₀ = y₀ > ½, T := T_{1/2}. p_t(x,y) = t^{−1}p₁(x/t, y/t) is the
density of Y_t on {T₀ > t} [RY Ch. XI §1 for BESQ^{2+2μ}, transferred by the h-transform with h(y) = y^μ (y^μ is the scale
function of BESQ^{2−2μ}): killed density = (x/y)^μ × BESQ^{2+2μ} density, which is exactly the formula of the paper, l. 974;
I also check it numerically against the Gamma law of T₀ in §8].

**Step 1 (Markov at time t).** For t > 0 and Borel A ⊂ (0,∞): on {T ∈ t + A} we have T > t and T = t + T∘θ_t, so
  P_{y₀}(T ∈ t + A) = E_{y₀}[P_{Y_t}(T ∈ A); T > t] ≤ P*_t · Φ(A),  P*_t := sup_{y>1/2} p_t(y₀,y),  Φ(A) := ∫_{1/2}^∞ P_y(T ∈ A) dy,
because the law of Y_t on {T > t} ⊂ {T₀ > t} has density ≤ p_t(y₀,·) on (½,∞).

**Step 2 (flux measure).** Claim: Φ(dh) = (2μ + g(h)) dh with 0 ≤ g(h) ≤ (πh)^{−1/2} a.e.
*Laplace transform.* For λ > 0, E_y e^{−λT} = φ(y)/φ(½) (y ≥ ½), where φ(y) = y^{μ/2}K_μ(√(2λy)) is the positive decreasing
solution of 2yφ″ + (2−2μ)φ′ = λφ (standard; [RY Ch. XI], Borodin–Salminen). Since 2yφ″ + (2−2μ)φ′ = (2yφ′)′ − 2μφ′ and
φ(N), Nφ′(N) → 0 exponentially as N → ∞ (K_μ(z) ~ (π/2z)^{1/2}e^{−z}), integrating over (½, ∞) gives
  ∫_{[0,∞)} e^{−λh} Φ(dh) = ∫_{1/2}^∞ E_y e^{−λT} dy = (2μ + κ(λ))/λ,  κ(λ) := −φ′(½)/φ(½) > 0
(Tonelli for the first equality).
*Comparison.* For y > ½ and h > 0: Y_t = y + (2−2μ)t + M_t with M = ∫2√Y dβ; for μ ≥ 1, Y ≤ y + M. By Dambis–Dubins–Schwarz
(on an enlarged space if needed) M_t = B̃(⟨M⟩_t), and ⟨M⟩_t = ∫₀^t 4Y ≥ 2t on {T > t}. So {T > h} ⊂ {min_{[0,2h]} B̃ > ½ − y},
  w(h,y) := P_y(T > h) ≤ P(|N| < (y−½)/√(2h)) ≤ (y−½)/√(πh)  (μ ≥ 1; no SDE comparison theorem needed).
*Identification.* ∫₀^∞ e^{−λh} w(h,y) dh = (1 − φ(y)/φ(½))/λ, so with g_y(h) := w(h,y)/(y−½) we have
∫ e^{−λh} g_y(h) dh → κ(λ)/λ as y ↓ ½. The functions √(πh) g_y(h) lie in [0,1]; by weak-* sequential compactness of the unit
ball of L^∞(0,∞) (L¹ is separable), along a sequence y_n ↓ ½ they converge weak-* to some G with 0 ≤ G ≤ 1. Testing against
e^{−λh}(πh)^{−1/2} ∈ L¹ gives κ(λ)/λ = ∫ e^{−λh} g(h) dh with g := G·(πh)^{−1/2}. Hence Φ and (2μ + g)dh have the same Laplace
transform on (0,∞), and by uniqueness of Laplace–Stieltjes transforms Φ(dh) = (2μ + g(h))dh.  □
(This is the paper's flux identity Φ′(h) = 2μ + |∂_y u(h,½+)| in weak form, without boundary-regularity theory.)

**Step 3 (density bound).** Fix 0 < h and a Borel B ⊂ [s₁, s₂] with h < s₁. Apply Step 1 with t = s₁ − h, A = B − t ⊂
[h, h + s₂ − s₁]: P(T ∈ B) ≤ P*_{s₁−h} |B| (2μ + (πh)^{−1/2}). So T has a locally bounded density on (0,∞); for the version
f(s) := limsup_{ε↓0} ε^{−1}P(T ∈ [s,s+ε]) we get, for every s > h, f(s) ≤ P*_{s−h}(2μ + (πh)^{−1/2}) (take B = [s,s+ε],
so s₁ = s and t = s − h exactly; no continuity of P*_t is needed).
- s ≥ 2/μ, h = 1/μ: by (F2a) and scaling, P*_{s−h} ≤ C₂μ^{−1/2}/(s−h) ≤ 2C₂μ^{−1/2}/s, so
  s f(s) ≤ 2C₂(2√μ + π^{−1/2}) = 2C₂(γ^{1/2}/√2 + π^{−1/2}) ≤ 1.5271 C₂ γ^{1/2} (γ ≥ 100).
- s < 2/μ, h = s/2: by (F2b), p_{s/2}(y₀,y) = (2/s)p₁(2y₀/s, 2y/s) ≤ C₂′(s/2)^{−1/2}y^{−1/2} ≤ 2C₂′s^{−1/2} for y ≥ ½, so
  s f(s) ≤ 2C₂′(2μ s^{1/2} + (2/π)^{1/2}) < 2C₂′(√(8μ) + 0.7979) = 2C₂′(γ^{1/2} + 0.7979) ≤ 2.1596 C₂′ γ^{1/2}.
With C₂ = 0.199471, C₂′ = 0.303265: C_F = max{0.3046, 0.6549} ≤ **0.655**. □  (Matches the claimed C_F ≤ 0.655.)
*Remark.* Step 3 holds for every h ∈ (0,s) with either bound. With c = μs, η = μh it gives s f(s)/√γ ≤
(1 + (4πημ)^{−1/2})·min{(C₂/√2)c/(c−η), C₂′c/(c−η)^{1/2}}. Minimizing over η and maximizing over c yields **C_F ≤ 0.233**
(worst case μ = 12.5, at μs ≈ 0.26; the outer supremum is computed numerically, §8; → 0.14105 as μ → ∞, the Gaussian value of the paper).
Extra hypotheses: none beyond γ ≥ 100 (the flux comparison uses μ ≥ 1; the 1.5271/2.1596 factors use γ ≥ 100).

---------------------------------------------------------------------------------------------------------------------------
## 4. R5 — global radial bound. PROVED for γ ≥ 100, t ≥ 1, with better constants than claimed:
##    sup_{r₀,r} D_t(r₀,r) ≤ max{640π, K_γ} ≤ max{640π, 28.0 + 19.5γ^{1/4}}, hence sup_{t≥1}‖P_t‖^rad ≤ max{320, 4.46 + 3.10γ^{1/4}}.

(Claimed: max{640π, 66.9 + 60.9γ^{1/4}} and max{320, 10.7 + 9.7γ^{1/4}}.) The proof uses R2 and R4 (proved above), and no part of
conj:L. It does not use Theorem G, Theorem layer, Proposition A or Lemma W (beyond the Itô identity for Y = R²/2).

**Notation and constants.** J(r₀,a,t) := E_{r₀}[(t − τ_a)^{−1/2}; τ_a < t]. C_F := 0.655 (R2), c_γ := √2 + 2(2C_F)^{1/2}γ^{1/4}
= 1.4142 + 2.2891γ^{1/4}. w₀ := 16/γ², B_γ := γ² e^{16/γ + 32/γ²}/(16√π) (≤ 0.0416γ² for γ ≥ 100, → 0.03526γ²).
η_γ := (1.5 log γ + 6.5217)/γ, ρ_γ := (½ log 2)(γ/4)/(2^{γ/4} − 1), ε_γ(s) := ρ_γ + min_{k≥1}(kη_γ/s)^k,
δ_γ := 2B_γ^{1/2} ε_γ(½ − w₀), K_γ := 16 + 6c_γ(√2 + δ_γ).

**Step 0 (reduction).** By Lemma radial, P_tρ₀(x) = (2π)^{−1}∫D_t(r₀,|x|)ν(dr₀), ν the law of |X₀|; so
‖P_t‖^rad ≤ (2π)^{−1} sup_{r₀,r} D_t(r₀,r). By (inward) it suffices to take r ≤ r₀ (target inside the start).

**Step 1 (bathtub).** If τ has a density ≤ A on [t−L, t) and P(τ ∈ [t−L,t)) ≤ p, then E[(t−τ)^{−1/2}; t−L ≤ τ < t] ≤ 2(Ap)^{1/2}:
v ↦ v^{−1/2} is decreasing, so sup{∫₀^L v^{−1/2}h : 0 ≤ h ≤ A, ∫h ≤ p} is attained at h = A·1_{[0, min(L,p/A)]} and is
≤ 2A(p/A)^{1/2}.

**Step 2 (targets a ≥ 1).** For R ≥ 1, Y := R²/2 solves dY = (2 − 2μ)dt + 2√Y dβ (Itô; paper, proof of Lemma W), so for
r₀ > a ≥ 1, τ_a is the hitting time of a²/2 by BESQ^{2−2μ} from r₀²/2. By BESQ scaling (cY_{·/c} is BESQ from cy) τ_a has the
law of a²T_{1/2} under P_{r₀²/(2a²)}, so by R2 its density satisfies s f(s) ≤ C_Fγ^{1/2} for all s > 0. Split at τ_a = t/2: on
{τ_a ≤ t/2} the integrand is ≤ (2/t)^{1/2}; on (t/2, t) the density is ≤ 2C_Fγ^{1/2}/t, and Step 1 (p = 1) gives
  J(r₀,a,t) ≤ c_γ t^{−1/2}  for all t > 0, r₀ > a ≥ 1.  (4.1)

**Step 3 (short-time Girsanov bound, every a ≥ r₁).** Lemma H(a) holds with r₁ replaced by any a ≥ r₁ (x > a, τ_a in place of τ):
the proof (Step 2 of Lemma H: extension b̄(r) = b(max{r,a}), bounded and Lipschitz; Girsanov with Novikov; Itô for Φ = ½ log m,
which is C¹ with Lipschitz derivative; V = b²/4 + b′/2 ≥ b′/2 ≥ −(γ/2+1) on (r₁,∞)∖{1}) uses nothing else; the paper states this
in Lemma Ha only for a ≤ a_K, but its proof is the same. I re-checked it. It holds for every γ > 0. So P_x(τ_a ∈ A) ≤ ∫_A Ψ with
Ψ(v) = (m(a)/m(x))^{1/2} e^{(γ/2+1)v} d(4πv³)^{−1/2} e^{−d²/(4v)}, d = x − a. Since |H′| ≤ γ/4 on (r₁,∞) (max of
γ(r² − r₁²)/(2r) on [r₁,1] is γ/4 at r = 1; γ/(4r) ≤ γ/4 on [1,∞)), log(m(a)/m(x)) = log(a/x) + H(a) − H(x) ≤ γd/4. With
d = 2√v ζ and θ′ := γ²v:
  Ψ(v) ≤ e^{(γ/2+1)v} γ² ζe^{√θ′ζ/4 − ζ²}/(√π θ′) ≤ e^{(γ/2+1)v} γ² M(θ′)/(√π θ′),  M(θ′) := max_ζ ζ e^{√θ′ζ/4 − ζ²}.
M(16) = 1 (maximizer ζ = 1: 2ζ² − ζ − 1 = 0), and M(θ′)/θ′ is nonincreasing on (0, 128/3]: d log M/dθ′ = ζ*/(8√θ′) by the
envelope theorem, and this is ≤ 1/θ′ iff βζ* ≤ 2 (β := √θ′/4, ζ* = (β + (β²+8)^{1/2})/4), true for β² ≤ 8/3; at θ′ = 32,
βζ* = 1.618. Hence **sup_{x>a} sup_{v∈[w₀,2w₀]} Ψ(v) ≤ B_γ**. As in Step 4 of Lemma H (Markov property at s − w₀, then
decomposition of A ⊂ [s,∞) into pieces of length w₀, monotone tail): for every s ≥ w₀ and x > a,
  the law of τ_a under P_x restricted to [s,∞) has a density ≤ B_γ P_x(τ_a > s − w₀).  (4.2)

**Step 4 (tail).** For a ∈ [r₁,1), x ∈ (a,1] and s > 0: P_x(τ_a > s) ≤ ε_γ(s).  (4.3)
Proof. {τ_a > s} ⊂ {τ₂ < τ_a} ∪ {τ_a ∧ τ₂ > s}. First, P_x(τ₂ < τ_a) = (s(x) − s(a))/(s(2) − s(a)) ≤ (s(1) − s(r₁))/(s(2) − s(1))
≤ ρ_γ, since s(1) − s(r₁) = ∫_{r₁}^1 e^{−H(r)}dr/r ≤ ½ log 2 (H ≥ H(1) = 0 on [r₁,1]) and s(2) − s(1) = ∫₁² r^{γ/4−1}dr
= (4/γ)(2^{γ/4} − 1). Second, for z ∈ (a,2), E_z[τ_a ∧ τ₂] ≤ η_γ: if z ≤ 1, E_zτ_a ≤ E_zτ ≤ 1.5γ^{−1}log γ (τ_a ≤ τ := τ_{r₁};
Lemma E, γ ≥ 100); if z ∈ (1,2), E_zτ_a = E_zτ₁ + E₁τ_a ≤ (z² − 1)/(γ/2 − 4) + 1.5γ^{−1}log γ ≤ 6/(γ − 8) + 1.5γ^{−1}log γ (strong
Markov at τ₁; mean formula of Lemma arrival, γ > 16), and 6/(γ−8) ≤ 6.5217/γ for γ ≥ 100. Markov's inequality on each of k
intervals of length s/k and the Markov property at js/k give P_x(τ_a ∧ τ₂ > s) ≤ (kη_γ/s)^k for every k ≥ 1.  □

**Step 5 (targets a ∈ [r₁,1), t ≥ 1).** (i) r₀ ∈ (a,1]: the part {τ_a ≤ t − ½} contributes ≤ √2. On [t − ½, t) ⊂ [½,∞), by (4.2)
with s ≥ ½ and (4.3), τ_a has density ≤ A := B_γ ε̄ with ε̄ := ε_γ(½ − w₀), and P(τ_a ≥ t − ½) ≤ ε̄. Step 1:
  J(r₀,a,t) ≤ √2 + 2(B_γ ε̄ · ε̄)^{1/2} = √2 + δ_γ.  (4.4)
(ii) r₀ > 1: τ_a = τ₁ + σ with σ independent of τ₁ and distributed as τ_a under P₁ (strong Markov at τ₁). By Fubini and (4.1)
with target 1: J(r₀,a,t) = E[J(r₀,1,t−σ); σ < t] ≤ c_γ E₁[(t − τ_a)^{−1/2}; τ_a < t] ≤ c_γ(√2 + δ_γ) by (4.4) with r₀ = 1.
With (4.1) (t ≥ 1) and c_γ ≥ 1: **J(r₀,a,t) ≤ J* := c_γ(√2 + δ_γ) for all a ≥ r₁, r₀ > a, t ≥ 1.**

**Step 6 (the kernel; t ≥ 1, r ≤ r₀).** R4 is used in the form D_u(x,x) ≤ β_x(u) := 4/x² + 2√2/(x√u).
(a) r ≤ r₁/2: Prop C with δ = r₁/2 (δ^{−2} = 8, t − ε ≥ ⅛) after the ε-regularization of the circle data, exactly as in the
paper's proof of Theorem G: D_t(r₀,r) ≤ 2π·320 = 640π.
(b) r ∈ (r₁/2, r₁], r₀ ∈ [r, r₁]: q_t(x,y)² ≤ q_t(x,x)q_t(y,y) and e^{H} ≡ e^{H(0)} on the plateau give
D_t(r₀,r) ≤ (D_t(r₀,r₀)D_t(r,r))^{1/2} ≤ max_{y∈[r₁/2,r₁]} β_y(1) ≤ 32 + 8 = 40.
(c) r ∈ (r₁/2, r₁], r₀ > r₁: for y ∈ [r₁/2, r₁], e^{H(0)}q_u(r₁,y) ≤ (β_{r₁}(u)β_y(u))^{1/2} ≤ ((8 + 4α)(32 + 8α))^{1/2} ≤ 16 + 6α,
α := u^{−1/2} (since (16+6α)² − (8+4α)(32+8α) = 4α² ≥ 0). By (firstpassage) with a = r₁ and continuity in y:
D_t(r₀,r) ≤ 16 + 6J(r₀,r₁,t) ≤ 16 + 6J*.
(d) r > r₁, r₀ > r: for a.e. y ∈ (r/2, r), (firstpassage) with a = r and q_u(r,y) ≤ (q_u(r,r)q_u(y,y))^{1/2} give
D_t(r₀,y) ≤ e^{(H(y)−H(r))/2} E[(β_r(u)β_y(u))^{1/2}; τ_r < t], u = t − τ_r. Let y ↑ r: the left side tends to D_t(r₀,r)
(continuity of q_t(r₀,·)), and the right side to E[β_r(t − τ_r); τ_r < t] by dominated convergence (dominating function
β_{r/2}(u), integrable because J(r₀,r,t) < ∞ by Step 5/(4.1)). So D_t(r₀,r) ≤ 4/r² + (2√2/r)J(r₀,r,t) ≤ 8 + 4J* (r ≥ r₁).
For r₀ = r: D_t(r,r) ≤ β_r(1) ≤ 12.
Hence **sup_{r₀,r} D_t(r₀,r) ≤ max{640π, 40, 16 + 6J*} = max{640π, K_γ}** for γ ≥ 100, t ≥ 1.  □

**Constants** (`code_blind_C/constants_R5.py`, output `out_constants_R5.txt`): B₁₀₀ = 415, δ₁₀₀ = 10.98, K₁₀₀ = 659.5
(K/2π = 105.0); δ = 1.34 at γ = 400, 7·10^{−3} at γ = 10³, < 10^{−6} for γ ≥ 2000 (analytically, with k = ⌊s/(eη_γ)⌋,
δ_γ ≤ 2B_γ^{1/2}(ρ_γ + e·e^{−(½−w₀)/(eη_γ)}), which is ≤ 10^{−5} and decreasing for γ ≥ 2000). max_{100≤γ≤10⁶} K_γ/(2π) = 106.8.
For δ_γ → 0, K_γ → 16 + 6√2 c_γ = 28 + 19.42γ^{1/4}. K_γ exceeds 640π = 2010.6 only for γ ≳ 1.1·10⁸, where δ_γ is
negligible. So sup D_t ≤ max{640π, 28.0 + 19.5γ^{1/4}} and **sup_{t≥1}‖P_t‖^rad ≤ max{320, 4.46 + 3.10γ^{1/4}}** for all γ ≥ 100.
With Corollary cor:B (γ ≥ 10⁸: ‖P_t‖^rad ≥ 4.9·10^{−3}γ^{1/4}t^{−1/2} for t ∈ [1, 10^{−4}γ^{1/2}]; not re-checked here) the order
γ^{1/4} is exact. The constant 320 is from Prop C and dominates for γ < 1.1·10⁸; with my constants the γ^{1/4} branch is
about 3× smaller than the claimed one. If the numerically optimized C_F ≤ 0.233 of §3 is used, c_γ = 1.4142 + 1.3654γ^{1/4}
and the large-γ bound becomes 4.46 + 1.85γ^{1/4}.
Extra hypotheses: none beyond the stated γ ≥ 100, t ≥ 1. (γ ≥ 100 is used in Lemma E, in η_γ and in the constants of R2.)

---------------------------------------------------------------------------------------------------------------------------
## 5. R3 — conj:L(iii), strong form. PROVED with an absolute constant, for the larger range a ∈ [r₁,1) ⊃ [a₁,1); my constant
##    is ≤ 570 (claimed ≤ 51.4), not decreasing in γ on [100, 420], and is 566 at γ = 400 (claimed ≤ 0.015). Claimed numbers not reproduced.

For γ ≥ 100, a ∈ [r₁,1), r₀ ∈ (a,1] and s ≥ ¼, (4.2) and (4.3) of §4 give: the law of τ_a under P_{r₀} restricted to [¼,∞) has
a density ≤ B_γ P_{r₀}(τ_a > ¼ − w₀) ≤ **B_γ ε_γ(¼ − w₀) =: C₃(γ)**. Values (`out_constants_R5.txt`): C₃ = 224 (γ = 100), 443 (200),
566 (400), max 570 at γ ≈ 420, 437 (600), 157 (10³), 4.98 (2000), 4·10^{−5} (5000); C₃(γ) → 0 faster than any power
(ε_γ(¼) ≲ e·e^{−γ/(4e(1.5 log γ + 6.52))}, B_γ ~ 0.035γ²). So sup_{γ≥100} C₃(γ) ≤ 570, an absolute constant. In particular
conj:L(iii) (bound Cγ^{1/2}, a ∈ [a₂,1)) holds.
*Discrepancy with the claimed constants.* My method does not give ≤ 51.4, monotonicity in γ, or ≤ 0.015 at γ = 400. The loss is in
the tail: the Markov iteration only gives e^{−s/(eη)}, with η_γ from Lemma E (1.5γ^{−1}log γ, about 3× the true mean
0.45γ^{−1}log γ, paper Remark plateau(c), confirmed in §8). The factor B_γ ~ γ² is also lossy. This is not a contradiction: numerically the true
density on [¼,1] is far smaller than any of these bounds, ≤ 8.8·10^{−9} (γ = 100), 2.0·10^{−24} (γ = 200), 3.1·10^{−63}
(γ = 400) (§8). So the claimed values are plausible, but I could not reconstruct them.
Extra hypotheses: none (γ ≥ 100 for Lemma E and η_γ).

---------------------------------------------------------------------------------------------------------------------------
## 6. R6 — conj:L(ii) as stated is FALSE for large a (proof below, for every pair of constants C, c > 0); the exponent
##    H(a′) − H(a) is consistent with numerics (not proved).

Recall a′ = (r₁ + a)/2, D^tr_u = e^{H(a)}q^{(a′)}_u(a,a), E(u) := D_u(a,a) − D^tr_u ≥ 0, and (ii): E(u) ≤ Ce^{−c(H(0)−H(a))}(1 + u^{−1/2})
for a ≥ a₂, u > 0, γ ≥ 100.

**Theorem (scaling).** For each γ > 0 there is a function κ_γ > 0 on (0,∞) such that E(a²v) ≥ 4κ_γ(v)/a² for all a ≥ 4, v > 0.
Proof. For r ≥ 1 the process is the pure-power diffusion dR = √2dW + (1 − γ/4)R^{−1}dt. Let p^{(b)}_u(x,y) (b ≥ 1) be its
Lebesgue transition density killed at b. Brownian scaling: λR_{·/λ²} is the same diffusion, so p^{(λb)}_{λ²u}(λx,λy) = λ^{−1}p^{(b)}_u(x,y)
for λ ≥ 1/b. For a ≥ 4 we have a/4 ≥ 1 and a/2 < a′ (as a′ − a/2 = r₁/2). Since a path from a that hits a/2 has hit a′, and
{τ_{a/2} > u} ⊂ {τ_{a/4} > u},
  P_a(R_u ∈ dy, τ_{a′} ≤ u) ≥ P_a(R_u ∈ dy, τ_{a/2} ≤ u < τ_{a/4}) = [p^{(a/4)}_u(a,y) − p^{(a/2)}_u(a,y)]dy.
The left side is (q_u(a,y) − q^{(a′)}_u(a,y))m(y)dy; all densities are continuous in y, so at y = a, multiplying by
e^{H(a)}/m(a) = 1/a, E(u) ≥ a^{−1}[p^{(a/4)}_u − p^{(a/2)}_u](a,a). With λ = a/4 and u = a²v this is
a^{−1}(4/a)[p^{(1)}_{16v}(4,4) − p^{(2)}_{16v}(4,4)] =: 4κ_γ(v)/a². Finally κ_γ(v) = ∫₀^{16v} P₄(τ₂ ∈ ds) p^{(1)}_{16v−s}(2,4) > 0.  □

**Corollary.** For every C, c > 0, (ii) fails for every γ > max{100, 8/c} (for c > 0.08 already at γ = 100). Indeed, for
a ≥ 4 we have H(0) − H(a) = H(0) + (γ/4) log a, so (ii) at u = a² (v = 1) would give 4κ_γ(1) ≤ C e^{−cH(0)} a^{2 − cγ/4}(1 + 1/a), whose
right side tends to 0 as a → ∞ when cγ/4 > 2. Since (ii) claims absolute C, c for all γ ≥ 100, it is false as stated.
The scaling also shows that, at fixed γ, sup_u E(u)/(1+u^{−1/2}) decays only like a^{−2}. So an exponent Φ(a) in place of
H(0) − H(a) is admissible for large a only if cΦ(a) ≤ 2 log a + O_γ(1). Φ = H(a′) − H(a) = (γ/4) log(a/a′) → (γ/4) log 2 (bounded)
passes this test.

**Numerics** (`code_blind_C/check_R6_conv.py`, `out_R6_conv.txt`; E computed as the first-passage convolution
∫₀^u f_{a→a′}(s)D_{u−s}(a′,a)ds, which avoids cancellation; the direct difference agrees within 2–10% where it is above
round-off, `out_radial_d.txt`). a²·max_u E(u):
γ = 100: 1.08e−3, 1.26e−4, 3.5e−6, 4.8e−7, 1.77e−7, 9.7e−8 for a = 1.5, 2, 4, 8, 16, 32. The ratio between successive
large-a values tracks (a′/a)^{γ/4} → 2^{−γ/4}, so the limit is positive (≈ 6·10^{−8}).
γ = 200: 7.1e−7, 1.0e−8, 8.5e−12, 1.6e−13, 2.2e−14, 8.3e−15. γ = 400: 1.7e−13, 4.9e−17, 3.4e−23, 1.8e−26, 2.3e−28, 6.5e−29.
sup_u E/((1+u^{−1/2})e^{−c(H(0)−H(a))}) with c = 0.16 (a = 4, 8, 16, 32): 4.1e−5, 3.2e−5, 6.1e−5, 1.5e−4 (γ = 100, growing ∝ a²);
3.8e−8, 6.9e−8, 8.5e−7, 2.4e−5 (γ = 200, ∝ a⁶); 2.6e−14, 3.7e−13, 1.1e−10, 6.1e−7 (γ = 400, ∝ a¹⁴). With c = 0.5 the ratio
reaches 3.5e9 (γ = 100, a = 32). With the exponent H(a′) − H(a) and c = 1 the ratio is ≤ 0.18 for all tested (γ, a) and decreases in a.
So the violation is real but sets in late for small c (for γ = 400, c = 0.16, C = 1 at a of order 10²).
*Remark.* R4 already gives E(u) ≤ D_u(a,a) ≤ 8 + 4u^{−1/2} for every a ≥ r₁ and every γ, i.e. (ii) with c = 0. This is all
that Remark rem:conditional needs, and §4 bypasses conj:L altogether.

---------------------------------------------------------------------------------------------------------------------------
## 7. Cited results and their exact hypotheses (all from the paper v2 unless said otherwise)
- (D1), (D2), (inward), (firstpassage), Lemma radial: every γ > 0. (firstpassage) holds for m-a.e. y ∈ (0,a); I always pass to
  y = a or y ∈ [r₁/2, r₁] by continuity of q_t(r₀,·) (and dominated convergence in §4 Step 6(d)).
- Prop C: γ > 0, 0 ≤ ρ₀ ∈ L¹, 0 < δ ≤ r₁, |x| ≤ r₁ − δ, t ≥ δ². Used with δ = r₁/2 (bound 320). Its constant 35.6 ≤ 40 was checked.
- Lemma H(a) (Girsanov), with r₁ replaced by any a ≥ r₁: every γ > 0. Re-checked; this extends the first sentence of Lemma Ha beyond a ≤ a_K.
- Lemma E: γ ≥ 100, r₁ < x ≤ 1, E_xτ ≤ 1.5γ^{−1}log γ. Re-checked line by line (also numerically, §8).
- Lemma arrival, mean formula only: γ > 16, s₀ = |y|² > 1, Eτ₁ = (s₀ − 1)/(γ/2 − 4) (also immediate from Itô for R²).
- Squared Bessel facts: killed density (paper l. 974 = h-transform of BESQ^{2+2μ}, [RY XI]); Laplace transform of hitting times
  via φ = y^{μ/2}K_μ(√(2λy)) (ODE and flux identity checked numerically, §8); Dambis–Dubins–Schwarz; BESQ scaling.
- Stirling lower bound Γ(s+1) ≥ √(2πs)(s/e)^s, all real s > 0 (Abramowitz–Stegun 6.1.38).
- Uniqueness of Laplace–Stieltjes transforms; weak-* compactness in L^∞ = (L¹)*.

---------------------------------------------------------------------------------------------------------------------------
## 8. Numerical checks (code in `code_blind_C/`, outputs `out_*.txt`; at most 2 cores, nice 10)
- R1 (`check_bessel.py`, `out_bessel.txt`): mixture identity and total mass = regularized incomplete gamma (all 12 printed
  digits agree). Grid
  sup p₁·2√(2πμ) = 0.99336 (μ = 12.5), 0.99933 (125), 0.99993 (1250), each ≤ the exact sup ½μ^μe^{−μ}/Γ(μ+1) (§1).
  (F2b): grid sup √y p₁·2√e = 0.9934 at μ = 0.001 (x → 0, y = 1), so (2√e)^{−1} is sharp as μ → 0.
- **Discrepancy in the paper's numerical remark after Prop. Freduction (l. 1002): "sup_{x,y}√y p₁(x,y) ≤ 0.1962, so C₂′ = 0.197
  would do".** This is false. √x p₁(x,x) = ½√x e^{−x}I_μ(x) → (2√(2π))^{−1} = 0.199471 as x → ∞, for every μ
  (`check_F2b_asym.py`: μ = 12.5: max_y √y p₁(x,y) = 0.19823, 0.19935, 0.19946, 0.199471 at x = 10³, 10⁴, 10⁵, 10⁸; same for
  μ = 125). So sup √y p₁ ≥ 0.19947, and C₂′ = 0.197 does not suffice. This does not affect R2 (proved with C₂′ = 0.30327). The
  paper's "C_F ≤ 0.43" would need C₂′ ≥ 0.19947 and then gives 2.1596·0.19947 = 0.4308. The optimized split below
  supersedes it anyway. (An earlier draft of §1 quoted the paper's value; corrected there.)
- R2: `check_phi_ode.py`: φ = y^{μ/2}K_μ(√(2λy)) solves 2yφ″ + (2−2μ)φ′ = λφ (residual ~1e−40) and λ∫_{1/2}^∞φ = −φ′(½) + 2μφ(½)
  (ratio 1.0 to 15 digits), μ ∈ {12.5, 50}, λ ∈ {0.3, 7, 200}. `check_conjF.py` (Talbot inversion): max_s s f(s;y₀)/√γ ≈ 0.137
  (γ = 100) and 0.140 (γ = 400) for E T = 1, and 0.062 / 0.098 for E T = 0.01. For y₀ = 0.501, 0.55: 0.024, 0.037 (γ = 100) and 0.013
  (γ = 400, y₀ = 0.501). These values are below the Gaussian 0.14105.
  `check_CF_opt.py`: optimizing h ∈ (0,s) in Step 3 of §3 for each s (both (F2a) and (F2b) bounds) gives
  **C_F ≤ 0.233** (worst case μ = 12.5 at μs ≈ 0.26; 0.181 for μ = 125, 0.143 for μ = 10⁶, → 0.14105). Every choice of η
  gives a valid bound, so only the outer supremum over c = μs is numerical (fine grid, step 10^{−4} near the worst point,
  value 0.23273; the expression is smooth in c). I regard 0.233 as safe but not formally proved; 0.655 is fully proved.
  This replaces the "≈ 0.41" figure in an earlier draft of §3.
- R4 (`check_radial.py a`, `out_radial_ac.txt`): finite-volume radial solver with exact scale-function conductances
  (`radial.py`). max_u D_u(x,x)/(4/x² + 2√2/(x√u)) ≤ 0.451 over γ ∈ {20, 100, 10⁴}, x ∈ [0.05, 3], u ∈ [1e−5, 50]. The largest
  ratio is at the rim for γ = 10⁴. (NaN entries: e^{H} underflow for γ = 10⁴, x ≥ 1.5.)
- Lemma E: φ(1)γ/log γ = 0.451, 0.444, 0.447, 0.457 for γ = 100, 300, 10³, 10⁴ (bound 1.5).
- R3 (`check_radial.py c`): max density of τ_a on [¼,1], starts r₀ ∈ {a + 0.5/γ, a + 2γ^{−1/2}, (a+1)/2, 1}, a ∈ {a₁, r₁+2γ^{−1/2},
  0.8, 0.95}: ≤ 8.8e−9 (γ = 100), 2.0e−24 (200), 3.1e−63 (400). The solver's domain is truncated at r = 4 (reflecting).
- R6: see §6.
