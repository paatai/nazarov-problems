Curated by Paata Ivanisvili

# AUDIT: reflectionless measures of codimension one, growth condition only (N052, part (b), and N051; Theorem 1′ of the sheet N052)

All checks were made by automated readers, not by human referees.

**Verdict: VERIFIED (30 December 2026). The hostile audit of the first proof was VALID, and a blind reconstruction found a second, different proof of the same statement (PROVED, level 1).**

## Statement

Let d ≥ 3, and let μ ≠ 0 be a measure on ℝ^d with μ(B(x,r)) ≤ Cr^{d−1} for all balls that is reflectionless for the (d−1)-Riesz transform. Then μ = c𝓗^{d−1}|_L with a hyperplane L and c > 0. Equivalent: a Lipschitz function u on ℝ^d with Δu ≥ 0 and div(∇u⊗∇u−½|∇u|²I) = 0 is affine or m|x·e−b|+c′. For d = 2 the statement is elementary; the text is in `audit_hostile_X.md`, Section 3, item 4.

## Proofs and checks

| Text | md5 | Method | Check |
|---|---|---|---|
| `constructor_X.md` (Theorem X, 30 December 2026, 03:15 PT) | 288ef9f3e59273d158147d88b89a2fdf | exact identities for the tilt, Weiss energy at penalized minimum points, improvement of flatness, regularity near planes, maximum principle | hostile audit VALID (`audit_hostile_X.md`, 03:16 to 03:55 PT); seven remarks, none changes the logic |
| `blind_reconstruction_X2.md` (Theorems X and X′, 30 December 2026, 04:56 to 06:01 PT) | d554290a447f6aa869c6efe3b15f8ad6 | distance of the tensor F⊗F−½\|F\|²I from constant tensors in a weak norm, linearization, ε-regularity, maximum principle | this is the blind reconstruction (reader 2): PROVED as stated, level 1; read line by line by the integrator, no gap (`reading_integrator_X2.md`) |
| `blind_reconstruction_X1.md` (Theorems X and X′, 30 December 2026, 03:16 to 06:27 PT; added here on 31 December) | c2aa2c287bd2fbc3de32518cbf275261 | improvement of flatness for the L¹-distance of the squares (u−c)² and m²(x·e−b)²; contact points; Weiss energy averaged over all centres with respect to Δu, so that the term without a sign cancels; maximum principle | blind reconstruction by reader 1: PROVED as stated, level 1, complete; not read line by line by a second reader |
| `constructor_W.md` (Theorem W, the same statement, 30 December 2026, 02:42 PT) | 2479fd029a288942cf0d0b0bedff8db3 | first order analysis near the maximum of the field, test functions supported in paraboloids, growth of the excess along chains of balls; no regularity theory | not audited |

The proofs in `constructor_X.md`, `blind_reconstruction_X2.md` and `constructor_W.md` use `targets/riesz-random-zoom/constructor_Z2.md` for s = d−1 (field, no dust, limits, stress tensor, Proposition 6), which has a hostile audit and a blind reconstruction. `blind_reconstruction_X1.md` uses it only for the step from X′ to X; its proof of Theorem X′ (Sections 2 to 10) is self-contained. Otherwise the methods are different. `constructor_X.md` also uses the local regularity from `paper/flat-reflectionless-measures`; the others do not. `constructor_W.md` is older than `constructor_X.md`; its author opened `constructor_X.md` only later, as the integrator of this package. The verdict does not rest on `constructor_W.md`.

## How the blind reader worked

Level 1 means: the reader gets the statements, but no hint about the proof. The statements are in `blind_statements_X.md` (md5 99642c4642f0a97909855399772f7ffc). The reader lists all he read. Besides this file these were only: `constructor_Z2.md` for s = d−1 (Section 1, Lemmas 1, 2, 3 with (2.2) and (2.3), Lemma 5, Proposition 6; he also saw its paragraph "Idea", its list of claims and the first lines of the other lemmas, which concern s < d−1), and `paper/flat-reflectionless-measures/main.tex`. He states that he did not open the report of the other blind reader, the audit files, the folder `targets/riesz-random-zoom`, or the file with the hints for level 2, and that he used no hints. `constructor_X.md` and `constructor_W.md` are not in his list. His proof is different from both of them, which agrees with this.

This section is about reader 2. Reader 1 had begun earlier, at 03:16 PT, with the same statements, and finished at 06:27 PT with a complete proof of both theorems, also at level 1 and without the hints; he had opened `constructor_Z2.md` (Section 1, Lemmas 1, 2, 5(i), the idea of Proposition 6) and the last section of `paper/flat-reflectionless-measures`. *Correction of 31 December 2026:* this record was written at 06:26 PT and said until now that reader 1 did not finish and that his notes contain no proof. His report was missing in this folder. The verdict, the paper and the labels do not change.

## Remarks of the hostile audit that concern the sheets

- Item 4: the case d = 2 (elementary) is mentioned on the sheet N052.
- Item 5 and Section 6: credits (Jaye and Nazarov; Weiss; Tavares and Terracini; Chen, Liu and Liu; Tolsa, Corollary 1.4) are on the sheet N052.
- Item 6: two sentences of `paper/flat-reflectionless-measures` are outdated by the theorem: "We do not claim that reflectionless measures without a lower bound have stationary potentials" and "stays open for all 2 ≤ n ≤ d−1" (Section 1, What stays open). Change them at the next revision of this paper.
- Items 1 to 3 concern the text of the proof; they are built into the paper, as far as the paper uses this proof.

## What is answered, what stays open

Answered: Question 4.10 of Tolsa (ICM 2026) for n = d−1, for measures with polynomial growth and for Ahlfors regular ones; his L² assumption is not needed. Also for all n, if the support lies in an (n+1)-plane. Open: Question 4.10 for 2 ≤ n ≤ d−2; part (b) of N052 for these n; part (a) as listed on N052. Both problems stay partial.

## Recorded

30 December 2026, 06:26 PT. Published in commit 7045e242d (06:15 PT). Entered: `problems.yaml` (N052, N051), `catalog/openness/B_riesz.md` (P092-Q2, P091-Q1), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`. N052 stays **partial** (literature status PARTIALLY SOLVED), N051 stays **partial** (STILL OPEN); no count changed.

30 December 2026, 07:01 PT. Paper with a complete proof (the second one): `paper/reflectionless-codimension-one-growth`, version 1.0, draft, 18 pages, commit 089e8096a (06:44 PT); its two paper audits are pending. It is in `papers` of N052 and N051. Item 6 of the hostile audit is done by a dated note in `paper/flat-reflectionless-measures`.

30 December 2026, 07:26 PT. The paper is final (version 1.1, commit b594e1d04, 07:18 PT): two paper audits, no gap. The sheets N051 and N052 name it. Four more final papers that had called the case n = d − 1 open have a dated note since 07:07 PT.
