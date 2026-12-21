# AUDIT — packing-cantor-sums (P058-Q4 / N191)

## Claims under audit (constructor A, finished 2026-12-08 05:13 PT; `constructor_A.md`)
- Proposition 2.1: P^s_0(C_a+C_b) ≤ 4·8^s (finiteness). Proposition 3.1: s = 1 ⇒ P^1(C_a+C_b) = 0 for every pair (Eroğlu 2007 Thm 2.13; P^1 ≤ Lebesgue =
  ℋ^1 on ℝ), so the printed question (d_a + d_b ≤ 1) is negative on the critical line. Proposition 3.2: rational ratio ⇒ P^s = 0 [conditional on Peres–Shmerkin
  2009 + Falconer 1989].
- Lemmas 4.1, 4.2: finite liminf of r^{−s}C_ν(r) (or tightness of overlap counts) ⇒ P^s > 0.
- **Theorem A / Corollary A**: for every a and Lebesgue-a.e. b with d_a + d_b < 1 (hence a.e. pair), P^{d_a+d_b}(C_a+C_b) > 0 (C_a + b^m C_b ⊂ C_a + C_b is
  transversal in b for every digit sequence).
- §6: exact reduction of the fixed-pair problem to a weighted shrinking-target sum along the rotation by α = log a/log b (Lemma 6.1); very Liouville α ⇒
  sup_n E(a^n) = ∞ (Prop. 6.4); missing lemma ML (liminf_n a^{−ns}C_ν(a^n) < ∞) / ML-E.

## Launched (2026-12-08 05:15 PT)
- Hostile audit (all claims + literature): bc-d4c42855… → `audit_hostile.md`.
- Blind reconstruction, level 1 (V1 = 2.1, V2 = 3.1, V3 = 4.1, V4 = Theorem A + Corollary A, V5 = Prop. 6.4): bc-4d4edaef… → `blind_reconstruction.md`.
- Constructor B (fixed pair: badly approximable / Diophantine α): bc-d994035a… → `constructor_B.md`.

## Hostile audit (bc-d4c42855…, `audit_hostile.md`), finished 2026-12-08 05:48 PT — recorded by the coordinator
No fatal error; **overall VALID WITH FIXES**. VALID: Propositions 2.1, 3.1 (Eroğlu's Thm 2.13 has no dimension or irrationality hypothesis), 3.2, Lemmas 4.1, 4.2,
**Theorem A** (every constant in (5.1), the measurability steps and the inclusion C_a + b^m C_b ⊂ C_a + C_b checked; independent numerics put the b-average near
107, far below C_A ≈ 1.25·10⁷), **Corollary A**, Lemmas 6.1, 6.2 and the ML/ML-E reduction. VALID WITH FIXES: Proposition 6.3 must require k ≥ 0 in N(r)
(j = 0, k = −1 occurs, e.g. a = 0.1, b = 0.499); Proposition 6.4 must assume α irrational and take j₁ ≥ 1. Novelty: Theorem A and Corollary A NEW AS FAR AS WE
CAN TELL but routine — they combine the transversality method of Peres–Solomyak 1998 with Peres–Simon–Solomyak 2000 (self-similar sets of zero Hausdorff and
positive packing measure); the write-up must cite both and Orponen 2013. Propositions 2.1–3.2 and Lemmas 4.1–4.2 standard; §6 new but elementary. The fixed
irrational pair remains open.
Status: hostile passed.

## Blind reconstruction, level 1 (bc-4d4edaef…, `blind_reconstruction.md`), finished 2026-12-08 05:50 PT — recorded by the coordinator
- V1 (Prop. 2.1) **VALID**, even P^s_0(C_a+C_b) ≤ 4^{1+s}. V2 (Prop. 3.1) **VALID** (Eroğlu Thm 2.13 applies, no dimension hypothesis: ℋ^1 = 0 ⇒ Lebesgue 0 ⇒
  P^1 = 0). V3 (Lemma 4.1) **VALID once ν ≠ 0** is added (the zero measure is a trivial counterexample as stated).
- V4 (Theorem A, Corollary A) **VALID as stated**: the bound holds for all r > 0 with a constant of order 2^m (m(1−2b₂) ≥ 4 makes b ↦ b^m(Y_b − Y′_b) strictly
  monotone); the a.e.-(a,b) corollary needed a measurability fix, supplied in the file.
- V5 (Prop. 6.4, Liouville obstruction) **INCONCLUSIVE**: proved only under limsup log(1/‖qα‖)/(q·2^{(1+α)q}) = ∞; the reconstructor's block mechanism gains only
  a factor 1 + 2^{1−q−p} per near-coincidence level. (The constructor's proof uses the corner-spike lower bound Lemma 6.2(b) / Prop. 6.3, which the level-1
  statement did not include; the hostile audit found it VALID WITH FIXES.) → level-2 blind check of §6 launched.

## Coordinator's verdict (2026-12-08 05:50 PT)
**VERIFIED (hostile audit + blind reconstruction): Theorem A and Corollary A** — for every a and Lebesgue-a.e. b with d_a + d_b < 1 (and for a.e. pair),
P^{d_a+d_b}(C_a + C_b) > 0; **Proposition 3.1** — on the critical line d_a + d_b = 1, P^1(C_a + C_b) = 0 for every pair (so the printed range "≤ 1" is negative
there); Proposition 2.1 (finiteness, even ≤ 4^{1+s}); Lemma 4.1 (with ν ≠ 0). Proposition 3.2 (rational ratio) conditional on cited results, hostile-checked.
Not yet blind-verified: Lemma 6.1, Lemma 6.2, Propositions 6.3, 6.4 (level-2 check running). Credit: Theorem A new AFAWCT but routine (Peres–Solomyak 1998 +
Peres–Simon–Solomyak 2000; cite Orponen 2013). **N191 PARTIAL**: the fixed irrational pair remains open.
- Launched 05:52 PT: blind reconstruction E, level 2 (E1 = Lemma 6.1, E2 = Lemma 6.2, E3 = Prop. 6.3 with k ≥ 0, E4 = Prop. 6.4 with α irrational, j₁ ≥ 1): bc-47a606d2… → `blind_reconstruction_E.md`; paper writer bc-b68b0dce… → `paper/packing-cantor-sums/`.

## Blind reconstruction E, level 2 (bc-47a606d2…, `blind_reconstruction_E.md`), finished 2026-12-08 06:06 PT — recorded by the coordinator
All four claims **VALID** with complete own proofs (statements of the key lemmas given, proofs not):
- E1 (Lemma 6.1, exact decomposition) VALID; fix: the support statement for Γ holds only for λ ≥ 0 (fails e.g. at a = b = 1/5, λ = −3/2, ρ = 2; negative λ
  never used); sharper remainder R < 3/(2(1−2b)) + 1/(2(1−2a)(1−2b)).
- E2 (Lemma 6.2, corner spike) VALID, even g > 1/9; only ρ ≤ 1/4 needed.
- E3 (Prop. 6.3, with k ≥ 0) VALID, even E(r) ≥ N(r)/32.
- E4 (Prop. 6.4, α irrational, j₁ ≥ 1) VALID (one denominator q with very small ‖qα‖ and an arithmetic progression of step q).
Numerics: the E1 decomposition matches exact enumeration of digit-truncated variables to machine precision (evidence only).
**Coordinator: §6 (Lemma 6.1, Lemma 6.2, Propositions 6.3, 6.4) VERIFIED (hostile audit + blind E, level 2).** Paper: keep the fixed-pair section (with the λ ≥ 0
fix; the better constants may be used with their proofs).

## Constructor B (bc-d994035a…, `constructor_B.md`), finished 2026-12-08 06:18 PT — recorded by the coordinator (not audited)
No positivity for an explicit pair or a Diophantine class. Claimed (unaudited): (i) for every pair and dilation λ, the δ-truncated s-energy is O(log 1/δ) plus
an orbit average of one fixed function, infinite on a dense set (so equidistribution alone cannot reach λ = 1; gives the log-energy bound for a.e. λ);
(ii) for badly approximable α all coarse scales are controlled at every starting point, reducing the log-energy bound to one condition on long-lived
near-coincidences of the two Cantor scalings (missing lemma SNR: weighted lifetimes of sparse near-relations a^jX ≈ b^kY, j ≤ N, total O(N) infinitely often;
SNR ⇒ P^s > 0 for badly approximable α); (iii) single sparse digit relations are harmless for Diophantine α, and for algebraic a, b any finite family costs
O(log N) (Baker–Wüstholz); (iv) a model measure with the same local structure violates the condition (growth N²), so no soft argument works. Numerics:
golden-mean pairs flat up to N = 2^{20}. Decision: not audited (no change of status; the paper uses the verified material only); the file stays as the
attack record for the fixed-pair problem.


## Constructor C (bc-4aa15d2b…, `constructor_C.md`, commit 5aa1e80d, md5 f778a567), continuation run 2026-12-20/21
Claims:
- Theorem C1: the paper's Theorem 5.1 for Ahlfors-regular parameter measures of dimension β > σ₊.
- Corollaries C1' and C1'': H^{δ_K}-a.e. ratio with partial quotients ≤ K in (0, δ_K/d_a − 1) gives P^s > 0; the set of b with
  badly approximable ratio and P^s > 0 has Hausdorff dimension 1.
- Lemma C1-loc and Corollary C1‴: a computable badly approximable ratio with P^s > 0.
- Theorem C1-box; Corollary C1-exc (conditional on (Reg_β)).
- The SNR analysis: Propositions C1.2–C1.4, Corollary C1.2', Lemma C4.1.
- Not proved for any explicit pair; the golden pair a = 1/8, b = 8^(−φ) stays open.

### Hostile audit C (bc-0b6a4264…, `audit_hostile_C.md`, md5 5731b1b6), finished 2026-12-20 21:58 PT — recorded by the coordinator
**No claim invalid, no fatal gap.**
- Verdicts:
  - VALID: Theorem C1, fact (F), C1', the a = 1/8 instances (δ₂ = 0.5312805, δ₃ = 0.7056609 recomputed), C1'', C1-loc, C1-box,
    C1-exc (as a conditional statement), (Reg_β) for uniform Cantor sets, C1.2, C1.2', C1.4 and C4.1.
  - C1.3: VALID; one sentence on uniformity needed.
  - **C1‴: VALID WITH FIXES.**
- Required fixes for C1‴:
  - R1: the acceptance test may not halt in a gray zone. Use a soft two-sided test, or dovetail over the cylinders.
  - R2: replace exact real comparisons by rational safe bounds.
  - R3: define r₀.
  - R4: state that L, Z₀ and the bounds for Λ, Λ' and C₈ are hard-wired constants.
- Recommended: N1–N5 (drop π ≤ π̄ and "S closed"; |k − k'| ≤ N_* − 1; precise references for (F) and δ_K; cite PSS Prop. 1.3,
  Kaufman, Falconer, Peres–Schlag Thm 5.12; uniformity in C1.3).
- Novelty: NEW AS FAR AS WE CAN TELL for C1, C1-box, C1', C1'' and C1‴. No specific irrational pair, and no pair with badly
  approximable ratio, was known to have P^s > 0. The closest result is Peres–Simon–Solomyak, Israel J. Math. 117 (2000), Prop. 1.3
  (projections). The method is routine; the new point is the localisation to T_k(A).
- Status: hostile audit passed. C1‴ will be revised (fixes R1–R4) by the constructor. Awaiting blind reconstruction C
  (bc-6c499663…, level 1, R1–R4 of `blind_statements_C.md`).

### Blind reconstruction C (bc-6c499663…, level 1, `blind_reconstruction_C.md`, md5 870eb6bd), finished 2026-12-20 22:08 PT — recorded by the coordinator
All four claims reconstructed with independent proofs; the forbidden files were not opened.
- R1 (Theorem C1): VALID. Different route: (L) enters only through a box-counting bound N(supp π, ρ) ≲ ρ^(−β), combined with a
  count of the admissible windows T_k(A) met by an interval of length ρ.
- R2(a) (Corollary C1'): VALID. The case a = 1/8, K = 3 needs δ₃ > 0.5971; the blind proves δ₃ ≥ 3/5 in exact rationals (Lemma G),
  so this instance does not rest on the numerical value of δ₃.
- R2(b) (Corollary C1''): VALID, via Jarník's dim_H Bad = 1 and the bi-Lipschitz map α ↦ a^(1/α).
- R3 (Corollary C1‴): VALID WITH FIXES. It needs E_K ∩ (0, δ_K/d_a − 1) ≠ ∅. The constructor's statement already has this; the brief
  omitted it. Without it the claim fails (a = 49/100, K = 2). The blind's algorithm uses exact rational certificates and a uniform
  bound ∫F_r dπ_w ≤ M₀ μ_w over cylinders.
- R4 (Theorem C1-box): VALID (Proposition Q).
- Literature: no earlier positivity result for any specific pair. Peres–Simon–Solomyak, Israel J. Math. 117 (2000), Prop. 1.3,
  gives P^s(C_a + λC_b) > 0 off a set of λ of dimension ≤ s, but nothing at λ = 1.
- Status: blind passed. The coordinator's verdict waits for constructor C version 2 (audit fixes R1–R4 for C1‴).

## Coordinator's verdict on constructor C (2026-12-20 22:13 PT)
**VERIFIED (hostile audit C + blind reconstruction C):**
- Theorem C1: the paper's Theorem 5.1 for Ahlfors-regular parameter measures of dimension β > σ₊.
- Corollary C1': H^{δ_K}-a.e. ratio in F_K ∩ (0, δ_K/d_a − 1) gives P^s(C_a + C_b) > 0; for a = 1/8, a.e. α ∈ E₃.
- Corollary C1'': for every a, the set of b with badly approximable log a/log b and P^s > 0 has Hausdorff dimension 1.
- Corollary C1‴: a computable badly approximable ratio with P^s > 0, assuming E_K ∩ (0, δ_K/d_a − 1) ≠ ∅.
  - Version 2 algorithm: halting soft test, rational certificates.
  - The blind proved the statement independently with its own certified algorithm.
  - The auditor CONFIRMED the version 2 text (2026-12-20 22:19 PT, `audit_hostile_C.md` §10): C1‴ VALID.
- Theorem C1-box: a Frostman bound plus a box count at one parameter scale.

Credit: new as far as we can tell (both checks). The method is routine (the transversality argument for Ahlfors-regular
parameter measures). The closest result is Peres–Simon–Solomyak, Israel J. Math. 117 (2000), Prop. 1.3.

Audited only (not blind-checked; not put on the sheet): the SNR analysis (Propositions C1.2–C1.4, Corollary C1.2'), Lemma C4.1,
(Reg_β) for uniform Cantor sets. Corollary C1-exc is conditional on (Reg_β).

**N191 stays half (stronger).** Sheet item (7) added. The explicit pairs remain open (golden pair a = 1/8, b = 8^(−φ)).
