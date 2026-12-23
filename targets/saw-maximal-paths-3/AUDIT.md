Curated by Paata Ivanisvili

# AUDIT — target `saw-maximal-paths-3` (N210, catalogue P121-Q1; 22 December 2026, PT)

Every dimension d >= 2, laws whose largest value has probability less than p_c^site(Z^d): exponentially many maximal self-avoiding paths with n sites from 0, except with probability e^{-delta n}. This is the full conjecture for these laws. The other parts: `targets/saw-maximal-paths-2/AUDIT.md` (plane, every finite law), `targets/saw-maximal-paths-4/AUDIT.md` (d >= 3, the largest value percolates), `targets/saw-maximal-paths/AUDIT.md` (earlier results; the equivalence with (Sat)).

## Files

| File | md5 |
|---|---|
| `constructor_A.md` as audited (12:23 PT) | 47b24ea5a558925e629a5688e8b11be0 |
| `constructor_A.md` with the section "Errata after the audit" (14:22 PT); the text before it is the audited one, byte for byte | fff32120800e806dee98fc84d74b1419 |
| `blind_statements_A.md` | 8e7ddb291878d44a0663d962e9c0d5b4 |
| `audit_hostile_A.md` (final version 12:43 PT) | cde683d6ba0639218e0d220f4a5482f6 |
| `blind_reconstruction_A.md` (first complete version 14:01 PT, final version 14:09 PT) | 00e5b7b26d0663738c73b793bcec3599 |

Programs: `code_A/` (constructor), `code_audit_A/` (hostile audit), `code_blind_A/` (blind reader). They are tests. No proof uses a computer.

## Verdict: VERIFIED (both checks complete at 14:09 PT)

| Statement | Hostile audit | Blind reconstruction (level 1) |
|---|---|---|
| S1 = Lemma 3 (staircases between two neighbouring l1-spheres, every d >= 2) | VALID | VALID, own complete proof |
| S2 = Lemma 2 (re-linking of a path in an l1-ball, every d >= 2) | VALID | VALID, own complete proof |
| S3 = Theorem 1: P(N_n <= 2^{delta n}) <= e^{-delta n} for d >= 2, P(max) < p_c^site(Z^d) | VALID, with F1 | VALID, with F1 |
| S4 = Theorem 1': for the same laws every maximal path can be changed in delta n disjoint l1-balls | VALID, with F1 | VALID, with F1 |

- **Level.** Level 1. The blind reader used the statements file, the sheet and his own earlier reports on `saw-maximal-paths-2`; the hints file was not opened. The statements file contains S1, so the division of the proof was known to him, the proofs were not. The statements file permits two sections of the first part of the constructor (concentration, mu < 1, reduction to the mean); he used his own earlier proofs in their place.
- **The two proofs are different.** S1: another explicit flow (a random walk whose steps have probabilities proportional to the coordinates, with a small chance for a detour) in place of weights that decay geometrically. S2: links in every three spheres along disjoint subtrees, in place of contracted columns in two spheres; the prescribed path is inserted at the end with two disjoint paths from Menger's theorem, in place of two rays that are carried along as an additional part. S4: a pattern with many corners that can be flipped and a count over balls in which path costs are typical, in place of full 5 x 5 blocks and double counting.
- **Recorder.** The recorder is the hostile auditor. While recording he read the second proof: S1 and S2 line by line, Section 4 in outline; no objection.

## Fixes

- **F1 (both checks).** T (on the sheet: Theta) is the set of the values that w_0 takes with positive probability; otherwise the hypothesis can be empty. The sheet has this definition.
- **F2.** The list of open cases in Sections 6 and 9 of the constructor was outdated. **F3.** Three inexact phrases in the proposed text for the sheet.
All are in the errata of `constructor_A.md` and in the text of the sheet. No proof changes.

## What is proved

1. Every d >= 2, every finite law with P(w_0 = max) < p_c^site(Z^d): the conjecture, with the exponential count and the exponential probability; every maximal path can be changed in linearly many disjoint l1-balls of a fixed radius. Since p_c^site(Z^d) >= 1/(2d-1), all laws with P(max) < 1/(2d-1) are covered.
2. Deterministic, every d >= 2: re-linking of any path in an l1-ball of large radius M with at most C M^{d-1} log M sites outside the middle cube.
3. The hypothesis (R_d) on cubes (`saw-maximal-paths-2`, Statement C; until now Theorem 3 of the sheet was conditional on it) is not needed any more. For cubes it remains undecided for d >= 3.

## Tests (evidence only)

Hostile audit: 960 random dense self-avoiding paths and 946 abstract patterns re-linked for d = 2, 3, 4; staircases for d = 2 to 5; the path of the gadget for d = 2, 3, 4: no failure; two deliberate errors in the program were found by its checks. Blind reader: 238 re-linking runs for d = 2, 3: correct. In both sets of tests small radii do not suffice, so conditions m >= m_0, M >= M_1 are needed for these constructions.

## Known and new

New as far as we can tell (searches of 22 December 2026 by the constructor, the auditor and, shortly, the blind reader). Known: the directed case (the source of N210); resampling of one box (van den Berg and Kesten 1993); patterns in all geodesics (Jacquet; Andjel and Vares); the pattern theorem for self-avoiding paths without weights (Kesten 1963); Menger's theorem; Talagrand's inequality; exponential decay below p_c.

## Open

- (Settled since 22 December 2026, 16:10 PT.) d >= 3, p_c^site(Z^d) <= P(w_0 = max) < 1: `targets/saw-maximal-paths-4`, Part A3 (above p_c^site(Z^d)) and `targets/saw-maximal-paths-5` (at p_c^site(Z^d)). On the new sheet N210 the results of this target are Theorem 5 and case (A) of Theorem 1.
- The point-to-point version; explicit constants.

## Not recorded on the sheet

Section 9 of `audit_hostile_A.md`: the statement for all paths with weight at least M_n - cn (not checked by a second reader).

Recorded on the sheet N210 as Theorem 3, (a) = S3 and S4, (b) = S2 (14:22 PT, 22 December 2026; status: partial, as before), on top of Theorem 5 (`targets/saw-maximal-paths-4`). `problem.tex` md5 d8d2363103536c2e6098c33e54cd9768.
