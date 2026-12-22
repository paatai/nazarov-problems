Curated by Paata Ivanisvili

# AUDIT — target `centered-lerner-inequality` (N023; eighteenth pass, third run; 21 December 2026, PT)

Problem: N023, "Does Lerner's inequality hold for the centered maximal function operator when n = 1? n = 2? What about 1 < p < n/(n−2) and n ≥ 3?" Consequence for N029, question (b).

## Verdict (21 December 2026, 21:52 PT): VERIFIED — N023 is solved, the answer to all three parts is yes

**Verified statement.** Let K ⊂ ℝⁿ be a centrally symmetric convex body, M_0 f(x) = sup_{r>0} |rK|^{−1}∫_{x+rK} f, and let 1 < p < n/(n−2) if n ≥ 3, 1 < p < ∞ if n ∈ {1,2}. There is C = C(n,p), independent of K, with ‖f‖_p ≤ C‖M_0 f − f‖_p for all 0 ≤ f ∈ L^p(ℝⁿ); hence ‖M_0 f‖_p ≥ (1 + C^{−p})^{1/p}‖f‖_p.
For balls and n ≥ 3 no such constant exists for any p ≥ n/(n−2). So for balls Lerner's inequality holds if and only if n ≤ 2 or p < n/(n−2).
*Lemma (sets), n ≥ 3:* there are c_0(n) > 0 and N = N(n,M) with |{M_0^N 1_E ≥ c_0M^{−(n−2)/n}}| ≥ c_0M|E| for all M ≥ 1, all measurable E with 0 < |E| < ∞ and all K.

## Files

| file | md5 | content |
|---|---|---|
| `SKETCH.md` | a2b3d502c732b8b5ada8c75b548d411f | coordinator's sketch, 19:23 PT |
| `constructor_A.md` | e2deacdf0179d8086d08aee151eef621 at the time of both checks; now c0449f2a79e620d19ed15ebe2be7abb2 (errata appended, nothing else changed) | the complete proof, 19:40 PT; `code_A/radial_n3.py`, `code_A/lemma71_check.py` are evidence only |
| `constructor_A2.md` | 7ede316cf8f14b9b45417c6c9f6b222d | critical exponents for general bodies, 21:13 PT; **one check only**, see below |
| `audit_hostile_A.md` | 6692f5cbd383a1b18ed940a92c7930d7 | hostile audit of both files; `code_audit_A/` |
| `blind_statements_A.md` | 0cdf542a510d43545864ea58cd8d85e8 | hypotheses and conclusions given to the blind reconstruction |
| `blind_reconstruction_A.md` | ced91866585560d8e819ee69f79b8289 | blind reconstruction, level 1; `code_blind_A/` |

## The two checks

- **Hostile audit A** (20:16–21:19 PT), Part I: Theorem 1, Theorem 2(a), (b), the Lemma, the failure for p ≥ n/(n−2), the second proof in Section 10 and Remark 8.1 (lacunary radii): **VALID**, no gap. Sections 12, 13, 15 (context, credit, sheet text): VALID WITH FIXES, all editorial. Source, operator and class of functions were compared with an archived copy of the 2013 poster;
  the known cases n = 1, 2 and the failure for p > n/(n−2) were read at the source. Own numerics in ℝ³ (infimum over radial functions for p up to 3.2, sets of small density) agree.
- **Blind reconstruction A, level 1** (hypotheses and conclusions only; 19:33–20:04 PT): Theorem 1 with "if and only if", the Lemma (for every K) and Theorem 2: **VALID**, with complete own proofs; no statement needed a correction. Differences: averages over the heat kernel for balls (this makes the main step a few lines), a covering with finitely many balls and the factor 3,
  the covariance normalization of K. The central step (number of visits divided by its maximum) and the reduction from iterates to M_0 are the same. Disclosed there: one web search returned three lines of a public progress log of this project, on a different target.
- **Third reading** (recorder, 21:52 PT): the blind reconstruction was read line by line and is correct; its proof for balls is the one printed on the sheet N023, together with the changes for other bodies and n ≤ 2 (Lemmas 6.2, 7.1 of `constructor_A.md`, Lemma 6.2 and Proposition 6.3 of the reconstruction).
  In addition the report of the second literature sweep (`catalog/recheck/sweep2_A.md`, block N023) contains an independent derivation of the sketch and a second route through superharmonic functions (outline only).

## Fixes

| fix | subject | applied |
|---|---|---|
| F1 | 25 stray line-number prefixes in the raw text of `constructor_A.md` | listed in "Errata after the audit" (E1); the file is not rewritten |
| F2 | "other than balls" → "other than ellipsoids, n ≥ 3" | errata E2; correct on the sheet |
| F3 | credit: Korry does not iterate M_0; Kinnunen–Martio, Zbarsky | errata E3; correct on the sheet |
| F4 | citing work arXiv:2612.32660v1; Martín–Soria 2006 | errata E4; Martín–Soria is on the sheet |
| F5 | n = 1: independence of K is trivial; signed f | errata E5; the first point is on the sheet |
| F6 | statements of openness on the sheet | replaced |

## Known and new

- **Known:** n = 1 (Ivanisvili–Zbarsky 2019 for p < 2, Pérez Lázaro 2020 for all p); n = 1, 2, all p and K, with constants depending on K (Zbarsky 2021); n ≥ 3 with p close to 1 (same papers); failure for balls and p > n/(n−2) (poster of 2013; fixed points: Korry 2001). The reduction from iterates to M_0 is from Ivanisvili–Zbarsky and Zbarsky.
- **New as far as we can tell** (searches of 21 December 2026 in the audit, in the reconstruction and in the sweep): the inequality for n ≥ 3 in the whole range 1 < p < n/(n−2), for every K; the independence of K for n = 2, which Zbarsky called likely (his Remark 2); the Lemma. Failure at p = n/(n−2): earlier remark of this project (`targets/mini-observations/AUDIT.md`, item O4).

## By-products (not on the sheet N023)

- *N029, question (b).* Since M_λf ≥ M_0f, for n ≥ 3, 1 < p < n/(n−2) and every K the best constant ε*(n,p,λ) is bounded below by c(n,p) > 0 for all λ ∈ [0,1]: no decay as λ → 0. This is on the sheet N029, item (v).
- *Heat maximal operator* (reconstruction, Section 7, item 8; checked by the recorder): the proof for balls uses only G_t∗h ≤ M_0h, so for n ≥ 3 and 1 < p < n/(n−2) also ‖f‖_p ≤ C(n,p)‖sup_{t>0}G_t∗f − f‖_p, 0 ≤ f ∈ L^p.
- *Behaviour at the endpoint* (reconstruction, Section 7, item 3; checked by the recorder): for balls the best C(n,p) satisfies C(n,p)^p ≥ c_n/(n − (n−2)p), so it tends to ∞ as p ↑ n/(n−2). The exponent (n−2)/n in the Lemma cannot be improved, and N must grow with M (items 1, 2).

## One check only (not on any sheet)

`constructor_A2.md` was audited (Part II of the audit: all statements **VALID**; editorial fixes G1–G5 there, not applied), but it was not part of the blind reconstruction. For a body K ⊂ ℝⁿ let p_0(K) be the supremum of the exponents for which Lerner's inequality holds, q_0(K) the infimum of the exponents p for which M_0 has a nonzero fixed point in L^p (∞ if there is none),
v_K = lim_N M_0^N 1_K, and α(K) = lim_{R→∞} −log(inf_{RK}v_K)/log R.
1. The inequality holds for all p < p_0(K) (Jensen); v_K is the smallest fixed point up to a factor; p_0(K) ≤ q_0(K). p_0 is determined by indicator functions.
2. For n ≥ 3: q_0(K) = n/α(K) and 1 + (2/n)q_0(K) ≤ p_0(K) ≤ q_0(K). Equivalent: Lerner's inequality for p = n/(n−2); p_0(K) > n/(n−2); q_0(K) > n/(n−2); A_r|·|^{2−n}(x) > |x|^{2−n} for some x and r (K isotropic). So for the cube and the cross-polytope the inequality holds beyond n/(n−2).
3. If the inequality fails for (p,K_1), it fails for (p,K_1×K_2). For K = B^{n−1}×[−1,1], n ≥ 20000: p_0(K) ≤ (n−1)/(n−3) < q_0(K). So the absence of fixed points in L^p does not imply the inequality on a whole interval of exponents.

To record them, a blind reconstruction of 2 and 3 is needed. The wording that the audit accepts for the sheet is in `audit_hostile_A.md`, II.5.

## What stays open

For n ≥ 3 and K not an ellipsoid: the value of p_0(K) (Zbarsky's question; verified: p_0(K) ≥ n/(n−2)). The best constants.

## Where it is recorded

Sheet N023 (solved, with proof); sheet N029, item (v) and "Still open"; `paper/mini-observations` version 2.1 (one sentence that called the range open); `catalog/openness/A2_weights.md` (P089-Q1, P107-Q1). Not changed yet: `paper/uncentered-maximal-dimension/main.tex`, lines 86, 1295 and 1310 (open problem 4), which say that the centered inequality for n ≥ 3 is known only for p close to 1.
