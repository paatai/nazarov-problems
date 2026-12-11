# Hostile audit S of `constructor_S.md` (nineteenth pass)

Audited file: `targets/reflectionless-products/constructor_S.md`, md5 b81c713a833deff59985e91e4a4e9935 (checked).
Paper: `paper/reflectionless-products/main.tex` (v16). Auditor did not open `blind_statements_S.md` or any blind
reconstruction of S.

Summary: both claims VALID WITH FIXES (minor, presentational). No fatal error found.

## Claims audited
1. Theorem S.1: N(R) = o(R^{1+σ}) ⇒ ν = cδ_p (conj:growth).
2. Corollary S.2: ν not an atom and N = O(R^{1+σ}) ⇒ N ≍ R^{1+σ}.

## Line-by-line checks

### (F2) positive semi-definiteness at the critical exponent κ = 1+σ — SURVIVES
* lem:kernelG (v16, line ~1790) needs β < κ < 1+β. At κ = 1+β/2: β < 1+β/2 (since β < 2) and 1+β/2 < 1+β. Satisfied.
  α = 1−σ, decay rate min(α,1−α) = σ > 0 (σ < 1/2). G ∈ L¹, Ĝ(ξ) = 𝓑(1+σ+iξ), G_e continuous, bounded, G_e(0) = 1.
* Ĝ_e(ξ) = Re Ĝ(ξ) since G is real (Ĝ_e(ξ) = ∫G_e cos(uξ)du). Ĝ_e(0) = 𝓑(1+σ) = 0 by lem:symbol(b).
  For ξ ≠ 0, lem:symbol(d) right-edge formula: Re𝓑(1+σ+iξ) = h_β(1−β)ξ sinh(πξ)|Γ(1+σ+iξ)|²/|(1−σ+iξ)(σ−iξ)|² > 0.
  Auditor re-derived the formula from the third formula of lem:symbol(a): Γ(z)Γ(1+β−z) = |Γ(1+σ+iξ)|²/(σ−iξ),
  Γ(1+iξ)Γ(−iξ) = iπ/sinh(πξ), denominator i(1−σ+iξ)(σ−iξ) = (1−β)ξ + i(σ(1−σ)+ξ²). Agrees.
  Note: lem:symbol(d) is stated "for real ξ ≠ 0" exactly at Re z = 1+σ, i.e. the paper's verified lemma covers the
  critical line; no extrapolation from κ < 1+σ is involved.
* Gaussian regularization + monotone convergence: (2π)^{-1}∫Ĝ_e e^{-εξ²}dξ = ∫G_e(u)g_ε(u)du → G_e(0) = 1
  (G_e ∈ L¹ ∩ C_b, Fubini legitimate); Ĝ_e ≥ 0 ⇒ Ĝ_e ∈ L¹, ∫Ĝ_e = 2π; inversion holds everywhere (both sides
  continuous). For finite positive μ (atoms allowed, diagonal value G_e(0) = 1 = G(0) consistent), Fubini with
  Ĝ_e ∈ L¹ gives ∫∫G_e(x−y)dμdμ = (2π)^{-1}∫Ĝ_e|μ̂|² ≥ 0. Only ≥ 0 is used; Step 5's m_0 > 0 is NOT needed.
  Verdict: the window self-energy is ≥ 0 at κ = 1+σ, by the paper's lemmas exactly as stated.

### (F3) signs of G — SURVIVES
* u > 0: G(u) = e^{-αu}[1+(e^u−1)^{-β}] > e^{-αu}. u < 0: 0 < 1−e^u < 1 ⇒ (1−e^u)^{-β} > 1 ⇒ G(u) < 0.
* |G(u)| ≤ β(1−e^{-1})^{-1-β}e^{σu} (u ≤ −1, mean value theorem) and ≤ e^{α+β}|u|^{-β} (−1 ≤ u < 0,
  1−e^u ≥ |u|e^{u} ≥ |u|/e). Correct. In original variables: for τ < t, k(t−τ)+τ^{-β} = (t−τ)^{-β}+τ^{-β} > τ^{-β}
  (inner mass pushes); for τ > t, τ^{-β}−(τ−t)^{-β} < 0 (outer mass pulls).

### (F1) eq:logeq and the L¹ bound at κ = 1+σ — SURVIVES
* Definitions (v16 lines 110–130): k-reflectionless includes restricted growth; W_ν(t) = ∫[k(t−τ)−k(−τ)1_{|τ|>1}]dν.
  For supp ν ⊂ [1,∞), −k(−τ) = τ^{-β} (τ > 1), so V = W_ν + ν({1}) — exactly Step 1, no κ involved.
* cor:H1all: every k-reflectionless ν satisfies (H1) (no extra hypothesis). lem:pointwise under (H1): W_ν constant
  ν-a.e. and ν-a.e. point admissible. So V = c_1 ν-a.e., hence ρ-a.e. (ρ ≪≫ log_#ν on [0,∞), density τ^{-κ} > 0).
* The change of variables V(e^x) = e^{αx}∫G(x−y)dρ(y) is pure algebra (homogeneity of k), valid for every κ.
* L¹ bound ∫_{[0,L]}∫|G(x−y)|dρdρ = ∫_{[1,e^L]}t^{-α-κ}∫|k(t−τ)+τ^{-β}|dν dν < ∞: (H1) on [1,2e^L]² plus
  τ^{-β} ≤ 1; for τ > 2e^L, |k(t−τ)+τ^{-β}| ≤ βt(τ−t)^{-1-β} ≤ β2^{1+β}e^Lτ^{-1-β}, integrable by restricted
  growth. Uses κ only via t^{-α-κ} ≤ 1. Steps 1–2 are stated in thm:powergrowth for β ≤ κ < 1+σ but the proofs
  never use κ < 1+σ (auditor checked line by line, v16 lines 4500–4507). The constructor correctly cites the PROOFS,
  not the theorem statement. Minor fix F-a below (cite as "the argument of Steps 1–2").
* Translation (rem:dilation): translations preserve k-reflectionlessness; N_{ν(·−1)}(R) = N(R−1) ≤ N(R); single
  atom iff. Lower bounds transfer back since N(R) ≥ N(R−1). OK.

### §2 window identity with a left cut — SURVIVES
* c_1J_W = ∫_W∫G(x−y)dρ(y)dρ(x): integrate (F1) against ρ|_W; absolutely convergent since W ⊂ [0,T]. The split
  y ∈ [0,T_1) ∪ W ∪ (T,∞) is exhaustive (supp ρ ⊂ [0,∞)); each piece finite, so no ∞−∞.
* Main_W = ∫∫G_e dρ_Wdρ_W (swap x↔y on W×W, absolutely convergent) ≥ 0 by (F2). Diagonal/atoms: G(0) = 1 = G_e(0).
* X_L ≥ Φ(T_1)J_W: y < T_1 ≤ x ⇒ G(x−y) > e^{-α(x−y)}; Φ(T_1) = ∫_{[0,T_1)}e^{αy}dρ = ∫_{[1,e^{T_1})}τ^{α−κ}dν =
  ∫τ^{-β}dν. Correct (α−κ = −β).
* X_R ≤ 0: y > T ≥ x ⇒ G(x−y) < 0. Correct.
* (★) (Φ(T_1)−c_1)J_W ≤ |X_R| follows: 0 ≤ Main_W = c_1J_W − X_L − X_R ≤ (c_1−Φ(T_1))J_W + |X_R|. Correct.
* This is NOT the paper's verified window lemma (lem:window / lem:windowstraddle are different statements); it is
  a new, self-contained identity built from eq:logeq + lem:kernelG + lem:symbol(b),(d). The task's question "is it
  exactly the paper's verified lemma": no, but every ingredient is a verified v16 lemma applied within its stated
  hypotheses, and the new identity itself is elementary (Fubini + signs). Auditor re-derived it independently.

### §3 outer term — SURVIVES
* Far pairs (y−x ≥ 1): x ∈ [p,p+1], 0 ≤ p ≤ n; y ∈ [q,q+1], q ≥ n; y−x ≥ q−p−1 ⇒ |G(x−y)| ≤ C_3e^{σ}e^{-σ(q−p)}.
  Sum ≤ C_3e^{σ}S_−(n)S_+(n). With b_m → 0, b_m ≤ B, dominated convergence (Σe^{-σi} < ∞) ⇒ S_±(n) → 0. Correct.
* Near pairs (0 < y−x < 1): |G| ≤ C_3(y−x)^{-β}. Tonelli in T: |{T ∈ [n,n+1]: x ≤ T < y}| ≤ y−x, nonempty only
  if x ∈ (n−1,n+1], y ∈ (n,n+2); (y−x)^{1−β} ≤ 1 ⇒ ∫_n^{n+1}Y_TdT ≤ ε_n = (b_{n−1}+b_n)(b_n+b_{n+1}). A T_n with
  Y_{T_n} ≤ ε_n exists (if Y_T > ε_n for all T the integral would exceed ε_n). Bound (3.1) is uniform in T_1 < n
  (the x-range is enlarged to [0,T]). Correct.

### §4 Theorem S.1 conclusion — SURVIVES
* Φ(T_1) ↑ Φ = ∞ (monotone convergence) under the contradiction hypothesis; fix T_1 with Φ(T_1) ≥ c_1+1 (c_1 is a
  fixed real number, independent of T_1). Then J_{[T_1,T_n]} ≤ δ_n → 0, J monotone in T ⇒ ρ([T_1,∞)) = 0 ⇒
  ν([e^{T_1},∞)) = 0, contradicting unbounded support (forced by Φ = ∞ and local finiteness). thm:K (hypotheses:
  ν ≠ 0 k-reflectionless, supp ⊂ [0,∞), ∫_{[1,∞)}τ^{-β}dν < ∞; no (H1), no growth) then gives ν = cδ_p. Correct.
* Only b_n → 0 and B < ∞ are used, and b_n ≤ e^κN(e^{n+1})e^{-κ(n+1)} → 0 under o(R^{1+σ}). Correct.

### §5 Corollary S.2 — SURVIVES
* N ≤ C_0R^{1+σ} ⇒ B < ∞ (B > 0 since ν ≠ 0). Not an atom ⇒ Φ = ∞ (thm:K) ⇒ supp unbounded. Existence of T_1 with
  Φ(T_1) ≥ c_1+1 and ρ([T_1,T_1+1]) > 0: take s ∈ supp ρ, s ≥ T_0+½, T_1 = s−½ (fix F-b: say this).
* For n ≥ T_1+1: J_{[T_1,T_n]} ≥ j_0, so j_0 ≤ (Φ(T_1)−c_1)J ≤ |X_R| ≤ C_3e^sS_−S_+ + C_3ε_n (far bound and averaging
  bound do not use b → 0). Split S_± at J: ≤ (m_n(J)+Be^{-sJ})/(1−e^{-s}); ε_n ≤ 4m_n(J)² (J ≥ 1). Choice of J, then
  η ≤ Be^{-sJ}: m_n(J) ≤ η ⇒ j_0 < j_0. Hence some b_m > η, |m−n| ≤ J ⇒ ν([e^m,e^{m+1}]) ≥ e^{κm}b_m > ηe^{κ(n−J)}
  ⇒ N(R) ≥ ηe^{-κ(2J+2)}R^κ for large R (n = ⌊log R⌋−J−1). Transfers to the untranslated ν. Correct.
* Dichotomy: limsup N/R^{1+σ} < ∞ ⇒ N = O(R^{1+σ}) on R ≥ 1 ⇒ N ≍ R^{1+σ}. Correct. The constructor does not
  overclaim the paper's "stronger question" (left open when limsup = ∞).

### Hostile special cases / consistency — no contradiction found
* t_+^σdt (thm:I) and the thm:J, thm:X measures: N ≍ R^{1+σ}, b_n ≍ 1 (not → 0); (★) is consistent: Φ(T_1)J_W
  → 1/α² is bounded, |X_R| ≍ 1. Constructor's numbers (1/α² = 1.23, 1.78, 2.78 < |X_R| = 20.1, 8.38, 5.67) are
  consistent with this scaling; not re-run (evidence only, not used in the proof).
* thm:L measures (κ' ∈ (1+σ,1+β)): b_n → ∞, B = ∞; the argument does not apply. Consistent.
* thm:Q / thm:S (self-similar, κ' ≤ 1+σ not reflectionless except t_+^σ): consistent with S.1 and S.2.
* prop:G measure (t−1)_+^{σ−1}dt (field constant on support, not k-reflectionless, N = o(R^{1+σ})): Φ < ∞, so the
  contradiction hypothesis Φ = ∞ never starts; no spurious proof of a false statement.
* Endpoint check: at κ' > 1+σ, Ĝ_e(0) = 𝓑(κ') < 0 and Main_W ≥ 0 is lost; at κ' = 1+σ it holds with equality
  of the symbol only at ξ = 0. The argument uses exactly the critical line where nonnegativity still holds.
* Numerics [numerical, evidence only; scratch script `/tmp/hostile_S/check_symbol.py` (outside the repo), mpmath 30 digits, stable form of G]:
  direct quadrature of Ĝ_e(ξ) = 2∫_0^∞G_e(u)cos(uξ)du at κ = 1+σ, compared with the lem:symbol(d) formula:
  β = 0.2: ξ = 0: −6e−16 vs 0; ξ = 0.1, 0.5, 1, 2: 0.979748, 1.5206, 0.992305, 0.424402 (both). β = 0.5:
  0.249183, 1.11575, 0.815967, 0.390073 (both), ξ = 0: 2e−23. β = 0.8: 0.0714601, 0.510767, 0.419981, 0.227082
  (both), ξ = 0: 3e−35. Agreement to all printed digits; Ĝ_e ≥ 0 confirmed independently of the paper's algebra.

## Fixes (all minor, fully specified; none affects truth)
* F-a. State eq:logeq and the L¹ bound of Steps 1–2 as a lemma valid for every κ ∈ [β,1+β) (in particular 1+σ):
  "Let ν be k-reflectionless, supp ν ⊂ [1,∞); then V = c_1 ν-a.e. and ∫_{[0,L]}∫|G|dρdρ < ∞ for every L." The
  proofs in v16 lines 4500–4507 apply verbatim (κ enters only via t^{-α-κ} ≤ 1). Cite this rather than "Steps 1–2
  of the proof of thm:powergrowth", whose statement restricts κ < 1+σ.
* F-b. In §5, justify the choice of T_1 with ρ([T_1,T_1+1]) > 0 (T_1 = s−½, s ∈ supp ρ large).
* F-c. In §3, note that T ↦ Y_T is measurable (Tonelli) and that strict positivity of Y_T−ε_n on all of [n,n+1]
  would force ∫(Y_T−ε_n)dT > 0, so T_n exists.
* F-d. In §2, say explicitly that the window identity is new (not lem:window/lem:windowstraddle of v16), built
  from eq:logeq, lem:kernelG and lem:symbol(b),(d) only.

## Verdicts
* **Claim 1 (Theorem S.1 = conj:growth): VALID WITH FIXES** (F-a, F-c, F-d; presentational). No gap found: the
  positivity of the window self-energy at κ = 1+σ is exactly lem:kernelG + lem:symbol(b),(d) within their stated
  hypotheses; the signs of G are correct; Φ(T_1) → ∞ is the contrapositive of thm:K; the outer term → 0 under
  b_n → 0 by explicit far/near bounds and averaging over the cut.
* **Claim 2 (Corollary S.2, dichotomy): VALID WITH FIXES** (F-a, F-b, F-c).
* Per ROLES.md a blind reconstruction is still required before the coordinator may tag either claim [proved].

Status: COMPLETE.
