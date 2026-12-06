# Status — paper/cww-constant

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
- **Revisions applied, awaiting confirmation by both auditors** (2026-12-06 06:55 PT; every required item; optional items applied except
  the certified chain bound (A1-O6 = A2-S4), a URL for [Iv] and the page numbers of the Russian original of NVV; see `REVISIONS.md`).
- Paper audit 2 re-review: **PASS** (2026-12-06 07:12 PT; p22_failure.py matches its own check, D = −2.8207·10⁻¹⁰; monotonicity in λ and the
  first-strip artefact arguments correct). Paper audit 1 re-review: PASS WITH MINOR REVISIONS (conditional wording for p = 21) → round 2 **PASS** (2026-12-06 07:15 PT).
- Status: **FINAL** (passed two independent paper audits).
