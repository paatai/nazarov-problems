# Paper audit 1, version 2: `paper/gef-deviations/`

*Large and huge deviations of smooth linear statistics of zeros of the Gaussian entire function* (problem N078, still open).

- **Version audited:** version 2, commit 8d2fbc65, 25 pages. `main.tex` md5 651452d602bd0da754ebadf5fa41aa6a and `main.pdf`
  md5 265c3497a206b8c226c717a07fed5b65, both checked at the start and again at the end: they match. Compared with version 1,
  commit 054bf3bf (`main.tex` md5 fb3c4b63b1cc60b17208c67b5341ffef).
- **Independence:** this audit is independent of paper audit 2 (v2) (not read), with no coordination.
- **Scratch files:** `code_audit1_v2/audit_huge.py` and its output `code_audit1_v2/audit_huge.txt` (independent recomputation).
  Builds and literature sources are in `/tmp` only. No other file was written, and no git writes were made.
- **Status:** COMPLETE

## Verdict: PASS

Every change from version 1 has been identified (list in Task 1a). The new Section 6 is correct. I checked every statement and proof
line by line and re-derived every constant. The two items checked only by the hostile auditor, Theorem 6.4 and Lemma 6.9, were checked
in full, including an independent numerical check of the bookkeeping in Lemma 6.9, of Corollary 6.10 at the thresholds \(L_\eta\), of
the exact probability in Lemma 6.7(b), of the thresholds \(\log L_\eta\) and of Table 2.

The flagged items are also correct:
- Corollary 3.7(a) gives the small-\(c\) positivity \(c^{(3)}_+(c)\ge\pi c/(18G_g)\) without the interpolation theorem.
- Crediting Ghosh–Nishry with the full large-\(c\) asymptotics only for \(h\ge0\) is accurate.
- Krishnapur's Theorem 1 is the fixed-radius result, as the paper says.

The abstract, introduction, credits, Remark 5.1, Section 7 and Appendix A agree with Section 6 and with version 1, and they claim
nothing beyond what is proved. The bibliography is correct. The author line is exact, and the only mention of software agents is the
acknowledgment sentence immediately before the references. A fresh four-pass build is clean, has 25 pages and is identical to the
committed PDF except for the dates and the document ID. The three scripts in `code/` reproduce their committed outputs byte for byte.

There are no required fixes. There are five optional suggestions: four on wording and precision in `main.tex`, and one note about
files outside this paper.

## Required fixes

None.

## Optional suggestions

**S1. §1.4, l.204 (paragraph "Huge deviations").** Section 6 does use Lemma 2.2, through \(\E n(r,h)=\frac{r^2}\pi\int h\,dm\). The
standing paragraph says so (l.729) and lists Lemma 2.2 among the results it uses (l.733).
- Old: `For $t\gg r^3$ the identity of Lemma~\ref{lem:identity} is not needed.`
- New: `For $t\gg r^3$ the identity of Lemma~\ref{lem:identity} is used only through $\E n(r,h)=\frac{r^2}\pi\int h\dd m$.`

**S2. Remark 6.6, l.792.** In [GN19, §4.4] (arXiv v2), after the proof of Case 1, the upper bounds in Cases 2.I and 2.II (that is,
\(p>1\)) are said to be "obtained in a similar way", and the details are left to the reader. §1.3 (l.189) states this accurately
("the details of the upper bound are left to the reader"); Remark 6.6 understates it.
- Old: `where for $p>1$ some details are left to the reader.`
- New: `where for $p>1$ the details are left to the reader.`

**S3. Proof of Theorem 6.4, l.1009.** Two steps need \(\log\log Q\) to be bounded below by a positive constant: "\(\ge1-C_1\log\log Q/\log Q\)"
and "\(-\log P_+\ge J(1-C_3\log\log Q/\log Q)\)". The phrase "\(Q_h\) is enlarged finitely many times" allows this but does not say
it. If \(2M_+R_0^2<1\), the condition \(L_Q\ge e^{e^2}\) alone does not force \(Q\ge e^e\).
- Old: `let $r\ge1$ and $Q\ge Q_h$, where $Q_h$ is enlarged finitely many times below.`
- New: `let $r\ge1$ and $Q\ge Q_h$, where $Q_h\ge e^e$ (so that $\log\log Q\ge1$) is enlarged finitely many times below.`

**S4. Remark 6.6, l.792 (credit, for symmetry with Krishnapur).** For every continuous \(h\), the remark derives
\(c^{(3)}_+(c)\ge R_0^4Z_p\) from [GN19], and \(R_0^4Z_p\sim\frac{c^2}{2M_+^2}\log c\) as \(c\to\infty\). So the lower bound for
\(c^{(3)}_+\) in the large-\(c\) asymptotics of Corollary 6.3 follows from [GN19] for every continuous \(h\). This is the analogue of
what §1.3 says about [Kri06], where the upper bound for the probabilities is credited for every \(h\). The present text is correct: it
does not claim that half as new, and Corollary 6.3 is not in the list of new results.
- Old: `Since $Z_p\sim\frac{p^2}2\log p$ as $p\to\infty$, for $h\ge0$ this gives the large-$c$ asymptotics in Corollary~\ref{cor:B3}.`
- New: `Since $Z_p\sim\frac{p^2}2\log p$ as $p\to\infty$, this gives the lower bound for $c^{(3)}_+(c)$ in the large-$c$ asymptotics of Corollary~\ref{cor:B3} for every continuous $h$, and, for $h\ge0$, the full large-$c$ asymptotics.`

**S5. Outside this paper; no change to `main.tex`.**
- The companion `paper/tsirelson-moderate/main.tex`, l.151, describes Problems 7.1 and 7.3 of [Iva26] as "(the rate function for
  fixed κ, and macroscopic and larger deviations) remain open". In version 2, Problem 7.3 is "Macroscopic deviations", and
  \(t\gg r^3\) is settled at the level of logarithmic asymptotics. The cited numbers are unchanged, so no reference is broken, and
  STATUS.md (flagged item 7) already records this.
- STATUS.md l.220 lists only Theorem 1.1, Corollary 1.4, Remark 3.8 and Problems 7.2 and 7.4 as cited by the companion. The companion
  also cites Theorem 1.1(c) and Problems 7.1 and 7.3 (its l.151 and l.702). All of these keep their numbers in version 2.

## Task 1. Changes from version 1, and Section 6

### 1a. Inventory (`git diff 054bf3bf 8d2fbc65 -- paper/gef-deviations/main.tex`, 20 hunks; v2 line numbers)

1. l.54, keywords: "overcrowding" added.
2. l.61, abstract: new sentences on \(t\gtrsim r^3\), covering Theorems 6.1 and 6.4 and Corollary 6.3, the credits to Krishnapur and to
   Ghosh–Nishry, and the method (two circles, uniform overcrowding).
3. l.100, §1.1: new sentence "Larger deviations, \(t\gg r^3\), force the zeros to overcrowd."
4. l.162, Remark 1.5: new last sentence "The proofs in Section 6 do not use it either."
5. l.165–169, §1.2: new paragraph "Deviations with \(t\gtrsim r^3\)".
6. l.177, §1.3, Tsirelson paragraph: new statement that the companion [Iva26] answers the intermediate-range question and gives the
   small-\(\kappa\) asymptotics.
7. l.183, paragraph on Offord-type bounds: "for smooth linear statistics … in the literature; for \(t\gtrsim r^3\), results on the number
   of zeros in a disc also give bounds (Remarks 5.1 and 6.6)".
8. l.189, Ghosh–Nishry paragraph: new parenthesis saying that for \(p>1\) the details of the upper bound are left to the reader in
   [GN19, §4.4].
9. l.191, indicator statistics: adds that the arXiv text of [Kri06] omits the proof of the upper bound for the probability in
   Theorem 3; adds the fixed-radius statement of [Kri06, Theorem 1]; and adds "for \(t\gtrsim r^3\) they give part of the results of
   Section 6".
10. l.193, "What is new": adds "(for \(t\gtrsim r^3\) see the next paragraph)".
11. l.195: new credits paragraph for \(t\gtrsim r^3\).
12. l.204–206, §1.4: new paragraph "Huge deviations"; the organization sentence now mentions Section 6 and Appendix A.
13. l.358, proof of Lemma 3.4: "§6" becomes "Appendix A".
14. l.717, §5.5: the version-1 sentences based on [GN19, §8.5] and on Krishnapur's bound \(\lambda^{2-o(1)}\) are replaced by Theorem 6.1.
    The conclusion is that the linear law does not extend to \(t\gg r^3\).
15. l.719–721, Remark 5.1: retitled "Relation to [Kri06, Theorem 3]" and rewritten. Krishnapur's theorem is now "stated" rather than
    "proved", the omitted proof is noted, both bounds of Corollary 6.2 are derived for \(h\ge0\), and only the upper bound for the
    probabilities for general \(h\).
16. l.723–1030: new Section 6.
17. l.1032–1049: Section 7 now follows Section 6, and its number 7 is unchanged. It has a new opening sentence (Problems 7.2 and 7.4
    are answered in [Iva26]) and labels on all four problems. Problem 7.1 gains "(and, by [Iva26, Corollary 3], as \(\kappa\to0\))".
    Problem 7.3 is retitled "Macroscopic deviations" and rewritten. Problems 7.2 and 7.4 are unchanged.
18. l.1051–1087: the numerical section becomes Appendix A. Its introduction now names Section 6 and the third script
    `check_huge.py`, and there is a new paragraph with Table 2 and a comment.
19. l.1089–1090: the acknowledgment now comes after Appendix A. It still immediately precedes the bibliography, and its text is
    unchanged.
20. l.1106–1107: new bibliography item [Iva26].

Other files that changed between the two commits: `STATUS.md` (the version-2 part), `code/check_huge.py` and `code/check_huge.txt`
(new), the docstring of `code/gram_eigs.py` ("Section 6" became "Appendix A"), `main.pdf`, and the version-1 audit file (its round-2
re-review). In the build, the label numbers of Sections 1–5 and 7 are unchanged; only `sec:numerics` moves from 6 to A.

### 1b. Section 6, line by line

- **Standing paragraph, l.725–733.**
  - \(M_\pm\ge0\) and \(\max(M_+,M_-)=\|h\|_\infty>0\).
  - The extension of \(\E n(r,h)=\frac{r^2}\pi\int h\) to continuous \(h\) is correct. Mollifications converge uniformly with supports
    in a fixed disc \(D\). The counts are dominated by \(\|h_k\|_\infty\#(\cZ\cap rD)\), which is integrable by Lemma 2.2 applied to a
    \(C^2_0\) function that is at least 1 on \(D\), so dominated convergence applies.
  - Almost surely no zero lies on a given circle: the expected number of zeros on it is at most \(\frac{r^2}\pi\int\varphi\), which can
    be made arbitrarily small.
  - \(J_\pm(r,t/r)=\frac{t^2}{2M_\pm^2r^2}\log\frac t{r^3}\) is correct.
  - The claim that, from earlier sections, only Lemmas 2.1(b) and 2.2 and, for Corollary 6.3, Corollary 3.7(a) are used holds for
    every proof in the section. No proof in Section 6 uses the interpolation theorem, Corollary 3.6 or Theorem 1.2. They are invoked
    only in Remark 6.5(b), and Remark 6.5(a) mentions Theorem 1.2 only for comparison.
- **Statements of Theorem 6.1, Corollaries 6.2 and 6.3, and Theorem 6.4.** Each matches what its proof gives, including the
  hypotheses \(M_\pm>0\), \(r\ge1\) and \(\lambda\ge Q_0r^2\), the \(M_\pm=0\) cases, the bounds \(1-4\eta\) and \(1+3\eta\) in 6.1(c),
  and \(h\in C^2_0\) only in 6.4.
- **(6.1) and (6.2).** On \([0,1]\), \(1-e^{-x}\ge x-x^2/2\ge x/2\). The sums follow from \(k\log k\le\int_k^{k+1}x\log x\,dx\), from
  \(\log n!\le n\log n\), and from \(\int_1^yx\log x\,dx=\frac{y^2}2\log y-\frac{y^2}4+\frac14\).
- **Lemma 6.7 (two-circle domination).**
  - (a) On \(|z|=s\in[\rho_1,\rho_2]\): \(\rho_1^{N-n}s^n\le s^N\) gives the bound \(\frac13 s^N/\sqrt{N!}\) for the terms below \(N\).
    For the terms above \(N\), \((N+j)!\ge N!N^j\) and \(q\le\rho_2/\sqrt N\le\frac1{12}\) (from \(N\ge144\rho_2^2\)) give
    \((1-q)^{-2}-1\le\frac{23}{121}\). Since \(\frac13+\frac{23}{121}=0.5234<1\), Rouché's theorem on \(|z|=\rho_1\) applies, and there
    are no zeros in the closed annulus.
  - (b) \(9N^2y_n^2=\prod_{k=n+1}^N T/k\), and all three cases are correct. The case \(n<2T\) uses \(e^T2^{-(N-2T)}\le1\), which holds
    because \(N\ge144T\ge(2+1/\log2)T=3.4427\,T\).
  - The probabilities are correct: \(\Prob(\mathrm i)=e^{-1}\) and \(\Prob(\mathrm{iii})\ge1-\sum_{k\ge2}e^{-k^2}=0.98156\). The
    bookkeeping for (ii) is also correct: \(\sum_{n<N}(N-n)=N(N+1)/2\) and \(\sum_{n<N}\log(N!/n!)=\sum_{k\le N}k\log k\).
  - The expression for \(g(N)\) follows from (6.2), \(\log(N+1)-\log N\le1/N\) and \(\frac{(N+1)^2-1}4=\frac{N^2}4+\frac N2\).
  - The constants in \(g\ge g_1\) are correct: \(1+\frac1{2N}\le1.01\), \(\log18=2.8904\le2.891\) and \(1-\log0.98=1.0202\le1.021\).
    Also \(g_1''>0\) for \(N\ge6\), \(g_1'(80)=20.957>20\) and \(g_1(80)=312.81>312\).
- **Proposition 6.8.** Lemma 6.7 is applied with \(\rho_1=\delta r\le\rho_2=2R_0r\), and \(144\rho_2^2=576R_0^2r^2\). Every other
  zero has \(|a/r|>2R_0-|x_0|>R_0\). The choice of \(N\) gives \(N(M_+-\omega(\delta))>\lambda+\frac{r^2}\pi\|h\|_1\). The use of
  Lemma 2.1(b) (law of \(F_{z_0}\), zeros translated by \(z_0\)) is correct.
- **(6.3), (6.4) and Theorem 6.1(b).** Correct; \(n(r,h)\le M_+n(R_0r)\) uses \(\supp h\subset D(0,R_0)\).
- **Lemma 6.9, checked in full.**
  - Step 1: \(\Prob(\mathcal G^c)\le e^{-b}/(1-e^{-1})=1.58198\,e^{-b}\). Parseval gives \((b+s^2)e^{s^2}\), and (6.5) follows from
    concavity and \(\log_+y\le\frac12\log(1+y^2)\).
  - Step 2: \(R=\sqrt N>\rho\), and Jensen's formula gives \(I(R)-I(\rho)\ge\frac N2\log L\).
  - Step 3: the Poisson kernel lies between \(q_-\) and \(q_+\), the Blaschke terms are non-positive, and
    \(\log|F(w)|\le q_-I+(q_+-q_-)I_+\), with \(q_->0\) as needed to insert the upper bound for \(I(\rho)\).
  - Step 4: Cauchy's estimate holds and \(\Prob\{|\zeta|^2\le c\}\le c\) for all \(c\ge0\), so the sign of \(x\) does not matter.
  - Step 5: the expansion of \(-2Nx\) and the two identities are correct. The constants are correct: \(q_-\ge1-2\eps\);
    \(q_+-q_-=4\eps/(1-\eps^2)\le16\eps/3\); \(16/(3e)=1.962\le2\); \(q_+\le3\); \(b\le4N^2\log N<4N^3\) (since \(L\le N\));
    \(1+N\le N^3\); \(3\log5=4.8283<4.83\); \(N\log\rho\le\frac N2\log N\). Together they give \(\Theta_0\le\Theta\).
- **Corollary 6.10.** The first term needs \(\log(2\cdot1.582)=1.152<14\le(\frac72+\eta)N^2\log L\), which holds because
  \(N^2\log L\ge e^2\). The second reduces to (6.6) via \(\log N/(N\log L)\le1/L\) for \(N\ge L\ge e\), with \(9.5+4.83=14.33\),
  \(\frac14+\log2=0.943\le0.95\) and \(\frac34+\frac\eta4\le1\). The left side of (6.6) decreases in \(L\). \(N\ge2\) is automatic.
- **Theorem 6.1(a).**
  - Lower bound: \(Q_1\) gives \(N\ge\lambda/(2M_+)\), \(\rho=R_0r\ge1\), \(L\ge Q/(2M_+R_0^2)\ge L_\eta\) and \(N\ge L\ge e\);
    the factor bookkeeping and \((1-2\eta)(1-\eta)\ge1-3\eta\) are correct.
  - Upper bound: \((1+\eta)(1-\frac\eta4)^2-1=\frac\eta2-\frac{7\eta^2}{16}+\frac{\eta^3}{16}>0\). \(Q_3\) gives
    \(N\ge\max(80,576R_0^2r^2)\). The bracket is positive, the bound on \(N\) involving \(\vartheta_Q\) is correct (it uses
    \(r^2\ge1\)), and \((1+\eta)^2\le1+3\eta\).
- **Theorem 6.1(c) and Corollary 6.2.** For (c): \(\max(P_\pm)\le\Prob\{|\nbar|>\lambda\}\le2\max(P_\pm)\); the cases \(M_-=0\) and
  \(M_->0\) are handled correctly, with \(J_+\le J_-\) and \(\log2\le\eta J_+\) for large \(Q\). For Corollary 6.2:
  \(\log(\sqrt\lambda/r)=(\frac\beta2-1)\log r+\frac12\log\tau\).
- **Corollary 6.3.**
  - Positivity: \(g=h_s+d_s\psi\ge h\) both inside and outside \(D(0,R_0+1)\), since \(\supp h_s\subset D(0,R_0+1)\) for \(s\le1\).
    The integral bound is \(\int(g-h)\le d_s\pi((R_0+1)^2+(R_0+2)^2)\), and \(\nbar(r,h)\le\nbar(r,g)+\frac c2r^2\). Corollary 3.7(a)
    applied to \(g\) with \(\lambda=\frac c2r^2\) gives \(\frac\pi{9G_g}r^2\cdot\frac c2r^2\). Its hypotheses \(\lambda\ge2.2R_0(g)^2G_g\)
    and \(r\ge6\sqrt2/R_0(g)\) hold for large \(r\), and \(G_g>0\) because \(g\not\equiv0\) has compact support.
  - Upper bound: \(c_*=M_+(80+576R_0^2)\), \(r\ge1/\delta\), \(\nu r^2<N\le\nu r^2+1\) and \(C^{(3)}_+\le\nu^2(\frac12\log\nu+\log\frac1\delta)\).
    Monotonicity in \(\lambda\) covers \(c<c_*\).
  - Large-\(c\) lower bound: (6.4) needs \(c>\|h\|_1/\pi\), and \(L\ge L_c\ge L_\eta\). The ratio tends to \(1-2\eta\).
- **Theorem 6.4, checked in full.**
  - Lower bound: \(\eps=1/\log L\le\frac12\), since \(\log L\ge e^2\). With this choice, \(2\eps N^2\log L=2N^2\) and
    \(\frac34+2\eps\le2\). The bound \(\log L\,(14.33/L+0.95/L^2)\le0.0654\le1\) holds for \(L\ge e^{e^2}\), and the left side
    decreases in \(L\). The minimum of the two terms gives \(\frac12N^2\log L(1-2(\log\log L+5)/\log L)\). The function
    \((\log y+5)/y\) decreases, since its derivative is \(-(4+\log y)/y^2\). The final comparison with \(2J(1-C_2/\log Q)\) is correct
    (see S3 for \(\log\log Q\ge1\)).
  - Upper bound: \(\nabla h(x_0)=0\) and \(\omega(\delta)\le C_4\delta^2\), with \(C_4>0\) since \(h\not\equiv0\) has compact support.
    \(\delta=(\log Q)^{-1/2}\) gives \(2\log\frac1\delta=\log\log Q\), and \(\omega\le M_+/2\) gives \(N/r^2\le2Q(1+\vartheta_Q)/M_+\).
    \((1-y)^{-2}\le1+6y\) on \([0,\frac12]\) holds by convexity, with equality at \(y=\frac12\). Multiplying the upper bounds is valid
    because the bracket is positive. The final \(O(\log\log Q/\log Q)\) bound is correct.
- **Remarks 6.5 and 6.6.**
  - 6.5(a) is heuristic and fine. 6.5(b) is correct by Corollary 3.6 and Theorem 1.2(b); only the upper bound for \(-\log P\) in
    Theorem 6.4 uses \(C^2\). The \(\log L_\eta\) values in 6.5(c) are confirmed below.
  - 6.6: \(c^{(3)}_+\ge R_0^4Z_p\) holds with \(p=(c-\|h\|_1/\pi)/(M_+R_0^2)\ge e\). For \(h\ge0\), the bound
    \(C^{(3)}_+\le\frac{\nu^2}4(2\log\nu+4\log\frac1\delta-1)\) holds for \(\nu\ge e\delta^2\); I re-derived it with the disc
    \(D(rx_0,\delta r)\) and \(q=\nu/\delta^2\ge e\), using the continuity of \(Z_p\). The fixed-\(r\) consequences of [Kri06,
    Theorem 1], and the list of what [Kri06] and [GN19] do not give, are correct.

### 1c. Flagged items

- **Theorem 6.4 and Lemma 6.9 (previously checked only by the hostile auditor).** Both were checked in full (above) and numerically
  (1d). The only remark is S3.
- **Small-\(c\) positivity via Corollary 3.7(a) instead of Corollary 3.6.** Correct, with the constant \(c^{(3)}_+(c)\ge\pi c/(18G_g)\).
  Corollary 3.7(a) uses \(L=3\), \(\theta=1/(9G)\), \(\nu_\pm=1\pm\eps_3\) (Gershgorin's theorem, Lemma 3.4(a)) and Theorem 3.5, and
  not the interpolation theorem. This is consistent with Remark 1.5 and with the standing paragraph.
- **Credit to Ghosh–Nishry only for \(h\ge0\).** Correct. Both bounds of the large-\(c\) asymptotics follow from [GN19, Theorem 6 and
  §4.4] only for \(h\ge0\): for sign-changing \(h\), one disc does not keep the zeros out of \(\{h<0\}\). For every \(h\), only the
  upper bound for the probabilities follows, as Remark 6.6 states; see S4. I checked against the arXiv v2 source of [GN19]: the tail
  form in §4.4, the lower bound in §6, the formula \(Z_p=\frac{p^2}4(2\log p-1)\) for \(p\ge e\), and the details for \(p>1\) left to
  the reader (S2).
- **Krishnapur's Theorem 1 covers the fixed-\(r\) case.** Correct. In the arXiv source of [Kri06], Theorem 1 (`thm:planar`) states, for
  fixed \(r\), \(e^{-\frac12m^2\log m+O(m^2)}\le\Prob[n(r)\ge m]\le C_2e^{-(\frac12-\eps)m^2\log m}\), with constants depending on
  \(\eps\) and \(r\). Theorem 3 (`thm:verylarge`) is the statement with fixed \(\alpha>2\). The proof of its upper bound is omitted: "We
  omit the proof of the upper bound, as it follows …". The arXiv record carries the journal DOI 10.1007/s10955-006-9159-y, and its
  abstract states the fixed-disc asymptotics \(\exp(-\frac12m^2\log m)\). The journal full text was not accessible to me (the
  publisher's page needs a browser check), so the theorem numbers were checked against the arXiv text, as the paper itself says it does.

### 1d. Independent numerical checks (`code_audit1_v2/audit_huge.py` → `audit_huge.txt`; 2.5 s; nice 10, one thread)

- **\(\log L_\eta\) from (6.6)** (brentq and 40-digit findroot): 19.037404, 31.259196, 71.760355, 162.004635 and 1024.614897 for
  \(\eta=0.3,0.2,0.1,0.05,0.01\). These agree with Remark 6.5(c) and with `code/check_huge.txt`, and \(L_\eta>e\) in every case.
- **Lemma 6.9, Step 5.** I compared the exact \(\Theta_0\) with the closed form \(\Theta\) on 145 grid points (\(2\le N\le10^6\),
  \(1\le\rho\le\sqrt{N/e}\), \(10^{-3}\le\eps\le\frac12\)): \(\max(\Theta_0-\Theta)=-26.37\le0\).
- **Corollary 6.10 at \(L=L_\eta\), \(\eps=\eta/8\)**, with \(N\in\{\lceil L\rceil,\lceil10L\rceil,\lceil10^6L\rceil\}\), as required
  by \(N=L\rho^2\ge L\). The normalized slack of the second term is \(-0.0092\), \(-0.0031\) and \(-0.00024\) for
  \(\eta=0.3,0.1,0.01\); the first term has slack below \(-3.5\).
- **Lemma 6.7(b).** I compared the exact \(\log\Prob(E_N)\) with the stated bound for \(\rho_1\in\{0.05,0.5,1,2,5\}\) and
  \(\max(80,144\rho_1^2)\le N\le3000\): the minimum of exact minus bound is \(546.18\ge0\), and \(y_n\le1/(3N)\) at every point.
- **Hand constants.** I recomputed the hand constants of Lemma 6.7, Lemma 6.9, Corollary 6.10 and Theorems 6.1 and 6.4. The
  inequalities in \(\eta\) used in Theorem 6.1 hold on \((0,\frac13)\).
- **Table 2** was recomputed from the limit formulas of Appendix A, which I re-derived from (6.4), Lemma 6.9 and Proposition 6.8 (see
  Task 2). Every printed digit agrees:
  - The lower bound is 0.2548, 0.5109, 0.7262, 0.9314, 0.9911 and 0.9989, and the upper bound is 1.4177, 1.2679, 1.1468, 1.0359,
    1.0046 and 1.0006, at \(Q=10^6,10^{10},10^{20},10^{100},10^{1000},10^{10000}\).
  - At \(Q=10^4\) the lower bound is \(-0.0368\).
  - The best \(\delta\) goes from 0.0930 to 0.00269.
  - The closed form \(\eps=1/(2\log L+2)\) coincides with the numerical optimum.

## Task 2. Abstract, introduction, credits, Remark 5.1, Section 7, Appendix A

- **Abstract (l.61).** Every new claim is proved in Section 6:
  - the asymptotics for continuous \(h\), uniform in \(r\ge1\), with \(M_\pm>0\) (Theorem 6.1);
  - the relative error \(O(\log\log/\log)\) for \(h\in C^2_0\) (Theorem 6.4);
  - order \(r^4\) at \(t=cr^3\) for every \(c>0\), with constants \(\sim\frac{c^2}{2M_\pm^2}\log c\) (Corollary 6.3).

  The credits are accurate: for \(t=\tau r^{1+\beta}\), the upper bound for the probabilities, and for \(h\ge0\) the full asymptotics,
  follow from the statement of Krishnapur's theorem; for \(h\ge0\), the large-\(c\) asymptotics follow from Ghosh–Nishry. The omitted
  proof is mentioned in §1.3 and in Remark 5.1, which is adequate for an abstract.
- **§1.1 (l.100), Remark 1.5 (l.162) and §1.2 (l.165–169).** All correct:
  - the vanishing for \(t\ge\frac{r^3}\pi\|h\|_1\) when \(M_\pm=0\);
  - the Corollary 6.2 formula;
  - "the two regimes meet at \(t=cr^3\)", in the sense of Remark 6.5(b);
  - "Theorems 1.2(a) and 6.1 give the logarithmic asymptotics for \(r\ll t\ll r^3\) and \(t\gg r^3\)" for \(h\in C^2_0\);
  - the pointers to Problems 7.1 and 7.3.
- **§1.3.**
  - The companion sentence (l.177) agrees with the companion's Theorem 2 (\(t=o(r)\)) and Corollary 3 (\(t=\kappa r\), \(\kappa\to0\)).
  - The GN19 parenthesis (l.189) is accurate.
  - The [Kri06] sentences (l.191) agree with the arXiv source; see 1c.
  - The credits paragraph (l.195) is accurate. It claims as new only the following:
    - Theorem 6.1, with its uniformity, its complete proof and the uniform overcrowding bound of Lemma 6.9 and Corollary 6.10;
    - the lower bounds for sign-changing \(h\);
    - Theorem 6.4.

    These claims are hedged ("As far as we can tell") and consistent with the two sources: [Kri06] treats a fixed radius or fixed
    \(\alpha,\gamma\), [GN19] a fixed \(p\), and neither treats linear statistics with sign-changing \(h\). The version-1 claims of new
    results for \(t\lesssim r^3\) are unchanged.
- **§1.4 (l.204).** Correct, apart from the wording in S1. The description of the method matches Lemma 6.7, Proposition 6.8,
  Lemma 6.9 and Corollary 6.10.
- **§5.5 (l.717).** "much larger than \(r^2\lambda\)" holds, since the ratio is \(Q\log Q/(2M^2)\to\infty\). The \(M_\pm=0\) clause is
  Theorem 6.1(b). It is consistent with version 1: the earlier \(\lambda^{2-o(1)}\) remark is superseded by a stronger proved statement.
- **Remark 5.1 (l.719–721).**
  - I re-derived the threshold \(\tau'<\tau/(M_+R_0^\beta)\) (it uses \(\beta>2\)), and with it the lower bound for \(-\log P_+\) of
    Corollary 6.2.
  - For \(h\ge0\) and \(\rho=\delta r\), the condition \(\tau'>\tau\delta^{-\beta}/(M_+-\omega(\delta))\) gives
    \((M_+/(M_+-\omega))^2(\frac\beta2-1)(\tau/M_+)^2r^{2\beta}\log r\), and the limit \(\delta\to0\) is correct.
  - The sign-changing caveat and \(P_-=0\) for \(h\ge0\) are correct.
  - The remark uses the continuous-\(h\) form of \(\E n(r,h)\) from the Section 6 standing paragraph. This is a harmless forward
    reference inside a remark.
- **Section 7.**
  - Numbers are unchanged: in the v2 build, `prob:rate`, `prob:small`, `prob:macro` and `prob:intermediate` are 7.1–7.4.
  - The companion (md5 94f51e1b4918b052832beadaa7f03975, as recorded in STATUS.md) cites Theorem 1.1, Theorem 1.1(c),
    Corollary 1.4, Remark 3.8 and Problems 7.1–7.4. All keep their numbers (`thm:large` 1.1, `cor:tsirelson` 1.4, `rem:mdp` 3.8).
  - The opening sentence agrees with the companion, where Corollary 3 answers Problem 7.2 and Theorem 2 answers Problem 7.4.
  - The new parenthesis in Problem 7.1 is correct.
  - Problem 7.3, "Macroscopic deviations", is correct:
    - \(c^{(3)}_\pm\sim4c/A_\pm\) as \(c\to0\) (Theorem 1.2(b));
    - \(c^{(3)}_\pm\sim\frac{c^2}{2M_\pm^2}\log c\) as \(c\to\infty\);
    - positive and finite for intermediate \(c\);
    - the disc analogue [GN19, Theorem 6];
    - the final parenthesis.
  - Problems 7.2 and 7.4 keep their version-1 text, which is fine given the opening sentence.
- **Appendix A.**
  - I re-derived both limit formulas. For \(h=(1-|z|^2)_+^3\): \(\|h\|_1/\pi=\frac14\), \(M_+-\omega(\delta)=(1-\delta^2)^3\),
    \(R_0=1.01\) and \(L=(Q-\frac14)/R_0^2\). The lower bound is the dominant second term of Lemma 6.9, multiplied by
    \(\lim N^2/\lambda^2=(1-\frac1{4Q})^2\). The upper bound comes from Proposition 6.8, with \(\nu=(Q+\frac14)/(1-\delta^2)^3\).
  - The hypotheses of Lemma 6.9 and Proposition 6.8 hold for \(Q\ge10^4\).
  - Table 2 and the comments below it are confirmed (1d).
  - The introduction ("Three scripts"; `check_huge.py` "does the same for Section 6", at `mp.dps = 30`) is accurate.
  - The threshold \(3.1662865\ldots\) is the corrected value from version 1.
  - "No proof depends on them" is true: no proof cites the scripts.

## Task 3. Bibliography

- **The only new item is [Iva26] (l.1106–1107).** Its title matches the companion's `\title` exactly, its author line is "Curated by
  Paata Ivanisvili", and it has no arXiv number or DOI, so it is correctly cited as "preprint (2026)".
- **Items used in Section 6 agree with Crossref.**
  - [Kri06]: J. Stat. Phys. 124 (2006), no. 6, 1399–1423, DOI 10.1007/s10955-006-9159-y; arXiv:math/0510588, whose record carries
    this DOI.
  - [GN19]: Comm. Pure Appl. Math. 72 (2019), no. 1, 3–62, DOI 10.1002/cpa.21800; arXiv:1609.00084.
  - [ST05]: Israel J. Math. 147 (2005), 371–379, DOI 10.1007/BF02785373.
- **Locators.** The locators cited in the new text exist and say what is attributed to them: [Kri06, Theorems 1 and 3] in arXiv
  numbering, and [GN19, Theorem 6, §4.4 and §6]. In the arXiv v2 source of [GN19], Theorem 6 is `thm:very_large_fluct`, §4.4 is
  "The upper bound in Theorem 6", and §6 is the lower bound. The locators kept from version 1 still match the source: Theorems 3 and 8
  (the conditional deviation bounds) and §8.5 (linear statistics). No other bibliography item changed; the version-1 items were
  checked in the version-1 audits.

## Task 4. Author line, acknowledgment, writing rule

- **Author line.** `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` (l.51), and `pdfauthor` is the same. The PDF metadata has
  Author "Curated by Paata Ivanisvili", the correct Title, and empty Creator and Producer.
- **Acknowledgment.** It is a single sentence in an unnumbered subsection (l.1089–1090), now after Appendix A and immediately followed
  by the bibliography (l.1092). It is unchanged from version 1 and is not repeated here because of the writing rule.
- **Writing-rule scan.** I scanned `main.tex`, the PDF text, `code/` and my scratch files for company, lab and product names and for
  e-mail addresses. The only hit is the acknowledgment line, plus two false positives inside the word "laws" (l.202 and l.606). There
  are no e-mail addresses.

## Task 5. Compilation and code

- **Build.** I built a fresh copy of `main.tex` in `/tmp` with four `pdflatex` passes, all exiting with status 0, and repeated the
  build at the end of the audit. In both builds the final log has no warnings, no undefined references and no overfull or underfull
  boxes. The output has 25 pages, the same as the committed PDF.
- **Comparison with the committed PDF.** All three files are 580592 bytes. The two builds differ from the committed PDF in 62 and 66
  bytes respectively, all inside `/CreationDate`, `/ModDate` and `/ID`. The `pdftotext` outputs are identical.
- **Code.** I re-ran `code/gram_eigs.py`, `code/check_constants.py` and `code/check_huge.py` (nice 10, single-threaded) in `/tmp`.
  Each output is byte-identical to the committed `.txt` file.
