Curated by Paata Ivanisvili

# Blind reconstruction A3: target `busemann-petty-5-linear`, part A3 (Problem 5 of Busemann and Petty in dimensions 5, 7 and 8)

**Log (Pacific time, 22 December 2026).** 15:16 `blind_statements_A3.md` read (md5 2fdddf543332c1cb11167e49143590e6), before the report on part A2 was written; this was disclosed there. 15:26 part A2 finished. 15:38 n = 7 complete. **15:39:03 `blind_hints_A3.md` opened (md5 18ac5a0b0b84d19ac05838ecdc87e95e), because my own search for n = 5 had failed near the ball: Theorem 1′ is at level 2 for n = 5.** 15:41 the heads of `verify3.cpp` and `verify4.cpp` read, and the numbers `code_A3/certs_n5.txt`; I compared the first given certificate with my own conditions near the ball and saw that one condition in my search was too strict. No given number is used below. 16:07 n = 8 complete, 16:19 n = 5 complete. `constructor_A3.md`, the rest of the programs in `code_A3/` and `code_A4/`, and the audits were not opened. `constructor_A2.md` was not opened either.

## 0. Verdicts

| Statement | Verdict | Level |
|---|---|---|
| **Lemma 1** | **VALID: proved** (Section 1) | 1 |
| **Proposition 2** | **VALID: proved** (Section 2) | 1 |
| **Theorem 1′** (n = 5, 7, 8) | **VALID: proved**, computer-assisted, with my own certificates, my own verification and my own covering for all three dimensions | n = 7, 8: 1; n = 5: 2 |

| Dimension | Own certificates | Own verification | Covering | Complete at (PT) |
|---|---|---|---|---|
| 5 | yes: 1 corner, 2 strips, 556 slabs, 8 bands | yes, no failure | exact, no uncovered cell | 16:19 |
| 7 | yes: 1 corner, 5 strips, 400 boxes | yes, no failure | exact, no uncovered cell | 15:38 |
| 8 | yes: 1 corner, 5 strips, 899 boxes | yes, no failure | exact, no uncovered cell | 16:07 |

No correction of the statements. My proof of Theorem 1′ does not use Proposition 2; for n = 7, 8 it does not use Lemma 1 either. The statements contain no Proposition 3 (a version near the ball is described in the hints); 3.5 below plays its role.

## 1. Lemma 1

*Proof.* Let g = 1/ρ. The gauge of K is convex and homogeneous of degree 1, so (n−1)E[ψg] ≥ E⟨∇ψ,∇g⟩ for every Lipschitz function ψ ≥ 0 on S ((1.1) in the report on part A2; symmetry is not used). Take ψ = ρ^aD^k. It is ≥ 0, because 0 ≤ D < 1, and Lipschitz, because ρ and h are Lipschitz and lie between positive numbers. Put φ = log ρ and χ = log h. From 1−D = ρ/h we get ∇D = −(1−D)(∇φ−∇χ), and ∇g = −ρ^{−1}∇φ. So almost everywhere
 −⟨∇ψ,∇g⟩ = ρ^{−1}⟨aρ^aD^k∇φ−kρ^aD^{k−1}(1−D)(∇φ−∇χ),∇φ⟩ = ρ^{a−1}[(aD^k−kD^{k−1}(1−D))y+kD^{k−1}(1−D)s].
Since ψg = ρ^{a−1}D^k, the inequality (n−1)E[ψg]−E⟨∇ψ,∇g⟩ ≥ 0 is the assertion. ∎

## 2. Proposition 2

*Proof.* Suppose that K is a normalized solution with c ∈ [c₁,c₂] and r ≤ h ≤ R. Then also r ≤ ρ ≤ R, and by (2.5) of the report on part A2, at almost every point: s ≥ D, s² ≤ yz, 0 ≤ y ≤ A², h ≤ H(ρ). Moreover z ≤ B²: for almost every v the point h(v)(v+∇χ(v)) belongs to ∂K, so h²(1+z) ≤ R². Consider J = Φ+K_yy+K_ss−Zb²z.

*(i) The mean of J is ≥ 0.* The functions g_i, b and ρ are even and Lipschitz, ∇g_i = ġ_i∇φ, ∇b = −b∇χ and (b−1)_l = ν_l(g₀)_l for l ≥ 2. Integration by parts on the spaces of harmonics shows that the terms with T⁰, T¹, σ, τ, η, Z have the mean Σ_lE[G_lᵀM_lG_l], where G_l is the vector of the parts (g_i)_l of degree l. (Indeed E[yġ_iġ_j] = E⟨∇g_i,∇g_j⟩ = Σλ_lE[(g_i)_l(g_j)_l], −2E[bsġ_i] = 2E⟨∇b,∇g_i⟩, E[b²z] = E|∇b|².) For l ≥ 4 the terms are ≥ 0 by (S). For l = 0: (g₀)₀ = 0 and (b−1)₀ = 0, so only T⁰ without row and column 0 occurs, and it is positive definite. For l = 2: (g₁)₂ = 0, because ∫_Kx⊗x dx is a multiple of the identity. Here the squares help: F_j = g₀−α_jg₁+κ_j satisfies (F_j)₂ = (g₀)₂, so ω_jE[F_j²] ≥ ω_jE[(g₀)₂²]. Hence the terms of degree 2 and the squares together are at least E[G₂ᵀ(M₂+(Σω_j)eeᵀ)G₂] ≥ 0 by (S). The terms with μ₁(c), μ₂(c) have mean 0. The terms with k_j have mean ≥ 0 by Proposition 2 of part A2, those with w_j by Lemma 1.

*(ii) J < 0 almost everywhere.* Let θ, θ₂ ≥ 0 be the numbers of (P) at the point (ρ,h,c). By s ≥ D and z ≤ B², J ≤ Φ−θD+θ₂B²+K_yy+(K_s+θ)s−(Zb²+θ₂)z. If y > 0, then z ≥ s²/y, and the maximum over s of (K_s+θ)s−(Zb²+θ₂)s²/y is y(K_s+θ)²/(4(Zb²+θ₂)); if y = 0, then s = 0. So J ≤ Φ−θD+θ₂B²+y(K_y+(K_s+θ)²/(4(Zb²+θ₂))). This is affine in y ∈ [0,A²] and negative at both ends by (P). (Almost everywhere on {ρ = t_j} we have ∇φ = 0, so y = 0, and the first inequality of (P) is enough.)

(i) and (ii) contradict each other. ∎

## 3. The criterion used for Theorem 1′

Notation, position and a priori bounds as in Section 2 of the report on part A2: Eρ^{n−1} = 1, p = ρ^{n−1}, b = Rp, h = c/b, v₀ = Eρⁿ, w₀ = Eρ^{n+2}, 1 ≤ v₀ ≤ cⁿ, w₀ ≥ v₀³, ½ ≤ q = q*c/v₀ ≤ g_n, and r ≤ ρ ≤ h ≤ R with r² = w₀/((n+2)v₀T₊(q)), R² = w₀/((n+2)v₀T₋(q)), r ≤ 1. For n = 7, 8 the certificates are exactly those of Section 3 there (boxes, strips and a corner without the terms of Lemma 1). For n = 5 the changes are as follows.

**3.1. Integrand.** To the integrand I of 3.1 (part A2) the terms of Lemma 1 are added, with pairs (a_j,κ_j) and weights w_j ≥ 0; their mean is ≥ 0. The multipliers ℓ₁, ℓ₂ of the terms ρ^{n−1}−1 and b−1 may be affine functions of c. With
 Y = ġᵀBġ−Σ_{t_j>ρ}k_j+Σw_jρ^{a_j−1}(a_jD^{κ_j}−κ_jD^{κ_j−1}(1−D)), S = b·eᵀġ−Σw_jκ_jρ^{a_j−1}D^{κ_j−1}(1−D),
and I₀ = the part without y, z, s (now with (n−1)Σw_jρ^{a_j−1}D^{κ_j}), we have for γ < 0 and every σ ≥ 0, as in (3.2) there,
 (3.1) I ≤ U_σ = I₀−σD+(ρ²/r²−1)·(Y+(S−σ)²/(4|γ|b²))₊.

**3.2. The parameter o = w₀/v₀³ ≥ 1.** For fixed c and v = v₀: r² = oA(c,v), R² = oB(c,v), where A = v²/((n+2)T₊(q)), B = v²/((n+2)T₋(q)), q = q*c/v. *A and B increase in c and in v.* In c, because T₊ and T₋ decrease in q. In v: A = (q*c)²/((n+2)F₊(q)), B = (q*c)²/((n+2)F₋(q)) with F_±(q) = q²T_±(q), and both F_± increase in q. For F₊ this was shown in part A2. For F₋ let x = δ/(1−δ); then F₋ = N(x)/(4(1+x/n)³), N = 1/3+x/n+2x²/(n(n+1))+2x³/(n(n+1)(n+2)), and N′(1+x/n)−3N/n = 2(n−1)x/(n²(n+1))+4(n−1)x²/(n²(n+1)(n+2)) ≥ 0; x and q increase together.

**3.3. Slabs and bands** (one set of multipliers for a set of parameters).
 *Slab:* c₁ ≤ c ≤ c₂, v₁ ≤ v₀ ≤ v₂, o₁ ≤ w₀/v₀³ ≤ o₂. Here r = r(c₁,v₁,o₁v₁³), R = R(c₂,v₂,o₂v₂³) by 3.2, and g₂ = ρ^{n+2}−w̄ with a constant w̄. The mean of g₂ is not known, so A must be positive after deletion of the index 1 only; (g₂)₂ = 0 still holds. The terms ℓ₃(ρ^{n+2}−w₀)+ℓ₄(ρⁿ−v₀) are bounded with the extreme values of w₀ and v₀.
 *Band:* all bodies with c₁ ≤ c ≤ c₂, w₀ ≥ w_l and r ≤ h ≤ R for given numbers r, R. Here g_i = ρ^{q_i}−1 for all i, ℓ₃, ℓ₄ ≥ 0 are used with w₀ ≥ w_l, v₀ ≥ 1, and a term mᵀg′+m₀, g′ = (g₂,…,g_m), is added. For the means a′ = Eg′ the terms of degree 0 are a′ᵀA′a′+mᵀa′+m₀, so they are ≥ 0 if the bordered matrix [A′, m/2; mᵀ/2, m₀] is positive definite.

**3.4. The matrices for all k.** For k ≤ 40: exact elimination with rational numbers. Let k ≥ 42 =: k₁. *n = 7, 8:* E_k|λ_k| decreases, because the quotient of consecutive values is < 1 exactly if (n−6)(k²+nk) > 2n; so the argument of 3.5 (part A2) applies with E_k|λ_k| ∈ [0,E_{k₁}|λ_{k₁}|]. *n = 5:* here E_k|λ_k| is not bounded. Put N(λ) = B+½λ(ε₁eᵀ+eε₁ᵀ)+γλ²ε₁ε₁ᵀ. As γ ≤ 0, N is concave in λ, so N(±|λ_{k₁}|) > 0 gives N(λ) > 0 for |λ| ≤ |λ_{k₁}|, and M_k ≥ A+½λ(ε₁dᵀ+dε₁ᵀ)−|β|λ_{k₁}²ε₁ε₁ᵀ+E_{k₁}N(λ) with λ = λ_k. The right side is concave in λ too; it is checked at λ = ±|λ_{k₁}|.

**3.5. Near the ball (n = 5).** By 3.4 the matrix B is positive definite. So at ρ = h = c = 1 the coefficient of y contains the positive number qᵀBq (q = (q_i)). It is compensated by the terms of Lemma 1 with κ_j = 1, which contribute −Σ_{κ_j=1}w_j and cost nothing there. *Corner:* 1 ≤ c ≤ c₀, 1 ≤ w₀ ≤ w_m, all t_j < 1−x₀, ℓ₂(1) = (n−1)ℓ₁(1)+(n+2)ℓ₃+nℓ₄ ≤ 0. In the box N = {|ρ−1| ≤ x₀, D ≤ D₀, 1 ≤ c ≤ c₀} the number σ = σ₀ is constant, and Y+(S−σ₀)²/(4|γ|b²) < 0 is verified; so U = I₀−σ₀D in N. We have U = 0, ∂_ρU = 0, ∂_cU = ℓ₂(1) ≤ 0 and ∂_DU = −a < 0 at (ρ,D,c) = (1,0,1). It is verified that every matrix H−diag(0,2a/D₀,0), H in the interval Hessian of U in the variables (ρ,D,c) on a cell of N, is negative definite. By Taylor's formula U ≤ −aD+(a/D₀)D² ≤ 0 in N, with equality only at (1,0,1). Outside N, U_σ < 0 is verified as usual. So for a solution with these parameters 0 ≤ E I ≤ E U ≤ 0; hence ρ = 1 almost everywhere, and K is a ball.
 *Strips* c₁ ≤ c ≤ c₀ with c₁ > 1, w₀ ≤ w_m: the same multipliers, and U_σ < 0 on the whole domain.

## 4. The computation

*Programs* (`code_blind_A3/`, all my own): `search3.py`, `search5.py`, `drive5.py`, `slabs.py`, `bands.py` (semidefinite programs with cutting planes; a certificate is stored only after its verification), `ival.py` (interval arithmetic), `verify3.py` (verification of boxes, corners, strips, slabs, bands), `bands.py cover` and `code_blind_A2/cover.py` (coverings in exact arithmetic). Every certificate is verified with a margin of 10⁻⁹ in the parameters.

| n | A priori ranges | Certificates | Verified | Covering |
|---|---|---|---|---|
| 5 | c < 1.31, w₀ < 3.3 | corner c ≤ 1.002, w₀ ≤ 1.02; strips [1.002,1.004] and [1.004,1.01], w₀ ≤ 1.03; slabs (powers 4, 7, −3, 12: 550; 4, 7, −8, 12: 6); bands (4, 7, −3, 12) | all; 2 169 229 cells (corner, strips) and 874 951 cells (slabs, bands) | 536 cells in (c,v₀), for each of them all o; none uncovered |
| 7 | c < 1.40, w₀ < 4.4 | corner c ≤ 1.0025, w₀ ≤ 1.03 (powers 6, 9, −8, 16); strips up to c = 1.02; boxes (6, 9, −4) | all; 231 371 cells for the boxes | 1300 cells in (c,w₀); none uncovered |
| 8 | c < 1.43, w₀ < 4.9 | corner c ≤ 1.002, w₀ ≤ 1.03 (powers 7, 10, −10, 20); strips up to c = 1.02; boxes (7, 10, −4) | all; 1 064 125 cells for the boxes | 2700 cells in (c,w₀); none uncovered |

The a priori ranges are proved as in Section 4 of the report on part A2 (r ≤ 1 and (2.3) for c; w₀ ≤ R³ ≤ (R/r)³). The covering for n = 5: for a cell [c_a,c_b]×[v_a,v_b] each certificate contains an explicit interval of o (for a band: r_i²/A(c_a,v_a) ≤ o ≤ R_i²/B(c_b,v_b) and o ≥ w_l/v_a³; for a strip or the corner: o ≤ w_m/v_b³), and the union of these intervals contains all o ≥ 1 with r < 1. Files: `n5/` (certificates), `certs_n7.txt`, `near_n7.json`, `strips_n7.txt`, the same for n = 8; outputs `verify_n*.txt`, `cover_n*.txt`. The verification takes about 30 s (n = 5, three cores) and one to two minutes (n = 7, 8, two cores).

*Additional tests* (evidence only). `test_direct.py` writes the integrand down without the elimination of y, z, s and without the other programs, and evaluates it at random admissible numbers: n = 5, 566 certificates, 17 961 triples (c,v₀,w₀), 449 024 points, largest value −2.8·10⁻⁴. The identity for the mean of I was tested for n = 4, …, 8 in part A2.

md5: `n5/slabs_n5.txt` b1f41d85a2c8a6cf34f31b5e039592a4, `n5/bands_n5.txt` 5bc9bc4f1d6af1fd0f379ac21de07904, `n5/corner_n5_1.002_1.02.json` 895e2cca949682bc34b4237bb00a1093, `n5/strips_n5.txt` fd5e1629c6f0010a10c8fbfe2a94df68, `certs_n7.txt` 5d54cfc5b17928f7094a796449847590, `near_n7.json` 996eb3f9d638762bfa0d9e35adfe4085, `strips_n7.txt` b286db83d28bc59062416bcd1010d967, `certs_n8.txt` c3122f66794061410347070084a2585a, `near_n8.json` 95109b3e5c22353b3ef069e460381d69, `strips_n8.txt` cfb6f4756ce64aceb2935bc3185ca916.

## 5. Proof of Theorem 1′

Let K ⊂ ℝⁿ, n ∈ {5,7,8}, satisfy the hypothesis. The hypothesis is invariant under linear maps, so we may assume the position and normalization of Section 3. The numbers (c,v₀,w₀) lie in the a priori ranges, so they belong to one of the certificates. For a box, strip, slab or band the mean of I is ≥ 0 by (3.1) of part A2, Proposition 2 of part A2, Lemma 1 and the positivity of the matrices, while I < 0 almost everywhere: a contradiction. So the parameters belong to the corner, and K is a ball. The original body is an ellipsoid. ∎

## 6. Remarks

1. *Where the hypotheses are used.* The equation: h = c/b with b = Rp, the constancy of q, (2.3). Convexity: Lemma 1, Proposition 2 of part A2, the bounds for h, y, s. Symmetry: ρ and h are even, central sections.
2. *Imported theorems:* as in the report on part A2 (Brunn–Minkowski, Blaschke–Santaló, Theorem B (B1) of `busemann-petty-5-r3`, Proposition 2 of `constructor_A.md`, the multipliers of the spherical Radon transform).
3. *What comes from the hints (n = 5):* that B has to be positive definite and is compensated by Lemma 1, the pairs (a,κ) = (1,1), (−3,1), (−8,1), (1,2), (−5,2), (1,3), and the powers 4, 7, −3, 12. That the inequalities of part A2 alone are not enough near the ball for n = 5 I had found before; I had also added Lemma 1 with other pairs, without success. *Own:* slabs, bands, the use of o = w₀/v₀³, the check near the ball, all numbers.
4. *Is the statement trivial?* No: the ball satisfies all conditions with equality, so a strict certificate cannot exist at c = v₀ = w₀ = 1. In the plane the statement is false (Radon curves).
5. *Limits.* The proof depends on the correct rounding of the basic operations in double precision and on the programs named above. They were not compared with the constructor's programs.
6. *Literature* (arXiv interface, 16:21 PT, after the proofs): the latest entries on the Busemann–Petty problems concern comparison problems (for example arXiv:2612.32832, 2608.29505, 2608.05621); none treats Problem 5. No text from a public copy of this repository was seen.
