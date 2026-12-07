# Paper audit 2 — `paper/dirichlet-convex/`

Referee: paper auditor 2 (independent of paper auditor 1). Audited version: `main.tex` md5 36407df22aa9c1a7f324f26256a20af2, `main.pdf` md5
a70506fb7003e310676a7630e3c5a90d (19 pp.). Started 2026-12-07 09:22 UTC. Scratch work in `/tmp/aud2/`. Nothing else was written in the
repository, apart from a git-ignored `code/__pycache__/` created when my spot-check imported `direct.py`; I deleted it.

Status of this file: **complete** (saved incrementally; final version 2026-12-07 09:50 UTC).

**Verdict: PASS WITH MINOR REVISIONS.** Required: R1 (location of the [LPS] remark, line 185) and R2 (missing hypothesis λb ≥ 1 in the
paraphrase of Podkorytov's bound, line 185). Details and the optional list in §8.

| Item of `STATUS.md` (blind check) | My verdict |
|---|---|
| 4 — Theorem 1.7, (7.1), (F6), (7.2), S_δ, ray argument, Hessian argument | VALID |
| 5 — Proposition 1.8 and the remark after it | VALID |
| 7 — boundary conventions (Lemma 3.1(c) second part, Remark 4.3, Corollary 1.5, Remark 1.9(4)) | VALID |
| 8 — Remark 1.9 (1)–(3) | VALID |
| 9 — Problem 10.1, polygons with no two sides parallel, via [CP, Cor. 7.8, Lemma 6.5] | VALID |
| 10 — the [LPS] paraphrase in §1.6 | VALID WITH FIXES (R1: location) |

## 0. Sources opened

- [NP]: `/tmp/kkr.tex`, md5 cb6810181e5f0008c6c37b22b01bcee4, 1573 lines (= the file cited; several identical copies in /tmp).
- [CP]: `paper/polygon-lebesgue/main.pdf`, md5 2f104c7ef3a65bba199bdbfbb67e5f94 (text extracted with pdftotext into /tmp).
- [LPS]: **the full text is open access and I could open it.** Fetched to `/tmp/aud2/lps.pdf` (5 pp., CC BY 4.0) as the publisher's PDF for
  doi 10.1007/s10958-026-08673-z, and the HTML version via the DOI. J. Math. Sci. (2026), pp. 1–8 in the
  online-first metadata; received 10 Nov 2025, revised 2 Oct 2026, accepted 9 Oct 2026, published online 22 Oct 2026. The published version has
  **unnumbered** sections: "Introduction", "Upper estimates" (subsections "Known results", "Main result"), "Sharpness: analysis and discussion".
- [Li06]: the survey PDF and its text (`/tmp/dc_lit/liflyand_2006.pdf`, `l06.txt`).
- [Ba] and [Li18]: the English texts in Eurasian Math. J. 9 (2018), no. 4 (`/tmp/emj_128.txt`, `/tmp/emj_131.txt`).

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
whose derivative, the curvature 1/ρ, is positive).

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
= (ρ_min^{1/2}/2π)·2π·2·(½)^{1/2} = **(2ρ_min)^{1/2}** ✓. (Not optimal: for the disc the limit is 1.9049, against (2ρ_min)^{1/2} = √2 =
1.414; the stated bound is correct.)

**(b), with the truncated sign.** S_δ(z) = z/max{|z|, δ} = π_D(z/δ), with π_D the nearest-point projection onto the closed unit disc;
π_D is 1-Lipschitz (projection onto a closed convex set), so S_δ is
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

## 2. Comparison with the paper's proofs (read after §1 was written)

### 2.1 Item 4 (§7)
- (7.1) and its justification (lines 538–541): identical to my formula; the argument (maximiser x(ω_η), derivative of x(ω_η) tangent hence
  orthogonal to η, dx/dψ = ρτ, D(ω_η) = |η|^{−1}τ_η⊗τ_η) is correct. **VALID.**
- (F6) (lines 543–552): the displayed formula is exactly mine, ρ(ω)^{1/2}e(3/8 − rh(ω)) − ρ(−ω)^{1/2}e(1/8 + rh(−ω)), with the factor r^{−3/2}/(2π).
  The sketch (divergence theorem with div = −2πir e(−rx·ω), the parametrisation by the normal angle, f′ = −ρτ·ω, f = ∓h(±ω), f″ = ±ρ(±ω),
  amplitude ±ρ(±ω), stationary phase with uniform remainders after a partition of unity) is correct, and I checked the disc reduction. The
  derived bound |1̂_W(ζ)| ≤ C_W(1+|ζ|)^{−3/2} is correct. **VALID** (as a sketch of a cited classical fact).
- (7.2) (lines 554–561): same c₊, c₋ as mine, remainder C_Wλ^{−1/2}|ξ|^{−5/2} for λ|ξ| ≥ 1, and the global bound C_W min(λ², λ^{1/2}|ξ|^{−3/2}). **VALID.**
- (a) (lines 568–577): the paper uses Lemma 3.2(b) with the single phase w = h(ξ) + h(−ξ) (no critical points by Euler's identity (7.3)) and
  ∫₀¹|pe(θ) + q|dθ ≥ max(|p|,|q|) (sub-mean-value property); I used a unimodular test function instead. Both give (2ρ_min)^{1/2} through
  ∫_{|ξ|≤½}|ξ|^{−3/2} = 2√2π. **VALID.** (The paper's argument in fact shows that λ^{−1/2}L̃_λ converges, to ∫_Q∫₀¹|c₊e(θ) + c₋|dθdξ; optional
  remark.)
- (b) (lines 579–611): the paper's test function is the truncated sign of D̃_λ itself, σ_λ = S_δ(λ^{−1/2}D̃_λ) with S_δ(z) = \bar z/max(|z|, δ)
  (conjugate built in), which makes the main term exactly D̃_λσ_λ ≥ |D̃_λ| − δλ^{1/2}; the 1/δ-Lipschitz property (S_δ is the conjugate of the
  projection onto the δ-disc, divided by δ) then replaces σ_λ by S_δ(M(ξ; λh(ξ), λh(−ξ))) at cost δ^{−1}C_Wλ^{−1}η^{−5/2}. The frequency count
  (only c = (1,0,k₁,k₂) and (0,−1,k₁,k₂) occur, so F̂(·,0) = 0), the gradient formula and the ray argument (r₁ω + n = s(r₂ω + n) forces s = 1) are
  exactly my argument. All inequalities in (7.4) and the main-term estimate checked (φ̂(εξ) ≥ 1 − π²ε² on Q since |ξ|² ≤ ½; D̃σ ≥ 0 so the factor
  can be applied; ∫_{|ξ|<η}|ξ|^{−3/2} = 4πη^{1/2}). Order of choices correct. **VALID.**
- (c) (lines 614–631): same decomposition as mine. For n ≠ m the paper shows the critical set of each phase is null by the **Hessian
  argument**: off the line ℓ through −n and −m the two rank-one terms of D²Ψ have independent directions and nonzero coefficients, so D²Ψ is
  nonsingular and critical points off ℓ are isolated, hence countable. Correct. (My shorter route: ∇Ψ = ±x(±ω_{ξ+n}) ∓ x(±ω_{ξ+m}) vanishes only
  if ω_{ξ+n} = ±ω_{ξ+m}, i.e. on ℓ, by the injectivity of x; optional simplification.) Diagonal bound 2ρ_max/π correct. **VALID.**
- Ratio: correct. **Item 4 verdict: VALID.**

### 2.2 Item 5 (§8)
Same proof as mine (the paper multiplies D^{(τ)} by e(τ·ξ) instead of summing over k + τ; identical). The added remark ("there is τ with
L(λW − τ) ≥ L̃_λ(W), that is, L_λ(W − τ/λ) ≥ L̃_λ(W − τ/λ); but τ depends on λ") is correct: a function with average ≥ L̃ is ≥ L̃ on a set of
positive measure, λ(W − τ/λ) = λW − τ, and L̃ is translation invariant. **Item 5 verdict: VALID.** (Wording, optional: lines 160 and 697
say "for every bounded set"; both should say "bounded measurable set", as Proposition 1.8 does.)

### 2.3 Item 7 (Lemma 3.1(c), Remark 4.3, Corollary 1.5, Remark 1.9(4))
Line 289 ("Every lattice point on ∂(λW) is counted in N_ε(λ) for every ε; letting ε → 0 gives the second bound") is my argument; it is legitimate
because the proof shows C_W independent of ε. Remark 4.3 (line 416) is my argument verbatim (constant renamed C_E). Corollary 1.5's boundary
parts are delegated to Remark 4.3 at line 477 ✓. **Item 7 verdict: VALID.**

### 2.4 Items 8, 9, 10
No proofs beyond the statements; see §1.4–§1.6. Remark 1.9(1)–(3): **VALID.** Problem 10.1 polygon claim (line 697): **VALID** — the paper says
exactly "L_λ(W) ≥ L̃_λ(W) − O_W(log λ log log λ)" and "L̃_λ(W) = (2s/π³)log²λ + O_W(log λ)", which is what I derived, with the correct theorem
numbers [CP, Corollary 7.8] and [CP, Lemma 6.5] and the correct hypotheses ("every polygon", "every real λ ≥ 3"; "s sides, no two of them
parallel"). The inequality claimed is the lim inf form of Problem 10.1 ✓. [LPS] paraphrase: **VALID WITH FIXES** (location; R1 below).

## 3. The rest of the paper, line by line

### 3.1 Preliminaries (§2)
- (2.1): |ξ+n|_∞ ≥ |n|_∞ − ½ ≥ ½|n|_∞ (|n|_∞ ≥ 1) ✓; |ξ+n| ≥ |n| − 1/√2 ≥ ½|n| for |n| ≥ √2 ✓.
- (F1): with f = g·e(·ξ), f̂ = ĝ(· − ξ) ✓; the elementary proof via the periodisation is correct.
- (F2): Hankel's expansion with |r(z)| ≤ C_J/z for z ≥ 1, |J₁(z)| ≤ z/2 (DLMF 10.14.4) and ≤ C z^{−1/2} ✓; 1̂_B(η) = J₁(2π|η|)/|η| ✓.
- (F3): E = M^{−1/2}B, h_E(η) = |M^{−1/2}η|, 1̂_E(η) = det(M^{−1/2})1̂_B(M^{−1/2}η) = (|E|/π)J₁(2πh_E)/h_E ✓.
- (F4): agrees with Titchmarsh, Theorem 5.9 (as I recall its statement: 0 < λ₂ ≤ f″ ≤ hλ₂ or λ₂ ≤ −f″ ≤ hλ₂ on [a,b], b ≥ a + 1 ⇒
  Σ_{a<n≤b} e(f(n)) = O(h(b−a)λ₂^{1/2}) + O(λ₂^{−1/2})) ✓.
- (F5): Kuipers–Niederreiter Ch. 2, Theorem 2.5 has D_N ≤ 6/(m+1) + (4/π)Σ_{h≤m}(1/h − 1/(m+1))|N^{−1}Σe(hx_n)|; the paper's weakened form is
  correct ✓.
- Lemma 2.1 (auditor 1's blind item; checked anyway): correct (the set where F vanishes locally is open and closed; the k-th directional
  derivative is a nonzero form; Rolle on segments parallel to e; Fubini; Lindelöf). The case k = 0 is harmless.
- Lemma 2.2 and (2.2): every step checked (for j ≥ 1 and y₀ ∈ [−½,½], [y₀+j−1, y₀+j] ⊂ {|s| ≤ y₀+j}; lower bound Σ ≥ ∫f − ∫_{y₀−1}^{y₀}f) ✓;
  ∫(α² + b²y²)^{−3/2}dy = 2/(bα²) ✓.

### 3.2 Lemmas S and U (§3)
- (3.1): φ̂(η) = ∫φ cos(2πx·η) ≥ 1 − 2π²|η|² (|x| ≤ 1 on supp φ) ✓.
- Lemma 3.1(a) ✓ (ĝ(η) = D̃_λ(−η)φ̂(εη); Poisson; n → −n; φ̂ even).
- Lemma 3.1(c): the four arcs; |F″| = κ(1+F′²)^{3/2} ∈ [κ₋, 2^{3/2}κ₊]; the reduction to #{m: ‖f(m)‖ < 2ε} + 2 (the two possible integers
  outside [λx₋, λx₊] each have one admissible n since 2ε ≤ ¼); Erdős–Turán with the two intervals [0,2ε), [1−2ε,1); van der Corput for hf with
  r = hκ₋/λ, κ = 2^{3/2}κ₊/κ₋ and β − α ≥ 1 when M ≥ 2; Σ_{h≤H}(h^{−1} + h^{−1/2} + h^{−3/2}) ≤ CH^{1/2}; H = ⌈λ^{1/3}⌉ ✓. C_W is independent
  of ε ✓.
- Lemma 3.1(b): Parseval; g(k) = 1_{λW}(k) when the open ε-disc misses ∂(λW) ✓ (the closed support of φ_ε and the null circle) ✓.
- Lemma 3.2(a) (integration by parts with X = g∇Φ/(2πi|∇Φ|²) ∈ C¹_c(V)) and (b) (product Fejér kernel, uniform continuity, frequencies in 𝒞) ✓.

### 3.3 Theorem 1.2 (§4) — verified core
Checked every line: (4.1) (|{h<s}| = πs²/(ab), ∫_{h<s}h^{−3/2} = 4πs^{1/2}/(ab)); h(ξ+n) ≥ (b/2)|n|_∞; (4.2) with Σ|n|_∞^{−3} = 8ζ(2), whose
termwise form also gives uniform tails (used in §4.1); (4.3); Lemma 4.1 with C₁ = C_J/(π√(2π)) and C₂ = C_J/(2π³) (both recomputed);
Lemma 4.2 (|∇Φ_c|² analytic on the connected Ω; Φ_c constant would make h differentiable at 0); the neighbourhood U_η; Steps 1–8 including the
bookkeeping 6δ + 2δ + δ = 9δ; (iii) (Jensen; P(Y > t) > 0 via Σ_{n≠0}a_n = ∞ and symmetry; E|c+Y| = E max(|c|,|Y|) > |c|; the fourth moment
(3/4)(Σa²)² − (3/8)Σa⁴ ≤ 3σ⁴, Fatou, Hölder E X² ≤ (E|X|)^{2/3}(E X⁴)^{1/3}). Nothing in §4 uses axis-parallelism. **VALID.**
Remark 4.4: h_{E+x₀}(ξ) − h_{E+x₀}(−ξ) = 2x₀·ξ, so differences of these differences at ξ+n and ξ are constant: correct.

### 3.4 Theorem 1.3, Corollaries 1.4, 1.5 (§5) — verified core
Every constant recomputed (my own mpmath run, §4 below, and the paper's `constants.py`): scaling A_{a,b} = b^{1/2}A_{t,1}; (5.1) 4√2B₀/π² =
3.005713 ≤ 3.0058; (5.2) 4√2/π = 1.800633 ≥ 1.8006; S ≥ (2b^{1/2}/π)log(a/(2b)) (column n₁ = 0, lower bound of (2.2), 1/α³ ≤ 1/(bα²));
slope π/(4√3B₀) = 0.0864683 ≥ 0.0864; upper bound: 16b/3 (from 32ζ(2)/(ba²)), 16ζ(3)/π² = 1.948701 ≤ 1.9488, 3b/(π²ξ₁²), the measure
2b/a (also correct when a < 2b, where the set is all of Q and 2b/a > 1), 2.309401 + 2.791989 = 5.101390 ≤ 5.1014, 2√3/π = 1.102658 ≤ 1.1027,
π/(2√2) = 1.110721 ≤ 1.1108, 5.1014/(√2·1.8006) = 2.003351 ≤ 2.0034, 1.1027/(√2·1.8006) = 0.433037 ≤ 0.4331, 1.1108 + 2.0034 = 3.1142 ≤ 3.12.
Corollary 1.4: a > 2e^{C/0.0864} ⇒ 0.0864 log(a/2) > C ✓ (for C ≥ 0; for C < 0 the claim is trivial, but then a may be < 1 = b — optional:
say "for every C ≥ 1"). Corollary 1.5 ✓. **VALID.**

### 3.5 Theorem 1.6 (§6) — auditor 1's blind item, checked anyway
(6.1), (6.2) (T(Q) ⊃ {|ζ| ≤ b/2}; T(Q) ⊂ ℝ × [−b/√2, b/√2]; 8B₀/(2^{1/4}π²) = 3.574415 ≤ 3.5745); (a): ∫_{ℝ²∖Q}h^{−3} ≤ 16√2/(ab²),
(16√2/π²)^{1/2} = 1.514146 ≤ 1.5142, 0.594636 ≤ 0.5947; Lemma 6.1 (pigeonhole, reduction to coprime p/q, q > γJ, 1/J + 1/(2q) < 1/(γJ) using
γ ≤ ½); (b): J ≥ R|v₁|/2, |t| ≤ (J − ½)/|v₁| < R, h(ξ+n) ≤ (1+C_v)√(ab), S ≥ (ab)^{1/4}/(π(1+C_v)^{3/2}), 3.5745√6π = 27.5068 < 27.51 ≤ 28;
β = √2: |2q² − p²| ≥ 1 and q√2 + p ≤ (2√2 + ½)q, γ = 0.300442 (min_{q≤20000} q‖q√2‖ = 0.343146 ≥ γ); a/b ≥ 48 ⟺ (a/b)^{1/2} ≥ 4√3 ✓.
The statement's C_v = 3/(γ|v₁|) is larger than the 2/(γ|v₁|) the proof needs (line 520), which is harmless. I found no error.

### 3.6 Sections 9 and 10
- §9 is labelled "evidence only; no proof depends on them" (line 650) ✓. I rechecked the arithmetic of the prose: the products
  (1.9049 − λ^{−1/2}L̃_λ)λ^{1/2} = 0.584, 0.583, 0.584 and (2.0705 − λ^{−1/2}L_λ)λ^{1/2} ∈ [0.54, 0.59] (from the quoted values at λ = 100.37,
  200.37, 400.37, 800.37, 1600.37); the increments 0.722, 0.710, 0.707, 0.705, 0.705 and 0.509 per unit of log t; the ratio increments 0.04 and
  0.16; the ratios in Table 1 (Λ/Λ̃) and of the rotated ellipse (1.164, 1.424); the Gaussian heuristic (E|X| = σ(2/π)^{1/2}, slope
  2√2/π^{3/2} = 0.50795, divided by 4√2B₀/π² gives √π/(2B₀) = Γ(¾)/(2Γ(¼)) = 0.16899). All correct.
- §10: Problems 10.1–10.5 are posed as questions; the slope Γ(¾)/(2Γ(¼)) is stated only as a question "suggested by the heuristic and the
  numerics"; the last paragraph makes "no claim beyond Corollary 1.5" for m ≥ 3 or α > 0 ✓. Problem 10.2's "This holds for polygons [NP, §0]" ✓
  (items 1), 2)). The Podkorytov example (line 698): [Li06, Theorem 6.1] is credited to [P5] there, which is exactly the paper's [Po84]
  (Zap. LOMI 139 (1984), 148–155; English transl. J. Soviet Math. 36 (1987), 276–282), and states, for every p > 2, a compact convex set with
  C₁ln^pN ≤ L ≤ C₂ln^pN ✓. (Li06 states it for N ≥ 2, the paper for λ; immaterial.)

## 4. Code

- `code/constants.py` rerun single-threaded (OMP/OPENBLAS/MKL threads = 1; numpy 2.5.5, scipy 1.18.1, mpmath 1.3.0) in `/tmp/aud2/`: the output
  is **identical** to `code/constants.txt` (empty diff), 0.24 s.
- Independent recomputation (my own mpmath script, 25 digits, different formulas where possible): B₀ = 5.2441151085842 (beta function and
  direct quadrature); 3.0057126538, 1.8006326323, 0.0864683234, 1.9487012517, 3.5744148736, 1.5141455257, 0.5946357259, 27.5068462075; the
  disc constant by a **two-dimensional** quadrature of |ξ|^{−3/2} over Q (constants.py uses a polar formula): ∫_Q|ξ|^{−3/2} = 9.4005175828,
  (2/π²)·that = 1.9049431367 ✓; Γ(¾)/(2Γ(¼)) = √π/(2B₀) = 0.1689945600 ✓; Σ_{n≠0}|n|_∞^{−3} = 8ζ(2) ✓.
- `code/direct.py`, spot-check (`/tmp/aud2/spot_direct.py`; importing the module only, single-threaded):
  - my own brute force for L_λ (product of the one-dimensional column sums on a 1024² midpoint grid, no FFT) against `L_direct`:
    t = 1, λ = 6.37: 4.646620 vs 4.646136 (rel. 1.0·10⁻⁴); t = 2, λ = 8.37: 6.481726 vs 6.481376 (5·10⁻⁵); t = 4, λ = 5.37: 5.926450 vs
    5.926747 (5·10⁻⁵);
  - my own brute force for L̃_λ (midpoint rule on a 4096² grid of |λ t J₁(2πλh)/h|, h = (t²ξ₁² + ξ₂²)^{1/2}) against `tL_direct`: agreement to
    5·10⁻⁹, 2·10⁻⁷, 2·10⁻⁷;
  - two rows of Table 2 recomputed with `direct.py`: (t, λ) = (16, 25.37): 1.3046 ✓; (1, 50.37): 1.0945 ✓.
  - All 24 entries of `code/direct.txt` agree with Table 2 to within 2·10⁻⁴ (checked by eye, entry by entry) ✓, as the paper says.
  (The import created a `__pycache__` directory in `code/`; it is git-ignored and I deleted it.)

## 5. Statements, credits, novelty, interpretation

- Interpretation (lines 80–89 and Remark 1.9): the verbatim quote ("In particular … with some absolute constants c and C. An interesting
  unsolved problem is whether the same is true …") together with items 1), 2) of [NP, §0] supports "absolute constants" as the content of
  "the same"; λ₀ = λ₀(W) as in [NP]; the equivalent inf/sup form is correct; varying shapes with λ are explicitly excluded; other readings are
  discussed in Remark 1.9 and are answered or declared open correctly ✓.
- Statement wording vs. status: the abstract, §1.3 and §1.6 claim exactly what is proved. The lower inequality with an absolute constant is
  presented as open (line 120, Remark 1.9(3), Problem 10.1) ✓. Numerical values (≈ 2.07 for the disc, the slope 0.16899) are labelled as
  evidence/heuristic ✓. Theorem 1.6(a) is stated with rounded-up constants 1.12, 0.60 (proof: 1.1108, 0.5947) ✓.
- Credits (lines 183–185): Babenko, Shapiro, Liflyand (§1.4) with verbatim quotes, all checked against the sources (below) ✓;
  Podkorytov 1977 ✓ (but see R2 for a missing hypothesis); Yudin–Yudin 1977, Cor. 2 ✓ (as in [LPS]: "a similar result was independently
  obtained in [15, Cor. 2]"); [LPS, Corollary 2] ✓ ("proved in [11] for two dimensions"); [LPS, Proposition 1] ✓; [LPS] remark: content ✓,
  location ✗ (R1). Classical orders in Theorem 1.7: Yudin [Yu75] (upper), Il'in [Il] (disc, lower) and [LRZ] (lower) — correct in substance;
  see O7 for two precision points. Hlawka [Hl] and Herz [He] for (F6) ✓.
- Novelty (line 186): "As far as we can tell" for Theorem 1.2(ii) with Corollary 1.5, the lower bound of Theorem 1.3, Corollary 1.4 and
  Theorem 1.6; the orders in Theorem 1.7 declared classical and only the comparison constants "not found in the literature"; Proposition 1.8
  "elementary and probably known"; Theorem 1.2(i) and the moment bounds "routine". Appropriately hedged ✓. The sentence "the factor is necessary
  in this regime; we do not obtain a lower bound that is uniform in both dilation parameters" (line 185) is accurate and honest ✓.

## 6. Citations

- [NP] quote (lines 72–78) — compared character by character with `kkr.tex` lines 1555–1567 (md5 cb681018…, 1573 lines) and with `NOTE.md` §1:
  **verbatim**, including the misprint [−1/2,1/2] in the last integral, which the paper points out (line 80) ✓. Location "§6, last paragraph,
  … follows part III of Proposition 2" ✓; §6 title "What to do with an arbitrary polygon" (line 1206) ✓; items 1), 2) at lines 443–460 ✓ and
  their paraphrase on line 67 ✓.
- [Li06] (survey PDF and text in /tmp): §0.6 quote **verbatim** ✓; the quote after Theorem 2.2 **verbatim** ✓ ([Ba2] there = Babenko's preprint ✓);
  Theorem 1.1 (spherical partial sums, two-sided order) ✓; Theorem 2.2 (Bochner–Riesz, 0 ≤ α < (n−1)/2, credited to [I, Ba2, IA]) ✓;
  Theorem 1.2 (Podkorytov [P0] = [Po77]; B ⊂ [−N₁,N₁]×…, N₁ ≥ N₂ ≥ …, interval sections ⇒ O(√(N₂⋯N_n)(1 + ln(N₁/N₂)))) ✓ as a label;
  Theorem 6.1 ([P5] = [Po84]) ✓; §1 for the classical orders ✓ (see O7). Bibliographic data of [Il], [IA], [Sh], [Yu75], [YY], [Po77], [Po84],
  [LRZ] agree with Li06's reference list ✓.
- [Ba] (English translation, Eurasian Math. J. 9:4): "Remark 2. It could be tempting to find an asymptotics of Λ∞(N, α), but this question seems
  to be extremely difficult." — **verbatim**, and it closes §2 (it follows (2.39)–(2.42), and §3 starts right after) ✓.
- [Li18]: "the main open problem posed in this work (see also [8]) yet remains unsolved" **verbatim** ✓; "Prove or disprove that there is an
  asymptotics in (3.1), or, in other words, whether there is or not the limit as N → ∞ of Λ(N,α)/N^{(m−1)/2−α}" **verbatim** (the source ends
  with "?") ✓; [8] = Shapiro ✓; (3.1) = the two-sided bound ✓.
- [CP]: Corollary 7.8 and Lemma 6.5 — numbers, hypotheses and formulas exactly as cited ✓ (also Definition 6.1 of "polygon" covers convex
  polygons). Title and author line of [CP] ✓.
- [LPS]: Corollary 2 ✓, Proposition 1 ✓, "end of §2" ✗ → R1. Bibliographic entry (J. Math. Sci. (N.Y.), published online 22 October 2026,
  doi 10.1007/s10958-026-08673-z) ✓ against the article's own metadata.
- Textbook items ([SW], [Ti] Thm 5.9, [KN] Ch. 2 Thm 2.5, [St] Ch. VIII §1.3, [Hö] Thm 7.7.5, [Wa] §7.21, [DLMF] §§10.14, 10.17): not
  re-checked against the books (not available); the statements used agree with the standard ones as I know them, and nothing depends on the
  exact numbering (the paper proves (F1) itself).

## 7. Build and hygiene

- Fresh build in `/tmp/aud2/build/` (copy of `main.tex`, three `pdflatex` passes, aux files only there): exit 0, **no warnings, no undefined
  references or citations, no overfull or underfull boxes** in the final log.
- The rebuilt PDF has 19 pages; `pdftotext` of the rebuilt and of the committed `main.pdf` are **identical** — the committed PDF is current.
- `pdfinfo main.pdf`: Title as in the paper, **Author "Curated by Paata Ivanisvili"**, **Creator and Producer empty** ✓.
- Author line `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` (line 43), no affiliation, address or e-mail ✓; [CP] cited with the same
  author line ✓.
- Acknowledgments (lines 726–727): exactly the project's standard closing line (identical in all papers under `paper/`) ✓. No other company
  or product name occurs in `main.tex` (searched) ✓.
- No auxiliary files in `paper/dirichlet-convex/` ✓. `main.tex` and `main.pdf` hashes unchanged during the audit (36407df2…, a70506fb…).

## 8. Verdict and changes

**PASS WITH MINOR REVISIONS.**

Required changes (both in the credits paragraph, `main.tex` line 185; neither affects any result):

- **R1** (location of the [LPS] remark). Replace "At the end of \S2 of \cite{LPS} the authors remark that the logarithmic factor may be necessary
  and that a sharp lower estimate is open, even for diagonal dilations of the unit disc." by
  "At the end of \cite{LPS} (in its last section, ``Sharpness: analysis and discussion''; the sections are not numbered) the authors remark
  that the logarithmic factor may be necessary and that a sharp lower estimate is open, even for diagonal dilations of the unit ball (the unit
  disc in dimension two)." Reason: the published article (open access; I read it) has unnumbered sections "Introduction", "Upper estimates",
  "Sharpness: analysis and discussion"; the remark is the end of the last one (quoted in §1.6 above). `STATUS.md` item 10 and its References
  note ("the full text was not accessible to the writer") should be updated accordingly.
- **R2** (hypothesis in Podkorytov's bound). In "Podkorytov \cite{Po77} proved that $L_\lambda(W)\le C\sqrt{\lambda b}\,(1+\log\frac ab)$ for
  every set $W\subset[-a,a]\times[-b,b]$ whose horizontal and vertical sections are intervals", insert the hypotheses: "… proved that, for
  $a\ge b$ and $\lambda b\ge1$, $L_\lambda(W)\le C\sqrt{\lambda b}\,(1+\log\frac ab)$ with an absolute constant $C$ for every set …". Reason: as
  written (all λ > 0) the inequality is false: for W = [−a,a]×[−b,b] and λb < 1 the kernel is a one-dimensional Dirichlet kernel of degree
  ⌊λa⌋, so L_λ ≈ (4/π²)log(λa), while C√(λb)(1 + log(λa) − log(λb)) is smaller when λb is small and λa large. [LPS, Corollary 2] assumes
  1 ≤ R₁ ≤ R₂ (and [Li06, Theorem 1.2] orders N₁ ≥ N₂ and states an O-bound). The paper uses the bound only as λ → ∞, so nothing else changes.

Optional:

- **O1** Lines 160 and 697: "for every bounded set" → "for every bounded measurable set" (as in Proposition 1.8).
- **O2** Line 476: "the numerical value 1.9049… of the last integral" → "of the last expression" (∫_Q|ξ|^{−3/2} itself is 9.4005…).
- **O3** Line 160 ("Theorem 1.7 applies to ellipses that are not centred at 0") and Remark 4.4, line 420 ("Theorem 1.7 applies to E + x₀"):
  add "if 0 ∈ int(E + x₀)" (a hypothesis of Theorem 1.7).
- **O4** Corollary 1.4 (line 117) and its proof (line 474): "for every C < ∞" → "for every C ≥ 0"; for C < 0 the claim is trivial, but then
  a > 2e^{C/0.0864} allows a < 1 = b, outside Theorem 1.3.
- **O5** §7, proof of (c), lines 622–627: the Hessian argument is correct, but a shorter one is available: by (7.1) and the injectivity of x,
  ∇Ψ(ξ) = 0 forces ω_{ξ+n} = ±ω_{ξ+m}, i.e. ξ ∈ ℓ, so every critical set lies in the null line ℓ. (Also, with ∫_{S¹}ρ = |∂W| the same
  computation gives the sharper bound |∂W|^{1/2}/π ≤ (2ρ_max/π)^{1/2} in (c); not needed.)
- **O6** §7, proof of (a): the same ingredients (Lemma 3.2(b) for F = |c₊e(θ) + c₋| on Q_η, the remainder in (7.2) and the bound on
  {|ξ| < η}) give the matching upper estimate, so λ^{−1/2}L̃_λ(W) converges, to ∫_Q∫₀¹|c₊(ξ)e(θ) + c₋(ξ)|dθdξ; this could be stated.
- **O7** Line 185, classical orders for Theorem 1.7: [Li06, §1] describes Yudin's upper bound [Yu75] for "balanced" sets (δx ∈ B for
  |δ| ≤ 1); for non-symmetric W the upper order also follows from [Po77] ([Li06, Theorem 1.2]), since sections of convex sets are intervals.
  The [LRZ] lower bound is [Li06, Theorem 4.2] in §4 (in §1 the general lower bound is Theorem 1.3, credited to Liflyand). Suggest
  "see [Li06, §1 and Theorem 4.2]" and adding [Po77] to the upper bounds.

Notes for the coordinator (not paper changes): `STATUS.md` item 10 and its [LPS] References entry can be updated (the full text of [LPS]
is open access and agrees with the paper's labels Corollary 2 and Proposition 1). No proof gap was found anywhere in the paper.

## Re-review (round 1)

Re-reviewed version: `main.tex` md5 000ea833fd9f7934056fb1c0faf75301 (816 lines), `main.pdf` md5 eabbffc6cd6d582d819e1cd70a422479
(19 pp.), with `REVISIONS.md`, `STATUS.md` and `code/`. Compared by `diff` against my copy of the refereed `main.tex` (md5 36407df2…).
Started 2026-12-07 10:45 UTC; scratch work in `/tmp/aud2/rr1/` and `/tmp/aud2_rr1_bitid/`. Status: **complete**; verdict **PASS**
(see R.6).

### R.1 The strengthening of Theorem 1.6(a): my derivation, written before reading the new proof in `main.tex`

Claim to prove: for every closed ellipse E centred at 0 with semi-axes a ≥ b, lim L_λ(E)/L̃_λ(E) ≤ 1.12 + 0.45(a/b)^{1/2}.

The unchanged part of §6 gives ρ(E) ≤ S(E)/(√2 Λ̃(E)) (Theorem 1.2(iii)), S(E) ≤ (π/2)Λ̃(E) + (∫_{ℝ²∖Q}A²)^{1/2} (√(x+y) ≤ √x + √y,
Cauchy–Schwarz on Q with |Q| = 1, Tonelli, and the tiling of ℝ²∖Q by the Q + n, n ≠ 0, up to null sets), and Λ̃(E) ≥ 1.8006 b^{1/2}
((6.1), checked in the first round). So everything rests on a bound for ∫_{ℝ²∖Q}h^{−3}, h(ξ) = (a²(ξ·u)² + b²(ξ·v)²)^{1/2}.

*Key estimate: ∫_{ℝ²∖Q}h^{−3} ≤ 4π/(ab²).* If ξ ∉ Q then |ξ|_∞ > ½, so |ξ| > ½. Put y = (ξ·u, ξ·v) (an isometry) and z = (ay₁, by₂), so
dξ = dy = dz/(ab) and h = |z|. The condition |y| ≥ ½ reads z₁²/a² + z₂²/b² ≥ ¼, and since a ≥ b, z₁²/a² + z₂²/b² ≤ |z|²/b²; hence
|z| ≥ b/2 on the image of {|ξ| ≥ ½}. Therefore
∫_{ℝ²∖Q}h^{−3}dξ ≤ (ab)^{−1}∫_{|z|≥b/2}|z|^{−3}dz = (ab)^{−1}·2π∫_{b/2}^∞r^{−2}dr = (ab)^{−1}·2π·(2/b) = 4π/(ab²).
(The old bound was 16√2/(ab²) ≈ 22.6/(ab²); 4π ≈ 12.57. For the disc, a = b, the exact value over ℝ²∖Q is 8√2 ≈ 11.31 < 4π, so the new
bound is not far from sharp there; for a ≫ b the exact value over {|ξ| ≥ ½} is 8E(k)/(ab²) → 8/(ab²), E the complete elliptic integral.)

*Consequence.* ∫_{ℝ²∖Q}A² = (ab/π)²∫_{ℝ²∖Q}h^{−3} ≤ 4a/π, so (∫_{ℝ²∖Q}A²)^{1/2} ≤ 2(a/π)^{1/2} = 1.128379…a^{1/2}, and
ρ(E) ≤ π/(2√2) + 1.128379/(√2·1.8006)·(a/b)^{1/2} = 1.110721… + 0.443122…(a/b)^{1/2} ≤ 1.12 + 0.45(a/b)^{1/2}.
(With the exact Λ̃ lower bound 4√2/π instead of 1.8006 the coefficient is exactly √π/4 = 0.443113….) **The strengthened statement is true.**

*Comparison with the new proof (`main.tex` lines 492–507, read after the above): VALID.* I checked each step.
- **Inclusion.** ℝ²∖Q ⊂ {|ξ| ≥ ½}.
- **Polar coordinates.** These are taken in the orthonormal frame (u, v), and h(ξ) = r g(s) with g(s) = (a²cos²s + b²sin²s)^{1/2}. The
  bound ∫_{1/2}^∞ r^{−2}dr · ∫_0^{2π}g^{−3} = 2∫_0^{2π}g^{−3} = 4∫_0^π g^{−3} is correct, since g has period π.
- **Substitution.** On (0, π), w = (a/b)cot s is a decreasing C¹ bijection onto ℝ, with sin s > 0. We have
  a²cos²s + b²sin²s = b²sin²s(1 + w²), sin²s = (1 + b²w²/a²)^{−1} and ds = −(b/a)sin²s dw. These give
  ∫_0^π g^{−3} = (ab²)^{−1}∫_ℝ(1 + b²w²/a²)^{1/2}(1 + w²)^{−3/2}dw ≤ π/(ab²), because b ≤ a.
- **Constants.** 4a/π, 2/√π = 1.1283792 ≤ 1.1284, 1.1284/(√2·1.8006) = 0.4431297 ≤ 0.4432, π/(2√2) = 1.1107207 ≤ 1.1108, and
  1.1108 + 0.4432√t ≤ 1.12 + 0.45√t.
- **The other steps of §6 are unchanged.** These are Theorem 1.2(iii), the tiling and Cauchy–Schwarz step, and (6.1); they were checked
  in round 1. Theorem 1.6(a) needs only E centred, which Theorem 1.2 covers for every orientation.

The paper's route (polar coordinates and the substitution, the same as referee 1's §1.3) differs from mine (a linear change of variables
and the inclusion {|y| ≥ ½} ↦ {|z| ≥ b/2}). Both give exactly 4π/(ab²).

*Numerical cross-check (evidence only; `/tmp/aud2/rr1/tail_check.py`).*
- **Method.** I computed ab²∫_{ℝ²∖Q}h^{−3} exactly as a one-dimensional integral. In the direction θ the ray leaves Q at radius
  1/(2max(|cos θ|, |sin θ|)), so the value is ∫_0^{2π}2max(|cos θ|, |sin θ|)·ab²·h(θ)^{−3}dθ.
- **Range.** a/b ∈ {1, 1.5, 2, 4, 16, 64, 256, 1024}, and 25 orientations of the major axis, φ = kπ/48, 0 ≤ k ≤ 24.
- **Results.** The maximum is 11.313708 = 8√2 (the disc). For a/b = 2 the values lie between 8.485 and 8.944, and for a/b = 1024
  between 5.662 and 8.000. All are below 4π = 12.566371; the old bound was 16√2 = 22.627417.
- **`code/constants.py`.** It prints ab²∫_0^{2π}g^{−3} = 2π, 4.28921088758, 4.00246366504 and 4.00001491121 for a/b = 1, 4, 64,
  1024. These equal 4E(k) with k² = 1 − b²/a², and all are ≤ 2π as claimed.

*Dependants.* No occurrence of 0.60, 0.5947, 1.5142 or 16√2 remains in `main.tex`. Line 144, Remark 1.9(2) and Problem 10.3 use only
the order (a/b)^{1/2}, so they are unaffected.

**Verdict on the strengthening: fully justified; no reversion is needed.**

### R.2 Required changes of both reports

The diff has 18 hunks in the body and three in the bibliography. Four of the body hunks form the new proof of Theorem 1.6(a) (R.1).
Every hunk is accounted for below or in R.3; there is no other change.

**My R1 merged with referee 1's R2 (line 184): applied, and it now matches the article exactly.**
- *Location.* I re-read the open-access text of [LPS] (HTML and PDF, copies in /tmp).
  - The last section is "Sharpness: analysis and discussion". Its last two paragraphs are the remark ("The result obtained is somewhat
    surprising. … the logarithmic factor in the latter may be necessary. … Hence, a sharp lower estimate is open even for the case where
    B is the unit ball, and as R, we consider the family of diagonal matrices in Example 2.") and "Concluding, …".
  - After that come only the declarations ("Data availability", author contribution, funding).
  - So "At the end of [LPS] (in the penultimate paragraph of its last section, ``Sharpness: analysis and discussion''; the sections are
    not numbered)" is right.
- *Content.*
  - "The latter" in the remark is (3), the bound of [LPS, Corollary 2], i.e. Podkorytov's bound restated, which is the bound the paper's
    previous sentence discusses.
  - Example 2 of [LPS] is R = diag(R₁, …, R_d), so "diagonal dilations of the unit ball (the unit disc in dimension two)" is faithful.
- *Wording.* My wording is used, plus "the penultimate paragraph of", which is correct.
- *`STATUS.md`.* Updated in lines 36–37 and 104 and in the [LPS] note (lines 129–133).

**My R2 (line 184): applied verbatim.** The text reads "proved that, for $a\ge b$ and $\lambda b\ge1$, … with an absolute constant $C$
for every set …". This also settles referee 1's O6.

**Referee 1's R1 (now line 685): applied verbatim.** The new sentence is correct: Theorem 1.3 gives 0.0864 ≤ liminf ρ(t,1)/log t and
limsup ρ(t,1)/log t ≤ 0.434, as line 722 also says.

**Referee 1's R3 (line 184; bibitem [CoS], lines 742–743): applied correctly.** This is the main option, with the adjustments listed in
`REVISIONS.md`. I checked them against the article itself, read in an archived copy of the publisher's PDF in /tmp, 10 pp.
- **p. 617 (introduction).** "Recently Yudin [12] obtained the estimate ‖F_R‖₁ = O(R^{(N−1)/2}) if f is the characteristic function of a
  closed balanced set C, whose boundary has finite upper Minkowski measure." So "Yudin [Yu75] for balanced sets …, in both cases with
  boundary of finite upper Minkowski measure" is right.
- **Example 1 (p. 619).** The characteristic function of an open bounded set whose boundary has finite upper Minkowski measure satisfies
  (3)–(6) with n = α = β = 0.
- **Theorem 1 (p. 621).** Here F_R(t) = Σ_m f(R^{−1}m)e(m·t) on T^N, identified with the unit cube Q_N centred at 0, which is exactly
  the paper's normalisation, and the theorem holds "for all R > 0", so real dilations are covered. With γ = min(1, α + ½, β + 3/2) = ½
  (their (10)) and N = 2, we have n + γ = ½ < N/2 and p_f = 4/3 > 1, so (17) gives ‖F_R‖₁ ≤ A R^{1/2}.
- **Conclusion.** "[CoS, Theorem 1 and Example 1] for all bounded open sets" is accurate and agrees with [Li06, Theorem 4.1], whose
  statement I re-read.
- **"For convex $W$ also Podkorytov's bound above".** This is correct: a convex body has interval sections and lies in some centred
  rectangle [−a, a]×[−b, b], so the bound gives O_W(λ^{1/2}) for λ ≥ 1/b.
- **Line 186.** "the orders are classical" is now accurate.
- **Bibliographic data of [CoS].** These agree with the DOI record and zbMATH 0503.42019: Trans. Amer. Math. Soc. 266 (1981), no. 2,
  617–627.
  - The title's "on the N-dimensional torus" is as in the article and zbMATH; the DOI record has "of the".
  - The archived scan's last numbered page is 626, while every registry gives 617–627. No change is needed.

**Referee 1's R4 (lines 701–705, 707, 716; bibitem [Gu], lines 751–752): applied correctly.**
- **(a): two deliberate deviations from the report's text, both right.**
  - *The square.* I checked it in the page image of [Li06, p. 19], Theorem 1.4: "Assume that a convex set B is included into T². Then
    for sufficiently large N the inequality ‖S_{NB}‖ ≥ CN^{1/2}(∫_T √ρ(φ) dφ)² holds, where ρ(φ) is the curvature radius of ∂B at the
    point where max{x₁cos φ + x₂sin φ : x ∈ B} is attained". The survey adds that liminf ‖S_{NB}‖/N^{1/2} = 0 forces ρ = 0 for almost
    all φ.
  - *The class.* It is restricted to convex bodies W ⊂ (−π, π)² with 0 ∈ int W.
  - *Independent confirmation.* The zbMATH review of [Gu] (0831.42004) states L(RW) ≥ (√R/2000)(∫_{−π}^{π}√ρ(φ) dφ)² for every
    compact convex W ⊂ ℝ² and all sufficiently large real R, "without assumptions on the smoothness of the boundary", where ρ(φ) is the
    curvature radius at the point with outer normal (cos φ, sin φ). It adds the same remark on liminf.
  - *So the displayed statement is a special case of both sources.* "With a constant C > 0" is true (the review even gives the absolute
    constant 1/2000), "no smoothness of ∂W is assumed" and "unless ρ = 0 almost everywhere" are as in both sources, and "it does not
    compare L_N(W) with L̃_N(W)" is accurate.
  - *Attribution.* "According to [Li06, Theorem 1.4]" is appropriate, since the article itself was not consulted.
- **(b) and (c): verbatim.**
- **(d): the bibitem agrees with the zbMATH record.** It has Vestnik S.-Peterburg. Univ. Ser. I Mat. Mekh. Astronom. 1993, no. 2,
  119–121, and the English translation in vol. 26, no. 2, 69–71. The spelling "Gutierrez Gonzales" is as in zbMATH and [Li06].

**[Yu75], corrected by the reviser (line 809): correct.** The DOI record 10.1007/BF01149012 gives V. A. Yudin, "Behavior of Lebesgue
constants", Math. Notes 17, issue 3, 233–235 (March 1975). Reference [12] of [CoS] also gives 233–235. The old pages 369–374, taken
from [Li06], were wrong.

**Conclusion.** All required changes of both reports are applied correctly and completely.

### R.3 Optional changes, declined items

**Applied optional changes: all correct, and none adds a claim beyond what is described.**
- **Referee 1's O1.** This is the strengthening (R.1).
- **Referee 1's O3 (line 656).** In `code/direct.txt`, 4.646572 (brute force) against 4.646136 (oversampling 8) is 4.4·10⁻⁴ absolute
  and 0.94·10⁻⁴ relative, so "agrees to $10^{-4}$ in relative terms" is right.
- **Referee 1's O4 (line 176).** The [Li18] quotation now ends with its "?", as in the source.
- **Referee 1's O5 (line 243).** The argument is now complete. The set of points near which F vanishes is open by definition and
  nonempty under the contradiction hypothesis. It is closed in U: at a limit point all derivatives vanish by continuity, so F vanishes
  near it by analyticity.
- **Referee 1's O6.** It is part of my R2.
- **Referee 1's O7 and my O7 (line 184).** The text has "see [Li06, §1 and Theorem 4.2]" and the Podkorytov pointer, which is correct
  (see R.2).
- **My O1 (lines 160 and 701).** "for every bounded measurable set" matches the hypothesis of Proposition 1.8.
- **My O2 (line 477).** "of the last expression" is right.
- **My O3 (lines 160 and 420).** "but contain 0 in their interior" and "if 0 ∈ int(E + x₀)" supply the hypothesis 0 ∈ int W of
  Theorem 1.7.
- **My O4 (lines 117 and 475).** With C ≥ 0, a > 2e^{C/0.0864} forces a > 2 > b = 1, inside Theorem 1.3, and the proof's
  ρ(a,1) ≥ 0.0864 log(a/2) > C holds.

**Declined items: the reasons are sound.**
- **Referee 1's O2.** It improves only a constant in Theorem 1.6(b) and would require rewriting a verified statement and proof.
- **Referee 1's O8.** It is a research question. Even with the absolute constant of [Gu], the suggested argument needs a new upper bound
  for L̃_λ, i.e. a new claim.
- **My O5.** The Hessian argument was found correct by both audits.
- **My O6.** It would add a new statement that no result needs.

### R.4 Build, PDF, metadata, writing rule, code, `STATUS.md`

**Build.** Three pdflatex passes on a copy in /tmp all exit with status 0. The final log has no warning (the only match is the banner of
the package infwarerr), no undefined reference or citation, and no overfull or underfull box. I deleted the auxiliary files in /tmp
afterwards. The paper directory contains no auxiliary file and no `__pycache__`.

**The committed PDF is current.**
- A rebuild with SOURCE_DATE_EPOCH set to the PDF's CreationDate (2026-12-07 10:35:07 UTC) and FORCE_SOURCE_DATE=1 is bit-identical to
  `main.pdf` (md5 eabbffc6cd6d582d819e1cd70a422479).
- Without these settings, the text extracted by pdftotext is identical.

**Metadata.**
- pdfinfo gives Title = the paper's title, Author = "Curated by Paata Ivanisvili", empty Creator and Producer, empty Subject and
  Keywords, and 19 pages.
- Line 43 is `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, and `pdfauthor` is set accordingly.
- The author line occurs 11 times in the PDF text and is never upper-cased.

**Writing rule.**
- `main.tex` contains no company or product name except the project's standard acknowledgment line (line 735). That line is unchanged
  from the refereed version and identical to the closing line of 41 other `paper/*/main.tex`.
- `REVISIONS.md`, `STATUS.md`, `code/` and this report contain none.
- Third-party texts ([LPS], [Li06], [CoS], the zbMATH and DOI records) were kept in /tmp only.

**Code.** `code/constants.py` was rerun single-threaded (taskset -c 0; OMP/OPENBLAS/MKL threads = 1) from a copy in /tmp, taking
0.5 s. Its output is byte-identical to `code/constants.txt` (md5 dbd5ab0074dd075b72c6981257eb5c4e). `code/direct.py` and
`code/direct.txt` have the same md5 sums as in the refereed version; I spot-checked them in round 1 (§4).

**`STATUS.md`.** It is updated consistently:
- the [LPS] location;
- the constants of Theorem 1.6(a), old and new (line 70);
- the `constants.py` lines;
- the notes on [CoS], [Gu], [Yu75] and [Li06];
- the dated audit lines.

`main.tex` has 25 `\bibitem`s.

### R.5 Optional remarks for this round (no change required)
- **[Gu] (lines 701–705).** If desired, "with a constant $C>0$" could become "with an absolute constant $C>0$ ($C=1/2000$ in the zbMATH
  review of \cite{Gu})". The review also states the bound for every compact convex W ⊂ ℝ² and real dilations. The present, weaker
  wording is correct.
- **ρ(φ) for a general convex body.** For such a body ρ(φ) is defined only for almost every φ, so "(defined for almost every φ)" could
  be added. The paper's wording is that of both sources.

**Scratch-directory note.** The scratch path `/tmp/aud2/rr1` turned out to contain files of an unrelated earlier run (05:25–05:34 UTC).
I did not use them. My `rm -f main.*` in its `build/` subdirectory, run before building, may have removed that run's LaTeX outputs there.
These were scratch files in /tmp only; nothing in the repository was affected.

### R.6 Verdict (re-review, round 1)

**PASS — no required change remains.**
- The strengthened Theorem 1.6(a), 1 < lim L_λ(E)/L̃_λ(E) ≤ 1.12 + 0.45√(a/b), is fully justified. I derived the key estimate
  ∫_{ℝ²∖Q}h^{−3} ≤ 4π/(ab²) independently, checked the paper's proof line by line, and confirmed it numerically.
- The required changes of both reports are applied correctly and completely:
  - the [LPS] sentence matches the article exactly;
  - Podkorytov's bound carries a ≥ b, λb ≥ 1 and an absolute constant;
  - [CoS], [Gu] and the corrected [Yu75] pages are accurate and correctly used.
- The applied optional changes are correct, and the declined items have sound reasons.
- The build is clean, the committed PDF is current, and the metadata and writing rule hold.
- `code/constants.py` reproduces `constants.txt` exactly.

Status: **complete** (2026-12-07, 10:57 UTC).

