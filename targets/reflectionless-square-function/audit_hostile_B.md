Curated by Paata Ivanisvili

# Hostile audit B of `constructor_A.md` (reflectionless measures for the s-Riesz transform; N052(a), N055, N047)

**Object:** `constructor_A.md`, md5 5b7bfee3ee863cacacdef634796fd4ee. Started 22 December 2026, 02:42 PT; first full version 04:07 PT; final version 04:33 PT (second reading of all proofs; the changes are listed in Section 6).
`audit_hostile_A.md` and all `blind_*` files were not opened.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Theorem 4 (cubic identity, multiplier, positivity) | **VALID** |
| Theorem 1 (N052(a) for 1 < s < 4/3, d ≥ 3) | **VALID** |
| Theorem 2 (growth and dimension, N055), parts (a), (b), (c) and the ranges for Question 10.4 | **VALID** |
| Theorem 3 (maximum principle, N047, 1 < s < 4/3) | **VALID** |
| Theorem 5 (a) (s = 4/3 and 4/3 < s < 4/3+η_d), (b) (estimate with respect to 2-planes) | **VALID** |
| Lemmas A, B, C; B.5 (the set of admissible s is open); Proposition 10.1 (conditional); 10.1, 10.2 (obstruction) | **VALID** |

No gap and no wrong formula was found that touches a claim. The two remarks in Section 6 are about credit and one sentence on a sheet; neither is needed for the truth of a theorem.
All results rest on four facts from [JN18] and one lemma of [EN18]; these were compared with the sources (Section 5).

## 2. Theorem 4 and Section 3

Everything was derived again.
- **(a)** Only the antisymmetry of (w(y)−w(x))|y−x|^{−s−1} and absolute convergence (s < d, s′ < d) are used. No positivity, no hidden growth condition.
- **(b)** The exponents 1−s′+σ = 1−κ/2 and the factor e^{(−1+κ/2)τ}; decay of α like e^{−(1−κ/2)t} at +∞ (needs κ < 2) and e^{κt/2} at −∞ (κ > 0 is needed only for l = 1); integrability of α and α_t near y = z needs s′ < d. (3.2) from Hecke's formula used three times. **Continuation:** for l ≥ 1 both sides are analytic in 0 < Re θ < s′, and σ < s′. For l = 0 the only pole in 0 < Re θ < s′+1 is θ = s′−1; for s′−1 < Re θ the pole term equals −|S|∫_0^∞, which is exactly the subtraction of w(x). The constant c(d,s,κ) is right.
- **(c)** (3.4), (3.5); a_l ≥ −1/2 gives T(a_l)+T(a_l+1) ≤ π, also for l = 0, κ → 0; the cases M ≤ 2 and N ≤ 2; the case d ≤ 11 with Chebyshev's inequality. g(11) = 0.104805… > 0, and g is decreasing.
- **(3.6), uniformity in κ:** the only dangerous point is l = 0, κ → 0, where a_0 → −1/2 and θ_0 → π. There 1−θ_0/π is of the exact order ξ, because E_0/η → Ψ(a_0+2)+Ψ(a_0+M+N)−Ψ(a_0+M)−Ψ(a_0+N), which is continuous and positive on the closed interval [0,κ_1]. At the other end a_0 ≤ −(2−κ_1)/4 stays away from the pole at 0. So c_l does not depend on κ. The constants c_l tend to 0 as l → ∞; this is harmless, since only finitely many ψ_i are used.

*Own numerical tests* (`code_audit_B/`, own code):
1. `multiplier_check.py`: (3.1) computed from the definition of α for 40 random (d,s,κ,l,ξ), d in {3,4,5,7}: relative error at most 7·10^{−14}.
2. `endtoend_nonradial.py`: Q_0(ρ) from its definition against the spectral formula, for sums of off-centre Gaussians in R^3 without symmetry, and for signed densities, five pairs (s,κ): relative difference at most 3·10^{−14}.
3. `positivity_scan.py`: about 19 000 random triples (d,s,κ) in the ranges of (c), 16 values of l up to 80, 10^{−5} ≤ η ≤ 10^4: no violation; the smallest normalized value of π−θ_l for d ≤ 11 is 0.1048 = g(11), at d = 11, s = 5.5, κ = 0, l = 0, as the proof predicts. Control: for d = 12, s = 6, κ = 0 the sign is negative. (3.6) is uniform for κ = 10^{−8},…,κ_1.

## 3. Sections 4–7: Theorems 1 and 2

- **4.2.** Symmetrization, the double mollification in F = K_{s′}*φ_ε*φ_ε*ν, the three regions. The Schur test: p_1 = 1/2−κ/4+λ > 0, p_1+p_2 = κ/2+2λ, 1−p_1 ≥ 1/4, 1+p_2 ≥ 1/2: right, and uniform for κ → 0. The decay exponent satisfies a_κ−κ ≥ 2λ > 0; this is what the induction needs. Atoms are excluded because μ is nice; ∬|a−b|^{1−s}dνdν < ∞ follows from the growth r^s (in (iii), s > 1 is used only to write the integral of the decreasing function |a−b|^{1−s} in terms of θ_ν). Test: `firststep_and_lemmaA.py`, part (I): the quotient of the two sides of (4.3) stays below 0.08 for ε over more than four decades, for a sheet, a Cantor set of three levels and random masses, (s,κ) = (1.2,1.3), (1.2,0.05), (1.32,1.34), (1.6,0.7).
- **4.3, (4.5).** This is the decisive step. V_δ(x)−V_δ(z) was computed again. The two terms with S_δ(z) cancel because ∫[K_δ−K_ϱ](z−y)dμ(y) = S_δ(z)−S_ϱ(z) and B(z,ϱ) ⊂ {|y−x| < 2ϱ}; what remains is S_ϱ(z), bounded by (F1), uniformly in δ. No cancellation is assumed. (F3) is applied to the components of χ_R²F, which is Lipschitz for fixed ε. The pairs with |x−z| < δ contribute O(δ^s log(1/δ)). Test: `commutator_check.py`. The proof of (4.5) uses only (F2), so (4.5) can be tested for every finite measure with S_δ = R^s_δμ + const. For four families of multi-scale point masses in R^3 (a plane, a line with a plane, a Cantor set, a random self-similar set), s = 1.05, 1.25, 1.6, 8400 pairs (x,z), δ/|x−z| from 1 down to 10^{−6} and |x−z|/R down to about 10^{−3}, the quotient of the two sides is at most 1.5 and does not grow as δ → 0 or |x−z|/R → 0.
- **4.4, 4.5.** (b): both parts, exponents of η. (c): S_T → 0 along a sequence T_j of doubling radii, then for all radii; the two Hardy inequalities (weights r^{2−κ} and r^{−κ}, constants 2/(2−κ) and 2/κ, so C_κ depends on κ; this is stated); the powers of C_1 and R.
- **5.1–5.4.** The composition D′D is the translation by (1−1/λ_0)(y′−y). Atoms: excluded in 5.1 by (5.1) itself, in 5.3 by the lower bad pairs (condition (iii)), and there only s > 1/4 is used. (NI) is used on the closed interval [0,κ_1], including κ = 0. The exponents ±1/4 of the bad pairs give convergent integrals, uniformly in κ. (5.2) is used with the right centre each time.
- **6.2.** The integration of (6.1) against ε^{γ−1}dε: left side γ^{−1}[X+ε_2^γH(ε_2)], right side at most (2γ)^{−1}[…]; X < ∞ is the hypothesis, H(ε_2) > 0. The first step κ = γ_0/2 needs only Φ ≤ m, and it needs that C_0 does not depend on κ; this is the case (3.6, 4.1, 5.4). **No a priori information at small scales is hidden.**
- **6.3, 7.1.** For s < κ_1 < 2(2−s): s+κ_1 < 4−s < 3 ≤ d, (P) by s ≤ 3, 1 < s+t/2 < 2 on [0,κ_1]. The lower bound (7.1) does not depend on R. The right side is O(R^{s−κ_1}). Right.
- **7.2, 7.3.** The exponents g(κ), 2k/(3s+3−2k), 2k/3 and the three intervals (roots (1+√97)/6, (1+√17)/2, (5+√217)/6) were computed again; k ≥ 5 is impossible. For 3 < s < 3.288 the condition d ≤ 11 is needed, as stated.

*Consistency.* For non-integer s in (1,d−1) with (P), Lemma 6.2 excludes AD-regular reflectionless measures; this is the known theorem of Vihtilä. For integer s the induction cannot start because of (NI), as it must be, since planes are reflectionless. For 2-planes and 1 < s < 2 the estimate of Proposition 6.3 is not contradicted: they violate only the growth condition at infinity.
*Numerical attack on the lower bound* (`lowerbound_minimize.py`): J_κ/H_κ(0+) minimized over all non-negative masses on a grid of 75 Gaussians in R^3, s = 1.2, 1.3, 1.6, κ from 0.02 to 0.95κ_c: the minima are between 1.0 and 1.8. (Only one or two octaves of scales; evidence, not proof.)

## 4. Section 7B: Theorem 5

- **Lemma A.** The choice of x as centre in ∫X_tX_{2t}dν; the formulas for the two plane integrals of k_t; both are ≤ 0 off L and 0 on L; so for ν ≥ 0 the linear terms can be dropped, and c²∬k_tdH_LdH_L = 0. Factor (1−2^{−τ})^{−1} ≤ C/τ. The hypothesis ∫∫D_ν²r^{2τ} < ∞ is used to subtract. Tested in `firststep_and_lemmaA.py`, part (II).
- **Lemma B.** Step 1: (g2) with r^{2τ} = 2^{2τi}(2^{−i}r)^{2τ} and 2τ ≤ 1/4. Step 2: the rotation of L_k is legitimate, because blocks of spherical harmonics of fixed degree have finite index. Step 3: atoms are excluded by (B.5) (growth 4^i against 2^{i/4}); this is needed, since the measures ν_k are not uniformly nice. That 0 ∈ L′ comes from the terms |U_i(x,tr)|² at x itself. Step 4: (B.7), (B.8); (a) uses (B.4) with the rate o(δ_k²); (b) the cut {|y″| ≥ η}. **(d)**: degrees 0, 1, 1 (normal), 3 were checked. Own test `lemmaB_kernel.py`: on polynomials of degree ≤ 6 the common kernel of the first variations is exactly {ϱ = const} ⊕ {h affine} if harmonics up to degree 3 are used, and it is larger (dimension 14) with degree ≤ 2; so degree 3 is really needed, as in the proof. Step 5: tails T^{−15/4}, T^{19/4−8}; the replacement of 𝓕 by smooth functions; **(B.10)**: the pairing with g = ζf−f^t costs t⁴ per ball, the number of balls is compensated by ν_k(B(p′,8t)) ≈ 64πc_∞t², the averages (B.5) lose only 2^{n/4} = t^{−1/4}, and the term |y″|/t gives the final factor t. Right.
- **Lemma C.** Constants independent of τ: Sections 3 and 4 are applied with κ_1 = κ_c < 2, where (NI) is not needed; Lemma 6.2 (with κ_1 = κ) is used only for finiteness; τ²·C/τ = Cτ is absorbed for τ ≤ τ_0. The bound of J⁰ with κ′ > 2κ_c−2 has a constant independent of κ < κ_c.
- **B.4.** Scaling δ_{λ_j}(x,r) = R_j^{2/3}δ_μ(R_jx,R_jr); the powers cancel exactly at s = 4/3; the limit λ ≠ 0 would be a multiple of H² on a plane, which is not nice at large scales. Right.
- **B.5.** The proofs of [JN18, Lemmas 8.2, 8.4] carry over to variable s_n; the uniform facts listed there suffice (also for s ≤ 1).
- **B.6.** Right. η_d is not explicit.

*Scripts of the constructor.* Seven of the eight scripts in `code_A/` were run again from a copy (all except `lp_flat_null.py`, an experiment for Section 10 that no proof uses). They end without errors and give the values reported in Section 13; all minima in the two minimization scripts are positive. These are numerical checks and not part of a proof.

## 5. Sources compared

- [JN18] (arXiv:1409.8556): Section 4 (definition), (3.16), (3.18), (4.1), Lemma 5.2 with ϕ = 1, Lemma 7.1 (for every x ∈ R^d and every δ, constant depending on s, d, α, Λ), Lemmas 8.2–8.4. The signs in (F2) are right for S_δ = −T̄_{μ,δ}(1). The Riesz kernel satisfies the assumptions with α = 1. No boundedness on L²(μ) is assumed there.
- [JN19] (arXiv:1507.08329): Section 2.3, Question 1.2, Question 10.4 (for all sufficiently large R, s ∈ (1,d−1), μ ≠ 0): quoted correctly.
- [EN18] (arXiv:1701.04500): Lemma 2.2 (0 < s < d−1), proof of Theorem 2.3; for s < 1 it needs the L² bound only because of the theorem of Prat and Tolsa. With Theorem 1 this step is not needed. Section 8 is right.

## 6. Remarks (minor; no theorem depends on them)

- **R1 (credit, Section 5).** The scheme of 5.3–5.4 is known for κ = 0 and should be credited: one removes the balls that are dominated from above or from below by balls of larger density, and treats the others by a blow-up to a measure for which the square functions vanish; such measures are described by planes, and for non-integer s this is a contradiction.
  This is in B. Jaye and F. Nazarov, *On the boundedness of non-integer dimension Calderón–Zygmund operators with antisymmetric kernels*, arXiv:1604.02014 (Theorem 1.1, Sections 4–10), and in B. Jaye, F. Nazarov and X. Tolsa, *The measures with an associated square function operator bounded in L²*, Adv. Math. 339 (2018), 60–112, arXiv:1612.04754 (Theorem 1.1, Section 8). An earlier result of the same type is V. Chousionis, L. Prat and X. Tolsa, *Square functions of fractional homogeneity and Wolff potentials*, Int. Math. Res. Not. IMRN 2016, no. 8, 2295–2319, arXiv:1410.5272 (Theorem 1.1).
  New in 5.4 are the weight r^{−κ}, the moment condition at the exponent σ = s+κ/2 (so the null measures are σ-homogeneous), all spherical harmonics, and the uniformity for κ → 0. The credit paragraph in Section 11 mentions only the choice of balls of almost maximal density. The coefficient δ_ν of Section 7B is of the type of Tolsa's α-coefficients.
- **R2 (sheet text 14.2).** The sentence "An unaudited project note had the exponents …" does not belong on a sheet. Delete it.

*Changes against the first version (04:07 PT).* Two remarks were withdrawn. (i) I had asked for a larger upper limit than 10ϱ in the bound of |Ψ(a+v)−Ψ(b−v)| in 4.2 (i). This was wrong: if |z−a| < 4ϱ then |z−b| < 5ϱ, and the ball B(b,5ϱ) is controlled by the integral over [5ϱ,10ϱ]; the formula is right as printed. (ii) A remark on the wording "the other s in (4/3,d−1)" in Section 9 was unnecessary. The credit in R1 now names the closest sources.

## 7. Novelty

Searched on 22 December 2026 (arXiv: Riesz transform with non-integer, Wolff, maximum principle; reflectionless measures; authors Eiderman, Tolsa; OpenAlex: the works that cite [JN18], [JN19], [EN18], [PT15] and the paper of Chousionis, Prat and Tolsa; two duplicate preprint records could not be queried): nothing on N052(a) or N047 for non-integer s in (1,d−1). The newest related paper, arXiv:2609.32179 (September 2026, rigidity of reflectionless measures), treats only integer dimension. In arXiv:1604.02014 all odd kernels are used; for the Riesz transform alone the authors describe the questions as open. Known: s ∈ (0,1) (Prat–Tolsa), s ∈ (d−1,d) (Jaye–Nazarov), AD-regular measures (Vihtilä), totally lower irregular measures in codimension less than one (Eiderman–Nazarov–Volberg).
**Theorems 1–5: NEW AS FAR AS WE CAN TELL.** Theorem 3 is a corollary of Theorem 1 by the argument of Eiderman and Nazarov; that the set of admissible s is open is a consequence of the lemmas of [JN18]. Both are said in the report.

## 8. Accepted wording for the sheets

The texts 14.1–14.3 are accurate and do not overclaim, with R1 and R2. For R1, add to "Novelty and credit" in 14.1: "The comparison of densities with square functions by compactness follows the scheme of Jaye and Nazarov (arXiv:1604.02014) and of Jaye, Nazarov and Tolsa (Adv. Math. 339 (2018)); see also Chousionis, Prat and Tolsa (IMRN 2016)." In particular: N052(a) is answered for 1 < s < 4/3+η_d, d ≥ 3, with a non-explicit η_d > 0; it stays open for the other non-integer s in (1,d−1). N047 the same. N055: positive answer for all large R only in the three ranges of s, and along a sequence of radii for the non-integer s with (P). After the blind reconstruction the label "claimed, audit pending" may be replaced by "verified — partial".
