Curated by Paata Ivanisvili

# N234, paper small-exceptional-sets version 2: second reading of two statements

Paper: paper/small-exceptional-sets/main.tex at commit a0a675238 (md5 7038837801b46569f81a5dd123e3e705). 30 December 2026, 12:43 to 12:49 PST. Repository not changed.
Read in version 2: Sections 1.1, 2.1, the proofs of Theorem 1.4 and Corollary 1.5, Remark 9.12, Section 10; EX/n234_AUDIT_paper_v2_1.md.

| Statement | Verdict |
|---|---|
| Section 10.2, sup_I abs(P) ≤ exp(C x^(1/3) (log(en))^(14/3) n + C (log(en))^14) sup_(I∖E) abs(P) | **VALID**, same inequality as in my derivation |
| O1, a power of x for all n in the L^q norms, q < ∞ | **VALID**; can go in, but as Remark 9.12**(d)**: (c) is already used. Exact text in Section 3 |

## 1. Section 10.2: my derivation and comparison
Independence: the derivation was written before I opened Section 10.2 of version 2 or the text of auditor 1. It is not fully blind: the task named the shape of the bound and the two
ingredients, and Section 9.2 of version 1, which I had read, describes the same argument with r = |E|^(2/3).

Let n ≥ 1, P ∈ E_n, 0 < x ≤ 1/2, |E| ≤ x, ℓ = log(en), sup_(I∖E)|P| = 1, r = (xℓ^14)^(2/3), so r^(1/2) = x^(1/3)ℓ^(14/3) = xℓ^14/r.
(a) If r > 1/4, then r^(1/2) > 1/2; if r < 50x, then x^(1/3) > ℓ^(28/3)/50 ≥ 1/50. In both cases (1.3) gives sup_I|P| ≤ (2A)^n ≤ exp(50C_0 x^(1/3)ℓ^(14/3)n).
(b) Let 50x ≤ r ≤ 1/4. For t ∈ [r,1−r] use [ZO, Theorem 1.4] with 5W = [t−r,t+r] ⊂ I and ϱ = x/(2r) ≤ 1/100: log|P(t)| ≤ C(nx/(2r)+1)ℓ^14.
Ends: for t < r let f(y) = P(t+(1−2r)y), a = (r−t)/(1−2r) ≤ 2r; Lemma 2.1 gives |P(t)| ≤ C_* n^(3/2) exp(C_* n(2r)^(1/2)) sup_[r,1−r]|P|; t > 1−r in the same way.
Sum: C(n xℓ^14/r + n r^(1/2) + ℓ^14) + log(C_* n^(3/2)) ≤ C(x^(1/3)ℓ^(14/3)n + ℓ^14). ∎

*Comparison.* Same r, same two terms, same range x ≤ 1/2, all n ≥ 1. The only difference is where (1.3) is used: the paper splits at xℓ^14 = 1/64 and uses (1.3) for 1/50 < |X| ≤ 1/2 inside the
quoted form of [ZO]; I checked both (r ≤ 1/16, x/r ≤ x^(1/3) ≤ 1/4). [ZO, Theorem 1.4] is quoted correctly (compared with its PDF). 1/3 − (3/49)(14/3) = 1/21 is right.
*Second term.* It cannot be dropped: in the example for (1.6) (n about 8 log(5/x), quotient ≥ 2) the first term tends to 0. So the paper is right to print it.
*Optional, not an error.* The introduction speaks only of the coefficient of n and does not mention the term C(log(en))^14. For small n (say n ≤ x^(−1/21)) this term makes the bound weaker than
Theorem 1.4. Old text (occurs once): `namely $C\,x^{1/3}(\log(en))^{14/3}$; see Section~\ref{sec:middle}.` New text:
```latex
namely $C\,x^{1/3}(\log(en))^{14/3}$, but with the additional term $C(\log(en))^{14}$ in place of $\log(Cn)$; see Section~\ref{sec:middle}.
```

## 2. O1: check of the proof
Notation: s = max(2,q), α = x(πn/2)^s, m^q = ∫_(I∖E)|P|^q.
1. sup_I|P|^q ≤ (πn/2)^s ∫_I|P|^q: correct. For q ≤ 2 this is literally [Er, Theorem 2.4]; for q > 2 it is [Er, Theorem 2.3] and Hölder. Both theorems compared with arXiv:1602.02315.
2. α ≤ 1/2: ∫_E|P|^q ≤ α∫_I|P|^q and −log(1−α) ≤ 2α, so ∫_I|P|^q ≤ e^(2α) m^q. As n ≤ (2/π)(2x)^(−1/s) ≤ x^(−1/s), α = (π/2)^s · x n^(s−1) · n ≤ (π/2)^s x^(1/s) n. Correct (C_q ≥ (2/q)(π/2)^s).
3. α > 1/2: n > c_q x^(−1/s) with c_q = (2/π)2^(−1/s) < 1. Remark 9.12(b) gives the inequality with the factor 4^(1/q)Cn. I derived (b) again: for x ≤ 1/4 the set where |P| > x^(−1/q)m has
   measure ≤ x, Theorem 1.4 with 2x, factor 2^(1/q)Cn; for 1/4 < x ≤ 1/2, |P| ≤ 4^(1/q)m on a set of measure ≥ 1/4 and (1.3). So x ≤ 1/2 is possible in O1 (the auditor has x ≤ 1/4).
4. log(4^(1/q)Cn) ≤ C_q log(en), and (1/n)log(en) does not increase for n ≥ 1. If c_q x^(−1/s) > 1, then log(en)/n ≤ (x^(1/s)/c_q)(1+(1/s)log(1/x)) ≤ (x^(1/s)/c_q)log(e/x). If c_q x^(−1/s) ≤ 1, then
   log(en)/n ≤ 1 ≤ x^(1/s)/c_q. Correct in both cases. (The auditor's text does not mention the second case; nothing has to be changed.) Steps 2 and 4 were also tested on a grid, no violation.
5. q < 21: x^(1/s)log(e/x) = x^(1/21)(log(e/x))^(2/3) · x^(1/s−1/21)(log(e/x))^(1/3), and the last factor is bounded. So the second term is needed only for q ≥ 21.
6. Last sentence: a constant independent of q would give, for q → ∞, the inequality for the sup norm for all n, and (1.6) forces the logarithm. Correct.
No conflict with Corollary 1.5 or Section 10.1, which already says "For the sup norm".

## 3. Exact text (tested on a copy: every old text occurs once; 27 pages as before, no overfull box, no undefined reference, no number changes)
Changes against the auditor's text: item (d) instead of (c); x ≤ 1/2; [Er, Theorem 2.4]; the remark on q < 21; (b) is used directly.

**3a.** Remark 9.12, after item (c) (after "by the example after Proposition~\ref{prop:small}.", before \end{remark}), a new paragraph:
```latex
(d) For fixed $q<\infty$ a power of $x$ is possible for all $n\ge1$, without an error term. Let $\varsigma=\max\{2,q\}$. There is a constant $C_q$ such that
\[
\Bigl(\int_I|P|^q\Bigr)^{1/q}\ \le\ \exp\Bigl\{C_q\Bigl(x^{1/21}\Bigl(\log\frac ex\Bigr)^{2/3}+x^{1/\varsigma}\log\frac ex\Bigr)n\Bigr\}\ \Bigl(\int_{I\setminus E}|P|^q\Bigr)^{1/q}
\]
for all $n\ge1$, all $P\in\cE_n$, all $x\in(0,\frac12]$ and all measurable $E\subset I$ with $|E|\le x$; if $q<21$, then the second term in the exponent is at most $C_q$ times the first one and can be omitted. To see this, note first that $\sup_I|P|^q\le\bigl(\frac{\pi n}2\bigr)^\varsigma\int_I|P|^q$. For $q\le2$ this is \cite[Theorem~2.4]{Er}, and for $q>2$ it follows from \cite[Theorem~2.3]{Er} and H\"older's inequality. Let $\alpha=x\bigl(\frac{\pi n}2\bigr)^\varsigma$. If $\alpha\le\frac12$, then $\int_E|P|^q\le\alpha\int_I|P|^q$, so $\int_I|P|^q\le e^{2\alpha}\int_{I\setminus E}|P|^q$, and $\alpha\le\bigl(\frac\pi2\bigr)^\varsigma x^{1/\varsigma}n$, because $n\le x^{-1/\varsigma}$. If $\alpha>\frac12$, then $n\ge c_qx^{-1/\varsigma}$ with a constant $c_q\in(0,1)$, and by (b) the inequality of Theorem~\ref{thm:power} holds for the $L^q$ norms with the factor $4^{1/q}Cn$ in place of $Cn$. Since $\frac1n\log(en)$ does not increase in $n\ge1$, the logarithm of this factor is at most $C_q\log(en)\le C_q'\,x^{1/\varsigma}\log\frac ex\cdot n$. So for all $n$ at once and without an error term a logarithmic rate is necessary only for $q=\infty$, or if the constant shall not depend on $q$.
```
**3b.** Section 1.1, after Corollary 1.5. Old: `among the inequalities that hold for all $n$ and have no error term. Theorem~\ref{thm:power} and` New:
```latex
among the inequalities that hold for all $n$ and have no error term. The second one is not: for fixed $q<\infty$ a power of $x$ is possible for all $n$, see Remark~\ref{rem:Lq9}(d). Theorem~\ref{thm:power} and
```
**3c.** If the auditor's change S5 is made in the sheet, it must refer to Remark 9.12(d), not (c). (I did not open the sheet.)

## 4. Not checked
The proofs of [ZO, Theorem 1.4] and [Er, Theorems 2.3, 2.4]; the shortened proof of Theorem 1.4 in Section 9 of version 2 (O1 depends on it).
