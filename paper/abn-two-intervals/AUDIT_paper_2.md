Curated by Paata Ivanisvili

# N131, paper abn-two-intervals (version 1.1): paper audit 2, independent

**VERDICT: ACCEPT WITH FIXES** (0 fatal, 0 major, 2 minor, 2 cosmetic). No theorem, lemma, constant or proof step is wrong.
main.tex md5 `b19ab0c2fdd0b0bda24941cd290c0699` (version 1.1, 10 pages), read in EX/merge/abn-two-intervals. Started 30 December 2026, 00:00 PT, finished 00:20 PT.
Not opened before the end of this report: AUDIT_paper_1.md, SELFCHECK_writer.md, code_audit1/, n131_*AUDIT*, STATUS.md, CHANGES.md.

## Table of statements

| Statement | Verdict | How it was checked |
|---|---|---|
| Lemma 2.1 (Boole's map) | VALID | signs of A-B at r_j, l_(j+1), of the residues, (a), (b), (c), N = 1: derived again |
| Lemma 3.1 (prolate function) | VALID | commutation computed again; no logarithmic solution at ±c; (a)-(d), lambda < 1, 0 < M < c^2 |
| (4.1), Lemmas 4.1, 4.2, 4.3 | VALID | side of the logarithm, bounds, integration by parts, Plemelj sign, identity 1_I - Phi = D theta |
| Proposition 5.1 (D > 0, new proof) | VALID | see below; also numerically |
| Lemma 6.1, bounds for q_1, q_2 | VALID | log^+ integrals (2 per end point, 2N end points), growth e(c xi) against decay of b_t/b |
| Proposition 6.2 (identity) | VALID | all four functions in (6.3), the products H_1, H_2, H_3, cross term with x_1 <= x_2; numerically to 10^-7 |
| Theorem 1.1 | VALID | (7.1), approximation with equal measure, exchange (E,Sigma) -> (Sigma,-E); one trivial case is not mentioned (issue 3) |
| Corollary 1.3 | VALID | C = 1/(1-rho); 1-lambda_0 ~ 2 sqrt2 pi T^(1/2) e^(-pi T) from the formula of Fuchs; bounded T |
| Lemma 8.1, Theorem 1.2 (equality) | VALID | bathtub step, tau > 0, limit of theta at a pole, Titchmarsh, c' = c |
| Sections 1.1-1.4, abstract | VALID WITH FIXES | issues 1, 2, 4 |
| Sheet N131, item and proof on two intervals | VALID | all five steps, also the older version of Step 3 (Cauchy-Schwarz); numbers 0.134, 2b/(a+b) |

## Section 5 in detail

1. Outside I: (5.1) is an identity; |b_t| < |b_infinity| is strict, since Psi > 0 on I and e(cy') is not constant. Right.
2. (5.2) and the parity of R, S follow from Re b_t = (1/lambda - 1)X and b_t(-conj z) = conj b_t(z). Right.
3. Step 1. Both sides of the equation for e(-ty) are 4 pi i t y u - 4 pi^2(beta^2 t^2 + c^2 y^2 - t^2 y^2)u. The only boundary term is -c^2 psi(0) d_t u(0,y) = 2 pi i c^2 psi(0) y. For b_t there is none: c^2 - t^2 vanishes at c, and e(-ty) decays for Im y < 0; the equation passes to (-beta,beta) by Lemma 4.1. Right.
4. Step 2. Z = -i delta on (-beta,beta), so Q delta = 2 pi(1-lambda)c^2 psi(0) y. With y = -is/2pi one has d/dy = 2 pi i d/ds and beta^2 - y^2 = (omega^2+s^2)/4 pi^2, which gives (5.6) with the sign of the paper; Y'(0) = -delta'(0)/2 pi. At a positive maximum the left side of (5.6) is (omega^2+s_0^2)Y'' <= 0, the right side is > 0; a positive value forces such a maximum, since Y(0) = 0 and Y -> 0. If Y'(0) = 0, then Y''(0) = 0 and omega^2 Y'''(0) = (1-lambda)c^2 psi(0) > 0, a contradiction. Right.
5. Step 3. G' = (Q delta)X - delta(Q X), the terms with the potential cancel; G(0) = beta^2 delta'(0)X(0) > 0. So delta/X increases from 0. Right. The point y = 0 (where S = 0) is treated separately: D(0) = 1-lambda.

**Own numerical tests** (programs in `n131_paper_audit2_code/`): the identity (6.2) for Sigma with 1, 2, 3 components and x_2-x_1 = 0, 0.3, 0.5, 1.2 (both sides agree to 3e-8); D > 0 for four pairs (c,beta); Y < 0, (5.6), delta/X increasing; Theorem 1.1 for 1500 random pairs (Sigma with up to 4 components) and for Sigma optimized by iteration (24 starts): no violation.

## Issues (line numbers of main.tex; the texts were compiled in a copy: 10 pages, no warnings)

**1 (minor). Abstract, line 39, last three sentences.** (a) The proof is not "one identity" only: it also needs the positivity of the density (Section 5) and an approximation. (b) The identity and Boole's map are for finite unions Sigma. (c) "of the two intervals" can be read as the two parts of E; the pair J, I is meant. Replace "The proof consists of one identity. It writes ... onto one interval." by
```latex
The main step is an identity for finite unions $\Sigma$ of intervals. It writes $\norm{P_IP_J}^2\norm f^2-\int_\Sigma\abs{\hat f}^2$, for functions $f$ that vanish outside $E$, as the integral of a square with a positive density. The density comes from the prolate spheroidal function of the pair $J,I$, and the set $\Sigma$ enters through a rational map of Boole that sends $\Sigma$ onto the interval $I$.
```
**2 (minor). Section 1.4, line 104, last two sentences.** The assertion that the exponent can be lowered for two distant intervals of equal length has neither a proof nor a reference in the paper. It is proved on the sheet N131 (item "Separated pieces"). Replace "This needs other tools; we do not prove it here, and we do not use it." by
```latex
This needs other tools (see the problem sheet N131 of this project, ``Separated pieces''); we do not prove it here, and we do not use it.
```
**3 (cosmetic). Section 7, line 388.** The proof of the second statement treats two intervals without common inner points only. Insert after "This gives the second statement."
```latex
(If two intervals of equal length have common inner points, then $E$ is an interval, and we use its two halves.)
```
**4 (cosmetic). Section 1.1, line 51.** The strict inequality "< 1" for arbitrary sets of finite measure is a theorem and needs a reference. Replace the sentence "Here $L^2(E)$ is the space of the functions in $L^2(\R)$ that vanish outside $E$." by
```latex
Here $L^2(E)$ is the space of the functions in $L^2(\R)$ that vanish outside $E$; the last inequality is the theorem of Amrein and Berthier \cite{AB}.
```

## Credits and quotations

Opened: arXiv:2607.19192 (Theorem 1.1 and its history as described; circle first, then a limit), arXiv:2307.04558 v1 and v2 (Theorem 1.4 of v2 needs |W| diam(T) <= 1; the note on the revised version says that the lemma of v1 is false), arXiv:2610.01299 (equality characterization (3); "that adaptation is not reproduced here"), arXiv:2406.14921 (Theorem 3), Donoho-Stark 1989 (scan: Theorem 10 on p. 920, Conjecture 1 and the remark on Daubechies on p. 921, the bound 0.8 announced there). All statements of the paper about them are right. All bibliographic data with a DOI agree with Crossref. The description of [CLM] agrees with its abstract. [Iv]: 8 log 2 and the factor e^(eta|E||Sigma|) agree with that paper.
Not opened: [N93] (the numbers 130, 66 and Section 2.2 agree with the quotations in the project's paper abn-constant), [SW], [Let], [Boo], [DS2], [Fuc], [Sle], [SP], [Tit]. A short search found no earlier statement for two separated intervals and an arbitrary second set.

## Form

First page, pdfauthor, acknowledgments sentence right; no other company or product names, no e-mail addresses, no undefined references. `code/check_formulas.py` was run: same output. On the sheet only the status line 139 has to be changed.

## Optional

1. Section 5, Step 1, last sentence ("Hence QR = 0 on (-beta,beta)") is not used any more in version 1.1 and can be deleted.
2. Proposition 6.2: "Let Sigma be a finite union of bounded intervals" - say "as in Lemma 2.1" (disjoint closed intervals); the general case differs by a finite set.
