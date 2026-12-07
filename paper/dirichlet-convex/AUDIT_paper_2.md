# Paper audit 2 — `paper/dirichlet-convex/`

Referee: paper auditor 2 (independent of paper auditor 1). Audited version: `main.tex` md5 36407df22aa9c1a7f324f26256a20af2, `main.pdf` md5
a70506fb7003e310676a7630e3c5a90d (19 pp.). Started 2026-12-07 09:22 UTC. Scratch work in `/tmp/aud2/` (nothing written in the repository
except this file).

Status of this file: **in progress** (saved incrementally).

## 0. Sources opened

- [NP]: `/tmp/kkr.tex`, md5 cb6810181e5f0008c6c37b22b01bcee4, 1573 lines (= the file cited; several identical copies in /tmp).
- [CP]: `paper/polygon-lebesgue/main.pdf`, md5 2f104c7ef3a65bba199bdbfbb67e5f94 (text extracted with pdftotext into /tmp).
- [LPS]: **the full text is open access and I could open it.** Fetched to `/tmp/aud2/lps.pdf` (5 pp., CC BY 4.0) from
  `https://link.springer.com/content/pdf/10.1007/s10958-026-08673-z.pdf`, and the HTML version via the DOI. J. Math. Sci. (2026), pp. 1–8 in the
  online-first metadata; received 10 Nov 2025, revised 2 Oct 2026, accepted 9 Oct 2026, published online 22 Oct 2026. The published version has
  **unnumbered** sections: "Introduction", "Upper estimates" (subsections "Known results", "Main result"), "Sharpness: analysis and discussion".

## 1. Independent derivations (items 4, 5, 7, 8, 9, 10 of `STATUS.md`)

Protocol: for each item I read only the statement (Theorem 1.7, the displayed formulas (F6), (7.1), (7.2) as named in `STATUS.md`,
Proposition 1.8 and the sentence after it, Lemma 3.1, Remark 4.3, Corollary 1.5, Remark 1.9, Problem 10.1 with the paragraph after it, the
[LPS] sentence of §1.6), wrote the derivation below, and only then read the paper's proofs (§§7, 8) and compared (§2 of this report).

Notation as in the paper: e(x) = e^{2πix}, f̂(η) = ∫f(x)e(−x·η)dx, Q = [−½,½]², D̃_λ(ξ) = λ²1̂_W(−λξ). W compact convex, 0 ∈ int W, ∂W a C^∞
curve of positive curvature; for ω ∈ S¹, x(ω) is the boundary point with outer normal ω, ρ(ω) the radius of curvature there, h = h_W,
ω_ξ = ξ/|ξ|.

### 1.1 Item 4 — Theorem 1.7 and its ingredients

**(7.1) Hessian of h.** Parametrise ∂W by the normal angle ψ: n(ψ) = (cos ψ, sin ψ), τ(ψ) = (−sin ψ, cos ψ), x′(ψ) = ρ(ψ)τ(ψ), τ′ = −n. Put
H(ψ) = h(n(ψ)) = x(ψ)·n(ψ). Then H′ = x′·n + x·τ = x·τ and H″ = x′·τ − x·n = ρ − H, so ρ = H + H″. For η = t n(ψ), t > 0, h(η) = tH(ψ), and
∇h(η) = H n + H′ τ = (x·n)n + (x·τ)τ = x(ψ): **∇h(η) = x(ω_η)** (the maximiser is unique by strict convexity). ∇h is homogeneous of degree 0,
so D²h(η)η = 0, and differentiating ∇h(t n(ψ)) = x(ψ) in ψ gives D²h(η)(tτ) = ρτ. Hence
**D²h(η) = (ρ(ω_η)/|η|) ω_η^⊥ ⊗ ω_η^⊥**, smooth on ℝ²∖{0}; in particular h ∈ C^∞(ℝ²∖{0}) (inverse function theorem applied to the Gauss map,
whose derivative 1/ρ... is nonzero because the curvature is positive).

**(F6) and its signs.** Divergence theorem with div_x(ω e(−r x·ω)) = −2πir e(−r x·ω):
1̂_W(rω) = (i/(2πr)) ∫_{∂W} (ω·n) e(−r x·ω) ds = (i/(2πr)) ∫_0^{2π} g(ψ) e(r f(ψ)) dψ, with g = (ω·n(ψ))ρ(ψ), f = −x(ψ)·ω.
f′ = −ρ τ·ω vanishes exactly at ψ± with n(ψ±) = ±ω. Since τ′ = −n, f″ = −ρ′τ·ω + ρ n·ω, so at ψ±: f″ = ±ρ(±ω), f(ψ+) = −h(ω),
f(ψ−) = h(−ω), g(ψ+) = ρ(ω), g(ψ−) = −ρ(−ω). Stationary phase, ∫ g e(rf) ≈ Σ g(ψ_c) e(r f(ψ_c)) (r|f″(ψ_c)|)^{−1/2} e(sgn f″(ψ_c)/8),
with a remainder O(r^{−3/2}) uniform in ω (the phases f_ω depend smoothly on ω ∈ S¹, |f″| ≥ ρ_min at the critical points and |f′| is bounded
below away from them uniformly). Multiplying by i/(2πr) = e(¼)/(2πr):

  1̂_W(rω) = (2π)^{−1} r^{−3/2} [ e(3/8) ρ(ω)^{1/2} e(−r h(ω)) − e(1/8) ρ(−ω)^{1/2} e(r h(−ω)) ] + O_W(r^{−5/2}),  r ≥ 1, uniformly in ω.

Since −e(1/8) = e(−3/8), the bracket is ρ(ω)^{1/2}e(3/8 − rh(ω)) + ρ(−ω)^{1/2}e(rh(−ω) − 3/8). **Check against the disc** (ρ ≡ 1, h ≡ 1):
the right side is (πr^{3/2})^{−1}cos(2πr − 3π/4), and 1̂_B(rω) = J₁(2πr)/r = (πr^{3/2})^{−1}cos(2πr − 3π/4) + O(r^{−5/2}) by Hankel's
expansion ✓. **Check against ellipses:** for E_{a,b}, ρ(ω) = (ab)²/h(ω)³, so ρ(ω_ξ)^{1/2}/(2π|ξ|^{3/2}) = ab/(2πh(ξ)^{3/2}) = A(ξ)/2, the
amplitude of Lemma 4.1 ✓.

**(7.2).** With r = λ|ξ|, ω = −ω_ξ (so r h(ω) = λh(−ξ), r h(−ω) = λh(ξ)):

  D̃_λ(ξ) = λ^{1/2}[c₊(ξ) e(λh(ξ)) + c₋(ξ) e(−λh(−ξ))] + O_W(λ^{−1/2}|ξ|^{−5/2})  (λ|ξ| ≥ 1),
  c₊ = −e(1/8) ρ(ω_ξ)^{1/2}/(2π|ξ|^{3/2}),  c₋ = e(3/8) ρ(−ω_ξ)^{1/2}/(2π|ξ|^{3/2}).

This is exactly the pair of coefficients listed in `STATUS.md` ✓. For the disc, c₊e(λ|ξ|) + c₋e(−λ|ξ|) = (π|ξ|^{3/2})^{−1}cos(2πλ|ξ| − 3π/4) ✓.
Consequences used below: |c±(ξ)| = ρ(±ω_ξ)^{1/2}/(2π|ξ|^{3/2}); and, with |D̃_λ| ≤ λ²|W| for λ|ξ| ≤ 1, the global bound
|D̃_λ(ξ)| ≤ C_W λ^{1/2}|ξ|^{−3/2} for all ξ ≠ 0, hence ∫_{|ξ|<η₀}|D̃_λ| ≤ C_W λ^{1/2}η₀^{1/2}.

**(a).** Upper half: |D̃_λ| ≤ λ^{1/2}(|c₊| + |c₋|) + C λ^{−1/2}|ξ|^{−5/2} on λ|ξ| ≥ 1, and λ²|W| on λ|ξ| ≤ 1, so
λ^{−1/2}L̃_λ ≤ ∫_Q(|c₊| + |c₋|) + O(λ^{−1/2}) < ∞. Lower half: test against the unimodular function σ = \overline{c₊ e(λh)}/|c₊| on
{η₀ ≤ |ξ| ≤ ½} ⊂ Q:
L̃_λ ≥ Re ∫ D̃_λ σ = λ^{1/2}∫|c₊| + λ^{1/2} Re ∫ c₋ (\bar c₊/|c₊|) e(−λ(h(ξ) + h(−ξ))) dξ − O(λ^{−1/2}η₀^{−1/2}).
The phase h(ξ) + h(−ξ) = |ξ| w(ω_ξ) (w = width) has radial derivative w ≥ w_min > 0, so the middle integral is o(1) (non-stationary phase,
or the Riemann–Lebesgue lemma along rays). Hence lim inf λ^{−1/2}L̃_λ ≥ ∫_{|ξ|≤½}|c₊| ≥ (ρ_min^{1/2}/2π)∫_{|ξ|≤½}|ξ|^{−3/2}dξ
= (ρ_min^{1/2}/2π)·2π·2·(½)^{1/2} = **(2ρ_min)^{1/2}** ✓. (Not optimal: the random-relative-phase value is
(4/π)·(2π)^{−1}∫_Q min-ρ-bound, e.g. 1.9049 for the disc, against √2 = 1.414; the stated bound is correct.)

**(b), with the truncated sign.** S_δ(z) = z/max{|z|, δ} is δ^{−1}·(nearest-point projection of z/δ... ) more precisely S_δ(z) = π_D(z/δ)
with π_D the nearest-point projection onto the closed unit disc; π_D is 1-Lipschitz (projection onto a closed convex set), so S_δ is
**1/δ-Lipschitz**, |S_δ| ≤ 1, and Re(z \overline{S_δ(z)}) = min{|z|²/δ, |z|} ≥ |z| − δ. Put M_λ(ξ) = c₊(ξ)e(λh(ξ)) + c₋(ξ)e(−λh(−ξ)) and
σ = \overline{S_δ(M_λ)} on Q_{η₀} = {ξ ∈ Q: |ξ| ≥ η₀}, σ = 0 elsewhere. Then
L_λ ≥ Re∫_Q 𝒟_λσ ≥ Re∫_Q P_λσ − ‖𝒟_λ − P_λ‖_{L¹(Q)}, and by Lemma 3.1(a),(b)
Re∫_Q P_λ σ = Re∫_Q D̃_λ φ̂(εξ) σ + Σ_{n≠0} Re∫_Q D̃_λ(ξ+n) φ̂(ε(ξ+n)) σ(ξ) dξ.
- n = 0: φ̂ real, 1 − π²ε² ≤ φ̂(εξ) ≤ 1 on Q, so φ̂ Re(M\bar S_δ(M)) ≥ (1 − π²ε²)|M| − δ; with (7.2) and the small-disc bound,
  λ^{−1/2}·(this term) ≥ (1 − π²ε²)λ^{−1/2}L̃_λ − δ − Cη₀^{1/2} − o(1).
- |n| > N₀: at most ∫_{|η|≥N₀/2} C λ^{1/2}|η|^{−3/2}|φ̂(εη)| dη = Cλ^{1/2}ε^{−1/2}τ(εN₀), τ(s) = ∫_{|u|≥s/2}|u|^{−3/2}|φ̂(u)|du → 0.
- 0 < |n| ≤ N₀: |ξ + n| ≥ ½ on Q, so D̃_λ(ξ+n) = λ^{1/2}M_λ(ξ+n) + O(λ^{−1/2}). σ(ξ) = G_ξ(λh(ξ), λh(−ξ)) with
  G_ξ(t₁,t₂) = \overline{S_δ(c₊(ξ)e(t₁) + c₋(ξ)e(−t₂))}, which is Lipschitz on 𝕋² with constant ≤ 2π(|c₊| + |c₋|)/δ, uniformly for ξ ∈ Q_{η₀};
  so its Fejér means converge uniformly in ξ (rate O(δ^{−1}η₀^{−3/2} log K/K)), and it suffices that for all k₁, k₂ ∈ ℤ
  ∫_{Q_{η₀}} a(ξ) e(λΨ(ξ)) dξ → 0 for continuous a and Ψ = ±h(±(ξ+n)) + k₁h(ξ) + k₂h(−ξ) (the four phases h(ξ), h(−ξ), h(ξ+n), h(−ξ−n),
  with coefficient ±1 on exactly one of the last two). **Ray argument:** ∇Ψ = x(±ω_{ξ+n}) + k₁x(ω_ξ) − k₂x(−ω_ξ). On a ray ξ = tω, t > 0, with
  ω ∦ n, the last two terms are constant while the direction of tω + n rotates strictly monotonically, and x(·) is injective on S¹ (a C¹
  convex curve has one normal at each point); so the ray meets {∇Ψ = 0} at most once, and by polar coordinates {∇Ψ = 0} is null. The
  non-stationary-phase lemma (critical set null ⇒ ∫ a e(λΨ) → 0 for a ∈ L¹) gives the claim.
Collecting, lim inf λ^{−1/2}(L_λ − L̃_λ) ≥ −π²ε² lim sup λ^{−1/2}L̃_λ − δ − Cη₀^{1/2} − Cε^{−1/2}τ(εN₀) − C_Wε^{1/2}; let K → ∞, then
N₀ → ∞, then ε, δ, η₀ → 0: **lim inf ≥ 0** ✓ (uses lim sup λ^{−1/2}L̃_λ < ∞ from (a)).

**(c).** L_λ ≤ ‖P_λ‖_{L¹(Q)} + C_W(ελ + λ^{2/3})^{1/2} and ‖P_λ‖₁ ≤ ∫_Q|D̃_λ||φ̂(εξ)| + ‖Σ_{0<|n|≤N₀}‖_{L²(Q)} + (tail as above), the first
term ≤ L̃_λ since |φ̂| ≤ 1. Expanding the square: λ^{−1}‖Σ_{0<|n|≤N₀} D̃_λ(·+n)φ̂(ε(·+n))‖²₂ = Σ_{n,m}∫_Q M_λ(ξ+n)\overline{M_λ(ξ+m)}φ̂φ̂ + o(1).
The phases of the non-diagonal products are ±h(±(ξ+n)) ∓ h(±(ξ+m)) (n ≠ m) and h(η) + h(−η), η = ξ + n (n = m, cross terms). Their
gradients x(±ω_{ξ+n}) − x(±ω_{ξ+m}) vanish only if ω_{ξ+n} = ±ω_{ξ+m}, i.e. on the line through −n and −m (null), and
x(ω_η) − x(−ω_η) ≠ 0 everywhere; so all these terms tend to 0. The diagonal gives
lim sup ≤ Σ_{n≠0}∫_Q(|c₊|² + |c₋|²)(ξ+n)dξ ≤ ∫_{|η|≥½} (ρ(ω_η) + ρ(−ω_η))/(4π²|η|³) dη ≤ (2ρ_max/4π²)·2π·2 = **2ρ_max/π**.
Hence lim sup λ^{−1/2}(L_λ − L̃_λ) ≤ (2ρ_max/π)^{1/2} + C_Wε^{1/2} + Cε^{−1/2}τ(εN₀) → (2ρ_max/π)^{1/2} ✓. (Remark: since
∫_{S¹}ρ dω = |∂W|, the same computation gives the sharper (|∂W|/π²)^{1/2} = |∂W|^{1/2}/π ≤ (2ρ_max/π)^{1/2}, with equality for the disc.)
No Hessian is needed in my version: each critical set lies in a line.

**Consequence.** (b) and (a) give lim inf L/L̃ ≥ 1 (the lim inf of λ^{−1/2}L̃_λ is positive); (c) and (a) give
lim sup L/L̃ ≤ 1 + (2ρ_max/π)^{1/2}/(2ρ_min)^{1/2} = 1 + (ρ_max/(πρ_min))^{1/2} ✓. For E_{a,b}: ρ_max/ρ_min = (a²/b)/(b²/a) = (a/b)³ ✓.
Sanity checks: disc, (c) bound 0.798 vs. numerical 2.07 − 1.905 ≈ 0.17; (a) bound 1.414 vs. 1.9049.

**My verdict on item 4 before reading the proof: the statement is true and provable by the route announced in §1.5.**

### 1.2 Item 5 — Proposition 1.8 and the remark after it

For bounded measurable W and τ ∈ ℝ² put F(ξ,τ) = Σ_{k∈ℤ²} 1_{λW}(k+τ) e((k+τ)·ξ) (finite sum, jointly measurable). Then
|F(ξ,τ)| = |Σ_{k∈ℤ²∩(λW−τ)} e(k·ξ)|, and ∫_{[0,1)²}F(ξ,τ)dτ = Σ_k∫_{k+[0,1)²}1_{λW}(x)e(x·ξ)dx = D̃_λ(ξ). So
|D̃_λ(ξ)| ≤ ∫_{[0,1)²}|F(ξ,τ)|dτ; integrate over Q and use Tonelli: L̃_λ(W) ≤ ∫_{[0,1)²}L(λW − τ)dτ ✓. The sentence after it:
∫_{λW−τ}e(x·ξ)dx = e(−τ·ξ)D̃_λ(ξ), so L̃ is translation invariant ✓. Nothing about convexity, 0 ∈ int W or λ is used.
**Verdict before reading: VALID.** (The sentence before the proposition says "for every bounded set"; it should say "bounded measurable set", as
the proposition does — optional.)

### 1.3 Item 7 — boundary conventions

- Lemma 3.1(c), second statement: a point k ∈ ℤ² ∩ ∂(λW) has dist(k, ∂(λW)) = 0 < ε for every ε ∈ (0, ⅛], so by the first statement
  #(ℤ² ∩ ∂(λW)) ≤ C_W(ελ + λ^{2/3}) for every such ε, with C_W independent of ε; let ε → 0 ✓ (λ ≥ 1).
- Remark 4.3: the interior convention removes the terms k ∈ ∂(λE), the weight-½ convention multiplies them by ½; so the kernel changes by
  Σ_{k∈ℤ²∩∂(λE)} c_k e(k·ξ) with c_k ∈ {−1, −½}. ‖·‖_{L¹(Q)} ≤ ‖·‖_{L²(Q)} (|Q| = 1) = (Σ|c_k|²)^{1/2} ≤ (#)^{1/2} ≤ C_E^{1/2}λ^{1/3}, and
  D̃_λ is unchanged (∂(λE) is null). So every λ^{−1/2}-normalised limit and every limit ratio in Theorems 1.2, 1.3, 1.6 is unchanged ✓.
- Corollary 1.5 (|k| < λ, weight ½): Remark 4.3 with E = B ✓. "Through the integers": a limit through the reals is a limit along every
  sequence ✓.
- Remark 1.9(4): lim/lim inf/lim sup statements over real λ imply the same over integer λ (a limit along a subsequence; lim inf over a
  subset is ≥, lim sup ≤), and Corollary 1.4 holds "for all sufficiently large λ", hence for large integers. Open domains: ellipses by Remark 4.3;
  W of Theorem 1.7 has C^∞ boundary of positive curvature, so the curvature lies in [κ₋, κ₊] by compactness and Lemma 3.1(c) applies, with the
  same O(λ^{1/3}) argument; Proposition 1.8 is stated for every bounded measurable set, so it covers open sets directly ✓.
**Verdict before reading: VALID.**

### 1.4 Item 8 — Remark 1.9 (1)–(3)

(1) Polygons, W-dependent constants: [NP, §0] item 1) (kkr.tex lines 443–444): "for every polygon W  c(W) log² λ ≤ L_λ ≤ C(W) log² λ for
large λ"; item 2) (lines 455–457): "In the case of W being a polygon ∬|D̃_λ| dt ds ∼ c(W) log² λ" (with c(W) = (2/π³)·#sides when no sides
are parallel; c(W) > 0 is implicit in "∼"). The quotient gives c(W)/c′(W) − o(1) ≤ L/L̃ ≤ C(W)/c′(W) + o(1) ✓. The [NP] polygons are
"closed polygon[s] (of very general nature: … neither convex, nor connected; just bounded)" (lines 431–432), so convex polygons are covered ✓.
Ellipses: Theorem 1.2 gives a limit in (1, ∞) ✓. Smooth positively curved W: Theorem 1.7 ✓. "General convex W: we do not know" ✓ (open).
(2) Theorem 1.7: constants 1 − o(1) and 1 + (ρ_max/(πρ_min))^{1/2} + o(1), a function of ρ_max/ρ_min only ✓. Theorem 1.6(a): upper
constant 1.12 + 0.60√(a/b) ✓. Theorem 1.3: ρ(a,b) → ∞ as a/b → ∞, so some dependence is unavoidable ✓. Theorem 1.6(b): for the same a/b
the badly approximable orientation gives ≥ c(a/b)^{1/4}, the axis-parallel one ≤ 3.12 + 0.434 log⁺(a/2b); so the best constant as a function of
a/b depends on the orientation ✓ (wording "it depends on the orientation" is acceptable).
(3) True: the paper proves the lower inequality only for centred ellipses, smooth positively curved W, on average over translates, and (via [CP])
polygons without parallel sides ✓.
**Verdict before reading: VALID.**

### 1.5 Item 9 — Problem 10.1, polygons without parallel sides

[CP] (FINAL PDF, md5 2f104c7e…), checked in the PDF text:
- **Corollary 7.8** (p. 17): "For every polygon W and every real λ ≥ 3, L_λ(W) = ∬_Q|D̃_λ| + ∬_Q|Σ_Γ ε_Γ B_Γ| + O_W(log λ log log λ)."
- **Lemma 6.5** (§6.3): "Let W be a polygon with s sides, no two of them parallel, and F_W(ξ) = ∫_W e(x·ξ)dx. Then for R ≥ 2
  ∬_{[−R,R]²}|F_W| = (2s/π³) log² R + O_W(log R), and ∬_Q|D̃_λ| = (2s/π³) log² λ + O_W(log λ) (λ ≥ 4)."
- "Polygon" ([CP, Definition 6.1]): a compact set that is the closure of its interior and whose boundary is a finite union of nondegenerate
  closed segments (sides) with disjoint relative interiors, no side containing an endpoint of another in its relative interior. A convex
  polygon with its edges as sides satisfies this; D_λ is over the closed set λW, real λ — the same conventions as the paper.
Combination: the second term of Corollary 7.8 is ≥ 0, so L_λ ≥ L̃_λ − C_W log λ log log λ; by Lemma 6.5, L̃_λ ≥ (2s/π³)log²λ − C_W log λ;
hence L_λ/L̃_λ ≥ 1 − O_W(log log λ/log λ) → 1, i.e. lim inf L/L̃ ≥ 1, which is "the inequality with c = 1" in the sense of Problem 10.1
(a lim inf) ✓. (It does not give L_λ ≥ L̃_λ for large λ, and the paper does not claim that.) The same conclusion also follows from
[CP, Theorem 7.9].
**Verdict before reading: VALID.**

### 1.6 Item 10 — the [LPS] paraphrase in §1.6

[LPS] text (published version, last section "Sharpness: analysis and discussion", final paragraphs after the proof of Proposition 1):
> "The result obtained is somewhat surprising. On the one hand, this estimate is better than (3). On the other hand, the logarithmic factor in
> the latter may be necessary. Indeed, the value in (11) is bounded if only R_d → ∞. However, it is well known that the Lebesgue constants
> tend to infinity. Therefore, we face a situation where the Fourier transform of the indicator does not characterize the growth of the
> Lebesgue constants. Hence, a sharp lower estimate is open even for the case where B is the unit ball, and as R, we consider the family of
> diagonal matrices in Example 2."

The other [LPS] locations cited: **Corollary 2** (in "Upper estimates / Known results"): B ⊂ [0,R₁]×⋯×[0,R_d], 1 ≤ R₁ ≤ ⋯ ≤ R_d, sections by
coordinate lines are intervals ⇒ L_B ≤ C(R₁⋯R_{d−1})^{1/2}(1 + ln(R_d/R_{d−1})); in dimension two L_B ≤ C√R₁(1 + ln(R₂/R₁)); "proved in [11]
[= Podkorytov 1977] for two dimensions"; "a similar result was independently obtained in [15, Cor.2]" [= Yudin–Yudin 1977]. **Proposition 1**:
C₁(R₁⋯R_{d−1})^{1/2} ≤ ∫_{|x_j|≤2πR_j}|∫_{|u|≤1}e^{i⟨x,u⟩}du|dx ≤ C₂(R₁⋯R_{d−1})^{1/2}, absolute constants (for d = 2: ≍ √R₁, i.e.
L̃_λ(E_{a,b}) ≍ √(λb) after normalisation).

Judgement of the paper's sentence "At the end of §2 of [LPS] the authors remark that the logarithmic factor may be necessary and that a sharp
lower estimate is open, even for diagonal dilations of the unit disc": the **content is accurate** (the "unit ball" of [LPS] is the disc in the
paper's dimension; "diagonal dilations" = "the family of diagonal matrices in Example 2"). The **location is not**: the published article has no
section numbers, and the remark is at the end of its third (last) section "Sharpness: analysis and discussion" (counting the Introduction), not
in "Upper estimates". Required fix (see R-list). The citations [LPS, Corollary 2] and [LPS, Proposition 1] are correct as labels and in content.
**Verdict: VALID WITH FIXES (location only).**

