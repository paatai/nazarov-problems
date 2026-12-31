Curated by Paata Ivanisvili

# STATUS: `paper/abn-short-intervals/` (problem N131, third paper)

Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied)

**31 December 2026, 08:25 PT: notes on later results; the paper stays FINAL.** Sections 1.2 and 1.3 called the exponent open for two intervals of comparable different lengths. It is π if one of the sets is a union of at most two intervals (`paper/abn-exponent-two-intervals`, Theorem 1.1; computer-assisted in part; sheet N131). The answer to Question 1.6 is probably no (numerical evidence only, same sheet). Until now only this file said so. No theorem, no proof and no number changed; the version number and the date on the first page stay. **The new sentences were not read by the paper auditors.** Exact text: `REVISIONS.md`, last section. 13 pages. md5 values: table below. Build: three runs of pdflatex; no errors, no undefined references, no overfull boxes.

**Version 1.1, final**, 30 December 2026, 02:32 PT. "Short intervals and optimal shapes in the Amrein–Berthier–Nazarov uncertainty inequality". 13 pages, 17 references, `amsart`. Target: `targets/abn-exponent-3/`.

**Dated note (30 December 2026, 14:47 PT); the final text is not changed.** (1) For two intervals of lengths a < b the exponent π is now proved for every ratio a/b (`targets/abn-exponent-4`); the paper calls the question open for the ratios that Theorem 1.1 does not cover, and says in Section 1.3 that the first step is open already if each set consists of two intervals of different lengths. (2) The answer to Question 1.6 is probably no: for E = (−1,1) ∪ (2,2.05), Σ = (−1,−0.1) ∪ (0.1,1) and x = 2.025 two independent programs find an excess that grows linearly in t. This is numerical evidence, no proof. The tests in the paper (four pairs of fixed shapes and 200 random pairs) did not contain such a pair. Corollary 1.7 is not concerned, but its hypothesis is probably false; for the exponent only the maximum over x ∈ E matters.

| File | md5 |
|---|---|
| `main.tex` | 34ccbdecb437c0804425dd546858e9e9 (before the note of 31 December 2026: e050b78308ead5c55a2c481b214df28e) |
| `main.pdf` (contains a time stamp, changes with every build) | 390798fe00a7d2b980c98c82a3e335a9 (before the note of 31 December 2026: 7761ad96cd7e39ce5178db112c72beb5) |
| draft that both auditors read (version 1.0) | 7e258a00d847257efed752cfeba6f0ad |
| `code/pw_test.py`, `pw_test_output.txt` (evidence only; changed) | 332d531656191212072ebfb6a9306141, 640b8eb0ed455f6136229f8cb4c7874c |
| `code/pw_shapes.py`, `pw_shapes_output.txt` (evidence only; new, needs python-flint) | f3c153f98f5f20c49c669e58df16ad7a, 5941bf1b59e67a514ceb4128ca7b57d5 |

Build: four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`; no warnings, no undefined references, no overfull boxes; auxiliary files removed. The numbers of all 59 labels are those of version 1.0; the printed numbers of the references change.

| Audit | Verdict | Issues | md5 | Programs |
|---|---|---|---|---|
| `AUDIT_paper_1.md` | ACCEPT WITH FIXES | 6 minor (M1–M6), 5 cosmetic (C1–C5), 8 optional | e0511062fe68a59a1bf0b5384f3adce5 | `code_audit1/` |
| `AUDIT_paper_2.md` | ACCEPT WITH FIXES | 8 minor, 4 cosmetic (N1–N12), 7 optional | d8e497862ce9d10d60c0075fdf81c57c | none in the shared folder |

All theorems and proofs were derived again by both auditors, also Proposition 6.3, Lemma 5.1(b), Corollary 5.2 and the general remark after the proof of Theorem 1.1, which only the integrator had read before. The merger is the author of audit 1. Every changed place was read again in the PDF.

## 0. The fixes, and where they were made (O = optional)

| Place | Content | Source |
|---|---|---|
| Abstract | classes of pairs; how short the intervals must be depends on ε and on their number | M4, N1 (text of N1) |
| Abstract, "The main step …" | the enlargement of E is small if E has boundedly many components | merger, as in the correction of the sheet (commit 8a3f522b4); same reason as M5, N6 |
| 1.1 | Nazarov mentioned a conjectured exponent π/2, false for two intervals | M3, N2 (N2, with the reference to the full quotation in [Iv]) |
| 1.1, last sentence | exponent π+ε | M4, N3 |
| Theorem 1.1 | Σ is measurable | C2, N7 |
| after Theorem 1.1 | "a/b ≥ (π−ε)/(π+ε)" instead of "a/b close to 1": 2πb\|E\| ≤ (π+ε)(a+b)\|E\| | A1-O2 |
| after (1.2); Lemma 2.1(a) and its proof | not for two null sets | M1, N5a–c |
| after Theorem 1.2; end of 1.3; 1.4, first lines; 1.5, first line; 1.6 | wording of ρ; distances comparable to the lengths; what "worst case" means, [AS] is a preprint, Conjecture 1; \|E\| = 1; X+[a,b] is measurable | A2-O1, A1-O3, A2-O3, A2-O4, A1-O1 = A2-O2 |
| before Theorem 1.5; 5.1; Lemma 5.1(b) | E° is the interior of the closure of E | M2, N4a–c (text of N4) |
| after Question 1.6 | what was computed; see Section 1 below | N9, changed |
| 1.3 | the constants of Section 6 come from a compactness argument | N8 |
| 1.4, Boole's maps; Remark 4.3; two references | Rochberg, Theorem 1 and its proof; McDonald; Courtney–Muhly–Schmidt, Theorem 4.4; Bercovici–Timotin | M6, N12 |
| 1.5 | E is replaced by E+[−qnh,0]; factor 2^(qn) | M5, N6 (without the word "slightly") |
| after (2.2) | [AS] together with the asymptotic formula of Fuchs | C5 |
| 3, general remark; 5.1 (twice); Lemma 6.1 | "a union of"; max over J; δ for sets of infinite measure | C4; C1, N10; C3, N11 |
| Lemma 4.2; after Corollary 5.2; 6.3, Step 3 | definition of ℋ_τ; how (2.2) is replaced; k is chosen last | A1-O4, O5, O6 |
| `code/pw_test.py` | unused line deleted; end points added | A1-O7, A2-O7; Section 1 |

## 1. The numerical statement after Question 1.6 (N9)

Audit 2 asked for a statement of what was computed and proposed "always less than 0.9". The merger checked this and changed it, for two reasons.
1. The quantity (1/2π)·log(|f(x)|²/∫_{ℝ∖E}|f|²) − t|Σ|u_E(x) depends on the normalization of E: if |E| is halved, it grows by log 2/(2π) = 0.11. The program has |E| = 2; the paper says so now.
2. The quantity is largest at the end points of E, where u_E = 0. The grid of version 1.0, which audit 1 used too, did not contain them; to judge from its numbers, neither did the grid of audit 2 (for two intervals it has 0.72 at |E||Σ| = 35, with the end points the value is 1.17). With the end points the maxima of the random test are 0.83, 0.89, 0.94 (before: 0.74, 0.78, 0.77), and for fixed shapes the quantity grows like (1/π)·log t (`code/pw_shapes.py`, 96 digits, |E||Σ| from 7 to 35, slopes 0.30 to 0.34, 1/π = 0.318). This is compatible with (1.4), where e^{εt} is allowed.

So two remarks in the audit reports must not be used: "for fixed shapes the quantity seems to be bounded" (audit 2, Section 4 and optional item 6) is wrong if the end points are included; and the search for bad shapes in audit 1, Section 3 (vi), says nothing about Question 1.6: with the end points in the grid the search makes a gap of E very small, and this shows only that C in (1.4) must depend on E. The program of that search is not in the folder. Neither remark concerns a proof.

## 2. Not applied, or applied in another form

- N6: the word "slightly" is left out, because E+[−qnh,0] can be much larger than E if E has many components.
- N12: the sentence on McDonald is kept; added are Theorem 4.4 of [CMS] (M6) and the exact place in [BeTi].
- A2-O5 (equality for τ = 0 in Remark 4.3): correct, but not needed for anything.
- A2-O6 (fixed shapes): replaced by the test in Section 1.
- A1-O8 (a sentence on Nazarov's conjecture in `abn-two-intervals`): another paper, which is final; see `CHANGES.md`, last section.

## 3. Sources of the credits: what was read

| Source | How |
|---|---|
| Rochberg 1973; Courtney–Muhly–Schmidt (arXiv:1003.2806) | both auditors: Theorem 1 with proof; Theorem 3.3. Merger: Theorem 4.4 |
| Bercovici–Timotin (arXiv:1205.1489) | merger: abstract and Section 1. There: composition with α+z+∫(1+tz)/(t−z)dρ(t) is an isometry of the Hardy space of the half-plane if and only if ρ is singular, by work of Letac and of Chalendar and Partington |
| McDonald 2003 | **not opened** (the server refuses); known from [CMS, Sections 1 and 4] and from its title |
| Kovrijkine, Abreu–Speckbacher | both auditors, arXiv versions |
| Nazarov 1993 | **not opened**; the conjecture is quoted from [Iv] and from the sheet, which have the verbatim text |
| Ransford, Nordgren, Ryff, Letac, Boole, Fuchs, Amrein–Berthier, Donoho–Stark | not opened; bibliographic data compared with the DOI registry |

# Record of version 1.0 (30 December 2026, 01:37 PT)

## Sources

`constructor_A.md` (204960d71172b278ae9ba6470fc83860), hostile audit `audit_hostile_A.md` (72ec480a690de908eee15eebd196f6a6: valid, fixes I1–I9), blind reconstruction `blind_reconstruction_A.md` (81e0d8fd3e4d0be334f9a753488cf526: all claims proved at level 1). Lemma 2.2 is from the sheet N131. Which proof comes from where: table in `targets/abn-exponent-3/AUDIT.md`.

## What is new (as far as we can tell)

Theorem 1.1 (exponent π for every measurable E if Σ is one interval, or two intervals of equal length, plus q short intervals at arbitrary positions), Theorem 1.2 (removal of short intervals from an arbitrary set), Theorem 1.3 (optimal shapes exist; uniform bounds for boundedly many components), Theorem 1.4 (weights), Theorem 1.5 with E an interval (pointwise bound), Corollary 1.7 (what a pointwise bound for two finite unions would give). Not proved: κ* = π; Section 1.3 names the two missing steps.

## Points that a paper auditor should attack

1. Section 6: Lemma 6.1 (constants simplified against the audited text), Proposition 6.3 (assembled by the integrator from two checked proofs; no second reader): order of the parameters h, s, ρ_2, σ; the use of Theorem 1.2 and Corollary 3.1 in Step 3; groups and clusters in Step 4.
2. Lemma 5.1(b) (uniform convergence of u_{E_h}, end points of E) and formula (5.1).
3. Corollary 5.2: the constant in Theorem 1.5(b) must depend on Σ only through |Σ|.
4. Theorem 1.2: the constants (3.1), the choice of h in Step 4, inequality (3.8). Printed after the blind reconstruction; one further reader so far (the integrator).
5. The general remark in italics after the proof of Theorem 1.1.
6. Credits in Section 1.4 and Remark 4.3; quotation of `abn-two-intervals` in (2.2). Theorem 3.3 of [CMS] and Theorem 2 of [Kov] were read in the arXiv versions; Theorem 3.6.9 of [Ran] was seen only in three papers that quote it; the numbers for [N93] are those of the sheet.
