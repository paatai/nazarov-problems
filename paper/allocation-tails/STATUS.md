Curated by Paata Ivanisvili

# allocation-tails (problems N066 and N067): paper status

**Status: draft 1, before the paper audits** (22 December 2026, 06:31 PT).

**Title.** Tail estimates for the basins of the gradient flow of a Gaussian entire function (29 pages, amsart, two figures drawn in the source).
**Author line.** Curated by Paata Ivanisvili. Acknowledgments: the standard sentence, once.
**md5.** `main.tex` 0cfba75866969c84a1928b02ec931fb8, `main.pdf` aa1b946ea45d8f0f37fe1330934a0580.
**Build.** pdfTeX, three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no errors, warnings, undefined references, overfull or underfull boxes. Only `main.tex`, `main.pdf` and this file are in the folder. No git command that writes was run.
**Folder name.** `paper/basin-tails` exists already (an older paper), so a different name was chosen.

## Results and the proofs that are printed

| Paper | Statement | Targets | Printed proof |
|---|---|---|---|
| Theorem 1 | e^{−Cm} ≤ P⁰{M ≥ m} ≤ Ce^{−cm}, and the same for the area \|A(p)\| | `basins-at-maximum-order`, `maxima-tail-exponential`, `basin-counts-chains` | upper bound: Section 3, constructor of `basin-counts-chains`; lower bound: Section 4, blind reader of `basins-at-maximum-order` |
| Theorem 2 | exp(−CN^{7/5}) ≤ P{N_z ≥ N} ≤ Ce^{−cN} | `neighbour-tail-lower`, `basin-counts-chains` | lower bound: Section 5, constructor of `neighbour-tail-lower`; upper bound: Section 3 |
| Theorem 3 | \|B_z∖D(a_z,R)\| ≥ e^{−T} has probability exp(−Θ(R⁴T^{−3/2})), 1 ≤ T ≤ R²/log R | `basin-far-area` | Section 6.1–6.3, blind reader |
| Theorem 4 | P{X_z ≥ N} = exp(−Θ(N^{7/5})) for sample points | `basin-far-area` | Section 6.4 and Theorem 5.1(iii); both reports |
| Remark 6.3 | all T ≥ 1; the second line of (1.2) follows from Theorem 3 | `basin-far-area`, both checkers | one line each |

All five targets have an `AUDIT.md` with positive verdicts (hostile audit and blind reconstruction). The paper claims nothing beyond the sheets N066 and N067.

## Part (3) can be removed

Line 11 of `main.tex`: replace `\fartrue` by `\farfalse`. This removes Theorems 3 and 4, Section 6, item (iii) of Theorem 5.1, Step 5 in the proof of Proposition 5.14, the sentences in the abstract and the introduction, and the references that only Section 6 uses. Tested: 24 pages, no warnings. (`basin-far-area` was recorded as verified on 22 December 2026, 06:05 PT, so there is no reason to do this now.)

## Sources (md5 at 06:30 PT)

| Target | `AUDIT.md` | `constructor_A.md` | `audit_hostile_A.md` | `blind_reconstruction_A.md` |
|---|---|---|---|---|
| `basins-at-maximum-order` | bcb1441dd50a86a1c449fec5e9cc77c1 | 0f41c78235e45abe14f20192d973329c | 9e58f45bde15b02abe85b789186dac2f | 5772a50cdc1744b52fbe03fd81aff3ca |
| `maxima-tail-exponential` | 1d8c3a415755de4d430c7ef8382cc434 | b182b07af4f2f8a47037fc456003df10 | 3e5e17f100258837ffde2ac934277d74 | 5e4ab102da72755e5b54b626edaed864 |
| `basin-counts-chains` | 0843a40d495b534b137e7318b9b2e355 | 09853ca22d870aa7a89be679b22cfacd | 2d85bc09115d97031b2f7f24d5954d9d | 7c363f815af71719b1eb6c47b31f4c66 |
| `neighbour-tail-lower` | f773db7e31afba915f9d75205779a7ad | 70989434fde921c331ade4e5b2ed5fa3 | 3aa6259a2e26ad295f50c826e0e9524c | e118fcf8d19db3fda14ad4312a5a290d |
| `basin-far-area` | df841bb2c3cfbf6a04bc1ad44fee1b7b | 5b7966012c06cd648f2e79a2575d89cb | 1cbde41477360e766fe606e5f7f928ad | 41dfc32084278793b9a98097097f5b33 |

Sheets: N063 7985db2d6a5c6aa3d148eca6daa92f82, N066 9adaa63d21c406c019f2190161d9220e, N067 828f6631854079d4bad1eab784f77f33.
Companion papers: `gef-basins/main.tex` 7690eac9d0654f6b1f5bc9f6790182ca (used: Lemmas 7.3, 7.4, Theorem A), `basin-tails/main.tex` 389fc87dbae404533fbd8555546e485d and `gradient-curve-tail/main.tex` 22f335914e7c6b6e69308d297a14248d (only quoted in the introduction, not used in proofs).

## Not covered by the checks of the targets (please read line by line)

1. **Lemma 2.3** (finite second moment of the number of local maxima in a unit square): the reports quote the general theorem of Gass and Stecconi; the paper gives a short proof by the Rice formula and mentions that theorem.
2. **Lemma 2.1** in one version for all sections (discs of radius ϱ_j with ϱ_j² ≥ log(1/ε_j)). It is Lemma 10.1 of the constructor of `neighbour-tail-lower` together with the shift of the measure. Section 4 uses it in place of Lemmas 2.1 and 2.2 of its source (unit discs), so the sum in Section 4.8 was written again.
3. Small changes in proofs. *Section 3:* the set of cells contains the cell of 0, which removes a union over positions; the remark at the end is on the sheet N066. *Section 4:* (4.14) without the factor 2 of the source, because |1+e^{±ζ}| ≥ max(1, e^{±Re ζ}) for |Im ζ| ≤ 1. *Section 5:* the ratio r = 2^{−1/10} is fixed from the start (the source allows 0.9 ≤ r ≤ 1); "sign ±" for the right and left children, "outer" and "inner" for the upper and lower separatrices. *Section 6:* the covariances in the proof of Lemma 6.1 are estimated by Lemma 3.1 of the source paper [NSV07] in place of the blind reader's Lemma 2.1.
4. The curves in Figure 2(b) were computed numerically for the three main terms of Lemma 5.4; no proof uses the figure.

Left out: the second and third proofs of the bounds (for example the binary tree with the ∂̄-equation, and "cheap branching" as a theorem of its own), the weaker earlier bounds except for one paragraph, all numerics of the reports, and conjectures beyond the two open questions.

## Credit

Required fixes K1 and K2 of the audit of `basin-far-area` are in Section 1.3 (Theorem 4.3, Sections 8.2 and 9.2 of [NSV07]; Theorem 1.2 of Chatterjee, Peled, Peres and Romik). The two ideas taken from [NSV07] for Theorems 1 and 2 (small gradient along long curves; single crests) and the balance of Section 9.2 there are named in Sections 1.3 and 1.4. The quotation from Section 12.3 of [NSV07] was compared with arXiv v3. The bibliographic data were compared with the companion papers, the sheets and, for the four new entries [GS24], [Kul97], [Nad92], [Sid67], with library data; the chapter of [Koo88] with its table of contents. The books [Koo88], [Nad92], [Ran95], [PdM82] were not opened; the theorem numbers for [Ran95] are those of the blind reader of `basin-far-area`, and the number for [Nad92] is confirmed by several papers that quote it.

## What a referee should check first

1. Section 5: Lemma 5.3 (λ_0 and C_1 do not depend on X_1, Y_1; order of the constants in Section 5.3), Lemma 5.7(a), items (2) and (4) (growth of the brackets away from the crest), Proposition 5.12 (modified paths, theorem of Poincaré and Miranda, no modification at λ*), Proposition 5.13 (recursion for β_v, uses Σ g_j^{−2} < ∞), Proposition 5.14, Step 3 (labels).
2. Section 4.7, Steps 4–7 (the crosses; Case II on the side ridge, where the drift κ′ must beat κ²n), and the estimate (4.9) of the remote terms.
3. Section 3.3, Step 3 (union bound, order of the choice of R), and Lemma 3.5.
4. Lemma 2.3 (new proof).
5. Section 6: Lemma 6.1 for D of order log R; the logarithms at both ends of the range of T in Section 6.2; the constants in (6.3).
