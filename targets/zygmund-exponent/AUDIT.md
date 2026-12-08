# AUDIT — zygmund-exponent (N133, P005-Q4)

## Constructor A (bc-f7e157c2…, `constructor_A.md`, finished 2026-12-07 19:26 PT) — claims (unaudited)
No β* < 2 for general E. [proved]: Nazarov's exponent 2 = 1 + 1 (Turán exponent n ≍ R/μ; the union bound caps each step's gain at μ/(4n), so a
doubling takes ~n steps); β* ≥ 1 already for Sidon spectra on arcs; the N080-style dimension improvement fails (bad-subspace dimension n ≍ 1/μ is sharp);
Proposition 6.1 (a doubling lemma ⇒ β* = 1; a gain μ^{1+α} per step ⇒ β* ≤ 1 + α). [conditional on (N93-P), a statement inside N93's proof of the
periodic Corollary 3.5 in the case Mτ > 1]: Theorem A (one-step bound depending on the finest scale τ of E) ⇒ exponent 1 up to log K / log N for unions
of K arcs and for every E when Λ ⊂ [a, a + N] (Corollaries A1–A4). Open: the gain per step for multi-scale (Swiss-cheese) sets.

## Constructor B launched (2026-12-07 19:26 PT)
bc-d43afc56… → `constructor_B.md`: (1) a self-contained proof of (N93-P) in the needed case, making Theorem A and Corollaries A1–A4 unconditional;
(2) the gain per step for Swiss-cheese sets. Audits after constructor B.

## Constructor B (bc-d43afc56…, `constructor_B.md`, finished 2026-12-07 20:53 PT) — claims (unaudited)
Theorem B proves (N93-P) with A″ = 5.3·10⁶ (from N93 Thm 1.4, Thm 1.5, Lemma 2.1 and a repaired arc-length step at l. 3138–3140), so Theorem A and
Corollaries A1–A5 are unconditional (A_1 = 32768A″ ≤ 1.8·10¹¹). Theorem B9: periodic Swiss cheese with L ≤ n levels, log C(E_SC, Λ) = O((R/μ) log(R/μ))
uniformly in Q (lattice steps; root reflection costing 8^n once; jump step costing 1 + n(n+1) per level; Remark B9a removes 4 | ρQ when ρ ≤ 1/(2(n+1))).
Also a progression-form Remez step for arbitrary E (ledger CB9). Open: general E (random dust first): (ML1), (ML2), β* < 2.

## Launched (2026-12-07 20:53 PT)
- Hostile audit (constructors A and B, every [proved] claim + literature): bc-2a203847… → `audit_hostile.md`.
- Blind reconstruction, level 1 (`blind_statements.md`: Z1 = Theorem A with (N93-P), Z2 = Corollaries A1, A3, A4, Z3 = Theorem B9, Z4 = Prop. 2.3,
  Z5 = Prop. 4.1, Z6 = Prop. 6.1): bc-fa4d15ad… → `blind_reconstruction.md`.

## Hostile audit (bc-2a203847…, `audit_hostile.md`), finished 2026-12-07 21:32 PT — recorded by the coordinator
No fatal error. VALID: Theorem B (N93's periodic estimate, A″ = 5.3·10⁶) and Lemma B0; Theorem A and Corollaries A1–A5 (unconditional); the Swiss-cheese
Lemmas B6, B7, B8, B10 and Theorem B9; constructor A's Propositions 2.3, 4.1, 6.1 and Lemma 5.1. VALID WITH FIXES: Lemma 2.4, Remark B9a, the progression
form (CB9), the N93 typo list. 14 required fixes (wording/bookkeeping/consistency): "Sidon" must mean B₂ sets (R = 1) throughout — for Sidon sets in the
harmonic-analysis sense "β* ≥ 1 on arcs" is false; NOTE is out of date (statements refuted/superseded by Theorem B9); N93 l. 3138–3140 is not wrong (true
by Bernstein–Walsh; only its justification is incomplete).
Literature: Theorem B and Lemma B0 are in N93 (not new); the arc bound and β*_arc = 1 are known in a stronger form without the log (Mandelbrojt–Belov–Mikheev);
Theorem A and the B₂ lower bound partly known; the K-arc and span-N bounds (log K, log N) and the Swiss-cheese theorem appear new; β* < 2 open.
Status: hostile passed; blind reconstruction (bc-fa4d15ad…) running.

