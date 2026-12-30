# AUDIT — target dilation-lifting (P051-Q1, problem N104)

## Claims under audit (constructor A, finished 2026-12-07 07:40 PT; `constructor_A.md`; question not settled in general)
"Deduce" formalized as the classes (Cyl), (Lin), (Push), (1D+) (`NOTE.md` §2).
- A1, A2: cylinder liftings are exact; (1.3) in all dimensions ⟺ (K_{1/N}) for 1/N-concave marginals (the missing step is (1.1) ⇒ (1.3) in a
  fixed dimension).
- A3: Jensen barrier — every (Lin) derivation outputs at most μ(A_δ)^δ; no (Lin) derivation gives (K_κ), κ ∈ (0,1], in particular not (1.3).
- A4: κ < 0, the gamma mixture is lossless at the model ν_κ. A5: the naive mixture lemma is false (√2(π+2)/8 < 10/11).
- A7: (K_κ), κ < 0, n = 1, from (LC) in (1D+) by the gamma mixture — conditional on Lemma M′ (A6, numerical evidence only).
- A8: (Push) in dimension one forces T affine (by citation). A9: Hölder in s cannot prove Lemma M′.

## Launched (2026-12-07 07:40 PT)
- Hostile audit (all claims + formalization + literature): bc-197a9444… → `audit_hostile.md`.
- Blind reconstruction, level 1 (`blind_statements.md`: C1 = A1, C2 = A2, C3 = A3, C4 = A4, C5 = A5): bc-126f0743… → `blind_reconstruction.md`.

## Blind reconstruction, level 1 (bc-126f0743…, `blind_reconstruction.md`), finished 2026-12-07 08:01 PT — recorded by the coordinator
From `blind_statements.md` only, own proofs:
- C1 (A1) VALID: along any segment of K̃, Ã's share equals A's share of the projected segment; for ⊂, only segments with x as an endpoint are
  tested, and these always lift.
- C2 (A2) VALID: (a) from C1 and ν(K̃ ∩ P⁻¹S) = μ(S); (b) a 1/N-concave μ is the marginal of a convex body {y ∈ p^{1/(N−d)}(x)Q}; apply (1.3) to its
  closure (boundary points are null).
- C3 (A3) VALID with one correction: the extremal-configuration clause needs 0 < |A_δ| < |K| (A = K fails it); proof by Jensen and u^δ < φ_κ(u).
  Assessment: (Lin) means averaging (LC) over log-concave pieces of μ, so C3 is near-definitional; it excludes relative cores, other sets or δ′,
  nonlinear aggregation, non-affine maps and other inputs.
- C4 (A4) VALID: exponential components, π = Gamma(m, 1), Laplace transform (1 + a/m)^{−m}.
- C5 (A5) VALID: G = 5/6 and ∫₀¹ √(1 − t²/2) dt = √2(π+2)/8 ≈ 0.90891 < 10/11.

## Hostile audit (all claims + formalization + literature; bc-197a9444…, `audit_hostile.md`), finished 2026-12-07 08:14 PT — recorded by the coordinator
**Fatal error: Lemma M′ (A6) is false**, also in case (b) of Theorem 5.1, the only place where it is used: m = 1, K = (−∞, 10), V = 1 − x (x ≤ 0),
1 + 0.01x (0 ≤ x < 10), b = δ = 0.01: LHS = 0.99883250946715…, RHS = 0.99888901344171… (relative defects up to 22% in this family). Hence
Theorem 5.1 (A7) is an implication from a false hypothesis; Q2 (κ < 0) is open again.
Verdicts: A1, A4, A5, A9 VALID. VALID WITH FIXES: A2 (add μ(A_δ) > 0; handle point masses), A3 (one citation), A8 (cite [DT] = paper/
dilation-transport Prop. 8.2, not 8.3; it covers monotone C² maps only). Formalization: fair as a first cut, but the κ > 0 negatives follow
from the class definitions by one Jensen step (Push needs only that step); the classes exclude what the Brunn–Minkowski argument uses (a
data-dependent parameter, other sets, nonlinear combination); so Q1 is answered only for these narrow classes and Q3 only partly.
Literature: A1 known (Bobkov–Melbourne, Probab. Surveys 13 (2016) 57–88, Lemma A.3; NSV 2002 Claim; [DT] Prop. 8.1); A2 and A4 partly known
(Borell's marginals; the κ < 0 model as a gamma mixture of exponentials); the Jensen barrier (A3) and A5 new as far as we can tell; no
derivation of a κ ≠ 0 dilation inequality from κ = 0 found.

## Coordinator's conclusion (2026-12-07 08:14 PT)
- **N104 VERIFIED partial, modest (hostile + blind):** A1 (lifting exactness; known), A2 (reduction to 1/N-concave marginals; partly known),
  A3 (Jensen barrier: no linear derivation in (Lin) gives (K_κ), κ > 0, in particular not (1.3); near-definitional but precise; new AFAWCT;
  correction 0 < |A_δ| < |K| at extremal configurations), A4 (gamma mixture lossless at the model; partly known), A5 (naive mixture lemma
  false; new). A8 with fixes (hostile only).
- WITHDRAWN: A6 (Lemma M′) — false (hostile's high-precision counterexample); A7 void. The failure of Lemma M′ is recorded as a numerical
  finding, not a verified theorem.
- Open: derivations outside the narrow classes (data-dependent parameters, other sets, nonlinear combination); κ < 0.

## Second pass: constructor B (bc-5d278daf…, `constructor_B.md`, finished 2026-12-07 10:03 PT) — claims under audit
Class (Mix⁺) at one left boundary gap: decompositions μ = ∫ρ w(dρ) + λ_inc + λ_0 (log-concave pieces bounded by (LC), a nondecreasing-density part
on the gap, a neutral part); its value is an infinite LP with an explicit dual.
- [proved] Prop. 2.2 (weak duality), Cor. 2.3 (set certificates cannot detect failure), Prop. 2.4 (dual check reduced to log-affine segments, via
  Fradelizi–Guédon 2004, Thm 2).
- [proved] Prop. 3.1 (κ < 0: gamma mixture optimal at the model), Prop. 3.2 (gap-level Jensen barrier for (Mix), κ > 0), **Theorem 3.3** (0 < κ < 1,
  in particular (1.3) at the cone: no (Mix⁺) certificate reaches the target at the model, also with per-piece δ′, cylinder pieces, extensions; the
  supremum is attained, so no limit of certificates works). [numerical] gaps: Φ⁺ ≤ 0.5353 vs 0.5625 (n = 2), 0.3775 vs 0.4219 (n = 3).
- [proved] Lemma 4.1 (Combination Lemma: monotone part + remainder satisfying its own boundary-gap inequality).
- [proved] κ < 0: Lemma 5.1 (Lemma T: transport decomposition, valid when (G^{−1/m})′ is log-concave; fails for power-type left tails and for
  densities positive at a finite right end), Prop. 5.3 + Cor. 5.4 (level-splitting certificates; Cor. 5.4 covers Counterexample 2 of the first
  hostile audit), Prop. 5.5 (gamma mixture valid for two-piece V on ℝ), Lemma 5.6 + Cor. 5.7 (right-truncation transfer: half-lines suffice; with
  Prop. 5.5 settles both hostile counterexamples via (LC)), Remark 5.8 (extensions do not circumvent Thm 3.3).
- Open: Conjecture H (some level c ∈ [0, p(b)] reaches φ_κ(G(b)) for every κ-concave μ on a half-line) ⇒ (K_κ), n = 1, κ < 0, from (LC) within
  (1D+). [numerical] no failure in about 2,000 configurations.

## Launched (2026-12-07 10:03 PT)
- Hostile audit B (all [proved] claims of constructor B, fairness of the class, literature): bc-6d8d215b… → `audit_hostile_B.md`.
- Blind reconstruction B, level 1 (`blind_statements_B.md`: D1 = Thm 3.3, D2 = Props 3.1–3.2, D3 = Lemma 4.1, D4 = Lemma 5.1, D5 = Props 5.3, 5.5,
  D6 = Lemma 5.6 + Cor. 5.7): bc-e4f5f5d5… → `blind_reconstruction_B.md`.

## Blind reconstruction B, level 1 (bc-e4f5f5d5…, `blind_reconstruction_B.md`), finished 2026-12-07 10:29 PT — recorded by the coordinator
From `blind_statements_B.md`, `NOTE.md` §§1–5 and [BN] only, own proofs. **D1–D4 VALID; D5, D6 VALID WITH FIXES (statement wording only)**:
- D1 (Thm 3.3): the test set B′ = (0, δb] gives val = φ_κ(S(b)) − (three nonnegative deficits); zero deficit forces every piece to avoid
  (δb, b) (an exponential piece cannot be completed log-concavely inside a bounded interval) and λ_inc to match a strictly decreasing density;
  the supremum is attained by compactness (own proof that weak limits of log-concave laws, Diracs included, are log-concave).
- D2 (Props 3.1–3.2): (a) ν_κ is a Gamma mixture of exponential laws, value S(δb) = φ_κ(S(b)), matching upper bound from B′ = (0, δb];
  (b) Jensen for t ↦ t^δ, then the strict power-mean inequality for κ > 0.
- D3 (Lemma 4.1): (F2), homogeneity of M_κ and ∂_y M_κ(G, y; δ) = (1−δ)(M_κ/y)^{1−κ} ≤ 1 − δ for y ≥ G, κ ≤ 1.
- D4 (Lemma 5.1): ρ_s log-concave, the Gamma(m,1) integral gives G, (F1) and the Laplace transform give 1 − φ_κ(G(b)); (i) Ψ convex is automatic
  for κ-concave ν; (ii) Lemma T fails for power-type left tails (log Ψ′ decays only logarithmically, a concave log Ψ′ must decay linearly).
- D5 (Props 5.3, 5.5): (a) VALID; (b) VALID for the normalized μ = V^{−(m+1)}/N (as in the constructor's Prop. 5.5, "μ ∝ …"; the blind
  statement omitted the normalization).
- D6 (Lemma 5.6, Cor. 5.7): (a), (b) VALID; (c) true, but D5(b) covers only b ≥ 0; b < 0 needs the certificate λ_inc = μ|_J (increasing density)
  — exactly the constructor's "for b ≤ 0 by Fact 1.2" in Prop. 5.5; the blind statement omitted it.
Coordinator's check: both fixes concern the wording of the blind statements, not `constructor_B.md`. Status: constructor B's main claims
(Thm 3.3, Props 3.1–3.2, Lemma 4.1, Lemma 5.1, Props 5.3, 5.5, Lemma 5.6, Cor. 5.7) blind-verified; hostile audit B (bc-6d8d215b…) running.

## Hostile audit B (all [proved] claims of constructor B, fairness, literature; bc-6d8d215b…, `audit_hostile_B.md`), finished 2026-12-07 10:51 PT — recorded by the coordinator
**No fatal error in any [proved] theorem, proposition, lemma or corollary; Theorem 3.3 VALID** (needs a citation for compactness: Borell 1974,
Thm 2.2). VALID: Facts 1.1–1.2, the §1 reduction (half-lines suffice for κ < 0), Def. 2.1, Props 2.2, 2.4 (wording F5), Cor. 2.3, Props 3.1, 3.2
(and both bullets), Remarks 3.4(a), (c), (d) (at the model), Lemma 4.1 (incl. κ ≤ 0), Lemma 5.1, Remarks 5.2(a)–(f), Prop. 5.3, Cor. 5.4 (margin
recomputed exactly: +1.0998758e−4), Prop. 5.5 as stated, Lemma 5.6, Cor. 5.7. Remark 3.4(b): VALID for the no-certificate part; attainment is
not extended to per-piece δ′ (F3). Remark 5.8: VALID WITH FIXES (F6: a Fatou argument; "right extensions"). **Remark 3.4(e): INVALID** (F1): with
B′ a set, its premises are equivalent to B′ ∈ 𝓑_b and give the exact value without (LC); (Mix⁺) is dual only to the signed relaxation; §0 and
§7.1 must stop citing (e) as an extension of Theorem 3.3. F2: the title of Prop. 5.5 and its §0 bullet overclaim — the gamma mixture fails for
b < 0 (there Fact 1.2 is used). F7, F8: wording (§6 "certified" → numerical). Fairness: (Mix⁺) is the right B′-uniform linear class at a gap;
set-adapted decompositions are tautological for κ > 0, so no negative result is possible there. Numerics reproduced independently (Conjecture H
scan 96/89/1 failures, best margin +2.95e−5, smallest relative margin 0.107%; gap bounds 0.5355 vs 0.5625 (n = 2), 0.3770 vs 0.4219 (n = 3)).
Literature: no derivation of a κ ≠ 0 dilation inequality from κ = 0, and no LP-duality/certificate formulation, was found (BN, Fradelizi 2009,
Bobkov–Melbourne, Tsuji prove the κ case directly); Theorem 3.3 new as far as we can tell (ingredients in Fradelizi 2009).

## Coordinator's conclusion, second pass (2026-12-07 10:51 PT)
- **VERIFIED (hostile B + blind B):** Theorem 3.3 (0 < κ < 1, in particular (1.3) at the cone: no (Mix⁺) gap-level certificate built from (LC)
  reaches the target at the model; the optimum is attained, so no limit works; also with per-piece δ′ and cylinder pieces for the
  no-certificate part); Props 3.1 (κ < 0: gamma mixture optimal at the model), 3.2 (Jensen barrier for (Mix)); Lemma 4.1 (Combination Lemma);
  Lemma 5.1 (Lemma T); Props 5.3 (level splitting), 5.5 ((BG_κ) for two-piece V on ℝ for every b: gamma mixture for b ≥ 0, monotone part for
  b < 0); Lemma 5.6 and Cor. 5.7 (half-lines suffice; both counterexamples of the first hostile audit are settled within (Mix⁺)). Hostile-only:
  Props 2.2–2.4, Cor. 5.4, Remarks 3.4(a)–(d), 5.2, 5.8 (with F6).
- WITHDRAWN: Remark 3.4(e).
- **N104 remains PARTIAL**: the κ > 0 barrier now covers all gap-level linear certificates from (LC); κ < 0, n = 1, reduces to Conjecture H
  (numerical evidence only). Open: Conjecture H; derivations outside (Mix⁺)/(1D+).

**Added on 30 December 2026, @CLOCK@ PT.** N104 is **solved, the answer is yes**, since 30 December 2026, @CLOCK@ PT (commit @COMMIT@; votes 3 of 3, `catalog/recheck/panel_N104_v4_A.md` to `panel_N104_v4_C.md`), by a new theorem: `../dilation-self-improvement-3/AUDIT.md`. (1.1), used for half-space cuts of convex bodies in all higher dimensions, gives the Brunn–Minkowski inequality for convex bodies with the exponent 1/n, by a change of scale; the known reduction to segments then gives (1.3). For the volume alone the Brunn–Minkowski inequality can take the place of (1.1); for homogeneous measures on cones (1.1) in all dimensions is necessary and sufficient. Conjecture H is still open; it is not needed. The barriers of this target concern averages of instances of the log-concave inequality for liftings of A; the new derivation applies (1.1) to auxiliary bodies and is not of this kind. The theorems of this target do not change.
