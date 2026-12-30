# AUDIT — target leja-complex (P129-Q1, problem N162)

## Claims under audit (constructor A, finished 2026-12-07 11:19 PT; `constructor_A.md`)
- Lemma 1 (Möbius covariance of the AN ratio with one-signed exponents), Lemma 2 (antipodal transfer: I_τ(y) ≤ I_τ(φy) for the antipodal Cayley map).
- Theorem A: AN bound with the real exponent κ for antipode-free regular compact subsets of circles; Corollary A2: arcs of angle < π give
  Λ_n = O(n^{1+2κ}), O(n^{13/4}) for Leja (O(n^{2.261}) conditional on Pouchol's unrefereed exponent).
- Proposition 4.1 (separated complex Key Lemma on circles) and Theorem B: polynomial Λ_n (exponent 2κ, AN form) for every regular compact subset of a
  circle, including τ-Leja on 𝕋.
- Theorem C: Leja sequences on 𝕋 ⊂ K ⊂ closed disc with x_0 = a ∈ 𝔻 have polynomial Λ_n (exponent A(a)).
- Proposition 7.4: the AN-form Key Lemma fails in ℂ (Sudler-product identity [proved]; growth I_1 ≈ q^{0.9} [numerical]).
- Open: the separated complex Key Lemma CKL_sep beyond lines and circles (would give (P) for every regular K).

## Launched (2026-12-07 11:19 PT)
- Hostile audit (all claims + literature): bc-8ceab67e… → `audit_hostile.md`.
- Blind reconstruction, level 1 (`blind_statements.md`: L1 = Lemmas 1–2, L2 = Thm A + Cor. A2, L3 = Prop. 4.1 + Thm B, L4 = Thm C, L5 = Prop. 7.4
  identity): bc-f127e80c… → `blind_reconstruction.md`.

## Hostile audit (all claims + literature; bc-8ceab67e…, `audit_hostile.md`), finished 2026-12-07 11:49 PT — recorded by the coordinator
**No fatal error.** 15 claims VALID, 6 VALID WITH FIXES, 0 INVALID; every proof step and constant checked (2.6, 50π, 17π, Theorem C's exponent);
numerics re-run independently and reproduced exactly; nothing numerical is used as proof. VALID: (R1), (R2) in ℂ, KL_ℝ(κ_AN), Lemmas 1–3,
Theorem A, Corollaries A1, A2 (W2: non-degenerate arcs), Theorem B, Corollaries B1, B3, Theorem C (1)–(3), Propositions 7.3, 7.4 (Sudler
identity). Fixes: F1 — Proposition 4.1 is false for q = 1 (Δ unconstrained): add q ≥ 2 (Theorem B unaffected); F2 — Corollary B2 and Proposition
7.1 need the citation Carleson–Totik 2004, Thm 1.7 and pp. 562–563 (valid in ℂ) for "uniformly perfect ⇒ Hölder Green function"; F3 — cite
Pouchol arXiv:2607.01836v2, Lemma 1.1 and Remark 1.1 (every use correctly tagged conditional); F4 — Proposition 7.2 "equivalent" only up to
(A, C) ↦ (3A, 9^A C); F5 — Proposition 7.4: "the AN form fails" is [numerical] (only the identity is proved); F6 — `NOTE.md` C2 and the
constructor's §0/§9 overclaim "polynomial for every regular K" (it is for regular compact subsets of a circle). Literature: polynomial bounds
for τ-Leja on 𝕋, circular arcs, unions of arcs, Cantor subsets of circles, and the disc with x_0 ∈ 𝔻 ∖ {0} are new as far as we can tell (only
subexponential results: Taylor–Totik, Andrievskii, Totik 2023); the Möbius distance identity is classical, its one-signed use for the AN ratio
new as far as we can tell.

## Blind reconstruction, level 1 (bc-f127e80c…, `blind_reconstruction.md`), finished 2026-12-07 11:52 PT — recorded by the coordinator
From `blind_statements.md`, `NOTE.md` §§1–3 and [AN] only, own proofs. **L1, L2, L4 VALID; L3 VALID WITH FIXES; L5 identity VALID**:
- L1 (Lemmas 1–2): the Möbius distortion identity and a count of how often each point serves as reference give e_i ≥ 0, Σe_i = q − 1; the
  antipodal transfer follows.
- L2 (Theorem A, Corollary A2): pole at the antipode of y_0, then the real Key Lemma; own proof of G(δ) ≤ √(6δ/r)/sin(Θ/4) for arcs.
- L3 (Proposition 4.1, Theorem B): false as written for q = 1 (needs q ≥ 2, as hostile F1); the pole is chosen by a Voronoi argument; constants
  improve to (2/τ²)(32r²/Δ²)^κ and (2/τ²)(√65·D²/Δ²)^κ.
- L4 (Theorem C): VALID, with a sharper exponent (1 + |a|)/(1 − |a|).
- L5 (Proposition 7.4): the Sudler identity VALID (q = 1 needs the empty composition); moreover I_1 is UNBOUNDED for the golden-ratio α, proved
  modulo one cited computer-assisted Sudler-product bound (Hauke, arXiv:2111.12974, v1; numbers not re-verified); numerically I_1 ≈ q^{0.91}.

## Coordinator's conclusion (2026-12-07 11:52 PT)
- **VERIFIED (hostile + blind):** Lemmas 1–2 (Möbius transfer); Theorem A and Corollary A2 (antipode-free subsets of circles: AN bound with the real
  exponent κ; arcs of angle < π: Λ_n = O(n^{1+2κ}), O(n^{13/4}) for Leja); Proposition 4.1 (with q ≥ 2) and Theorem B (polynomial Λ_n, AN form with
  exponent 2κ, for τ-Leja sequences on every regular compact subset of a circle, incl. τ-Leja on 𝕋, unions of arcs, uniformly perfect Cantor
  subsets — with the Carleson–Totik citation); Theorem C (Leja on 𝕋 ⊂ K ⊂ closed disc with x_0 ∈ 𝔻: polynomial Λ_n); the Sudler identity of
  Proposition 7.4. The failure of the AN-form complex Key Lemma: conditional on Hauke's computer-assisted bound (blind), numerical otherwise.
  Hostile-only: Corollaries A1, B1–B3, Propositions 7.1–7.3 (with fixes F2–F4).
- New as far as we can tell (hostile literature check): polynomial bounds for τ-Leja on 𝕋, circular arcs, unions of arcs, Cantor subsets of circles,
  and the disc with x_0 ∈ 𝔻 ∖ {0}.
- **N162: PARTIAL** — open: polynomial growth for general uniformly perfect K ⊂ ℂ (reduced to CKL_sep; next cases: two circles, analytic curves,
  τ-Leja on the disc).

## Literature correction (paper audit 2 of `paper/leja-complex`, bc-10c3727b…; recorded 2026-12-07 13:06 PT)
Irigoyen, Ann. Polon. Math. 119 (2017) 23–47 (arXiv:1411.5527), Theorem 1.3 and Corollary 1.4: Λ_N = O(N^{1+2A/ln 2}) for the images Φ(η_j) of a
disc Leja sequence (started on 𝕋) under the exterior conformal map Φ onto ℂ̄ ∖ K, where ∂K is an Alper-smooth Jordan curve. These points are in
general not Leja sequences of K, so Theorems A–C remain new as far as we can tell, but novelty statements must be restricted to Leja and τ-Leja
sequences (missed by the openness check and the hostile audit). The N162 sheet's "Previous results" is corrected.


## Hostile audit B of constructor B (concentric golden rings; 2026-12-20 22:24 PT)
Auditor: `audit_hostile_B.md` (531 lines), independent code in `code_hostile_B/`. Audited `constructor_B.md` at e0131aab
(md5 0f43b510…).

**Verdict: the main theorem survives.** Under the Sudler hypothesis (H), CKL_sep(τ;A,C) fails on C and on D̄ for every
τ ∈ (0,1] and all A, C, so `prob:ckl` has a negative answer under (H). No link of C-B2 → C-B1 → C-B4 → C-B5 breaks.

**Individual verdicts.**
- VALID: C-B3(i), C-B3(ii), C-B2, C-B5 (under (H)), C-B5′ (under (H); equivalent to C-B5 by similarity), C-B6(2), (H).
  - (H) is the paper's eq:H in the same form.
- VALID WITH FIXES:
  - target-map reformulation (F4): not all non-decreasing maps arise;
  - C-B1, the unconditional reduction: expository fix F5; the bound holds on 1926 switching sequences and on exact values for
    L ≤ 11;
  - C-B4 (F2: z(F′_m − 1) = ⌊m/2⌋; F3: "proved ρ_H" and "certified proof" overclaimed);
  - C-B6(1) (F7);
  - C-B7, numerics reproduced to every printed digit (F9, F10).
- **INVALID: C-B6(3)** and its echoes (lines 28, 181, 226): "(P) holds on D̄; CKL_sep is strictly stronger than (P)".
  - Theorem C covers τ = 1 only, with constants depending on the start.
  - Refuting the converse of prop:ckl-P on D̄ is equivalent to q:main itself.
  - The precise replacement is in audit §5.5.

**Novelty:** new as far as we can tell. **Sheet:** stays half. The disc clause should say Leja (τ = 1) with an interior start.
Add the conditional paragraph in audit §8.

Downstream, if recorded:
- mark NOTE.md C6 and constructor_A §6.4/§7 superseded;
- the paper's paragraph after prob:ckl and the localization remark after prob:curve should mention the conditional
  counterexample.

Fixes F1–F11 were sent to constructor B for version 2. The blind reconstruction of B is in flight.

## Blind reconstruction B (2026-12-20 22:33 PT)
Blind reconstructor: `blind_reconstruction_B.md` (md5 2e730dd5…, 387 lines), code in `code_blind_B/` (ALL CHECKS PASSED).

**Verdicts.** R1 VALID, R2 VALID, R3 VALID WITH FIXES. No claim is NOT RECONSTRUCTED.
- R3 fix: "strictly stronger" holds only for τ = 1 and per-sequence polynomial growth. This matches the hostile audit's
  INVALID on the overstated form.

**Main finding: (H) is not needed.**
- Binary (bit-reversal) Leja blocks of 𝕋 with centre 0 have I_1 = 2^{s(q−1)} exactly (Lemma 2.2).
- Stacking L copies on circles of radii 3^{k−L} gives I_1 between (2/3)^{L−1}I_1(w)^L and (4/3)^{L−1}I_1(w)^L (Lemma 2.4).
- With L = p: I_1 = (2/3)^{p−1}2^{p²}, D/Δ = 2^p3^{p−1} (Theorem 4.1). So CKL_sep(τ;A,C) fails on D̄ for every τ, A, C,
  unconditionally (Theorem 3.1).
- The golden-rings proof of the constructor is a second proof under (H) (Theorem 4.3).

The coordinator checked Lemmas 2.1, 2.2 and 2.4(c) line by line and found no gap.

**Next.** The unconditional claims come from inside the hunt, so they get their own checks:
- hostile audit C (the auditor of B, `audit_hostile_C.md`);
- a fresh blind reconstruction B2 from the statements-only brief `blind_statements_B2.md` (claims U1–U3).

## Constructor B version 2 (2026-12-20 22:35 PT)
- File: `constructor_B.md` v2 (md5 92caeecc…, 233 lines). Fixes F1–F11 applied.
- The invalid side claim C-B6(3) is replaced by the precise (i)–(iv) of audit §5.5. The z(F′_m − 1) index is corrected.
  The overclaims are dropped. The target-map characterisation is fixed.
- New and unaudited: an unconditional O(L²) upper bound for the golden rings (via Mestel–Verschueren). It is a side remark
  about the conditional construction and will not be recorded on the sheet.
- The auditor's confirmation of F1–F4 is requested after hostile audit C.
- **CONFIRMED (23:02 PT)** by the auditor (`audit_hostile_B.md`, section "Confirmation of version 2";
  check `code_hostile_B/v2_upper_bound_check.py`):
  - F1–F4 are applied correctly, and F5–F11 are applied.
  - The O(L²) upper bound is VALID: Zeckendorf blocks, the Sudler products of Fibonacci length bounded by Verschueren–Mestel
    (J. Math. Anal. Appl. 433 (2016)), and a factor of at most 4 per ring escape. So log I₁ = Θ(L²) under (H).
  - Residual one-line points, none blocking:
    - line 182 misdescribes the reductions (R1)/(R2);
    - line 60 should read "can give", with an example;
    - a stale print in `code_B/separation.py`;
    - a missing reference entry.
  - None of these affects the sheet. The side remark is not recorded.

## Blind reconstruction B2 of the unconditional claims (2026-12-20 22:51 PT)
Fresh blind reconstructor, statements-only brief `blind_statements_B2.md`: `blind_reconstruction_B2.md` (md5 34c11ca6…, 345 lines).
Code in `code_blind_B2/`: exact rational dynamic programming, 50-digit dynamic programming and brute force agree.

**Verdicts.** U1, U2(a), U2(b), U2(c), U3(a), U3(b) and U3(c) are all VALID. Nothing is NOT RECONSTRUCTED.
- U1 holds for every τ: I_τ(β^{(q)}) = τ^{−1}2^{s(q−1)}.
- U2(b) needs a lower bound on λ. There is an exact counterexample to the inequality at λ = 6/5; this affects neither λ = 3
  nor U3.
- U3 was checked against `def:ckl` exactly. The explicit c = 1/(2 log² 6) is valid for all p ≥ 1.

Literature: no separated planar configuration with super-polynomial I_τ, and nothing settling `prob:ckl`. One automatic
search summary claimed Andrievskii–Nazarov contains a concentric-circle counterexample; checked against the arXiv text,
the claim is false.

Awaiting hostile audit C of the same proof (blind B's §§1–5).

## Hostile audit C of the unconditional proof (2026-12-20 22:56 PT)
Auditor: `audit_hostile_C.md` (341 lines), code in `code_hostile_C/`. Audited: `blind_reconstruction_B.md` (md5 2e730dd5…).

**Bottom line: the unconditional refutation survives.**
- VALID: Lemmas 2.1, 2.2 and 2.4(a)–(d); Corollary 2.5; Theorems 3.1 and 4.1, checked against `def:ckl` verbatim; §§5–6.
- Independent numerics: I_1 of binary stacks equals (2/3)^{L−1}2^{pL} exactly for p, L ≤ 7, and along Y_p for p ≤ 10.
  Brute force and 40-digit arithmetic agree.
- Fixes, all local; none changes a verdict:
  - F1: a false remark on line 207. The violation is witnessed by the canonical pair, not by every admissible pair.
  - F2: the canonical-pair justification.
  - F3: version-independent citation of Chkifa.
  - F4: the empty-block case.
  - F5–F7: cosmetic.
- Novelty: new as far as we can tell. The ingredients are classical: the bit-reversal Leja identity and I_τ.

## Coordinator's verdict on the separated Key Lemma (2026-12-20 22:56 PT)
**VERIFIED (hostile audits B and C + blind reconstructions B and B2):** CKL_sep(τ;A,C) fails on the closed unit disc, hence on ℂ,
for every τ ∈ (0,1], A ≥ 0 and C > 0, **unconditionally**.
- The binary stacks give I_1 = (2/3)^{p−1}2^{p²} against D/Δ = 2^p3^{p−1}. The proof is due to blind reconstruction B.
- Problem `prob:ckl` of our paper has a negative answer.
- The golden-rings construction of constructor B (v2) is a second proof under (H).
- Scope:
  - The configurations are not τ-Leja tails, so q:main and prob:disc stay open.
  - On the centre plus L circles, any exponent must be at least L. Two circles and analytic curves remain open for CKL_sep.
- The side claim "(P) holds on D̄; CKL_sep strictly stronger" is INVALID and is not recorded.

**N162 stays half.** Sheet updated:
- the disc clause now says Leja (τ = 1) with an interior start, exponent depending on the start;
- a new paragraph records the separated Key Lemma failing unconditionally;
- "still open" is revised;
- the Grok Build sentence is added.

Downstream: NOTE.md C6 and constructor_A §6.4/§7 are marked superseded. The paper's paragraph after prob:ckl and its
localization remark are to be updated in a separate pass.

## Blind reconstruction B: errata after hostile audit C (23:05 PT)
- `blind_reconstruction_B.md` now has a final section "Errata after hostile audit C" (md5 2ff75a32…, 489 lines).
- Lines 1–387 are byte-identical to the audited version (md5 2e730dd5…).
- F1–F7 are applied and none is disputed. F1 fixes the false remark at line 207, which is used nowhere.
- In F7 the 774 cases were re-run with the exact Δ_Y and all pairs: the minimum ratio is exactly 1.
- Verdicts unchanged: R1 VALID, R2 VALID, R3 VALID WITH FIXES, all without (H).

## Coordinator's verdict on the τ-Leja tails (2026-12-21 01:42 PT)
**VERIFIED — added to the N162 sheet; the disk stays half.**
- **Claim:** for τ < 1, every L and all large p, the stack Y_{L,3}(V_{2^p}) of the counterexample to the separated Key Lemma
  is a tail of a τ-Leja sequence of a regular compact set K, namely a finite union of small discs depending on L, p and τ.
  The threshold is τ < ∏_{j=1}^{L−2}(1 − 3^{−j2^p}). So a Key Lemma restricted to τ-Leja configurations fails with
  constants independent of K. This is Remark 8.9(4) of `paper/leja-complex/` and the negative answer to the
  K-independent form of its Problem 10.1.
- **Checks:**
  - It was found by paper audit 4 (R1.6, with a proof sketch and 320-digit numerics).
  - Blind check T1 (bc-a22b74a9, `paper/leja-complex/blind_T1.md`): T1 and T2 VALID, from a statements-only brief, with
    explicit parameters.
  - Paper audit 3 (Round 3.2 confirmation, `paper/leja-complex/AUDIT_paper_3.md`) re-derived Remark 8.9(4) stage by stage;
    the threshold is exact and sharp for the family.
  - Paper audit 4 confirmed the written version (revisions 3.2 and 3.3).
- **Scope:** the configurations are never 1-Leja, so τ = 1 stays open. So does the version with constants depending on K
  (Problem 10.1 of the paper).

**Added on 30 December 2026, 10:09 PT.** The general question for uniformly perfect K has the answer no (`targets/leja-general-2/constructor_A2_up.md`, Theorem 12). Record: `targets/leja-general-2/AUDIT_U.md`. For connected K it is open. For the set of Theorem 12 the answer to Problem 10.1 of `paper/leja-complex` is no, too, for every τ ∈ (0,1], because a positive answer would give polynomial growth.
