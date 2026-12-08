STATUS (2026-12-08, hostile auditor, IN PROGRESS, save 1): audit of `constructor_A.md` (file dated 2026-12-08 00:36) under way. First full pass through §§0–6 done: no fatal error found so far. Numerics and final write-up pending.

# Hostile audit (with literature check) — N077 = P067-Q7, constructor A

## Working notes (save 1)

- First pass, line by line, through Lemmas 1–7, §4 (Regimes I and II), §5, §6: every inequality and constant re-derived by hand.
  No fatal error found. The structure is: X_r = 𝒜 + ℛ, with 𝒜 the sum of regularized block functionals over well-separated
  squares and ℛ = corridors + regularization error. Hölder with p = 1 + λ^{1/8} keeps the leading constant. The remainder is
  controlled by the lattice-Jensen a-priori bounds (quadratic in θ, extensive in the number of lattice points), the blocks are
  decoupled by Gaussian interpolation (Lemma 5), and each block CGF is expanded to third order (Lemma 7).
- Literature (searches done so far): Tsirelson's series ends at Part V (2019; self-published list and arXiv). OpenAlex citers of
  Tsirelson 0801.1050 and of parts I–V: only Nazarov–Sodin papers (2011), Tsirelson's own parts, a 2009 strong-mixing Bernstein paper,
  a 2017 increment-of-argument paper, a 2025 lecture-notes chapter (Nishry, LNM 2365) and an unrelated 2025 paper. arXiv API searches
  ("Gaussian entire function"+deviations, "moderate deviation"+zeros+Gaussian, "linear statistics"+"Gaussian entire") return nothing
  that removes the log² r. Gaussian interpolation for decorrelation is classical (Slepian, Piterbarg, Kahane, Talagrand; Rivera–Vanneuville
  2019 for nodal lines); in the GEF literature, decoupling is done by the almost-independence coupling of Nazarov–Sodin–Volberg /
  Nazarov–Sodin (IMRN 2011 §3), not by interpolation.
