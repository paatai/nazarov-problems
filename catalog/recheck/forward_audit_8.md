Curated by Paata Ivanisvili

# Forward audit 8: N109, N114, N115, N116, N118

22 December 2026, PT. Started 15:26, first version 15:39, **final version 15:46**. None of the five problems is own work of the author of this report.

**Result: all five labels are right; no DOUBT.** N116: KEEP. N109, N114, N115, N118: KEEP, TEXT. One change is needed because a sentence is outdated (N114, `our_status`); the others make the entries more exact. Old and new texts: `/tmp/coord/forward/8.md`.

| Problem | Verdict | Question fully answered? | Hostile audit / blind reconstruction (all positive) | Own attack | Text changes |
|---|---|---|---|---|---|
| **N109** disproved | **KEEP, TEXT** | Yes for the printed question (M_K and P_K, ℝ³, also near the ball). The stronger version of Section 6 of the survey (A_K equal in addition, odd d) stays open; the sheet and `our_status` say so | `constant-sections-projections/audit_hostile_A.md`, `audit_hostile_B.md` / `blind_reconstruction_A.md` (level 1, own proof) | equality of P_K and the form of the linearized equation derived again; the flat solution at y₀ exists because ν(y₀) > 1 = T′(y₀) | `our_status`: name the open stronger version directly after the answer |
| **N114** solved, computer-assisted | **KEEP, TEXT** | Yes, word for word (Problem 3 of the survey), also the local form | `central-section-perimeters-3/audit_hostile_A4.md` / `blind_reconstruction_A4.md`, `blind_reconstruction_B4.md` (both level 2: the readers knew the plan of the proof) | the proof in the paper read completely, most formulas derived again; both finite computations run again: verified; own search for near-counterexamples: none | `our_status`: "a paper … is in preparation" is outdated; `short_title` and source line: Gardner's problem is about two bodies |
| **N115** disproved | **KEEP, TEXT** | Yes (Problem 4 of the survey). The local form is open if both bodies are close to the ball only in the Hausdorff metric; this is said | `central-section-perimeters-2/audit_hostile_A.md`, `audit_hostile_B.md` / `blind_reconstruction_A.md` (level 1, another proof) | own program for the numerical example: the operator on the mode 4 changes the sign of its determinant between a = 0.150 and 0.1554; claimed: 0.15544 | sheet: version number of the second paper; `short_title` (optional): not near the ball |
| **N116** disproved | **KEEP** | Yes (Problem 5 of the survey), also near the unit disc | `barker-larman-analytic/audit_hostile_A.md` / `blind_reconstruction_A.md` (level 1, own proof); C^∞ case: `barker-larman-planar-2/`, two audits and a blind reconstruction | reduction, formal solution, time shift of the two families of orbits and separation of the two arcs derived again; no obstruction found | none |
| **N118** solved | **KEEP, TEXT** | Yes for the conjecture as the survey prints it (k ≤ n/2; k = n/2 is trivial). The question as printed in the original paper (1 ≤ k ≤ n−1) has the answer no for k > n/2; the sheet says so, `our_status` only indirectly | `busemann-k-intersection-52/audit_hostile_A.md` / `blind_reconstruction_A.md` (level 1, another proof) | the complete proof on the sheet derived again line by line, with the equality cases: correct; own test with 54 000 functions, 9 pairs (n,k): the quotient is never above 1 | `our_status`: one sentence on k > n/2; `short_title`: origin-symmetric bodies for which I_kK exists |

Sources opened and compared word for word: the authors' preprint of the survey (Section 4, p. 11; Section 6, p. 19; Section 7, Problems 1–5, p. 22), Koldobsky–Paouris–Zymonopoulou (arXiv:1105.2629, Question 3), Yaskin (arXiv:2208.03882, Question 1), Nazarov–Ryabogin–Zvavitch (arXiv:1112.3976), Gardner's update of 14 September 2026 (Problems 7.6 and 8.9), Rusu's thesis. The quotations of the questions and of the sentences on openness are exact. Not checked: Gardner's book itself, and a sentence of Adamczak et al. on sheet N118 that is quoted from the published version (it is not in the arXiv version). The main theorems were not changed after the checks. Priority: six arXiv queries at 15:33 PT, nothing earlier.

## N109
- Derived again: the density of the surface area measure, the free function ζ that keeps P_K, and why the linear equation has a one-parameter family of flat solutions. The Nash–Moser part was not checked again.
- Gardner's update lists Problem 8.9(i) as solved, but its report names only even n ≥ 4. One of the two audits asks to clarify a sentence in a workshop report of 2026 ("the Klee and Bonnesen problems") with one of its authors before the result is announced as new. This has not been done; the sheet mentions the sentence.
- The catalogue counts P137-Q9 (with A_K) as partly answered. It is one of the three catalogue numbers of N109, so the open stronger version should stand near the beginning of `our_status`.

## N114
- The survey attributes Problem 3 to Gardner's Problem 7.6. According to Rusu's quotation, Gardner asks about two bodies: "Is K₁ = K₂?" That question has the answer no (N115). So "Gardner's Problem 7.6" must not appear in a list as solved with the answer of N114; it is the case in which one of the two bodies is a ball.
- Derived again: the a priori bounds, the formula for Δper_K, the total identity at X = 0, the step to two vertices. The other steps, also the limit for bodies that are not smooth, were read. No gap.
- The programs of the paper were compiled and run again in a copy: all 127 intervals of the planar bound (31 866 + 36 818 rectangles) and all 36 715 rectangles of the pointwise inequalities are verified, with the recorded numbers. Own search (93 minimizations, harmonics of degree at most 6 or 8, relative standard deviation of the radius at least 0.05, bodies convex up to small errors): the relative deviation of the perimeters is at least 0.22 times that of the radius.
- The two blind reconstructions are of level 2, so all three proofs have the same plan. Multipliers, planar bounds and programs are different.

## N115
- The counterexamples are long bodies, far from the ball. In C² near the ball uniqueness holds (N114).
- Gardner's further versions (n ≥ 4, other intrinsic volumes) are named as open.

## N116
- The source asks "do there exist …"; the answer is yes, and the label "disproved" refers to the conjecture K₁ = K₂. The entry says this clearly.
- The convergence of the iteration was read only in part; it has a hostile audit and two independent proofs. The original conjecture is for all dimensions; the entry claims only the plane.

## N118
- The proof is short: it uses only the sharp Hausdorff–Young inequality and the positivity of one quadratic form. I found no missing hypothesis. The record says that nobody except its writer had read the version on the sheet; this is done now.
