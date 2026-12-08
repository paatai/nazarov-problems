# AUDIT — reflectionless-products (P111-Q2 / N060)

Framing (from NOTE §1): JNRT (TeX l. 514) list examples (m_d, one hyperplane, equally spaced hyperplanes with equal weights) and call a full description
"an interesting open problem"; they do not conjecture completeness. The "conjectural list" in `catalog/papers/P111.md` and `catalog/openness/B_riesz.md`
(P111-Q2) is the catalogue's inference, refuted below (to be corrected in the catalogue wording once verified).

## Claims under audit (constructor A, finished 2026-12-08 07:29 PT; `constructor_A.md`)
Theorem R (reduction of product measures m_{d−1} ⊗ ν to 1D reflectionless measures for k(t) = sign(t)|t|^{−β}, β = s−d+1); toolbox (pointwise criterion,
equilibrium equations for discrete ν, weak limits); Proposition 3.1 / Corollary 3.2 (two-weight lattices of hyperplanes are reflectionless); Theorem 3.3
(explicit non-equally-spaced 3-periodic family); Theorem 3.4 (N-periodic reflectionless configurations near the lattice form (N+1)-dimensional real-analytic
families: no finite list even among product measures); Proposition 4.1 (finite ν with ∫|t|^{1−β}dν < ∞ ⇒ single atom; product measures in a slab are a single
hyperplane); Proposition 5.1 (zero field on the support but not reflectionless); Proposition 6.3 (periodic with constant field a.e. ⇒ Lebesgue); numerical:
mixed slab + hyperplane configurations (Prop. 6.2). Open: one-sided support ⇒ single atom; full support ⇒ Lebesgue in general; gap structure.

## Launched (2026-12-08 07:31 PT)
- Hostile audit (all claims + framing + literature): bc-bedde563… → `audit_hostile.md`.
- Blind reconstruction, level 1 (H1 = Theorem R, H2 = Prop. 3.1/Cor. 3.2, H3 = Thm 3.3, H4 = Thm 3.4, H5 = Prop. 4.1, H6 = Prop. 5.1, H7 = Prop. 6.3):
  bc-9067f3a7… → `blind_reconstruction.md`.
