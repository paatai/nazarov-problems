# Status — paper/cww-constant

`main.tex` / `main.pdf` (17 pages, sole author Paata Ivanisvili): "On the Gaussian constant of a Bellman function associated with
the Chang–Wilson–Wolff theorem". It quotes the problem verbatim from Nazarov–Vasyunin–Volberg (St. Petersburg Math. J. 33 (2022),
no. 4, 633–659; arXiv:2204.01336, Section 1, p. 4) and states that the exact value of c remains open. Theorem A (verified,
computer-assisted, using only the computer-free results of that paper): c ≥ 1.286112477243, with an explicit certified lower solution
W_* ≤ 𝔹 (3035 nodes). Proposition B (verified, computer-free): 𝔹 is of the form αΦ+β on no subinterval of (0, √3), so 𝔹/Φ is strictly
increasing on (−∞, √3], 𝔹 < cΦ there, and √3 is the least threshold. Theorem C (conditional on the paper's computer-assisted identity
𝔹 = 1 − 𝒜^{−1} on [0, 1]; self-contained in Section 5 and removable): c ≤ 1.286114748407 and W(x) ≤ 𝔹(x) ≤ W((1 − 2^{−21})x), gap
< 3.72·10^{−7}. Section 6 is labelled numerical evidence (long-jump intervals, cascades, chain value 1.28611247743893). `code/` holds
the data, the scripts, `replay.sh` (about 10 minutes on 8 cores), the outputs `out_*.txt`, `timings.txt` and `MD5SUMS.txt`; two full
replays agree in every printed result. Status: upper-bound theorem verified by the level-2 blind reconstruction (targets/cww-constant/AUDIT.md);
**two independent paper audits running.**
- Paper audit 1: PASS WITH MINOR REVISIONS (2026-12-06 06:21 PT; 2 items: '0 < x < √3' at l. 298 (Φ satisfies the Bellman inequality with equality at 0);
  NVV §4.5 inequality comes from Case 3 of §2.7 and involves 1/(1+x²) (l. 144–146); 9 optional). Paper audit 2: running. Revisions after audit 2.
