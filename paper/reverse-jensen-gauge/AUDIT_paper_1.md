Curated by Paata Ivanisvili

# Paper audit 1 of `paper/reverse-jensen-gauge/main.tex` (problem N174)

Monday 21 December 2026, started 17:42 PT, this version 18:08 PT.
Versions: audited `main.tex` md5 `7a714d8723ae8629c78480ed009b0404` (17:35 PT). The announced freeze time (at the latest 17:56 PT) passed without a change of the file; at 18:08 PT the md5 is the same. So this is taken as the frozen version, and all replacements refer to it.
`code_audit1/fixes.diff`: md5 `69151adde6e41e98c6af01437764abcf`.
The file and the code folder of the other paper auditor were not opened.

## 0. Verdict

**ACCEPT WITH FIXES. FATAL 0, MAJOR 0, MINOR 11.**
Every numbered statement is correct as printed and every proof is complete. The minor points concern one double use of a letter, one wrong parameter in an example, a few inexact or unsupported sentences, one outdated reference, and wording. All replacements were applied together to a copy: 12 pages, no warnings, no overfull boxes.

## 1. Statements and proofs

| Item | Result | What was checked |
|---|---|---|
| Theorem 1 | correct | It is Theorem 2(a) for $E=\Omega$. The function (8) is the one built in Section 4 ($E_0=\Omega\setminus\{x,y\}$, $\lambda=\frac12$, $\nu=\psi\pi$, $K=4\kappa^2$) |
| Theorem 2(a) | correct | (25)-(28), Lemma 5.1 also for limits $h$, transience paragraph, $\sigma$-finiteness of $\mu$ |
| Theorem 2(b) | correct | see 1.4 |
| Theorem 3, constant (13) | correct | $\frac1{1-\gamma\rho}=\frac{1+\rho}{1-\rho}$, $c=(1-\gamma^{-2/\beta})^{-\beta}$, $\frac2\beta=\frac1{\log_2K}$; the product is $C_0(K,\rho)$ |
| Theorem 4 | correct | (30) derived again and verified in exact arithmetic for $L\le55$ |
| Lemma 2.1, Lemma 3.1, Proposition 3.2, Lemma 4.1, Lemma 5.1, Lemma 7.1 | correct | each step derived again |
| Remarks 3.3, 4.2 | correct | m7 for Remark 3.3 |
| Section 7 (second proof, supermartingale at the end) | correct | see 1.5 |

### 1.1 Optional stopping and Fatou (Lemma 2.1)
* $A_\zeta\le\Gamma_0<\infty$ almost surely, because $\Psi\ge\Phi\ge1$ and $U\Psi(w)=\Phi(w)-1<\infty$. So (16) contains only finite terms, and $\Gamma_t\to0$ at $\zeta$.
* The last integral in (16) has mean at most $e^n\mathbb E_w\Gamma_0<\infty$ if $A_\tau\le n$; so the two integrals may be subtracted under the expectation. $A_\tau\le n$ holds for $\tau=t\wedge\inf\{s:A_s\ge n\}$ by continuity of $A$.
* Fatou is used for the nonnegative variables $e^{A_{\tau_n}}(1+\Gamma_{\tau_n})$, which are eventually equal to $e^{A_t}(1+\Gamma_t)$. The direction is the right one (upper bound for the mean of the limit). No optional stopping theorem for the supermartingale $M$ is used, and no limit of $\Phi(Z_t)$ at $\zeta$ is needed; the case $\zeta=\infty$ is covered, since $t=\infty$ is allowed in (17).
* The supermartingale inequality needs $\mathbb E_v[M_t]\le\Phi(v)$ for **all** $v$; it is trivial where $\Phi(v)=\infty$. Integrability: $\mathbb E_w[M_t]\le\Phi(w)<\infty$.
* (A1): only the Markov property at fixed times is used, also for $H_s=\mathbf 1_{\{s\le\tau\}}e^{A_s}$. (A2): $\sigma_u<\zeta\iff u<A_\zeta$, correct.

### 1.2 Proposition 3.2
* Both choices in the infimum are admissible ($s+\delta\ge\xi(z)$ in the first case, $\xi(z)$ in the second). The exponent is $\lambda(s+\delta-\xi(z))=\lambda(s-\xi(w))+\lambda\delta-\lambda(\xi(z)-\xi(w))$, so (20) applies exactly.
* (19) may be used, since $\{\xi>s+\delta\}\subset\{\xi>\xi(w)+\delta\}$ for $s\ge\xi(w)$.
* Atoms of the image measure do no harm: all tails are open, and Lemma 3.1 counts ties at most once. For a measure without atoms Lemma 3.1 is an equality.
* The start $x$: $\Psi(x)=\infty$ is a convention, $\Phi(x)=1+\int_{E_0}\Psi\,U(x,dz)\le e^{\Pi(-\infty)}$ by (18). Only $\Phi\le\Psi$ on $E$ and $\Phi(x)<\infty$ are needed in Lemma 2.1. If $d(x,x)>0$, then $x\in E_0$, and nothing changes.

### 1.3 Hypotheses on the process, the potential and the conditioning
* *Points where the Green function is infinite.* Starting points have $h(x)<\infty$. $\mathfrak m\{h=\infty\}=0$ follows from excessivity at one point and $G>0$; correct. In Theorem 1 the point $y$ is the only point with $h=\infty$.
* *Transience.* Getoor and Glover, Section 5, is stated for transient Borel right processes, with the definition that the paper gives. The derivation in Section 5.1 is correct: $G(\cdot,x)<\infty$ $\mathfrak m$-a.e., the choice of $g$, $u=\mathsf Gg<\infty$ $\mathfrak m$-a.e., $\mathsf G(g\mathbf 1_{B_n})\le n$ on $E$ by the strong Markov property at the hitting time of $B_n$, which is finely closed because $u$ is excessive.
* *$\alpha=n=2$.* "Not identically infinite" gives a finite value at one off-diagonal point (the diagonal values are infinite); the theorem on increasing sequences of harmonic functions, used first in one variable and then in the other, gives finiteness off the diagonal. Correct.
* *$q$.* No local integrability is needed. A change of $q$ on a null set is harmless, since the mean occupation measures are absolutely continuous.
* *Lifetime.* For Theorem 1, $\mathbb P_{x,y}(\zeta>t)=\int_t^\infty p_\Omega(s,x,y)\,ds/G(x,y)\to0$, so $\zeta<\infty$ almost surely; the paper does not need this.

### 1.4 Theorem 2(b)
The upper bound for the kernel uses the quasi-metric of the full process, the norm is that of the killed operator; they enter at different places, (12) and (24). $h\,U_Vg=T_V(hg)$ is right, because $\{t<\tau_V\}\in\mathcal F_t$. The two earlier reports state (b) only for $h=G(\cdot,y)$, the paper for all $h$ of the theorem. I checked this extension: the proof uses $h$ only through (25), (27) and Lemma 5.1, which hold for the limits. It can stay.

### 1.5 Section 7
Checked line by line: the blocks $W_j$ are the unions of the shells $R_k$ with $Nj+i<k<N(j+1)+i$; (33); Lemma 7.1(a) needs $w\in F$ only for the term $k=0$; the constant $\frac43$ from $K^N\ge4$; monotone convergence in $j_0$ and $j$; the geometric mean of the $N$ closed martingales. For unbounded $q$ the last paragraph is also right, since $A_\zeta<\infty$ $\mathbb P_x$-almost surely.

### 1.6 Agreement with the source
* The quotation, (1.7)-(1.10), Theorems 1.1, 1.2 and 3.1, Lemmas 2.2 and 2.4 and Corollary 3.3 were compared with the TeX source of arXiv:1403.3945 and with the text on the page of the journal: correct, with the same numbers in both. The dependence $C(\kappa,\|T\|)$ is that of Corollary 3.3. The exponent $\beta=2\log_2K$ and the factor $K^2$ are those of Lemma 2.4 with $2\kappa$ replaced by $K$.
* The source asks only: "It would be interesting to see if it has a probabilistic proof." Section 1.5 says in which sense the answer is yes, and what is not done. This is fair. See m9 for the abstract.
* Cases of equality: $q=0$ gives $1=1=1$ in (4). The case of equality in (12) with symmetric $d$ is Theorem 3.1 of the source, as the paper says.
* "The argument of [12] can be adapted to give (13)": true. With $F=D(x,\cdot)$, the jumps of the future minimum of $F$, the bound (23) at the jumps, and the adjoint of $U$ on $L^2(\mu)$ in place of $T$, the summation of the source works.

## 2. Numerical test (evidence only)
`code_audit1/check_statements.py` (output `.out`), written for this audit from the text of the paper: 3000 non-symmetric chains for Theorem 3, formulas (6)-(8), the supermartingale property in generator form and Section 7; 3000 symmetric chains for Theorem 2 (in 839 of the 1500 cases for (b), $\|T\|>1$); 3000 matrices for Lemma 4.1; Theorem 4 with (30) in rational arithmetic, $L=1,\dots,55$. No violation.

## 3. References
All 21 entries were compared with a bibliographic database: correct, except that [14] has appeared (m8). The volume number 85 for Doob (1957) is right. Opened: the source; Getoor-Glover (Section 5: class of processes, transience, existence of the transform); Bogdan-Hansen-Jakubowski (Theorem 3.2, see m6); Bogdan-Jakubowski-Sydor (Theorem 1); arXiv:2011.04083 (the quotation is exact, the two-sided bound is there); arXiv:1511.03188; Stummer-Sturm (introduction and Theorem 3.1). Confirmed from secondary sources: the numbers Dellacherie-Meyer IV.50, Kechris 21.10, Chung-Zhao 2.2, 2.3, 5.1, and the use of the level sets $\{h=2^m\}$ by Cranston and McConnell. Not opened: Heinonen, Frink, Doob, the book on stable processes, Chung-Walsh; they are used only for standard facts or for the attribution.

*Novelty.* Searches for a probabilistic proof of (1.10), for forms of Khas'minskii's lemma with unbounded mean and for later work on the source: nothing that contains Theorems 2(b), 3 (in this generality) or 4, or a probabilistic proof. The wording "as far as we know" is right. The credit to the source and to the monotone versions of Khas'minskii's lemma is fair.

## 4. Writing
Author line, acknowledgment sentence, title, subject classes and keywords: in order. No other names, addresses or tools. No undefined reference. The abstract claims nothing beyond the theorems. The paper does not claim more than the sheet, except for 1.4 above and the transience paragraph; both are proved in the text and were checked here.

## 5. Issues, with exact replacement text
All old texts occur exactly once in the file. `fixes.diff` contains all of them (use `patch -p1` in the paper folder).

**m1 (MINOR; Section 1.3 and 1.4).** The letter $D$ is defined in Section 1.2 for the function $d$ of (5) on $\Omega\setminus\{y\}$; there $D(y,\cdot)$ has no meaning. The ratio $D(x,\cdot)/D(y,\cdot)$ of the source is formed with the metric that belongs to $\varrho$ (in the source: to $1/K$). Two places.

Old:
```
A chain of integration points is split at the places where the future minimum of the ratio $D(x,\cdot)/D(y,\cdot)$ jumps, and one sums
```
New:
```
Let $\widetilde D$ be the metric that belongs to $\varrho$ (Lemma~\ref{lem:metr}). A chain of integration points is split at the places where the future minimum of $\widetilde D(x,\cdot)/\widetilde D(y,\cdot)$ jumps, and one sums
```

**m1b (MINOR; Section 1.4).** second place of m1

Old:
```
the scale (there the ratio $D(x,\cdot)/D(y,\cdot)$)
```
New:
```
the scale (there the ratio $\widetilde D(x,\cdot)/\widetilde D(y,\cdot)$)
```

**m2 (MINOR; Section 1.4).** By (7), $\xi=\beta\log D(x,\cdot)$ with $\beta=2\log_2K$. The formula for $\mathbb R^n$ is right only with another exponent, $\beta=n-2$; this must be said.

Old:
```
up to an additive constant if one takes $D(u,w)=\frac{|u-w|}{|u-y|\,|w-y|}$, which is a metric with $d=c_nD^{n-2}$.
```
New:
```
up to an additive constant if one takes $\beta=n-2$ and $D(u,w)=\frac{|u-w|}{|u-y|\,|w-y|}$, which is a metric with $d=c_nD^\beta$.
```

**m3 (MINOR; Section 1.5).** Not accurate: the usual proof of Khas'minskii's lemma iterates the Markov property, $\mathbb E_w[A_\zeta^n]\le n!\,\eta^n$; it uses neither a comparison of starting points nor a supermartingale.

Old:
```
The proof uses first-step analysis, a comparison of the mean occupation from different starting points and a supermartingale, as the proof of Khas'minskii's lemma does.
```
New:
```
The proof uses first-step analysis, a comparison of the mean occupation from different starting points and a supermartingale, in the manner of Khas'minskii's lemma.
```

**m4 (MINOR; Theorem 2(a)).** The quantifier for $x$ is missing in the first sentence of (a); (b) has it.

Old:
```
\item[(a)] If $\|T\|<1$, then $\E^h_x[e^{A_\zeta}]\le\exp(C\,\E^h_x[A_\zeta])$ with the constant
```
New:
```
\item[(a)] If $\|T\|<1$, then $\E^h_x[e^{A_\zeta}]\le\exp(C\,\E^h_x[A_\zeta])$ for all $x\in E$ with $h(x)<\infty$, with the constant
```

**m5 (MINOR; Section 1.2, after Theorem 2).** The assertion on the killed process has no reason or reference. A short reason: for Brownian motion and a set $V$ that is not connected, the Green function of the killed process is $0$ between different components, and (1) needs positive values.

Old:
```
The Green function of the process killed on leaving $V$ need not be quasi-metrically modifiable.
```
New:
```
The Green function of the process killed on leaving $V$ need not be quasi-metrically modifiable; it may even have zeros.
```

**m6 (MINOR; Section 1.3).** The theorem of Bogdan, Hansen and Jakubowski is relative to a control function $f$: $K1_{S_j}f\le\eta f$ on $S_j$, $K1_{S_j}f\le\beta f$, and the bound is for $\sum_mK^mf$.

Old:
```
If the kernel is small on each slice and bounded from slice to slice, then its Neumann series is at most a local constant times an exponential of the number of slices.
```
New:
```
If, relative to a control function, the kernel is small on each slice and bounded from slice to slice, then its Neumann series is bounded by a local constant times an exponential of the number of slices.
```

**m7 (MINOR; Remark 3.3).** The measure $\omega$ of the last kernel is not introduced; it must be $\sigma$-finite, since Theorem 3 needs a $\sigma$-finite $\mu$.

Old:
```
For a quasi-metrically modifiable Borel kernel $\mathcal K$ on a Lusin space, the kernel
```
New:
```
For a quasi-metrically modifiable Borel kernel $\mathcal K$ on a Lusin space with a $\sigma$-finite measure $\omega$, the kernel
```

**m8 (MINOR; References).** The paper has appeared.

Old:
```
\emph{Positive solutions and harmonic measure for Schr\"odinger operators in uniform domains}, arXiv:2011.04083 (2020).
```
New:
```
\emph{Positive solutions and harmonic measure for Schr\"odinger operators in uniform domains}, Pure Appl. Funct. Anal. \textbf{7} (2022), no.~3, 993--1024; arXiv:2011.04083.
```

**m9 (MINOR; Abstract).** The source says only: "It would be interesting to see if it has a probabilistic proof."

Old:
```
Their proof is analytic, and they asked for a probabilistic one.
```
New:
```
Their proof is analytic, and they asked whether there is a probabilistic one.
```

**m10 (MINOR; Section 1.4).** Language.

Old:
```
corrected by an infimum that allows to skip scales that carry too much mass.
```
New:
```
corrected by an infimum that allows one to skip scales that carry too much mass.
```

**m11 (MINOR; Section 1.4).** Language: "in the mean".

Old:
```
the path from $w$ collects in the mean at most $cK^2$ times as much as the path from $x$.
```
New:
```
the path from $w$ collects on average at most $cK^2$ times as much as the path from $x$.
```
