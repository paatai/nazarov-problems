# Paper audit 2 — paper/haar-lp-two-weight

**Status: IN PROGRESS (started 13:43 UTC). Sections are filled in as the audit proceeds.**

Auditor: paper auditor 2 (independent of paper auditor 1). Paper audited: `main.tex` / `main.pdf` as committed at the start of
the audit (md5 recorded in §5).

## 1. Blind checks, items 7–12 of STATUS.md

Procedure: for items 7, 8 and 10, the derivation below was written from the statements in `STATUS.md` (and the
definitions of §1.2 of the paper) **before** reading Remarks 10.1–10.3; the comparison with the paper's text follows each
derivation. For item 9, `constructor_C.md` §§1–3 was read before Remark 8.4. For items 11 and 12 the sources were read first.

### Item 7 (Remark 10.1, whole-line testing) — blind derivation
Whole-line testing: for all J ∈ 𝒟, finite 𝒜, σ: ∫_ℝ |T^𝒜_σ(χ_J w)|^p v ≤ C^ℝ_{A1} w(J), ∫_ℝ |T^𝒜_σ(χ_J v)|^{p′} w ≤ C^ℝ_{A2} v(J).
(1) (E_p) ⇒ whole-line testing with C^ℝ_{A1} ≤ 𝔑^p: take f = χ_J, ‖χ_J‖^p_{L^p(w)} = w(J).
(2) Swapped: the adjoint of T^𝒜_σ(·w): L^p(w) → L^p(v) is T^𝒜_σ(·v): L^{p′}(v) → L^{p′}(w) (T^𝒜_σ is a finite symmetric
    operator, ∫ T^𝒜_σ(fw)·gv = ∫ fw·T^𝒜_σ(gv)), so its norm is 𝔑 and C^ℝ_{A2} ≤ 𝔑^{p′}.
(3) ∫_J ≤ ∫_ℝ, so C_{A1} ≤ C^ℝ_{A1}, C_{A2} ≤ C^ℝ_{A2}.
(4) Theorem 1.1: 𝔑 ≤ C(p)𝒦 ≤ (C(p)/c(p))(C_{A1}^{1/p} + C_{A2}^{1/p′}).
Hence C_{A1}^{1/p}+C_{A2}^{1/p′} ≤ (C^ℝ_{A1})^{1/p}+(C^ℝ_{A2})^{1/p′} ≤ 2𝔑 ≤ (2C(p)/c(p))(C_{A1}^{1/p}+C_{A2}^{1/p′}): the local, the
whole-line and the global constants are all comparable. Nothing beyond Theorem 1.1 is needed. (For untruncated operators the
same holds once they are defined as limits of truncations: by (E_p), for f ∈ L^p(w) the series Σ_I σ_I(fw,h_I)h_I has all
finite partial sums with all signs bounded in L^p(v), hence is unconditionally convergent there (L^p(v) contains no c_0); and
Fatou gives the converse bounds. This is only needed if "whole-line testing" is read with untruncated operators.)

### Item 8 (Remark 10.3) — blind derivation (structure of the upper bound for p > 2)
Writing (fw,h_I) with the w-disbalanced decomposition (Δ_I(fw) = Δ_Iw·E^w_I f + (w-martingale difference of f)) and θ_I
= (θ_I − ½r^v_Iχ_I) + ½r^v_Iχ_I gives four sums: Σ_1 (difference × v-mean-zero part; Burkholder in L^p(v) and the quadratic
A_p constant), Σ_2 (paraproduct with symbol Δ_Iw into v-mean-zero parts; testing (B2) plus the adjoint condition (LT_p) when
p/2 > 1), Σ_3 (difference × ½r^v_Iχ_I; by duality a paraproduct of the swapped problem with symbol Δ_Iv; (B3) with the
embedding for exponents p′ ≤ 2), Σ_4 = Σσ_I ¼r^v_Ir^w_I⟨fw⟩_Iχ_I (dominated by ¼T_0(|f|w); (B4), (B5) through the two-weight
theorem for positive dyadic operators). The bounds of Theorem 1.3 for [w,v]_{p,p} and C_LT use only (B1), (B3), (B5). So for
p > 2, (B2) can enter only through the paraproduct bound for Σ_2 and (B4) only through the bound for Σ_4 — both are applications
of the positive-operator theorem. Growth as p ↓ 2: γ_p² = 2^{2/p}p(p−2)^{−2}(p²/(p−1)+(p+2)(p(p−1))^{1/(p−1)}) → 2·2·(4+4·2)/(p−2)²
= 48/(p−2)², so γ_p ~ √48/(p−2) = 4√3/(p−2), of order (p−2)^{−1}. The remark is correct provided the coefficient of
C_LT^{(p−2)/(2p)} in the upper bound (6.1) does not tend to 0 as p ↓ 2 (checked in the comparison below), and provided it is
phrased as a statement about the constant of the proof only (not about the true dependence on p, which is unknown; at p = 2
itself the bound is finite).

### Item 10 (Remark 10.2, bounded sequences a) — blind derivation
Let 0 < m = inf a ≤ M = sup a < ∞ and T^𝒜_{σa}u = Σ_{I∈𝒜}σ_Ia_I(u,h_I)h_I; let 𝔑^a, C^a_{A1}, C^a_{A2} be the best constants
in (E_p), (A1), (A2) with T^𝒜_σ replaced by T^𝒜_{σa}. For fixed finite 𝒜, f (or J) the map λ ↦ ‖Σ_{I∈𝒜}λ_I(fw,h_I)h_I‖_{L^p(v)}
(or the L^p(χ_Jv) norm) is a convex function of λ ∈ ℝ^𝒜, so its maximum on a box Π_I[−c_I, c_I] is attained at a vertex.
- Upper: (σ_Ia_I)_{I∈𝒜} ∈ [−M,M]^𝒜 = conv{Mε: ε ∈ {±1}^𝒜}, so 𝔑^a ≤ M𝔑, C^a_{A1} ≤ M^pC_{A1}, C^a_{A2} ≤ M^{p′}C_{A2}.
- Lower: (σ_I)_{I∈𝒜} = m^{−1}(σ_Ia_I·(m/a_I))_I with m/a_I ∈ (0,1], so (mσ_I)_I ∈ conv{(ε_Iσ_Ia_I)_I: ε ∈ {±1}^𝒜}, and
  m𝔑 ≤ 𝔑^a, m^pC_{A1} ≤ C^a_{A1}, m^{p′}C_{A2} ≤ C^a_{A2}.
- Hence, by Theorem 1.1 (𝔑 ≤ (C(p)/c(p))(C_{A1}^{1/p}+C_{A2}^{1/p′})):
  𝔑^a ≤ M𝔑 ≤ (M/m)(C(p)/c(p))((C^a_{A1})^{1/p}+(C^a_{A2})^{1/p′}), i.e. the L^p Sawyer-type theorem for {T_0(σa)}_σ with constant
  depending only on p and M/m (the necessity direction is trivial, constant 2). The constants c, C of "c𝔑 ≤ 𝔑^a ≤ C𝔑" are
  inf a and sup a. Nothing is obtained for unbounded a or inf a = 0 (then one side of the comparison is lost).
VALID as stated (pending comparison with the written remark).

## 2. The verified core as written
(pending)

## 3. Wording versus status
(pending)

## 4. Citations and quotations
(pending)

## 5. Build and writing rules
(pending)

## Verdict
(pending)
