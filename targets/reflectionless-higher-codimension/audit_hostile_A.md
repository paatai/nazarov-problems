Curated by Paata Ivanisvili

# Hostile audit A: `reflectionless-higher-codimension` (N051, N052(b), 2 <= n <= d-1)

Audited file: `constructor_A.md`, md5 155356b7b1629b2feb2654d17df8f5ab. Work: 22 December 2026, 03:23–03:53 PT. FINAL VERSION (two complete readings; item 2 of Section 8 was added at 03:58 PT, nothing else changed after 03:53 PT).
Of the `blind_*` files of the target I opened only `blind_statements_A.md` (allowed). Notation as in the audited file: Σ = supp μ, S = singular set, u = potential, 𝓡 = 𝓡(d,n,c_0,C_0).
[A], [A2] = `targets/constant-potential-flat/constructor_A.md`, `constructor_A2.md`; [P] = `paper/flat-reflectionless-measures/main.tex`; [RSF] = `targets/riesz-square-function/constructor_A.md`.

## 0. Verdicts

| Claim | Range | Verdict |
|---|---|---|
| Theorem 1 (u is (n+1)-plurisubharmonic; equality case) | all 2 <= n <= d-1 | **VALID** |
| Theorem 2 and Corollary 5.3 (quasi-minimality modulo 2) | all | **VALID** |
| Theorem 3 (criterion with two subharmonic functions) | all | **VALID** |
| Theorem 4 (codimension two) | d = n+2 | **VALID**; the half-space part of (ii) follows from verified results of the project (F4) |
| Theorem 5 (affine minorant; constant potential; cones; pinching) | good pairs | **VALID**; contained in Theorems B and D(a),(b) of [A2], which were audited before (F1) |
| Theorem 6 (boundary modulo 2 of locally finite mass) | good pairs | **VALID WITH FIXES** (F2: a definition is missing; the proof does not change). It does cover Lipschitz graphs, bi-Lipschitz images of R^n, properly embedded Lipschitz submanifolds, and H^{n-1}(S∩B) < infty |
| Theorem 7 (connectedness, descent) | good pairs | **VALID** |
| Lemmas 3.3-3.5, 4.3, 7.2-7.6, 8.1, 8.2, 9.2-9.5, 9.9, Propositions 8.3, 9.1 | | **VALID** |

No proof has a gap. The case 2 <= n <= d-2 of N051 and N052(b) stays **open**; status of both problems: partial. The fixes F1-F8 (Section 7) concern credit, overlap with [A2], one definition, references and the wording for the sheets.

## 1. Black boxes: quotation, status, circularity

| Black box | Where it is proved | Status | Used correctly? |
|---|---|---|---|
| Codimension one: every measure in 𝓡(n+1,n) is flat | [A], Theorem 1; [P], Theorem 1 | verified (audit, blind reconstruction, third reading; paper passed two audits) | yes. If Σ lies in an affine (n+1)-plane, AD-regularity and the pairing involve only points of the plane, and Lipschitz functions extend; so μ is a codimension-one measure with the same constants |
| One flat blow-down is enough (liminf E(x_0,R) < ε) | [A], Theorem 2; [P], Theorem 3 | verified, all 1 <= n < d | yes |
| Compactness of 𝓡; bounded truncations; touching balls; Σ in an n-plane; (2.1), (2.2) for E; decay of E | [P], Lemmas 2.1-2.3, 2.5, (3.1), (3.2), Corollary 3.5 | verified, all 1 <= n < d | yes; the statements in Section 3.1 of the audited file agree with [P], and I derived each of them again. The audited file cites another proof, in a `blind_*` file of the target `constant-potential-flat`, which I did not open; [P] is the better reference (F7) |
| Local structure at regular points (Lemma 3.4) | [P], Lemma 5.1 (a)-(f), for n = d-1 | the steps (a)-(f) do not use n = d-1 | yes; checked for every codimension, see 2.3 below |
| Positivity Q_x >= 0 and the square function bound for good pairs | [RSF], Theorem 2', (5.4), (5.5) | verified (audit, blind reconstruction, third reading) | yes: ν = fμ is finite, has growth n, and its support has positive distance from x |
| Rigidity (7.3) | [RSF], Lemma 6.1 | verified | yes; for one centre x step 1 of the proof there needs only ν >= 0 |

*No circular use.* [A] and [P] use neither [RSF] nor this target. [RSF] does not use any classification of reflectionless measures. This target is cited by none of them.

## 2. Potential, regular points, Theorem 1

2.1. *Normalization.* Λ(f) = -⟨R(fμ),1⟩ if ∫f dμ = 0: the term with E^c changes its sign because K is odd, and c drops out. So (3.2) is equivalent to the reflectionless condition. The formula for ∇u(x) in 3.3(a) is right (the terms with c cancel), and each of its three terms is bounded by a constant of the class.
2.2. *Which inequality holds on the support?* This was a point to attack. (4.2) is an identity between measures on the (n+1)-plane F, and it holds across Σ and across S: for y in F the function Φ(.-y) is the fundamental solution on F; for y not in F, ∫_F dist(y,F)^2|X-y|^{-n-3}dX is a constant, so the right side is a locally finite measure; u|_F is continuous. So u|_F is subharmonic on all of F. No statement about density points or about S is needed. For the mollified u_ε, tr_E D^2u_ε >= 0 holds everywhere, also on S.
2.3. *Lemma 3.4 for codimension m >= 2.* By compactness and the case "Σ in an n-plane", smallness of sup_{R>=s}(s/R)^{1/2}E(y,R) gives: Σ_{y,s} is close (from both sides) to an n-plane T(y,s), and u_{y,s} is close to b κ dist(.,T). The decay of E makes the angles between consecutive planes summable, uniformly for y near x. So Σ∩B is a graph over an n-plane with small Lipschitz constant; there are no holes, because at the point of the graph nearest to a hole a point of T(y,s) over the hole would be close to Σ. u is constant on the graph (steps of length s with error o(s), uniformly). The lower bound (iii): if s = dist(X,Σ) = |X-y|, then |(X-y)_{T^⊥}| >= (1-κ)s, otherwise a point of Σ would be nearer. Correct.
2.4. *Equality in Theorem 1:* the integral vanishes only if Σ ⊂ X+E; then codimension one applies. Correct. *4.3:* D^2(|._{T^⊥}|*φ_1)(0) = a π_{T^⊥} by symmetry, a > 0 (for m = 1 because ∫_Tφ_1 > 0), and tr(π_Eπ_{T^⊥}) >= 1. Correct.

## 3. Theorem 2 (chains modulo 2)

- (F2) is right for minimizers modulo 2: with the homotopy chain H_t one has M(M) <= M((φ_t)_#M)+M(H_t) and M(H_t) <= |t|∫|X|d||Z||+o(|t|); the first order term gives the inequality for both signs. The error o(t) depends on ε, but t -> 0 is taken first.
- Step 1: |∇u_ε| <= L and ∇u_ε -> 0 on Reg. Step 2: the density bound of M at almost every point of A\Y* follows from the slices and the constancy theorem in T_xP; the other parts of W_s have density 0. Step 3: tr_{T_yM}D^2u_ε >= 0 everywhere, and >= c_2/ε near the points x_i for every (n+1)-plane. Correct. The minimizer may meet Σ or S; this does no harm.
- 5.3(b): for a.e. s the slice is the whole boundary, because A is relatively closed in G and consists of regular points. a is monotone, so a singular part of its derivative has the right sign. Correct.
- [A] is allowed to have infinite boundary mass; only the cycle Z = [A]+Y, which has finite mass, is filled. This was a point to attack; it is in order.

## 4. Theorems 3 and 4

- Monotonicity formula and case of equality agree with the source (Petrosyan's notes, Theorems 2.1 and 2.3; Caffarelli-Karp-Shahgholian 2000). The derivation of the linear form in 6.1 is correct: 2I_i <= r^{3-N}(2ab+(N-2)b^2) <= r^{3-N}(a^2+(N-1)b^2) <= rI_i'.
- 6.2: a point p outside both sets exists because F is connected. J is bounded, because both functions are Lipschitz, and positive for large r. ∇w_{i,j} converges strongly in L^2_loc, because Δw_{i,j} >= 0 converges weakly and w_{i,j} uniformly. On the half-space {Y.e > 0} the limit v_∞ is affine; so by (4.2) μ_∞ does not charge R^d\E. The maximum principle is used once (case (ii)), for a subharmonic function <= 0 with the value 0 at 0. Correct.
- Theorem 4: the integral of |y.e||y|^{-n-1} is finite at 0 (case (a)) or on R^d (case (b)); so all blow-ups or blow-downs lie in e^⊥, and the hypothesis on dimension d-1 applies. One flat blow-up gives E(z,s) <= ε_2 for some s, so z is regular. Correct.

## 5. Good pairs

5.1. *Identity (7.4).* Derived again. The two parts of e_x do not converge separately at infinity (|z|^{-n}); with the term c(z) they do, and the terms ∫_{E^c}K(y-z) cancel. Sign: Q_x(fμ) = -2(n-1)∫f^2|y-x|^{-n-1}(u(y)-u(x))dμ+I_x(f). For discrete measures the corresponding identity with the gradient term is exact (`code_audit_A/check_identity.py`, C: error 1e-16).
5.2. *(7.5).* Near the diagonal |e_x||f(z)-f(y)| <= C p^{-n-1}|y-z|^{1-n} on the ramps; for |log(p/q)| >= 1 the factor e^{-|τ|}. The bound is uniform in a, b, T. Correct.
5.3. *Lemma 7.5, 7.6.* V^ψ_r of fμ and of μ agree in the stated range. In 7.6 the first term is symmetrized; the windows have to be chosen inside [λ_j, min_{i<=N_j}c(ψ_i)], which is possible if N_j grows slowly. Correct.
5.4. *Lemma 8.2(a).* q^{n-1}e_0(ω,qω') = (d/dq)(q^ng-q); boundary term log R·((n-1)ω.ω'+O(1/R)), which vanishes after integration because ∫ω'dσ = 0. So h_0(ω) = (n-1)(u(ω)+A.ω) for every centred cone, and ∫h_0dσ = 0 if u = 0 on Σ. Test: for two orthogonal n-planes h_0 = (n-1)b by quadrature, n = 2, 3, 4, 6 (`check_identity.py`, D). (b): the errors at the ends of the ramps are O(1/T). Correct.
5.5. *8.3, 8.4.* Q_x = I_x -> 0 along the cut-offs, so V^ψ_rμ(x) = 0 for every x in Σ, and (7.3) applies. Correct. (iii): for a measure with μ(B(x,r)) = r^n the potential is affine on Σ, because radial integrals over B(x,R) and B(0,R) agree and the symmetric difference has measure O(R^{n-1}|x|). Correct.
5.6. *9.1, 9.2.* Compactness in the class with |ℓ| <= M. In 9.2 the level sets A_j avoid S because u >= u(x) > u(y_j) on S∩B(x,2r); they are relatively open in Σ and closed in the ball, so 5.3(b) applies. Correct.
5.7. *9.3.* (a) S∩B̄(x,r') is compact, so finitely many balls suffice; n-1 >= 1; after removing W the rest of Σ is compact and consists of regular points, so the boundary lies on the spheres. Lower semicontinuity of mass. Correct. (b) A shorter argument: Reg has countably many components and u is constant on each; so u(Reg) is countable, the image of H^n⌞Σ under u is purely atomic, and for a.e. c the mass of the slice is <= L liminf_h h^{-1}H^n(Σ∩B∩{c-h<=u<c}) = 0. (c) Convergence of graphs near Reg(μ), and μ_j({dist(.,S(μ)) <= θ}) is uniformly small. Correct.
5.8. *9.4.* For generic levels the pieces A_i have no boundary in the ball; Theorem 2 holds for arbitrary bounded Borel subsets of Reg, so no closedness is needed. Infinitely many disjoint pieces of measure >= cr^n: contradiction. Correct.
5.9. *9.5.* This is the step that makes the theorem work for Lipschitz graphs. T = ∂[Σ]⌞B has finite mass, so it is rectifiable (Fleming 1966, Theorem (10.1): finite coefficient group; statement checked in the source). At H^{n-1}-a.e. point of its carrier (T-y)/ρ -> [V] in the flat norm on compact sets, because the carrier differs from a C^1 manifold by a set of density 0. By 9.3(c) ∂[Σ_∞] = [V]; by 9.4 S(μ_∞) ⊂ V; and V ⊂ S(μ_∞). By 9.3(b) and the constancy theorem u_∞ is constant on V, against 9.2. Correct.
5.10. *9.6, the examples.* f bi-Lipschitz (or locally Lipschitz, injective, proper): f_#[R^n] is carried by Σ with multiplicity one a.e., and f_#∂ = ∂f_#; so ∂[Σ] = 0. The same argument in small balls gives ∂[Σ] = 0 for properly embedded Lipschitz submanifolds, because a flat chain that vanishes locally is 0. If H^{n-1}(S∩B) < infty for every ball, then S = ∅ by (a). **So Theorem 6 covers all cases named in the comments, with any Lipschitz constant and in any codimension of a good pair.**
5.11. *Theorem 7.* 9.8: components of a compact set are intersections of clopen sets; both cases m < c and m = c are right. 9.9: at most C level pieces meet a ball without singular points; so u takes at most C values near y. 9.10: the last argument (minimum of u+c'|.-x| on {u >= t}) is correct.

## 6. Literature and novelty

Searched 03:28-03:37 PT: arXiv lists ("reflectionless" with measure and with Riesz transform, up to December 2026), web searches on the classification, constant potential, Jaye-Merchán, Prat-Tolsa, Harvey-Lawson, equality in the monotonicity formula; full texts of Jaye-Nazarov 2013 (arXiv:1309.6661), Tolsa 2025 and 2026, Chen-Liu-Liu (arXiv:2609.32179).
- The question is quoted correctly: arXiv:1309.6661, Question 1.2(2); it is open for 2 <= n <= d-2 in all of these texts. No later paper on it was found.
- *Jaye-Merchán* (arXiv:1810.13299, 2103.01155) classify symmetric measures of the Huovinen kernels in the plane; *Prat-Tolsa* (arXiv:1502.01483) treat 0 < s < 1; *Prat-Puliatti-Tolsa* codimension one. No overlap.
- *Citation index* (works that cite the three papers of Jaye-Nazarov or Prat-Tolsa): nothing on the classification. *N046:* the preprint DOI 10.83295/x64v-efgw proves uniform rectifiability, not flatness.
- *Chen-Liu-Liu*, Theorem 1.2: Lipschitz graphs of φ with finite H^{1/2} seminorm and density in a_∞+L^2. Theorem 6(b) has no condition at infinity, but only for AD-regular measures (which includes densities between two positive constants) and good pairs.
- *Harvey-Lawson* (arXiv:1111.3895): Proposition 2.3, Lemma 2.11 and Theorem 2.12 are quoted correctly.

*Overlap inside the project.* [A2] (audited at 01:30 PT, valid with fixes) already contains: cones; "u bounded below on Σ by an affine function" (no touching point needed); pinching **for all pairs**; no compact relatively open piece Z with H^{n-1}(Z∩S) = 0; points of local minimum of u|_Σ are regular; flatness if H^{n-1}(S∩B) < infty for all balls, in particular for C^1 submanifolds; subharmonicity on (n+1)-planes. The audited file does not say this.

*New here, also compared with [A2]* (new as far as I can tell):
1. Theorem 2 in quantitative form, for all pairs, with a short proof. It contains the theorem on compact pieces of [A2]: if H^{n-1}(Z∩S) = 0, then ∂[Z\S] is a flat (n-1)-chain supported in an H^{n-1}-null set, hence 0 (White, Acta Math. 183 (1999), Theorem 3.1), and Theorem 2 with Y = 0 gives H^n(Z) = 0.
2. Theorem 3, Theorem 4(i).
3. Theorem 6(a),(c): H^{n-1}(S∩B(x,r)) = infty for **every** x in S and r > 0 ([A2]: for some ball), and infinite mass of ∂[Σ] near every point of S.
4. Theorem 6(b) for boundaries modulo 2 of locally finite mass, in particular Lipschitz graphs, bi-Lipschitz images of R^n and Lipschitz submanifolds.
5. Theorem 7.

## 7. Required fixes (all minor, fully specified)

- **F1 (overlap with [A2]).** Theorem 5, the cases S = ∅ and H^{n-1}(S∩B) < infty of Theorem 6(b), the statement on compact pieces after Theorem 2, (9.1), and the inequality in Theorem 1 are in [A2] (Theorems B, C, D, Lemma 5.1). Say so; on the sheets state each result once, with the stronger form: pinching for all pairs; "u >= affine function on Σ" without a touching point (one line from Theorem 5: a blow-down satisfies u_∞(z) >= ℓ.z on Σ_∞ and u_∞(0) = 0).
- **F2 (definition, 9.3).** ∂[Σ] may have infinite mass; say what ||T||(B) means for a flat chain T in an open ball B: the infimum of liminf_j M(T_j⌞B) over the chains T_j of finite mass that converge to T in the flat norm on compact subsets of B. With this definition mass is lower semicontinuous (used in 9.3(a)); if ||T||(B) < infty, then T⌞B' is a flat chain of finite mass for almost every smaller concentric ball B', and Fleming's theorem applies to it (used in 9.5).
- **F3 (credit, Theorem 1 and Section 5).** That -|x-p|^{1-n} is subharmonic on (n+1)-dimensional minimal submanifolds is classical: E. F. Beckenbach and T. Radó, Trans. Amer. Math. Soc. 35 (1933), 648-661; J. Choe, Ann. Scuola Norm. Sup. Pisa Cl. Sci. (4) 17 (1990), 583-593, Lemma 2; for the notion, Harvey-Lawson 2013.
- **F4 (Theorem 4(ii)).** The case "Σ in a half-space" is not new inside the project: by item (4) of the sheet N052 the closed convex hull of Σ is an affine subspace; in a half-space of R^{n+2} its dimension is at most n+1, and codimension one applies. New are the asymptotic version (by one more blow-down) and part (i).
- **F5 (credit, μ(S) = 0 and porosity in Theorem 6).** Not new: μ is uniformly rectifiable (arXiv:1409.8556, Lemma 7.1, the T(1) theorem, and Theorem 5(a) of [RSF] for good pairs, or the solution of N046 for all pairs), and the weak geometric lemma gives porosity. The direct proof (Lemma 7.6) may stay.
- **F6 (Section 10.3, item 6).** The unions of torus orbits {|z_1| = a_i, |z_2| = b_i} are excluded by Corollary 5.3(a), for all pairs: every orbit is a compact relatively open subset of Σ. No computation is needed. (I ran the script once; it finds no equilibrium.)
- **F7 (references).** For the facts of 3.1 and 3.4 cite [P] (Lemmas 2.1-2.3, 2.5, Corollary 3.5, Lemma 5.1) in addition. For 5.1: Fleming 1966, (7.5), (7.6), (10.1).
- **F8 (sheet text, Section 13).** (i) "Y is an n-chain modulo 2" must read "Y is a rectifiable n-chain modulo 2 with compact support". (ii) The integral for u diverges; describe u as the Lipschitz function whose gradient off Σ is the Riesz transform of μ, renormalized at infinity so that it vanishes on Σ in the weak sense. (iii) "constants whose ratio is close to 1": how close depends only on n and d, and this case holds for all pairs. (iv) Use the wording of Section 9.

## 8. Remarks of the auditor (optional; mine, one check only)

1. *All pairs.* The proofs of 9.3, 9.4 use good pairs only through μ(S) = 0 and (9.2). Since μ(S) = 0 for all pairs (F5), one gets for every 2 <= n <= d-1: if ∂[Σ] = 0 (for example if Σ is a Lipschitz graph), then u takes at most C values on Σ. [For generic intervals J the piece {u in J} has no boundary, so it has measure >= cr^n in B(y,r) for each of its points y and every r; disjoint pieces are at most C in number.] Hence every blow-down has a potential that is constant on its support. So for Lipschitz graphs in pairs that are not good only this is missing: *a measure in 𝓡 with constant potential on Σ is flat.*
2. *A stronger form of Theorem 6(a) (good pairs).* Let I^{n-1} be the (n-1)-dimensional integral-geometric measure: the mean over the orthogonal projections π to (n-1)-planes of ∫#(π^{-1}(z)∩K)dz; I^{n-1} <= C H^{n-1}. Then I^{n-1}(S∩B(x,r)) = infty for all x in S and r > 0. *Proof.* For a.e. s < r let σ_s be the slice of Σ\S by ∂B(x,s), which has finite mass, and T_s = ∂[Σ∩B(x,s)]+σ_s. This is a flat (n-1)-chain modulo 2 with support in the compact set S∩B̄(x,s), and T_s = ∂[Σ] in B(x,s). By White, Acta Math. 183 (1999), Section 5 (Theorem 5.1 and the remark after Proposition 5.2), M(T_s) <= C I^{n-1}(spt T_s). So if I^{n-1}(S∩B(x,r)) < infty, then ∂[Σ] has finite mass in B(x,s), and 9.5 gives S∩B(x,s) = ∅, a contradiction. (White's remark is stated without proof for sets of infinite Hausdorff measure; its argument needs that almost every translate of spt T_s misses the (d-n)-skeleton of a cubical grid, and this holds here because H^n(S) = 0.) This contains 9.3(a), and it excludes sets S whose projections to almost all (n-1)-planes are null sets, even if H^{n-1}(S∩B) = infty.
3. The numerical tests (`check_identity.py`): trace formula; constants in (7.1); positivity of Q_x for measures on 12 random surfaces, n = 2, d = 4, 5 (all positive, at least 12 standard errors); signs of the multipliers for eight pairs. `check_edges.py`: k half-planes with a common edge V (S = V, finite edge mass) have the radial force c_n π cot(π/k), which vanishes only for k = 2, in agreement with Theorem 6. Evidence only.

## 9. Accepted wording for the sheets N051 and N052

(To be merged with the statements of [A2], which are recorded first.)

> Let 2 <= n <= d-1, let μ ≠ 0 be an n-AD-regular measure on R^d that is reflectionless for the n-Riesz transform, let Σ be its support, S the closed set of all points of Σ near which Σ is not an n-dimensional C^1 submanifold, and u the potential of μ.
>
> *All pairs.* (i) There is C, depending only on d, n and the regularity constants, with the following property. If A ⊂ Σ\S is a bounded Borel set and Y is a rectifiable n-chain modulo 2 with compact support and ∂Y = ∂[A], then H^n(A) <= C H^n(Y). So Σ has no non-empty compact relatively open subset Z with H^{n-1}(Z∩S) = 0. (ii) If for some affine function q and some affine (n+1)-plane F the set {x in F: u(x)+q(x) > 0} is not connected, then μ is flat. (iii) If d = n+2 and an open ball does not meet Σ, then no point of its boundary belongs to S.
>
> *Let d <= 11 or min(n,d-n) <= 3.* (iv) If the boundary modulo 2 of Σ has finite mass in every ball, then μ is flat. In particular μ is flat if Σ is the graph of a Lipschitz map R^n -> R^{d-n}, a bi-Lipschitz image of R^n, or a closed set that is locally bi-Lipschitz equivalent to R^n. (v) If μ is not flat, then S is not empty, H^{n-1}(S∩B(x,r)) = infty for all x in S and r > 0, and every connected component of Σ and of S is unbounded.
>
> *Open:* 2 <= n <= d-2. If d <= 11 or min(n,d-n) <= 3, only measures with H^{n-1}(S∩B(x,r)) = infty for all x in S, r > 0 (S ≠ ∅) are left. For the other pairs flatness is not known even if Σ is a Lipschitz graph, unless one blow-down is close to an n-plane or the ratio of the regularity constants is close to 1.
