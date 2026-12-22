# REVISIONS — paper/nazarov-q9

This file answers the two paper audits of `main.tex`, both PASS WITH MINOR REVISIONS:
- `AUDIT_paper_1.md`: two cosmetic items;
- `AUDIT_paper_2.md`: R1 and optional O1–O5.

All requested items and all optional items O1–O5 are applied. No proof and no constant of a stated result changed, except the intermediate decimals of one step (O2).

| version | `main.tex` md5 | lines | `main.pdf` md5 | pages |
|---|---|---|---|---|
| audited (commits 8096516 to 370cc33) | `21ca60d21fc49f892add1dbe3eeb5427` | 740 | `48748d40b80ee4a9a164e329bd7a8694` | 19 |
| revised | `5340fcebc5a77008be3348b6044c13bc` | 749 | `93e2e278314b8f10c37bba979933fc46` | 19 |

"Old l." refers to the audited `main.tex` and "new l." to the revised one.

## Audit 1

**Required 1 (old l. 643, new l. 652): the toy total for m = 3.**
- Request: the mean is 1.0145, so "1.02" should be "1.01".
- Change: the text now reads "its total gain was on average 1.01, 1.33, 1.66 and 1.99 for m = 3, 4, 5 and 6".
- `code/terminal_toy.py` now prints the total mean with six decimals. The re-run gives 1.014507, 1.331977, 1.655045 and 1.988501 (`code/terminal_toy_out.txt`), so each printed value is a single rounding. All other output fields are unchanged.

**Required 2 (old l. 123, new l. 128): the scales W_k.**
- Request: "W_k ≈ 8^k" hides a factor 2(3k+1).
- Change: "stages with geometric durations at scales W_k = (3k+1)2^{3k+1}".
- Check: Section 6 (new l. 462) defines r_k = 3k+1 and W_k = r_k 2^{r_k}, which equals (3k+1)2^{3k+1} = 2(3k+1)8^k.

**Optional: slack at old l. 616.** Applied in the form proposed by audit 2; see O2.

**Optional: code docstrings.**
- `cascade_mc.py` and `block_mc.py` no longer refer to internal working files; they refer to equation (2.1) and Sections 4 and 9 of the paper. The formula in `cascade_mc.py` is fixed (O5).
- `verify_constants.py` stays byte-identical to the verified copy. Its labels are translated in `code/README.txt`.
- These are docstring changes only; the outputs are unchanged.

## Audit 2

**R1: the headline results among the main theorems.**
- Request: the abstract's claims (C(K) of order log K, the best constant for [λ, Λλ] of order log log Λ) rest on Theorem 8.1 and Corollary 8.2, which appeared in the introduction only in prose. State them among the main results, shorten old l. 111, and update old l. 130.
- **Theorem C (new ll. 93–104)** now has three parts:
  - (i) For every K ≥ 2, C(K) ≥ 1.9·10⁻⁸ ln K − 10⁻⁵; thus, by Theorem B(i), C(K) is of order log K.
  - (ii) For every Λ ≥ 2, the best constant in Theorem B(ii) is at least 1.56·10⁻⁸ log₂log₂Λ − 5.5·10⁻⁷; thus, by Theorem B(ii), it is of order log log Λ.
  - (iii) The old Theorem C, word for word.
  - The final sentence says that the lower bounds for C(K) in (i) and (iii) are realized by configurations with λ_t = 2^{-t}, 0 ≤ t ≤ K−1.
- **Old l. 111 shortened** to the first two sentences of the new paragraph after Theorem C (new l. 106). They say that (i) and (ii) are proved in Section 8, by choosing the diagonal with hindsight: the configuration with m phases has |{M ≥ 3.75·10⁻⁶ m}| ≥ 1/40 and at most 2^{6m+29} functions. The old paragraph is deleted.
- **Organization (old l. 130, new l. 135):** "Theorem A is proved in Section 4, and Theorem D and part (iii) of Theorem C in Sections 5 and 6. … Section 8 proves parts (i) and (ii) of Theorem C, the lower bounds of order log K and log log Λ."
- **Proofs:**
  - New "Proof of Theorem C(i) and (ii)" in Section 8 (new ll. 647–649).
    - (i) is the last assertion of Theorem 8.1. For log₂K ≥ 245 it comes from the configuration with m phases, which uses λ_t = 2^{-t} with t ≤ T ≤ K−1.
    - (ii) is Corollary 8.2.
  - Relabelled to part (iii), with unchanged content:
    - the Section 5 title (new l. 392), "Consequences: proofs of Theorem D and of part of Theorem C(iii)";
    - "Proof of the last assertion of Theorem C(iii)" (new l. 434);
    - "Proof of Theorem C(iii)" (new l. 534).
- **Cross-references:**
  - §1.4 (new l. 132) now reads "By Theorem C(i) it does not even improve the order of growth" (was Theorem 8.1).
  - Question 10.1 (new l. 685) now reads "By Theorems B and C" (was B and 8.1).

**O1 (old l. 96): the bound 6.1·10⁻⁶ ln ln K − 10⁻⁴.**
- Change: the paragraph after Theorem C (new l. 106) adds "Part (iii) follows directly from the constructions of Sections 4 and 6. Its first bound is weaker than the second wherever it is positive; we keep it as the explicit bound given by the construction of Theorem A (Corollary 5.1)."
- Check: in `verify_constants_extra.py`, the first bound is positive only for ln ln K > 16.39. There the second bound is 0.113 and larger, and the difference has positive slope.

**O2 (old l. 616): slack in Step 2 of Theorem 8.1.**
- Change: the new chain, at new l. 621, is
  - window length > 0.97;
  - Gaussian mass ≥ 0.97 φ(1.8326) ≥ 0.0721 (value 0.072179);
  - P(ℰ_k) ≥ 0.0721 − 0.000802 ≥ 0.0712 (value 0.071298);
  - P(Ω_k) ≥ 0.75·0.0712 = 0.0534.
- Consequential edits: the Step 2 heading (new l. 611) says P(Ω_k) ≥ 0.0534 (was 0.0536). Step 3 (new l. 623) says E ν ≥ 0.0534 m ≥ ρm. §9 (new l. 660) says "against the bound 0.0712 used in the proof" (was 0.07158).
- Step 3 needs only ρ = 0.05, so nothing else changes. `verify_constants_F1.py` checks the new chain, and the old checks for 0.972816 and 0.0723879 are removed.

**O3 (old l. 655, new l. 664): the toy success frequencies in §9.**
- Change: added "(standard errors 0.012, 0.021 and 0.024). The exact probabilities of these three events are 0.015, 0.030 and 0.061 (script block_exact.py)."
- New `code/block_exact.py`, with output `block_exact_out.txt`, works in rational arithmetic. It gives 0.01513, 0.03027 and 0.06065, matching audit 2's values.
- The standard errors are the binomial ones for 2, 7 and 9 successes out of 120.

**O4 (old l. 123).** Same as audit 1, required 2.

**O5 (code).** The usage line of `code/cascade_mc.py` now says w_i = c·sqrt((N−i+1)/2), as in the code and at new l. 666.

## Build and checks

- **Build:** three pdflatex runs gave no warnings, no undefined references or citations, and no overfull or underfull boxes. The pdftotext output has no "??", and every revised passage was read in it. `latexmk -c` was run. The PDF has 19 pages.
- **Checkers re-run**, all ending ALL OK:
  - `verify_constants.py`: 371 checks; output unchanged.
  - `verify_constants_extra.py`: 37 checks (one added, for O1).
  - `verify_constants_F1.py`: 23 checks.
- **Experiments re-run:** `terminal_toy.py` (m = 3–6) and the new `block_exact.py`.
- **Writing rules:** the disclosure sentence is still the last line before the bibliography (new l. 698). No other company names appear.
- No git write command was used.

## Author line (owner's instruction, 2026-12-06)
- The author line (`\author`) and the PDF author metadata now read exactly "Curated by Paata Ivanisvili" (no affiliation, address or e-mail); citations of the project's companion papers use the same form. Earlier mentions of the author in this file describe the state at that time. No mathematics or other text changed.

## Version 1.1 (23:26 PT, 21 December 2026): credit

Reason: `catalog/recheck/paper_credit_updates_B.md`.

1. Section 1.4. Inserted: "A logarithmic lower bound for another maximal operator was found recently by Lai and Liu~\cite[Theorem~1.1]{LL} (unrefereed preprint): the lacunary spherical maximal operator on $\R^d$, $d\ge2$, which averages one function over spheres of the radii $2^k$, is not of weak type $(1,1)$, and for $M$ consecutive radii its weak type constant is at least $c_d\log(2+M)$ with $c_d>0$; we know no implication between their result and ours."
2. Acknowledgments. Old: "This work was done with Grok Bot and Cursor agents." New: "The proofs in this paper were generated using Grok Bot using Grok Build."
3. Version line "Version 1.1, 21 December 2026" on the first page; bibliography as described in `STATUS.md`.

md5: `main.tex` d300a4481eb1e1de9d0b29732da1e764, `main.pdf` b11080b44f10114ac8bf8221eef3f6c2. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.
