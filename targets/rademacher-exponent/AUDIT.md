# AUDIT — target rademacher-exponent (P090-Q2, problem N080)

## Claims under audit (constructor A, finished 2026-12-07 14:40 PT; `constructor_A.md`)
- Theorem A: κ* ≤ 4 (improving NNS's 6), also with random constants: ∫_Q|f|² ≤ exp(C log⁴(2/μ(E))) ∫_E|f − b|²; log-integrability corollaries.
- Lemma 2.1/2.2 (dimension lemma): the spectral subspace of T_E for [0, μ(E)/2) has dimension < c_0^{−1} log(6/μ(E)) (NNS: log²) — trace argument +
  Hanson–Wright lower tail; Lemma 2.5: sharp up to constants; Corollary 2.3 replaces NNS §2.10; Lemma 2.4: few frequencies obey exponent 2.
- Open: Lemma DL (doubling at cost e^{O(log²)}) ⇒ κ* ≤ 3; Lemma 4.3 proves it for single-scale sets; Cantor-type sets heuristically blocked.

## Launched (2026-12-07 14:40 PT)
- Hostile audit (all claims + literature): bc-15efb54e… → `audit_hostile.md`.
- Blind reconstruction, level 1 (`blind_statements.md`: R1 = dimension lemma, R2 = sharpness, R3 = Theorem A, R4 = Lemma 2.4): bc-8eb161f7… →
  `blind_reconstruction.md`.

## Blind reconstruction, level 1 (bc-8eb161f7…, `blind_reconstruction.md`), finished 2026-12-07 15:01 PT — recorded by the coordinator
From `blind_statements.md`, `NOTE.md` §§1–3, NNS (read in full) and Hanson–Wright only, own proofs. **R1–R4 VALID**:
- R1 (dimension lemma): Hanson–Wright gives a lower tail e^{−cd} for Σ_j|g_j|² over a basis of a d-dimensional bad subspace; a trace bound then gives
  d < c_0^{−1} log(6/ν).
- R2 (sharpness): E = {ξ_{2j} = ξ_{2j+1}, j < d} × [−¼, ¼] and span{φ_{2j} − φ_{2j+1}}: ∫_E|g|² = (1 − 2/π)ν‖g‖² exactly, so the dimension is ≥ log_2(1/ν) − 1.
- R3 (κ* ≤ 4): VALID with exponent 4; NNS's bad subspace involving the random constant b is controlled by R1 at the cost of one extra dimension. The
  naive substitution (as phrased in the blind statement) is false in two places, fixed in the blind's §3.9: the bad subspace must be redefined through
  T_E, and the long-sections step must be redone, which needs n ≥ C log(2/μ).
- R4 (few frequencies): the L² Turán lemma on each section plus Jensen gives (C/μ)^{2N+1}, i.e. exponent 2.
Status: R1–R4 blind-verified.

## Hostile audit (all claims + literature; bc-15efb54e…, `audit_hostile.md`), finished 2026-12-07 15:09 PT — recorded by the coordinator
**No fatal error. Theorem A (κ* ≤ 4, with random constants) VALID**; Lemmas 2.1, 2.2 and Corollary 2.3 VALID — Corollary 2.3 gives exactly what NNS §2.11
uses (the random constant b enters only through the one-dimensional span of the projection of 1_E·b, as in NNS), so constructor A's proof already contains
what the blind's §3.9 repairs; exponent bookkeeping: NNS Appendices A–C and §§2.11–2.15 never tie n to μ; with n ≍ log(1/μ) each step costs
exp(O(log²)) and the total is ∫ n² log(1/x) dx/x ≍ log⁴. VALID: Lemmas 2.4, 2.5, 3.1–3.4, 4.3, Example 4.2, §5; DL correctly tagged open. VALID WITH
FIXES: Lemma 4.1 (its constant holds only for n ≤ 2AC₂ log(12/μ); not used by Theorem A). Minor: §1 table notation, a typo in §3.2, §5's c must be small.
Numerics: exact eigenvalue counts of T_E over 8 families of sets agree with dim W_E = O(log(1/ν)); one family shows the constant in Lemma 2.2 cannot be
below about 7.6. Literature: about 30 citing works and targeted arXiv searches show no improvement of 6 (every work quotes 6; Nishry's thesis calls 6
"(probably) not the best possible"); κ* ≤ 4 new as far as we can tell; Lemma 2.1 known in substance (Tao–Vu projection lemma, Hanson–Wright, Talagrand).

## Coordinator's conclusion (2026-12-07 15:09 PT)
- **VERIFIED (hostile + blind):** Theorem A — κ* ≤ 4 (∫_Q|f|² ≤ exp(C log⁴(2/μ(E))) ∫_E|f − b|², random constants allowed; log-integrability corollaries with
  exponent 4), new as far as we can tell; the dimension lemma (bad subspace of dimension O(log 1/μ), sharp — Lemma 2.5); Lemma 2.4 (few frequencies obey
  exponent 2).
- **N080: PARTIAL** — 2 ≤ κ* ≤ 4 now; open: the sharp value (Lemma DL would give κ* ≤ 3).


## Second pass (constructor B, Problem DL; finished 2026-12-08 15:26 PT; `constructor_B.md`, md5 2ae3b12675dfffe9e87a49132cb69f10)
Claims: **Theorem B** [proved, audit pending] — κ* ≤ 3, i.e. (DI_κ) for every κ > 3: ∫_Q|f|² ≤ exp(C log³(2/μ(E)) log log(2/μ(E))) ∫_E|f − b|²
(DL holds with an extra log log factor). New ingredient **Lemma B1** [proved; numerical check on 1600 sets]: in the spreading step of the paper, losses
from black intervals are proportional to μ(E) rather than to 1; **Lemma B2**: every step is either cheap (cost e^{O(n log n)}, gain μ/(4n)) or at least
doubles the measure at the old cost; **Proposition B3** (the recursion); §5 corollaries; **Theorem B4** [proved] (exponent 2 for sets whose sections
are unions of arcs of length ≥ μ^C); exponent 2 for sets of the form (fixed-sign event) × G, including the paper's Cantor sets (§7: hard for the method,
not extremal). Remaining gap: (DI₃) and DL exactly need cheaper steps or larger gains; κ* < 3 needs multi-scale steps beating the union bound
(conjectured). Openness re-check: nothing newer.
Launched 15:28 PT: hostile audit B (bc-3808fd3b…, `audit_hostile_B.md`) and blind reconstruction B, level 1 (bc-74157796…, `blind_reconstruction_B.md`;
H1 = κ* ≤ 3, H2 = exponent 2 for coarse sets).
- Blind reconstruction B, level 1 (bc-74157796…, `blind_reconstruction_B.md`, md5 9be558c0…), finished 15:50 PT: H1 **VALID** under the paper's
  normalisation with two corrections to the coordinator's statement — b must be a small random constant (unrestricted b fails), and log log(2/μ) must be
  max{1, log log(2/μ)} — proving log D(ν) ≤ C log³(12/ν)(1 + log log(12/ν)), so (DI_κ) for every κ > 3 and κ* ≤ 3 (key idea, found independently:
  black intervals cost measure proportional to μ(E); filling their densest dyadic subintervals at least doubles that part, so every step gains
  ≥ 3μ/(8n) at cost exp(O(n log n))); exact-arithmetic check of the counting lemma on 2686 random sets. H2 **VALID** (exponent 2): arcs of length ≥ ℓ give
  the progression condition at scale ℓ/(2n), and one step over whole sections gives exp(cL(L + log(1/ℓ))), L = log(12/μ).
- Hostile audit B (bc-3808fd3b…, `audit_hostile_B.md`, md5 f9e43a3d…), finished 15:58 PT: overall **VALID WITH FIXES**, no mathematical gap. VALID:
  Lemma B1 (sharp — equality attained; an exhaustive check of 329 million small cases found no violation), Lemma B2, Proposition B3, **Theorem B**
  (κ* ≤ 3 exactly, κ* being an infimum; log D ≤ C log³ log log with random constants; constants and recursion re-checked numerically; the log log factor
  is built into this recursion), Corollaries B3′, B5, Theorem B4, the reduction remark. VALID WITH FIXES: Corollary B4′ complements but does not
  generalise paper Lemma 7.3 (which allows arbitrarily short arcs); Remark B6's conclusions hold only for b = 0. Wording: §7.2 "superseded" →
  "sidestepped"; §7.4(d) the small-exceptional-set Turán lemma is known only for integer frequencies. Novelty: Theorem B, Lemma B1 (the dual of
  Nazarov's 1993 Lemma 3.4), Theorem B4 NEW AS FAR AS WE CAN TELL; Theorem B answers paper Problem 8.1 ("Is κ* ≤ 3?").

## Coordinator's verdict, second pass (15:58 PT)
**VERIFIED (hostile audit + blind reconstruction):** **Theorem B** — κ* ≤ 3: for every Rademacher Fourier series f, small random constant b and
measurable E with μ(E) = μ, ∫_Q|f|² ≤ exp(C log³(2/μ) max{1, log log(2/μ)}) ∫_E|f − b|², hence (DI_κ) for every κ > 3 (answering paper Problem 8.1);
**Lemma B1** (sharp gain count: black-interval losses proportional to μ(E)); **Theorem B4** (exponent 2 for sets whose sections are unions of arcs of
length ≥ μ^C). Fixes: Corollary B4′ scope, Remark B6 (b = 0 only), two wording fixes; the statement needs b a small random constant and max{1, log log}
(blind reconstruction). NEW AS FAR AS WE CAN TELL. **N080 PARTIAL (stronger): 2 ≤ κ* ≤ 3**; open: the sharp value, (DI₃) exactly, Problem DL without
the log log factor. Paper: version 2 of `paper/rademacher-exponent/`.
