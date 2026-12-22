Curated by Paata Ivanisvili

# STATUS — paper/boundary-doubling-c1-domains

**Status: draft 1, before the paper audits.** Both results have passed a hostile audit and a blind reconstruction (all verdicts VALID, 22 December 2026); the fixes and credits asked for there are in the text.

- Title: "The doubling index at the boundary of C^1 domains". 15 pages, `amsart`.
- Problem: N099 (P132-Q1), question of Logunov, Malinnikova, Nadirashvili and Nazarov, GAFA 31 (2021), remark after Lemma 4.
- Targets: `targets/lipschitz-cone-nodal-count` (Theorem 1), `targets/boundary-doubling-modulus` (Theorems 2 and 3, Corollary 4).

| File | md5 |
|---|---|
| `main.tex` | 3fe218099cdb03a480ad068f61b9e2cb |
| `main.pdf` | 69a1e8606a634ce3b114bf48d57c27ef |
| `targets/lipschitz-cone-nodal-count/constructor_A.md` | 0dea41a1280c0708d3c9f5813c51dc5d |
| `targets/boundary-doubling-modulus/constructor_A.md` | 58f121710d3167b409405d23a0dc9083 |

- Compilation: `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`, three runs; no errors, no warnings, no overfull boxes. Auxiliary files removed.
- Written Tuesday 22 December 2026, 02:09 PT.

## Passages that the paper auditors should look at first

1. **Section 7 (the plane), Proposition 7.1: new text, not covered by the two checks of the targets.** Part (a) is the known qualitative fact with a proof. Part (b) (Lipschitz constant at most 1: the index at small scales is at most C(1+M), M the index at the scales 1/64 to 1/16) answers for d=2 the quantitative question that the sheet lists as undecided. If anything there is doubtful, Section 7 can be deleted together with one sentence after Theorem 1 and the reference [Ah]; nothing else depends on it.
2. **Remark 8.1 (equivalent form of condition (1.2)).** It comes from the hostile audit of the modulus target (item m2) with its proof; the blind reconstruction does not contain it.
3. Lemma 3.1 (step lemma): Step 4 (Green's identity, Hadamard's formula), Step 5 (order of the constants p_*, vartheta; Brouwer), Step 6 (change of h on all balls, constants independent of r_0 and s).
4. Lemma 4.3 (one stage), second phase: domination by X' right after the creation step.
5. Section 5: the estimate of h - h_i and the covering of all radii.
6. Lemma 6.4, Step 2 (nearly a power, although lambda may be large) and Step 3 (multiplier estimate uniform in k).
7. Section 1.3 (credits): Koch-Tataru 2001 (Theorem 1 and Proposition 5.1; the numbers are those of the author's version read by the hostile auditor, please compare with the journal), Jiang-Wang 2026 (Theorem 3.8, checked in the source of arXiv:2609.17224), Kriventsov-Li 2025 (Theorem 1.3 and Step 1 of its proof), Gallegos 2023 (Further questions), Zhu-Zhuge 2026, Tolsa 2023, Kenig-Zhao 2023.

## Map

| Paper | Source |
|---|---|
| Theorem 1, Sections 2-5 | `lipschitz-cone-nodal-count/constructor_A.md` sections 1-6, with the clarifications of `constructor_A2.md` |
| Theorems 2, 3, Corollary 4, Section 6 | `boundary-doubling-modulus/constructor_A.md` sections 1-4 |
| Remark 8.2 (order of the condition in Lemma 6.4) | hostile audit (Remark 3) and blind reconstruction (Section 8) of the modulus target |
| Remarks 8.3-8.6 | `lipschitz-cone-nodal-count/constructor_A.md` section 7, `constructor_A2.md` items 7-9 |

## Fixes from the audits of the targets, all included

- Companion target: F1-F7 (prescribed values small relative to the dominating mode; which cone belongs to which case; quasiconvex Lipschitz domains; question of Gallegos; open points).
- Modulus target: S1 (Koch-Tataru), S2 (Jiang-Wang), m1 (LMNN Lemma 3, Kukavica-Nystrom Lemma 3.1), m2 (Remark 8.1), m3 (d=2), m4 (the heuristic remark is not in the paper), m5 (Tolsa, Zhu-Zhuge, Banerjee-Garofalo).
- "New as far as we know" is said once, for Theorems 1-3.

## Not in the paper

The bound d-2 for the dimension of the set of boundary points near which h changes sign (`targets/boundary-singular-set-dimension`) is under check and is not mentioned; Section 1.5 only asks for the size of the set of points with unbounded index.

## Bibliography

Data checked against Crossref on 22 December 2026, except Plis 1963 (not in Crossref; data as usually quoted) and the arXiv preprint of Jiang and Wang.
