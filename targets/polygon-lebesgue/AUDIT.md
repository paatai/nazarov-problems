# AUDIT — target polygon-lebesgue (P006-Q1 = N135; companion P006-Q2 = N136)

Claims (constructor_A.md, unaudited): **full answer YES to N135, and N136 answered.** Lemma 1 (exact formula for rational slopes); Theorem 1 (rational
model under the separation condition (S_c)); Theorem 2 (irrational α, q_n ≤ λ < q_{n+1}: I_λ(α) = (2/π³)[log²λ − log²(λ/q_n)] + O(log λ (log log λ +
log(A_n+2)))); Corollary 3 (bounded type, e.g. the golden ratio: I_λ = (2/π³)log²λ + O(log λ log log λ); μ(α) = 2 ⇒ limit 2/π³; the limit exists iff
μ(α) = 2 — 'only if' is NP Proposition (4), cited; ω = Ω = 2/π³); Corollary 4 (L_λ(W_α)/log²λ → 8/π³ for μ(α) = 2, via Lemmas 7, 8 and Proposition 9
re-proving NP's formula (*)); Theorems 1′, 2′ (inhomogeneous sums); Corollary 5 (no parallel sides: limit (2/π³)(s + s′)); Proposition 6 (parallel
sides); Lemmas 7′, 10, 11, Proposition 12 (NP §6 Proposition 2 re-proved). Conjecture C9 (formula for every α): heuristic only. Numerics consistent.

## Hostile audit (+ literature)
- Launched 2026-12-06 20:02 PT (bc-e9c887b2…, `audit_hostile.md`). Pending.

## Blind reconstructions (level 1)
- Blind A, launched 20:02 PT (bc-e4d768e9…, `blind_A.md`): P1 = Lemma 1, P2 = Theorem 1, P3 = Theorem 2, P4 = Corollary 3 (a)–(d).
  Finished 20:38 PT: **all VALID (level 1)**. P1 VALID (discrete Fourier transform of r ↦ r/q on Z/qZ). P2 VALID (each peak θ_k = pk/q gets a domain of
  radius 1/(|k|Y), Y = 8L²/c; there the background is bounded term by term (pair sums O(L³/c)); off the domains |S| ≤ 6.6L³/c, and a weak-type bound
  from Boole's identity makes that part O(L log(L/c))). P3 VALID (NP's reduction to p_n/q_n, then P2 with c = 1/(A_n + 2)). P4 VALID ((a), (b) from P3;
  (c) 'only if' is NP Proposition (4), whose proof was checked in the draft; (d) since μ(α) = 2 for almost every α). Numerics: for the golden ratio
  I_λ − (2/π³)log²λ = 1.43, …, 1.89, 1.84 for λ = 10², …, 10⁷, 3·10⁷ (bounded; evidence only).
- Blind B, launched 20:02 PT (bc-637c77c1…, `blind_B.md`): Q1 = formula (*) and the integral term (Proposition 9, Lemma 7), Q2 = Corollary 4, Q3 =
  Corollary 5 (assuming the triangle input (T) of Theorems 2, 2′). Pending.
