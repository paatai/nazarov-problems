STATUS: COMPLETE (2026-12-07 23:48 UTC) — hostile audit with literature check. No fatal error: Theorem A VALID; constraint (ii) VALID WITH FIXES; all other [proved] claims VALID; Theorem A new as far as we can tell. Audited version: `constructor_A.md` "v2 final for this round" (file dated 2026-12-07 23:06 UTC) and `code_A/` (files dated 2026-12-07 22:46–22:54 UTC). Independent code: `code_audit/audit_checks.py`.

# Hostile audit (with literature check) of constructor A — target quasisymmetry-scale, N083 / P034-Q3

**Bottom line.** I tried to break every [proved] claim line by line and could not. No fatal error. Theorem A (question (b): YES) is
**VALID**, with only one-sentence fixes (none affects any inequality or constant). Lemmas 2.1–2.3 and 3.1–3.3, Remarks 2 and 4, Proposition B,
Corollary B′ and Lemma 6.1 are VALID. The "constraint (ii)" of §6 is VALID WITH FIXES (it needs a precise formulation, and its
informal corollary has a loophole). Independent high-precision numerics (ball arithmetic, with the surrogate NPS function of
`code_A`) reproduce the sign mechanism, confirm the exact master formula (4.1) at the construction, and confirm the path bound (P3)
with a wide margin. Literature: the statement of Theorem A appears to be **new as far
as we can tell**; the closest known result is a *fixed* (not vanishing, not centred) sign imbalance for spherical harmonics at radii
from C/√λ up to λ^{−1/4}/C (Muirhead–Wigman 2026, deterministic "sign-barrier"), which neither implies nor is implied by Theorem A.
The ingredients are classical (Bauer–Peschl/Vekua representation, the NPS function), and a contour deformation of an integral
transform of the NPS function also appears in an unrefereed 2026 preprint in a different setting (harmonic functions in ℝⁿ, n ≥ 3).
One problem found outside the audited file: `blind_statements.md` Q3 states Lemma 6.1 in the reverse (and false) direction — see
§2.13.

## 1. Verdict table

| id | claim (constructor_A) | verdict | fixes / remarks |
|---|---|---|---|
| C1a | Lemma 2.1: deg p ≤ n ⇒ T_n[p] ∈ ℋ_n | **VALID** | DLMF 14.3.1 and 14.9.3 are quoted exactly (checked against the DLMF pages). Independently re-derived via the NPS Lemma 6.1 basis (no sign conventions involved) and checked symbolically. |
| C1b | Lemma 2.2: integral form (2.1) for every polynomial p with p(0) ∈ ℝ and every path | **VALID** | Every step re-derived (integration by parts, substitution t=(1−s)z, Beta integral). Checked numerically at full degree with coefficients up to 10⁶ (agreement 4·10⁻⁴³ relative). |
| C1c | Lemma 2.3: kernel bound and corollary | **VALID** | Sharp at w = 0 (equality); adversarial search never exceeds 1. |
| L3.1 | NPS entire function E (6.2)–(6.3) | **VALID** | Proof as in NPS §6.1; constants checked (cos y ≤ −1/2 on the layer, Cauchy-transform bound). |
| L3.2 | bounds for F_R | **VALID** | — |
| L3.3 | \|φ_j\| ≤ (2/log j)^j, j ≥ j₀(R) | **VALID** | — |
| C2 | **Theorem A** (ratio ≤ 17/log n ≤ 35/log λ_n on B(𝐧, c/n), u_n(𝐧)=0, every c < j_{0,1}, n ≥ n₀(c)) | **VALID** (one-sentence fix F1; citations F5) | Every inequality of §4 re-checked, including the numerical constants 1.97, 1.4, 5, 16.5, 17, 35; (P3) also tested numerically (§3.4). All estimates are uniform in n and in r ≤ c/n; the only role of c < j_{0,1} is P_n(cos ϑ) ≥ μ/2 > 0 on B (Mehler–Heine). u_n(𝐧)=0 exactly; u_n ≢ 0 follows from the proof but is not stated (F1). |
| C2′ | Remark 2: same bound simultaneously for all r ≤ c/n (u_n depending on r) | **VALID** | — |
| C2″ | Remark 4: u_n is NPS's own transplanted example, δ_N ≈ c/N | **VALID** | Constant 2^jA_j = (n+j)!/(j!(n−j)!) re-derived. |
| R3 | Remark 3 (doubling exponent ≈ e^R n^{1/8}) | not a [proved] claim | Should be tagged [heuristic] (fix F2). Consistent with NPS Thm 3.2, Donnelly–Fefferman and the catalogue's wavelength-scale constraint. |
| C3 | Proposition B (i)–(iii) | **VALID** | Cheng's theorem (Math. Z. 143 (1975)) applies (Ric ≥ 0, K = 0 comparison). |
| C3a | Corollary B′ | **VALID** | — |
| C3′ | Lemma 6.1 | **VALID** | The area identity used needs 2s ≤ π; the lemma holds for all s ∈ (ϑ_{n,1}, π] anyway (presentational fix F3). |
| C3″ | §6 constraint (ii) ("smooth off-vein limits force K ≤ j_{0,1}") | **VALID WITH FIXES** | Needs a precise formulation (fix F4); the informal consequence "the limit off the veins must be non-smooth" (constructor §6, NOTE (F7)) ignores the alternative b ≡ 0 that the statement itself allows. |
| C4 | (L_K), sub-lemma V, conjectures | not claimed (tagged [open]) | No verdict. The slit-disc and sector eigenvalues quoted are correct. The ∂̄-gluing sketch is explicitly unchecked and must stay [open]. |
| N1 | §7 numerics | **REPRODUCED** (evidence only) | Independent ball-arithmetic recomputation at n = 600 and 1000 (rigorous point values) and n = 4000 (midpoint arithmetic), §3.3. |
| LIT | novelty claims ("the new content is the estimate"; NOTE C2) | **VALID WITH FIXES** | New as far as we can tell (§4); add the classical and recent references (fix F5). |

## 2. Detailed checks

### 2.1 Lemma 2.1 (T_n[p] ∈ ℋ_n)
- DLMF 14.3.1 (checked on the DLMF page): 𝖯^μ_ν(x) = ((1+x)/(1−x))^{μ/2} 𝐅(ν+1, −ν; 1−μ; ½ − ½x), with 𝐅 = ₂F₁/Γ(c). With μ = −j:
  𝖯_n^{−j}(cos ϑ) = tan^j(ϑ/2) ₂F₁(−n, n+1; 1+j; sin²(ϑ/2))/j!. Since z = tan(ϑ/2)e^{iφ} and sin²(ϑ/2) = |z|²/(1+|z|²), this gives
  z^j F_{n,j}(x) = j! 𝖯_n^{−j}(cos ϑ) e^{ijφ}, as claimed.
- DLMF 14.9.3 (checked): 𝖯^{−m}_ν = (−1)^m Γ(ν−m+1)/Γ(ν+m+1) 𝖯^m_ν. For integer 0 ≤ j ≤ n, 𝖯_n^j(cos ϑ)e^{±ijφ} are (complex) spherical
  harmonics of degree n, so each term of T_n[p] is in ℋ_n. Real-valuedness: T_n[p] is a sum of real parts plus p₀P_n with p₀ ∈ ℝ.
- The restriction deg p ≤ n is necessary (for j > n, 𝖯_n^{−j} blows up at the south pole); the constructor states it.
- Independent, convention-free re-derivation: H_{n,j}(x) = r^{n−j}P_n^{(j)}(x₃/r)(x₁+ix₂)^j is a homogeneous harmonic polynomial of
  degree n (checked symbolically, `audit_checks.py lemma21` (a)), and T_n[at^j] = 2·j!(n−j)!/(n+j)!·Re(a P_n^{(j)}(cos ϑ) sin^jϑ e^{ijφ}) on the
  whole sphere (maximal relative discrepancy 9·10⁻⁵⁹ over 96 random samples, n ≤ 40, ϑ up to π − 0.05).

### 2.2 Lemma 2.2 (exact integral form (2.1))
- R_z(z) = P_n(1) = 1 and R_z(0) = P_n(cos ϑ): correct.
- The integrand R_z′(t)p(t) is a polynomial in t, so the integral is path independent: correct (path independence is the trivial part;
  the content is the value).
- p ≡ 1: right side = 2 − P_n − 2(1 − P_n) = P_n = T_n[1]. Correct (R_z(0) is real).
- p = at^j, j ≥ 1: ∫₀^z R_z′ a t^j dt = a z^j − a I_j, I_j = ∫₀^z R_z(t) j t^{j−1} dt, so the right side is 2Re(aI_j). With t = (1−s)z:
  t z̄ = (1−s)|z|² and (1−|z|²+2(1−s)|z|²)/(1+|z|²) = 1 − 2sx, so I_j = z^j j∫₀¹(1−s)^{j−1}P_n(1−2sx)ds. With P_n(1−2y) = ₂F₁(−n, n+1; 1; y) and
  j∫₀¹(1−s)^{j−1}s^k ds = k! j!/(k+j)! = k!/(j+1)_k one gets exactly F_{n,j}(x). Correct.
- ℝ-linearity: both sides are ℝ-linear in (p₀ ∈ ℝ, p_j ∈ ℂ). Correct; the hypothesis p(0) ∈ ℝ is used (for complex p₀ the formula would
  pick up Re/Im mixing).
- Numerics (`lemma22`): full degree n ∈ {3, 10, 25, 40}, random complex coefficients up to 10⁶, z up to |z| ≈ 1.6, straight and
  three-segment paths: max |difference|/(Σ|p_j|(1+|z|)^n) = 4·10⁻⁴³. At the actual construction (n = 400, 10²¹-fold cancellation) the
  three terms of (4.1), computed by quadrature along the contour Γ of Step 2b, add up to the directly summed u to ≤ 3·10⁻⁴⁵ (`terms`).

### 2.3 Lemma 2.3 (kernel bound)
- P_n^{(m)}(1) = (n+m)!/(2^m m!(n−m)!) follows from P_n(x) = Σ_k (−n)_k(n+1)_k/(k!)² ((1−x)/2)^k and (−n)_k(n+1)_k = (−1)^k(n+k)!/(n−k)!.
- (n+m)!/(n−m)! = Π_{i=1}^m (n+i)(n+1−i) = Π(λ_n − i(i−1)) ≤ λ_n^m: correct.
- Termwise majorant: |P_n′(1−w)| ≤ Σ_k P_n^{(k+1)}(1)|w|^k/k! ≤ (λ_n/2)Σ_k X^k/((k+1)!k!) ≤ (λ_n/2)I₀(2√X), X = λ_n|w|/2: correct.
- w = 2z̄(z−t)/(1+|z|²): correct; |w| ≤ 4ε², X ≤ 2λ_nε², |R_z′(t)| ≤ (2|z|/(1+|z|²))(λ_n/2)I₀(2√(2λ_n)ε) ≤ λ_nεI₀(…): correct.
- Numerics (`lemma23`): grid over λ_n|w| ∈ [10⁻¹⁰, 10⁵] × 24 arguments, n ∈ {1, 2, 5, 20, 80, 300}, P_n′ from the Legendre recurrence
  (independent of the Taylor form used in the proof): the ratio never exceeds 1 (it tends to 1 as w → 0, where equality holds). The
  corollary bound has ratio ≤ 0.873 on 2400 random samples (n ∈ {10, 100, 1000}, c ≤ 2.4).

### 2.4 Lemmas 3.1–3.3 (NPS function)
- Lemma 3.1: on Π″∖Π′, either −1 < x ≤ 0 (|e^{e^w}| ≤ e) or x > 0 and 2π/3 ≤ |y| < 4π/3 (cos y ≤ −1/2, |e^{e^w}| ≤ exp(−eˣ/2)), so
  g ∈ L¹ ∩ L^∞; |v| ≤ (2π‖g‖_∞ + ‖g‖₁)/π; ∂̄v = g distributionally (Cauchy transform of an L¹∩L^∞ function), so E is entire (Weyl's lemma).
  Off Π₊ inside Π″: x < 0 gives exp(eˣcos y) < e; x ≥ 0 and π/2 < |y| < 4π/3 < 3π/2 gives cos y < 0; outside Π″, χ = 0. On Π₊ ⊂ closure(Π′), χ = 1.
  A cut-off with bounded gradient exists since dist(closure(Π′), ℂ∖Π″) = 1 > 0. **VALID** (this is NPS (6.2)–(6.4)).
- Lemma 3.2: F_R = e^{−e^R}E(ζ+R) + e^{−e^R}(e^{e^R} − E(R)), and R ∈ Π₊: both cases correct.
- Lemma 3.3: Cauchy on |ζ| = r_j = log j − log log j − R; e^{R+r_j} = j/log j; r_j ≥ (2/3)log j once log log j + R ≤ (1/3)log j; then
  |φ_j| ≤ 3e^{j/log j}(3/(2log j))^j ≤ (2/log j)^j once 3^{1/j}e^{1/log j} ≤ 4/3. All correct; j₀ depends on R and the absolute c₄ only.

### 2.5 Theorem A (§4), step by step
**Parameters.** μ = J₀(c) > 0 and J₀ ≥ μ on [0, c] (J₀′ = −J₁ < 0 on (0, j_{1,1}), j_{1,1} ≈ 3.83 > j_{0,1}). (R1)–(R3) hold for R large because
κ_R, e^{−R/2}, e^{−e^R/2} → 0; R depends on c only. (N1)–(N4) are eventually true: (N2) since λ_nε_n² → c²/4; (N3) by Mehler–Heine
(Szegő Thm 8.1.1, uniform on bounded sets). So n₀(c) < ∞ (it blows up as c → j_{0,1}, as it must).

**Construction and u_n(𝐧) = 0.** f_n has degree ≤ n and f_n(0) = 0, so u_n = T_n[f_n] ∈ ℋ_n (Lemma 2.1) and u_n(𝐧) = T_n[f_n](0) = f_n(0) = 0
exactly (z = 0 is the north pole). Non-degeneracy u_n ≢ 0 is not stated but follows from Step 2 once ρ > 1 strictly (n > e⁸; (N1) only
asks ρ ≥ 1): then ρ > 1 ≥ ae^{−R} by (R2), so ζ₁ = −ρ lies outside H and Step 2 gives u_n(−ε_n) ≤ −μ/16 < 0 (fix F1). In the edge case
ρ = ae^{−R} = 1 the disc B̄(0, ρ) contains no point off H and Step 2 says nothing, so the strict inequality matters (formally only).

**Step 0.** For j > n: 2ρ/log j = log n/(4 log j) ≤ 1/4, so the tail is ≤ ½Σ_{j>n}4^{−j} = 4^{−n}/6 ≤ τ_n. Correct.

**Step 1.** T_n[h_n] = u_n + ½P_n and (2.1) with h_n(0) = ½ give exactly (4.1); |2h_n − F_R(ρt/ε_n)| = 2|f_n − f| ≤ 2τ_n. Correct.

**Step 2a.** If ζ₁ + R ∉ Π₊: |F_R(ζ₁)| ≤ κ_R. Otherwise |Im ζ₁| ≤ π/2 and −R ≤ Re ζ₁ < −ae^{−R}, so e^{Re ζ₁}cos(Im ζ₁) ≤ e^{−ae^{−R}} ≤
1 − ae^{−R} + ½a²e^{−2R}, the exponent in Lemma 3.2(ii) is ≤ −a + ½a²e^{−R} ≤ −a + log 2, and |F_R(ζ₁)| ≤ κ_R + 2e^{−a} = κ_R + μ/8. With (R1):
2Re h_n(z) ≤ 3μ/16 + 2τ_n. Correct.

**Step 2b.** (P1): on [0, iσπ/2] the modulus is ≤ π/2 < |Im ζ₁| ≤ |ζ₁|; on [iσπ/2, ζ₁] the modulus is convex, so ≤ max(π/2, |ζ₁|). Correct.
(P2): length ≤ π/2 + (|ζ₁| + π/2) ≤ π + ρ. Correct. (P3), case Re ζ₁ ≤ 0: where b ≠ 0, |Im ζ| ≤ π/2 and Re ζ ≤ 0, so
e^{Re ζ}cos(Im ζ) ≤ min(e^{−s|cos ψ|}, cos(s sin ψ)). The inequality 1 − cos y ≥ 4y²/π² on |y| ≤ π/2 is true ((1 − cos y)/y² decreases on (0, π)
and equals 4/π² at π/2), giving ∫₀^∞ exp(−2e^Rs²/π²)ds = π^{3/2}2^{−3/2}e^{−R/2} = 1.9687e^{−R/2} < 1.97e^{−R/2}. The inequality
1 − e^{−x} ≥ min(x/2, 1/2) is true, giving 2√2 e^{−R} + ρe^{−e^R/2}. Since 2√2 e^{−R} ≤ 1.72e^{−R/2} for R ≥ 1, the total is ≤ 3.7e^{−R/2} +
ρe^{−e^R/2} ≤ 5e^{−R/2} + ρe^{−e^R/2}. Case Re ζ₁ > 0: vertical segment ∫₀^∞ exp(−4e^Ry²/π²)dy = π^{3/2}e^{−R/2}/4 = 1.392e^{−R/2}; on the
slanted segment σ·Im ζ = π/2 + s(|Im ζ₁| − π/2) > π/2 for s > 0, so b = 0 a.e. Correct; adding κ_R·length gives (P3).

**Step 2c.** |2∫_γ R_z′h_n dt| ≤ 2·λ_nε_nA·(ε_n/ρ)∫_Γ(|F_R|/2 + τ_n)|dζ|, and the displayed expansion
(c²A/2)[κ_R(1 + π/ρ) + 5e^{−R/2}/ρ + e^{−e^R/2} + 2τ_n(1 + π/ρ)] is exact algebra with λ_nε_n² ≤ c²/2; with ρ ≥ 1, (R3) and (N4) it is
≤ μ/8 + μ/16. Correct (the kernel bound is applicable because |t| ≤ |z| ≤ ε_n on γ by (P1)).

**Step 2d.** u_n(z) ≤ (3μ/16 + 2τ_n) − μ/2 + 3μ/16 ≤ −μ/16, using P_n(cos ϑ) ≥ μ/2 (ϑ = 2 arctan|z| ≤ c/n) and 2τ_n ≤ μ/16. Correct.

**Step 3 (area).** B(𝐧, r) = {|z| ≤ tan(r/2)}: correct for the stereographic chart from the south pole. dA = 4dxdy/(1+|z|²)² ≤ 4dxdy and
Area(B) = 4πε²/(1+ε²) ≥ 4πε²/(1+ε²)². The positive set lies in (ε_n/ρ)(H ∩ closed disc of radius ρ) ⊂ (ε_n/ρ)([−ae^{−R}, ρ] × [−π/2, π/2]), of Euclidean
area ≤ (ε_n/ρ)²π(ρ+1) by (R2). Ratio ≤ (1+ε_n²)²(ρ+1)/ρ² ≤ 1.0201·2/ρ = 16.33/log n ≤ 17/log n. log λ_n ≤ 2 log n + 1/n gives 35/log λ_n.
Correct (the bound is vacuous unless ρ > 2.06, i.e. n > e^{16.5} ≈ 1.5·10⁷; irrelevant for an asymptotic statement).

**Uniformity.** No hidden n-dependence: R, μ, A, a depend on c only; the Taylor tail bound is uniform because |ρt/ε| ≤ ρ for |t| ≤ ε,
whatever ε is; Lemma 2.3 is used with I₀(2√(2λ_n)ε_n) ≤ I₀(2c). For r < c/n (Remark 2) every condition is monotone in the right
direction (λ_nε², I₀ decrease; P_n(cos ϑ) ≥ μ/2 still holds on the smaller cap), so the same n₀(c) works. **VALID.**

**Role of c < j_{0,1}.** It enters only through (N3): the constant mode ½ of h_n becomes −P_n(cos ϑ) in (4.1), which is ≤ −μ/2 < 0 on
B(𝐧, c/n) iff (asymptotically) c < j_{0,1}. For c > j_{0,1} the background is positive near ∂B and the construction fails (confirmed
numerically, §3: a positive region off the strip appears already at c = 2.45 and 2.5).

### 2.6 Does Theorem A answer question (b) as posed in the source?
NPS §7.2 (TeX lines 1602–1624) asks whether the conclusion of their Theorem 1.5 — eigenfunctions f_i vanishing at the centre of discs D_i
with Area(S₊ ∩ D_i)/Area(D_i) ≤ C/log λ_i — can hold "on the wave-length scale r_i ∼ 1/√λ_i". Theorem A gives, for any fixed
c ∈ (0, j_{0,1}) (e.g. c = 1), spherical harmonics u_n ∈ ℋ_n (eigenvalue λ_n = n(n+1)), u_n ≢ 0, vanishing at the centre 𝐧 of
D_n = B(𝐧, c/n), with ratio ≤ 35/log λ_n, and r_n√λ_n = c√(1+1/n) → c. This is exactly NOTE question (b) (with K = max(1/c, c√2), C = 35),
and it answers the source's question "can this happen on the wave-length scale?" affirmatively. It does **not** answer the open-ended
part ("the optimal, that is the slowest, rate of decay"): radii c/n with c ≥ j_{0,1} and r_i√λ_i → ∞ remain open, as the constructor
says. Recommended wording for the ledger: "(b) YES; (b_c) YES for every c < j_{0,1}; (a) open beyond j_{0,1}λ^{−1/2}".

### 2.7 Consistency with known results (sanity checks; no contradiction found)
- NPS Thm 1.4 and its footnote (lower bounds a/(log λ √(log log λ)) and a/log λ): compatible with an upper bound 35/log λ.
- NPS Thm 3.2/Lemma 3.3 (ratio ≥ c(log β*)^{−1−c₂‖q‖}): in the rescaled disc log β* ≈ ρ + R, and the ratio ≈ 1/ρ is above that bound.
  (Their smallness hypothesis ‖q‖ < ε₀ is not met at c near j_{0,1}, so there is nothing to contradict anyway.)
- Catalogue constraint (`problems/N083…/problem.tex`, from NPS Thm 3.2): a ratio ≤ C/log λ at radius ≍ λ^{−1/2} forces a doubling
  exponent ≥ λ^{c/√(log log λ)}. Theorem A's u_n has doubling exponent ≈ e^R n^{1/8} = e^R λ_n^{1/16}(1+o(1)) (Remark 3, heuristic),
  which satisfies it and stays below the Donnelly–Fefferman ceiling a√λ.
- Inner radius of nodal domains on surfaces (≥ C/√λ, Mangoubi, Canad. Math. Bull. 51 (2008), dimension-two case): the positive set
  in B lies in a strip of width ≍ 1/(n log n), so no positive nodal domain can lie inside B; this is consistent, because the strip H
  reaches ∂B (positive nodal domains meeting B ∩ H must leave B).
- Mass balance: since u_n(𝐧) = 0, Funk–Hecke gives ∫_{B(𝐧,r)} u_n dA = 0 for every r, so the positive part (area fraction ≍ 1/log n)
  carries as much L¹ mass as the negative background (≍ Area(B)); consistent with |u_n| ≈ exp(e^R n^{1/8}) inside the strip.

### 2.8 Remark 4 (u_n is NPS's own example)
NPS Lemma 6.1: e_j = P_n^{(j)}(x₃)(x₁+ix₂)^j = (−1)^j𝖯_n^j(cos ϑ)e^{ijφ} (DLMF 14.6.1 sign convention). Hence
z^jF_{n,j} = j!𝖯_n^{−j}e^{ijφ} = j!(n−j)!/(n+j)!·e_j, i.e. e_j = 2^jA_j z^jF_{n,j} with A_j = P_n^{(j)}(1) = (n+j)!/(2^j j!(n−j)!): correct. NPS's
f_N = Σα_j(2z/δ)^jF_{N,j} with α_j = a_j r_N^j, and u_n = Re Σφ_j(ρz/ε_n)^jF_{n,j} with φ_j = e^{−e^R}a_j: the same harmonic up to the factor
e^{−e^R}, with δ ↔ 2ε_n ≈ c/n and r_N ↔ ρ. **VALID.** The NOTE's reading "NPS need δ_N ≲ exp(−N^{c′})" is also correct
(M_N ≥ Σ|α_j| ≥ max_{|z|=r_N}|G| ≈ exp(e^{r_N}) = exp(N^{1/(2c₆)}), and max|B_j/A_j| ≲ N²).

### 2.9 Proposition B, Corollary B′, Lemma 6.1
- B(i): Green's second identity with the Dirichlet ground state ψ of the open cap (smooth up to the boundary, Hopf: ∂_νψ < 0) gives
  (Λ − λ_n)∫fψ = −∮f∂_νψ < 0 and ∫fψ < 0. Correct.
- B(ii): f ≤ 0 on the open cap and Δf = −λ_nf ≥ 0 ⇒ an interior zero is an interior maximum ⇒ f ≡ 0 there ⇒ f ≡ 0 (unique continuation).
  So f < 0 on closed caps B(x, r′), r′ ∈ (ϑ_{n,1}, min(r, π)), and (i) contradicts λ₁(B(·, ϑ_{n,1})) = λ_n (P_n(cos ϑ) is a positive Dirichlet
  eigenfunction, hence the ground state) plus strict domain monotonicity. Correct.
- B(iii): Cheng's comparison theorem with K = 0 (Ric = 1 ≥ 0): λ₁(B(p, r)) ≤ j_{0,1}²/r². Correct. (Sanity: ϑ_{10,1} = 0.22874 <
  j_{0,1}/√110 = 0.22930.)
- Corollary B′: dist(y, ℓ) ≥ dist(y₀, great circle ⊃ ℓ) − s = d − s = w/2 (d < π/2 here), and dist(x, y) ≤ d + s = r. Correct.
- Lemma 6.1: Area B(r) = 4π sin²(r/2), ratio of areas 4cos²(s/2) ≤ 4; the two exclusions and connectedness give the zero y; B(y, s) ⊂ B(x, 2s).
  Correct. The area identity needs 2s ≤ π; for π/2 < s ≤ π one has B(x, 2s) = S² and Area S²/Area B(·, s) = 1/sin²(s/2) ≤ 2, so both area
  steps still hold and the lemma is true for every s ∈ (ϑ_{n,1}, π] (presentational fix F3).
- These are standard (domain monotonicity / Faber–Krahn-type arguments); see §4 for novelty.

### 2.10 §6 constraint (ii) [tagged "proved, for that ansatz"]
As written ("converge locally uniformly off the veins", "the veins") it is not a precise statement. A correct version: let V ⊂ B(0, K)
be closed with |V| = 0, let F_n(y) = f_n(exp_𝐧(y/n))/M_n (any normalisation M_n > 0) satisfy |{F_n > 0} ∩ B(0, K)| → 0 and F_n → b locally
uniformly on B(0, K)∖V, where b extends continuously to a solution of Δb + b = 0 on B(0, K). Then b ≤ 0 on B(0, K)∖V (a point with b > 0 would
give F_n > 0 on a fixed neighbourhood), hence on B(0, K) (V has empty interior), and the Euclidean Proposition B (Dirichlet eigenvalue
j_{0,1}²/K′² < 1 for K′ ∈ (j_{0,1}, K)) forces b ≡ 0 if K > j_{0,1}. With this formulation the claim is **VALID**. But the informal
consequence drawn in §6 and NOTE (F7) ("beyond j_{0,1} the off-vein limit must jump or kink across the veins") is not implied: the
alternative b ≡ 0 (e.g. normalising by the maximum, which sits in the veins) is allowed by the statement itself (constructor §6 even
writes "(or b ≡ 0)" one line earlier). Fix F4.

### 2.11 §6 open items
Not audited as claims (tagged [open]/[heuristic]). Checks of the facts quoted: the slit unit disc has Dirichlet ground state
J_{1/2}(kr)sin(θ/2) with first eigenvalue π² (so λ₁ = (πn/K)² at radius K/n); sectors of angle 2π/m have j_{m/2,1}²;
j_{ν,1} ≈ ν + 1.8558ν^{1/3}: all correct. The ∂̄-gluing sketch for sub-lemma V is explicitly unchecked and gives only O(1/|w|) errors, as
the constructor says; it must not be cited as evidence beyond "plausible".

### 2.12 Things I tried that did not break anything
- Hidden quantifier: is u_n allowed to depend on c and r? Yes for question (b) (one fixed c suffices).
- Is the background argument circular (does Step 2 use the sign of u_n inside H)? No; inside H nothing is claimed.
- Does the path integral really avoid the region where F_R is huge for every endpoint off H? Yes: for Re ζ₁ ≤ 0 the ray stays in
  Re ζ ≤ 0, where |F_R| ≤ 1 + κ_R; for Re ζ₁ > 0 the path leaves the strip through ±iπ/2 and then stays in |Im ζ| > π/2.
- Could the truncation f ↦ f_n (needed for Lemma 2.1) destroy the estimates? No: the tail is ≤ 4^{−n} uniformly on |t| ≤ ε_n, and the
  identity (2.1) is applied to the polynomial h_n itself, not to the entire function.
- Is Lemma 2.3 applied outside its range? No: |t| ≤ |z| ≤ ε_n on γ by (P1).
- Off-by-constant risks: 16.5 vs 17 vs 35, (1+ε²)² ≤ 1.03, the two Gaussian integrals: all re-computed.

### 2.13 Problem outside the audited file: `blind_statements.md` Q3 is reversed
Q3 reads: "If ratio(f, B(y, s)) ≤ ε for some disc B(y, s) …, then there is a zero x of f with ratio(f, B(x, 2s)) ≤ 4ε." Lemma 6.1 says the
converse direction: small ratio on B(x, 2s) ⇒ a zero y ∈ B(x, s) with ratio ≤ 4δ on B(y, s). Q3 as written is **false**. Explicit
counterexample: f = −P_n(cos ϑ), y = 𝐧, s = (1+δ)ϑ_{n,1}. Then ε := ratio(f, B(𝐧, s)) = 1 − (ϑ_{n,1}/s)²(1+o(1)) ≈ 2δ (only the thin
annulus ϑ_{n,1} < ϑ ≤ s is positive), while the zeros of f are the nodal circles ϑ = ϑ_{n,k} and every disc B(x, 2s) centred on one of them
straddles a positive annulus. Numerically (`audit_checks.py q3`, n ∈ {20, 50, 200}): δ = 0.01 gives ε = 0.0199, 4ε = 0.0796, but
min over all zeros x of ratio(f, B(x, 2s)) = 0.492; δ = 0.05 gives 4ε = 0.371 against 0.498. A blind reconstructor would correctly rate
Q3 INVALID, which would be a false alarm against constructor A (whose Lemma 6.1 is correct). The coordinator should restate Q3 as
Lemma 6.1 (hypothesis on B(x, 2s), conclusion on B(y, s)) or read a Q3 verdict accordingly (fix F7).

## 3. Independent numerics (evidence only; `code_audit/audit_checks.py`)
All runs are single-threaded (python-flint 0.9 ball arithmetic, mpmath, sympy, numpy, scipy). They test the identities and the sign
mechanism; none of them replaces a step of the proof, and none can see the 1/log λ asymptotics (NOTE (F6)).

### 3.1 Identities and the kernel bound (`lemma21`, `lemma22`, `lemma23`)
| check | result |
|---|---|
| H_{n,j} = r^{n−j}P_n^{(j)}(x₃/r)(x₁+ix₂)^j harmonic and homogeneous of degree n (sympy, exact), (n, j) ∈ {(3,1), (4,2), (5,5), (6,3), (7,4), (8,1)} | true in all cases |
| T_n[at^j] = 2·j!(n−j)!/(n+j)!·Re(a P_n^{(j)}(cos ϑ) sin^jϑ e^{ijφ}) on the whole sphere (96 samples, n ≤ 40, ϑ ≤ π − 0.05, 60 digits) | max relative discrepancy 9.2·10⁻⁵⁹ |
| (2.1) for random p of full degree n ∈ {3, 10, 25, 40}, coefficients up to 10⁶, z up to \|z\| ≈ 1.58 (southern hemisphere), straight and three-segment paths | max \|difference\|/(Σ\|p_j\|(1+\|z\|)ⁿ) = 4.2·10⁻⁴³ |
| kernel bound of Lemma 2.3, grid λ_n\|w\| ∈ [10⁻¹⁰, 10⁵] × 24 arguments, n ∈ {1, 2, 5, 20, 80, 300}, P_n′ by recurrence | max ratio 1, attained only as w → 0 (equality there) |
| corollary \|R_z′(t)\| ≤ λ_nεI₀(2√(2λ_n)ε), \|t\| ≤ \|z\| ≤ ε = tan(c/2n), 2400 random samples, n ∈ {10, 100, 1000} | max ratio 0.873 |

### 3.2 The master formula (4.1) at the construction (`terms`)
Model function: the surrogate F(ζ) = exp(e^R(e^ζ − 1)) of `code_A`, i.e. F_R with the NPS function E replaced by e^{e^w} (E itself is not
computable in closed form). On |Im ζ| < 3π/2 the surrogate satisfies Lemma 3.2 with κ = e^{1−e^R} (|F| equals the majorant b on Π₊ − R and
is ≤ e^{1−e^R} elsewhere), so on the discs |ζ| ≤ ρ ≤ 4 used here it is a faithful model of F_R. With n = 400, R = 1.5, ρ = 2.5, c = 2 and
eight random points off H, the three terms of (4.1), computed by quadrature along the contour Γ of Step 2b, add up to the directly
summed u to within 3.1·10⁻⁴⁵ (the direct sum involves a 10²¹-fold cancellation). Ranges: 2Re h ∈ [−0.009, 0.018], −P_n(cos ϑ) ∈ [−0.60, −0.30],
path term ∈ [−0.079, +0.023]. The path term exceeds the proof's budget 3μ/16 = 0.042 in absolute value (with the harmless sign); this is
expected, since R = 1.5 is far below the R ≈ 16.6 that (R3) requires at c = 2 (c²A/2 = 22.6, μ = 0.224).

### 3.3 Sign pattern and area at radius c/n (`sign`, `signmid`)
u is evaluated directly from Definition 2.0 (coefficients φ_j(ρ/ε_n)^jF_{n,j}, Taylor degree N with tail < 10⁻¹² on |ζ| ≤ ρ) on a polar grid of
B(𝐧, c/n) with spherical area weights; "off H" means z ∉ (ε_n/ρ)H with a = 3.

| n | ρ | N | max\|F\| on \|ζ\| ≤ ρ | precision | c | max u off H | area fraction of {u > 0} | area fraction of H |
|---|---|---|---|---|---|---|---|---|
| 600 | 2.5 | 504 | 10^21.8 | 267 bits | 1.00 | −0.758 | 0.126 | 0.481 |
| | | | | | 2.30 | −0.029 | 0.133 | 0.481 |
| | | | | | 2.50 | +0.076 | 0.178 | 0.481 |
| | | | | | 2.70 | +0.171 | 0.274 | 0.481 |
| 1000 | 3.0 | 921 | 10^37.1 | 420 bits | 1.00 | −0.759 | 0.114 | 0.392 |
| | | | | | 2.00 | −0.206 | 0.116 | 0.392 |
| | | | | | 2.35 | −0.008 | 0.117 | 0.392 |
| | | | | | 2.45 | +0.044 | 0.148 | 0.392 |
| 4000 | 4.0 | 3062 | 10^104.3 | 643 bits | 1.00 | −0.765 | 0.101 | 0.286 |
| | | | | | 2.30 | −0.053 | 0.101 | 0.286 |

Certification: n = 600, every enclosure radius ≤ 10⁻⁶ (enforced); n = 1000, radius ≤ 1.3·10⁻⁵ and all 3600 grid signs per c certified
(|midpoint| > radius); n = 4000, midpoint arithmetic (not a rigorous enclosure; about 89 guard digits beyond the 10¹⁰⁴ cancellation),
2304 grid points per c. Reading:
- For c < j_{0,1}, u < 0 at every grid point off the rescaled strip, with max u off H close to −J₀(c) (e.g. −0.758 against
  −J₀(1) = −0.765; the gap near j_{0,1} is the e^{−a} and path terms of (4.1) at these small R), as (4.1) predicts.
- For c > j_{0,1} (c = 2.45, 2.5, 2.7), positive values appear off H: the construction fails exactly where the role of c < j_{0,1} says
  it must (§2.5).
- The positive set stays inside the strip; its area fraction decreases with ρ (0.126, 0.114, 0.101 at ρ = 2.5, 3, 4), while the strip's
  fraction is ≈ 1.15/ρ.
- These parameters lie far outside the proven regime (R = 1.5 instead of R(c); ρ chosen freely, whereas ρ = (log n)/8 < 1.04 for
  n ≤ 4000), so the constant 17/log n is not tested. The numerics test the mechanism only.
- Agreement with `code_A/demo_output.txt` (n = 480, same R and ρ, different code and grid): at c = 1, max u off H −0.756 vs −0.758, area
  fraction 0.1257 vs 0.1259, strip fraction 0.4788 vs 0.4811.

### 3.4 The path bound (P3) (`p3`)
For the majorant b of Lemma 3.2 (exact for the surrogate), I computed ∫_Γ b|dζ| over 367 adversarial endpoints (all rays of length ρ with
cos ψ ≤ 0 at 0.25° spacing, plus six bent paths) and 300 random endpoints off H, for R ∈ {0, 0.5, 1, 2, 4, 8} and ρ ∈ {2, 10, 50}. The maximal
ratio to the stated bound 5e^{−R/2} + ρe^{−e^R/2} is 0.251, attained on the vertical ray, where the integral tends to √(π/2)e^{−R/2} =
1.2533e^{−R/2}. The maximal ratio to the case-wise constants (1.97e^{−R/2}; 2√2e^{−R} + ρe^{−e^R/2}; 1.4e^{−R/2}) is 0.92.

### 3.5 Reproduction of `code_A`
`check_transmutation.py` was rerun and gives the reported output: the Ferrers form equals Definition 2.0 to all printed digits, the
eigen-equation residual is ≤ 10⁻¹³, (2.1) agrees on straight and deformed paths to 15 digits, and the kernel-bound ratio is ≤ 0.986.
The output of `demo_sign_pattern.py` is reproduced independently by §3.3.

## 4. Literature (novelty check)
### 4.1 What was searched (Dec 7, 2026)
- Forward citations of NPS (Amer. J. Math. 127 (2005); arXiv:math/0402412): 54 citing works in OpenAlex and 62 in a second citation
  index, titles and abstracts screened; the relevant parts of the full texts of the two closest works (Muirhead–Wigman 2026;
  Z. Wang 2026) read.
- arXiv full-database queries on abstracts and titles: "Nazarov–Polterovich–Sodin" and "Nazarov, Polterovich and Sodin";
  quasi-symmetry/quasisymmetry together with eigenfunctions or Laplace; positivity, Laplace eigenfunctions and area; sign,
  eigenfunctions and area; nodal sets, spherical harmonics, small scales and sign; joint papers of Logunov and Nazarov. Web searches
  on the representation of solutions of the spherical eigen-equation (Bauer–Peschl, Vekua).
- The project catalogue entry (`problems/N083…/problem.tex`): STILL OPEN as of Dec 6, 2026, with 55 citing works screened there.

### 4.2 Findings per claim
| claim | status | basis |
|---|---|---|
| Theorem A and Remark 2 (ratio ≤ C/log λ at radius c/√λ, c < j_{0,1}, disc centred at a zero) | **NEW as far as we can tell** | NPS §7.2 pose the question; their examples work only at δ_N ≲ e^{−N^{c′}}. Muirhead–Wigman (arXiv:2604.22567 v2, 2026) restate the question in their introduction and do not resolve it. Their deterministic Proposition "Sign-barrier", case (b), gives on S^d, for every C/T < r < 1/(C√T) (T ≈ the degree, so C/√λ < r < λ^{−1/4}/C), a spherical harmonic h of degree T with uncentred volume bias (1/\|B\|)∫_B sign(h − ε₁) > ε₁ on B_x(r) (statement read, proof not checked). This is the closest known result: a fixed imbalance (ratio < (1 − ε₁)/2 for −h), not a ratio → 0, and not centred at a zero. It reaches larger radii than Theorem A but neither implies nor is implied by it. No construction with a vanishing ratio at the wavelength scale was found. |
| C1: T_n and formula (2.1) | **PARTLY KNOWN (classical)** | Solutions of (1 + zz̄)²w_{zz̄} + n(n+1)w = 0 (the eigen-equation in stereographic coordinates) are represented through holomorphic functions by operators with polynomial coefficients or kernels: K. W. Bauer, Bonner Math. Schriften 23 (1965) and J. Reine Angew. Math. 221 (1966), 176–196; K. W. Bauer and S. Ruscheweyh, Lecture Notes in Math. 791 (1980); I. N. Vekua (1967), whom the constructor cites. Formula (2.1), with the complexified zonal harmonic as Riemann function, is a direct instance; the constructor's direct proof is self-contained. |
| Contour deformation (Step 2b) | **PARTLY KNOWN as an idea** | An unrefereed 2026 preprint (Z. Wang, arXiv:2609.11444) bounds integral transforms of the NPS function (spherical averages ∫E(t + i y·ω)dμ(ω), for harmonic functions in ℝⁿ, n ≥ 3) by moving the contour away from the half-strip. The setting is different (no eigenvalue scale, no transmutation); the combination used in Theorem A appears new. |
| C2″ (Remark 4) | new observation, elementary | — |
| C3: Proposition B | **KNOWN in substance** | Domain monotonicity plus the Hopf lemma (folklore; NOTE (K7)); Cheng, Math. Z. 143 (1975). Classical bounds for the first zero of P_n (e.g. ϑ_{n,1} < j_{0,1}/(n + ½), as recalled; consistent with ϑ_{10,1} = 0.22874 < 0.22903) are stronger than (iii). |
| C3a, C3′, C3″ | elementary; not found stated | Folklore-level consequences of Proposition B. |
| R3 (Remark 3) | consistent with known bounds | NPS Thm 3.2; Donnelly–Fefferman β ≤ a√λ; the catalogue's wavelength-scale constraint (§2.7). |

One further unrefereed 2026 preprint (arXiv:2611.37608) cites NPS only for an unrelated lemniscate-area question.

## 5. Required fixes (all minor and fully specified)
No fix changes an inequality or a constant of Theorem A.

- **F1 (Theorem A, §4; required).** Replace "ρ ≥ 1" in (N1) by "ρ > 1" (n > e⁸) and add after Step 2: "u_n ≢ 0: since ρ > 1 ≥ ae^{−R} by
  (R2), ζ₁ = −ρ is not in H, so Step 2 gives u_n(−ε_n) ≤ −μ/16 < 0." (An eigenfunction must be non-zero; the proof already gives it.)
- **F2 (Remark 3; required).** Tag Remark 3 [heuristic]: the statements "log max_B|u_n| ≈ e^{R+ρ}" and "doubling exponent of order
  e^R n^{1/8}" are not proved.
- **F3 (Lemma 6.1; presentational).** Add: "For 2s ≤ π, Area B(x, 2s)/Area B(·, s) = 4cos²(s/2) ≤ 4; for π/2 < s ≤ π, B(x, 2s) = S² and the
  ratio is 1/sin²(s/2) ≤ 2."
- **F4 (§6 constraint (ii), claim C3″, and NOTE (F7); required).** State it as: "Let V ⊂ B(0, K) be closed with |V| = 0, and let
  F_n(y) = f_n(exp_𝐧(y/n))/M_n (any M_n > 0) satisfy |{F_n > 0} ∩ B(0, K)| → 0 and F_n → b locally uniformly on B(0, K) ∖ V, where b
  extends continuously to a solution of Δb + b = 0 on B(0, K). If K > j_{0,1}, then b ≡ 0." Replace "So for K > j_{0,1} the limit off the
  veins must be non-smooth across the veins" (and NOTE (F7) "Beyond j_{0,1} the off-vein limit must jump or kink across the veins") by:
  "So for K > j_{0,1}, under any normalisation for which the off-vein limit exists and is not identically zero, it cannot extend to a
  solution of Δb + b = 0 across the veins."
- **F5 (literature; required for the novelty wording).** In the Remark after Lemma 2.2, and for Lemma 2.1 "[classical]", cite Bauer
  (1965, 1966) and Bauer–Ruscheweyh (LNM 791, 1980) next to Vekua. In Remark (4), cite the unrefereed 2026 preprint arXiv:2609.11444
  as another use of contour deformation for transforms of the NPS function, and write "As far as we can tell, the new content is the
  estimate" (likewise in NOTE claim C2). Mention Muirhead–Wigman's sign-barrier as the closest known result (§4.2).
- **F6 (NOTE ledger (K9); for the note-writer, since the NOTE is locked).** (K9) describes Muirhead–Wigman only as a result on random
  waves. Add their deterministic Proposition "Sign-barrier" (b): a spherical harmonic with a fixed sign imbalance ε₁ at every radius
  C/√λ < r < λ^{−1/4}/C (uncentred; not C/log λ). This is relevant context for (S3)–(S5) and question (a).
- **F7 (coordinator; `blind_statements.md` Q3).** Q3 is the reverse of Lemma 6.1 and is false (§2.13). Restate it as Lemma 6.1 before
  the blind reconstruction is scored, or read a Q3 verdict accordingly.
- **F8 (ledger wording).** Record "(b) YES; (b_c) YES for every c < j_{0,1}; (a) open beyond j_{0,1}λ^{−1/2}" (with K = max(1/c, c√2) and
  C = 35 in question (b)).
- Optional: note in Step 3 that the bound 17/log n is below 1 only for n > e^{16.5} ≈ 1.5·10⁷ (harmless for an asymptotic statement).
