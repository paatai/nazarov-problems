# N223 — constructor B: multiscale localization at corners, the open planar case (Q*_2)

Author: Curated by Paata Ivanisvili. Constructor B, first pass, version 0 (2026-12-07, ~16:10 UTC; skeleton, proofs being written).
Target: `NOTE.md` (statement (C), lattice form (Q$^*_2$)). Read: `NOTE.md`, `constructor_A.md`, `audit_hostile.md`,
`blind_reconstruction_A.md`, `blind_reconstruction_B.md`, `AUDIT.md`.

## 0. Summary (version 0, to be completed)

- Example O of `constructor_A.md` §7 is **not open**: the square's corners are clean right-angle corners of $W_O$, and localization at a
  corner (a Fejér-type window, an $L^1$ contraction) gives $L_N(W_O)\ge c\ln^2N$. This is the localization method of Travaglini
  (Colloq. Math. 65 (1993), remark on "partially polygonal sets"). Full proof with constants in §3 (in preparation).
- New tool (§2): a multiscale localization inequality $\|F\|_1\ge\frac14\sum_{(a,b)}\int_{D_{a,b}}|F*\nu_{a,b}|$, with dyadic frequency
  boxes $D_{a,b}$ and a separate localization centre for each scale pair.
- New result (§4): corners survive low-density perturbations: if near one corner of $Q_N$ the protrusions have small weighted density
  at a set $S$ of dyadic scale pairs, then $\|R\|\ge c|S|$. Covers corners touched by thin cusps, by subsets of few lines, by sparse
  sets, with arbitrary protrusions elsewhere.
- Remaining gap: (Q$^*_2$) for sets in which every corner-like location is dirtied by positive-density protrusions at most scales.
