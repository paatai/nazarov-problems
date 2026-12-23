Curated by Paata Ivanisvili

# Second independent check: two-weight T1 theorem for the vector Riesz transform (N017)

Started Monday 21 December 2026, 21:58 PT; final version Tuesday 22 December 2026, 00:01 PT. The verdict and Sections 1–5 were written before the first check (`catalog/recheck/sweep2_A.md`, block N017) was read; Section 8 compares.

## 1. Verdict

**The proof is complete and correct as far as I can see.** Every section that is needed for Theorem 3.1 and for Theorem 1.1 was read line by line and every estimate was re-derived. No gap was found, and no correction is needed that changes a statement.

Answer to the question of the task: **yes.** For the *vector* of Riesz transforms, p = 2, every n ≥ 1 and arbitrary positive Radon measures (common point masses allowed), the paper gives a real-variable characterization: the uniform norm of the truncations is comparable with the sum of the two local testing constants on indicators of cubes. The one-tailed A_2 conditions (with holes) are consequences of the tests, so they may be listed or omitted.

For the sheet N017 as a whole: **PARTIALLY SOLVED.** General Calderón–Zygmund operators, p ≠ 2, and an analogue of the Cotlar–Sadosky criterion are not treated in the paper.

Reservation: the source is an unrefereed preprint, three days old. Two checks inside one project do not replace refereeing.

| Section | Checked? | Result |
|---|---|---|
| 1 Introduction (examples, definitions) | checked | correct |
| 2 Preliminaries: Lemma 2.1, (2.1)–(2.3), Lemma 2.2 | checked completely | VALID |
| 3 Theorem 3.1, Proposition 3.2, (3.3) | checked completely | VALID |
| 4 Matrix Carleson lemma, (3.4) | checked completely | VALID |
| 5 Random grids, absorption, end of proof of Theorem 3.1 | checked completely | VALID |
| 6 Proposition 6.1 (d = 0), transverse cubes, Lemma 6.2 | checked completely | VALID |
| 7 Proposition 7.1 (positive operator near a graph) | checked completely | VALID |
| 8 Norm estimate (6.3) for a smooth graph | checked completely | VALID |
| 9 Lemma 9.1, extension of graphs, end of proof of Proposition 6.1 | checked completely | VALID |
| 10 Proof of Theorem 1.1, sharp truncations | checked completely | VALID |
| 11.1 Fractional Riesz transforms (0 < α < n) | checked (all changes that are written out; the unchanged parts were only re-run with the exponent s) | VALID |
| 11.2 Applications | not checked (not needed) | — |

## 2. Source and provenance

J. Li, C.-Y. Shen, A. Volberg, B. D. Wick, *Two-weight T1 theorem for the Riesz transform*, arXiv:2612.32079v1 [math.CA], submitted 19 December 2026, 66 pp.; only version on 21 December 2026. Preprint, not refereed, no journal given. Automated assistance disclosed by the authors (discussion of intermediate arguments, checking of calculations, exposition). TeX source and PDF were read; the numbers below are those of the PDF.
Reception: no objection, comment or withdrawal found (web and arXiv searches, 21 December 2026). Earlier special case by three of the authors and E. T. Sawyer: arXiv:2610.16123 (one measure on a C^{1,Dini} curve).

## 3. Match with the question

*Theorem 1.1 (verbatim).* "For every n ≥ 1 and every pair of positive Radon measures σ, w on R^n, possibly with common point masses, 𝔑 < ∞ if and only if T_0 + T_0^* < ∞. Moreover, 𝔑 ∼ T_0 + T_0^* ∼ T_0 + T_0^* + √A + √A^*. The constants depend only on n and χ." Here K(z) = z/|z|^{n+1}, K_τ(z) = χ(|z|/a)χ(b/|z|)K(z), 𝔑 = sup_τ‖T^τ_σ‖_{L²(σ)→L²(w)}, T_0 = sup_{τ,Q}‖1_QT^τ_σ1_Q‖_{2,w}σ(Q)^{−1/2}, T_0^* its dual, A = sup_Qw(Q)∫_{Q^c}(ℓ(Q)+|y−c_Q|)^{−2n}dσ(y), A^* its dual.

*Theorem 3.1* is more general: for every real kernel k supported in a ≤ |x−y| ≤ b with the size and difference estimates and with a Taylor-type approximation of order n+1, ‖T‖ ≤ C(n,C_0)(𝒜_2+B_T+B_{T^*}), where B_T, B_{T^*} are the *full* tests ‖T(p1_Q)‖/‖p1_Q‖ on polynomials p of degree ≤ n.

*Against the sheet.* Verbatim question (a): "For such operators no 'real variable' necessary and sufficient condition is known"; (b): "find a necessary and sufficient condition on the weights u and v such that a Calderón–Zygmund operator T: L^p(u) → L^p(v) is bounded". Answered by the paper: T = vector of Riesz transforms, p = 2, all measures; for n = 1 a new proof for the Hilbert transform. Not answered: a single Riesz transform and other scalar kernels, other elliptic kernels (Theorem 3.1 gives a criterion with polynomial tests, not stated by the authors), p ≠ 2, the Cotlar–Sadosky analogue.

## 4. Table of the proof

Notation of the paper. 𝒜_2 = √A+√A^*, 𝒯 = T_0+T_0^*, M(Q) = (w×σ){x ≠ y in Q}, w°(Q) = w(Q) minus the largest w-atom in Q.

| Item | Verdict | What was re-derived |
|---|---|---|
| (2.1) M(Q) ≤ C𝒜_2²ℓ(Q)^{2n} | VALID | Median m of x_i for w on Q; the two translated closed cubes Q^± have w(Q^±) ≥ w(Q)/2, and A for them gives w(Q)σ(Q∖F) ≤ CAℓ^{2n}; F lies in both, so A^* gives σ(F)w(Q∖F) ≤ CA^*ℓ^{2n}. The two products cover {x_i ≠ y_i}. Sum over i. |
| Lemma 2.1, Step 1: M(Q) ≤ C𝒯²ℓ(Q)^{2n} | VALID | With c the σ-barycentre of Q, ∬|x−y|² = σ(Q)∫|x−c|²dw+w(Q)∫|y−c|²dσ ≤ nℓ²M. Oddness gives ∬(x−y)·K_τ = ∫(x−c)·T1_Q dw+∫(y−c)·T_w1_Q dσ ≤ √n𝒯ℓ√M; Fatou and |x−y|^{1−n} ≥ (√nℓ)^{1−n}. M is finite (Radon). Exact form √M ≤ n^{n/2}𝒯ℓ^n tested on 12000 random atomic pairs, n = 1, 2, 3 (largest ratio 0.55). |
| Lemma 2.1, Step 2 (the tails) | VALID | Groups of cubes P_i = 2^iQ with σ(P_j) ≤ (1+δ)σ(P_i). Near indices (at most four): M(P_{k+1}). Middle indices: for x ∈ J∩W_k, y ∈ P: e·(x−y) ≥ 3r/8, so |T1_P| ≥ c_nσ(P)r^{−n}, while |T(1_B−1_{3J}−1_P)| ≤ C_nδσ(P)r^{−n}; tests on B and on the 3J (bounded overlap, 3J ⊂ B∖P). One truncation serves all J. Geometric series over the groups. No use of N < ∞. |
| Rotated cubes, balls; (2.2), (2.3) | VALID | (2.2) is a Hilbert–Schmidt bound s^{−2n}M(B) for pairs of cubes of side s. (2.3): λ changes by at most a quarter of itself, so boundedly many annuli for each dyadic size of λ. |
| Lemma 2.2 (kernel max(|x−z|,|y−z|)^{−n}) | VALID | Neighbouring annuli: Hilbert–Schmidt and M. Separated: u_kΣ_{j≥k}v_j ≤ C𝒜_2² ⇒ Σ_{k≤m}v_ku_k² ≤ C𝒜_2²u_m (grouping by the size of u_k), then Carleson. y = z or x = z is covered by the separated case. |
| Theorem 3.1, statement; K_{τ,i} satisfies it | VALID | Derivatives of the two cut-offs are O(|v|^{−j}) uniformly in a, b; Taylor polynomial of degree n at x_0. |
| Π_j for singular moment matrices | VALID | P(S) ⊂ P(Q) for Q ⊂ S (far cubes have far subcubes) gives nested closed subspaces of L²(σ); so Π_iΠ_j = Π_i, i ≤ j, and E_jΠ_j = E_j. Only the restriction of p_Q to L²(σ|_Q) is used. |
| Outer part V_{j,k} of (3.3) | VALID | a_j/R_{jk} = 2^{−h/2}2^{−(1−γ)(j−k)}; |x−y| ≥ 2 diam J from (3.2) with k = j; orthogonality in k for fixed j−k. |
| (3.5), (3.6) | VALID | Abel summation: coefficient of a_{P,Q} is f_P. (3.6): b_{S,Q} = B[Q](1_ST1_S), orthogonal ranges. |
| (3.7) D(Q)w°(Q) ≤ C𝒜_2² | VALID | The dyadic tail is smaller than the true tail; the term Q itself is paid by σ(Q)w°(Q) ≤ M(Q). This is where common atoms matter, and w° is needed exactly here. |
| (3.8) (replaces the energy condition) | VALID | Taylor remainder with q(x_0) = k(x_0,y), x_0 the largest w-atom of J ⇒ factor w°(J); a_j^{n+1}(Up_j^γp_{i+1}^{1−γ})^{−2n−1} = 2^{2n−h/2}p_j^np_i^{−2n} since (2n+1)γ = 1. Measurability in y is by continuity of B_Jk(·,y). |
| (3.9), (3.10) | VALID | Square (3.8), superadditivity of w° over disjoint cubes, then (3.7). Decay 2^{−2nk} in both. |
| (3.11) (regular / non-regular cubes) | VALID | m_C = σ(C)+2^{−2n}m_P, Σ_Cm_C = σ(P)+2^{−n}m_P, Cauchy–Schwarz: Σ_Cν(C) ≥ ν(P)/(ρ_P+2^{−n}) ≥ (4/3)ν(P) if ρ_P < 2^{−2n}; telescoping up to the stopping cubes, where ν ≤ σ. The factor 4/3 needs 2^{−2n}+2^{−n} ≤ 3/4, true for n ≥ 1 (equality for n = 1). |
| (3.12) | VALID | a_{P,P} = b_{S,P}−Σ a_{A_1,P}; all A_1 between P and S are non-regular, so (3.9) and (3.11) apply; Minkowski in the generation gap. |
| (3.13), Steps 3, 4; (3.3) | VALID | Telescoping over regular cubes gives the coefficient f_{R(P)}. R(Q) ⊂ S iff Q ⊂ S for regular S. The functions g_R are orthogonal, have mean 0, f_P−f_R = ⟨g_R⟩_P on 𝒞_R; Carleson is applied on each 𝒞_R separately. Terms with σ(P) = 0 vanish. Identity (3.13) and (3.11) also tested numerically. The abstract inequality behind (3.3) was tested by a cone program (Section 6). |
| Lemma 4.1 | VALID | S_Q ≤ M_Q ⇒ ker M_Q ⊂ ker S_Q, equal ranges; the variational formula for F_Q(λ) and additivity of u_Q, M_Q give Σλ‖C_Qz_Q(λ)‖² ≤ ‖f‖²; det(I+λD)C_Qz_Q(λ) is a polynomial in λ of degree < rank, so its value at 0 is controlled by the λdλ-average. It also follows directly from the published theorem of Culiuc and Treil (Theorem 1.1) with W = VV^Tσ. |
| (4.1) near / far cubes | VALID | Near cubes: Lemma 4.1 for P_n(u) with C_Q = 0 on far cubes (nothing to test for far S). Far cubes: Lemma 4.1 below each maximal far cube. |
| (4.2), (4.3) | VALID | (4.3) is a second use of Lemma 4.1 (for p ∈ P(S) the maps are martingale differences of p1_S). (4.2): mean zero on cubes of side s = 2^{−k}p_j, distance ≥ Up_j ⇒ gain U^{−1}2^{−k}. The expansion h_j = ΣD_{j+k}Π_jf converges in L² and T is bounded for fixed truncation. |
| Section 4.2, (3.4) | VALID | For f = p1_S: Π_jf = f below S, so C_Q c_Q(p) = B[Q]Tf−B[Q]TE_jf−B[Q]T(1_{Q^c}h_j); full test, (3.3), (4.2) give the hypothesis of (4.1). The *full* polynomial test is used only here, for cubes of comparable size, and for the projections Π_0. |
| Section 5: a priori finiteness | VALID | ‖T‖ ≤ C𝒜_2(1+log(b/a)) < ∞ for fixed a, b by (2.2). |
| Section 5: probability | VALID | For a cube J of the w-grid, ξ_w fixed, ξ_σ is uniform modulo p_k, so P(J bad) ≤ nΣ_k(a_j+2Up_j^γp_k^{1−γ})/p_k ≤ δ_h; symmetric for the σ-grid. f^b depends on both grids, but E_{ξ_w}‖f^b‖² = ΣP(I bad)‖Δ_If‖² with ξ_σ fixed. No independence of f^b and g^b is used. |
| Section 5: absorption | VALID | E|⟨TΠ_Nf,Π_Ng⟩| ≤ (C_h𝓑+2√δ_h‖T‖)‖f‖‖g‖; good parts are estimated for every fixed pair of grids; N → ∞ uniformly in the translations; then h is fixed depending on n, C_0 only. All pairs are covered: |i−j| ≤ h, and the two cases of ratio ≥ 2^{h+1}. |
| Proposition 6.1, d = 0 | VALID | m ≠ 0 ⇒ |x−z|, |y−z| ≤ (1+θ^{−1})r for the nearest point z; Lemma 2.2; at most N points, uniformly in the family. |
| (6.4), transverse cubes | VALID | ν_i·e = n^{−1/2} and slope ≤ 1/(10√n) ⇒ derivative ≥ 1/(2√n) along e_1; hence Γ∩F is a graph over R^{d−1} (one point if d = 1), and the distance estimate with 1+4√n. |
| Lemma 6.2 | VALID | (6.6), (6.7) with M = 4C_face+8; region s ≤ Mt is an operator (2.3); in s > Mt the segment argument excludes x ∉ D; cubes A of side 16θl with the *original* axes, A ⊂ D, overlap bounded. (6.8): |q| decreases along the signs of its derivatives, so |q| ≤ inf_A|q| on a box of side ℓ(A), and norms of polynomials are equivalent; the zeros of the derivatives are needed for this. Only local indicator tests are used. For d = n it needs Proposition 6.1 for dimension n−1. |
| (7.2) | VALID | Averaging over translated grids in R^d (probability ≥ 2^{−d}); for fixed k the sets F_{I,k} are disjoint; ∫m_J(x)dw ≤ M(Q_J); Σ_{J⊂I}ℓ(J)^n ≤ 2ℓ(I)^n because d < n. |
| (7.3) | VALID | N_x·(x−y) ≥ t_x−t_y−C_2|u_x−u_y|²/(2L) (N_x is normal to the graph at Φ(u_x)); three terms: (6.5) with q = 1, (7.2), and Σs_j/L < ∞. Test on local cubes only. The pointwise inequality was tested numerically. |
| (7.4), (7.5) | VALID | (7.4): region r ≥ c_0T_{xy} by the dual of (7.3); region r < c_0T_{xy}: t_x ∼ t_y ∼ 2^j, annuli, factor 2^{−nk}. (7.5): only 𝒜_2, exponent n+1 against 2^{nj} cubes. |
| Section 7.4 (positive operator, diagonal removed) | VALID | Grouping by the smallest common cube; ancestors on J×J are Hilbert–Schmidt; stopping cubes for η and w; each F meets at most two B (π_gF and π_g of its parent), and conversely; disjoint case by (7.7). |
| Proposition 7.1 | VALID | Duality for the term with t_x; averaging over grids; monotone convergence. |
| (8.1), (8.2) | VALID | r ≤ 8T_{xy}: both kernels are O(r^{−n}); r > 8T_{xy}: all cut-offs are 1 and the segment from x−y to Z stays at distance ≥ 3r/4 from 0. Tested numerically. |
| Section 8.2 (tests for k_τ) | VALID | Near cubes: Lemma 6.2 and (8.2). Far cubes: k_τ ≠ 0 ⇒ r > ℓ(D)/2, Hilbert–Schmidt by M(4D) and the tail; so every f ∈ L²(σ|_D) is allowed. Antisymmetry of k_τ gives the adjoint. |
| (8.3), (3.1) for k_τ | VALID | Rescaling by s_0 = |Φ(u_x)−Φ(u_y)| ≤ b ≤ L; the cut-off χ(s/t) is smooth in h because it is 1 for |h| ≤ s/2. For near J and dist(y,J) ≥ C_0ℓ(J), k_τ(·,y) depends on u_x only, so the Taylor polynomial lies in P_n(u). |
| Lemma 9.1 | VALID | Cell decomposition with the parameters first; finitely many planes V_j; graphs over open cells on which all derivatives up to order n+2 have constant sign; E = lower-dimensional pieces and frontiers, closed, dim ≤ d−1 (frontier inequality, 4.7 of van den Dries–Miller; 4.2 and 4.4 for cells and uniform bounds; checked in the source). e(z) ≤ 2ρ. Higher derivatives by monotonicity of |∂_iF| on a segment and induction. |
| Extension of the graphs | VALID | Semialgebraic cut-off of class C^{n+2}; product rule; ε small depending on n only. |
| Section 9.2 | VALID | (9.3) for z(x) on the i-th graph and |x−z_i| < R_i/256; b_i = min(b,16θR_i) ≤ L_i; decomposition (9.4), two terms of type (2.3); balls Y_i have bounded overlap because e ∼ R_i on Y_i. |
| Circularity | none | For a family of sets of dimension ≤ d only finitely many families of dimension ≤ d−1 are used (the sets B of Lemma 6.2 for finitely many graph families, and the sets E). Section 7 uses Lemma 6.2 with b = 48√nL > L, which is allowed because Lemma 6.2 does not use (6.3). |
| Theorem 1.1 | VALID | Lemma 6.2 with d = n and B = faces ∪ zero sets; Theorem 3.1 for each component; Lemma 2.1. Necessity: T^τ_w = −(T^τ_σ)^* componentwise. |
| Remark 10.1 (sharp truncations) | VALID | Layer-cake formula for the cut-offs, and (2.2) for the difference. |
| Section 11.1 | VALID | Second moment argument and halving of cubes for M(Q); γ = 1/(s+n+1); m_P with exponent n+s, Σ_Cm_C = σ(P)+2^{−s}m_P; the inequality p_I ≤ 2√D_I(√D_I−Σ√D_C) for rectangles off the diagonal replaces the geometric series. |

## 5. Points attacked, with the answers

1. *Tails of cubes:* Lemma 2.1 is correct and does not use N < ∞ or any regularity of the measures.
2. *Common point masses:* they enter only through M(Q) and w°. The choice of x_0 in (3.1) at the largest atom removes that atom because B_J annihilates constants and q(x_0) = k(x_0,y). In Sections 7 and 8 the factor m_I(x) = σ(F_I∖{x}) and the smallest common cube do the same.
3. *Energy:* it is not needed since B_J has n+1 vanishing moments; the price is the *polynomial* test for the σ-side. The sum over ancestors is estimated inside the norm by the test on S (3.6), never term by term.
4. *Regular cubes:* chosen from σ alone, not from f. The Carleson sum over all non-regular cubes can diverge (Remark 3.3); the proof uses it only between consecutive regular cubes.
5. *Bad cubes:* a priori finiteness holds for each fixed truncation; the probability argument is correct for two independent grids.
6. *Constants:* the same τ is used in all steps, or tests with other τ, which are allowed because T_0 is a supremum over τ. No constant depends on a, b.
7. *Known examples:* no conflict with the examples in which energy conditions fail although the vector Riesz transform is bounded (Sawyer, Shen, Uriarte-Tuero, IMRN 2021), nor with the failure of the T1 theorem for p ≠ 2 (orthogonality is used everywhere).

*Remarks for the authors (no gap):* (i) Theorem 3.1 does not say whether cubes are closed; the proof uses only cubes with null boundary, so tests on closed cubes suffice. (ii) "The two measures interchanged" in Proposition 6.1 and Lemma 6.2 means T_{w,λ} with the cut-off in the output variable, not the adjoint; the text says so only in Section 8. (iii) S denotes a cube and S_Q a matrix in Section 4; A denotes a constant and a cube in Section 6. (iv) The uniformity in the family deserves one formal sentence: the induction hypothesis is the statement for *all* semialgebraic families of dimension ≤ d−1.

## 6. Numerical tests (evidence only, no part of the proof)

Scripts in `targets/two-weight-t1-corollaries/code_audit_A/` (one process).
- `part1_checks.py`: Lemma 2.1, Step 1, in the exact form √M(Q) ≤ n^{n/2}·(tests on Q)·ℓ^n (largest ratio 0.55, 0.43, 0.23 for n = 1, 2, 3); (3.11) on random strongly non-doubling trees (largest value 0.52, bound 3); the identity (3.13) and the exponent in (3.8) (rounding errors only); (6.8) (largest sup_A|q|/inf_A|q| 1.41); the inequality with the normal vector before (7.3) (no violation); (8.2) (largest quotient 3.9).
- `core_socp.py`: the abstract inequality behind (3.3) for n = 1 (hypotheses: (3.8), (3.6) and D(Q)w°(Q) ≤ 1; unknowns: all a_{P,Q} and f), maximized by alternating cone programs. Tree depth 1, …, 8: the largest norm found is 1.24, 1.37, 1.48, 1.56, 1.62, 1.67, 1.71, 1.75 for the uniform measure, about the same for five other families (at most 1.74 at depth 8), and 1.53, 1.60, 1.63, 1.67 at depth 3, 4, 5, 6 for measures found by hill climbing. The increments decrease; no sign of a logarithmic growth that a missing Carleson estimate would give.
- `t1_search.py 2`: vector Riesz transform, n = 2, atomic measures on Cantor dusts with 4, 16, 32 points per measure (also with all atoms common), masses optimized by gradient ascent: 𝔑/(T_0+T_0^*) ≤ 0.99, no growth with the number of levels.
- `t1_search.py 1`, `4`: Theorem 3.1 combined with the reduction for n = 1 (see `audit_hostile_A.md`), five elliptic and four degenerate kernels on the line, up to 80+64 atoms: the quotient N/(𝒜_2+tests) is at most 0.56 and does not grow with the number of levels.

## 7. Gaps and repairs

None. (Small remarks for the authors: end of Section 5.)

## 8. Comparison with the first check

The first check (batch A of the second sweep, 21 December 2026) has the same verdict: "PARTIAL – NEW RESULT"; Theorem 1.1 answers the case of the vector Riesz transform, p = 2. It re-derived Sections 2–5 and *followed the argument* in Sections 6–10. This check re-derived Sections 2–10 and 11.1 completely. No contradiction between the two. Differences: (i) Sections 6–10 now have a complete check; (ii) here the matrix embedding is also traced to the published theorem of Culiuc and Treil; (iii) numerical tests of the core inequality; (iv) the first check derived three corollaries for other kernels; they are audited in `targets/two-weight-t1-corollaries/audit_hostile_A.md`, where two of them are strengthened.

## 9. Proposed text for the sheet

```latex
\item \emph{Vector of Riesz transforms, $p=2$, arbitrary measures (December 2026, unrefereed preprint; proof checked twice in this project, no gap found).}
Li, Shen, Volberg and Wick \cite{LSVW}: for every $n\ge1$ and all positive Radon measures $\sigma,w$ on $\mathbb R^n$ (common point masses allowed), the truncated
Riesz transforms are uniformly bounded from $L^2(\sigma)$ to $L^2(w)$ if and only if the two local testing conditions
$\|\mathbf 1_QT_\sigma\mathbf 1_Q\|_{L^2(w)}\le C\sigma(Q)^{1/2}$, $\|\mathbf 1_QT_w\mathbf 1_Q\|_{L^2(\sigma)}\le Cw(Q)^{1/2}$ hold for all cubes $Q$; the one-tailed $A_2$ conditions
follow. No energy, doubling or dimension hypothesis is needed. For $n=1$ this is a new proof for the Hilbert transform.
\item \emph{What remains.} General Calder\'on--Zygmund operators (including a single Riesz transform) and arbitrary measures; $p\ne2$; a Cotlar--Sadosky type criterion.
```
In the item "What remains" of the present sheet delete "Riesz transforms" for p = 2. Bibliography: [LSVW] J. Li, C.-Y. Shen, A. Volberg and B. D. Wick, *Two-weight T1 theorem for the Riesz transform*, arXiv:2612.32079v1 (19 December 2026), preprint.
