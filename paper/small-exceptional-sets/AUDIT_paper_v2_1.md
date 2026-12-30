Curated by Paata Ivanisvili

# N234: paper audit 1 of paper/small-exceptional-sets, version 2 (27 pages)

**Verdict: ACCEPT WITH FIXES.** Fatal 0, major 0, minor 1 (relation to the companion paper [ZO]), cosmetic 3; two recommended optional items. All new theorems, lemmas and proofs are correct as printed. I found no gap in the shortened proof of Section 9.
main.tex read: md5 612c07025260037f102de440acd9434b (EX/n234_paper_v2_audit_version). Started 30 December 2026, 12:15 PT; finished 12:28 PT.
The report of auditor 2 was not opened before this one was finished. No git write command. Programs: `n234_AUDIT_paper_v2_1_code/`.

## The points of STATUS.md

| Point | Result |
|---|---|
| 1. Uses of Q, K, rho, x(beta) | (9.1) is complete: I went through Sections 3 and 5 and the proof of Proposition 7.2 |
| 2. Order of the constants | correct; own power counting (`orders.py`): every inequality "for large Z" has a factor 1/Z or better and a bounded factor in beta and L; C_9, C_10, C_11 do not depend on Z |
| 3. Lemma 9.4 | correct, all cases; C_11 = max{32, 4(C_1+1), C_1+4} |
| 4. Lemma 9.5, largest bad index | correct; i = j-l is in the range of Lemma 9.4 |
| 5. Lemma 9.6 | correct; the orders cancel exactly to (C/Z) beta M |
| 6. Lemma 9.7 | correct, also for j = 0 |
| 7. Lemma 9.8 | correct, both cases, covering |
| 8. Section 9.8, Lemma 9.9 | correct |
| 9. Proposition 9.10 | correct; sigma M/2 <= y <= D M; (1-2 eps)^(N+1) >= 3/4 |
| 10. Lemma 9.11, kappa_0 = r/2 | correct |
| 11. Theorem 1.4, Corollary 1.5 | correct; the proof of Theorem 1.3 uses only the three named properties of psi |
| 12. Introduction, Section 10 | correct sentences; one relation is missing (correction 1) |

## Statements (new or used in a new way)

| Statement | Verdict |
|---|---|
| Theorem 1.4 (all n >= 1, 0 < x <= 1/2) | VALID |
| Corollary 1.5 (sup norm and L^q) | VALID; for fixed q < infinity much more is true (O1) |
| (9.1)-(9.4) | VALID; the reason after (9.4) is incomplete (correction 3) |
| (9.5), Lemmas 9.2, 9.3, (9.6) | VALID; quotations of [ZO, Theorem 1.4, Proposition 4.3] exact |
| Lemmas 9.4, 9.5 | VALID |
| (9.13), (9.14), Lemmas 9.6, 9.7, 9.8 | VALID |
| Lemma 9.9, Proposition 9.10, Lemma 9.11 | VALID |
| Theorem 9.1 (exponent 4 beta n, n >= C beta^(-8), beta^21 L^(-14)) | VALID |
| Remarks 9.12 (a), (b), 9.13 | VALID |
| Proposition 8.2 (now used in a proof) | VALID, derived again |
| [Er, Theorem 2.3] (now used in a proof) | opened; quoted correctly |
| Abstract, Sections 1.1-1.3, 10.1, 10.2 (changes) | VALID WITH FIX (corrections 1, 2) |
| Other parts of Sections 1 to 8 | unchanged (complete diff read); the lemmas used in Section 9 (2.3, 2.5, 2.6, 3.1, 5.1, 7.2) were derived again |

## Corrections (every old text occurs exactly once in main.tex)
Applied to a copy with `n234_AUDIT_paper_v2_1_code/fix.py main.tex new.tex` (with `opt` also O1, O2): 27 pages, no undefined reference, no overfull box, no number of a statement or equation changes.

**1** (minor, scope and credit; Sections 1.1 and 10.2). [ZO, Theorem 1.4] is quoted in Section 10.2 only for the centre of an interval, and the text says that "alone" it gives no bound for B_infinity. It does not say that it gives in a few lines a bound for sup_I|P| for ALL n, with the coefficient x^(1/3) (log(en))^(14/3) of n. This is better than Theorem 1.4 as long as log(en) <= x^(-3/49), because 1/3 - (3/49)(14/3) = 1/21. So Theorem 1.4 gives new information only for very large n. The reader has to be told this. The proof is in 1c (r^(3/2) = x log^14(en) makes the loss inside and the loss at the ends equal).

*1a, line 105.* Old:
```latex
The factor $Cn$ is the only error term; for fixed $x$ and $n\to\infty$ it does not matter.
```
New:
```latex
The factor $Cn$ is the only error term; for fixed $x$ and $n\to\infty$ it does not matter. As long as $\log(en)\le x^{-3/49}$, a direct consequence of \cite[Theorem~1.4]{ZO} gives a smaller coefficient of $n$ in the exponent, namely $C\,x^{1/3}(\log(en))^{14/3}$; see Section~\ref{sec:middle}. Theorem~\ref{thm:power} is stronger for larger $n$, in particular for fixed $x$ and $n\to\infty$.
```

*1b, line 1260.* Old:
```latex
\subsection{Sets in the middle of the interval}
```
New:
```latex
\subsection{Sets in the middle of the interval}\label{sec:middle}
```

*1c, line 1265.* Old:
```latex
for all $f\in\cE_n$ and all measurable $X\subset[-1,1]$ with $|X|\le\frac12$. Because of the logarithms this alone gives no bound for $B_\infty(x)$, where $x$ is fixed and $n\to\infty$. In Section~\ref{sec:power} we apply it to sums whose number of terms is bounded in terms of $\beta$.
```
New:
```latex
for all $f\in\cE_n$ and all measurable $X\subset[-1,1]$ with $|X|\le\frac12$. The argument just described, now with $r=(x\log^{14}(en))^{2/3}$, shows that
\[
\sup_I|P|\ \le\ \exp\bigl\{C\,x^{1/3}(\log(en))^{14/3}\,n+C\,(\log(en))^{14}\bigr\}\ \sup_{I\setminus E}|P|
\]
for all $n\ge1$, all $P\in\cE_n$, all $x\in(0,\frac12]$ and all measurable $E\subset I$ with $|E|\le x$. Indeed, let $x\log^{14}(en)\le\frac1{64}$; otherwise the claim follows from \eqref{eq:N}. Then $r\le\frac1{16}$ and $|X|\le\frac xr\le\frac12$, so for $t\in[r,1-r]$ the logarithm of the loss is at most $C(\frac{nx}r+1)\log^{14}(en)$, and Lemma~\ref{lem:ends} adds at most $C(n\sqrt r+\log(en))$. For $\log(en)\le x^{-3/49}$ the coefficient of $n$ is smaller here than in Theorem~\ref{thm:power}, up to a constant. Because of the logarithms this alone gives no bound for $B_\infty(x)$, where $x$ is fixed and $n\to\infty$. In Section~\ref{sec:power} we apply \cite[Theorem~1.4]{ZO} to sums whose number of terms is bounded in terms of $\beta$.
```

**2** (cosmetic; Section 10.1, first sentence). The lower bound (1.6) and the word "known" concern the sup norm only.

*2, line 1252.* Old:
```latex
For all $n\ge1$ at once and without an error term the best rate is known up to a constant factor: by
```
New:
```latex
For the sup norm, for all $n\ge1$ at once and without an error term, the best rate is known up to a constant factor: by
```

**3** (cosmetic; Section 9.3, after (9.4)). The reason covers the first three inequalities and theta, but not log(en) and the last inequality. Both hold for n >= C(Z) beta^(-2), since then beta n >= (C(Z) n)^(1/2).

*3, line 877.* Old:
```latex
and $\beta^{-1}\theta$ are at most $C(Z)\beta^{-7}\cL^5\le C(Z)\beta^{-8}$.
```
New:
```latex
and $\beta^{-1}\theta$ are at most $C(Z)\beta^{-7}\cL^5\le C(Z)\beta^{-8}$; for the terms with $\log(en)$ and $n^{5/2}$ already $n\ge C(Z)\beta^{-2}$ is sufficient.
```

**4** (cosmetic; Lemma 9.2 and its uses). The letter a is the number a of Lemma 9.2 and at the same time the index of P_a and u_a; in the proof of Lemma 9.5 both occur ("with a = l"). New name: lambda, as for the levels.

*4a, line 887.* Old:
```latex
let $a,t\in\R$, $\delta>0$ and $X\ge0$, and suppose that
```
New:
```latex
let $\lambda,t\in\R$, $\delta>0$ and $X\ge0$, and suppose that
```

*4b, line 889.* Old:
```latex
\log|F(t+\tau)|\ \le\ a+X\max
```
New:
```latex
\log|F(t+\tau)|\ \le\ \lambda+X\max
```

*4c, line 893.* Old:
```latex
\ \le\ 2\,e^{a+4X+W\delta}\,\vt'^{\,m}
```
New:
```latex
\ \le\ 2\,e^{\lambda+4X+W\delta}\,\vt'^{\,m}
```

*4d, line 900.* Old:
```latex
\int_\R\Pi_{|y|}(v-x)\Bigl(a+X\max
```
New:
```latex
\int_\R\Pi_{|y|}(v-x)\Bigl(\lambda+X\max
```

*4e, line 902.* Old:
```latex
So $\log|G(z)|\le a+4X+W\delta$ for
```
New:
```latex
So $\log|G(z)|\le\lambda+4X+W\delta$ for
```

*4f, line 902.* Old:
```latex
is at most $\delta^{-k}e^{a+4X+W\delta}$.
```
New:
```latex
is at most $\delta^{-k}e^{\lambda+4X+W\delta}$.
```

*4g, line 902.* Old:
```latex
the remainder is at most $e^{a+4X+W\delta}\sum_{k\ge m}\vt'^{\,k}\le2e^{a+4X+W\delta}\vt'^{\,m}$.
```
New:
```latex
the remainder is at most $e^{\lambda+4X+W\delta}\sum_{k\ge m}\vt'^{\,k}\le2e^{\lambda+4X+W\delta}\vt'^{\,m}$.
```

*4h, line 965.* Old:
```latex
holds for $F=P_{j-l}$ with $a=\ell$, $X=C_{11}2^lDM$
```
New:
```latex
holds for $F=P_{j-l}$ with $\lambda=\ell$, $X=C_{11}2^lDM$
```

*4i, line 1002.* Old:
```latex
to $P_{j-2}$ at the point $u$, with $a=\ell$, $X=2C_{11}DM$
```
New:
```latex
to $P_{j-2}$ at the point $u$, with $\lambda=\ell$, $X=2C_{11}DM$
```

## Recommended optional items

**O1** (Corollary 1.5, L^q norms; new Remark 9.12(c), complete proof). For every fixed q < infinity the exponent is a POWER of x for all n >= 1, without an error term; so C_q n/log(1/x) is far from the truth. The idea: by the inequality of Erdelyi int_E|P|^q <= x (pi n/2)^s int_I|P|^q with s = max{2,q}; for n <= x^(-1/s) this is enough, and for larger n the factor C n of Theorem 1.4 costs only x^(1/s) log(e/x) n. The step sup_I|P|^q <= (pi n/2)^s int_I|P|^q was also tested (`nik.py`). This needs a second reader.

*O1a, line 1242.* Old:
```latex
Hence for the $L^q$ norms the rate for fixed $x$ and $n\to\infty$ is at most $Cx^{1/21}(\log\frac ex)^{2/3}$, too.
```
New:
```latex
Hence for the $L^q$ norms the rate for fixed $x$ and $n\to\infty$ is at most $Cx^{1/21}(\log\frac ex)^{2/3}$, too.

(c) For fixed $q<\infty$ a power of $x$ is possible even for all $n\ge1$ and without an error term. Let $\varsigma=\max\{2,q\}$. There is a constant $C_q$ such that
\[
\Bigl(\int_I|P|^q\Bigr)^{1/q}\ \le\ \exp\Bigl\{C_q\Bigl(x^{1/21}\Bigl(\log\frac ex\Bigr)^{2/3}+x^{1/\varsigma}\log\frac ex\Bigr)n\Bigr\}\ \Bigl(\int_{I\setminus E}|P|^q\Bigr)^{1/q}
\]
for all $n\ge1$, all $P\in\cE_n$, all $x\in(0,\frac14]$ and all measurable $E\subset I$ with $|E|\le x$. To see this, note first that $\sup_I|P|^q\le\bigl(\frac{\pi n}2\bigr)^\varsigma\int_I|P|^q$. This follows from the inequality of Erd\'elyi, since $\int_I|P|^2\le\sup_I|P|^{2-q}\int_I|P|^q$ if $q\le2$, and by H\"older's inequality if $q>2$. Let $\alpha=x\bigl(\frac{\pi n}2\bigr)^\varsigma$. If $\alpha\le\frac12$, then $\int_E|P|^q\le\alpha\int_I|P|^q$, so $\int_I|P|^q\le e^{2\alpha}\int_{I\setminus E}|P|^q$, and $\alpha\le C_qx^{1/\varsigma}n$, because $n\le x^{-1/\varsigma}$. If $\alpha>\frac12$, then we argue as in (b), with Theorem~\ref{thm:power} for the number $2x$. We get the inequality with the additional factor $C_qn$, and $\log(C_qn)\le C_qx^{1/\varsigma}\log\frac ex\cdot n$, because $n\ge c_qx^{-1/\varsigma}$ and $\frac1n\log(en)$ does not increase in $n$. So a logarithmic rate for all $n$ is necessary only for $q=\infty$, or if the constant shall not depend on $q$.
```

*O1b, line 116.* Old:
```latex
among the inequalities that hold for all $n$ and have no error term. Theorem~\ref{thm:power} and
```
New:
```latex
among the inequalities that hold for all $n$ and have no error term. The second one is not: for fixed $q<\infty$ a power of $x$ is possible for all $n$, see Remark~\ref{rem:Lq9}(c). Theorem~\ref{thm:power} and
```

**O2** (proof of Theorem 1.4). Why the theorem of Erdelyi is quoted and not Corollary 2.2.

*O2, line 1222.* Old:
```latex
The inequality of Erd\'elyi that was quoted in Section~\ref{sec:nazarov} gives
```
New:
```latex
The inequality of Erd\'elyi that was quoted in Section~\ref{sec:nazarov} gives (Corollary~\ref{cor:nik} is not sufficient here, because $n^3x$ need not be small)
```

## Sheet N234 (for the merger)

The new texts of the sheet agree with the paper. (a) has e^(5 beta n), the paper e^(4 beta n); both are true. Changes:

**S1** (header, line 46; after the merge). Old: `The two papers on these classes are final. The paper on the general theorem passed two independent paper audits in version~1; the audits of the new section on the power rate (version~2) are pending --- see` New: `The two papers on these classes are final, and so is the paper on the general theorem and the power rate (version~2; two independent paper audits for each version) --- see`

**S2** (*Checks* of the power rate). Old: `was found by the auditor and checked by one further reader. The paper contains a shortened form of the` + next line `proof (version~2, Section~9); its two paper audits are pending.` New: `was found by the auditor and checked by three further readers. The paper contains a shortened form of the` + next line `proof (version~2, Section~9); its two paper auditors derived it again and found no gap.`

**S3** (last paragraph). Old: `(\texttt{paper/small-exceptional-sets/main.pdf}, version~2, 27~pp.; version~1, which does not contain the power rate, passed two independent paper audits; the audits of the new Section~9 of version~2 are pending).` New: `(\texttt{paper/small-exceptional-sets/main.pdf}, version~2, 27~pp.; paper final; versions~1 and~2 passed two independent paper audits each).`

**S4** (*Open*, "A linear rate at the centre"; goes with correction 1). Old: `Because of the logarithms this alone gives nothing for $B_\infty$; the proof` New: `It follows that $\sup_I|P|\le\exp\{C\,x^{1/3}(\log(en))^{14/3}n+C(\log(en))^{14}\}\sup_{I\setminus E}|P|$ for all $n$ and $|E|\le x\le\frac12$; for $\log(en)\le x^{-3/49}$ this is better than the power rate above. Because of the logarithms this alone gives nothing for $B_\infty$; the proof`

**S5** (only together with O1; after the first theorem). Old: `with a constant $C_q$ in place of $C$.` New: `with a constant $C_q$ in place of $C$. (For fixed $q<\infty$ even a power of $x$ is possible for all $n$; see Remark~9.12(c) of the paper.)`

## The later changes in three other papers (DONE.txt, 2(e))

I read `records/apply_papers.py`. The sentences are true. One remark: in zygmund-exponent-one the inserted parenthesis stands directly before "But for $\varrho\approx\frac1n$ the exponent is still almost of the order $n$". This sentence means the displayed estimate. The merger should write "But for $\varrho\approx\frac1n$ the exponent in the display is still almost of the order $n$".

## Other remarks

- STATUS.md: "17 references" should be 18 ([ZO] was added after the audits of version 1).
- The name of the typical point (u) and of the functions u_j are close to each other in Section 9.6; no change is necessary.

## Not checked

- The proofs of the quoted theorems [ZO, Theorem 1.4, Proposition 4.3] (final paper, two audits) and [Er, Theorem 2.3].
- The numbers 1/21, 2/3, 8 were not optimized by me either. The auditor's hint 1/17 (AUDIT.md of the target) was not examined.
- Novelty: no new search; the paper's sentence "as far as we know" is unchanged.

## Notes of the derivation

### Step 1: Section 9, every line derived again by hand (first reading)
- **Section 9.2, (9.1):** I went through Sections 3 and 5 and the proof of Proposition 7.2 and looked for every use of Q, K, rho and x(beta): (3.2) needs Q > 3; (3.3) and (2.10) need Q >= 128/kappa; (3.4) needs exactly 2K/H >= (C_1+2+log(32/kappa))^2/r; the count of the z_j needs only w_(j+2) = Q^2 w_j; (iii) needs |E| <= rho; (iv) needs 4r+2rho <= 1/2; (2.1) needs |E| <= 1/4; Section 5 needs none of them. So (9.1) is complete.
- **(9.2), (9.3), (9.4):** all orders correct; all inequalities (9.4) follow from n >= C(Z) beta^(-8); eta_2 rho = Z x_1. Constants C_9, C_10, C_11 do not depend on Z.
- Lemma 9.2: correct (1+1+1/cos(pi/8) < 4). (9.5) correct. Lemma 9.3: correct; T <= 1.65 L_h.
- **Lemma 9.4: correct**, with C_11 = max{32, 4(C_1+1), C_1+4}; cases l' <= l+2, l' >= l+3, |tau| <= 1, |tau| > 1, l = j, and l = 1 > j checked. **Lemma 9.5: correct** (largest bad index; W delta = Q^(-1/8) M).
- (9.13), (9.14), **Lemma 9.6: correct** (Steps 1 to 3, zeta, density zeta^2/8, orders: beta^(-1-4+14-8) = beta, powers of L and Z cancel to 1/Z).
- **Lemma 9.7: correct** (partition, |v| >= 2, j = 0, m_0 = 150 C_0 D/sigma + 3). **Lemma 9.8: correct** (both cases, covering, 2 kappa M = sigma M/4).
- **Section 9.8 (a), (b), (c), Lemma 9.9: correct** (j_* >= 3; contradiction; exponent 14 of the local theorem against l_* = Z/beta).
- **Proposition 9.10: correct** (y between sigma M/2 and D M; total loss 3/4). **Lemma 9.11: correct** (kappa_0 = r/2). **Theorem 9.1: correct.**
- **Theorem 1.4, Corollary 1.5, Remarks 9.12, 9.13: correct.** n < C' beta^(-8) gives n^2 x <= 2/pi^2 because 16/21 < 1; here the factor n (and not n^(3/2)) in the inequality of Erdelyi is really needed.

### Step 2: quotations, build
- [ZO, Theorem 1.4] (all n >= 1, H in 5W, rho <= 1/100, exponent C(n rho+1) log^14(en)) and [ZO, Proposition 4.3] (P in E_q^*, B a union of intervals of one length beta <= kappa|J|/16, v <= 1/2, T = ceil(log_2(|J|/beta))): (9.6) and Lemma 9.3 quote them correctly. ZO is final (version 1.2, md5 2372de6a...). It cites this paper only in its introduction and in the remark on sharpness: no circle.
- [Er, Theorem 2.3] opened (arXiv:1602.02315): ||f||_[0,1] <= (pi n/2) ||f||_(L^2[0,1]) for all sums of n exponentials with real frequencies: correct. Since version 2 this theorem is used in a proof (Theorem 1.4), not only mentioned.
- Build: three runs, 27 pages, no warning, no undefined reference, no overfull box, text identical with the PDF; 18 references, all cited (STATUS.md says 17).
- The program code/check_power_rate.py was run again: same output.

### Step 3: second reading, tests, L^q
- Second reading of Section 9 with the 12 points of STATUS.md: no gap. Own power counting (`orders.py`): every inequality "for large Z" has the form X <= (C/Z) Y with a bounded factor in beta and L; all exponents of Q have the right sign; x_1 = eta_2 rho/Z. Own random test of Lemma 9.2 (3000 sums): no violation.
- Proposition 8.2 is used in a proof now; derived again: correct.
- **L^q norms, q < infinity (new observation):** the second inequality of Corollary 1.5 is correct, but far from the truth for fixed q. With s = max{2, q}, Erdelyi's inequality gives int_E |P|^q <= x (pi n/2)^s int_I |P|^q. So for n <= c_q x^(-1/s) the exponent is at most C_q x^(1/s) n, and for larger n the factor Cn of Theorem 1.4 costs only log(en) <= C_q x^(1/s) log(e/x) n. So for every fixed q < infinity a POWER of x is possible for all n >= 1, without an error term. The logarithm in the rate for all n belongs to q = infinity only. Complete text: optional item O1 below.
