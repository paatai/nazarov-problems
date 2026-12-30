Curated by Paata Ivanisvili

# Paper audit 1 of `paper/reflectionless-near-integers` (N052, N047)

**Verdict: ACCEPT WITH FIXES.** No fatal and no major issue; 1 minor, 3 cosmetic. Theorems 1, 2, Proposition 8.1 and all lemmas are true as printed. The only incomplete step is the sentence that transfers [CI, Proposition 7.2] to the pairs (n,d) outside the hypothesis of [CI]; the complete text is in issue 1.

main.tex read: md5 05dc71a7cd158b2548123c4ee0499682 (version 1; repository at commit 5e85821a6, which contains 755388af0). Started 30 December 2026, 01:47 PT; finished 01:57 PT. The report of the other auditor was not opened. [CI] = `paper/reflectionless-cubic-identity`, [MP] = `paper/riesz-max-principle`, [RSF] = `paper/riesz-square-function`.

## 1. Table of statements

| Statement | Verdict | What I did |
|---|---|---|
| Theorem 1 | VALID | proof derived again; all constants independent of s and κ; order: ε_0, then C, c, then κ from a = 2(s−n), then η |
| List of pairs after Theorem 1 | VALID | computed for all 4 <= d < 400: exact; smallest difference outside d <= 11, min <= 3 is 0.0123, at (4,16) |
| Theorem 2 | VALID | scaling, compactness, [MP, Theorem E], [CI, Lemma 2.2] compared |
| (2.2)–(2.4) | VALID | derived |
| Lemma 2.1 | VALID WITH FIX (issue 1) | [CI], Sections 3 and 7 and all uses of its hypothesis (1.4) read |
| Lemma 2.2 | VALID | derived |
| Lemma 3.1, (3.2)–(3.4) | VALID | three cases of the size estimate, exponents a and κ/2, antisymmetry; wording: issue 2 |
| Lemma 4.1 and the example after it | VALID | derived; constants uniform in s |
| (5.1), (5.2) | VALID | same as [CI, (1.8), Theorem 7(b)]; own numerical test against the printed B_x: five triples (d,s,κ) with d = 4, 5, 6, among them (4, 2.02, 1.9), l = 0,…,3, three values of ξ: 5 digits agree |
| Lemma 5.1 | VALID | derived |
| Lemma 5.2 | VALID | derived; numerical test for l <= 8 and all pairs with 12 <= d <= 20 that satisfy (1.3) and are not covered by [CI, (1.4)] for s slightly larger than n (also n = 3); for (6,12) and (4,16) positivity fails, as it should |
| Lemma 5.3 | VALID | derived, also near (s,κ) = (n,2) |
| Lemma 5.4 | VALID | derived (averages over dilations and rotations, dominated convergence, Fatou) |
| (6.1), Lemmas 6.1, 6.2 | VALID | derived; log 10 < 3; log 3 − 4 < log(1/8); mass 1/2 − 1/16 |
| Proposition 8.1 | VALID | every section checked for s = n |
| Remark 8.2 | trace formula VALID | the rest is a sketch; it agrees with the file that it names |
| Remark 8.3 | VALID | [RSF, Theorem 1.2] |

## 2. Necessary changes (numbered; old text, new text)

**1 (minor). Proof of Lemma 2.1.** [CI] uses its hypothesis (1.4) through [CI, Lemma 3.1]: β_l(ξ) >= c_l min{ξ²,|ξ|^{−d}} for every l, uniformly for 0 < κ <= κ_c. This is more than "positivity": the behaviour for ξ → 0 is needed for all l and uniformly in κ, while Lemma 5.2 speaks about ξ → 0 only for l = 0 and fixed κ. The bound is true for our s; the reason must be given.
Old: `This assumption is used in \cite[Sections~3--7]{CI} only for the positivity of the multipliers $\beta_l$ for $0\le\kappa\le\kc$. For our $s$ this positivity is Lemma~\ref{lem:sign} below, and the proof of Lemma~\ref{lem:sign} does not use the present lemma.`
New:
```latex
This assumption is used in \cite[Sections~3--7]{CI} only through \cite[Lemma~3.1]{CI}, that is, for the bound $\beta_l(\xi)\ge c_l\min\{\xi^2,|\xi|^{-d}\}$ for $l\ge0$, $\xi\in\R$ and $0<\kappa\le\kc$, with numbers $c_l>0$ that may depend on $s$. For our $s$ this bound follows from Lemma~\ref{lem:sign} below, whose proof does not use the present lemma. Indeed, for $\xi$ in a compact subset of $(0,\infty)$ it follows by compactness, and for large $\xi$ the proof in \cite{CI} needs no assumption on $(s,d)$. For $\xi\to0+$ the numbers $|k_l(\xi)|$ are bounded below, so we need $\sin\Theta_l\ge c\,\xi$ with the number $\Theta_l$ in the proof of Lemma~\ref{lem:sign}. If $l\ge1$, then $a_l\ge0$, the terms with $j=0$ in the integral for $\Theta_l$ give $\Theta_l\ge c\,\xi$, and $\limsup\Theta_l\le\frac\pi2$. If $l=0$, this is the second assertion of Lemma~\ref{lem:sign}. All these limits are uniform for $0\le\kappa\le\kc$, because $a\ge s-n>0$ there.
```
(Checked: for a_l > 0 all values A(·) tend to 0, so Θ_l → 0; for l = 1 and small κ, Θ_1 = T(a_1)+o(1) <= π/2+o(1).)

**2 (cosmetic). Proof of Lemma 3.1, "Size".** If xy is the shortest side and |x−z| < |y−z|, the common end point of the two shorter sides is x, not y or z. The estimate needs a centre in supp ρ.
Old: `Now integrate over dyadic shells around the common end point $y$ (or $z$) of the two shorter sides, and let $t\le T$ be the lengths of these sides, up to constants.`
New: `In each case the shortest side and one of the two other sides, which are comparable, have $y$ or $z$ as a common end point. Now integrate over dyadic shells around this point, say $y$, and let $t\le T$ be the lengths of these two sides, up to constants.`

**3 (cosmetic). Section 1.4.** A nonzero finite measure is never homogeneous, and the form does not vanish on it.
Old: `whereas the form vanishes only on measures that are homogeneous about~$x$.`
New: `whereas a small value of the form means that the measure is almost homogeneous about~$x$, also at larger distances.`

**4 (cosmetic). main.tex, three comments "% AUDIT, BLIND …" and "% AUDIT …"** (Sections 1.3, 1.5, before Remark 8.2). Carry them out or delete them before the final version.

## 3. Introduction, quotations, credits
- Question 1.2(a) of [JN19]: verbatim, and (1.1) there is the growth condition (1.1) here. Proposition 3.3, Section 2.3 of [JN19]; Lemma 7.1, Sections 3, 5, 8 of [JN18]; Conjecture 1.1, Theorem 2.3, Section 1 of [EN18]; Theorem 1.1 of [PT15] (with the L² bound in the definition): opened on arXiv, they agree with the use.
- [CI] (1.7), Theorems 1, 2, 7(b), Lemma 2.2, Proposition 7.2, Sections 3.3, 9; [MP] Theorems E, F; [RSF] Theorem 1.2, Corollary 1.3, Lemma 4.2: numbers and statements agree.
- [Vih96] not opened; the use is the same as in [CI]. Bibliographic data of [JN18], [PT15], [Vih96] agree with Crossref.
- The question is answered only for n < s < n+η; abstract, Sections 1.2 and 1.5 say so. Credits are correct. No result is claimed as new that I know from the literature.

## 4. Sheets N052 and N047
Theorem IV, item (viii), the header and the open list of N052, and the header, the third Theorem and its proof on N047 agree with the paper and are correct. No change is necessary. (In item (viii) of N052 the words of issue 3 occur too; same new text. After the audits update "draft, paper audit pending" on both sheets.)

## 5. Formal points
First page, first line and pdfauthor correct; acknowledgments sentence exact; no other product or company name; no e-mail address; no "??"; 9 pages, 8 references; text of the PDF compared with main.tex by a program; md5 in STATUS.md correct. I did not compile (no TeX system here).

## 6. Optional improvements
1. Section 1.2: say that n = 1 is contained in [CI, Theorem 1].
2. Lemma 5.2: state the second assertion for all l >= 0; then issue 1 becomes one line.
3. Section 7, proof of Theorem 2: add "|f| <= T" before the last estimate.
