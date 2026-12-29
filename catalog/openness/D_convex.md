# Openness check D: convex geometry (sections and projections, intersection and projection bodies, centroids, flotation, constant width)

Scope: 30 candidate IDs from P001, P025, P027, P051, P055, P068, P076, P073, P116, P130, P137, P139, P140, P144, in 24 blocks.
Twins share one block, and the heading lists all IDs.
All searches and checks were run on 2026-12-06. Tools used: arXiv API (abstract searches), OpenAlex (citing works, full-text search), zbMATH Open API, WebSearch, the MathOverflow/MSE search pages, and direct reading of TeX sources or full texts.

## Summary

| Status | Blocks | IDs |
|---|---|---|
| SOLVED | 5 | P025-Q1, P027-Q1, P116-Q1, P137-Q6, P139-Q1 (unrefereed arXiv preprint, Nov 2026) |
| PARTIALLY SOLVED | 2 | P068-Q1 / P076-Q1, P139-Q3 |
| STILL OPEN | 13 | P051-Q2, P068-Q2 / P076-Q2, P073-Q1 / P137-Q2 / P137-Q9, P073-Q2 / P137-Q1, P130-Q1 / P137-Q8, P130-Q2, P137-Q3, P137-Q4, P137-Q5, P137-Q7, P139-Q2, P144-Q1, P144-Q2 |
| UNCLEAR | 4 | P001-Q1 (claimed solved, machine-checked, unrefereed, Nov 2026), P051-Q1 (methodological question), P055-Q1 (claimed solved, machine-checked, unrefereed, Oct 2026), P140-Q1 (n = 3 claimed in an AI-assisted unrefereed preprint, Dec 2026; n ≥ 4 open; moved from STILL OPEN in the re-check of 2026-12-20) |

By ID: 5 SOLVED, 3 PARTIALLY SOLVED, 19 STILL OPEN, 3 UNCLEAR.

- 2026-12-29: P130-Q2 is now SOLVED (preprint; every n ≥ 3), after two complete independent readings of the proof; see the last line of its block.
- 2026-12-28: P137-Q3 is now SOLVED (preprint), and P130-Q2 is now PARTIALLY SOLVED (n = 3 solved, preprint), each after two complete independent readings of the proof; see the last lines of their blocks.
- 2026-12-22: P144-Q1 is now SOLVED (unrefereed public proof), after two complete independent readings of the proof; see the last two lines of its block.
- 2026-12-22: P001-Q1 is now SOLVED (preprint), after two complete independent readings of the proof; see the last line of its block.
- 2026-12-22: P140-Q1 is now PARTIALLY SOLVED (n = 3 solved, preprint, after two complete independent readings of the proof; n ≥ 4 open); see the last line of its block.
- 2026-12-21: P055-Q1 is now SOLVED (preprint), after two complete independent readings of the proof; see the last line of its block. The counts above and the labelling note below are those of the earlier checks.

Labelling note. P001-Q1 and P055-Q1 rest on unrefereed 2026 proofs that are formally verified in Lean 4; under the status policy for unrefereed claims (catalog/INSTRUCTIONS_openness.md) they are UNCLEAR, as in their blocks. P139-Q1 rests on an unrefereed Nov 2026 arXiv preprint by the group that posed the question. P025-Q1 rests on an unrefereed May 2026 preprint that a second group has already re-proved. If unrefereed claims should always count as UNCLEAR, reclassify these; none of them is worth attacking.

New findings that change catalogue assessments:
- P139-Q2: the suspected value 1/12 of the constant in NRY's auxiliary inequality (**) is false. A pentagon with rational vertices gives 0.09019 > 1/12, and a sheared limit gives 0.0902866. The sharp value lies in [0.0902865, 1/6].
- P025-Q1 is solved by Letwin–Mikulincer (2026) together with Klartag–Lehec (2025). P027-Q1 is solved by Paouris (2006) together with Klartag–Lehec.
- P068-Q1 / P076-Q1: Milman–Shabelman–Yehudayoff (Invent. Math. 2025) settle fixed points and period-2 points with T scalar. Period m ≥ 3 is still open (Spektor, Jul 2026). The GL-twisted fixed-point case IK = TK with T not symmetric or skew is not literally covered.
- P140-Q1: the best lower bound for constant-width volume in R³ is now 0.41275·w³ (Jiang, Oct 2026); Meissner's bodies give 0.419860·w³.

---

### P001-Q1: Reinhardt's problem (the smoothed octagon is the worst packer)
- Statement: Among centrally symmetric convex bodies K ⊂ R², the lattice packing density |K|/(4Δ(K)) is minimized exactly by the affine images of the smoothed octagon, with minimum δ_oct = (8 − 4√2 − ln 2)/(2√2 − 1) ≈ 0.902414.
- Status: SOLVED (preprint), since 2026-12-22; see the last line of this block. Earlier: UNCLEAR (claimed solved: an AI-generated machine-checked Lean proof and two unrefereed 2026 human preprints; no refereed proof yet)
- Evidence:
  - A machine-checked Lean 4 proof in a public code repository ("lean4-smoothed-octagon"). It is AI-generated and was entered in a public registry of formal proofs on 2026-11-09. It was also posted as an AI-generated preprint (id 2611.01240) on a preprint server for AI-generated papers. I checked the main formal statement. It bounds the density of every packing of the plane by congruent copies of a centrally symmetric convex body. For such bodies this is equivalent to the lattice statement, since packing density equals lattice packing density (L. Fejes Tóth 1950, Rogers 1951).
  - Independent human proofs: F. Xue, arXiv:2611.21470 (Nov 2026, v2 Nov 22, about 430 pp.), and L. Schmutz, DOI 10.5281/zenodo.24268922 (2026).
  - T. C. Hales, note "Streamlining three recent proofs …" (Nov 25, 2026), compares and streamlines the three proofs.
  - Earlier work: Nazarov 1986 (local extremality, P001); Hales arXiv:1103.4518 and arXiv:1703.01352 (optimal-control reformulation); Hales–Vajjha arXiv:2405.04331.
  - Caveat: unrefereed, but formally verified and re-proved independently.
- Most recent confirmation of openness: n/a.
- Best known results now: min δ_L(K) = δ_oct ≈ 0.902414, attained only by affine images of the smoothed octagon.
- Searches done (2026-12-06):
  - arXiv API: abs:"smoothed octagon" (3 hits: 1103.4518, 1703.01352, 2405.04331); ti:Reinhardt AND abs:packing (4).
  - WebSearch: "Reinhardt conjecture smoothed octagon proof 2026" and variants (about 5 links each; they found the four 2026 items above).
  - MathOverflow "smoothed octagon" (6), "Reinhardt packing" (0); MSE "smoothed octagon" (9, irrelevant), "Reinhardt packing" (1, irrelevant).
  - Read the formal statement in the repository.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low (already solved); key difficulty=n/a;
  suggested angle=none.
- 2026-12-22: **SOLVED (preprint).** T. C. Hales, "Streamlining three recent proofs of the Reinhardt conjecture", preprint 2611.01057v1, hexagonmath.org, 25 November 2026 (unrefereed; automated assistance disclosed by the author), Theorem 1: for every centrally symmetric convex body K ⊂ R² the packing density is ≥ (8 − 4√2 − ln 2)/(2√2 − 1), with equality exactly for the invertible affine images of the smoothed octagon; the proof bounds the lattice density |K|/(4Δ(K)). It combines ideas of three independent proofs of November 2026: T.-A. Vu-Le (formal proof, registered 9 November), L. Schmutz (DOI 10.5281/zenodo.24268922, 16 November), F. Xue (arXiv:2611.21470, 16 November, v2 22 November). Complete proof of Hales' text read line by line, independently, by two readers, no gap; finite computations repeated with other programs; quoted results that are only sketched in their sources proved in full (`catalog/recheck/deep_check_N101_A.md`, `catalog/recheck/deep_check_N101_B.md`; sheet N101). The three other proofs were not checked by this project. Nothing of the question remains open.

### P025-Q1: Milman's question on ψ₂-directions
- Statement: Is there a universal constant C such that every isotropic convex body K ⊂ R^n (volume 1) has a direction θ ∈ S^{n−1} with ‖⟨·,θ⟩‖_{ψ₂(K)} ≤ C?
- Status: SOLVED
- Evidence:
  - B. Letwin, D. Mikulincer, "Dimension-free Gaussian tail estimates for linear functionals on convex bodies", arXiv:2605.10939 (May 2026). Every centered convex body K ⊂ R^n of volume 1 admits an orthonormal set Θ with |Θ| ≥ 9n/10 such that c√p‖⟨·,v⟩‖₂ ≤ ‖⟨·,v⟩‖_p ≤ C√p‖⟨·,v⟩‖₂ for all v ∈ Θ and p ≥ 1, so ‖⟨·,v⟩‖_{ψ₂} ≤ C′‖⟨·,v⟩‖₂.
  - For isotropic K, ‖⟨·,v⟩‖₂ = L_K ≤ C by B. Klartag, J. Lehec, "Affirmative resolution of Bourgain's slicing problem using Guan's bound", Geom. Funct. Anal. 35 (2025) 1147–1168, DOI 10.1007/s00039-025-00718-w. Hence ‖⟨·,v⟩‖_{ψ₂} ≤ C″ for at least 9n/10 orthonormal directions.
  - Second proof, through the subgaussian body Ψ₂(K): A. Giannopoulos, M. Pafis, N. Tziotziou, arXiv:2608.10241 (Aug 2026), who write "Very recently, Letwin and Mikulincer answered Milman's question affirmatively."
  - "Most directions" in measure is false (the ℓ₁^n example in P025), so the 9n/10-orthonormal form is the right strong version.
- Most recent confirmation of openness: n/a.
- Best known results now: a ψ₂-constant ≤ C holds for at least 9n/10 orthonormal directions (LM). Earlier bounds: polylog(n) (Klartag 2007), slightly better (Giannopoulos–Pajor–Paouris 2007), O(√log n) (Giannopoulos–Paouris–Valettas 2011/12).
- Searches done (2026-12-06):
  - arXiv API: abs:"subgaussian directions" (1: 2608.10241); abs:"sub-gaussian directions" (0); abs:"psi_2" AND abs:isotropic AND abs:direction (0); abs:"psi_2" AND abs:"convex body" AND abs:"linear functionals" (0).
  - OpenAlex: title search found LM (W7160938414); cites:W7160938414 (2 hits, including 2608.10241).
  - Read the introduction of the 2608.10241 source.
  - MathOverflow/MSE "subgaussian direction convex body" (0/0).
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low (already solved); key difficulty=n/a;
  suggested angle=none.

### P027-Q1: (1.3) without unconditionality
- Statement: Are there universal t₀, c > 0 such that every isotropic convex body K ⊂ R^n of volume 1 satisfies vol_n{x ∈ K : |x| ≥ t√n} ≤ e^{−ct√n} for all t ≥ t₀?
- Status: SOLVED
- Evidence:
  - G. Paouris, "Concentration of mass on convex bodies", Geom. Funct. Anal. 16 (2006) 1021–1049, DOI 10.1007/s00039-006-0584-5: vol{x ∈ K : |x| ≥ c₁t√n·L_K} ≤ e^{−t√n} for t ≥ 1, for every isotropic K.
  - With L_K ≤ C (Klartag–Lehec, GAFA 2025, DOI 10.1007/s00039-025-00718-w), this gives (1.3) with t₀ = c₁C and c = 1/(c₁C).
  - Conversely, (1.3) forces L_K = O(1), since |x| concentrates around √n·L_K. So (1.3) is exactly "Paouris + slicing". Unconditionality was needed in 2003 only because L_K = O(1) was then known only for unconditional bodies (Bourgain). This derivation is mine and standard.
  - Gardner's "Geometric Tomography" corrections and update, Version 3.0 (Sep 14, 2026), also refers to "the slicing problem, Problem 8.3—solved in 2024".
- Most recent confirmation of openness: n/a.
- Best known results now: (1.3) holds for all isotropic convex bodies, and more generally for isotropic log-concave measures.
- Searches done (2026-12-06):
  - arXiv API: abs:"Paouris" AND abs:"isotropic constant" AND abs:"Euclidean norm" (0).
  - OpenAlex title searches for Klartag–Lehec (GAFA 2025) and Paouris (GAFA 2006).
  - Gardner's update V3.0.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low (already solved); key difficulty=n/a;
  suggested angle=none.

### P051-Q1: deriving the sharp dimensional dilation inequality from the dimension-free one
- Statement: Can the sharp inequality |A|^{1/n} ≥ δ|A_δ|^{1/n} + (1 − δ)|K|^{1/n} (A ⊂ K ⊂ R^n convex, A_δ the δ-dilation) be deduced from the dimension-free |A| ≥ |A_δ|^δ|K|^{1−δ}, the way additive Brunn–Minkowski follows from its multiplicative form?
- Status: UNCLEAR
- Evidence:
  - This is a methodological question with no definite yes/no content; both inequalities are theorems.
  - Bobkov–Nazarov 2007/08 (P051) prove μ(A) ≥ (δμ(A_δ)^κ + 1 − δ)^{1/κ} for κ-concave μ.
  - Independently, M. Fradelizi, Electron. J. Probab. 14 (2009), no. 71, 2068–2090, DOI 10.1214/ejp.v14-695.
  - No later paper discusses such a derivation. I scanned the titles of the 20 OpenAlex works citing BN and the 29 citing Fradelizi, and opened Tsuji 2021 and Tsuji 2024.
- Most recent confirmation of openness: none found; nobody has restated the question.
- Best known results now: both inequalities are proved (by localization and rearrangement).
- Searches done (2026-12-06):
  - arXiv API: abs:"dilation" AND abs:"concave measures" (4); abs:"dilation inequalities" (4); abs:"dilation-type" (5); abs:"Nazarov" AND abs:"Sodin" AND abs:"Volberg" AND abs:dilation (1: Fradelizi).
  - OpenAlex: cites:W2031568495 (BN, 20); cites:W2122977648 (Fradelizi, 29).
  - zbMATH "dilation-type inequalities" (5).
  - MathOverflow "dilation inequality log-concave" (1, irrelevant), "dilation Nazarov" (2, irrelevant); MSE (0/0).
- Attack assessment: precision=vague; tractability in a 2-day intense effort=medium; key difficulty=A_δ is determined by A, so there is no free scaling parameter to tensorize;
  suggested angle=apply the dimension-free inequality to the sub-bodies K′ ⊂ K and use (A ∩ K′)_δ ⊇ A_δ ∩ K′, or apply it to product/cone liftings of K in R^{n+m}, then optimize.
- Update 2026-12-22 (project result, N104): status unchanged, UNCLEAR (a question about a method); partial answer, verified by a hostile audit and a blind reconstruction. In every dimension the sharp inequality does not follow from the dimension-free one by arguments that use only the formal properties of A ↦ A_δ; an extension property on intervals is sufficient, but only through the known theorem; for n = 1 there is a derivation by a change of scale. Open for n ≥ 2. `targets/dilation-from-dimension-free-2/AUDIT.md`. Citing works of Bobkov–Nazarov and Fradelizi 2009 scanned again on 22 December 2026: no paper on such a derivation.

### P051-Q2: a transport proof of the sharp dilation inequalities
- Statement: Give a proof by transference plans (Knothe-type or other transport maps) of the sharp inequality μ(A) ≥ (δμ(A_δ)^κ + 1 − δ)^{1/κ} for κ-concave probability measures μ, already for measures on an interval.
- Status: STILL OPEN
- Evidence:
  - The known sharp proofs use Lovász–Simonovits localization plus a one-dimensional rearrangement: Nazarov–Sodin–Volberg 2002 for κ = 0, Bobkov–Nazarov 2007/08, and Fradelizi 2009.
  - Klartag's needle decomposition via L¹ optimal transport (Mem. AMS 2017, arXiv:1408.6322) replaces the localization step only.
  - S. Tsuji, Anal. Geom. Metr. Spaces 9 (2021), DOI 10.1515/agms-2020-0128, arXiv:2104.04705, extends the sharp inequalities to weighted Riemannian manifolds this way. His one-dimensional step is still the NSV/BN decreasing rearrangement.
  - Transport by triangular maps gives only weaker forms (Bobkov). Tsuji, Electron. J. Probab. (2024), DOI 10.1214/24-ejp1122, arXiv:2305.07268, gives no transport proof either.
- Most recent confirmation of openness:
  - Tsuji 2021 (arXiv:2104.04705, §1): "Bobkov [B1], [B2] showed a weak type of (a) using triangular maps in mass transport theory, and Bobkov and Nazarov [BN] and Fradelizi [F] used the localization method to prove (a)."
  - The same paper: "we can completely recover Theorem [Klartag's] by combining the subsequent arguments in this paper with … the decreasing rearrangement used in [NSV] and [BN]".
  - No 2022–2026 paper gives a transport proof.
- Best known results now: the sharp inequality for all κ ≤ 1 (localization and rearrangement); transport gives only non-sharp forms.
- Searches done (2026-12-06):
  - arXiv API: abs:transference AND abs:dilation (182, all unrelated once filtered for convex/log-concave abstracts); abs:Knothe AND abs:dilation (0); abs:dilation AND abs:"log-concave" AND abs:transport (0); abs:"convex measures" AND abs:"large deviations" (1); abs:"Lovasz-Simonovits" AND abs:dilation (0).
  - OpenAlex full-text "dilation inequality" AND transport, 2024+ (4; only Tsuji 2024 relevant); citing works of BN (20) and Fradelizi (29), titles scanned.
  - Grepped the sources of 2104.04705 and 2305.07268.
  - MathOverflow/MSE as in P051-Q1.
- Attack assessment: precision=semi; tractability in a 2-day intense effort=medium; key difficulty=A_δ is defined through Lebesgue measure on segments, which transport maps distort, so the dilation structure is not preserved;
  suggested angle=in dimension one, push μ to the extremal κ-affine density by the monotone map and prove the inequality for the image set via convexity of the quantile function. That would give a 1D transport proof, which Knothe maps could then lift.
- 2026-12-22: status unchanged (STILL OPEN in the literature for n ≥ 2; no new paper found among the works citing Bobkov–Nazarov). Own results: for n = 1 the sharp inequality follows from one transference plan; for every n ≥ 2 the density of A on the transport segments of the Knothe map or of the Brenier map does not suffice (counterexamples with uniform measures, every δ, every κ ≤ 1/n). Open: a proof through these maps with more information, or through other maps. Sheet N105, `targets/dilation-transport-2/AUDIT.md`.
- 2026-12-22 (07:17 PT): literature status unchanged (STILL OPEN); own result, stays partial. In every dimension n ≥ 2 the sharp inequality follows from the density of A on the initial pieces of the segments of one transference plan, Monge's map for the cost |x−y|, for all κ-concave measures (κ ≤ 1), without smoothness or a first moment. So in the literal sense the question has a positive answer in every dimension; but for n ≥ 2 the proof decomposes the measure into the transport rays (Klartag's needles) and is a localization argument, with which the source contrasts transference plans. Credit added: Klartag himself states the sharp inequality on manifolds (Mem. AMS 249 (2017), no. 1180, Section 5.3, (2); in the published version, not in arXiv:1408.6322v1). Open: a proof for n ≥ 2 by a transference plan without needles. Sheet N105, `targets/dilation-needle-plan/AUDIT.md`.

### P055-Q1: symmetric Mahler conjecture
- Statement: For every origin-symmetric convex body K ⊂ R^n, vol(K)·vol(K°) ≥ 4^n/n!.
- Status: SOLVED (preprint), positive answer in every dimension, since 2026-12-21; see the last line of this block. Earlier: UNCLEAR (claimed solved in an unrefereed 2026 preprint with a machine-checked formalization)
- Evidence:
  - An unrefereed 2026 preprint, "The symmetric Mahler conjecture and its equality cases", dated Sep 22, 2026 and made public Oct 6, 2026, was produced by an AI system. It proves the inequality for all n, with equality exactly for linear images of Hanner polytopes.
  - It comes with a machine-checked Lean 4 formalization. I checked that the formal main theorem states the inequality faithfully and that an automated statement-versus-proof comparator accepted it.
  - Caveat: public commentaries up to late Nov 2026 report no independent human verification yet.
  - Earlier: n = 3 by Iriyeh–Shibata, Duke Math. J. 169 (2020). Chen–Li–Xi–Xu, arXiv:2605.09334 (2026), prove the non-symmetric Mahler conjecture in R³ (abstract: "This paper solves the conjecture for general convex bodies in three dimensions") and give a new proof of the symmetric 3D case; a further new symmetric 3D proof is arXiv:2605.13795; local minimality of the cube in P055 (Duke 2010).
  - Gardner's update V3.0 (Sep 14, 2026), written before the release, still lists Mahler's problem as solved only for n = 3.
- Most recent confirmation of openness: n/a.
- Best known results now: the inequality and its equality cases for all n (unrefereed, formally verified).
- Searches done (2026-12-06):
  - arXiv API: ti:Mahler AND abs:conjecture (82, mostly about Mahler measure; relevant: 2605.09334, 2605.13795); abs:"volume product" AND abs:Mahler (23).
  - WebSearch: "symmetric Mahler conjecture proof 2026" and variants (about 5 links each).
  - MathOverflow "Mahler conjecture proof" (18) and "symmetric Mahler" (13), none newer than the release; MSE (3/5, irrelevant).
  - Read the manuscript and its formal statement.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low (already solved); key difficulty=n/a;
  suggested angle=none (at most an independent human check).
- 2026-12-21: **SOLVED (preprint).** "The symmetric Mahler conjecture and its equality cases", manuscript without named human authors, dated 22 September 2026, public since 6 October 2026, version 1, DOI 10.83295/35f2-3xu3 (unrefereed; automated assistance disclosed by the authors), Theorem 1.1: vol(K)·vol(K°) ≥ 4^n/n! for every n ≥ 1 and every origin-symmetric convex body K ⊂ R^n, with equality exactly for the invertible linear images of Hanner polytopes. Complete proof read line by line, independently, by two readers, the inequality and the equality cases, no gap (`catalog/recheck/deep_check_N106_A.md`, `catalog/recheck/deep_check_N106_B.md`; sheet N106). Nothing of the question remains open; not settled by it: bodies without symmetry for n ≥ 4 (claimed in an unrefereed manuscript, DOI 10.83295/gypt-9jav, not checked here) and stability with an explicit constant for n ≥ 3.

### P068-Q1 / P076-Q1: fixed and periodic points of the intersection body operator (Lutwak; FNRZ)
- Statement: For d ≥ 3, are there origin-symmetric star bodies L ⊂ R^d other than ellipsoids with I^m L = T L for some m ≥ 1 and T ∈ GL(d), that is, fixed or periodic points of I on star bodies modulo GL(d)?
- Status: PARTIALLY SOLVED
- Evidence:
  - E. Milman, S. Shabelman, A. Yehudayoff (MSY), "Fixed and periodic points of the intersection body operator", Invent. Math. 241 (2025) 509–558, DOI 10.1007/s00222-025-01342-z, arXiv:2408.08171. For n ≥ 3, I²K = cK iff K is a centered ellipsoid (Thm 1.1), and IK = cK iff K is a centered ball (Cor 1.2). Both also hold for star-shaped Borel sets up to null sets.
  - This settles m = 1 and m = 2 with T scalar.
  - Twisted case (my remark, unchecked): IK = TK implies I²K = |det T|·T^{−t}T·K. If T is symmetric or skew (T^{−t}T = ±Id), a linear change of variables reduces this to MSY. Otherwise, for example T = λU with U orthogonal and U² ≠ ±Id, one gets I²K = c·U²K. MSY's proof starts from I²K = cK, written as their (8.2), and does not literally cover this case. It is not clear whether the extension is routine.
  - Related operators: Lin–Xiong, arXiv:2510.26381 (I_i²K = cK ⇒ ball for the lower-order operators); Y. Lin, arXiv:2611.23812 (Nov 2026, periodic points of other operators); S. Spektor, arXiv:2607.09412 (Jul 2026, stability near the ball).
  - Gardner's update V3.0 (Sep 2026) reports Problems 8.6/8.7 as solved in the dilatate version, citing MSY.
- Most recent confirmation of openness: Spektor, arXiv:2607.09412 (Jul 2026): "We make no claim on the global periodic problem I^m K = cK for m≥3, which remains open and appears to require non-perturbative, geometric methods in the spirit of [MSY2025]".
- Best known results now:
  - Globally: fixed points are balls and period-2 points are ellipsoids, for T scalar.
  - Near the ball, every periodic point is an ellipsoid (FNRZ 2011).
  - Open: m ≥ 3 globally, and the twisted case with T not symmetric or skew.
- Searches done (2026-12-06):
  - arXiv API: ti:"intersection body" (21); abs:"periodic points" AND abs:"intersection body" (1); abs:"intersection bodies" AND abs:"Lutwak" (6).
  - Read the MSY full text (§1, §8, §9) and the abstracts of Spektor and Lin.
  - Gardner's update V3.0, Problems 8.6/8.7.
  - MathOverflow "intersection body operator fixed point" (0), "intersection body" (85, none relevant by title); MSE (1, irrelevant).
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low for m ≥ 3, medium for the twisted case; key difficulty=no functional is known to be monotone along I-iterations; MSY's variational identity uses I²K = cK;
  suggested angle=for I²K = cRK with R ∈ SO(n), redo MSY's continuous-Steiner-symmetrization argument; the first variation of |IK| then pairs ρ_K∘R^{−1} with δ(ρ_K^{n−1}).
- 2026-12-22: **scalar case settled in a preprint; status unchanged.** Y. Lin, Z. Tang, "Fixed and periodic shapes of bi-dual intersection operators with integer indices", arXiv:2611.23812v2 (15 December 2026, unrefereed), Theorem 1.1 with m = n − 1, q = n and formula (7.31): for n ≥ 3, r ≥ 1, I^{2r}K = cK only for centred ellipsoids; so I^mK = cK is settled for every m. The part of the proof that is needed here (Section 8, together with MSY, Theorem 1.1) was read line by line, no gap. Version 1 (Y. Lin, 18 November 2026) had the monotone functional, but not this statement. The equations I^mL = TL with T not a multiple of the identity are answered on sheet N107 (7 December 2026). Ch. Zhong, Y. Mao, "Finite returns of the intersection body operator", DOI 10.13140/RG.2.2.27801.25443 (13 December 2026): text not available to us.
- 2026-12-22, 16:54 PT (N107): status unchanged. A text of 18 December 2026, 15:06 PT, by A. Vázquez, public repository https://github.com/aadrianvv/kiwi-math-slopdrop (unrefereed; automated assistance disclosed by the author; not checked by this project; see `catalog/recheck/sweep5_C.md`) sharpens our result of 7 December on the dynamics for convex bodies: the normalized iterates of 𝓘 converge in fixed coordinates to an ellipsoid (even iterates) and its polar body (odd iterates), with the exact rate (`fish-nazarov-ryabogin-zvavitch-intersection-body-global-convex-attractor.md`, commit 8151fc83f).
- 2026-12-28 (12:24 PT), N107: status unchanged. (1) Whether the iterates of every star body converge to the ball in the Banach–Mazur distance is a question of Fish, Nazarov, Ryabogin and Zvavitch of 2010: A. Zvavitch, slides of a talk, Marne-la-Vallée, May 2010, slide 30 (https://djalil.chafai.net/archives/marne2010workshop/talks/Zvavitch.pdf). Yes for origin-symmetric convex bodies (sheet N107, 7 December 2026); open for star bodies. (2) The text of 18 December named in the previous line was read line by line by one automated reader, no gap found.
- 2026-12-28 (13:06 PT): status unchanged. *Addition of this project (written on 22 December, read line by line by a second automated reader on 28 December; not verified in the sense of this project):* near the ball two steps of the intersection body operator decrease the distance: d_BM(I²K, B) − 1 ≤ p_d δ + C_d δ² for δ = d_BM(K, B) − 1 small, with an explicit p_d < 1 (sheet N107; `catalog/recheck/sweep5_B.md`, Section 5). This gives a short proof, with a rate, of the theorem of Fish, Nazarov, Ryabogin and Zvavitch (2011) on the convergence near the ball. One step can increase the distance.

### P068-Q2 / P076-Q2: fixed points of the projection body operator
- Statement: Describe all convex bodies K ⊂ R^d, d ≥ 3, that are fixed points of the projection body operator modulo GL(d), that is ΠK = TK for some T ∈ GL(d). A closely related task is classifying all K with Π²K homothetic to K.
- Status: STILL OPEN
- Evidence:
  - Polytopes are classified (W. Weil, "Über die Projektionenkörper konvexer Polytope", Arch. Math. (Basel) 22 (1971), 664–672). As stated by Saroglou–Zvavitch, J. Funct. Anal. 272 (2017), arXiv:1511.03381, §1: "Weil proved that if K is a polytope in R^d, then Π²K is homothetic to K if and only if K is a linear image of cartesian products of planar symmetric polygons or line segments." In R³ these are the linear images of prisms over symmetric polygons (cubes included). Weil's paper itself was not accessible.
  - Local results:
    - Saroglou–Zvavitch: if some φK has curvature function close to 1, then Π^mK → B^n, and Π²K homothetic to K forces an ellipsoid.
    - Ivaki, "A local uniqueness theorem for minimizers of Petty's conjectured projection inequality", proves the same under extra smoothness. His paper "The second mixed projection problem and the projection centroid conjectures" (J. Funct. Anal.) treats Π_i, 1 < i < n − 1.
    - Ortega-Moreno–Schuster, "Fixed points of Minkowski valuations", Adv. Math. 392 (2021), extend this to regular even Minkowski valuations.
  - Related, but a different equation: Y. Zhang, arXiv:2611.17926 (Nov 2026), on Petty's polar projection problem ΠK = cK° ⇒ ellipsoid.
  - Petty's projection inequality (whose extremals would be fixed points) is proved for n = 3 in an AI-assisted 2026 paper by Chen, Feng, Li, Xi and Xu (reported in Gardner's update V3.0), and for bodies of revolution in arXiv:2609.13517. Neither classifies the fixed points; the cube is one.
- Most recent confirmation of openness:
  - MSY, Invent. Math. 2025, §9.2: "It is therefore very interesting to classify those convex bodies K in R^n (n≥3) such that Π²K = cK … even K = B_∞^n satisfies (9.6). The polytopes K satisfying (9.6) were completely classified by Weil [77]."
  - Gardner's update V3.0 (Sep 14, 2026), report on Problem 4.4, lists only the local results above.
- Best known results now: complete classification for polytopes (Weil); ellipsoids are the only solutions near the ball in the curvature-function sense (Saroglou–Zvavitch, Ivaki, Ortega-Moreno–Schuster).
- Searches done (2026-12-06):
  - arXiv API: abs:"projection body operator" (8); abs:"fixed points" AND abs:"projection body" (2); abs:"projection bodies" AND abs:Petty (12); abs:"projection body" AND abs:ellipsoid AND abs:iteration (0).
  - OpenAlex full-text "projection body operator" AND "fixed points", 2024+ (5).
  - WebSearch on classifying fixed points of Π² (5 links).
  - Gardner's update V3.0.
  - MathOverflow "projection body fixed point" (4, irrelevant), "projection body Petty" (0); MSE (8/0, irrelevant).
- Attack assessment: precision=semi; tractability in a 2-day intense effort=low; key difficulty=the solution set contains non-smooth bodies (Weil's products), so the task is to classify rather than to prove rigidity of ellipsoids;
  suggested angle=restrict to C²₊ bodies (the form of Gardner's Problem 4.4) and try an MSY-type symmetrization combined with Petty's class reduction.
- 2026-12-22 (PT): status unchanged (STILL OPEN); partial results of this project: in ℝ³ every solution of Π²K = cK that is not strictly convex is a prism A(C×[−1,1]), and all others are strictly convex and smooth; this covers ΠK = TK, which implies Π²K = |det T|K (`targets/projection-body-fixed-points-3d/AUDIT.md`); for every d ≥ 3 the solutions of revolution are the ellipsoids and the circular cylinders (`targets/busemann-petty-8-revolution/AUDIT.md`). Open: strictly convex solutions in ℝ³ without symmetry; d ≥ 4.
- 2026-12-22 (PT): status unchanged (STILL OPEN); two further partial results of this project: every convex body in ℝ³ whose Banach–Mazur distance to the ball is small has iterates Π^mK that converge to the ball, and is an ellipsoid if Π²K = cK, without any regularity (before: Saroglou–Zvavitch 2017 and Ivaki 2018 under stronger closeness); and a comparison inequality for two solutions (`targets/projection-body-fixed-points-3d/AUDIT.md`, ninth pass).
- 2026-12-22 (09:03 PT): status unchanged (STILL OPEN); further partial result of this project: every solution of Π²K = cK in ℝ³ that is close, in the Banach–Mazur distance, to a prism C×[−1,1] whose base C = −C is not a parallelogram is a prism, without any regularity; if there are solutions that are neither ellipsoids nor prisms, then every limit of such solutions modulo linear maps is again one of them or a parallelepiped (`targets/projection-fixed-points-petty/AUDIT.md`). The preprint of Chen, Feng, Li, Xi and Xu on Petty's inequality for n = 3 does not classify the solutions; its proof of the inequality and of the case of equality was checked by two readers of this project, no gap found. Open: strictly convex solutions in ℝ³ without symmetry (also near parallelepipeds); d ≥ 4.
- 2026-12-22 (15:07 PT): status unchanged (STILL OPEN); further partial result of this project, every d ≥ 3: every solution of Π²K = cK that is close, in the Banach–Mazur distance, to a direct sum of solutions, at most one of which is a segment or has a segment as a direct summand, is up to a linear map a direct sum of solutions of the same dimensions; no regularity is assumed (for polytopes this follows from Weil's theorem). Example: near direct sums of planar bodies (no parallelograms), three-dimensional ellipsoids and at most two segments (`targets/projection-fixed-points-petty/AUDIT.md`, additions). Open: strictly convex solutions in ℝ³ without symmetry, also near parallelepipeds; for d ≥ 4, the classification, and the solutions near cubes of dimension at least 3 and near balls of dimension at least 4, also as summands.
- 2026-12-22, 16:54 PT, credit (N108): the literature status is unchanged (open). A text of 18 December 2026, 09:37 PT, by A. Vázquez, public repository https://github.com/aadrianvv/kiwi-math-slopdrop (unrefereed; automated assistance disclosed by the author; not checked by this project; see `catalog/recheck/sweep5_C.md`) gives a proof that for every d each solution of Π²K = cK is a linear image of a product of segments, centrally symmetric planar bodies and C¹ solutions of dimension ≥ 3 whose generating measure has full support (`weil-second-projection-body-smooth-factor-reduction.md`, commit 116bc1458). For d ≥ 4 this is the best known reduction. For d = 3 it contains the part "a solution that is not a prism is C¹ and has a generating measure of full support" of our theorem of 22 December; the strict convexity of these solutions is only in ours.
- 2026-12-28 (12:25 PT), N108: status unchanged. The proof in the text of 18 December named in the previous line (the reduction for every d) was read line by line by two automated readers of this project (first reader: `catalog/recheck/sweep5_A.md`, Section 5); no gap found.

### P073-Q1 / P137-Q2 / P137-Q9: Bonnesen–Klee uniqueness from maximal sections and projections in odd dimensions
- Statement: In R³ (more generally in odd dimensions d ≥ 3), are there two convex bodies K₁, K₂ that are not congruent (by a rigid motion or reflection) but have M_{K₁} ≡ M_{K₂} and P_{K₁} ≡ P_{K₂}? P137-Q9 also asks for A_{K₁} ≡ A_{K₂}.
- Status: STILL OPEN
- Evidence:
  - Even dimensions d ≥ 4: Nazarov–Ryabogin–Zvavitch (NRZ), Mathematika 59 (2013) 213–221, DOI 10.1112/S0025579312001027, arXiv:1112.3976, construct non-congruent bodies of revolution with equal A, M and P. In d = 2 the answer is classical (bodies of constant width).
  - Gardner's update V3.0 (Sep 2026), report on Problem 8.9: NRZ give "a strong negative answer to part (i) of this problem when n ≥ 4 is even". No odd-dimensional result is reported.
  - The overview in the BIRS 26w5574 report (2026) mentions the "Klee and Bonnesen problems", but it refers to the even-dimensional NRZ results.
  - MathOverflow question 70391 (2011, on constant maximal section functions in odd dimensions) has no resolution.
- Most recent confirmation of openness: ANRY survey (P137, 2023):
  - §6: "This answers negatively an old question of Bonnesen and Klee in even dimensions. The case of odd dimensions still remains open as far as we know."
  - §7: "We do not know the answer to any of these questions even in a small neighborhood of the unit ball."
- Best known results now: a negative answer in every even d ≥ 4 and in d = 2; nothing in odd d ≥ 3, even locally.
- Searches done (2026-12-06):
  - arXiv API: abs:Bonnesen (19, none relevant); abs:"maximal sections" AND abs:projections (6, only NRZ relevant); abs:"Klee" AND abs:"maximal sections" (0); abs:"non-uniqueness" AND abs:sections AND abs:projections (3, irrelevant); abs:"maximal section" AND abs:"convex body" (3); abs:"constant projections" AND abs:sections (1); abs:"Bonnesen" AND abs:"Fenchel" (0).
  - OpenAlex: works citing NRZ since 2022 (3, irrelevant); full-text "maximal sections" AND Bonnesen, 2024+ (2, irrelevant).
  - zbMATH: "Bonnesen maximal sections" (1, from 1997); "Bonnesen projections sections ball" (0).
  - WebSearch "Bonnesen problem maximal sections projections 2025 2026" (5 links: the ANRY survey, the Ryabogin–Yaskin–Zvavitch survey, NRZ, MathOverflow 70391, the BIRS 2026 report).
  - MathOverflow "Bonnesen" (17), "constant maximal section function" (31), "Klee sections" (6); the only relevant hit is 70391. MSE (7/36/3, irrelevant).
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low; key difficulty=NRZ's construction needs an even number of free moment parameters for a Borsuk–Ulam argument, and this parity fails in odd d;
  suggested angle=look for an equivariant-degree substitute for Borsuk–Ulam, using bodies of revolution with an extra reflection symmetry in R³.
- 2026-12-22 (02:51 PT): **answered by this project: uniqueness fails in every odd dimension** (sheet N109; `targets/constant-sections-projections/AUDIT.md`; two hostile audits and a blind reconstruction VALID). For d ≥ 3, d ≠ 4, every C^∞ neighbourhood of the unit ball contains two non-congruent convex bodies of revolution with C^∞ boundaries of positive curvature, M_{K₁} ≡ M_{K₂} and P_{K₁} ≡ P_{K₂}. The literature status is unchanged (STILL OPEN for odd d; known are d = 2 and all even d ≥ 4). Added to the known results: D. Ryabogin, V. Yaskin, Proc. Amer. Math. Soc. 141 (2013), 2869–2874, Cor. 2.3 (non-congruent bodies with equal A and P in every dimension). Gardner's update V3.0 lists Problem 8.9(i) as solved, in the sense of even n. Still open: the stronger version (P137-Q9) with A_{K₁} ≡ A_{K₂} in addition, for odd d.
- 2026-12-22 (03:33 PT): **complements** (sheet N109; `targets/bonnesen-complements/AUDIT.md`; hostile audit and blind reconstruction VALID). (1) A body of revolution with a real-analytic boundary of positive curvature is determined by M_K and P_K, up to isometries, among all bodies with such boundaries. (2) The stronger version (P137-Q9), odd d: two bodies of revolution near the ball with equal A_K, M_K and P_K satisfy K₂ = ±K₁ if the difference and the sum of the odd parts of their support functions satisfy ‖·‖_{C^k} ≤ C_k‖·‖_{C⁰} for all k; the neighbourhood of the ball depends on the C_k. In general the stronger version stays open. (3) The negative answer holds for maximal k-dimensional sections and projections on k-dimensional subspaces, 1 ≤ k ≤ d−1, d ≥ 3 (for odd k ≥ 3 a direct consequence of NRZ). Literature status unchanged.

### P073-Q2 / P137-Q1: constant maximal sections together with constant projections
- Statement: Is there a convex body K ⊂ R^d (d ≥ 3, in particular d = 3) that is not a Euclidean ball but has M_K ≡ c₁ and P_K ≡ c₂ on S^{d−1}? Necessarily c₁ < c₂.
- Status: STILL OPEN
- Evidence:
  - c₁ = c₂ forces a ball. Ryabogin–Yaskin–Zvavitch's survey "Harmonic analysis and uniqueness questions in convex geometry" attributes this argument to Nazarov.
  - Each condition alone has non-ball solutions: non-ball bodies with constant M_K exist in all d ≥ 3 (NRZ; Gardner's update, Problem 8.8 report), and so do bodies of constant brightness (Blaschke).
  - Nothing new was found for 2023–2026.
- Most recent confirmation of openness:
  - ANRY 2023 survey, Problem 1: "Does there exist a convex body K ⊂ R³ for which all maximal sections and all projections have the same area … but which is not a ball?", followed by "We do not know the answer to any of these questions even in a small neighborhood of the unit ball."
  - NRZ 2013: "in any dimension d ≥ 3, it is not even known whether the conditions M_K ≡ c₁, P_K ≡ c₂ are incompatible for c₁ < c₂."
- Best known results now: c₁ = c₂ ⇒ ball; each condition separately has non-ball solutions.
- Searches done (2026-12-06): the same as in the P073-Q1 block. MathOverflow 70391 and MathOverflow 450310 (2023, about the perimeter analogue; no answer there, but see the last line of this block) are not relevant.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low; key difficulty=at the ball, both linearizations (Radon and cosine transforms) vanish on odd perturbations, so the problem is decided at second order;
  suggested angle=a second-order (Lyapunov–Schmidt) analysis of odd perturbations of the ball in R³, starting with bodies of revolution.
- 2026-12-22 (03:10 PT): credit on sheet N110; status unchanged. MathOverflow 450310 (perimeters instead of areas) has a claimed negative answer: Z. He, "What maximal section perimeters fail to determine", version 1.0, 7 December 2026, DOI 10.5281/zenodo.24913750 (record removed; text WRS-P004127), unrefereed, not checked, Theorem 1: arbitrarily close to the ball of ℝ³ there are smooth strictly convex bodies, not balls, whose largest perimeter among parallel sections is 2π in every direction.
- 2026-12-22 (09:19 PT): status unchanged (STILL OPEN); own partial result on sheet N110, Part A (`targets/ball-chords-brightness/AUDIT.md`). With the sections through one fixed interior point (A_K) in place of the maximal sections the answer is yes: A_K and P_K constant force a ball for 3 ≤ d ≤ 6, and for d ≥ 7 under an additional condition; in ℝ³ chords of constant length through a point and P_K constant force a ball. The last statement answers Question 13 (Gardner) of the survey of Ryabogin, Yaskin and Zvavitch (2013). None of this concerns M_K: existence of a body with M_K ≡ c₁ < c₂ ≡ P_K stays open in every dimension, also near the ball. Credit added on the sheet: for c₁ = c₂ in ℝ³ already T. Bonnesen, Math. Ann. 95 (1926), p. 271.
- 2026-12-22 (10:44 PT): status unchanged (STILL OPEN); own partial result on sheet N110, Part B, item (iv) (`targets/maximal-sections-projections/AUDIT.md`). In ℝ⁴ there are smooth convex bodies of revolution, not balls, arbitrarily close to the ball, with P_K ≡ c₂ for all directions and M_K = c₁ < c₂ for all directions outside a set of arbitrarily small measure. For bodies of revolution M_K = P_K at the poles and on the equator, so they are not counterexamples. Nothing of this kind is proved for ℝ³. Method: Theorem 3 of Nazarov–Ryabogin–Zvavitch (2013) and invariant curves of a plane map; related method for sections tangent to a ball in ℝ⁴: J. Haddad, D. Ryabogin, arXiv:2605.00299 (2026).
- 2026-12-22 (13:10 PT): status unchanged (STILL OPEN); the own partial result of 10:44 is extended from ℝ⁴ to every dimension d ≥ 3, in particular to ℝ³, the main case (sheet N110, Part B, item (iv); `targets/maximal-sections-projections/AUDIT.md`, Part II; two reports, each with a hostile audit and a blind reconstruction, all VALID). For every axis e there are smooth convex bodies of revolution, not balls, arbitrarily close to the ball, with P_K ≡ c₂ for all directions and M_K = c₁ < c₂ for all directions outside a set of positive but arbitrarily small measure, for every c₁ < c₂ close enough to c₂; for 3 ≤ d ≤ 6 the good directions are {a₀ ≤ |⟨u,e⟩| ≤ a₁} with arbitrary 0 < a₀ < a₁ < 1. The same for sections and projections of every dimension k, 2 ≤ k < n, in ℝⁿ. So the sentence "Nothing of this kind is proved for ℝ³" of 10:44 is superseded. The bodies are bodies of revolution, for which M_K = P_K at the poles and on the equator, so they are not counterexamples. Open: the question itself in every dimension, also near the ball. Method: second-order equation at the ball, difference equation with a small step, Nash–Moser theorem of X. Saint Raymond (1989). Searches of 22 December 2026: no earlier statement on both conditions for a part of the directions. The report of the Banff workshop 26w5574 (2026) lists "the Klee and Bonnesen problems" among resolved problems without a reference (as far as we can tell the theorems of Nazarov, Ryabogin and Zvavitch); Gardner's update of 14 September 2026, Problem 8.9: "Parts (ii) and (iii) appear to be open", and part (ii) is this question.
- 2026-12-22 (13:14 PT): status unchanged (STILL OPEN); own partial results on sheet N110, Part B, items (v), (vi) (`targets/maximal-sections-cartan/AUDIT.md`; three reports, each with a hostile audit and a blind reconstruction, all VALID). (v): a convex body in ℝ^d, d ≥ 3, with M_K and P_K constant and with a symmetry group that has an orbit of codimension ≤ 1 in the sphere S^{d−1} is a ball, without further assumptions for d ∉ {5, 14, 26}, and for d = 5, 14, 26 if it is close to the ball in the Hausdorff metric; no smoothness is assumed. New are the groups SO(3), SU(3), Sp(3), F₄ acting on the traceless Hermitian 3×3 matrices (d = 5, 8, 14, 26; Cartan's isoparametric cubics); the other groups of this kind give centrally symmetric bodies, bodies of revolution or balls. (vi): in ℝ⁸ an SU(3)-invariant convex body with P_K − M_K constant near {det u = 0} is a ball; no closeness is assumed. Method: divergence theorem for λ_max − λ_min, which is linear on the Weyl chambers; it gives one linear relation between P_K and the central sections A_K. Nothing new for ℝ³ (there such bodies are bodies of revolution) and nothing for bodies without symmetry. Open for these classes: bodies far from the ball in dimensions 5, 14, 26. Searches of 22 December 2026: no text on sections together with projections for bodies with isoparametric symmetry.
- 2026-12-22 (14:20 PT): status unchanged (STILL OPEN); the own partial results of 13:14 are extended (sheet N110, Part B, items (v), (vi); `targets/maximal-sections-cartan/AUDIT.md`, Part II; two further reports, each with a hostile audit and a blind reconstruction, all VALID). A convex body in ℝ^d, d ≥ 3, with M_K and P_K constant and with a symmetry group that has an orbit of codimension ≤ 1 in the sphere is a ball for every d ≠ 5, without closeness to a ball and without smoothness; so the exceptional dimensions 14 and 26 of 13:14 are removed. For d = 5 this is known only near the ball. (vi): in ℝ¹⁴ an Sp(3)-invariant convex body with P_K − M_K constant near {tr u³ = 0} is a ball, and in ℝ²⁶ an F₄-invariant convex body with P_K − M_K constant near {tr u³ = 0}. The proof for ℝ²⁶ uses exact computer algebra (done three times, with different programs). Open in this class: SO(3)-invariant bodies in ℝ⁵ far from the ball. Nothing new for ℝ³ and nothing for bodies without symmetry. Credit: law of the eigenvalues of a compression for all symmetric cones, P. Sawyer, Trans. Amer. Math. Soc. 349 (1997), 3569–3584.

### P116-Q1: Grünbaum's inequality for sections (Fradelizi–Meyer–Yaskin question)
- Statement: For a convex body K ⊂ R^n with centroid at 0, a k-dimensional subspace E, and θ ∈ E ∩ S^{n−1}, find the sharp c(n,k) with vol_k(K ∩ E ∩ {⟨x,θ⟩ ≥ 0}) ≥ c(n,k)·vol_k(K ∩ E).
- Status: SOLVED
- Evidence:
  - S. Myroshnychenko, M. Stephen, N. Zhang, "Grünbaum's inequality for sections", J. Funct. Anal. (2018), DOI 10.1016/j.jfa.2018.04.001, arXiv:1711.00998, prove c(n,k) = (k/(n+1))^k. The bound is sharp, with equality cases, and they also give a γ-concave functional version.
  - The hypotheses match FMY's question exactly: P116 uses d for the ambient dimension and dim L = k.
  - Further generalization: Letwin–Yaskin, arXiv:2410.04741.
- Most recent confirmation of openness: n/a.
- Best known results now: c(n,k) = (k/(n+1))^k. In P116's notation (ambient dimension d, k = d − n + 1) this is (1 − n/(d+1))^{d−n+1}, which tends to e^{−n} as d → ∞, matching the functional constant.
- Searches done (2026-12-06):
  - OpenAlex title search "Grunbaum's inequality for sections" (found the JFA 2018 paper, 24 citations).
  - arXiv API: abstract of 1711.00998; abs:"Grunbaum" AND abs:sections (0, diacritics issue); abs:"maximal section" AND abs:"convex body" (3, including 2410.04741).
  - MathOverflow "Grunbaum inequality sections" (0), "Grunbaum centroid" (0); MSE (0/4, irrelevant).
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low (already solved); key difficulty=n/a;
  suggested angle=none.

### P130-Q1 / P137-Q8: the fifth Busemann–Petty problem
- Statement: For n ≥ 3, if an origin-symmetric convex body K ⊂ R^n satisfies h_K(θ)·vol_{n−1}(K ∩ θ^⊥) = C for all θ ∈ S^{n−1}, must K be an ellipsoid?
- Status: STILL OPEN
- Evidence:
  - The answer is yes in a Banach–Mazur neighborhood of the ball: Alfonseca–Nazarov–Ryabogin–Yaskin (ANRY), Adv. Math. 390 (2021) 107920, DOI 10.1016/j.aim.2021.107920, arXiv:2101.08384 (P130).
  - For n = 2 the answer is no (Radon curves).
  - No global result was found.
- Most recent confirmation of openness: MSY, Invent. Math. 241 (2025), §9: "Problem 5 of Busemann and Petty … asks whether the only (origin-symmetric) convex bodies satisfying (IK)^* = cK for some c>0 are centered ellipsoids; this is known to be false in dimension n=2 but remains open for n≥3. We do not see how to extend our results in this direction."
- Best known results now: ellipsoids are the only solutions in a Banach–Mazur neighborhood of the ball (ANRY).
- Searches done (2026-12-06):
  - arXiv API: abs:"Busemann-Petty problems" (40); abs:"Busemann-Petty" AND abs:fifth (1: ANRY).
  - OpenAlex: cites:W3124333419 (ANRY, 9 hits, none global); full-text "fifth Busemann-Petty problem", 2024+ (0).
  - zbMATH "Busemann-Petty fifth" (1).
  - WebSearch "fifth Busemann-Petty problem solved" (5 links, nothing newer).
  - MathOverflow "Busemann-Petty fifth problem" (0), "Busemann-Petty" (10, none relevant); MSE (0/6).
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low; key difficulty=h_K and ρ_K are coupled nonlinearly, and the planar counterexamples show that any proof must use n ≥ 3;
  suggested angle=MSY-type continuous Steiner symmetrization applied to (IK)* = cK; MSY say they do not see how.
- 2026-12-22 (N112): still open. Added to the evidence: IK ⊂ ΠK for every origin-symmetric convex body, with equality only for ellipsoids if n ≥ 3 (H. Martini, Arch. Math. 52 (1989), 402–406, DOI 10.1007/BF01194418), so a solution K, with constant C, is an ellipsoid if and only if ΠK = C·K°. In ℝ³ the problem is equivalent to C ≤ ¾·vol(K) for all solutions (F. D. Fei, DOI 10.5281/zenodo.25217521, unrefereed; proof checked). The inequality min_u h_K(u)·vol_2(K ∩ u^⊥) ≤ ¾·vol(K), which would settle ℝ³, is false for general origin-symmetric convex bodies: an explicit polytope answers for d = 3 a question of Mustafaev (J. Inequal. Pure Appl. Math. 7 (2006), Art. 19, Problem 5.2 a)) and of Martini–Mustafaev (J. Inequal. Appl. 2010, 697954, Problem 5), against Theorem 4 of their paper in Colloq. Math. 123 (2011). See the sheet N112 and `targets/busemann-petty-5-reductions/AUDIT.md`.
- 2026-12-22, second entry (N112): still open. The inequality |IK||(IK)°| ≥ |K||K°|, which would settle Problems 5 and 8 if it held for all bodies, is now proved near ellipsoids (sheet N112, item (xi); `targets/volume-product-intersection-body/AUDIT.md`). Partial results of others added to the sheet: public notes of 16–18 December 2026 (repository `Destopirow/open-math-notes`; unrefereed; proofs read, `catalog/recheck/sweep3_E.md`) on the smoothness of C^{1,1} solutions, on ℓ_p-sums and on section functions that are finite sums of spherical harmonics; an L² stability estimate near the ball (F. D. S. de Melo, DOI 10.5281/zenodo.24842078, unrefereed).
- 2026-12-22, third entry (N112): the literature status is unchanged (open). Result of this project: the answer is yes in all sufficiently high dimensions. There is an absolute constant n₀ (not computed) such that for n ≥ n₀ every origin-symmetric convex body with h_K(u)·vol(K ∩ u^⊥) constant is an ellipsoid; no smoothness, no closeness to an ellipsoid. So the question is left for 3 ≤ n < n₀. For n ≥ n₀ also |IK||(IK)°| ≥ (1 − C(log n)²/n)κ_n² for every origin-symmetric convex body. Sheet N112, first subsection of "Our progress"; `targets/volume-product-global/AUDIT.md`.
- 2026-12-22, fourth entry (N112): the literature status is unchanged (open). Result of this project for n ≥ n₀ and all origin-symmetric convex bodies K ⊂ ℝⁿ: D((IK)°) ≤ (C(log n)⁵/n)·δ(K,(IK)°), D the deficit in the Blaschke–Santaló inequality, δ the deficit in Minkowski's inequality for mixed volumes; equality only for ellipsoids. It contains the positive answers to Problems 5 and 8 for n ≥ n₀ and a stability statement for Problem 5 (`targets/volume-product-global/AUDIT.md`, part A3; hostile audit and blind reconstruction VALID). Open: 3 ≤ n < n₀.
- 2026-12-22, fifth entry (N112): the literature status is unchanged (open). Results of this project for all solutions K in ℝ³, with the constant C (sheet N112, item (xii); `targets/busemann-petty-5-r3/AUDIT.md`; hostile audit and blind reconstruction VALID): K is an ellipsoid if its boundary is C² and its Gauss curvature at x is at least (2/3)(π/C)²⟨x,ν(x)⟩⁴, that is 2/3 of the value for ellipsoids; ¾·vol(K) ≤ C < ((1+√5)/4)·vol(K); if K is not an ellipsoid, its group of linear symmetries is finite, of order at most an absolute constant. The problem in ℝ³ is still open: it is equivalent to C ≤ ¾·vol(K) for all solutions.
- 2026-12-22, sixth entry (N112): the literature status is unchanged (open). Result of this project for every n ≥ 3: an explicit neighbourhood of the ellipsoids contains no other solutions. If B ⊂ TK ⊂ (1+1/(90n²))B for a solution K, a linear map T and the unit ball B, then K is an ellipsoid; for n ≥ 7 the factor 1+3/(5n²) is enough (sheet N112, item (xiii); `targets/volume-product-global/AUDIT.md`, parts A4 and A5; hostile audit and blind reconstruction VALID). The local theorem of Alfonseca, Nazarov, Ryabogin and Yaskin gives no size.
- 2026-12-22, seventh entry (N112): the literature status is unchanged (open). Result of this project for every n ≥ 3 (sheet N112, item (xiv); `targets/busemann-petty-5-r3/AUDIT.md`, part 2; hostile audit and blind reconstruction VALID): for origin-symmetric convex bodies K close to an ellipsoid (how close is not computed) the mean of log(h_K(u)·vol(K ∩ u^⊥)) for the cone measure of K° is at least its mean for the cone measure of K, with equality only for ellipsoids. If this holds, with the same case of equality, for all origin-symmetric convex bodies in ℝⁿ, Problems 5 and 8 have a positive answer in ℝⁿ; for bodies far from ellipsoids it is open. No new case of Problem 5 is settled.
- 2026-12-22, eighth entry (N112): still open in the literature. Solved by this project for n = 6 (computer-assisted): every origin-symmetric convex body K ⊂ ℝ⁶ with h_K(u)·vol_5(K ∩ u^⊥) constant is an ellipsoid, without smoothness and without closeness to an ellipsoid (sheet N112, first subsection of "Our progress"; `targets/busemann-petty-5-linear/AUDIT.md`; hostile audit and blind reconstruction VALID). With the result for n ≥ n₀, Problem 5 is open for 3 ≤ n < n₀, n ≠ 6.
- 2026-12-22, ninth entry (N112): still open in the literature. Solved by this project also for n = 5, 7, 8, 9, 10, 11, 12 (computer-assisted; `targets/busemann-petty-5-linear/AUDIT.md`; hostile audit and blind reconstruction VALID). So Problem 5 is answered for 5 ≤ n ≤ 12 and n ≥ n₀, and it is open for n = 3, 4 and 13 ≤ n < n₀.
- 2026-12-22, 16:54 PT, credit (N112): the literature status is unchanged (open). Texts of 14 December 2026 by A. Vázquez, public repository https://github.com/aadrianvv/kiwi-math-slopdrop (unrefereed; automated assistance disclosed by the author; not checked by this project; see `catalog/recheck/sweep5_C.md`) are older than our results on the same statements: Problem 5 has a positive answer for all n ≥ n₀ (`busemann-petty-fifth/HIGH.md`, commit b856d444f, 06:48 PT; ours 22 December); |IK||(IK)°| ≥ (1 − C n^(−1/16) log n)κ_n² for all origin-symmetric convex bodies (`busemann-petty-second/GENERAL.md`, commit 294d946f1, 07:00 PT; ours, with the smaller error term C(log n)²/n, 22 December); solutions that are invariant under a product of groups O(d_i) of which at most two have d_i < 3 are ellipsoids, n ≥ 3 (`busemann-petty-fifth-two-blocks/PROOF.md` and `MANY-BLOCKS.md`, commits d39f729cd and d24e99054, 04:15 and 04:22 PT; ours, for O(p) × O(q), 21 December; bodies of revolution in even dimensions 10 December).
- 2026-12-22, tenth entry (N112): still open in the literature. Solved by this project also for n = 13 (computer-assisted; `targets/busemann-petty-5-linear/AUDIT.md`, part A6; hostile audit and blind reconstruction VALID). So Problem 5 is answered for 5 ≤ n ≤ 13 and n ≥ n₀, and it is open for n = 3, 4 and 14 ≤ n < n₀.
- 2026-12-28 (13:43 PT): still open; status unchanged. A second proof of the inequality vol(K)²·vol((IK)°) ≤ 64/27 in ℝ³ (Fei, line of 2026-12-22) is in D. Ryabogin, K. Tatarko, V. Yaskin and A. Zvavitch, arXiv:2612.37716v1, Theorem 1. The same preprint shows that the analogous inequality vol(K)^(n−1)·vol((IK)°) ≤ (κ_n/κ_(n−1))^n is false for every n ≥ 5, also for bodies close to the ball (Corollary 12); so the reduction of Problem 5 in ℝ³ that uses it has no direct analogue for n ≥ 5.

### P130-Q2: the eighth Busemann–Petty problem
- Statement: For n ≥ 3, if an origin-symmetric convex body K ⊂ R^n has curvature function f_K(θ) = C·vol_{n−1}(K ∩ θ^⊥)^{n+1} on S^{n−1}, must K be an ellipsoid?
- Status: SOLVED (preprint), since 2026-12-29; see the last line of this block. Earlier: PARTIALLY SOLVED (preprint, n = 3; 2026-12-28), STILL OPEN (2026-12-06).
- Evidence:
  - Yes near the ball (ANRY 2021, Banach–Mazur neighborhood). For n = 2 the answer is yes: ANRY (P130) write "the only convex bodies satisfying (as11) in dimension 2 are the ellipses [P, Theorem 5.6]", with [P] = C. M. Petty, "On the geometry of the Minkowski plane", Riv. Mat. Univ. Parma 6 (1955), 269–292. Zawalski (arXiv:2507.11850, §1) writes that the planar affirmative answer claimed by Busemann–Petty "has never been published" to his knowledge and points to Balestro–Martini–Shonoda, Expo. Math. 37 (2019), 347–381, Theorem 6.2, for an independent proof.
  - Zawalski (arXiv:2507.11850) observes that for symmetric planar K at density 1/2, the question "is K an ellipse if its body of buoyancy B_δ(K) is homothetic to K?" is equivalent to Problem 8. The buoyancy question near the disc was studied by V. Shaw (BIRS 26w5574 talk and UBC thesis, 2026). All of this is planar only.
  - Nothing global for n ≥ 3.
- Most recent confirmation of openness:
  - C. Reuter, "Local fixed point results for centroid body operators", Trans. Amer. Math. Soc. (2024), DOI 10.1090/tran/9291, arXiv:2312.10574: "In the class of convex bodies, proving properties for operators globally is challenging. The local study of such operators on convex bodies appears to be a more approachable initial step. … In [ANRY], a local affirmative answer was obtained for the Busemann-Petty problems 5 and 8".
  - None of the 6 OpenAlex full-text hits for 2023–2026 claims global progress: Yaskin (JFA 2024), Reuter (TAMS 2024), MSY (Invent. Math. 2025), arXiv:2605.25666, arXiv:2601.20117, and one paper on minimax inequalities in Aequationes Math. (2024).
- Best known results now: ellipsoids are the only solutions near the ball (ANRY); n = 2 is solved (Petty 1955, Theorem 5.6, as cited by ANRY; independent proof by Balestro–Martini–Shonoda 2019, Theorem 6.2).
- Searches done (2026-12-06):
  - arXiv API: abs:"Busemann-Petty" AND abs:eighth (1: ANRY); abs:"Busemann and Petty" AND abs:ellipsoid (0); abs:"curvature function" AND abs:ellipsoid AND abs:sections (2, irrelevant).
  - OpenAlex: full-text "eighth Busemann-Petty", 2023+ (6, listed above); cites of ANRY (9).
  - Grepped the sources of 2312.10574, 2605.25666 and 2601.20117 for "eighth".
  - MathOverflow/MSE "Busemann-Petty" (10/6, none relevant).
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low; key difficulty=the problem is a fully nonlinear equation mixing curvature and sections, and local methods do not globalize;
  suggested angle=none beyond the local theory.
- 2026-12-22 (N113): still open in the literature. Solved by this project for n = 3: every origin-symmetric convex body in ℝ³ whose surface area measure has the density C·vol_2(K ∩ θ^⊥)^4 is an ellipsoid, without smoothness and without closeness to an ellipsoid (sheet N113; hostile audit and blind reconstruction VALID; `targets/volume-product-intersection-body/AUDIT.md`). Open: n ≥ 4, for bodies without the symmetry O(p) × O(q). A priority search of the same day (arXiv, zbMATH, Semantic Scholar, OpenCitations, DataCite, Crossref, HAL, MathOverflow, web) found no other result on Problem 8 for general bodies than the local theorem of ANRY 2021. Not accessible and to be read before a publication: Alfonseca–Ryabogin–Stancu–Yaskin, Acta Math. Sci. Ser. B 45 (2025), 280–290, DOI 10.1007/s10473-025-0122-x (conditions near the boundary, by its abstract and a later manuscript).
- 2026-12-22 (N113, second entry): still open in the literature. Solved by this project also for n = 4: every origin-symmetric convex body in ℝ⁴ whose surface area measure has the density C·vol_3(K ∩ θ^⊥)^5 is an ellipsoid (computer-assisted; `targets/busemann-petty-8-small-n/AUDIT.md`). So Problem 8 is answered in dimensions 3 and 4; open for n ≥ 5, for bodies without symmetries.
- 2026-12-22 (N113, third entry): still open in the literature. Solved by this project also in all sufficiently high dimensions: there is an absolute constant n₀ (not computed) such that for n ≥ n₀ every origin-symmetric convex body in ℝⁿ whose surface area measure has the density C·vol_{n−1}(K ∩ θ^⊥)^{n+1} is an ellipsoid, without smoothness and without closeness to an ellipsoid (hostile audit and blind reconstruction VALID; uses Klartag 2023 and Carbery–Wright 2001; `targets/volume-product-global/AUDIT.md`, Section 9). So Problem 8 is answered for n = 3, 4 and n ≥ n₀; open for 5 ≤ n < n₀, for bodies without symmetries.
- 2026-12-22 (N113, fourth entry): the literature status is unchanged (open). Second derivation of the result for n ≥ n₀, from an inequality for all origin-symmetric convex bodies: the deficit of (IK)° in the Blaschke–Santaló inequality is at most C(log n)⁵/n times the deficit of K and (IK)° in Minkowski's inequality for mixed volumes (sheet N112, second theorem; `targets/volume-product-global/AUDIT.md`, part A3). Open: 5 ≤ n < n₀.
- 2026-12-22 (N113, fifth entry): still open in the literature. Solved by this project also for n = 5: every origin-symmetric convex body in ℝ⁵ whose surface area measure has the density C·vol_4(K ∩ θ^⊥)^6 is an ellipsoid (computer-assisted; hostile audit and blind reconstruction VALID; `targets/busemann-petty-8-small-n/AUDIT.md`, Section 8). So Problem 8 is answered for n = 3, 4, 5 and n ≥ n₀; open for 6 ≤ n < n₀, for bodies without symmetries.
- 2026-12-22 (N113, sixth entry): the literature status is unchanged (open). Result of this project for every n ≥ 3: an explicit neighbourhood of the ellipsoids contains no other solutions. If B ⊂ TK ⊂ (1+ε_n)B for a solution K, a linear map T and the unit ball B, with ε_3 = 0.009 and ε_n = min{1/(4n(n+6)), 10/n³} for n ≥ 4, then K is an ellipsoid (sheet N113, item (iii); `targets/volume-product-global/AUDIT.md`, parts A4 and A5; hostile audit and blind reconstruction VALID). The local theorem of Alfonseca, Nazarov, Ryabogin and Yaskin gives no size.
- 2026-12-22 (N113, seventh entry): still open in the literature. Solved by this project also for n = 6: every origin-symmetric convex body in ℝ⁶ whose surface area measure has the density C·vol_5(K ∩ θ^⊥)^7 is an ellipsoid (computer-assisted; hostile audit and blind reconstruction VALID, two different proofs; `targets/busemann-petty-8-small-n/AUDIT.md`, Section 9). So Problem 8 is answered for n = 3, 4, 5, 6 and n ≥ n₀; open for 7 ≤ n < n₀, for bodies without symmetries.
- 2026-12-22, 16:54 PT, credit (N113): the literature status is unchanged (open). Texts of 14 December 2026 by A. Vázquez, public repository https://github.com/aadrianvv/kiwi-math-slopdrop (unrefereed; automated assistance disclosed by the author; not checked by this project; see `catalog/recheck/sweep5_C.md`) are older than our results on the same statements: Problem 8 has a positive answer for all n ≥ n₀ (`busemann-petty-eighth/HIGH.md`, commit 1c738215a, 07:02 PT; ours 22 December); solutions that are invariant under a product of groups O(d_i) of which at most two have d_i < 3 are ellipsoids, n ≥ 3 (`busemann-petty-fifth-two-blocks/EIGHTH.md`, commit 41c167b86, 04:25 PT; ours, for O(p) × O(q), 21 December).
- 2026-12-28 (13:43 PT): **PARTIALLY SOLVED (preprint): yes for n = 3.** D. Ryabogin, K. Tatarko, V. Yaskin and A. Zvavitch, "Solutions to the sixth and eighth Busemann-Petty problems in ℝ³", arXiv:2612.37716v1 (submitted on 22 December 2026, 10:52 PT; unrefereed; automated assistance disclosed by the authors), Theorem 3: every origin-symmetric convex body in ℝ³ with curvature function C·vol_2(K ∩ θ^⊥)^4 is an ellipsoid. Complete proof read, independently, by two readers, no gap found (`catalog/recheck/deep_check_N113_n3_A.md`, `catalog/recheck/deep_check_N113_N114_B.md`). Our proof for n = 3 (first line of 2026-12-22 above; recorded at 11:12 PT) is different and was found independently. Nothing is claimed there for n ≥ 4. With the results of this project the problem is open for 7 ≤ n < n₀, for bodies without symmetries, as before.
- 2026-12-29 (11:36 PT): **SOLVED (preprint, not refereed): yes for every n ≥ 3.** S. Shao, "Affine entropy and the eighth problem of Busemann and Petty", arXiv:2612.41857v1 (submitted on 24 December 2026, 23:01 PT; computer-assisted for n ≤ 474; automated assistance disclosed by the author), Theorem 1.1: every origin-symmetric convex body in ℝⁿ, n ≥ 3, whose surface area measure has the density C·vol_{n−1}(K ∩ θ^⊥)^{n+1} is an ellipsoid (weak sense, no smoothness, no closeness). Complete proof read, independently, by two readers, together with the statements used from arXiv:2611.41211, 2607.24164 and 2610.07728; all finite computations redone in rigorous arithmetic with own programs and own witnesses (the author's archive is not public); no gap (`catalog/recheck/deep_check_N113_all_n_A.md`, `catalog/recheck/deep_check_N113_all_n_B.md`). It contains the results of this project for n = 3–6 and n ≥ n₀ (22 December) and settles 7 ≤ n < n₀.

### P137-Q3: Gardner's Problem 7.6 (existence): constant perimeters of central sections
- Statement: Is there an origin-symmetric convex body K ⊂ R³, not a ball, all of whose central planar sections have the same perimeter?
- Status: SOLVED (preprint), since 2026-12-28; see the last line of this block. Earlier: STILL OPEN (2026-12-06).
- Evidence:
  - Howard–Nazarov–Ryabogin–Zvavitch: no for C¹ star bodies of revolution.
  - Rusu (thesis): infinitesimal rigidity of the ball.
  - V. Yaskin, J. Math. Anal. Appl. 371 (2010), DOI 10.1016/j.jmaa.2010.05.050: origin-symmetric polytopes are determined by the surface areas of their central sections.
  - Ryabogin–Yaskin: without origin symmetry there are counterexamples.
- Most recent confirmation of openness: R. J. Gardner, "Geometric Tomography, Second Edition: Corrections and Update", Version 3.0 (Sep 14, 2026), report on Problem 7.6: "The problem as stated, in all its versions, is still open."
- Best known results now: as above (bodies of revolution, polytopes, infinitesimal version).
- Searches done (2026-12-06):
  - arXiv API: abs:perimeters AND abs:"central sections" (0); abs:perimeter AND abs:"central sections" (0); abs:perimeter AND abs:sections AND abs:"origin-symmetric" (0).
  - WebSearch "Gardner Problem 7.6 perimeters of central sections" (5 links, including the update V3.0, Yaskin 2010, and the Ryabogin–Yaskin–Zvavitch survey).
  - MathOverflow/MSE "perimeter central sections ball" (0/0).
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low; key difficulty=the perimeter involves derivatives of ρ_K, so the near-ball problem is not a perturbation of an injective Radon-type equation;
  suggested angle=try non-C¹ bodies of revolution, which the HNRZ theorem excludes.
- 2026-12-22 (03:10 PT): credit on sheet N114; status unchanged. Z. He, "What maximal section perimeters fail to determine" (7 December 2026, DOI 10.5281/zenodo.24913750, record removed; text WRS-P004127; unrefereed, not checked): non-balls near the ball with constant largest perimeters of parallel sections. By the local theorem of this project such bodies are not symmetric about any point, so the question on central sections is not touched.
- 2026-12-22 (07:16 PT): **local form answered by this project** (sheet N114; `targets/central-section-perimeters-3/AUDIT.md`; hostile audit and blind reconstruction VALID; new as far as we can tell). An origin-symmetric convex body in ℝ³ that is close to a ball in the Hausdorff distance and all of whose central sections have the same perimeter is a ball; no smoothness is assumed, the constant is not explicit. So for Problem 3 of the survey (P137) the sentence "We do not know the answer to any of these questions even in a small neighborhood of the unit ball" is out of date. Status of the question itself: STILL OPEN for bodies that are not close to a ball. Searches of 22 December 2026 (arXiv, works citing the survey, Ryabogin–Yaskin 2013, Yaskin 2010 and Ryabogin–Yaskin–Zvavitch 2013, web, two readers): no other result.
- 2026-12-22 (08:22 PT): **two further partial answers of this project.** (1) The local form holds in all dimensions: for n ≥ 3 an origin-symmetric convex body in ℝⁿ that is close to a ball in the Hausdorff metric and whose central hyperplane sections all have the same surface area is a ball; the same for sections of dimension i, 2 ≤ i < n. (2) Without closeness to a ball: in ℝ³ an origin-symmetric convex body whose polar body is a zonoid (for example an ellipsoid, or the polar of a zonotope) and whose central sections all have the same perimeter is a ball; the same in a Hausdorff neighbourhood of this class. Hostile audits and blind reconstructions (level 1) VALID (`targets/central-section-perimeters-3/AUDIT.md`, parts 2 and 3; sheet N114, Theorems 1 and 3). Still open: a general convex body that is not close to a ball.
- 2026-12-22 (12:08 PT): background line on the sheets N114 and N115; status unchanged. The comparison problem of König and Koldobsky (Adv. Math. 346 (2019), Introduction and Theorem 12: no for n ≥ 14), which Gardner's update reports under Problem 7.6: if every central hyperplane section of K₁ has at most the surface area (n = 3: perimeter) of that of K₂, is the surface area of K₁ at most that of K₂? Two unrefereed texts give the answer no for every n ≥ 3: L. Eriksson, repository lluiseriksson/busemann-petty-surface-area (15 December 2026), Theorems 1.1 and 1.4; J. Tao, arXiv:2612.32832v1 (20 December 2026), Theorem 1.1 and Corollary 1.2. Statements read at the source, proofs not checked; the pair for n = 3 was confirmed numerically. No consequence for Q3 and Q4.
- 2026-12-22 (13:57 PT): **answered by this project: there is no such body** (sheet N114, Main Theorem; `targets/central-section-perimeters-3/AUDIT.md`, part 4; hostile audit VALID with two added sentences; two blind reconstructions of level 2 VALID, each with an own complete computer-assisted proof; new as far as we can tell). Every origin-symmetric convex body in ℝ³ whose central sections all have the same perimeter is a ball; no smoothness and no closeness to a ball is assumed; the proof is computer-assisted (two finite computations with rigorous error bounds, confirmed by independent programs). Consequence: for n ≥ 3 an origin-symmetric convex body in ℝⁿ whose sections by two-dimensional subspaces all have the same perimeter is a ball. Literature status unchanged: STILL OPEN (Gardner's update of 14 September 2026, read again on 22 December 2026; web and arXiv searches of the same day: no other proof and no counterexample). The last sentences of the lines of 07:16 PT and 08:22 PT ("still open for bodies that are not close to a ball") are superseded. Still open: hyperplane sections in ℝⁿ, n ≥ 4, for bodies that are not close to a ball; not claimed: bodies that are not origin-symmetric, stability.
- 2026-12-28 (13:43 PT): **SOLVED (preprint): there is no such body, in all dimensions.** D. Ryabogin, K. Tatarko, V. Yaskin and A. Zvavitch, "A characterization of the Euclidean ball by the surface areas of its central sections", arXiv:2612.37613v1 (submitted on 22 December 2026, 10:06 PT; unrefereed; automated assistance disclosed by the authors), Theorem 1 and Corollary 2: for n ≥ 3 and 2 ≤ k ≤ n−1 an origin-symmetric convex body K ⊂ ℝⁿ is a ball if all its sections by k-dimensional subspaces have the same surface area; this is Conjecture 2 of Rusu (2008). No computer. Complete proof read line by line, independently, by two readers, no gap found (`catalog/recheck/deep_check_N114_A.md`, `catalog/recheck/deep_check_N113_N114_B.md`). The computer-assisted proof of this project for ℝ³ (line of 13:57 PT above) was recorded on the same day, about four hours after the submission and before the preprint was public; it stays on the sheet as another proof.

### P137-Q4: Gardner's Problem 7.6 (uniqueness)
- Statement: If origin-symmetric convex bodies K₁, K₂ ⊂ R³ have central sections of equal perimeter for every plane through 0, must K₁ = K₂?
- Status: STILL OPEN
- Evidence: the same partial results as P137-Q3, as summarized in the Ryabogin–Yaskin–Zvavitch survey:
  - HNRZ: uniqueness within the class of C¹ star bodies of revolution.
  - Rusu: the infinitesimal version (one body is the ball, the other an analytic one-parameter deformation).
  - Yaskin 2010: origin-symmetric polytopes.
  - Ryabogin–Yaskin: false without origin symmetry.
- Most recent confirmation of openness: Gardner's update V3.0 (Sep 14, 2026), Problem 7.6: "The problem as stated, in all its versions, is still open."
- Best known results now: as for P137-Q3.
- Searches done (2026-12-06): the same as for P137-Q3.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low; key difficulty=the same as for P137-Q3;
  suggested angle=none.
- 2026-12-22 (06:34 PT): **answered by this project: NO.** Smooth origin-symmetric convex bodies K₁ ≠ K₂ of positive curvature in ℝ³ with equal perimeters of all central sections, K₁ of revolution and K₂ not; two different proofs; hostile audit and blind reconstruction (level 1) VALID (`targets/central-section-perimeters-2/AUDIT.md`). Searches of 22 December 2026 (arXiv 6 queries, OpenAlex: works citing the survey and the article of Ryabogin–Yaskin–Zvavitch, Zenodo, 8 web searches): no earlier answer in the literature. Open: constant perimeters (P137-Q3), convex bodies close to the ball only in the Hausdorff metric, ℝⁿ with n ≥ 4.
- 2026-12-22 (07:16 PT): near the ball uniqueness holds if one of the two bodies is C²-close to the ball and the other one is a convex body close to it in the Hausdorff metric, with a two-sided stability estimate (`targets/central-section-perimeters-3/AUDIT.md`, Theorem 2; sheet N114). Open near the ball: two bodies that are both close to it in the Hausdorff metric only.
- 2026-12-22 (12:08 PT): background line on the sheet N115 (comparison problem for surface areas, see the last line of P137-Q3); status unchanged.
- 2026-12-22 (13:57 PT): if one of the two bodies is a ball, the answer is yes without any closeness: an origin-symmetric convex body in ℝ³ with constant perimeters of central sections is a ball (N114, last line of P137-Q3). The answer to the question for two arbitrary bodies stays NO (line of 06:34 PT). Sheet N115: head line and open part adapted.
- 2026-12-28 (12:18 PT): the first line of the evidence needs care; status for convex bodies unchanged. The theorem of Howard, Nazarov, Ryabogin and Zvavitch is unpublished. The survey of 2013 and Gardner's update report it for two C¹ star bodies of revolution, Yaskin 2010 for the case in which one body is a ball. The second form is right (`paper/central-section-perimeters`, Theorem B). The first form needs a further assumption: A. Vázquez Velasco, "Symmetric smooth star bodies with identical central-section perimeters" (13 December 2026, 14:05 PT, commit 4d7bad868, not refereed), gives two different origin-symmetric star bodies of revolution about the same axis, not convex, with C^∞ radial functions and equal section perimeters. The proof was read line by line by one automated reader, no gap found (`catalog/recheck/deep_check_N115_star_bodies.md`). So the answer to the question is no for star bodies. For convex bodies of revolution see Theorem B′ of the same paper.
- 2026-12-28 (13:43 PT): status unchanged (answered NO by this project for ℝ³, line of 2026-12-22, 06:34 PT). Later proof by others, in all dimensions: D. Ryabogin, K. Tatarko, V. Yaskin and A. Zvavitch, "Counterexamples to uniqueness from the surface areas of central sections", Hexagon 2612.06353v1 (23 December 2026; unrefereed; automated assistance disclosed by the authors), Theorem 3: for every n ≥ 3 there are two non-congruent origin-symmetric convex bodies in ℝⁿ with equal surface areas of all central hyperplane sections. It was announced in arXiv:2612.37613 (submitted on 22 December, 10:06 PT). Read, not checked line by line. If one of the two bodies is a ball, uniqueness holds in every dimension (arXiv:2612.37613, Theorem 1; see P137-Q3).

### P137-Q5: the planar Barker–Larman problem
- Statement: If convex bodies K₁, K₂ ⊂ R² contain the closed unit disc in their interiors, and every line tangent to the unit circle cuts chords of equal length from K₁ and K₂, must K₁ = K₂?
- Status: STILL OPEN
- Evidence:
  - Barker–Larman, Discrete Math. 241 (2001), and Santaló 1951 prove it in these cases (the first two cases and the necessary condition below are as stated in the zbMATH review of Barker–Larman, Zbl 0999.52002; the third as in Haddad–Ryabogin, arXiv:2605.00299, §1):
    - K₂ is a disc (constant chord length forces a disc);
    - both boundaries touch the unit circle at single points;
    - equality holds for all lines at distances in [1 − ε, 1].
  - Barker–Larman also give a necessary condition for a counterexample: N(K₁) = N(K₂) must be even (Poncelet polygons).
  - Polytopes: V. Yaskin (2011).
  - Hedgehog-type sections of polygons: Canad. Math. Bull. (2026), DOI 10.4153/S0008439526102355.
  - Two admissible inner bodies: Yaskin–Zhang, "Non-central sections of convex bodies", Israel J. Math. 220 (2017) 763–790.
  - Fish–Ryabogin–Sun–Yaskin, arXiv:2610.10229 (Oct 2026): equality for infinitely many distances t with an accumulation point implies K₁ = K₂, in all n ≥ 2.
  - Higher-dimensional constant-section analogues: Haddad–Ryabogin, arXiv:2605.00299 (bodies of revolution in R⁴ under arithmetic conditions); Haddad, arXiv:2609.10257 (an approximate counterexample in R⁴).
- Most recent confirmation of openness:
  - FRSY, arXiv:2610.10229 (Oct 2026): "The following problem, posed by Barker and Larman [BL], remains open even in the plane."
  - Haddad–Ryabogin (May 2026): "Despite its simple formulation this problem remains open in general."
- Best known results now: the special cases above.
- Searches done (2026-12-06):
  - arXiv API: abs:Barker AND abs:Larman (7); abs:"chord" AND abs:"tangent" AND abs:"convex" AND abs:"disc" AND abs:"determined" (0).
  - OpenAlex: works citing Barker–Larman since 2022 (14, titles scanned); full-text "Barker and Larman", 2024+ (9).
  - zbMATH "Barker Larman sections" (6).
  - WebSearch, several phrasings (5 links each). The automatic summary wrongly claimed an affirmative planar answer; the cited sources prove only the special cases above.
  - MathOverflow/MSE "Barker Larman" (0/0), "chords tangent lines disc determine convex body" (0/0).
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low-medium; key difficulty=the linearization at the disc of radius R is f ↦ f(θ+β) + f(θ−β) with cos β = 1/R. Its multiplier on frequency m is 2cos(mβ), so it is invertible when β/π = p/q with q odd, has an infinite kernel when q is even, and has small divisors when β/π is irrational;
  suggested angle=for q odd, try local uniqueness via the Poncelet map. For q even, look for a non-symmetric K whose tangent-chord function is even; then K and −K form a counterexample, consistent with BL's even-N condition.
- 2026-12-22: **disproved by this project; still no answer in the literature** (sheet N116; two hostile audits and a blind reconstruction VALID, for general discs two complete readings; `targets/barker-larman-planar-2/AUDIT.md`). For every even N ≥ 4 and p < N/2 coprime to N there are C^∞ convex bodies K of positive curvature, arbitrarily C^k-close to the disc of radius sec(πp/N), that differ from their rotation by 2π/N but have the same chords on all tangent lines of the unit circle; so K₁ ≠ K₂ occurs near every disc of radius r ≥ 1, also near the unit disc. The suggestion above for q even was right: near the disc of radius 2/√3 (N = 6) the pair is (K, −K). Barker–Larman (2001), Conjecture 2, is false for n = 2; the full text of that paper was read. Counterexamples in ℝ³ (S. Chen) and ℝ⁴ (Haddad, arXiv:2612.32525), both unrefereed, compare a body with a ball. Searches of 21 and 22 December 2026: nothing on the plane. Open: pairs with analytic boundaries; a description of all pairs.
- 2026-12-22 (03:01 PT): **the counterexamples can have real-analytic boundaries** (sheet N116; hostile audit and blind reconstruction VALID; `targets/barker-larman-analytic/AUDIT.md`). In the statement of the previous line C^∞ can be replaced by real-analytic, for all even N ≥ 4 and p < N/2 coprime to N and near every disc of radius r ≥ 1. Status in the literature unchanged (no answer for the plane).
- 2026-12-28 (13:00 PT): status unchanged. J. Haddad, *Counterexamples to the Barker–Larman problem in dimension 4 at rational angles*, arXiv:2612.37667v1 (22 December 2026, unrefereed; automated assistance disclosed by the author): approximate counterexamples of every order near the balls of radius sec(πp/q), q odd (Theorem 1), and computer-assisted exact ones for π/5, 2π/5, π/7 (Theorem 18). This is about dimension 4 and one body against a ball, not about the planar problem.

### P137-Q6: Lutwak's question IK = cK
- Statement: For n ≥ 3, is every star body K ⊂ R^n with IK = cK for some c > 0 a centered Euclidean ball?
- Status: SOLVED
- Evidence:
  - MSY, Invent. Math. 241 (2025) 509–558, DOI 10.1007/s00222-025-01342-z, arXiv:2408.08171, Cor. 1.2: yes, even for star-shaped bounded Borel sets up to null sets.
  - Gardner's update V3.0 (Sep 2026) reports this as a complete solution of the dilatate form of Problems 8.6/8.7.
  - See P068-Q1 / P076-Q1 for the periodic and GL-twisted versions.
- Most recent confirmation of openness: n/a.
- Best known results now: complete answer for n ≥ 3. For n = 2, IK = 2K for every K invariant under rotation by π/2 (MSY Remark 1.3).
- Searches done (2026-12-06): the same as for P068-Q1 / P076-Q1.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low (already solved); key difficulty=n/a;
  suggested angle=none.

### P137-Q7: the Koldobsky–Paouris–Zymonopoulou conjecture (Busemann's inequality for k-intersection bodies)
- Statement: For 1 ≤ k < n/2 and origin-symmetric star bodies K, L ⊂ R^n with vol_k(L ∩ H) = vol_{n−k}(K ∩ H^⊥) for all H ∈ G(n,k), is vol_n(L)^k ≤ C_{n,k}·vol_n(K)^{n−k}, where C_{n,k} is the value attained when K is a ball?
- Status: STILL OPEN
- Evidence:
  - k = 1 is Busemann's intersection inequality; k = n/2 is trivial.
  - Local version (K close to the ball): V. Yaskin, "On a generalization of Busemann's intersection inequality", J. Funct. Anal. (2024) 110561, DOI 10.1016/j.jfa.2024.110561, arXiv:2208.03882. It also improves the general bound for k ≥ cn/log²n.
  - Isomorphic bound: Koldobsky–Paouris–Zymonopoulou (KPZ), "Isomorphic properties of intersection bodies", J. Funct. Anal. 261 (2011) 2697–2716, DOI 10.1016/j.jfa.2011.07.011. For vol(K) = vol(B₂ⁿ) they prove (vol(I_kK)/vol(I_kB₂ⁿ))^{1/n} ≤ c·min{log n, k log k}, assuming I_kK is convex (KPZ arXiv:1105.2629, Theorem 1.3, (1.4); quoted in the same form by Yaskin 2024). As printed, the second term vanishes at k = 1; in the proof of KPZ Theorem 1.2 (Section 4) the case k = 1 is covered by Hensley's theorem (d_BM(I_1K, B₂ⁿ) bounded by an absolute constant), and for 2 ≤ k ≤ n−1 the proof gives d_BM(I_kK, B₂ⁿ) ≤ k(ck)^k.
- Most recent confirmation of openness:
  - Yaskin 2024 (abstract): "Koldobsky, Paouris, and Zymonopoulou asked if there is a similar result for k-intersection bodies. We solve this problem for star bodies that are close to the Euclidean ball". The global case is not addressed.
  - The ANRY 2023 survey (§4) states it as a conjecture.
  - Of the works citing KPZ since 2022 (9 in OpenAlex), none treats the global case.
- Best known results now: the local version (Yaskin 2024); the isomorphic logarithmic bound (KPZ 2011) and Yaskin's improvement for large k.
- Searches done (2026-12-06):
  - arXiv API: abs:"k-intersection bodies" (9); abs:"Busemann's intersection inequality" (5); abs:"intersection inequality" AND abs:"intersection bodies" (3).
  - OpenAlex: works citing KPZ since 2022 (9).
  - WebSearch (5 links).
  - Grepped the sources of 2208.03882 and 2608.06081.
  - MathOverflow "k-intersection body" (33, none relevant by title); MSE (43, irrelevant).
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low; key difficulty=it is a reverse-type volume bound for an implicitly defined body L, and only k = 1 has a symmetrization proof;
  suggested angle=an absolute-constant isomorphic bound, removing the logarithm, would already be new; try MSY-type continuous Steiner symmetrization for the functional vol(I_kK)^k / vol(K)^{n−k}.
- 2026-12-22 (05:56 PT): **own partial results extended; the question stays open for k ∤ n** (sheet N118; `targets/busemann-k-intersection-2/AUDIT.md`; hostile audits and blind reconstructions VALID). For every k < n/2 the inequality holds for all star bodies K with small inf |K △ E|/|K| over centred ellipsoids E, and for all K with isotropic constant close to that of the ball; for n = 2k + 1 there is a sharp inequality between |I_kK| and the polar centroid body for all K. First open case (n, k) = (5, 2).
- 2026-12-22 (06:12 PT): **the version with a real parameter k (Yaskin, Question 1): true for all star bodies if k is close to n/m, m ≥ 4 even** (sheet N118, item (9); `targets/busemann-k-intersection-2/AUDIT.md`, part 3; hostile audit and blind reconstruction VALID). Not explicit, no new pair of integers (n, k); the first open case stays (5, 2).
- 2026-12-22 (09:02 PT): **solved by this project: the answer is yes, for all 1 ≤ k < n/2 and all origin-symmetric star bodies for which I_kK exists**, with equality only for centred ellipsoids; for n/2 < k < n the reversed inequality holds; Yaskin's Question 1 (real k) has the answer yes as well (sheet N118; `targets/busemann-k-intersection-52/AUDIT.md`; hostile audit and blind reconstruction VALID, two different proofs). It follows from a sharp Hausdorff–Young inequality for homogeneous functions. The literature status is unchanged: no proof was found in the literature (searches of 22 December 2026, `catalog/recheck/priority_check_1222.md`, Section 1).
- 2026-12-22 (09:39 PT): **further results of this project on the same question, which stays solved by it** (sheet N118, (f)–(i); `targets/busemann-k-intersection-52/AUDIT.md`, Part 2; hostile audit and blind reconstruction VALID). A remainder term for all star bodies: |I_kK| ≤ e^(−c d(K)²)|I_kB_K|, d(K) = inf |K △ E|/|K| over centred ellipsoids E, c = c(n, k) > 0, also for real k. The volume of the polar L_p centroid body of a star body of given volume is largest only for centred ellipsoids, for −1 < p < 2. Sharp inequalities for the Fourier mean bodies (0 < p ≤ n/2) and for fractional derivatives of the Radon transform. The literature status is unchanged.

### P139-Q1: the sharp constant D_n for c(Ω) − c(∂Ω) in higher dimensions
- Statement: For n ≥ 3, is the supremum over convex bodies Ω ⊂ R^n and directions θ of |⟨c(Ω) − c(∂Ω), θ⟩| / w_Ω(θ) equal to the Myroshnychenko–Tatarko–Yaskin constant D_n?
- Status: SOLVED
- Evidence:
  - Myroshnychenko, Ryabogin, Tatarko, Yaskin (MRTY), "The sharp bound on the distance between the centers of mass of a convex body and its boundary", arXiv:2611.11635 (Nov 8, 2026), Thm 1.1: |⟨c(∂K) − c(K), u⟩| ≤ D_n·w_K(u) and |c(∂K) − c(K)| ≤ D_n·diam K for all convex K ⊂ R^n, and both bounds are sharp.
  - Here D_n = max over affine ℓ ≥ 0 on [0,1] of I₂/I₁ − I₁/I₀, with I_j = ∫₀¹ t^j ℓ(t)^{n−2} dt. This is the constant from Myroshnychenko–Tatarko–Yaskin, Math. Ann. 390 (2024) 1155–1169.
  - I read the source. The proof uses localization to needles with weights ℓ^{n−2} plus a one-dimensional comparison inequality.
  - I recomputed D₃ = 1 − √(2/3) ≈ 0.183503, D₄ ≈ 0.189346, D₁₀ ≈ 0.197426 and D₅₀ ≈ 0.200840. A random test of their key 1D inequality (Prop. 4.5) gave a maximal ratio of 0.9716 < 1.
  - Caveat: the preprint is unrefereed (version 1 of 8 November 2026 is the only version on 22 December 2026), written by the group that posed the question. Two independent complete readings (2026-12-22, `catalog/recheck/deep_check_N119_A.md`, `catalog/recheck/deep_check_N119_B.md`): no gap.
- Most recent confirmation of openness: n/a.
- Best known results now: D_n is sharp for both the width and the diameter bounds; D₂ = 1/6 (NRY 2025), and D_n increases with n (D₅₀ ≈ 0.20084).
- Searches done (2026-12-06):
  - arXiv API: abs:centroid AND abs:boundary AND abs:convex (12); abs:"center of mass" AND abs:boundary AND abs:"convex body" (2: NRY, MRTY).
  - OpenAlex: cites:W4396659401 (NRY, 4).
  - zbMATH "center of mass boundary convex body" (8; only NRY relevant).
  - MathOverflow "center of mass boundary convex body" (2, irrelevant); MSE (1, irrelevant).
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low (already solved); key difficulty=n/a;
  suggested angle=none.

### P139-Q2: the sharp constant in NRY's auxiliary inequality (**) (suspected 1/12)
- Statement: Let Q be a planar convex body in {−1 ≤ x ≤ 0} touching x = −1, whose side on x = 0 is a vertical segment E of length ℓ, with Q lying between the two parallel lines through the endpoints of E. Let c_a and c_p be the x-coordinates of the centroids of Q and of ∂Q (∂Q includes E). Find sup(c_p − c_a); NRY prove it is ≤ 1/6 and suspect 1/12.
- Status: STILL OPEN
- Evidence:
  - NRY, Discrete Comput. Geom. 73 (2025) 1016–1036, DOI 10.1007/s00454-024-00650-0, arXiv:2305.15646, prove ≤ 1/6. The guess 1/12 is false; the computations below are mine, not from the literature.
  - Trapezoid: vertical sides a (at x = −1) and b (at x = 0), with a/b = 2/√3 − 1 and b → ∞. Then c_p − c_a → (2 − √3)/3 ≈ 0.0893164.
  - Better, a pentagon: vertices (−1,0), (x₁,0), (0,−kx₁), (0,−kx₁+ℓ), (−1,aℓ), with k = s₁ℓ and a = 1 − s₁(1 + x₁). The bottom-right and top edges have slope k and pass through the endpoints of E, so the strip condition holds.
  - With x₁ = −0.2228211 and s₁ = 1.0500151, letting ℓ → ∞ gives 0.0902866 (0.09028658 at ℓ = 10⁹).
  - Explicit instance: x₁ = −2/9, s₁ = 21/20, ℓ = 1000, with vertices (−1,0), (−2/9,0), (0,700/3), (0,3700/3), (−1,550/3). It gives c_a = −0.3879592, c_p = −0.2977715 and c_p − c_a = 0.0901877 > 1/12.
  - An independent 40-digit check confirmed convexity, the strip condition, and that E is the right side.
  - Randomly seeded Nelder–Mead/Powell searches found nothing above 0.0902866. They covered polygons with up to 8 interior nodes and free shear, and a discretized wide-limit model of the width profile and shear.
  - MRTY (arXiv:2611.11635) do not revisit (**).
- Most recent confirmation of openness: the only source is NRY's own remark that they suspect the best value is 1/12. None of the 4 works citing NRY (OpenAlex) discusses it.
- Best known results now: 0.0902865 ≤ sup ≤ 1/6.
- Searches done (2026-12-06): the same as for P139-Q1, plus my own numerics (a polygon optimizer, the wide-limit model, and the high-precision check).
- Attack assessment: precision=precise; tractability in a 2-day intense effort=medium-high; key difficulty=the supremum is approached only in a degenerate limit (ℓ → ∞ with a shear proportional to ℓ), so one must solve the limiting one-dimensional variational problem exactly;
  suggested angle=in the wide limit, c_p − c_a becomes an explicit functional of the width profile and the shear; show that the two-piece (pentagon) profile is optimal by a bang-bang or linear-programming argument, and get the constant in closed form. The importance is modest: it is an auxiliary constant, and NRY's main theorem is unaffected.

### P139-Q3: other size functionals and other pairs of centers (A25 in general)
- Statement: Determine the sharp constants C in |c(Ω) − c(∂Ω)| ≤ C·size(Ω) for convex Ω ⊂ R^d and natural size functionals (width, diameter, mean width, circumradius, …), and analogous bounds for other pairs of centers.
- Status: PARTIALLY SOLVED
- Evidence:
  - Width and diameter, all d: the sharp constant is D_d (NRY 2025 for d = 2 with D₂ = 1/6; MRTY arXiv:2611.11635 for all d).
  - d = 2: |c(∂Ω) − c(Ω)| ≤ (1/12)·length(∂Ω) is sharp (NRY). This also covers mean width in the plane, since mean width = perimeter/π there.
  - Circumradius: diam ≤ 2R gives |c(∂Ω) − c(Ω)| ≤ 2D_d·R. The thin extremal bodies have diam ≈ 2R, so the sharp constant is 2D_d (my remark).
  - For d ≥ 3 no bound in terms of surface area or volume is possible: thin cones have distance → height/12 while the surface area → 0 (my remark).
  - Mean width in d ≥ 3 and other pairs of centers: nothing found.
- Most recent confirmation of openness: NRY (2025), concluding remarks: "as far as we know, many natural questions in this area still remain open even in dimension 2". MRTY (2026) treat only width and diameter.
- Best known results now: width, diameter and circumradius, all d: D_d and 2D_d. Perimeter (d = 2): 1/12. Mean width for d ≥ 3: unknown, but finite for fixed d.
- Searches done (2026-12-06):
  - arXiv API: abs:"Croft" AND abs:"Falconer" (7, none relevant), plus the P139-Q1 searches.
  - MathOverflow "center of mass boundary convex body" (2: 374510 and 448830, neither relevant).
- Attack assessment: precision=vague as posed, but the mean-width case for d ≥ 3 is precise; tractability in a 2-day intense effort=medium; key difficulty=mean width is not compatible with needle localization;
  suggested angle=test thin cones and double cones as extremizers for the mean-width normalization in R³.
- 2026-12-22: status unchanged (PARTIALLY SOLVED in the literature). Own results for every d ≥ 2 (sheet N121, `targets/centroid-circumcentre/AUDIT.md`): the sharp constants for the centroid g and an incentre i relative to the directional width ((d − 1)/d), the diameter, the circumradius R and the mean width; for g and the circumcentre o the sharp constant c_d in |g − o| ≤ c_d·R (c_2 = 0.4278…, c_3 = 0.5970…) for bodies with a half-turn symmetry, and |g − o| < √((d − 1)/(d + 1))·R for all bodies. Older literature found on the way: |i − o| ≤ R − r and the inequality r² ≥ R² − ((d − 1)/(2d))·diam² of Dekster (Israel J. Math. 50 (1985), Lemma 1.3, as quoted in arXiv:2606.30241) give |i − o| < √((d − 1)/(2d))·diam; this constant is sharp. Open: |g − o| ≤ c_d·R for all bodies if d ≥ 3; g and o relative to the diameter for d ≥ 3 and to the mean width; the boundary centroid with i or o; the mean width for the two centroids for d ≥ 3 without the unrefereed preprint.
- 2026-12-22 (05:32 PT): status unchanged (PARTIALLY SOLVED in the literature). Own result added on sheet N121 (Theorem D there; `targets/centroid-circumcentre/AUDIT.md`, Supplement A2): for d ≥ 3 the bound |g − o| < c_d·R, with the same sharp constant c_d, holds without any symmetry if K contains two antipodal points of its circumscribed sphere, that is, if diam K = 2R (for 3 ≤ d < 100 one step is a computation in interval arithmetic). Nothing on this class was found in the literature for d ≥ 3; for d = 2 it is contained in the theorem of Dutkevich (1976) and Scott (1989). Still open: |g − o| ≤ c_d·R for all convex bodies, d ≥ 3.
- 2026-12-22 (06:08 PT): status unchanged (PARTIALLY SOLVED in the literature). Own results added on sheet N121 (Theorems E, F there; `targets/centroid-circumcentre-2/AUDIT.md`): the sharp constant for the Steiner point and the boundary centroid relative to the directional width is (2d − 3)/(2d − 2) for every d ≥ 2 (new as far as we can tell for d ≥ 3; it answers Problem 6.4 of `paper/centers-mean-width`); the inequality |⟨c(∂K) − c(K), u⟩| ≤ D_d·w_K(u) of the preprint arXiv:2611.11635 has a second complete proof (same route), so the mean-width constant D_d/γ_d for d ≥ 3 (listed above as unknown) holds without a condition. Still open: |g − o| ≤ c_d·R for all convex bodies, d ≥ 3; the other pairs listed on the sheet.
- 2026-12-22 (11:50 PT): status unchanged (PARTIALLY SOLVED in the literature). New own results on sheet N121, which now has one table of the sharp constants for ten pairs of centres and four sizes (`targets/centroid-circumcentre/AUDIT.md`, Supplement A3; `targets/centroid-circumcentre-2/AUDIT.md`, Parts 2–5; `targets/centroid-circumcentre-3/AUDIT.md`): the directional width is settled for all ten pairs and every d ≥ 2; |g − o| < c_d·R for every convex body, d ≥ 3 (listed above as open; one step is a rigorous computation); g and o relative to the mean width for d ≥ 20; the boundary centroid and i, and i and o, for all four sizes; the Steiner point against i and o in the plane, except the mean width for o. One more result has been checked by one reader only and is marked so on the sheet: the mean width bound for g and o if 7 ≤ d ≤ 19. Older literature found on the way: Gy. v. Sz.-Nagy, Portugaliae Math. 8 (1949), 17–22 (boundary centroid between two parallel supporting planes, d = 2, 3); S. Durocher, D. Kirkpatrick, Internat. J. Comput. Geom. Appl. 16 (2006), 345–371 (Steiner point, plane); J. Linhart, Arch. Math. 29 (1977), 558–560 (mean width and circumradius). Still open: the entries marked "open" in the table of the sheet, for example g and o relative to the diameter for every fixed d ≥ 3.
- 2026-12-22 (12:32 PT): status unchanged (PARTIALLY SOLVED in the literature). Two own results added on sheet N121 (`targets/centroid-circumcentre-2/AUDIT.md`, Part 6; `targets/centroid-circumcentre-diameter-large-d/AUDIT.md`). Centroid g and circumcentre o relative to the mean width: the sharp constant is (d − 1)/(2(d + 1)γ_d) for every d ≥ 4 (so the remark on 7 ≤ d ≤ 19 in the line above is out of date; for d = 4, 5, 6 the proof contains a rigorous computation). Relative to the diameter: the best constant is (1/√2)(1 − 4/d) + O(d^(−3/2)) as d → ∞. Nothing on these was found in the literature for d ≥ 3. Still open for this pair: the mean width for d = 2 and d = 3, and the diameter for every fixed d ≥ 3.
- 2026-12-22 (14:45 PT): status unchanged (PARTIALLY SOLVED in the literature). One own result added on sheet N121 (`targets/centroid-circumcentre-diameter/AUDIT.md`): for the centroid g and the circumcentre o in dimension d = 3 the sharp constant relative to the diameter is c_3/2 = 0.2985…, that is, |g − o| < (c_3/2)·diam K for every convex body K ⊂ ℝ³. It is the analogue in space of the planar theorem of Eggleston (Compositio Math. 21 (1969), 125–136); one step of the proof is a rigorous computation. Nothing on this was found in the literature for d ≥ 3. So "the diameter for every fixed d ≥ 3" in the lines above is out of date. Still open for this pair: the diameter for every fixed d ≥ 4 (for d ≥ 5 the constant is larger than c_d/2), and the mean width for d = 2 and d = 3.

### P140-Q1: the Blaschke–Lebesgue problem in dimensions n ≥ 3
- Statement: For n ≥ 3, determine the minimum volume of a convex body of constant width w in R^n and the minimizers. For n = 3 this is Meissner's conjecture, that the minimizers are the Meissner bodies with volume (2/3 − (√3/4)·arccos(1/3))·π·w³ ≈ 0.419860·w³.
- Status: PARTIALLY SOLVED (preprint): n = 3 solved, n ≥ 4 open, since 2026-12-22; see the last line of this block. Earlier: UNCLEAR (re-check of 2026-12-20: n = 3 claimed), before that STILL OPEN
- Claimed solution for n = 3 (why UNCLEAR): M. Liu, "The minimum volume of a body of constant width in three dimensions", Zenodo preprint, DOI 10.5281/zenodo.25122121 (2026-12-12; also Hexagon 2612.01390v1), Theorem 1.1: Vol(K) ≥ (π/12)(8 − 3√3·arccos(1/3))·w³, equality exactly for the Meissner bodies. The record declares mixed human-written and AI-generated text; unrefereed; not independently checked. Further AI-generated items (Nov–Dec 2026): local minimality of Meissner bodies; the minimizer among tetrahedrally symmetric bodies; non-sharp n = 4 bounds. Not counted under the policy for AI-assisted claims.
- Evidence:
  - Lower bounds in R³:
    - Nishioka, arXiv:2606.01754 (Jun 2026): 4π/33 ≈ 0.380799·w³.
    - An announced certified bound of 0.411040·w³ (Hyra), cited by Jiang.
    - Y. Jiang, arXiv:2610.13964 (Oct 2026): Vol ≥ 0.41275·w³.
  - An unverified AI-generated note, "Local volume minimality of Meissner's bodies" (Nov 2026), claims strict local minimality. It is not verified.
  - Necessary conditions for minimizers in all n: Duan–Zhang, arXiv:2610.38257.
  - High dimensions: Arman–Bondarenko–Nazarov–Prymak–Radchenko (P140, IMRN 2025) prove the effective radius r_n ≤ 0.9 for large n (≈ 0.89071…). For Schramm's lower bound r_n ≥ √(3 + 2/(n+1)) − 1, I found no improvement.
- Most recent confirmation of openness:
  - Jiang (Oct 2026): "The theorem does not identify a minimizer and does not prove the Meissner conjecture."
  - Nishioka (Jun 2026): the three-dimensional problem "remains open".
- Best known results now:
  - R³: 0.41275 ≤ min Vol/w³ ≤ 0.419860.
  - High dimensions: √3 − 1 ≤ liminf r_n ≤ limsup r_n ≤ 0.89071….
- Searches done (2026-12-06):
  - arXiv API: abs:"constant width" AND abs:volume AND abs:minimal (7); abs:Meissner AND abs:"constant width" (11); abs:"Blaschke-Lebesgue" (15); abs:"constant width" AND abs:Schramm (4); abs:"constant width" AND abs:"small volume" (1); abs:"constant width" AND abs:"effective radius" (2).
  - WebSearch "Meissner minimal volume constant width proof 2026" and variants (5 links each).
  - MathOverflow "Meissner" (12), "Blaschke-Lebesgue" (5), none newer than 2026; MSE (9/9, irrelevant).
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low; key difficulty=the minimizers are non-smooth, and no symmetrization preserves constant width;
  suggested angle=none for a short effort. The gap 0.41275 to 0.41986 is being closed by certified computation.
- 2026-12-22: status now PARTIALLY SOLVED. n = 3 (Meissner's conjecture) is solved: M. Liu, preprint of 12 December 2026 (version 1, DOI 10.5281/zenodo.25122121), Theorem 1.1, minimum volume (π/12)(8 − 3√3·arccos(1/3))·w³ and equality exactly for the two Meissner tetrahedra; unrefereed; automated assistance disclosed by the author; complete proof read line by line by two readers of this project, no gap (`catalog/recheck/deep_check_N122_A.md`, `catalog/recheck/deep_check_N122_B.md`); no objection found. For every n ≥ 4 the problem is open.
- 2026-12-22 (03:10 PT): credits on sheet N122, all unrefereed and not checked; status unchanged. "Local volume minimality of Meissner's bodies", note curated by A. Prymak, Hexagon 2611.01235v1 (28 November 2026): vol(K) − vol(M) ≥ c·δ(K,M)^{3/2} near each Meissner tetrahedron, exponent sharp. H. Wang, Hexagon 2610.00561 (v2, 28 October 2026): certified order of the volumes of explicit four-dimensional bodies; Hexagon 2610.00650 (v2, 1 December 2026): the simplex-symmetric body U_4 is not a local minimizer, and by a theorem of A. Prymak in the appendix neither is U_n for n ≥ 4.
- 2026-12-22 (04:01 PT): partial result of this project for large n; status unchanged (n = 3 solved, every fixed n ≥ 4 open). Let r_n be the smallest effective radius of a body of constant width 2 in Rⁿ. The limit r_∞ = lim r_n exists, with r_{kn} ≤ (8n)^{1/n} r_n; this is the first half of Problem 2 of Schramm (Israel J. Math. 63 (1988), 178–182), still recorded as not known in August 2026 (Hall–Prymak–Sujsuntinukul, arXiv:2606.30960v2, Section 1). Moreover r_∞ ≥ 14√2/25 = 0.7919… (Schramm: √3 − 1 = 0.7320…; known upper bound 0.89071…). The limit on the sphere exists for every width; for width π/2 this is contained in D. Radchenko, Hexagon 2612.02091v1 (14 December 2026, unrefereed). Hostile audit and blind reconstruction VALID: `targets/constant-width-minimal/AUDIT.md`. Open: the value of r_∞, monotonicity of r_n, and everything for fixed n ≥ 4.
- 2026-12-22 (04:16 PT): second partial result of this project for large n; status unchanged. Among the bodies of constant width 2 in Rⁿ with the symmetries of a regular simplex, and among those that are invariant under permutations of the coordinates inside o(n/log n) blocks, the smallest effective radius tends to 0.89071…. So the bodies U_n and M_n of Arman, Bondarenko, (Nazarov,) Prymak and Radchenko (2025) are asymptotically optimal in these classes, and Question 1.3 of their paper in SIGMA 21 (2025), 109 has the answer yes on the exponential scale (by unrefereed texts of 2026: yes for n = 3, no for every fixed n ≥ 4). Hostile audit and blind reconstruction VALID: `targets/constant-width-minimal/AUDIT.md`. Nothing follows for bodies without symmetry or for a fixed n.

### P144-Q1: restricted versions of the homothety conjecture for bodies of flotation (symmetric planar global case)
- Statement: If an origin-symmetric planar convex body K satisfies K^D = λK for some D ∈ (0, 1/2) and λ > 0, with no closeness to the disc assumed, must K be an ellipse? Other restricted versions are non-symmetric K with D bounded away from 1/2, and higher dimensions.
- Status: SOLVED (unrefereed public proof), since 2026-12-22; see the last two lines of this block. Earlier: STILL OPEN (2026-12-06).
- Evidence:
  - Alfonseca–Nazarov–Ryabogin–Stancu–Yaskin (ANRSY, P144), Rev. Un. Mat. Argentina 69 (2026) 93–108, DOI 10.33044/revuma.5089: yes for symmetric K near the disc, with D in a compact subset of (0, 1/2). There are non-symmetric non-elliptic solutions as D → 1/2.
  - Fish–Ryabogin–Sun–Yaskin (FRSY), arXiv:2610.10229 (Oct 2026):
    - in the plane, K_δ = λ(δ)K for every δ in an interval forces an ellipse, with no symmetry assumption;
    - for n ≥ 3, origin-symmetric smooth K with K_δ homothetic to K for all δ ∈ (δ₀, vol/2) is an ellipsoid.
  - Werner–Ye, "On the homothety conjecture", Indiana Univ. Math. J. 60 (2011) 1–20, Theorem 4.1 (Theorem 2 in arXiv:0911.0642): for every convex body K, with no smoothness assumption, there is δ(K) > 0 such that K_δ homothetic to K for a single δ < δ(K) forces an ellipsoid. Earlier: Schütt–Werner and Stancu (C²₊ boundary).
  - Zawalski, arXiv:2507.11850 (2025): related characterizations of ellipses.
  - V. Shaw (BIRS 26w5574 talk, UBC thesis 2026): a buoyancy version near the disc.
- Most recent confirmation of openness:
  - FRSY (Oct 2026): "The homothety conjecture, proposed by Schütt and Werner, says that if a convex body in R^n is homothetic to one of its convex bodies of flotation, then it is an ellipsoid. For partial results, the reader is referred to …"
  - Zawalski (2025): "The following open problem concerning floating bodies has been extensively studied in the literature".
- Best known results now: as above. The global symmetric planar case for a single D is open.
- Searches done (2026-12-06):
  - arXiv API: abs:"homothety conjecture" (3); abs:"floating body" AND abs:homothetic (1); abs:"bodies of flotation" (2).
  - OpenAlex: cites:W4406357177 (ANRSY, 4); full-text "homothety conjecture", 2024+ (12).
  - zbMATH "homothety conjecture flotation" (3).
  - Grepped the BIRS 26w5574 report and the sources of FRSY and Zawalski.
  - MathOverflow "homothety conjecture floating body" (0), "floating body" (6, including 507367 on Zindler curves, which is not relevant), "bodies of flotation" (0); MSE (0/22/0, irrelevant).
- Attack assessment: precision=semi; tractability in a 2-day intense effort=medium-low; key difficulty=a global, non-perturbative statement for a single D;
  suggested angle=for symmetric K, the rescaled K^D tends, as D → 1/2, to a multiple of the polar intersection body (Zawalski's limiting case), so the limit equation is the planar fifth Busemann–Petty problem. Its non-elliptic Radon-curve solutions may continue to symmetric counterexamples for D near 1/2, which ANRSY's local theorem does not exclude.
- 2026-12-22 (03:10 PT): credit on sheet N123 (a neighbouring question). T. de Groot, L. Price, "Analytic symmetric floating bodies", Hexagon 2610.00629v1 (29 October 2026, 11 pp.; unrefereed, statement read only): in every dimension n ≥ 3 origin-symmetric strictly convex bodies of revolution with real-analytic boundary, near the ball but not balls, that float in equilibrium in every orientation (the body of buoyancy is a ball).
- 2026-12-22 (16:50 PT): **SOLVED (unrefereed public proof).** A. Vázquez Velasco, "Every centrally symmetric planar body homothetic to one of its floating bodies is an ellipse", research draft of 14 December 2026 (commit af7a17066; https://github.com/aadrianvv/kiwi-math-slopdrop/blob/af7a17066e2aec48f0e4e1a80a6aaf4683909334/research/floating-homothety-higher/PLANAR-ALL.md; automated assistance disclosed by the author): K = −K convex in the plane, K_δ homothetic to K for one δ ∈ (0, |K|/2) ⇒ K is an ellipse; no smoothness, no closeness. Complete proof read line by line, independently, by two readers; both found it complete and correct (`catalog/recheck/deep_check_N123_A.md`, `catalog/recheck/deep_check_N123_B.md`). Later independent proofs by other methods: sheet N123 (21 December 2026). Other restricted versions, by the same author, all of 14 December 2026, unrefereed: n ≥ 3 with invariance under a product of orthogonal groups (commit 179835ddf; read once by this project, no error found, one quoted lemma replaced: `catalog/recheck/deep_check_N123_BLOCKS.md`); not checked by us: a threshold a_n such that homothety for one δ ≤ a_n|K| forces an ellipsoid, for all convex bodies (commit 4fb16175f); infinitely many smooth non-symmetric examples for every n ≥ 3 (commit 9fb352de9). See `catalog/recheck/sweep5_C.md`, Section 2.
- 2026-12-28 (12:27 PT): the public repository named in the previous line could not be opened (error 404; repository and account). The status is unchanged: the text was public from 14 December on, and the reports of both readings (`catalog/recheck/deep_check_N123_A.md`, `catalog/recheck/deep_check_N123_B.md`), made from copies of 22 December, go through the proof step by step. The sheet N123 has a complete proof of its own.

### P144-Q2: a continuum of affinely inequivalent non-elliptic solutions
- Statement: For fixed odd l = 4k+1 ≥ 5, can the bifurcating solutions K_s (ρ_s = 1 + s·cos(lθ) + φ_s, s small) of K^D = λK be chosen to depend continuously on s, giving a continuum of pairwise affinely inequivalent convex bodies?
- Status: STILL OPEN
- Evidence:
  - ANRSY (2026) prove existence for each small s, and affine inequivalence when the s-values differ by a factor of at least 10. That gives countably many affine classes.
  - The 4 OpenAlex works citing ANRSY (FRSY 2610.10229, Zawalski 2507.11850, and two 2026 papers on triangular width and on infinitesimal homothetic conditions) do not address the continuum.
- Most recent confirmation of openness: ANRSY, p. 108: "It is reasonable to expect that we have actually obtained a continuous in s, continuum-sized family of pairwise affinely non-equivalent bodies here, but showing this rigorously goes well beyond the scope of this short paper, so we leave it to the interested reader."
- Best known results now: infinitely many (countably many proved) affine classes.
- Searches done (2026-12-06): the same as for P144-Q1.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=high; key difficulty=α(s) is chosen by an intermediate-value argument, so continuity of α(s) and of φ_{s,α} is not automatic;
  suggested angle=prove that the corrector φ_{s,α} depends continuously on (s, α). Then either use the crossing lemma (the zero set of the error E(s, α) on [s₁, s₂] × [α_l − η, α_l + η] contains a connected set joining s = s₁ to s = s₂), or use the implicit function theorem if ∂_α(E/s) ≈ μ_l′(α_l) ≠ 0. The ratio of the l-th Fourier coefficient to the 0-th is then a continuous affine invariant on a connected set, taking all values in an interval.
- 2026-12-22 (03:10 PT): credit on sheet N124 (a similar bifurcation for another equation): T. de Groot, L. Price, "Analytic symmetric floating bodies", Hexagon 2610.00629v1 (29 October 2026; unrefereed, statement read only), see P144-Q1.
