Curated by Paata Ivanisvili

# Paper audit 1 of paper/coefficient-problem-corrections (N141, N142), draft 1.0

**Verdict: ACCEPT WITH FIXES.** No fatal and no major point. All proofs are correct, with all constants. Necessary: 6 minor changes of statements around the theorems (items 1–6; 5b and 5c go with 5), and 3 changes on the sheet N141 (S1–S3). The sheet N142 needs none.

main.tex: md5 f1b4f29cc23fbd0a0829a866453f55f4 (branch commit 50bea60e9). Finished: 30 December 2026, 03:46 PT. The report of the second auditor was not read. Nothing was changed in the paper or on the sheets. All texts below were tried in copies: every old text occurs exactly once; the paper keeps 10 pages, the sheet N141 23 pages, no warnings.

## 1. The statements

| Statement | Result | Remarks |
|---|---|---|
| Lemma 2.1 (coarse step) | VALID | for both signs |
| Lemma 2.2 (fine step), (2.1), (2.2) | VALID | \(\varphi(r)=\eta^2r^2\), \(\varphi'(r)=-r\) from both sides; \(G\) convex; \(\frac12-\eta-\frac14\ge\frac18\); at most \(8\eta^{-4}\rho^{-1/2}\) moves; \(\sqrt{32}<6\) |
| Theorem 1(a) | VALID | \(\rho_*=2^{50}\eta^{10}\); \(\eta^{-2}\rho_*^{1/4}=2^{12.5}\eta^{1/2}\le1\); \(6/\ln\frac32=14.80<15\); \(I\ge1\) always |
| Corollary 2 | VALID | \(\eta^2=2\varepsilon\); \(80\sqrt2=113.2\le120\) |
| Lemma 3.1, Theorem 1(b) | VALID | see below |
| Remark 3.2 | VALID | |
| **Theorem 3(a), (b)** | VALID | see below; read before only by the integrator |
| Theorem 4 | VALID | [MM, Theorem 2] is quoted correctly; (5.2) by induction; \((\frac14-e^{-2})e^5=17.0>2\); also \(m=1\) |
| Proposition 5 | VALID | [MV, Theorem 1] is quoted literally (opened); Steps 1–5; \(N=1\) and \(v_j=0\) are covered |
| Proposition 6(a) | VALID | |
| Proposition 6(b) | VALID, WITHOUT CONTENT AS PRINTED | item 5 |
| Abstract, Sections 1.2, 1.5 | VALID WITH FIX | items 1–4, 6 |

### Theorem 3 (Section 4), derived again completely

1. *Answers.* The supremum in (1.2) need not be attained; the factor \(1-2\varepsilon\) takes care of this, and gives \(\eta^2=4\varepsilon\). (4.1) is correct for real and complex scalars and countable \(J\).
2. *Infinite systems.* The state \(w_j/A_j\) may be unbounded, but \(P(\xi)=\int\varphi(|\xi|)d\mu\) and all named \(\beta\) are bounded. So Lemmas 2.1 and 2.2 apply, and each stage has finitely many moves.
3. *Tail (4.2).* \(\rho_{i+1}^{1/4}=\rho_i^{1/8}\rho_i^{1/4}\le\frac14\rho_i^{1/4}\) for \(\rho_0\le2^{-16}\); the sum is \(\le8\eta^{-2}\rho_i^{1/4}T_i\), printed with 12.
4. *Start of (a), 11 moves after the first one.* An index is in \(S_{i+1}\) only if \(|\zeta_j|>\Lambda\tau/12\), in both cases (\(j\in S_i\), \(j\notin S_i\)). So \(\mu(S_1)\le\kappa^2\), \(\mu(S_{12})\le\kappa^{24}\), \(\kappa=36\eta^{1/2}\); the cost is \(\Lambda(1+C\eta^{1/2})\), and \(\eta^{1/2}=\sqrt2\,\varepsilon^{1/4}\).
5. *Descent of (a).* Cost \(12\eta^{-2}\kappa^6\Lambda=C\eta\Lambda\); \(\rho_{i_0}\le\rho_0/m<\tau/m\); the last level is 1. Exponent \(1.1\cdot12\varepsilon/\ln\frac32=32.56\,\varepsilon<33\varepsilon\). For \(m=1\) we have \(i_0=0\).
6. *Step 1 of (b), 12 moves.* \(\mu(S_{i+1})\le(48\eta)^2\mu(S_i)\), so \(\mu(S_{13})\le(48\eta)^{24}\), cost \(\le9\); infinite descent with cost \(\le1\); the limit exists because \(X\) is complete. With \((\frac32)^i\ge1+4\ln\frac1{A_j}\) the mass is below \(A_j^2\), and the tail is at most \(\frac12A_jT_i\). \((\frac32)^i\le6\ln\frac e{A_j}\), also for \(i=0\).
7. *Step 2.* \(A_j\le1\), \(\ln\frac e{A_j}\le\ln\frac e{a_j}\); factor 2 at the end. Correct.
8. The remark on finite subsystems after Theorem 3 (\(c=1/C_0\)) is correct.

### Theorem 1(b) (Section 3), points that I tried to break

- Only \(k_0\) and \(k_0+1\) can be active: correct, from \(\sqrt{\rho_{k_0+1}}=\sqrt{c_4}\,S^{-1}\rho_{k_0+2}\).
- \(H_k\): at least \(\frac12\rho_{k+1}\ge16\rho_k\) is available, \(6\rho_k\) is needed. \(Q_k\): \(\frac{17}{64\lambda}\rho_{k+1}\ge31\rho_{k+1}\) is available. For \(k=K-1\) condition (3.5) cannot hold at all (the mass would exceed 1); then nothing has to be done, so this case is harmless.
- Budget: \(0.1+2\cdot0.404\le0.92\). Correct. \(\|w\|\le\frac32b\) is used only after \(\|w-\beta\|\le\eta b\); correct.
- The signs serve all levels and both choices of the solver at once (Hoeffding, constant \(D\)): correct.
- (3.7), (3.8): correct for every number of moves, also for infinitely small ones. \(\vartheta\ge\eta^2/20.9\).

### Numerical checks

`n141B_AUDIT_paper_1_code/check.py` with OUTPUT.txt: Lemma 2.2 against nearly worst answers (largest value \(-0.245\), needed \(-0.125\)); the gain on \(Q_k\) (at least \(0.99\lambda\), needed \(0.75\lambda\)); the constants; the number of vectors in Section 5 against \(\log^*(m)+1\); Proposition 6(a) for random polygons. No violation. The program of the paper runs and gives no violation.

## 2. Necessary changes in the paper

### Item 1 (minor): abstract (line 39)

Wrong attribution. Nazarov writes "There exists the following Conjecture" and calls it "quite old"; the three companion papers say "an old conjecture, which Nazarov recalled in 1997 and believed to be false".

Old:

```latex
A conjecture of Nazarov on the coefficient problem in Banach spaces, which he expects to be false, is equivalent to
```

New:

```latex
An old conjecture on the coefficient problem in Banach spaces, which Nazarov recalled in 1997 and believed to be false, is equivalent to
```

### Item 2 (minor): abstract (line 39)

The upper bound is proved for \(\eta\le2^{-25}\) only.

Old:

```latex
We describe the method by a game and show that its cost is between
```

New:

```latex
We describe the method by a game and show that for small $\eta$ its cost is between
```

### Item 3 (minor): abstract (line 39)

Corollary 2 needs \(\varepsilon\le2^{-51}\).

Old:

```latex
The upper bound gives $L(V)\le C(\ln(em))^{30\eps}$ if $d(V)\ge1-\eps$, and a version
```

New:

```latex
The upper bound gives $L(V)\le C(\ln(em))^{30\eps}$ if $d(V)\ge1-\eps$ with a small $\eps$, and a version
```

### Item 4 (minor): Section 1.2, after Corollary 2 (line 86)

Not proved in this generality. Theorem 1(b) is about strategies in the game, where the full answer \(\pm u\) is added and each sign is chosen at once. A procedure that adds \(tu\) with \(|t|\le1\) after it has seen \(u\), or that asks for several answers and then chooses their signs together, also uses only (1.3), and the proof in Section 3 does not cover it (for a fraction \(t\) the gain on \(H_k\) and \(Q_k\) can disappear while the loss stays of the order \(t^2b^2/t_k^2\)).

Old:

```latex
So the exponent $C\eps$ in \cite[Theorem~8]{RED} has the right order for the method, and no refinement of the method that uses only \eqref{eq:answer} can remove the dependence on $m$.
```

New:

```latex
So the exponent $C\eps$ in \cite[Theorem~8]{RED} has the right order for the method, and no other strategy in the game can remove the dependence on $m$. (We do not consider procedures that add only a fraction of an answer, or that choose the signs of several answers together.)
```

### Item 5 (minor): Proposition 6(b) (line 127)

With "for every \(n\ge1\)" the statement has no content: \(n=1\) alone gives \(\kappa L(V_0)^\alpha\le L(V^{(1)})\le Cq^{-6}\ln(em_1)\le CAq^{-6}\). For repeated compositions, \(m_n=m_0^n\), one needs \(A\ge\ln(em_0)\), and the bound is the known one. So the last sentence of the abstract ("a composition under which also \(L\) is multiplicative would give a positive answer") does not follow from the proposition as printed. The proof needs the hypothesis only for infinitely many \(n\), and then every \(A>1\) is allowed. Items 5b and 5c belong to this one.

Old:

```latex
Suppose that for every $n\ge1$ there is a body $V^{(n)}$ in the unit ball of $\R^{m_n}$ with
```

New:

```latex
Suppose that for infinitely many $n$ there is a body $V^{(n)}$ in the unit ball of $\R^{m_n}$ with
```

### Item 5b (minor): after Proposition 6 (line 133)

Goes with item 5: the step from the proposition to the abstract.

Old:

```latex
So \eqref{eq:Q} would follow if for every $V_0$ such bodies exist with $q,\kappa,\alpha,A$ that depend only on $d(V_0)$.
```

New:

```latex
So \eqref{eq:Q} would follow if for every $V_0$ such bodies exist with $q,\kappa,\alpha,A$ that depend only on $d(V_0)$. If $m_n=m_0^n$, as for repeated compositions of a body in $\R^{m_0}$ with itself, then $\ln(em_n)\le A^n$ holds for every $A>1$ and all large $n$. So a composition of this kind under which $d$ and $L$ are at least multiplicative would give $L(V_0)\le d(V_0)^{-6}$ for all $V_0$.
```

### Item 5c (minor): Section 7, proof of (b) (line 413)

Goes with item 5.

Old:

```latex
So $(\kappa L(V_0)^\alpha)^n\le C(Aq^{-6})^n$ for all $n$. Take $n$-th roots and let $n\to\infty$.
```

New:

```latex
So $(\kappa L(V_0)^\alpha)^n\le C(Aq^{-6})^n$ for infinitely many $n$. Take $n$-th roots and let $n\to\infty$ along these $n$.
```

### Item 6 (minor): Section 1.5 (line 136)

Too strong in two ways. The game says something only about bodies with \(d(V)\) close to 1; and a counterexample needs only an unbounded cost, not one as large as in Theorem 1(b).

Old:

```latex
A counterexample has to give the answers of the opponent in Theorem~\ref{t:game}(b), or answers that are as harmful, without knowing the current vector.
```

New:

```latex
If \eqref{eq:Q} fails for bodies with $d(V)$ close to $1$, then the answers of these bodies make the cost of every strategy unbounded, as those of the opponent in Theorem~\ref{t:game}(b) do, although a body does not know the current vector.
```

## 3. The sheets

**N141.** I compared the header, the end of (xix), (xx)–(xxiii), the credits, the ideas of the proofs and the entry of the paper with the paper. (xx), (xxi), (xxii) and the header agree with it; (xx) says clearly that it is about the method. Three changes:

### S1: N141, item (xxiii)

The same as item 5.

Old:

```latex
Moreover, if for a body $K_0$ and numbers $q,\kappa,\alpha\in(0,1]$, $A\ge1$ there are for all $n$ bodies $K^{(n)}\subset B_2^{m_n}$
```

New:

```latex
Moreover, if for a body $K_0$ and numbers $q,\kappa,\alpha\in(0,1]$, $A\ge1$ there are for infinitely many $n$ bodies $K^{(n)}\subset B_2^{m_n}$
```

### S2: N141, item (xxiii)

Goes with S1.

Old:

```latex
So FD-Q3 would follow from any construction that multiplies large values of $L$ and loses only a constant factor in $d$ at each step, with constants that depend only on $d(K_0)$.
```

New:

```latex
So FD-Q3 would follow from any construction that multiplies large values of $L$ and loses only a constant factor in $d$ at each step, with constants that depend only on $d(K_0)$. (If $m_n=m_0^n$, the condition $\ln(em_n)\le A^n$ holds for every $A>1$ and all large $n$.)
```

### S3: N141, list of what is open (line 226)

The same as item 6. A counterexample needs an unbounded cost, not one of the size in (xx).

Old:

```latex
and a counterexample has to do, without knowing the current vector, as much harm as the opponent in (xx).
```

New:

```latex
and a counterexample has to make the cost of every strategy in the game of (xx) unbounded, although its answers do not depend on the current vector.
```

**N142.** Header, item (xv), credits, "open" and the entry of the paper are correct. I checked the sentence that is not in the paper: if the sum is only finite, one divides all \(a_j\) by a large \(t\) and uses \(\ln\frac{et}{a_j}\le(1+\ln t)\ln\frac e{a_j}\). "For any \(C_0>1\)" is the right form: for \(C_0=1\) the errors can be made as small as one likes at each step, and \(X\) is large. The PDF has one overfull box (1.8 pt, line 103, old text).

The entries of the paper on both sheets are to be updated by the merger.

## 4. Quotations, references, credits

- [RED, Theorem 2(b)], [RED, Theorem 8], [RED, Proposition 9], [MM, Theorem 2], [MM, Corollary 4], [CPB, Theorem 1(b)], [CPB, Theorem 8]: opened on the branch; numbers, hypotheses and exponents agree. Versions 2.1, 1.1, 1.1 are the current ones.
- (Q) and the condition \(\varphi_{\mathbb R}(c)<\infty\) of [RED] are equivalent, because \(d(sV)=s\,d(V)\) and \(L(sV)=L(V)/s\).
- [Na]: the author's text was opened; the quotation and the definition of a large space are literal. The conjecture is not his (item 1).
- [MV]: opened (arXiv math/0203275v3). [Bang], [El], [MV], [Sp], [Ta]: data agree with Crossref, as do the two DOIs on the sheet. [Bang], [El], [Sp], [Ta] were not opened; of [Sp] I read the abstract, and it is described correctly.
- Two searches (balancing games with approximate answers; results on the conjecture) found nothing earlier.

## 5. Formal points

Clean build: 10 pages, no warnings, no overfull boxes. First page and pdfauthor "Curated by Paata Ivanisvili"; the acknowledgment sentence is the prescribed one; no other product or company names, no e-mail addresses, no undefined references.

## 6. Optional improvements (tried together with Section 2: 10 pages, no warnings)

**O1**, Theorem 1(b): one opponent for all strategies, and also complex scalars. The rule in Section 3 does not depend on the strategy, and the opponent may answer with real functions, so that the state stays real. (If for \(\mathbb K=\mathbb C\) the solver may multiply an answer by any number of modulus 1, this is another game.).

Old:

```latex
\textup{(b)} Let $0<\eta\le\frac12$, $\mu\{j\}=\frac1m$ and $\K=\R$. There is $c(\eta)>0$, which does not depend on $m$, such that for every strategy of the solver there is an opponent against whom the solver does not win with a total cost below $c(\eta)(\ln m)^{\eta^2/24}$.
```

New:

```latex
\textup{(b)} Let $0<\eta\le\frac12$ and $\mu\{j\}=\frac1m$. There are $c(\eta)>0$, which does not depend on $m$, and for every $m$ an opponent against whom no strategy of the solver wins with a total cost below $c(\eta)(\ln m)^{\eta^2/24}$.
```

**O1b**, goes with O1.

Old:

```latex
We prove Theorem~\ref{t:game}(b). Now $J=\{1,\dots,m\}$, all scalars are real, and
```

New:

```latex
We prove Theorem~\ref{t:game}(b). Now $J=\{1,\dots,m\}$, the opponent answers with real functions, so that all scalars are real also if $\K=\C$, and
```

**O2**, after Theorem 3: the form without the logarithm in the hypothesis. [CPB, Theorem 8] has both forms; here the first one is proved in Step 1 (take \(w_j=\frac12z_j\) and multiply by 2), but it is not stated.

Old:

```latex
For a general constant $c$ in \eqref{eq:dual} the statement (b) is known
```

New:

```latex
The proof also shows: if only $0<a_j\le1$ and $\sum_ja_j^2\le1$, then for arbitrary $z_j\in\K$ some $F\in X$ with $\|F\|\le20$ has $|z_j+x_j(F)|\ge a_j(\ln\frac e{a_j})^{-33\eps}$ for all $j$; see \eqref{eq:step1}. For a general constant $c$ in \eqref{eq:dual} the statement (b) is known
```

**O3**, Section 1.2: the size of the earlier lower bound, which shows that overwriting is worse.

Old:

```latex
In \cite[Proposition~9]{RED} a lower bound for a smaller class of procedures was shown, in which a coordinate is either left alone or overwritten.
```

New:

```latex
In \cite[Proposition~9]{RED} the lower bound $c(\eta)(\ln m)^{\eta/3}$ was shown for a smaller class of procedures, in which a coordinate is either left alone or overwritten; so for small $\eta$ these procedures are worse than the strategy in (a).
```

DONE
