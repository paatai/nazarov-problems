# Referee report, Paper Auditor 1: `paper/five-conditions/main.tex` and `main.pdf`

Paper: *The five conditions of Nazarov, Treil and Volberg for two-weight Haar multipliers are not independent* (15 pages).

This audit is independent. No other paper audit was read. Inputs were:

- `targets/ROLES.md`;
- `main.tex` (745 lines), `main.pdf`, `code/`, `STATUS.md`;
- the verification records `targets/five-conditions/AUDIT.md`;
- the arXiv source of NTV (`data/src/P011/main.tex`, arXiv:math/9711209);
- the full text of the journal paper (J. Amer. Math. Soc. 12 (1999), 909–928).

All scratch work, scripts and builds are in `/tmp/paper_auditor1_fc/`. No git write command was run, and no file other than this one was written in the repository.

---

## 1. Summary

The paper answers the independence question of Nazarov–Treil–Volberg (NTV) for the five conditions characterising uniformly bounded two-weight Haar multipliers. The five conditions are the joint \(A_2\) condition (1.1), the Carleson-type conditions (1.2) and (1.3), and the testing conditions (T1) and (T2) for the positive operator \(T_0\).

The paper's results:

- **Theorem A** shows that (1.1) and (T1) imply (1.2), with constant \(\tfrac{16}{3}Q+3T\), and symmetrically for (1.3). The proof is a three-variable Bellman function whose one-step inequality is an exact identity with a nonnegative remainder. A strict-reading version is also proved.
- **Corollary B** shows that the multipliers are uniformly bounded if and only if (1.1), (T1) and (T2) hold.
- **Theorem C** shows, by explicit glued block examples, that (1.1), (T1) and (T2) are independent. In particular (1.1) does not follow from the other four conditions (the dyadic logarithm, with sharp constants \(12\) and \(96\ln2-48\)).
- **§5** classifies the 32 candidate fail-sets: 13 realised, 7 excluded, 12 undecided.
- **§7** gives exact reductions of the remaining open problem and necessary conditions for a counterexample.

**Mathematics.** I checked every statement and proof by hand, and the algebra also with my own independent exact code. I found no mathematical error in any theorem, proposition, lemma, corollary, example or remark. All constants are correct. The examples I was asked to verify exactly (Remark 3.4 and Remark 7.6(i)) are correct, and so are all other examples.

**Problems found.**

1. The bibliography and citations conflate two different documents. Every pinpoint citation is to the 1997 arXiv preprint (36 pp.), but the single bibliography entry is the 1999 journal paper (20 pp.). The journal has different numbering and no §10, and it states the question in different words.
2. One false side statement appears twice: integer translations do not preserve \(\mathcal D\).
3. A prior partial result on the same independence question is not cited: Vasyunin–Volberg, citing Nazarov–Volberg, note that (1.1) and (1.2) together are not sufficient. In the same area, NTV's unproved statement that (1.1)–(1.3) are not sufficient should be labelled as unproved.
4. There is one notation clash.

All of these are easy to fix. Novelty: I found no prior proof of Theorem A, Corollary B or Theorem C.

## 2. FINAL VERDICT

**PASS WITH MINOR REVISIONS.**

The mathematics is correct and complete, and the build, metadata and writing rule are clean. The required changes R1–R4 concern citations, attribution and wording only. None of them affects a result.

---

## 3. Required changes

### R1. Separate the arXiv preprint from the journal paper, and re-point all pinpoint citations

**Facts.**

- **The quotation is in the preprint only.** The quotation in §1.1 is verbatim from arXiv:math/9711209: §10 "Concluding remarks", item 2, PDF page 35 (lines 2445–2448 of `data/src/P011/main.tex`).
- **The journal is a different document.** Its sections are: an unnumbered Introduction; §1, the weighted Carleson embedding theorem; §2, the dyadic Sawyer theorem for positive kernels, with the relaxed conditions in §2.1; §3, the square function; §4, Haar multipliers, with conditions (1), (2\(_w\)), (2\(_v\)); and unnumbered "Concluding remarks". Its theorems and lemmas are unnumbered.
- **The cited numbering is the preprint's.** None of the pinpoints used in the paper exists in the journal with that numbering: Section 1 with labels (1.1)–(1.3), Theorems 0.2 and 0.3, Section 7 with (7.1)–(7.3), the Remark after Theorem 5.1, Lemma 3.3, Theorems 3.1 and 3.2, and Section 10 item 2. The A∞ results (preprint Theorems 3.1 and 3.2) are not in the journal at all; the journal refers to its preprint for them.
- **The journal restates the question.** Its concluding remarks read: "Thus we have a list of five conditions in terms of v, w necessary and sufficient for the two-weight boundedness of Haar multipliers. We do not know whether these five conditions are independent. We strongly believe they are." There the five conditions are (1), (2\(_w\)), (2\(_v\)) and the two Sawyer conditions "listed in Section 2". In §2 these are stated with the full test functions, \(\int_I|T_0(w\chi_I)|^2v\le C\int_Iw\) and its dual. The paper's (T1) and (T2) are the "relaxed" forms (journal §2.1, and preprint Theorem 0.3).
- **The two titles differ.** The arXiv title is "Bellman functions and two weight inequalities for Haar multipliers", without "The". The journal cites the preprint as "[NTV1] … MSRI Preprint 1997-103, p. 1–31".

The paper's §1.1 already says "page 35 of the arXiv version". So the authors knew which version they were quoting, but the bibliography and all other pinpoints still point to the journal.

**Required edits.**

(a) Replace the bibliography entry `[NTV99]` with two entries:

```latex
\bibitem[NTV97]{NTV97}
F.~Nazarov, S.~Treil, and A.~Volberg, \emph{Bellman functions and two weight inequalities for Haar multipliers}, preprint, 1997, arXiv:math/9711209.

\bibitem[NTV99]{NTV99}
F.~Nazarov, S.~Treil, and A.~Volberg, \emph{The Bellman functions and two-weight inequalities for Haar multipliers}, J. Amer. Math. Soc. \textbf{12} (1999), no.~4, 909--928.
```

(b) Change `NTV99` to `NTV97` in every pinpoint citation:

- line 72: Section 1, and Theorem 0.3;
- line 74: Theorem 0.2;
- line 78: Theorem 0.3;
- line 82: Section 1;
- line 86: Section 1;
- line 122: Section 7;
- line 126: (7.1)–(7.3), and the Remark after Theorem 5.1;
- line 132: Lemma 3.3;
- line 156: Section 7;
- line 195: the title of Remark 2.2;
- line 196: (7.2);
- line 200: (7.1), (7.3), and the Remark after Theorem 5.1;
- line 204: Section 1, Theorem 0.3, and Theorem 0.2;
- line 328: Theorems 0.2 and 0.3, and Theorem 0.3 twice;
- line 501: Theorems 3.1 and 3.2;
- line 503: Section 1;
- line 681: Lemma 3.3.

In line 55 write "Nazarov, Treil and Volberg~\cite{NTV97,NTV99} characterized"; in line 59 write "Following~\cite{NTV97}".

(c) Line 82: replace "In the concluding remarks of~\cite{NTV99} (Section~10, item~2; page~35 of the arXiv version) the authors write:" with:

> In the concluding remarks of~\cite{NTV97} (Section~10, item~2, p.~35) the authors write:

(d) Line 86: replace the first two sentences ("Section~1 of … boundedness of~$T_0$.") with:

> Section~1 of~\cite{NTV97} displays \eqref{c11}--\eqref{c13}. The journal version repeats the question in its concluding remarks and makes the list explicit: ``Thus we have a list of five conditions in terms of $v$, $w$ necessary and sufficient for the two-weight boundedness of Haar multipliers. We do not know whether these five conditions are independent. We strongly believe they are''~\cite{NTV99}. There the five conditions are \eqref{c11}--\eqref{c13} (conditions (1), (2$_w$), (2$_v$) of~\cite[Section~4]{NTV99}) and the two Sawyer conditions for~$T_0$ of~\cite[Section~2]{NTV99}. So ``the 5 conditions'' are \eqref{c11}, \eqref{c12}, \eqref{c13}, \eqref{t1}, \eqref{t2}: the conditions of the two theorems above, where the last two characterize the boundedness of~$T_0$. In~\cite[Section~2]{NTV99} the testing conditions are stated with the full test functions, $\int_J|T_0(w\chi_J)|^2v\le Cw(J)$ and its dual; \eqref{t1} and \eqref{t2} are the relaxed forms of~\cite[Section~2.1]{NTV99} and~\cite[Theorem~0.3]{NTV97}. Theorem~\ref{thm:A} applies to both forms (Remark~\ref{rem:readings}(ii)); Theorem~\ref{thm:C} is proved for \eqref{t1} and \eqref{t2}.

Add the journal page of the concluding remarks, taken from the journal PDF, if a page reference is wanted.

(e) Optionally, in the proof of Corollary B (line 328), add "(see also~\cite[Sections~2 and~4]{NTV99})" after the preprint citation.

### R2. Integer translations do not preserve \(\mathcal D\) (Remark 2.3(iv) and the proof of Lemma 4.2)

Translation by \(1\) maps \([0,2)\in\mathcal D\) to \([1,3)\notin\mathcal D\). So "the maps \(t\mapsto2^jt+k\) (\(j,k\in\mathbb Z\)), which preserve \(\mathcal D\)" (line 210) and "Integer translations preserve \(\mathcal D\)" (line 341) are false. Only the dilations, and the integer translations restricted to dyadic intervals of length at most \(1\), behave as claimed.

Nothing else is affected. The gluing lemma only uses \(J\subseteq[j,j+1)\), and Remark 5.3(iii) only uses the affine map of \(J\) onto \([0,1)\).

- **Line 210.** Replace "Under the maps $t\mapsto2^jt+k$ ($j,k\in\Z$), which preserve $\D$, the normalized quantities … are transported unchanged." with:

> Let $\varphi(t)=2^jt+k$ ($j,k\in\Z$) and let $J\in\D$ with $\varphi(J)\in\D$ (for example $|\varphi(J)|\le1$). Then $\varphi$ maps $\D(J)$ onto $\D(\varphi(J))$, and the normalized quantities $s_J$, $P_J/b_J$, $P^*_J/a_J$, $M_J/b_J$, $N_J/a_J$ (and their strict versions) of $(v,w)$ at $J$ equal those of $(v\circ\varphi^{-1},w\circ\varphi^{-1})$ at $\varphi(J)$. (Dilations $t\mapsto2^jt$ preserve $\D$; integer translations preserve only the dyadic intervals of length at most~$1$.)

- **Line 341.** Replace "Integer translations preserve $\D$. So for a dyadic $J\subseteq[j,j+1)$" with:

> The translation $t\mapsto t-j$ maps the dyadic intervals contained in $[j,j+1)$ onto those contained in $[0,1)$, preserving inclusion. So for a dyadic $J\subseteq[j,j+1)$

### R3. Attribute the prior partial results, and mark NTV's insufficiency statement as unproved

**Vasyunin–Volberg remark.** Vasyunin and Volberg, in their §0 (St. Petersburg Math. J. 18 (2007), 201–222, the paper already cited as [VV]), write that (1) alone is not sufficient "see [N]". They add: "We also note that (1) and (2\(_u\)) together are not sufficient, as another Bellman function (actually, its tending to infinity) shows; see [NV]". In their notation \(u\) is the paper's \(w\), so (2\(_u\)) is (1.2).

This is a prior partial result on exactly the independence question. It is implied by the fail-set \(\{1.3,\mathrm T_2\}\) of Theorem C, but the paper does not mention it, and it should.

**NTV's insufficiency statement.** NTV's preprint §1 states that (1.1)–(1.3) are not in general sufficient ("In general this is not the case"). I searched the whole preprint and the journal: neither gives a proof or an example, and the journal does not repeat the claim. By Corollary B, such an example would realise one of \(\{\mathrm T_1\}\), \(\{\mathrm T_2\}\), \(\{\mathrm T_1,\mathrm T_2\}\). Those are exactly the sets the paper lists as undecided. A reader of Remark 5.3(ii) as written may think the table contradicts NTV.

**Required edits.**

- **Line 132.** After "Vasyunin and Volberg~\cite{VV} found the exact Bellman function of this estimate." insert:

> They also note~\cite[\S0]{VV} that \eqref{c11} alone does not suffice for the uniform boundedness of the multipliers~\cite{N}, and that \eqref{c11} and \eqref{c12} together do not suffice either~\cite{NV}; the latter also follows from the fail-set $\{1.3,\Ttwo\}$ of Theorem~\ref{thm:C}.

- **Bibliography.** Add:

```latex
\bibitem[NV]{NV}
F.~Nazarov and A.~Volberg, \emph{The Bellman function, the two-weight Hilbert transform, and embeddings of the model spaces $K_\theta$}, J. Anal. Math. \textbf{87} (2002), 385--414.
```

- **Remark 5.3(ii) (line 503).** Replace it with:

> (ii) Section~1 of~\cite{NTV97} states, without proof, that in general \eqref{c11}--\eqref{c13} are not sufficient for the uniform boundedness of the multipliers. By Corollary~\ref{cor:B}, an example showing this must have one of $\{\Tone\}$, $\{\Ttwo\}$, $\{\Tone,\Ttwo\}$ as its fail-set. We do not know such an example; these three sets are undecided in Table~\ref{tab:fail}.

- **Check [NV] before resubmitting.** I could not access its full text (publisher paywall; it has no arXiv version). The authors must confirm that it contains no pair satisfying (1.1)–(1.3) with \(T_0\) unbounded. Such a pair would decide one of \(\{\mathrm T_1\}\), \(\{\mathrm T_2\}\), \(\{\mathrm T_1,\mathrm T_2\}\). Vasyunin–Volberg's wording suggests that [NV] concerns (1.1)+(1.2) only.

### R4. Notation clash \(T'\) (Corollary 3.3)

\(T'\) is the constant of (T2) throughout: line 158, Theorem A, and §7. Corollary 3.3 (line 300) reuses \(T'\) for the strict (T1) constant and then says "the same holds with \((v,w)\) swapped". Replace:

> In particular, \eqref{c11} with constant $Q$ and the strict reading of \eqref{t1} with constant $T^{\sm}$ imply \eqref{c12}, in either reading, with constant $\frac{160}3Q+24\sqrt{QT^{\sm}}+3T^{\sm}$. The same holds with $(v,w)$ swapped.

---

## 4. Optional suggestions

- **O1. Remark 3.4 can be sharpened.** The factor \(1-2^{-n}\) is not needed. For the remark's own pair, at \(J=[0,2^j)\) one has exactly
  \[P_J/b_J=4(2^n-2^{-j})\,2^{-j}/(\varepsilon+2^{-j}).\]
  I verified this exactly by brute force for \(n=2,3\), \(j\le7\). So \(C_{1.2}\ge 4\cdot2^n(1-o(1))\) as \(j\to\infty\) and \(\varepsilon2^j\to0\). At \(c=\tfrac19\) the ratio tends to \(27/34\) for every fixed \(n\ge2\); for example it is already \(0.7879\) at \(n=2\), \(j=7\), \(\varepsilon=2^{-14}\). It stays below \(27/34\), consistent with "never exceeded \(0.794\)". The same applies at \(c=0\), where the coefficient bound \(\alpha\ge4\) is attained without the factor \(1-2^{-n}\). In §6 ("Extremal family"), say that the reported ratio is the supremum over dyadic \(J\subseteq[0,1)\), since that tree lives on \([0,1)\).
- **O2. The journal's \(A_\infty\) remark is contradicted by the paper's own examples.** The journal's concluding remarks claim that "if either weight w or weight v satisfy the A∞ condition, then only (1) is enough for two-weight boundedness". This overstates the preprint: preprint Theorem 3.1 assumes (1.2) and (1.3), and Theorem 3.2 concludes "(1.1)–(1.3)".
  - The glued spine pairs \(S_{L,1/L}\) of Example 4.5 contradict the journal's statement. In each block \(v\) is comparable, within a factor at most \(3/2\), to the power weight \(t^{\log_2(2-\eta)}\). It is therefore uniformly dyadic doubling and dyadic \(A_\infty\), and satisfies the summation condition of [FKP, B] with a uniform constant. Meanwhile (1.1) holds and (1.2) fails.
  - A short remark, with that \(A_\infty\) verification written out, would be a useful correction of the literature.
- **O3. Theorem C under the journal's full testing conditions.** In my own rough computation, which is not in the paper, the ancestor tail of \(T_0(W\chi_{J_n})\) on \(J_n\) for the dyadic logarithm is \(O(1/n)\), and the global tail is \(O(n^{-2})\) relative to \(W(J_n)\). For the spine blocks the tail is bounded by a constant multiple of \(v(J_n)\). So the full local and global forms seem to hold wherever (T1) or (T2) holds, and Theorem C would hold verbatim for the journal's list. If the authors want that statement, add a short verification. Otherwise R1(d) suffices.
- **O4. Specify which \(A_\infty\) is meant in Remark 5.3(i).** Say "dyadic \(A_\infty\), or more generally the summation condition of [FKP, B] used in the proof of [NTV97, Theorem 3.1]".
- **O5. Say how the formulas differ from NTV's in Remark 2.2.** "These are exact forms of [NTV97, (7.1), (7.3)]": NTV's (7.1) has \(K_J\) where the exact formula has \(K_J+m_J\). Saying so makes the comparison transparent.
- **O6. Cite [VV] for the bound used after Proposition 7.7.** The line after Proposition 7.7 uses \(K_I\le C(Q)\sqrt{s_I}\) from [NTV97, Lemma 3.3] with \(\alpha=1\). Since [VV] gives a complete proof through the exact Bellman function, write "[VV] (see also [NTV97, Lemma 3.3] with \(\alpha=1\))". This is only a side remark, so it is optional.
- **O7. Make the spelling consistent.** "realise", "realised" and "normalised" appear next to "normalized", "characterized" and "characterize"; use one convention.
- **O8. Mention the journal's original form in Remark 2.3(ii).** Remark 2.3(ii) is the bridge to the journal's full-form conditions, so it could say that this is the form in [NTV99, Section 2].

---

## 5. Verification record

### 5.1 Mathematics, item by item

- **Normalised forms (§1.1, §2).** With \(x_I=\Delta_Iv/(2a_I)\) and \(y_I=\Delta_Iw/(2b_I)\), one has \(\alpha_I=4|x_Iy_I||I|\), \(f_I=4|xy|b_I\) and \(g_I=4|xy|a_I\).
  - \(P_J,P^*_J,M_J,N_J\) agree with preprint (1.2), (1.3) and Theorem 0.3.
  - In preprint Theorem 0.2, item 2 is the paper's (1.3) and item 3 is (1.2); the order differs but the content is the same.
  - In the preprint, §1 and Theorem 0.3 write \(I\subset J\) and Theorem 0.2 writes \(I\subseteq J\), as Remark 2.3(i) says.
  - The two readings are equivalent under (1.1): \(P_J\le P^{\subsetneq}_J+4Qb_J\), and for (T1) by Corollary 3.3.
- **Lemma 2.1.**
  - (a): \(K_I=m_I+4|x_Iy_I|s_I\).
  - (b): \(M_J=b_J\ell_J+\tfrac12(M_{J_-}+M_{J_+})\), with \(f^2a+f(K_-+K_+)=b\ell\).
  - (c): \(K_J^2\le a_JM_J\) and \(m_J^2\le a_JM^{\subsetneq}_J\) (Cauchy–Schwarz), and the mirror forms.
  - The attributions in Remark 2.2 are correct: (7.2) is exact; NTV's (7.1) has \(K\) in place of \(K+m\) (see O5); and (5.7) is the Remark after preprint Theorem 5.1.
- **Remark 2.3.** (i)–(iii) are correct. In (iv) the scaling statement is correct and the translation statement is false (R2).
- **Lemma 3.1.** The identity \(\tfrac12(B_-+B_+)-B=\tfrac3{16}(\Delta w)^2a-\tfrac5{16}b\ell+b\rho\) with \(\rho\ge0\) holds for both signs of \(xy\), and each of its three parts was checked symbolically. Also \(B=b\bigl(\tfrac34s+(K-s)^2/(4s)\bigr)\ge0\).
- **Theorem 3.2 and Theorem A.** I re-derived the bound by telescoping over \(\mathcal D_{<k}(J)\), using:
  - \(B_I\le b_I(Q+T/4)\), which follows from \(K\le\sqrt{Ts}\) and \((K-s)^2\le\max(Ts,s^2)\);
  - \(\sum|I|b_I\ell_I\le|J|M_J\le|J|Tb_J\);
  - \(-B_J\le-\tfrac34b_Js_J\).

  This gives \(\tfrac3{16}P_J\le b_J(Q+\tfrac9{16}T-\tfrac34s_J)\), that is, \(P_J\le(\tfrac{16}3Q_J+3T_J-4s_J)b_J\). The constant \(\tfrac{16}3Q+3T\) is correct, and so is the mirror statement.
- **Corollary 3.3.** \(\ell_I\le16Q_J+8\sqrt{Q_JT^{\subsetneq}_J}\), so \(T_J\le(\sqrt{T^{\subsetneq}_J}+4\sqrt{Q_J})^2\), and the constant \(\tfrac{160}3Q+24\sqrt{QT^{\subsetneq}}+3T^{\subsetneq}\) is correct.
- **Corollary B.** Correct, including the paragraph on the strict reading of Theorem 0.3. The sentence "testing \(T_0\) on \(w\chi_J\) gives (T1) with constant \(\|T_0\|^2\)" is correct, because \(T_0(w\chi_J)\ge F_J\) on \(J\).
- **Lemma 4.2 (gluing) and Definition 4.3.** Correct; the only slip is the translation sentence (R2). I checked the \(|J|\ge2\) averaging formulas, the fact that \(J\) itself does not contribute (so the strict and non-strict values coincide there), and closure under unions.
- **Example 4.4 (dyadic logarithm).** Here \(\langle W\rangle_{J_k}=k+2\), \(\Delta_{J_k}W=2\) and \(\alpha_{J_k}=4|J_k|/(k+2)^2\).
  - (1.1) is unbounded.
  - The best constants are \(12\) for (1.2) and (1.3) and \(96\ln2-48\approx18.542\) for (T1) and (T2).
  - The strict values are \(8\) and \(48\ln2-24\approx9.271\), the latter attained at \([0,2)\).
  - The value of (1.2) at \([0,4)\) tends to \(3\).
  - The three series identities were checked symbolically: \(96\sum_{j\ge2}2^{-j}/j=96\ln2-48\), \(12\sum_{i\ge0}2^{-i}/(i+3)=96\ln2-60\), and \(\sum_{i\ge0}4(n+2+i)2^{-i}=8n+24\).
- **Example 4.5 (spine blocks) and Remark 4.6.** Formulas (i)–(v) and \(C_{\mathrm T_1}\ge\tfrac13(C_{1.2}-\tfrac43)\) were verified exactly by brute force from the definitions, for \(L\in\{2,3,4,6,8\}\) and \(\eta\in\{\tfrac12,\tfrac13,\tfrac1L\}\). The lower bounds for \(\eta=1/L\) are correct.
- **Theorem C.** The eight sets come from the background pair, the logarithm, the spines, the swapped spines and their unions. The truth patterns of (1.1), (T1), (T2) are all eight elements of \(\{\text{true},\text{false}\}^3\), in both readings.
- **Proposition 5.1 and Table 1.**
  - (a): seven sets are excluded, because each of the pairs (1.2, T1) and (1.3, T2) has 3 allowed states, which leaves 9 of 16.
  - The left column has 4 realised, 7 excluded and 5 undecided sets; the right column has 9 realised (4 from Theorem C and 5 from Proposition 7.2) and 7 undecided. In total 13 are realised, 7 excluded and 12 undecided.
- **Problem 5.2.** The reduction to "(1.1), (1.2), (T2) ⇒ (T1)" via Theorem A is correct.
- **Remark 5.3.**
  - (i) matches preprint Theorem 3.1, whose hypotheses are (1.2), (1.3) and \(v\) or \(w\) in \(A_\infty\), and preprint Theorem 3.2 (mutual \(A_\infty\), doubling, \(T_0\) bounded iff (1.1)). The deduction is correct.
  - (ii) is accurate as a description, but see R3.
  - (iii) is correct. All five undecided left-column sets and the five listed \(\{1.1\}\cup F'\) follow by unions, and the normalisation caveat (division by \(s_J\)) is right.
- **Example 7.1 (block E1).** \(\int w_1=1\), \(\int_0^hw_1^2=\tfrac98\sqrt h\), \(\sum(\Delta_Iw_1)^2|I|=\tfrac12\sqrt h\), \(P_J/b_J=\tfrac12h^{-1/4}\), and the strict bound is correct. E1 realises \(\{1.1,1.2\}\). **Proposition 7.2** is correct.
- **§7.2** (walks, (7.1)–(7.2), Lemma 7.3, Lemma 7.4, Proposition 7.5): the identities were checked symbolically, including the conditional-variance identity. The quadratic inequality \(A^2-4VT'A-2VT'^2\le0\) gives \(A\le(4V+\sqrt{2V})T'\).
- **Remark 7.6 (`rem:V`).**
  - (i) was verified exactly for \(\varepsilon\in\{\tfrac12,\tfrac1{10},\tfrac1{100},\tfrac1{1000}\}\): \(a_J=b_J=b_K=1\), \(a_K=\varepsilon\), \(x_J=\varepsilon-1\), \(y_J=0\), \(x_K=y_K=\tfrac12\). Also \(V=(1-\varepsilon)^2\); the supremum is attained at \(J\), and at \([0,2^k)\) the value is \((1-\varepsilon)^2/2^k\). The best strict (T1) constant is \(\varepsilon/2\) and the best strict (T2) constant is \(\varepsilon^2/2\), so the ratio is \(1/\varepsilon\).
  - The \(\subseteq\) reading of the same pair is consistent with Proposition 7.5.
  - (ii): \(\mathbb E_w[u\mid I]=u_I\), the jumps, and the conditional variance \((x-y)^2/(1-y^2)\) are correct.
- **Proposition 7.7 and Corollary 7.8.** Correct: \(8|xy|K-\ell=16x^2y^2s\); (i)–(iii) by Cauchy–Schwarz; \(T'>0\); \(p=0\) forces \(\tau_1=0\); \(\sqrt{2V}\le\tfrac12+V\). The remark after Proposition 7.7 is correct.
- **Remark 7.9 (`rem:N3prime`).** Correct. An N′-sequence realises \(\{\mathrm T_1\}\) or \(\{1.1,\mathrm T_1\}\). All seven displayed unions are right, and these are exactly the 7 undecided sets in the right column. "\(\{\mathrm T_1\}\) realised ⇒ all 12" is correct.

### 5.2 Special-care items

- **Remark 3.4 (On the constant).** Correct.
  - Verified exactly for \(n=2,\dots,5\), \(c\in\{0,\tfrac19,\tfrac14\}\) and \(\varepsilon\in\{1,\tfrac1{10},\tfrac1{1000}\}\), on \([0,8)\) with all dyadic \(J\) included: \(P_{J_0}/b_{J_0}=4(2^n-1)/(1+\varepsilon)\), \(Q=(1-c)(2^n+\varepsilon)\) and \(T=8c^2 2^n/(1+2^{1-n}\varepsilon)\) are the exact best constants.
  - The minimiser of \(\tfrac{16}3(1-c)+24c^2\) is \(c=\tfrac19\), with value \(\tfrac{136}{27}\), so \(4/\tfrac{136}{27}=\tfrac{27}{34}\).
  - Hence \(\kappa<27/34\) is impossible and \(\alpha\ge4\). The hypotheses \(c\le\tfrac14\), \(n\ge2\) and \(\varepsilon\le1\) are what make \(Q\) attained at \(J_n\). See O1 for a sharper version.
- **Remark 7.6(i) (`rem:V`).** Verified exactly (see 5.1 above).
- **Remark 7.9 (`rem:N3prime`).** Correct (see 5.1 above).
- **Remark 5.3 (`rem:N3`).** Correct (see 5.1 above), with the wording change in R3.

### 5.3 Independent computations (all exact rational arithmetic unless stated; at most 2 cores)

| Script (in `/tmp/paper_auditor1_fc/`) | What it checks | Result |
|---|---|---|
| `sym_audit.py` | 25 symbolic identities (Lemma 3.1 and its parts for both signs; the form of \(B\); arithmetic of Theorem 3.2 and Corollary 3.3; Lemma 2.1(b); (7.1); Lemma 7.3 for \(w\) and \(v\); \(8\|xy\|K-\ell\); the variance identity of Proposition 7.5; the four \(u\)-martingale identities), the Remark 3.4 minimisation, the Example 4.4 series, and the E1 integrals | all pass |
| `brute.py` | evaluates the left sides of all five conditions, and the strict versions, directly from the definitions (functions \(F_J\) built on leaves, no recursions) | reference implementation |
| `check_examples_audit.py` | Remark 3.4, Remark 7.6(i), Example 4.5 | all exact formulas hold |
| `rem34_tail.py` | Remark 3.4 at \(J=[0,2^j)\) | closed form exact; ratio \(\to27/34\) at fixed \(n\) (O1) |
| `random_audit.py 7 120` / `random_audit.py 11 600` | at every node: Lemma 2.1(c), Theorem 3.2 and its mirror, Corollary 3.3 (both inequalities), \(P\le P^{\subsetneq}+4Q_Jb_J\), the local form of Proposition 7.5, Proposition 7.7(i)–(iii) with \(T'_J\), and both bounds of Corollary 7.8 | 100,723 and 519,201 checks, 0 failures; largest \(C_{1.2}/(\tfrac{16}3Q+3T)\) = 0.3175 and 0.4260 |
| `hillclimb.py 5 5 1500` | adversarial search on \(C_{1.2}/(\tfrac{16}3Q+3T)\) at depth 5, with exact re-evaluation | best 0.76142 < 27/34 < 1 |

### 5.4 The paper's own scripts

I ran all four scripts in `code/` from a copy in `/tmp`: `check_identities` (4 s), `check_examples` (4 s), `check_pending` (6 s) and `check_theorem1` (36 s). Each output is byte-identical to the shipped `.txt` file.

The counts quoted in §6 and §7.3 match the outputs:

- identities: 33 (§6) + 13 (§7.3) = 46;
- §6: 4446 trees, of which 3300 were compared by brute force; 513,102 identities and 3,471,030 inequalities checked; largest ratio 0.74677 (spikes); extremal family 0.744485, 0.781710, 0.791016, 0.793342;
- §7.3: 1608 trees and 682,800 checks.

### 5.5 Citations and bibliography

- **Quotation.** Verbatim, including "does not imply neither". The location is preprint §10, item 2, p. 35, and nowhere in the journal (R1). The task description's "J. Amer. Math. Soc. 12 (1999), §10 item 2" repeats the same conflation: the journal has no §10.
- **Attributions to the preprint** (checked against `data/src/P011/main.tex`):
  - (1.1)–(1.3) are displayed in §1, which also says that \(A_2\) gives (1.2) and (1.3) in the one-weight case "(nontrivially, see e.g. [FKP] or [B])", that "neither (1.2) nor (1.3) follows from (1.1). This is shown in [N]", and that (1.1)–(1.3) are not the full list "in general" (see R3).
  - Theorem 0.2 has four assertions, with \(T_0\) bounded as the fourth; Theorem 0.3 gives the truncated testing conditions.
  - Theorem 3.1 and Theorem 3.2 are as stated in Remark 5.3(i).
  - The Remark after Theorem 5.1 ((5.7), "the conclusion of Lemma 3.3 for the case α = 1") is as cited.
  - §7 contains (7.1)–(7.3).
  - All are correct as cited, once the citations point to the preprint.
- **Vasyunin–Volberg attribution.** [VV] treats exactly the estimate \(K_I\le C\sqrt{s_I}\) under (1.1): Volberg's lecture notes, §6.2, state it as "A two-weight inequality", and [VV, §0] says "(1) alone is sufficient for the 'bilinear test of Sawyer'". So the attribution "[NTV, Lemma 3.3] with \(\alpha=1\); exact Bellman function in [VV]" is correct.
- **Bibliographic data** (checked against DOI metadata, arXiv records, the SPbU research portal and the author's CV):
  - [B] Michigan Math. J. 40 (1993), no. 1, 153–170. ✓
  - [FKP] Ann. of Math. (2) 134 (1991), no. 1, 65–124. ✓
  - [LSU] arXiv:0911.3437 (2009). ✓
  - [N] Nazarov's 1996 preprint; matches the journal's own reference ("Preprint, 1996, 1–5"). ✓
  - [NTV08] Math. Res. Lett. 15 (2008), no. 3, 583–597; arXiv:math/0702758. ✓
  - [S1] Studia Math. 75 (1982), no. 1, 1–11. ✓
  - [S2] Trans. Amer. Math. Soc. 308 (1988), no. 2, 533–545. ✓
  - [Tr] Abel Symp. 9 (2015), 185–195; arXiv:1201.1455. ✓
  - [VV] Algebra i Analiz 18 (2006), no. 2, 24–56; St. Petersburg Math. J. 18 (2007), no. 2, 201–222. ✓ (One database lists the last page as 223; the SPbU portal and the author's CV give 222.)
  - [Vu] J. Fourier Anal. Appl. 22 (2016), no. 5, 1059–1075; arXiv:1412.2127. ✓
  - [NTV99] is correct as journal data but conflated with the preprint (R1).

### 5.6 Novelty

**Searches.**

- 172 works citing the journal paper, from an open citation index, screened by title and abstract, with the relevant ones read.
- arXiv searches on two-weight Haar multipliers and martingale transforms.
- General web searches with several phrasings (independence, redundancy, "not sufficient", joint \(A_2\) with Carleson conditions, positive dyadic operators).
- Full texts read or grepped:
  - Thiele–Treil–Volberg, arXiv:1411.5345 (2015);
  - Nazarov–Treil–Volberg, MRL 2008;
  - Beznosova–Chung–Moraes–Pereyra, "On two weight estimates for dyadic operators" (2016/17);
  - Chung–Moraes and coauthors on t-Haar multipliers (2023/2025);
  - Volberg's 2011 Bellman-function lecture notes (arXiv:1106.3899);
  - Vasyunin–Volberg 2007 (§0);
  - the Vasyunin–Volberg monograph (2020), table of contents and abstract only;
  - works by Scurry, Bañuelos–Osękowski and Bugała.

**What the literature contains.**

- The surveys restate NTV's four-assertion theorem. Beznosova–Chung–Moraes–Pereyra, Corollary 3.9, rewrite it as "\(S^d\) bounded in both directions and \(T_0\) bounded", which keeps the Carleson conditions.
- Their Theorem 5.4 and Corollary 5.5, and their \(RH_1\) conditions, are sufficient conditions of a different kind.
- The only prior partial results on independence are: [N] ((1.1) does not imply (1.2) or (1.3)), already cited; and [VV, §0] citing [NV] ((1.1)+(1.2) not sufficient), to be added (R3).

**Assessment.** I found no prior statement or proof of Theorem A, of Corollary B (removing both Carleson conditions from the characterisation), or of Theorem C. The paper's "As far as we can tell … new" is justified.

### 5.7 Presentation, build, metadata and writing rule

- **Compilation.** `main.tex` compiled in `/tmp` (three passes) gives a clean log: no warnings, no overfull or underfull boxes, no undefined references. It produces 15 pages and 408,390 bytes, the same size as the shipped `main.pdf`, which is up to date with `main.tex`.
- **PDF metadata.** Title: the paper title. Author: "Curated by Paata Ivanisvili". Creator, Producer, Subject and Keywords are empty.
- **Author line.** Exactly "Curated by Paata Ivanisvili", with no affiliation or e-mail, both in `\author` and in the running heads.
- **Writing rule.** I searched the whole `paper/five-conditions/` directory (`main.tex`, `STATUS.md`, `code/`, and the PDF text) with a list of company, product and AI-lab names. The only match is the single permitted acknowledgment sentence prescribed by `targets/ROLES.md`, at the end of the paper. There are no third-party sources in the directory.
- **Exposition.** Clear and economical.
  - The two readings (\(\subseteq\) and \(\subsetneq\)) are handled carefully throughout.
  - The examples state which reading is verified: conditions that hold are checked in the \(\subseteq\) reading, and conditions that fail are shown to fail in the \(\subsetneq\) reading.
  - §6 and §7.3 are clearly labelled as evidence only.
  - Remaining presentation points are R2, R4, O1 and O7.

---

## Re-review

**Scope.** I re-audited the revised `main.tex` (758 lines) and `main.pdf` (15 pages), together with `REVISIONS.md` and `code/`. I compared the revised source with the version I audited by a word diff and read all 247 changed hunks. Besides R1–R4, the substantive changes are:

- the sharpened Remark 3.4 and the new numbers in §6;
- new sentences in §1.1, §1.3, and Remarks 2.2, 2.3(ii), 5.3(i) and 7.6(i);
- the citation after Proposition 7.7;
- the bibliography entries [CHMPW], [NTV97] and [NV];
- "-ize" spelling throughout.

### Final verdict: PASS

All four required changes are implemented correctly, and I found no new mathematical or citation error. I checked the sharpened Remark 3.4 by hand and in exact arithmetic, and it is correct. The build, metadata and writing rule are clean, and the shipped scripts reproduce their outputs. Three optional wording touch-ups are listed at the end; none of them is needed for acceptance.

### Status of R1–R4

**R1 (preprint versus journal): resolved.**

- **Bibliography.** There are now separate entries: [NTV97] (arXiv:math/9711209, with the title without "The") and [NTV99] (J. Amer. Math. Soc. 12 (1999), no. 4, 909–928).
- **Preprint locators.** All 22 bracketed locators attached to [NTV97] exist in the preprint with that numbering: Section 1, Theorems 0.2 and 0.3, Theorems 3.1 and 3.2, Lemma 3.3, equation (3.1), and Section 7 with (7.1)–(7.3). So do the two locators given in the text: Section 10, item 2, p. 35, and the Remark after Theorem 5.1.
- **Journal locators.** The eight locators attached to [NTV99] are all journal-specific. I checked each one against the published PDF (20 pages, pp. 909–928, from an archived copy of the publisher's file):
  - §2 states the dyadic Sawyer theorem in the local form and recalls the original whole-line form (p. 914).
  - §2.1 contains the relaxed conditions (p. 915).
  - §4 starts on p. 923, and conditions (1), (2\(_w\)), (2\(_v\)) are displayed on p. 924.
  - §4.3 defines \(\widetilde T_0f=\sum_Ja_JA^{(w)}_JA^{(v)}_J\langle f\rangle_J\chi_J\) with \(A^{(w)}_J=\Delta_Jw/\langle w\rangle_J\) (p. 926). The journal's \(\Delta_J\) is half of the paper's. So for \(a_J=1\) the coefficient is \(\pm x_Jy_J\), which is \(\pm\frac14\alpha_J/|J|\). "Corresponds to \(T_0\)" is therefore accurate, and the journal's §5 itself calls \(\widetilde T_0\) an operator "with positive kernel".
  - §5 "Concluding remarks" is on p. 926, and the quotation is verbatim. It joins the last sentence of one paragraph to the first two sentences of the next, which is harmless.
- **Correction to my first report.** In R1 I described the journal's Introduction and Concluding remarks as unnumbered. That came from a text extraction. The published PDF numbers them "0. Introduction" and "5. Concluding remarks", so the writer's locator [NTV99, Section 5, p. 926] is correct.

**R2 (integer translations and the gluing argument): resolved.**

- **Remark 2.3(iv).** It now uses the increasing affine map \(\theta\) of \(J\) onto \(J'\). This map does send \(\mathcal D(J)\) onto \(\mathcal D(J')\) and halves onto halves, and it preserves averages and length ratios. So the five normalized quantities and their strict versions are transported unchanged. The example \([0,2)\mapsto[1,3)\notin\mathcal D\) is correct.
- **Proof of Lemma 4.2.** I re-checked it line by line.
  - Translation by \(-j\) maps \(\mathcal D([j,j+1))\) onto \(\mathcal D([0,1))\). This gives the lower bounds.
  - An interval with \(|J|\le1\) lies in a single unit interval, which is either a block or background.
  - Suppose \(|J|\ge2\). Every \(I\in\mathcal D(J)\) with \(|I|\ge1\) has \(a_I=b_I=1\), and \(\Delta_I=0\) when \(|I|\ge2\). So \(s_J=1\), and the sums at \(J\) are the averages, over the unit intervals \(U\subseteq J\), of the values at \(U\). The interval \(J\) itself contributes nothing, so the strict values at \(J\) are the same averages.
  - Both bounds follow, in both readings.
- **Shipped check.** The exact gluing check in the shipped code (three blocks on \([1,4)\)) reproduces.

**R3 (prior partial results, and NTV's insufficiency statement): resolved.**

- **§1.3 matches [VV, §0].** [VV] write that (1) alone does not suffice ("This is not the case; see [N]"). They add that "(1) and (2\(_u\)) together are not sufficient, as another Bellman function (actually, its tending to infinity) shows; see [NV]". Here [VV]'s \(u\) is the paper's \(w\), so (2\(_u\)) is (1.2).
- **The deduction from Theorem C is correct.** A pair with fail-set \(\{1.3,\mathrm T_2\}\) satisfies (1.1) and (1.2), but (1.3) is necessary for uniform boundedness. A pair with fail-set \(\{1.2,\mathrm T_1\}\) gives the symmetric statement.
- **Remark 5.3(ii) is correct, including the new "if and only if".** By Corollary B, a pair that satisfies (1.1)–(1.3) is unbounded exactly when its fail-set is a nonempty subset of \(\{\mathrm T_1,\mathrm T_2\}\). The three such sets are exactly the undecided ones in Table 1.
- **[NV].** I could not reach its full text either: it is behind a paywall, and I found no open copy. Its bibliographic data agree with [VV]'s own reference list and with Nazarov's list of collected works. The paper now attributes to [NV] only what [VV] say about it, and it states "We know of no example showing this". That accurately describes the state of knowledge, so the confirmation I asked for in R3 is no longer needed for acceptance.

**R4 (notation in Corollary 3.3): resolved.** The corollary now uses \(T^{\subsetneq}\), with constant \(\frac{160}3Q+24\sqrt{QT^{\subsetneq}}+3T^{\subsetneq}\). The symbol \(T'\) again denotes only the constant of (T2).

### Other changed passages

**Remark 3.4 (sharpened): correct.**

- **By hand.**
  - With \(\Delta_If=\langle f\rangle_{I_-}-\langle f\rangle_{I_+}\), we get \(x_{J_{n-1}}=-c\). Also \(b_{J_k}=\varepsilon+2^k\) for \(k\le n\), and \(\Delta_{J_k}w=2^{k+1}\) for \(k<n\). Hence
    \[P_{J_{-j}}/b_{J_{-j}}=\frac{2^{-j}}{\varepsilon+2^{-j}}\sum_{k=-j}^{n-1}4\cdot2^k=\frac{4(2^n-2^{-j})}{1+2^j\varepsilon}.\]
  - The list of values of \(s_I\) is complete. Since \(\frac34(2^n+\varepsilon)-(2^{n-1}+\varepsilon)=2^{n-2}-\frac{\varepsilon}4>0\), we have \(Q=(1-c)(2^n+\varepsilon)\).
  - \(f_{J_{n-1}}=c2^{n+1}\), and \(M_I/b_I=8c^22^n/(|I|b_I)\) for \(I\supseteq J_{n-1}\). So the exact constant is \(T=8c^22^n/(1+2^{1-n}\varepsilon)\le8c^22^n\).
  - The two limits are as stated. The expression \(\frac{16}3(1-c)+24c^2\) is minimized at \(c=\frac19\), where it equals \(\frac{136}{27}\), and \(4\cdot\frac{27}{136}=\frac{27}{34}\). At \(c=0\) we have \(T=0\), which gives \(\alpha\ge4\).
- **The value \(\frac{27}{34}\) is a supremum that is not attained.**
  - Put \(\delta=2^{-n}\varepsilon\le\frac14\). With the exact \(T\), the denominator equals \(2^n\bigl[\frac{16}3(1-c)(1+\delta)+24c^2/(1+2\delta)\bigr]\).
  - The minimum of this over \(c\) is \(2^n\bigl[\frac{136}{27}+\frac{\delta}{27}(112-40\delta-16\delta^2)\bigr]\), which is larger than \(\frac{136}{27}2^n\).
  - Every \(P_J/b_J\) is below \(4\cdot2^n\). So for every pair of this form the ratio is strictly below \(\frac{27}{34}\), and \(\frac{27}{34}\) is its supremum. This is consistent with the sentence "stayed below \(\frac{27}{34}\approx0.79412\)".
- **In exact arithmetic.**
  - **Method.** I wrote an independent evaluator (scratch only, not in the repository). It computes \(s_J\), \(P_J/b_J\) and \(M_J/b_J\) from the definitions at every node of a dyadic window. I cross-checked it against my earlier brute-force code on random trees.
  - **The paper's cases.** These are \(c=\frac19\) and \(\varepsilon=2^{-30}\), with \(n=6\), \(m=0,3,6,8\), and with \(n=2\), \(m=12\) (up to \(2^{14}\) leaves). Every stated claim holds exactly:
    - the formula for \(P_{J_{-j}}/b_{J_{-j}}\) for \(0\le j\le m\);
    - the window suprema \(Q\) and \(8c^22^n/(1+2^{1-n}\varepsilon)\);
    - the largest ratios 0.781710, 0.792567, 0.793924, 0.794069 and 0.794066, each attained at \([0,2^m)\).
  - **81 further cases.** These take \(n\in\{2,3,5\}\), \(c\in\{0,\frac19,\frac14\}\), \(\varepsilon\in\{1,\frac12,2^{-10}\}\) and \(m\in\{0,2,5\}\). In all of them the identification of \(Q\) and \(T\) holds, the remark's lower bound holds for every \(j\le m\), and the ratio is below \(\frac{27}{34}\).
  - **The extremal family of §6.** It gives 0.744485, 0.781710, 0.791016 and 0.793342 for \(n=4,6,8,10\), each attained at \([0,1)\), as the paper now states.
  - **Shipped check.** The shipped `check_theorem1.py` contains the same window check, and its output matches mine.

**Remark 2.2.** The preprint introduces (7.1)–(7.3) under "euristic considerations", so "heuristic computations" is fair. The preprint's (7.1) has \(K_J\) where the exact identity has \(K_J+m_J\), as the remark now says.

**Remark 2.3(ii).** The journal's §2 does give both forms: Verbitsky's local form, and Sawyer's original form with integrals over the whole line.

**Remark 5.3(i).** The preprint's proof of Theorem 3.1 uses \(A_\infty\) only through the [FKP] summation inequality, displayed there as (3.1). It applies this to \(v\) together with (1.2), and the case \(w\in A_\infty\) is symmetric. So the new deduction is valid: in a pair as in Problem 5.2, neither weight satisfies (3.1).

**Remark 7.6(i).**

- For \(V<1\) we have \(1+\sqrt{2V}+4V<5+\sqrt2\). In the example the ratio of the two constants is at least \(1/\varepsilon\), while \(V=(1-\varepsilon)^2<1\).
- Both new sentences follow.
- The shipped exact check confirms the threshold: there is no failure at \(\varepsilon=\frac12\), and failure at \(\varepsilon=10^{-1}\), \(10^{-3}\) and \(10^{-6}\).

**After Proposition 7.7.** [VV], Theorem 2, proves that \(\sup_I\langle u\rangle_I\langle v\rangle_I\le M^2\) implies \(\frac1{|J|}\sum_{I\subset J}|\Delta_Iu||\Delta_Iv||I|\le16M\langle u\rangle_J^{1/2}\langle v\rangle_J^{1/2}\). That is \(K_I\le C(Q)\sqrt{s_I}\) with \(C(Q)=16\sqrt Q\), so citing [VV] first is right.

**[CHMPW].**

- **Bibliographic data.** The authors, the title, J. Geom. Anal. 35 (2025), no. 6, article 173, and arXiv:2303.14556 all agree with the DOI record (10.1007/s12220-025-02011-6) and with the arXiv listing.
- **Theorem 1.** It characterizes the uniform boundedness of the \(t\)-Haar multipliers from \(L^2(u)\) to \(L^2(v)\) by four conditions of the NTV form: a joint condition, two Carleson conditions, and the boundedness of a positive operator.
- **The remark after it.** It says: "When restricting to the case \(u=v\) and \(t\notin(0,1)\), condition (iv) in Theorem 1 is implied by conditions (i)–(iii)".
- So the paper's sentence is accurate.

**[VV], bibliographic data.** Algebra i Analiz 18 (2006), no. 2, 24–56 agrees with the journal's record. I checked the translation data in my first report.

**Spelling.** The paper uses "-ize" throughout, and no "-ise" forms remain.

**Optional items.** O1 and O4–O8 are done as suggested. I accept the writer's reasons for leaving O2 and O3 aside; both were optional.

### Build, metadata, code and writing rule

- **Build.** Three LaTeX passes in /tmp give a clean log: no warnings, no overfull or underfull boxes, and no undefined references or citations.
  - The output has 15 pages and 418,063 bytes. Its text is identical to that of the shipped `main.pdf`, and the two files differ only in the CreationDate, ModDate and /ID fields.
  - Metadata: Title is the paper title, and Author is "Curated by Paata Ivanisvili". Creator, Producer, Subject and Keywords are empty.
- **Code.** I reran all four scripts from a copy in /tmp: `check_identities`, `check_examples`, `check_section7` and `check_theorem1` (110 s). All four reproduce the shipped `.txt` files byte for byte.
- **Writing rule and hygiene.** I searched `main.tex`, the PDF text, `REVISIONS.md`, `STATUS.md` and `code/`. The only company or product names are in the single permitted acknowledgment sentence, which appears once in the source and once in the PDF. The directory contains no third-party sources.

### Optional wording touch-ups (not required)

1. **§1.1, the locator sentence.** Eight locators now refer explicitly to [NTV99], so the sentence is too absolute. Suggested wording:
   > Unless~\cite{NTV99} is cited, theorem, section, equation and page numbers of the work of Nazarov, Treil and Volberg refer to the arXiv preprint~\cite{NTV97}, which is longer than the journal version and numbered differently.
2. **Remark 2.3(iv), last sentence.** Translation by \(2\) preserves \([0,2)\), so "integer translations preserve only the dyadic intervals of length at most 1" is slightly too strong. Suggested wording:
   > The dilations $t\mapsto2^jt$ preserve $\D$, but integer translations need not: translation by $1$ maps $[0,2)$ onto $[1,3)\notin\D$.
3. **§1.3, the [CHMPW] sentence.** The problem in [CHMPW] has three weights \((u,v,w)\), so "the two weights of the problem" is ambiguous. Suggested replacement for "when the two weights of the problem coincide and $t\notin(0,1)$":
   > in the one-weight case $u=v$ (in the notation of~\cite{CHMPW}) with $t\notin(0,1)$
