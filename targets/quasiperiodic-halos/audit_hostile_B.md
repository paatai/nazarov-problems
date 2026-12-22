Curated by Paata Ivanisvili

# Hostile audit B of `targets/quasiperiodic-halos/lead_level_sets.md` (Theorem L, problem N223)

Audited file: md5 a93b0c95fa08109b9019b1dd3ff103a6 (41 lines). Audit: 22 December 2026, 00:50–… PT. Rules: second-run rules for hostile audits. No `blind_*` file was opened. Code: `code_audit_B/`. Papers were read in /tmp only.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| **Theorem L** (F ≥ 0 Hölder with exponent a, compact support, F ≢ 0: for almost every u ∈ (0, max F), L_N(W_u) ≥ c(n,a) ln^nN for all real N ≥ N_0(F,u)) | **VALID.** No gap, no fix needed. |
| Corollary 1: every bounded open set is an increasing union of sets W_u that satisfy the conjecture | **VALID, but without content**: finite unions of dyadic cubes already do this. Not for the sheet. |
| Corollary 2: for bounded W, almost every neighbourhood {dist(x,W) < t} satisfies the conjecture | **VALID** (W ≠ ∅). It holds for *every* t > 0 with a constant c(n) (Proposition 3 below). |
| "The level u = 0 is not covered" | Correct, and it cannot be covered in general: *every* bounded open set is a level set {F > u}, u > 0, of a Lipschitz F with compact support (Section 3.3). "Every level" is the conjecture for bounded open sets. |
| Novelty of Theorem L | **New as far as I can tell**; a short consequence of Hanson's fibre inequality and elementary measure theory. For n = 2 and Lipschitz F it already follows from item (ii) of the sheet (Section 3.2). For F ∈ C^n it is much weaker than what Sard's theorem and Liflyand–Ramm–Zaslavsky give (Section 3.2). |

**Required fixes:** none in the proof. In the text: (a) "for every bounded W" → "for every bounded non-empty W"; (b) do not advertise Corollary 1; (c) say that for n = 2, a = 1 the theorem follows from item (ii).

**Free improvements** (same proof, Section 4): uniform in all translations NW_u + b; the exceptional levels form a set of Hausdorff dimension 0; no Borel–Cantelli argument is needed.

**Answer to "can it be pushed to every level or to special classes?"** Yes, in every dimension: Section 4 contains a criterion and proofs that the conjecture holds for *all* large N for bounded sets with an interior corkscrew condition (John domains, Lipschitz domains, arbitrary unions of convex sets of inradius ≥ t), for bounded domains with Hölder boundary, for all bounded semialgebraic and globally subanalytic sets with interior points (in particular all polyhedra), and for all sets that differ from one of these in at most N^{n−ε} lattice points at scale N. One good locally exposed boundary point is enough. **These proofs are mine; nobody else has read them. They must not go on the sheet before a second check** (statements without proofs: Section 8). Finite perimeter does not help. For every bounded open W and most N the method gives only L_N(W)/ln N → ∞.

## 2. Theorem L, line by line

Notation of the file. C denotes constants that depend on F, n, u, not on N.

**(1) and the weights.** For fixed x' = (x_1,…,x_{i−1}) the exponential sum of S is Σ_j a_j(x')e(k_jx_i) with a_j = the sum of the section S_{k_j}. MPS in x_i and integration over x' give (1); this is Hanson's Theorem 1.2 (arXiv:2003.01561). The weights 1/(j+1) decrease. If J sections are non-empty and at most J_b of them have norm < m, the good ones have total weight at least Σ_{j=J_b+1}^{J}1/(j+1) ≥ ln((J+2)/(J_b+2)), *wherever the bad ones stand*. So the case "bad sections first" is the case that is estimated. ✓

**f_i.** F is continuous with compact support, so the maximum over x_1,…,x_i is attained, and f_i has the Hölder constant of F. A section R(k') that is not empty contains k with F(k/N) > u, so f_i(k'/N) > u. ✓

**Step 1.** On the cube k'/N + [0,1/N)^{n−i} the function f_i changes by at most Λ(√n/N)^a ≤ M^{−β_i} for large M, because β_i ≤ a/4 < a. So thin k' give f_i ∈ (u−M^{−β_i}, u+2M^{−β_i}] on the cube. ✓ The cubes are disjoint, have measure N^{−(n−i)} and lie in [−A−1,A+1]^{n−i}. ✓ By Fubini ∫_ℝ|{y : u−h < f_i(y) ≤ u+2h}|du = 3h(2A+2)^{n−i}; the function of u is Borel. ✓ Chebyshev with h = M^{−β_i}: outside a set E_{i,M} of measure ≤ CM^{−β_i/2} the measure is ≤ M^{−β_i/2}. **The set E_{i,M} is defined by M, not by N**, and the inclusion above holds for every real N ∈ [M,2M). So one exceptional set serves the whole dyadic range. ✓ Σ_ν|E_{i,2^ν}| < ∞, so almost every u lies in only finitely many E_{i,M} (Borel–Cantelli), for i = 1,…,n−1 simultaneously. ✓ For i = n: u + M^{−β_n} < max F for large M. ✓

**Step 2.** If F > u+M^{−β_i} at a point over k'/N, then F > u on the ball of radius (M^{−β_i}/Λ)^{1/a} of the i-plane. β_i/a ≤ 1/4, so N times the radius is ≥ cM^{3/4} → ∞. For i ≥ 2 and every integer k_i with |k_i/N − centre| ≤ half the radius, the (i−1)-dimensional ball over (k_i,k')/N has radius ≥ cM^{−β_i/a}, so it contains lattice points at scale N. ✓ For i = 1 count integers in an interval. ✓

**Step 3.** Double counting: Σ_{k'}#{k_i : (k_i,k') ∈ T_{i−1}} = |T_{i−1}|. So the second kind has at most |T_{i−1}|M^{−1+2β_i/a} ≤ 2C_{i−1}N^{n−i}M^{−β_{i−1}/2+2β_i/a} members (N < 2M). The identity β_{i−1}/2 − 2β_i/a = β_i/2 is β_{i−1} = β_i(1+4/a). ✓ **"T_n is empty":** for i = n, k' is the empty index, so |T_n| ∈ {0,1}. R is not thin; and it is of the second kind only if |T_{n−1}| > M^{1−2β_n/a}, while |T_{n−1}| ≤ C N M^{−β_{n−1}/2} and β_{n−1}/2 > 2β_n/a. ✓ T_i contains only k' with non-empty R(k'), and T_{i−1} is counted only among non-empty sections; this is consistent. ✓

**Step 4.** m_1 ≥ c_1 ln(cM^{1−β_1/a}/2) and 1−β_1/a = 3/4. ✓ For i ≥ 2 and k' ∉ T_i: at least J = cM^{1−β_i/a} non-empty sections, at most J_b = M^{1−2β_i/a} of them in T_{i−1}, so the logarithm is ≥ (β_i/a)ln M − C. If there are more than J non-empty sections, (J'+2)/(J_b+2) only grows. ✓ R ∉ T_n gives ‖R‖ ≥ m_n. The product ½c_1^nΠ_{i=2}^n β_i/(2a) depends on n and a only, because β_i/a = (1/4)(1+4/a)^{−(i−1)}. ✓ ln M ≥ ln N − ln 2. ✓

**Attacks that failed.** *All N in a dyadic range:* see Step 1. *Real N:* N is real everywhere. *Measurability:* only sublevel sets of continuous functions occur. *Small N:* N_0 depends on F and u, nothing is claimed for small N. *n = 1:* W_u contains an interval; MPS. *Quantifiers of c:* c(n,a) does not depend on F or u, but N_0 does; for W = ∪W_{u_j} one gets nothing for W, as N_0(u_j) may tend to infinity. *Plateaus:* if |{f_i = u}| > 0, then u is an exceptional level; there are at most countably many such u. *Sections that are non-empty only because of far away pieces of W_u:* they are covered, because f_i is a maximum over the whole i-plane. *Iteration of (1):* the lower bound m_{i−1} is used only for sections outside T_{i−1}, and the exponential sums of different sections are never compared. *Order ln^n is best possible here:* F = (1−max|x_j|)_+ has cubes as level sets.

**Numerics** (`thin_rows.py`, `norms.py`; no proof depends on them). Lacunary F with exact exponents a = 1 and a = 1/2, random levels and translations: the number of rows with fewer than √N points divided by N^{1−a/2} stays bounded (0.1–2.0) for N = 64, 256, 1024. ‖R‖/ln²N does not decrease for N = 16,…,128 (1.2–2.2, and 0.40–0.60 for a small level set that has only 14 points at N = 16). ‖R‖ divided by the fibre sum Σ‖row_j‖/j lies between 0.85 and 2.9, far above 1/30. J_b one-point rows standing first: ‖R‖/(ln((P+1)/(J_b+1))ln N) grows from 0.37 to 5.0 as J_b goes from 0 to N.


**(Sections 3–9 in preparation, 02:00 PT.)**
