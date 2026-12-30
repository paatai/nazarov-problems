Curated by Paata Ivanisvili

# Blind reconstruction of Parts A and D (claims A1, D1, D2)

Level 1 (statements only). Opened: `targets/ROLES.md`, `blind_statements_A.md`; no other file of this folder, no catalog file, no sheet.
No hint was used. The only paper consulted is Eiderman–Nazarov, arXiv:1701.04500, after the proofs were written, to locate the quoted
inequality (Q). Tue 29 Dec 2026, 11:45 AM – 12:35 PM PT. Numerical tests: folder `code_blind_AD/`.

| claim | verdict | level |
|---|---|---|
| A1 | PROVED (complete proof, Sections 0–6; C(d) comes from compactness and is not explicit) | 1 |
| D1 | PROVED (Section 7) | 1 |
| D2 | PROVED (Section 8), also without the hypothesis "compact support" | 1 |

**Idea for A1.** For s = 1 the symmetrization of the kernel is positive in every fixed direction e, and for a triangle in the plane P it is
|π_P e|²c²/4 ≤ c²/4, whereas the sum over all directions is c²/2. So for a measure with bounded density at most one half of the energy
∫|R(φμ)|²φdμ lies in any one direction. Near a line with positive linear density and with almost vanishing field on the support, all the
energy would lie in the direction of the line, and it is not zero by the virial identity ∫R(φμ)·xφdμ = ½(∫φdμ)². So a line cannot
appear as a limit. On the other hand the positivity of the curvature forces lines: a nonzero limit measure with vanishing field on its
support has bounded pointwise curvature, so its blow-downs are carried by lines.

---

## 0. Conventions for A1

s = 1, d ≥ 2, K(x) = x/|x|², Rσ(x) = ∫K(x−y)dσ(y). B(x,r) is the open ball, B̄(x,r) the closed ball, m = m_d Lebesgue measure.
𝓜 is the set of all μ = ρ dm with ρ ≥ 0 continuous, compactly supported, ρ ≢ 0. For μ ∈ 𝓜 put S = supp μ, F = F_μ = Rμ and

  A(μ) = sup_S|F|,  M(μ) = sup_{x,r} μ(B(x,r))/r.

F is continuous on ℝ^d (bounded density with compact support, K ∈ L¹_loc because d ≥ 2), and 0 < M(μ) < ∞ since
μ(B(x,r)) ≤ min(C_ρ r^d, μ(ℝ^d)). Elementary facts, used all the time:

(0.1) |K(a)−K(b)| = |a−b|/(|a||b|) for a, b ≠ 0 (square both sides: |a|^{−2}+|b|^{−2}−2a·b|a|^{−2}|b|^{−2}).

(0.2) If a measure σ satisfies σ(B(x,r)) ≤ r for all balls, then σ(B̄(x,r)) ≤ r, σ has no atoms, and
∫_{|y−p|≥t}|y−p|^{−2}dσ(y) = ∫_t^∞ 2u^{−3}σ({t ≤ |y−p| ≤ u})du ≤ ∫_t^∞ 2u^{−2}du = 2/t.

(0.3) K(−x) = −K(x), K(x/r) = rK(x), and K(x−y)·(x−y) = 1 for x ≠ y (here s = 1 is used).

**Quoted inequality (Q).** sup_{ℝ^d}|F_μ| ≤ A(μ)+C_0M(μ) for μ ∈ 𝓜, C_0 = C_0(d). (Allowed by the task. In V. Eiderman, F. Nazarov,
arXiv:1701.04500, it is displayed in the proof of Theorem 2.3 with one constant C in front of both terms, with reference to Theorem 7.1 of
Nazarov–Treil–Volberg, IMRN 1998, no. 9. A short proof for s = 1 with constant 1 in front of A(μ) and C_0 = 360 is in Section 6, so A1 is
proved here from scratch.)

**Theorem A.** There is C = C(d) with M(μ) ≤ C·A(μ) for all μ ∈ 𝓜.

Theorem A and (Q) give A1: sup_{ℝ^d}|F| ≤ A(μ)+C_0M(μ) ≤ (1+C_0C)·A(μ). (For μ = 0 there is nothing to prove.)

---

## 1. Exact identities for bounded densities

For distinct x, y, z let c(x,y,z) = 1/(circumradius) = 2dist(x,L_{yz})/(|x−y||x−z|), L_{yz} the line through y, z (so c = 0 for collinear
points), and put c = 0 if two of the points coincide. c² is continuous on the open set of triples of distinct points, hence lower
semicontinuous on (ℝ^d)³. P = P(x,y,z) is a 2-dimensional subspace containing y−x and z−x, π_P the orthogonal projection onto P.
Σ_cyc is the sum over the three choices (x;y,z), (y;z,x), (z;x,y) of the base point.

**Lemma 1.** For distinct x, y, z and e ∈ ℝ^d:
(a) Σ_cyc K(x−y)·K(x−z) = c²/2;  (b) Σ_cyc (e·K(x−y))(e·K(x−z)) = |π_P e|²c²/4.

*Proof.* (a) Let α, β, γ be the angles at x, y, z and r the circumradius. K(x−y)·K(x−z) = cos α/(|x−y||x−z|), so the sum is
(|y−z|cos α+|z−x|cos β+|x−y|cos γ)/(|x−y||y−z||z−x|). With |y−z| = 2r sin α etc. the numerator is
r(sin 2α+sin 2β+sin 2γ) = 4r sin α sin β sin γ and the denominator is 8r³ sin α sin β sin γ. The quotient is 1/(2r²) = c²/2.
For collinear points with coordinates s, t, w on their line, 1/((s−t)(s−w))+1/((t−w)(t−s))+1/((w−s)(w−t)) = 0.
(b) K(x−y) ∈ P, so e·K = π_P e·K. Write π_P e = |π_P e|u with a unit vector u ∈ P and identify P with ℂ so that u = 1. Then
K(ζ) = 1/ζ̄ and u·K(ζ) = Re(1/ζ). For complex a, b: Re a·Re b = ½Re(ab)+½Re(a b̄). Take a = 1/(x−y), b = 1/(x−z): Σ_cyc ab = 0 (the
same partial fraction identity as above, now with complex s, t, w), and Re(a b̄) = K(x−y)·K(x−z). By (a) the sum is ½·c²/2 = c²/4. ∎

**Lemma 2.** Let μ ∈ 𝓜 and let f, φ ≥ 0 be bounded Borel functions. Then, with all integrals absolutely convergent,

(1.1) ∫(e·R(φμ))²φdμ = (1/12)∭|π_P e|²c²φ(x)φ(y)φ(z)dμ(x)dμ(y)dμ(z), and ∫|R(φμ)|²φdμ = (1/6)∭c²φφφdμ³;

(1.2) hence **∫(e·R(φμ))²φdμ ≤ ½∫|R(φμ)|²φdμ for every unit vector e**;

(1.3) ½∭c²f(x)φ(y)φ(z)dμ³ = ∫|R(φμ)|²fdμ+2∫R(fμ)·R(φμ)φdμ;

(1.4) ∫R(fμ)φdμ = −∫R(φμ)fdμ, in particular ∫R(φμ)φdμ = 0;

(1.5) **∫R(φμ)(x)·x φ(x)dμ(x) = ½(∫φdμ)²**.

*Proof.* Since μ has a bounded density with compact support and d ≥ 2, sup_x∫|x−y|^{−1}dμ(y) < ∞. So |K(x−y)||K(x−z)| is μ³-integrable,
Fubini applies, and triples with two equal points form a μ³-null set. (1.1): the left side is
∭(e·K(x−y))(e·K(x−z))φ(x)φ(y)φ(z)dμ³; average over the three cyclic relabelings of the variables and use Lemma 1(b), resp. (a).
(1.2): |π_P e| ≤ 1. (1.3): multiply Lemma 1(a) by f(x)φ(y)φ(z) and integrate; the base point x gives ∫|R(φμ)|²fdμ, and each of the
base points y, z gives ∭K(y−x)·K(y−z)f(x)φ(y)φ(z)dμ³ = ∫φR(fμ)·R(φμ)dμ. (1.4): K is odd. (1.5): the left side is
∬K(x−y)·xφ(x)φ(y)dμdμ; interchange x and y, take the mean, and use K(x−y)·(x−y) = 1. ∎

*Remark.* (1.2) fails for the length measure on a line (Tricomi's identity: ∫(Hφ)²φ = (π²/3)∫φ³ > 0, H = R on the line, comes from the
diagonal y = z). Bounded density is used only to exclude this diagonal term. That is the whole point of the proof.

---

## 2. Uniform bounds

In this section μ ∈ 𝓜, M(μ) ≤ 1, A(μ) ≤ 1. By (Q), |F| ≤ C_0+1 on ℝ^d. For ρ > 0 let χ_ρ(y) = min(1,(2−|y|/ρ)_+); it is 1 on B̄(0,ρ), 0
outside B(0,2ρ), with Lipschitz constant 1/ρ. The far field is T_ρ(x) = T_ρ^μ(x) := R((1−χ_ρ)μ)(x) = F(x)−R(χ_ρμ)(x).

**Lemma 3.** For |x| ≤ ρ/2: |T_ρ(x)−T_ρ(0)| ≤ 4|x|/ρ and |T_ρ(x)| ≤ C_1 := C_0+13.

*Proof.* If |x| ≤ ρ/2 and |y| ≥ ρ then |x−y| ≥ |y|/2, so by (0.1), (0.2)
|T_ρ(x)−T_ρ(0)| ≤ ∫_{|y|≥ρ}|x|/(|x−y||y|)dμ(y) ≤ 2|x|·2/ρ = 4|x|/ρ ≤ 2. Let ⨍ denote the mean over B(0,ρ/2) with respect to m. For every
y ∈ ℝ^d, ⨍|x−y|^{−1}dm(x) ≤ ⨍|x|^{−1}dm(x) = (d/(d−1))·(2/ρ) ≤ 4/ρ (rearrangement; d ≥ 2). Hence
⨍|R(χ_ρμ)|dm ≤ (4/ρ)μ(B(0,2ρ)) ≤ 8. Since T_ρ = F−R(χ_ρμ), |T_ρ(0)| ≤ ⨍|F|dm+8+2 ≤ C_0+11, and |T_ρ(x)| ≤ C_0+13. ∎

**Lemma 4.** Let φ ≥ 0 be Lipschitz with φ = 0 outside B(0,ρ/2) and B_φ = max(Lip φ, 2‖φ‖_∞/ρ). For |x| ≤ ρ/2

(2.1) R(φμ)(x) = ∫k_φ(x,y)dμ(y)+φ(x)F(x)−φ(x)T_ρ(x),  k_φ(x,y) = (φ(y)−φ(x)χ_ρ(y))K(x−y),

where |k_φ| ≤ B_φ and k_φ(x,y) = 0 for |y| ≥ 2ρ. Hence

(2.2) |R(φμ)(x)| ≤ 2ρB_φ+‖φ‖_∞(|F(x)|+C_1).

*Proof.* ∫k_φ(x,y)dμ(y) = R(φμ)(x)−φ(x)R(χ_ρμ)(x), and R(χ_ρμ) = F−T_ρ. For |y| ≤ ρ we have χ_ρ(y) = 1 and
|k_φ| = |φ(y)−φ(x)|/|x−y| ≤ Lip φ. For ρ ≤ |y| ≤ 2ρ we have φ(y) = 0, |x−y| ≥ ρ/2 and |k_φ| ≤ 2‖φ‖_∞/ρ. Finally μ(B(0,2ρ)) ≤ 2ρ. ∎

---

## 3. Limit measures; no limit measure lives on a line

**Definition.** ν is a *limit measure* if there are μ_j ∈ 𝓜 with M(μ_j) ≤ 1, ε_j := A(μ_j) → 0 and μ_j → ν vaguely (tested on C_c(ℝ^d)).

(3.a) Then ν(B(x,r)) ≤ liminf μ_j(B(x,r)) ≤ r. So (0.2) holds for ν; in particular ν has no atoms.
(3.b) Every sequence in 𝓜 with M ≤ 1 and A → 0 has a vaguely convergent subsequence. The vague topology is metrizable on the set of
measures with σ(B(0,n)) ≤ n for all n, so a vague limit of limit measures is a limit measure (diagonal sequence).
(3.c) For x_0 ∈ ℝ^d, r > 0 put σ^{x_0,r}(E) = r^{−1}σ(x_0+rE). By (0.3), F_{μ^{x_0,r}}(x) = F_μ(x_0+rx); so M and A do not change, and ν^{x_0,r}
is a limit measure if ν is one.
(3.d) If σ_j → σ vaguely and h ≥ 0 is lower semicontinuous on (ℝ^d)^k, then ∫h dσ^{⊗k} ≤ liminf ∫h dσ_j^{⊗k} (the products converge vaguely by
Stone–Weierstrass, and h is an increasing limit of functions in C_c).

**Lemma 5.** Let μ_j → ν be as in the definition, φ ≥ 0 Lipschitz with φ = 0 outside B(0,ρ/2). After passing to a subsequence there is a continuous
g_φ: B̄(0,ρ/2) → ℝ^d with sup{|R(φμ_j)(x)−g_φ(x)| : x ∈ supp μ_j, |x| ≤ ρ/2} → 0. Moreover

(3.1) g_φ(x) = ∫k_φ(x,y)dν(y)−φ(x)T(x),  T(x) = τ+∫(1−χ_ρ(y))(K(x−y)−K(−y))dν(y) with a constant τ ∈ ℝ^d;

(3.2) ∫(e·g_φ)²φdν ≤ ½∫|g_φ|²φdν for every unit vector e;

(3.3) ∫g_φ φdν = 0;  (3.4) ∫g_φ(x)·xφ(x)dν(x) = ½(∫φdν)².

*Proof.* Use (2.1) for μ_j. The term φF_{μ_j} tends to 0 uniformly on supp μ_j, by the definition of A(μ_j).
(U) If X is compact and k ∈ C(X×ℝ^d) vanishes for |y| ≥ N, then ∫k(x,y)dμ_j(y) → ∫k(x,y)dν(y) uniformly on X: pointwise convergence and
equicontinuity in x, because μ_j(B̄(0,N)) ≤ N.
*Far field.* By Lemma 3 we may assume T_ρ^{μ_j}(0) → τ. The integrand in T_ρ^{μ_j}(x)−T_ρ^{μ_j}(0) = ∫(1−χ_ρ(y))(K(x−y)−K(−y))dμ_j(y) is continuous on
B̄(0,ρ/2)×ℝ^d and at most 2|x|/|y|²; by (0.2) the part |y| ≥ N contributes at most 2ρ/N for all j. With (U) (after a continuous cutoff at
|y| ~ N) we get T_ρ^{μ_j} → T uniformly on B̄(0,ρ/2).
*Near field.* k_φ is bounded by B_φ, continuous off the diagonal, zero for |y| ≥ 2ρ. For η > 0 multiply it by min(1,(|x−y|/η−1)_+): to the
product (U) applies, and the error is at most B_φσ(B̄(x,2η)) ≤ 2ηB_φ for σ = μ_j and σ = ν. So ∫k_φ(·,y)dμ_j → ∫k_φ(·,y)dν uniformly, and
the limit is continuous. This proves the convergence and (3.1).
Finally φμ_j → φν, and (e·g_φ)²φ, |g_φ|²φ, g_φφ, g_φ·xφ (extended by 0) are in C_c. Since R(φμ_j) = g_φ+o(1) uniformly on
supp μ_j ∩ supp φ, (1.2), (1.4), (1.5) for μ_j give (3.2), (3.3), (3.4) in the limit. ∎

**Lemma 6.** If a limit measure ν is carried by a line L, then ν = 0.

*Proof.* Let e_1 be a unit vector parallel to L. If ν ≠ 0, choose ρ and a Lipschitz φ ≥ 0 with φ = 0 outside B(0,ρ/2) and ∫φdν > 0; then also
∫φ²dν > 0. Take g_φ from Lemma 5 and let x, x′ ∈ L∩B̄(0,ρ/2). For y ∈ L the vectors K(x−y) and K(x′−y) are parallel to e_1. Hence
∫k_φ(x,y)dν(y) and T(x)−T(x′) = ∫(1−χ_ρ(y))(K(x−y)−K(x′−y))dν(y) are parallel to e_1. So the part of T orthogonal to e_1 is a constant
vector τ′ on L∩B̄(0,ρ/2), and by (3.1) the part of g_φ orthogonal to e_1 is −φτ′ there. By (3.3), τ′∫φ²dν = 0, so τ′ = 0 and
g_φ = (e_1·g_φ)e_1 on L∩B̄(0,ρ/2). Now (3.2) with e = e_1 reads ∫|g_φ|²φdν ≤ ½∫|g_φ|²φdν < ∞, so g_φ = 0 φν-a.e., and (3.4) gives (∫φdν)² = 0, a contradiction. ∎

---

## 4. The curvature of a limit measure is bounded pointwise

**Lemma 7.** Let ν be a limit measure, c_ν²(x) = ∬c(x,y,z)²dν(y)dν(z) and θ = liminf_{R→∞}ν(B̄(0,R))/R ≤ 1. Then c_ν²(x) ≤ C_3θ for ν-a.e. x,
with C_3 depending only on d.

*Proof.* Fix a Lipschitz f ≥ 0 with f = 0 outside B(0,r), and R ≥ 8r. Let φ = φ_R = χ_{R/2}, so φ = 1 on B̄(0,R/2), φ = 0 outside B(0,R),
Lip φ = 2/R. Let μ = μ_j (from the definition of ν, with ε = ε_j ≤ 1), G = R(φμ), a = ∫fdμ, t = −T_{R/2}^μ(0); |t| ≤ C_1 by Lemma 3.
For y ∈ S = supp μ we have |F(y)| ≤ ε, therefore:
(i) |G(y)−t| ≤ ε+8|y|/R if |y| ≤ R/4 (G = F−T_{R/2}, and Lemma 3 with ρ = R/2);
(ii) |G(y)| ≤ C_1+9 if |y| ≤ R ((2.2) with ρ = 2R, B_φ = 2/R);
(iii) |R(fμ)(y)| ≤ C_f if |y| ≤ 2r, with C_f independent of j and R ((2.2) with ρ = 4r); and |R(fμ)(y)| ≤ ∫f(x)|x−y|^{−1}dμ(x) ≤ 2a/|y| if |y| ≥ 2r.

By (1.3), ½∭c²f(x)φ(y)φ(z)dμ³ = I_1+I_2 with I_1 = ∫|G|²fdμ and I_2 = 2∫R(fμ)·Gφdμ.
*I_1.* On supp f, |G−t| ≤ κ := ε+8r/R ≤ 2, so |G|² ≤ |t|²+2|t|κ+κ² and I_1 ≤ |t|²a+(2C_1+2)κa.
*I_2.* Write G = t+(G−t). By (1.4), 2t·∫R(fμ)φdμ = −2t·∫fGdμ = −2|t|²a−2t·∫f(G−t)dμ ≤ −2|t|²a+2C_1κa.
The remaining term 2∫R(fμ)·(G−t)φdμ is at most the sum of
 - |y| < 2r: 2C_f(ε+16r/R)·2r;
 - 2r ≤ |y| ≤ R/4: 2∫(2a/|y|)(ε+8|y|/R)dμ(y) ≤ 4a[εR/(8r)+8μ(B̄(0,R))/R];
 - R/4 < |y| < R: 2·(8a/R)(2C_1+9)μ(B̄(0,R)).

Adding up (the sum of the |t|²-terms is −|t|²a ≤ 0 and is dropped), with ½C_3 := 32+16(2C_1+9),

(4.1) ½∭c²f(x)φ_R(y)φ_R(z)dμ_j³ ≤ ½C_3·a_j·μ_j(B̄(0,R))/R+E_j,
  E_j = (4C_1+2)(ε_j+8r/R)a_j+4rC_f(ε_j+16r/R)+ε_ja_jR/(2r).

Let j → ∞ with f, R fixed: a_j → ∫fdν, limsup μ_j(B̄(0,R)) ≤ ν(B̄(0,R)), limsup E_j ≤ C(f)/R, and the left side is treated by (3.d)
(c² is lower semicontinuous, and so is its product with the continuous function f(x)φ_R(y)φ_R(z) ≥ 0). So
½∭c²f(x)φ_R(y)φ_R(z)dν³ ≤ ½C_3·(ν(B̄(0,R))/R)∫fdν+C(f)/R. Since φ_R ↑ 1 as R ↑ ∞, letting R → ∞ along a sequence with
ν(B̄(0,R))/R → θ gives ∫c_ν²fdν ≤ C_3θ∫fdν for all such f, i.e. c_ν² ≤ C_3θ ν-a.e. ∎

---

## 5. Proof of Theorem A

Suppose Theorem A is false. Then for every j there is μ_j ∈ 𝓜 with M(μ_j) > jA(μ_j). Multiply by a constant so that M(μ_j) = 1,
A(μ_j) < 1/j, choose a ball with μ_j(B(x_j,r_j)) ≥ r_j/2 and replace μ_j by μ_j^{x_j,r_j} (see (3.c)). Now μ_j(B(0,1)) ≥ ½. By (3.b) a
subsequence converges vaguely to a limit measure ν with ν(B̄(0,1)) ≥ ½. So ν ≠ 0. Let θ be as in Lemma 7 and choose x_0 ∈ supp ν with
c_ν²(x_0) ≤ C_3θ.

*Case θ = 0.* Then c(x_0,y,z) = 0 for ν⊗ν-a.e. (y,z). The set U = {(y,z): y−x_0 and z−x_0 are linearly independent} is open and
c(x_0,·,·) > 0 on U, so (ν⊗ν)(U) = 0 and U does not meet supp ν×supp ν. Since ν has no atoms, supp ν contains a point y_0 ≠ x_0, and then
supp ν lies on the line through x_0 and y_0. By Lemma 6, ν = 0. Contradiction.

*Case θ > 0.* Let ν_R = ν^{x_0,R}, a limit measure by (3.c). For R ≥ |x_0| large, ν_R(B̄(0,2)) = ν(B̄(x_0,2R))/R ≥ ν(B̄(0,R))/R ≥ θ/2. Choose
R_i → ∞ with ν_{R_i} → ν_∞ vaguely. By (3.b) ν_∞ is a limit measure, and ν_∞(B̄(0,2)) ≥ θ/2 > 0. For δ > 0, by scaling
(c(0,(y−x_0)/R,(z−x_0)/R)² = R²c(x_0,y,z)², and dν_R⊗dν_R carries the factor R^{−2}),
∬_{|y|>δ,|z|>δ}c(0,y,z)²dν_R(y)dν_R(z) = ∬_{|y−x_0|>δR,|z−x_0|>δR}c(x_0,y,z)²dν(y)dν(z) → 0 as R → ∞,
because c_ν²(x_0) < ∞. By (3.d), ∬_{|y|>δ,|z|>δ}c(0,y,z)²dν_∞dν_∞ = 0 for every δ > 0. As in the first case (with x_0 replaced by 0), supp ν_∞ lies on
a line through 0. By Lemma 6, ν_∞ = 0. Contradiction. ∎

This proves Theorem A and, with (Q), claim A1.

---

## 6. A short proof of (Q) for s = 1, with C_0 = 360

Let μ ∈ 𝓜, M = M(μ), A = A(μ), x ∉ S, h = dist(x,S) > 0, y_0 ∈ S with |x−y_0| = h. Put m_i = μ(B(y_0,8^i h)), i ≥ 0. Then m_0 > 0 and
m_i ≤ 8^i hM, so there is a smallest k ≥ 0 with m_{k+1} ≤ 64m_k (otherwise m_i ≥ 64^i m_0 for all i). By minimality
m_i ≤ 64^{−(k−i)}m_k for 0 ≤ i ≤ k. Let ρ = 8^k h, so μ(B(y_0,8ρ)) = m_{k+1} ≤ 64m_k = 64μ(B(y_0,ρ)), and
ψ(y) = min(1,(2−|y−y_0|/ρ)_+), χ(y) = min(1,(2−|y−y_0|/(4ρ))_+).

*Step 1.* Since K is odd, ∫R(χμ)ψdμ = ½∬K(y−z)[χ(z)ψ(y)−χ(y)ψ(z)]dμ(z)dμ(y). The bracket equals
χ(z)(ψ(y)−ψ(z))+ψ(z)(χ(z)−χ(y)), so it is at most (5/4)|y−z|/ρ, and it vanishes unless y, z ∈ B(y_0,8ρ). Hence
|∫R(χμ)ψdμ| ≤ (5/8)ρ^{−1}m_{k+1}² ≤ (5/8)ρ^{−1}·8ρM·64m_k = 320Mm_k ≤ 320M∫ψdμ.

*Step 2.* |∫Fψdμ| ≤ A∫ψdμ, so |∫R((1−χ)μ)ψdμ| ≤ (A+320M)∫ψdμ.

*Step 3.* If |y−y_0| ≤ 2ρ and |z−y_0| ≥ 4ρ, then |y−x| ≤ 3ρ, |y−z| ≥ ½|z−y_0|, |x−z| ≥ |z−y_0|−h ≥ ¾|z−y_0|. By (0.1) and (0.2)
|R((1−χ)μ)(y)−R((1−χ)μ)(x)| ≤ 3ρ·(8/3)∫_{|z−y_0|≥4ρ}|z−y_0|^{−2}dμ(z) ≤ 8ρ·2M/(4ρ) = 4M. Averaging over y with respect to ψμ and using
Step 2, |R((1−χ)μ)(x)| ≤ A+324M.

*Step 4.* |R(χμ)(x)| ≤ ∫_{B(y_0,8ρ)}|x−z|^{−1}dμ(z). For z ∈ S we have |x−z| ≥ h, so B(y_0,h) contributes at most m_0/h ≤ M. For
8^i h ≤ |z−y_0| < 8^{i+1}h, 0 ≤ i ≤ k, we have |x−z| ≥ max(1,8^i−1)h ≥ ½8^i h, so this ring contributes at most 2m_{i+1}/(8^i h). For i = k
this is at most 16M; for i < k it is at most 2·64^{−(k−i−1)}m_k/(8^i h) ≤ 2·64^{−(k−i−1)}8^{k−i}M = 128·8^{−(k−i)}M, in total at most
128M/7 ≤ 19M. So |R(χμ)(x)| ≤ 36M.

Together |F(x)| ≤ A+360M; for x ∈ S this is trivial. ∎

---

## 7. Claim D1

ν is a finite complex measure on ℂ, |ν| its variation, m_j = ν({z_j}) ≠ 0 the atoms, Σ|m_j| ≤ |ν|(ℂ) < ∞. C_*ν is measurable: by dominated
convergence ε ↦ C_ε(ν)(a) is right continuous, so the supremum may be taken over rational ε.

*The exceptional set.* σ = C_*ν·|ν| is a finite measure by hypothesis. For every finite measure λ ≥ 0,
∫_{B(0,R)}∫|z−w|^{−1}dλ(w)dm(z) ≤ 2πR·λ(ℂ), because ∫_{B(0,R)}|z−w|^{−1}dm(z) ≤ ∫_{B(0,R)}|z|^{−1}dm(z) = 2πR. So for almost every z

(7.1) ∫|z−w|^{−1}d|ν|(w) < ∞ and ∫C_*ν(w)|z−w|^{−1}d|ν|(w) < ∞.

Fix such a z. It is not an atom of ν. For ε > 0 let J_ε = ∬_{|a−b|>ε}(z−a)^{−1}(z−b)^{−1}dν(a)dν(b).

*Limit of J_ε, first way.* (z−a)^{−1}(z−b)^{−1} is |ν|⊗|ν|-integrable by (7.1). By dominated convergence, J_ε tends to the integral over {a ≠ b}, i.e.
to 𝒞ν(z)² minus the integral over the diagonal. By Fubini the latter is ∫(z−a)^{−2}ν({a})dν(a) = Σ_jm_j²(z−z_j)^{−2}. So

(7.2) lim_{ε→0}J_ε = 𝒞ν(z)²−Σ_jm_j²(z−z_j)^{−2}.

*Second way.* For a ≠ b, both ≠ z: (z−a)^{−1}(z−b)^{−1} = [(z−a)^{−1}−(z−b)^{−1}]·(a−b)^{−1}. On |a−b| > ε each of the two terms is at most
ε^{−1}|z−a|^{−1}, resp. ε^{−1}|z−b|^{−1}, hence integrable, and Fubini gives
J_ε = ∫(z−a)^{−1}(∫_{|a−b|>ε}(a−b)^{−1}dν(b))dν(a)+∫(z−b)^{−1}(∫_{|a−b|>ε}(b−a)^{−1}dν(a))dν(b), that is

(7.3) J_ε = 2∫C_ε(ν)(a)(z−a)^{−1}dν(a).

By hypothesis C_ε(ν)(a) → 0 for |ν|-a.e. a, and |C_ε(ν)(a)(z−a)^{−1}| ≤ C_*ν(a)|z−a|^{−1} ∈ L¹(|ν|) by (7.1). So J_ε → 0 by dominated
convergence, and (7.2) gives 𝒞ν(z)² = Σ_jm_j²(z−z_j)^{−2}. ∎

---

## 8. Claim D2 (and the same without compact support)

**Compact support.** Let supp ν ⊂ B̄(0,R_0). For |z| > 2R_0 both sides of D1 are continuous in z, so D1 holds for every such z. Multiply by z² and
let z → ∞: z𝒞ν(z) = ∫z(z−w)^{−1}dν(w) → ν(ℂ) and Σm_j²z²(z−z_j)^{−2} → Σm_j², by dominated convergence (|z/(z−w)| ≤ 2 for |w| ≤ R_0).
Hence **ν(ℂ)² = Σ_jm_j²**.

**Positive measures.** If ν ≥ 0 then m_j > 0, and Σm_j² ≤ (Σm_j)² ≤ ν(ℂ)² = Σm_j². So both inequalities are equalities: 2Σ_{i<j}m_im_j = 0,
i.e. there is at most one atom, and ν(ℂ) = Σm_j, i.e. ν has no other part. So ν = 0 or ν = m_1δ_{z_1}. (Conversely a single atom satisfies the
hypotheses: C_ε(m_1δ_{z_1})(z_1) = 0 for all ε.) ∎

**Without compact support.** The conclusion ν(ℂ)² = Σm_j², and hence the statement for ν ≥ 0, holds for every ν as in D1. Let ⨍ be the mean over
Q_R = {R < |z| < 2R} and k_R(w) = ⨍|w/(z−w)|dm(z). Then k_R(w) ≤ 2|w|/R ≤ 1 for |w| ≤ R/2; k_R(w) ≤ 2 for |w| ≥ 4R; and for
R/2 ≤ |w| ≤ 4R, k_R(w) ≤ 4R·(3πR²)^{−1}∫_{B(0,2R)}|z−w|^{−1}dm(z) ≤ 4R·4πR/(3πR²) = 16/3. So k_R ≤ 6 and k_R(w) → 0 as R → ∞ for every w. Since
z(z−w)^{−1}−1 = w(z−w)^{−1}, ⨍|z𝒞ν(z)−ν(ℂ)|dm ≤ ∫k_Rd|ν| → 0. Since z²(z−w)^{−2}−1 = u(2+u) with u = w/(z−w),
⨍|Σm_j²(z²(z−z_j)^{−2}−1)|^{1/2}dm ≤ Σ|m_j|(√2·k_R(z_j)^{1/2}+k_R(z_j)) → 0. So there are z_n → ∞ for which D1 holds, z_n𝒞ν(z_n) → ν(ℂ) and
Σm_j²z_n²(z_n−z_j)^{−2} → Σm_j². ∎

**The hypotheses are not empty, and ν ≥ 0 is needed in the last statement.** (E1) ν = 2δ_{−1}−δ_0+2δ_1: C(ν) = 0 at the three atoms and
ν(ℂ)² = 9 = 4+1+4. (E2) ν = δ_1+δ_{−1}−(√2/π)(√(1−t²)/(1+t²))dt on the segment {it : |t| ≤ 1}: here 𝒞ν = √2·√(z²+1)/(z²−1), C(ν) = 0
at ±1 and on the segment, 𝒞ν² = (z−1)^{−2}+(z+1)^{−2} and ν(ℂ)² = 2 (checked numerically, see Section 9).

---

## 9. Numerical tests (evidence only; folder `code_blind_AD/`)

`test_A1_identities.py`
- T1: Lemma 1(a), (b) for 200,000 random quadruples (x,y,z,e) in each dimension d = 2,…,7: relative error ≤ 2·10^{−13}.
- T2: (1.1), (1.3), (1.4), (1.5) for discrete measures with 60 points, d = 2, 3, 5, with the diagonal terms j = k added by hand (they vanish
  for bounded densities): error ≤ 3·10^{−15}.
- T3: (0.1): relative error ≤ 2·10^{−14}.

`test_A1_tubes.py`
- T4: energy of R(φμ) along the line divided by the total energy, for φμ = ¾(1−t²)dt ⊗ (uniform ball of radius δ in ℝ^{d−1}), δ = 0.3, 0.1, 0.03:
  d = 2: 0.5000, 0.5000, 0.5000 (equality, since π_P e = e in the plane); d = 3: 0.403, 0.433, 0.443; d = 4: 0.363, 0.407, 0.423.
  All ≤ ½, as (1.2) says (Monte Carlo with unbiased triple sums, statistical error of the energies below 1%). For the limit measure on the line the ratio would be 1. The tangential energy tends to (π²/3)∫φ³ = 1.269 (δ = 0.03:
  1.178, 1.141, 1.121 for d = 2, 3, 4), so it does not vanish in the limit.
- T5: d = 3, density (1−ε log_+|x_1|)_+ along a tube of width δ (mass per length 1 near 0), evaluated at six values of x_1. For ε = 0.2, 0.1, 0.05 the tangential field on the axis
  is at most 0.84, 0.43, 0.21, i.e. O(ε), but max|F| on the boundary of the tube is 2.81–2.85 for all ε and δ = 0.1, 0.01. This is the
  mechanism of A1: along the line the density may decay slowly at no cost, but a bounded density forces a normal field of size ~ M.

`test_D.py`
- (7.3) for random complex atoms with cutoffs ε = 0 and 0.5, and (7.2): error ≤ 2·10^{−16}. Example (E1) and a random complex triple of atoms: D1, D2
  up to 3·10^{−16}. Example (E2): total mass √2 to 12 digits, D1 at random points away from the segment up to 1.3·10^{−13}, C(ν) = 0 at ±1 and (principal
  values) on the segment up to 3·10^{−15}. Bound k_R ≤ 6: the observed maximum is about 1.36.

---

## 10. Remarks for the audit

**Where the hypotheses are used.** Bounded density: only in Lemma 2 (no diagonal term y = z) and for M(μ) < ∞. Positivity of μ: in (1.2), in (3.d)
and in the growth bounds. s = 1: Lemma 1(b) (positivity in every direction) and (1.5). Smallness of the field on supp μ_j only: in Lemma 5
the term φF_{μ_j} is needed only at points of supp μ_j, because all integrals are taken with respect to μ_j.

**Why bounded density is essential.** On a line (length measure times ρ, principal values) Theorem A is false: for ρ(t) = (1−ε log_+|t|)_+ one has
|p.v.∫ρ(y)(x−y)^{−1}dy| ≤ ε∫_0^∞|log|(x−y)/(x+y)||y^{−1}dy = π²ε/2, but M ≥ 2. So blow-up limits for s = 1 cannot be excluded by a theorem
"there are no reflectionless measures" (which is the argument for 0 < s < 1); the inequality (1.2) must be carried to the limit.

**Weakest point.** The proof of Theorem A is by contradiction and uses compactness twice (blow-up of μ_j, blow-down of ν), so C(d) is not
explicit. The two places that deserve the most careful check are Lemma 5 (uniform convergence of R(φμ_j) on supp μ_j, including the far
field) and the bookkeeping of (4.1) in Lemma 7 (the |t|²-terms cancel to −|t|²a; every other term carries the factor μ(B̄(0,R))/R or tends to 0).

**Corrections to the statements.**
1. A1 is correct as stated. The proof gives more: sup_{x,r}r^{−1}μ(B(x,r)) ≤ C(d)·sup_{supp μ}|R¹μ|.
2. D1 is correct as stated.
3. D2 is correct as stated; the hypothesis "compact support" can be dropped in both sentences. The hypothesis ν ≥ 0 in the last sentence
   cannot be dropped, not even for real ν: examples (E1), (E2).
