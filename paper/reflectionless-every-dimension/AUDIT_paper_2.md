Curated by Paata Ivanisvili

**Verdict: ACCEPT WITH FIXES.** Fatal 0, major 0, minor 3 (credit for the two positive kernels; bounds at the three ends missing in the text; README commands), cosmetic 2. All statements are true as printed. All fixes are written out in Section 2.
main.tex md5 7c068cbb604417331f6dca51b62120c7 (18 pages). Started 30 December 2026, 20:10 PT, finished 21:58 PT.

# Paper audit 2: "Non-existence of reflectionless measures for the s-Riesz transform in every dimension when 1 < s <= 7/5" (N052(a), N047)

The report of auditor 1 is not read. Order of reading: Section 8 and the programs, 7, 6, 5, 4, 2, 3, then introduction and formal points.

## 1. Table of statements
| Statement | Verdict | Remark |
|---|---|---|
| Thm 1.3, Thm 1.4 | VALID | given the quoted theorems and Prop. 8.1 |
| Prop. 2.2, Lemmas 2.4, 2.6 | VALID | every d >= 3; quotations of [CI] compared |
| Thm 3.5; Lemmas 3.9, 3.10, 3.11 | VALID | every d >= 3; issue 5 (a letter) |
| Lemma 4.5, Lemma 4.15, (4.4) to (4.16) | VALID | all lambda with (4.2), cases (I), (II), (III) |
| Lemmas 5.3, 5.5, 5.8, (5.10) | VALID | credit: issue 1 |
| Lemmas 6.2, 6.8, Prop. 6.11 | VALID | |
| Lemma 7.6, Prop. 7.9, Lemma 7.10 | VALID | uniform for eps -> 0, also for s = 4/3 |
| Prop. 8.1, table in 8.2 | VALID (computer-assisted) | issue 2: bounds at the three ends are not in the text |
| Lemma 9.1 | VALID | |

## 2. Issues (fatal 0, major 0, minor 3, cosmetic 2)
**1. minor (credit). Sections 1.4 and 5.** The two positive kernels are presented without a source, but special cases are known. (a) By (4.14) and (5.4) with l = 0 and k = 0 the form of K_0 is the form Q_x of [CI, Theorem 7]; its part (c) gives the positivity for s <= 3 (that is p <= 2) in every dimension N > s'. The paper [MR] says this about its own form. (b) For tau = 0, b = lambda Lemma 5.8 says that (|y|^{-a}+|z|^{-a})|y-z|^{-a}, a = 2 lambda <= 2, is positive definite. This is the weighted positivity of (-Delta)^{N/2-lambda} of Eilertsen (2000 for N/2-1 <= N/2-lambda < N/2; 2001: necessary and sufficient condition). Other papers of the project quote him. New here: one short proof for all dimensions, and the use of additional dimensions.
- (1a) line 91. Old:
```latex
on lines parallel to the real axis (Section~\ref{s:pos}).
```
  New:
```latex
on lines parallel to the real axis (Section~\ref{s:pos}). Special cases are known: the positivity of the first part of $\cA$ is contained in \cite[Theorem~7]{CI}, and that of the second part is, for powers of $|y|$, the weighted positivity of fractional powers of the Laplace operator, due to Eilertsen \cite{Eil00,Eil01}.
```
- (1b) line 453. Old:
```latex
The two parts of $\cA$ are positive in all dimensions.
```
  New:
```latex
The two parts of $\cA$ are positive in all dimensions. This is partly known. For $p=\frac{s+1}2$, $N>2q+1$ and measures with bounded densities Lemma~\ref{l:K0} is contained in \cite[Theorem~7]{CI}: by \eqref{e:Q} and \eqref{e:split} with $\ell=0$ and without potentials, $\iint K_0\dd\nu\dd\nu$ is the form $Q_{e_1}(\nu)$ there. For $\tau=0$ and $N>2\lambda$ Lemma~\ref{l:pot} is the weighted positivity of $(-\Delta)^{N/2-\lambda}$, which was proved by Eilertsen \cite{Eil00,Eil01}. The proofs there use spherical harmonics; we give short proofs that treat all dimensions at once.
```
- (1c) line 846. Old:
```latex
\bibitem{BC}
```
  New:
```latex
\bibitem{Eil00}
S.~Eilertsen, \emph{On weighted positivity and the Wiener regularity of a boundary point for the fractional Laplacian}, Ark. Mat. \textbf{38} (2000), no.~1, 53--75.

\bibitem{Eil01}
S.~Eilertsen, \emph{On weighted fractional integral inequalities}, J. Funct. Anal. \textbf{185} (2001), no.~1, 342--366.

\bibitem{BC}
```

**2. minor (a part of the proof that is not in the text). Sections 8.4, 8.5.** The programs treat the three ends with error constants that were derived by hand. The paper neither states them nor says where they are derived; so a reader cannot check this part of Prop. 8.1. I derived the constants of the first program (modes X, I, O) and of the second one; they are right. The new text gives the main bounds (tested at random points, and in 40 digits where rounding matters).
- (2a) line 792. Old:
```latex
explicit constants are used for the errors in Lemma~\ref{l:ends}. For the periodic function \eqref{e:Fper} it is sufficient to consider one period.
```
  New:
```latex
the errors in Lemma~\ref{l:ends} are bounded as follows. For the periodic function \eqref{e:Fper} it is sufficient to consider one period.

\emph{Near $e_1$.} Let $t=|y-e_1|$, and let $B(y)$ be the sum of the coefficients of $X^{-p}$ in $S_j(y)$. By \eqref{e:canc} $B(e_1)=0$. So $X^{q-p}|B|\le t^{3-2s}(b_1+tb_2)$, where $b_1$, $b_2$ are bounds for the derivatives of $B$ with respect to $y_1$ and $\vr^2$ on the square. The other terms of $X^qS_j-L_1$ are enclosed on the square; they have the factors $t^{3-s}$ and, for the term with $\kappa_1$, $t^{s-1}$.

\emph{Near infinity.} For a ring $\zeta$ let $u=|\zeta|/|y|$, $v=1/|y|$ and $a=2u+u^2+2v+v^2$. Then $|D^2/|y|^2-1|\le2u+u^2$ and $|X/|y|^2-1|\le2v+v^2$, and by \eqref{e:canc} the terms of $2|y|^{2q}K_0(y,\zeta)$ with the factor $T^{-p}$ are together at most $T^{-p}\bigl(0.605\,(a+(u+v)^2)+0.55\,n_0a\bigr)$, if $u,v\le10^{-3}$. The other terms are small one by one.

\emph{Near $0$.} Let $|y|\le2^{-29}$ and $h\le10^{-3}$, and let $\Lambda$ be a Lipschitz constant of $k$ near $0$. In case (A) $|2\cA(y,(0,h))-\omega(y,h)|\le(15.1+2\Lambda)D^{1-2q}+2.05\,\frac{1-q}q$. In case (B) $|2K_0(y,(0,h))|\le1.1\,(2p+\frac pq)D^{-2q}+2.1\,\frac{1-q}q$ and $|k(y)+k(0,h)-2k(0)|\le2\Lambda D$. The sums over the rings of the tail, and the rings with $i<0$ that are missing in $S_j$, are bounded by geometric series.
```
- (2b) line 799. Old:
```latex
The three remaining regions are treated with own constants.
```
  New:
```latex
The three remaining regions are treated with own constants; they are derived in Section~4.4 of \path{blind_reconstruction_H.md} and in Section~4.3 of \path{blind_reconstruction_H2.md} in the folder \path{targets/riesz-reflectionless-all-dimensions} of the same repository.
```

**3. minor (reproducibility). `code/README.md`.** The three scripts are stored without the permission to execute; `./runall.sh` ends with "Permission denied". Old: `./runall.sh cert_a.txt log_a.txt 4 2`, `./runB.sh B3 log_B3.txt 4 2`, `./runB2.sh`. New: `bash runall.sh cert_a.txt log_a.txt 4 2`, `bash runB.sh B3 log_B3.txt 4 2`, `bash runB2.sh`. Please add one line, because the programs use other letters than the paper: "In the programs x = e_1, e = l, H = 2qk (case (A)), Q = lambda, dl = delta, kap, kp1, kp2 = kappa_0 (case (A)), kappa_0, kappa_1 (case (B)), W = |y|^2, ns = number of parts of the s-interval."

**4. cosmetic. Sections 1.5, 8.1.** The files `B2_0` and `B3_0` have w_a = 0, so these two charges have no sequence that tends to 0.
- (4a) line 98. Old:
```latex
of an infinite sequence of charges that tends to the origin, and of a continuous part
```
  New:
```latex
in general of an infinite sequence of charges that tends to the origin, and of a continuous part
```
- (4b) line 757. Old:
```latex
The tail at $0$ has $h_0=0.000912$ and $r=0.6$,
```
  New:
```latex
The tail at $0$ has $h_0=0.000912$ and $r=0.6$ (it is absent, $w_a=0$, in the files \texttt{B2\_0} and \texttt{B3\_0}),
```

**5. cosmetic. (3.1), Lemma 3.9, Section 4.2.** The letter q is a factor in (3.1) and an exponent from Section 4 on.
- (5a) line 191. Old:
```latex
R^{-\theta}|x_2|^{\theta-A}\,q&\text
```
  New:
```latex
R^{-\theta}|x_2|^{\theta-A}\,q_*&\text
```
- (5b) line 194. Old:
```latex
where $q=(|x_2|/|x_1-x_2|)^{e_0}$ if $|x_1|\ge\frac18|x_2|$, and $q=(|x_2|/|x_1|)^\tau$
```
  New:
```latex
where $q_*=(|x_2|/|x_1-x_2|)^{e_0}$ if $|x_1|\ge\frac18|x_2|$, and $q_*=(|x_2|/|x_1|)^\tau$
```
- (5c) line 252. Old:
```latex
$r^{s-A}\iint q\dd\mu\dd\mu$
```
  New:
```latex
$r^{s-A}\iint q_*\dd\mu\dd\mu$
```
- (5d) line 363. Old:
```latex
where $q_*$ is the factor $q$ in \eqref{e:maj}.
```
  New:
```latex
where $q_*$ is the factor in \eqref{e:maj}.
```

## 3. The programs
**Second program, case (A)** (`ball.h`, `jet.h`, `model.h`, `eval.h`, `verify.cpp`, `limits.cpp`), read line by line: the function F in `eval.h` is N S^- with S from (6.10), g^0=(1,2q), kappa^0=(kappa,0), and with (7.11) for the tail at e_1; the three ways to write the pairs (T<=X/4, T>=4X, else) are algebraically equal to 2K_0+(k(y)+k(zeta))D^{-2q}; the derivatives and the ball operations are right; the claimed error bounds of exp, log, expm1, log1p, sin, cos were tested by me at 3 million points in quadruple precision (errors at most 1.4e-16, 1.1e-16, 3.3e-16 against the claimed 1e-15, 1e-15, 1e-14; expm1 and log1p always inside the ball), not proved; the regions |y-e_1|>=e^{-46.06}, |y|>=e^{-27.69}, |y|<=e^{23.06} overlap and cover all but the three ends; the box bound in the text is the one in `lowerBound`. `limits.cpp`: L_1, L_infty, kappa-A[sigma] as in (7.4), (6.12), (7.12). VALID.
**First program, case (A)** (`iv.h`, `verify_A.cpp`, `ends.h`), read line by line: interval arithmetic with upward rounding right; `Sn` = X^q(W/(1+W))^{s/4}S^-; Taylor polynomials and remainders as in the text; ends X, I, O: constants 13.2+1.9, 4.1 g_2, C_0, R1 to R7 derived again. VALID.
**Second program, case (B)** (`model2.h`, `eval2.h`, `verify2.cpp`, `limits2.cpp`), read line by line: F = N S_j^- with (6.10) for lambda=2-s, delta=1-s, both signs of w_T treated correctly; normalization |y|^{s-1} for g_1=0; M_ij as in (6.12), condition (6.13) tested in every part of s; all four files of a group have the same rings (compared). VALID. **First program, case (B)** (`verify_B.cpp`, `endsB.h`): the same check, constants E1, E2, E3, R1 to R7 derived again (they are written down nowhere, see issue on Section 8). VALID.
**Own direct evaluation** (own script from the text only: (4.12), (5.1), (5.2), (6.1), (6.4), (6.10), tail at e_1 by quadrature, 30 digits): 48 random points for 6 files against the first program: differences between -7.9e-7 and 1.8e-10. The negative ones come from the error term EXTRA, which mode P does not print: at 18 further points (cert_d, B2_a) the difference is below 1e-13 where EXTRA = 0 and otherwise at most EXTRA; 45 points for 5 files against the second program: 0 <= S-S^- <= 3e-8, up to the radius of the balls. The numbers M_ij from the definition, with E_0 from (6.9) by quadrature: 28 values for B2, B3 at the ends of the s-intervals (extended precision) and 8 values M_00 for case (A) (double precision); all are above the certified bounds.
**Table in 8.2:** every entry compared with the four logs: right, rounded down. 3306014 and 9501652 boxes: right.

The two forms of S in the first program (Taylor polynomials, second s-derivative) agree at 180 random points (mode T). The 48 files in `data`, `first_program`, `second_program` are identical with those of the target folder; the two run scripts are new.
**What was run and what was not.** Second program, case (A): completely. First program, `cert_d`: completely (one process, 52 minutes of processor time): 84 of 84 tasks VERIFIED, no failure, log identical with `logs/log_d.txt`. First program, `cert_a` to `cert_c`: not run by me. Case (B): no complete run by me, only the tests above and the logs.

## 4. What was derived again
**Constants at the three ends:** first program: sup of the derivatives of B, 13.2+1.9 (my values 12.9+1.8), 4.1 g_2, C_0, R1 to R7, E1 to E3; second program: 3.21, 1.6, 7.8, 0.25, 1.4e-6 (case (A)), 0.05, 6.1, 18.4, E_0 (case (B)). All right.
**Complete run:** `run_case_A.sh` (all four files, three regions, one period near 0, ends and energies), one core, 11 min 19 s: 16 of 16 blocks "ALL OK", all result lines identical with the logs in the folder.
**Section 7.** (7.1), (7.2), (7.3): all conditions in (4.2), (6.5) are strict at the limit values for s < 3/2 (margins 3/2-s, 1/2, 1-s/2). Lemma 7.6: (i) with 1/q T_0^{1-p} from the tail, exponent 1-2n_0 = 3-2s-eps; (ii) exponents -s/2, -(2-s)/2; (iii) j_0+a_*-2q = -delta, no borderline case in (7.8); all constants uniform for small eps, also for s = 4/3, where only l >= 0 is used. Proposition 7.9, Lemma 7.10: every line. VALID.
**Section 6.** Lemma 6.2 (finite energies for n > 2q+1; for one sphere with itself the term with X-T vanishes and the kernel is O((1-t)^{-q}), uniformly integrable for n to infinity), (6.7), Lemma 6.8 (cut-off eta_L, part of the pairs t'<0<t: -int_0^oo u chi), Proposition 6.11. VALID.
**Section 5.** (5.4), the expansion in t, the continuation of (5.7) from nu > p to nu = q (both sides analytic for nu > max(p-2,0), no poles since xi > 0), argument bound (r > -1/2 is used exactly), Lemma 5.8. VALID.
**Section 4.** Homogeneity, Lemma 4.5 in all three cases and for all lambda with (4.2), (4.12) to (4.16). VALID.
**Sections 2, 3.** For every d >= 3, every step; the dimension enters only through e' < sigma < 2 < d. VALID.

## 5. Quoted results, credit, formal points
- **Project papers, statements compared:** [CI] Theorem 1, Theorem 5 (hypothesis (H) holds for s <= 3), Prop. 7.3 with m <= mu(B(0,2R)), Lemma 2.2, Section 9; [MP] Theorem E (a), (b), class of measures and constants; [MR] Section 3, Theorems 1.3, 1.4; [NI], [BC], [MI], [CB]: main theorems. They say what is quoted. Their proofs were not checked here.
- **Outside sources opened:** Jaye-Nazarov II (Question 1.2 is quoted word for word; Prop. 3.3), Jaye-Nazarov I (Lemma 7.1), Eiderman-Nazarov (Conjecture 1.1, Theorem 2.3), Prat-Tolsa (Theorem 1.1), Eilertsen 2000 and 2001 (abstracts and introductions). Not opened: Caffarelli-Silvestre, Eiderman-Nazarov-Volberg, Mateu-Prat-Verdera, Melnikov, Nazarov-Treil-Volberg, Schoenberg, Vihtila.
- **Bibliography:** compared with Crossref; no contradiction. Crossref did not give the data of [CS07] and of the original of [Sch42], nor the pages of [MPV05] and the volume of [EN18].
- **Novelty:** Sections 1.2, 1.3, 1.6 agree with the sheets N047, N052 and with the companion papers. One literature search found no result for non-integer 1 < s < d-1 outside of the project. The range up to 1.471 for d = 3 (Section 1.6) agrees with Part III of the target's `AUDIT.md`.
- **Formal points:** author line, pdfauthor, acknowledgment sentence as required; no other product names, no e-mail; 18 pages, no undefined reference, no overfull box.

## 6. Optional improvements
1. Proof of Prop. 7.9: for s = 4/3 the function G_0 does not converge uniformly near 0 as eps -> 0 (|y|^eps - 1), but it is bounded, and this is all that Lemma 7.6(iii) needs. One half sentence would help.
2. After (7.5): "L is continuous, so by L(ry) = L(y) it has a minimum."
3. Section 8.4: the first interval begins at 1.3332 < 4/3; the bounds there are claimed only for s >= 4/3.

## Log
- 21:58 PT: complete run of the first program for `cert_d` finished and compared; equation numbers in this report checked against the paper; report closed.
- 20:44 PT: constants of the second program at the three ends derived; Sections 5, 6 and the verdict written.
- 20:43 PT: table and issues written; all 11 old texts occur exactly once in main.tex, the paper with the new texts compiles (18 pages, no number of a statement or equation changes).
- 20:39 PT: Sections 4, 5, 6, 7, 2, 3, 9 and the constants of the first program at the three ends (modes X, I, O, cases (A) and (B)) derived step by step. An earlier version of this report said so already at 20:29 PT; at that time these parts had only been read. Two descriptions of tests in Section 3 were corrected, too.
- 20:29 PT: Sections 2 to 7 read; complete run of case (A), second program, finished at 20:23.
- 20:24 PT: Section 8 and all programs read; own direct evaluation agrees.
- 20:17 PT: both programs for case (A) read; complete run of the second program, case (A), one core, started 20:12.
- 20:10 PT: skeleton, local copy, md5 compared.
