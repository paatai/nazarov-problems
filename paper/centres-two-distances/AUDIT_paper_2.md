Curated by Paata Ivanisvili

# N121: paper audit 2 of paper/centres-two-distances (draft 0.1, 16 pages)

**Verdict: ACCEPT WITH FIXES.** Fatal 0, major 0, minor 5 (three credits, one use of a computation that is not mentioned, one wording), cosmetic 3. All theorems, lemmas, proofs and constants are correct as printed. I found no gap.
main.tex read: md5 ff4240fe5f7b2bd0ad9c0fcb5cd930c2 (commit 9614eba4a; the copy in integration/n121v3 is identical); main.pdf md5 b759785ee15e7a090b4219636f53b8a7.
Started 30 December 2026, 04:55 PT; finished 05:16 PT. The report of auditor 1 was not opened. No git write command. Programs: `n121_AUDIT_paper_td_2_code/`.

## The first points of the task

- **Lemma 3.2 (new proof): correct**, also if L has a smaller dimension or is a point.
- **Proposition 5.1 (new form of the proof): correct**; the three estimates (i)-(iii) and the pointwise inequality (5.6) were derived again; 4 million random samples of (5.6) before the absorption of h: no violation.
- **beta_d < d/(d+1): correct**, with the case of equality. This bound has also passed the two checks of the constructor's second text in the meantime: VALID (`n121_T67_BO2_audit_hostile.md`, Section 1) and PROVED, level 1 (`n121_T67_BO2_blind_reconstruction.md`, Section 1).
- **(1/sqrt 2)(1-4/d)+O(d^(-3/2)): correct**; the lower bound holds without an error term for d >= 4.
- **Extremal bodies (Theorem 4 and the last remark of Section 6): correct.** The abstract says a little too much (correction 5).
- **Credits:** corrections 1, 3, 4.

## Statements

| Statement | Verdict | What was checked |
|---|---|---|
| Theorem 1, d >= 8 (Section 2) | VALID | every step; all numbers recomputed with an own program (25 digits) |
| Theorem 1, 3 <= d <= 7, and sharpness | VALID (quoted) | [High, Theorem 5(a), (b)]; both audits of [High] are finished, they change no theorem and no number of a theorem |
| (2.1)-(2.5), Lemmas 2.1, 2.2, 2.3 | VALID | signs, both cases of the end point; the closest case is m = 7 in 2.2(b): 1.7363 > 1.7321 |
| Proposition 2.4 | VALID | reflection, rotations, the point -e, fixed kappa, the mean (W/2) gamma_d |
| Lemma 2.5 (Steinhagen with the position of i) | VALID | three cases of parity; 4000 random configurations: largest quotient 0.956 |
| Lemmas 2.6, 2.7, 2.8 | VALID | closest case d = 10: 0.5105 < 0.5241 |
| Lemma 3.1, (3.1) | VALID | degree and area formula; 400 random polytopes with quadratic weights: smallest mean 0.16 > 0 |
| Lemma 3.2, (3.2) | VALID | see above |
| Theorem 2; (4.3), (4.4); Remark 4.1 | VALID | own values of the wedges: 0.52573, 0.64215, 0.71571, 0.76517 |
| Proposition 5.1, (5.1)-(5.9) | VALID | see above |
| Theorem 3(a), (b) | VALID | (5.10), (5.11), Theta >= 4, number of contact points |
| Theorem 3(c) | VALID WITH FIX | correction 2: d = 4 uses a computer-assisted theorem |
| Theorem 4(a), (b), (c); (6.1)-(6.3); remark | VALID | constant (d-1)/(d+3), first variation |
| Section 7.1 (experiments) | VALID | own maximization over alpha and psi: 0.52747, 0.64306, 0.71627, 0.76554. The experiments with point clouds were not repeated |
| Abstract, Sections 1.1-1.4, 7.2 | VALID WITH FIX | corrections 1-5 |
| References | VALID | Crossref and arXiv: Dut, DK, NRY, MRTY, Sch, Sco, Ste; full text: Egg, NRY, MRTY |

## Corrections (numbered; every old text occurs exactly once in main.tex)
All of them together were applied to a copy (`n121_AUDIT_paper_td_2_code/fix.py main.tex new.tex`): 16 pages, no undefined reference, no overfull box.

**1** (minor, credit; Section 5, first lines; Section 3, after Lemma 3.1). The paper does not say that the plan of the proof of Theorem 3(a), (b) is the one of [Five, Section 8] (contact points with weights, inequality (5.1) = Lemma 8.4(b) there, the set I, quadratic weights), and that Lemma 3.1 has two forerunners there (Lemma 8.2 for the volume, Lemma 2.3 for polytopes).

*1a, line 569.* Old:
```latex
In this section we prove Theorem~\ref{t:D}. The letter $C$ denotes positive absolute constants that may change from line to line.
```
New:
```latex
In this section we prove Theorem~\ref{t:D}. The proof of the upper bound in (a) and the proof of (b) follow the plan of \cite[Section~8]{Five}, where the same statements are proved for $g$ in place of $b$: contact points with weights, the inequality \eqref{e:N} (it is \cite[Lemma~8.4(b)]{Five}; we give another proof), contact points of small height, a field with quadratic weights, and one inequality for the means. Lemma~\ref{l:div} replaces \cite[Lemma~8.2]{Five}, which is the analogous inequality for the volume. The normalization of the weights and the pointwise inequality \eqref{e:point} are different here. The letter $C$ denotes positive absolute constants that may change from line to line.
```

*1b, line 469.* Old:
```latex
For a smooth boundary the lemma follows from the divergence theorem on $\partial K$, since the mean curvature is nonnegative. We also use
```
New:
```latex
For a smooth boundary the lemma follows from the divergence theorem on $\partial K$, since the mean curvature is nonnegative. For polytopes and for the fields $(h_K(u)-\ip xu)(x-Nx)$, where $u$ is a unit vector and $N$ is a symmetric matrix with $NK\subset K$, the inequality is \cite[Lemma~2.3]{Five}. We also use
```

**2** (minor, use of a computation; Section 1.3; Section 5.3; reference [N121]). Theorem 3(c) for d = 4 uses Delta_3 = c_3/2. The only proof of this contains a rigorous computation ([Five], remark on dimension three; targets/centroid-circumcentre-diameter/AUDIT.md). The paper does not say it, and Section 5.3 uses the equality without a reference.

*2a, line 97.* Old:
```latex
Then $\Delta_n\ge\frac12c_n$; for $n=2$ Eggleston \cite{Egg} and for $n=3$ \cite{N121} proved $\Delta_n=\frac12c_n$, and $\Delta_n>\frac1{\sqrt2}\cdot\frac{n-1}{n+3}$ for $n\ge3$ \cite[Theorem~4]{Five}.
```
New:
```latex
Then $\Delta_n\ge\frac12c_n$, and $\Delta_n>\frac1{\sqrt2}\cdot\frac{n-1}{n+3}$ for $n\ge3$ \cite[Theorem~4]{Five}. Eggleston \cite{Egg} proved $\Delta_2=\frac12c_2$. We also have $\Delta_3=\frac12c_3$; the proof in \cite{N121} contains a rigorous computation. In this paper the value of $\Delta_3$ is used only in Theorem~\ref{t:D}(c) for $d=4$.
```

*2b, line 712.* Old:
```latex
By \eqref{e:halfc} $\beta_d'>\frac12c_{d-1}$, and $\Delta_{d-1}=\frac12c_{d-1}$. Let $K_j$ be
```
New:
```latex
By \eqref{e:halfc} $\beta_d'>\frac12c_{d-1}$, and $\Delta_{d-1}=\frac12c_{d-1}$ by \cite{Egg} for $d=3$ and by \cite{N121} for $d=4$. Let $K_j$ be
```

*2c, line 820.* Old:
```latex
problem sheet N121 of a collection of open problems found in the papers of F.~Nazarov, December 2026.
```
New:
```latex
problem sheet N121 of a collection of open problems found in the papers of F.~Nazarov, December 2026. The proof of $\Delta_3=\frac12c_3$ is in the folder \texttt{targets/centroid-circumcentre-diameter} of the collection.
```

**3** (minor, credit; Section 1.2, last paragraph; references). The upper bound for s, i and the mean width is McMullen's (1984); [Five, Section 1.7] says so, this paper does not. Data checked with Crossref.

*3a, line 85.* Old:
```latex
For the width in a given direction and for the mean width the sharp constants for $s$ and $i$ are in \cite{Five}.
```
New:
```latex
For the width in a given direction and for the mean width the sharp constants for $s$ and $i$ are in \cite{Five}; for the mean width the inequality $|s-i|\le\wb(K)/(2\gamma_d)$, where $\gamma_d$ is the mean width of a segment of length $1$, follows from a theorem of McMullen \cite{McM}.
```

*3b, line 822.* Old:
```latex
\bibitem{MRTY}
```
New:
```latex
\bibitem{McM}
P. McMullen, \emph{The Hausdorff distance between compact convex sets}, Mathematika \textbf{31} (1984), no.~1, 76--82, DOI 10.1112/S0025579300010676.

\bibitem{MRTY}
```

**4** (minor, credit; Section 1.3, after Theorem 2). The limits of beta_d and beta'_d were known from [High, Theorem 6(c)]; only the bounds from [Five] are mentioned.

*4, line 109.* Old:
```latex
The bounds $c_{d-1}\le\beta_d\le1-\frac1{2d}$ are in \cite[Section~10]{Five}.
```
New:
```latex
The bounds $c_{d-1}\le\beta_d\le1-\frac1{2d}$ are in \cite[Section~10]{Five}, and the limits $\beta_d\to1$ and $\beta_d'\to\frac1{\sqrt2}$ for $d\to\infty$ are in \cite[Theorem~6(c)]{High}.
```

**5** (minor, wording; Abstract; sentence before Theorem 4). Theorem 4 gives necessary conditions on the lower side of an extremal body. It does not describe the extremal bodies; Section 7 says that they are not known.

*5a, line 46.* Old:
```latex
The constant $\beta_d$ is attained, and we describe the bodies for which this happens.
```
New:
```latex
The constant $\beta_d$ is attained, and we prove some properties of the bodies for which this happens.
```

*5b, line 123.* Old:
```latex
The last theorem describes the bodies for which $\beta_d$ is attained.
```
New:
```latex
The last theorem contains some properties of the bodies for which $\beta_d$ is attained.
```

**6** (cosmetic; last remark of Section 2). The sentence is true for the part that is proved here (d >= 8). Lemma 2.7 also contains an explicit number.

*6, line 446.* Old:
```latex
The proof needs no computer; the explicit numbers in Lemmas \ref{l:loc} and~\ref{l:num} are elementary.
```
New:
```latex
The proof for $d\ge8$ needs no computer; the explicit numbers in Lemmas \ref{l:loc}, \ref{l:diff} and~\ref{l:num} are elementary. (For $3\le d\le7$ the proof in \cite{High} uses three digits of the numbers $\cE_m$ and $\cE_m'$, $2\le m\le7$.)
```

**7** (cosmetic; Section 1.3, definition of c_n). Uniqueness of the solution and the asymptotics (used in Section 4.3) have no reference.

*7a, line 89.* Old:
```latex
For $n\ge2$ let $c_n$ be the only solution $\gamma\in(0,\frac n{n+1})$ of
```
New:
```latex
For $n\ge2$ let $c_n$ be the only solution $\gamma\in(0,\frac n{n+1})$ (see \cite[Section~6.1]{Five}) of
```

*7b, line 97.* Old:
```latex
and $c_n=1-\frac{1+o(1)}n$ as $n\to\infty$. Let $\Delta_n$
```
New:
```latex
and $c_n=1-\frac{1+o(1)}n$ as $n\to\infty$ \cite[Section~6.1]{Five}. Let $\Delta_n$
```

**8** (cosmetic; table in Section 7.1). 5/6 and 6/7 are printed as 0.834 and 0.858 (rounded up without a word), the other rows are rounded down.

*8, line 780.* Old:
```latex
upper bound $\frac d{d+1}$&$0.750$&$0.800$&$0.834$&$0.858$
```
New:
```latex
upper bound $\frac d{d+1}$&$0.75$&$0.8$&$0.833\ldots$&$0.857\ldots$
```

## Sheet N121 and other files (for the integrator)

The sheet (commit 9614eba4a) agrees with the paper: Theorem G(b), (c) = Theorem 1; Theorem I(a), (b), (c), (d) = Theorems 2, 3(a) and (b), 3(c), 4; Table 2, rows s, i and c(bd K), o; 0.525 < beta_3 < 3/4; 0.262 < beta'_3 < 0.460. Two changes:

**S1** (minor; `problem.tex`, line 480; the same point as correction 2). Old: `Its proofs do not use a computer.` New: `Its proofs do not use a computer, except that part (c) for $d=4$ uses Theorem~\ref{t:go}(e).`

**S2** (same line, after both paper audits are merged). Old: `it was read by one more person.` New: `it was also checked twice (one reader went through it line by line, another reader, who knew only the statement, proved it).` Old: `These variants have to be checked in the paper audit; the proofs that were checked are in the folders named below.` New: `These variants were checked in two independent paper audits; the older proofs are in the folders named below.`

**S3** (`targets/centres-boundary-circumcentre/AUDIT.md`, line 17). Old: `All proofs are without a computer.` New: `All proofs are without a computer, except that Theorem 3 for d = 4 uses Δ_3 = ½c_3 (target centroid-circumcentre-diameter, with a rigorous computation).`

**S4** (records). AUDIT.md of this target and STATUS.md of the paper name the file `constructor_A2.md`; it is not in the folder. The text is `EX/n121_BO2_audit_version.md` (same md5, 9a4303f6...). STATUS.md, item 0, can now give the results of the two checks (see above).

## Optional improvements

1. Section 4.1 uses only that 0 is in K and K is in B(0,1). So |b-q| < (d/(d+1))R' for every ball B(q,R') that contains K and has its centre q in K. One sentence.
2. After Theorem 2: with Linhart's inequality, |b-o| < d/(2(d+1)gamma_d) times the mean width. Table 2 of the sheet refers to "P5.2" for this.
3. The second term, beta_d = 1-1/d-((9/8)^(1/3)+o(1))d^(-4/3) (Theorem 6 of the second text), has passed both checks too. It could be added to the paper; Section 7.2 could name it.
4. Section 1.2: for the circumradius and m = 3 the value E_3 is a conjecture of Durocher (thesis, 2006), proved in [High].
5. Abstract: say that for d <= 7 the constants for s and i are in a companion paper.
6. Jung's theorem is used without a reference (lines 121 and 580): H. W. E. Jung, J. reine angew. Math. 123 (1901), 241-257, DOI 10.1515/crll.1901.123.241.
7. Section 3: the integrated form of the formula before (3.2) is [Five, (2.6)].
8. Final version: a fixed date in place of \today.

## Not checked

- The proofs behind the quoted theorems: [High, Theorem 5(b)], [Five, Theorems 2 and 4], Delta_3 = c_3/2 in [N121]. (The proof of [High, Theorem 4] was read again.) They have their own audits.
- Not opened: [CFG], [Dut] (abstract only: the constant 0.4278 and its sharpness agree), [DK], [Sco], [Ste], [Sch]. Opened: [Egg] (0.2140 times the diameter, best possible), [NRY] (the sentence at the end agrees), [MRTY] (Theorem 1.1 agrees).
- Novelty: two searches on 30 December 2026 found no earlier result for the two pairs. This is evidence only.

## Notes of the derivation

### Step 1: Section 2 (Theorem 1), derived again
- (2.1), (2.3), (2.4): correct (jump terms at the angles cancel; (1+cos a)/2 = cos^2(a/2)). Lemma 2.1: Phi'' + Phi = -omega_m, Phi >= 0 on both parts (theta < pi in both cases), rho = Phi'(alpha) >= 0, sign of the last integral correct. (2.5) correct.
- Lemma 2.2: interval [pi/3, pi/2]: derivative >= pi/3 - 1 > 0, value 2pi/(3 sqrt 3) = 1.2092; point pi/4: threshold (1+sqrt 2)/2; first crossing: 0.577+1.449-1.155 > 0. (b): 1.7363 > sqrt 3 = 1.7321, m = 7 is the critical case. Correct.
- Lemma 2.3: F = int_0^alpha cos + mu([alpha, abar]) exactly. Correct.
- Proposition 2.4: Step 1 (reflection), Step 2 (loss (1-tau)/2, then (1+tau)/2 <= 1), Step 3 (M_kappa is a convex body of revolution in v^perp, weight d|x'|^2/m with mean 1), Step 4 (signs of omega_m on the three intervals), Step 5 (mean W gamma_d/2): correct.
- Lemma 2.5: all three parity cases and the comparison with S_d, T_d for n <= d+1: correct. Lemma 2.6: polynomials 1/4 against 5/16: correct. Lemma 2.7: coupling, jump 1+cos alpha, 4 sin(pi/8) tan(pi/8) = 0.63405: correct; second part tan^2 < 1/3.
- Lemma 2.8: recomputed by hand: g_d < 0.82919; second inequality 0.3416 against 99/384 and 96/294; table: d = 9: 0.17898, 0.44768, 0.5047; d = 10: 0.17798, 0.51045, 0.5241; d = 12: 0.18253, 0.47293, 0.5149; d = 8: 0.17472, 0.5746, 0.8904. Correct if E_7(pi/4) > 1.4107, E_9(pi/4) > 1.4730 (checked by program below).
- End of the proof: both cases r > E_+ - E and r <= E_+ - E, correct.
- Own program (mpmath, 25 digits), m = 7..13: E_7 = 1.41101, E_8 = 1.44480, E_9 = 1.47422, E'_7 = 0.77703, E'_8 = 0.79366, E'_9 = 0.80757; E_7(pi/4) = 1.41075, E_9(pi/4) = 1.473009; J(5) = 1.26835, J(6) = 1.30835; Lemmas 2.3, 2.7 and 2.8 hold for d = 8..13 with the true values; c_2, ..., c_5 as printed. All printed numbers of Sections 1.2, 1.3 and 2 are correct.

### Step 2: Section 3 and Section 4, derived again
- Lemma 3.1: f_eps(x) is not in int K (x is a convex combination of f_eps(x) and a point of K); nearest-point map is 1-Lipschitz, degree 1, area formula for Lipschitz maps: correct. (3.1) correct.
- **Lemma 3.2 (new proof): correct.** Cauchy's formula with f = 1 and f(x) = x gives (3.2); b_u in K, m <= 1/gamma_d; Q_u is injective on the orthogonal complement of u if <u,n> is not 0, so Q_u maps the uniform measure on P_uK to the uniform measure on Q_uK, and the midpoints of the chords have the same image; |Q_u x - x| <= delta_j/eta; the convergence Q_uK_j -> L is uniform; o(L) in L. Also correct if dim L < d-1 or L is a point.
- **Upper bound beta_d < d/(d+1): correct.** Field u(x)x with p_1 = 0 in K; div = (d+1)u-1+<x,nu>^2; E<x,nu>^2 <= E<x,nu> <= varsigma; minimum at varsigma = 1/(d+1); equality forces |x-b| = 1/(d+1) on the whole boundary, a ball with R = 1/(d+1). The strict inequality for beta_d needs that it is attained; this is shown in Section 4.3.
- Lower bound: f concave (q(1-q) <= 1-q^2), K_eps convex, o = 0, R = 1, diam = 2; (4.3) with omega; both integrals over [0, eta] correct; first line O(eps^n), second line of order eps^(n-1), J > 0. Correct. Attained: Lemma 3.2 excludes dim L < d; weak convergence of the surface measures. Correct.
- Own evaluation of the wedge formula: 0.525731, 0.642151, 0.715709, 0.765171 for the four pairs in Remark 4.1 (they are also the best wedges on a grid with step 0.01); with eta = (n+1)c_n/n the height of b is above c_{d-1} for eps = 0.05, 0.02, 0.01 and tends to it. Correct.

### Step 3: Section 5 (Theorem 3), derived again
- Step 1: (5.1): largest eigenvalue, brackets >= 0 with mean eps: correct. y_j >= -C/d, sum over j not in I at most C d^(-1/2): correct.
- Step 2: (5.3), (5.4) with kappa = 2/delta: correct. h^2 <= C d^(-1/2) a_*, B^2 <= A, t >= h^2-h >= -|h|, A <= 1+2t: correct.
- Step 3: G continuous (1/11 = 11/121), constant 16, tG <= 1. The three cases: 1/t+kappa t >= 2 sqrt(kappa); 4-12|h| with 4 > 1+2 sqrt 2; 11 kappa >= 1+2 sqrt(kappa) at kappa = 1/6 is 1.8333 > 1.8165 (close, correct). 12|h| is absorbed by kappa a_*. Correct.
- Step 4: coefficients >= 0 and Lipschitz, p_j in K; (i) (d-1)A-dB+..., three sums <= 2 sqrt(eps A) each; (ii) sign of <x,nu>, |V| <= 2A; (iii) grad t = (d/2) sum lambda_j (H_j-1)p_j; A <= 45 where G or its gradient is not 0; E zeta <= xi. **Proposition 5.1 (new form of the proof): correct.**
- (a): delta <= 10+O(1/d), xi < 5; expansion of beta/D; Theta >= 4 by the inequality of the means, equality only for delta = 2. **Asymptotics (1/sqrt 2)(1-4/d)+O(d^(-3/2)): correct**, the lower bound holds without error term for d >= 4. (b): trace 1, eigenvalues <= delta/d, N >= d/delta. (c): correct.

### Step 4: Section 6 (Theorem 4), derived again
- (6.2) from the divergence theorem on Q_t (outer normal -n on Sigma_t): correct. (b): |Q_t| <= (2t/tau)a_t, |Sigma_t| <= C_1 a_t, 2a_t <= (2 I_t (C_1 a_t+I_t))^(1/2), contradiction with mu I_t <= (2t/tau)a_t: correct. (a): |grad u|^2 >= <grad u,z>/2, divergence of (t-u)z, (d-1)/4 (beta-p_v) <= p_v: correct; at most d+1 points by Caratheodory: correct. (c): correct, P is not empty by (a).
- Last remark of Section 6: first variation -int f[(d-1)(x_v-beta)+x_v]: correct.

### Step 5: quotations
- [High] (draft, md5 ca0748e5...): Theorem 4 = (1.2), equality case, limits; Theorem 5(a) sharpness and monotonicity, 5(b) d = 3..7; conjecture in the last remark of its Section 8; proof of Lemma 8.1; Table 2 (s,i: width 1, mean width 1/(2 gamma_d)); (1/2pi)S_d r < r only for d <= 9: all agree. Proof of Theorem 4 there read again: no gap.
- [Five] (final, md5 bb94205b...): Theorem 2 (strict for d >= 3, so c_d is not attained), Theorem 4(a) with (d-1)/(d+3), 4(b), 4(c), Delta_3 = c_3/2 in the remark on dimension three with [N121], Section 10 (1-1/(2d) and c_{d-1}): all agree.
- [Five]: definition of c_n (existence of exactly one solution, asymptotics) as quoted. [Plane] (final, md5 35afe175...), Theorem 1: beta_2 = 0.38900..., beta'_2 = beta_2/2, arcs of catenaries: agree.
- *Credit:* the scheme of Section 5 (contact points with weights, the matrix inequality (5.1), the set I of the contact points of small height, quadratic weights, one inequality for the mean) is that of [Five, Section 8]: Lemma 8.2 (volume version of Lemma 3.1), Lemma 8.4(b) = (5.1), Proposition 8.5. The paper does not say this. See correction 1.
- Build: three runs, 16 pages, no undefined reference, no overfull or underfull box, text identical with the PDF in the repository; title, author, pdfauthor, acknowledgments sentence correct; no other product or company name, no e-mail address.
