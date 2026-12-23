Curated by Paata Ivanisvili

# Audit record: `cantor-sums-pisot-2` (N190, part (b); bears on N189)

Target: for which pairs of Pisot numbers 1/a, 1/b is there λ ≠ 0 with Leb(C_a+λC_b) = 0? Continuation of `targets/cantor-sums-pisot`. No new pair was decided. The result is a zero–one law for the scalings λ, valid for all pairs with log b/log a ∉ ℚ.

## Verdict (22 December 2026, 05:15 PT): VERIFIED — partial
N190 and N189 stay partial.

Notation: D(λ) = C_a+λC_b; ν^λ = law of X+λY; N = {λ ≠ 0 : Leb D(λ) = 0}.

| Statement | Hostile audit A (22 December, 05:09 PT) | Blind reconstruction A (level 1; 22 December, final version of 05:10 PT) |
|---|---|---|
| Theorem 1: each of the sets N, {D(λ) contains no interval}, {ν^λ is singular} is empty or a dense G_δ | VALID | VALID, own complete proof |
| Corollary 2: positive measure (an interval) for all λ in one open set gives it for all λ ≠ 0 | VALID | VALID |
| Corollary 3: if d_a+d_b > 1, then N is empty or a dense G_δ of Hausdorff dimension 0 | VALID (dimension: Shmerkin–Solomyak, Theorem E) | VALID, with an own proof of the dimension statement |
| Corollary 4: with one null λ there is no set of pairs (s,t) with interior points on which C_a meets sC_b+t, and no recurrent compact set; this applies to all independent integers 1/a, 1/b ≥ 3 | VALID | VALID, with an own proof that null λ exist for integers |
| The same law for compact sets A = ⋃(aA+u_i), B = ⋃(bB+v_j) | VALID | VALID |

## Files
| File | md5 | Remarks |
|---|---|---|
| `constructor_A.md` | 0494099d981b4212db385cbcba90f511 | audited version 2fc4b787cb7c7b5ed18068ba170571cc; after that only the section "Errata after the audit" was added |
| `audit_hostile_A.md` | fdefc6ed4f146823502f202b563e5816 | final |
| `blind_statements_A.md` | 3246d05ff5de118e5a8f348c19bd121f | level 1: definitions and statements only |
| `blind_reconstruction_A.md` | 629b19ac026c473e4b1f8437b01b24df | final version, 05:10 PT; no correction of the statements was necessary |
| `code_A/`, `code_audit_A/`, `code_blind_A/` | | numerical experiments and checks; no proof depends on them |

The auditor had read `blind_statements_A.md` before the audit, as his task said, and opened the reconstruction only after his report was final.

## Fixes
F1–F7 of the audit concern credits, the wording of Corollary 4 and one number in Section 5.1. All are listed in the errata of `constructor_A.md` and applied on the sheets.

## Known and new
- Inside the project: Theorem 1(a), (b) and Corollary 2 for intervals were proved in `targets/cantor-sums-measure` (9 December 2026; constructor, audit and reconstruction) but never put on a sheet. The criterion inf Leb D(λ) = 0 is from `targets/cantor-sums-pisot/audit_hostile_A.md`, 5.2; it had one check there and was read and proved again in the present audit.
- In the literature: the law combines two published arguments. (1) One null scaling gives a dense set of null scalings: M. Pourbarat, arXiv:1306.5880v12, proof of Theorem 1 (Hausdorff measure of dimension d_a+d_b ≤ 1). Related: M. Pourbarat, arXiv:2411.14861v4, Lemmas 1 and 2 (invariance for intervals) and the remark after Lemma 4 (gaps near the end points; found by the reconstruction). (2) The singular parameters form a G_δ and so are residual or miss an interval: Peres–Schlag–Solomyak 2000, Proposition 8.1; Simon–Vágó, arXiv:1702.06785, Theorem 10 and Remark 2.
- The law itself was not found in the literature by either reader. It is presented as an observation.

## On the sheets
- N190: subsection D (Proposition D with proof, four consequences, credit); the head; "What remains open".
- N189: one paragraph at the end of part C.
- N191 is not concerned.
- The example a = b in (1/4,1/3), which shows that the irrationality is needed, was found independently in the audit and in the reconstruction. The sentence on stable intersections is an immediate consequence of the first part of Corollary 4 (audit, F5); the argument is on the sheet.

## Checked once only, not on the sheets
- Theorem 1* in Section 3 of the audit: if there is no null scaling, then Leb D(λ) ≥ c min(1,|λ|) for all λ ≠ 0; the same for the length of the longest interval in D(λ); and a corresponding proof for the measures ν^λ. It would sharpen Proposition D. *Update (22 December 2026, 23:18 PT):* the bounds for Leb D(λ) and for the longest interval have been checked since then. They are Remark 2.5 of `paper/cantor-sums`; both paper audits found the proof complete and correct. The statement on the measures ν^λ is not in the paper and still has one check only.
- The numerical experiments in Section 5 of `constructor_A.md`. They give no information on the existence of null scalings.

## Third reading of the second proof (22 December 2026, PT)
Object: `blind_reconstruction_A.md`, all sections. The reader is the recorder, who also wrote the hostile audit. A first version was read at 05:09–05:12 and the final version (table above) after 05:14; Sections 1–5 with the proofs are the same in both. No gap and no error. Sections 2, 3 and 5 use the same idea as `constructor_A.md`; upper semicontinuity comes from the closedness of the graph, and the property "contains an interval" from intervals with rational end points. Section 4 is a self-contained proof that ν^λ has an L² density for all λ outside a set of Hausdorff dimension 0 (correlation dimension 1 for a part of the digits, power decay by the argument of Erdős and Kahane for the rest). This is a known theorem (Shmerkin–Solomyak, Theorem D), and the sheet cites it.

## Open
- Part (b) for Pisot pairs with (1/a−2)(1/b−2) > 1 and Λ*(1/a)+Λ*(1/b) ≥ 1, for example (1+√2, q) with q = 5, 6, 7. By the law it is enough to find λ in [1,1/b] with arbitrarily small measure, or to prove positive measure for all λ in one interval.
- λ = 1, that is part (a), for the pairs that are open on the sheet, for example (1/4, 1/3).
