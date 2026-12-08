# Blind reconstruction B1 — reflectionless-growth (claims J1–J3)

Role: blind reconstructor, **level 1** (statements only). Date: 2026-12-08.

Blindness record. Read: `targets/ROLES.md`, `NOTE.md` §§1–4, `constructor_A.md`,
`paper/reflectionless-growth/main.tex` (for the virial identity (7.1) and the facts
(M1)–(M3)). Not opened: `constructor_B.md`, `audit_hostile_B.md`, `blind_reconstruction_B2.md`,
`code_B/`, `code_hostileB/`, `code_blindB2/`, and PROGRESS/STATE/REPORT/problems.yaml.
The proofs below are my own; I have **not** compared them with a written proof of J1–J3,
since the only one that exists is in a file I may not open.

## 0. Verdicts

| claim | verdict | remark |
|---|---|---|
| J1 (cut lemma, 0<s<2) | **VALID** | complete proof in §2; explicit A_s; the bound even holds on all of ℝ; it fails for s ≥ 2 |
| J2 (Light Annulus Lemma, 1<s<2) | **VALID** | complete proof in §3, from (V) + J1; η₀, c₁, C_* explicit, depend only on s (not on Λ, d) |
| J3 (growth for all R ≥ ρ₀, 1<s<2) | **VALID** | complete proof in §4, from J2, (M2) and F(t) ≤ Λt^s only; a₁, λ explicit (a₁ is tiny) |

Nothing in the statements had to change. Minor remarks (none affects the statements): in J2,
λ ≥ 8 would suffice; in J3, µ(ℝ^d) = ∞ (needed for the stopping radii to be finite) follows
from J2 itself, so [JN2, Prop. 10.2] is not needed.

## 1. Conventions and the facts used

µ is a Λ-nice measure (µ(B(x,r)) ≤ Λr^s), K(x) = x|x|^{−s−1}, r_z = |z−p|,
F(t) := µ(B̄(p,t)) (non-decreasing, right-continuous, F(t) ≤ Λt^s), D(p,t) = F(t)/t^s,
S(p,t) = sup_{τ≥t} D(p,τ) ≤ Λ, I(p,t) := ∫_{r_x ≥ t} r_x^{−s−1}dµ, I_>(p,t) := ∫_{r_x > t} r_x^{−s−1}dµ ≤ I(p,t).
A Λ-nice µ has no atoms, so µ⊗µ(diagonal) = 0.

Facts quoted from the verified first pass (paper §2, constructor A §1):

* (M1) ∫_{B̄(x,r)} |x−y|^{1−s} dµ(y) ≤ sΛr (s > 1). Used only qualitatively (absolute convergence).
* (M2) I(p,t) ≤ (s+1)S(p,t)/t ≤ (s+1)Λ/t.
* (M3) If y, m ∈ B̄(p,r) and |x−p| ≥ 2r, then |K(x−y) − K(x−m)| ≤ s2^{s+1}|x−p|^{−s−1}|y−m| (s ≥ 1).
* (V) Radial virial identity (paper (7.1); allowed by the task). Let µ be Λ-nice and reflectionless
  for R^s, ψ ∈ Lip_0, 0 ≤ ψ ≤ 1, supp ψ ⊂ B(p,R₀), ∫ψdµ > 0, m := ∫xψdµ/∫ψdµ, Ω := B̄(p,R_Ω),
  R_Ω > R₀. Then, with both integrals on the left absolutely convergent,

      Main + Cross = RHS,
      Main  := ¼∬_{Ω²} |x−y|^{1−s}(ψ(x)+ψ(y)) dµ(x)dµ(y),
      Cross := ¼∬_{Ω²} |x−y|^{−s−1}(|x−m|²−|y−m|²)(ψ(x)−ψ(y)) dµ(x)dµ(y),
      RHS   := ∫_{ℝ^d∖Ω} R((·−m)ψµ)(x) dµ(x),   R((·−m)ψµ)(x) := ∫ K(x−y)·(y−m)ψ(y) dµ(y).

  (I re-derived (V) from the splitting formula, paper Lemma 3.1, with f = (y−m)_kψ(y), summing the
  k-th components, and the algebraic identity
  (a−b)·(ψ_x a − ψ_y b) = ½|a−b|²(ψ_x+ψ_y) + ½(|a|²−|b|²)(ψ_x−ψ_y), a = x−m, b = y−m;
  the expansion checks term by term. This is only a consistency check; (V) is used as given.)

## 2. J1 — the cut lemma [VALID]

**Statement.** Let 0 < s < 2. There is A_s < ∞ such that for every finite positive Borel measure ν
on ℝ^d, m := ν(ℝ^d), every p ∈ ℝ^d and every L > 0,

  |{t ∈ ℝ : Y_ν(t) > A_s m² L^{−s}}| ≤ L/2,   Y_ν(t) := ∬ 1{r_x ≤ t < r_y} |x−y|^{−s} dν(x)dν(y).

In particular this holds for {t ∈ [T₁,T₂] : …} with L = T₂ − T₁, which is J1. One can take

  A_s := 4C_s²,   C_s := 2^{(s+1)/2} (1 − 2^{−(2−s)/2})^{−1/2} (1 − 2^{−(2−s)/4})^{−1}.

(For s = 1.5: C_s ≈ 71.8, A_s ≈ 2.07·10⁴; A_s → ∞ as s → 2. Values in `code_blindB1/constants.py`.)

**Measurability.** The function (x,y,t) ↦ 1{r_x ≤ t < r_y}|x−y|^{−s} is Borel and non-negative on
ℝ^d×ℝ^d×ℝ (if r_x ≤ t < r_y then x ≠ y, so it is finite wherever it is non-zero). By Tonelli,
t ↦ Y_ν(t) ∈ [0,∞] is Borel. The same applies to n_k(t) below.

**Proof.** If m = 0 then Y_ν ≡ 0; assume m > 0. If r_x ≤ t < r_y then, by the triangle inequality,

  0 < r_y − r_x ≤ |x−y|.                                                          (2.1)

Put δ_k := 2^{−k}L (k = 0,1,2,…) and split the pairs counted in Y_ν(t) according to |x−y|:
Π_∞ := {|x−y| > L}, Π_k := {δ_{k+1} < |x−y| ≤ δ_k}. Since |x−y| > 0, these sets cover all
counted pairs, so Y_ν(t) = Y_∞(t) + Σ_{k≥0} Y_k(t) with the obvious notation.

* On Π_∞, |x−y|^{−s} < L^{−s}, and x ∈ {r ≤ t}, y ∈ {r > t}; hence
  Y_∞(t) ≤ L^{−s} ν(r ≤ t) ν(r > t) ≤ L^{−s} m²/4.
* On Π_k, |x−y|^{−s} < δ_{k+1}^{−s} = 2^s δ_k^{−s}, and by (2.1) r_y − r_x ≤ δ_k, so
  t − δ_k < r_x ≤ t < r_y ≤ t + δ_k. The sets A⁻ := {t−δ_k ≤ r ≤ t}, A⁺ := {t < r ≤ t+δ_k} are disjoint
  subsets of {|r − t| ≤ δ_k}; writing n_k(t) := ν({x : |r_x − t| ≤ δ_k}),
  Y_k(t) ≤ 2^s δ_k^{−s} ν(A⁻)ν(A⁺) ≤ 2^{s−2} δ_k^{−s} n_k(t)².

Hence

  Y_ν(t) ≤ m²L^{−s}/4 + 2^{s−2} Σ_{k≥0} δ_k^{−s} n_k(t)².                       (2.2)

Let ε := (2−s)/2 ∈ (0,1), w_k := (1−2^{−ε})2^{−εk} (so Σ_k w_k = 1), and A ≥ 1/2. If
Y_ν(t) > A m² L^{−s}, then by (2.2) Σ_k 2^{s−2}δ_k^{−s}n_k(t)² > (A − ¼)m²L^{−s} ≥ Σ_k w_k (A/2) m² L^{−s},
so there is k with 2^{s−2}δ_k^{−s}n_k(t)² > w_k(A/2)m²L^{−s}, i.e. (using δ_k/L = 2^{−k})

  n_k(t) > β_k m,   β_k := (2^{1−s} w_k A)^{1/2} 2^{−ks/2}.

Let E_k := {t ∈ ℝ : n_k(t) > β_k m}. By Tonelli, ∫_ℝ n_k(t)dt = ∫∫ 1{|r_x − t| ≤ δ_k} dt dν(x) = 2δ_k m,
so by Chebyshev |E_k| ≤ 2δ_k/β_k. Therefore

  |{t : Y_ν(t) > Am²L^{−s}}| ≤ Σ_k 2δ_k/β_k
     = 2L (2^{1−s}A)^{−1/2} (1−2^{−ε})^{−1/2} Σ_k 2^{−k(1 − s/2 − ε/2)}
     = C_s A^{−1/2} L,

because 1 − s/2 − ε/2 = (2−s)/4 > 0 and Σ_k 2^{−k(2−s)/4} = (1−2^{−(2−s)/4})^{−1}. With A = A_s = 4C_s²
(≥ 1/2) the right side is L/2. ∎

**Remarks.** (a) No density, niceness or atomlessness of ν is used; atoms are harmless because pairs
on the same sphere {r = const} are never counted.
(b) The bound is global in t; the interval [T₁,T₂] only fixes the scale L.
(c) s < 2 is necessary. If s ≥ 2 and ν is length measure on a radial segment {p + ue : 0 ≤ u ≤ L}, then
Y_ν(t) = ∫_0^t∫_t^L (v−u)^{−s} dv du = ∞ for every t ∈ (0,L), because ∫_0^t (t−u)^{1−s}du = ∞.
(d) Weighting trick used in §3. Let ν₁, ν₂ be finite positive measures, β ≥ 1, ν := ν₁ + βν₂, and
suppose that for some t, ν₁({r > t}) = 0. Then every pair counted in Y_{ν₁+ν₂}(t) has its outer point
y distributed by ν₂, so Y_{ν₁+ν₂}(t) = ∬ 1{r_x ≤ t < r_y}|x−y|^{−s} d(ν₁+ν₂)(x) dν₂(y) ≤ β^{−1} Y_ν(t).
Applied with ν(ℝ^d) controlled, this turns J1 into a bilinear bound. This is how the lightness of the
annulus enters J2 (§3, Step 1).

## 3. J2 — Light Annulus Lemma [VALID]

**Statement (with explicit constants).** Let 1 < s < 2 and put

  η₀ := 2^{−s−1}/(18A_s + 1),   c₁ := 2^{−2s−5}/s,   C_* := 2(s+1)/c₁ = s(s+1)2^{2s+6},

with A_s from §2. Let µ be Λ-nice and reflectionless for R^s on ℝ^d, p ∈ ℝ^d, ρ > 0, λ ≥ 16,
M := µ(B̄(p,ρ)) > 0 and m_A := µ(B̄(p,λρ/2) ∖ B̄(p,ρ)) ≤ η₀M. Then

  I_>(p,λρ/2) ≥ c₁ D(p,ρ)/ρ   and   D(p,ρ) ≤ (C_*/λ) S(p,λρ/2).

(At s = 1.5: η₀ ≈ 4.8·10⁻⁷, c₁ ≈ 2.6·10⁻³, C_* ≈ 1.9·10³.)

**Proof.** Put R_Ω := λρ/2 ≥ 8ρ, Ω := B̄(p,R_Ω), A := Ω ∖ B̄(p,ρ). Then µ(A) = m_A ≤ η₀M ≤ M and
µ(Ω) = M + m_A ≤ 2M.

*Step 1 (good radii).* Let Y_Ω(t) := ∬_{Ω×Ω} 1{r_x ≤ t < r_y}|x−y|^{−s} dµ(x)dµ(y) and

  G := {t ∈ [ρ,2ρ] : Y_Ω(t) ≤ 4A_s M m_A ρ^{−s}}   (a Borel set).

Claim: |G| ≥ ρ/2. For t ≥ ρ, the outer point y of every pair counted in Y_Ω(t) satisfies
r_y > t ≥ ρ and y ∈ Ω, i.e. y ∈ A. If m_A = 0 this gives Y_Ω(t) = 0 for t ≥ ρ, so G = [ρ,2ρ].
If m_A > 0, let β := M/m_A ≥ 1 and ν := µ|_{B̄(p,ρ)} + βµ|_A, a finite measure with ν(ℝ^d) = 2M and
ν ≥ µ|_Ω. For t ≥ ρ,

  Y_Ω(t) = ∬ 1{r_x ≤ t < r_y}|x−y|^{−s} dµ|_Ω(x) dµ|_A(y) ≤ β^{−1} ∬ 1{r_x ≤ t < r_y}|x−y|^{−s} dν(x) dν(y) = β^{−1}Y_ν(t).

By J1 (§2) for ν, with L = ρ, the set of t ∈ [ρ,2ρ] with Y_ν(t) > A_s(2M)²ρ^{−s} has measure ≤ ρ/2.
Outside it, Y_Ω(t) ≤ (m_A/M)·4A_sM²ρ^{−s} = 4A_sMm_Aρ^{−s}. Hence |G| ≥ ρ/2.

*Step 2 (a cut-off adapted to G).* Let φ(u) := |G ∩ [u,∞)| / |G| for u ∈ ℝ, and ψ(x) := φ(r_x).
Then φ is non-increasing and (1/|G|)-Lipschitz, with 1/|G| ≤ 2/ρ. Also φ = 1 on (−∞,ρ] and φ = 0 on
[2ρ,∞), since G ⊂ [ρ,2ρ]. Hence ψ ∈ Lip_0, 0 ≤ ψ ≤ 1, ψ = 1 on B̄(p,ρ) and ψ = 0 off B(p,2ρ), so
supp ψ ⊂ B̄(p,2ρ) ⊂ B(p,3ρ), and ∫ψdµ ≥ M > 0. The barycentre m := ∫xψdµ/∫ψdµ satisfies
|m − p| ≤ ∫|x−p|ψdµ/∫ψdµ ≤ 2ρ. The key formula is

  r_x < r_y  ⇒  ψ(x) − ψ(y) = |G|^{−1} ∫ 1_G(t) 1{r_x ≤ t < r_y} dt ≥ 0.                (3.1)

(So ψ is constant across every radial interval that misses G. In particular a light but locally
dense piece of the annulus whose radial range misses G does not see the cut at all.)

*Step 3 (identity).* Apply (V) with R₀ := 3ρ < 8ρ ≤ R_Ω. Since ψ = 1 on B̄(p,ρ), the integrand of Main
is non-negative, |x−y| ≤ 2ρ on B̄(p,ρ)², s > 1, and µ⊗µ(diagonal) = 0,

  Main ≥ ¼ ∬_{B̄(p,ρ)²} 2|x−y|^{1−s} dµdµ ≥ ½(2ρ)^{1−s}M² = 2^{−s}ρ^{1−s}M².                  (3.2)

*Step 4 (cross term).* The integrand h(x,y) of Cross is symmetric in (x,y) (both factors change sign)
and vanishes when r_x = r_y (then ψ(x) = ψ(y)). Hence Cross = ½∬_{Ω², r_x<r_y} h. For r_x < r_y,
||x−m|² − |y−m|²| = |(x−y)·(x+y−2m)| ≤ |x−y||x+y−2m|, and ψ(x) − ψ(y) ≥ 0 is given by (3.1). By Tonelli,

  |Cross| ≤ ½ ∬_{Ω²} 1{r_x<r_y} |x−y|^{−s}|x+y−2m| (ψ(x)−ψ(y)) dµdµ = (1/(2|G|)) ∫_G Z(t) dt ≤ ½ sup_{t∈G} Z(t),
  Z(t) := ∬_{Ω²} 1{r_x ≤ t < r_y} |x−y|^{−s}|x+y−2m| dµ(x)dµ(y).

Fix t ∈ G ⊂ [ρ,2ρ] and a counted pair. Then r_x ≤ t ≤ 2ρ, so |x−m| ≤ r_x + |p−m| ≤ 4ρ,
|y−m| ≤ |x−y| + 4ρ and |x+y−2m| ≤ |x−y| + 8ρ. Therefore |x−y|^{−s}|x+y−2m| ≤ |x−y|^{1−s} + 8ρ|x−y|^{−s},
and |x−y|^{1−s} ≤ ρ|x−y|^{−s} if |x−y| ≤ ρ, while |x−y|^{1−s} ≤ ρ^{1−s} if |x−y| > ρ. So

  |x−y|^{−s}|x+y−2m| ≤ 9ρ|x−y|^{−s} + ρ^{1−s}.

Counted pairs have x ∈ Ω and y ∈ A (Step 1), hence, for t ∈ G,

  Z(t) ≤ 9ρ Y_Ω(t) + ρ^{1−s} µ(Ω)µ(A) ≤ 36A_s ρ^{1−s} M m_A + 2ρ^{1−s} M m_A,
  |Cross| ≤ (18A_s + 1) ρ^{1−s} M m_A ≤ (18A_s+1) η₀ ρ^{1−s} M² = 2^{−s−1} ρ^{1−s} M².           (3.3)

*Step 5 (far field).* Let x ∉ Ω, so |x−p| > R_Ω ≥ 8ρ ≥ 2·(2ρ). Because ∫(y−m)ψ(y)dµ(y) = 0,

  R((·−m)ψµ)(x) = ∫ [K(x−y) − K(x−m)]·(y−m) ψ(y) dµ(y),

and (M3) with r = 2ρ (y ∈ supp ψ ⊂ B̄(p,2ρ), m ∈ B̄(p,2ρ)) gives
|R((·−m)ψµ)(x)| ≤ s2^{s+1}|x−p|^{−s−1} ∫|y−m|²ψdµ. Since m is the ψµ-barycentre,
∫|y−m|²ψdµ = ∫|y−p|²ψdµ − |m−p|²∫ψdµ ≤ 4ρ² µ(B̄(p,2ρ)) ≤ 4ρ²µ(Ω) ≤ 8ρ²M (B̄(p,2ρ) ⊂ Ω). Hence

  |RHS| ≤ s2^{s+4} ρ² M I_>(p, λρ/2).                                                       (3.4)

*Step 6 (conclusion).* By (V), (3.2), (3.3), (3.4):
2^{−s−1}ρ^{1−s}M² ≤ Main − |Cross| ≤ RHS ≤ s2^{s+4}ρ²M I_>(p,λρ/2), i.e.

  I_>(p,λρ/2) ≥ 2^{−2s−5}s^{−1} M ρ^{−s−1} = c₁ D(p,ρ)/ρ.

Finally, by (M2), I_>(p,λρ/2) ≤ I(p,λρ/2) ≤ (s+1)S(p,λρ/2)/(λρ/2), so
c₁D(p,ρ)/ρ ≤ 2(s+1)S(p,λρ/2)/(λρ), i.e. D(p,ρ) ≤ (C_*/λ) S(p,λρ/2). ∎

**Remarks on J2.**
(a) Where each hypothesis enters. s < 2: only through J1 (A_s < ∞). s > 1: in (3.2), and in (M1) and
(M3). Λ-niceness: only qualitatively (validity of (V), absolute convergence, (M2)), so η₀, c₁ and C_*
do not depend on Λ. Reflectionless: only through (V). No condition relating s and d is used
(s < d−1 is not needed). λ ≥ 8 would suffice: Step 3 needs R_Ω > 3ρ, and Step 5 needs |x−p| ≥ 4ρ.
(b) Comparison with constructor A, Prop. 7.1 and Cor. 7.2–7.3 (same identity). There the cut-off was the
fixed linear ψ, and |ψ(x)−ψ(y)| ≤ |x−y|/ρ was used for all pairs. The resulting cross energy X contains
the local self-energy of light but locally dense pieces of the annulus, which forced the threshold
≍ D/Λ (A §10). Here ψ is flat on the radial ranges that G avoids, and J1 guarantees that half of
[ρ,2ρ] is good, whatever the structure of the annulus. Averaging Z over all of [ρ,2ρ] (A's linear ψ)
would not work: a single piece of diameter ε and mass Λε^s = m_A makes the average of Y_Ω about
m_AΛε/ρ, which exceeds the threshold Mm_Aρ^{−s} by the factor ≈ η₀^{1/s}(Λ/D)^{1−1/s}. The piece
spoils only a set of radii of measure ≈ 2ε.
(c) s < 2 is used in a way that matters. If the annulus mass is spread over many pieces, so that a
typical radius t is straddled by about one piece of diameter ε, the ratio of Y_Ω(t) to the threshold
is about η₀^{1/(s−1)}(D/Λ)^{(2−s)/(s−1)} ≤ η₀^{1/(s−1)}, which is small only because s ≤ 2.
This heuristic agrees with J1; it is not used in the proof.

## 4. J3 — growth for all large R [VALID]

**Statement (with explicit constants).** Let 1 < s < 2, η₀ and c₁ as in J2, and

  q := 1 + η₀,   K := 1 + 8^{s+1} + q/c₁,   a₁ := log q / log K,   C₂ := (s+1)q/η₀,   λ := C₂K.

Let µ ≠ 0 be Λ-nice and reflectionless for R^s, p ∈ ℝ^d, ρ₀ > 0 with M₀ := F(ρ₀) = µ(B̄(p,ρ₀)) > 0,
D₀ := D(p,ρ₀). Then for every R ≥ ρ₀,

  µ(B̄(p,R)) ≥ (D₀/(λΛ))^{a₁} (R/ρ₀)^{a₁} M₀.

(At s = 1.5: a₁ ≈ 7.5·10⁻⁸, λ ≈ 3·10⁹. Only J2 and (M2) are used, together with F(t) ≤ Λt^s.)

**Lemma 4.1 (infinite mass, from J2).** µ(ℝ^d) = ∞.
*Proof.* Suppose F(∞) := µ(ℝ^d) < ∞. Then F(∞) ≥ M₀ > 0, and there is ρ ≥ ρ₀ with F(ρ) ≥ F(∞)/q.
For every λ' ≥ 16, µ(B̄(p,λ'ρ/2)∖B̄(p,ρ)) ≤ F(∞) − F(ρ) ≤ η₀F(ρ), so J2 gives
c₁F(ρ)ρ^{−s−1} ≤ I_>(p,λ'ρ/2) ≤ F(∞)(λ'ρ/2)^{−s−1}. Letting λ' → ∞ contradicts F(ρ) > 0. ∎

**Stopping radii.** Let r₀ := ρ₀ and, for i ≥ 1, r_i := inf{t ≥ ρ₀ : F(t) ≥ q^iM₀}. These are finite
by Lemma 4.1, and:

* (i) ρ₀ = r₀ < r₁ ≤ r₂ ≤ …; F(r_i) ≥ q^iM₀ (F is right-continuous; equality for i = 0); and
  F(t) < q^iM₀ for ρ₀ ≤ t < r_i (i ≥ 1). (r₁ > ρ₀ because F(t) → F(ρ₀) = M₀ < qM₀ as t ↓ ρ₀.)
* (ii) r_i ≥ (q^iM₀/Λ)^{1/s} → ∞, because q^iM₀ ≤ F(r_i) ≤ Λr_i^s.
* (iii) For t ≥ ρ₀ and i ≥ 0: r_i ≤ t ⟺ F(t) ≥ q^iM₀. (⇒ by (i) and monotonicity; ⇐ by the definition
  of r_i, or trivially for i = 0.)
* (iv) For i ≥ 0, µ(B(p,r_{i+1})) = lim_{t↑r_{i+1}} F(t) ≤ q^{i+1}M₀, by (i) (note r_{i+1} > ρ₀).

Put x_i := q^iM₀ r_i^{−s−1} > 0 and P_j := Σ_{i≥j} x_i. Then x₀ = M₀ρ₀^{−s−1} = D₀/ρ₀.

**(v) Cap: P_N ≤ C₂Λ/r_N for every N ≥ 0.** Write r_i^{−s−1} = (s+1)∫_{r_i}^∞ t^{−s−2}dt. By Tonelli,
P_N = (s+1)∫_{r_N}^∞ t^{−s−2} Σ_{i≥N, r_i≤t} q^iM₀ dt. For t ≥ r_N ≥ ρ₀, by (iii) the inner sum is at most
Σ_{i≥0: q^iM₀ ≤ F(t)} q^iM₀ ≤ F(t)Σ_{k≥0}q^{−k} = F(t)q/η₀ ≤ Λt^s q/η₀. Hence
P_N ≤ (s+1)(q/η₀)Λ∫_{r_N}^∞ t^{−2}dt = C₂Λ/r_N. In particular every P_N is finite.

**(vi) Long gaps: if r_{j+1} > 8r_j, then c₁x_j ≤ qP_{j+1}.** Let T ∈ [8r_j, r_{j+1}) and λ' := 2T/r_j ≥ 16.
We have F(r_j) ≥ q^jM₀ > 0, and by (i) F(T) < q^{j+1}M₀ ≤ qF(r_j), so
µ(B̄(p,T)∖B̄(p,r_j)) = F(T) − F(r_j) < η₀F(r_j). J2 with ρ = r_j and λ' gives
I_>(p,T) ≥ c₁F(r_j)r_j^{−s−1} ≥ c₁x_j. As T ↑ r_{j+1}, 1{r_x > T} ↓ 1{r_x ≥ r_{j+1}} pointwise, with
the integrable majorant 1{r_x > 8r_j}r_x^{−s−1} (by (M2)); hence I(p,r_{j+1}) ≥ c₁x_j. By (ii),
{r_x ≥ r_{j+1}} is the disjoint union over i ≥ j+1 of {r_i ≤ r_x < r_{i+1}}. On the i-th piece
r_x^{−s−1} ≤ r_i^{−s−1}, and the piece has mass at most µ(B(p,r_{i+1})) ≤ q^{i+1}M₀ by (iv). (The piece
is empty when r_{i+1} = r_i.) Therefore
I(p,r_{j+1}) ≤ Σ_{i≥j+1} q^{i+1}M₀r_i^{−s−1} = qP_{j+1}.

**(vii) Controlled decay: P_j ≤ K P_{j+1} for every j ≥ 0.** We have P_j = x_j + P_{j+1}. If
r_{j+1} > 8r_j, then x_j ≤ (q/c₁)P_{j+1} by (vi). If r_{j+1} ≤ 8r_j, then
x_{j+1}/x_j = q(r_j/r_{j+1})^{s+1} ≥ 8^{−s−1}, so x_j ≤ 8^{s+1}x_{j+1} ≤ 8^{s+1}P_{j+1}. In both cases
P_j ≤ (1 + 8^{s+1} + q/c₁)P_{j+1} = KP_{j+1}.

**Conclusion.** For N ≥ 0, (vii) and (v) give D₀/ρ₀ = x₀ ≤ P₀ ≤ K^N P_N ≤ K^N C₂Λ/r_N, i.e.

  r_N ≤ C₂ Λ K^N ρ₀ / D₀.                                                               (4.1)

Let R ≥ ρ₀ and n := max{i ≥ 0 : r_i ≤ R}; n exists by (ii) and r₀ = ρ₀ ≤ R. Then R < r_{n+1}, so by (4.1)
K^{n+1} > D₀R/(C₂Λρ₀). Since q = K^{a₁},

  q^n = K^{−a₁}(K^{n+1})^{a₁} > (D₀R/(C₂KΛρ₀))^{a₁} = (D₀R/(λΛρ₀))^{a₁},

and F(R) ≥ F(r_n) ≥ q^nM₀ > (D₀/(λΛ))^{a₁}(R/ρ₀)^{a₁}M₀. ∎

**The two "in particular" statements.**
(a) Take p = 0. Since µ ≠ 0 there is ρ₀ with µ(B̄(0,ρ₀)) > 0. For R > ρ₀,
µ(B(0,R)) = sup_{ρ₀≤t<R} µ(B̄(0,t)) ≥ (D₀/(λΛρ₀))^{a₁}M₀ R^{a₁} =: cR^{a₁}.
(b) If µ(B(0,1)) ≥ 1, take p = 0 and ρ₀ = 1. Then M₀ = D₀ = µ(B̄(0,1)) ≥ 1. For R > 1,
µ(B(0,R)) ≥ sup_{1≤t<R}(λΛ)^{−a₁}t^{a₁} = (λΛ)^{−a₁}R^{a₁}. For R = 1, µ(B(0,1)) ≥ 1 ≥ (λΛ)^{−a₁},
because Λ ≥ µ(B(0,1)) ≥ 1 and λ ≥ 1.

**Remarks on J3.**
(a) Mechanism. P_j is a discrete form of ∫_{r_j}^∞F(t)t^{−s−2}dt, a smoothed far field I(p,r_j). Each
time the mass grows by the factor q, it can drop by at most the factor K: across a long stagnation
because of J2 in its far-field form, and across a short step trivially. The density bound caps it by
C₂Λ/r_N. So the radius at which the mass reaches q^NM₀ is at most (C₂Λ/D₀)K^Nρ₀. This avoids the
objection of constructor A §9.5 to the dichotomy argument (the radius at which the density rises is
not controlled): the far-field inequality is fed into one monotone quantity instead.
(b) J2 is needed with λ arbitrarily large (T up to r_{j+1}) and in the form I_> ≥ c₁D/ρ. The weaker form
D ≤ (C_*/λ)S does not suffice for this argument.
(c) Consistency check: for F(t) = t^a (ρ₀ = M₀ = 1) one gets r_i = q^{i/a} and x_{i+1}/x_i = q^{1−(s+1)/a}.
Condition (vi) then reads c₁ ≲ q·q^{1−(s+1)/a}, so J2 excludes such profiles once a is below about
(s+1)log q/log(1/c₁). This is the same order as a₁ (both are ≍ η₀/log(1/c₁)).
(d) J3 gives the statement (P_a) of NOTE §2 for every s ∈ (1,2), and its uniform version (U), with
a₁ = a₁(s) very small. It says nothing about the exponent s/2 of Question 10.4.
(e) Scope. For d = 3 the range 1 < s < 2 is the whole range (1, d−1) of Question 10.4. For d ≥ 4 and
2 ≤ s < d−1 the argument breaks already at J1, which is false for s ≥ 2 (§2, Remark (c)).

## 5. Numerical evidence (evidence only; no proof uses it)

Scripts and outputs are in `code_blindB1/`.

* `constants.py` → `constants.out`: the explicit constants. For example, at s = 1.5: A_s = 2.07·10⁴,
  η₀ = 4.8·10⁻⁷, c₁ = 2.6·10⁻³, C_* = 1.9·10³, K = 566, a₁ = 7.5·10⁻⁸, λ = 3.0·10⁹.
* `cut_lemma_check.py` → `cut_lemma_check.out` (J1). For atomic measures, Y_ν is a step function in t,
  so the measure of the bad set is computed exactly. Reported quantity:
  A_emp = min{A : |{t ∈ I : Y_ν > Am²L^{−s}}| ≤ L/2}. Test measures: uniform ball; radial segment;
  radial Cantor set of dimension s/2 (the critical case for the dyadic argument); 20 or 200 tiny dense
  clusters in a shell together with an inner ball; two concentric spheres at distance 10⁻². For
  s ∈ {0.5, 1.2, 1.5, 1.8, 1.95}, every A_emp is ≤ 6.4, while the proven A_s is between 5.3·10² and
  2.4·10⁷. A_emp is stable under refinement (segment N = 1000 → 3000; Cantor depth 9 → 11). For s = 2
  and s = 2.2, A_emp for the discretized segment grows without bound under refinement (s = 2:
  5.4 → 8.2 for N = 250 → 4000, i.e. like log N; s = 2.2: 11 → 24, like a power of N). This matches
  §2, Remark (c).
* `cross_term_check.py` → `cross_term_check.out` (J2, Steps 2–4). These inequalities hold for every
  finite measure; the identity (V) itself is not tested. Test measures: inner ball plus a light annulus
  that is diffuse, has 12 dense pieces, has one piece at the inner boundary, or has one very dense piece
  (radius 10⁻⁵) at radius 1.5ρ. Checked: (i) |Cross| ≤ (2|G|)^{−1}∫_G Z for a random G; (ii)
  Z ≤ 9ρY_Ω + ρ^{1−s}µ(Ω)µ(A) on [ρ,2ρ] (largest violation always negative); (iii) for the good set G,
  |Cross| ≤ (18A+1)ρ^{1−s}Mm_A, with A the smallest admissible threshold. All held, for
  s = 1.2, 1.5, 1.8. Illustration of the mechanism with the very dense piece at s = 1.8: the linear
  cut-off of constructor A gives |Cross|/(ρ^{1−s}Mm_A) = 28.1, while the cut-off built from G gives 0.175.
* `j3_cap_check.py` → `j3_cap_check.out` (J3 (v) and the decomposition in (vi)). For 300 random radial
  step functions with F ≤ Λt^s and q ∈ {1.05, 1.3, 2}: max P_Nr_N/(C₂Λ) = 0.939 ≤ 1 (so the cap (v) is
  nearly attained), and max I(p,r_{j+1})/(qP_{j+1}) = 0.458 ≤ 1.

## 6. Issues found and what had to change

No step failed, and none of J1–J3 had to change. Points a hostile reader should check, all addressed
above:

1. J1 is used in J2 through the weighting trick (Step 1), not with ν = µ|_Ω directly. With
   ν = µ|_Ω, J1 would give the threshold ≍ M²ρ^{−s} and no smallness. The weighted measure
   ν = µ|_{B̄(p,ρ)} + (M/m_A)µ|_A gives the bilinear threshold ≍ Mm_Aρ^{−s}. This needs m_A ≤ M, which
   holds because η₀ ≤ 1.
2. The cut-off must be built from a positive-measure set G of good radii (it is (2/ρ)-Lipschitz), and
   one has to use the exact radial formula (3.1) for ψ(x) − ψ(y), not the bound |x−y|/ρ.
3. In J3 the radii r_i must be finite, i.e. µ(ℝ^d) = ∞. Lemma 4.1 derives this from J2. One also needs
   the limit T ↑ r_{j+1} (from I_> to I), justified in (vi) by dominated convergence.
4. Closed and open balls: F is right-continuous; µ(B(p,r)) = lim_{t↑r}F(t) is used in (iv); the
   "in particular" statements for open balls follow by taking the supremum over t < R.
5. The constants are tiny (a₁ ≈ 10⁻⁷ at s = 1.5). They depend only on s, as claimed. Λ enters J3 only
   through D₀/Λ, as stated.

Comparison with the written proof: not performed. Blindness forbids reading `constructor_B.md`. So
the verdicts mean that an independent reconstruction from the statements (level 1) succeeded, using
only the virial identity (V) and (M1)–(M3) of the verified first pass.

