STATUS: hostile audit (with literature check) of constructor_A.md, version "first pass, COMPLETE draft (2026-12-07 23:57
UTC)", and of the NOTE §6 ledger of the same time. COMPLETE (2026-12-08). Verdict: NO FATAL ERROR. Every [proved] claim
is VALID or VALID WITH FIXES, and all fixes are minor (wording, citation, and decimal lower bounds rounded up instead of
down). The main question is not claimed, and the conditional/open tags of L9 and L11 are correct. Numerics L10 and L18
are used in no proof, but NOTE §5 states two numerical or heuristic statements without a tag (fix F4).

# Hostile audit — target `riesz-max-principle` (N047)

Read: `ROLES.md`, `NOTE.md` (all), `constructor_A.md` (all, line by line), `blind_statements.md`. Source text of
[EN18] (`data/src/P118/main.tex`, §2 in full) was checked for the facts the note relies on. Constructor code: only the
outputs of `code_A/check_extension.txt`, `check_planar_sharp.txt`, `check_line_d2.txt` were read. All numerics below
are my own, in `code_audit/`, written without reusing constructor code. They are evidence only.

## 1. Verdict table

| Claim | Where | Verdict | Fix |
|---|---|---|---|
| L1 (V3), explicit C_1 | Prop. 1.2 | VALID | — |
| L2 flux bound, c_2 = d·2^{s+1}/(d−s−1) | Lemma 1.3 | VALID | — |
| L3 MP ⟺ (V4) | Cor. 1.4 | VALID | — |
| L4 far-field bound | Lemma 1.5 | VALID | — |
| L5 heredity C*(m,s) ≤ C*(d,s) | Prop. 2.1 | VALID | — |
| L6, L7 planar class, (1+c_N²)^{1/2} at s = m−1 | Lemma 2.2, Thm 2.3 | VALID | — |
| L19 sharp planar constant ρ_m(s) | Thm 2.6 | VALID WITH FIXES | F2 (ρ_m(s) is a supremum, never attained) |
| L14 C*(d,s) ≥ ρ_m(s), 1 < s < m; C*(d,1) ≥ π/2 | Thm 4.5(a),(b) | VALID WITH FIXES | F1 (decimals) |
| L17 C*(d,s) ≥ ρ_1(s) ~ 2/(π(1−s)), 0 < s < 1 | Thm 4.5(c) | VALID | — |
| L20 C*(d,s) ≥ (1+ρ_m(s)²)^{1/2} | Thm 4.7 | VALID WITH FIXES | F1 (decimals), F6 (Remark (b) unproved) |
| L12 s = 1 on spheres, constant 2121 | Thm 4.1 | VALID WITH FIXES | F3 (thickening density must be continuous on ℝ) |
| L13 two-point bound, isolated clusters | Lemma 4.2, Prop. 4.3 | VALID | F8 (optional: "≤" → "<") |
| L15 ‖R^1μ‖²_{L²(μ)} = c²(μ)/6 | Prop. 5.1 | VALID; KNOWN | F7 (cite; do not present as new) |
| L16 uniform sphere, 1.1997 | §3 | VALID WITH FIXES | F1 (1.1997 → 1.19967) |
| L8 line × cross-section (infinite model) | Prop. 4.4 | VALID as a model statement (correctly tagged) | — |
| L9 non-integer s ⟹ reflectionless measure | §5.2 | correctly tagged [conditional] | F10 (NOTE §3 item 3 wording) |
| L11 (ML_1), MP(3,1) ⟹ (ML_1) | §5.3 | correctly tagged open; the [proved] implication is VALID | — |
| L10, L18 numerics | §3 | not used in any proof | F4 (untagged uses in NOTE §5, constructor §3) |
| NOTE §5 "fixed thin thickening" | NOTE §5 | wording overclaims | F5 |

## 2. Detailed checks

### §1 of constructor_A (L1–L4)

**Lemma 1.1.** (a) DK(x) = |x|^{−s−1}(I − (s+1)x̂x̂^T) has eigenvalues 1 and −s, so the norm is max(1,s)|x|^{−s−1}. On
[a,b] we have |x| ≥ |b|/2, which gives C_K = max(1,s)2^{s+1}. (b) Stieltjes integration by parts, with a nonpositive
boundary term at t: correct. (c) For s ≥ 1, u^{1−s}G(u) ≤ θu → 0 at 0 (no atoms), giving sθt; for s < 1 the bound is
trivial. Correct.

**Prop. 1.2 (L1).** Step 1: k* exists because the limit of a_k/a_{k+1} is < b. The geometric sum uses 4^s/b ≤ 1/2,
i.e. s < d. Annuli include their outer sphere; this is harmless because (G4) makes μ(∂B(z,τ_k)) = 0 for z ∈ supp μ. The
far part uses Lemma 1.1(a) with |w−z| ≤ τ′/2 ≤ |y−z|/2, then Lemma 1.1(b) with t = τ′. In the antisymmetrisation, φ is
supported in B(z,τ′/2) ⊂ B′, so ∫Lφdμ is a B′×B′ integral, absolutely convergent by (G1). Then B′ ⊂ B(w,2τ′) and
Lemma 1.1(c) give 4max(1,s)θμ(B′), and Φ ≥ μ(B′)/b. Continuity of R_τμ at points of supp μ (to pass from S_0 to all of
supp μ) follows by dominated convergence with (G4). Step 2: 2^sθ + C_K(s+1)θ/2 + C_0θ. The total
C_1 = 2·4^s + 2^s + 8·4^d max(1,s) + C_K(s+1) is correct, and C_1(3,1) = 8 + 2 + 512 + 8 = 530. 𝒜_d ⊂ 𝒢_d(s): the density
ratio tends to 4^d < 2·4^d where ρ > 0. **VALID.**

**Lemma 1.3 (L2).** R^sμ ∈ C¹ for continuous ρ (∇K ∈ L¹_loc, no singular part since s+1 < d), and
div R^sμ = −(d−s−1)∫|x−y|^{−s−1}dμ. Then (d−s−1)μ(B)ω_d r^d(2r)^{−s−1} ≤ dω_d r^{d−1}sup_{∂B}|R|, so
c_2 = d·2^{s+1}/(d−s−1). This is one half of [EN18, Lemma 2.2] with an explicit constant. **VALID.**
**Cor. 1.4 (L3), Lemma 1.5 (L4).** The diametral inequality (z_0−w)·e ≥ |z_0−w|²/(2D) expands from |w−z_1| ≤ D.
**VALID.**

### §2 (L5–L7, L19)

**Planar fields, Prop. 2.1 (L5).** The convolution identity R^s(f⊗g_δ)(x′,x″) = ∫g_δ(u)R^sμ_f(x′,x″−u)du is right.
R^sμ_f is continuous: T_hf → R_mf uniformly (dominated convergence with majorant 2|z|^{−s}, uniform in x′), and the
normal part is O(|h|), O(|h|log(1/|h|)) or O(|h|^{m−s}). Together with decay at ∞ this gives uniform continuity, and the two sup
inequalities follow. sup_{supp f}|R_mf| > 0 holds by Lemma 1.5 (s ≥ 1) or by summing the two diametral inequalities
(s < 1). **VALID.** The same thickening is what makes the extremal planar measures of Thm 4.5 admissible:
f_g = |x′|^{s−m}g(log|x′|) is continuous with support in an annulus, and f_g ⊗ g_δ ∈ 𝒜_d with
‖R^s(f_g⊗g_δ) − R^sμ_{f_g}‖_∞ ≤ ω(δ) on all of ℝ^d. Checked.

**Lemma 2.2 (in-plane principle, growth).** (a) The case s = m−1 is the harmonic maximum principle on each component of
ℝ^m∖supp f, using the value 0 at ∞. For s ∈ (m−1,m) it is the ENV argument. Checked: e·K(y−x) = ∂_{e,y}|y−x|^{1−s}/(1−s),
so u = (s−1)^{−1}∫|x−y|^{1−s}∂_ef = cI_α(∂_ef) with c > 0 and α ∈ (1,2). The hypersingular form of (−Δ)^{α/2} at a
positive maximum is > 0 because u → 0 at ∞, so ∂_ef(x_0) > 0. The mollification step is correct, using uniform
convergence with supports in a fixed compact set and continuity of R_mf. (b) The Gauss law gives c_g = 1 at s = m−1.
For s ∈ (m−1,m) I redid the Fourier computation: K̂ = −icξ|ξ|^{−α}/(s−1) with c > 0, and α + 2β = 2, so
∫R_mf·∇I_{2β}g = κ∫fg with κ > 0. Both factors are in L², so Parseval applies. Scaling ‖∇I_{2β}g‖_1 = r^sC_g is right.
**VALID.**

**Thm 2.3 (L6, L7).** θ_μ = θ_ν, and Prop. 1.2 applies since μ_f ∈ 𝒢_d(s). For s = m−1 I recomputed
Δ(|z|²+h²)^{(2−m)/2} = −(m−2)mh²(|z|²+h²)^{−(m+2)/2}. The normal bound is
θ s∫u^{s−1}(1+u²)^{−(s+1)/2}du = c_N(s)θ with c_N(1) = π/2, and the two parts are orthogonal. **VALID.**

**Thm 2.6 (L19), upper bound.** Every step was re-derived.
* J_k = (σ_{m−1}/2)B((m+k)/2,(α−k)/2) for −m < k < α, and c = 1/J_0 = Γ(p)/(π^{m/2}Γ(α/2)).
* (2.6.2) by Gaussian subordination. The τ = tσ substitution gives t^{m/2−1}, and σ = h²u/(h²+|x|²) gives
  h^{−α}(h²+|x|²)^{−q}B(q,α/2). The constant is exactly 1. This needs 0 < α < m, which holds since α < 2 ≤ m.
* (2.6.1), case (ii) (m−1 < s < m): ∂_h(h^αw_h) = h^{α−1}(|z|²+h²)^{−p−1}(α|z|²−mh²) = −h^{α−1}div Z_h. Integrating by
  parts (boundary terms O(R^{−m})) gives N = ch^{α−1}∫w_h y·E. Signs agree with the direct formula
  N = −h∫(|y|²+h²)^{−(s+1)/2}f < 0.
* (2.6.1), case (i) (s = m−1, including the logarithmic case m = 2): the identity holds. The cleaner justification is
  distributional: T_i = −σ^{−1}⟨Δu,∂_iG⟩ = σ^{−1}∫E_iΔG, and N = −(h/σ)∫∇H·E with H = (|y|²+h²)^{−m/2}. This needs only
  u ∈ C¹, so the appeal to ∂_iE_j = ∂_jE_i, which needs u ∈ C², can be dropped. This is cosmetic, not a gap.
* Cauchy–Schwarz with weight |z|: the cross term vanishes by oddness. J_{−1}/J_1 = (α−1)/(m−1) = (m−s)/(m−1) ≤ 1 iff
  s ≥ 1, and cJ_1 = Γ((m+1)/2)Γ((m−s)/2)/(Γ(m/2)Γ((m+1−s)/2)) = ρ_m(s). Also ρ_m(s) ≥ c(J_1J_{−1})^{1/2} ≥ cJ_0 = 1, so
  in-plane points are covered.
* The normal field at an off-plane point (x′,h), h ∈ ℝ^{d−m}, is parallel to h, so the reduction to (T, Ne) is legitimate.

**Sharpness.** It is supplied by Thm 4.5, whose planar measures have ratio → c′/c = ρ_m(s). The value is never attained:
equality in the normal direction forces E(y) = −Aŷ for a.e. y, impossible since E → 0 at ∞. The off-plane supremum is
attained (by continuity and decay) and is therefore strictly below ρ_m(s)A. So "attained" in NOTE L19 and in the last
paragraph of Thm 4.5 must read "approached" (F2). **VALID WITH FIXES (F2, wording).**

### §4 (L12–L14, L17, L20)

**Thm 4.1 (L12).**
* (a): (y−x)·x = −|y−x|²/2 on S².
* (b): Δ_{S²}(−log|x−y|) = (1−t²)g″ − 2tg′ = ½ with g(t) = −½log(1−t). Hence Δ_{S²}u = M/2 on W. Bochner on the unit S²
  (Ric = g) gives ½Δ|∇u|² = |∇²u|² + |∇u|² ≥ 0. ∂W_i ≠ ∅ and ∂W_i ⊂ supp μ, and |T| is continuous on S².
* (c): Archimedes gives σ(C) = πρ². The geodesic flux of ∇g_y through a small circle is −2πcos²(ε/2) → −2π, which yields
  ∫_{∂C}T·n = (M/2)σ(C) − 2πμ(C), hence μ(C) ≤ (ρ²/2+ρ)A and θ_μ ≤ 4A.
* (d): 1 + 4·530 = 2121.

Only flaw: the thickening uses "a continuous probability density g_δ on [1,1+δ]". For μ_δ ∈ 𝒜_3, g_δ must be continuous
on ℝ, hence vanish at 1 and 1+δ; otherwise the density of μ_δ jumps at |x| = 1 (F3). With that,
R^1μ_δ(x) = ∫g_δ(t)t^{−1}R^1μ(x/t)dt → R^1μ uniformly. **VALID WITH FIXES (F3, trivial).**

**Lemma 4.2, Prop. 4.3 (L13).** Both diametral inequalities hold. For s < 1, a^{1−s} + b^{1−s} ≥ (a+b)^{1−s} ≥ D^{1−s}.
The s = 0 version used in Prop. 4.4 also holds. In Prop. 4.3 the far field varies by at most C_K(s+1)θ/Λ on B̄(x,ρ),
since Λρ ≥ 2|z−x|. With Λ = Λ_0 the bound gives A ≥ 2^{−s−3}c, so the threshold should be stated as strict
("sup < 2^{−s−3}c"; F8, optional). **VALID.**

**Thm 4.5 (L14, L17).**
* The shell representation F_g(r) = ∫κ(u)g(log r+u)du, with κ = e^{su}k(1,e^u), is correct: polar coordinates give
  t^{s−1}g(log t)dt per sphere of mass σ_{m−1}, and k(r,t) = r^{−s}k(1,t/r).
* Bounds on κ: σ2^se^{su} for u ≤ −log 2; σC_Ke^{−u} for u ≥ log 2 (field of a centred sphere vanishes at 0, plus
  Lemma 1.1(a) with |x| = 1 ≤ t/2). Near u = 0 the singularity is |1−e^u|^{m−1−s} (log at s = m−1), integrable.
  |F_g − cg| ≤ L_gm_1, and the normal field is ∫λg with ∫λ = σ_{m−1}B(s/2,1/2)/2.
* Constants:
  - s = 1, m = 2: the Gauss law gives 2π and π².
  - 1 < s < m: dominated convergence of ∫κe^{−εu}. The field of |y′|^{−β} is absolutely convergent for β ∈ (m−s,m), and
    P_β for β ∈ (m−s+1,m) (needs s > 1). In Landkof's composition formula, a = m−s+1, b = m−β, a+b < m ⟺ β > m−s+1;
    I re-derived γ(β).
  - The analytic continuation is legitimate. The left side is analytic on the open strip m−s < Re β < m; on the right,
    (m−s+1−β)Γ((β−m+s−1)/2) = −2Γ((β−m+s+1)/2) has no pole there. At β = m−s this gives
    c_m(s) = π^{(m+1)/2}Γ((m−s+1)/2)Γ(s/2)/(Γ((s+1)/2)Γ((m−s)/2)Γ((m+1)/2)) > 0, and c′/c = ρ_m(s).
  - m = 1: the three Beta integrals and the limit ψ(s) − ψ(1−s) = −πcot(πs) give c_1(s) = πcot(πs/2). The reflection
    formula identifies the m = 1 ratio with the general ρ_m formula.
* Admissibility is checked above (§2). In (c) the line field is continuous in ℝ^d because |N| = O(|h|^{1−s}).
* So C*(d,s) ≥ ρ_1(s) → ∞ as s ↑ 1, and C*(d,s) ≥ ρ_{d−1}(s) → ∞ as s ↑ d−1, while C*(d,s) = 1 on [d−1,d). This is
  consistent with the discontinuity at s = m: at s = m the planar field jumps across the plane, so the thickening step
  fails exactly there.

The mathematics is **VALID**. Fix F1: decimal lower bounds are rounded up ("1.571" for π/2 = 1.570796, "1.928" for
1.927903, "10.68" for 10.67672).

**Thm 4.7 (L20).** Re-derived:
* Step 0: R^sσ(q) = −B_sq on S, via the reflections fixing q and the reflection of ℝ^d in ℝ^{m+1}; B_s < ∞ since s < m.
* Step 1: ν_ε has mass ε^s‖f_n‖_1 and the scaling (4.7.1).
* Step 2: |ψ(εy′)| ≤ ε²e^{4n} ≤ ε|(y′,1)|/2, and the tangential part vanishes by radial symmetry.
* Step 3(i): dist ≥ η − 2εe^{2n} ≥ η/2.
* Step 3(ii): |∇ψ| ≤ 2η on B(0,η), so |v| ≤ |y′−x′|/2 and Lemma 1.1(a) applies with error 2C_KηΛ_n. The background
  −bB_sq = bB_se − bB_s(q−p), and the in-plane field (E_n(x′),0) ⊥ e. The bound |E_n| ≤ a_n = c + m_1/n holds at every
  x′ (not only on supp f_n).
* Step 4: σ(B(w,t)) ≤ ω_m(πt)^m, the graph Jacobian is ≥ 1, R^sμ_ε is continuous, and the convolution thickening is
  admissible.
* Step 5: the order of limits is ε → 0 (n, b fixed), then n → ∞, then the optimisation over β = bB_s; the optimum
  β = c²/c′ follows from Cauchy–Schwarz.

No gap. The independent ℝ³ computation in §3 below reproduces the predicted on-support and off-support values. Remark (b)
("any C² sheet with such a bulk measure gives the same bound") is not proved and should be labelled a remark/heuristic
(F6). **VALID WITH FIXES (F1, F6).**

### §5 and the ledger tags (L9, L11, L15)

**Prop. 5.1 (L15).** The cyclic sum of K_1(y−x)·K_1(z−x) is (a cos α + b cos β + c₀ cos γ)/(abc₀) = 1/(2R²) (and 0 for
collinear triples). Absolute convergence: ∫(∫|y−x|^{−1}dμ)²dμ ≤ Λ_μ²μ(ℝ^d), and there are no atoms. **VALID.** It is a
known identity (§4 below), so it should be cited, not presented as a new result (F7).

**L9.** [EN18, proof of Thm 2.3] (checked in the TeX source) uses s < 1 only through Prat–Tolsa. The other steps are
Lemma 2.2, the Cotlar inequality, [JN, Lemma 8.4], Vihtilä's bound and the nonhomogeneous T1 theorem. Whether their
exact hypotheses hold for s > 1 was not re-verified by the constructor or by me, so **[conditional on (C_s)] is the
correct tag**. NOTE §3 item 3 presents the same inference as a known result. It should say "inference from the proof
outline of [EN18], not re-verified for s ≥ 1" (F10).

**L11.** The [proved] half, MP(3,1) ⟹ (ML_1), holds. The tent φ = (1−|x|)_+ is 1-Lipschitz with ∫_Lφ dH^1 = 1, so
μ(B(0,1)) ≥ 1/8 − ε_0 ≥ 1/10, and Cor. 1.4(b) gives A ≥ (10c_2C*)^{−1}. The converse is correctly tagged conditional.
**Tags correct.**

**L16.** g(R) = ∫_{−1}^1(R−t)/(1+R²−2Rt)dt, so |R^1σ| = 2πg on the axis and 2π on S². A lower bound needs only one
evaluation of g, so no maximisation argument is required. The value 1.1997 is rounded up (true maximum 1.1996786; F1).

**Numerics not used in proofs.** L10 (LP) and L18 (cones) enter only §3, the heuristic conjecture of §5.4, and remarks.
No proof cites them: Thm 2.6 sharpness uses Thm 4.5, and Thm 4.7 uses only Thm 4.5 constants. However:
* NOTE §5 states "the flat s-homogeneous plane is the sharp maximiser among homogeneous double cones" (this is L18,
  numerical).
* NOTE §5 also states "Curvature at a fixed larger scale does help, but only by a bounded factor" (proved nowhere).
* constructor §3 states "no cone is reflectionless: the radial component on the cone never vanishes" (numerical).

All three need a [numerical]/heuristic tag (F4).

## 3. Independent numerics (evidence only)

All scripts are single-threaded; precision is noted per item.

**(a) Constants by a different route** (`code_audit/audit_constants.py`, mpmath at 20 digits, output
`audit_constants.txt`). I computed c_m(s) by direct quadrature of the shell sum ∫_0^∞t^{s−1}k(1,t)dt for the homogeneous
density |y′|^{s−m}, with power substitutions removing the t = 0 and t = 1 singularities. This uses neither the
composition formula nor analytic continuation. c′_m(s) was computed by quadrature. Agreement with the closed forms is to
all 12 printed digits in every case:

| m | s | c_m(s) | c′_m(s) | c′/c = ρ_m(s) | (1+ρ²)^{1/2} |
|---|---|---|---|---|---|
| 1 | 0.25, 0.5, 0.75, 0.9 | 7.58447559175, π, 1.30129028457, 0.497579394166 | 9.30874056975, 5.24411510858, 3.8558065926, 3.38205412152 | 1.22734135764, 1.66925368335, 2.96306415127, 6.79701402665 | 1.583150, 1.945869, 3.127259, 6.870182 |
| 2 | 1, 1.25, 1.5, 1.75, 1.9 | 2π, 4.39960371009, 2.87108004418, 1.46653457003, 0.607391395522 | π², 8.4820104951, 7.52813711883, 6.82579492448, 6.48495069463 | π/2, 1.9279032963, 2.62205755429, 4.65437028487, 10.6767246662 | 1.862096, 2.171822, 2.806276, 4.760584, 10.723453 |
| 3 | 1.5, 2, 2.5, 2.9 | π², 2π, 3.2898681337, 0.740459259138 | 15.0562742377, 4π, 10.9832489998, 10.0658239411 | 1.525519527, 2 (= c_N(2)), 3.3385073667, 13.5940280533 | 1.824062, 2.236068, 3.485058, 13.630765 |

**(b) Theorem 4.7 in ℝ³ at s = 1, with the actual measure** (`code_audit/audit_curvature_s1.py`, output
`audit_curvature_s1.txt`). The measure is bσ on S² plus the push-forward of ε^{−1}f_n(z/ε)dz to the south polar cap,
with b = 2/π (β = 4), as a superposition of horizontal rings. The s = 1 ring fields are elementary closed forms, which I
wrote in cancellation-free form. The uniform sphere field is exact: −2πbq on S², and 2πb·g(R) on the axis. The script
computes the field at x_ε = p − εe and the supremum of |R| over about 620 meridian points of S², log-spaced near the pole.
Predicted limits as ε → 0 (Steps 2 and 3): off → β + N_n, sup_supp → (β²+a_n²)^{1/2}.

| n | ε (outer radius 0.01) | off (pred.) | sup on supp (pred.) | ratio | predicted ratio |
|---|---|---|---|---|---|
| 1 | 1.35e−3 | 11.0537 (11.0103) | 7.0295 (7.0188) | 1.57247 | 1.56869 |
| 2 | 1.83e−4 | 13.1540 (13.1361) | 7.4139 (7.4068) | 1.77423 | 1.77352 |
| 3 | 2.48e−5 | 13.6822 (13.6715) | 7.4495 (7.4442) | 1.83665 | 1.83653 |
| 4 | 3.35e−6 | 13.8210 (13.8131) | 7.4521 (7.4479) | 1.85464 | 1.85462 |
| 6 | 6.14e−8 | 13.8697 (13.8644) | 7.4512 (7.4484) | 1.86140 | 1.86140 |
| 8 | 1.13e−9 | 13.8730 (13.8691) | 7.4505 (7.4484) | 1.862025 | 1.862025 |

The limit as n → ∞ is (1+π²/4)^{1/2} = 1.862096. For every n, both quantities converge to the predicted values as ε
decreases (outer radius 0.1 → 0.03 → 0.01; full table in the output file). The support supremum sits near the pole, at
geodesic distance about εe^n, as the proof says. Caveat: the support supremum is taken over a finite grid. Its agreement
with the analytic prediction (which is an upper bound in the limit) indicates the grid resolves it. Some scipy quad
calls warn about roundoff, but the values are stable across ε and n.

**(c) Spot checks** (`code_audit/audit_misc.py`, output `audit_misc.txt`).
* Cyclic Menger identity on 2000 random triangles in ℝ³: maximum relative error 3.8·10^{−13}; collinear sum 0.
* L16: argmax R = 1.1996786, max g = 1.1996786; |g| < 0.957 inside the ball.
* (2.6.2) at m = 3 with s = 2 and 2.5 (α = 2 and 1.5), at m = 4 with s = 3.4 (α = 1.6), and at m = 3 with s = 1.5
  (α = 2.5, outside the range used), at two points each: agreement to 14 digits. The constructor checked m = 2 only.
* (2.6.1) at m = 2, s = 1.5 for a non-radial sum of three Gaussians, with E computed by Gaussian subordination:
  T = (1.00276035, 0.15296666) both ways; N = −1.806923200456 both ways. The constructor checked s = 1 only.

## 4. Literature

Searches: web searches on the maximum principle for s-Riesz transforms (with constants, codimension, planes,
Poisson/Caffarelli–Silvestre extension identities), on Menger curvature for the kernel x/|x|² in ℝ^n, and on
s = 1 fields on spheres; OpenAlex for works citing [EN18] (OpenAlex W2575906973, cited_by_count = 0, consistent with the
NOTE's openness check); and an OpenAlex search for "maximum principle Riesz transform" from 2017 on. Read: [EN18] §§1–2
(source), the JNV13 abstract and Proposition 6.8, the NToV14 introduction, the Jaye–Nazarov "Reflectionless measures II"
introduction, Farag (Pacific J. Math. 196 (2000), no. 2), Verdera's survey on the Cauchy integral and Menger curvature,
and Mattila's survey (Publ. Mat. 2002, 199–208).

| Claim | Status |
|---|---|
| Thm 2.6, sharp planar constant ρ_m(s) for m−1 ≤ s < m | **NEW AS FAR AS WE CAN TELL.** Its ingredients are known: the in-plane principle is ENV [ENV §17; EN18 §1]; the extension identity (2.6.2) is classical (Poisson-type subordination for Riesz potentials; the kernel P_h = c h^α w_h of Thm 2.6 is the Caffarelli–Silvestre fractional Poisson kernel). No statement of a sharp constant for measures on planes was found. |
| Thm 4.5, C*(d,s) ≥ ρ_m(s) and blow-up as s ↑ m (including the EN18 constant as s ↑ 1 and as s ↑ d−1) | **NEW AS FAR AS WE CAN TELL.** [EN18] proves only qualitative MP for 0 < s < 1 and componentwise failure (Prop. 2.1); neither it nor JNV13, NToV14, Jaye–Nazarov I–II or JNRT discusses the size of C(d,s), and [EN18] has no citing works. The field of the power densities r^{−β} (r = distance to 0) via the Riesz composition formula is classical (Landkof (1.1.3)). |
| Thm 4.7, curvature boost (1+ρ_m(s)²)^{1/2} | **NEW AS FAR AS WE CAN TELL.** |
| L15, ‖R^1μ‖²_{L²(μ)} = c²(μ)/6 | **KNOWN.** Melnikov's permutation identity (1995) for the Cauchy kernel; the integrated form with truncation error O(ε) is in Melnikov–Verdera (IMRN 1995) and is quoted in Mattila's 2002 survey. For the kernel x/‖x‖² in ℝ^n, Farag (2000) states the vector identity (his eq. (2)) and its untruncated triple-integral form (eq. (4), "ignoring subtleties"). Under absolute convergence (bounded density) the untruncated identity is an immediate Fubini argument, i.e. folklore. Prop. 5.1 is correct but should cite these. |
| Thm 4.1, s = 1 on spheres in ℝ³ | **PARTLY KNOWN / NEW AS FAR AS WE CAN TELL.** The constant normal component ((y−x)·x = −‖y−x‖²/2 on S²) is elementary and classical; the maximum-principle statement via Bochner subharmonicity of ‖∇_{S²}u‖², with θ_μ ≤ 4A, was not found. |
| Prop. 1.2 (V3), Lemma 1.3 | **KNOWN in essence.** The Cotlar-type inequality is stated in [EN18, p. 5], citing NTV98 Thm 7.1, and the flux bound is one half of [EN18, Lemma 2.2]. The explicit constants (and coefficient 1 in front of A) are a routine new variant. |
| Prop. 2.1 heredity | Elementary; not found stated explicitly (folklore level). |

## 5. Required fixes (all minor, fully specified)

* **F1 (decimal lower bounds rounded up).** Every decimal lower bound must be rounded down, or written as "≈" next to the
  closed form. Corrections:
  - Thm 4.5: 1.571 → 1.5707; 1.928 → 1.9279; 10.68 → 10.676.
  - NOTE L14: "10.68 at s = 1.9" → 10.676.
  - Thm 4.7 and NOTE L20: 1.8621 → 1.8620 (exact (1+π²/4)^{1/2} = 1.8620959); 2.172 → 2.1718; 2.8063 → 2.8062;
    4.761 and 4.7606 → 4.7605; 10.724 → 10.723; for m = 1, 1.9459 → 1.9458, 3.1273 → 3.1272, 6.8702 → 6.8701.
  - L16: 1.1997 → 1.19967.
  - Correct as written: 2.62, 2.622, 4.654, 2.806, 2.1718, and the status line's 1.862.
* **F2 (L19, Thm 4.5 last paragraph).** Replace "ρ_m(s) is attained" by "ρ_m(s) is the supremum over planar measures;
  it is approached by the homogeneous profiles of Thm 4.5 and never attained". The reason: equality in the normal
  direction forces |E| ≡ A on ℝ^m.
* **F3 (Thm 4.1, thickening).** "g_δ ≥ 0 continuous on ℝ with support in [1,1+δ] and ∫g_δ = 1", so that μ_δ has a
  continuous density.
* **F4 (untagged numerics/heuristics).**
  - NOTE §5: tag "the flat s-homogeneous plane is the sharp maximiser among homogeneous double cones" as [numerical, L18].
  - NOTE §5: delete "Curvature at a fixed larger scale does help, but only by a bounded factor", or tag it as heuristic.
  - constructor §3: tag "no cone is reflectionless" as [numerical].
* **F5 (NOTE §5 wording).** "planar (any continuous profile on a 2-plane, fixed thin thickening)" → "planar measures with
  continuous profile, and their thickenings of width δ → 0 with the profile fixed (nothing is proved at fixed positive
  thickness; constructor Remark 2.5)". Likewise "spherical for s = 1" → "measures on round spheres and thin shells of
  width δ → 0 with fixed angular profile".
* **F6 (Thm 4.7 Remark (b)).** Label it "remark (not proved)".
* **F7 (Prop. 5.1, L15).** Cite Melnikov (1995), Melnikov–Verdera (1995) and Farag (2000, eqs. (2), (4)); describe the
  untruncated identity as known/folklore, not as a new result.
* **F8 (Prop. 4.3, optional).** "once sup_{supp}|R^sμ_n| < 2^{−s−3}c" (strict).
* **F9 (Thm 2.6 Step 1(i), optional).** Do the integration by parts distributionally (T_i = σ^{−1}∫E_iΔG), so that only
  u ∈ C¹ is used. The current text invokes ∂_iE_j = ∂_jE_i, which needs u ∈ C².
* **F10 (NOTE §3 item 3).** Add "(inference from the proof outline of [EN18]; the hypotheses of [JN, Lemma 8.4] and of
  Vihtilä's bound for s ≥ 1 were not re-verified)", so that it matches the conditional tag of L9.

No fix changes any mathematical conclusion. No fatal error was found.
