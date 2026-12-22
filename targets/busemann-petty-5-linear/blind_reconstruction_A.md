Curated by Paata Ivanisvili

# Blind reconstruction A (level 1): `busemann-petty-5-linear`, problem N112, Propositions 2 and 3

## 1. Verdicts

| Statement | Verdict |
|---|---|
| **Proposition 2** (⟨∇h,∇ρ⟩ ≥ ρ(h−ρ) almost everywhere, for every convex body with 0 in its interior) | **VALID**, complete proof (Section 3), with the case of equality |
| **Proposition 3** (necessary condition for solutions of (1), n ≥ 3) | **VALID**, complete proof (Section 4) |
| Theorem 1 (n ≥ n₀) | **NOT RECONSTRUCTED** (optional in the task; not claimed here) |

Statements file: `blind_statements_A.md`, md5 f88d4260b413b5332c338f81c896e2ac, opened 22 December 2026, 12:04 PT. It contains Theorem 1 and Proposition 3; Proposition 2 is taken from the task message. First version 12:07 PT.
**Level 1.** No hints file and no other file of the target folder was opened. I know the sheets N112 and N113 and the target `volume-product-intersection-body` from earlier tasks; the formulas for ∇h and ∇ρ below are standard and occur there.

## 2. Notation

σ is the normalized measure on S = S^{n−1}, ∇ the gradient on S (tangent vectors of S are vectors of ℝⁿ). h and ρ are Lipschitz functions on S, because 0 is an interior point of K; so they are differentiable at σ-almost every point (Rademacher), and there are constants 0 < r ≤ ρ ≤ h ≤ R.

**Lemma 1.** *Let K ⊂ ℝⁿ be a convex body with 0 in its interior and u ∈ S.*
(a) *If h is differentiable at u and x ∈ K satisfies ⟨x,u⟩ = h(u), then ∇h(u) = x − h(u)u.*
(b) *If ρ is differentiable at u and v ∈ S is an outer normal of K at the boundary point ρ(u)u, then ⟨u,v⟩ > 0 and ∇ρ(u) = −ρ(u)(v − ⟨u,v⟩u)/⟨u,v⟩.*
*Proof.* (a) The function w ↦ h(w) − ⟨x,w⟩ on S is ≥ 0 and vanishes at u. So its gradient at u is 0, and the gradient of w ↦ ⟨x,w⟩ at u is x − ⟨x,u⟩u. (b) ρ(u)⟨u,v⟩ = h(v) > 0. As ρ(w)w ∈ K, the function w ↦ ρ(w)⟨w,v⟩ on S has its maximum h(v) at w = u. So 0 = ⟨u,v⟩∇ρ(u) + ρ(u)(v − ⟨u,v⟩u). ∎

## 3. Proposition 2

**Proposition 2.** *Let K ⊂ ℝⁿ, n ≥ 2, be a convex body with 0 in its interior. At every u ∈ S at which h and ρ are differentiable, hence almost everywhere,*
 ⟨∇h(u),∇ρ(u)⟩ ≥ ρ(u)(h(u) − ρ(u)).
*Equality holds if and only if the support point x of K in the direction u lies in a supporting hyperplane of K at ρ(u)u.*

*Proof.* Let x and v be as in Lemma 1. As x − h(u)u is orthogonal to u,
 ⟨∇h,∇ρ⟩ = −(ρ/⟨u,v⟩)⟨x − hu, v⟩ = ρ(h − ⟨x,v⟩/⟨u,v⟩).
Since x ∈ K, ⟨x,v⟩ ≤ h(v) = ρ⟨u,v⟩. So ⟨x,v⟩/⟨u,v⟩ ≤ ρ. Equality means ⟨x,v⟩ = h(v). ∎

## 4. Proposition 3

Let K be origin-symmetric with (1), n ≥ 3. In polar coordinates |K∩u^⊥| = κ_{n−1}a(u), where κ_{n−1} is the volume of the unit ball of ℝ^{n−1}. So (1) says
 (4.1) h·a = c, c = C/κ_{n−1}.
Hence a = c/h is a Lipschitz function, and q = ρ^{n−1} is Lipschitz, too. At almost every point
 ∇a = −(a/h)∇h, ∇q = (n−1)(q/ρ)∇ρ,
and by Proposition 2
 (4.2) ⟨∇a,∇q⟩ = −(n−1)(aq/(hρ))⟨∇h,∇ρ⟩ ≤ −(n−1)aq(h−ρ)/h = −(n−1)aq(1−ρ/h).
The map q ↦ a commutes with rotations; so it acts on the harmonics of degree l as the multiplication by a number ν_l (Schur; the values in the statement are those of the Funk–Hecke formula), |ν_l| ≤ 1, and a_l = ν_lq_l. For Lipschitz functions f, g on S one has ∫⟨∇f,∇g⟩dσ = Σ_lλ_l∫f_lg_l dσ, and the series converges absolutely, because Σλ_l‖f_l‖² = ∫|∇f|²dσ < ∞. Integrating (4.2),
 Σ_lλ_lν_l‖q_l‖₂² = ∫⟨∇a,∇q⟩dσ ≤ −(n−1)∫aq(1−ρ/h)dσ. ∎

**Remarks.** (1) The proof uses (1) only through ∇(ha) = 0 almost everywhere. For an arbitrary origin-symmetric convex body it gives, with g = log(ha), the inequality Σλ_lν_l‖q_l‖₂² + (n−1)∫aq(1−ρ/h)dσ ≤ (n−1)∫(aq/ρ)⟨∇g,∇ρ⟩dσ.
(2) The second term is ≥ 0, and it is 0 only if ρ = h, i.e. if K is a ball. The numbers ν_l are positive for l ≡ 0 mod 4 and negative for l ≡ 2 mod 4. So for a solution that is not a ball, q has a part of degree ≡ 2 mod 4.

## 5. Tests

`code_blind_A/test_props.py`, output `code_blind_A/test_props.txt`; plain floating-point tests, they are not used in the proofs.
- Proposition 2 on random non-symmetric polytopes with 0 in the interior, n = 2, 3, 4, 5, gradients by finite differences: 19275 points, smallest value of ⟨∇h,∇ρ⟩ − ρ(h−ρ) equal to −2.3·10⁻⁹ (rounding), equality up to rounding at 17707 points (for a polytope the support point is a vertex, and it often lies on the facet that contains ρ(u)u).
- Proposition 3: for 15 ellipsoids of revolution (n = 3, 4, 5, 8, 12), which satisfy (1), the left side is negative in all cases; example n = 3, half-axis 0.6: −0.1057 + 0.0553 = −0.0504.

## 6. Remarks on the statements

No correction is needed. Proposition 2 needs no symmetry; in Proposition 3 the symmetry is used only to have (4.1) with one body on both sides. The values ν_2 = −1/(n−1) and ν_4 = 3/((n−1)(n+1)) are the Funk–Hecke values. No literature search was made for this short task.

Closed 22 December 2026, 12:22 PT.
