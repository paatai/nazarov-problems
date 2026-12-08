# AUDIT — reflectionless-growth (P104-Q3 / N055)

## Claims under audit (constructor A, finished 2026-12-08 04:57 PT; `constructor_A.md`)
No power lower bound. Proved (unaudited): Lemma 2.1 (Λ-nice ⇒ uniformly diffuse at infinity; JN2 Lemma 10.1 needs only (10.1)); Lemma 2.2 (µ ≠ 0 ⇒ µ(ℝ^d) = ∞,
folklore); Lemma 3.1 (splitting formula); Proposition 3.2 (matrix virial identity for a cluster isolated by an empty annulus); Theorem 4.1 (isolated clusters are
light: µ(B̄(p,ρ₁)) ≤ c₄Λρ₁^{s+1}/ρ₂); Theorem 5.1 (isolated clusters are nearly (⌊s⌋+1)-flat); Corollary 6.1 (exact stagnation is short); Corollary 6.2 (lacunary
thin-shell supports carry no nonzero reflectionless µ); Proposition 7.1 and Corollaries 7.2, 7.3 (virial inequality with a cut-off; weak / diffuse light-annulus
lemmas); Theorem 8.1 (LAL ⇒ a power lower bound along a sequence) [conditional on LAL]. Failed routes in §9; main gap: the Light Annulus Lemma (LAL).

## Launched (2026-12-08 04:57 PT)
- Hostile audit (all claims + literature): bc-dda2ac3d… → `audit_hostile.md`.
- Blind reconstruction, level 1 (W1 = 2.1–2.2, W2 = 3.1, W3 = 3.2, W4 = 4.1, W5 = 5.1, W6 = 6.1–6.2, W7 = 7.1–7.3, W8 = 8.1; statements in the task message; NOTE §§1–4 only):
  bc-5b7acb35… → `blind_reconstruction.md`.
- Constructor B on LAL (averaged cuts, cluster induction): bc-c29513f1… → `constructor_B.md`.
