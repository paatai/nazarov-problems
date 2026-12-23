# AUDIT — target quasisymmetry-scale (P034-Q3, problem N083)

## Claims under audit (constructor A, finished 2026-12-07 15:07 PT; `constructor_A.md`)
- Theorem A: question (b) YES — for every c < j_{0,1} ≈ 2.405 and large n, a spherical harmonic u_n vanishing at the north pole with positive set
  covering at most 17/log n ≤ 35/log λ_n of the cap of radius c/n (NPS's transplanted example; new estimate via an exact transmutation formula with
  polynomial kernel and a contour avoiding the region where the NPS function is huge).
- Proposition B, Corollary B′: no harmonic is ≤ 0 on a cap of radius > ϑ_{n,1} (≤ j_{0,1}λ^{−1/2}); thin-vein sign patterns impossible beyond 2ϑ_{n,1} + w/2.
- Lemma 6.1: beyond the wavelength the centring at a zero costs a factor 2 in radius and 4 in the constant.
- Open: question (a) for c ≥ j_{0,1} and r√λ → ∞ (missing lemma V / L_K: NPS-type entire functions approximating a function holomorphic on a slit disc
  outside a thin half-strip — would give every c < π).

## Launched (2026-12-07 15:07 PT)
- Hostile audit (all claims + literature): bc-4a01d76d… → `audit_hostile.md`.
- Blind reconstruction, level 1 (`blind_statements.md`: Q1 = Theorem A, Q2 = Prop. B + Cor. B′, Q3 = Lemma 6.1): bc-b7b870e6… → `blind_reconstruction.md`.

## Blind reconstruction, level 1 (bc-b7b870e6…, `blind_reconstruction.md`), finished 2026-12-07 15:46 PT — recorded by the coordinator
From `blind_statements.md`, `NOTE.md` §§1–3 and the NPS source only, own proofs. **Q1, Q2 VALID WITH FIXES; Q3 INVALID as written, corrected version VALID**:
- Q1 (Theorem A): as written in the blind statement, vacuous (u_n ≡ 0) or, with u_n ≢ 0, false for ALL r ≤ c/n at once (ratio → ½ as r → 0 at a regular
  zero). Proved instead: for each r ≤ c/n there is a nonzero u_{n,r} vanishing exactly at 𝐧 with ratio ≤ 3/log n; one u covers [c/(8n), c/n] within
  17/log n. Hence **question (b) is YES for every c < j_{0,1}** (bending the path of a polynomial-kernel transplantation formula; c < j_{0,1} keeps the
  background −P_n below −J_0(c)/2).
- Q2 (Proposition B, Corollary B′): both assertions hold, in fact ϑ_{n,1} < j_{0,1}/(n + ½); the strip consequence needs r ≤ π/2 (fails for caps larger
  than a hemisphere).
- Q3 (Lemma 6.1): the blind statement had the radii swapped and is false (zonal counterexample for every n); the corrected version — ratio on B(x, 2s)
  ≤ ε ⇒ some zero y with ratio(B(y, s)) ≤ 4ε — is proved.
Coordinator's check: the Q1 and Q3 problems are transcription errors of the blind statements. `constructor_A.md` Lemma 6.1 is exactly the corrected
version (ratio(f, B(x, 2s)) ≤ δ < ¼ ⇒ a zero y ∈ B(x, s) with ratio(f, B(y, s)) ≤ 4δ), and the constructor's ledger (`NOTE.md` C2) states Theorem A with
"u_n depending on r". The genuine fix to the constructor's text: Corollary B′ needs r ≤ π/2.
Status: Q1–Q3 blind-verified in the constructor's (corrected) form; hostile audit (bc-4a01d76d…) running.

## Hostile audit (bc-4a01d76d…, `audit_hostile.md`), finished 2026-12-07 15:49 PT — recorded by the coordinator
No fatal error. **Theorem A VALID** (every inequality and constant of §4 re-checked: uniformity in n and r, the role of c < j_{0,1}, u_n(𝐧) = 0, the
stereographic area step, the DLMF identities); Lemmas 2.1–2.3, 3.1–3.3, Remarks 2 and 4, Proposition B, Corollary B′, Lemma 6.1 VALID; §6 constraint (ii)
VALID WITH FIXES. Fixes (none changes an inequality or a constant): F1 state u_n ≢ 0 (needs ρ > 1; one sentence); F2 tag Remark 3 [heuristic]; F3 Lemma 6.1
area identity needs 2s ≤ π (the lemma holds for all s ∈ (ϑ_{n,1}, π]); F4 precise formulation of constraint (ii), whose informal corollary ("the off-vein
limit must be non-smooth") ignores b ≡ 0; F5 add classical (Bauer–Peschl, Vekua transmutation) and recent references; F7 the blind statement Q3 had
Lemma 6.1 backwards. Independent numerics (ball arithmetic, evidence only): formula (4.1) to 1e−45; the sign pattern reproduces for n = 600–4000 and fails
for c > j_{0,1}, as predicted; the path bound (P3) holds with a fourfold margin.
Literature: Theorem A new as far as we can tell; closest known: Muirhead–Wigman 2026 (a fixed, uncentred sign imbalance at radii C/√λ to λ^{−1/4}/C),
which neither implies nor is implied by Theorem A; transmutation classical; contour deformation also in an unrefereed 2026 preprint in another setting;
Proposition B folklore.

## Coordinator's verdict (2026-12-07 15:49 PT)
**VERIFIED (passed hostile audit and blind reconstruction): Theorem A — question (b) of NPS §7.2 is YES for every c < j_{0,1}** (ratio ≤ 17/log n ≤ 35/log λ_n
on B(𝐧, c/n), u_n ≢ 0, u_n(𝐧) = 0, n ≥ n₀(c); for each r ≤ c/n a nonzero u_{n,r} with ratio ≤ 3/log n), with Proposition B (ϑ_{n,1} < j_{0,1}/(n + ½);
Corollary B′ for r ≤ π/2) and Lemma 6.1 (in the constructor's form). Apply F1–F5 and the r ≤ π/2 restriction in the paper.
Open: question (a) (slowest admissible decay; radii c/n with c ≥ j_{0,1}; radii ≫ λ^{−1/2}). **N083 = PARTIAL in repo** (the wavelength-scale yes/no question is
settled; the optimal-scale question is open).

## Constructor B (bc-44cf173a…, `constructor_B.md`, finished 2026-12-08 03:26 PT) — claims under audit
Theorem B (k = 1): every c < j_{1,1} ≈ 3.832 — for each r ≤ c/n a nonzero u ∈ 𝓗_n with u(𝐧) = 0 and ratio ≤ 4.04/log n ≤ 8.1/log λ_n (background ∝ −|J_1(|Y|) sin φ|
from an entire jump function S ≈ sgn Im ζ glued from erf); Theorem B_k: k diameters reach every c < j_{k,1}, ratio ≤ 4.04k/log n; Corollary C: (b_c) for EVERY c > 0
with C = 8.1k(c) ≍ c; Corollary D: radii c_n/n, c_n → ∞, ratio ≤ 4.04 log log n/log n → 0 (not a fixed C); obstructions: Corollary 5.4 (star patterns: each
j_{k,1} sharp for its pattern; Barta-type) and Proposition 5.5 (fixed backgrounds cannot pass j_{0,1} unless b ≡ 0). Open: question (a) with a fixed C (needs a
dense vein network of width O(1/log n)); no lower bound growing with K at radius K/n.

## Launched (2026-12-08 03:26 PT)
- Hostile audit B (every claim + literature): bc-60badcb4… → `audit_hostile_B.md`.
- Blind reconstruction B, level 1 (`blind_statements_B.md`: W1 = Thm B, W2 = Cor C (Thm B_k), W3 = Cor D, W4 = Cor 5.4, W5 = Prop 5.5): bc-3d75b47c… →
  `blind_reconstruction_B.md`.

## Blind reconstruction B, level 1 (bc-3d75b47c…, `blind_reconstruction_B.md`), finished 2026-12-08 04:01 PT — recorded by the coordinator
All five claims VALID with complete own proofs: W1 (u = T_n[it·S(ρt/ε)], ρ = ½ log n; the entire S is within 32β_K/(1 + |w|) of the sign function outside a strip of
width π; background −2F_{n,1}|Im z| negative on the whole cap since c < j_{1,1}; ratio ≤ 4(1 + ε²)/log n); W2 (k-fold product; large values near the origin absorbed by
c²/ρ²; the 8.1/log λ_n form needs n ≥ 51, covered by n₀); W3 (diagonal argument over W2); W4 (Barta's inequality on a shifted sector; stronger explicit bound
c·sinc(c/n) < w/sin(α/2) + j_{π/α,1}); W5 (the L¹ limit solves Δb + b = 0 and is ≤ 0; Green's identity against J₀). Numerics: actual harmonics change sign exactly at
j_{1,1} and j_{2,1}.
Status: blind B passed.

## Hostile audit B (bc-60badcb4…, `audit_hostile_B.md`, audited `constructor_B.md` v2 and `code_B/`), finished 2026-12-08 04:13 PT — recorded by the coordinator
No fatal error; **overall VALID WITH FIXES**. Correct as written: Lemmas 1.1, 1.2, 4.1, Proposition 3.1, Theorem B, Theorem B_k (every constant and condition,
uniform in r ≤ c/n), Corollary C, Lemma 5.1, the statement of Proposition 5.5. Required fixes (all minor, fully specified in `audit_hostile_B.md` §5; none affects
a main result): F1 Lemma 5.2 and Proposition 5.3 are false as stated (counterexample n = 2, c = 6): replace n > c/π by n > c/√6 (or use a_n = (n/c) sin(c/n));
F2 Corollary D: replace the step "≤ 4.04(c_n+1)/log n ≤ 4.04 log log n/log n" by "≤ 4.04k_n/log n ≤ 4.04 max(1, log log n)/log n"; F3 Lemma 2.1 must state that S
is odd (used in §4), and the gluing-length remark is corrected; F4 Corollary 5.4(ii) misses the case where the largest gap between rays exceeds π (add it or
restrict); F5 the `code_B` docstring (the ∂̄ correction is ≈ 10⁻⁵, not < 10⁻¹⁰; the code uses the surrogate s); F6 §3 Remark (2) wording; F7 Proposition 5.5:
the regularity hypothesis is automatic and the "kinked limit" alternative cannot occur (replacement sentence given); F8 numerics are evidence for k = 1, 2 only
(n₀(k, c) at least doubly exponential for k ≥ 3); cosmetic: list n log n ≥ 202 among the conditions defining n₀(c). Numerics: independent recomputation with
certified signs reproduces the k = 1, 2 tables; sign transitions at j_{1,1} and j_{2,1}. Literature (54 citing works of NPS screened; targeted searches):
Theorems B, B_k, Corollaries C, D NEW AS FAR AS WE CAN TELL; jump function / ∂̄-gluing / transplantation partly known (NPS §6.1–6.2, first pass); Lemma 5.1
KNOWN (Barta 1937); Proposition 5.3, Corollary 5.4 new AFAWCT but routine (Barta + sector eigenvalues); Proposition 5.5 partly known (standard ingredients).

## Coordinator's verdict on the second pass (2026-12-08 04:13 PT)
**VERIFIED (passed hostile audit B and blind reconstruction B): Theorem B** (every c < j_{1,1}: for each r ≤ c/n a nonzero u ∈ 𝓗_n with u(𝐧) = 0 and ratio
≤ 4.04/log n ≤ 8.1/log λ_n), **Theorem B_k / Corollary C** ((b_c) for EVERY c > 0, with C = 8.1k(c), k(c) = least k with j_{k,1} > c, so C ≍ c), **Corollary D**
(with F2: radii c_n/n with c_n → ∞, ratio ≤ 4.04 max(1, log log n)/log n → 0; not a fixed C), the obstructions **Proposition 5.3 / Corollary 5.4** (with F1, F4;
each j_{k,1} sharp for its star pattern) and **Proposition 5.5** (with F7). N083 stays PARTIAL: question (a) with a fixed C at radii ≫ 1/n, and the slowest
admissible decay, remain open. Apply F1–F8 and the cosmetic item in paper version 2.

**Note (15:59 PT, 22 December 2026).** Question (a) of N083 has been answered since, in `targets/local-asymmetry-sharp/` (hostile audits A, B and blind reconstructions A, B): the wavelength is the slowest possible scale. So N083 is solved; "stays PARTIAL" above is the state of 8 December 2026.
