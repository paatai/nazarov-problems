Curated by Paata Ivanisvili

# Later remarks to `constructor_A.md` (N095, the upper tail at the speed of the volume in every dimension)

Constructor A, Tuesday 22 December 2026, started 05:15 PT. `constructor_A.md` (md5 787f0bdc6da11fdc647491c8c8d28988) is unchanged. This file has three parts: simpler proofs of some steps (they are used in the paper `paper/nodal-upper-tail-every-dimension`), a second check of the supplements S1–S4 of `audit_hostile_A.md` (version of 05:07 PT), and LaTeX text for S4 and S1 in the notation of the paper, in case they are to be added there.

## 1. Simpler proofs

1. **One framework for all fields.** The fields of Section 10 (holomorphic in a strip) do not need trigonometric polynomials and periodization. Take the radius $\rho_h=h$, algebraic polynomials of degree $\le\delta_1h^2$, and the window $w(s)=\prod_j\pi^{-1/2}\int_{-5\rho/2}^{5\rho/2}e^{-(s_j-v)^2}dv$. On $|\operatorname{Im}s|\le b$ the product of the window and a polynomial of norm $1$ is at most $h^Ce^{C\delta_1h}$ times $\prod_je^{-(|\operatorname{Re}s_j|-5\rho/2)_+^2/2}$. In Proposition 3.4 replace the Taylor polynomials by partial sums of the Chebyshev series of $z\mapsto L_x(4\rho z)$ in the product of the Bernstein ellipses of width $b/\rho$; the degree is then $\asymp h\rho/b$. Paper: Propositions 3.3, 4.2.
2. **Very low peaks (Section 6).** No embedding into $\mathbb R^{m+1}$ or $\mathbb R^{2m}$, no determinant formula (6.4) and no parity argument is needed. In a rational chart of fixed size (gnomonic for (K), stereographic for (S), $2\arctan$ for (T)) with $\mathsf D=1+|x|^2$ or $\prod(1+x_j^2)$, the function $u=\mathsf D^{n'}(f\circ\psi-\ell)$, for (K) $u=\mathsf D^{n/2}f\circ\psi$ if $\ell=0$ and $u=\mathsf D^n((f\circ\psi)^2-\ell^2)$ if $\ell\ne0$, is a polynomial in $\mathbb R^m$. So the functions $L_x$ of Lemma 3.3 for $\varphi=\chi u$ are polynomials of degree $O(L^q)$ themselves. If the chart is small, the factor between $u$ and $f\circ\psi-\ell$ is at most $e^{\varepsilon h}$. Paper: Section 7.
3. **Theorem 3 at every level and for every convex $S$.** The proof in [BF] §11.5 works for bounded, compactly supported densities. This is also S3 of the audit; the two proofs are independent. Paper: Section 8.1.
4. **Small ball estimate in Theorem 5.** The proof for the strip fields (Šidák's inequality for the Taylor coefficients) works for the fields of Theorem 1 as well, with one ball of radius $\sqrt d$. Paper: Section 9.4.
5. **What Lemma 2.1 adds to the trivial bound.** By Weyl's inequality $N_Y(\frac32t,2^{M/2}\eta)\le2^MN_Y(t,\eta)$, because the frequencies are covered by $2^M$ translates and a translation multiplies the evaluation map by a unitary diagonal matrix. This is enough for exact ranks. The point of Lemma 2.1 is the square of $\eta$.

## 2. Second check of the supplements of the hostile audit

I read the proofs line by line and recomputed the exponents. **S1, S2, S3, S4 are correct.** Notation of the audit.

- **S1 (Kostlan, $\ge\alpha n^m$ components), upper bound: VALID.** Lemma 4.1(ii) may be used with $\rho=2r$, since $\rho^2=4a\kappa n\le9h$. There are $\le C(a\kappa)^{-m/2}$ balls, so the peaks of height $\le2\kappa n$ number at most $C'\kappa^{m/2}n^m$. This is where the local approximation in balls of radius $\asymp\sqrt h$ is needed; a covering by unit balls would give $n^{m/2}(\kappa n)^m$, which is too much. In Section 6.2 the bound $L^q\le h/\kappa_1$ becomes $n\le h/\kappa$; the constants $C_{12}$, $l'$, $c_3$, $p'$ then depend on $\kappa$, that is, on $\alpha$, $m$, $\ell$. Nothing else changes. $\mathcal K_jh_j\ge c2^j(1+j)^{-2}n^{m+1}$, and $(1+\log h_j)^{p'}\le(C\log n+j)^{p'}$; the sum over $j$ is $\le\exp(-cn^{m+1}(\log n)^{-p'})$. The exceptional energies cost $\exp(-ce^{\kappa n})$.
- **S1, lower bound: VALID.** The norm of $h_0$ is $\le e^{Cn}$ because the coefficients of $T_d(\sqrt mw)$ are $\le C^n$ and the basis functions have multinomial coefficients $\ge1$. $\sup_{\mathbb S^m}|g|\le\|g\|_H$ since the variance is $1$. The ball of radius $\varrho=e^{-C'n}$ in the space of dimension $\mathsf D\le(n+1)^m$ has Gaussian measure $\ge\exp(-C\mathsf Dn)$.
- **S2 (far above the mean), upper bound: VALID.** $R'^2\le h$ because $R'\le c_8\Lambda^{1/m}$. The peaks of height $\le2h$ number at most $Cc_8^m\Lambda R^m$ plus a term controlled by the energies. In the proof of Proposition 5.1 the threshold $\eta_h|\mathcal C|$ may be any number that is large compared with $|\mathcal C|/\theta_j$; here it is $\frac12\mathsf N_j$ with $\theta_j\mathsf N_j\ge c2^{j/2}R'\Lambda^{1+1/m}R^m(\log\Lambda+j)^{-p}$.
- **S2, lower bound: VALID.** $\alpha|\eta+\zeta|^2\le2\alpha|\eta|^2+2\alpha|\zeta|^2$ gives $\|\psi e^{i\zeta\cdot x}\|^2_H\le Ce^{2\alpha|\zeta|^2}|D|$. In a ball of radius $d$ one needs $\asymp d^{2m}$ coefficients at the cost $\asymp d^2$ each; $(R/d)^m$ balls give $R^md^{m+2}=C\Lambda^{1+2/m}R^m$. The Gaussian correlation inequality is used for the intersection of the events in the balls. It is a published theorem (T. Royen, Far East J. Theor. Stat. 48 (2014), 139–145; R. Latała, D. Matlak, in: Geometric Aspects of Functional Analysis, Lecture Notes in Math. 2169, 2017, 265–275); these data still have to be compared with Crossref if S2 is used.
- **S3: VALID**, see part 1, item 3.
- **S4 (joint tails without separation): VALID.** Points checked: Hölder's inequality holds for the outer expectation (take measurable majorants); $w$ is increasing for $h\ge h_0$ if $\log h_0\ge p_1$; $w(2h_j)(1+j)^2\le C\theta_j$, because $1+j\le C(1+\log h_j)$ and $p_1=p+2$; the exponents of Hölder's inequality can be taken $C(1+j)^2$ with $\sum_jC^{-1}(1+j)^{-2}\le\frac12$; in the case $\mathfrak e_a(F)\ge\exp(c_8\kappa_a^{1/m})$ one has $\mathfrak e_a(F)\ge\kappa_a^{1+1/m}$ for $\kappa_a>C_1$; a peak lies in at most $Ck_0$ of the balls. The statement and the proof hold also for the fields of Theorem 3, at every level.

**Value.** S4 is the joint form of the upper bound in Theorem 5. It settles the question about joint exponential tails for the numbers of peaks in separated cells, which is listed under "Still open" on the sheet and in Section 10, (2) and (3), of `paper/nodal-upper-tail-plane` (for the fields treated there). S1 improves the bound $e^{-\gamma n}$ of Diatta and Lerario for the number of components to the exact order $n^{m+1}$ up to a power of $\log n$. S2 is a natural complement of lower priority.

**Literature for S1.** The sources that the sheet already cites are Gayet–Welschinger 2011, Diatta–Lerario 2022 (Theorem 8) and Ancona 2024. I made no new search for this supplement. If it is recorded, a search for rarefaction bounds with an exponent larger than $n$ is needed first.

## 3. Text for the paper (only if S4 and S1 are to be added)

In the paper S4 would follow Theorem 1.4, S1 would follow Corollary 1.3. The proofs use the numbering of draft 1.

```latex
\begin{theorem}[Joint tails of the local counts]\label{thm:joint}
Let $m\ge2$, let $F$ satisfy \textup{(A)}, \textup{(B)} or \textup{(C)}, let $\ell\in\R$, and $N_u=N(F-\ell;u+(0,1)^m)$ for $u\in\Z^m$. There are $c,C>0$ such that for every finite set $\cC\subset\Z^m$ and all integers $\kappa_u\ge1$
\[
\Prob\{N_u\ge\kappa_u\text{ for all }u\in\cC\}\le\prod_{u\in\cC}C\exp\bigl(-c\,\kappa_u^{1+1/m}(1+\log\kappa_u)^{-C}\bigr).
\]
\end{theorem}
```

*Proof, to be placed after Proposition 6.2:*

```latex
\begin{proof}[Proof of Theorem~\textup{\ref{thm:joint}}]
Let $\mathsf w(h)=h(1+\log h)^{-C_5-2}$, and for a peak $x$ let $\mathsf h(x)$ be its height. We take $h_0$ so large that $\mathsf w$ is increasing on $[h_0,\infty)$. We use the notation of the proof of Proposition~\ref{prop:low} for $R_1=\sqrt m$ and $k_0=3^m$, with an index $j$ for the class $h_j=2^jh_0$: let $S_j=\sum_{o\in\cC_{h_j}}(n_o-n_o')$, $S_j'=\sum_{o\in\cC_{h_j}}n_o'$ and $\theta_j=\frac12c_3h_j(1+\log h_j)^{-C_5}$. We have shown that $S_j\le e^{-\eps_0h_j}\sum_{a\in\cC}\en_a(F)$ and, for each of the $P$ families, $\Est\exp(\theta_j\sum_on_o')\le\exp(2e^{-\theta_j}|\cC|)$. H\"older's inequality holds for the outer expectation, so $\Est\exp(\theta_jS_j'/P)\le\exp(2e^{-\theta_j}|\cC|)$.

Let $\Sigma=\sum_x\mathsf w(\mathsf h(x))$, where $x$ runs through the peaks in $\bigcup_{a\in\cC}\Ball(a,\sqrt m)$ with $\mathsf h(x)\ge h_0$. Then $\Sigma\le\sum_j\mathsf w(2h_j)(S_j+S_j')$. Here $\sum_j\mathsf w(2h_j)e^{-\eps_0h_j}\le C$ and $(1+j)^2\,\mathsf w(2h_j)\le C\theta_j$. By H\"older's inequality with exponents proportional to $(1+j)^2$ and Lemma~\ref{lem:energy}(c) there is $c_7>0$ with $\Est e^{c_7\Sigma}\le C^{|\cC|}$.

Let $C'$ be a large constant. The factors with $\kappa_u\le C'$ on the right side of the claim are at least $1$ if $C$ is large, so we may assume that $\kappa_u>C'$ for all $u\in\cC$. Suppose that $N_u\ge\kappa_u$ for all $u$. The cube $u+(0,1)^m$ is convex and contained in $\Ball(u,\sqrt m)$, so this ball contains at least $\kappa_u$ peaks. By Lemma~\ref{lem:tall} there is $c_8>0$ such that either $\en_u(F)\ge\exp(c_8\kappa_u^{1/m})\ge\kappa_u^{1+1/m}$, or at least $\frac12\kappa_u$ of these peaks have height at least $c_8\kappa_u^{1/m}\ge h_0$. A peak lies in at most $C$ of the balls. So with $\mathsf S=\sum_{u\in\cC}\kappa_u^{1+1/m}(1+\log\kappa_u)^{-C_5-2}$ we have $\sum_{u\in\cC}\en_u(F)\ge c\,\mathsf S$ or $\Sigma\ge c\,\mathsf S$. By Lemma~\ref{lem:energy}(c), the bound for $\Est e^{c_7\Sigma}$ and Chebyshev's inequality, the probability of this event is at most $C^{|\cC|}e^{-c\mathsf S}$.
\end{proof}
```

```latex
\begin{theorem}[Kostlan polynomials with a number of components of the maximal order]\label{thm:maximal}
Let $m\ge2$, $\ell\in\R$ and $\alpha>0$, and let $F_n$ be Kostlan's ensemble. There are $c,C>0$ and $n_0$, depending on $m$, $\ell$ and $\alpha$, such that
\[
\Prob\{N(F_n-\ell)\ge\alpha n^m\}\le\exp\bigl(-c\,n^{m+1}(\log n)^{-C}\bigr)\qquad(n\ge n_0).
\]
There are $\alpha_*,C_*>0$, depending on $m$, with $\Prob\{N(F_n)\ge\alpha_*n^m\}\ge\exp(-C_*n^{m+1})$ for all large $n$.
\end{theorem}
```

*Changes that S1 needs in the paper.* (i) In Lemma 4.3 add: "In the cases (A) and (K) the factor $\rho^m$ can be omitted if $\rho^2\le h$." Proof: use one Taylor polynomial at $0$ on the ball of radius $\rho$; on $|s|\le4\rho$ the function is at most $e^{Ch}(1+\mathsf e_o(F)^{1/2})$. (ii) In Section 7.3 let $h\ge\kappa n$ for a fixed $\kappa\in(0,c_2]$ in place of $h\ge h_{\max}$; the region, $\delta_2$, $r$, $c_4$ and $C_8$ then depend on $\kappa$. (iii) The proof of S1 in the audit can be copied with these two changes.
