Curated by Paata Ivanisvili

# STATUS — paper/projection-body-entropy

Status: DRAFT, paper audit pending

Version 1.0, 29 December 2026, 17:45 PT. "Entropy of random simplices and fixed points of the projection body operator near a cube". 26 pages, 24 references, `amsart`, one figure (TikZ). Problem N108; target `targets/projection-fixed-points-3`; source: Fish–Nazarov–Ryabogin–Zvavitch, Adv. Math. 226 (2011), Section 1.

| File | md5 |
|---|---|
| `main.tex` | `3e20cc2df676b3abc77405e4e7c9915b` |
| `main.pdf` | contains a time stamp, changes with every build |
| `code/test_monotone_revolution.py` | `47b4cc6059ba1abc81e6b843bbfa0cd3` (evidence only: 1499 bodies of revolution, 3 ≤ d ≤ 8, no violation of S(ΠK) ≤ S(K); written by the integrator, independent of the constructor's programs) |

Sources, folder `targets/projection-fixed-points-3/`:

| File | md5 |
|---|---|
| `constructor_A.md` | `9135b1ba8c18a678fe2944ab786b908e` |
| `audit_hostile_A.md` (all claims VALID) | `d6ceeb5c4c1852e785d5311e533c846d` |
| `blind_reconstruction_A.md` (level 1, all claims PROVED) | `67a06eb7d6a60683d8bf6424c56dddf8` |
| `constructor_A2.md` (not checked) | not used |

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`: no errors, no undefined references, no overfull box above 5 pt; auxiliary files removed.

## What is new

- **Theorem 1.1.** Solutions of Π²K = cK whose surface area measure has a positive continuous density have at least a fixed Banach–Mazur distance from the cube (every d ≥ 3) and, for d = 3, from every prism. No input from preprints.
- **Theorem 1.2.** Exact identity for the entropies of a facet and of a vertex of a random simplex; for solutions the two sides change their sign if K is replaced by ΠK.
- **Theorem 1.3.** Near the cube the entropy of the facet is the larger one.
- **Corollary 1.4 (conditional).** Compactness of the set of unknown solutions. (a), (b) assume Theorem 1 of O. Abas, DOI 10.5281/zenodo.25693580; (c) for d ≥ 4 also Corollary 2 of DOI 10.5281/zenodo.25693637, and it uses the theorem on direct sums of the sheet N108 (E1 of `targets/projection-fixed-points-petty`).
- **Theorem 1.5.** Reduction of the global question to S(ΠK) ≤ S(K) (open); (b) is conditional on Abas; second variation at the ball.
- **Section 10.** For d = 3: form with two random triangles, three necessary conditions, a short proof of a known local theorem, an inequality for separated bumps.

## Where each statement was checked

| Paper | Target | Proof taken from |
|---|---|---|
| Theorem 1.2, Lemmas 2.1, 2.2, 3.1 | Theorem C(i) | blind reconstruction, Sections 1, 2 |
| Section 4 (Proposition 4.3) | constructor, Proposition 3.3 | constructor, **with a weaker hypothesis (A3)**, see below |
| Section 5 | constructor, 3.4 | constructor, with one set U_j in place of two |
| Section 6 | constructor, 3.6 and 3.7 | blind reconstruction, Section 4 |
| Section 7 | constructor, 3.8 and 3.9 | blind reconstruction, Section 5; Section 7.3 is **a combination** of both, see below |
| Section 8 | constructor, 3.10 | blind reconstruction, Section 6 |
| Section 9 | Corollary B | constructor, 3.11 |
| Theorem 1.5(a), (b) | Claim 1 | both |
| Theorem 1.5(c) | Claim 2 | blind reconstruction, Section 11 |
| Proposition 10.1 | Claim 3 | blind reconstruction, Section 8 |
| Proposition 10.2 | Claim 4 | blind reconstruction, Section 9 |
| Proposition 10.3 | Claim 6 | constructor, 4.8 |
| Proposition 10.4 | Claim 5 | blind reconstruction, Section 12 |
| Remark 3.2 | not in the target | integrator; checked only by him, not used |

## What a paper auditor should attack

1. **Proposition 4.3, Step 2.** In (A3) the pairs with both vertices in W_j are allowed; in the constructor's version they were excluded. New is the argument that (4.5) and (4.7) alone give π_a(U) = ½ + o(1) and β_a(U×W) ≥ ½ − o(1). This form of the proposition was read only by the integrator.
2. **Section 7.3.** The hypotheses of Proposition 4.3 are verified for the projected measures N_j′ by the vague limit N_* (Lemma 7.4). The two audited texts did this for two different propositions; the combination was read only by the integrator. Critical: the lines of [U_θ] on the three coordinate circles, the choice of m after N_*, and the diagonal choice of ε_j.
3. Proposition 4.3, Step 1: the same line ℓ serves both observers X and X′ (only an upper bound of a density by 2 is needed).
4. Lemma 6.2, case k = 1 without far points; Lemma 6.3, that both events have conditional probability O(𝒜_j).
5. Lemma 7.1: the constant does not depend on θ. Lemma 7.2: use of the set 𝒯_j.
6. Lemma 8.2(b): one normalisation centres both K_j and ΠK_j; 𝒜_j ≍ 𝒜_j^* uses the equation.
7. Lemma 2.1(c) and Theorem 1.2(b): no constant enters.
8. Corollary 1.4: which quoted statement is used where; (DS) is quoted from the sheet, not proved in the paper.
9. Section 1.4: exactness of the credits. The second inequality of Proposition 10.2(a) was already in `paper/projection-body-fixed-points-3d`, Theorem 6; the constructor had called it new.
10. Order of the constants in Sections 6 and 7: r_*, r_0; then r, h(r); then j. For Section 7: θ, then r(θ), κ′, then j; ε_j last.

## Literature: what was opened

Opened: both preprints of Abas (PDFs, front matter, Section 11); Saroglou–Zvavitch arXiv:1511.03381; Ivaki arXiv:1610.03796, 1610.07331; Saroglou arXiv:1409.4347; Paouris–Werner arXiv:0909.4361 (Sections 1, 3); Milman–Shabelman–Yehudayoff arXiv:2408.08171, Section 9.2; Fish–Nazarov–Ryabogin–Zvavitch arXiv:1003.4056; Böröczky–Lutwak–Yang–Zhang (journal version, Theorem 1.4 = Theorem 7.1). Bibliographic data of the journal papers compared with Crossref. Not opened: Weil 1971 (statement from Saroglou–Zvavitch), Schneider 1987 (statement from Saroglou–Zvavitch and Saroglou), Lutwak's survey (problems quoted from Ivaki), Lutwak 1996, the books of Schneider, Gardner and Cover–Thomas; Schneider–Weil, Theorem 7.2.1 (number and statement confirmed by two papers that quote it).
