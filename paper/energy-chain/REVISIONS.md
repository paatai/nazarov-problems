Curated by Paata Ivanisvili

# REVISIONS — paper/energy-chain, version 2, after the two paper audits

22 December 2026. Audited: draft 1 (`main_v2.tex`, md5 328c1e6c087fa19c20bbf808199a7f37, 16 pages). Result: `main.tex`, 18 pages (md5 in `STATUS.md`). Both audits: ACCEPT WITH FIXES, 0 fatal, 0 major. The revisions of version 1 are in `version_1/REVISIONS.md`.

"A1" is `AUDIT_paper_v2_1.md`, "A2" is `AUDIT_paper_v2_2.md`. Numbers of sections and statements are those of the final text.

## Fixes

| Point | Place | Change |
|---|---|---|
| A2.1 | 1.2, after Theorem 1 | ℓ₀ "is larger than 2^{275}" → "is at least 2^{275}" |
| A1.m4 | same place | the chain on ℤ: "by a limiting argument", not "by scaling" |
| A1.m1, A2.4 | 1.2, Volterra lattice | the compact invariant sets {Σa_k ≤ s, Πa_k ≥ p} are named; they exhaust the positive states. Without them Poincaré's theorem does not apply, because the invariant volume is infinite. Wording of A1. |
| A1.m6, A2.2 | 1.3 | "No functional of the solution has to be monotone in time, and none is" → "The proof does not need a functional that controls sup_k u_k and is monotone in time". Wording of A2: (G2) uses that G(−1,·) is monotone, so the wording of A1 would not be exact. |
| A2.5 | 1.3 (i) | the use of the cone estimate: for given Q_X(t) it bounds Q_y(s) from below on the backward characteristic |
| A1.m5 | 1.4, λ > 1 | the analogue of Corollary 2(b) "for the chain of the v_j" fails |
| A2.3 | 1.4, credit | Panov's proof uses the Hamilton–Jacobi equation too |
| A1.m2 | 1.4, novelty | "As far as we know, the following is new: …" |
| A2.6 | 1.4, credit | terminology of Tadmor (entropy stable conservative scheme); reference [26] added |
| A1.m3 | 1.4 | exact sentence on the scheme of Goodman and Lax (Volterra lattice with time reversed, second conserved density log u_n) instead of "not a dispersive scheme in the sense of …" |
| A1.m7 | 6.1 | κ₀ is so large that the finitely many lower bounds for κ used in Section 6 hold (before: "fixed at the end", which never happened) |
| A2.7 | Remark 7.2 | "up to a boundary term" |
| A2.8 | 13 | random initial values: "up to about 1.40" instead of "at most 1.4023" (the number depends on the sample) |

## Additions (optional parts of the audits; each was checked completely for the merge)

**Proposition 4 and Section 10 (A2, `optional_windows.diff`).** The energy of n consecutive sites is at most n + C n^{99/100}; the draft had 2n + C n^{99/100} in Remarks 1.1(a) and 3.2, which are removed. The result is from Section 8 of the hostile audit of the target. Checked by the second paper auditor:
- Lemma 10.1: the formula for D′ from (2.3) with θ = ½, c = 1; slope 3u₀ − 3/2 in f; cancellation of the constant and of all linear terms; R ≤ (¼ + 2^{−1/2} − 1)D; the case u₀ < ½; −1.8 ≤ H ≤ 5.2.
- Use in the proof: a search for all places where (H3) enters gives v₋₁ ≤ 1 (Section 4) and (G2) ((8.4), the end of (8.8), the left end and the case i = −1 in Section 9). The cone estimate and Section 7 use only v₋₁²v₀ ≥ 0, v₋₁ ≤ 1 and v_k ≤ (2ℓ)^{1/2}. So the target's extra hypothesis v₀ ≤ 3 is not needed here. The number 14 is 2·7.
- Iteration with max(𝒜(2ℓ), 1): scaling of the integral of fu₀, product over the dyadic scales, windows with n < ℓ₀ by Theorem 1.

The text of Section 10 has had no reader besides the second paper auditor. The abstract and Section 1.3 have one sentence each.

**Section 12, "Complements" (A1, `optional.diff`), and one sentence each in the abstract, 1.1, Remark 1.1 and 1.5.** Checked by the second paper auditor, who had not written it:
- Proposition 12.1: (a) site by site, with the terms Z_k; (b) from (a) with v ≡ c, and from (2.3) for θ → 1.
- Proposition 12.2: the formula (12.1), also by computer algebra; finiteness of Ψ; (12.2), with the growth q_{m+1} − 1 ≥ 3(q_m − 1) that excludes q_m > 1; w ≤ ½ + √(13/16 + h²); the bound Ψ′ ≤ 1 + 0.83 + o(1) ≤ 2; the step from t to t + h; m² − (3/2)m ≤ 2t; 9/16 + 9850 = 99.25².
- Tests on computed solutions: `code_audit2_v2/complements.py`, `complements.txt`.

Added at the merge: a sentence of credit after Proposition 12.1 (the last claim of (b) is the constant-coefficient form of an estimate of Cheskidov, Friedlander and Pavlović), "for all j and t" after Theorem 1, and the new sections in "Organization". In the proof of Lemma 10.1 the letter N of the patch is replaced by D.

## Not applied

- `code_audit2_v2/optional_constant_forcing.diff`: contained in Proposition 12.1(b).
- The note "superseded" in `version_1/STATUS.md` (A1): it is in the present `STATUS.md`.
