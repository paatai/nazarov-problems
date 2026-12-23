Curated by Paata Ivanisvili

# Confirmation of the merged paper `paper/busemann-k-intersection` (problem N118)

File read: `main.tex`, md5 `b325bbf7a5dadd9e8de61b869269e0ba` (963 lines). Independent reader; did not write, audit or merge the paper. 21 December 2026, 17:30–17:47 PT, final version.

**Verdict: CONFIRMED.** `main.tex` needs no correction. One md5 value in `STATUS.md` is out of date (Section 5).

## 1. The demanded fixes

The audited draft (md5 `fc68e67f…`, commit b86b7be5) was compared word by word with the final file. The differences are the passages below and small consequences of them (range 2 ≤ k < n/2 in Section 1.4, k < N in Section 1.2, k < n/2 in Section 7.3, new wording of the reason why (S)_{N,k} fails). No theorem, lemma or displayed constant changed.

| Fix | Place in the final text | Correct in context | Damage |
|---|---|---|---|
| Audit 1, F1 (Milman–Shabelman–Yehudayoff, k = 1) | Section 1.4, displayed formula; [MSY25] | yes; passage to (1.6) re-derived (Section 3) | none |
| Audit 1, F2 (negative answer for every k > n/2) | Section 1.1; also abstract, Sections 1.4, 7.3 | yes; duality re-derived | none |
| Audit 1, F3 (is convexity needed) | after Theorem 3 | yes: "for k < n/2 it is not"; √(n/(2k)) ≤ C log n holds exactly for k ≥ cn/log²n | none |
| Audit 1, F4 (Rogers) | Sections 1.3 and 3; [Rog57] | yes; [BLL74] kept | none |
| Audit 1, F5 (Γ in Section 6) | Section 6.1 | yes; the gamma function does not occur in Section 6, and in Section 7.3, where it does, g_{[k]} is not used | none |
| Audit 1, F6 (what was tested) | Section 7.3 | yes | none |
| Audit 2, 1 (range of k; k ≤ n/2 in the survey; k = n−1) | Section 1.1, after Theorem 1 | yes; the deleted remark on strict inequality in (b) is contained in Section 1.1 | none |
| Audit 2, 2 (convexity) | after Theorem 3 | yes, same point as F3 | none |
| Audit 2, 3 (formula for \|IK\|) | Section 1.4 | yes, same point as F1; for Busemann 1953 the more careful text of audit 1 was taken | none |
| Audit 2, 4 (Koldobsky, Corollary 4.9) | end of Remark 1.1(i) | yes; ranges n ≥ 3 for m = n−2 and n ≥ 4 for m = n−3 are right | none |
| Audit 2, 5 (Grinberg) | Section 1.4 | yes; agrees with the sheet and with Saroglou–Wannerer | none |
| Audit 2, 6 (status of (M)) | abstract, Section 1.2 | yes: "would follow", "which is open", "only if N/k is an integer" | none |
| Optional text of audit 2 (Young's inequality) | not applied; one paragraph at the end of Section 3.2, [BL76] | yes, re-derived (Section 3) | none |

## 2. Statements

Compared with `AUDIT.md`, `constructor_A.md`, `audit_hostile_A.md`, `blind_reconstruction_A.md` of the target and with the sheet N118: Theorem 1 (a), (b); Theorem 2; Corollary 1.2; Theorem 3; Theorem 4 with classes (i)–(iv); Theorem 3.1; Proposition 5; Lemma 7.1, Corollary 7.2. The quantifiers, the ranges (k < n/2 strict, l ≥ 3, j ≥ 2 and jk < n, 1 ≤ k < N), the equality cases and the constants are the same. Nothing is stronger than what was verified. The negative answer for all k > n/2 is credited to Yaskin's local theorem and duality, not claimed as new. (M) is stated for all nonnegative χ in L¹∩L^p; as a hypothesis this is not weaker than the form on the sheet, and the two are equivalent.

## 3. Proofs

All changed passages were read line by line. The whole paper was read once and the displayed constants recomputed, in particular the complete proof of Theorem 1: Lemmas 2.1, 2.3, 2.4, Theorem 3.1 with both proofs of the equality cases, (4.1), (4.2) = (1.6) with the constant k^l/n, and part (b) by duality. Every step is justified.

The new passages:
- *Section 1.1.* L near a ball, not an ellipsoid, K = I_{n−k}L: |K| < |I_{n−k}B_L|, so I_kB_K is strictly smaller than B_L. The parameter n−k < n/2 is in the range of Yaskin's Theorem 5; such L exist by Remark 1.1(ii).
- *Section 1.4.* 2δ(det X) = ∫δ(Xθ)dθ; with t_i = θ_i/θ_1 one has dθ = |θ_1|^n dt, two half spheres and 2^{n−1} sign patterns, so |IK| = 2^n·(1/n)∫J(K, s_2K, …)∏s_i^{−n}ds = 2^n|I_1K|. This is (1.6) for k = 1.
- *End of Section 3.2.* The exponents are 1/p_i' = (R_i²/u_i²)/Σ_j(R_j²/u_j²), so Σ1/p_i = l−1 and 1 < p_i < ∞. The norms of exp(−u²‖·‖_K²) depend only on |K|. In the equality case all ‖·‖²_{K_i} are multiples of one quadratic form. Valid for all real k_i > 0 with sum n.
- *Section 7.3.* (S)_{N,k} is false for integers N/2 < k < N, because it implies (1.3) in ℝ^N.

Own numerical checks (evidence only): |I_kK|/|I_kB_K| for bodies of revolution with a zonal harmonic of degree 4: 1.00087 for (n,k) = (5,3), 1.00160 for (3,2), 1.00026 for (7,4), 1.00019 for (8,5); below 1 for (5,2), (7,3), (8,3), (6,2). The constant 1.12 of Section 7.3 is 1.1124. Remark 1.1(i) on balls, the multipliers μ_j, Lemma 5.1 for all n < 200, and the bound at the end of Section 3.2 (3000 random triples of ellipses, no violation; equality for dilates of one ellipse) are confirmed.

## 4. Open problems, credit, form

- Section 7.3 lists k < n/2 with k ∤ n and the equivalent reversed inequality for n−k ∤ n. Neither the paper nor the sheet proves any of these.
- Credits agree with the sheet. Strongest wording for novelty: "we do not know of earlier proofs".
- Opened and compared with their use in the paper: Yaskin (Theorem 3 with the remark, Theorem 5, Question 1), Koldobsky–Paouris–Zymonopoulou (Theorem 1.3, Question 3 and the sentence before it), Milman–Shabelman–Yehudayoff (Theorem 1.9, Corollary 1.10), Saroglou–Wannerer (Theorem 1.3, Remark 1.2, text on Grinberg), Langharst–Manui–Zvavitch (Definition 2, Theorem 15 and the sentence after it). All as quoted. The data of [BL76], [MSY25], [Rog57] agree with Crossref.
- Author line and Acknowledgments sentence exactly as prescribed, once; no other mention of tools, companies or addresses; PDF metadata correct.
- Compiled in a copy, three passes: 0 errors, 0 undefined references, 0 overfull boxes, 2 underfull lines in the bibliography, 20 pages; the text is identical with that of `main.pdf`. All 28 entries are cited, no duplicate labels.

## 5. Other findings

- `STATUS.md`, table "Sources": the md5 for `problems/N118-*/problem.tex` is that of the version of 14:50 PT which the writer read. The sheet was corrected together with the final paper. Replacement for that line:

```
| `problems/N118-*/problem.tex` | `953abeea12e9917c90b308c3ad8badca` (version read by the writer; after the corrections of 16:27 PT: `5903f152d115d3d3e8ac885f7faf4099`) |
```

  All other md5 values in `STATUS.md` agree with the files.
