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

## Hostile audit B (§§5–7 + literature; bc-822308f9…, `audit_hostile_B.md`), finished 2026-12-07 06:41 PT — recorded by the coordinator
No fatal error. Verdicts:
- Lemma 5.1: VALID. Theorem 4: VALID (c ∈ L², Fourier test functions, Young/Parseval with constant 1; L² suffices, boundedness not needed).
- Corollary 5.2: VALID WITH FIXES — in (b) require δ₀ ≤ δ < 4 − δ₀ (for δ < δ₀ the KNS solution itself violates the condition).
- Remark 5.3(a): VALID WITH FIXES (wording) — the operator norm is exactly 1 but is not attained by any Fourier mode (supremum).
- Lemma 6.1: VALID.
- Theorem 5: VALID WITH FIXES — add the line deriving v(0) = u₀ from (D) and L¹-continuity; the mollified adjoint, a^μ_x ≤ κ, the error term
  and the traces at ε and T are correct.
- Proposition 7.1: VALID WITH FIXES — the same added line; drop "(and in 𝒲^∞)", which is unproven (𝒲^∞ has no L¹-continuity in time,
  which Lemma M assumes).
Literature: Theorem 4 new as far as we can tell; Theorem 5 partly known (Oleinik's duality method; a nonlocal adjoint is used by
Coclite–di Ruvo, arXiv:1403.2349, for Ostrovsky–Hunter; for fractal Burgers Alibaud–Andreianov's Remark 3.1 states the characterization only
as a belief) — the statement at the critical order is new as far as we can tell; Lemma M open as far as we can tell; the Alibaud–Andreianov
introduction sentence is not supported by its citations (KNS and Kiselev's survey call rough-data uniqueness open; Miao–Wu prove uniqueness
only in a Besov class; Dong–Du–Li checked by abstract only).

## Blind reconstruction B, level 1 (bc-10ea0ca1…, `blind_reconstruction_B.md`), finished 2026-12-07 06:41 PT — recorded by the coordinator
From `blind_statements_B.md` only, own proofs:
- B1 (Theorem 4): VALID — Definition D tested with χ(t)e^{−2πikx} gives a per-mode Duhamel formula; the drift c contributes a unimodular phase;
  Young bounds each mode by 1 − e^{−2π|k|T}. The reconstructor notes that uniqueness even holds at θ = 1 (claim of the blind, not audited).
- B2(a) (Corollary 5.2(a)): VALID (c(t) = midpoint of the essential ranges). B2(b): VALID; wording fix: for δ < δ₀ the class is empty
  (same as hostile B: require δ₀ ≤ δ < 4 − δ₀). B2(c) (Remark 5.3(a)): VALID — the norm is exactly 1 and not attained; the parenthetical
  "θ < 1 cannot be relaxed by this argument" is overstated (θ = 1 still works by the per-mode factor 1 − e^{−2π|k|T} < 1).
- B3 (Theorem 5): VALID — Oleinik duality; mollification keeps ∂_x a ≤ K; Galerkin adjoint with maximum principle and ‖φ_x‖ ≤ e^{K(τ−t)}‖ψ′‖,
  which needs only the upper bound.
- B4 (Proposition 7.1): VALID for 𝒲^b_p (Lemma M on [ε, T], L¹-contraction, ε → 0); the 𝒲^∞ clause INCONCLUSIVE (needs C([0,T]; L¹)) — same
  as hostile B: drop it.

## Coordinator's interim conclusion (2026-12-07 06:41 PT)
- **VERIFIED (hostile B + blind B):** Theorem 4 (uniqueness when |u + v − 2c(t)| ≤ 2θ, θ < 1; L² solutions), Corollary 5.2 (with δ₀ ≤ δ < 4 − δ₀
  in (b)), Remark 5.3(a) (norm 1, a supremum; drop or correct the claim that θ < 1 cannot be relaxed), Theorem 5 (Oleinik-class uniqueness for
  every L^p datum; with the added line v(0) = u₀), Proposition 7.1 (Lemma M ⇒ uniqueness in 𝒲^b_p; without the 𝒲^∞ clause).
- The extension of Theorem 4 to θ = 1 is a claim of blind B only (not hostile-audited); it may enter a paper only with its own check.
- Theorems 1, 2 and Proposition 3 (the negative answer): blind A VALID; hostile A pending.

## Hostile audit A (§§1–4 + literature; bc-133b80b3…, `audit_hostile_A.md`), finished 2026-12-07 06:48 PT — recorded by the coordinator
No fatal error. Lemma 2.1 VALID; Theorem 1 (a)–(d) VALID, (e) VALID WITH FIXES (F-2: the Oleinik inequality is known for S(t)u₀ (companion
Lemma 4.4(ii)) and for entropy solutions at λ < 1 — not claimed for all entropy solutions at λ = 1); Lemma 3.1 VALID; Theorem 2 VALID (the crux,
S(t)V bounded for t > 0 while V is not, holds for three independent reasons, including the Oleinik bound ‖S(t)V‖_∞ ≤ 1/(2t)); Lemma 4.1 VALID;
Proposition 3 VALID. Minor fixes F-1 (justify "constants are fixed points"), C-1 (continuity at t₀), C-2, C-3 (Remark 3.2 wording), L-1
(novelty). The answer to Q as fixed in NOTE.md is NO, also for KNS's weak solutions; uniqueness among solutions smooth for t > 0 is known (K3).
Literature (§J): **partly known** — V and ½V² + H̃V = ½ appear formally (no proof, no distributional or Cauchy-problem statement) as the steady
inviscid Michelson–Sivashinsky flame slope: Thual–Frisch–Hénon, J. Physique 46 (1985) 1485–1494 (as an integral, eq. (4.22)); Joulin–Denet,
Phys. Rev. E 78 (2008) 016315, arXiv:0806.4338 (closed form, formal check, Möbius family); the map q is classical (Ma–Minda, Ann. Polon. Math. 57
(1992); Rønning, Proc. AMS 118 (1993)). Non-uniqueness at λ = 1 (Theorem 2) and the inner-function classification with bounded rigidity
(Proposition 3) were not found anywhere: new as far as we can tell.

## Coordinator's conclusion (2026-12-07 06:48 PT)
- **N170 SOLVED (answer NO in the distributional class; all claims VERIFIED — hostile A, B and blind A, B):** for every p ∈ (1, ∞), distributional
  solutions in C([0,T]; L^p) of the critical fractal Burgers equation are not unique (Theorems 1–2: the unbounded stationary solution V versus
  the KNS solution S(·)V, and the switched family). Verified positive results: Proposition 3 (L² stationary solutions ↔ inner functions; bounded ⇒
  constant), Theorem 4 + Corollary 5.2 (small oscillation), Theorem 5 (Oleinik class, every L^p datum), Proposition 7.1 (Lemma M ⇒ uniqueness in
  𝒲^b_p). Fixes to apply in the paper: F-1, F-2, C-1–C-3, L-1 (hostile A); δ₀ ≤ δ < 4 − δ₀, v(0) = u₀ line, no 𝒲^∞ clause, Remark 5.3(a)
  wording (hostile B, blind B).
- Novelty: Theorem 2 and Proposition 3 new as far as we can tell; V itself known formally in flame-front theory (credit TFH 1985, JD 2008);
  Theorem 5's method classical (Oleinik duality), its statement at the critical order new as far as we can tell; Theorem 4 new as far as we can tell.
- Open: uniqueness among solutions bounded for t > 0 (reduced to Lemma M), in the energy class, and among bounded solutions of large oscillation;
  the θ = 1 case of Theorem 4 (claimed by blind B; not hostile-checked).

