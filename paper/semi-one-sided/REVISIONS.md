Curated by Paata Ivanisvili

# Revisions — paper/semi-one-sided

## Version 4.3 (19:40 PT, 29 December 2026): the abstract says that Problem Q is answered; the paper stays FINAL

1. `main.tex`, line 63 (abstract; changed)
   - Old:
```
Whether $e^{Cab}$ suffices is open; we give a partial answer.
```
   - New:
```
Whether $e^{Cab}$ suffices was open when this paper was written, and we give a partial answer; in the meantime a companion paper has shown that it does, see the note in Section~1.2.
```

No theorem, proof or number of a statement changed. `main.tex` md5 `6d448794259fbec441dcd4c29e0b8433`, `main.pdf` md5 `1d3811b169377c80fb490c598419a783`, 32 pages.

## Version 4.2 (18:40 PT, 29 December 2026): Problem Q is answered in a later paper; the paper stays FINAL

1. `main.tex`, line 107 (Section 1.2, after Problem Q; inserted)
```
(Note added on 29 December 2026: Problem~Q has an affirmative answer \cite[Theorem~C]{SHARP}, and the inequality of Statement~(L$^*$) is proved there for all sets $F$ whose measure is close to $1$ \cite[Corollary~B]{SHARP}.)
```
2. `main.tex`, line 1225 (Section 13, first sentence; inserted)
```
(Note added on 29 December 2026: Problem~Q has an affirmative answer \cite[Theorem~C]{SHARP}, and the inequality of Statement~(L$^*$) is proved there for all sets $F$ whose measure is close to $1$ \cite[Corollary~B]{SHARP}.)
```
3. `main.tex`, line 1323 (bibliography; inserted)
```
\bibitem[SHARP]{SHARP}
Curated by Paata Ivanisvili, \emph{The logarithm in Nazarov's semi-one-sided uniqueness theorem is superfluous}, companion paper, 2026.
```

No theorem, proof or number of a statement changed. `main.tex` md5 `bbd33358215966c5f5e20b7c1ec81c56`, `main.pdf` md5 `eca9c17f25c6282fc69c01f2852760af`, 32 pages.

## Version 4.1 (19:35 PT, 22 December 2026): the best constants are known; the paper stays FINAL

1. `main.tex`, line 132
   - Old:
```
… in Theorem~A lies between $\pi$ and $32$.
```
   - New:
```
… in Theorem~A lies between $\pi$ and $32$. (Note added on 22 December 2026: it is $\pi^2$, and $C=\pi^2$ is admissible \cite[Corollary~4(ii)]{SOU}.)
```
2. `main.tex`, line 481
   - Old:
```
… constant in Theorem~A lies in $[\pi,32]$. We do not know its value; another method may give a better constant.
```
   - New:
```
… constant in Theorem~A lies in $[\pi,32]$. The present method does not give its value. (Note added on 22 December 2026: it is $\pi^2$ \cite[Corollary~4(ii)]{SOU}.)
```
3. `main.tex`, line 1229
   - Old:
```
… the sets that attain $\alpha_f(a)$ are intervals.
```
   - New:
```
… the sets that attain $\alpha_f(a)$ are intervals. (Note added on 22 December 2026: both constants are equal to $\pi^2$, and in both theorems $C=\pi^2$ itself is admissible \cite[Corollary~4(ii),~(iii)]{SOU}.)
```
4. `main.tex`, line 1321 (inserted)
```
\bibitem[SOU]{SOU}
Curated by Paata Ivanisvili, \emph{Sharp constants in one-sided uncertainty principles}, companion preprint, 2026.
```

No theorem, proof or number of a statement changed. `main.tex` md5 `60223a18ead7930fb73902ba67ede120`, `main.pdf` md5 `bee043945e21fc240a2ab73454a451b2`, 32 pages.

## Version 4, final (22 December 2026, 06:29 PT)

Basis: version 3 (`main.tex` md5 `98609c2c1706de8f09e42bdac34c0dfc`; now in `version_3/`). New `main.tex` md5 `8fa5288ac0c72b190b266bdc13015100`, 32 pages, 29 references.
Reason: the results of `targets/semi-one-sided-4/`: the lemma to which the question was reduced holds, with no dependence on the number of terms, when the distances of the low
coefficients grow at least geometrically and the measure of the small set is close to 1. This gives a new case of the question and a uniqueness theorem on the circle.
The question itself stays open.

### New against version 3
| Place | Change |
|---|---|
| Abstract, Sections 1.3–1.6 | Theorems H and I, Corollary H.1; what remains open; the idea of the proof of Theorem H; credits: Douglas–Shapiro–Shields, H. S. Shapiro and Jöricke for the rotation argument (before: Kozma–Olevskii only), prediction theory (Bondon, Pourahmadi, Nakazi), Zygmund, Anderson–Clunie, Abakumov and Aleksandrov for Corollary H.1 |
| Section 8 (list, heuristic), Section 9.4, Remark 10.4(d), Section 13 (summary, question (1)) | cases covered by Theorem H; the head {N − ⌊(3/2)^j⌋} is open only for ½ ≤ \|F\| ≤ ¾ |
| Section 11 (new) | the dual extremal problem, Propositions 11.2 and 11.4, Theorem H, Corollary H.1 for every set of positive measure |
| Section 12 (new) | Theorem I; Remark 12.1: what is missing for spectral sets with longer intervals |
| Section 13 | before: Section 11 |
| Bibliography | 13 new entries |

Theorem numbers, statements, proofs and constants of Sections 1–10 are unchanged, except for the changes listed above.

### From the audited draft to the final version
Draft: `main_v4.tex`, md5 `8851d1101d89e3d1a9410813d02a705a`. A = `AUDIT_paper_v4_1.md` (points 1–7, optional O1–O3), B = `AUDIT_paper_v4_2.md` (F1–F3). Line numbers: `main_v4.tex`.

| Place | Line | Points | Change |
|---|---|---|---|
| Abstract | 63 | A5, O3 | The ratio is called η, as in the paper. The uniqueness theorem on the circle is stated for every set of positive measure. |
| § 1.3, after Theorem H | 255 | O2 | For the head {N − ⌊(3/2)^j⌋}, \|F\| > ¾ is enough. |
| Corollary H.1 and the text after it | 274, 277 | O3 | Every set of positive measure; before: measure > R(η)/(R(η)+1), and the general statement was Proposition 11.6. |
| § 1.5, rotations | 291 | A2 | H. S. Shapiro, as quoted by Douglas, Shapiro and Shields. |
| § 1.5, prediction | 293 | A1 | The formula for the error variance goes back to Pourahmadi. |
| § 1.5, Corollary H.1 | 295 | O3 | References to Proposition 11.6 removed. |
| § 9.4, Remark 10.4(d), § 13 (1) | 909, 1000, 1223 | O2, A4 | ¾ instead of ⅘. Question (1): it remains to treat heads that occupy many scales and have several terms in at least one of them. |
| Remark 11.3 | 1064 | A1, F3 | "mean square error" (before: "error"); formula of Pourahmadi and Bondon, stated for real processes. |
| § 11.2, example ⌊(3/2)^j⌋ | 1097 | O2 | New bound √2(1 + log(1/ρ))ρ^(4ν−3) with proof; then "Theorem H gives" for the head {N − 2^j}. |
| §§ 11.2, 11.3 | 1099–1151 | O3 | First proof of Corollary H.1 for large sets, second proof for all sets; Proposition 11.6 is no longer a separate statement. |
| Lemma 11.5, (11.7), Step 2 | 1115, 1129, 1153, 1156 | F1 | Y_* instead of Y_0, which also denoted log(1/τ_0). |
| Theorem I, Step 2 | 1184 | A6 | The numbers k_j, ω, L, N, h depend on the index k of a_k, Λ_k. |
| Remark 12.1(c) | 1214 | A3, A7, F2, O1 | Self-contained proof, no near block, condition #B_i ≤ ω(min B_i); the theorem of Arutyunyan only as a remark. |
| References | 1246 | A3 | [Ar]. |

The optional items were checked completely before they were used (`SECOND_CHECK_optional.md`). Deviations from the wording of the audits: see `STATUS.md`.

## Version 3, final (22 December 2026, 00:13 PT)

Answers the two paper audits of draft 1 (`AUDIT_paper_1_v3.md`, points F1–F7; `AUDIT_paper_2_v3.md`, points 1–7). Draft 1: `main.tex` md5
`47ea70094b498a3a327ee1ddcc85a447`. Now: `main.tex` md5 `98609c2c1706de8f09e42bdac34c0dfc`, 24 pp. Each change lies inside one source line, so the line
numbers are those of draft 1.

| Place | Line | Audit points | Change |
|---|---|---|---|
| § 1.3, after Theorem G | 238 | F2, 2 | "(part (ii) and Remark 10.2)": Remark 10.2 alone does not give a better exponent for \|F\| close to ½. |
| § 1.4, last sentence | 245 | F5 | "at most one rotation". |
| § 1.5, Kozma–Olevskii | 252 | F6, 3, 4 | The rotations are small there, not in Theorem G; small rotations also work when Q increases very fast. |
| § 2.5, first sentence | 340 | 5 | "All results on Problem Q except Propositions 1.1 and 9.5". |
| § 9.4, "The remaining case" | 865 | F3, 6 | Open "in general"; Remark 10.3 covers some heads when \|F\| is bounded below by a number larger than ½. |
| Remark 10.2, first sentences | 934 | F1, 1 | The false reason "no index is exceptional" is gone; the exponent is better unless ν is close to ½. |
| Remark 10.4(d) | 956 | F7 | Why Remark 10.3 does not cover the head {N − ⌊(3/2)^j⌋} (computation: `code/check_remark_10_4d.py`). |
| § 11, question (1) | 965 | F4, 6 | Cases covered by Remark 10.3; for Problem Q only heads such that every m with 2 ≤ m < 1/(1−ν) divides one of the distances. |
| Reference [KzO] | 1009 | 7 | "(quoted from this version)". |

No theorem, lemma, constant or proof changed. Not taken: the optional additions of both audits (see `STATUS.md`).

## Version 3 (draft 1, 21 December 2026, 23:16 PT)

Basis: version 2, `main.tex` md5 `5082bc3013f94738230855b9a402ee97` (commit 97a8c8df). New `main.tex` md5 `47ea70094b498a3a327ee1ddcc85a447`, `main.pdf` md5 `93a8c291b0c26b80d1e2375137b560ab`, 24 pp.
All changes are listed here; line numbers refer to `main.tex` of version 2 and of version 3. Reason for all of them: the results of
`targets/semi-one-sided-2/` (see its `AUDIT.md`), which settle the lacunary head and improve the constant in Proposition 8.1(c).

| Place | v2 line | v3 line | Change |
|---|---|---|---|
| Preamble | 22 | 23 | Environment for Theorem G. |
| Subject classes, keywords | 54 | 55 | 42A55 and "lacunary spectrum" added. |
| Abstract | 58 | 59 | One new sentence (the lemma for arbitrary F under the gcd condition; no new case of the question). Shortened elsewhere without change of content: "with any structure inside each scale", "here the earlier coefficients are removed by averaging over small rotations", "explicit", "on the disc", "for these results" are gone. |
| § 1.3, after (L\*) | 192 | 193 | 8 log C/ϑ instead of 32 log C/ϑ; it is enough to know (L\*) for \|F\| ≥ ν; definition of the head; the lacunary head is no longer called open. |
| § 1.3, new part | – | 230 | Theorem G with explanation and limits. |
| § 1.4 | 228 | 243 | The head is defined in § 1.3 now; one sentence on Theorem G at the end of the section. |
| § 1.5 | – | 252 | New paragraph: Kozma–Olevskii, Privalov spectra, what is new in Theorem G. |
| § 1.6 | 238 | 255 | Theorem G and Section 10 added. |
| Lemma 2.2(b) | 278 | 295 | ≤ ω\|E\| instead of ≤ ωa. |
| Lemma 2.6 | 330 | 347 | \|F\| ≥ 1 − ω\|E\| ≥ ½ instead of \|F\| ≥ ½ (statement and proof). |
| Proposition 8.1(c) | 695 | 712 | New statement (\|F\| ≥ ν, constant 4 log C/((1−ν)ϑ); 8 log C/ϑ and 16A as special cases) and correspondingly new proof. |
| § 8, list of known cases | 710 | 727 | One sentence on (c); parenthesis on Nakazi; new item for Theorem G. |
| Remark 8.2 | 719 | 737 | New title, first and last sentence: the operators of Sections 6 and 7 fail for the lacunary head, but Theorems E and G cover it. |
| § 9.4, "The remaining case" | 847 | 865 | Theorem G added; the example of an uncovered head is now {N − ⌊(3/2)^j⌋}. |
| Section 10 | – | 867 | New section: condition (10.1), Lemma 10.1, proof of Theorem G, Remarks 10.2–10.4. |
| Section 11 (before: 10) | 849 | 959 | Last sentence of the summary; question (1). |
| Acknowledgments | 862 | 972 | Sentence prescribed for new versions. |
| References | – | 1008 | [KzO] and [Nk] added. |

No other theorem, proof or constant changed. The summary is Section 11 now (before: Section 10). Script: `code/check_v3.py` (new), with output.

## Revision 1

Revision 1 answers the two paper audits of the first draft, with `main.tex` md5 284332af827ab2a2163b243e764045f0 and `main.pdf` md5
35274c98e2709d6482f6c3ecb97c709f (16 pp.):

- `AUDIT_paper_1.md` (audit 1): PASS WITH FIXES; required items M1a, M1b, S1, C1, C2, and the follow-up in `STATUS.md`.
- `AUDIT_paper_2.md` (audit 2): PASS WITH FIXES; required items S1, S2 (in `STATUS.md`), C1, C2, C3 (C2 and C3 in `STATUS.md`), P1.

Every required item of both audits is applied, with the auditors' exact replacement texts. Both audits address one passage, the pointer
in §1.5 (1-C1 and 2-C1). There the texts are merged: the new text is that of 1-C1, which contains the "Ch.~3" of 2-C1. Each change
replaces text inside one source line, so the line numbers below are valid for both versions of `main.tex` (747 lines). Item ids such as
"1-M1a" mean audit 1, item M1a.

Revised version: `main.tex` md5 df86c0547260a22048075401f5919e22, `main.pdf` md5 7057deef818de5d876541f81bdec5947, 16 pp.

### Required fixes

| Audit | Item | Location | New text (brief) |
|---|---|---|---|
| 1 | M1a | Proposition 5.3, statement (l. 424) | "… ≤ δ ≤ 1/20, δ > 0. Then" (exact text of 1-M1a). |
| 1 | M1b | Paragraph after Lemma 2.6 (l. 300) | Replaced by the exact text of 1-M1b: the bounds of Propositions 4.1, 5.3, 6.3 and Theorem D "are trivial if Σ_far has infinite measure. Proposition 5.3 is stated only for δ > 0. In the other three results, if the hypothesis holds with δ = 0, then it holds with every δ ∈ (0, ½], and the bounds tend to 0 as δ → 0; so the case δ = 0 follows from the case δ > 0. In the proofs we assume δ > 0 and that Σ_far has finite measure." The claim that all four bounds increase with δ is gone. |
| 1 | S1 | §9, second sentence (l. 696) | "Our arguments need the logarithmic factor in [Na, Theorem 2.4] only for the part of the spectral mass of f̂ on ℝ₋ that is spread over many distance scales." (was "We have shown that … comes only from …"). |
| 1 | C1 | §1.5, credit for annihilation by a polynomial (l. 197) | `\cite[introduction to Ch.~3, l.~2934--2945]{Na}` (was `\S2.5`). Merged with 2-C1. |
| 1 | C2 | Proof of Proposition 8.1(b) (l. 663) | `\cite[l.~2513--2546]{Na}` (was 2513–2545). |
| 1 | Follow-up | `STATUS.md` | The §2.5 pointer corrected in two places (the texts of 2-C2 and 2-C3) and the range 2513–2546 in one. The md5 values and the description of item 4 of the list of statements beyond the verified list (Lemma 2.6 and the paragraph after it) are updated. |
| 2 | S1 | `STATUS.md`, table "Contents and status of the results", row "Lemma 6.1" | Status cell replaced by the exact text of 2-S1: "hostile audit VALID (constructor Lemma 5.1); not named in the coordinator's verified list; its proof is reused in Theorem D (verified) through Lemma 7.1; re-derived independently in AUDIT_paper_2; NEW". |
| 2 | S2 | `STATUS.md`, same table, row "Thm C" | Status cell replaced by the exact text of 2-S2: "hostile audit VALID (constructor Thm C); not named in the coordinator's verified list; contained in Corollary D.2 (verified) up to constants, Remark 7.3; re-derived independently in AUDIT_paper_2; NEW". |
| 2 | C1 | §1.5 (l. 197) | Merged into 1-C1 (above): "introduction to Ch.~3" contains "Ch.~3". |
| 2 | C2 | `STATUS.md`, "Literature tags", sub-bullet on Lemma 6.1 | "cites Nazarov's ∏(· − λ_j) in the introduction to Ch. 3 (lines 2934–2945)". |
| 2 | C3 | `STATUS.md`, "References", lines used in [Na] | "the annihilation by ∏(· − λ_j) in the introduction to Ch. 3 (2934–2945)". |
| 2 | P1 | l. 406, 537, 610, 663 (twice), 674, 681, 685 (twice) | Each bare "Lemma~2.5" that means Nazarov's lemma is now "Nazarov's Lemma~2.5". The nine places are the title of Lemma 5.2 ("block form of Nazarov's Lemma~2.5"), Remark 6.2, the line after Proposition 7.2, the proof of Proposition 8.1(b) (twice), the first item of the list after Proposition 8.1, Remark 8.2 and Remark 8.3 (twice). No bare "Lemma~2.5" remains, and the paper's own Lemma 2.5 is cited only through `\ref{lem:half}`. |

### Optional items taken (no change of content)

| Audit | Item | Location | New text (brief) |
|---|---|---|---|
| 1 | P1 | §1.2, example with no uniform inequality (l. 99) | "\|f(x)\| = ε/(1 + x²)" and "(π/2)ε²"; the sentence ends "; let ε → 0." (was η, which is also the scale ratio of §§6–7). |
| 1 | P2 | §1.3, sentence after (L\*) (l. 189) | "for n = 0, N = 0, h ≡ 1, \|F\| = ½ and ρ = 2^{−1/2} the inequality fails." |
| 1 | P3 | §5, before Lemma 5.1 (l. 387) | "Nazarov's Lemma 2.5 [Na, l. 2388–2396] states:" (was "reads:"; the italic text paraphrases the source's definition of G(f)). |
| 1 | P4 | §1.5, part (B) of Morgan's theorem (l. 197) | `\cite[l.~2151--2168]{Na}` (was 2150; l. 2150 of the source is blank). |
| 2 | O2 | `STATUS.md`, "References", bullet "Not inspected" | The first two sub-bullets ([Hv] and [De]) are replaced by the texts of 2-O2, under a new bullet "Inspected by the paper audits". |

### Optional items not taken

- 1-P5 (abstract: "16 + ε" in place of "64 + ε"). It changes what the abstract claims.
- 2-O1 (Remark 7.3: replace Λ_k by max(Λ_k, b_k), κ by max(κ, 1) and η by min(η, ½)). It changes the wording of a mathematical
  remark by adding the replacements of κ and η. Audit 2 found the claim itself, that Corollary D.2 contains Theorem C up to the
  constants, true.

### Not changed

- The title, the author line and the acknowledgment line are unchanged.
- No statement changes except the added hypothesis δ > 0 in Proposition 5.3, which is applied only with δ > 0 (Theorem B and
  Corollary B.1).
- No proof changes except the paragraph after Lemma 2.6.
- The numbering of results, equations and references is unchanged.
- `code/` is unchanged; rerun from a /tmp copy, it passes 44/44 with output identical to `code/check_constants_output.txt`.

### Build

- Three pdflatex passes in a fresh /tmp directory, with the PDF copied back. No warnings, no undefined references or citations, no
  over- or underfull boxes and no rerun request. No auxiliary files are in the paper directory.
- 16 pp. `pdfinfo` gives Author "Curated by Paata Ivanisvili", with Creator and Producer empty.
- The PDF text differs from that of the first draft only at the passages listed above (word-level `pdftotext` diff).
- A grep over `main.tex`, `STATUS.md`, `REVISIONS.md` and `code/` for names of companies or software agents finds only the mandated
  acknowledgment line.

## Version 2

Version 2 adds the results of the second pass, which the coordinator's verdict at the end of `targets/semi-one-sided/AUDIT.md` lists as
verified: constructor B's Theorem 1, Corollary 4.3, Theorem 2, Corollary 5.2 (with f ∈ L²) and Proposition 6.1 (with ρ > 0). The paper
states the stronger constants of `blind_reconstruction_B.md`, with complete proofs taken from that file; `STATUS.md` flags them as
beyond the double-verified list. The hostile-audit fixes of `audit_hostile_B.md` §6 are applied; `STATUS.md` ("Version 2: hostile-audit
fixes") lists them one by one.

Base: version 1 (FINAL), `main.tex` md5 df86c0547260a22048075401f5919e22, `main.pdf` md5 7057deef818de5d876541f81bdec5947, 16 pp.
New: `main.tex` md5 1d83ab3d4714d534e0fc1d85f93cc9db (912 lines), `main.pdf` md5 74098e9a249de70b89de21c2c4fddfc6, 21 pp.

### New material

- Preamble: three unnumbered environments, `thmE` (Theorem E), `thmF` (Theorem F) and `corF1` (Corollary F.1).
- §1.3, after the paragraph that follows (L\*): a paragraph "Arcs and combs" that defines the comb A_{M,α} and the phrase "F contains
  A"; Theorem E (arcs and combs) and a paragraph on its constants and its mechanism; a paragraph on the sets F that occur in the
  reduction and the definition of α_f^{(q)}; Theorem F (C > 128q log(2eq)) with a paragraph on it; Corollary F.1 (radial majorant,
  f ∈ L²); a paragraph on the classical route for q = 1 (Remark 9.4, Proposition 9.5, C > 512/π²).
- §1.5, new last paragraph: credit for Theorems E and F (Theorem E and Theorem F for q ≥ 2 new as far as we can tell; q = 1 and
  Corollary F.1 partly known, from Paley–Wiener and [Ko, Lemma 1]); closest results [Na, Theorem 1.5, l. 1237–1246], [Ko, Lemma 1]
  and the two-constants theorem; the averaging device is not claimed as new.
- New Section 9, "Arcs and combs: Theorems E and F":
  - §9.1 Averaging over rotations: notation for finite measures and the operator T_μ; Lemma 9.1 (annihilating measure); proof of
    Theorem E; Remark 9.2.
  - §9.2 Concentration sets made of intervals: proofs of Theorem F and Corollary F.1; Remark 9.3 (Σ an interval, via Theorems A and C).
  - §9.3 The case q = 1 by classical tools: Remark 9.4 (Paley–Wiener and Kovrijkine's lemma; this replaces constructor Remark 5.3 by
    the auditor's completed argument); Proposition 9.5 (half-line Remez inequality, C > 512/π²).
  - §9.4 Continuous weights and the remaining case: the weight paragraph; Proposition 9.6 (with 0 < ρ ≤ 1) and the sentence on ρ = 0;
    the paragraph "The remaining case".
- Bibliography: [EV] Egidi–Veselić (2020), [Ko] Kovrijkine (2001) and [PW] Paley–Wiener (1934), in alphabetical position.

### Changes to version-1 text (for consistency only)

| Location | Version 1 | Version 2 |
|---|---|---|
| Abstract, sentence 3 | "… small on half of the circle …" | "… small on a set F of at least half of the circle …" |
| Abstract, sentence 6 | "The main new tool removes all earlier coefficients …" | "The main tool for these results removes all earlier coefficients …" |
| Abstract, end | "We also prove Nazarov's theorem with 64 + ε in place of 97, show that no constant C ≤ π works, and reduce the question to an explicit Turán-type lemma for H² functions." | Two new sentences: the question is reduced to an explicit Turán-type lemma, which is proved for every pattern of earlier coefficients when F contains an arc or a comb, by averaging over small rotations; hence the logarithm can be removed, for every spectral set, when the large values of f lie in boundedly many intervals up to an L²-small error, and for one interval this also follows from classical tools. Then "We also prove Nazarov's theorem with 64 + ε in place of 97 and show that no constant C ≤ π works." |
| §1.3, paragraph after (L\*), last two sentences | "Statement (L\*) holds for fixed n …, for heads in one block next to N, and for heads in boundedly many distance scales (Section 8). The first open case is the lacunary head {N − 2^j : 1 ≤ j ≤ n}." | "For every F, Statement (L\*) holds for fixed n …, and for heads in boundedly many distance scales (Section 8). For heads spread over many scales, such as the lacunary head {N − 2^j : 1 ≤ j ≤ n}, it is open for general F." |
| §1.4, last sentence | "A head with one term in each of n scales, such as {N − 2^j}, is not covered." | "… is not covered by these operators." and a new sentence: Theorem E removes every head without a logarithm when F contains an arc or a comb. |
| §1.6 | "Problem Q is reduced to Statement (L\*), which remains open." | "… which remains open in general; we prove it when F contains an arc or a comb." |
| §1.6, last sentence | "… Section 8 discusses Statement (L\*), and Section 9 summarizes the open questions." | "… Section 8 discusses Statement (L\*), Section 9 proves Theorems E and F, and Section 10 summarizes the open questions." |
| §8, sentence before the list | "… with constants that depend on the structure of the head." | "… with constants that depend on the structure of the head or of F." |
| §8, list | four items | a fifth item: every head, if F contains an arc of length ℓ or a comb (Theorem E, Section 9) |
| Remark 8.2, first sentence | "The first open case is h = …" | "For sets F that contain neither a comb nor an arc of length bounded below, the first open case is h = …" |
| Remark 8.2, end | "… This shows that the method fails, not that (L\*) fails." | The same, followed by "Theorem E covers this head when F contains an arc or a comb." |
| Summary section (now §10, was §9), first paragraph | the logarithm is needed only for spectral mass spread over many distance scales | needed only when the spectral mass is spread over many scales and, at the same time, the large values of f do not lie in boundedly many intervals; Theorem F and Proposition 9.5 added to the list; the last sentence adds that (L\*) holds for every head when F contains an arc or a comb (Theorem E) |
| §10, open question (1) | "Prove or disprove Statement (L\*). The first open case is the lacunary head of Remark 8.2." | The same first sentence; then the remaining case after Theorem E and Section 8, and the lacunary head with a nowhere dense F as the first open case. |
| §10, new open question (2) | — | (L\*) with constants independent of M for sets F that are thick by arcs at one scale; Theorem E(ii) covers combs. |
| §10, open question (3) (was (2)) | "Determine the best constant in Theorem A. It lies in [π, 32]." | The best constants in Theorem A and in Theorem F for q = 1, in [π, 32] and [π, 512/π²]; for the Gaussian of Proposition 1.1 the sets that attain α_f(a) are intervals. |

Open questions (4) and (5) are the former (3) and (4), unchanged.

### Not changed

- The title, the author line and the acknowledgment line.
- Every theorem, proposition, lemma, corollary and proof of version 1. The only edits inside version-1 passages are those in the
  table above; the only one inside a numbered environment is in Remark 8.2, whose computation is unchanged.
- The numbering of the results, equations and references of version 1; only the summary section moves from §9 to §10.
- `code/check_constants.py` and `code/check_constants_output.txt`; rerun from a /tmp copy, the script passes 44/44 with identical
  output.

### Code

- New `code/check_v2.py` (standard library only, under 1 s) with output `code/check_v2_output.txt`: 28 checks of the constants and
  identities of Section 9, all pass.

### Weakened relative to the sources

- Remark 9.4 does not state the auditor's constant C > 432 for q = 1. It states C > 24π(1 + κ), with κ = log₂(6c_K) for Kovrijkine's
  absolute constant c_K, or κ = 2 log₂ 72 with the constants of [EV]. Reason: the value 96 for Kovrijkine's constant was read off his
  proof by the auditor, and [EV, Remark 4.2(3)] reports that the exponent of Kovrijkine's lemma could be reproduced only up to a
  factor 2.
- Corollary F.1 assumes f ∈ L²(ℝ), and Proposition 9.6 assumes ρ > 0 (hostile fixes 1 and 4).

### Build

- Three pdflatex passes in a fresh /tmp directory, with the PDF copied back. No warnings, no undefined references or citations, no
  over- or underfull boxes and no rerun request. No auxiliary files are in the paper directory.
- 21 pp. `pdfinfo` gives Author "Curated by Paata Ivanisvili", with Creator and Producer empty.
- A grep over `main.tex`, `STATUS.md`, `REVISIONS.md` and `code/check_v2.py` with its output for names of companies or software agents
  finds only the mandated acknowledgment line.

## Version 2, revision 1 (after both version-2 paper audits; both PASS WITH FIXES)

| Fix | Location | New text (summary) |
|---|---|---|
| Audit 2 S1 | Abstract | "when F contains an arc of fixed length (with constants depending on its length) or a comb of equally spaced arcs (with absolute constants)" |
| Audit 2 S2 | §1.6 | "which remains open in general; we prove it when F contains a comb, and when F contains an arc of length bounded below, with constants depending on that bound (Theorem E)." |
| Audit 2 S3 | §10 | same qualification ("… contains a comb, and when F contains an arc of length bounded below, with constants depending on that bound (Theorem E).") |
| Audit 1 C1 = Audit 2 C1 | Remark 9.4 | Egidi–Veselić "state this inequality …, referring to Kovrijkine's work [Ko] for the proof; they remark that they could reproduce the proof only with this extra factor 2 in the exponent." |
| Audit 1 P1 = Audit 2 P1 | §1.3 | "which preserve smallness on an arc of half the length" |
| Audit 1 M1 | §9.3, first sentence | "we may assume, after translating f, that E ⊂ [−a/2, a/2]; then f̂_E is entire of exponential type πa …" |

No statement or constant of a theorem changed. Build clean, 21 pp. `main.tex` md5 5082bc3013f94738230855b9a402ee97; `main.pdf` md5 c3139111112bf76b69a04c44754cb357.
