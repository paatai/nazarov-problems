# Hostile audit 2 — target `weak-boundedness` (N036 / P030-Q2)

Object audited: `constructor_A.md`, version 4 (2026-12-07), **§5 (Example S′), §5.1 (Example R′), §6.1 (Lemma Q and the
upper bound), §6.2 (Example R)**, together with every ingredient of §0–§4 that these sections borrow. Conventions: `NOTE.md` §2
(version 1.1). A first hostile auditor covers §1–§4; I did not read that report (independence). Scratch code:
`code_audit2/` (evidence only).

Status of this file: DRAFT 1 (08:08 UTC); sections are filled in as the audit proceeds.

## 0. Borrowed ingredients (checked to the extent §5–§6 use them)

Notation: B^ε(f,f') = ∫∫ f'(t) f(u) K₁(t,u) 1_{|t−u|>ε} du dt is the 1D form, so P_ε(E,F) = B^ε(f_E, f_F) up to the
offset error of (4.1); K₁ symmetric ⇒ B^ε symmetric.

* Lemma 4.1 (periodisation): checked. Σ_n θ_j(s+n2^{−j}) = 2^j Σ_n[g(2^js+n) + g(−2^js−n)] = 2^{j+1}.
* Lemma 4.3 (for the kernel with amplitudes c_i): checked line by line.
  (a) per scale ≤ 2[2/(π2^{Mi}) + 2·2^{2−Mi}] ≤ 18·2^{−Mi}; only scales with 2^{−Mi} < (8/5)|J| act; Σ ≤ 2.04|J| (M ≥ 6) ⇒ 37|J|.
  (b) per acting scale ≤ 4 min(‖f‖₁,‖f'‖₁) (uses |c_i| ≤ 1, 0 ≤ f,f' ≤ 1); in fact the proof gives 4·#(acting scales)·min.
  (c) per scale ≤ 2^{5−Mi} (generous: the true count gives 2^{4−Mi}); ⇒ 66ℓ.
* Lemma 4.4 (offset) and (4.1): checked. Cross-layer kernel difference ≤ Σ_i 2^{Mi}·2·‖g'‖2^{Mi}·2η on |t−u| < 2^{1−Mi};
  total ≤ 64‖g'‖η2^{Mk} ≤ ‖g'‖·min. Truncation mismatch only for ε ≥ 2^{−Mk}/4 (else both kernels vanish there), u-measure
  ≤ 8η²/ε, |K|,|K₁| ≤ 8/ε ⇒ ≤ 64η²ε^{−2}·min ≤ min. In fact the error in (4.1) is ≤ (‖g'‖+1)·min(μ₀(E∩U),μ₀(F∩U)) (each of
  the two cross pieces is bounded by the mass of one fixed layer piece) — slightly better than stated; not needed.
* CZ verification of §4.1: checked (closures of the supports of different (k,i) terms are disjoint, so the gradient bound
  |∇K| ≤ 2·2^{2Mi}(‖ζ'‖+2π+2‖g'‖) ≤ 8(‖ζ'‖+2π+2‖g'‖)|x−y|^{−2} holds pointwise; mean value theorem on [x,x'] gives the
  Lipschitz CZ condition with constant 32(‖ζ'‖+2π+2‖g'‖), uniformly in k).
* Lemma 4.2 (main term): used by S′ for ¬(W3), ¬(W4)_a; it belongs to auditor 1's scope. Its step (3) (conditional
  expectation of c_i given all block digits) is reused in Lemma R1; I re-derived step (3) (see §4 below) and it is correct.

## 1. Example S′ (§5)

(to be completed)

## 2. Example R′ (§5.1)

(to be completed)

## 3. Lemma Q (§6.1) and the upper bound

(to be completed)

## 4. Example R (§6.2)

(to be completed)

## 5. Numerics (evidence only)

* `code_audit2/lemmaQ_dp.py` (10 s): exact (floating-point) dynamic programme for E[Σ λ_iθ_{i−1}d_i] of the Lemma Q
  construction, via the reduction (½)d²√r Σ_{m} Σ_w q_m(w)[B1(w) − b(w)A0(w)], and an independent Monte Carlo of the raw sum.
  n = 1024: 0.015085 (MC 0.0179 ± 0.0027); n = 2048: 0.023193 (MC 0.0297 ± 0.0056); n = 4096: 0.032011. Claimed lower bound
  7·10^{−4}n^{1/4}: 0.00396, 0.00471, 0.00560. Upper bound 1 + ½(1+2√n)^{1/2}: 5.03, 5.78, 6.68. P(τ ≤ n) ≈ 1.2·10^{−4}
  (bound 2e^{−8} = 6.7·10^{−4}).

## 6. Verdicts

(to be completed)
