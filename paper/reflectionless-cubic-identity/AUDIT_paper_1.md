Curated by Paata Ivanisvili

# Paper audit 1 — `paper/reflectionless-cubic-identity`

**Object:** `main.tex`, md5 fba249c8b6e8bc3d7c32f597df70a1bf (24 pages), the same at the start and at the end. Tuesday 22 December 2026, PT: start 11:45, final 12:12. `AUDIT_paper_2.md` and `code_audit2/` were not opened.

## Verdict: ACCEPT WITH FIXES — FATAL 0, MAJOR 0, MINOR 9

All theorems are correct as printed, and I found no gap that affects a statement. One step in the proof of Theorem 6 is wrong as written (M1) and is repaired by one line. The other fixes concern one reference inside a proof, the credit, and wording. All replacements are in `code_audit1/fixes.diff` (use `patch -p1` in the paper folder; it compiles without warnings or overfull lines, 25 pages). A separate `optional.diff` contains a stronger remark that needs a second check.

## 1. Proofs, line by line

| Part | What I checked | Result |
|---|---|---|
| Lemma 2.1 | against the source: Definition 3.4, (3.16), (3.18), (4.1), Lemmas 5.2 and 7.1 of [JN18]; signs, constants, no L² hypothesis | correct |
| Lemma 2.2 | corrected test functions f_n, the three regions, order of the limits n, τ, T | correct |
| 2.2 | (2.3), γ = (2−κ_c)/4, (2.6), (2.7) with the constant 2A | correct |
| Theorem 7(a), (b) | antisymmetry; coordinates; sizes of α and ∂_tα; continuation of (3.2) to Re ζ = −κ/2, the pole for l = 0; own quadrature | correct |
| Theorem 7(c) | the four real parts; 0 < Θ_l < π in the three cases; (3.7) and (3.8); own test at 250 000 points | correct |
| Lemmas 3.1, 3.2 | uniformity for κ → 0, large and small ξ, the case l = 0 | correct |
| Lemma 4.1 | (4.3); the kernel bound for t ≥ r and t < r; both parts with \|a−b\| < 4ε | correct |
| Lemmas 5.1, 5.2 | (5.3), the cancellation of 𝖳_δ(z), pairs closer than δ, (5.5), (5.6) | correct |
| Lemmas 6.1, 6.2, Prop. 6.3 | homogeneity, atoms, translations; exclusion of point masses by (iii); bad pairs; (6.5) | correct |
| Section 7 | absorption; Step 1 (factor Z/(2τ₀)); induction on κ; exponents of (7.5); Theorem 5 | correct |
| Lemma 8.1, Prop. 8.2 | order of the limits ε → 0, κ → κ_c; b_κ in a compact subset of (0,2) | correct |
| Lemma 8.3, Prop. 8.4 | doubling radii; (8.8), (8.9) with Hardy's inequalities; iteration R → 4R; Step 4 | correct |
| Theorem 8.5, Theorems 1, 3, Corollary 4 | both cases s ≤ g and s > g; (8.12), (8.13); M_* = 0, then 𝒮 = 0; exponents; roots for k = 2, 3, 4 and k ≥ 5 | correct |
| Section 9 | against [MP, Theorem E]; scaling, the pairing for bounded densities | correct |
| Section 10 | (10.2), Lemmas 10.2–10.10, blow-up, contradiction | correct after M1 and M2 |

No proof uses a computation. The two programs in `code/` give the printed output again. My program is `code_audit1/check_identity.py`: the multiplier of Theorem 7(b) for six triples in d = 3, …, 6 (relative error below 10⁻⁷), the sign of β_l, the constant in (3.7), and all exponents symbolically.

## 2. Issues (all MINOR)

**M1 (lines 884, 890, 900, 1003): the norm ‖·‖_M is not invariant under rotations.** It is defined by the partial derivatives ∂^α. So "δ [is] compatible with rotations" and "(10.4) does not change" are false as written, and the rotation of λ_i to L_i = ℝ^k × {0} is not justified. *Repair:* define ‖f‖_M by the norms of the multilinear forms D^jf, j ≤ 2. This norm is invariant, and every other step of Section 10 holds for it without change. The inequality δ⁰ ≤ δ becomes δ⁰ ≤ dδ, which only changes the constant in Theorem 6. The same slip is in the source (`blind_reconstruction_A2.md`, Section 3); the recorded theorem stays true, because the two norms are comparable.

**M2 (line 1159): (10.19) for all f with ‖f‖_M < ∞.** "By (10.14) and approximation" is not enough: functions with compact support are not dense in this norm. Lemmas 10.5(b) and 10.6 give the missing bound.

**M3 (Section 1.5): the method of Section 10 has a predecessor.** [JNT18, Section 11] uses a blow-up at a plane in which the distances from the plane are divided by the coefficient; the limits are graphs of harmonic functions. This has to be said. Also, [JNT18, Theorem 3.2] is about Jones' β-coefficients, not about distances to multiples of ℋ^k, and it needs no lower bound for μ either.

**M4 (Section 1.5): credit for the absorption scheme.** The domination of scales comes from Jaye, Nazarov, Reguera and Tolsa (Mem. Amer. Math. Soc. 266 (2020), no. 1293); [JN16] says so just before its Section 5. New reference.

**M5 (Section 1.5): maximum principle for d−1 < s < d.** It is due to Eiderman, Nazarov and Volberg; [EN18, Section 1] only reports it.

**M6 (Section 1.5): Vihtilä.** The statement used is Theorem 5 of [Vih96]. I compared it: it needs positive lower and finite upper density and bounded truncations between r and 1, which is what [JN18, Lemma 7.1] gives.

**M7 (Section 1.6): "open for s = 1" is false for d = 2**, where s = 1 = d−1 is known. Add "Let d ≥ 3".

**M8 (Section 1.5): definition for 0 < s ≤ 1.** Section 1.1 defines reflectionless measures only for s > 1; Sections 1.5 and 1.6 use them for s < 1.

**M9 (line 130): rounding.** (1+√17)/2 = 2.5616, so 2.562, not 2.561. (The sheets have the same rounding.)

*For the final version:* lines 202, 1169 and 1170 are place holders in comments. If the section on the limits of the method is added, it rests on `constructor_A4.md`, which had no audit when I read it.

## 3. Section 1.6: what stays open

Compared with the sheets N047, N052, N055, the index and the newest targets: every sentence agrees with the record, apart from M7. `reflectionless-growth-3` concerns another problem (N060) and changes nothing here.
* *Question 1.2(a):* no result on non-integer s in [4/3+η_d, d−1) found. For 0 < s < 1 the restriction to bounded transforms can be removed, see Section 5.
* *Maximum principle:* an abstract of a talk by Eiderman (2026, mathnet.ru) still calls it open outside 0 < s < 1 and d−1 ≤ s < d.
* *Question 10.4:* the quotation is exact, the list of open cases is right, including the integers 2 ≤ s ≤ d−2.

## 4. Sources and credit

*Opened and compared:* [JN18] (all quoted numbers), [JN19] (Questions 1.2, 10.4, Propositions 3.3, 10.2, Section 2.3), [EN18] (Conjecture 1.1, Section 1, Theorem 2.3), [PT15] (its definition contains the bound on L²(μ), as the paper says), [JNT18] (Theorem 3.2, Section 11), [JN16], [CPT16], [CGLT16], [Tol09] (the places used), [Vih96] (Theorem 5), [RSF] ((3.3), (4.1), Lemmas 4.2, 6.1, Theorem 1.1), [MP] (Theorem E), [PG] (Theorem 1). Bibliographic data of the published papers compared with Crossref: all correct. [Mat95, Theorem 6.9] is quoted from memory by me, not opened.

*Novelty:* web searches, arXiv, and the works that cite [JN19] gave nothing on nice measures for 1 < s < d−1. The list of works citing [JN18], [EN18] and [PT15] was not available today. "As far as we know, Theorems 1–7 are new" is fair; for Theorem 7 the paper says that the case κ → 0 is in [RSF].

*Comparison with `errata_A.md`* (md5 62acb2355d11f026045f468f52fb24e8): both corrections concern remarks on numerical experiments and on other kernels in Section 10.4 of `constructor_A.md`. The paper contains neither remark, so nothing has to be changed. Its explanation in Section 1.4 (multiples of ℋ^k on k-planes are not seen at σ = k) agrees with the errata.

*Record:* no statement goes beyond the sheets and `AUDIT.md`. House style is respected.

## 5. Optional (needs a second check): `optional.diff`, to be applied after `fixes.diff`

**The bound on L²(μ) is automatic.** For all 0 < s < d the s-Riesz transform of a nice reflectionless measure is bounded on L²(μ). *Proof.* By [JN18, (3.16) and Lemma 7.1] the function T_ε(1), defined modulo constants, is bounded uniformly in ε; passing from the sharp truncation to K_{s,ε} costs at most ε^{−s}μ({|x−y| ≤ ε}) ≤ C. The kernel is odd, so ∫_Q T_ε(1_Q) dμ = 0 and T_ε* = −T_ε. The T(1) theorem of Tolsa for measures with μ(B(x,r)) ≤ Cr^s (Adv. Math. 164 (2001), Theorem 1.3; s need not be an integer) applies. ∎

So the theorem of Prat and Tolsa covers all nice reflectionless measures for 0 < s < 1, and Question 1.2(a) has a positive answer there without a restriction. The sentence of the paper that boundedness on L²(μ) "is not assumed" is true, but this hypothesis would not have been a restriction.
