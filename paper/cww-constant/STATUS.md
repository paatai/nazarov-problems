# Status — paper/cww-constant

**Current version: 1.1 (credits added; see the last section).** The text down to that section describes version 1.

`main.tex` / `main.pdf` (17 pages, author line "Curated by Paata Ivanisvili"): "On the Gaussian constant of a Bellman function associated with
the Chang–Wilson–Wolff theorem". It quotes the problem verbatim from Nazarov–Vasyunin–Volberg (St. Petersburg Math. J. 33 (2022),
no. 4, 633–659; arXiv:2204.01336, Section 1, p. 4) and states that the exact value of c remains open. Theorem A (verified,
computer-assisted, using only the computer-free results of that paper): c ≥ 1.286112477243, with an explicit certified lower bound
W_* ≤ 𝔹 (3035 nodes). Proposition B (verified, computer-free): 𝔹 is of the form αΦ+β on no subinterval of (0, √3), so 𝔹/Φ is strictly
increasing on (−∞, √3], 𝔹 < cΦ there, and √3 is the least threshold. Theorem C (conditional on the paper's computer-assisted identity
𝔹 = 1 − 𝒜^{−1} on [0, 1]; self-contained in Section 5 and removable): c ≤ 1.286114748407 and W(x) ≤ 𝔹(x) ≤ W((1 − 2^{−21})x), gap
< 3.72·10^{−7}. For p = 22, W((1 − 2^{−22})·) is certified not to be a supersolution (D ≤ −2.82·10^{−10} at an explicit point, ball
arithmetic, without the identity; `code/p22_failure.py`), so p = 21 is the largest exponent for this W. Section 6 is labelled numerical
evidence (long-jump intervals, cascades, chain value 1.28611247743893). `code/` holds the data, the scripts, `replay.sh` (about
10 minutes on 8 cores), the outputs `out_*.txt`, `timings.txt` and `MD5SUMS.txt`; two full replays agree in every printed result, and
a replay of the revised `code/` reproduces every stored output (run times aside). Upper-bound theorem verified by the level-2 blind
reconstruction (targets/cww-constant/AUDIT.md).
- Paper audit 1: PASS WITH MINOR REVISIONS (2026-12-06 06:21 PT; 2 required, 9 optional). Paper audit 2: PASS WITH MINOR REVISIONS
  (2026-12-06; 6 required, 4 optional).
- (History) **Revisions applied, awaiting confirmation by both auditors** (2026-12-06 06:55 PT; every required item; optional items applied except
  the certified chain bound (A1-O6 = A2-S4), a URL for [Iv] and the page numbers of the Russian original of NVV; see `REVISIONS.md`).
- Paper audit 2 re-review: **PASS** (2026-12-06 07:12 PT; p22_failure.py matches its own check, D = −2.8207·10⁻¹⁰; monotonicity in λ and the
  first-strip artefact arguments correct). Paper audit 1 re-review: PASS WITH MINOR REVISIONS (conditional wording for p = 21) → round 2 **PASS** (2026-12-06 07:15 PT).
- Status: **FINAL** (passed two independent paper audits).

## Version 1.1 (2026-12-21 23:15 PT): credits only
- Current version: **1.1**, 18 pp., `main.tex` md5 c0769d8f6f81997d8321eaab2377efe6, `main.pdf` md5 b5d7d6f2f2e40cb6758d73323b8a917f. Version 1 (17 pp., described above):
  `main.tex` md5 f3c5741bf8a10db1aff05e9351b174ca, `main.pdf` md5 b0b7eed465be6fc4fdbd2162936ceea1.
- Added: credits to Bobkov–Götze–Houdré (Bernoulli 7 (2001), proof of Theorem 4.2), Bentkus–Dzindzalieta (Bernoulli 21 (2015), Theorem 1.1) and Pinelis
  (Ann. Statist. 22 (1994)), with a statement of what is contained there: the Bellman inequality for Φ, x ≥ √3 (N6), the computation behind
  Proposition B, and implicitly the lower bound c ≥ 1.26810. Theorems A and C and Proposition B are not contained there.
- The known lower bound quoted in the abstract is now 1.2681 (before: 1.2572). Acknowledgment sentence replaced. Version and date on the first page.
- Results, proofs, computations, `code/` and all numbers of sections, statements, equations and tables are those of version 1 (the label tables of
  the two builds agree). The table of Section 7 may now also be placed at the bottom of a page.
- Build: three runs of pdflatex, no warnings, no undefined references, no overfull or underfull boxes.
- Status: **FINAL** (version 1 passed two independent paper audits; the new sentences were not read by the auditors). Old and new sentences:
  `REVISIONS.md` and `catalog/recheck/paper_credit_updates_A.md`.

## Version 1.2 (2026-12-29 09:20 PT): note on the solution
- Current version: **1.2**, 18 pp., `main.tex` md5 b97f7b86744fec0be872114cbff38e83, `main.pdf` md5 5313725b8e79d76b949e5fa8b64cc92e.
- Added: Section "Note added on 29 December 2026: the value of the constant" (L. Eriksson, working paper of 26 December 2026, determines c; reference [Er26]), the last sentences of the abstract, one sentence in the subsection on open problems, and two remarks in the list of questions (the first is answered by a characterization, the first part of the second is answered yes: c is the supremum of the chain values).
- Results, proofs, computations and `code/` are those of version 1. The new sentences were not read by the auditors.

## Note on a later result (31 December 2026, 08:07 PT)
- The description of 𝔹 on (1,√3), which this paper called open, was found on 29 December 2026: `paper/cww-structure`, Theorem 1.1 (computer-assisted; sheet N034). Section 1.3, Section 1.6 and the third question of Section 8 now say so; one reference added.
- No theorem, no proof and no number changed, and the version number and the date on the first page stay. **The new sentences were not read by the paper auditors.** Exact old and new text: `REVISIONS.md`, last section.
- 18 pages. `main.tex` md5 `a4e818c288bf650a572439145d6399a5` (before: `b97f7b86744fec0be872114cbff38e83`), `main.pdf` md5 `c2478187fd2493fbe66233feff2d10eb` (before: `5313725b8e79d76b949e5fa8b64cc92e`). Build: three runs of pdflatex; no errors, no undefined references, no overfull boxes. The paper stays **FINAL**.
