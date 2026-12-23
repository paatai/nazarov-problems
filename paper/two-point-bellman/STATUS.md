# Status — paper/two-point-bellman

- Target: two-point-bellman (P120-Q4; problem N209). The necessity question of Ivanisvili, Nazarov and Volberg, *Square
  functions and the Hamming cube: duality*, Discrete Analysis 2018, Paper No. 1 (arXiv:1706.01930), Section 3.1, p. 8:
  displays (28)–(30), the paragraph after them and footnote 1, quoted verbatim from the arXiv source
  `data/src/P120/ivanisvili2017.tex` (lines 506–516; footnote 1 at line 511). Section, page, equation and footnote numbers
  checked on the official arXiv PDF (18 pp.): Section 3.1 starts on p. 7, the quotation and footnote 1 are on p. 8, and
  "(29) clearly implies (25)" is on p. 9. **Answer: negative** (Theorems A, B, D). The "right Bellman function" asked for in
  the quotation is identified as the value function of a relaxed problem (Theorem C).
- Paper: `main.tex` / `main.pdf`, **12 pp.** (11 pp. in the audited version), "The two-point Bellman condition is not necessary for gradient estimates on the
  Hamming cube", author line "Curated by Paata Ivanisvili" (amsart, `\NoCaseChange`); PDF Author "Curated by Paata
  Ivanisvili", Creator and Producer empty. Three pdflatex passes, with no warnings, no undefined references and no over- or
  underfull boxes; auxiliary files removed. The only mention of companies or software agents is the required last line
  before the bibliography. `main.tex` 547 lines (md5 04dc9894…), `main.pdf` md5 dea74418…, after the revisions of
  `REVISIONS.md` (audited version: `main.tex` md5 1c77b038…, `main.pdf` md5 5ba7e7f1…).
- Written from `targets/two-point-bellman/` (`NOTE.md`, `AUDIT.md`, `constructor_A.md`, `audit_hostile.md`,
  `blind_reconstruction.md`, and the code folders). Fixes of `audit_hostile.md`:
  - F1: Davis's constant s₁ = 1.3069297… (smallest positive zero of ₁F₁(−½, ½, x²/2)) is sharp for dyadic martingales
    (source p. 3; Davis; Wang). Remark 6.3 states the dyadic threshold Λ ≥ s₁ for |x| − Λy as a known fact with references,
    not as a conditional claim, and uses the exact constant instead of "≈ 1.303". The computer-assisted dyadic certificate
    (TP4) is omitted, because it is weaker than this known result.
  - F2: σ(1) = 1 for Boolean functions (E|∇f| ≥ E|f − Ef|) is proved in [DIRX, Theorem 1.3], arXiv:2602.20462, cited as an
    unrefereed preprint, by a Kahn–Park-type induction on a two-point inequality for a function of one variable, not by a
    function of the form (29) (Related work, §1). The cos 15° barrier (TP6) is omitted.
  - F3: the obstacle of Theorem B is called continuous; the paper never calls it Lipschitz or smooth (only d = dist(·, {0,1})
    is said to be 1-Lipschitz).
  - From `blind_reconstruction.md`: Theorem A(a) with the sharper bound 2(Ef)₊² and the range c ≤ 4/3 (Proposition 3.2);
    the self-similar tree, as a second proof of Theorem D(a) (Remark 6.2); the self-contained semigroup proof of
    E|f − Ef| ≤ (π/2)E|∇f| (Theorem D(b), following arXiv:1811.05584, §§2–3).
  - Recommended additions: R1 (normalization ∂_jf = ½(f − f∘S_j), §1.1, and the semigroup proof) and R2 (bounded ranges,
    §7.1(2), with the strict condition 0 < 85t < dist(0, ℝ∖J) because the tree attains |x| = 85) applied. R4 is moot, since
    Theorem A is proved by Proposition 3.2. R5: Bernstein–Doetsch is cited from the original paper [BD], and its proof is
    included in Lemma 2.4(a).
- Theorem D(a) is proved with the constructor's explicit tree T_t(m,k) (only dyadic moves and splits, closed-form value,
  depth 10 and value 13/4 − π for Λ = π/2), checked exactly by the hostile audit. The blind reconstruction's self-similar tree
  is the second proof (Remark 6.2).

## Contents and status of the results
Numbering as in the compiled paper. "Verified" means that the item is on the verified list of the task (the target's
Lemmas 1–3, Theorems A, C, D(i), D(ii)), checked in `AUDIT.md` / `audit_hostile.md` and, for Theorems A, C, D, by the blind
reconstruction. Items marked **beyond the verified list, needs a blind check by the paper audits** have complete proofs in
the paper but were not re-derived blind.

| Item | Statement | Status |
|---|---|---|
| §1.1, Question 1.1 | verbatim quotation of [INV, §3.1, p. 8] with footnote 1; Question 1.1: continuous Õ, F: ℝ → ℝ, cube bound (1.1) for all n and f; is there a real-valued M with (28), (29) for all x, a, b ∈ ℝ, y ≥ 0, and M(·,0) ≤ F? | reading as locked in `NOTE.md` §2; continuity of Õ added (only strengthens negative answers); the footnote's monotonicity and any regularity of M are irrelevant by Lemma 2.4 |
| Def. 2.1, Lemma 2.2, Cor. 2.3 | two-point trees; value of a finite tree ≤ M(root) when (29) holds at the nodes used; dyadic consequence E Õ(g, S(g)) ≤ M(Eg, 0) | part of target Lemma 1; verified |
| Lemma 2.4, Remark 2.5 | M(x,y) ≤ M(x,0); on each vertical line M ≡ +∞, or M is real, t ↦ M(x,\|t\|) is concave, and M(x,·) is continuous and non-increasing (Bernstein–Doetsch, proof included); vector form (2.4) = [INV, Cor. 2.3]; (30) holds for every real-valued two-point supersolution above a continuous obstacle | target Lemma 1; verified; Bernstein–Doetsch credited [BD] |
| Lemma 3.1 | E\|∇f\|² = Σ\|S\| f̂(S)²; the level-one part is odd | target Lemma 2; verified; standard |
| Prop. 3.2 | E\|∇f\|² ≥ 2(U² + W² − μ²) − ½(U + W)²; E[c f₊² − \|∇f\|²] ≤ 2μ₊² for 0 ≤ c ≤ 4/3; E\|∇f\|² ≥ (4/3)E f₊² if Ef = 0 | blind reconstruction T1(i) and its Remark (1) (range c ≤ 4/3); verified; NEW as far as we can tell |
| Theorem A | Õ_c = c x₊² − y², 1 < c ≤ 4/3: (a) E Õ_c(f, \|∇f\|) ≤ 2(Ef)₊²; (b) no real-valued dyadic (hence two-point) supersolution above Õ_c, and every two-point supersolution above it is ≡ +∞ (dyadic spikes) | verified (target Theorem A; blind T1); NEW as far as we can tell |
| Remark 3.3 | (1) best constant c* in E\|∇f\|² ≥ c* E f₊² (Ef = 0) lies in [4/3, 8/5] (example x₁ + x₂ + ½x₁x₂); (2) real-analytic obstacle (5/16)(t + √(t² + 1))² − y² | **beyond the verified list, needs a blind check by the paper audits** (elementary; values checked in `code`, §3) |
| Lemma 4.1 | master bound E[φ(f) − \|∇f\|²] ≤ x² + sup_{v≥0} ½(Ψ(x+v) + Ψ(x−v)) | target Lemma 3; verified |
| Theorem B | Õ_K = x² − y² − K d(x), K ≥ 1: x² − K d(x) ≤ B_K(x) ≤ x²; B_K(1/4) = 0, attained by 1{x₁ = x₂ = 1}; x² − y² is a two-point supersolution above Õ_K; every real-valued dyadic supersolution above Õ_K has M(1/4, 0) ≥ 1/16, and the least value over two-point supersolutions is 1/16 | **beyond the verified list, needs a blind check by the paper audits** (`audit_hostile.md`: VALID WITH FIXES, F3 applied; not re-derived blind); NEW as far as we can tell |
| Remark 4.2 | edge-isoperimetric inequality at density 1/4 [Ha] is not certifiable by two-point supersolutions | **beyond the verified list, needs a blind check by the paper audits** (TP7) |
| Def. 1.2, Theorem C | relaxed pairs (f, G), E[G_j \| F_j] = E[∂_jf \| F_j]; 𝐌 = sup E Õ(f, \|G\|) is the least two-point supersolution above Õ; (a) ⟺ (b) 𝐌(·,0) ≤ F ⟺ (c) the relaxed bound for pairs with G₀ ≡ 0 | verified (target Theorem C; blind T3); general principle standard, relaxed-pair realization NEW as far as we can tell |
| paragraph after Theorem C | Question 1.1 has a positive answer for (Õ, F) iff the cube bound implies the relaxed bound (target Corollary C1) | **beyond the verified list, needs a blind check by the paper audits** (immediate from Theorem C) |
| Remark 5.1 | (1) 𝐌 = supremum of values of two-point trees; (2) concatenation versus the cube cross term; (3) 𝐌 ≡ +∞ in Theorems A and D, 𝐌(1/4, 0) = 1/16 in Theorem B | **beyond the verified list, needs a blind check by the paper audits** |
| Lemma 6.1, Theorem D(a) | the tree T_t(m,k) has value t((m−1)(1 − 2^{−k}) + 1 − Λ√m); for every Λ > 0, M ≥ \|x\| − Λy with the two instances (1.4) of (29) forces M(·,0) ≡ +∞; 13/4 − π at (m,k) = (4,2), Λ = π/2 | verified (target Theorem D(i); exact tree values in `audit_hostile.md` §3.6 and `code`, §1); NEW as far as we can tell |
| Remark 6.2 | self-similar trees: T_N = α + ρT_{N−1}, τ = 1/(2Λ), 2^{k+1} ≥ 4Λ give T_N → +∞ | blind reconstruction T2(i) (VALID there); recursion re-checked exactly in `code`, §1b |
| Theorem D(b) | E\|f − Ef\| ≤ (π/2)E\|∇f\| (Ben-Efraim–Lust-Piquard), semigroup proof following [ILvHV, §§2–3] | KNOWN, credited [BELP]; proof verified (blind T2(ii)) |
| Remark 6.3 | dyadic supersolution above \|x\| − Λy with U(x,0) ≤ \|x\| exists iff Λ ≥ s₁ (Davis, Wang; F1); the dyadic truncation argument for sharpness | **beyond the verified list, needs a blind check by the paper audits** (relies on the sharpness of s₁ for mean-zero dyadic martingales [Da], [INV, p. 3], [Wa]) |
| Remark 6.4 | no real-valued two-point supersolution above Õ ≥ κ\|x\| − Λy − C (κ > 0, Λ > 0, C ≥ 0); hence none above any continuous, positively 1-homogeneous Õ with Õ(±1, 0) > 0; real-analytic example √(x² + η²) − (π/2)y, with the sharp cube bound √((Ef)² + η²) since revision (target Corollary D1) | **beyond the verified list, needs a blind check by the paper audits** (the 1-homogeneous sentence is new in the paper) |
| Remark 6.5 | T₁(4,2) as a relaxed pair of dimension 10 with Ef = 0, G₀ ≡ 0, relaxed value 13/4 − 2Λ; cube value of the same f ≈ −9.733 at Λ = π/2 | **beyond the verified list, needs a blind check by the paper audits** (exact check in `code`, §2; also `audit_hostile.md`, `tree_as_relaxed_pair.py`) |
| §7.1 | (1) the proofs of all negative results use only moves with b = 0 or \|b\| = y, so they hold if (29) is required only for \|b\| ≤ y (also with M required non-increasing); since revision: the two exceptions (last sentence of Theorem A(b); M ≡ +∞ after the proof of Theorem D(a)), proved via Lemma 2.4(a), persist by starting the trees at (p, y), resp. (x, y); (2) bounded ranges J, (29) for x ± a ∈ J: since revision, the negative answer of Theorem D for \|x\| − (π/2)y, F = \|x\| persists if 0 ∈ int J, while part (a) itself fails for bounded J; Theorem B persists if J ⊇ [0,1]; Theorem A uses unbounded martingales and A(b) fails for bounded J; (3) real-analytic obstacles | **beyond the verified list, needs a blind check by the paper audits** (from `audit_hostile.md` §2 and R2) |
| Prop. 7.1 | for Õ = φ(x) − y² the cube bound with F = φ forces Õ itself to satisfy (29) | **beyond the verified list, needs a blind check by the paper audits** (`audit_hostile.md`, "Q-tight background": VALID) |
| §7.3 | open: (1) intrinsic criterion on (Õ, F); (2) L^p obstacles \|x\|^p − Λy^p, 1 < p < 2: 1/c_p ≤ Λ_2pt(p) ≤ s_{p'}^{−p} ([INV, (41), Lemma 2.2, Theorem 1.1]); is Λ_2pt(p) = 1/c_p? does it tend to +∞ as p → 1+?; (3) the constant c* | open questions; the bounds in (2) are consequences of the source and should be checked by the paper audits |

Novelty wording in the paper (revised after the paper audits): "new as far as we can tell", except the sufficiency direction
(the Bellman induction of Lemma 2.2 and Corollary 2.3 and the estimate (30) in Remark 2.5; [IV], [INV]), Lemma 2.4(b)
(= [INV, Cor. 2.3]), the standard Lemma 3.1, Theorem D(b) and the facts quoted from [BD], [Da], [Ha], [INV], [Wa]; in
Theorem C the Bellman principle is standard and the new part is its realization by relaxed pairs.

## Code
`code/exact_checks.py` (single process, run with `taskset -c 0`, about 5 s; output `code/exact_checks.txt`, ends with "all
assertions passed"). Exact arithmetic in ℚ, ℚ(√2, √3) and sympy; lines marked "numerical" evaluate π, square roots or a zero
of ₁F₁. Sections: (1) values of T(m,k), symbolic in Λ, against Lemma 6.1, and 13/4 − π; (1b) the self-similar trees of
Remark 6.2, built move by move from rule (29), against the recursion (N ≤ 3), and the parameter inequalities, checked exactly
for Λ ∈ {1/2, 1, 5, 50}; (2) T(4,2) as a relaxed pair of dimension 10 via the concatenation of Theorem C(i), with all
constraints checked exactly, E|f| = 13/4, E|G| = 2, max |f| = 85, cube and dyadic values of the same f; (3) Theorem A: the
quadratic-form identities, spikes, the examples 8/5 and 5/3, and small exhaustive searches; (4) Theorem B: 1{x₁ = x₂ = 1} for
n = 2, 3, 4, the dyadic value 1/16, and a grid check of the Huber-type minimization; (5) identities (2.1), (2.2) and
Lemma 3.1(a) on random integer functions; (6) s₁.

## References
Ten items, bibliographic data checked (sources kept in `data/src` or `/tmp`): [INV] Discrete Analysis 2018, Paper No. 1,
18 pp., arXiv:1706.01930 (quotation checked word by word against the TeX source; all pinpoint citations checked on the
official arXiv PDF: Section 3.1 pp. 7–8; (27) p. 8; Corollary 2.3 p. 6; Lemma 2.2 p. 5 (the two-point supersolution with
boundary value c|x|^p used in §7.3); (3) p. 2; (5) and Davis p. 3; Theorem 1.1 p. 2; Theorem 3.1 pp. 8–10; (41) p. 11;
"(29) clearly implies (25)" p. 9); [INVc] C. R. Math. Acad. Sci. Paris 355 (2017), no. 10, 1072–1076 (Theorem 2.3 = vector
form); [IV] Rev. Mat. Iberoam. 36 (2020), no. 1, 79–97, arXiv:1608.04021 (= reference [11] of the source); [BELP] Probab.
Theory Related Fields 141 (2008), no. 3–4, 569–602; [Da] Duke Math. J. 43 (1976), no. 4, 697–704; [Wa] Trans. Amer. Math. Soc.
328 (1991), no. 1, 393–419; [BD] Math. Ann. 76 (1915), no. 4, 514–526; [Ha] J. Soc. Indust. Appl. Math. 12 (1964), no. 1,
131–135; [DIRX] arXiv:2602.20462 (2026), unrefereed preprint, Theorem 1.3 and its Kahn–Park-type proof checked in the arXiv
text; [ILvHV] arXiv:1811.05584 (2018), unrefereed preprint (still unpublished as of 2026-12-07), §§2–3 used for the
semigroup proof.

## Status
**FINAL** (passed two independent paper audits; both round-1 re-reviews PASS on main.tex md5 04dc9894…, main.pdf md5 dea74418…, 12 pp.,
including the two flagged strengthenings, each re-derived by both referees). Paper audits 1 and 2 (`AUDIT_paper_1.md`,
`AUDIT_paper_2.md`) both returned PASS WITH MINOR REVISIONS with no mathematical error. The items beyond the verified list
(Theorem B with Remark 4.2; Remark 3.3; the paragraph after Theorem C and Remark 5.1; Remarks 6.3, 6.4, 6.5; §7.1;
Proposition 7.1; the bounds quoted in §7.3(2)) were checked blind by the audits: VALID, or VALID WITH FIXES, and those fixes
are now applied. All required changes (audit 1: R1, R2; audit 2: R1–R4) are applied; the optional suggestions are applied
or declined as listed in `REVISIONS.md`. Two applied optional changes strengthen a statement and are flagged there for
re-checking: in §7.1(1), the conclusion M ≡ +∞ after the proof of Theorem D(a) also holds when (29) is required only for
|b| ≤ y; in Remark 6.4, the real-analytic obstacle √(x² + η²) − (π/2)y has the sharp cube bound √((Ef)² + η²). Current
files: `main.tex` md5 04dc9894d11d5ad07aee0f1585b45408, `main.pdf` md5 dea744187b57ba67cc71ebddcf84f37f (12 pp.);
`code/exact_checks.py` rerun on one core (all assertions passed; only one printed label changed).

## Audits
- 2026-12-07 00:06 PT: paper audit 1 (bc-b835e27d…) and paper audit 2 (bc-84b5f2ff…) launched (time box ~3 h, incremental saving). Blind checks of the
  statements beyond the verified list, derived before reading the paper's proofs: audit 1 Theorem B, Remarks 3.3, 4.2, Proposition 7.1, §7.1(2);
  audit 2 Remark 5.1, the paragraph after Theorem C, Remarks 6.3–6.5, §7.1(1), (3), and the bounds of §7.3(2).
- 2026-12-07 00:09 PT: paper audit 2 (bc-84b5f2ff…) stopped with a service error before writing any report; relaunched as bc-d6062eb2… with the same duties and blind-check items.
- 2026-12-07 00:34 PT: paper audit 1 finished (`AUDIT_paper_1.md`): **PASS WITH MINOR REVISIONS**, no mathematical error. Blind checks, derived before
  reading the proofs: Theorem B, Remark 4.2, Remark 3.3, Proposition 7.1 VALID; §7.1(2) VALID WITH FIXES. Other proofs re-checked; `exact_checks.py`
  matches the committed output; quotation verbatim, [INV] pinpoints, [DIRX, Thm 1.3], [INVc, Thm 2.3] confirmed; clean build, PDF current; metadata
  fine. Required: R1 (l. 488) "Theorem D persists" is false for part (a) when J is bounded (sup_J |x| is then a real two-point supersolution);
  only the negative answer for |x| − (π/2)y with F(x) = |x| persists (replacement text in the report; (29) required only when x ± a ∈ J);
  R2 (l. 170) the novelty exception list must also exclude Lemma 2.2, Cor. 2.3, Remark 2.5 ([IV], [INV]), Lemma 2.4(b) (= [INV, Cor. 2.3]), the
  standard Lemma 3.1 and Harper's inequality. Optional O1–O5. Paper audit 2 (rerun, bc-d6062eb2…) pending.
- 2026-12-07 00:36 PT: paper audit 2 (rerun) finished (`AUDIT_paper_2.md`): **PASS WITH MINOR REVISIONS**, no mathematical error. Blind checks, derived
  before reading the proofs: Remark 5.1 (1), (2) VALID, (3) VALID WITH FIXES; the paragraph after Theorem C VALID; Remark 6.3 VALID; Remark 6.4 VALID
  WITH FIXES; Remark 6.5 VALID (13/4 − 2Λ, depth 10, max|f| = 85, ≈ −9.733 reproduced); §7.1(1) VALID WITH FIXES, §7.1(3) VALID; §7.3(2) bounds VALID.
  Other proofs, `exact_checks.py` (byte-identical), citations, quotation, build, metadata fine. Required: R1 (l. 409) justify Remark 5.1(3);
  R2 (l. 486) the last sentence of Theorem A(b) uses Lemma 2.4(a), i.e. moves with |b| > y — say so (it still holds starting at (p, y));
  R3 (l. 476) "Λ, C ≥ 0" → "Λ > 0, C ≥ 0"; R4 (l. 170) narrow the novelty sentence (= audit 1's R2) and add [Ha]. Optional O1–O4. Reviser launched.
- 2026-12-07 00:52 PT: revisions applied (`REVISIONS.md`): audit 1 R1 (§7.1(2): on a range J with 0 ∈ int J only the negative answer of
  Theorem D for |x| − (π/2)y, F = |x| persists; part (a) fails for bounded J, since sup_J |x| is then a real two-point supersolution), audit 1 R2 and
  audit 2 R4 merged into one novelty sentence, audit 2 R1 (Remark 5.1(3) justified), R2 (§7.1(1): the exceptions proved via Lemma 2.4(a) named,
  and shown to persist by starting the trees at (p, y), resp. (x, y)), R3 (Remark 6.4: Λ > 0); optional: audit 1 O1, O2, O3 (except the rename
  of d(·)), O4, O5 and audit 2 O1, O3, O4 and the optional part of R2 applied, audit 2 O2 declined; two strengthenings flagged for re-checking
  (§7.1(1) M ≡ +∞ for Theorem D under |b| ≤ y; Remark 6.4 sharp bound √((Ef)² + η²)); `code/exact_checks.py` rerun with `taskset -c 0` (all
  assertions passed, only one printed label changed); three clean pdflatex passes; main.tex md5 04dc9894d11d5ad07aee0f1585b45408, main.pdf md5
  dea744187b57ba67cc71ebddcf84f37f (12 pp.). Awaiting confirmation by both referees.
- 2026-12-07 01:09 PT: paper audit 2 re-review (round 1, main.tex md5 04dc9894…): **PASS** — both strengthenings re-derived and VALID: §7.1(1) (started at
  (x, y), the tree T_t(m,2) uses only dyadic moves, splits and stops; its expected final y is √(mt² + y²) ≤ t√m + y, so Lemma 2.2 gives
  M(x, y) ≥ tV − |x| − Λy for every t > 0; Lemma 2.4(a) not needed) and Remark 6.4 (√(x² + η²) is 1-Lipschitz, Theorem D(b) for f − Ef, equality for
  constants); required changes of both reports applied correctly and completely; other edits add no unverified claim; clean build, PDF current,
  metadata and writing rule fine, code reruns byte-identically. Paper audit 1 re-review pending.
- 2026-12-07 01:13 PT: paper audit 1 re-review (round 1, main.tex md5 04dc9894…): **PASS** — §7.1(1) VALID (trees started at (p, y) and at (x, y) use only
  moves with b = 0 or |b| = y; M(p, y) ≥ E Õ_c(g, S(g)) − y² and M(x, y) ≥ tV − |x| − Λy both → +∞; derived by a shorter route first, then the paper's
  trees checked exactly in code); Remark 6.4 VALID (1-Lipschitz + Theorem D(b), equality for constants); required changes of both reports applied
  correctly (its R1 bounded-range statement now exactly right); optional changes add no unlisted claim; clean build, PDF current, metadata fine;
  `exact_checks.py` byte-identical. Status: **FINAL** (passed two independent paper audits).

## Version 1.1 (2026-12-21 23:08 PT; the L¹ constant, and open question (2))

**Version 1.1 (two notes, three references).** The sharp L¹ constant √(π/2) is named (sheet N206), and open question (2) says that Λ_2pt(p) ≠ 1/c_p for 4/3 ≤ p < 2 (`paper/cube-poincare-duality`, Corollary 1.1 and Section 6.3). No theorem, proof or number changed. Exact old and new text: `REVISIONS.md`, section "Version 1.1".
`main.tex` md5 `e3edec8517fc2b9d9d8ec3a23c0fdad1`, `main.pdf` md5 `2ea857a0425b562c9fc11e0aad7321d9`, 12 pages; clean log. The paper stays FINAL.
