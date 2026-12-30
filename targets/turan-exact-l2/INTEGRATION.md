Curated by Paata Ivanisvili

# INTEGRATION: target `turan-exact-l2` (problem N129; 29 December 2026, PT)

Contents: (a) proposed fields for `problems.yaml`; (b) line for the openness block; (c) LaTeX text blocks for the sheet N129; (d) files created; (e) what was not done, and points for the coordinator.

The sheet itself was not changed, because a second result on the same sheet (measurable sets of small relative measure) is in preparation. Blocks 3 and 4 in (c) have to be merged with it. No status word is proposed here: the question "for two intervals" is answered, the question for measurable sets is open for n ≥ 3; the status is decided later by independent readers.

## (a) Proposed fields for `problems.yaml` (N129)

`our_status` (complete new field):

```yaml
  our_status: 'verified (passed hostile audit and blind reconstruction) — partial: settled for two intervals, open for measurable sets. For intervals J ⊂ I and sums p of n exponentials with arbitrary complex frequencies λ_j the inequality sup_I|p| ≤ (4|I|/|J|)^(n−1) e^(|I| max|Im λ_j|) sup_J|p| holds for every n, and no absolute constant smaller than 4 is possible; so 4·2^(−1/(n−1)) ≤ A_n < 4 for all n ≥ 2 and sup A_n = lim A_n = 4. This follows from an exact L² inequality: |p(0)|² ≤ κ∫_a^b|p|² for 0 ≤ a < b and Im λ_j ≤ 0, where κ is the best constant for algebraic polynomials of degree n − 1, an explicit sum of squares of Legendre polynomials. It also answers questions of Halász (1983), Denisov (2016), Erdélyi (2017) and Zhang (2026). For a fixed ratio r = |I|/|J| the growth rate is 2r − 1 + 2√(r² − r), that of polynomials, for all real frequencies. Exact values: A_2 = 2, A_3 = 2√2 (the latter from the classical factor of Makai and de Bruijn); the Chebyshev–Remez value T_{n−1}(2r − 1) is not the best sup-norm constant for n ≥ 3 and r near 1. For measurable sets E ⊂ I in place of J: for n = 2 the best inequality is sup_I|p| ≤ (2|I|/|E| − 1) sup_E|p|, so A_2^meas = 2; for n ≥ 3 the constant is open (known: at most 316). Open: A_n^meas for n ≥ 3, and A_n for fixed n ≥ 4. Paper turan-exact-l2: draft, paper audit pending; earlier paper turan-constant: final'
```

`short_title` (complete new field):

```yaml
  short_title: 'Sharp constant in Turán''s lemma for exponential sums: it is 4 for two intervals, for every n and all complex frequencies; open for measurable sets'
```

`papers` (the entry has only `target: turan-constant`): if the field is added, `turan-constant` and `turan-exact-l2`; if only one target is possible, `target: turan-exact-l2`.

`keywords`: add `power sums`, `Legendre polynomials`, `Nikolskii inequality`.

`status_refs`: keep the two present entries and add

```yaml
  - label: 'S. A. Denisov, Proc. Amer. Math. Soc. 144 (2016), 1029–1039 — believed that |T(0)| ≤ (πn/2)‖T‖ in L²[0,1] holds with 1 in place of π/2 for sums of n exponentials with real frequencies; proved in this project'
    url: https://doi.org/10.1090/proc/12976
    locator: Lemma 3.2 and the sentence after it
  - label: 'T. Erdélyi, Inequalities for exponential sums, Sb. Math. 208 (2017), 433–464 — conjectured |f(0)| ≤ n‖f‖ in L²[0,1], at least with (1+ε_n)n, for sums of n exponentials with exponents in the right half-plane; proved in this project'
    url: https://arxiv.org/abs/1602.02315
    locator: Section 1, after (1.7)
  - label: 'R. Zhang, Optimal extrapolation bounds for sparse Fourier sums (unrefereed) — asked whether polynomials give the exact L² extrapolation constant for sums with n real frequencies; proved in this project'
    url: https://arxiv.org/abs/2607.10501v2
    locator: Section 1.2.4
```

## (b) Line for `catalog/openness/E1_uncertainty.md`, block P004-Q5 (N129), at the end

- 2026-12-29 (project result, `targets/turan-exact-l2/AUDIT.md`): the question for two intervals is answered, sup_n A_n = lim_n A_n = 4, and (∗) holds for intervals E = J with A = 4 for every n and for complex frequencies (hostile audit VALID WITH FIXES, all carried out; blind reconstruction VALID). Main step: the exact inequality |p(0)|² ≤ κ_n(a,b)∫_a^b|p|², 0 ≤ a < b, Im λ_j ≤ 0, with the constant κ_n of the polynomials of degree n − 1. The line "Best known results now, intervals: 4 ≤ A_∞ ≤ 2e" is superseded. Measurable sets: A_2^meas = 2; for n ≥ 3 open (4 ≤ liminf A_n^meas, A_n^meas ≤ 316). Also open: A_n for fixed n ≥ 4. The L² inequality answers questions in print: Halász 1983 (p. 259), Denisov 2016 (after Lemma 3.2), Erdélyi 2017 (Section 1), Zhang arXiv:2607.10501v2 (Section 1.2.4). Literature searches of 2026-12-29 (`audit_hostile_A.md`, Section 7.5): no earlier proof found for real frequencies or complex exponents; for real exponents the L² inequality is a case of a known comparison theorem (Erdélyi, Adv. Math. 208 (2007), Lemma 3.4; Smith 1978, Pinkus), and for N = n the exact power-sum inequality is classical (Makai 1958, Dancs 1958, de Bruijn 1960). Paper `paper/turan-exact-l2` (draft, paper audit pending).

## (c) Text blocks for the sheet `problems/N129-sharp-constant-in-tur-n-s-lemma/problem.tex`

### Block 1: the line "Our progress" at the top (replaces the present line)

```latex
\textbf{Our progress:} verified (passed hostile audit and blind reconstruction); the case of two intervals is settled: for intervals $E=J$ inequality $(*)$ holds with $A=4$, for every $n$ and for complex frequencies, and no smaller absolute constant is possible, so $\sup_nA_n=\lim_nA_n=4$; this follows from an exact $L^2$ inequality in which algebraic polynomials are extremal; for measurable sets the best constant is found for $n=2$ ($A_2^{\rm meas}=2$) and is open for $n\ge3$; the exact value of $A_n$ for a fixed $n\ge4$ is open; the paper with the new results is a draft (paper audit pending), the earlier paper is final (passed two independent paper audits) --- see the section \emph{Our progress} below.
```

### Block 2: new first item of the list in the section "Our progress"

```latex
\item \emph{Two intervals: the best absolute constant is $4$, for every $n$} (Theorem~E; Theorems~1.1--1.3 of the second paper below). Let $\lambda_1,\dots,\lambda_n\in\C$, let $p$ be a sum of $n$ exponentials $e^{i\lambda_jt}$ (with polynomial factors if frequencies coincide; $n$ is the number of terms with multiplicities), let $B=\max_j|\operatorname{Im}\lambda_j|$, let $J\subset I$ be intervals, $r=|I|/|J|$, and let $P_k$ be the Legendre polynomials. Then
\[
\begin{gathered}
\sup_I|p|^2\le e^{2B|I|}\sum_{k=0}^{n-1}(2k+1)P_k(2r-1)^2\,\frac1{|J|}\int_J|p|^2,\\
\sup_I|p|\le\Bigl(\frac{4|I|}{|J|}\Bigr)^{n-1}e^{B|I|}\sup_J|p| .
\end{gathered}
\]
The first inequality is sharp for all $n$ and $r$ if $B=0$; there is equality for polynomials of degree $n-1$. For $n\ge2$ the second one holds even with the factor $(49/60)^{1/2}$ on the right side. With the Chebyshev polynomials (Section~\ref{sec:prev}, lower bound) this gives
\[
4\cdot2^{-1/(n-1)}\le A_n\le4\,\bigl(\tfrac{49}{60}\bigr)^{1/(2(n-1))}<4\quad(n\ge2),\qquad\sup_nA_n=\lim_{n\to\infty}A_n=4 .
\]
So $(*)$ is true for two intervals with $A=4$, and with no smaller absolute constant. For a fixed ratio, $\frac12\rho(r)^{n-1}\le M_n(r)\le n\,\rho(r)^{n-1}$ for all $n$. This contains the statements on small frequency spread and on a fixed ratio below, without a condition on the frequencies.
```

Continuation of Block 2 (still inside the first item):

```latex

\emph{Proof in brief.} By a translation, a reflection and the factor $e^{Bt}$ it is enough to show $|p(0)|^2\le\kappa\int_a^b|p|^2$ for $0\le a<b$ and $\operatorname{Im}\lambda_j\le0$, where $\kappa$ is the best constant for polynomials of degree $n-1$. Let $h$ be the polynomial of degree at most $n-1$ with $\int_a^bhq=q(0)$ for all these polynomials $q$. Then $\int_a^b|h|^2=\kappa$, and $F(z)=\int_a^bh(t)e^{izt}\,dt=1+O(z^n)$ at $0$. For $\theta$ in the simplex $\{\theta_j\ge0,\ \sum_j\theta_j=1\}$ put $m_\theta(s)=\bigl(\sum_j\theta_j/(s-\lambda_j)\bigr)^{-1}$. This map takes the upper half-plane into itself, $\operatorname{Im}m_\theta(s)\ge\operatorname{Im}s$, and $m_\theta(s)=s+O(1)$ at infinity; so $\|F\circ m_\theta\|_{H^2}\le\|F\|_{H^2}$ (for real $\lambda_j$ the map preserves the Lebesgue measure of the line; Boole \cite{Boo}). Let $F_\Lambda$ be the mean of $F\circ m_\theta$ over the simplex. By Feynman's formula the mean of $m_\theta(s)^k$ is $\prod_j(s-\lambda_j)$ times a polynomial for every $k\ge n$. Hence $F_\Lambda$ extends to an entire function, and $F_\Lambda-1$ is divisible by $\prod_j(s-\lambda_j)$. By the Paley--Wiener theorem and $a\ge0$, $F_\Lambda$ is the Fourier transform of a function $h_\Lambda\in L^2(a,b)$ with $\int_a^b|h_\Lambda|^2\le\kappa$. Since $F_\Lambda=1$ at the frequencies, with multiplicities, $p(0)=\int_a^bh_\Lambda p$, and the Cauchy--Schwarz inequality finishes the proof. The second inequality follows from $P_k(2r-1)\le\binom{2k}kr^k$, $(2k+1)\binom{2k}k^2\le\frac34\,16^k$ for $k\ge1$, and $16r^2\ge16$: for $n\ge2$ the sum is at most $(\frac34+\frac1{15})(4r)^{2(n-1)}$.

\emph{Questions in the literature that this answers.} (i) Hal\'asz \cite[p.~259]{Hal}: for $\operatorname{Re}\lambda_j\ge0$ and every $a>0$ we get $|f(0)|\le n\,e^{2(n-1)\sqrt a}\max_{a\le x\le a+1}|f(x)|$, so the constant $2$ of the Chebyshev polynomials is the best one in place of his $6$. (ii) Denisov \cite[after Lemma~3.2]{Den} and Erd\'elyi \cite[Section~1, after (1.7)]{Erd} expected $|f(0)|\le n\|f\|_{L^2[0,1]}$ for sums of $n$ exponentials with real frequencies; Erd\'elyi conjectured it also for $f=\sum_ja_je^{\lambda_jt}$ with $\operatorname{Re}\lambda_j\ge0$, ``at least with $n$ replaced by $(1+\varepsilon_n)n$''. It was known with $2n$ (K\'os) and $\pi n/2$ (Denisov) in place of $n$. This is the case $[a,b]=[0,1]$, $\kappa=n^2$. (iii) Zhang \cite[Section~1.2.4]{Zh} asked whether the supremum of $|g(x)|^2/\|g\|_{L^2[-1,1]}^2$ over all sums with $n$ real frequencies is $\sum_{k<n}\frac{2k+1}2P_k(x)^2$ for $x\ge1$. It is.

\emph{Power sums.} By the same method, for $|z_j|\ge1$, $S_k=\sum_{j=1}^nb_jz_j^k$ and integers $m\ge-1$, $N\ge n$ the best constant in $|S_0|^2\le C\sum_{k=m+1}^{m+N}|S_k|^2$ is the one for the sequences $S_k=q(k)$ with polynomials $q$ of degree at most $n-1$. For $N=n$ this is classical (Makai \cite{Mak58}, Dancs \cite{Da}, see \cite[\S3]{dB}); for $N>n$ we found nothing in the literature. For the exponentials $e^{\mu_jt}$ with real $\mu_j\ge0$ the $L^2$ inequality above is a case of a known comparison theorem, which holds for all $L^q$ norms (Erd\'elyi \cite[Lemma~3.4]{Erd2}, with a method of Smith and Pinkus); for real frequencies and for complex exponents it is new as far as we can tell (searches of 29 December 2026).
```

### Block 3: new second item of the list (measurable sets)

```latex
\item \emph{Measurable sets: $n=2$, polynomials, a reduction} (Theorem~1.6 and Corollary~1.7 of the second paper). For sums with two real frequencies and measurable $E\subset I$, $|E|>0$,
\[
\sup_I|p|\le\Bigl(\frac{2|I|}{|E|}-1\Bigr)\sup_E|p| ,
\]
and this is best possible; so $A_2^{\rm meas}=2$. The $L^2$ inequality
\[
|p(x)|^2\le\sum_{k=0}^{n-1}(2k+1)P_k\Bigl(\frac{2|I|}{|E|}-1\Bigr)^2\,\frac1{|E|}\int_E|p|^2\qquad(x\in I)
\]
holds for $n=2$ and, for every $n$, for algebraic polynomials. For $n\ge3$ and general real frequencies it is open. It is enough to prove it if $x$ is an endpoint of $I$ and $|p|<|p(x)|$ on the rest of $I$. If it holds for some $n$, then $A_n^{\rm meas}<4$ for this $n$.
```

### Block 4: the paragraph "Open" at the end of the list (replaces the present paragraph; to be merged with the second result)

```latex
\noindent\emph{Open:} (1) the constants $A_n^{\rm meas}$ for measurable sets and $n\ge3$; is $\sup_nA_n^{\rm meas}=4$? Known: $A_n\le A_n^{\rm meas}\le316$. This is the question behind $(*)$ in the source, where $E$ is measurable; the remark ``unknown even for two intervals'' is settled by Theorem~E. (2) The exact value of $A_n$ for a fixed $n\ge4$. The values $A_2=2$ and $A_3=2\sqrt2$ are known, and both are equal to $4\cdot2^{-1/(n-1)}$. (3) The best constant $M_n(r)$ for a fixed ratio $r$ and $n\ge3$; by Proposition~H it is not always the value of the Chebyshev polynomial.
```

### Block 5: small changes in the other text of the sheet

1. Section "Our progress", first sentence, new: `verified (passed hostile audit and blind reconstruction) --- the question for two intervals is answered (first item below); the question for measurable sets is open for $n\ge3$.`
2. The items "Small frequency spread (Theorem A, Corollary A1)" and "Fixed ratio (Theorem A$'$)": keep them, and add at the end of each: `(Now contained in Theorem~E, without a condition on the frequencies.)`
3. Section "Statement", after the sentence "the guess $A_\infty=4$ is a natural reading, not a conjecture of the author": add `For two intervals the answer is yes, see the section \emph{Our progress}.`
4. Section "Previous results", item on Hal\'asz (1983), at the end: add `Both questions are answered by Theorem~E in the section \emph{Our progress}.`
5. Section "Previous results", item "Best known results now": it is a statement about the literature and can stay; add at the end: `With the results of this project the constant for two intervals is $4$, for every $n$.`
6. Paragraph on the mechanism: before "Theorem A refines …" add `Theorem~E does not use zeros of exponential sums; see the outline in its item.`
7. Last paragraph (audit record and papers), add: `Audit record of Theorem~E: \texttt{targets/turan-exact-l2/AUDIT.md}. Second paper: Curated by Paata Ivanisvili, \emph{The exact $L^2$ form of Tur\'an's lemma and the constant $4$} (\texttt{paper/turan-exact-l2/main.pdf}, version~1, 16~pp.; draft, paper audit pending).`
8. Bibliography, entry `Rem`: the title is wrong on the sheet. The first page of the original (Zapiski/Communications, Kharkov, s\'erie 4, t. XIII, fasc. 1) has: *Sur une propri\'et\'e extr\'emale des polynomes de Tchebychef*. Corrected entry below.

### Block 6: bibliography (new entries, and two corrected ones)

```latex
\bibitem{Boo} G.~Boole, \emph{On the comparison of transcendents, with certain applications to the theory of definite integrals}, Philos.\ Trans.\ Roy.\ Soc.\ London \textbf{147} (1857), 745--803.
\bibitem{Den} S.~A.~Denisov, \emph{On the size of the polynomials orthonormal on the unit circle with respect to a measure which is a sum of the Lebesgue measure and $p$ point masses}, Proc.\ Amer.\ Math.\ Soc.\ \textbf{144} (2016), no.~3, 1029--1039, DOI 10.1090/proc/12976.
\bibitem{Erd} T.~Erd\'elyi, \emph{Inequalities for exponential sums}, Mat.\ Sb.\ \textbf{208} (2017), no.~3, 132--164 (Russian); English transl.\ Sb.\ Math.\ \textbf{208} (2017), no.~3, 433--464, DOI 10.1070/SM8670, arXiv:1602.02315.
\bibitem{Erd2} T.~Erd\'elyi, \emph{Markov--Nikolskii type inequalities for exponential sums on finite intervals}, Adv.\ Math.\ \textbf{208} (2007), no.~1, 135--146, DOI 10.1016/j.aim.2006.02.003.
\bibitem{Mak58} E.~Makai, \emph{On a maximum problem}, Acta Math.\ Acad.\ Sci.\ Hungar.\ \textbf{9} (1958), no.~1--2, 105--110, DOI 10.1007/BF02023867.
% corrected:
\bibitem{Rem} E.~J.~Remez, \emph{Sur une propri\'et\'e extr\'emale des polyn\^omes de Tchebychef}, Commun.\ Inst.\ Sci.\ Math.\ M\'ec.\ Univ.\ Kharkoff Soc.\ Math.\ Kharkoff (4) \textbf{13} (1936), no.~1, 93--95.
\bibitem{Zh} R.~Zhang, \emph{Optimal extrapolation bounds for sparse Fourier sums}, arXiv:2607.10501v2 (2026).
```

If K\'os is to be cited by name with a reference: `\bibitem{Kos} G.~K\'os, \emph{Two Tur\'an type inequalities}, Acta Math.\ Hungar.\ \textbf{119} (2008), no.~3, 219--226, DOI 10.1007/s10474-007-6176-5.`

## (d) Files created (all under `EX/integration/n129_exact/`, same relative paths as in the repository)

- `paper/turan-exact-l2/main.tex`, `main.pdf`, `STATUS.md`
- `targets/turan-exact-l2/AUDIT.md`, `targets/turan-exact-l2/INTEGRATION.md`
- `targets/turan-exact-l2/code_integration/`: `check_formulas.py`, `check_formulas_2.py`, `check_formulas_3.py` and their outputs (short numerical checks of formulas as printed in the paper; evidence only)

Nothing in the repository was changed. The source files `constructor_A.md`, `audit_hostile_A.md`, `blind_reconstruction_A.md`, `blind_statements_A.md`, `MAIN_READY.txt`, `code_A/`, `audit_code_A/`, `blind_code_A/` of `EX/targets/turan-exact-l2/` have to be copied by the coordinator.

## (e) What was not done, and points for the coordinator

1. **Paper audits are pending.** The points to attack are in `paper/turan-exact-l2/STATUS.md`; text that was not in the audited files is listed in `AUDIT.md`.
2. **Credit found during the integration.** For real exponents the L² inequality is a case of a known comparison theorem (Erdélyi, Adv. Math. 208 (2007), Lemma 3.4; Smith 1978, Pinkus). The constructor and the auditor had only the case a = 0. The paper, the sheet text and AUDIT.md are corrected; Section 9 of `constructor_A.md` ("Verdicts") is not. Also found: the value n² for a = 0 is known in antenna theory as the limit of the maximal directivity of n radiators on a line for vanishing distances (Uzkov 1946, Parsons 1987); that it is an upper bound for all positions was not found there. This is said in Section 1.6 of the paper and is not needed on the sheet.
3. **Merge on the sheet.** Blocks 3 and 4 have to be merged with the text of the target `turan-measurable-sharp` when it has passed its checks. The paper says about measurable sets only "We hope to return to measurable sets in a separate text".
4. **Earlier paper.** `paper/turan-constant` is final and was not changed. Its abstract ends with "Whether the asymptotically sharp constant equals 4 … remains open". Proposal for a version 1.2, one sentence at the end of the abstract and at the beginning of Section 8: "*Added on 29 December 2026.* Questions 8.1 and 8.2 have been answered: the constant 4 suffices for all n, all real frequencies and all ratios |I|/|J|; see *The exact L² form of Turán's lemma and the constant 4*."
5. **Other sheets.** N234: for a set E that is an interval at one end of I = [0, 1], |E| = x, Corollary 1.4(b) gives sup_I|P| ≤ n((1 + √x)/(1 − √x))^{n−1} sup_{I∖E}|P| for all real frequencies, and this rate is the best one (ρ(r) with r = 1/(1 − x)); on the sheet this rate is known only for small spread, and Halász' theorem has the constant 6 in place of 2. Not proposed as a change here.
6. The title of Remez' paper is wrong on the sheet N129 (Block 5, no. 8). The same wrong form, which is common in the literature, is in `paper/beurling-constructive-sharp` and `paper/turan-small-sets`.
7. The status word, the disk colour and the counters were not touched.
