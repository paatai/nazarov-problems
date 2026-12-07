# AUDIT — target rough-burgers (P046-Q3, problem N170)

## Claims under audit (constructor A, finished 2026-12-07 06:12 PT; `constructor_A.md`)
- Theorem 1: V(x) = (2/π) log cot(πx/2) satisfies ½V² + H̃V = ½; a stationary distributional solution of u_t + u u_x + Λu = 0 in every L^p, p < ∞
  (also a weak solution of KNS (79) in KNS's sense, with −V); non-entropic.
- Theorem 2: non-uniqueness of distributional solutions in C([0,T]; L^p) for every p ∈ (1,∞) (and in C([0,T]; H^s), s < ½): V versus S(·)V
  and the switched family u^{t₀} — a negative answer to the residual question Q.
- Proposition 3: real L² stationary solutions = constants and Im q(I*), I inner; bounded ones are constant.
- Theorem 4 / Corollary 5.2: uniqueness when |u + v − 2c(t)| ≤ 2θ < 2 (oscillation < 4 for bounded solutions).
- Theorem 5: uniqueness of S(t)u₀ among distributional solutions with a one-sided Lipschitz (Oleinik) bound for t > ε, every u₀ ∈ L^p.
- Proposition 7.1: Lemma M (bounded distributional solutions are entropy solutions) ⇒ uniqueness among solutions bounded for t > 0. Lemma M open.

## Launched (2026-12-07 06:12 PT)
- Hostile audit A (§§1–4 + literature: is V / non-uniqueness at λ = 1 known?): bc-133b80b3… → `audit_hostile_A.md`.
- Hostile audit B (§§5–7 + literature: Theorems 4, 5, Lemma M): bc-822308f9… → `audit_hostile_B.md`.
- Blind reconstruction A, level 1 (statements `blind_statements_A.md`: A1 = Thm 1, A2 = Thm 2, A3 = Prop. 3): bc-bd5043fc… → `blind_reconstruction_A.md`.
- Blind reconstruction B, level 1 (statements `blind_statements_B.md`: B1 = Thm 4, B2 = Cor. 5.2 + Rem. 5.3(a), B3 = Thm 5, B4 = Prop. 7.1):
  bc-10ea0ca1… → `blind_reconstruction_B.md`.
