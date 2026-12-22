Curated by Paata Ivanisvili

# STATUS: paper/busemann-petty-8

Status: draft 1, before the paper audits

- Title: *The eighth Busemann–Petty problem in dimension three*. Problems N113 (Problem 8) and N112 (Problem 5). 16 pages, 25 references. Version of 22 December 2026, 11:30 PT.
- Target: `targets/volume-product-intersection-body/` (part A: dimension three; part A2: the local theorem in every dimension).
- Compilation: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`; no errors, no warnings, no undefined references, no overfull or underfull boxes; auxiliary files removed. No git command that writes was run.

| File | md5 |
|---|---|
| `main.tex` | a96e3dd03765a8202146db65e6e583cf |
| `main.pdf` | e94e020bbdb4fa7b28e6ff29fda402db (changes with every build) |
| `code/check_table.py`, `.txt` | c74cfb8149a9762e5f41008a7fe2cf29, 484291b2c660c8989b5512197106993f |
| `code/borderline.py`, `.txt` | 9128744e56fd17aa159d3d60d8209c79, 11f48e48f98a039dcf63d00faccabc68 |
| source `constructor_A.md` | audited 37ffcb93feaa3850c086c29df02af498; with errata 900c5e5aeb830b458c80421526cd768c |
| source `constructor_A2.md` | audited 58138fb0e6dc28a7a577471375d93e12; with errata 0333f285cb77f1541d4815f1b154a69d |
| `blind_statements_A.md` | 1e40d4e678b7478e816cb6740b97b0bd |
| `blind_reconstruction_A.md`, `blind_reconstruction_A2.md` | c6ace5172683180e09408dcf7b97c2b2, 3f9abe63f3bee1f96eee847d879ec0c0 |
| `audit_hostile_A.md`, `audit_hostile_A2.md` | a9f6a87d5ae1a6ee2adf7d4a19d95f5a, 0378bdfc1fd51ab191e36fe7c95b9e97 |
| `AUDIT.md` of the target | ed3ebb890454de1045aa677f549aaab4 |

## Waiting additions

**1. Dimension four (READY, for bc-700d7608, who merges).** Everything is in `/tmp/coord/drafts_N113/`; start with `README.md` there.
- *Apply after the fixes of the two paper audits:* `python3 /tmp/coord/drafts_N113/apply_changes.py main.tex main_new.tex n4`, then replace `main.tex` by `main_new.tex` and copy `/tmp/coord/drafts_N113/code/*` to `code/`. The same change as a diff against draft 1 (`main.tex` a96e3dd03765a8202146db65e6e583cf): `/tmp/coord/drafts_N113/n4.diff` (md5 a5fe3e7f45d0792fb4ad331498e6d568, `patch -p1`).
- *Content:* title "in dimensions three and four", abstract, introduction, new Section 4 (`section_n4.tex`, 3 pages), `code/dimension_four.py`, `.json` (certificates), `.txt`. The credit for Proposition 2.1 (affine isoperimetric inequality) is in Section 1.2 and Remark 2.2.
- *Checks of the result:* `targets/busemann-petty-8-small-n/constructor_A.md` (f05faaf7c57d12653b9513a79c62e834): hostile audit VALID in all parts, with an own verifier (its fixes F1–F5 are met by the text, see `README.md`); blind reconstruction (level 1) VALID, with another proof and own certificates.
- *Tested:* on draft 1 and on draft 1 with the fixes of both paper audits: no conflict, no warnings, 19 or 20 pages.
- **Still to be done:** bc-76248b8a or bc-700d7608 reads the new section line by line; so far only the writer has read this text. The points to look at are listed in `README.md`.

**2. One sentence on n ≥ n₀ with the companion paper (NOT YET).** Part `n0` of the same program. It waits for the checks of `targets/volume-product-global` and for the title of the companion paper.

**3. Optional proposition of paper audit 2** (`code_audit2/optional_critlocal.diff`: the criterion of Proposition 2.4 holds near the ball in every dimension). Second reader: the writer, 12:07 PT. Every step was derived again: the position, the expansion, the cancellation of the terms with log 𝔼a, the coefficients (0 for k = 2, at least ν_k/2 for k ≥ 4), the use of Lemmas 2.6(c), 4.2(a) and 4.6. **Correct and complete**; own tests for n = 3, 4, 6 agree with the second-order term. The writer recommends to include it. It fits together with the part on n = 4 (tested; it is then Proposition 5.10).

## Statements, sources and checks

"Audit" is the hostile audit, "blind" the blind reconstruction (level 1). R is the blind report of part A, R2 the one of part A2.

| paper | source of the proof | audit | blind |
|---|---|---|---|
| Theorem 1 (Problem 8 in R³) | Theorem 2 and Section 2 | VALID | VALID |
| Theorem 2 (inequality in isotropic position) | R, Section 3, with the rounder constants of the sheet N113 | VALID (longer proof of `constructor_A.md`) | VALID (this proof) |
| Theorem 3 (local theorem, c > (3/(n+1))², and no c < (3/(n+1))²) | `constructor_A2.md`, Section 6, shortened, see "Deviations", 2 | VALID | VALID (other proof) |
| Corollaries 4 and 5 | `constructor_A2.md`, Section 8; R2, Section 9 | VALID | VALID |
| Proposition 4.9 (c = (3/(n+1))² is excluded) | own example, see "Deviations", 3 | exact computation for 3 ≤ n ≤ 40 | exact computation for all n |
| Proposition 2.1, first statement; Remark 2.2 | `constructor_A.md`, Proposition 1; credit as demanded in fix 1 of audit A | VALID | VALID |
| Proposition 2.1, second statement (C₁ < C₂) | R, Section 6 (n = 3); the same four lines for all n | not a statement there | proved there |
| Lemma 2.3, Proposition 2.4 | R; [ANRY21] | VALID | VALID |
| Lemma 2.6 | R, Section 3 (n = 3); `constructor_A2.md` and R2 for (c); here for all n | VALID for n = 3 | VALID for n = 3 |
| Lemmas 3.1–3.5 | R, Section 3 | see Theorem 2 | VALID |
| Remark 3.6 (approximate solutions) | R, Section 6 | **no verdict** | proved there |
| Remark 3.7 (long cylinders) | R, remarks in Section 6; computed again here | another example (a flat box) | proved there |
| Lemma 4.1 | R2, Lemma 1; `constructor_A2.md`, (4.2), (4.3) | VALID | VALID |
| Lemma 4.3 | `constructor_A2.md`, Lemma 2 | VALID | proved in another way (R2, Lemma 2) |
| Lemma 4.4 | `constructor_A2.md`, Lemma 3 (here with the tangent line in place of the arc) | VALID | another estimate with the same purpose (R2, Lemma 4) |
| Lemma 4.5 | `constructor_A2.md`, Section 6, Step 4 for (a), Step 2 for (b) | VALID | proved in another form (R2, Lemmas 3 and 4) |
| Lemma 4.6 | R2, Lemma 6 (isotropic position) | another position (`constructor_A2.md`, Lemma 4) | proved there |
| Lemma 4.7 | `constructor_A2.md`, Section 6, Step 1 | VALID | R2, Lemma 5 |

**Facts with fewer than two checks. The paper audits should look at them first.**
1. *Proposition 4.9 for n > 40.* R2, Section 10, has it for all n (symbolic computation). `code/borderline.py` is a new program with another, simpler example, also symbolic in n; it gives the same polynomial p(n) of degree 10. Direct quadrature for n = 3, 4, 5 and t = ±0.04 agrees (0.1735, 0.3372, 0.4613 against the limits 0.1785, 0.3408, 0.4638 for γ_n divided by the coefficient of t² in (3/(n+1))²𝒟(K_t)).
2. *Remark 3.6.* R, Section 6, and the third reading by the recorder (sheet N113); no hostile audit. It needs ψ > 2 on [1/Q, Q]; the program proves this with Sturm's theorem. With the table alone one gets the factor 6 instead of 1, as the remark says.
3. *Remark 2.5:* a formal expansion for all n; computed by the writer and tested numerically for n = 3, 4, 5, 7. No theorem depends on it.
4. *Remark 4.8:* the number 2/5 for hexagonal facets; computed by hand by the writer. No theorem depends on it.
5. *Lemma 2.6 for general n:* the same proof as for n = 3; only n = 3 and part (c) are used in the theorems.
6. *Lemma 4.6:* the isotropic position in the local theorem is from R2; the audited proof uses another position without harmonics of degree 2. The proof has four lines.

## Corrections from the checks that are included
- Audit A: (1) Proposition 2.1 is credited as the affine isoperimetric inequality (Remark 2.2, Section 1.2); (2) isotropic position and the missing harmonics of degree 2 of ρ^{n+2} are credited to [ANRY21]; (3) concerns a table that the paper does not use; (4) the criticized numerical remarks are not in the paper.
- Audit A2: (F1) "for every c > …, for no c < …", and the case of equality separately; (F2) the criticized numerical remarks are not in the paper; (F3) Corollary 5(b) contains the equality case, and 𝓡1 = 1, K' = κ_{n−1}^{−1}IK; (F4) credits: the implicit L² estimate in [ANRY21], the preprints [Mel26] and [Spe26], the curvature image [Lut86], [Iva20], and [FNRZ11, Section 2] for the linearization, the bound 3/(n+1) and the position without harmonics of degree 2.

## Deviations from the reports
1. *Dimension three.* The proof of R, Section 3. The constants are 7/20 and 10 and the interval is [1/2, 37/20], as on the sheet N113. Lemma 2.6 is stated for all n.
2. *Local theorem.* The compactness proof of `constructor_A2.md`, Section 6, with the isotropic position of R2 (Lemma 6), which is already used in Section 3, in place of the minimization over SL(n). The pointwise Lemma 4.4 is proved on the line u + tν instead of the great circle. The two cases f ≠ 0 and f = 0 are treated together with the number d₀ in Section 4.4. The proof was chosen instead of the one in R2 because it is shorter and does not need the maximal theorem. The definition of ε-round needs ε ≤ 1/10, so some statements hold "for large j".
3. *Borderline case.* The example is log ρ = t x⁴ + βt² x⁶ in place of zonal harmonics.
4. *Corollary 4* is stated with both constants C₁ ≤ C₂ for Problems 5 and 8 together.

## Left out
- The computations for n = 4, 5, 6 (one sentence in Section 1.6), the numerical size of the contraction, and all tests. The value of δ in Theorem 3 is not computed.
- The exact value of c_n in Corollary 5(b); by Proposition 4.9 it is larger than (3/(n+1))² if it exists.

## How to add a theorem for n ≥ 4
Section 2 is written for all n: Φ(K), Proposition 2.1, linear invariance, Proposition 2.4 (criterion), Lemma 2.6 (range of h_K and A_K, missing harmonics). So it is enough to prove "Φ(K) ≥ 1 for all isotropic K ⊂ Rⁿ, with equality only for balls" for the dimension in question.
1. State it after Theorem 2 as a new theorem, and add the dimension to Theorem 1.
2. Put its proof into a new section between Sections 3 and 4; it can use Section 2 directly. Section 4 and the corollaries are independent of it.
3. Change the title, the abstract, Section 1.5 (idea) and the first four sentences of Section 1.6. Remarks 2.5 and 3.7 stay as they are.
4. If a proof uses another position than the isotropic one: replace "isotropic" in Proposition 2.4 by this position; the proof uses only that every body has a linear image in it and that Φ ≤ 1 for solutions in every position.

## Literature
- Opened and compared for this paper: [BP56] (scan; both problems are quoted from pp. 91 and 92), [ANRY21], [FNRZ11], [MSY25], [Spe26], [Iva20], [Fei26], [OMN26], [ARSY25], and the companion papers [Iv1] = `paper/busemann-petty-5`, [Iv2] = `paper/busemann-petty-revolution`.
- **[ARSY25] is the paper that `AUDIT.md`, Section 5, lists under "to be read before a publication"** (Acta Math. Sci. Ser. B 45 (2025), 280–290). A copy is on the web page of one of its authors. It was read at 11:19 PT: it treats floating bodies, surfaces of centers and, in its Section 4, an infinitesimal version of Problem 5 with sections near the boundary. It does not treat Problem 8 or central sections. No conflict with Theorem 1.
- Quoted from the audits, the sheets or the companion papers and not opened here: [ANRY23], [BMS19], [Bör10], [Bus49], [Day47], [FMZ23], [Fra99], [Hen80], [Kol05], [Lut86], [Mel26], [Pet55], [Pet85], [Sch14] (section numbers from the companion papers).

## What a referee should check first
1. Lemma 4.4(b): the semiconcavity constant 3, (4.3)–(4.5), and the change of the variable t = t(s); then Lemma 4.5(b), where the maps x_s^j are used for s ≤ 1−η/2 only.
2. Lemma 4.3: the value of G_K at Θ(w) and the lower bound 1/12 for the map Θ.
3. Lemmas 3.1(b) and 3.3 (the constant √2−1 is used in both), Lemma 3.2, and the table in the proof of Lemma 3.5 (smallest difference 0.341).
4. The identity (3.3) and the chain (3.4).
5. Proposition 2.1 and Lemma 2.3 for bodies without smoothness.
6. Proposition 4.9: formula (4.10) and an independent computation of γ_n.
