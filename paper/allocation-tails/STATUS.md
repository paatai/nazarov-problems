Curated by Paata Ivanisvili

# STATUS — paper/allocation-tails

Status: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied)

22 December 2026, 07:36 PT.

- Title: *Tail estimates for the basins of the gradient flow of a Gaussian entire function*. 29 pages, `amsart`, 17 references, two figures drawn in the source.
- Problems: N066 (stays partial: the order of decay of P{N_z > N} is open) and N067 (b) (the tail of M). The paper claims nothing beyond these two sheets.
- The folder `paper/basin-tails` is an older paper with weaker bounds for N_z; it stays as it is. *(Since 22 December 2026, 19:35 PT, version 1.2 of that paper refers to the present one; so does version 1.2 of `paper/gef-basins`.)*

| File | md5 |
|---|---|
| `main.tex` (1343 lines) | d6c2fb2007d3f2cf66b78ee34a041718 |
| `main.pdf` (29 pages) | 795df1e25fd24c07bf646cd768eb9ece |
| `AUDIT_paper_1.md` (ACCEPT WITH FIXES; fatal 0, major 0, minor 2; its Section 7: ACCEPT for this final version) | b549bc572141007f87a4877de26ea7d5 |
| `AUDIT_paper_2.md` (ACCEPT WITH FIXES; fatal 0, major 0, minor 9) | 30ea33fa6efd41f9d5a879226647f5d1 |
| `REVISIONS.md` (all changes) | 587bc834d7e7e38f5afb42f42af513fd |

Both audits read draft 1 (`main.tex` 0cfba75866969c84a1928b02ec931fb8, 29 pages) completely; all theorems, lemmas and propositions were found correct. Both found, independently of each other, the same small gap in the printed proof of the lower bound in Theorem 2: Lemma 5.3(b) was stated for entrance heights up to λ₀/4, but it is used up to 5λ₀. The same proof gives it up to 6λ₀. No theorem changed. After the merge, auditor 1 compared the final version line by line with draft 1: all changes are correct.

Compilation: `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`, three runs in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes. The whole text was read once more during the merge, the changed passages in the compiled version; all pages were looked at. No git command that writes was run.

## Deviations from the audits

No fix of the audits was left out. Where both audits treat the same point, the texts were combined:

1. Section 5.7, modified paths: the reason "since |ỹ| ≤ 5λ₀" of audit 1 is used, but with Lemma 5.9 as in draft 1, because the range in Lemma 5.9 is now extended as well (audit 2). Therefore the additional sentence of audit 2 at the end of the proof of Lemma 5.3 is not needed.
2. Section 2.5: wording of audit 2, with the reference to Haimi, Odelius and Romero of audit 1 (opened and compared during the merge).

Not changed (a remark in audit 2, no fix): the switch `\iffar` in line 11 of `main.tex`. With `\farfalse` the paper is compiled without Theorems 3 and 4 and Section 6 (25 pages, no warnings). It is no longer needed, because `basin-far-area` is verified.

## Results and the proofs that are printed

| Paper | Statement | Targets | Printed proof |
|---|---|---|---|
| Theorem 1 | e^{−Cm} ≤ P⁰{M ≥ m} ≤ Ce^{−cm}, and the same for the area \|A(p)\| | `basins-at-maximum-order`, `maxima-tail-exponential`, `basin-counts-chains` | upper bound: Section 3, constructor of `basin-counts-chains`; lower bound: Section 4, blind reader of `basins-at-maximum-order` |
| Theorem 2 | exp(−CN^{7/5}) ≤ P{N_z ≥ N} ≤ Ce^{−cN} | `neighbour-tail-lower`, `basin-counts-chains` | lower bound: Section 5, constructor of `neighbour-tail-lower`; upper bound: Section 3 |
| Theorem 3 | \|B_z∖D(a_z,R)\| ≥ e^{−T} has probability exp(−Θ(R⁴T^{−3/2})), 1 ≤ T ≤ R²/log R | `basin-far-area` | Sections 6.1–6.3, blind reader |
| Theorem 4 | P{X_z ≥ N} = exp(−Θ(N^{7/5})) for sample points | `basin-far-area` | Section 6.4 and Theorem 5.1(iii); both reports |
| Remark 6.3 | all T ≥ 1; the second line of (1.2) follows from Theorem 3 | `basin-far-area`, both checkers | one line each |

All five targets have an `AUDIT.md` with positive verdicts (hostile audit and blind reconstruction).

**Statements that the checks of the targets do not cover.** Both paper audits checked them line by line; for each of them the proof is complete and correct:
1. Lemma 2.1 (closeness to a given function, discs of radius ϱ_j with ϱ_j² ≥ log(1/ε_j)) and the sum in Section 4.8, which uses it.
2. Lemma 2.3 (second moment of the number of local maxima in a square, by the Rice formula).
3. Small simplifications: the cell of 0 in Section 3; (4.14) without a factor 2; the ratio r = 2^{−1/10} fixed from the start in Section 5; covariances from [NSV07, Lemma 3.1] in the proof of Lemma 6.1.

**Erratum for the target `neighbour-tail-lower`** (not entered there): in `constructor_A.md`, Lemma 4.1(b), the conclusion of its proof, and Lemma 6.2 read |y| ≤ 6λ₀ in place of |y| ≤ λ₀/4 (then the height at x = −2 is at most 7λ₀ ≤ λ₂). The result is not affected.

## Sources (md5; the same at 06:30 and at 07:36 PT)

| Target | `AUDIT.md` | `constructor_A.md` | `audit_hostile_A.md` | `blind_reconstruction_A.md` |
|---|---|---|---|---|
| `basins-at-maximum-order` | bcb1441dd50a86a1c449fec5e9cc77c1 | 0f41c78235e45abe14f20192d973329c | 9e58f45bde15b02abe85b789186dac2f | 5772a50cdc1744b52fbe03fd81aff3ca |
| `maxima-tail-exponential` | 1d8c3a415755de4d430c7ef8382cc434 | b182b07af4f2f8a47037fc456003df10 | 3e5e17f100258837ffde2ac934277d74 | 5e4ab102da72755e5b54b626edaed864 |
| `basin-counts-chains` | 0843a40d495b534b137e7318b9b2e355 | 09853ca22d870aa7a89be679b22cfacd | 2d85bc09115d97031b2f7f24d5954d9d | 7c363f815af71719b1eb6c47b31f4c66 |
| `neighbour-tail-lower` | f773db7e31afba915f9d75205779a7ad | 70989434fde921c331ade4e5b2ed5fa3 | 3aa6259a2e26ad295f50c826e0e9524c | e118fcf8d19db3fda14ad4312a5a290d |
| `basin-far-area` | df841bb2c3cfbf6a04bc1ad44fee1b7b | 5b7966012c06cd648f2e79a2575d89cb | 1cbde41477360e766fe606e5f7f928ad | 41dfc32084278793b9a98097097f5b33 |

Companion papers: `gef-basins/main.tex` 7690eac9d0654f6b1f5bc9f6790182ca (used: Lemmas 7.3 and 7.4, Theorem A), `basin-tails/main.tex` 389fc87dbae404533fbd8555546e485d and `gradient-curve-tail/main.tex` 22f335914e7c6b6e69308d297a14248d (only quoted in the introduction, not used in proofs).

## Credit and literature

- [NSV07]: the quotation, Theorems 1.2–1.6 and 4.3, Lemmas 2.4–2.6, 3.1, 7.2, Claim 5.3 and Sections 6, 8.2, 9.2 were compared with arXiv v3 by both auditors. Ideas taken from there are named in Sections 1.3 and 1.4. The fixes K1 and K2 of the audit of `basin-far-area` (Theorem 4.3, Sections 8.2 and 9.2 there; Theorem 1.2 of Chatterjee, Peled, Peres and Romik) are in Section 1.3.
- Opened by the auditors or the merger: Abreu, Chatterjee–Peled–Peres–Romik (both), Douglas–Shiffman–Zelditch (Corollary 5), Gass–Stecconi (Theorems 1.1, 1.2, 1.13), Haimi–Odelius–Romero (Theorem 1.1), Šidák (Theorem 1). Not opened: Azaïs–Wschebor, Koosis, Kulpa, Nadler, Palis–de Melo, Ransford; the theorem numbers for Azaïs–Wschebor, Nadler and Ransford and the chapters of Koosis and Palis–de Melo were confirmed through other papers or tables of contents (`AUDIT_paper_2.md`, Section 5).
- New as far as we know: Theorems 1 and 2, Theorem 3 in the uniform form, Theorem 4. Five web searches in the two audits found no other work on the tails of N_z or M.

Left out: the second and third proofs of the bounds (for example the binary tree with the ∂̄-equation, and "cheap branching" as a theorem of its own), the weaker earlier bounds except for one paragraph, all numerics of the reports, and conjectures beyond the two open questions.
