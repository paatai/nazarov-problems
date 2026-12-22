Curated by Paata Ivanisvili

# N108, report 3 (Theorem C, splitting near direct sums): hostile audit A3

22 December 2026. First version 10:33 PT (work from 10:10 PT). Audited: `constructor_A3.md`, md5 4dcd9d9a5722ca79e1506e6515248b08. No `blind_*` file of the target was opened. Own programs: `code_audit_A3/` (evidence only).

## Verdicts

| Claim | Verdict |
|---|---|
| Theorem C (every solution close to L = Q₁⊕…⊕Q_s is a linear image of a direct sum of solutions of the same dimensions, if at most one Q_a has a segment summand) | **VALID** |
| "Moreover, Q'_a → Q_a if K → L" | **VALID WITH FIX** F2 (one sentence) |
| Corollary (i) (planar bodies, no parallelograms, at most two segments) | **VALID** |
| Corollary (ii), r ≤ 2 | **VALID**; uses claim 7(b) of `projection-body-fixed-points-3d` (verified) |
| Corollary (ii), r = 3 | **VALID, conditional** on Theorem A of `constructor_A2.md` (solutions in ℝ³ close to a cube are prisms), which is under a separate audit |
| Remarks 1 and 4 | wording: F4, F5 |

No error in a statement or in a proof was found. All fixes are in wording.

## 1. The proof

Every line of Sections 1–6 was derived again.

- **The equation (1.1), the constant (1.2).** γ = 2^{d−1}/(d−1)!; the generating measure of ΠK is γ times the image of N^{d−1} under ⋆. The counts Dm_b and the exponents in (1.2) are right.
- **Lemma 1.** R is monotone on both sides of y = 1, so p with H(p) = 1, y = 1 is the worst case and compactness gives κ₁. In the case of equality (2.1) follows with X = ⋆(z,(u_l)); for m+1 vectors with Σr_iu_i = 0 it says that all quotients c_i/r_i, i ∈ S, are equal, and one of them is 0. So every z has only one non-zero coordinate or z_i = 0 where c_i ≠ 0: an isolated line. Complete, also for measures with atoms and for non-generic position (|S| ≤ m).
- **Lemma 2.** (|S|−1)e'+e'' ≥ Σe_i is right for |S| ≥ 2; for |S| = 2 there is equality and no information, and the proof uses only |S| ≥ 3. The step from "a+η_l does not change its sign" to two-valued, then symmetric laws is right. The contradictions ±e±e±e ≠ 0 (|S| = 3) and 3e/2 > e (|S| ≥ 4) are right. All integrals are finite because the left side is at most m times the right side.
- **Section 3.** The minimiser A_j lies in the interior of a fixed ball for large j; (3.1) needs only that A''_j is in the ball, and Φ = min_aΣ_{b≠a}H_b. Tightness, the choice of R_j, N_j(𝓔_j) → 0 and Φ ≥ C⁻¹R_jF_j on 𝓔_j are right.
- **Lemma 3.** Φ_j is Borel, homogeneous and bounded by C|v_a|, so (1.1) applies. Only the main classes contribute, because |T_a| is continuous and vanishes for all others in the limit. T¹_b is determined by n_i⁰·T¹_b = n_i⁰·ℓ^{(i)}T⁰ for the m_b normals in P_b; the other blocks do not enter. The three groups of vectors (those that give ℓ^{(i)}, those that give n_i⁰, those that give the direction of T⁰) are disjoint, so the independence is right, and the weights are the factors of |T⁰|. The transposed form of Lemma 2 for 𝒯 needs first moments and mean 0 of ℓu for almost every u; this is supplied. If a or b is one-dimensional, 𝒮 or 𝒯 is the identity and the other one gives the conclusion.
- **Lemma 4.** The structure of n_i and T, both counts Dm_am_b and the product of the weights are right; the coefficient is c_Lm_am_b/(Z_aZ_b).
- **Lemma 5.** Each pair of blocks contains one that is not exceptional; Lemma 1 is used there and the triangle inequality in the other one. The second part is stated for arbitrary sequences w^{(j)} and measures ν_{c,j}, as it must be, because the measures of K_j can move atoms; the lower limits use open sets.
- **Section 6.** All terms dropped are nonnegative. The error CF_j is at most C'Φ(w)/R_j on 𝓔_j. With m = 1 this gives c_L ≥ (1+κ₁)c_L.

**The points named in the task.**
1. *Is the normalization legal for all solutions close to L?* Yes. It is a choice of one linear map 1+A_j for each solution, by minimality in a small ball; K_j ↦ (1+A_j)K_j maps solutions to solutions. If the minimum is 0, the solution is a direct sum in the blocks, and there is nothing to prove.
2. *Constants of the summands.* They are compatible. For every solution c = |ΠQ|/|Q|, since |ΠQ| = V(Q,…,Q,Π²Q) = c|Q|. For K ⊂ ℝ^k, M ⊂ ℝ^m both components of Π²(K⊕M) get the factor |K|^{m−1}|M|^{k−1}|ΠK||ΠM|, for all scalings of K and M. The report gives only half of this reason (F1).
3. *"Close".* Banach–Mazur distance; for origin-symmetric bodies this is Hausdorff distance after a linear map. ε depends on L, is not explicit, and tends to 0 when a summand C_i tends to a parallelogram (κ₁ → 0).
4. *Summands of dimension one and two.* A segment and a parallelogram have an isolated line, all other planar bodies have none. Every symmetric planar body is a solution with c = 4, so for planar summands the theorem gives everything.
5. *Quoted facts.* Only in Corollary (ii). Claim 7(b) of the ninth pass is for the Banach–Mazur distance and without regularity, as needed.
6. *Known examples.* By Weil (1971) the polytopes with Π²K = cK are the direct sums of symmetric polygons and segments; the theorem agrees with this, also for the solutions near a sum with two segments. Near a cube the direct sums are of several types (different pairs of segments can be replaced by planar bodies), and the theorem does not apply when the segments are put into different summands. No contradiction with the local theorems near the ball (Saroglou–Zvavitch 2017, Ivaki 2018).

## 2. Required fixes (wording)

- **F1 (Section 0).** "Direct sums of solutions are solutions, because Π(K⊕M) = |M|ΠK⊕|K|ΠM": add "and c = |ΠQ|/|Q| for every solution, so that both summands get the same constant".
- **F2 (Section 3, end of Section 6).** For "Moreover, Q'_a → Q_a" the argument has to start from F_j > 0 for infinitely many j (the minimum over the small ball), not from "not linear images of direct sums". The proof uses nothing but F_j > 0. So F_j = 0 for all large j, and (1+A_j)K_j is a direct sum with A_j → 0. One sentence.
- **F3 (Corollary (ii), sheet text).** Name the dependence of the case of three segments on report 2.
- **F4 (Remark 1).** "The assumption on the segments is necessary" is too strong. It cannot be omitted: for L = (C⊕[−1,1])⊕[−1,1] the solutions C⊕C' with C' near a square are not direct sums of dimensions 3 and 1. But for L = (C⊕[−1,1]²)⊕[−1,1] the conclusion holds although two summands have a segment summand (Theorem C with the blocks C, [−1,1]³ and report 2).
- **F5 (Remark 4).** The value 1.5 for "four segments in general position" belongs to e₁, e₂, e₃, e₁+e₂+e₃. For other lengths of the last segment it is smaller (1.055 for the factor 0.03) and tends to 1. The same holds for 1.12.
- **F6 (Remark 2).** Mention that near the ball B^m, m ≥ 4, the solutions are known under regularity assumptions (Saroglou–Zvavitch: density of S_K close to a constant; Ivaki: C²). What is open is closeness in the Banach–Mazur distance.

## 3. Numerical tests

| Test | Result |
|---|---|
| Π²L = c_LL and (1.2), random blocks 2+2, 2+1+1, 3+1 (ℝ⁴), 2+2+1, 3+2 (ℝ⁵), random scalings | relative error ≤ 10⁻¹⁵ |
| Lemma 4 against the definition of G(w), random w, the same blocks | relative error ≤ 2·10⁻¹⁵ |
| inf_w G(w)/(c_LΦ(w)) against the bound 1+κ₁ of Lemma 5 | the bound holds in all cases; it is attained for a hexagon and a parallelogram |
| w in the plane of two generating segments | 1 (two parallelograms), 4/3, 16/9, as reported; 1 for a prism and a segment |
| L = B³⊕[−s,s], Monte Carlo from the definition | agrees with Lemma 4 (2.70, 2.00, 2.67 for three w) |
| Lemma 1, m = 2, 3, 4 | > 1 without an isolated line, 1.000000 with one |
| Lemma 2, exact sums over random atomic laws, m = 2, 3, 4 | ratio > 1 without an isolated line; 1 for three lines in ℝ³ and for a prism with ω on the isolated line |
| T¹_b = ℓT⁰, blocks 2+2, 3+1, 3+2, 3+3, 4+2 | error ≤ 2·10⁻⁸ at F = 10⁻⁶ |
| Π² on 216 random zonotopes in ℝ⁴ at distance 10⁻⁴ to 5·10⁻³ from C₁⊕C₂ (tilts, additional vectors, both): r = F(Π²K)/(cF(K)), F the deviation from the direct sums after the best linear map; a solution has r = 1 | r ≥ 1.33 if one of the C_i is not a parallelogram |
| Search for the smallest r by descent | 1.333 for a regular hexagon and a parallelogram, that is 1+κ₁ |

## 4. Novelty

Searched on 22 December 2026: arXiv (projection bodies, all 55 titles; Petty; zonoids; fixed points; direct sums; Minkowski valuations), citing works, web. Known: polytopes (Weil 1971); near the ball under regularity assumptions (Saroglou–Zvavitch 2017, Ivaki 2018); solutions near prisms and near ellipsoids in ℝ³ (this project). The papers of November 2026 on Petty's polar projection problem concern the operator K ↦ (ΠK)° and have only ellipsoids as fixed points. Theorem C and the corollary are **new as far as we can tell**.

## 5. Wording accepted for the sheet

"**Splitting.** Let L ⊂ ℝ^d be a direct sum Q₁⊕…⊕Q_s of solutions of Π²Q = cQ, at most one of which is a segment or has a segment as a direct summand. There is ε > 0, depending on L, such that every solution whose Banach–Mazur distance to L is less than 1+ε is a linear image of a direct sum Q'₁⊕…⊕Q'_s of solutions with dim Q'_a = dim Q_a. For example, if L is a direct sum of planar bodies that are not parallelograms and of at most two segments, then all solutions close to L are direct sums of planar bodies and at most one segment. The same holds with three-dimensional ellipsoids as additional summands. For polytopes this follows from Weil's theorem. Not known: the solutions close to a ball of dimension at least 4 (without regularity assumptions), or close to other indecomposable solutions."
Only after a positive audit of report 2, add: "and of at most three segments".

The literature status of N108 stays STILL OPEN; the project status stays partial.
