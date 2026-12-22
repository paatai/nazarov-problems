Curated by Paata Ivanisvili

# N017: hostile audit A of `constructor_A.md` (the local tests on cubes imply the Muckenhoupt conditions)

Object: `targets/two-weight-tests-2/constructor_A.md`, md5 7c488e1d4b13495f5b8ad2134e6c257f, Theorems 1, 2, 3 and Corollary 4. Tuesday 22 December 2026, from 10:20 PT (end: last line).
I read the statement and the proof line by line and re-derived every step by hand; the programs in `code_audit_A/` are my own and are evidence only. No `blind_*` file was opened.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Theorem 1 (non-degenerate kernels, arbitrary measures: 𝒜 ≤ C(𝒯+𝒯^t)), every n, 1 < p < ∞, s > 0 | **VALID** |
| Theorem 2 (homogeneous kernels with continuous Ω: this holds if and only if Ω has no zero) | **VALID** |
| Theorem 3 (doubling measures, Stein ellipticity: each single test gives the A_p condition) | **VALID** (one doubling measure is enough, Section 8, O1) |
| Corollary 4 (p = 2, doubling measures, smooth Stein elliptic kernels: N ∼ the two local tests) | **VALID as a conditional statement**; it depends on Theorem 3.1 of the unrefereed preprint arXiv:2612.32079v1, through [T1C, Theorem C] |
| Remarks (1)–(3) after Corollary 4 | **VALID** |
| Remark after Lemma 1 (marked "not used") | the identity is correct and the conclusion is true, but the example does not prove it: **VALID WITH FIX** (F3) |
| "The second question on the sheet is answered" (Section 7 of the file) | **TRUE**; the first question (does the T1 theorem hold with tests on indicators, n ≥ 2?) stays open, as the file says |
| Section 7 (one sentence), Section 8 (literature), Section 10 (text for the sheet) | **VALID WITH FIXES** (F1, F2, F4, F5) |

No gap was found in a proof. No fix touches a proof. Novelty: Section 6. Accepted wording: Section 9.

## 2. Definitions, truncations, relation to the sheet

- *(1.1).* With u = x_0+rx: T′_a1_R(x) = r^s∫χ(|u−v|/(ar))k(u,v)1_{x_0+rR}(v)dσ(v). Correct; 𝒦 and 𝒦_S are invariant.
- *Half-open cubes.* R_δ = ∏[α_i+δ,α_i+h] is a cube of side h−δ, 1_{R_δ} → 1_R pointwise, k_a is bounded, σ(R) < ∞; dominated convergence and Fatou. Correct, also if σ(R_δ) = 0.
- *Remark (1).* χ(b/|x−y|) = 1 for |x−y| ≤ b/2, and |x−y| ≤ √nℓ(R) on R×R. So for b ≥ 2√nℓ(R) the operators T_{a,b} of the sheet and T_a agree on R×R, and 𝒯 ≤ 𝒯_sh, 𝒯^t ≤ 𝒯^t_sh: the hypothesis here is not stronger than that on the sheet.
- *Remark (2).* χ(r/a) = ∫_1^21_{r>at}χ′(t)dt with ∫χ′ = 1; Minkowski. So tests for sharp truncations imply those for T_a. The converse is not claimed.
- *Common atoms.* k_a(x,x) = 0. The conditions 𝒜 have holes. For σ = w = δ_0 all tests vanish and the two-sided A_p constant is infinite, so holes (or punctured conditions, O3) are necessary in the statement.
- *Notation.* On the sheet 𝒯 is the *sum* of the two tests, in the file it is one of them. This has to be separated in the text for the sheet (F4).

## 3. Theorem 1, step by step

**Lemma 1.**
- *Negation.* For every L there are data that violate (2.1) with K = L, with the first L pairs (R_j,a_j) and with η_L ≤ min(1/L,ε/2). This is the correct negation, since K, L, η may depend on ε, n, m, s, ω, C_0, c_0, χ only. 0 < σ_L(𝐐) < ∞; the normalization is allowed because (2.2) is homogeneous in σ_L.
- *Step 1.* (2.2) gives LΣ_{j≤L}|T1_{R_j}(x_L)| < σ_L(𝐐) = 1, so each term is ≤ 1/L. Equicontinuity off the diagonal is (K2) in both variables. For fixed a_j the functions χ(|x_L−y|/a_j)k_L(x_L,y) vanish for |x_L−y| ≤ a_j and converge uniformly on 𝐐, so (2.4) follows for weakly convergent measures. (2.3): upper semicontinuity on a closed set. (2.5): ν_j ≤ ν, both limits agree on relatively open subsets of R_j, ν_j(𝐐∖R_j) = 0. Correct.
- *Step 2.* Faces of R in ∂𝐐 do not belong to ∂_𝐐R; they are kept fixed, which is possible because a cube R ≠ 𝐐 cannot touch both faces of 𝐐 orthogonal to e_i. The total variation of 1_Rν−ν_{j(l)} is at most the ν-measure of a relative neighbourhood of ∂_𝐐R, and these neighbourhoods decrease to ∂_𝐐R. Correct.
- *Step 3.* G = 0 near 0, so only r ∈ [δ,√n] matters. If ∫X(t−c)dϱ̃(t) = 0 for all c, then X′(−·)∗ϱ̃ = 0; both Fourier transforms are entire, one is not 0, so ϱ̃ = 0. Hahn–Banach gives the density. Correct. This is the place where a *family* of truncations is needed (F3).
- *Step 4.* v^* ≤ 1 < 1+v_*, so the interval for h is not empty, and h < 2. −1 < v_i^±−h < 0 < v_i^± ≤ 1 holds for v_i^± near v_i. For v_i = 1 the face {y_i = 1} lies in ∂𝐐, and the opposite one is ν-null by the choice of h. (2.9), the product formula and (2.10) are correct (also checked with exact rational arithmetic, 7760 cases). G vanishes near 0 because W ≠ ∅. The boxes B_I lie in ∪_{Z′⊂Z}H_{Z′}, so the induction over #Z closes. The sets in (2.11) form a π-system that generates the Borel sets of H_Z near v; the total variation is finite there. Lindelöf. Correct.
- *Last sentence.* κν = 0 off the origin and |κ| > 0 give ν(𝐐∖{0}) = 0, against (2.3). Only here is (K3) used. **No sign and no direction of k is used**, so vector-valued and complex kernels with rotating values are covered. n = 1 is included.

**Lemma 2.** S(x) = σ(Q(x,2ℓ)) < ∞ because σ is locally finite, so S(x)/16 may be subtracted. The region of integration Q(x,2ηℓ) lies in every test cube x+2ℓR_j, and these cubes lie in Q(x,2ℓ), so only *local* tests are used. (c): E ∩ E′ = ∅ since |x−x′|_∞ > ℓ/4, E′ ⊂ Q(x,2ℓ) since 15/8+1/8 = 2; the two inequalities give 49S(x) ≤ S(x), and S(x) > 0 for bad points. Correct.

**Lemma 3.** Case 1: ℓ/2−ℓ/8 = 3ℓ/8 > ℓ/4 and ℓ+ℓ/8 ≤ 15ℓ/8, so all y′ ∈ Q(y,ℓ/8) are σ-good; Q(x,ℓ/8) ⊂ Q(y′,2ℓ) since 9/8+1/8 < 2. Case 2: two bad points of the same kind have distance ≤ ℓ/4, of different kinds ≤ ℓ/2; so all lie in a closed cube of side ℓ/2 inside Q_0. The exponents: (p′−1)(p−1) = 1, p′(p−1) = p. Correct.

**Proposition 4.** i_*, j_* ≥ 0 exist. If both are infinite, z is a common atom that lies in E and in F; excluded by E∩F = ∅. Otherwise the geometric sums converge (ratios 2^{−sp/(p−1)} and 2^{−sp}). Correct. This is where common atoms are dealt with.

**Lemma 5.** (4.2): for |x|_∞ ≥ Λℓ all vectors k(x,y), y ∈ Q, lie in the ball with centre k(x,0) and radius ½|k(x,0)|, so averages over Q cannot cancel; χ(|x−y|/a) = 1 for 0 < a ≤ ℓ since |x−y| ≥ Λℓ−√nℓ ≥ 2ℓ (Λ ≥ 4n). So the bound is uniform in a. Decomposition: for each coordinate u_i = 1_{(−ℓ/2,ℓ/2]}+e_i with the stated support (exact check: 4284 points, no violation); every x ∈ X_ξ∩X lies in all cubes R_θ, so again only local tests are used; R_θ ⊂ Q_{m′} since h+ℓ/2 ≤ 2^{m′−1}ℓ = 2h. The error term is bounded with (4.1) and σ(Q_{m′}) ≤ 2σ(Q). Correct.

**Tails.** The reduction to half-open cubes is monotone convergence. σ(Q_{i_q}) ≥ 2^qσ(Q), and the sum over q has ratio 2^{−(p−1)}. If the stopping times end, Lemma 5 is applied with all m′; the constant does not depend on m′. Correct.

## 4. Theorem 2, Theorem 3, Corollary 4

- *(i) ⇒ (ii).* ω(t) = ω_Ω(2t)+t works; Ω is uniformly continuous on the compact sphere. For n = 1, S⁰ = {±1}. *(ii) ⇒ (iii).* 𝒯 ≤ N, 𝒯^t ≤ C(m)N. Correct.
- *(iii) ⇒ (i).* v = x−y satisfies |v−t_jθ_0| ≤ 2ϱ_j and |v| ≥ ¾t_j on B_j′×B_j, so |k| ≤ C2^{−j}. Different indices: |P_i−P_j| ≥ 2^{max(i,j)+2}. Σ_ib_{ij}, Σ_jb_{ij} ≤ C; since |k_a| ≤ |k|, the bound for N is **uniform in the truncation**, and it even holds for the positive operator with the kernel |k|. 𝒜^{(1)} ≥ (2t_j)^{−s}. Correct for all n ≥ 1, p, s.
- *Lemma 6.* Steps 1–4 of Lemma 1 need only the smallness of the test terms and ν(𝐐) = 1; I checked that (2.3) and (K3) are not used in them. The limit satisfies |κ(ρe)| ≥ c_0ρ^{−s} for 0 < ρ ≤ 1 with e = lim e_L, (K2) gives a cone on which κ ≠ 0, and ν(Q) ≥ limsup σ_L(Q) ≥ c(C_d,q) > 0 for a closed cube Q in this cone. Correct.
- *Theorem 3.* The integration is over Q(x_0,ηr) ⊂ x_0+rR_j ⊂ Q. k^t is Stein elliptic with −e. Correct.
- *Corollary 4.* [T1C, Theorem C] reads: σ, w doubling and k ∈ 𝒦(C_0) ⇒ N ≤ C(A_2^{1/2}+𝒯_sh+𝒯_sh^t) (conditional on (H)); Theorem 3 bounds A_2^{1/2}. No circularity: [T1C, Theorem C] does not use Theorem 3. Correct.

## 5. The points of attack named in the task

1. *Common atoms:* Section 2 and Proposition 4. No loss.
2. *Truncations against principal values.* All statements are about the supremum over a > 0. No principal value is used. A version with one operator only is not claimed, and Lemma 1 is false in this form (F3).
3. *Constants independent of the truncation.* The finitely many a_j enter only through 𝒯. (4.2) holds for every a ≤ ℓ. Yes.
4. *Rotating kernels.* The two places where cancellation could spoil the argument are Lemma 1 (solved by localization before |κ| > 0 is used) and (4.2) (solved by the ball). Tested with e^{iNθ}|y|^{−2}, N ≤ 12, and with a spiral e^{i(3θ+4log r)}|y|^{−2}.
5. *Counterexample in Theorem 2:* bounded uniformly in a. Yes.
6. *Absorption step:* legitimate, coefficient 1/16 against 1/8, S(x) < ∞.
7. *Definition of the local tests:* output restricted to the test cube, all cubes, all a > 0; not stronger than on the sheet.
8. *Does this answer the question on the sheet?* The sheet asks, for n ≥ 2 and arbitrary measures, (α) "whether tests on indicators suffice in (a)", (β) "whether the local tests on cubes imply the A_2 conditions". Theorem 1 answers (β) for all kernels in Theorem 1(a) of the sheet. (α) stays open.
9. *Is it trivial?* For n ≥ 2 a real-valued non-degenerate continuous kernel has a constant sign, because {x ≠ y} is connected; then the tests dominate the tests for |x−y|^{−s}, and Theorem 1 is elementary. The content is in vector-valued and complex kernels, for example Beurling–Ahlfors. This should be said on the sheet (Section 9).

**Tests (evidence only; `code_audit_A/`, n = 2).** (a) Lemma 1 (ε = 1/16) as a linear programme on grids 7×7 to 17×17: the smallest possible value of the largest test term is between 1.2·10^{−3} and 5.6·10^{−3} for four non-degenerate kernels and changes slowly under refinement (for e^{7iθ}|y|^{−2} from 2.0·10^{−3} to 1.3·10^{−3}); it is 0 for one Riesz kernel and for y_1y_2|y|^{−4}. For e^{iNθ}|y|^{−2} it decreases from 5.5·10^{−3} (N = 1) to 0.8·10^{−3} (N = 12), as expected from the dependence on ω. With the lower bounds of a doubling measure (Lemma 6) it is positive for all six kernels. (b) Search for large 𝒜/(𝒯+𝒯^t) over discrete measures with common atoms, p ∈ {1.3, 2, 4}: at most 2.5 for the non-degenerate kernels, more than 10^5 for one Riesz kernel. (c) Exact checks of single steps and of F3, and a test of the claim in O4.

## 6. Literature and novelty

*Confirmed in the sources:* [LSVW, Lemma 2.1] (local tests, vector of Riesz transforms, oddness); [S26, Lemma 3] (v14; Hilbert transform, constant sign); [SSU16, Section 4]; arXiv:2111.06277v4, Lemma 10; arXiv:1310.4484, Remark 1; [SW] (the offset condition contains a minimum over nearby cubes, so there is no conflict with Theorem 2; for doubling measures it is the A_p condition).

*Not cited in the file, must be added (F1).*
- [LT] C. Liaw, S. Treil, *Regularizations of general singular integral operators*, Rev. Mat. Iberoam. 29 (2013), no. 1, 53–74 (arXiv:1010.6184), Theorem 5.1: vector-valued convolution kernels A(|x|)B(x), B homogeneous (and in a Sobolev class) without zeros on the sphere, measures without common atoms: *restricted L^p boundedness* implies sup_B(diam B)^{−α}μ(B)^{1/p′}ν(B)^{1/p} < ∞; examples: Riesz vector, Cauchy, Beurling–Ahlfors. The closest earlier result for general non-degenerate kernels; the hypothesis is a norm inequality, not tests.
- [LSU] M. T. Lacey, E. T. Sawyer, I. Uriarte-Tuero, Anal. PDE 5 (2012), no. 1, 1–60 (arXiv:0807.0246v8), Lemma 2.19: weak type bounds off the support for a family of kernels without common zero direction, no common atoms ⟹ A_p. Again from an inequality for all f. (Its Lemma 5.23, Hilbert transform, one doubling measure, local dual test ⟹ pivotal condition, has the A_p condition as a hypothesis, so it is not a predecessor of Theorem 3 or O1.)
- [SW2] E. T. Sawyer, B. D. Wick, Math. Z. 303 (2023), 81, with a correction, Math. Z. 307 (2024), 40 (corrected version: arXiv:2207.14684v2), Lemma 37 of the arXiv version: doubling measures, homogeneous kernels with Ω(e_k) ≠ 0 for one k: *global* tests ⟹ A_2 (in Sobolev norms).
- [ALS] M. Alexis, J. L. Luna-Garcia, E. T. Sawyer, *Haar basis testing*, arXiv:2309.03743v2, Theorem 4: doubling measures, gradient elliptic kernels: global tests on the Haar functions of one dyadic grid ⟹ A_2 and the tests with output in the tripled cube. Its Section 5 says that the T1 theorem N ∼ A_2+(local tests) "is conjectured to hold" for Stein elliptic operators. For fractional order 0, [T1C, Theorem C] proves this conditionally on (H), and Corollary 4 removes A_2.
- [SW, Theorem 2(3)] (version 6): for doubling measures and the vector of Riesz transforms the (quadratic) tests with output in the tripled cube alone characterize the norm inequality (F5).

*Verdict.* Known for p = 2: Theorem 1 for the Hilbert transform and the vector of Riesz transforms, and for all k ∈ 𝒦 with first-order bounds if n = 1 [T1C, audit]. **New as far as I can tell:** Theorem 1 for general non-degenerate kernels, n ≥ 2 (vector-valued or complex), every p; the converse in Theorem 2; Theorem 3 (from *local* tests, and from one of them); Corollary 4 (conditional). The new point against the sources above is that the hypothesis is the local tests on indicators, not a norm inequality, global tests or tests with output in a larger cube.
*Energy conditions* are neither used nor claimed; the sheet already records that they are not necessary in general (Sawyer, Shen, Uriarte-Tuero).
*Searches (22 December 2026):* arXiv listing (two weight with Beurling, elliptic, testing, doubling, common point masses; Muckenhoupt with testing conditions; T1 theorem; Haar testing; the listing of the last days); web searches; the passages on tests and Muckenhoupt conditions in the papers above and in arXiv:1302.5093, 1312.0843, 1312.6163, 1505.07816, 1607.06071, 1609.08125, 1906.05602, 1907.07571, 1907.10734, 1910.09869, 2004.06207, 2208.08400 (Theorem 42 in version 4, 41 in version 6: A_2 is a separate hypothesis), 2211.01920 (v1–v6), 2308.15739 (v1–v4), 2610.15002, 2610.16123.

## 7. Required fixes (none in a proof)

- **F1 (credits).** Add [LT], [LSU], [SW2], [ALS] to Section 8 of the file and to the sheet.
- **F2 (theorem number).** arXiv:2211.01920: the statement cited as Theorem 1(1) has this number in versions 1–4; in versions 5 and 6 (1 March and 13 May 2024) it is Theorem 2(1). Correct it in the file and on the sheet ("Credits and novelty" and the bibliography entry).
- **F3 (remark after Lemma 1).** The function f has integral 0 over all squares R ∋ 0, but it does not show that the truncations are needed. On the axis {u = 0}, v > 0, the one-sided limits of f are −φ(v) and +φ(v). If κν = f du dv with ν ≥ 0 and κ continuous off 0, then κ = 0 at all these points with φ(v) ≠ 0, so κ violates (K3); the same holds for vector-valued φ. *Correct example:* n = 2, the Beurling–Ahlfors kernel κ(y) = −1/(πy²) and ν = |y|²·(length on the two coordinate axes in 𝐐). On the horizontal axis κ|y|² = −1/π, on the vertical axis +1/π, so ∫_Rκdν = −(p+q)/π+(r+t)/π = 0 for every square R = [−q,p]×[−t,r] ∋ 0 in 𝐐, while ν(𝐐∖Q(0,ε)) = 4(1−ε³)/3 and ν(𝐐) = 4/3. So Lemma 1 is false if only the operator without truncations is tested. Replace the example, or delete the remark.
- **F4 (text for the sheet).** (1) 𝒯 is already defined on the sheet as the sum of both tests; use other letters. (2) Theorem 2(iii) of the sheet already contains the counterexample for Lipschitz Ω, p = 2, n ≥ 2; say that the new text extends it. (3) Change "What remains open": delete (β), keep (α). (4) In Theorem 1(c) of the sheet add that for Stein elliptic kernels N ∼ 𝒯, and change the summary at the top accordingly. (5) Credits F1. (6) "Proof in brief": the cubes R need a ν-null relative boundary; the combination of boxes has signs; the case of two far apart exceptional points (Lemma 3, Case 1) is missing. (7) Say that for real-valued k, n ≥ 2, the statement is elementary. Text with all this: Section 9.
- **F5 (one sentence in Section 7 of the file).** "The T1 theorems for doubling measures that we found in the literature have a Muckenhoupt condition as a separate hypothesis" is true only for *local* tests. With output in the tripled cube no such condition is needed for the vector of Riesz transforms [SW, Theorem 2(3)]. Write "the T1 theorems with local tests for doubling measures".
- The comment to (O1) in Section 7 of the file is marked "not checked in detail". It was not audited and must not go to the sheet.

## 8. Optional additions (by the auditor, with proofs; a second reader should check them before they are used)

**O1 (one doubling measure).** (a) *Let k be as in Theorem 3. If σ is doubling and w arbitrary, then sup_Qσ(Q)^{1/p′}w(Q)^{1/p}ℓ(Q)^{−s} ≤ C𝒯; if w is doubling and σ arbitrary, the same holds with 𝒯^t.* (b) *Let k ∈ 𝒦 be non-degenerate and let at least one of σ, w be doubling. Then the bound holds with min(𝒯,𝒯^t).*
*Proof.* (a) Let Q = Q(x_0,r). Cover Q by at most C cubes Q(x_i,ηr), x_i ∈ Q. Lemma 6 at x_i and the tests on x_i+rR_j ⊃ Q(x_i,ηr) give σ(Q(x_i,r))^{p−1}w(Q(x_i,ηr)) ≤ C𝒯^pr^{sp}. As Q ⊂ Q(x_i,2r), σ(Q) ≤ C_dσ(Q(x_i,r)). Sum over i. The second statement is dual.
(b) Let σ be doubling (the other case is dual). For 𝒯 use (a). For 𝒯^t let Q be a cube with side ℓ. By Lemma 2(c) the w-bad points in Q have mutual distances ≤ ℓ/4, so there is a w-good x ∈ Q. By Lemma 2(b), Q ⊂ Q(x,ℓ) and the doubling of σ, w(Q)^{p′−1}σ(Q) ≤ Cw(Q(x,2ℓ))^{p′−1}σ(Q(x,2ηℓ)) ≤ C(𝒯^t)^{p′}ℓ^{sp′}. ∎

**O2 (both tests are needed in Theorem 1).** Let |e| = 1, σ = δ_0+εδ_e, w = δ_0, k ∈ 𝒦. Then 𝒯 = ε|k(0,e)|(1+ε)^{−1/p}, 𝒯^t = ε^{1/p′}|k(0,e)|, and 𝒜 ≥ ε^{1/p′} (small cubes at e). So 𝒜 ≤ C𝒯 fails for every k ∈ 𝒦, and by symmetry 𝒜 ≤ C𝒯^t fails too. For the Hilbert transform compare [S26, Remark 5].

**O3 (punctured and two-sided conditions).** Let P be the set of the common atoms of σ and w, and w(Q,P) = w(Q)−max_{x∈Q∩P}w({x}) (= w(Q) if Q∩P = ∅). *For k ∈ 𝒦: w(Q,P)^{1/p}σ(Q)^{1/p′} ≤ C𝒯_*ℓ(Q)^s, and the same with σ and w exchanged.* In particular the classical A_p condition follows from the local tests if there are no common atoms. So the Muckenhoupt type hypotheses with holes and punctured of [SSU16] and of arXiv:2610.16123, Theorem 1.3, are consequences of the local tests for all k ∈ 𝒦.
*Proof.* By Proposition 4 σ(E)^{p−1}w(F) ≤ M := C𝒯_*^pℓ(Q)^{sp} for disjoint E, F ⊂ Q. Let x_0 be the common atom in Q with the largest w-mass, Q′ = Q∖{x_0} (Q′ = Q if there is none), W = w(Q′). First, σ({x_0})^{p−1}W ≤ M. If Q′ = F_1∪F_2 (disjoint) with w(F_i) ≥ W/4, then σ(F_1)^{p−1}W/4 ≤ M and σ(F_2)^{p−1}W/4 ≤ M. If there is no such partition, w has an atom y ∈ Q′ with w({y}) > W/2; then σ(Q′∖{y})^{p−1}W/2 ≤ M, and either σ({y}) = 0, or y is a common atom, w({y}) ≤ w({x_0}) and σ({y})^{p−1}W/2 ≤ σ({y})^{p−1}w({x_0}) ≤ M. Add the parts of σ(Q). ∎

**O4 (Haar tests; settles a question in [ALS]).** Theorem 4 of [ALS] (Section 6 above) is proved there for gradient elliptic kernels, and Section 5 says: "It is unknown whether one can replace gradient elliptic operators with the larger class of Stein elliptic operators in Theorem 4." One can. *Let σ, w be doubling, 𝔇 a dyadic grid, k as in Theorem 3, and H = sup‖T_ah‖_{L²(w)} over a > 0 and over all h with ‖h‖_{L²(σ)} = 1 that are supported in some I ∈ 𝔇, constant on the children of I, and have ∫h dσ = 0. Then A := sup_Qσ(Q)^{1/2}w(Q)^{1/2}ℓ(Q)^{−s} ≤ CH and ‖1_{3L}T_a1_L‖_{L²(w)} ≤ CHσ(L)^{1/2} for L ∈ 𝔇; C depends on n, m, s, ω, C_0, c_0, C_d, χ.*
*Proof.* For children I′, I″ of I let h_{I′,I″} = α1_{I′}−β1_{I″}, α, β ∈ (0,1], max(α,β) = 1, ασ(I′) = βσ(I″).
*Claim:* there are M ∈ ℕ, η > 0 such that for every P ∈ 𝔇 with centre z and side ℓ, all x ∈ Q(z,ηℓ) and 0 < a ≤ ηℓ: ℓ^{−s}σ(P) ≤ MΣ|T_ah_{I′,I″}(x)|, the sum over all I ∈ 𝔇, I ⊂ P, ℓ(I) ≥ 2^{−M}ℓ, and all pairs of children.
Suppose not. By scaling P = [0,1)ⁿ, σ_M(P) = 1, x_M → z, a_M → 0, and all these |T_{a_M}h(x_M)| < 1/M. Pass to limits k_M → k (locally uniformly off the diagonal), e_M → e, σ_M → ν weakly. By doubling σ_M(δ-neighbourhood of ∂I) → 0 as δ → 0 uniformly in M, so σ_M(I) → ν(I) for every dyadic I ⊂ P, and ν(I) > 0. Let κ = k(z,·) and let I ⊂ P be dyadic, z ∉ Ī. On Ī the truncated kernels converge uniformly to κ, so ∫κh_{I′,I″}dν = 0 with the limit functions; that is, κ has the same ν-average over all children of I, hence the same as over I. The same holds for all dyadic subcubes of I, so κ, being continuous on Ī, is constant on I. These cubes I cover the open segment {z+te: 0 < t < ½}; so κ is continuous on it and takes countably many values, hence is constant there. But |κ(z+te)| ≥ c_0t^{−s} → ∞ as t → 0. Contradiction.
We square the claim and integrate over Q(z,ηℓ) with respect to w: ℓ^{−2s}σ(P)²w(Q(z,ηℓ)) ≤ CH²σ(P). Doubling of w gives σ(P)w(P) ≤ CH²ℓ^{2s} for P ∈ 𝔇, and doubling of both measures gives A ≤ CH.
*Triple tests.* Let P ∈ 𝔇 be the fourth ancestor of L, K ∈ 𝔇, K ⊂ P, ℓ(K) = ℓ(L), dist(K,3L) ≥ ℓ(L). φ = 1_L/σ(L)−1_K/σ(K) is a sum of at most C functions, each a multiple of a function h as above, with norms ≤ ‖φ‖_{L²(σ)} ≤ Cσ(L)^{−1/2}. So ‖T_aφ‖_{L²(w)} ≤ CHσ(L)^{−1/2}. On 3L |T_a1_K| ≤ Cℓ(L)^{−s}σ(K). Hence ‖1_{3L}T_a1_L‖_{L²(w)} ≤ CHσ(L)^{1/2}+Cσ(L)ℓ(L)^{−s}w(3L)^{1/2} ≤ C(H+A)σ(L)^{1/2}. ∎
*Consequence, conditional on (H):* with Proposition 5 of [ALS] (its proof uses no ellipticity) and [T1C, Theorem C], for p = 2, s = n, doubling measures and every smooth Stein elliptic kernel N ∼ H+H^t, for one fixed dyadic grid. For the vector of Riesz transforms this is Theorem 1 of [ALS].

## 9. Accepted wording for the sheet

This text replaces the theorem and the paragraphs in Section 10 of the file; it compiles in a copy of the sheet. Place it after Theorem 2 of the sheet.

```latex
\begin{theorem}[unconditional; local tests and the Muckenhoupt conditions]\label{t:locA}
Let $1<p<\infty$, $s>0$, $n\ge1$, and let $k:\{x\ne y\}\to\R^m$ satisfy $|k(x,y)|\le C_0|x-y|^{-s}$ and
\[
|k(x,y)-k(x',y)|+|k(y,x)-k(y,x')|\le C_0\,\omega\Bigl(\frac{|x-x'|}{|x-y|}\Bigr)|x-y|^{-s}\qquad\text{for }0<|x-x'|\le\tfrac12|x-y|,
\]
where $\omega$ is nondecreasing and $\omega(t)\to0$ as $t\to0$. Let $T_a$, $T'_a$ be defined as $T_{a,b}$, $T'_{a,b}$ above, but with the kernel $\chi(|x-y|/a)\,k(x,y)$, and let
\[
\mathcal S=\sup_{a,R}\frac{\|\mathbf 1_RT_a\mathbf 1_R\|_{L^p(w)}}{\sigma(R)^{1/p}},\qquad
\mathcal S'=\sup_{a,R}\frac{\|\mathbf 1_RT'_a\mathbf 1_R\|_{L^{p'}(\sigma)}}{w(R)^{1/p'}},
\]
where $a>0$ and $R$ runs through all cubes. (For $p=2$, $s=n$ we have $\mathcal S+\mathcal S'\le\mathcal T$.)
\begin{itemize}
\item[(i)] If $|k(x,y)|\ge c_0|x-y|^{-s}$ for all $x\ne y$, then for all $\sigma,w$ (common point masses allowed)
\begin{multline*}
\sup_Q\sigma(Q)^{1/p'}\Bigl(\int_{\R^n\setminus Q}\frac{dw(x)}{(\ell(Q)+|x-c_Q|)^{sp}}\Bigr)^{1/p}\\
+\sup_Qw(Q)^{1/p}\Bigl(\int_{\R^n\setminus Q}\frac{d\sigma(y)}{(\ell(Q)+|y-c_Q|)^{sp'}}\Bigr)^{1/p'}\le C(\mathcal S+\mathcal S').
\end{multline*}
\item[(ii)] For $k(x,y)=\Omega(\frac{x-y}{|x-y|})|x-y|^{-s}$ with a continuous $\Omega:S^{n-1}\to\R^m$ such a bound holds for all $\sigma,w$, with some constant, if and only if $\Omega$ has no zero. If $\Omega(\theta_0)=0$ for some $\theta_0$, there are
$\sigma,w$ with $\sup_a\|T_a\|_{L^p(\sigma)\to L^p(w)}<\infty$ for which the left side is infinite; this extends Theorem~\ref{t:uncond}(iii).
\item[(iii)] Let $\sigma,w$ be doubling. Then instead of the lower bound in (i) it is enough that $|k(x,x+re)|\ge c_0r^{-s}$ for one unit vector $e$ and all $x\in\R^n$, $r>0$, and each of the two tests suffices:
$\sup_Q\sigma(Q)^{1/p'}w(Q)^{1/p}\ell(Q)^{-s}\le C\min(\mathcal S,\mathcal S')$.
\end{itemize}
The constants in (i) and (iii) depend on $n,m,s,p,\omega,C_0,c_0,\chi$ and, in (iii), on the doubling constants.
\end{theorem}
\noindent For $p=2$, $s=n$ part (i) says that $\mathcal A\le C\mathcal T$ for every non-degenerate kernel in every dimension. (If $n\ge2$ and $k$ is real-valued, then $k$ has a constant sign and (i) is elementary; the point is that
vector-valued and complex kernels are covered, for example the Beurling--Ahlfors kernel.) \emph{Consequence, conditional on (H):} for doubling measures and every
Stein elliptic $k\in\mathcal K(C_0)$, for instance one Riesz transform, $N\sim\mathcal T$; so in Theorem~\ref{t:cond}(c) the $A_2$ condition is not needed as a separate hypothesis.

\medskip\noindent\emph{Proof in brief.} \emph{One point.} Let $Q(x_0,r)=\{y:\max_i|y_i-x_{0,i}|\le r\}$. For every $\varepsilon>0$ there are $K$, $\eta>0$, finitely many cubes $R_j\subset[-1,1]^n$ with $0$ in the interior and numbers
$a_j>0$ such that for all $\sigma$, $x_0$, $r$ and all $x\in Q(x_0,\eta r)$
\[
\sigma(Q(x_0,r)\setminus Q(x_0,\varepsilon r))\le\varepsilon\,\sigma(Q(x_0,r))+Kr^s\sum_j|T_{a_jr}\mathbf 1_{x_0+rR_j}(x)|.
\]
If not, a compactness argument gives a kernel $k$ and a measure $\nu\ne0$ on $[-1,1]^n\setminus\{0\}$ with $\int_R\chi(|y|/a)k(0,y)\,d\nu(y)=0$ for all $a>0$ and all cubes $R\subset[-1,1]^n$ with $0$ in the interior whose boundary
relative to $[-1,1]^n$ is a null set of $\nu$. Linear combinations of the functions $\chi(|y|/a)$ approximate every continuous function of $|y|$ away from $0$, so $|y|$ can be localized. The $2^n$ cubes $\prod_i[v_i^\pm-h,v_i^\pm]$, taken with
alternating signs, give a signed sum of the indicators of small boxes near the points with coordinates $v_i$ or $v_i-h$. For almost every $h$ the point $v$ is the only one of these points with its distance to $0$. So the
measure $k(0,\cdot)\nu$ vanishes near every point $v$ (points on the coordinate planes by induction on the number of zero coordinates), and since $k\ne0$, we get $\nu=0$, a contradiction.
\emph{One cube.} If $\sigma(Q(x_0,r)\setminus Q(x_0,\varepsilon r))>2\varepsilon\,\sigma(Q(x_0,r))$, then integration over $x$ and the tests give $\sigma(Q(x_0,r))^{p-1}w(Q(x_0,\eta r))\le C\mathcal S^pr^{sp}$, and similarly for $w$. The
exceptional points of a cube $Q$ for $\sigma$ and for $w$ either lie in one cube of half the size, or there are an exceptional point $x$ for $\sigma$ and one $y$ for $w$ that are far apart; then the points near $y$ are not exceptional for $\sigma$ and
carry most of $w(Q)$, so $\sigma(Q)^{p-1}w(Q)\le C\mathcal S^p\ell(Q)^{sp}$. Iteration gives $\sigma(E)^{1/p'}w(F)^{1/p}\le C(\mathcal S+\mathcal S')\ell(Q)^s$ for disjoint $E,F\subset Q$.
\emph{Tails.} If $\sigma(2^mQ)\le2\sigma(Q)$, then $\mathbf 1_Q$ is, up to a function supported far from $Q$, a signed sum of at most $3^n$ indicators of cubes of side $2^{m-2}\ell(Q)$ that all contain a given point
$x\in2^{m-3}Q\setminus Q$ (choose for each coordinate intervals to the left or to the right of $x_i$, or around it). So the tests bound $\sigma(Q)^{p-1}\int|x-c_Q|^{-sp}dw$ over this range uniformly in $m$; then group the cubes $2^iQ$ by the growth of
$\sigma$, as in \cite[Lemma~2.1]{LSVW}.
\emph{Zeros.} If $\Omega(\theta_0)=0$, take unit masses on very small balls near the points $P_j$ and $P_j+2^{-j}\theta_0$, $P_j\to\infty$.
\emph{Doubling measures.} In the compactness argument the limit $\nu$ of doubling measures charges every cube, and $k(0,\cdot)=0$ holds $\nu$-almost everywhere off the origin; so $k(0,\cdot)$ vanishes on a cube in the direction $e$, which
contradicts the assumption. This gives $\sigma(Q(x_0,r))\le Kr^s\sum_j|T_{a_jr}\mathbf 1_{x_0+rR_j}(x)|$ for $x\in Q(x_0,\eta r)$; the test and the doubling property of $w$ give the bound with $\mathcal S$, and the other one follows by transposition. $\square$

\noindent\emph{Credits for Theorem~\ref{t:locA}.} Known before, for $p=2$: (i) for the Hilbert transform (Sawyer \cite{S26}) and for the vector of Riesz transforms in every dimension \cite[Lemma~2.1]{LSVW}. That a \emph{norm inequality} implies the
$A_p$ condition, for measures without common point masses, was known for convolution kernels without zeros (Liaw and Treil \cite[Theorem~5.1]{LT}) and for families of kernels without a common zero direction (Lacey, Sawyer and Uriarte-Tuero
\cite[Lemma~2.19]{LSU}). For kernels that are elliptic in the sense of Stein, tests with output in the tripled cube imply a condition for pairs of nearby cubes, and so the $A_p$ condition for doubling measures
\cite[Theorem~2(1)]{SW}; see also \cite[Lemma~37]{SW2} (global tests) and \cite[Theorem~4]{ALS} (global tests on Haar functions, gradient elliptic kernels). New as far as we can tell: (i) for general non-degenerate kernels when
$n\ge2$, the converse in (ii), and (iii), where only the local tests are used.
```

*"What remains open" on the sheet, second item:* "for $n\ge2$ and arbitrary measures, whether tests on indicators suffice in (a) (they do for the vector of Riesz transforms; by Theorem~\ref{t:locA} they imply the $A_2$ conditions)".
*Bibliography:* [LT], [LSU], [SW2], [ALS] as in Section 6; in the entry [SW] write "Theorem 2(1) in the arXiv versions 5 and 6, Theorem 1(1) in versions 1–4".
*Status after recording:* unchanged (PARTIALLY SOLVED). Summary at the top: add that the one-tailed A_2 conditions follow from the local tests on cubes for every non-degenerate kernel in every dimension (unconditional), and in (c) that for Stein elliptic kernels the tests on indicators alone characterize boundedness (conditional).

First version 22 December 2026, 10:47 PT; this version 11:10 PT.
