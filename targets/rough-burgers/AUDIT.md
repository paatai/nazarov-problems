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

## Blind reconstruction A, level 1 (bc-bd5043fc…, `blind_reconstruction_A.md`), finished 2026-12-07 06:32 PT — recorded by the coordinator
From `blind_statements_A.md` only. **All claims VALID**, with own proofs; numerics agree to ~12 digits (evidence):
- A1(a) elementary (cot(πx/2) ≍ 1/x, oddness); A1(b),(c): q = 1 + (8/π²)Σ(h_n/n)zⁿ maps the disc conformally onto the convex side of the parabola
  X = ½(1 + Y²) with boundary values ½(1 + V²) + iV; the conjugate relation for H² gives H̃V = ½(1 − V²) (sign checked); V̂(k) = −(4i/π²)h_k/k,
  so V ∈ H^s iff s < ½; A1(d): ∫(½V²φ_x − VΛφ) = ∫(½V² + H̃V)φ_x = 0; A1(e): the jump from −∞ to +∞ at x = 0.
- A2: S(·)V classical for t > 0 and L²-continuous at 0; gluing at t₀ by splitting the time integral; distinct since S(τ)V is bounded and V is
  not; KNS's weak form holds (dv/dt ∈ L^∞(H⁻¹)).
- A3: P = iF + C + ½ has boundary values on the parabola, maps into its convex side (Poisson), q⁻¹∘P is inner; bounded solutions constant
  (Löwner's lemma).
- Question Q: if A1 and A2 hold, it is answered negatively for every p ∈ (1, ∞) and every T > 0.

