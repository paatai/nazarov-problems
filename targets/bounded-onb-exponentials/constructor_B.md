# Constructor B (second pass) — N187, Problem `prob:two` (two clusters P_{n−1} ⊕ e_D P_{n−1})

Version 3 (final for this pass; v1 = §0-old/§1/§2, v2 = §3/§4.1, v3 = §0, §2.3, §4.2–§5, ledger). Everything below
is unaudited. Notation as in the FINAL paper `paper/bounded-onb-exponentials/main.tex`:
I = [0,1], 3I = [−1,2], e_D(x) = e^{iDx}, C-admissible weights, C-good pairs, Lemma `lem:rescale`, Lemma `lem:cheb`.
Code: `code_B/` (each script `X.py` writes `X*.txt`).

## 0. Status summary (v3)

- [proved, unaudited] **Theorem B1 — case (1) of the task is settled:** for all n ≥ 1 and all real D the multiset
  {0^{(n)}, D} (H = P_{n−1} ⊕ span{e_D}) has a **3.31-good pair**: Gram–Schmidt of 1, x, …, x^{n−1}, e_D in L²(W_L),
  W_L the semicircle weight on the interval of length L centred at 1/2, with L = 1.24 for 0 < D ≤ 1.17(n+1) and L = 3
  for D ≥ 1.17(n+1) (§3). Numerically the same bases are bounded by ≈ 1.4 on I (n ≤ 1024).
- [proved, unaudited] Lemma 3.3: a uniform bound a(δ) for partial sums Σ_{k=a}^{b} i^kJ_k(Λ)e^{ikφ} of the Jacobi–Anger
  series away from the turning points (contour deformation). It drives the "above" regime of B1 and Proposition B2.
- [proved, unaudited] Proposition B2 (two clusters, L = 3, D ≥ 1.56n): every remainder r_l = e_DU_l − Π_{P_{n−1}}(e_DU_l)
  is bounded on I by 4.6 (§4.1). Missing for `prob:two` in this range: orthonormalising the r_l (§4.4).
- [numerical] **Two clusters** (§4.2): Gram–Schmidt (GS) in degree order with W_L is flat in n for D ≥ 3n with L = 3
  (sup_I = 1.30, 1.32, 1.33 at n = 64, 128, 256; sup/barrier ≤ 1.74) and for D ≤ n with L = 1.1 or 1.24
  (central sup 1.12–1.13, n ≤ 64; total sup = b_L). In the window n ≲ D ≲ 3n every tested L ∈ {1.1, 1.24, 3} grows
  slowly (≈ n^{1/6}–n^{0.2}) at n ≤ 128, at the place predicted by the v1 tangency picture, [2n/L, 4n/(L²−1)^{1/2}].
- [conjecture] Conjecture B3 (§4.3): GS with L = 3 is bounded for D ≥ c_1n and GS with L near 1 for D ≤ c_2n, with
  c_1 < c_2 asymptotically (heuristically c_1 → 1.414, c_2 → 2/L); this would solve Problem `prob:two`. Numerically
  only c_1 ≤ 3 and c_2 ≥ 1 are visible at n ≤ 256, so the ranges do **not** yet overlap.
- [failed] The v1 claim "no L works for D ≲ 1.414n" (D below 2n/L is fine); the v3 "absorbed up to 4n/L" heuristic
  (refuted by the central-sup diagnostic, §4.2a); Löwdin/ℓ¹ on I − X^*X (‖X^*X‖_{1→1} ≈ 1.0–2.8 > 1 for D ≤ 4n);
  fixed-L GS. See §5.

### 0-old. Status summary (v1, kept for the record)

- [numerical] **Mechanism of the Gram–Schmidt growth found.** For the simplest uncovered case H = P_{n−1} ⊕ span{e_D}
  with a semicircle weight on an interval of length L, the Gram–Schmidt (GS) basis "polynomials first, e_D last" is
  bounded on I except in the window 2n/L ≲ D ≲ 2n/(L²−1)^{1/2}, where the last function grows like n^{1/6}
  (sup_I = 1.39, 1.67, 2.07 for n = 16, 64, 256; ratio 1.20–1.24 per factor 4, while 4^{1/6} = 1.26).
  Explanation (§2): the line ξ = D in phase space is tangent to the boundary of the polynomial region at the centre of
  the support; the new function is then concentrated at the centre, on a window of width ≍ n^{−1/3}, with amplitude
  ≍ n^{1/6} (Airy scale). This is the same law as the slow GS growth in the two-cluster table of the paper.
- [strategy] Because the window depends on L, and I ⊂ [α, β] ⊂ 3I lets L range over (1, 3], **choosing L according to
  D/n removes the window**: L = 3 for D ≥ 0.85n, L = 2 for D ≤ 0.85n (numerically sup_I ≤ 1.4 for all tested n, D).
- [plan] Prove: (Thm 1) D ≤ θ·2n/L ("below" regime: e_D essentially lies in the polynomial space; Bessel ratio bounds);
  (Thm 2) D ≥ (1+ε)·2n/(L²−1)^{1/2} ("above" regime: Jacobi–Anger partial sums are small on I).
  Together: case (1) for all n and D with an absolute constant.
- Two clusters: the same picture predicts windows that cannot all be avoided by the choice of L when D ≲ 1.42n
  (§2.3); GS with L = 3 should be bounded for D ≥ (1+ε)·1.414n. To be tested (mpmath, 300+ digits) and attacked.

## 1. Framework: semicircle weights on intervals of length L

Let 1 < L ≤ 3, [α, β] = [(1−L)/2, (1+L)/2] (so I ⊂ [α, β] ⊂ 3I), t = t_L(x) = (2x−1)/L, and
W_L(x) = (4/(πL))(1 − t²)^{1/2} on [α, β], W_L = 0 elsewhere; ∫W_L = 1 and W_L dx = (2/π)(1−t²)^{1/2}dt.
On I we have |t| ≤ 1/L, so
  m_L := min_I W_L = (4/(πL))(1 − L^{−2})^{1/2},  M_L := max W_L = 4/(πL),  M_L/m_L = (1 − L^{−2})^{−1/2}.
(U_k(t))_{k<n} is an orthonormal basis of P_{n−1} in L²(W_L), and |U_k(t)| ≤ (1−t²)^{−1/2} ≤ b_L := (1 − L^{−2})^{−1/2} on I.
e^{iDx} = e^{iD/2}e^{iΛt} with Λ = DL/2, and the Chebyshev-U expansion (Lemma `lem:cheb`(b) with l = 0, or directly
from the Jacobi–Anger expansion) is
  e^{iΛt} = Σ_{k≥0} c_k U_k(t),  c_k = (2/Λ) i^k (k+1) J_{k+1}(Λ) = i^k (J_k(Λ) + J_{k+2}(Λ)),  Σ_k |c_k|² = 1.   (1.1)
By Lemma `lem:rescale`, an orthonormal basis of a space in L²(W_L) bounded by B on I gives a C-good pair with
  C = max{(1 − L^{−2})^{−1/4}, B (m_L M_L)^{1/4}}.   (1.2)

## 2. Phase-space heuristic (not proved; it guides everything below)

Degree-n orthonormal polynomials for a weight with support [α, β] have local frequency (in x) ≈ (2n/L)(1 − t²)^{−1/2};
P_{n−1} "occupies" R_n = {(x, ξ) : |ξ| ≤ (2n/L)(1 − t²)^{−1/2}}. The function e_D is the horizontal line ξ = D.

### 2.1 One extra point
The unit vector g ∈ H orthogonal to P_{n−1} is the part of e_D outside R_n:
- D < (1−ε)2n/L (line inside R_n): e_D is approximated by P_{n−1} up to a remainder dominated by the next few U_k
  (coefficients decay geometrically, ratio < 1 depending on ε): g bounded. ("below")
- D > (1+ε)·2n/(L² − 1)^{1/2} (line leaves R_n outside I): g ≈ e_D cut off smoothly to the middle part of [α, β],
  which contains I; |g| ≲ 1 on I. ("above")
- In between the crossing points lie in I; just above D = 2n/L the outside part is a short segment around the
  centre t = 0. The boundary curve ξ = (2n/L)(1 + t²/2 + …) has curvature ≍ n there, so the minimal width compatible
  with the uncertainty principle is t_* ≍ n^{−1/3} (area (ξ-gap)·t_* ≍ n t_*³ ≍ 1), and |g| ≍ t_*^{−1/2} ≍ n^{1/6}.

### 2.2 Numerical confirmation (`code_B/single_point_scan.py`, `.txt`) [numerical]
GS with e_D last, weight W_L, n = 16, 64, 256, D/n ∈ [0.3, 3] step 0.01:

| L | window [2/L, 2/(L²−1)^{1/2}] | max sup_I|g| (n = 16 / 64 / 256) | at D = 2n/L, divided by n^{1/6} |
|---|---|---|---|
| 3 | [0.667, 0.707] | 1.394 / 1.675 / 2.070 | 0.735 / 0.671 / 0.632 (n = 1024: 0.610) |
| 2.5 | [0.800, 0.873] | 1.394 / 1.677 / 2.070 | same |
| 2 | [1.000, 1.155] | 1.394 / 1.678 / 2.070 | same |
| 1.5 | [1.333, 1.789] | 1.394 / 1.677 / 2.070 | same |

The peak values do not depend on L (the concentration happens at the centre, on the n^{−1/3} scale). Outside the windows
(n = 256): L = 3 gives 1.10–1.25 for D/n ≤ 0.6 and ≤ 1.08 for D/n ≥ 1.2; L = 2 gives 1.15–1.16 for D/n ≤ 0.65.

### 2.3 Two clusters (v1 prediction, corrected in v3)
v1 said: the l-th GS function of the second cluster adds a strip along ξ = D ± (2l/L)(1−t²)^{−1/2}, tangent to ∂R_n at
the centre when D = (2/L)(n ∓ l); these critical values sweep (0, 4n/L), hence "GS in degree order cannot be uniformly
bounded for D ≲ 1.414n, for any L". The last conclusion is **wrong** [failed]: L = 3 at D/n = 0.5 gives 1.09–1.12 and
L = 1.1 at D/n = 1 has a flat central sup (§4.2), so the upper-curve tangencies (D < 2n/L) do no harm.
Corrected heuristic [heuristic], consistent with all data: only the lower curves matter. The lower curve
ξ = D − (2l/L)(1−t²)^{−1/2} dips into R_n over I iff D < 2(n+l)/(L(1−L^{−2})^{1/2}), and is tangent to ∂R_n at the centre
for D = 2(n+l)/L. Hence (a) D < (1−ε)2n/L: no lower curve leaves R_n; GS bounded ("below", like case (1)).
(b) D > (1+ε)4n/(L²−1)^{1/2}: every lower curve stays above R_n over I; GS bounded ("above"; Proposition B2 is the
rigorous half). (c) Window [2n/L, 4n/(L²−1)^{1/2}]: Airy-type growth (L = 3: [0.67n, 1.41n]; L = 1.24: [1.61n, 5.46n];
L = 1.1: [1.82n, 8.73n]). Since 4n/(3²−1)^{1/2} = 1.414n < 2n/L for L < 1.414, switching L (L = 3 above, L close to 1
below) avoids every window asymptotically. At accessible n the transition layers are wide: L = 3 is elevated on
[0.7n, 2.5n] and L = 1.1 already grows at 2n, so at n ≤ 256 the two good ranges do not overlap. (A v3 draft heuristic
"absorbed up to D < 4n/L" was refuted by §4.2a and is withdrawn.)

## 3. Case (1): the point 0 with multiplicity n and one point D — complete solution

**Theorem B1.** [proved, unaudited] For every n ≥ 1 and every real D the space H = P_{n−1} ⊕ span{e_D} (the multiset
{0^{(n)}, D}) has a C-good pair with **C = 3.31**. For n ≥ 2 and D > 0 the pair is explicit: with
L = 1.24 if D ≤ 1.17(n+1) and L = 3 if D ≥ 1.17(n+1), the weight is a constant multiple of W_L and the basis is the
Gram–Schmidt orthonormalisation of 1, x, …, x^{n−1}, e_D in L²(W_L), i.e. U_k∘t_L (k < n) followed by
g = e^{iD/2}R/‖R‖, R := e^{iΛt} − S_n, S_n := Σ_{k<n} c_kU_k, Λ = DL/2.

Reductions. n = 1: {0, D} is a progression (Theorem `thm:A`, C = (9/8)^{1/4}). D < 0: Lemma `lem:invariance`(ii)
(x ↦ 1 − x maps H({0^{(n)}, D}) onto H({0^{(n)}, −D})). So let n ≥ 2, D > 0.

**Lemma 3.1 (structure of g).** Let 1 < L ≤ 3. Then ⟨e^{iΛt}, U_k⟩_{W_L} = c_k with c_k as in (1.1); S_n is the
L²(W_L)-orthogonal projection of e^{iΛt} onto P_{n−1}; R ≠ 0, H = P_{n−1} ⊕ span{R} orthogonally, and
‖R‖² = 1 − Σ_{k<n}|c_k|² = Σ_{k≥n}|c_k|².
*Proof.* With t = cos φ, W_L dx = (2/π)(1−t²)^{1/2}dt and (2/π)∫_0^π e^{iΛcos φ} sin((k+1)φ) sin φ dφ =
(1/π)∫_0^π e^{iΛcos φ}(cos kφ − cos(k+2)φ)dφ = i^kJ_k(Λ) − i^{k+2}J_{k+2}(Λ) = i^k(J_k + J_{k+2})(Λ) =
(2/Λ)i^k(k+1)J_{k+1}(Λ) (DLMF 10.9.2, 10.6.1). The U_k form an orthonormal basis of L²([−1,1], (2/π)(1−t²)^{1/2}dt),
so Parseval gives Σ|c_k|² = ‖e^{iΛt}‖² = 1, and S_n is the projection. e^{iΛt} ∉ P_{n−1} since Λ ≠ 0. ∎

**Proof of Theorem B1, regime D ≤ 1.17(n+1) ("below").** Here L = 1.24, Λ = 0.62D ≤ θ(n+1) with θ = 0.7254.
*Step 1: J_μ(Λ) > 0 for all integers μ ≥ n+1.* u(x) = x^{1/2}J_μ(x) solves u'' = ((μ² − 1/4)x^{−2} − 1)u, and
u(x) = x^{μ+1/2}2^{−μ}/μ!·(1 + O(x²)) as x → 0+, so u, u' > 0 near 0. If u had a first zero x_z ≤ (μ² − 1/4)^{1/2},
then u'' > 0 on (0, x_z), so u' > 0 and u increasing there, contradicting u(x_z) = 0. Since μ ≥ n + 1 ≥ 3,
(μ² − 1/4)^{1/2} ≥ 0.98μ > θμ ≥ Λ.
*Step 2: q_μ := J_{μ+1}(Λ)/J_μ(Λ) ≤ r := (1 − (1 − θ²)^{1/2})/θ for all μ ≥ n + 1.* By DLMF 10.6.1,
q_{μ−1} = Λ/(2μ − Λq_μ) for μ ≥ n + 2. Note r = θ/(2 − θr) (r is the smaller root of θr² − 2r + θ = 0). As μ → ∞,
q_μ ~ Λ/(2μ + 2) → 0 (power series), so q_μ ≤ r for large μ; and if q_μ ≤ r with μ ≥ n + 2, then
2μ − Λq_μ ≥ (n+1)(2 − θr) > 0 and q_{μ−1} ≤ θ(n+1)/((n+1)(2 − θr)) = r. Downward induction.
*Step 3.* For k ≥ n, |c_k| = 2(k+1)J_{k+1}(Λ)/Λ, so |c_{n+j}|/|c_n| = ((n+j+1)/(n+1))Π_{i=1}^{j}q_{n+i} ≤ (1 + j/(n+1))r^j
and Σ_{k≥n}|c_k| ≤ |c_n|(1/(1−r) + r/((n+1)(1−r)²)). The series R = Σ_{k≥n}c_kU_k converges absolutely and uniformly
on I (|U_k| ≤ b_L there), and ‖R‖ ≥ |c_n| > 0. Hence, with r = 0.429656, n + 1 ≥ 3 and b_{1.24} = 1.69119:
  sup_I|g| ≤ b_L(1/(1−r) + r/(3(1−r)²)) = 1.69119 · 2.19361 < 3.7098.
By (1.2) with m_L M_L for L = 1.24 ((m_LM_L)^{1/4} = (2/(πL)^{1/2})(1 − L^{−2})^{1/8} = 0.88858):
C = max{b_L^{1/2}, 3.7098·0.88858} = max{1.3005, 3.2965} < 3.30.

**Lemma 3.2 (identity).** For n ≥ 2 and t = cos φ,
  S_n(t) = A_{n−1}(φ) − i^nJ_n(Λ)U_{n−2}(t) − i^{n+1}J_{n+1}(Λ)U_{n−1}(t),  A_m(φ) := Σ_{|k|≤m} i^kJ_k(Λ)e^{ikφ}.
*Proof.* c_k = i^k(J_k + J_{k+2}). Shifting the index in the second half,
S_n = Σ_{k=0}^{n−1}i^kJ_kU_k − Σ_{j=2}^{n+1}i^jJ_jU_{j−2} = J_0 + iJ_1U_1 + Σ_{k=2}^{n−1}i^kJ_k(U_k − U_{k−2})
− i^nJ_nU_{n−2} − i^{n+1}J_{n+1}U_{n−1}; with U_1 = 2T_1, U_k − U_{k−2} = 2T_k, T_k(cos φ) = cos kφ and
i^{−k}J_{−k} = i^kJ_k this is the claim. ∎ (Checked to 50 digits in `code_B/check_identity_JA.py`.)

**Lemma 3.3 (Jacobi–Anger partial sums; new as far as I know, elementary).** Let Λ > 0, integers a ≤ b,
A_{a,b}(φ) := Σ_{k=a}^{b} i^kJ_k(Λ)e^{ikφ}, φ ∈ (0, π), 0 < δ < min{φ, π − φ}, and suppose
  Λ sin ψ ≥ max{0, −a, −(b+1)} for all ψ ∈ [φ − δ, φ + δ].   (3.1)
Then |A_{a,b}(φ)| ≤ a(δ) := (2/π)[log cot(δ/4) + δ + (2δ/sin(δ/2))^{1/2}]  (a(0.3) = 3.114, a(0.6) = 2.868).
In particular (a = −m, b = m) |A_m(φ)| ≤ a(δ) if Λ sin ψ ≥ m on [φ − δ, φ + δ].
*Proof.* G(ζ) := exp((iΛ/2)(ζ + ζ^{−1})) = Σ_{k∈ℤ} i^kJ_k(Λ)ζ^k on ℂ∖{0} (generating function of J_k at w = iζ). With
z = e^{iφ}, coefficient extraction and Σ_{k=a}^{b}(z/ζ)^k = ((z/ζ)^{b+1} − (z/ζ)^a)/(z/ζ − 1) give
  A_{a,b}(φ) = (1/2πi)∮_{|ζ|=1} K(ζ)dζ,  K(ζ) = G(ζ)[(z/ζ)^{b+1} − (z/ζ)^a]/(z − ζ),
K analytic on ℂ∖{0} (the singularity at ζ = z is removable). Fix ρ > 1 and replace the arc {e^{iψ} : |ψ − φ| ≤ δ} by
the radial segment [e^{i(φ−δ)}, ρe^{i(φ−δ)}], the arc {ρe^{iψ} : |ψ − φ| ≤ δ} and the segment [ρe^{i(φ+δ)}, e^{i(φ+δ)}]
(Cauchy). For ζ = re^{iψ}, r ≥ 1, |ψ − φ| ≤ δ: |G(ζ)| = exp(−(Λ/2)(r − r^{−1})sin ψ) and, using
log r ≤ (r − r^{−1})/2, |G(ζ)||ζ|^{−c} ≤ exp(−((r − r^{−1})/2)(Λ sin ψ + c)) ≤ 1 for c ∈ {b+1, a} by (3.1) (if c ≥ 0
use sin ψ > 0). So on the new path |K| ≤ 2/|z − ζ|, with |z − ζ| ≥ ρ − 1 on the outer arc and |z − ζ| ≥
|1 − e^{iδ}| = 2 sin(δ/2) on the radial segments (|1 − re^{iδ}| increases for r ≥ 1). On the rest of the unit circle
|K| ≤ 2/|z − ζ| = 1/|sin((ψ − φ)/2)|. Hence
  |A_{a,b}| ≤ (1/2π)[2∫_δ^π dθ/sin(θ/2) + 2δρ·2/(ρ−1) + 2(ρ−1)/sin(δ/2)]
          = (2/π)log cot(δ/4) + 2δρ/(π(ρ−1)) + (ρ−1)/(π sin(δ/2)),
and ρ − 1 = (2δ sin(δ/2))^{1/2} gives a(δ). ∎
(Numerically, `check_identity_JA.py`: worst ratio |A_m|/a(δ) = 0.25 over a grid; at the turning point Λ sin φ = m
without margin |A_m(π/2)| ≈ 0.70–0.85, so the bound is of the right order.)

**Proof of Theorem B1, regime D ≥ 1.17(n+1) ("above").** L = 3, φ_0 = arccos(1/3), b_3 = (9/8)^{1/2}, Λ = 1.5D ≥
1.755(n+1), v := (n+1)/Λ ≤ 0.5698. I corresponds to φ ∈ [φ_0, π − φ_0].
(i) Take δ = 0.625: sin(φ_0 − δ) > 0.5698 ≥ (n−1)/Λ, so by Lemma 3.3 (m = n − 1, ψ ∈ [φ_0 − δ, π − φ_0 + δ])
|A_{n−1}(φ)| ≤ a(0.625) < 2.86 on I.
(ii) Watson's inequality (`lem:bessel`(a), Watson §13.74): J_ν(Λ)² ≤ 2/(π(Λ² − ν²)^{1/2}) for Λ > ν ≥ 1/2. For
ν ∈ {n, n+1}: |J_ν(Λ)| ≤ (2/(πΛ))^{1/2}(1 − v²)^{−1/4} ≤ 0.3836 (Λ ≥ 5.265 as n ≥ 2). By Lemma 3.2,
sup_I|S_n| ≤ 2.86 + 2·0.3836·b_3 < 3.673.
(iii) Σ_{k<n}|c_k|² = Σ_{ν=1}^{n}4ν²J_ν(Λ)²/Λ² ≤ (8/(πΛ²))Σ_{ν=1}^{n}ν²(Λ²−ν²)^{−1/2} ≤ (8/(πΛ²))∫_0^{n+1}u²(Λ²−u²)^{−1/2}du
= (4/π)(arcsin v − v(1−v²)^{1/2}) ≤ 0.1754 (increasing in v), so κ := ‖R‖² ≥ 0.8246.
(iv) sup_I|g| ≤ (1 + 3.673)/0.8246^{1/2} < 5.147, and by (1.2) ((m_3M_3)^{1/4} = 0.64195):
C = max{(9/8)^{1/4}, 5.147·0.64195} < 3.305. ∎
The split point 1.17(n+1) and L = 1.24 minimise the larger of the two constants (`code_B/case1_constants.py`).

**Remarks.** (a) Numerically the same bases are bounded by about 1.4 (n ≤ 1024; §2.2), so 3.31 is far from sharp;
Lemma 3.3's constant is 4× too large and Step 3 of the below regime ignores cancellation.
(b) The switch of L is essential for Gram–Schmidt-type bases: with a fixed L the same basis grows like n^{1/6} in the
window of §2.2 [numerical]. Theorem B1 is the "further test case that is not an instance of Problem 2" listed at the
end of §6 of the paper (0 with multiplicity n plus one point at distance of order n); it is now settled.
(c) Modulation (Lemma `lem:invariance`(i)) gives the same for e_η P_{n−1} ⊕ span{e_{η+D}}.

## 4. Two clusters

### 4.1 What Lemma 3.3 gives [proved, unaudited]
**Proposition B2 (projections of the second cluster are bounded on I).** Let L = 3, l < n, 0 < δ < φ_0, and
Λ sin(φ_0 − δ) ≥ n + l + 1 (for all l < n: D ≥ (4n/3)/sin(φ_0 − δ), e.g. D ≥ 1.56n with δ = 0.2). Then the
L²(W_3)-projection Π of e^{iΛt}U_l onto P_{n−1} satisfies sup_I|Π(e^{iΛt}U_l)| ≤ b_3 a(δ), hence the remainders
r_l := e^{iΛt}U_l − Π(e^{iΛt}U_l) satisfy sup_I|r_l| ≤ b_3(1 + a(δ)).
*Proof.* In the variable φ, f ↦ f(cos φ) sin φ maps L²(W_L) isometrically onto the odd functions of L²(𝕋, dφ/π) and
P_{n−1} onto span{sin jφ : 1 ≤ j ≤ n}, on which the projection of an odd function is its symmetric Fourier partial sum
s_n. With E = e^{iΛcos φ}, E sin((l+1)φ) = (Ee^{i(l+1)φ} − Ee^{−i(l+1)φ})/(2i) and
s_n(Ee^{±i(l+1)φ}) = e^{±i(l+1)φ}A_{−n∓(l+1), n∓(l+1)}(φ). Condition (3.1) for these two index pairs reads
Λ sin ψ ≥ n + l + 1 and Λ sin ψ ≥ n − l − 1. Lemma 3.3 and sin φ ≥ b_3^{−1} on I. ∎
So for D ≥ 1.56n every remainder is bounded on I by an absolute constant; what is missing for Problem `prob:two` in
this range is the orthonormalisation of the remainders: their Gram matrix is I − X^*X, and ‖X^*X‖_{1→1} > 1 (it grows
like log n: the overlap of the two clusters near the ends of the support has a sinc-type Gram matrix), so Lemma
`lem:lowdin` does not apply.

### 4.2 Numerics for two clusters [numerical]
Set-up: weight W_L; the Gram matrix of U_0..U_{n−1}, e^{iΛt}U_0..e^{iΛt}U_{n−1} is [[I, X], [X^*, I]] with the exact
cross-Gram X_{kl} = (2/Λ)Σ_{j≤min(k,l)} i^m(m+1)J_{m+1}(Λ), m = |k−l| + 2j (Lemma `lem:cheb`(b)); GS = Gram–Schmidt
in this order via Cholesky. Values = max over a uniform grid of I (161 points for mpmath, 241 for flint) of all 2n
functions; λ = barrier sup_I(K(x,x)/2n)^{1/2}. mpmath at 300 digits (`code_B/two_cluster_gs.py`, n ≤ 64) and
python-flint ball arithmetic with 3000–8000 bits (`code_B/two_cluster_flint.py`, n ≥ 64; outputs with radius ≫ 0 are
discarded). s_min(I − X^*X) decays like e^{−cn} for D below ≈ 2n (1.5e-150 at n = 64, D = n/2), hence the precision.

Table A: L = 3 (support = 3I). sup_I GS (flint values where available):

| D/n | n = 8 | 16 | 32 | 64 | 128 | 256 | λ |
|---|---|---|---|---|---|---|---|
| 0.5 | 1.09 | 1.08 | 1.11 | 1.12 | – | – | 0.76 |
| 0.75 | 1.15 | 1.25 | 1.43 | – | – | – | 0.77 |
| 1.0 | 1.29 | 1.48 | 1.73 | 1.97 | 2.25 | – | 0.77 |
| 1.25 | 1.41 | 1.58 | 1.92 | – | – | – | 0.79 |
| 1.5 | 1.44 | 1.60 | 1.98 | 2.14 | 2.55 | – | 0.79 |
| 1.75 | 1.50 | 1.68 | 1.69 | – | – | – | 0.81 |
| 2.0 | 1.53 | 1.43 | 1.83 | 1.62 | 1.74 | – | 0.80 |
| 2.5 | 1.16 | 1.39 | 1.33 | 1.38 | 1.43 | – | 0.77 |
| 3.0 | 1.17 | 1.22 | 1.25 | 1.30 | 1.32 | 1.33 | 0.76 |
| 4.0 | 1.12 | 1.11 | 1.20 | 1.23 | 1.21 | 1.23 | 0.76 |
| 6.0 | – | – | – | 1.15 | 1.16 | 1.16 | 0.75 |

Growth ≈ n^{0.2} on D/n ∈ [0.75, 1.5]; D/n ≥ 3 looks saturated (1.30, 1.32, 1.33 for n = 64, 128, 256); sup/λ ≤ 1.74
there. The Löwdin variant LR (U-block + Löwdin-orthonormalised remainders) is similar: max over D of 1.53, 1.69, 1.77,
1.73 for n = 8, 16, 32, 64. ‖X^*X‖_{1→1} = 1.04–2.82 for all D ≤ 4n, n ≥ 16 (< 1 only for n = 8, D ≥ 2.5n).

Table B: small support length, sup_I GS (b_L = (1 − L^{−2})^{−1/2} is the trivial bound for the U-block: b_{1.24} = 1.691,
b_{1.1} = 2.400; λ ≈ 1.18–1.20 for L = 1.24 and 1.64–1.70 for L = 1.1):

| L | D/n | n = 16 | 32 | 64 | 128 |
|---|---|---|---|---|---|
| 1.24 | 0.75 / 1.0 / 1.25 / 1.5 | 1.66 / 1.67 / 1.68 / 1.69 | 1.67 / 1.68 / 1.69 / 1.67 | 1.69 / 1.69 / 1.69 / 1.69 | – |
| 1.24 | 1.6 / 1.75 / 2.0 | 1.68 / 1.65 / 1.66 | 1.68 / 1.69 / 1.68 | 1.69 / 1.69 / 1.78 | – |
| 1.24 | 2.5 / 3.0 | 1.71 / 1.67 | 1.73 / 1.82 | 1.96 / 2.10 | – |
| 1.1 | 1.0 / 2.0 | – | – | – | 2.40 / 2.41 |
| 1.1 | 1.75 / 2.0 | 2.40 / 2.41 | 2.41 / 2.41 | 2.42 / 2.42 | – |
| 1.1 | 2.5 / 3.0 / 3.5 | 2.40 / 2.40 / 2.42 | 2.40 / 2.44 / 2.46 | 2.40 / 2.44 / 2.46 | – |

The total sup equals b_L in most of Table B, but b_L is attained by the U-block at the ends of I and hides what
happens at the centre. §4.2a resolves this: the central part grows for D/n ≥ 2 (L = 1.1).

#### 4.2a Central sup and pointwise ratio (`code_B/two_cluster_centre.py`, `.txt`) [numerical]
centre = max over x ∈ [1/4, 3/4] of all |u_m(x)|; ρ = max over x ∈ I of max_m|u_m(x)|/(K(x,x)/2n)^{1/2}.

| L | D/n | centre (n = 16 / 32 / 64) | ρ (n = 16 / 32 / 64) |
|---|---|---|---|
| 1.1 | 1.0 | 1.12 / 1.13 / 1.12 | 1.46 / 1.46 / 1.47 |
| 1.1 | 2.0 | 1.23 / 1.39 / 1.64 | 1.71 / 1.92 / 2.28 |
| 1.1 | 3.0 | 1.51 / 1.76 / 2.00 | 2.04 / 2.37 / 2.71 |
| 1.1 | 3.5 | 1.57 / 1.86 / 2.21 | 2.10 / 2.49 / 2.96 |
| 3 | 1.0 | 1.48 / 1.73 / 1.97 | 2.02 / 2.36 / 2.69 |
| 3 | 1.5 | 1.60 / 1.98 / 2.14 | 2.07 / 2.61 / 2.82 |
| 3 | 3.0 | 1.19 / 1.22 / 1.24 | 1.66 / 1.70 / 1.73 |

So: L = 1.1 is good at D = n and bad at D ≥ 2n (its tangency window [1.82n, 8.73n]); L = 3 is bad at D ≤ 1.5n
and good at D = 3n. The growth rates (×1.13–1.19 per doubling of n) are compatible with n^{1/6} (×1.12), the
single-point Airy law of §2.2.

### 4.3 Conjecture B3 (support-length switching for two clusters) [conjecture]
Let (u_m) be the Gram–Schmidt orthonormalisation of 1, x, …, x^{n−1}, e_D, e_Dx, …, e_Dx^{n−1} in L²(W_L).
(a) For every ε > 0 there is C_ε such that for L = 3 and D ≥ (1+ε)·1.414n, sup_I|u_m| ≤ C_ε.
(b) For every ε > 0 and 1 < L ≤ 1.4 there is C_{ε,L} such that for D ≤ (1−ε)2n/L, sup_I|u_m| ≤ C_{ε,L}.
Taking ε = 0.1 and L = 1.1 (so (1−ε)2n/L = 1.64n > 1.56n = (1+ε)1.414n), (a) and (b) give a C-good pair for all
D > 0 and n ≥ 1 by Lemma `lem:rescale` (and D < 0 by Lemma `lem:invariance`), i.e. Problem `prob:two` would be solved.
Evidence: (a) at D = 3n, 4n, 6n flat up to n = 256 (Table A); (b) at D = n flat up to n = 64 (§4.2a), and Table B.
Not supported yet: the overlap. At n ≤ 256, L = 3 still shows growth at D = 2n, 2.5n (1.74, 1.43 at n = 128) and
L = 1.1 grows from D = 2n on; the regions D ∈ [1.6n, 2n] (L = 1.1) and [1.6n, 3n] (L = 3) are untested or
unsettled. A third weight family (e.g. L slightly below 1.414 together with a non-semicircle profile) may be needed
at finite n; the Proposition B2 range D ≥ 1.56n matches (a) with ε ≈ 0.1.

### 4.4 Smallest missing lemmas
(M1) Separated regime, L = 3, D ≥ c_1n (c_1 = 3 numerically suffices; Proposition B2 needs c_1 ≥ 1.56): the
Cholesky (degree-order) orthonormalisation of the remainders r_0, …, r_{n−1} is bounded on I. Equivalently: if
I − X^*X = TT^* (T lower triangular), then sup_I|Σ_l (T^{−1})_{ml}r_l| ≤ C. Proposition B2 gives sup_I|r_l| ≤ 4.6 for each l,
so (M1) reduces to an ℓ¹-type bound for the rows of T^{−1} *after* removing the endpoint-localised near-null directions
of I − X^*X; the obstacle is that ‖X^*X‖_{1→1} > 1 (≈ log n growth: the overlap of the two clusters near the ends of the
support, where both have frequency ≈ D/2, produces a sinc-type kernel). A plausible route: split X^*X = E + F with E the
endpoint (Hankel) part and F small in ℓ¹, show that the eigenvectors of E with eigenvalues near 1 produce functions
concentrated outside I (|t| > 1/L), and apply Lemma `lem:lowdin` to F.
(M2) Below regime, L near 1, D ≤ c_2n (c_2 = 1 numerically for L = 1.1, heuristically any c_2 < 2/L): GS of H in
degree order is bounded on I. A natural route
is a 2×2 matrix-valued orthogonal-polynomial description: e^{−iDx/2}H = span{e^{−iDx/2}P_{n−1}, e^{iDx/2}P_{n−1}}, i.e.
pairs (p, q) ↦ e^{−iΛ't}p + e^{iΛ't}q with Λ' = DL/4, whose GS is block-Cholesky of a block-Toeplitz-plus-Hankel Gram
matrix with symbol built from J_k(Λ'); not attempted.
(M1) and (M2) with c_1 < c_2 (possible only for c_1 < 2, c_2 > 1.414) would prove Conjecture B3 and Problem `prob:two`.

## 5. Failed or abandoned routes [failed]
- Fixed support length: GS with L = 3 grows ≈ n^{0.2} on D/n ∈ [0.75, 1.5] (Table A); with L = 1.1 the central part
  grows for D/n ∈ [2, 3.5] (§4.2a); with L = 1.24 the total sup grows for D/n ≥ 2.5.
- The draft heuristic "absorbed (bounded) for D < 4n/L" (Table B looked flat because b_L hides the centre): refuted. For one extra point (case (1)) the analogous fixed-L growth is n^{1/6} (§2.2), explained by the
  Airy-scale tangency (§2.1).
- Löwdin's ℓ¹ criterion (Lemma `lem:lowdin`) for the remainders: ‖X^*X‖_{1→1} ∈ [1.04, 2.82] for all D ≤ 4n (n ≥ 16),
  growing slowly with n; it is < 1 only well inside the separated regime at small n. The remainders' Löwdin basis LR is
  numerically bounded (≤ 1.77) but no proof.
- v1 prediction of unavoidable windows for D ≲ 1.414n (§2.3): contradicted by Table B.
- Not attempted in this pass: Kadison–Singer/MSS (it gives existence of bounded "paving" decompositions of a frame, not
  an orthonormal basis of a prescribed space with a prescribed weight; I saw no direct way to use it), Gegenbauer
  blocks, perturbation from D → 0 (the natural limit is the confluent P_{2n−1}, but the Gram matrix has condition number
  e^{cn} for D ≲ 2n, so any perturbative argument must be exponentially accurate).

## Claims ledger (v3, final for this pass)
- B1 [proved, unaudited; §3] Theorem B1: {0^{(n)}, D} has a 3.31-good pair for all n ≥ 1 and all D ∈ ℝ (explicit GS
  bases, semicircle weights on intervals of length 1.24 or 3). Settles case (1) of the task, including D ≍ n.
- B1a [proved, unaudited; §3] Lemma 3.2 (identity, also checked to 50 digits) and Lemma 3.3 (uniform bound a(δ) for
  Jacobi–Anger partial sums with general index ranges under condition (3.1)).
- B2 [proved, unaudited; §4.1] Proposition B2: two clusters, L = 3, D ≥ 1.56n: sup_I|r_l| ≤ b_3(1 + a(0.2)) < 4.6 for
  every l < n.
- N1 [numerical; §2.2] case (1) with fixed L: growth n^{1/6} in the window D/n ∈ [2/L, 2/(L²−1)^{1/2}]; the switched
  bases of B1 are ≤ 1.4 (n ≤ 1024).
- N2 [numerical; §4.2, §4.2a] two clusters: GS flat in n for D ≥ 3n (L = 3, n ≤ 256, sup ≤ 1.33) and for D ≤ n
  (L = 1.1, central sup ≤ 1.13, n ≤ 64); slow growth for n ≲ D ≲ 3n with every tested L.
- H1 [heuristic; §2.1, §2.3] phase-space explanation of N1 and of the windows [2n/L, 4n/(L²−1)^{1/2}] in N2.
- C1 [conjecture; §4.3] Conjecture B3 (a) L = 3 bounded for D ≥ (1+ε)1.414n, (b) L near 1 bounded for D ≤ (1−ε)2n/L;
  would solve Problem `prob:two`. The overlap of the ranges is not visible numerically at n ≤ 256.
- G1 [gap; §4.4] missing lemmas (M1) separated regime (orthonormalisation of the remainders) and (M2) below regime.
- F1 [failed; §5] fixed-L GS; Löwdin/ℓ¹ on the remainders; v1 "no L works below 1.414n"; draft "absorbed up to 4n/L".
