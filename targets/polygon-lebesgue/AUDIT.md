# AUDIT — target polygon-lebesgue (P006-Q1 = N135; companion P006-Q2 = N136)

Claims (constructor_A.md, unaudited): **full answer YES to N135, and N136 answered.** Lemma 1 (exact formula for rational slopes); Theorem 1 (rational
model under the separation condition (S_c)); Theorem 2 (irrational α, q_n ≤ λ < q_{n+1}: I_λ(α) = (2/π³)[log²λ − log²(λ/q_n)] + O(log λ (log log λ +
log(A_n+2)))); Corollary 3 (bounded type, e.g. the golden ratio: I_λ = (2/π³)log²λ + O(log λ log log λ); μ(α) = 2 ⇒ limit 2/π³; the limit exists iff
μ(α) = 2 — 'only if' is NP Proposition (4), cited; ω = Ω = 2/π³); Corollary 4 (L_λ(W_α)/log²λ → 8/π³ for μ(α) = 2, via Lemmas 7, 8 and Proposition 9
re-proving NP's formula (*)); Theorems 1′, 2′ (inhomogeneous sums); Corollary 5 (no parallel sides: limit (2/π³)(s + s′)); Proposition 6 (parallel
sides); Lemmas 7′, 10, 11, Proposition 12 (NP §6 Proposition 2 re-proved). Conjecture C9 (formula for every α): heuristic only. Numerics consistent.

## Hostile audit (+ literature)
- Launched 2026-12-06 20:02 PT (bc-e9c887b2…, `audit_hostile.md`).
- Finished 20:44 PT (`audit_hostile.md`; independent numerics in `code_audit/`): **no fatal error** (constructor_A.md v4). VALID: Theorems 1, 2, 1′, 2′;
  Corollaries 3(a)–(d), 4; Lemmas 1–8, 2′, 7′, 11; Proposition 9. Corollary 3(c) and the 'no limit' half of Corollary 4 rest on [NP, (4)], whose proof
  (NP §5, draft lines 1044–1202) was checked. VALID WITH FIXES: Lemma 10, Proposition 12, Corollary 5, Proposition 6 (F1, required: these were proved
  only for integer λ; put N₀ = ⌊n₀λ⌋ in Lemma 10 and use the trapezoids T_λ(Γ) — then they hold for real λ). F2 optional (Lemma 5′ constant);
  F3 tag discipline (keep the [NP (4)]-dependent parts tagged; the partial converse after Corollary 5 stays conditional on NP §6 II, outlined only).
- Novelty: the main results are NEW AS FAR AS WE CAN TELL (papers from 2021 still call both questions open; none of NP's 9 citing works resolves them).
  N135 answered YES (golden-ratio triangle: limit 8/π³); N136 answered: ω = Ω = 2/π³. Audit numerics agree but pin 2/π³ only to about 10%.

## Blind reconstructions (level 1)
- Blind A, launched 20:02 PT (bc-e4d768e9…, `blind_A.md`): P1 = Lemma 1, P2 = Theorem 1, P3 = Theorem 2, P4 = Corollary 3 (a)–(d).
  Finished 20:38 PT: **all VALID (level 1)**. P1 VALID (discrete Fourier transform of r ↦ r/q on Z/qZ). P2 VALID (each peak θ_k = pk/q gets a domain of
  radius 1/(|k|Y), Y = 8L²/c; there the background is bounded term by term (pair sums O(L³/c)); off the domains |S| ≤ 6.6L³/c, and a weak-type bound
  from Boole's identity makes that part O(L log(L/c))). P3 VALID (NP's reduction to p_n/q_n, then P2 with c = 1/(A_n + 2)). P4 VALID ((a), (b) from P3;
  (c) 'only if' is NP Proposition (4), whose proof was checked in the draft; (d) since μ(α) = 2 for almost every α). Numerics: for the golden ratio
  I_λ − (2/π³)log²λ = 1.43, …, 1.89, 1.84 for λ = 10², …, 10⁷, 3·10⁷ (bounded; evidence only).
- Blind B, launched 20:02 PT (bc-637c77c1…, `blind_B.md`): Q1 = formula (*) and the integral term (Proposition 9, Lemma 7), Q2 = Corollary 4, Q3 =
  Corollary 5 (assuming the triangle input (T) of Theorems 2, 2′).
  Finished 20:51 PT: **all VALID (level 1)**. Q1 VALID unconditionally (Euler–Maclaurin on each column splits D_λ into D̃_λ minus one sheared sawtooth
  sum per side, with L¹ error O(log λ); cutting at |s| = 1/log λ separates the parts at a cost O(log λ log log λ); an edge formula with one angular
  sector per side gives ∬|D̃_λ| = (6/π³)log²λ + O(log λ)). Q2 VALID given (T) (6/π³ + 2/π³ = 8/π³). Q3 VALID given (T) (without (T):
  L_λ = (2s/π³)log²λ + Σ_irr ‖β_Γ‖₁ + O(log^{3/2}λ); sides of different slopes do not interact — weak type, concentration, shear lemma; then the
  shifted (inhomogeneous) form of (T)).

## Verdict, part 1 (20:45 PT; the polygon results await blind B)
- **VERIFIED (hostile + blind A):** Lemma 1, Theorem 1 (rational model), Theorem 2 (irrational α: I_λ(α) = (2/π³)[log²λ − log²(λ/q_n)] +
  O(log λ (log log λ + log(A_n+2))) for q_n ≤ λ < q_{n+1}), Corollary 3: (a) bounded type (golden ratio): I_λ = (2/π³)log²λ + O(log λ log log λ);
  (b) μ(α) = 2 ⇒ lim I_λ(α)/log²λ = 2/π³; (c) for irrational α the limit exists iff μ(α) = 2 ('only if' = [NP, (4)], proof checked by both);
  (d) ω = Ω = 2/π³ — **N136 SOLVED (answer yes)**; the triangle form of N135 is answered (yes).
- Pending blind B (bc-637c77c1…): formula (*) and the integral term (Proposition 9, Lemma 7), Corollary 4 (L_λ(W_α)/log²λ → 8/π³), Corollary 5;
  until then N135 is recorded as verified partial (triangle form).

## Verdict, part 2 (20:53 PT)
- **VERIFIED (hostile + blind B, with blind A for the input):** formula (*) and the integral term (Proposition 9, Lemma 7; Q1), hence Corollary 4:
  for every irrational α of irrationality exponent 2 (e.g. the golden ratio), L_λ(W_α)/log²λ → 8/π³ — **N135 SOLVED (answer yes)**; for μ(α) > 2 no limit
  (via [NP, (4)]).
- Corollary 5 (no parallel sides: (2/π³)(s + s′)) and Proposition 6: verified CONDITIONALLY on Theorem 2′ (inhomogeneous sums, uniform in shift and
  window), which is hostile-VALID but not blind-checked; Lemma 10 / Proposition 12 need fix F1 (real λ).
