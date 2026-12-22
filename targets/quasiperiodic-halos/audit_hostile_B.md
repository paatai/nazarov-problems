Curated by Paata Ivanisvili

# Hostile audit B of `targets/quasiperiodic-halos/lead_level_sets.md` (Theorem L, problem N223)

Audited file: md5 a93b0c95fa08109b9019b1dd3ff103a6 (41 lines). Audit: 22 December 2026, 00:50–02:04 PT. Rules: second-run rules for hostile audits. No `blind_*` file was opened. Code: `code_audit_B/`. Papers were read in /tmp only.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| **Theorem L** (F ≥ 0 Hölder with exponent a, compact support, F ≢ 0: for almost every u ∈ (0, max F), L_N(W_u) ≥ c(n,a) ln^nN for all real N ≥ N_0(F,u)) | **VALID.** No gap, no fix needed. |
| Corollary 1: every bounded open set is an increasing union of sets W_u that satisfy the conjecture | **VALID, but without content**: finite unions of dyadic cubes already do this. Not for the sheet. |
| Corollary 2: for bounded W, almost every neighbourhood {dist(x,W) < t} satisfies the conjecture | **VALID** (W ≠ ∅). It should hold for *every* t > 0 with a constant c(n) (Section 4, A). |
| "The level u = 0 is not covered" | Correct, and it cannot be covered in general: *every* bounded open set is a level set {F > u}, u > 0, of a Lipschitz F with compact support (Section 3.3). "Every level" is the conjecture for bounded open sets. |
| Novelty of Theorem L | **New as far as I can tell**; a short consequence of Hanson's fibre inequality and elementary measure theory. For n = 2 and Lipschitz F it already follows from item (ii) of the sheet (Section 3.2). For F ∈ C^n it is much weaker than what Sard's theorem and Liflyand–Ramm–Zaslavsky give (Section 3.2). |

**Required fixes:** none in the proof. In the text: (a) "for every bounded W" → "for every bounded non-empty W"; (b) do not advertise Corollary 1; (c) say that for n = 2, a = 1 the theorem follows from item (ii).

**Free improvements** (same proof; Section 3.4): the bound is uniform in all translations NW_u + b; it holds outside a set of levels of Hausdorff dimension 0; no Borel–Cantelli argument is needed.

**Answer to "can it be pushed to every level or to special classes?"** Not to every level: that is the full conjecture for bounded open sets (Section 3.3). But the method gives much more than Theorem L for sets without very thin parts, in every dimension and for *all* large N; see Section 4 for the statements. The complete proofs are in `constructor_B.md` of this folder. **They are mine and need their own hostile audit and blind reconstruction; nothing of Section 4 may go on the sheet before that.**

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

## 3. Remarks on the statement

**3.1 Corollaries.** (a) W open and bounded, F = dist(·,W^c), u_j ↓ 0 good levels: W = ∪W_{u_j}. True, but W is also an increasing union of finite unions of dyadic cubes, for which the order ln^nN is known (Travaglini 1993, Theorem 1, after a dilation and a translation of the lattice). (b) W ≠ ∅ bounded, F = (T−dist(x,W))_+: true for almost every t < T.

**3.2 What was known.**
- *n = 2, F Lipschitz: a corollary of item (ii) of the sheet* (Theorem `thm:fat` of `paper/lattice-lebesgue`). Let f(t) = max_{x_1}F(x_1,t). A Lipschitz function of one variable maps the set where it is not differentiable and the set where f' = 0 to null sets. So for almost every u, f'(t) exists and is ≠ 0 at every t with f(t) = u. Let t_u = inf{t : f(t) > u} = inf_{W_u}x_2. Then f'(t_u) > 0, so f(t_u+s) ≥ u + sf'(t_u)/2 for 0 < s ≤ s_0, and the section of W_u at height t_u+s contains a segment of length sf'(t_u)/Λ. This is condition (H) with γ = 1. Hence L_N(W_u) ≥ (C_0²/48) ln²N. For a < 1 this argument fails (f may cross the level u infinitely often right after t_u), and for n ≥ 3 condition (H) has no known analogue for arbitrary fibres (Problem `prob:higher` of the paper). There Theorem L is new.
- *F ∈ C^n, n ≥ 2: much more is known.* By Sard's theorem almost every u is a regular value; then ∂W_u is a compact C^n hypersurface, and at a point farthest from the origin all principal curvatures are positive. So L_N(W_u) ≥ cN^{(n−1)/2} (Liflyand 2006, Theorem 1.3; Liflyand–Ramm–Zaslavsky 1996). Theorem L is of interest for functions of low regularity, for example distance functions and maxima of linear functions.

**3.3 "Every level" is the conjecture for open sets.** Let W be bounded and open, u > 0 and F(x) = (u−dist(x,W))_+ + dist(x,W^c). F is Lipschitz with compact support and {F > u} = W. So Theorem L for every level, even only for Lipschitz F, is equivalent to Nazarov's conjecture for all bounded open sets.

**3.4 Stronger form with the same proof.** Let μ_i(I) = |{y ∈ [−A−1,A+1]^{n−i} : f_i(y) ∈ I}|, 1 ≤ i ≤ n−1. Let R = ℤ^n∩(NW_u+b), b = (b',b''), and let the section over k' be non-empty; put y = (k'−b'')/N. If the section of W_u over y contains no i-ball of radius δ, then u < f_i(y) ≤ u+Λδ^a, and |f_i−u| ≤ 2Λδ^a on y+[0,1/N)^{n−i} as soon as √n/N ≤ δ. The cubes are disjoint, so the number of these k' is ≤ N^{n−i}μ_i([u−2Λδ^a,u+2Λδ^a]), **for all N and b at once.**
- *Almost every u:* v ↦ μ_i((−∞,v]) is monotone, hence differentiable almost everywhere (Lebesgue). So μ_i([u−t,u+t]) ≤ C_ut, and there are at most CN^{n−i}δ^a thin sections. Steps 2–4 then work with δ = N^{−β_i/a}. This replaces Chebyshev and Borel–Cantelli.
- *Exceptional levels:* for s ∈ (0,1) let E_s = {u : limsup_{t→0}t^{−s}μ_i([u−t,u+t]) = ∞}. Given K > 0, cover E_s by arbitrarily short intervals [u−t,u+t] with μ_i ≥ Kt^s and select disjoint ones whose 5-fold enlargements cover E_s (Vitali): Σ(10t_j)^s ≤ 10^sμ_i(ℝ)/K. So E_s has s-dimensional Hausdorff measure 0. If u ∉ E_s for all i, there are at most CN^{n−i}δ^{as} thin sections, and the proof works with a replaced by as in the count. So for all u outside a set of Hausdorff dimension 0 the conjecture holds for W_u, with a constant c(n,a,s(u)) and uniformly in b.

## 4. What the method gives beyond Theorem L (statements; proofs in `constructor_B.md`)

A bound "‖ℤ^n∩(NW+b)‖ ≥ c ln^nN for all real N ≥ N_0(W) and all b ∈ ℝ^n" is claimed for the following bounded W ⊂ ℝ^n, n arbitrary.
- **A.** (i) W ≠ ∅ has an interior corkscrew condition: for x ∈ W, 0 < r ≤ r_0 there is a ball B(z,cr) ⊂ W∩B(x,r) (John domains; every set between such a set and its closure). (ii) W has uniform interior cones or horns {sν+w : |w| < c_0s^{1/α}, 0 < s < h_0} at all its points, with finitely many directions ν (domains with Hölder or Lipschitz boundary; arbitrary unions of convex sets of inradius ≥ t; all neighbourhoods {dist(·,E) < t}, t > 0). For α = 1 the constant is c(n).
- **B.** The condition in A is needed only near *one* point q of the closure of W, or of the complement, that is locally exposed (strictly minimizes a linear function on cl W∩B̄(q,r_1)). W is arbitrary elsewhere.
- **C.** Stability: at most N^{n−ε} added or removed lattice points do not matter.
- **D.** W is semialgebraic or globally subanalytic with interior points; all polyhedra, with a constant c(n).
- **E.** L_N(W)/ln N → ∞ for every bounded domain (n ≥ 2), without the unrefereed inverse theorem on which the sheet's version depends.
- **F.** The quasi-periodic halos of item (vi) in every dimension n, with the order ln^nN and Hölder profiles.

**What does not work.** *Finite perimeter:* sets of finite perimeter are defined up to null sets, but the Lebesgue constants are not: by item (i) of the sheet the full conjecture is equivalent to its case W = [0,1)^n∪Z with Z countable, and these sets have finite perimeter. For open W with H^{n−1}(∂W) < ∞ thin sections can be too frequent: for the cusp |x_1| < e^{−1/x_2} the number of rows with fewer than √N points is ≍ N/ln N (`thin_rows.py`, part (C): the number times ln N/N is 1.58, 1.70, 1.76, 1.80 for N = 2^8, 2^12, 2^16, 2^20; the limit is 2), so fibres give only ln N·ln ln N. *Every bounded open W and most N:* fibre arguments need that the measure of the set of thin sections decays like a power of the thickness. For a fixed W it tends to 0, but as slowly as we like. So the full order for every bounded open W and most N stays open.

## 5. Literature and novelty of Theorem L

Read in this audit (statements and introductions, and the proofs where they matter): Hanson arXiv:2003.01561 (Theorems 1.1–1.4; Theorem 1.3 needs *all* iterated fibres large, which fails here); Burgin–Mao arXiv:2609.26619 (spherical models, partition decoupling; among dilates only convex sets); Kolomoitsev–Lomako arXiv:1801.00608 and Dencker–Erb–Kolomoitsev–Lomako arXiv:1608.03451 (convex and polyhedral sets); Liflyand 2006 (Sections 1, 4.2, 6; Theorem 1.3; statement (6.1) "for each polyhedron"); Travaglini 1993 (Theorem 1); Lebedev arXiv:1201.0408 (Fourier transforms of indicators of C¹ domains in L^p, p > 1; nothing for L¹). Only abstracts, or earlier notes of the project: Petridis arXiv:1110.2014, Nazarov–Podkorytov 1995, Yudin 1979, Liflyand–Ramm–Zaslavsky 1996, Brandolini 1993, Trigub 1980, D'yachenko 1988 (sets of monotone type). Not accessible: Ganzburg–Liflyand 2019 (book chapter).
Other fields: Green–Sanders (Ann. of Math. 168 (2008); Geom. Funct. Anal. 18 (2008)) and Sanders (Geom. Funct. Anal. 21 (2011)) describe integer-valued functions with *bounded* Wiener norm; Hatami–Hosseini–Lovett (FOCS 2016; SIAM J. Comput. 47 (2018)) and later papers on the spectral norm of Boolean functions concern 𝔽_2^n. They give no lower bound that grows like a power of ln N for dilates of a fixed set. The inverse results of Bloom–Green (arXiv:2602.16482) and Alsalem (arXiv:2612.03970, unrefereed) concern norms ≤ K ln|A|; the latter would give L_N(W)/ln N → ∞, not a power.
Searches of 22 December 2026: arXiv, 29 phrase queries ("Lebesgue constants" with multiple, polyhedra, non-convex, level sets, fractal, lower bound, domain, Podkorytov, Liflyand; "L^1 norm" with exponential sums and with Dirichlet kernel; "Wiener norm", "spectral norm", "Fourier algebra" with indicator functions; superlevel sets and Fourier; Littlewood problem; McGehee and Pigno); Crossref, 13 title searches; two web searches. The works citing Liflyand 2006, Hanson and Travaglini were listed in earlier audits of the project (December 2026). No lower bound of order ln^nN for non-convex sets beyond polyhedra, corners and curved pieces, and nothing on level sets, was found.
**Verdict:** Theorem L is new as far as I can tell for n ≥ 3, and for n = 2 with a < 1. For n = 2, a = 1 it follows from item (ii) of the sheet. It is a short consequence of Hanson's inequality; it settles the conjecture for no *given* set, but for almost every member of every one-parameter family {F > u}.

## 6. Consequences for `paper/lattice-lebesgue` (main.tex, md5 b4b4c3fa6074e8289d5b61509f14d5fe; not changed)

- Theorem L can be added as a short section (one page). It is the first result of the project for general sets in dimension n ≥ 3 without convexity near an extreme point.
- Line 1479, Problem `prob:higher` ("Find an analogue of Theorem `thm:fat` for n ≥ 3 …"): Theorem L does not answer it, but its counting of bad sections is a partial answer: "fat" need not hold for every fibre of every order, it is enough that exceptions are rare with a power rate.
- Lines 1061, 1064, 1449 (quasi-periodic profiles): already listed in `AUDIT.md`.
- If Section 4 is confirmed: also line 90 (the superlogarithmic growth "would" follow from an unrefereed preprint), line 175 (protrusions on finitely many hyperplanes), lines 198–199 and Problem `prob:higher` become outdated.

## 7. Accepted wording for the sheet

> (vii) *Almost every superlevel set, in every dimension* (December 2026; not in the paper). Let F: ℝ^n → [0,∞) be Hölder continuous with exponent a ∈ (0,1] and compact support, F ≢ 0, and W_u = {F > u}. For almost every u ∈ (0, max F) there is N_0(F,u) such that ‖ℤ^n∩(NW_u+b)‖ ≥ c ln^nN for all real N ≥ N_0(F,u) and all b ∈ ℝ^n, where c > 0 depends only on n and a. So the conjecture holds for almost every set W_u; for example, for every bounded set E ≠ ∅, for almost every neighbourhood {x : dist(x,E) < t}. The exceptional levels cannot be avoided by this method: every bounded open set is a superlevel set of a Lipschitz function, so the statement for all levels would be the conjecture for all bounded open sets.

Credits: McGehee–Pigno–Smith and Hanson's fibre inequality; for n = 2 and Lipschitz F the statement follows from (ii); for F of class C^n Sard's theorem and Liflyand–Ramm–Zaslavsky give growth of order N^{(n−1)/2}. "New as far as we can tell." The strengthening "for all u outside a set of Hausdorff dimension 0, with c depending also on u" (3.4) may be added if the blind reconstruction confirms it. N223 stays **partial**, literature status **STILL OPEN**.
