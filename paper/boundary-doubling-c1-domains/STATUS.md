Curated by Paata Ivanisvili

# STATUS — paper/boundary-doubling-c1-domains

**Status: draft 1, before the paper audits.** All three results have passed a hostile audit and a blind reconstruction (all verdicts VALID, 22 December 2026); the fixes and credits asked for there are in the text.

- Title: "The doubling index at the boundary of C^1 domains". 21 pages, `amsart`.
- Problem: N099 (P132-Q1), question of Logunov, Malinnikova, Nadirashvili and Nazarov, GAFA 31 (2021), remark after Lemma 4; further question of Gallegos, Calc. Var. 62 (2023).
- Targets: `targets/lipschitz-cone-nodal-count` (Theorem 1), `targets/boundary-doubling-modulus` (Theorems 2 and 3, Corollary 4), `targets/boundary-singular-set-dimension` (Theorem 5, Corollary 6).

| File | md5 |
|---|---|
| `main.tex` | 8929cf5d96ba83a3176627ad617bea13 |
| `main.pdf` | ad16b344a4df20c1c8eb60fdbec820d2 |
| `targets/lipschitz-cone-nodal-count/constructor_A.md` | 0dea41a1280c0708d3c9f5813c51dc5d |
| `targets/boundary-doubling-modulus/constructor_A.md` | 58f121710d3167b409405d23a0dc9083 |
| `targets/boundary-singular-set-dimension/constructor_A.md` (with errata) | 2a14c00cd2f2be2d129ab59126a7c5da |

- Compilation: `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`, three runs; no errors, no warnings, no overfull boxes. Auxiliary files removed.
- Written Tuesday 22 December 2026, 02:58 PT.

## Passages that the paper auditors should look at first

1. **Section 8 (the plane), Proposition 8.1: new text, not covered by the checks of the targets.** Part (a) is the known qualitative fact with a proof. Part (b) (Lipschitz constant at most 1: the index at small scales is at most C(1+M), M the index at the scales 1/64 to 1/16) answers for d=2 the quantitative question that the sheet lists as undecided. If anything there is doubtful, Section 8 can be deleted together with two sentences after Theorem 1 and the reference [Ah]; nothing else depends on it.
2. **Remark 9.1 (equivalent form of condition (1.2)).** It comes from the hostile audit of the modulus target (item m2) with its proof; the blind reconstruction does not contain it.
3. Lemma 3.1 (step lemma): Step 4 (Green's identity, Hadamard's formula), Step 5 (order of the constants; Brouwer), Step 6 (change of h on all balls, constants independent of r_0 and s).
4. Lemma 4.3 (one stage), second phase: domination by X' right after the creation step.
5. Section 5: the estimate of h - h_i and the covering of all radii.
6. Lemma 6.4, Step 2 (nearly a power, although lambda may be large) and Step 3 (multiplier estimate uniform in k).
7. Proposition 7.5, proof for large N: order of the parameters, position of x_*, sign of (7.4) for the weight, final exponent.
8. Lemmas 7.7 and 7.8 and the counting in the proof of Theorem 5 (independence of C_d from c).
9. Section 1.3 (credits): Koch-Tataru 2001 (Theorem 1 and Proposition 5.1; the numbers are those of the author's version read by the hostile auditor, please compare with the journal), Jiang-Wang 2026 (Theorems 3.8 and 4.8), Kriventsov-Li 2025 (Theorem 1.3 and Step 1 of its proof), Gallegos 2023 (Theorem 1.1, Proposition 1.9, Further questions), Kenig-Zhao 2025 (Section 4), Teng-Wang-Zhu and Foster-Gallegos (preprints), Cai 2025, Zhu-Zhuge 2026, Tolsa 2023.

## Map

| Paper | Source |
|---|---|
| Theorem 1, Sections 2-5 | `lipschitz-cone-nodal-count/constructor_A.md` sections 1-6, with the clarifications of `constructor_A2.md` |
| Theorems 2, 3, Corollary 4, Section 6 | `boundary-doubling-modulus/constructor_A.md` sections 1-4 |
| Theorem 5, Corollary 6, Section 7 | `boundary-singular-set-dimension/constructor_A.md` sections 1-6, with errata 1-7 |
| Remark 9.2 (order of the condition in Lemma 6.4) | hostile audit (Remark 3) and blind reconstruction (Section 8) of the modulus target |
| Remarks 9.3-9.6 | `lipschitz-cone-nodal-count/constructor_A.md` section 7, `constructor_A2.md` items 7-9 |

## Fixes from the audits of the targets, all included

- First target: F1-F7 (prescribed values small relative to the dominating mode; which cone belongs to which case; quasiconvex Lipschitz domains; question of Gallegos; open points).
- Second target: S1 (Koch-Tataru), S2 (Jiang-Wang), m1 (LMNN Lemma 3, Kukavica-Nystrom Lemma 3.1), m2 (Remark 9.1), m3 (d=2), m4 (the heuristic remark is not in the paper), m5 (Tolsa, Zhu-Zhuge, Banerjee-Garofalo).
- Third target: errata 1 (bounded index known in substance: Kenig-Zhao 2025 and Jiang-Wang), 2 (only the infinite measure of {grad h = 0} is mentioned), 3 (limsup in Corollary 6), 5 (bibliographic data), 7.
- "New as far as we know" is said once, for Theorems 1, 2, 3 and 5.

## Bibliography

Data checked against Crossref on 22 December 2026, except Plis 1963 (not in Crossref; data as usually quoted) and the arXiv preprints.
