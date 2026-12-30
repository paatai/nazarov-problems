Curated by Paata Ivanisvili

# N129: paper audit 1 of `paper/turan-measurable-progressions`

**Verdict: ACCEPT WITH FIXES.** All theorems, lemmas and constants are correct as printed; I found no gap in a proof. The fixes concern the introduction and the literature: two major (Issue 1: one sentence claims more than is proved; Issue 3: a novelty claim overlooks two texts on exactly this case), six minor (two of them on the sheet), one cosmetic. **Please read O1 as well: it answers the open question (9.1) of the paper completely.**

Audited: `main.tex`, md5 43e3da86c8f1ebd6ee07ebca3364da80 (version 1.1, 12 pages), and the sheet `problem.tex`, md5 4baeae9570c17ea0d6da45152a4bb147. Started 10:05 PM PT, this version 10:45 PM PT, 29 December 2026. I did not open the report of the other auditor. Own build: no error, no warning, no overfull box. First page, pdfauthor and the acknowledgments sentence are correct; no e-mail address, no company name.

## 1. Statements

| statement | verdict | how checked |
|---|---|---|
| Theorem 1.1, inequality, all N, all |I| | VALID | derived again; hill climbing up to N = 6 |
| Theorem 1.1, ½·4^N is best possible; strict inequality | VALID | derived again (Section 5) |
| Theorem 1.2(a), constant 4, arbitrary steps | VALID | Section 6 derived again line by line; numerical attack |
| Theorem 1.2(b), factor ½, strict inequality | VALID | as Theorem 1.1 |
| Theorem 1.3(a), logarithmic form | VALID | as Theorem 1.2(a); attack with sets of up to 5 intervals |
| Theorem 1.3(b), polynomials; the example with 4G/π − log π + r(δ) | VALID | by hand; the example also directly to 12 digits |
| Proposition 1.4, 2e, best possible | VALID | by hand; numerical attack |
| Lemmas 2.1, 2.2; (2.2), (2.3) | VALID | by hand |
| Lemma 3.1 | VALID | by hand |
| Lemma 3.2: (3.4), (3.5) for L = d, strict part | VALID (wording: Issue 7) | all cases by hand; 60,000 random configurations |
| Section 4, (4.1) to (4.3); Remark 4.1 | VALID | by hand; the quoted theorem compared with arXiv:1809.09726v2 |
| Section 5.1, 5.2 | VALID | by hand |
| Lemma 6.1(a), (b) | VALID | by hand; (b) is almost sharp: largest quotient 0.988 |
| Lemma 6.2, (6.3) to (6.9), three cases of κ(K), final inequality | VALID | by hand; 1.3688 < log 4 = 1.3863, G(½) = 0.0271, G′(½) = −0.3817 |
| Remark 7.1, (8.1), (8.2) | VALID | by hand |
| Proposition 9.1 and the paragraph after it | VALID (wording: Issue 6) | by hand |
| Section 9: (9.1) if |I| is a multiple of the period | VALID | by hand; it is true for every I, see O1 |

## 2. Issues

**Issue 1 (major; a claim that is not proved). Section 1.1, last paragraph, lines 48–49.** "In this paper we show that the inequality with $A=4$ is true for all sums of this type". By the sentence before, "this type" means all sums with frequencies in $(2\pi/d)\Z$. The paper proves the exponent $n-1$ only if the $n$ frequencies lie in a progression with $n$ terms. For $1+e^{it}+e^{iKt}$ ($n=3$) Theorem 1.1 gives the exponent $K$, not $2$. For integer frequencies with gaps only Nazarov's Theorem 1.4 is known to me ($I$ = one period, constant $16e/\pi=13.84$). The abstract and Theorem 1.1 are correct. *Replace the last sentence of the paragraph ("In this paper we show … for every $n$.") by*

```latex
In this paper we show that the inequality with $A=4$ is true, for all measurable sets, if the $n$ frequencies belong to an arithmetic progression with $n$ terms, and we determine the best constant for every $n$. If the frequencies belong to $(2\pi/d)\Z$ but have gaps, then we do not know this. In that case Nazarov \cite[Theorem~1.4]{N2} has $A=\frac{16e}\pi<14$ for intervals $I$ of length $d$.
```

**Issue 2 (minor; false as printed). Section 1.1, line 49.** "For intervals $E$ they are the extremal case." For the supremum and a fixed ratio $|I|/|E|$ this is false for every $n\ge3$ (Proposition H of [L1]; Section 9 of this paper says so), and for fixed $n\ge4$ the best constant for intervals is not known ([L2], after (1.11)). True is the $L^2$ version, and that polynomials give the best absolute constant. *Replacement:*

```latex
For intervals $E$ they give the best absolute constant, which is $4$ \cite[Theorem~1.3]{L2}. (For a fixed ratio $|I|/|E|$ there are worse sums \cite[Proposition~H]{L1}.)
```

**Issue 3 (major; literature, novelty). Section 1.3, "One period", line 120.** "We did not find in the literature an inequality with an explicit good constant for intervals $I$ that are shorter or longer than the period. … The case of short intervals seems to be new". There are two texts on exactly this case, and the paper does not mention them: A. Lukashov, M. A. Aktürk, *Remez type inequality for trigonometric polynomials on an interval*, AIP Conf. Proc. 1470 (2012), 42–44 (abstract: "In this study we give a Remez type inequality for trigonometric polynomials on an interval"), and the thesis of Aktürk (2014), whose abstract speaks of a "Remez-type inequality for trigonometric polynomials on a part of the period which is proved in thesis". I could open only the two abstracts. They do not state the inequality. So for even $N$ and $|I|<2\pi/h$ it is not known to me whether Theorem 1.1, or a sharper bound, is contained there. Somebody should obtain these texts (a library request) before the paper is called final; this matters even more for O1 below. *Replace "We did not find in the literature … and so do the results on products." by*

```latex
For intervals $I$ that are shorter than the period there are a conference paper of Lukashov and Akt\"urk \cite{LA} and a part of the thesis of Akt\"urk \cite{Ak} on inequalities of Remez type for trigonometric polynomials. We know only the abstracts of these texts, and they do not state the constants. So we do not know whether Theorem~\ref{thm:progression} for even $N$ and short intervals is contained in them. For long intervals an inequality with an explicit constant follows from the results on the circle, see Remark~\ref{rem:long}. We did not find the results on products in the literature.
```

New entries for the bibliography:

```latex
\bibitem[Ak]{Ak}
M.~A.~Akt\"urk, \emph{Generalization of the classical polynomial inequalities for several intervals case}, Ph.D. thesis, Fatih University, Istanbul, 2014; no.~382767 of the national thesis center of Turkey.

\bibitem[LA]{LA}
A.~Lukashov and M.~A.~Akt\"urk, \emph{Remez type inequality for trigonometric polynomials on an interval}, AIP Conf. Proc. \textbf{1470} (2012), 42--44, \href{https://doi.org/10.1063/1.4747634}{doi:10.1063/1.4747634}.
```

**Issue 4 (minor; literature). Section 1.3, "General frequencies", line 123.** "Nazarov's constant $316$ is the best one in the literature that we know." The review in zbMATH of M. I. Ganzburg, Constr. Approx. 17 (2001), 275–306, says: "In Section 3, we obtain upper estimates of the constants in Remez-type inequalities for trigonometric and exponential polynomials." STATUS.md lists this paper as not opened and possibly relevant; the reader of the paper should know that too. I could not open it either. *Replace the first sentence by*

```latex
For arbitrary real frequencies Nazarov's constant $316$ is the best one that we have seen. Ganzburg \cite[Section~3]{Ga1} has, according to the review in zbMATH, upper estimates of the constants in inequalities of Remez type for trigonometric and exponential polynomials; we could not consult this paper.
```

```latex
\bibitem[Ga1]{Ga1}
M.~I.~Ganzburg, \emph{Polynomial inequalities on measurable sets and their applications}, Constr. Approx. \textbf{17} (2001), no.~2, 275--306, \href{https://doi.org/10.1007/s003650010020}{doi:10.1007/s003650010020}.
```

(The present label [Ga] should then become [Ga2].)

**Issue 5 (minor; credit). Section 1.3, "One period", line 120.** Nazarov's Theorem 1.4 is stronger than the paper says. It holds for $n$ arbitrary integer frequencies and has the exponent $n-1$. *After "is at most $(32e/b)^N$" insert*

```latex
{} (his theorem holds for arbitrary integer frequencies, with the number of terms minus $1$ in place of $N$)
```

**Issue 6 (minor; too strong). Section 9, paragraph after Proposition 9.1, line 522.** "the extremal sum leaves its maximum point exactly as the polynomial $(1-\frac tT)^N$ does". The proposition gives only the first derivative of $\log|p|$ at $0$ and an upper bound. *Replacement:*

```latex
So, if the best constant is attained, then near its maximum point the extremal sum is at most $(1-\frac tT)^N$, and its modulus has the same derivative there.
```

**Issue 7 (cosmetic). Lemma 3.2, lines 203, 207, 214, and Section 5.2, line 315.** The lemma is stated for "$f$ a constant", but Section 4 uses it when only $|f_k|$ is constant ($a_k=0$). *Write "$|f|$ is constant" in place of "$f$ is constant" in these five places* ("or let $|f|$ be constant", "no condition if $|f|$ is constant", "If $|f|$ is not constant", "If $|f|$ is constant or $\rho(t_0)=0$", "if $|f_k|$ is constant").

**Issue 8 (minor; sheet, lines 33–34 and 128–130).** The blind reconstruction is finished: `n129Q_blind_reconstruction.md`, 10:06 PM PT, level 1, Theorems U and Q PROVED. *Delete the comments "% CHECKS (A)" and "% CHECKS (B)" (three lines). In line 34 write "(hostile audit, valid; blind reconstruction, proved);". Replace line 130 by*

```latex
(Checks of this item: hostile audit, valid; blind reconstruction, proved.)
```

*The same word "CHECKS" occurs in `AUDIT.md` (lines 65, 66, 69, 102, 118), `INTEGRATION.md` (lines 7, 60, and the condition in line 35) and `STATUS.md` (line 33).*

**Issue 9 (minor; sheet, item "Measurable sets" of Section 2, line 72).** The texts of Issues 3 and 4 are missing here as well. *Add at the end of the item*

```latex
For intervals $I$ shorter than the period: A.~Lukashov, M.~A.~Akt\"urk, \emph{Remez type inequality for trigonometric polynomials on an interval}, AIP Conf.\ Proc.\ \textbf{1470} (2012), 42--44, DOI 10.1063/1.4747634, and the thesis of M.~A.~Akt\"urk (Fatih University, 2014); only the abstracts were read, they do not state the inequality. Upper estimates of the constants for trigonometric and exponential polynomials are also in M.~I.~Ganzburg, Constr.\ Approx.\ \textbf{17} (2001), 275--306, DOI 10.1007/s003650010020 (review read).
```

Apart from this the sheet agrees with the paper; I checked every changed line against version 1.1. In particular the item on integer frequencies with gaps is correct there (compare Issue 1).

## 3. Optional improvements

* **O1 (recommended, large): the question (9.1) is answered, and the exact constants are known.** For all sums of Theorem 1.1, all bounded intervals I and all measurable E ⊂ I

  sup_I |p| ≤ T_N(2|I|/|E| − 1) · sup_E |p|,

  that is, the inequality of Remez with the same constant. Moreover, with d = 2π/h, L = |I|, β = |E|, the best constant for given N, h, L, β is T_N(B), where B = sin(π(2L−β)/(2d))/sin(πβ/(2d)) if L ≤ d and β ≥ 2L−d; B = 1/sin(πβ/(2d)) if L ≤ d and β ≤ 2L−d; for L > d there is a similar formula. Complete proof, 5 pages: `n129_AUDIT_paper_1_code/exact_constants.tex` and `.pdf`. Idea: |p| ≤ T_N(cosh g_E), where g_E is the Green function of the complement of E on the circle (Bernstein and Walsh). A reflection of the circle that moves points of E away from the maximum point does not decrease g_E there (polarization, proved in the note with the maximum principle). Finitely many such steps move E to one end of I. The note does not need the theorem of Tikhonov and Yuditskii (L = d); it proves it again.
  *State:* found and written by me during this audit; I checked every step by hand twice, and two independent programs agree (`green_polarization.py`: 5,385 sets; `exact_lp.py`: 4,425 sets, quotients at most 1.00005, equality where the theorem predicts it). **Nobody else has read it.** It needs a hostile audit and a blind reconstruction before it enters the paper or the sheet.
  *Consequence, if confirmed:* it should become the main theorem. Theorem 1.1 follows from it, since T_N(2r−1) < ½(4r)^N. Section 9 loses its first question, Section 1.3 changes (lines 118, 120). The cut circle (Lemma 3.2) is then needed only for the products in Theorem 1.2(b). Theorems 1.2, 1.3 and Proposition 1.4 are not touched. Accessible literature has only L = d. What Lukashov and Aktürk prove for L < d I do not know (Issue 3).
* **O2.** Shorter proof of Theorem 1.2(b): go to the side of t₀ on which E is denser; so one may assume that t₀ is an end point of I. Then m ≤ 1 in Section 6.3, because d ≥ |I|, and |f(t)| ≥ |f(t₀)|·|t−χ|/|I| holds with the usual coordinate t. The cut circle and Lemma 3.2 are then needed only for |I₁| = d. (`simple_proof.py`: 200,000 configurations.)
* **O3.** By the same remark one can take for μ in Theorem 1.3(a) the arcsine law of one part of E, the denser one. Then Jensen's inequality is not needed.
* **O4.** A new preprint should be cited in Section 1.3, "One period": D. V. Gorbachev, S. Yu. Tikhonov, *Remez inequality in L^p*, Hexagon preprint 2612.11544v1, 29 December 2026, https://hexagonmath.org/2612.11544v1. For the full circle they prove that arcs are the extremal sets if both norms are L^p norms, 0 ≤ p ≤ ∞; p = 0 is the geometric mean (their Proposition 1.2). I read the statements. There is no overlap with the theorems of the paper: no intervals shorter or longer than the period, no products, and the left side is not a supremum for p < ∞.
* **O5.** The question on the factor ½ (Section 9): my search over products with N ≤ 6 and arbitrary steps found no counterexample (largest quotient 0.984 for N = 1, 0.940 for N = 2).

## 4. Sources
Opened: Nazarov 1993 (author's file: Theorems 1.4, 1.5), Tikhonov–Yuditskii (arXiv v2), Friedland (arXiv), [L1], [L2] (repository), the introduction and Theorem 1 of Ganzburg 2012 (extract), Gorbachev–Tikhonov 2026 (statements). Not opened: Andrievskii 2002, Remez 1936, Turán 1953, Nazarov 1992 (compared only with the sheet), Ganzburg 2001, Lukashov–Aktürk 2012, thesis of Aktürk 2014.

## 5. Not checked
The reports of the target other than the verdicts, the programs of the integrator, INTEGRATION.md, and the parts of the sheet that did not change.

## 6. Programs
Folder `n129_AUDIT_paper_1_code/`, all outputs in `*_output.txt`: `constants.py` (printed numbers), `lemmas.py` (Lemmas 3.2, 6.1), `attack.py` (Theorems 1.1, 1.2), `logmeans.py` (Lemma 6.2, Theorem 1.3, Proposition 1.4), `simple_proof.py` (O2), `remez_short.py`, `remez_long.py`, `truncated.py` (first experiments on (9.1)), `green_polarization.py`, `exact_lp.py` (O1), and the note `exact_constants.tex`, `.pdf`. All replacement texts of Section 2 for the paper (Issues 1 to 6) were inserted into a copy of `main.tex` in /tmp; it compiles without error, warning or overfull box, 12 pages.

## Log
**1 (first complete reading, by hand).** Sections 1 to 9 read line by line in main.tex. No gap found so far in Sections 2 to 9. Candidates for corrections: Section 1.1 ("all sums of this type"; "For intervals E they are the extremal case"), Section 9 ("exactly as the polynomial").
**2 (constants).** `n129_AUDIT_paper_1_code/constants.py`: all printed numbers recomputed with 40 digits; the example of Theorem 1.3(b) evaluated directly for three values of δ: agrees to 12 digits. All correct.
**3 (attempts to refute).** `lemmas.py`: Lemma 3.2 for 60,000 random configurations (also end points, L = d), no violation; Lemma 6.1(a) exact; Lemma 6.1(b), largest quotient 0.988. `attack.py`: hill climbing over sublevel sets for Theorems 1.1, 1.2(a), 1.2(b), N ≤ 6. One value 1.014 on the coarse grid was a grid artifact (0.994 on a grid of 2 million points). No violation. With arbitrary steps the factor ½ was not violated either (largest quotient 0.984). `logmeans.py`: Lemma 6.2, Theorem 1.3(a), Proposition 1.4 against sets of up to 5 intervals: smallest margin 0.018, no violation.
**4 (sources, 10:20 PM PT).** Opened and compared: Nazarov 1993, author's file (Theorems 1.4 and 1.5); Tikhonov–Yuditskii, arXiv v2 (Theorems 1.1, 1.2); Friedland, arXiv (the quoted sentence is verbatim); the companion papers L1 (Proposition H) and L2 (Theorem 1.3, (1.11), Corollary 1.7) at commit ddd466e5c.
Found, and not mentioned in the paper: A. Lukashov, M. A. Aktürk, "Remez type inequality for trigonometric polynomials on an interval", AIP Conf. Proc. 1470 (2012), 42–44, DOI 10.1063/1.4747634, and the thesis of M. A. Aktürk (Fatih University, 2014, thesis no. 382767), whose abstract announces a "Remez-type inequality for trigonometric polynomials on a part of the period". Section 1.3 says that nothing was found for intervals shorter than the period and that this case "seems to be new". To be decided below.
**5 (10:35 PM PT).** The full texts of the conference paper and of the thesis could not be opened (paywall; the link to the national thesis repository returns "no result found"). The new sheet was compared line by line with the version of commit ddd466e5c.
**6 (the question of Section 9 on the bound of Remez; first version, superseded by 7).** `remez_short.py`, `remez_long.py` (linear programmes, N ≤ 5, |I| from 0.1 to 2.3 periods): no set violates sup_I|p| ≤ T_N(2r−1)·sup_E|p|. I have a proof for |I| ≤ π/h, and a deduction from Tikhonov–Yuditskii for |I| ≥ 2π/h and for |E| ≤ 2|I|−2π/h (Section "Optional", O1). Open remains π/h < |I| < 2π/h with |E| > 2|I|−2π/h; a simple truncated inequality that would settle it is false (`truncated.py`).
**7 (full answer).** O1: full answer to (9.1) found, note written, two independent programs; literature query (Gorbachev–Tikhonov, 29 December 2026, found); replacement texts tested in a copy. 10:45 PM PT, 29 December 2026.

FINAL, 10:45 PM PT, 29 December 2026
