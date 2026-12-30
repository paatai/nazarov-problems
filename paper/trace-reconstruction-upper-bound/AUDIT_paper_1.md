Curated by Paata Ivanisvili

**Verdict: ACCEPT WITH FIXES.** Fatal: 0. Major: 0. Minor: 4 (three in the paper, one on the sheet). Cosmetic: 2.
All theorems, lemmas and constants are correct as printed. No fix changes a statement, a constant or a proof; the four minor points concern credits and sources.
Paper: `paper/trace-reconstruction-upper-bound/main.tex`, md5 9885b4ad03e8681da67aff95acf13dc2 (draft 0.1, 643 lines), read together with main.pdf (14 pages, md5 52602e174c03c2fed02de49ad03650ba). Sheet: `problems/N203-…/problem.tex`, md5 49f5dd59f254edd80e621e4a51ce2b2e.
Paper auditor 1. Started 20:21 PT, finished 20:44 PT, 29 December 2026. `n203_AUDIT_paper_2.md` was not opened. I had not worked on N203 before.

# N203, paper audit 1: "An improved upper bound for worst-case trace reconstruction"

Method: two complete readings; every step and every constant of Sections 2–7 derived again by hand; own programs as attempts to refute (`n203_paper_audit1_code/`, outputs in `outputs.txt`); the cited manuscripts opened in the source and compared. Of the target folder I read AUDIT.md at the beginning; the hostile audit and the blind reconstruction themselves were opened only after this report was written: they agree with my derivations, and they do not contain the points P1 and P3.

## 1. Statements

| Statement | Verdict | What decides |
|---|---|---|
| Theorem 1.1 | VALID | Section 7: Hoeffding, 2ⁿ−1 sets I, M = ⌈2ε⁻² log(2ⁿ⁺¹/δ)⌉; q = 0 needs one trace |
| Theorem 1.2 | VALID | Section 3 of this report |
| Lemma 2.1 (transfer) | VALID | 1−\|u\|² = 4(p Re w−q)/(p²\|w+1\|²); weights 2R/(2R+1), 1/(2R+1); 4·3.5 = 14; p⁻ᵏ is cancelled by (2.4) |
| Lemma 3.1 | VALID | alternating sum σ ≥ 0 for \|v\| ≤ r/2; mass (4/π) arctan τ |
| Lemma 3.2 | VALID | 0.715537 > 0.7155; tail 0.002547 < 0.0026; mass of J 0.461540 > 0.46; minimum 1.006293 > 1.002 |
| Lemma 4.1, Remark 4.2 | VALID | i = 1, i = L, L = 1, λ = 0 and the value ∞ checked; 2e^(0.01E) ≤ 64e^(0.001E) is false |
| Proposition 5.1 | VALID | order ρ, δ_0, c_1, C_4, C_1 → K → β → η_0 → C_0 without a circle |
| Lemmas 5.2, 5.3 | VALID | sσ ≥ 50000√E gives 3.125E; \|θ\| ≤ 2.00221; 2.2·4.001 < 9 |
| Lemma 5.4 | VALID | (1+e)4ρ² = 1−δ_0/2; c_1K²/1024 ≥ 30; 3(251+1/16) < 754 |
| Section 5.5, (5.11), Lemma 5.5 | VALID | coincidences and equal largest places are covered; spanning tree and det B ≠ 0 |
| Lemmas 6.1, 6.2, 6.3 | VALID | τ_3000 ≤ 1 with 2−3000α = −1; the bound for the heights does not contain C_5; N_j ≤ (4ʲ−1)/3 |
| Section 8 (remarks) | VALID, 8.1 WITH FIX | Question (3) follows from part (3) of the theorem on the sheet, Section 3 |
| Sheet, new and changed parts | VALID WITH FIX | they agree with the paper |
| Pointer notes for `trace-reconstruction-few-letters` | VALID | both notes are true for all A > 2.55; the diff applies, 12 pages, no warnings |

## 2. Issues and exact replacements

All replacements were made together in a copy: each old text occurs exactly once; paper 14 pages, sheet 12 pages, no LaTeX warnings, no overfull boxes.

**P1 (minor), Section 1.3, lines 88 and 94: credit to Burudgunte, Valiant and Wang.** The credits to [UB1] and [UB2] are right. But the paper names [BVW] only for the first bound of its kind. The statistics E_xT_I (with 0 beyond the end of the trace) are Definition 3 of [BVW]. The induction that zooms out around the first difference while the order grows by a bounded factor is described on pp. 2–3 of [BVW]. Both manuscripts say so themselves: [UB2] "follows the strategy" of [BVW] and "builds on this strategy", [UB1] is "inspired by BVW's idea of testing phase relations via Fourier products". Also, [UB1, Theorem 1] has the same upper bound as [UB2], for all real q; the paper does not say this.
Old:
```latex
The present paper can be read without them.
```
New:
```latex
The present paper can be read without them.

Both manuscripts continue the work of Burudgunte, Valiant and Wang \cite{BVW}. From there come the means $\E_xT_I$ of products of few letters at arbitrary places of the trace \cite[Definition~3]{BVW}, the induction over larger and larger windows around the first place where the two words differ, in which the number of letters grows by a bounded factor in each step, and the idea to compare the phases of the Fourier sums of the two words by means of products of few values.
```

Old:
```latex
The induction in \cite{UB1} is different, and one step costs the factor $8$.
```
New:
```latex
The induction in \cite{UB1} is different, and one step costs the factor $8$. The bound for $\log T(n,q,\frac13)$ in \cite[Theorem~1]{UB1} is the same as the one in \cite{UB2} that we have quoted, for all real $q\in[0,1)$.
```

**P2 (minor), abstract, line 42.** The abstract does not say what is improved (the exponent 3), nor that the induction comes from two earlier manuscripts, nor that the lower bound is unrefereed. Three replacements:
Old:
```latex
for every fixed $q\in(0,1)$, with a constant $C=C(q)$. More precisely,
```
New:
```latex
for every fixed $q\in(0,1)$, with a constant $C=C(q)$. Before, the exponent was $3$, by two recent manuscripts that are not refereed; we combine their methods. More precisely,
```

Old:
```latex
There are two main points. One step multiplies the logarithm of the accuracy by less than $6$, and
```
New:
```latex
There are two new points. One step multiplies the logarithm of the accuracy by less than $6$ (before: by about $8$), and
```

Old:
```latex
The best known lower bound for $\log T(n)$ is of the order $(\log n)\log\log n$, so the order of growth remains open.
```
New:
```latex
The best lower bound for $\log T(n)$ that we know is of the order $(\log n)\log\log n$; it is from an unrefereed manuscript. So the order of growth remains open.
```

**P3 (minor), Section 1.3, line 88, and references [QLB], [UB1], [UB2], lines 637–641: origin of the manuscripts.** "Without named human authors" and "automated assistance is disclosed there" are incomplete. All three manuscripts name an organization as author (title page, suggested citation, DOI record). The documents that the DOI records list as supplements say that the manuscripts were *produced by* an automated system, not that such a system assisted. A reader should learn this. (By the rules of the project I do not write the name of the organization; the normal citation would contain it. This is for the coordinator to decide.)
Old:
```latex
They have no named human authors, and they are not refereed.
```
New:
```latex
The author that they name is an organization. According to the documents that accompany them they were produced by an automated system, and they are not refereed.
```

Old:
```latex
\emph{Quantitative lower bounds for trace reconstruction}, unrefereed manuscript without named human authors, 24~September 2026, DOI 10.83295/x4x9-capg. Automated assistance is disclosed there.
```
New:
```latex
\emph{Quantitative lower bounds for trace reconstruction}, unrefereed manuscript, 24~September 2026, DOI 10.83295/x4x9-capg. The author named there is an organization; according to the accompanying documents the text was produced by an automated system.
```

Old:
```latex
unrefereed manuscript without named human authors, 5~October 2026, DOI 10.83295/argy-99np. Automated assistance is disclosed there.
```
New:
```latex
unrefereed manuscript, 5~October 2026, DOI 10.83295/argy-99np. Author and origin as for \cite{QLB}.
```

Old:
```latex
unrefereed manuscript without named human authors, 5~October 2026, DOI 10.83295/wutv-gb4e. Automated assistance is disclosed there.
```
New:
```latex
unrefereed manuscript, 5~October 2026, DOI 10.83295/wutv-gb4e. Author and origin as for \cite{QLB}.
```

**P4 (cosmetic), Section 8.1, line 595.** "This would give a slightly smaller exponent" is an assertion without proof or number. My computation (`remark_8_1.py`, not a proof) gives about 2.47.
Old:
```latex
This would give a slightly smaller exponent, but not less than $2$, for the reasons in the next remark.
```
New:
```latex
By a numerical computation, which we do not use, this would give an exponent of about $2.47$. In its present form the method does not give an exponent below $2$, for the reasons in the next remark.
```

**P5 (cosmetic), Section 1.2, line 85.** "At suitable fixed places": the places depend on the pair x, y.
Old:
```latex
So for fixed $q$ at most $C_q(\log n)^2$ letters of the trace, at suitable fixed places, tell $x$ from $y$
```
New:
```latex
So for fixed $q$ at most $C_q(\log n)^2$ letters of the trace, at suitable places that depend only on $x$ and $y$, tell $x$ from $y$
```

**S1 (minor), sheet, "Credits", line 188.** The same point as P1.
Old:
```latex
\noindent\emph{Credits.} The induction, the contour integral and the transfer to traces are from \cite{UB2}.
```
New:
```latex
\noindent\emph{Credits.} The means of products of few letters of the trace, the induction over growing windows around the place $d$ and the idea of a phase test go back to \cite{BVW}; \cite{UB1} and \cite{UB2} build on this. The form of the induction that we use, the contour integral and the transfer to traces are from \cite{UB2}.
```

*For the coordinator.* The older parts of the sheet (lines 85, 122, 125–126, 341–343) have the wording of P3, too. When the paper is final, "draft, paper audit pending" on the sheet has to be changed.

## 3. The chain Proposition 5.1 → Theorem 1.2 → Theorem 1.1

1. *Constants.* β, η_0, C_0, C_1 are absolute. α = 0.001, then N, D = 4ᴺ, η, ϑ and the scales S_j depend on n and q only; they are fixed before the induction. Lemma 6.1 was also computed with the real constants (η_0 = 6·10⁻⁹) for log n up to 10¹⁰⁰ and q from 1 down to n⁻⁵: S_N ≤ 1/n always.
2. *Induction.* The features depend on E_(j−1), so on C_5, but the bound log H ≤ C·4ʲA_0 follows from (5.4) alone. So C_5 can be chosen afterwards. The condition on E is C(1+j4^(j−1)+4^(j−1)A_0+2ʲA_0) ≤ C_5A_0·5.84^(j−1); true because 4 < 5.84.
3. *Angles.* D in (6.3) is the same number 4ᴺ that bounds the number of factors in Lemma 6.3; Cauchy–Schwarz needs D′ ≤ D, and D′ ≤ (4ᴺ−1)/3+1.
4. *Transfer.* κ = 0.09γ and q ≤ q_* give 1+q/(pκ) ≤ (C/p)Yᵅ, also for q < 1/n (then R is small) and for q → 1 (then R is of the order Yᵅ/p). a+k+W ≤ CA_0(5.84ᴺ+4ᴺ). No factor n per letter occurs.
5. *Exponent.* log_2 5.84+0.001 = 2.54697 < 2.547; the factor 1+log Y is absorbed by Y^0.003; ℓY ≤ 4 log n.
6. x and y are arbitrary; I depends on x, y, n, q. The union bound in Section 7 is over all I, so the estimator does not need to know I.

## 4. Attempts to refute (programs in `n203_paper_audit1_code/`; no counterexample)

- `constants.py`: all numerical constants with 40 digits.
- `transfer_small_words.py`: Lemma 2.1 with exact means for 1176 pairs, n ≤ 7, k ≤ 3, q from 10⁻⁶ to 0.999: log(1/ε) is at most 0.034 of the bound; identity (2.2) holds up to 10⁻¹⁵.
- `cauchy_lemmas.py`: Lemma 3.1 for six values of r. Lemma 3.2(ii): the best adversary needs a mean of g+h of at least 1.0072 (allowed: 1.002).
- `merging.py`: the merged features, 98,470 types with coincidences for k ≤ 3, m ≤ 4, km ≤ 8: the sum agrees with the direct expansion up to 10⁻¹⁴; every gap has a factor, and at most one from each copy and one link; Lemma 5.5 holds.
- `contour.py`, `contour_refine.py`: (5.10) for m = 1, 2; the error falls like h². Lemma 6.3: 200,000 random products, smallest quotient 1.25γ (claimed 0.09γ).
- `scales.py`: Lemma 6.1. `one_step_words.py`: mechanism of Lemma 4.1 on 300 pairs of words with small E (weak evidence, the lemma needs E ≥ 10⁴).

## 5. Sources

*Opened and compared:* [UB1], [UB2], [QLB] (TeX source at the fixed commit that the DOI records name; md5 of the UB files as in STATUS.md; [UB2] compiled, so its numbers were compared in print). All cited numbers of [UB2] are right (Prop. 3.1, Lemmas 3.2–3.6, 4.1, (3.5)–(3.10), (3.19)–(3.28), (4.9), (4.14), Sections 2.3, 4.1–4.4). The values 7.98, 7.94, the factor 8 in [UB1], the term k log(n/p), the geometric sums in [UB1] only for gaps fixed to be 1: as described. The factor (1+log X)⁶ can be omitted as in [FL, Section 1.4]. [BVW] (introduction, Definition 3, Theorem 43 and the beginning of its proof), [NP17] (the question is quoted verbatim), [CDLSS, Theorem 6], [CDLS, Fact 20], [FL] (Theorem 1, Corollary 4, Section 1.4), [N203, Section 3], abstracts of Chase's papers. Bibliographic data: Crossref, DataCite, arXiv: correct. One web search for a better upper bound: nothing found.
*Not opened:* [DOS19], [Hoe63], the printed version of [Cha21b] (only the arXiv version of a related text), the landing pages of the three DOIs (access refused).

## 6. Formal points

First page and pdfauthor "Curated by Paata Ivanisvili": yes. Acknowledgments sentence: as prescribed. No names of companies or products elsewhere, no e-mail addresses. No undefined references, no warnings, no overfull boxes; my build gives the same text as main.pdf.

## 7. Optional improvements

1. The condition g(λ) ≤ 2.895 in Lemma 3.2(ii) is not needed for Lemma 4.1. Proof: let L ≥ 2, b_j = |P_(j,L−1)|. Since |P_(j,L−1)|² is balanced and b_1 ≥ ¼e^(−RE), 2R ≤ 5.79, we have b_2 ≥ 0.9b_1. If |F_1(λ)| < ½N(λ), then N(λ) = |F_2(λ)|, and the last link gives 0.9N(λ)b_1 ≤ ½N(λ)b_1+ε, so N(λ) ≤ 10e^(−(5.8−R)E). But N(λ) ≥ e^(−g(λ)E) ≥ e^(−(5.79−R)E), a contradiction. For L = 1 the difference at λ itself is balanced. ∎ With this and with R = R(|λ|) the number 5.79 could be lowered to about 5.27 and the exponent to about 2.41 (numerical, `remark_8_1.py`); with one R and this change to about 2.50. This would be a new version, not a fix.
2. Section 1.2, polynomially many traces for q ≤ n^(−κ): for κ > 1/3 this was known before, in refereed work of Chen, De, Lee, Servedio and Sinha on the low deletion rate regime (ITCS 2021); I know this only from the introductions of [UB1], [UB2], [QLB].
3. Section 5.5: a pointer to [UB2, (3.29)] at (5.11).
