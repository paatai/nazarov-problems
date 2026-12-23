Curated by Paata Ivanisvili

# AUDIT — target `turan-small-sets-3` (N234, third pass; 22 December 2026, PT)

**Problem.** N234 (F. Nazarov, problem 6 of his page of unsolved problems; closing remark (i) of his preprint of 1995): is there B with B(0+) = 0 and ε_n = o(n) such that sup_I|P| ≤ e^{B(|E|)n+ε_n} sup_{I∖E}|P| for all n-term sums P with real frequencies and all measurable E ⊂ I = [0,1]? Earlier passes: `targets/turan-small-sets/AUDIT.md`, `targets/halasz-gap-inequality/AUDIT.md`.

## Verdict (22 December 2026): VERIFIED, N234 stays PARTIAL
Both checks have passed. No proof had to be changed and no statement had to be corrected. The fixes concern the wording of the consequences.

**What is still missing in the sense of the source.** The source asks for one function B for all real frequencies and all measurable E at the same time. This is not proved. Proved is: all frequencies, but restricted E (unions of o(1/|E|) intervals; sets with a small δ-neighbourhood for some δ much larger than |E|; sets in the middle of I); or all measurable E, but restricted P (spread Λ with Λ|E|² = o(n); clusters and progressions of clusters, first and second pass). For quadratic or Cantor-type frequency sets and general measurable sets E of small fixed measure nothing better than Nazarov's lemma (B = const) is known.

## Accepted statements (all fixes included)
Notation: P is a sum of n exponentials with real frequencies, Λ = Λ(P) their spread, N_δ(E) the open δ-neighbourhood of E; C, c > 0 are absolute constants.
- **Theorem C.** If 0 < δ ≤ r ≤ 1/4 and |N_δ(E)| ≤ r/32, then sup_I|P| ≤ C n^{5/2}(r/δ)^{1/2} exp{6√(2r)n + Cn|E|/δ} sup_{I∖E}|P|.
- **Corollary C1.** If E is a union of at most m intervals and m|E| ≤ c, then sup_I|P| ≤ C n^{5/2}m^{1/2}e^{C(m|E|)^{1/3}n} sup_{I∖E}|P|.
- **Corollary C2.** If n ≥ 2, P ≢ 0, E ≠ ∅, δ ≤ 1/4 and |N_δ(E)| ≤ 1/128, then log(sup_I|P|/sup_{I∖E}|P|) ≤ Cn(|N_δ(E)|^{1/2} + |E|/δ) + C log(n/δ).
- **Theorem D.** If n ≥ 2, 0 < |E| ≤ c and τ = Λ|E|²/n ≤ c, then sup_I|P| ≤ C n^{5/2}|E|^{−1/2} exp{Cn max(|E|^{1/6}, τ^{1/12})} sup_{I∖E}|P| for every measurable E.
- **Corollary D1.** For every c_0 ∈ (0,1] there is κ > 0: if n ≥ 2, 0 < |E| ≤ κ, n ≥ κ^{−1}log(1/|E|) and sup_I|P| > e^{c_0n}sup_{I∖E}|P|, then Λ|E|² ≥ κn.
- **Proposition R.** The question is equivalent to its central version (|f(0)| on [−1,1], X ⊂ [−1,1] with |X| ≤ x_0).
- **Small sets** (Remark S of the hostile audit). |E| ≤ 2/(πn)² implies sup_I|P| ≤ (πn/√2) sup_{I∖E}|P|, by the whole-interval Nikolskii inequality of Erdélyi quoted in item (iv) of the sheet.
- **Form without the factors (r/δ)^{1/2}, m^{1/2}, |E|^{−1/2}** (written out in `paper/turan-small-sets-2`; used on the sheet). With one factor Cn^{7/2} instead, Theorem C holds as stated, and C1 and D hold for all |E| ≤ 1/2 without the conditions m|E| ≤ c and τ ≤ c. So the class statements follow with ε_n independent of P and E.
- **Consequences for the problem.** The answer is yes for unions of at most m(|E|) intervals if x·m(x) → 0 as x → 0, and on every class of pairs with Λ|E|² ≤ ψ(|E|)n + φ(n), ψ(0+) = 0, φ(n) = o(n); for example Λ ≤ n|E|^{−a} with fixed a < 2. A family of counterexamples with rate c_0 has, for all large n, Λ|E|² ≥ κ(c_0)n, at least c(c_0)/|E| components of E, and a set S of points where E is dense at the scale (n−1)/Λ whose δ-neighbourhoods have measure > r(c_0)/32 for all C(c_0)|E| ≤ δ ≤ r(c_0).

## Files
| File | md5 | Remark |
|---|---|---|
| `constructor_A.md` | b4f4863de040f83fcbaf67657bcb0f4b (audited); 6fa13483bab91cdd0cdcc94738f62b07 (now) | version of 04:34 PT; now with "Errata after the audit" at the end |
| `blind_statements_A.md` | 65b76f3282c18581a54151d093a7184b | statements given to the blind reconstruction |
| `audit_hostile_A.md` | b36064bef5c9dec5f3e55cd25556422b | hostile audit |
| `blind_reconstruction_A.md` | c2179bda3004d8f10ef5c77f3799054c | blind reconstruction |

`code_A/`: numerical search at the centre (exploration). `code_audit_A/`, `code_blind_A/`, `code_record/`: tests of counting steps and of the estimate at the ends. Not used in any proof.

## Checks
- **Hostile audit A** (final version 05:12 PT). All claims VALID; fixes F1–F4 of the proposed sheet text; Remark S and three further optional improvements.
- **Blind reconstruction A** (final version 06:18 PT), level 1 (statements only). Proposition R, Theorem C, Corollaries C1, C2, Theorem D, Corollary D1: all VALID, no correction. Its proofs differ from the constructor's:
  - *Theorem C:* the lattice inequality on one fixed window of radius r with a dilation s ∈ [1/2, 1]; no average over windows is needed.
  - *Theorem D:* the lattice inequality is applied to E itself. The outermost lattice points lie in two short intervals, where the bound for small spread is used. There is no set of dense spots. This gives **better exponents**: max{|E|^{1/4}, τ^{1/6}} in place of max{|E|^{1/6}, τ^{1/12}}.
  - *Ends of the interval:* sup_I|P| ≤ √(2n)·e^{8√a·n}·sup_{[a,1−a]}|P| for 0 < a ≤ 1/4, in place of Halász's theorem. The reader did not find this alone; after a literature search he followed the method of **R. Zhang, arXiv:2607.10501v2, Section 3 (Proposition 3.7)**, a preprint (accepted at SODA 2027), and wrote out a complete proof in the sup norm. So Theorem C holds with n in place of n^{5/2} and 8√r in place of 6√(2r).
- **Third reading** by the recorder. I derived Sections 2–6 of the blind reconstruction again line by line, including the estimate at the ends: no error. Zhang's Proposition 3.7 is quoted exactly. The proof on the sheet is this second proof, with Halász's theorem (refereed, 1983) for the ends. Its counting steps were tested with 3000 random unions of intervals (`code_record/`).
- **Two paper audits** of `paper/turan-small-sets-2` (22 December 2026): all statements correct, all proofs complete. They cover the forms with Cn^{7/2}, the small sets, the necessary conditions for counterexamples and the bound for a fixed number of intervals.

## What was checked by whom
| Statement | Hostile audit | Blind reconstruction | Paper audits 1, 2 | Sheet N234 |
|---|---|---|---|---|
| Theorem C, Corollary C1 | VALID | VALID | correct (form Cn^{7/2}) | (viii)(a), form Cn^{7/2} |
| Corollary C2 | VALID | VALID | correct | – |
| Theorem D | VALID | VALID | correct (form Cn^{7/2}) | (viii)(b), form Cn^{7/2} |
| Corollary D1, set S of dense spots | VALID | D1 VALID; S not part of the statements | correct (Theorem 1.7 there) | paragraph "Open" |
| Proposition R | VALID | VALID | correct | (viii)(c) |
| Small sets (Remark S) | proved there | not part of the statements | correct | in the proof |
| Fixed m: factor (30n²)^m e^{12m√\|E\| n} | `halasz-gap-inequality/audit_hostile_A.md`, Section 8 | – | correct (Remark 4.4 there) | (viii)(a) |
| Classes Λ\|E\|² ≤ ψ(\|E\|)n + φ(n) | – | – | audit 2, Section 5 (two lines from D); recorder | (viii)(b) |
| **Exponents 1/4 and 1/6 in Theorem D** | – | proved there | – | (8.3); **one check only (recorder)**, marked so |

## Fixes
F1 (class statements with ε_n independent of E), F2 (quadratic and Cantor-type frequencies), F3 (families of counterexamples), F4 (range of |X| in Proposition R): in the text of the sheet; errata in `constructor_A.md`.

## Known and new
- **Known / used:** Halász's theorem of 1983; the lattice inequality with holes and the random dilations (`targets/halasz-gap-inequality`); the bound for small spread (Theorem A of `paper/turan-small-sets`); the Nikolskii inequalities of Erdélyi and of Borwein and Erdélyi; in the blind reconstruction the method of Zhang.
- **New as far as we can tell** (searches of 22 December 2026 by the constructor, the auditor, the blind reader and a paper auditor): Theorems C and D, Corollaries C1, C2, D1. Proposition R, the remark on small sets and the bound for fixed m are elementary.
- Not covered by Theorem C: the linear rate for E ⊂ [2/5, 3/5] (item (vii)(b) of the sheet).

## Open
N234 itself (see above). The missing step is the central estimate for exceptional sets that reach the ends of [−1,1] with positive density. The constructor's note `SKETCH.md` explains why the present tools stop.

## For the paper `turan-small-sets-2` (not changed by this record)
The second proof of Theorem D is shorter than the one in the paper and gives (8.3). If the paper adopts it, (8.3) needs one more check. The optional additions of the two paper audits need one, too.

## Outdated sentences in the paper `turan-small-sets` (version 2.1, final; not changed)
`main.tex`, Section 1.5 ("What remains open"): "a family of counterexamples must have Λ(P)|E| ≳ n, and the number of components of E must be unbounded" is still true, but now Λ(P)|E|² ≥ κn and at least c/|E| components are necessary. The same for items (1) and (4) of Section 12 ("The remaining gap") and for the remark after Proposition 10.3. *(Done on 22 December 2026, 19:35 PT: version 2.1, revision 2 of that paper.)*

## Record
Sheet N234: item (viii) with proof, head, "Open", previous results (one reference); `problem.tex` md5 2aa917cc4ee35186e233dfc790b3fc16, 06:30 PT, 22 December 2026. **N234 stays PARTIAL**; literature status unchanged (PARTIALLY SOLVED).
