Curated by Paata Ivanisvili

# AUDIT — target `large-spaces-3` (N141, N142; third pass; 22 December 2026, PT)

**Problems.** N141 (is largeness of a Banach space X ⊂ L² equivalent to the dual condition (D)?) and N142 (does uniform largeness for all finite subsystems imply largeness?). Source: F. L. Nazarov, *The Bang solution of the coefficient problem*, Algebra i Analiz 9 (1997), no. 2, 272–287.
**Claims.** Theorem 1, Corollaries 2–4, Theorem 5 and Proposition 6 of `constructor_A.md`. Earlier passes: `targets/large-spaces/AUDIT.md`, `targets/large-spaces-2/AUDIT.md`, `targets/coefficient-problem-u/AUDIT.md`.

## Files
| File | md5 | Remark |
|---|---|---|
| `constructor_A.md` | 831fcda418ebd5b29ae3d0df2f845663 (audited version); 749067c3a479561318bb5c4c88b89a27 (now) | the only change is the appended Section 10 "Errata after the audit" |
| `blind_statements_A.md` | 283db502f13c30c75c488fe29c5e68b1 | statements given to the other readers (changed for a few minutes, 04:01–04:05 PT, and restored exactly; see `MAIN_READY.txt`) |
| `ADDENDUM_A.md` | 4d5b9109fb363228d1315ae18b696e49 | Corollary 2′ (constructor, 04:05 PT); not in the statement file; checked by the hostile auditor |
| `audit_hostile_A.md` | 73a547fd046b036a10f635023c19f8aa | hostile audit; Sections 1–9 were saved at 04:10 PT (md5 5a4034af8dca2042820e769b88476640), before the blind reconstruction was opened; Sections 10 and 11 were added afterwards |
| `blind_reconstruction_A.md` | bd332f94b9e63026b43c09d213d8b323 | blind reconstruction, level 1 |
| `code_audit_A/`, `code_blind_A/`, `code_A/` | | numerical tests (evidence only) |

## Verdict: VERIFIED (partial results; N141 and N142 themselves stay open)
- **Hostile audit A** (saved 04:10 PT): Theorem 1, Corollaries 2–4, Theorem 5, Proposition 6 VALID; no gap, no fix in the mathematics. Fixes F1–F4 concern credits and wording.
- **Blind reconstruction A, level 1** (bc-789bf8bf; proofs on file at 03:46 PT, final version 04:25 PT): all claims VALID, no correction of a statement, complete own proofs. Its author read only `blind_statements_A.md` and the common rules; a literature query at 04:14 PT, when the proofs were on file (03:46 PT), also returned titles and key words from an older public copy of this repository (disclosed in its Section 9; no statement, no proof). Theorem 1 is proved in a different and simpler way, with the sum Σ(Kα_j − |z_j+F_j|)₊², K = 4/c², in place of the potential of `constructor_A.md`; this gives a better exponent. Theorem 5 is proved by the same method (Bang) with the constant 2.4/(kβ²); Proposition 6 with another example.
- **Reading by the recorder** (04:11–04:15 PT; the recorder is the author of the hostile audit): the proofs of the blind reconstruction were checked line by line. No objection.

## Where the statements on the sheets are proved
| Sheet | Statement | First proof (`constructor_A.md`) | Blind reconstruction A | Remark |
|---|---|---|---|---|
| N141, Theorem | (D) ⟹ solvable for Σa_j²(ln(e/a_j))^γ ≤ 1, with shifts | Theorem 1, γ = 2 ln(2+16/c²)/ln(3/2) | Sections 1–3, γ = 2 ln(4/c²)/ln(3/2); Remark 3.3: every γ > 2+4 log₂(1/c) | the full range of exponents rests on Remark 3.3 and on one check of it (`audit_hostile_A.md`, Section 10) |
| N141, (a) | L(K) ≤ C(ln(em))^{γ/2} | Corollary 3 | Section 4.2 | |
| N141, (b) | Σa_j²(ln(ej))^γ < ∞; ℓ^p, p < 2 | `ADDENDUM_A.md`; Corollary 2 | Section 4.1 | Corollary 2′ has one check |
| N141, (c) | outside a set of mass s: 9c⁻³s^{−1/2}, and C(ln(e/s))^{γ/2} | – | Lemma 3 with F = 0; inequality (i)_s in Proposition 3.1 | statement by the hostile auditor (`audit_hostile_A.md`, Sections 7 and 10), who proved the second bound also from Proposition C of the constructor |
| N141, "Related question" | cotype 2 up to a power of the logarithm | Corollary 4 | Section 4.3 | |
| N142, Theorem | finite largeness | Corollary 2 | Section 4.1 | |
| N142, (viii) | operators from duals of PL-convex spaces | Theorem 5 | Section 5 | |
| N142, (ix) | Bessel's inequality is needed | Proposition 6 | Section 6 (another example) | the last sentence (also needed in the Theorem): `audit_hostile_A.md`, Section 4 |

The proof of the Theorem on the sheet N141 is the proof of the blind reconstruction with general K > 2/c² and general q < 2, condensed by the recorder. This condensed text has been read by its writer only; it was also run literally as a program (`code_audit_A/t10_sheet_proof.py`).

## Fixes
| Fix | Content | Applied |
|---|---|---|
| F1 | the logarithmic class is Nazarov's (Part 3, Proposition, for U(𝕋), every γ > 2) | errata; sheets |
| F2 | Ball's plank theorem (1991): every Banach space, Σa_j < ∞, with shifts; best earlier bound √m/d(K) | errata; sheets |
| F3 | the scheme of repeated corrections is that of de Leeuw, Kahane and Katznelson | errata; sheet N141 |
| F4 | "up to a power of the logarithm, exponent depending on c" | errata; sheets |
| R1–R3 | (D) for finitely supported b; Bessel's inequality in Theorem 1; ℓ^p, p < 2 | errata; sheets |

## Known, new, open
- **Known:** for X = U(𝕋) the same class of sequences (Nazarov 1997), and by the answer to N139 all of ℓ²; Σa_j < ∞ in every Banach space (Ball 1991); in a space of cotype 2 and for n vectors with biorthogonal functionals of norm 1 the bound C log n (W. B. Johnson, MathOverflow 22587).
- **New as far as we can tell:** the Theorem in this generality, its corollaries, and N142 (viii) as a general statement. Searched on 22 December 2026: arXiv (17 queries), DataCite with Zenodo (14), two servers for preprints (one of them by its complete public index), works citing Lust-Piquard 1997 and Ball 1991, web (6).
- **Improved:** item (vi) of the sheet N141 (outside a set of mass s) for general scalars: 9c⁻³s^{−1/2} in place of C₁c⁻³s⁻²log(2/s).
- **Open:** N141 and N142: square-summable (a_j) with Σa_j²(ln(e/a_j))^γ = ∞ for all γ > 2+4 log₂(1/c); in finite dimension, whether L(K) is bounded in terms of d(K) alone. The method loses a constant factor K > 2/c² in the level at each of about ln ln(1/a_j) stages; this is where the logarithm comes from.

## Remarks of the recorder
1. *Statements in earlier papers that can now be improved* (nothing there is wrong; the papers were not changed): `paper/coefficient-problem-u/main.tex`, line 172 (bound outside a set of mass s), lines 379 and 682 (finite cost: solvable for ℓ^p, p < 2; now for the logarithmic class); `paper/large-spaces/main.tex` (version 1.1), line 499 (list of open questions; still correct).
2. *Sheet N139, "Addition"*: it can be sharpened in the same way (the logarithmic class instead of ℓ^p, p < 2; the dual condition holds there by the sheet N141, item (viii)). Not changed.
3. *By-products of the blind reconstruction* (its Section 10), not claims of this target and not on a sheet: 10.1, (D) is equivalent, up to the constant, to a lower 2-estimate in the mean for the random sums Σ±b_jx_j* in X*; 10.2, in the theorem of de Leeuw, Kahane and Katznelson the condition ∫^∞Δ(A)A⁻¹dA < ∞ can be weakened to ∫^∞Δ(A)(A ln A)⁻¹dA < ∞, also with shifts. Second reading by the hostile auditor: both VALID (`audit_hostile_A.md`, Section 11). The literature was not searched for 10.2.

Recorded on the sheets N141 and N142 (partial) at 04:29 PT, 22 December 2026.
