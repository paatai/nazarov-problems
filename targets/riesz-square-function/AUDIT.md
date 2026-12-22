Curated by Paata Ivanisvili

# AUDIT — target `riesz-square-function` (N041, N045, N050, N056, N037; also N046; 21–22 December 2026, PT)

## Files
| File | md5 | Content |
|---|---|---|
| `constructor_A.md` | 267d8152812c8b2f0ca3ec6e19e51d28 at the audit; now 6593ef59e9e1102d79dca4d929e73e71 (new last section "Errata after the audit") | Theorems 1–6, Corollary 7, with proofs |
| `constructor_A2.md` | 304690596c789f0bf0359966102f2e5d | Propositions A.1, A.2, Lemma A.4; literature record; LaTeX |
| `audit_hostile_A.md` | 1aa40edf1d254ce954de44605d535f6c | hostile audit of both files (final 23:26 PT, 21 December) |
| `blind_statements_A.md` | bc8f700b8d25d68be2625594ed30a92e | statements given to the second reader |
| `blind_reconstruction_A.md` | 2aa85dfdb6e7827ad206c94375d3c495 | blind reconstruction, level 1 (statements only; 21:32 PT, 21 December) |
| `third_reading.md` | 80e8bebf05f261046affdd320d00efdb | third reading by the recorder, with complete derivations of A.1, A.2, A.4 |

`code_A/`, `code_audit_A/`, `code_blind_A/`: numerical evidence. No proof uses it.

## Verdict (22 December 2026, 00:08 PT): VERIFIED for good pairs
A pair (s,d), 1 < s < d, is *good* if Ψ(s/2)+Ψ((d−s)/2) ≤ Ψ(3/2)+Ψ((d+1)/2), Ψ = Γ′/Γ. All pairs with d ≤ 11 and all pairs with min(s,d−s) ≤ 3 are good; for d ≥ 12: if and only if min(s,d−s) ≤ s_d, s_12 = 5.354…, s_13 = 4.584…, s_d decreasing to 3.
Integers n with d ≥ 12: min(n,d−n) ≤ 3; or min(n,d−n) = 4 and d ≤ 15; or min(n,d−n) = 5 and d = 12.
- **Hostile audit A: all claims VALID.** Seven required fixes, all on credits, wording and one reference; none touches a proof.
- **Blind reconstruction A (level 1): Theorems 1–5 VALID, with complete own proofs.** Theorem 1 by hand with a different argument; Theorem 4(a) by a different compactness proof (dyadic cubes) and a second time through Jaye–Nazarov–Tolsa, Theorem 3.1; Theorem 5(a) a second time through Chousionis–Garnett–Le–Tolsa.
- **Third reading: no error.** Identity, sign of the multipliers and the use of the theorems of Jaye–Nazarov–Tolsa checked line by line, sources opened, own numerics.

## Who checked what
| Statement | Audit | Blind | Third reading |
|---|---|---|---|
| Theorem 1 for d ≤ 11, for min(s,d−s) ≤ 3, and for all integers | yes | yes | yes |
| Theorem 1, exact criterion for real s and d ≥ 12 | yes | no (necessity proved, sufficiency seen numerically) | yes |
| Theorem 2(a)–(c) | yes | yes | yes |
| Theorem 2(d) (failure for pairs that are not good) | yes | for (6,12) and integers | yes |
| Theorem 2′ (truncated identity) | yes | no (mollification instead) | yes |
| Theorem 3; Theorem 4(a)–(c); Theorem 5(b), (c) | yes | yes | yes |
| Theorem 4(d) (capacity form; bounded potential implies finite energy) | yes | no | yes |
| Theorem 5(a) | yes | yes | yes |
| Theorem 6 (curvature-type criterion), Corollary 7 | yes | no | yes |
| Propositions A.1, A.2, Lemma A.4 | yes | no | yes, complete own derivation |

Every statement on the sheets has at least two complete checks.
**One check only, not on the sheets:** Section 7 of the audit (change of the kernel by null forms; numerical evidence that all pairs with d ≤ 22 can be reached), the series (2.3) of the audit, and the route to N046 through Chousionis–Garnett–Le–Tolsa (blind reconstruction, seen by the auditor as a remark). The work on the remaining pairs is in `targets/riesz-null-forms-integer/` (recorded) and `targets/riesz-square-function-all-pairs/`.

## Required fixes and where they are applied
Fixes 1 (Balodis–Córdoba) and 4 (Farag, wording): sheet N041. Fix 2 (Mayboroda–Volberg): sheet N050. Fix 3 (Lemma A.4 instead of Azzam–Tolsa, Theorem 7.1): sheet N050 and errata. Fix 5 ("for some constant C"): sheet N037. Fix 7 (range after every headline): all five sheets.
Fix 6 (status of N046) is superseded: N046 is now recorded as solved in the literature for all pairs.

## Recorded (00:08 PT): all five as partial, with the range in the header
**Later (22 December, 04:38 PT):** the sheets now contain the larger range of `targets/riesz-null-forms-integer/AUDIT.md` (d ≤ 50; s ≤ 13; d−s ≤ 3; further pairs). The table below is the state of 00:08 PT.

| Problem | Answered completely | Open |
|---|---|---|
| N041 (Wolff energy, seven formulations) | non-integer s: d ≤ 11; d ≥ 12 with min(s,d−s) ≤ s_d | d ≥ 12, s_d < s < d−s_d |
| N045 (no bounded s-Riesz transform for s-dimensional measures; both forms) | the same | the same |
| N056 (homogeneous kernels) | the same, with the Riesz kernels alone | the same; there it is a different question from N041 |
| N050 (rectifiability of sets of finite measure) | 1 < n < d−1: d ≤ 11; d ≥ 12 for the integers above | the other pairs (first: n = 6, d = 12), and there only sets whose lower density vanishes almost everywhere (by N046) |
| N037 (criterion for the m-dimensional Riesz transform in ℝⁿ) | the same integers, with (m,n) for (n,d); Jones energy and a curvature-type form | the other pairs, and there only measures that are not AD-regular (by N046) |

The older results of `riesz-wolff-separated` (Cantor-type sets with large branching, every 0 < s < d) stay on N041 and N045 after the new theorem, shortened. In each sheet the range is set by two macros in the preamble (`\provedrange`, `\openrange`).

## Known and new
New as far as we can tell: the decomposition of ∫|R^sμ|²dμ into non-negative square functions for s > 1 and its consequences for 1 < s < d−1, Theorem 6 for all good pairs. Known: s = d−1 (integrated Weiss formula for the identity; Nazarov–Tolsa–Volberg and Dabrowski–Tolsa for the consequences), d−1 < s < d (Jaye–Nazarov–Reguera–Tolsa).
Theorem 5(a) is an independent proof of the theorem that solves N046 (preprint, all pairs), for good pairs only. The proof does not use that preprint.
