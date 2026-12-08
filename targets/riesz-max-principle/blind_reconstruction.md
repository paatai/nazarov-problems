STATUS: blind reconstruction, LEVEL 1, complete (2026-12-08, started 00:10 UTC). Read: `targets/ROLES.md`, `blind_statements.md`,
`NOTE.md` §§1–5 only, plus published literature for the novelty question in R6. Not read: NOTE §6, `constructor_A.md`, `code_A/`,
`AUDIT.md`, `audit_hostile.md`. All proofs below are my own. Numerics (§9, `code_blind/`) are evidence only.
**Disclosure (blindness).** At the very end of the session, after the whole document (§§0–10, all proofs, verdicts and numerics) had
been written and proofread, a whole-file keyword search of `NOTE.md` for the label "Thm 2.3" also displayed five lines of the NOTE §6
ledger: rows L6, L7, L9, L17, L19. I did not read §6 otherwise, and I changed no proof, verdict or constant afterwards. The only later
edits are this paragraph and the one-line credit to [EN18, Lemma 2.2] after Lemma 7.2, which I checked against
`data/src/P118/main.tex`. The coordinator should weigh this exposure when comparing.

**Result.** All six claims reconstructed: R1–R5 VALID, R6 VALID and KNOWN (classical). No claim is false as written. The precisions
I would add are in §10. Two of them strengthen the claims. First, R2 and R3 hold for every 0 < s < m ≤ d−1, not only for s ≥ 1.
Second, the R1 upper bound holds for signed planar densities as well. In R4 I get C < 19.2, which is better than the claimed 2121.

## Verdict table

| claim | verdict | key idea (own proof) |
|---|---|---|
| R1 sharp planar constant | **VALID** | Exact representation (Thm 1.2): for μ = f dH^m on ℝ^m×{0} and t = dist(x,L) > 0, R^sμ(x′,t) = ∫P_t(v)(F(x′+v), v·F(x′+v)/t)dv, where F is the in-plane field and P_t(v) = c t^{2ν}(|v|²+t²)^{−(m+2ν)/2}, ν = (m+1−s)/2, is a positive probability kernel. Duality gives sup\|R\| ≤ Θ·sup_{ℝ^m}\|F\| with Θ = sup_{\|(a,b)\|=1}∫P_1(u)\|a+bu\|du. Jensen over directions and concavity give Θ = ∫P_1\|u\|du = ρ_m(s) when s ≥ 1, because E\|Y\|^{−1}/E\|Y\| = (m−s)/(m−1) ≤ 1. The in-plane maximum principle (§2, positive-maximum argument via the same kernel; harmonic case s = m−1) gives sup_{ℝ^m}\|F\| = sup_{supp}\|F\|. Sharpness: the s-homogeneous flat measure \|y\|^{s−m}dy, truncated in log-scale; its in-plane field is −c_F ŷ, and at height 1 above 0 the field is −ρ_m(s)c_F e_N. |
| R2 lower bounds, blow-up | **VALID** (holds for all 0<s<m≤d−1) | Log-scale truncation of \|y\|^{s−m}dy on an m-plane (Lemma 3.3), then thickening (Lemma 0.2) into 𝒜_d. ρ_m(s) → ∞ as s ↑ m because Γ((m−s)/2) → ∞. ρ_1(s) = Γ((1−s)/2)/(√π Γ(1−s/2)) ~ 2/(π(1−s)). C*(d,s) = 1 for d−1 ≤ s < d by Prop. 2.1 with m = d. |
| R3 curvature boost | **VALID** (all 0<s<m≤d−1) | Uniform measure σ on the unit m-sphere has field −A x on the sphere. Add λ × (truncated homogeneous profile) on the tangent plane at the pole, scaled down. On the support the two fields are orthogonal, so \|R\| ≤ (A²+λ²c_F²)^{1/2}+o(1). Just above the pole they are parallel, so \|R\| ≥ A+λρc_F−o(1). Taking λ = ρA/c_F gives the ratio (1+ρ²)^{1/2}. |
| R4 s=1, spheres in ℝ³ | **VALID**, with C < 19.2 (claimed ≤ 2121) | (y−x)·x = −\|y−x\|²/2 on S, so the normal component is exactly −M/(2a). The tangential field is ∇_S U with Δ_S U = M/(2a²) (constant) off supp f, so \|∇_S U\|² is subharmonic there (Bochner, K>0) and the maximum principle on S applies. The flux through caps gives μ(B(x₀,r)) ≤ τr + Mr²/4. Averaging over a cap of S plus near/far splitting bounds the field off S. |
| R5 density form | **VALID** | (V3) with coefficient exactly 1 for every 0<s<d: Cotlar-type averaging over a ball at a doubling scale, using antisymmetry ∫∫_{B×B}K = 0 and a pigeonholed radius to tame the annulus term. "⇒" uses the flux bound μ(B)/r^s ≤ d2^{s+1}(d−s−1)^{−1} sup\|R\| (div R = −(d−s−1)∫\|x−y\|^{−s−1}dμ). |
| R6 s=1, any d | **VALID; KNOWN** | Triangle identity Σ_{σ∈S₃}K(x_{σ1}−x_{σ2})·K(x_{σ1}−x_{σ3}) = c(x₁,x₂,x₃)² in ℝ^d (law of cosines and Heron). Absolute convergence plus Fubini give the untruncated identity. Known: untruncated form of Melnikov (1995) and Melnikov–Verdera (1995). |

Throughout: K(z) = K_s(z) = z|z|^{−s−1}, R^sμ(x) = ∫K(y−x)dμ(y) (the field points towards the mass), B(x,r) open balls, ω_m = |B^m(0,1)|,
|S^{m−1}| = 2π^{m/2}/Γ(m/2). "Planar measure" = f dH^m|_L with f ≥ 0 continuous, compactly supported, f ≢ 0 (several results hold for
real f; this is said explicitly when used).

---

## 0. Preliminaries

**Lemma 0.1 (continuity).** Let ν be a finite positive Borel measure with compact support in ℝ^d. Assume ν(B(x,r)) ≤ Λr^β for all
x, r, with β > s. Then:
(a) sup_x ∫_{B(x,r)}|y−x|^{−s}dν(y) ≤ Λ β(β−s)^{−1} r^{β−s};
(b) R^sν(x) is an absolutely convergent integral at every x and is continuous on ℝ^d;
(c) |R^sν(x)| ≤ ν(ℝ^d) dist(x, supp ν)^{−s}. In particular R^sν → 0 at ∞ and R^sν is uniformly continuous.

*Proof.* (a) By the layer-cake formula, ∫_{B(x,r)}|y−x|^{−s}dν = ∫_0^∞ ν(B(x,r)∩B(x,λ^{−1/s}))dλ. This is at most
r^{−s}Λr^β + ∫_{r^{−s}}^∞ Λλ^{−β/s}dλ = Λr^{β−s}(1 + s/(β−s)).
(b) Fix x₀ and r > 0, and take |x−x₀| < r. The part of the integral over B(x₀,2r)^c is continuous in x, because its integrand is
continuous in x and bounded by r^{−s}. The part over B(x₀,2r) is at most ∫_{B(x,3r)}|y−x|^{−s}dν ≤ Λβ(β−s)^{−1}(3r)^{β−s}, uniformly in x.
Hence the oscillation of R^sν at x₀ is at most 2Λβ(β−s)^{−1}(3r)^{β−s}, which tends to 0 as r → 0.
(c) is immediate. ∎

The hypothesis holds with β = d for μ ∈ 𝒜_d. It holds with β = m for f dH^m|_L with f bounded, for the surface measure σ of a round
m-sphere, for g dσ with g bounded, and for finite sums of such measures. In each of these cases s < β is needed, i.e. s < m.

**Lemma 0.2 (thickening).** Let ν ≠ 0 satisfy the hypothesis of Lemma 0.1 (some β > s). Fix φ ∈ C_c(ℝ^d) with φ ≥ 0, ∫φ = 1 and
supp φ ⊂ B(0,1), and set φ_δ = δ^{−d}φ(·/δ) and ν_δ := ν∗φ_δ. Then:
- ν_δ ∈ 𝒜_d;
- sup_{ℝ^d}|R^sν_δ| → sup_{ℝ^d}|R^sν| as δ → 0;
- limsup_{δ→0} sup_{supp ν_δ}|R^sν_δ| ≤ sup_{supp ν}|R^sν|.
Consequently C*(d,s) ≥ sup_{ℝ^d}|R^sν| / sup_{supp ν}|R^sν| (read as +∞ if the denominator vanishes).

*Proof.* The density ρ_δ(x) = ∫φ_δ(x−y)dν(y) is continuous, nonnegative, supported in supp ν + B̄(0,δ), and has integral ν(ℝ^d) > 0.
Tonelli applies because ∫∫|y+z−x|^{−s}φ_δ(z)dz dν(y) ≤ ‖φ_δ‖_∞ ν(ℝ^d)∫_{B(0,δ)}|w|^{−s}dw < ∞. Hence
R^sν_δ(x) = ∫∫K(y+z−x)φ_δ(z)dz dν(y) = (R^sν ∗ φ_δ)(x). R^sν is uniformly continuous with modulus ω, so ‖R^sν_δ − R^sν‖_∞ ≤ ω(δ).
Every point of supp ν_δ lies within δ of supp ν, so sup_{supp ν_δ}|R^sν_δ| ≤ sup_{supp ν}|R^sν| + 2ω(δ). ∎

(The same proof shows that smooth versus continuous densities make no difference to C*, as stated in NOTE §2.)

**Lemma 0.3 (kernel P_t, moments, Gamma identities).** Let m ≥ 1 and ν > 0, and set
P_t(v) = P^{ν}_t(v) := c_{m,ν} t^{2ν}(|v|²+t²)^{−(m+2ν)/2} on ℝ^m, with c_{m,ν} = Γ(m/2+ν)/(π^{m/2}Γ(ν)).
Then P_t > 0, ∫P_t = 1, and P_t(v) = t^{−m}P_1(v/t). For −m < γ < 2ν,
  ∫P_1(v)|v|^γ dv = Γ((m+γ)/2) Γ(ν−γ/2) / (Γ(m/2) Γ(ν)).                                                       (0.1)
For the value **ν = (m+1−s)/2** used throughout (0 < s < m, so ν > 1/2):
  ∫P_1|v|dv = Γ((m+1)/2)Γ((m−s)/2)/(Γ(m/2)Γ((m+1−s)/2)) = ρ_m(s),   and, for m ≥ 2,   ∫P_1|v|^{−1}dv = ρ_m(s)·(m−s)/(m−1).   (0.2)

*Proof.* In polar coordinates, ∫P_1|v|^γ = c_{m,ν}|S^{m−1}|∫_0^∞r^{m+γ−1}(1+r²)^{−(m+2ν)/2}dr. The radial integral is a Beta
integral, equal to Γ((m+γ)/2)Γ(ν−γ/2)/(2Γ(m/2+ν)), and c_{m,ν}|S^{m−1}| = 2Γ(m/2+ν)/(Γ(ν)Γ(m/2)). This gives (0.1); γ = 0 gives
∫P_1 = 1.
For (0.2) take γ = 1, so that ν − 1/2 = (m−s)/2. For γ = −1, use Γ((m+1)/2) = ((m−1)/2)Γ((m−1)/2) and
Γ(ν+1/2) = (ν−1/2)Γ(ν−1/2). These give ∫P_1|v|^{−1}/∫P_1|v| = (2ν−1)/(m−1) = (m−s)/(m−1). ∎

Facts on ρ_m (used in R2):
- d/ds log ρ_m(s) = ½[ψ((m+1−s)/2) − ψ((m−s)/2)] > 0, so ρ_m is strictly increasing on (0,m).
- ρ_m(0+) = 1, and ρ_m(s) → +∞ as s ↑ m, because only Γ((m−s)/2) blows up.
- Particular values: ρ_2(1) = Γ(1/2)Γ(3/2)/(Γ(1)Γ(1)) = π/2, and ρ_3(2) = 2.
- For m = 1: ρ_1(s) = Γ((1−s)/2)/(√π Γ(1−s/2)). Since Γ((1−s)/2) = Γ((3−s)/2)/((1−s)/2) and Γ((3−s)/2), Γ(1−s/2) → Γ(1/2) = √π,
  we get **ρ_1(s) ~ 2/(π(1−s))** as s ↑ 1.
- Reflection formulas give the alternative form ρ_1(s) = tan(πs/2)Γ(s/2)/(√π Γ((1+s)/2)).

---

## 1. The representation formula for planar measures

Fix m ≥ 1, 0 < s < m, and ν = (m+1−s)/2, with P_t as in Lemma 0.3. Write k(u) := u|u|^{−s−1} on ℝ^m; this is the m-dimensional
s-Riesz kernel.

**Proposition 1.1 (kernel identities).** For w ∈ ℝ^m and t > 0:
- (I0) ∫P_t(v)|w−v|^{1−s}dv = (|w|²+t²)^{(1−s)/2};
- (I1) ∫P_t(v) k(w−v) dv = w (|w|²+t²)^{−(s+1)/2};
- (I2) ∫P_t(v) v·k(w−v) dv = −t²(|w|²+t²)^{−(s+1)/2}.
All three integrals converge absolutely.

*Proof.* **Step 1: a subordination identity.** Let 0 < β < m and set ν_β := (m−β)/2. I claim
  ∫P^{ν_β}_t(v)|w−v|^{−β}dv = (|w|²+t²)^{−β/2}.                                                                         (1.1)
Use the Gaussian densities g_λ(v) = (λ/π)^{m/2}e^{−λ|v|²} and the probability measure
dπ_t(λ) = t^{2ν_β}Γ(ν_β)^{−1}λ^{ν_β−1}e^{−λt²}dλ on (0,∞). The Gamma integral gives P^{ν_β}_t = ∫g_λ dπ_t(λ). Also
|w|^{−β} = Γ(β/2)^{−1}∫_0^∞ μ^{β/2−1}e^{−μ|w|²}dμ, and (g_λ ∗ e^{−μ|·|²})(w) = (λ/(λ+μ))^{m/2}e^{−λμ|w|²/(λ+μ)}.
All integrands are positive, so Tonelli applies and the left side of (1.1) equals
Γ(β/2)^{−1}∫dπ_t(λ)∫_0^∞μ^{β/2−1}(λ/(λ+μ))^{m/2}e^{−λμ|w|²/(λ+μ)}dμ.
Substitute κ = λμ/(λ+μ) ∈ (0,λ), so that μ = λκ/(λ−κ), dμ = λ²(λ−κ)^{−2}dκ and λ/(λ+μ) = (λ−κ)/λ. The inner integral becomes
λ^{1−ν_β}∫_0^λ κ^{β/2−1}(λ−κ)^{ν_β−1}e^{−κ|w|²}dκ. Integrate against dπ_t and exchange the order of integration, using
∫_κ^∞(λ−κ)^{ν_β−1}e^{−λt²}dλ = Γ(ν_β)t^{−2ν_β}e^{−κt²}. What remains is
Γ(β/2)^{−1}∫_0^∞κ^{β/2−1}e^{−κ(|w|²+t²)}dκ = (|w|²+t²)^{−β/2}.

**Step 2: analytic continuation.** Consider both sides of (1.1) for complex β with Re β < m, where ν_β = (m−β)/2 has Re ν_β > 0.
The left side is holomorphic. Indeed, c_{m,ν} and t^{2ν}(|v|²+t²)^{−(m+2ν)/2} are holomorphic in ν. On a compact set of β with
b₁ ≤ Re β ≤ b₂ < m and b₂ − b₁ < m, the integrand is dominated by C(1+|v|)^{−2m+b₂}(|w−v|^{−b₁}+|w−v|^{−b₂}), which is integrable.
The right side is entire. The two sides agree for β ∈ (0,m), so they agree for all real β < m. Taking β = s−1 ∈ (−1, m−1), for which
ν_β = ν, gives (I0).

**Step 3: (I1) and (I2) for s ≠ 1, i.e. β ≠ 0.** Write the left side of (I0) as ∫P_t(w−u)|u|^{−β}du. Differentiate under the integral
in w; this is legitimate because |∇P_t(v)| ≤ C(1+|v|)^{−m−2ν−1}. Then integrate by parts in u. There are no boundary terms: at
infinity P_t|u|^{−β}|u|^{m−1} = O(|u|^{−m−1}), and at u = 0 we have β < m−1, so |u|^{−β}ε^{m−1} → 0. The result is
−β∫P_t(v)k(w−v)dv = ∇_w(|w|²+t²)^{−β/2} = −βw(|w|²+t²)^{−(s+1)/2}, which is (I1).
For (I2), note the scaling identity ∂_tP_t(v) = −t^{−1}div_v(vP_t(v)), which follows from P_t = t^{−m}P_1(·/t). Differentiate (I0) in t
(dominated), then integrate by parts. The boundary term at infinity is O(|v|^{−2ν−β}) = O(|v|^{−m}), and the one at v = w vanishes
as before. Using ∇_v|w−v|^{−β} = βk(w−v),
we get (β/t)∫P_t(v)v·k(w−v)dv = ∂_t(|w|²+t²)^{−β/2} = −βt(|w|²+t²)^{−(s+1)/2}, which is (I2).

**Step 4: s = 1.** Both sides of (I1) and (I2) are continuous in s (dominated convergence), so the identities pass to s = 1. ∎

**Theorem 1.2 (representation).** Let m < d and L = ℝ^m×{0}. Let f ∈ C_c(ℝ^m) be real-valued (any sign) and μ = f dH^m|_L. Write
F(y) := R^sμ(y,0) = ∫f(z)k(z−y)dz ∈ ℝ^m for the in-plane field. Let x = (x′, x″) ∈ ℝ^m×ℝ^{d−m} with t := |x″| > 0, and n := x″/t.
Then
  R^sμ(x) = ( ∫P_t(v)F(x′+v)dv ,  n·t^{−1}∫P_t(v) v·F(x′+v)dv ).                                                    (1.2)

*Proof.* By definition,
R^sμ(x) = ∫f(z)(z−x′, −x″)(|z−x′|²+t²)^{−(s+1)/2}dz.
For the tangential part, insert (I1) with w = z−x′. Fubini applies because ∫P_t(v)|w−v|^{−s}dv is bounded in w. Exchanging integrals
gives ∫P_t(v)∫f(z)k(z−x′−v)dz dv = ∫P_t(v)F(x′+v)dv.
For the normal part, use (I2) in the form (|w|²+t²)^{−(s+1)/2} = −t^{−2}∫P_t(v)v·k(w−v)dv, and apply Fubini again (P_t(v)|v| is
O(|v|^{−2m+s}) at infinity). ∎

**Corollary 1.3 (duality bound).** Define Θ_m(s) := sup{∫P_1(u)|a+bu|du : a ∈ ℝ^m, b ∈ ℝ, |a|²+b² = 1}. In the setting of Theorem 1.2,
|R^sμ(x)| ≤ Θ_m(s)·sup_{ℝ^m}|F| for every x ∉ L.

*Proof.* Let e ∈ ℝ^d be a unit vector, write e = (a, e″) and b := e″·n, so that |a|²+b² ≤ 1. By (1.2) and the substitution v = tu,
e·R^sμ(x) = ∫P_t(v)(a + bv/t)·F(x′+v)dv, so |e·R^sμ(x)| ≤ sup|F|·∫P_1(u)|a+bu|du. The map (a,b) ↦ ∫P_1|a+bu| is convex and
1-homogeneous, so its supremum over the unit ball is attained on the unit sphere. ∎

**Theorem 1.4 (Θ_m(s) = ρ_m(s) for m ≥ 2, 1 ≤ s < m).** Taking (a,b) = (0,1) gives Θ_m(s) ≥ ∫P_1|u| = ρ_m(s) for every 0 < s < m.
For the reverse inequality, fix a unit (a,b) and write u = rθ with θ ∈ S^{m−1}. Then |a+bu| = (|a|²+b²r²+2br a·θ)^{1/2}. The average of
a·θ over S^{m−1} is 0, so Jensen's inequality for the concave square root gives avg_θ|a+brθ| ≤ (|a|²+b²r²)^{1/2}. Since P_1 is radial,
  ∫P_1(u)|a+bu|du ≤ g(b²),   where g(τ) := ∫P_1(u)((1−τ) + τ|u|²)^{1/2}du for τ ∈ [0,1].
The function g is concave and g(1) = ∫P_1|u| = ρ_m(s). The left derivative at τ = 1 is
g′_−(1) = ½∫P_1(u)(|u|²−1)/|u| du. Differentiation under the integral is justified: the difference quotients equal
(r²−1)/(((1−τ)+τr²)^{1/2}+r), which are bounded by r + r^{−1}, and r^{−1} is P_1-integrable because m ≥ 2. By (0.2),
g′_−(1) = ½ρ_m(s)(1 − (m−s)/(m−1)) = ½ρ_m(s)(s−1)/(m−1) ≥ 0 when s ≥ 1. For a concave g, g(1) − g(τ) ≥ g′_−(1)(1−τ) ≥ 0, so
g(b²) ≤ g(1) = ρ_m(s). Hence **Θ_m(s) = ρ_m(s)**, and the supremum is attained exactly at (a,b) = (0,±1), i.e. in the normal direction. ∎

*Remark 1.5.* The proof needs s ≥ 1, through E|Y|^{−1} ≤ E|Y| for Y ~ P_1. Numerically (§9, table A), Θ_m(s) = ρ_m(s) also for m = 1 and
for m ≥ 2 with s < 1. That case is not needed for any claim.

---

## 2. In-plane maximum principle for m−1 ≤ s < m

**Proposition 2.1.** Let m ≥ 1 and max(0, m−1) ≤ s < m with s > 0. Let f ∈ C_c(ℝ^m) be real-valued (no sign condition) and
F(y) = ∫f(z)k(z−y)dz. Then for every unit vector e ∈ ℝ^m,
  sup_{ℝ^m} e·F ≤ max{0, sup_{supp f} e·F},   and hence   sup_{ℝ^m}|F| = sup_{supp f}|F|.
Applied with m = d to μ ∈ 𝒜_d, this gives **C*(d,s) = 1 for d−1 ≤ s < d**, the known result recalled in NOTE §3 items 1–2.

*Proof.* G := e·F is continuous and tends to 0 at ∞ (Lemma 0.1 with β = m). Suppose M := sup G > max{0, sup_{supp f}G}. Then M is
attained at some x₀ ∉ supp f; let δ₀ := dist(x₀, supp f) > 0.

*Case m−1 < s < m, so ν = (m+1−s)/2 ∈ (1/2,1).* For t > 0 apply Theorem 1.2, for instance with d = m+1, at the point (x₀,t), and set
W(t) := ∫P_t(v)G(x₀+v)dv. By (1.2),
W(t) = e·(tangential part of R^sμ(x₀,t)) = ∫f(z)e·(z−x₀)(|z−x₀|²+t²)^{−(s+1)/2}dz.
Because |z−x₀| ≥ δ₀ on supp f, the last expression is a C^∞ even function of t ∈ ℝ with value G(x₀) = M at t = 0. Hence
|W(t)−M| ≤ C₀t² for 0 < t ≤ 1.
On the other hand, M − W(t) = ∫P_t(v)(M − G(x₀+v))dv, and M − G(x₀+·) is continuous, nonnegative and not identically 0 (G → 0 < M
at ∞). Pick R₁ with κ := ∫_{|v|≤R₁}(M−G(x₀+v))dv > 0. For 0 < t ≤ 1 and |v| ≤ R₁ we have
P_t(v) ≥ c_{m,ν}t^{2ν}(R₁²+1)^{−(m+2ν)/2}, so M − W(t) ≥ c₁t^{2ν} with c₁ > 0. Then c₁t^{2ν} ≤ C₀t² for all small t, which is
impossible because 2ν < 2.

*Case s = m−1 (so m ≥ 2).* Here k = ∇Φ with Φ(u) = log|u| (m = 2) or Φ(u) = −|u|^{2−m}/(m−2) (m ≥ 3). So x ↦ e·k(z−x) is harmonic for
x ≠ z, and G is harmonic on Ω := ℝ^m∖supp f. By the strong maximum principle G ≡ M on the component Ω₀ of Ω containing x₀. If Ω₀ is
unbounded, M = lim_{∞}G = 0, a contradiction. Otherwise ∅ ≠ ∂Ω₀ ⊂ supp f and G = M on ∂Ω₀ by continuity, again a contradiction.

Finally, if F(x) ≠ 0, take e = F(x)/|F(x)|: then |F(x)| = e·F(x) ≤ max{0, sup_{supp f}e·F} ≤ sup_{supp f}|F|. ∎

(The positivity of f is not used. This matches NOTE §3 item 2: in codimension < 1 the componentwise principle comes from the
positive-maximum property, which does not care about signs. The argument above is a self-contained version of that, using the
extension kernel of Theorem 1.2.)

---

## 3. R1: the sharp planar constant

**Theorem 3.1 (upper bound).** Let 2 ≤ m < d and m−1 ≤ s < m. For every μ = f dH^m|_L with L an affine m-plane and f ∈ C_c(L) —
in particular for every planar measure —
  sup_{ℝ^d}|R^sμ| ≤ ρ_m(s) sup_{supp μ}|R^sμ|.

*Proof.* Translate and rotate so that L = ℝ^m×{0}. On L we have |R^sμ| = |F| ≤ sup_{supp f}|F| by Prop. 2.1, and ρ_m(s) > 1. Off L,
Cor. 1.3 and Thm. 1.4 give |R^sμ| ≤ ρ_m(s)sup_{ℝ^m}|F|, and Prop. 2.1 gives sup_{ℝ^m}|F| = sup_{supp f}|F| = sup_{supp μ}|R^sμ|.
Note m ≥ 2 and s ≥ m−1 imply s ≥ 1, as Thm. 1.4 requires. ∎

*The constant is not attained.* For a given μ, R^sμ is continuous and tends to 0 at ∞, so its supremum is attained if positive.
Equality at a point off L would force |F(x′+v)| = sup|F| for a.e. v, since P_t > 0 everywhere. That is impossible because F → 0 at ∞.
On L the bound is ≤ sup_{supp}, which is strictly less than ρ_m(s)·sup_{supp}. So each planar measure has ratio strictly below ρ_m(s),
and the constant is only approached.

### 3.1 The homogeneous flat field

Let m ≥ 1, 0 < s < m, and work in ℝ^{m+1} ⊃ ℝ^m×{0}; e_N := e_{m+1}. For x ∈ ℝ^{m+1}∖{0} define
  H(x) := lim_{R→∞} ∫_{|w|<R}|w|^{s−m}K((w,0)−x)dw        (the field of the infinite measure |w|^{s−m}dw on the plane).

**Lemma 3.2.**
(a) The limit exists, locally uniformly on ℝ^{m+1}∖{0}, and H is continuous there.
(b) H(λx) = H(x) for λ > 0, and H(Ox) = OH(x) for O ∈ O(m)⊕1.
(c) In the plane, H(y,0) = −c_F (ŷ,0) for y ≠ 0, with a constant c_F ∈ ℝ.
(d) H(0,1) = −N₀e_N, where N₀ = ∫|w|^{s−m}(1+|w|²)^{−(s+1)/2}dw = π^{(m+1)/2}Γ(s/2)/(Γ(m/2)Γ((s+1)/2)) > 0.
(e) e_N·H(x) ≥ 0 whenever x_{m+1} ≤ 0.

*Proof.* (a) Fix ρ₀ > 0 and take |x| ≤ ρ₀. Oddness gives ∫_{2ρ₀≤|w|<R}|w|^{s−m}K((w,0))dw = 0, so the tail over 2ρ₀ ≤ |w| < R equals
∫|w|^{s−m}[K((w,0)−x) − K((w,0))]dw. By the mean value theorem (|DK(ξ)| ≤ max(1,s)|ξ|^{−s−1} and |ξ| ≥ |w|/2), the integrand is
bounded by max(1,s)2^{s+1}ρ₀|w|^{−m−1}, which is integrable at ∞. So the tails converge uniformly in |x| ≤ ρ₀, and each piece is
continuous in x. The inner part ∫_{|w|<2ρ₀} is continuous at every x₀ ≠ 0: split it into |w| < |x₀|/2, where the kernel is smooth near
x₀, and the rest, where the density is bounded, and apply Lemma 0.1 with β = m.
(b) Substitute w = λw′ (the factors λ^{s−m}·λ^{−s}·λ^m cancel and the balls rescale), respectively w = Ow′.
(c) The e_N-component vanishes on the plane. If m ≥ 2, F_hom(y) := H(y,0) is fixed by all rotations fixing y, hence parallel to y; it
has constant length by transitivity of O(m) on S^{m−1} and by (b). If m = 1, use the reflection w ↦ −w.
(d) The tangential integrand is odd. The normal integrand −|w|^{s−m}(|w|²+1)^{−(s+1)/2} is absolutely integrable, and the Beta
integral gives N₀.
(e) For x_{m+1} ≤ 0, the e_N-component of each truncated integral is ∫|w|^{s−m}(−x_{m+1})|(w,0)−x|^{−s−1}dw ≥ 0. ∎

**Lemma 3.3 (log-scale truncation).** Let g(τ) := (1−|τ|)_+, and for ε ∈ (0,1) let f_ε(y) := |y|^{s−m}g(ε log|y|) on ℝ^m. Then f_ε is
continuous, nonnegative, supported in {e^{−1/ε} ≤ |y| ≤ e^{1/ε}}, and f_ε ≢ 0. Let μ_ε := f_ε dH^m on ℝ^m×{0}. Then
  sup_{x∈ℝ^{m+1}∖{0}} |R^sμ_ε(x) − g(ε log|x|)H(x)| =: η(ε) → 0  as ε → 0,   and R^sμ_ε(0) = 0.

*Proof.* R^sμ_ε(0) = 0 by radial symmetry. For x ≠ 0 write x = |x|x̂ and u = log|x|. Substituting z = |x|w gives
R^sμ_ε(x) = ∫|w|^{s−m}g(εu+ε log|w|)K((w,0)−x̂)dw, an absolutely convergent integral. Also
g(εu)H(x) = lim_R∫_{|w|<R}|w|^{s−m}g(εu)K((w,0)−x̂)dw. So the difference is lim_R∫_{|w|<R}|w|^{s−m}h(w)K((w,0)−x̂)dw, where
h(w) = g(εu+ε log|w|) − g(εu) is radial with |h| ≤ min(1, ε|log|w||) (g is 1-Lipschitz with values in [0,1]). Subtract the odd term
over 2 ≤ |w| < R as in Lemma 3.2(a). Then |difference| ≤ I_ε(x̂) + J_ε, where
I_ε(x̂) := ∫_{|w|<2}|w|^{s−m}min(1,ε|log|w||)|(w,0)−x̂|^{−s}dw   and   J_ε := max(1,s)2^{s+1}∫_{|w|≥2}|w|^{−m−1}min(1, ε log|w|)dw.
J_ε → 0 by dominated convergence.
For I_ε, three facts:
- each I_ε is continuous on S^m (same splitting as in Lemma 3.2(a): the singular density near w = 0 stays at distance ≥ 1/2 from points
  near x̂ ∈ S^m, and elsewhere Lemma 0.1 applies);
- I_ε decreases as ε ↓ 0;
- I_ε → 0 pointwise, by dominated convergence with majorant |w|^{s−m}|(w,0)−x̂|^{−s}.
By Dini's theorem on the compact set S^m, sup_{S^m}I_ε → 0. ∎

**Theorem 3.4 (sharpness; all m ≥ 1, 0 < s < m, d ≥ m+1).**
(a) c_F = N₀/ρ_m(s) > 0.
(b) sup_{supp μ_ε}|R^sμ_ε| ≤ sup_{ℝ^m}|F_ε| ≤ c_F + η(ε), and |R^sμ_ε(0,e_N)| ≥ N₀ − η(ε) = ρ_m(s)c_F − η(ε).
(c) Hence sup_{ℝ^d}|R^sμ_ε| / sup_{supp μ_ε}|R^sμ_ε| ≥ (ρ_m(s)c_F − η(ε))/(c_F + η(ε)) → ρ_m(s).
Points of ℝ^d, d > m+1, reduce to ℝ^{m+1} by rotating the normal variable; only in-plane points and (0,e_N) are used.

*Proof.* (b) is Lemma 3.3 at in-plane points (|H| = |c_F| there, 0 ≤ g ≤ 1) and at (0,e_N) (g(0) = 1, Lemma 3.2(d)).
For (a), Theorem 1.2 at (0,e_N) gives two expressions for the normal part:
−∫f_ε(z)(|z|²+1)^{−(s+1)/2}dz = ∫P_1(v)v·F_ε(v)dv.
As ε → 0 the left side tends to −N₀ by dominated convergence (0 ≤ f_ε ≤ |z|^{s−m} and f_ε → |z|^{s−m} pointwise). On the right,
F_ε(v) → H(v,0) = −c_F v̂ for every v ≠ 0 by Lemma 3.3, and |F_ε| ≤ |c_F| + η(ε). Since P_1|v| ∈ L¹, dominated convergence gives
−c_F∫P_1|v| = −c_Fρ_m(s) by (0.2). So c_F = N₀/ρ_m(s). ∎

*Cross-checks of c_F.*
- Fourier transforms (FT of |y|^{−β} is π^{m/2}2^{m−β}Γ((m−β)/2)Γ(β/2)^{−1}|ξ|^{β−m}) give
  c_F = π^{(m+1)/2}Γ((m+1−s)/2)Γ(s/2)/(Γ((s+1)/2)Γ((m−s)/2)Γ((m+1)/2)), whose ratio with N₀ is exactly ρ_m(s).
- For m = 1, direct computation gives c_F = π cot(πs/2). It uses B(s,1−s) = π/sin(πs) and the regularized difference
  ∫_0^∞[(1+u)^{s−1}u^{−s} − u^{s−1}(1+u)^{−s}]du = ψ(s) − ψ(1−s) = −π cot(πs). Then
  N₀/c_F = Γ(s/2)√π tan(πs/2)/(πΓ((s+1)/2)) = ρ_1(s), in agreement.

**Conclusion for R1.** For 2 ≤ m < d and m−1 ≤ s < m, the best constant over planar measures on m-planes in ℝ^d equals ρ_m(s).
It is independent of d, and approached (Thm 3.4) but never attained (§3, remark after Thm 3.1). In ℝ³ (m = 2, s ∈ [1,2)) it is
ρ_2(s) = (√π/2)Γ(1−s/2)/Γ((3−s)/2), which equals π/2 at s = 1. **R1: VALID.**

*Remark 3.5 (structure).* For any m ≥ 2, 1 ≤ s < m, and real f, Cor. 1.3 and Thm. 1.4 give
sup_{ℝ^d}|R^sμ| ≤ ρ_m(s)·sup_{ℝ^m}|F|. So the planar problem in ℝ^d is controlled by the m-dimensional problem with an extra factor
ρ_m(s): planar constant(d; m,s) ≤ ρ_m(s)·C*(m,s). Restricting the supremum to L gives
planar constant(d; m,s) ≥ C*(m,s) as well.

---

## 4. R2: lower bounds and blow-up

**Theorem 4.1.** Let d ≥ 2, 1 ≤ m ≤ d−1 and 0 < s < m. Then C*(d,s) ≥ ρ_m(s).

*Proof.* Place μ_ε of Lemma 3.3 on ℝ^m×{0} ⊂ ℝ^d. Since f_ε is bounded, μ_ε satisfies Lemma 0.1 with β = m > s. Lemma 0.2 and
Thm 3.4(c) give C*(d,s) ≥ (ρ_m(s)c_F − η(ε))/(c_F + η(ε)) for every ε, and we let ε → 0. ∎

- **(a)** is the case d ≥ 3, 2 ≤ m ≤ d−1, 1 ≤ s < m. **VALID**; the restriction s ≥ 1 is not needed.
- **(b)** is the case m = 1, d ≥ 2, 0 < s < 1: C*(d,s) ≥ ρ_1(s) = Γ((1−s)/2)/(√π Γ(1−s/2)) ~ 2/(π(1−s)) (Lemma 0.3). Every
  admissible constant in the Eiderman–Nazarov theorem [EN18, Thm 2.3] is at least C*(d,s), hence unbounded as s ↑ 1. **VALID.**
- **(c)** For each integer 1 ≤ m ≤ d−1, liminf_{s↑m}C*(d,s) ≥ lim_{s↑m}ρ_m(s) = +∞, in [1,∞]. The case m = d−1 gives blow-up as
  s ↑ d−1. On the other hand C*(d,s) = 1 for d−1 ≤ s < d by Prop. 2.1 (m = d; continuous densities, any sign; C* ≥ 1 is trivial).
  So s ↦ C*(d,s) is not left-continuous at s = d−1. **VALID.**

## 5. R3: the curvature boost

**Theorem 5.1.** Let d ≥ 2, 1 ≤ m ≤ d−1 and 0 < s < m. Then C*(d,s) ≥ (1+ρ_m(s)²)^{1/2}. In particular
C*(3,1) ≥ (1+π²/4)^{1/2} = 1.862096…

*Proof.* Work in ℝ^{m+1} ⊂ ℝ^d. Let Σ be the unit m-sphere, σ = H^m|_Σ, p = e_N := e_{m+1}, and L_p := p + ℝ^m×{0} the tangent
plane at p.

*The sphere.* R^sσ is continuous on ℝ^d (Lemma 0.1 with β = m; σ(B(x,r)) ≤ C_m r^m), and it is ℝ^{m+1}-valued on ℝ^{m+1}. For x ∈ Σ,
R^sσ(x) is fixed by the stabiliser of x in O(m+1), which acts on x^⊥ as the full O(m) with no nonzero fixed vector; hence it is
parallel to x. Moreover x·R^sσ(x) = ∫(x·y−1)|y−x|^{−s−1}dσ = −½∫|y−x|^{1−s}dσ(y) =: −A, with A > 0 independent of x. So
**R^sσ(x) = −Ax on Σ**. Let ω_σ(r) := sup_{|x−p|≤r}|R^sσ(x) − R^sσ(p)|; it tends to 0 as r → 0.

*The profile.* For ε ∈ (0,1/4), let r₀ := εe^{−1/ε} and Φ(y) := p + r₀(y,0). Fix λ > 0 and set ν_ε := λr₀^s Φ_#μ_ε. Then
supp ν_ε ⊂ L_p ∩ B̄(p,ε), and K(r₀w) = r₀^{−s}K(w) gives R^sν_ε(p+r₀z) = λR^sμ_ε(z). By Lemma 3.3 and the 0-homogeneity of H, for
x ∈ ℝ^{m+1}∖{p}:
  R^sν_ε(x) = λ[γ(x)H(x−p) + E(x)],   γ(x) := g(ε log(|x−p|/r₀)) ∈ [0,1],   |E(x)| ≤ η(ε),
and R^sν_ε(p) = 0. Note γ(x) = 0 when |x−p| > ε, because then ε log(|x−p|/r₀) > 1.

Let μ := σ + ν_ε. It satisfies Lemma 0.1 with β = m, and supp μ = Σ ∪ supp ν_ε.

*A point off the support.* Take x_* := p + r₀e_N. Then R^sν_ε(x_*) = λ(H(e_N) + E) = λ(−N₀e_N + E) and
R^sσ(x_*) = −Ae_N + O(ω_σ(r₀)). Hence
  |R^sμ(x_*)| ≥ A + λN₀ − ω_σ(r₀) − λη(ε).

*On supp ν_ε,* write x = p + (x′,0) with |x′| ≤ ε. Here R^sν_ε(x) = λF_ε(x′/r₀) is tangential, of length ≤ λ(c_F+η(ε)), and
R^sσ(x) = −Ae_N + O(ω_σ(ε)). Since the two main terms are orthogonal,
  |R^sμ(x)| ≤ (A² + λ²(c_F+η(ε))²)^{1/2} + ω_σ(ε).

*On Σ.* If |x−p| > ε, then |R^sμ(x)| ≤ A + λη(ε). If 0 < |x−p| ≤ ε, write x − p = (x′, −h) with h = 1 − (1−|x′|²)^{1/2} ∈ [0,|x′|²].
- The direction x̂_p := (x−p)/|x−p| satisfies |e_N·x̂_p| ≤ |x′| ≤ ε, so it lies within angle arcsin ε of the equator of S^m, where
  |H| = c_F. Hence |H(x−p)| ≤ c_F + ω_H(2ε), with ω_H the modulus of continuity of H on S^m (Lemma 3.2(a)).
- e_N·H(x−p) ≥ 0 by Lemma 3.2(e), and x_{m+1} > 0. So x·H(x−p) ≥ −|x′||H(x−p)| ≥ −ε(c_F+ω_H(2ε)).
Hence V := −Ax + λγ(x)H(x−p) satisfies
|V|² = A² − 2Aλγ x·H + λ²γ²|H|² ≤ A² + 2Aλε(c_F+ω_H(2ε)) + λ²(c_F+ω_H(2ε))²,
and |R^sμ(x)| ≤ |V| + λη(ε). At x = p, |R^sμ(p)| = A.

*Conclusion.* As ε → 0, sup_{supp μ}|R^sμ| ≤ (A²+λ²c_F²)^{1/2} + o(1) and sup_{ℝ^d}|R^sμ| ≥ A + λρ_m(s)c_F − o(1), using
N₀ = ρ_m(s)c_F from Thm 3.4(a). Choose λ := ρ_m(s)A/c_F; this is the optimal choice by Cauchy–Schwarz. The ratio tends to
A(1+ρ²)/(A(1+ρ²)^{1/2}) = (1+ρ_m(s)²)^{1/2}. Lemma 0.2 transfers the bound to 𝒜_d. ∎

**R3: VALID** in all ranges of R2, and in fact for every 0 < s < m ≤ d−1. The numerical value is (1+π²/4)^{1/2} = 1.8620957…, so
"≈ 1.8621" is correct. The mechanism is that on the support the sphere's field (normal) and the profile's field (tangential) are
orthogonal, while just above the pole the two normal fields add.

## 6. R4: s = 1 on round spheres in ℝ³

Let S be the sphere of radius a centred at 0, μ = f dσ with f ≥ 0 continuous and f ≢ 0, M := μ(ℝ³), and K(z) = z/|z|². The
dilation x ↦ λx multiplies R^1 by λ^{−1}, so ratio statements are scale invariant; take a = 1 except in (i).

**(i) Normal component.** For x, y ∈ S, (y−x)·x = x·y − a² = −|x−y|²/2. So, with the outward normal n(x) = x/a,
  n(x)·R^1μ(x) = ∫(y−x)·(x/a)|y−x|^{−2}dμ(y) = −μ(ℝ³)/(2a)   for every x ∈ S.
The integral converges absolutely because μ(B(x,r)) ≤ ‖f‖_∞πr². This holds for every f, with no sign condition. **VALID**, with the
outward normal; it is +M/(2a) for the inward normal.

**(ii) sup_S|R^1μ| = sup_{supp μ}|R^1μ|.** Let U(x) := −∫log|x−y|dμ(y). Then U ∈ C¹(ℝ³) with ∇U = R^1μ, continuous by Lemma 0.1 with
β = 2. The tangential field is T(x) := R^1μ(x) − (x·R^1μ(x))x = ∇_S(U|_S). On Ω := S∖supp f, U|_S is real-analytic and Δ_S U = M/2.
Indeed, on the unit sphere Δ_S(−log|x−y|) = ½ for x ≠ y: with θ = ∠(x,y), −log|x−y| = −log(2sin(θ/2)), and
(1/sinθ)∂_θ(sinθ·(−½cot(θ/2))) = (1/sinθ)∂_θ(−cos²(θ/2)) = ½. In the sense of distributions,
Δ_S(−log|·−y|) = ½ − 2πδ_y.
Bochner's formula on the unit sphere (Gaussian curvature 1) reads ½Δ_S|∇u|² = |∇²u|² + ⟨∇u,∇Δ_Su⟩ + |∇u|². On Ω, Δ_SU is constant, so
½Δ_S|T|² = |∇²U|² + |T|² ≥ 0: |T|² is continuous on S and subharmonic on Ω.
If sup_Ω|T|² > sup_{supp f}|T|², the maximum over S is attained in a component Ω₀ of Ω, on which |T|² is then constant. But
∅ ≠ ∂Ω₀ ⊂ supp f (S is connected and supp f ≠ ∅), a contradiction. So τ := sup_S|T| = sup_{supp f}|T|. By (i),
|R^1μ|² = |T|² + M²/4 on S, hence sup_S|R^1μ| = sup_{supp μ}|R^1μ| =: A = (τ²+M²/4)^{1/2}. In particular **A ≥ M/2 and τ ≤ A.**
**VALID.**

**(iii) Density bound.** Let x₀ ∈ S and let D_θ be the open geodesic cap of angular radius θ ∈ (0,π) about x₀, so
|D_θ| = 2π(1−cosθ) and |∂D_θ| = 2π sinθ. With n_∂ the outward conormal,
  ∮_{∂D_θ}T·n_∂ dℓ = M|D_θ|/2 − 2πμ(D_θ).
To prove this, take a single y ∉ ∂D_θ and apply Green's formula to −log|·−y| on D_θ; if y ∈ D_θ, excise a small geodesic disc about y,
whose boundary contributes −2π in the limit. Then integrate in dμ(y): σ(∂D_θ) = 0, and Fubini applies because
∫_{∂D_θ}∫|x−y|^{−1}dμ dℓ < ∞.
Hence μ(D_θ) ≤ (M/2)(1−cosθ) + τ sinθ. For the Euclidean ball B(x₀,r) ∩ S = D_θ with r = 2sin(θ/2) < 2 we have 1−cosθ = r²/2 and
sinθ ≤ r, so
  μ(B(x₀,r)) ≤ τr + Mr²/4   (x₀ ∈ S, 0 < r < 2).

**(iv) The bound off S, with C ≤ 19.2.** Let x ∉ S and δ := dist(x,S) = ||x|−1|.
- *If δ ≥ ½:* |R^1μ(x)| ≤ M/δ ≤ 2M ≤ 4A.
- *If 0 < δ < ½:* let x* := x/|x|, D := S ∩ B(x*,δ) (a cap of area πδ², by Archimedes), and ⟨·⟩ the σ-average over D. By (ii),
  |R^1μ| ≤ A on all of S, so
  |R^1μ(x)| ≤ |⟨R^1μ⟩| + ∫⟨|K(y−x) − K(y−·)|⟩dμ(y) ≤ A + ∫⟨|K(y−x) − K(y−·)|⟩dμ(y).
  *Geometry.* For y ∈ S, |y−x|² = δ² + |x||y−x*|² ≥ max(δ², |y−x*|²/2), and |x−z| < 2δ for z ∈ D.
  *Near part, |y−x*| < 2δ.* Here |K(y−x)| ≤ δ^{−1}. Also ⟨|y−·|^{−1}⟩ ≤ 2/δ: by the bathtub principle, among subsets of S of area πδ²
  the cap about y maximises the integral, which is ∫_0^δρ^{−1}·2πρ dρ = 2πδ, since σ{z: |z−y| < ρ} = πρ². Using (iii) with r = 2δ,
  the near part is ≤ (3/δ)μ(B(x*,2δ)) ≤ (3/δ)(2δτ + δ²M) ≤ 6τ + 3δM ≤ 9A.
  *Far part, |y−x*| ≥ 2δ.* The inversion identity |K(a)−K(b)| = |a−b|/(|a||b|) together with |y−z| ≥ |y−x*|/2 gives
  |K(y−x) − K(y−z)| ≤ 2δ/((|y−x*|/√2)(|y−x*|/2)) = 4√2 δ|y−x*|^{−2}. By the layer-cake formula and (iii),
  ∫_{|y−x*|≥2δ}|y−x*|^{−2}dμ ≤ ∫_{2δ}^2 2r^{−3}(τr + Mr²/4)dr + ∫_2^∞ 2Mr^{−3}dr ≤ τ/δ + (M/2)log(1/δ) + M/4.
  Using δ log(1/δ) ≤ 1/e and δ < ½, the far part is ≤ 4√2τ + 2√2Mδ log(1/δ) + √2Mδ ≤ √2(5+4/e)A < 9.16A.
  Total: |R^1μ(x)| ≤ (1 + 9 + 9.16)A < 19.2A.

Hence **sup_{ℝ³}|R^1μ| ≤ 19.2·sup_{supp μ}|R^1μ|**: an absolute constant, well within the claimed C ≤ 2121. **R4: VALID.** Positivity
of f is used only in (iii)–(iv).

---

## 7. R5: (V3) and the equivalence MP ⟺ density form

**Theorem 7.1 ((V3); valid for every 0 < s < d).** For μ ∈ 𝒜_d,
  sup_{ℝ^d}|R^sμ| ≤ sup_{supp μ}|R^sμ| + C₁θ_μ,   with C₁ = (7/3)4^s + 8·max(1,s)·4^{d+1} + (s+1)max(1,s)2^s.

*Proof.* Write A := sup_{supp μ}|R^sμ| and θ := θ_μ < ∞. Let x ∉ supp μ, δ := dist(x, supp μ) > 0, and choose x* ∈ supp μ with
|x−x*| = δ.

*Doubling scale.* Set r_j := 2·4^jδ. Then μ(B(x,r₀)) ≥ μ(B(x*,δ)) > 0. Let D := 4^{d+1} and let k ≥ 0 be the least j with
μ(B(x,r_{j+1})) ≤ Dμ(B(x,r_j)); it exists because μ is finite. Then μ(B(x,r_j)) ≤ D^{−(k−j)}μ(B(x,r_k)) ≤ D^{−(k−j)}θr_k^s for j ≤ k.
Set R₀ := r_k. Since B(x,δ) carries no mass and |y−x| ≥ r_j/4 on B(x,r_j)∖B(x,r_{j−1}),
∫_{B(x,4R₀)}|y−x|^{−s}dμ ≤ 4^s Σ_{j≤k+1}μ(B(x,r_j))r_j^{−s} ≤ 4^sθ(Σ_{i≥0}(4^s/D)^i + 1) ≤ (7/3)4^sθ,
because 4^s/D < 1/4.

*Good radius.* For r ∈ [R₀,2R₀] let Ψ(r) := ∫∫_{|z−x|<r≤|y−x|<4R₀}|y−z|^{−s}dμ(y)dμ(z). The set of r with |z−x| < r ≤ |y−x| has length
≤ |y−z|. Moreover ∫_{B(z,ρ)}|y−z|^{1−s}dμ(y) ≤ max(1,s)θρ: by layer cake for s > 1, trivially for s ≤ 1. Hence
∫_{R₀}^{2R₀}Ψ ≤ ∫∫_{B(x,4R₀)²}|y−z|^{1−s}dμdμ ≤ 8max(1,s)θR₀μ(B(x,4R₀)), and we can fix r ∈ [R₀,2R₀] with
Ψ(r) ≤ 8max(1,s)θμ(B(x,4R₀)).

*Averaging.* Let B := B(x,r). Then μ(B) ≥ μ(B(x,R₀)) ≥ D^{−1}μ(B(x,4R₀)) > 0, and μ-a.e. z ∈ B lies in supp μ, so the μ-average
⟨R^sμ⟩_B over B has |⟨R^sμ⟩_B| ≤ A. Decompose μ = μ|_B + μ|_{B(x,4R₀)∖B} + μ|_{B(x,4R₀)^c} =: μ₁ + μ₂ + μ₃.
- ⟨R^sμ₁⟩_B = μ(B)^{−1}∫∫_{B×B}K(y−z)dμdμ = 0, by antisymmetry and absolute convergence (bounded density, s < d).
- |⟨R^sμ₂⟩_B| ≤ Ψ(r)/μ(B) ≤ 8max(1,s)Dθ.
- For z ∈ B ⊂ B(x,2R₀) and |y−x| ≥ 4R₀: |K(y−z) − K(y−x)| ≤ max(1,s)2^{s+2}R₀|y−x|^{−s−1}, and
  ∫_{|y−x|≥4R₀}|y−x|^{−s−1}dμ ≤ (s+1)θ/(4R₀). Hence |R^sμ₃(x) − ⟨R^sμ₃⟩_B| ≤ (s+1)max(1,s)2^sθ.
*Combining.* Write R^sμ(x) = R^s(μ₁+μ₂)(x) + R^sμ₃(x).
- |R^s(μ₁+μ₂)(x)| ≤ ∫_{B(x,4R₀)}|y−x|^{−s}dμ ≤ (7/3)4^sθ.
- R^sμ₃(x) = ⟨R^sμ₃⟩_B + O((s+1)max(1,s)2^sθ), and ⟨R^sμ₃⟩_B = ⟨R^sμ⟩_B − ⟨R^sμ₁⟩_B − ⟨R^sμ₂⟩_B, so
  |R^sμ₃(x)| ≤ A + 0 + 8max(1,s)4^{d+1}θ + (s+1)max(1,s)2^sθ.
Hence |R^sμ(x)| ≤ A + C₁θ. The coefficient of A is exactly 1. For x ∈ supp μ the bound is trivial. ∎

**Lemma 7.2 (flux bound; 0 < s < d−1).** For μ ∈ 𝒜_d and every ball B = B(x₀,r),
μ(B)/r^s ≤ d·2^{s+1}(d−s−1)^{−1}·sup_{ℝ^d}|R^sμ|. Hence θ_μ ≤ d2^{s+1}(d−s−1)^{−1}sup_{ℝ^d}|R^sμ|.

*Proof.* Since s+1 < d, K is in W^{1,1}_loc with ∇K ∈ L¹_loc. The distributional derivative has no singular part, because the flux of
K through |w| = ε is O(ε^{d−1−s}) → 0. So R^sμ = (−K)∗ρ is C¹, with
div R^sμ(x) = −(d−s−1)∫|x−y|^{−s−1}dμ(y), because div K(w) = (d−s−1)|w|^{−s−1}. By the divergence theorem,
(d−s−1)(2r)^{−s−1}ω_dr^dμ(B) ≤ |∫_{∂B}R^sμ·n dσ| ≤ dω_dr^{d−1}sup|R^sμ|. ∎
(This is the easy half, with an explicit constant, of the two-sided flux estimate [EN18, Lemma 2.2].)

**Theorem 7.3 (equivalence; 0 < s < d−1).** MP(d,s) holds if and only if there is C′ < ∞ with θ_μ ≤ C′ sup_{supp μ}|R^sμ| for all
μ ∈ 𝒜_d. Quantitatively:
- C′ ≤ d2^{s+1}(d−s−1)^{−1}C*(d,s), by Lemma 7.2;
- conversely C*(d,s) ≤ 1 + C₁C′, by Thm 7.1.
**R5: VALID.**

## 8. R6: s = 1 and Menger curvature

**Lemma 8.1.** For K(z) = z/|z|² and pairwise distinct x₁, x₂, x₃ ∈ ℝ^d (d ≥ 2),
  Σ_{σ∈S₃} K(x_{σ1}−x_{σ2})·K(x_{σ1}−x_{σ3}) = c(x₁,x₂,x₃)² := (circumradius)^{−2}   (0 if the points are collinear).

*Proof.* The three points span a plane. Let the sides be a = |x₂−x₃|, b = |x₁−x₃|, c = |x₁−x₂|, with angles α_i and area Δ. Then
K(x₁−x₂)·K(x₁−x₃) = cosα₁/(bc), and each vertex term occurs twice in the S₃-sum. Using the law of cosines and Heron's formula
(16Δ² = 2a²b²+2b²c²+2c²a²−a⁴−b⁴−c⁴), the sum is
2(a cosα₁ + b cosα₂ + c cosα₃)/(abc) = [2a²b²+2b²c²+2c²a²−a⁴−b⁴−c⁴]/(abc)² = 16Δ²/(abc)² = c(x₁,x₂,x₃)²,
since the circumradius is abc/(4Δ). ∎

**Theorem 8.2.** For d ≥ 2 and μ ∈ 𝒜_d, ∫|R^1μ|²dμ = c²(μ)/6, where c²(μ) = ∭c(x,y,z)²dμ(x)dμ(y)dμ(z), and both sides are finite.

*Proof.* ∫|R^1μ|²dμ = ∭K(y−x)·K(z−x)dμ(y)dμ(z)dμ(x), and K(y−x)·K(z−x) = K(x−y)·K(x−z). This is absolutely convergent:
∫(∫|x−y|^{−1}dμ(y))²dμ(x) < ∞, since the potential is bounded (bounded density, d ≥ 2). The set where two variables coincide is
μ³-null. Average over the 6 relabelings of (x,y,z), each of which leaves μ³ invariant (Fubini), and apply Lemma 8.1. ∎

**R6: VALID. Known? Yes; classical.**
- The permutation identity is due to Melnikov: M. S. Melnikov, *Analytic capacity: discrete approach and curvature of measure*,
  Sb. Math. 186 (1995), no. 6, 827–846.
- The L² identity ‖C_εμ‖²_{L²(μ)} = c_ε²(μ)/6 + O(μ(ℂ)) for measures with linear growth is due to M. S. Melnikov and J. Verdera,
  *A geometric proof of the L² boundedness of the Cauchy integral on Lipschitz graphs*, Int. Math. Res. Not. 1995, no. 7, 325–331.
  Its formal (untruncated) version, with the sketch "permute x, y, z and use Melnikov's identity", is reproduced e.g. in X. Tolsa's
  survey *Painlevé's problem, analytic capacity and curvature of measures* (ECM proceedings), Prop. 2.
- The kernel x/|x|² in ℝ^d is the conjugate Cauchy kernel on each plane through three points, so the identity passes verbatim to ℝ^d.
  This is folklore in the rectifiability literature; see also H. Pajot, LNM 1799 (2002), and Mateu–Prat–Verdera on the scalar kernels
  x_i/|x|² in ℝ^n, who use the same symmetrisation.
- For μ ∈ 𝒜_d no truncation is needed: the integrals converge absolutely, so the untruncated identity is exact.
The only point to check is that absolute convergence, done above. The NOTE (§3 item 9) also records it as known.

---

## 9. Numerics (evidence only; `code_blind/`, single-threaded, standard numpy/scipy quadrature)

**Table A** (`J_profile.py`). It computes J(φ) := ∫P_1(u)|cosφ·e₁ + sinφ·u|du, the duality functional of Cor. 1.3, which by rotation
invariance depends on one angle only. It maximises J over 25 values of φ ∈ [0,π/2]: 19 equispaced points plus
π/2 − {0.2, 0.1, 0.05, 0.02, 0.01, 0.005}. φ = π/2 is a critical point by the symmetry u ↦ −u.

| (m,s) | ρ_m(s) (closed form) | J(π/2) | J(0) | argmax φ |
|---|---|---|---|---|
| (1,0.3) | 1.291263 | 1.291263 | 1 | π/2 |
| (1,0.7) | 2.534247 | 2.534247 | 1 | π/2 |
| (1,0.95) | 13.168334 | 13.168334 | 1 | π/2 |
| (2,0.5) | 1.198140 | 1.198140 | 1 | π/2 |
| (2,1.0) | 1.570796 = π/2 | 1.570796 | 1 | π/2 |
| (2,1.3) | 2.028312 | 2.028312 | 1 | π/2 |
| (2,1.6) | 3.134327 | 3.134327 | 1 | π/2 |
| (2,1.9) | 10.676725 | 10.676725 | 1 | π/2 |
| (3,1.0) | 1.273240 = 4/π | 1.273240 | 1 | π/2 |
| (3,2.0) | 2 | 2.000000 | 1 | π/2 |
| (3,2.5) | 3.338507 | 3.338507 | 1 | π/2 |
| (3,2.9) | 13.594028 | 13.594028 | 1 | π/2 |
| (5,4.0) | 8/3 | 2.666667 | 1 | π/2 |
| (5,4.7) | 6.757993 | 6.757993 | 1 | π/2 |

This confirms ∫P_1|u| = ρ_m(s) (moment formula (0.1)) and ∫P_1 = 1. It also confirms Θ_m(s) = ρ_m(s); for s ≥ 1, m ≥ 2 that is proved
in Thm 1.4.

**Kernel identities** (`check_identities.py`). (I1) and (I2) of Prop. 1.1 were checked by direct 2-D (m = 2) and 1-D (m = 1)
quadrature at (m,s) ∈ {(2,1.5),(2,1.0),(2,1.9),(2,0.6),(1,0.3),(1,0.7),(1,0.95)} and several (w,t). All agree with the closed forms
to ≥ 8 digits. The triangle identity of Lemma 8.1 was checked on 2000 random triples in ℝ⁵: maximal relative error 1.45·10⁻¹⁴.

**Brute-force planar test, m = 2, d = 3** (`planar_bruteforce.py`). The density is f = Σ a_i(1−|y−c_i|²/r_i²)²_+, with three
bumps of very different weights and radii (a, c, r) = (1,(0,0),1), (2.5,(2.6,0.4),0.35), (0.7,(−0.5,1.9),0.6). The script uses graded
Gauss–Legendre quadrature in polar coordinates about the field point. It takes the in-plane maximum on a 41×35 grid and the off-plane
maximum by Nelder–Mead from 7 starts; the in-plane values were validated against the t → 0 limit of the off-plane routine.

| s | max_supp\|F\| | max off supp in the plane | max_{t>0}\|R\| (at (x′,t)) | ratio | ρ_2(s) |
|---|---|---|---|---|---|
| 1.0 | 1.51388 | 1.23518 | 1.56829 at (2.827,0.411,0.005) | 1.036 | 1.571 |
| 1.5 | 2.96184 | 1.76821 | 3.29740 at (2.683,0.405,0.042) | 1.113 | 2.622 |
| 1.8 | 5.19579 | 2.43278 | 7.18707 at (2.613,0.401,0.020) | 1.383 | 5.662 |

This is consistent with Prop. 2.1 (the in-plane maximum sits on the support) and with Thm 3.1. The ratios of generic densities stay far
below ρ_2(s). Only the near-homogeneous profiles of Lemma 3.3 approach the sharp constant. Caveat: a coarse grid can underestimate
max_supp|F| near the edge of the small bump. This only weakens the test, not the theorem.

**Exact sharpness curve, m = 2, s = 1** (`sharpness_s1_and_r4.py`, part 1). For f_ε = |y|^{−1}g(ε log|y|), Newton's theorem in the plane
gives F_ε(y) = −(μ_ε(B_{|y|})/|y|)ŷ exactly, and N_ε(0,t) = −2πt∫_0^∞g(ε log r)(r²+t²)^{−1}dr. Q(ε) is the on-axis lower bound
max_t|N_ε(0,t)|/max|F_ε| for the ratio.

| ε | 1 | 0.5 | 0.25 | 0.1 | 0.05 | 0.02 |
|---|---|---|---|---|---|---|
| max\|F_ε\| (→ c_F = 2π = 6.2832) | 3.2052 | 4.3257 | 5.2088 | 5.8477 | 6.0654 | 6.1961 |
| max_t\|N_ε(0,t)\| (→ N₀ = π² = 9.8696) | 2.9158 | 4.9630 | 7.0496 | 8.7186 | 9.2941 | 9.6394 |
| Q(ε) (→ ρ_2(1) = π/2 = 1.5708) | 0.9097 | 1.1473 | 1.3534 | 1.4910 | 1.5323 | 1.5557 |

The ratio increases to π/2 from below, at rate O(ε), and never exceeds it, matching Thm 3.1 and Thm 3.4. This also checks the constants
N₀ = π^{(m+1)/2}Γ(s/2)/(Γ(m/2)Γ((s+1)/2)) = π² and c_F = N₀/ρ_m(s) = 2π at (m,s) = (2,1).

**R4 on the unit sphere** (`sharpness_s1_and_r4.py`, part 2). Take f = (1−(θ/0.5)²)²_+, a cap of angular radius 0.5, with M = 0.259086.
- The normal component of R^1μ is −0.129543 inside the support (θ = 0.3) and −0.129542 far outside it (θ = 2.0); −M/2 = −0.129543.
- max_supp|R| = 0.649234 and max_{S∖supp}|R| = 0.516707.
- Over a 50×61 grid of the meridian half-plane, max_{ℝ³∖S}|R| = 0.682089, at r = 1.113, θ = 0.052, just outside the sphere above the cap.
  The ratio is 1.051, far below 19.2.

## 10. Precisions, flags, and conventions

1. **No claim is false as written.** All of R1–R6 are proved above. Sign convention throughout: R^sμ(x) = ∫K_s(y−x)dμ(y) points towards
   the mass. In R4 "normal component = −μ(ℝ³)/(2·radius)" is correct for the **outward** normal; it is +μ(ℝ³)/(2a) for the inward one.
2. **R1.**
   - The upper bound holds for real-valued f of any sign (Thm 3.1), and for 2 ≤ m < d, m−1 ≤ s < m in every dimension d.
   - It is strict for each fixed μ: the constant is approached (Thm 3.4) but never attained.
   - The planar constant is independent of d ≥ m+1, because the extremal configuration lives in ℝ^{m+1} and d−m−1 directions are inert
     (Thm 1.2 only uses dist(x,L)).
   - "In ℝ³ the planar constant is exactly ρ_2(s), s ∈ [1,2)" refers to measures on 2-planes (m = 2). For a line (m = 1) and s ≥ 1, the
     field of f dH¹ is discontinuous (s = 1) or unbounded (s > 1) at the support, since the normal component above a point y₀ is of
     order f(y₀)t^{1−s}. So such measures are outside the planar class.
3. **R2 and R3.**
   - Both hold for every 1 ≤ m ≤ d−1 and every 0 < s < m (Thms 4.1, 5.1); the restriction s ≥ 1 in R2(a) is not needed.
   - The extremal planar measures are not in 𝒜_d. The passage to 𝒜_d is Lemma 0.2 (mollification ν∗φ_δ, which is a continuous compactly
     supported density), with continuity of the fields from Lemma 0.1 (β = m > s).
   - The truncated profile f_ε is in C_c(ℝ^m) because g(ε log|y|) vanishes for |y| ≤ e^{−1/ε} and |y| ≥ e^{1/ε}.
   - "C*(d,s) → ∞" is meant in [1,∞]: C*(d,s) ≥ ρ_m(s) → ∞. Every admissible constant for 0 < s < 1, in particular the Eiderman–Nazarov
     constant, is ≥ ρ_1(s) ~ 2/(π(1−s)).
   - In R3 the general inequality is C* ≥ (1+ρ²)^{1/2}. The example is the uniform m-sphere plus λ·(rescaled profile) at the pole,
     λ = ρA/c_F. C*(3,1) ≥ (1+π²/4)^{1/2} = 1.8620957…
4. **Gamma identities used.**
   - ∫P_1|u|^γ = Γ((m+γ)/2)Γ(ν−γ/2)/(Γ(m/2)Γ(ν)) with ν = (m+1−s)/2, so ∫P_1|u| = ρ_m(s) and ∫P_1|u|^{−1} = ρ_m(s)(m−s)/(m−1).
   - ρ_2(1) = π/2, ρ_3(2) = 2, ρ_3(1) = 4/π, ρ_1(s) = Γ((1−s)/2)/(√πΓ(1−s/2)) = tan(πs/2)Γ(s/2)/(√πΓ((1+s)/2)).
   - N₀ = π^{(m+1)/2}Γ(s/2)/(Γ(m/2)Γ((s+1)/2)) and c_F = N₀/ρ_m(s); for m = 1, c_F = π cot(πs/2).
5. **R4.**
   - The constant 2121 is far from sharp: C ≤ 19.2 (§6 (iv)); numerically the ratio is about 1.05 for a cap.
   - Parts (i) and (ii) hold for signed f. Positivity enters only through the density bound (iii).
   - Note that μ = f dσ is not in 𝒜_3. R4 is a statement about surface measures, and fields are continuous by Lemma 0.1 with β = 2.
6. **R5.**
   - (V3) holds for every 0 < s < d, with coefficient exactly 1 in front of sup_supp|R^sμ| and an explicit C₁(d,s) (Thm 7.1).
   - The hypothesis s < d−1 is used only for "MP ⇒ density bound" (Lemma 7.2, via div R^sμ = −(d−s−1)∫|x−y|^{−s−1}dμ).
7. **R6.**
   - The identity is classical: Melnikov 1995; Melnikov–Verdera 1995 in truncated form.
   - For μ ∈ 𝒜_d the untruncated version is exact because ∭|K(x−y)||K(x−z)|dμ³ < ∞ (bounded potential, d ≥ 2).
   - It holds in every ℝ^d since three points span a plane.
8. **Not done at level 1 (by design):** a line-by-line comparison with the constructor's write-up, which is forbidden reading for this
   role. The coordinator should compare in particular the following against the claimed proofs:
   - the Θ = ρ step (concavity plus E|Y|^{−1} ≤ E|Y|);
   - the in-plane maximum principle for s ∈ (m−1,m) (positive-maximum argument with t^{2ν} versus t² asymptotics);
   - the R4 constant.
