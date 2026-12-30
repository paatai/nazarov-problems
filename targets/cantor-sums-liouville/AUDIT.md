Curated by Paata Ivanisvili

# AUDIT — target `cantor-sums-liouville` (problems N189 and N190; 29 December 2026, PT)

**Subject.** N190(a) asks whether Leb(C_a + C_b) > 0 whenever d_a + d_b > 1 and log b/log a ∉ ℚ; N189 asks the same for absolute continuity of μ_a ∗ μ_b. After Theorem E of the sheet N190 (all algebraic pairs) only pairs with a transcendental number are open. This target looked for a counterexample by limits of null sums with rational log b/log a. **It found none and decides no case of the two questions.** What remains is a set of facts about pairs with rational log b/log a, and most of it was known.

## Verdict (29 December 2026): all proofs VERIFIED (hostile audit and blind reconstruction), with one corrected statement; the main theorem is NOT NEW

| Claim of the constructor | Hostile audit | Blind reconstruction (level 1) | Known or new |
|---|---|---|---|
| Theorem 1: a = t^p, b = t^q, 2^{-(p+q)} ≤ t^{pq} < 1/(2^{p+q}−1) ⇒ d_a + d_b ≥ 1 and Leb(C_a + C_b) = 0 | VALID | PROVED | **known**: B. Solomyak 1997, Remark 2; the coincidence is folklore |
| Remark 1.1: for transcendental t there is no other coincidence | VALID | PROVED | not found; elementary |
| Lemma 2: N_{n+m} ≤ N_nN_m; N_n < r^{-n} for one n gives measure zero | VALID | PROVED | **known**: S. P. Lalley 1997 |
| Theorem 3: four Pisot pairs with d_a + d_b > 1 and measure zero (N_4 = 2145, N_6 = 71873, N_3 = 832499, N_2 = 12249) | VALID, counts repeated with two own programs | PROVED, counts repeated with three own programs | the four pairs were not found in the literature |
| Lemma 5: PV pairs with rational log-ratio are (θ^{-p}, θ^{-q}), θ PV | VALID | PROVED, shorter | not found; elementary |
| Proposition 4: these null pairs lie locally on finitely many curves b = a^{q/p}; limits have a rational log-ratio | VALID WITH FIXES | PROVED; last assertion FALSE as stated, corrected | not found; elementary |
| Proposition 6: if log b/log a ∉ ℚ, then T(C_a + C_b) meets every interval of fixed length modulo 1 for all large T | VALID, with superfluous hypotheses | PROVED | **consequence of known theorems** (Salem; Senge–Straus; Nguyen 2026) |

Audited file: `constructor_L_final.md`, md5 e950aa8e603741ede1db23e5867e56df. This version is contained unchanged between two marks in the present file `constructor_L_final.md`; a notice was added at the top and an appendix with all corrections at the end.

## Checks

- **Hostile audit** `audit_hostile_L.md` (09:26 PM to 09:38 PM PT; md5 cf1de53c54f1c3904c33a90e6bc69d45): eight issues, none fatal for a proof.
- **Blind reconstruction** `blind_reconstruction_L.md` (09:29 PM to 09:32 PM PT; md5 fd86ae30f6ccdbe3c138c6d9d0986adb), from `blind_statements_L.md` (md5 6f191c878a45a1efc2cf644db2daeedf): own complete proofs of everything; the same correction of Proposition 4. Novelty was not examined there.
- **Integration** (29 December, from 09:40 PM PT): all programs behind the counts were run again and gave the stored outputs; of the search `code_L/scan.py` the cases (2,5) and (3,4) were repeated. **Gap found:** the case (1,2) of the search, in which the first two pairs of Theorem 3 were found, was not in the stored output, and the hostile audit had not noticed this. It was run and stored (`code_L/scan_out_1_2.txt`). No proof depends on the search.
- All checks were made by automated readers. **The integrator is the same reader as the hostile auditor.** So the new text of the sheets has not yet had a third independent reading; a fresh reader should look at it (see INTEGRATION.md, (e)).

## Corrections and where they were carried out

| Issue of the audit | Carried out |
|---|---|
| 1. Theorem 1 is due to Solomyak (1997) | Appendix C1; sheet N190, Section 2, new item "The condition … is needed"; sheet N189, new item |
| 2. Lemma 2 and the method are due to Lalley (1997); further credits | Appendix C2; sheet N190, Proposition F, "Credit and novelty" |
| 3. "nowhere dense in Q" is false for general Q | Appendix C3; Proposition 4 is not on the sheets |
| 4. Proposition 6 follows from known theorems, without d_a + d_b > 1 and Theorem E | Appendix C4 (Proposition 6′); one remark on the sheet N190, Section 3.B, Remark (4) |
| 5. "every known proof …" is false for rational log b/log a | Appendix C5; this sentence was not on the sheets |
| 6 to 8. Small corrections | Appendix C6 |

Two additions of the integrator. (1) For the four pairs dim_H(C_a + C_b) < 1, and not only measure zero (the same covering argument, on the sheet; numerical bounds in Section 4 of the hostile audit). (2) The four pairs are examples: the search finds more null pairs with b = a² outside Solomyak's range, and four of these were confirmed by a second program (`code_audit_L/further_pairs.py`: N_6 = 80945, N_4 = 1953, N_5 = 15559, N_3 = 327). One of them is named on the sheet. The blind reader has not seen these two additions.

## Sources, and what was really read

- **Solomyak 1997.** Theorem 1 and Remark 2 were read in an indexed copy of the text with recognition errors in the formulas. The printed page was not opened: the journal page asks automated readers for a robot check, which we did not try to get around. The article is listed as free to read, so a person can compare Remark 2 in a minute: https://www.sciencedirect.com/science/article/pii/S0019357797833575/pdf. The statement on the sheet is proved there, so only the attribution depends on this. A second source confirms it: M. Pourbarat, arXiv:1306.5880v10, closing remarks of Section 4, describes the same curves with a reference to Solomyak's paper.
- **Read in the full text:** Peres–Shmerkin (arXiv 0705.2628v2), Nazarov–Peres–Shmerkin (arXiv 0905.3850v1), Pourbarat (arXiv 1306.5880v10; v11 and v12 were opened to see that the example is gone), Lalley 1997, Section 1 to Lemma 1; Nguyen (arXiv 2604.18875), Theorems 1.2 and 1.6.
- **Not opened:** Senge–Straus (both papers; cited as in Nazarov–Peres–Shmerkin) and the unpublished manuscript of Keane and Smorodinsky (1990), which may contain examples like the first two pairs of Theorem 3.

## Files

`code_L/` (constructor), `code_audit_L/` (called `n189L_audit_code/` in the audit), `code_blind_L/` (called `n189L_blind_code/` in the reconstruction), `constructor_L.md` (log of the constructor), `INTEGRATION.md`.

## Status

N189 and N190 stay "partial". Nothing in this target supports a change.

## Fresh reader of the new passages on the sheets (29 December 2026, 22:29 PT)

A reader who had not worked on this target checked the new passages of N189 and N190 (`fresh_reader.md`): all statements, constants and the four examples of Proposition F are correct (own exact count), and the sheets claim no more than what is proved. His three changes of wording are on the sheets. The printed page of Solomyak (1997) was not accessible to him; the statement was compared with an indexed copy. Published on 29 December 2026; the label of both problems stays "partial".
