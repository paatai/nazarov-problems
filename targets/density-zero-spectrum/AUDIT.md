# AUDIT — density-zero-spectrum (N161, P113-Q1)

## Constructor A (bc-20cd9989…, `constructor_A.md`, finished 2026-12-07 21:59 PT) — claims under audit
Main question open. Claimed negative partial results: Theorem B (no indicator with spectrum in Λ + [−W, W] when Λ ∪ (Λ + Λ) is 4W-separated; such sets can
have D* = 0); Theorem L (no function at all with spectrum in {0, ±k_j} + [−W, W] for fast lacunary k_j, (L1)–(L2)); Corollary L_d (bounded total degree;
hypercontractivity); Theorem H (no zero divisors in H_{Λ,W}; support recurrent); Propositions A, C, D, E, F; Corollary L.2 (examples on Riesz skeletons
need unbounded local kurtosis). Open: general F on Riesz skeletons of unbounded total degree.

## Launched (2026-12-07 21:59 PT)
- Hostile audit (every claim + literature): bc-2ac12872… → `audit_hostile.md`.
- Blind reconstruction, level 1 (`blind_statements.md`: D1 = Theorem B, D2 = Theorem L, D3 = Corollary L_d, D4 = Theorem H + Cor. H.1): bc-a3229914… →
  `blind_reconstruction.md`.

## Blind reconstruction, level 1 (bc-a3229914…, `blind_reconstruction.md`), finished 2026-12-07 22:41 PT — recorded by the coordinator
Own proofs; no Turán-type inequality used. D1 VALID (separation splits 1_S = 1_S² into exact block equations; lifted to a compact group the amplitudes trace
a Lipschitz path of indicators, which is constant, so the amplitudes vanish; (S1)–(S2) skeletons satisfy the hypothesis and have density zero). D2 VALID and
(L2) NOT needed (nested intervals give a period P at which Q has periodic gaps; Benedicks' periodization argument forces F = 0). D3 VALID, growth condition
not needed (same argument). D4 VALID, ℚ-independence not needed (block equations + Kolmogorov 0–1 law on 𝕋^ℕ + analyticity of the amplitudes). By-product:
skeletons growing fast enough cannot carry any example. Numerics pass.
Coordinator's note: the blind proofs give stronger statements (D2–D4 without the growth / independence hypotheses) by simpler arguments (Benedicks); the
paper should present the strongest verified forms, and novelty must be judged with this in mind (hostile audit pending).

## Hostile audit (bc-2ac12872…, `audit_hostile.md`), finished 2026-12-07 22:57 PT — recorded by the coordinator
No fatal error; every proof checks out. VALID: Prop A, Cor A.3, Prop D, Lemma S, Prop C, Theorem B, Cor B.2/B.6/B.7, the hypercontractivity step of Cor L_d,
Prop E, Lemma 7.4, Theorem H, Cor H.1–H.2. VALID WITH FIXES: Cor B.1, Remark B.8, Prop F, the §7.3 identity, Cor L.2 (its "consequently" clause is vacuous),
§9 M1 (includes settled cases). Theorem L and Cor L_d: valid but NOT new (follow from Cor A.3 via a nested-interval lemma giving periodic gaps — the growth
conditions are unnecessary; Theorem L is a special case of Nazarov 1993 §3.5). INVALID: Remark L.1's "[open]" label (its example k_j = 64^j lies in 64ℤ,
excluded by Cor A.3) and Remark B.3's full-projection heuristic (fails for fast skeletons). Theorem H does not need ℚ-independence under (S1).
Independence note: the auditor read the blind reconstruction only after finishing its own audit (disclosed) and checked the two shared arguments itself.
Literature: Theorems B and H appear new; Theorem L and Cor L_d known; Props A, C, F use known methods; Prop E a minor variant of Amit–Olevskii Theorem 1.

## Coordinator's verdict (2026-12-07 22:57 PT)
**VERIFIED (passed hostile audit and blind reconstruction): Theorem B (no indicator of a set of finite positive measure has spectrum in Λ + [−W, W] when
Λ ∪ (Λ + Λ) is 4W-separated; such sets can have D* = 0) and Theorem H with Corollaries H.1–H.2 (no zero divisors in H_{Λ,W}; recurrence of the support;
without ℚ-independence)** — new as far as we can tell; Theorem L / Cor L_d valid in the stronger blind form (no growth conditions) but known/known in
substance (Nazarov 1993 §3.5; periodic gaps + Benedicks). **N161 = PARTIAL in repo.** The paper must present Theorems B, H as the new content, Theorem L as
known, drop the invalid "[open]" label of Remark L.1 and the failed heuristic of Remark B.3, and apply the other fixes.

## Second pass (constructor B, finished 2026-12-09 00:04 PT; `constructor_B.md`, md5 9177891adad5c5efbfe93bbeb51d8654, commit 5505a443)
Target: Problem `prob:dioph` of the final paper (a Riesz skeleton with (S1), (S2) and Λ + [−W, W] + cℤ of full measure for every c > 0) and
consequences for Problems M1–M3. Claims: Theorem 2 (criterion: if no β ≠ 0 has Σ_j ‖βk_j‖ < ∞, then αΛ_{≥N} + ℤ is dense for every α ≠ 0, N ≥ 1);
**Theorem 1** (Problem dioph answered positively: k_j = Wθ^j, A_j = A, θ = p/q > 4A + 1 rational with q ≥ 2, e.g. θ = 11/2: (S1), (S2) and
Λ + [−W, W] + cℤ = ℝ for every c; tails; equidistribution); Theorem 3 (random bounded ratios, a.s.); Corollary 4.2 (every non-Pisot θ > 4A + 1);
Proposition 4 (the Pisot ratio (5 + √29)/2 fails); integer θ fails; Proposition 5 (Σ A_j k_j/k_{j+1} < ∞ ⇒ a periodization gap, no example);
Corollaries 5.1, 5.2 (the class of the paper's Problem 1 is non-empty, so Theorem thm:B has content there); Proposition 6 (Zak fibres grow like
N^s, s = log(2A+1)/log θ, e.g. N^0.644 for θ = 11/2); Proposition 7 (limits of product-type functions are nonzero a.e.). Open: the main question
(general functions on these skeletons, Problem 1′).
- Blind reconstruction B, level 2 (bc-36753f00…, `blind_reconstruction_B.md`, md5 80a5b5acf738c8b29bb07f3f5d5f095e), finished 00:23 PT, from
  `blind_statements_B.md`: R1–R5 proved, none false. Precisions: R1 needs every A_j ≥ 1 (fails if A_j = 0 is allowed); R2 elementary (answers
  prob:dioph); R3(a) the cover misses 13.78% of every period; R4: the non-Pisot part by Pisot's 1938 theorem (all real θ > 1, transcendental
  included); the random part needs a non-concentration condition on the law of the ratios (a bounded density suffices; atoms at integers give a
  counterexample); R5 convergence even in L².
- Hostile audit B (bc-fe086a53…, `audit_hostile_B.md`, md5 bc605ce9e99a34c09461f8082ae0551e), finished 00:35 PT: no fatal error; every proof
  closes; (S1), (S2) hold exactly as defined; numerics reproduce. Theorem 1 VALID WITH FIXES; Theorem 2 VALID WITH FIXES (not new); Theorem 3
  VALID; Corollary 4.2 VALID WITH FIXES (Pisot's ℓ² theorem, no algebraicity needed); Proposition 4 VALID; Proposition 5 VALID WITH FIXES;
  Corollary 5.1 VALID; Corollary 5.2 and Proposition 6 VALID WITH FIXES; Proposition 7 VALID. **Serious, attribution:** D. Berend, "IP-sets on
  the circle" (1990) is uncited: his Prop. 2.1(1) is Theorem 2 with the same proof, his Prop. 2.2 and Thm 3.2(1) cover Theorem 1(3) and
  Proposition 5; with Bugeaud's Cor. 2.6, Theorem 1 is a short corollary, so the novelty claims must change.

## Coordinator's verdict, second pass (00:37 PT)
**VERIFIED (hostile audit + blind reconstruction):** **Problem `prob:dioph` has a positive answer** — e.g. A_j = 1, k_j = W(11/2)^j: (S1), (S2)
and Λ + [−W, W] + cℤ = ℝ for every c > 0; more generally every non-Pisot θ > 4A + 1 and (under a non-concentration condition on the law) almost
every skeleton with random bounded ratios; the Pisot ratio (5 + √29)/2 and integer ratios fail, and so does every skeleton with
Σ A_j k_j/k_{j+1} < ∞; hence the class of the paper's Problem 1 is non-empty, and Theorem thm:B (no indicator functions) has genuine content
there; on these skeletons the Zak fibres grow polynomially and limits of product-type functions are nonzero a.e. (Propositions 6, 7).
**Credit:** the density criterion (Theorem 2) and parts of Theorem 1(3) and Proposition 5 are Berend (1990); with Bugeaud's Cor. 2.6 the answer to
Problem dioph is a short corollary of known results — new as far as we can tell are only its application to the Nazarov–Olevskii setting
(Corollary 5.2) and Propositions 6, 7. Apply the hostile's fixes. **N161 stays PARTIAL (slightly stronger):** the main question remains open.
Paper: version 2 of `paper/density-zero-spectrum/`.
