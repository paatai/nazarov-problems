Curated by Paata Ivanisvili

# STATUS: paper/reflectionless-cubic-identity

Status: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied)

**31 December 2026, 08:25 PT: note on later results; the paper stays FINAL.** Question 1.2(a) of Jaye and Nazarov has a positive answer, and the maximum principle of Eiderman and Nazarov holds, for 1 < s ≤ 1.4012 in every dimension d ≥ 3 (`paper/reflectionless-every-dimension`) and for d = 3 for 1 < s ≤ 1.471 (for s > 1.4012 only in `targets/riesz-reflectionless-middle-range`, not in a paper); computer-assisted for s > 4/3; sheets N047 and N052. Until now only this file said so. No theorem, no proof and no number changed; the version number and the date on the first page stay. **The new text was not read by the paper auditors.** Exact text: `REVISIONS.md`, last section. 25 pages. `main.tex` md5 `7fd2e7c9cc01efdd04c29462c21bab52` (before: `0048a95ea418300841d9b03c01c4a32c`), `main.pdf` md5 `7e72be499e0326a92f0d13dfda461c7b` (before: `d4fc08e59ec6b5023c10d97515e32f4b`). Build: three runs of pdflatex; no errors, no undefined references, no overfull boxes.

**30 December 2026, 19:47 PT: note on later results; this paper stays FINAL, `main.tex` and `main.pdf` are unchanged.** Question 1.2(a) of Jaye and Nazarov is now answered with yes in every dimension d ≥ 3 for all 1 < s ≤ 1.4012 and slightly beyond (`targets/riesz-reflectionless-all-dimensions/AUDIT.md`; sheet N052, Theorem VII), and for d = 3 for all 1 < s < 1.471 + ε₀, where ε₀ = 0.0005 is possible (`targets/riesz-reflectionless-middle-range/AUDIT.md`, Part III; Theorem VI). For s > 4/3 the proofs are computer-assisted; they have passed hostile audits and blind reconstructions, and they are not in a paper yet, except for d = 3 and s ≤ 7/5. (Added at 23:05 PT: the part s ≤ 1.4012, for every d ≥ 3, is in the final paper `reflectionless-every-dimension` now.) So the maximum principle of Eiderman and Nazarov holds for these s (sheet N047). In the third dated note in Section 1.6 the open non-integer s begin now at 1.471 + ε₀ for d = 3 and at 1.4012 + η′_d for d ≥ 4, with some η′_d > 0 that is not computed.

**30 December 2026, 14:05 PT: third note extended.** Section 1.6: for d = 3 the range "abs(s − 7/5) < ε₀" is replaced by "1 < s < 7/5 + ε₀", for Question 1.2(a) and for the maximum principle (`paper/reflectionless-middle-range`, Theorems 1.3 and 1.4, draft at that time, final since 15:50 PT; computer-assisted; `targets/riesz-reflectionless-middle-range/AUDIT.md`, Part II). Open for d = 3 are now only the s with 7/5 + ε₀ ≤ s < 2 that are not slightly smaller than 2. One reference added; no theorem and no proof changed. `main.tex` md5 0048a95ea418300841d9b03c01c4a32c (before: 1a0f88aef84fedc259a6aaa9bf21fc13), `main.pdf` 25 pages. Details: `REVISIONS.md`.

**30 December 2026, 12:24 PT: third note on later results.** Dated note at the end of Section 1.6: for d = 3 Question 1.2(a) and the maximum principle are settled for the s close to 7/5 (`targets/riesz-reflectionless-middle-range`, not yet in a paper); the condition on (n, d) of the second note is written out; the ranges that are open now. No reference added; no theorem and no proof changed. `main.tex` md5 1a0f88aef84fedc259a6aaa9bf21fc13 (before: 499b9d378eb55eb518f6b464f4182a64), `main.pdf` 25 pages. Details: `REVISIONS.md`.

**30 December 2026, 07:57 PT: note on a later paper.** Dated note in Section 1.6: Question 10.4 of Jaye and Nazarov is answered with yes for all d ≥ 3 and all s ∈ (1, d − 1), integer or not (`paper/reflectionless-growth-remaining-orders`, version 1.1, final); the strong form ε = s/2 is open. One reference added; no theorem and no proof changed. `main.tex` md5 499b9d378eb55eb518f6b464f4182a64 (before: 5e35a3aac135a17defd7adce30ecefe1), `main.pdf` 25 pages.

**30 December 2026, 04:49 PT: note on a later paper.** Dated note in Section 1.6: Question 10.4 of Jaye and Nazarov is answered for many orders, for example for all s ≠ 3 if d ≤ 11 (`paper/reflectionless-growth-all-radii`, version 2.0, final). One reference added; no theorem and no proof changed. `main.tex` md5 3b11af37edf6d0b90fe9090b5617db78 (before: 30c2b95655c408fa0efd00ea05384e45), `main.pdf` 25 pages.

**30 December 2026, 05:47 PT: second note on later papers.** Dated note in Section 1.6: Question 1.2(a) of Jaye and Nazarov and the maximum principle are settled for more orders (`paper/reflectionless-near-integers` and `paper/reflectionless-below-codimension-one`, both final; `paper/riesz-max-principle-integers`, draft of 30 December 2026, for integer orders). Three references added; no theorem and no proof changed. `main.tex` md5 5e35a3aac135a17defd7adce30ecefe1 (before: 3b11af37edf6d0b90fe9090b5617db78), `main.pdf` 25 pages.

- **Title:** Reflectionless measures for Riesz transforms of non-integer dimension: non-existence for 1 < s ≤ 4/3, and growth. **Version 1:** 25 pages, 18 references, `amsart`, merged 22 December 2026, 12:20 PT. (Draft 1: 24 pages, 11:28 PT.)
- **Problems:** N052(a), N047, N055; all three stay partial with this paper (N055 is solved since 30 December 2026, see the note above). The paper says what stays open in Section 1.6.
- **Target:** `targets/reflectionless-square-function/` (record of 22 December 2026, 04:51 PT and 05:38 PT: VERIFIED, partial).

## Files

| File | md5 |
|---|---|
| `main.tex` (1229 lines) | 30c2b95655c408fa0efd00ea05384e45 (since 29 December 2026: one sentence in Section 1.6 says that the maximum principle for s = 1 is now proved in [MP, Theorem F]; before: 107fe127537c5083588be3ae9446a34d) |
| `main.pdf` (25 pages) | cd907697d80a686aefc5099acfe9bdaa |
| `AUDIT_paper_1.md` (0 fatal, 0 major, 9 minor) | 65c58a407701ec7986907f71e1193df4 |
| `AUDIT_paper_2.md` (0 fatal, 0 major, 4 minor) | cda9d8ceeaa8536ceadb8e4aecf08490 |
| audited draft 1, `main.tex` | fba249c8b6e8bc3d7c32f597df70a1bf |
| source: `AUDIT.md` | cb82d2dc4022d920e3face0f6d5f9fec |
| source: `constructor_A.md` / `errata_A.md` | 457dd5fbacb906f890c05e96dba47a9b / 62acb2355d11f026045f468f52fb24e8 |
| source: `constructor_A2.md` / `errata_A2.md` | 0e40260663450aaac7385bf7bb3955ff / 269473946f2b0de7ddc70cdae18f4ba1 |
| source: `audit_hostile_A.md` / `audit_hostile_B.md` | 0490b35fcc79ac360a37711c8686a476 / 9faaa6b9b6745834b35ee050fa6d4205 |
| source: `audit_hostile_A2.md` (Section 4: short proof at the exponent 2k/3) | 60fc39393268ca47649851a13670eef3 |
| source: `blind_reconstruction_A.md` / `blind_reconstruction_A2.md` | 9628ec033f619775e37b2c6153b98ff6 / 6b0cb1a680647f87476f36a4b73f0192 |
| quoted: `paper/riesz-square-function/main.tex` = [RSF] | b8ca2dae8913cc8caa06d9163398a2be |
| quoted: `paper/riesz-max-principle/main.tex` = [MP] | d45f5bf1b5b4b7c8e22a0d8bcdee7516 |
| quoted: `paper/reflectionless-growth/main.tex` = [PG] | def5dd6777232e9309c7583c82ec1763 |

Every change: `REVISIONS.md`.

**Deviations from the audits:** none in the required fixes. Where both audits treat the same point (three times, all in Sections 1.1 and 1.5), the shorter wording of audit 2 was taken. The optional remark of audit 1 (the bound on L²(μ) is automatic) is not in the paper; see `REVISIONS.md`.

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory: no errors, warnings, undefined references, overfull or underfull boxes. No git command that writes was run. **No proof uses a computation.** `code/` contains two small checks (evidence only): the identity of Theorem 7(b) for five triples (s,κ,l) in d = 3, agreement to about 1e-5, the error of the quadrature; the exponents and the kernel bound in the proof of Lemma 4.1.

## Theorems and sources

| Paper | Record (`AUDIT.md`) | Sheet | Printed proof |
|---|---|---|---|
| Theorem 1 (μ = 0 for 1 < s < 4/3+η_d) | Theorems 1, 5(a) | N052 Theorem I | s ≤ 4/3: Theorem 8.5; for s < 4/3 also the short Remark 7.4. Larger s: blind A, 10.3 |
| Theorem 2 (maximum principle) | Theorem 3 | N047 | Eiderman–Nazarov, as in both proofs, with [MP, Theorem E] |
| Theorem 3(a), Corollary 4 | Theorem 2(a) | N055 | constructor A, 6.3(a) and 7.2 |
| Theorem 3(b) = Theorem 8.5 | Theorem A2.2 | N055 | merged: critical bound as in blind A2, 1.3 and 2.2–2.4; end as in audit A2, Section 4 |
| Theorem 5 (small scales) | Theorem 2(c) | N052 Theorem II | constructor A, 6.1, 6.2 |
| Theorem 6, stronger form Theorem 10.1 | Theorem A2.1 | N052 Theorem III | blind A2, Section 3 |
| Theorem 7 (identity, sign) | Theorem 4 | N052, main ideas (i) | constructor A, 3.1–3.5; the classical integral is quoted from [RSF, (3.3)] |

Statements are those of the record. Theorem 10.1 has the second moment term in δ (as recorded in part 2); the sheet and Theorem 6 state the version without it. Both paper auditors derived every proof again, line by line, in the form printed here.

## Junctions and changes against the checked reports (all checked by both paper audits)

1. **Section 2.2 and Lemma 4.1.** All errors of the mollification are measured by one number Ω_ε with the weight w(t) = min(t, t^(-γ)), γ = (s+1−k)/2, for all κ ≤ κ_c = 2(k−s). In constructor A the weight depends on κ and κ_1. The densities are normalized by r^(-σ) instead of r^(-s) with an extra factor r^(-κ).
2. **Lemma 8.1.** Passage to σ = k: first ε → 0 along a sequence with Ω_ε → 0 (this uses Proposition 7.2), then κ → κ_c with Fatou's lemma.
3. **Theorem 8.5** contains Theorem 1 for s ≤ 4/3 and Theorem 3(b) in one proof. For s ≤ 2k/3 (only k = 2, s ≤ 4/3) it uses Proposition 8.2, for s > 2k/3 Proposition 8.4. The proof of Proposition 8.4 is written for μ and all R, without the rescaling of blind A2. The final step is a pointwise bound of r^(-k)μ(B(x,r)) by the square function U, (8.12). The heat kernel lemmas of the constructor are not needed.
4. **Lemma 2.2** (limits with varying exponents s_n) is used twice: for η_d and for the maximum principle.
5. **Lemma 6.2.** The growth condition is λ(B(0,t)) ≤ A t^(k+1), and the bad pairs are defined with D_r and the exponent 1/4. Lemma 6.1 is [RSF, Lemma 6.1] with another hypothesis for the degrees 0 and 1, so the proof is printed.
6. **Quotations in place of proofs of the reports:** the two inequalities (9.1) from [MP, Theorem E] (the reports prove a Cotlar type inequality themselves); the integral (3.2), the facts (3.3) and the monotonicity of A'(a+c)/Ψ'(a) from [RSF, (3.3), (4.1), Lemma 4.2].
7. **Section 10** is a condensed version of blind A2, Section 3, with other letters (𝔐, 𝒮^(j), Θ, ϖ, Γ_i, G_1). Lemmas 10.5–10.7 are the delicate part. Since version 1 the norm ‖·‖_M is the rotation invariant one (audit 1, M1).

## Not in the paper

- `constructor_A4.md` and `constructor_A5.md` (limits of the method; their checks were running at the time of the merge, see the next section for the result) and `constructor_A3.md` (gaps in the support; unchecked).
- Statements checked by the hostile audits only: the lower bound of Section 6 fails at κ = 2(k−s); k-planes with s−1 < k < s+1 are reflectionless in the sense of [JN18] although they are not nice; the conditional Proposition 10.1 of `constructor_A.md`.
- Theorem 5(b) of `constructor_A.md` (estimate with respect to 2-planes for 1 < s < 2): it is contained in Theorem 10.1.
- Theorem 3(a) at the critical exponent 2k/(3s+3−2k) itself: not treated in the target.

## Limits of the method

Version 1 has no section on this. If both checks of `constructor_A4.md` and `constructor_A5.md` are positive, at most one remark of two sentences can be added at the end of Section 1.4 or 1.6. *Result (22 December 2026, 12:53 PT):* the hostile audit is positive, with changes of wording; the blind reconstruction proves only Theorem A4.1. So the condition is not met, and nothing was added (details: `targets/reflectionless-square-function/AUDIT.md`, "Not part of this record"). The introduction gives only the recorded explanation: at σ = k multiples of ℋ^k on k-planes are not seen by the square functions, so κ < 2(k−s) is needed, and κ > s is possible only for s < 4/3 (Section 1.4).

## After acceptance

- Links on the sheets N052, N047 and N055: done with this version.
- Outdated sentences in earlier papers (listed in `AUDIT.md`), not changed here, corrected in both papers on 22 December 2026, 15:15 PT: `paper/riesz-max-principle` (abstract, lines 143, 618, 674: the case 1 ≤ s < d−1 is called open, and the compactness step for s ≥ 1 is called not verified); `paper/reflectionless-growth` (abstract, lines 151, 268, 1091: "Question 10.4 remains open").
