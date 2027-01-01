Curated by Paata Ivanisvili

# AUDIT — target `duality-coefficient-problem-8` (problems N141 and N142; 29 and 30 December 2026, PT)

**Subject.** Nazarov, *The Bang solution of the coefficient problem* (1997/98). N141: is every Banach space X that satisfies the dual condition (D) large? N142 (Part 3, "one of many strange things"): is X large if all finite subsystems can be solved with one bound? For a compact symmetric convex K ⊂ B_2^m let d(K) = inf_b max_{v∈K}Σb_j|v_j| and L(K) = sup_a min{λ: some v ∈ λK has |v_j| ≥ a_j for all j}, a and b unit vectors with positive entries; φ(c) = sup{L(K): d(K) ≥ c}. FD-Q3 asks whether φ(c) < ∞ for all c > 0. "Large" and "(D_c)" are as on the sheets.

## Verdicts

All claims **VERIFIED** (hostile audit and blind reconstruction passed; 30 December 2026, 00:30 PT). Text: `constructor_A.md`; Theorem E: `audit_hostile_A.md`, Section E, and `blind_reconstruction_E.md`.

| Claim | Statement in short | Hostile audit | Blind reconstruction |
|---|---|---|---|
| **Theorem A, Cor. A.1, A.2** (Section 1A) | for each target one passes to a norm-compact W ⊂ X and weights τ_j with almost the same (D); so **N141 ⟺ FD-Q3, and FD-Q3 ⟹ N142** | VALID (23:55 PT, 29 Dec.); for complex scalars with the text of its Issue 1 | PROVED, level 1, with the constants as stated |
| Theorem 1, Remarks 2.1, 2.2, 2.4 | N142 is true if for every target one sign sequence from a countable list serves all finite subsystems; form of a counterexample | VALID (one sentence after the theorem was false, Issue A1) | proved |
| Corollary 2.3 | N141 is true if one fixed choice of signs is good for all b ≥ 0; bound 1/c | VALID | proved |
| Theorem 2, Cor. 3.1, 3.2 | one-sided domination; diagonal weakly compact operators; systems of eigenfunctions | VALID (complex scalars: Issue B1; examples: Issue B2) | proved, also for all δ ∈ (0,1) |
| Proposition 3 | a criterion of KKM type | VALID, known method | proved |
| Proposition 4 (level game) | lower bound (ln m)^{η/3} for corrections that overwrite | VALID **only as a statement about the game**; the conclusions on "the method" were wrong (Issue D1, text F) | proved, as a statement about the game |
| **Theorem E** (by the hostile auditor) | d(K) ≥ 1−ε ⟹ L(K) ≤ C(ln(em))^{Cε ln(1/ε)} | VALID WITH FIXES (small: one sentence on b with zero entries, one reference; finished 00:02 PT, 30 Dec.) | PROVED, level 1, **in the stronger form L(K) ≤ C(ln(em))^{Cε}** (00:16 PT, 30 Dec.) |

The hostile audit and the blind reconstruction of Sections 1 to 5 refer to the version md5 30902f016010575ff7ee596b4e359d72. The present version (md5 below) has the new Section 1A and other words in Sections 0 and 6; Sections 1, 2, 3, 4, 5 are identical (compared line by line on 29 December 2026, 23:50 PT). Section 1A has its own two checks.

## Files

| File | md5 | Content |
|---|---|---|
| `constructor_A.md` | 44068e8b112fd12c7483a00052645b8f | all claims except Theorem E |
| `audit_hostile_A.md` | 042b0470735b576ba5428422efd953a4 | hostile audit of Sections 1 to 5 (file n142_A8_audit_hostile.md of the exchange); Theorem E in Section E, texts F and G |
| `blind_reconstruction_A.md` | 300876dd8c3696b0ba8d25bb44f3626b | blind reconstruction of Sections 1 to 5 (file n142_A8_blind_reconstruction.md) |
| `audit_hostile_main.md` | 9ab6c847a67933670703598a63bbd59f | hostile audit of Section 1A (file n141_A8main_audit_hostile.md) |
| `blind_reconstruction_main.md` | 4eba3104ddeb2dd6d0b7af702d355a93 | blind reconstruction of Section 1A (file n141_A8main_blind_reconstruction.md) |
| `audit_hostile_E.md` | 733b32366db4bd8b9310b2ae8b71776e | hostile audit of Theorem E (file n141_E_audit_hostile.md) |
| `blind_reconstruction_E.md` | 1ed4a43b618116506ade5e5fe7475f43 | blind reconstruction of Theorem E (file n141_E_blind_reconstruction.md) |
| `second_reading_E.md` | (see `git log`) | hostile reading of the two new proofs of Theorem E by the integrator; program in `second_reading_code/` |

Programs of the audits (numerical tests, evidence only): `audit_code/`, `audit_code_main/`, `audit_code_E/`. Statements given to the blind readers: `blind_statements_A.md`, `blind_statements_main.md`, `blind_statement_E.md`.

## Corrections of the audits and where they were carried out

`constructor_A.md` was not changed after the audits. The corrections are built into the sheets and into the papers named below.

| Issue | Content | Carried out |
|---|---|---|
| A1 | the sentence after Theorem 1 must say: for every target one and the same sequence from the list serves all finite subsystems | N142, item (xiii) |
| A2 | cosmetic (k ≥ 3 in Remark 2.4; "exactly" in Remark 2.2) | N142, item (xiii); paper |
| B1 | complex scalars in Theorem 2 and its corollaries | N142, item (xiv)(c); paper |
| B2 | X = C(T) is known for all Bessel systems; the test cases C_Λ ⊂ C(𝕋) with mixed frequencies are not covered | N142, item (xiv)(b) and "Open"; paper |
| B3 | cosmetic (closed manifold, normalized volume; Remark 3.3) | N142, item (xiv)(b) |
| D1, F | Proposition 4 is about corrections that overwrite; no conclusion on other corrections | not on the sheets; paper |
| G | credits: Lifshits (1970), Jameson (1972), Robinson, Ursescu; de Leeuw–Katznelson–Kahane, Heiman (1983), Lust-Piquard | N142, "Items (i)–(xiv)"; N141, "Credits" |
| Issue 1 of the audit of Section 1A | complex scalars: φ for real bodies is enough, with c replaced by 2c/π | N141, Reduction Theorem and its proof |
| Issues 2 to 6 of the same audit | wording (sup and max; \|a\| < 1; monotone φ and the two forms of FD-Q3; finite systems; (D) and (D_c)) | N141, Reduction Theorem and its proof; paper |
| Issue 1 of the audit of Theorem E | corrections with b_j = 0 are allowed by approximation, since K is compact | paper, Section 5, first paragraph |
| Issue 2 of the same audit | comparison with Theorem 8 of `paper/coefficient-problem-banach` | N141, item (xix); paper |
| Section 7 of the same audit | credit: the scheme and the functional D_T are those of `paper/coefficient-problem-banach`; random walks that are frozen at the boundary are known in discrepancy theory (Bansal 2010; Lovett–Meka) | N141, "Credits"; paper |

## Theorem E: who proved and who checked what

| Statement | Proofs | Checks |
|---|---|---|
| (E0) d(K) ≥ 1−ε ⟹ L(K) ≤ C(ln(em))^{Cε ln(1/ε)} | first hostile auditor of this target (`audit_hostile_A.md`, Section E) | hostile audit VALID WITH FIXES (`audit_hostile_E.md`); blind reconstruction PROVED (`blind_reconstruction_E.md`, level 1) |
| (E1) d(K) ≥ 1−ε ⟹ L(K) ≤ C(ln(em))^{Cε}; real scalars, finite dimension | **two, found independently of each other:** the blind reader (`blind_reconstruction_E.md`) and the hostile auditor (`audit_hostile_E.md`, Section 4) | **both proofs were read line by line, with the aim to break them, by the integrator** (00:19 to 00:26 PT, 30 December 2026; `second_reading_E.md`): complete, no gap. The integrator is the author of the first proof of (E0) and wrote neither of the two texts |
| (E2) Theorem E⁺: L(K) ≤ (1+Cε^{1/4})(ln(em))^{Cε}, real and complex; and the Theorem of the sheet N141 with γ = Cε for every Banach space with (D) and the constant 1−ε, also for infinite systems and with shifts z_j | hostile auditor (`audit_hostile_E.md`, Section 4) | read line by line by the integrator, no gap; **no blind reconstruction** |

On the sheet N141 item (xix) states (E1), and (E2) with this description of the checks. The paper `coefficient-problem-reduction` contains (E1) with the proof of the blind reader (Theorem 8, Section 5), which is the shortest one (about one page); (E2) is not in the paper.

## Results in the reports that have been read by one person only

- Text F, item 3 of `audit_hostile_A.md`: a lower bound c(η)(ln m)^{η/6} for corrections with b_j = 0 or b_j ≥ |w_j| (Remark 6.1(a) of the paper; marked in its STATUS.md).
- `audit_hostile_E.md`, Section 5 (a patch of the proof of (E0) that gives the exponent Cε): not used.
- Blind reconstruction of Sections 1 to 5: Theorem 2 for all δ ∈ (0,1), and shorter proofs of Corollaries 2.3 and 3.1; used in the paper, read by the integrator.

*(Added on 31 December 2026: both auditors of `paper/coefficient-problem-reduction` derived every proof in the paper again. So the first and the third item have two more readers. Remark 6.1(a) is true; one step of its argument was missing and is in version 1.1, which is final since 30 December 2026, 01:28 PT.)*

## Known and new

*Known:* that a finitely large space satisfies (D), and that a counterexample to FD-Q3 gives one to N141 (item (i) of the sheet N141); sets closed under convergent convex series (Lifshits, Jameson, Robinson, Ursescu); Fort's theorem; the KKM theorem; for characters the multiplier argument of de Leeuw, Katznelson and Kahane; C(T) for all Bessel systems (Nazarov); C(G) on compact groups for matrix coefficients (Heiman). *New as far as we can tell:* Theorem A with its corollaries; Baire's theorem for the signs (Theorem 1); the one-sided criterion and its corollaries for general X; Proposition 4 as a game; Theorem E. The searches were short and are not a proof of novelty.

## Status of N141 and N142

Both stay **partial**. Theorem A reduces N141 to the finite-dimensional question FD-Q3, which is open; it does not answer N141 or N142. On the sheets: N141, Reduction Theorem, items (xvii)(b) and (xix); N142, Reduction, items (xiii) and (xiv). Paper: `paper/coefficient-problem-reduction` (final, version 1.1). All checks were made by automated readers.
