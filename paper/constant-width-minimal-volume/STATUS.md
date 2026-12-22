Curated by Paata Ivanisvili

# STATUS: `paper/constant-width-minimal-volume`

**Title:** The smallest volume of bodies of constant width in high dimensions
**Pages:** 14
**Target:** `targets/constant-width-minimal/` (problem N122)
**Status: draft 1, before the paper audits** (04:50 PT, 22 December 2026)

**md5**
- `main.tex`: 81225c3b2a2e849a8009b23e6e79c046 (737 lines)
- `main.pdf`: cc27cecf866027314a84f7d13eed2bf9

Build: `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`, three runs in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes. No computation is used, so there is no folder `code/`.

## Results
- Theorem 1.1: r_{kn} ≤ (6√n)^{1/n} r_n for all k, n; the limit r_∞ exists, r_∞ ≤ (6√n)^{1/n} r_n.
- Theorem 1.2: r_∞ ≥ 14√2/25 = 0.7919….
- Theorem 1.3: r_∞ = inf over all n and K of (n/(2πe))^{1/2} inf_t (∫ exp(t(4 − F_K²)))^{1/n}.
- Theorem 1.4: the limit of σ_n(w) on the sphere exists for every w ∈ (0,π).
- Theorem 1.5: (a) Φ_G(K) ≥ Φ_G(M_n) in every dimension; (b) the rate r_0 = 0.89071… for permutations inside o(n/log n) blocks; (c) the same for the symmetries of a regular simplex.

All five theorems passed a hostile audit and a blind reconstruction of level 1 (`targets/constant-width-minimal/AUDIT.md`, both parts) and are recorded on the sheet N122.

## Where the paper differs from the verified texts: please check these places first

| Place | What is different | Origin |
|---|---|---|
| Theorem 1.1, Lemma 3.1 | the factor is (6√n)^{1/n}; the sheet has (8n)^{1/n}, which is weaker (6√n ≤ 8n). One lemma serves Theorems 1.1 and 1.3 | blind reconstruction A, Lemma 2.2 |
| **Remark 3.4** | Vol K ≥ ¼ r_∞ⁿ κ_n for every body and every n. **Not on the sheet**, complete proof in the text | blind reconstruction A, remark after (2.1) (there with 3 in place of 4) |
| **Lemma 4.1** | new proof: one fixed z = 9/40, for which the coefficient of the square of the norm of p(u) is exactly 0. No quartic polynomial, no case distinction, explicit ε = 1/100. Hence Proposition 4.3 holds for n > 4·10⁴ | writer |
| Remark 4.4 (2) | the boundary of M_n has distance √3 − 1 + o(1) from 0 in almost all directions | blind reconstruction A, Section 5, item 6 |
| **Lemma 5.1** | the classes of spherical bodies are derived from Han–Wu, Theorem 1 and Lemma 2.3, for all widths including π/2. (In the corrected definition of Lassak, arXiv:2004.10110, complete sets have diameter < π/2.) | writer; compare audit A, Section 5 |
| **Lemma 5.2** | shorter proof: t is the slope t_0 itself, and the bounds for t_0 and log(1/v) come from the measure of {ψ ≥ 1} | writer |
| **Lemma 6.3** | shorter proof of the lower bound: concavity of the reciprocal gaps gives (6.6), every gap in the block b is at most 4/√n_b times the norm of X^b; so there are no "long" groups | writer; the concavity is also in blind reconstruction A (symmetric), Lemma 1.1 |
| Proposition 6.2 | R^n and the hyperplane Σx_i = 0 are treated together (subspace V) | blind reconstruction A (symmetric), Theorem 2.2 |
| Section 6.4 (c) | r(U_n) → r_0 follows from Φ(U_n) = Φ(M_{n+1}) and Lemma 6.3 | audit of the symmetric part, item 1 |

The rest follows `constructor_A.md` (Sections 3 to 7) and `constructor_A_symmetric.md` (Sections 4 to 6).

## Not in the paper, on purpose
- The constant 0.7959 for Theorem 1.2 (blind reconstruction A, Section 4) and the lead for the sphere with w > π/2 (same report, Section 6, item 5; not proved).
- The remark on bodies of symmetric matrices (`constructor_A_symmetric.md`, Section 7, item 3; proof only indicated).
- The value 0.7985 in Remark 4.4 (1) is numerical and is called so.

## Corrections of the checks that are included
- Audit A: 0.7985 instead of 0.7989; positivity of the limits on the sphere is credited to Hall, Prymak and Sujsuntinukul; the case w = π/2 is credited to Radchenko; the note of Pullagurla is cited.
- Audit of the symmetric part: Danzer's conjecture; the upper bound for U_n without a citation.

## Credits
As on the sheet N122: Schramm (both problems, the case β = 0); Arman, Bondarenko, Nazarov, Prymak, Radchenko (M_n, upper bound); Arman, Bondarenko, Prymak, Radchenko (U_n, Question 1.3); Radchenko (w = π/2); Liu (n = 3); the unrefereed texts on Question 1.3 in fixed dimension.

## Sources opened for the citations
Schramm 1988 (text of the reprint, p. 181), arXiv:2405.18501v2, 2406.18428v2, 2606.30960v2, 1905.09098, 2004.10110; Hexagon 2612.02091v1, 2612.02994v1, 2610.00650v2; Meissner 1911; the statements of Liu and Pullagurla. Bibliographic data: Crossref. **Not opened:** Jessen 1929, Jung 1901, Martini–Montejano–Oliveros 2019 (Chapter 7, cited for the classical Lemma 2.2), Federer 1969; Corollary 1.7.3 of Schneider was confirmed only through papers that quote it.

## Sources used (md5)
- `constructor_A.md`: ec766a659fc88cff0b49b00bbb185f2e; `constructor_A_symmetric.md`: 7cd7ed99cd0b3a5d758d3442913024ce
- `audit_hostile_A.md`: 6b0b34ff2150b19a04eb38a378386fd9; `audit_hostile_A_symmetric.md`: 8de82b86da4e92534e660e57f293aa71
- `blind_reconstruction_A.md`: 62a1eb7bf01e9b7bda90ee1d397a5414; `blind_reconstruction_A_symmetric.md`: d90a6f00ba95fcbbb0edf64cc91330c3

The writer is also the hostile auditor and the recorder of both results. The two paper audits should therefore be done by others.
