Curated by Paata Ivanisvili

# AUDIT: centroid, circumcentre and diameter; the component orthogonal to the contact points (N121)

Problem N121 (`P139-Q3`), entry "c(K), o, diam K" of the table, dimensions d ≥ 4. Sheet: Theorem K. Paper: `paper/centres-circumcentre-high-dimensions` (final, version 1.0), Theorem 5 and Remark 6.1 (Part 1). Integrated 30 December 2026, 08:06 PT.

**The entry stays open for d ≥ 4.** What is proved is the sharp constant h*_d for the component of g−o that is orthogonal to contact points with o in their hull, and with it the lower bound Δ_d ≥ h*_d for Δ_d = sup |g−o|/diam K.

## Verdicts

| Claim (numbers of `constructor_A.md`) | Hostile audit | Blind reconstruction |
|---|---|---|
| Theorem 1: ⟨g−o,v⟩ ≤ h*_d diam K for every unit vector v orthogonal to contact points with o in their hull | VALID | PROVED, level 1 |
| Theorem 2: the constant is optimal; Δ_d ≥ h*_d | VALID | PROVED, level 1 |
| Corollary 3 (a): h_{1,d} = c_d/2 | VALID; also an elementary proof that quotes nothing (Section 4 of the report) | PROVED, with the quoted theorem on c_d |
| Corollary 3 (b), (c): bounds for h_{m,d} | VALID | PROVED |
| Corollary 4: explicit bodies | VALID | PROVED |
| Lemma 5 (identity and inequality in the tilted case) | VALID; a sentence after it is corrected (F3) | not asked |
| Part 2, Theorem 6: h*_d ≤ Δ_d ≤ 1.05 h*_d for every d ≥ 4 (by hand for d ≥ 49, with certificates in exact arithmetic for 4 ≤ d ≤ 48) | VALID (`../centres-all-dimensions/audit_hostile_T10_DO2.md`, part (B); all 190 certificates verified again with an own program in exact rational arithmetic) | PROVED, level 1, with 231 own certificates in exact rational arithmetic (`../centres-all-dimensions/blind_reconstruction_T10_DO2.md`) |
| Part 2, Theorem 7 (principle of certificates), Lemmas 8 and 9 | VALID | Lemma 8 PROVED, level 1 (Statement D1); certificates of a similar kind |
| Part 2, Theorem 12: d = 4, (diam K)² ≤ 2.8 R²: \|g−o\| < (c_4/2) diam K | VALID | PROVED, level 1 (own exact certificates) |
| Part 3, Theorem 13: d = 4; there is ε_0 > 0 with \|g−o\| < (c_4/2) diam K if diam K ≥ (2−ε_0)R | VALID (`audit_hostile_part3.md`) | PROVED, level 1 (`blind_reconstruction_part3.md`, 30 December 2026, 11:40 PT); another proof, with two certificates in exact arithmetic and a numerical verification of explicit inequalities with stated margins |
| Part 3, Corollary 14; Lemmas 15 to 18 (stability of \|g−o\| < c_4 R; half-planes through a chord) | VALID | stability and Corollary 14 PROVED, level 1 (Statements 1 and 3 there); the other lemmas are not used in his proof |
| Part 4, Theorem 19: d = 4; if o is in the convex hull of at most three contact points, then \|g−o\| < (c_4/2) diam K; computer-assisted (285 cells, 31 032 certificates), by hand for contact triangles with an angle < 0.02 | VALID (`audit_hostile_part4.md`; all certificates verified in exact arithmetic with an own program) | not finished (state of 14:19 PT): "in work"; proved for nearly degenerate contact triangles (Section 6 there); for the other triangles the covering is described (Sections 3.6 and 3.7), its result is not there yet |
| Part 4, Lemma 20 (reduction to the half ball of ℝ³), Lemma 23 (chord below the centre), Lemma 27 (grouping of contact points), Lemma 28 (affine map, from five contact points to four points of the ball) | VALID | PROVED, level 1 (`blind_reconstruction_part4.md`, Statements 2 to 5); Lemma 23 with weaker assumptions |
| Part 4, Lemmas 21, 22, 24, 25, Proposition 26 (steps of the proof of Theorem 19) | VALID | not asked |
| Conjecture Δ_d = h*_d | not proved for any d ≥ 4; its second half (the value of m) is contradicted by numbers (F2) | not claimed |

No computer is used in the proofs of Part 1. In Part 2 the case 4 ≤ d ≤ 48 and Theorem 12 need the certificates; Part 3 uses the theorem |g−o| < c_4 R, whose proof has a rigorous computation. Part 4 uses this theorem and has a rigorous computation of its own. All numbers for h_{m,d} with m ≥ 2 in Part 1 are floating point values.

## Files

| File | md5 | Content |
|---|---|---|
| `constructor_A.md` | b80cf7a92a68a500dd57653ad87c1edf | the audited text (07:10 PT) |
| `ERRATA.md` | 42fc5d0436fef294b051944a70451baf | corrections to Part 1 (F1 to F4, K1 to K3) and to Parts 2, 3 and 4 |
| `blind_statements_A.md` | 87b31bbffc19d7b79a826ac255c6590a | input of the blind reader (no hint) |
| `audit_hostile_A.md` | 2b546b25d435134034c8fa20eaf67681 | hostile audit; programs in `code_audit/` |
| `blind_reconstruction_A.md` | b7be420b15f7258ef66fa59810fad829 | blind reconstruction; program in `code_blind/` |
| `constructor_A_part2.md` | 6ea4825b57cfd6f50a3ada8a0e6efc17 | Part 2, the audited text (08:19 PT) |
| `../centres-all-dimensions/audit_hostile_T10_DO2.md` | 86a3d9197df25e7ce45739d6e41f5149 | hostile audit of Part 2 (part (B) of a joint report); own verifier of the certificates in `../centres-all-dimensions/code_audit_T10_DO2/` |
| `../centres-all-dimensions/blind_reconstruction_T10_DO2.md` | 20f54bf11a4cdda39ba0f4451fe17f61 | blind reconstruction of Part 2 (joint report); its input is `../centres-all-dimensions/blind_statements_T10_DO2.md` |
| `certificates/cert_105.jsonl.xz` | da418b1d50a9f5951befacaf52977b06 | 186 certificates for Theorem 6, 4 ≤ d ≤ 48 (9.7 MB) |
| `certificates/cert_d4_small_diameter.jsonl.xz` | cbf8c1fdc0292fb9d47fdfd652e89fa6 | 4 certificates for Theorem 12 |
| `constructor_A_part3.md` | 73a9fb1945dfcd4520b16bb270935b67 | Part 3, the audited text (08:51 PT) |
| `audit_hostile_part3.md` | acc50afae2b7f57a387c011cca524249 | hostile audit of Part 3; it also has a stronger form (Theorem 13′); programs in `code_audit_part3/` |
| `blind_statements_part3.md` | 9e65cff46bf576186411022b93b98028 | input of the blind reader for Part 3 (no hint) |
| `blind_reconstruction_part3.md` | de452125ff72801f171fdd2a856afd12 | blind reconstruction of Part 3; programs and the two certificates (`do3*`, `verify_do3.py`) in `../centres-all-dimensions/code_blind_T10_DO2/` |
| `constructor_A_part4.md` | d01980fad22d52100f82b507ffebc2ab | Part 4, the audited text (11:07 PT) |
| `audit_hostile_part4.md` | fe566bc2b5176ae3d63b395a64e7552b | hostile audit of Part 4; own exact verifier and tests in `code_audit_part4/` |
| `blind_statements_part4.md` | cb5203254c2fb1fb5d4db1eaf8ab721b | input of the blind reader for Part 4 |
| `blind_reconstruction_part4.md` | 862e66ee75b0899784b5cf8532c19ffa | blind reconstruction of Part 4 (not finished: Statement 1 is "in work"); programs in `code_blind_part4/` |
| `certificates/cells_part4.txt` | b7d621cc0c01322e7098c4ee6b4ad683 | the 285 cells of Proposition 26; the Gram matrices (about 270 MB) are not stored, `code/store3.cpp` makes them again |
| `code/` | | programs of the constructor that are named in the text (numerical experiments, no proof) |

## What the integrator checked

- Theorem 1 and Theorem 2 were derived again for the paper, and so were the bounds in Corollary 3. The elementary proof of h_{1,d} = c_d/2 in the audit report was read line by line. Version 1.0 of the paper has a shorter proof, which both paper auditors found independently.
- The lower bounds of Theorem B(c) of the sheet follow from Δ_d ≥ h*_d: m = 1 and m = 2 directly; for (d−1)/(√2(d+3)) take m = (d−1)/2 if d is odd and m = d/2 if d is even (then the inequality is 4d³+16d²+12d−16 > 0).
- `check_theorem1.py`, `code_audit/h_values.py` and `code_blind/check.py` were run again or compared with their outputs; the numbers agree with the reports.

## Literature

Short search on 30 December 2026 (Crossref, arXiv, web), made by the integrator. For the distance of the centroid and the circumcentre it shows only the planar papers of Eggleston (1969, diameter), Dutkevich (1976) and Scott (1989) (circumradius). Nothing was found for d ≥ 3 apart from the older results of this project.

## Part 2 (two-sided bounds in every dimension)

- *The entry stays open for d ≥ 4.* Δ_d is now known up to the factor 1.05: h*_d ≤ Δ_d ≤ 1.05 h*_d. For d = 4 a body with |g−o| ≥ (c_4/2) diam K, if there is one, satisfies 2.8 R² < (diam K)² < 4R².
- *What a verification needs:* `cd code; python3 verify_all.py ../certificates/cert_105.jsonl.xz 21/20` and `python3 verify_all.py ../certificates/cert_d4_small_diameter.jsonl.xz small 2/5` (python-flint and numpy; about one minute). The auditor's own verifier uses only exact rational numbers.
- *Runs of the integrator (30 December 2026, one processor):* `verify_all.py` verifies all dimensions 4 ≤ d ≤ 48 (largest remainder bound 1.2·10⁻⁷) and the four certificates for d = 4; the auditor's `own_verifier.py` verifies all 190 certificates exactly, without any shift (about six minutes); the blind reader's `verify_independent.py` verifies his 231 certificates (`../centres-all-dimensions/code_blind_T10_DO2/certificates.npz`, 3.9 MB; ten seconds). In his certificates the matrices of the sums of squares are given as L·Lᵀ with integer L, so that nothing has to be checked for the positivity.

## Part 3 (d = 4, bodies of diameter close to 2R)

- *What is proved:* near diam K = 2R, where the known extremal bodies lie and equality is approached, the quotient |g−o|/diam K stays below c_4/2. So Δ_4 = c_4/2, unless the quotient is larger for a body with 2.8 R² < (diam K)² < (2−ε_0)² R². The number ε_0 is not explicit (compactness).
- *What it uses:* the theorem |g−o| < c_4 R (Theorem B(a) of the sheet; its proof has a rigorous computation, `../centroid-circumcentre/`), and K. Ball's theorem on log-concave functions (Studia Math. 88 (1988)).
- *Stronger form of the auditor (Theorem 13′, Section 6 of his report):* |g−o| ≤ (c_4/2) diam K − (4R² − (diam K)²)/(4R) for diam K ≥ (2−ε_0)R. It has been read only by the auditor and the integrator and is not on the sheet.
- *Run of the integrator (30 December 2026):* the blind reader's `verify_do3.py` verifies his two certificates in exact arithmetic (|g| ≤ 0.689443 and 0.689470, both smaller than c_4 = 0.689641…). They exclude contact points that are far from an antipodal pair.
- Both checks are finished. The statement is the second one in Theorem K(e) of the sheet.

## Part 4 (d = 4, at most three contact points)

- *Theorem 19 has passed only the hostile audit.* In the blind reconstruction (state of 14:19 PT) it is "in work": the steps (Statements 2 to 5) and the case of nearly degenerate triangles are proved, the covering of the other triangles is not finished. So the sheet does not have it as a theorem; it only names the proof in the list of open entries.
- *What remains for Δ_4 = c_4/2:* bodies for which o is not in the convex hull of three contact points and for which 2.8 R² < (diam K)² < (2−ε_0)² R².
- *Wording (remark of the blind reader):* Lemma 28 leads from five contact points to four points of the new body in the ball. The images of the contact points lie in the ball, in general **not on the sphere**. So the case of five contact points follows only from a bound that holds for all bodies in the ball with o in the convex hull of four of their points, not from a theorem on four contact points.
- *What a verification needs (from the constructor's file):* in `code/`: `g++ -O3 -march=native -DNDEBUG -I/usr/include/eigen3 -o store3 store3.cpp; ./store3 ../certificates/cells_part4.txt 0 1 | python3 verify3.py > out.txt; python3 cover_check.py out.txt`; for Lemma 24 `lemma24.cpp` and `verify24.py`, for (5.6) `lemma25.py`. The auditor's `own_verify_p4.py` reads the same stream and uses exact rational numbers.
- *Runs of the integrator (30 December 2026, one processor, about 17 minutes):* `store3.cpp` made all certificates again (280 MB); `verify3.py`, `cover_check.py`, `verify24.py` and `lemma25.py` accept them (285 cells, 31 032 certificates, covering verified, 19 directions, 4800 boxes); the auditor's `own_verify_p4.py` verifies the same certificates in exact arithmetic (285 of 285 cells, no matrix fails, 47 448 cones by certificates and 4505 by Lemma 23). `own_hand_p4.py` ends with the words "SOMETHING FALSE", because it asks for strict inequalities: the two lines concerned (0.075/cos 60° = 0.15 and E_0 = 0.702·10⁻⁴) are equalities, and the text needs only ≤ there.

## What is not claimed

The value of Δ_d for any d ≥ 4; that g−o is orthogonal to the contact points for an extremal body; h*_4 = c_4/2 (numerical only); Δ_4 = c_4/2.

## Recorded

30 December 2026, 08:48 PT. This folder was published in commit 8685fcdce (08:43 PT). Entered: `problems.yaml` (N121, `our_status` and `papers`), `catalog/openness/D_convex.md` (P139-Q3; commit 2ad84ba5f), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`. N121 stays **partial**, literature status PARTIALLY SOLVED; no count changed.

30 December 2026, 12:08 PT. Parts 2 and 3, version 5 of the sheet: published in commit ca58843e7 (12:05 PT). Entered: `problems.yaml` (N121, `our_status`), `catalog/openness/D_convex.md` (P139-Q3), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`. N121 stays **partial**, literature status PARTIALLY SOLVED; no count changed.

30 December 2026, 14:47 PT. Part 4, version 6 of the sheet: published in commit 6ce7610bb (14:38 PT). Entered: `catalog/openness/D_convex.md` (P139-Q3), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`; no change of `problems.yaml`. Theorem 19 has a hostile audit only and does not count as verified. N121 stays **partial**; no count changed.
