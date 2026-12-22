Curated by Paata Ivanisvili

# AUDIT — target `gef-linear-statistics-critical` (N078; 22 December 2026, PT)

**Question (N078, P067-Q8).** F. Nazarov, M. Sodin, ICM 2010, Section 1.4.4: "To the best of our knowledge, until now, there have been no results about large or huge deviations for smooth linear statistics of random complex zeroes when t is comparable or much larger than r." The class is h ∈ C²_0. The sheet asks for the asymptotics of log P{±r n̄(r,h) > t} for t ≍ r and for t/r → ∞. Before this target only the rate function at t ≍ r was open.
**Outcome.** The limit at t = κr exists for every κ > 0 and both signs, and its value is found. With the earlier results of the project one formula describes log P to first order for all t. **N078 is recorded as solved.**

## Verdict: VERIFIED (A, A2, A3: 22 December 2026, 03:51 PT; A4: 22 December 2026, 04:40 PT)
Both checks have passed for `constructor_A.md`, `constructor_A2.md`, `constructor_A3.md` and `constructor_A4.md`. All statements are on the sheet N078.

## Files
| file | md5 | content |
|---|---|---|
| `constructor_A.md` | 5cb44cf099bf4fef8a1ac3d64cfcc138 (91471e32b6acddfadcff3301fc7eecf7 at the time of both checks; errata appended, nothing else changed) | Theorems 1–3: the pressure p, the limit at t = κr, the linear part |
| `constructor_A2.md` | cab6ffb83d6a4b0901726359442f5d3f (audited version d74508a78272b2a3b9c5a40b30df5184; two notes appended by the author) | Theorem 4, Corollary 5: p is bounded up to −2/π; when κ_c is finite |
| `constructor_A3.md` | 282f115feb0f6f553871309c31a2f2d0 (audited version e11f1dbbe5c6346cc94d49d8d38795a8; notes of the author and errata appended) | Lemma 18 (two inequalities), short proof of the upper bound, Theorem 6 (all bounded h), Theorem 7 (explicit part of p), Corollaries 8, 9 (one formula for all t) |
| `constructor_A4.md` | 9fb326fdb57bf2498f5666fcd9e4cf17 (audited version d9232c8b0bbfb2260ee14b9376dbb5a8; errata appended, nothing else changed) | Theorems 10, 12, Corollaries 11, 13: sharp criterion for κ_c < ∞, p ∈ C^{1,1} locally on (−2/π,0) |
| `NOTE_completeness.md` | 724396a9f538b3e15c0e3dac60f4b24c | table of all regimes; what is not covered |
| `audit_hostile_A.md` | 6d38a711930f8fd6dd2b25905fb16be6 | hostile audit of A and A2; accepted text for the sheet |
| `audit_hostile_A3.md` | 137f2e0b7b5e22b592fc569c6ce577af | hostile audit of A3 |
| `audit_hostile_A4.md` | fa5e098c2ca1532cd6e80651c7359b9b | hostile audit of A4 and of the note |
| `blind_statements_A.md`, `blind_statements_B.md`, `blind_statements_C.md` | e32d750f1f4e257ad8708544da53fba8, dde23dbc4ed4f8378ae3f16574b09dbe, 94c5cbe41f149c57017b00a748d0ec4e | statements for the blind reader (A, A2, A3) |
| `blind_statements_D.md` | d49d31b4e5d5ee47abc7c998e25f87d5 | statements for the blind reader (A4) |
| `blind_reconstruction_A.md` | c7f7e8f8c09d05c36280c259aabcb832 (final version of 04:25 PT, statements A, B, C, D; the version of 03:43 PT with A, B, C had 0fa664a9a43effe6d1d79a11ec79def7) | blind reconstruction, level 1 |
| `code_A/`, `code_audit_A/`, `code_blind_A/` | | numerical checks (evidence only) |

## Checks
- **Hostile audit A** (22 December, 02:05–03:25 PT). Theorems 1–4, Corollary 5 VALID; Theorems 6, 7, Corollaries 8, 9 with their lemmas VALID; Theorems 10, 12, Corollaries 11, 13 VALID; `NOTE_completeness.md` right up to one word. No error in a proof. The short proof of the upper bound (`constructor_A3.md`, Section 5.2) was checked separately: it is right and not circular, and it is the one described on the sheet.
- **Blind reconstruction A** (level 1, statements only; 02:47–03:43 PT). Theorems 1–4, 6, 7 and Corollaries 5, 8, 9 VALID, no correction. Complete own proofs; for Corollary 9 the four quoted results of the project are used as given.
- **Blind reconstruction A, statements D** (level 1; the sheet with the statements was read at 03:44 PT, final version 04:25 PT). Theorems 10, 12 and Corollaries 11, 13 VALID, no correction, complete own proofs. The hostile audit of A4 was finished at 03:25 PT. The md5 of the audited text and of the text present at the time of recording are the same.
- **Comparison of the statements** (word by word): the statements in the files `blind_statements_A.md`, `_B.md`, `_C.md` are those of the constructor files. The sheet states the large deviation principle on ℝ with one rate function for both signs; this is the remark at the end of Section 10 of `constructor_A.md` and follows from Theorem 2 for h and −h.
- **Third reading** by the recorder (author of the audit; the audit reports were finished before the reconstruction was opened): read line by line, no gap.
- **The two sets of proofs.** *The same idea:* the FKG inequality for the mixing variables, the comparison of covariances for opposite signs, the order of the levels in the upper bound, polar coordinates for the explicit part of p, the subsequence argument for Corollary 9. *Different:* (1) the reconstruction proves a general localization theorem: r^{−2} log E exp(∫s(z/r)Ū dA) → ∫p(s)dA for all s with ess inf s > −2/π and s_+ ∈ L log L; (2) the lower bound for the probabilities comes from tilted laws, with Lyapunov's convexity theorem at the points where p is not differentiable and an explicit region of small |F| for the linear part, in place of the constructor's regularized functionals and an independent copy of F; (3) for positive exponents superadditivity is proved by a subharmonic interpolation, so p is a supremum for s > 0 as well; (4) the bound for p near −2/π comes from the joint density of the zeros of the Taylor polynomials, in place of a lattice argument, and is explicit: p(s) ≤ p_G(s)+(|s|/2)(log 2π−1−γ) for −2/π ≤ s < 0, hence 1/π ≤ p(−2/π) ≤ (log 2π−γ)/π = 0.401…
- The bound in (4) is on the sheet. It has the proof of the reconstruction (Section 3) and the third reading. The sheet describes this proof in step (2) of the main steps, because it is shorter than Section 3 of `constructor_A2.md`.

- **A4, third reading** (second recorder, 04:33–04:40 PT; not involved in the target before): `constructor_A4.md`, Sections 2–6, and the whole of Sections 7 and 8 of the reconstruction read line by line, no gap. For Section 7 of `constructor_A4.md` (Theorem 12) the audit was relied on, because the reconstruction has an independent proof.
- **A4, the two sets of proofs.** *Theorem 10:* the constructor compares averages of log|F̂| at two scales by a variance inequality (Hörmander's theorem for functions invariant under e^{iφ}). The reconstruction uses the zeros of the Taylor polynomials at s = −2/π, a determinantal process, as a trial measure; it gets p(s) ≥ (log 2π−γ)/π−Cτ(1+log(1/τ)), τ = 1+πs/2, and then Theorem 10 by convexity. *Theorem 12:* both use the variance inequality; the constructor bounds the right side with averages over circles that avoid small values of |F|, the reconstruction with an integration by parts and a bound for the density of F̂(z) at 0. *Corollaries 11 and 13:* the same proofs.
- **Exact value (5):** p(−2/π) = (log 2π−γ)/π = 0.40128…, from the reconstruction (Section 7, Proposition 3); so the bound in (4) is sharp at the end point. It is on the sheet. It has the proof of the reconstruction and the third reading, with a numerical check of the partition function and of the two means in Lemma 5 there (N ≤ 400).

## Fixes (all listed as errata at the end of the constructor files, and applied on the sheet)
- F1: one-signed h with t/r³ → ‖h‖_{L¹}/π is an exception. F2: p is finite exactly for s ≥ −2/π, the end point included. F3: "one well carries the excess" is an interpretation. F4: the asymptotics of p at 0 need one more step. F5: credits to Donsker–Varadhan, Bryc–Dembo, Bercu–Gamboa–Rouault.
- G1: zero weights in Lemma 18(b). G2: for h ∈ C²_0 the positive part of the upper bound needs only Proposition 7(b) and (6.2). G3: a complete argument for the end point when {h ≠ 0} is a regular Jordan domain.
- H1–H4 (`constructor_A4.md`): four small remarks of `audit_hostile_A4.md`; errata at the end of `constructor_A4.md`.

## Known / new
- *Known:* large deviations of additive functionals of stationary Gaussian processes (Donsker–Varadhan 1985), rate functions with a linear part for quadratic functionals (Bryc–Dembo 1997; Bercu–Gamboa–Rouault 1997); the FKG inequality; for finite Gaussian vectors the inequality for negative exponents (Wei 2014) and, for real vectors, the opposite inequality for mixed signs (Lan–Ouimet–Sun, arXiv:2505.09976); the splitting of F by the white noise (Tsirelson 2008, 2019).
- *From earlier work of the project:* order r², slope 4/A_±, threshold (`gef-deviations`); t ≪ r and κ → 0 (N077); t = cr³ (`gef-linear-statistics-2`); r ≪ t ≪ r³ and t ≫ r³ (`gef-deviations`).
- *New as far as we can tell:* the existence and the value of the limit at t = κr; the domain of p and its explicit part; the linear part and the conditions for it; the increasing differences in Lemma 18(a); the criterion for bounded h; the uniform formula for all t; the exact condition for a linear part, the value p(−2/π), the order of p′ near −2/π and the regularity of p on (−2/π,0).
- *Known, for A4:* the way from Hörmander's theorem to a variance inequality for functions invariant under e^{iφ} (Berndtsson, Math. Ann. 312 (1998); Cordero-Erausquin, Math. Z. 249 (2005)); for s > 0 the supermultiplicativity of the exponential moments is a case of the inequality of Barthe and Cordero-Erausquin (Ann. Inst. H. Poincaré Probab. Stat. 61 (2025)).

## Open
A closed formula or numerical values for p; differentiability of p for s > 0; the constant in p′(s) ~ c log(1+πs/2) as s ↓ −2/π (only the order is known; c ≥ ½ if the limit exists); the behaviour of the zeros conditioned on the deviation; asymptotics of the probabilities themselves; for ±h ≤ 0 the case t/r³ → ‖h‖_{L¹}/π when the set {h ≠ 0} is irregular.

## Outdated sentences elsewhere (not changed; for the next versions)
- `paper/gef-deviations/main.tex` (version 2.3): line 1034 ("Problem … remains open") and the problem "The rate function at speed r²", lines 1036–1042. Also possible there: the interpolation theorem is not needed any more for the constant 4/A_±, because E e^{θr²n̄} ≤ e^{C_θr²} for 0 < θ < 4/A_+ follows from `constructor_A3.md`, Section 5.2, and `constructor_A2.md`, Theorem 4(a).
- `paper/tsirelson-moderate/main.tex`: line 152 ("Problem 7.1 of [Iva26] (the rate function for fixed κ) remains open") and the question "The rate function at speed r²" in the section on open questions.
- `targets/gef-deviations/AUDIT.md`, `targets/gef-linear-statistics-2/AUDIT.md`: the lists of open points give the state of their dates.
