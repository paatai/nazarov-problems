Curated by Paata Ivanisvili

# STATUS: paper/riesz-square-function

**Status: draft 1, before the paper audits.**

- Title: "Riesz transforms of measures as sums of square functions". 22 pages, `amsart`, 46 references. No code: no proof uses a computation.
- Target: `targets/riesz-square-function/` (problems N037, N041, N045, N050, N056; for good pairs also another proof for N046).
- Range of the theorems: the audited range only ("good" pairs: all 1 < s < d if d <= 11; min(s,d-s) <= s_d if d >= 12). The remaining pairs are called open (Sections 1.4 and 1.8).

| file | md5 |
|---|---|
| `main.tex` | 915cce38f10b568d82267c5c3ea8d36e |
| `main.pdf` | 5ef306340b3e391224c3d0a110c89852 |

Compilation: `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`, three runs, no errors, no warnings, no undefined references, no overfull or underfull boxes. Auxiliary files removed. The md5 of the PDF changes with every build. No git command that writes was run.

INSERTION POINT for a larger range of (s,d): after Theorem 1.2 (definition of "good", end of Section 1.3) with a new Section 4.4, where B_x is replaced by B_x + N_x, N_x with vertex sum 0; Sections 5-9 use only this vertex-sum property, the bounds (2.1), (2.2), formula (1.5), b_l >= 0 and a lower bound for b_l as in Lemma 4.5 (candidate: `targets/riesz-null-forms-integer/constructor_A.md`, complete at 01:09 PT on 22 December, NOT audited, nothing of it is used here; its conditions (A1)-(A3) have this form); then adapt the abstract, Corollary 1.3, the list of pairs in Theorem 1.6, and Sections 1.4 and 1.8, which call these pairs open.

## Sources

| file | md5 |
|---|---|
| `targets/riesz-square-function/constructor_A.md` (with the errata of 00:08 PT) | da2cb93c132a3c7750c1d43b8967b98e |
| `targets/riesz-square-function/constructor_A2.md` | 304690596c789f0bf0359966102f2e5d |
| `targets/riesz-square-function/audit_hostile_A.md` (final version, 23:26 PT) | 1aa40edf1d254ce954de44605d535f6c |
| `targets/riesz-square-function/blind_reconstruction_A.md` | 2aa85dfdb6e7827ad206c94375d3c495 |
| `targets/riesz-square-function/third_reading.md` | 80e8bebf05f261046affdd320d00efdb |
| `targets/riesz-square-function/AUDIT.md` | 348ecbe1b48ad9ef09c141e72cae0a28 |
| `catalog/recheck/deep_check_N046_A.md` | 5462586dfd62994790053089c793c8c2 |
| `catalog/recheck/deep_check_N046_B.md` | f142d0eda51a69975e87821adaa52569 |

## Map, and who checked what

H = hostile audit, B = blind reconstruction, T = third reading (see `AUDIT.md` of the target). "new" = this form is not in the sources and has had no check outside the preparation of this draft.

| paper | source | checked by |
|---|---|---|
| Theorem 1.1, Lemma 3.1 | Theorem 2(a), (b) | H, B, T |
| Theorem 1.2, Propositions 4.3, 4.4 | Theorem 1, Theorem 2(c), (d) | H, T; B only for d <= 11, for min(s,d-s) <= 3, for integers, and necessity |
| Corollary 1.3(a), (b), (d) | Theorem 1 | H, B, T |
| Corollary 1.3(c) | Theorem 1 | H, T |
| Theorem 1.4(a), (b), (c) | Theorem 4(a)-(c) | H, B, T; (c) without "finite" is new (exhaustion by cubes, three lines) |
| Theorem 1.4(d), Lemma 7.3 | Theorem 4(d) | H, T |
| Remark 1.5, Proposition 6.4 | Propositions A.1, A.2 | H, T |
| Remark 1.5, Proposition 6.5 (limit exists, no additive term) | A.2 combined with the absorption argument; for smooth densities it is Proposition 6.2 of B | **new** |
| Theorem 1.6(a), (b), (c) | Theorem 5 | H, B, T |
| Lemma 8.2 | Lemma A.4 | H, T |
| Theorem 1.7, Propositions 5.1, 5.2 | Theorem 6, Theorem 2' | H, T |
| Proposition 5.3 | Theorem 3 | H, B, T |
| Lemma 4.5 (size of b_l) | 4.7 and 5.4 | H, B, T |
| Proposition 6.3 (every finite measure, right side with two terms) | 6.4 | the proof: H, T; this form is **new** |
| Section 10 | 4.10 | H (constant and boundary terms) |
| End of Section 2 (B_x changes sign); sentence after (3.7) | - | **new**; numerical control of the two limits |
| Section 1.7, what the preprint [39] gives for (b) and (c) | sheets N050, N037 | sheets; Main Lemma 2.1 of [34] re-read at the source, its proof does not use the codimension |

## Deviations from the report

1. The general theorem on square functions is stated with two moment conditions for l = 0 in all cases (the report needs the second one only if equality holds in the criterion). This makes one class of test functions enough for all good pairs.
2. Theorem 1.6(b) uses Lemma 8.2 and Azzam-Tolsa, Theorem 1.1, not their Theorem 7.1 (fix 3 of the hostile audit).
3. Theorem 1.6(a) has two proofs: by Jaye-Nazarov-Tolsa, Theorem 3.2, and (Section 8.3) by rigidity and the bilateral weak geometric lemma.
4. Not in the paper: Section 7 of the hostile audit (other kernels; numerical evidence), the route through Chousionis-Garnett-Le-Tolsa, numerical checks.
5. All fixes of the hostile audit are in the text: Balodis-Cordoba and Mayboroda-Volberg (Section 1.7), Farag (Section 1.1), "there is a constant C" (Theorems 1.6, 1.7), the range with every claim, the failure of positivity is "no evidence against the conjectures" (Section 1.8). Fix 6 (status of N046) is superseded, see the next point.
6. N046: the David-Semmes question for 2 <= n <= d-2 is cited as answered by [39, Theorem 1.3], "unrefereed preprint" (Sections 1.1, 1.5, 1.7, 1.8). Section 1.7 compares: the preprint covers all pairs but only AD-regular measures; the identity covers only good pairs but needs no lower regularity.
7. Balodis-Cordoba: their inequality holds for functions of constant sign, and their multiplier of degree 1 is negative near zero (read at the source). Section 1.7 says so. The hostile audit and the sheet N041 speak of "positivity" without this restriction.
8. Theorem 1.6(b): the L^2 bound for the function 1 is derived for unbounded E (truncation and Fatou); this step was missing in the report.
9. Added credits: Chousionis-Prat-Tolsa (they state Remark 1.5 as an open problem), Jaye-Nazarov-Reguera-Tolsa (Lemma 7.1; the capacity inequality for d-1 < s < d), Jaye-Nazarov, Lemma A.2 (upper bound), David 1991.

## Readings before the hand-over

Four separate readings of earlier states of this draft: Sections 1-5 and 10; Sections 6-7; Sections 8-9 with all citations; the whole paper. No fatal error. Found and repaired: a remark that was false as quoted from a source (now Remark 8.3(2), with the hypotheses of the original theorem), the missing condition 1 < s < d in the definition of "good", the step in point 8 above, a wrong description of Balodis-Cordoba (point 7), missing credits (point 9), and many small points. Two suggestions were declined because of the house rules: an author for entry [39] (see the last paragraph) and another wording of the sentence in the Acknowledgments. One optional suggestion was not used: Proposition 6.4 without the growth condition. Changed after the last complete reading, and so read only by the writer: the comparison with [39] in Sections 1.1, 1.5, 1.7, 1.8, the sentences that call pairs open, and the corrections of that reading. These readings do not replace the two paper audits.

## What a referee should check first

1. Lemma 3.1, Step 3: continuation to the imaginary axis for l = 0 (term with 1/(1+zeta)) and l = 1.
2. Lemma 4.2 and Proposition 4.3: one inequality for l = 0, tau -> 0 decides about all l and tau.
3. Proposition 5.2: passage from densities to measures with growth.
4. Propositions 6.3 and 6.5: no additive term (new form).
5. Section 8: Theorem A is a statement for one measure, no operator is assumed to be bounded; Theorem B is part U) of the source with Gamma = 0 and closed balls.
6. Section 1.7: the comparison with [39].

## References

Bibliographic data were checked on Crossref and arXiv, except the following, which are quoted through other papers: David-Semmes 1991 (Asterisque), and the titles of Nazarov-Treil-Volberg 1997, Melnikov-Verdera 1995 and Prat 2004 (Crossref has volume and pages but no title). Not available in full text: David-Semmes 1991 and 1993, Mateu-Prat-Verdera, Adams-Hedberg, Mattila's book, Nazarov-Treil-Volberg 1997 and 2003, David 1991; their statements are quoted through the papers named in the text. The passage of Nazarov-Volberg 2008, p. 281, is taken from the sheet N037.

Entry [39] says that no human author is named, as on the sheet N046. The DOI record names an organization as the author; the house rule on names keeps it out of the paper. One reader of the draft objected to an entry without author.
