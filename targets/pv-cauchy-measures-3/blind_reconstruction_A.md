Curated by Paata Ivanisvili

# Blind reconstruction (level 1) of `blind_statements_A.md` (N054, target pv-cauchy-measures-3)

Started 07:40 PT, 22 December 2026. Statements file: md5 c39500be89215296481ac8693f3ef5a4. Opened: only this file and the rules for blind reconstructions. All proofs below are my own; the literature was looked at after they had been written (Section 11).

## 0. Verdicts

| Statement | Verdict | Where |
|---|---|---|
| (E1), (E2) | **VALID** | §3 |
| Theorem 1(a) | **VALID** | §4 (if), §5 (only if) |
| Theorem 1(b) | **VALID** | §4 (if), §6 (only if) |
| Theorem 1(c) | **VALID** | §5 |
| Corollary 2 | **VALID**, if "carried by $\gamma^n$" means that $\gamma^n$ is the union of the arcs that define $\nu_n$ | §7 |
| Theorem 3(a), (b), (c) | **VALID** | §8 |
| Theorem 4 | **VALID** | §9 |

One remark on the wording (Corollary 2, §7); otherwise the statements are correct as they stand.

**Route.** *Theorem 1.* On the line $\int(\psi+iH\psi)^4=0$ gives $\|\psi\|_4\le\sqrt6\,\|H\psi\|_{L^4(A)}$ for every real $\psi$ that vanishes off $A$, with a constant that does not depend on $A$. A compactness argument with $(C\psi)^2=2C(\psi\,C(\psi))$ extends this to all subsets of a fixed finite union of $C^1$ arcs. By duality the equation $C(\tau)=h$ on $A$ can be solved with $\|\tau\|_1\le S\|h\|_{4/3}$, $S$ independent of $A$. So it is enough to replace $\nu$ by a nearby measure on arcs and points whose principal value is small in $L^{4/3}$, not only in weak $L^1$. This is possible: choose a compact $E'\subset E$ on which the density, the growth and the maximal function are bounded. The part of $\nu$ at the distance less than $\delta$ from $E'$ can be omitted, because the equation $C(\nu)=0$ gives a bound in $L^2(E')$ for its principal value that is uniform in $\delta$. The rest is replaced by finitely many point masses, and these by very short arcs. *Theorem 3.* Krein's formula for $\log C\nu$, Scheffé's lemma, and the level lines of $\operatorname{Im}\Phi$. *Theorem 4.* Multiplication by an outer function and a uniqueness theorem for functions in $N^+$ from both sides with $\mathcal H^1\{|w|>t\}=o(1/t)$.

---

## 1. Notation and facts that are used

$\Gamma$ is a finite union of pairwise disjoint $C^1$ arcs, or the graph of a Lipschitz function. $L^p(\Gamma)=L^p(\mathcal H^1|_\Gamma)$; $dw=\tau_\Gamma\,d\mathcal H^1$ with $|\tau_\Gamma|=1$. For $\psi\in L^p(\Gamma)$ write $C(\psi)=C(\psi\,dw)$. $C_*\nu=\sup_{r>0}|C_r\nu|$. $H\psi(x)=\frac1\pi\,\mathrm{p.v.}\!\int\frac{\psi(t)dt}{x-t}$ on $\mathbb R$; so $C(\psi\,dt)=\pi H\psi$.

**(F1)** For $1<p<\infty$ the operator $\psi\mapsto C_*(\psi\,dw)$ is bounded on $L^p(\Gamma)$; for a graph the norm depends only on $p$ and the Lipschitz constant (Coifman–McIntosh–Meyer, Ann. of Math. 116 (1982), 361–387, for $L^2$, and Calderón–Zygmund theory; a $C^1$ arc is a finite union of overlapping pieces of graphs, and the kernel is bounded between points at a positive distance). The $k$-th Calderón commutator with a real Lipschitz function $\gamma$ has a norm $\le C(1+k)^4\|\gamma'\|_\infty^k$ on $L^2$ (same paper), and so $\le C(1+k)^{C}\|\gamma'\|_\infty^k$ on $L^4$.

**(F2)** (Mattila–Melnikov, Proc. Amer. Math. Soc. 120 (1994), 143–149, Theorems 2.1 and 3.1; checked.) For every finite complex measure $\nu$ on $\mathbb C$ and every Lipschitz graph $\Gamma$: $\mathcal H^1\{x\in\Gamma:C_*\nu(x)>t\}\le C_\Gamma\|\nu\|/t$ for $t>0$, where $C_\Gamma$ depends only on the Lipschitz constant, and $C(\nu)(x)$ exists for $\mathcal H^1$-almost every $x\in\Gamma$. As a $C^1$ arc is a finite union of pieces of (rotated) graphs, the same holds for our $\Gamma$. ($\nu$ need not be carried by $\Gamma$.)

**(F3)** (Plemelj) If $\nu=g\,dw$, $g\in L^1(\Gamma)$, then $C\nu$ has non-tangential boundary values $(C\nu)_\pm=C(\nu)\mp\pi i\,g$ almost everywhere on $\Gamma$, $+$ on the left side; and $\sup_{0<\eta<\eta_0}|C\nu(x+\eta n)|\le C(C_*\nu(x)+M_\Gamma g(x))$ for directions $n$ transversal to $\Gamma$.

**(F4)** For a finite positive measure $\mu$ on $\mathbb C$, $\sup_{r>0}\mu(B(x,r))/r<\infty$ for $\mathcal H^1$-almost every $x$.

**(F5)** A countably 1-rectifiable set is covered, up to an $\mathcal H^1$-null set, by countably many $C^1$ arcs.

**(1.1)** $\displaystyle\int C(\psi)\,\tau\,dw=-\int\psi\,C(\tau)\,dw$ for $\psi\in L^4(\Gamma)$, $\tau\in L^{4/3}(\Gamma)$ (Fubini for the truncated kernels, then (F1)).

**(1.2)** For $\psi\in L^2(\Gamma)$ and $z\notin\Gamma$: $(C(\psi dw)(z))^2=2\displaystyle\int_\Gamma\frac{\psi(w)\,C(\psi)(w)}{z-w}\,dw$. Indeed $\frac1{(z-w)(z-w')}=\frac1{w-w'}\big(\frac1{z-w}-\frac1{z-w'}\big)$; integrate over $|w-w'|>r$, use the symmetry, and let $r\to0$ with (F1).

**Theorems from textbooks** (Sections 8, 9).
- *Helson–Szegő; Hunt–Muckenhoupt–Wheeden:* for a weight $\varpi\ge0$ on $\mathbb R$: $H$ is bounded on $L^2(\varpi dx)$ $\iff$ $\varpi\in A_2$ $\iff$ $\log\varpi=u_1+Hu_2$ with $u_1,u_2\in L^\infty$, $\|u_2\|_\infty<\frac\pi2$.
- *F. and M. Riesz:* in a Jordan domain with a rectifiable boundary harmonic measure and length have the same null sets, and the conformal map from the disc has a non-zero angular derivative almost everywhere (Garnett–Marshall, Harmonic Measure, Theorem VI.1.2, Corollary VI.1.3). So a positive harmonic function has finite non-tangential limits almost everywhere with respect to length (Fatou).
- *Denjoy–Wolff, Berkson–Porta:* a one-parameter semigroup of analytic maps of $\mathbb C_+$ into itself without fixed points has one Denjoy–Wolff point in $\mathbb R\cup\{\infty\}$; it is $\infty$ if and only if the generator $\frac d{dt}\phi_t|_{t=0}$ has a non-negative imaginary part.
- *Smirnov:* $F\in N^+(\mathbb C_+)$ with boundary values in $L^p$ belongs to $H^p$; an analytic $F$ is in $N^+$ if and only if $\log^+|F|$ is at most the Poisson integral of $\log^+|F_+|$ (Duren, Theory of $H^p$ Spaces, Section 2.5).

The first three were compared with their statements in the literature after the proofs had been written (arXiv:2405.02725, Section 1; lecture notes of Bishop on Chapter VI of Garnett–Marshall; arXiv:2510.20953, Section 2 and Lemma 4.1), as well as (F1) (statement and commutator bound in arXiv:2311.01068, Section 3) and (F2) (original paper, first page and Theorems 2.1, 3.1).

---

## 2. A uniform inequality and its dual

**Lemma 1.** Let $A\subset\mathbb R$ be measurable and let $\psi\in L^4(\mathbb R)$ vanish off $A$. If $\psi$ is real, then $\|\psi\|_4\le\sqrt6\,\|H\psi\|_{L^4(A)}$; if $\psi$ is complex, then $\|\psi\|_4\le2\sqrt6\,\|H\psi\|_{L^4(A)}$.

*Proof.* Let $\psi$ be real. $u=\psi+iH\psi$ is the boundary function of an element of $H^4(\mathbb C_+)$, so $u^4\in H^1(\mathbb C_+)$ and $\int u^4dx=0$. The real part is $\int\psi^4-6\int\psi^2(H\psi)^2+\int(H\psi)^4=0$. As $\psi=0$ off $A$,
$$\int_A\psi^4\le6\int_A\psi^2(H\psi)^2\le6\Big(\int_A\psi^4\Big)^{1/2}\Big(\int_A(H\psi)^4\Big)^{1/2}.$$
For complex $\psi=\psi_1+i\psi_2$ use $|H\psi_i|\le|H\psi|$. $\square$

**Lemma 2 (uniform lower bound).** Let $\Gamma$ be a finite union of pairwise disjoint $C^1$ arcs. There is $S=S(\Gamma)$ such that for every measurable $A\subset\Gamma$ and every $\psi\in L^4(\Gamma)$ that vanishes off $A$
$$\|\psi\|_{L^4}\le S\,\|C(\psi)\|_{L^4(A)} .\tag{2.1}$$

*Proof.* *Graphs with a small constant.* Let $\Gamma_0=\{t+i\gamma(t)\}$, $\|\gamma'\|_\infty\le\lambda\le\frac12$, $\zeta(t)=t+i\gamma(t)$. The operator $f\mapsto\mathrm{p.v.}\int\frac{f(t)\zeta'(t)dt}{\zeta(x)-\zeta(t)}$ differs from $\pi H$ by an operator of norm $\le C\lambda$ on $L^4(\mathbb R)$ (expand in the Calderón commutators, whose norms are $\le C(1+k)^C\lambda^k$ by Coifman–McIntosh–Meyer). So by Lemma 1 there is an absolute $\lambda_0$ such that (2.1) holds on $\Gamma_0$ with an absolute constant $S_0$ if $\lambda\le\lambda_0$. The same is true for rotated graphs, because $dw/(z-w)$ is invariant under rotations.
*The general case.* If (2.1) fails, there are $A_n\subset\Gamma$ and $\psi_n$, $\psi_n=0$ off $A_n$, $\|\psi_n\|_4=1$, $\|C(\psi_n)\|_{L^4(A_n)}\to0$, and we may assume that $\psi_n\to\psi$ weakly in $L^4(\Gamma)$. *We have $\psi=0$:* for $z\notin\Gamma$, by (1.2),
$$\big(C(\psi_ndw)(z)\big)^2=2\int_{A_n}\frac{\psi_n\,C(\psi_n)}{z-w}\,dw\to0,$$
because $\|\psi_nC(\psi_n)\|_{L^1(A_n)}\le C\|\psi_n\|_4\|C(\psi_n)\|_{L^4(A_n)}$. The left side tends to $(C(\psi dw)(z))^2$. So $C(\psi dw)=0$ off $\Gamma$, and $\psi=0$ by (F3).
*Localisation.* Every point of $\Gamma$ has a relatively open neighbourhood in $\Gamma$ that is contained in a rotated graph with constant $\le\lambda_0$. Let $I_1,\dots,I_N$ be finitely many of them that cover $\Gamma$, and let $\chi_i\in C_c^\infty(\mathbb C)$, $\sum\chi_i=1$ on $\Gamma$, $\operatorname{supp}\chi_i\cap\Gamma\subset I_i$. Then
$$C(\chi_i\psi_n)=\chi_i\,C(\psi_n)+k_i\psi_n,\qquad k_i\psi(x)=\int_\Gamma\frac{\chi_i(w)-\chi_i(x)}{x-w}\,\psi(w)\,dw .$$
The kernel of $k_i$ is bounded. As $\psi_n\to0$ weakly, $k_i\psi_n\to0$ pointwise and boundedly, so in $L^4(\Gamma)$. By the first part, applied to $A_n\cap I_i$, $\|\chi_i\psi_n\|_4\le S_0(\|\chi_iC(\psi_n)\|_{L^4(A_n)}+\|k_i\psi_n\|_4)\to0$ for each $i$. So $\|\psi_n\|_4\to0$, a contradiction. $\square$

**Lemma 3 (uniform solvability).** Let $\Gamma$ be as in Lemma 2. For every measurable $A\subset\Gamma$ and every $h\in L^{4/3}(A)$ there is $\tau\in L^{4/3}(A)$ with
$$C(\tau\,dw)=h\ \text{ a.e. on }A,\qquad\|\tau\|_{L^{4/3}}\le S\|h\|_{L^{4/3}(A)},\qquad\|\tau\|_{L^1}\le S\,\mathcal H^1(\Gamma)^{1/4}\|h\|_{L^{4/3}(A)} .$$
If $\Gamma\subset\mathbb R$ and $h$ is real, then $\tau$ can be chosen real.

*Proof.* The operator $T:L^4(A)\to L^4(A)$, $T\psi=1_AC(\psi)$, is bounded and $\|\psi\|\le S\|T\psi\|$. By the Hahn–Banach theorem, for every $h\in L^{4/3}(A)$ the functional $T\psi\mapsto-\int_A\psi h\,dw$ on the range of $T$ extends to $L^4(A)$ with the norm $\le S\|h\|_{4/3}$; so there is $\tau\in L^{4/3}(A)$ with $\int_AT\psi\,\tau\,dw=-\int_A\psi h\,dw$ for all $\psi$. By (1.1) the left side is $-\int_A\psi\,C(\tau)dw$; so $C(\tau)=h$ on $A$. On $\mathbb R$ the real part of $\tau$ does the same for real $h$. $\square$

*Remark.* With $L^2$ in place of $L^4$ the inequality fails already for one interval, so an exponent different from $2$ is essential. On the line Lemma 3 says that the finite Hilbert transform of $L^{4/3}(A)$ is onto, with a right inverse bounded uniformly in $A$. This agrees with the known facts: for $p\ne2$ this operator is Fredholm on $L^p(A)$ if and only if $A$ is a finite union of intervals, and for $p<2$ its kernel has infinite dimension otherwise (Widom; Clancey, Trans. Amer. Math. Soc. 212 (1975), 347–354).

---

## 3. Elementary solutions

Let $\gamma_1,\dots,\gamma_m$ be pairwise disjoint $C^1$ arcs, $A=\bigcup\gamma_i$, $\rho$ as in the statements. $\rho$ is continuous up to both sides of the arcs at interior points, $\rho_-=-\rho_+$ there, $\rho\ne0$ off the end points, and $|\rho(z)|\asymp|z-a|^{1/2}$ near an end point $a$.

**Lemma 4.** Let $R_0$ be analytic in $U\setminus A$, $U$ a neighbourhood of $A$, and suppose: (i) near every interior point of an arc the maximal functions $\sup_{0<\eta<\eta_0}|R_0(w\pm\eta n)|$ are integrable, and the boundary values from both sides agree a.e.; (ii) $\int_{B(a,t)}|R_0|\,d\mathrm{area}=o(t)$ as $t\to0$ for every end point $a$. Then $R_0$ extends analytically to $U$.

*Proof.* *Interior points.* In a small neighbourhood $V$ the arc is a graph over its tangent; let $n$ be the normal direction. For $\varphi\in C_c^\infty(V)$ let $R_\eta(z)=R_0(z\pm\eta n)$ above, respectively below the arc. By Green's formula $\int R_\eta\bar\partial\varphi\,d\mathrm{area}=\pm\frac1{2i}\int_{\text{arc}}\varphi(w)\,(R_0(w+\eta n)-R_0(w-\eta n))\,dw\to0$ as $\eta\to0$, by dominated convergence. The left side tends to $\int R_0\bar\partial\varphi$. So $\bar\partial R_0=0$ in $V$, and $R_0$ is analytic by Weyl's lemma. *End points.* Now $R_0$ has isolated singularities at the end points. The coefficient of $(z-a)^{-k}$, $k\ge1$, is at most $\frac{r^{k-1}}{2\pi}\int_{|z-a|=r}|R_0||dz|$ for all small $r$; the mean over $r\in(\frac t2,t)$ is at most $Ct^{k-2}\int_{B(a,t)}|R_0|=o(t^{k-1})$. So it is $0$. $\square$

**(E2), and (E1) as the case without poles.** Let $R$ be as in (E2) ($R=P$ in (E1)), let $m_j$ be the residue of $R/\rho$ at $c_j$, $g=\frac i\pi\frac R{\rho_+}$ and $\nu=\sum_jm_j\delta_{c_j}+g\,dw$. As $|g(w)|\le C|w-a|^{-1/2}$ near the end points, $\nu$ is finite. $\frac R\rho-C\nu$ is analytic off $A$ and bounded near the $c_j$. On the arcs the jump of $C\nu$ is $-2\pi ig=\frac{2R}{\rho_+}$ by (F3), which is the jump of $\frac R\rho$. Condition (i) of Lemma 4 holds ($g$ is continuous at interior points, so its maximal functions are locally in $L^2$). Condition (ii) holds: $\int_{B(a,t)}|z-a|^{-1/2}\le Ct^{3/2}$, and $\int_{B(a,t)}|C(g\,dw)|\le Ct\int_{|w-a|<2t}|g||dw|+Ct^2\int_{|w-a|\ge2t}\frac{|g||dw|}{|w-a|}+Ct^2\le Ct^{3/2}$. So $\frac R\rho-C\nu$ is entire and $O(1/z)$, hence $0$. On the arcs $C(\nu)=\frac12((C\nu)_++(C\nu)_-)=0$ a.e. At $c_j$ the value $C(\nu)(c_j)=\int_{w\ne c_j}\frac{d\nu(w)}{c_j-w}$ is the constant term of the Laurent expansion of $C\nu=R/\rho$, so $0$. Hence $\nu$ is a solution; $m_j\ne0$, because $R$ has a pole at $c_j$ and $\rho(c_j)\ne0,\infty$. $\square$

**Lemma 5 (converse).** Let $Z$ be a finite set, $Z\cap A=\emptyset$, and $\nu'=\sum_{z\in Z}m_z\delta_z+g'dw$ with $m_z\ne0$, $g'\in L^{4/3}(A)$, $C(\nu')=0$ a.e. on $A$, and $C(\nu')(z)=0$ for $z\in Z$. Then $\nu'$ is an elementary solution for the arcs $\gamma_1,\dots,\gamma_m$, with atoms exactly at $Z$. If $Z=\emptyset$, then $C\nu'=P/\rho$ with a polynomial $P$ of degree $<m$. If moreover $A\subset\mathbb R$ and $\nu'$ is real, then $P$ is real.

*Proof.* Let $u=C\nu'$, $R=\rho u$. By (F3) and $C(\nu')=0$, $u_-=-u_+$ a.e. on $A$, so $R_+=R_-$. The maximal functions of $R$ are locally in $L^{4/3}$ by (F3), (F1). $\int_{B(a,t)}|u|\,d\mathrm{area}\le\|\nu'\|\sup_w\int_{B(a,t)}\frac{d\mathrm{area}(z)}{|z-w|}\le Ct$ and $|\rho|\le Ct^{1/2}$ on $B(a,t)$, so (ii) of Lemma 4 holds. Hence $R$ is analytic in $\mathbb C\setminus Z$, with simple poles at the points of $Z$; at infinity $R=O(z^{m-1})$. So $R$ is rational, and a polynomial of degree $<m$ if $Z=\emptyset$. $R/\rho=O(1/z)$, and the constant term of $u$ at $z\in Z$ is $C(\nu')(z)=0$. By (F3) $g'=\frac i\pi u_+$. In the last case $\overline{u(\bar z)}=u(z)$ and $\overline{\rho(\bar z)}=\rho(z)$, so $P$ is real. $\square$

---

## 4. Limits of solutions: the "if" parts of Theorem 1

**Lemma 6.** Let $\nu_n$ be solutions of the form (finitely many atoms) $+\,g_n\,dw$ on finite unions $A_n$ of $C^1$ arcs with $C(\nu_n)=0$ a.e. on $A_n$, and $\|\nu_n-\nu\|\to0$. Then $\nu=\sum_jm_j\delta_{z_j}+g\,\mathcal H^1|_{E}$ with a countably 1-rectifiable $E$, and $C(\nu)(x)$ exists and is $0$ for $\mathcal H^1$-almost every $x$ with $g(x)\ne0$.

*Proof.* Let $E=\bigcup A_n$. $\nu$ is carried by $E$ and countably many points. The non-atomic part of $\nu$ is the limit in norm of the non-atomic parts of the $\nu_n$, which are absolutely continuous with respect to $\mathcal H^1|_E$; so it has the form $g\,\mathcal H^1|_E$. Pass to a subsequence with $\sum\|\nu_n-\nu\|<\infty$. Then the densities converge to $g$ a.e. on $E$. Let $c$ be one of the countably many arcs. By (F2) $\sum_n\mathcal H^1\{x\in c:C_*(\nu_n-\nu)>t\}<\infty$ for every $t>0$, so $C(\nu_n)(x)\to C(\nu)(x)$ for almost every $x\in c$ (all principal values exist a.e. on $c$). If $g(x)\ne0$, then for almost every such $x$ the density of $\nu_n$ at $x$ is $\ne0$ for large $n$, so $x\in A_n$ and $C(\nu_n)(x)=0$. Hence $C(\nu)(x)=0$. $\square$

This gives the "if" part of Theorem 1(a) ($\nu$ has no atoms), and of Theorem 1(b), where the atoms are taken care of by the hypothesis.

---

## 5. Theorem 1(a), (c): solutions without atoms are limits of elementary solutions

Let $\nu\ne0$ be a solution without atoms, $\nu=g\,\mathcal H^1|_E$, $g\ne0$ on $E$, and $\varepsilon>0$.

**Step 1 (a good compact set).** There are a finite union $\Gamma_0$ of pairwise disjoint $C^1$ arcs, a compact $E'\subset\Gamma_0\cap E$ and $M<\infty$ with
$$|\nu|(\mathbb C\setminus E')<\varepsilon;\qquad\nu|_{E'}=g_1\,dw,\ |g_1|\le M;\qquad|\nu|(B(x,r))\le Mr\ (r>0),\quad C_*\nu(x)\le M,\quad C(\nu)(x)=0\quad\text{for all }x\in E'.\tag{5.1}$$
By (F5) there are arcs $c_1,\dots,c_N$ and pairwise disjoint compact sets $K_i\subset E\cap c_i$ with $|\nu|(\mathbb C\setminus\bigcup K_i)<\frac\varepsilon2$. As the $K_i$ have positive distances, $K_i$ is covered by finitely many disjoint subarcs of $c_i$ so close to $K_i$ that all these subarcs are pairwise disjoint; $\Gamma_0$ is their union. The other properties hold for almost every point of $\bigcup K_i$ (with $M$ depending on the point), by (F4), (F2) and the hypothesis; so they hold with one $M$ on a compact subset that carries all but $\frac\varepsilon2$ of the mass. If $\nu$ is carried by $\mathbb R$, take $\Gamma_0\subset\mathbb R$ an interval.

Let $d(w)=\operatorname{dist}(w,E')$, and for $\delta>0$: $\sigma_\delta=\nu|_{\{0<d<\delta\}}$, $\nu^{far}_\delta=\nu|_{\{d\ge\delta\}}$. So $\nu=\nu|_{E'}+\sigma_\delta+\nu_\delta^{far}$ and $\|\sigma_\delta\|\to0$ as $\delta\to0$.

**Step 2 (the near part can be omitted).** *$\|C(\sigma_\delta)\|_{L^{4/3}(E')}\to0$ as $\delta\to0$.*
*(i) $\|C(\sigma_\delta)\|_{L^2(E')}\le C$ with $C$ independent of $\delta\in(0,1)$.* On $E'$ $C(\sigma_\delta)=-C(\nu|_{E'})-C(\nu^{far}_\delta)$ a.e. The first term is in $L^2(E')$ by (F1), as $g_1$ is bounded. For $x\in E'$ and $d(w)\ge\delta$ we have $|x-w|\ge\delta$; so
$$C(\nu_\delta^{far})(x)=C_{\delta/2}\nu(x)-C_{\delta/2}\mu_\delta(x),\qquad\mu_\delta=\nu|_{\{d<\delta\}} ,$$
and $|C_{\delta/2}\nu(x)|\le M$. Let $y_1,\dots,y_k$ be a maximal set of points of $E'$ with mutual distances $\ge\delta$. Divide $\{d<\delta\}$ into Borel sets $P_i\subset B(y_i,2\delta)$; $|\nu|(P_i)\le2M\delta$. Let $B_i=\Gamma_0\cap B(y_i,\frac\delta2)$; these sets are disjoint, and $\mathcal H^1(B_i)\ge c_0\delta$, $c_0=c_0(\Gamma_0)>0$. Put $\kappa=\sum_i\frac{\nu(P_i)}{\mathcal H^1(B_i)}1_{B_i}$; $|\kappa|\le2M/c_0$. For $x\in E'$
$$\big|C_{\delta/2}\mu_\delta(x)-C_{\delta/2}(\kappa\mathcal H^1|_{\Gamma_0})(x)\big|\le C M+C\delta\sum_{|x-y_i|>10\delta}\frac{|\nu|(P_i)}{|x-y_i|^2}\le CM+C\delta\int_{|x-w|>8\delta}\frac{d|\nu|(w)}{|x-w|^2}\le C'M :$$
the at most $C$ indices with $|x-y_i|\le10\delta$ contribute at most $\frac2\delta\cdot2|\nu|(P_i)\le8M$ each; for the others $P_i$ and $B_i$ lie outside $B(x,\frac\delta2)$ and have the same total mass; the last integral is $\le CM/\delta$ by (5.1). By (F1) $\|C_{\delta/2}(\kappa\mathcal H^1|_{\Gamma_0})\|_{L^2(\Gamma_0)}\le C\|\kappa\|_{L^2}\le C$. This proves (i).
*(ii)* By (F2) $\mathcal H^1\{x\in E':|C(\sigma_\delta)|>t\}\le C\|\sigma_\delta\|/t\to0$ for every $t>0$. With (i) and Hölder's inequality $\int_{E'}|C(\sigma_\delta)|^{4/3}\le t^{4/3}\mathcal H^1(E')+\big(\int_{E'}|C(\sigma_\delta)|^2\big)^{2/3}\mathcal H^1\{\dots>t\}^{1/3}$. $\square$

**Step 3 (points in place of the far part).** Fix $\eta>0$, and $\delta$ with $\|C(\sigma_\delta)\|_{L^{4/3}(E')}\le\eta$. Divide $\{d\ge\delta\}$, up to a set of small $|\nu|$-measure outside a large disc, into finitely many Borel sets $R_l$ of small diameter, choose $w_l\in R_l$ and put $\mathsf D=\sum_lc_l\delta_{w_l}$, $c_l=\nu(R_l)$. Since $|\frac1{x-w}-\frac1{x-w'}|\le\frac{|w-w'|}{\delta^2}$ for $x\in E'$ and $d(w),d(w')\ge\delta$, we can achieve $\sup_{E'}|C(\mathsf D)-C(\nu^{far}_\delta)|\le\eta$. So
$$\|\mathsf D\|\le|\nu|(\mathbb C\setminus E')<\varepsilon,\qquad\|C(\nu|_{E'}+\mathsf D)\|_{L^{4/3}(E')}\le\eta+C\eta .\tag{5.2}$$
If $\nu$ is carried by $\mathbb R$ (and real), so is $\mathsf D$.

**Step 4 (arcs in place of $E'$).** For small $\eta'>0$ the set $\{x\in\Gamma_0:d(x)<\eta'\}$ is a union of disjoint relatively open subarcs; finitely many of them cover $E'$, and in each of these choose a closed non-degenerate subarc that contains the part of $E'$ in it. So there are finite unions $\gamma\subset\Gamma_0\cap\{d<\frac\delta2\}$ of disjoint $C^1$ arcs with $E'\subset\gamma$ and $\mathcal H^1(\gamma\setminus E')$ as small as we like. The function $h=C(\nu|_{E'}+\mathsf D)$ is in $L^2(\Gamma_0\cap\{d<\frac\delta2\})$, since $g_1$ and, there, $C(\mathsf D)$ are bounded. So we can choose $\gamma$ with $\|h\|_{L^{4/3}(\gamma)}\le C\eta$. By Lemma 3 **for $\Gamma_0$** there is $\tau_1\in L^{4/3}(\gamma)$ with $C(\tau_1)=-h$ on $\gamma$ and $\|\tau_1\|_{L^1}\le C(\Gamma_0)\eta$. The constant does not depend on $\delta,\mathsf D,\gamma$. Hence
$$\nu_1=\nu|_{E'}+\tau_1dw+\mathsf D,\qquad C(\nu_1)=0\ \text{a.e. on }\gamma .$$

**Step 5 (short arcs in place of the points).** The points $w_l$ do not lie on $\gamma$. Let $S_l$ be segments with the centres $w_l$ (in $\mathbb R$, if $\nu$ is carried by $\mathbb R$), pairwise disjoint and disjoint from $\gamma$, and $\Gamma=\gamma\cup\bigcup S_l$. For small $s>0$ let $J_l\subset S_l$ have the centre $w_l$ and the half length $s$, and let $\kappa_l^s$ be the probability measure on $J_l$ with the density $\frac1\pi(s^2-|w-w_l|^2)^{-1/2}$. Up to a rotation $C\kappa_l^s(z)=((z-w_l)^2-s^2)^{-1/2}$, and $C(\kappa_l^s)=0$ on $J_l$. Let $\nu_2^s=\nu|_{E'}+\tau_1dw+\sum_lc_l\kappa_l^s$ and $A_s=\gamma\cup\bigcup J_l$. On $\gamma$ $C(\nu_2^s)=C(\sum c_l\kappa_l^s-\mathsf D)=O(s^2)$; on $J_l$ $|C(\nu_2^s)|$ is bounded uniformly in $s$, because only the measures at a positive distance contribute, and $\mathcal H^1(J_l)=2s$. So $\|C(\nu_2^s)\|_{L^{4/3}(A_s)}\to0$ as $s\to0$. By Lemma 3 for the fixed set $\Gamma$ there is $\tau_2^s\in L^{4/3}(A_s)$ with $C(\tau_2^s)=-C(\nu_2^s)$ on $A_s$ and $\|\tau_2^s\|_{L^1}\to0$. Let $\nu'=\nu_2^s+\tau_2^sdw$ with a small $s$.

**Conclusion.** $\nu'=g'dw$ on the finite union $A_s$ of disjoint $C^1$ arcs, $g'\in L^{4/3}(A_s)$, $C(\nu')=0$ a.e. on $A_s$. By Lemma 5 $\nu'$ is an elementary solution without atoms, and
$$\|\nu-\nu'\|\le|\nu|(\mathbb C\setminus E')+\|\tau_1\|_{L^1}+\|\mathsf D\|+\|\tau_2^s\|_{L^1}\le2\varepsilon+C(\Gamma_0)\eta+o(1).$$
As $\eta$ is arbitrary, this proves (a). If $\nu$ is carried by $\mathbb R$, all arcs are intervals of $\mathbb R$; if $\nu$ is real, then $\mathsf D$, $h$, $\tau_1$, $\tau_2^s$ can be taken real, so $\nu'$ is real and $P$ has real coefficients (Lemma 5). This proves (c). $\square$

---

## 6. Theorem 1(b), "only if"

Let $\nu=\sum_jm_j\delta_{z_j}+g\,\mathcal H^1|_E$ be a solution. At every atom $C(\nu)(z_j)=0$ by definition. Let $\varepsilon>0$, let $Z=\{z_1,\dots,z_J\}$ be finitely many atoms with $\sum_{j>J}|m_j|<\varepsilon$, $\nu_Z=\sum_{j\le J}m_j\delta_{z_j}$, $\nu^0=\nu-\nu_Z$. Choose $\Gamma_0,E',M$ as in Step 1 with (5.1) for the measure $\nu$ (atoms included), with $|\nu^0|(\mathbb C\setminus E')<2\varepsilon$ and $Z\cap E'=\emptyset$ (remove small discs about the $z_j$). If $g=0$, let $E'=\Gamma_0=\emptyset$. Let $\Delta=\frac14\min(\operatorname{dist}(Z,E'),\min_{i\ne j}|z_i-z_j|)$.

*Approximation.* Step 2 holds as before for $\sigma_\delta=\nu|_{\{0<d<\delta\}}$, $\delta<\Delta$. For $0<r<\Delta$ let $\nu^{disc}=\nu^0|_{\bigcup_j\bar B(z_j,r)}$ and let $\nu^{far}$ be the restriction of $\nu^0$ to $\{d\ge\delta\}\setminus\bigcup_j\bar B(z_j,r)$. So $\nu=\nu_Z+\nu|_{E'}+\sigma_\delta+\nu^{disc}+\nu^{far}$. On $E'$
$$C(\nu_Z+\nu|_{E'}+\nu^{far})=-C(\sigma_\delta)-C(\nu^{disc}),$$
which tends to $0$ in $L^{4/3}(E')$ as $\delta,r\to0$. At $z_i$, with $'$ for the omission of the atom at $z_i$ itself,
$$C(\nu_Z+\nu|_{E'}+\nu^{far})'(z_i)=C_r\nu(z_i)-C(\sigma_\delta)(z_i)-\sum_{j\ne i}C(\nu^0|_{\bar B(z_j,r)})(z_i)\to0,$$
because $C_r\nu(z_i)\to C(\nu)(z_i)=0$ and the other terms are at most $\frac1\Delta(\|\sigma_\delta\|+\|\nu^{disc}\|)$. As in Steps 3, 4 we obtain, for given $\eta>0$: a finite sum $\mathsf D$ of point masses with $\|\mathsf D\|<2\varepsilon$ at points $w_l\notin Z$ with $d(w_l)\ge\delta$ (the parts $R_l$ of $\{d\ge\delta\}\setminus\bigcup\bar B(z_j,r)$ are so small that $C(\mathsf D)-C(\nu^{far})$ is small on $E'$ and at the $z_i$), a finite union $\gamma\subset\Gamma_0\cap\{d<\frac\delta2\}$ of disjoint arcs, and $\tau_1\in L^{4/3}(\gamma)$ with $\|\tau_1\|_{L^1}\le C(\Gamma_0)\eta$ such that $\nu_1=\nu_Z+\nu|_{E'}+\tau_1dw+\mathsf D$ satisfies
$$C(\nu_1)=0\text{ a.e. on }\gamma,\qquad e_i:=C(\nu_1)'(z_i),\ |e_i|\le C_1\eta\quad(i\le J),$$
$C_1$ independent of $\eta$ (the contribution of $\tau_1$ to $e_i$ is at most $\|\tau_1\|_{L^1}/\Delta$).

*Correction at the atoms.* Let $0<\vartheta<\Delta$ and $y_j=z_j+\vartheta e^{i\alpha}$, $\alpha$ chosen such that the $y_j$ are different from all $w_l$. By Lemma 3 for $\Gamma_0$ there is $\tau^{(j)}\in L^{4/3}(\gamma)$ with $C(\tau^{(j)})(x)=-\frac1{x-y_j}$ on $\gamma$, $\|\tau^{(j)}\|_{L^1}\le K_1$; here and below $K_1$ depends on $\Gamma_0$ and $\Delta$ only, since $|x-y_j|\ge\Delta$ on $\gamma$. The matrix
$$M^0_{ij}=\frac1{z_i-y_j}+C(\tau^{(j)})(z_i)\qquad(i,j\le J)$$
has diagonal entries of modulus $\ge\frac1\vartheta-K_1$ and other entries of modulus $\le K_1$ (with a larger $K_1$). We fix $\vartheta$, depending on $\Gamma_0,\Delta,J$ only, such that $M^0$ is invertible with $\|(M^0)^{-1}\|_{\ell^\infty\to\ell^\infty}\le2\vartheta$.

*Short arcs.* As in Step 5 take segments $S_l\ni w_l$ and $S_j'\ni y_j$ (centres), pairwise disjoint and disjoint from $\gamma\cup Z$, $\Gamma=\gamma\cup\bigcup S_l\cup\bigcup S_j'$, the short segments $J_l,J_j'$ of half length $s$, the measures $\kappa_l^s$ and $\kappa_j'^s$, and $A_s=\gamma\cup\bigcup J_l\cup\bigcup J_j'$. As there, Lemma 3 for $\Gamma$ gives $\tau_2^s,\tau_2^{(j),s}\in L^{4/3}(A_s)$ with $L^1$ norms that tend to $0$ as $s\to0$, such that
$$\nu_3^s=\nu_Z+\nu|_{E'}+\tau_1dw+\sum_lc_l\kappa_l^s+\tau_2^sdw,\qquad\omega_j^s=\kappa_j'^s+\tau^{(j)}dw+\tau_2^{(j),s}dw$$
satisfy $C(\nu_3^s)=C(\omega_j^s)=0$ a.e. on $A_s$. As $s\to0$, $C(\nu_3^s)'(z_i)\to e_i$ and $C(\omega_j^s)(z_i)\to M^0_{ij}$, since $Z$ has a positive distance from $\Gamma$. So for small $s$ there is $q\in\mathbb C^J$ with $\sum_jC(\omega_j^s)(z_i)q_j=-C(\nu_3^s)'(z_i)$ for all $i$ and $|q|_\infty\le4\vartheta C_1\eta$. Put $\nu'=\nu_3^s+\sum_jq_j\omega_j^s$. Then $C(\nu')=0$ a.e. on $A_s$, $C(\nu')(z_i)=0$ for $i\le J$, the atoms of $\nu'$ are $m_i\delta_{z_i}$, $i\le J$, and the density on $A_s$ is in $L^{4/3}$. By Lemma 5 $\nu'$ is an elementary solution, and $\|\nu-\nu'\|\le|\nu^0|(\mathbb C\setminus E')+\|\mathsf D\|+C\eta+o(1)\le4\varepsilon+C\eta+o(1)$, $C$ independent of $\eta$. $\square$

---

## 7. Corollary 2

*Only if.* Let $C(g\mathcal H^1|_E)=0$ a.e. on $E$; $g$ may vanish on a part of $E$. In Section 5 the condition $g\ne0$ on $E$ was used only to know $C(\nu)=0$ a.e. on $E$. So Step 1 gives $E'\subset E$ with, in addition, $\mathcal H^1(E\setminus E')<\varepsilon$, as $\mathcal H^1(E)<\infty$. The arcs of the elementary solution are $A_s=\gamma\cup\bigcup J_l$, and $\mathcal H^1(E\triangle A_s)\le\mathcal H^1(E\setminus E')+\mathcal H^1(\gamma\setminus E')+\sum\mathcal H^1(J_l)$ is as small as we like.
*If.* Pass to a subsequence with $\sum(\|\nu_n-\nu\|+\mathcal H^1(E\setminus\gamma^n))<\infty$. Then almost every $x\in E$ belongs to $\gamma^n$ for all large $n$, $C(\nu_n)=0$ a.e. on $\gamma^n$, and $C(\nu_n)\to C(\nu)$ a.e. on $E$ as in Lemma 6 ((F5) for $E$). $\square$

*Remark on the wording.* Here $\gamma^n$ must be the union of the arcs that define $\nu_n$, that is $C\nu_n=P_n/\rho_{\gamma^n}$. If "carried by $\gamma^n$" only means $|\nu_n|(\mathbb C\setminus\gamma^n)=0$, the "if" part is false: let $\nu$ be the elementary solution $\frac{dx}{\pi\sqrt{x(1-x)}}$ on $[0,1]$, $E=\gamma^n=[0,1]\cup[2,3]$ and $\nu_n=\nu$; then $C(\nu)\ne0$ on $[2,3]$.

---

## 8. Theorem 3

$\nu\ge0$ on $\mathbb R$, $0<m=\nu(\mathbb R)<\infty$, $f=C\nu$. In $\mathbb C_+$ $\operatorname{Im}f(z)=-\operatorname{Im}z\int\frac{d\nu(t)}{|z-t|^2}<0$; $f(\bar z)=\overline{f(z)}$; $iyf(iy)\to m$ as $y\to\infty$. For almost every $x$ the non-tangential limit $f_+(x)$ from $\mathbb C_+$ is finite and $\ne0$, $\operatorname{Re}f_+=C(\nu)$, $-\frac1\pi\operatorname{Im}f_+=g$ is the density of the absolutely continuous part of $\nu$.

### 8.1 Part (a)
*A formula for all $\nu$.* Let $\arg f\in(-\pi,0)$ in $\mathbb C_+$, $\xi(t)=-\frac1\pi\arg f_+(t)\in[0,1]$, and $d=1_{(-\infty,0)}-\xi$. $\operatorname{Im}(\log f(z)-\log\frac mz)$ is the Poisson integral of $\pi d$ ($\arg\frac1z\in(-\pi,0)$ has the boundary values $0$ for $t>0$ and $-\pi$ for $t<0$). So with a real constant $c$
$$\log\frac{zf(z)}m=c+\int d(t)\Big(\frac1{t-z}-\frac t{1+t^2}\Big)dt .$$
Note $-t\,d(t)\ge0$. For $z=iy$, $y>1$, the real part is $c+\int\frac{-t\,d(t)}{1+t^2}\cdot\frac{y^2-1}{t^2+y^2}dt$. It tends to $0$ as $y\to\infty$, and $\frac{y^2-1}{t^2+y^2}$ increases to $1$. By monotone convergence $\int\frac{|t||d(t)|}{1+t^2}dt=-c<\infty$. This is (i), and
$$f(z)=\frac mz\exp\int\frac{d(t)\,dt}{t-z}\qquad(z\in\mathbb C_+;\text{ by symmetry also in }\mathbb C_-).\tag{8.1}$$
*Necessity.* Let $\nu$ be a solution without atoms. By the known structure $\nu=g\,dx$; let $E=\{g>0\}$. On $E$ $f_+=C(\nu)-\pi ig=-\pi ig$, so $\xi=\frac12$; off $E$ $f_+$ is real, $\xi\in\{0,1\}$. With $F=\{\xi=0\}\setminus E$ we get $\xi=1-\frac121_E-1_F$, so $d=\frac121_E+1_F-1_{(0,\infty)}$ a.e. (8.1) and $\pi g=|f_+|$ on $E$ give (ii), and (iii) is $\nu(\mathbb R)=m$.
*Sufficiency and the last claim.* Let $m>0$ and disjoint $E,F$ satisfy (i), and define $f$ by (8.1). $\operatorname{Im}\log f$ is the Poisson integral of $-\pi(1-\frac121_E-1_F)\in[-\pi,0]$, so $\operatorname{Im}f\le0$ in $\mathbb C_+$. By (i) and dominated convergence $\int\frac{|d(t)|dt}{|t-iy|}\to0$, so $iyf(iy)\to m$. Hence $f=C\tilde\nu$ with a positive measure $\tilde\nu$, $\tilde\nu(\mathbb R)=m$. The density of its absolutely continuous part is $-\frac1\pi\operatorname{Im}f_+$, which is the function $g$ of (ii) on $E$ (there $\arg f_+=-\frac\pi2$) and $0$ elsewhere. So $\int_Eg\le m$ always. If (iii) holds, then $\tilde\nu=g\,dx=\nu$, it has no atoms, and $C(\nu)=\operatorname{Re}f_+=0$ a.e. on $E$. $\square$

### 8.2 Part (c)
*Step functions.* Let $E_n,F_n$ and $G_n=\mathbb R\setminus(E_n\cup F_n)$ be finite unions of intervals such that, from left to right, the first interval belongs to $G_n$, the last one to $F_n$, and an interval of $G_n$ is never followed directly by one of $F_n$. Let $E_n=\bigcup_{j\le k}[a_j,b_j]$. Then $k\ge1$, and in each gap $(b_j,a_{j+1})$ there is $\lambda_j\in[b_j,a_{j+1}]$ with $F_n$ on its left and $G_n$ on its right. The function $m\prod(z-\lambda_j)/\prod((z-a_j)(z-b_j))^{1/2}$ has on $\mathbb R$ (from $\mathbb C_+$) the argument $-\pi$ on $G_n$, $-\frac\pi2$ on $E_n$, $0$ on $F_n$ (check from right to left), and is $\sim\frac mz$ at infinity; so it is the function (8.1) for $(m,E_n,F_n)$. By (E1) it is $C\nu_n$ with a solution $\nu_n$ without atoms; $\nu_n\ge0$ by 8.1, and $\nu_n(\mathbb R)=m$.
*Approximation.* Let $\nu$ be a solution without atoms, with $(m,E,F)$ from (a), $G=\mathbb R\setminus(E\cup F)$. By (i) and since $(E,F,G)$ is a measurable partition, there are step partitions with $\int\frac{|d_n-d|}{1+|t|}dt\to0$ and $|(E_n\triangle E)\cap[-T,T]|\to0$ for every $T$: outside a large interval $[-T,T]$ take $G_n$ on the left and $F_n$ on the right ($d_n=0$ there), inside approximate by finitely many intervals, and put a very short interval of $E_n$ wherever an interval of $F_n$ follows directly one of $G_n$. Then $\int\frac{d_n(t)dt}{t-x}\to\int\frac{d(t)dt}{t-x}$ (principal values) in measure on every bounded interval: for $|x|\le T$ the part $|t|>2T$ of the difference is at most $2\int_{|t|>2T}|d_n-d|\frac{dt}{|t|}$, and the rest is the Hilbert transform of a function that tends to $0$ in $L^1$. So for a subsequence the densities $g_n$ of $\nu_n$ converge to $g$ a.e. on $\mathbb R$. As $g_n,g\ge0$ and $\int g_n=m=\int g$ by (iii), $\int|g_n-g|\to0$ by Scheffé's lemma. $\square$

### 8.3 Part (b): the domain
Let $\Phi_\nu(z)$ be a primitive of $f$ with $\operatorname{Im}\Phi_\nu(z)=\int\arg(z-t)\,d\nu(t)$, $\arg\in(0,\pi)$. This is the Poisson integral of $V(x)=\pi\nu((x,\infty))+\frac\pi2\nu(\{x\})$, a non-increasing function with the limits $\pi m$ at $-\infty$ and $0$ at $+\infty$. So $0<\operatorname{Im}\Phi_\nu<\pi m$ with both bounds sharp; this is the normalisation of the statement, $\Phi=\Phi_\nu+$ real constant.
*Level lines.* For $y>0$ $x\mapsto\operatorname{Im}\Phi(x+iy)$ is strictly decreasing ($\partial_x\operatorname{Im}\Phi=\operatorname{Im}f<0$) from $\pi m$ to $0$. So for every $v\in(0,\pi m)$ the set $\{\operatorname{Im}\Phi=v\}$ is a curve $x=X_v(y)$, $0<y<\infty$, $X_v$ analytic. Along it $\frac{d}{dy}\Phi=f\cdot(X_v'+i)$ is real, say $\kappa(y)$, and $\operatorname{Im}f=\kappa\operatorname{Im}\frac1{X_v'+i}=-\frac\kappa{1+X_v'^2}$; so $\kappa>0$ and $\kappa\ge|f|$. Hence $\operatorname{Re}\Phi$ is strictly increasing along the curve: **$\Phi$ is injective.** As $|z|\to\infty$, $\operatorname{Im}\Phi(z)-m\arg z\to0$ uniformly; so for $y\to\infty$ the curve lies in a Stolz angle at $\infty$, where $|zf(z)|\to m$; so $\kappa(y)\ge\frac cy$ and $\operatorname{Re}\Phi\to+\infty$. With $H(v)=\lim_{y\to0}\operatorname{Re}\Phi(X_v(y)+iy)\in[-\infty,\infty)$ we get
$$\Phi(\mathbb C_+)=\Omega:=\{u+iv:0<v<\pi m,\ u>H(v)\}.$$
$\Omega$ is open, which means that $H$ is upper semicontinuous.
*The point $x(v)$.* Let $a_v=\sup\{V>v\}$, $b_v=\inf\{V<v\}$; $-\infty<a_v\le b_v<\infty$. If $a_v<b_v$, then $V=v$ on $(a_v,b_v)$; this happens for at most countably many $v$. For the other $v$ let $x(v)=a_v=b_v$. For $x'<x(v)$ there is $x''\in(x',x(v)]$ with $V(x'')>v$, and $\operatorname{Im}\Phi(x''+iy)\to V(x'')$; so $X_v(y)>x''$ for small $y$. In the same way from the right. So $X_v(y)+iy\to x(v)$ as $y\to0$, that is
$$\Phi^{-1}(u+iv)\to x(v)\qquad(u\downarrow H(v)).\tag{8.2}$$
$v\mapsto x(v)$ is the generalised inverse of $V$; so $|\{v:x(v)\in S\}|=\pi\nu(S)$ for every Borel set $S$. $\hfill(8.3)$

### 8.4 Part (b): the criterion (T)
**(1) Points with a derivative.** *Let $x\in\mathbb R$ be no atom, and let $f$ have at $x$ a finite non-tangential limit $\alpha$ with $\operatorname{Im}\alpha<0$; let $v=V(x)\in(0,\pi m)$ and $c=\operatorname{Re}\alpha/\operatorname{Im}\alpha=\cot(\arg\alpha)$. Then $H(v)>-\infty$, and for every $\varepsilon>0$ there is $r>0$ with*
$$H(v')\le H(v)+c\,(v'-v)+\varepsilon|v'-v|\qquad\text{for }|v'-v|<r.\tag{8.4}$$
Integration of $f$ gives $\Phi(z)=w_0+\alpha(z-x)+o(|z-x|)$ in every Stolz angle at $x$, $\operatorname{Im}w_0=v$. By Rouché's theorem on discs of radius comparable to $|z-x|$, for every $\eta>0$ $\Omega$ contains a sector $\{w_0+te^{i\beta}:\arg\alpha+\eta<\beta<\arg\alpha+\pi-\eta,0<t<t_\eta\}$, where $\arg\alpha\in(-\pi,0)$. In particular $w_0+t\in\Omega$ for small $t>0$, so $H(v)\le\operatorname{Re}w_0$; and $w_0\notin\Omega$, since $\Phi(x+iy)\to w_0$ and $\Phi:\mathbb C_+\to\Omega$ is a homeomorphism. So $H(v)=\operatorname{Re}w_0$. For $v'>v$ the points of the sector on the line $\operatorname{Im}w=v'$ have real parts down to $\operatorname{Re}w_0+(v'-v)\cot(\arg\alpha-\eta)$, for $v'<v$ down to $\operatorname{Re}w_0+(v'-v)\cot(\arg\alpha+\eta)$. As $\cot$ is continuous on $(-\pi,0)$, (8.4) follows.

**(2) Necessity of (T).** Let $\nu=g\,dx$ be a solution without atoms. For $\nu$-almost every $x$ $f_+(x)=-\pi ig(x)$, $0<g(x)<\infty$, so (1) applies with $c=0$, and (8.4) is (T) at $v=V(x)$. By (8.3) this is the case for almost every $v$.

**(3) (T) almost everywhere excludes atoms.** Let $\nu(\{x_0\})=m_0>0$ and $V(x_0+)<v<V(x_0-)=V(x_0+)+\pi m_0$. $\operatorname{Im}\Phi(z)-m_0\arg(z-x_0)\to V(x_0+)$ as $z\to x_0$. So the curve $X_v(y)+iy$ tends to $x_0$ with $\arg(z-x_0)\to\frac{v-V(x_0+)}{m_0}\in(0,\pi)$, that is inside a Stolz angle, where $(z-x_0)f(z)\to m_0$. So $\kappa(y)\ge|f|\ge\frac cy$ for small $y$, and $H(v)=-\infty$ on an interval of $v$.

**(4) (T) almost everywhere excludes a singular part.** Let $\nu$ have no atoms and suppose that the singular part $\nu_s$ is not $0$; let $S$ be a Borel null set with $\nu_s(\mathbb R\setminus S)=0$. By (8.3) $|\{v:x(v)\in S\}|\ge\pi\nu_s(\mathbb R)>0$. For $k\in\mathbb N$ let $A_k$ be the set of all $v$ with $H(v)\ge-k$ and $H(v')\le H(v)+|v'-v|$ for all $v'\in(0,\pi m)$ with $|v'-v|<\frac1k$. By (T) $\bigcup A_k$ has full measure. So there are $k$ and an open interval $I\subset(0,\pi m)$ of length $<\frac1k$ such that $\{v\in A_k\cap I:x(v)\in S\}$ has positive outer measure. On $A_k\cap I$ $|H(v)-H(v')|\le|v-v'|$. Let $L(v)=\inf_{v_0\in A_k\cap I}(H(v_0)+|v-v_0|)$, a function with the Lipschitz constant $1$ on $I$, $H\le L$ on $I$ and $H=L$ on $A_k\cap I$. Let $A'$ be the relative closure of $A_k\cap I$ in $I$; as $H$ is upper semicontinuous, $L\le H$ on $A'$, so $H=L$ on $A'$. The set $W=\{v\in A':x(v)\in S\}$ is measurable and $|W|>0$.
For a large number $N$ the domain $\Omega'=\{u+iv:v\in I,L(v)<u<N\}\subset\Omega$ is a Lipschitz domain. The set $\{L(v)+iv:v\in W\}\subset\partial\Omega'$ has positive length, so positive harmonic measure (F. and M. Riesz). As $|S|=0$, there is a positive harmonic function $p$ in $\mathbb C_+$ with $p(z)\to+\infty$ as $z\to x$, for every $x\in S$: $p=\sum_n\mathcal P[1_{O_n}]$ with open sets $O_n\supset S$, $|O_n|<2^{-n}$. $p\circ\Phi^{-1}$ is a positive harmonic function in $\Omega'$, so it has finite non-tangential limits almost everywhere with respect to harmonic measure. But for $v\in W$ (except countably many) it tends to $+\infty$ along the horizontal segment that ends at $L(v)+iv=H(v)+iv$, by (8.2), and this approach is non-tangential in $\Omega'$. A contradiction.

**(5) (T) almost everywhere implies that $\nu$ is a solution.** By (3), (4) $\nu=g\,dx$. For $\nu$-almost every $x$ (1) applies, with $c(x)=\operatorname{Re}f_+(x)/\operatorname{Im}f_+(x)$. We have to show that $c=0$ $\nu$-a.e., since $C(\nu)=\operatorname{Re}f_+$. Suppose that $\{v:c(x(v))>0\}$ is not a null set. Then for some $k$ the set $A_k^+$ of all $v$ for which (8.4) holds with $c(x(v))\ge\frac2k$, $\varepsilon=\frac1k$, $r=\frac1k$, is not a null set. For $v_1<v_2$ in $A_k^+$, $v_2-v_1<\frac1k$, (8.4) at $v=v_2$, $v'=v_1$ gives $H(v_2)-H(v_1)\ge\frac1k(v_2-v_1)$. All but countably many points $v_1\in A_k^+$ are limits from the right of points $v_2\in A_k^+$; so (T) fails at all these $v_1$, a contradiction. The case $c<0$ is symmetric (use (8.4) at $v_1$ and limits from the left). $\square$

### 8.5 Part (b): existence and uniqueness
*Existence.* Let $m>0$ and let $H:(0,\pi m)\to[-\infty,\infty)$ be upper semicontinuous. $\Omega$ is open; it is connected and simply connected, since $H$ is bounded above on compact intervals and $\Omega+t\subset\Omega$ for $t>0$. Let $\Phi:\mathbb C_+\to\Omega$ be conformal and $\phi_t=\Phi^{-1}\circ(\Phi+t)$, $t>0$, a semigroup of analytic maps of $\mathbb C_+$ into itself without fixed points. By the Denjoy–Wolff theorem they have a common Denjoy–Wolff point on $\mathbb R\cup\{\infty\}$; composing $\Phi$ with an automorphism we may assume that it is $\infty$. Then $\operatorname{Im}\phi_t(z)\ge\operatorname{Im}z$ (Wolff's lemma), and $\frac{\phi_t(z)-z}t\to\frac1{\Phi'(z)}$ as $t\to0$ gives $\operatorname{Im}\Phi'\le0$. $\operatorname{Im}\Phi$ is bounded, so it is the Poisson integral of its boundary function $V_0$, and $V_0$ is non-increasing because $\partial_x\operatorname{Im}\Phi\le0$. So $V_0(x)=c_0+\pi\nu((x,\infty))$ a.e. with a finite positive measure $\nu$. Then $\operatorname{Im}\Phi=c_0+\operatorname{Im}\Phi_\nu$, so $\Phi'=C\nu$. The range of $\operatorname{Im}\Phi$ is $(0,\pi m)$, so $c_0=0$ and $\nu(\mathbb R)=m$.
*Uniqueness.* Let $\nu_1,\nu_2$ have the same $m$, and the same $H$ up to a constant; after adding a real constant, $\Phi_1(\mathbb C_+)=\Phi_2(\mathbb C_+)$. $A=\Phi_1^{-1}\circ\Phi_2$ is an automorphism of $\mathbb C_+$. It maps the level line $\{\operatorname{Im}\Phi_2=v\}$ to $\{\operatorname{Im}\Phi_1=v\}$, and the end with $\operatorname{Re}\Phi_2\to+\infty$, which is $\infty$ by 8.3, to the end with $\operatorname{Re}\Phi_1\to+\infty$. So $A(\infty)=\infty$, $A(z)=az+b$, $a>0$, and $C\nu_2(z)=a\,C\nu_1(az+b)$; so $\nu_2$ is the image of $\nu_1$ under $t\mapsto\frac{t-b}a$. Conversely such images have the same $m$ and the same $H$ up to a constant. $\square$

---

## 9. Theorem 4

### 9.1 Function theory on $\Omega_\pm$
Let $\Pi:\mathbb C_+\to\Omega_+$ be conformal, $\Pi(\infty)=\infty$. For $|\beta-\frac\pi2|\le\frac\pi2-\arctan\operatorname{Lip}(\gamma)$ we have $\Omega_++te^{i\beta}\subset\Omega_+$, $t>0$, and the argument of 8.5 gives $\operatorname{Im}\frac{e^{i\beta}}{\Pi'}\ge0$. So $|\arg\Pi'|\le\arctan\operatorname{Lip}(\gamma)<\frac\pi2$ and $|\Pi'|$ and $|\Pi'|^{-1}$ are $A_2$ weights on $\mathbb R$ (Helson–Szegő). Arc length on $\Gamma$ corresponds to $|\Pi'|dx$. $E^2(\Omega_+)$ consists of the $F$ with $(F\circ\Pi)(\Pi')^{1/2}\in H^2(\mathbb C_+)$; $N^+(\Omega_+)$ of the $F$ with $F\circ\Pi\in N^+$. The same for $\Omega_-$.
- **(N1)** For $\psi\in L^2(\Gamma)$ $C(\psi dw)\in E^2(\Omega_\pm)$ (Coifman–McIntosh–Meyer), and $F\in E^2(\Omega_+)$ satisfies $\frac1{2\pi i}\int_\Gamma\frac{F_+(\zeta)d\zeta}{\zeta-z}=F(z)$ for $z\in\Omega_+$ and $=0$ for $z\in\Omega_-$; similarly for $\Omega_-$ with the opposite sign.
- **(N2)** For real $\lambda\in L^2(\Gamma)$ there is $\Lambda\in E^2(\Omega_+)$ with $\operatorname{Re}\Lambda=\lambda$ on $\Gamma$, $\|\Lambda\|_{L^2(\Gamma)}\le C\|\lambda\|_{L^2(\Gamma)}$ (the Hilbert transform is bounded on $L^2(|\Pi'|dx)$), and $\operatorname{Re}\Lambda$ is the Poisson integral of $\lambda$. So $\exp(-\Lambda)$ is outer.
- **(N3)** $F\in N^+(\Omega_+)$ with boundary values in $L^2(\Gamma)$ belongs to $E^2(\Omega_+)$ (Smirnov).
- **(N4)** The harmonic measure $\omega_z$ of $\Omega_+$ has a density in $L^2(\Gamma)$ with respect to arc length: $\int\frac{(\operatorname{Im}\zeta_0)^2}{\pi^2|x-\zeta_0|^4}\frac{dx}{|\Pi'(x)|}<\infty$, $\Pi(\zeta_0)=z$, as $|\Pi'|^{-1}\in A_2$. So $\omega_z(B)\le C_z\mathcal H^1(B)^{1/2}$.
- **(N5)** *If $\nu=g\,dw$, $g\in L^1(\Gamma)$, then $C\nu\in N^+(\Omega_\pm)$.* Let $g_n\in L^2\cap L^1$, $g_n\to g$ in $L^1$, $u_n=C(g_ndw)\in E^2\subset N^+$, $u=C\nu$. $u_n\to u$ in $\Omega_+$, and the boundary values converge in measure on $\Gamma$ by (F2), (F3). $\log^+|u_n(z)|\le\int\log^+|u_n|d\omega_z$. By (F2), (F3), (N4) $\omega_z\{\log^+|u_n|>\sigma\}\le C_z(Ce^{-\sigma})^{1/2}$ uniformly in $n$; so we may pass to the limit: $\log^+|u(z)|\le\int\log^+|u_+|d\omega_z$. This characterises $N^+$.
- **(N6)** *$s=\exp(b/2)$ and $1/s$ are outer functions in $\Omega_\pm$.* $b=C(1_Edw)\in E^2(\Omega_\pm)$, so $b\circ\Pi\in N^+$, and its boundary values are integrable with respect to $\omega_z$ by (N4). By Smirnov's theorem $b$ is the Poisson integral of its boundary values. So $\log|s^{\pm1}|=\pm\frac12\operatorname{Re}b$ is.

**Lemma 7 (uniqueness).** Let $w_\pm\in N^+(\Omega_\pm)$ have the same boundary values $w$ a.e. on $\Gamma$, and let $t\,\mathcal H^1\{|w|>t\}$ be bounded for $t>0$ and tend to $0$ as $t\to\infty$. Then $w_+=0$ and $w_-=0$.

*Proof.* Let $\epsilon(t)=\sup_{\sigma\ge t}\sigma\mathcal H^1\{|w|>\sigma\}\to0$. For $t>0$ let $\lambda_t=\log^+\frac{|w|}t$ on $\Gamma$. $\int_\Gamma\lambda_t^2=\int_0^\infty2a\,\mathcal H^1\{|w|>te^a\}da\le\frac{2\epsilon(t)}t$. Let $\Lambda_t^\pm\in E^2(\Omega_\pm)$ be as in (N2) and $F_t^\pm=\exp(-\Lambda_t^\pm)$; so $|F_t^\pm|=\min(1,\frac t{|w|})$ on $\Gamma$, $\int_\Gamma|\operatorname{Im}\Lambda_t^\pm|^2\le C\frac{\epsilon(t)}t$, and $\Lambda_t^\pm(z)\to0$ as $t\to\infty$ for every $z$. The function $w_\pm F_t^\pm\in N^+(\Omega_\pm)$ has the boundary values of modulus $\min(|w|,t)$, and
$$\int_\Gamma\min(|w|,t)^2=\int_0^t2\sigma\mathcal H^1\{|w|>\sigma\}d\sigma<\infty,\qquad\text{and this is }o(t)\text{ as }t\to\infty .$$
So $w_\pm F_t^\pm\in E^2(\Omega_\pm)$ by (N3). Let $z\in\Omega_+$. By (N1)
$$w_+(z)F_t^+(z)=\frac1{2\pi i}\int_\Gamma\frac{wF_t^+d\zeta}{\zeta-z},\qquad0=\frac1{2\pi i}\int_\Gamma\frac{wF_t^-d\zeta}{\zeta-z}.$$
On $\{|w|\le t\}$ $|F_t^\pm-1|=|e^{-i\operatorname{Im}\Lambda_t^\pm}-1|\le|\operatorname{Im}\Lambda_t^\pm|$. So both integrals differ from $\frac1{2\pi i}\int_{\{|w|\le t\}}\frac{w\,d\zeta}{\zeta-z}$ by at most
$$\frac1{\operatorname{dist}(z,\Gamma)}\Big[\Big(\int_{\{|w|\le t\}}|w|^2\Big)^{1/2}\Big(\int_\Gamma|\operatorname{Im}\Lambda_t^\pm|^2\Big)^{1/2}+t\,\mathcal H^1\{|w|>t\}\Big]=o(t^{1/2})\,o(t^{-1/2})+o(1)\to0 .$$
As $F_t^+(z)\to1$, $w_+(z)=0$. In the same way $w_-=0$. $\square$

### 9.2 Proof of Theorem 4
$\Omega_+$ is on the left of $\Gamma$. By (F3) $b_\pm=b_{pv}\mp\pi i$ on $E$ and $b_+=b_-$ on $\Gamma\setminus E$; so
$$s_\pm=\mp i\,e^{b_{pv}/2}\ \text{ on }E,\qquad s_+=s_-\ne0\ \text{ on }\Gamma\setminus E.\tag{9.1}$$
*Let $C(\nu)=0$ a.e. on $E$,* $\nu=g\,dw|_E$, $u=C\nu$ and $G=u/s$. $G\in N^+(\Omega_\pm)$ by (N5), (N6). On $E$ $u_\pm=\mp\pi ig$, so $G_+=G_-=\pi g\,e^{-b_{pv}/2}$; off $E$ $u_+=u_-$, so $G_+=G_-$. This is (i), and $g=\frac1\pi e^{b_{pv}/2}G$ on $E$. $|sG|=|u_\pm|=\pi|g|$ on $E$ gives (ii). (iii): boundedness is (F2), (F3); for $\varepsilon>0$ write $g=g'+g''$, $g'$ bounded, $\|g''\|_{L^1}<\varepsilon$; $C(g'dw)_\pm\in L^2(\Gamma)$, so $\limsup_{t\to\infty}t\mathcal H^1\{|u_\pm|>t\}\le C\varepsilon$.
*Let $G$ satisfy (i)–(iii).* Let $u=sG$ in $\Omega_\pm$, $g=\frac1\pi e^{b_{pv}/2}G$ on $E$; by (9.1), (ii) $\pi|g|=|sG|$ is integrable on $E$. Let $\nu=g\,dw|_E$, $u_0=C\nu$, $w_\pm=(u-u_0)|_{\Omega_\pm}\in N^+(\Omega_\pm)$. On $E$ $u_+-u_-=-2ie^{b_{pv}/2}G=-2\pi ig=(u_0)_+-(u_0)_-$; off $E$ neither function has a jump. So the boundary values of $w_+$ and $w_-$ agree. By (iii) for $sG$ and for $u_0$ (first part of the argument for (iii), which did not use $C(\nu)=0$), Lemma 7 applies: $u=C\nu$. On $E$ $C(\nu)=\frac12(u_++u_-)=0$ by (9.1). So every $G$ occurs.
$\nu=g\,\tau|dw|$ is positive if and only if $\tau g\ge0$, that is $\tau e^{b_{pv}/2}G\ge0$ a.e. on $E$. $\square$

---

## 10. Tests (evidence only) and special cases

`code_blind_A/checks.py`, output `checks.out`:
1. Lemma 1 on 300 random pairs $(A,\psi)$: the largest ratio $\|\psi\|_4/\|H\psi\|_{L^4(A)}$ is $1.42<\sqrt6$.
2. Theorem 3(a), (c): for random three-interval solutions the density from (ii) and the density of the product formula agree up to $3\cdot10^{-15}$, and the integral is $m$ (up to the error of the quadrature).
3. Theorem 3(b): two intervals with $\lambda_1$ inside the gap: $H$ is constant on two intervals of $v$ and has one isolated higher value between them, as (T) allows.
4. Theorem 4: a curved graph, two arcs, complex $P$: $\frac1\pi e^{b_{pv}/2}G$ agrees with $\frac i\pi P/\rho_+$, and the principal value of the solution vanishes ($10^{-6}$).

*Special cases.* $m=0$ in (E1) gives $\nu=0$. $H\equiv-\infty$ in Theorem 3(b) is $\nu=m\delta_x$; it violates (T). $H=$ const is the arcsine law. $H=1_K$ with a compact set $K$ of positive measure without interior points is upper semicontinuous and satisfies (T) at every point; so there are solutions of this kind. The Cantor function $H$ is continuous with $H'=0$ almost everywhere; it satisfies (T) almost everywhere, but not at the points of the Cantor set where the derivative is $+\infty$; so "almost every $v$" cannot be replaced by "every $v$". For the semicircle law $\operatorname{Re}f_+\ne0$, $H$ is smooth with $H'\ne0$, and (T) fails, as it must. In Theorem 4 the condition (iii) for small $t$ is needed: for $\Gamma=\mathbb R$ and an interval $E$, $G=1$ satisfies (i), (ii) and (iii) for large $t$, but $sG\to1$ at infinity, so $sG$ is not a Cauchy transform.

## 11. Literature (searched 08:40–08:55 PT, after the proofs had been written)

- **Existence of non-trivial solutions, the problem.** Tolsa–Verdera (Ann. Acad. Sci. Fenn. Math. 31 (2006), 479–494) prove $\nu=0$ for $\nu=f\,d\mathrm{area}$, and for positive $\nu$ with finite curvature and $M_1\nu\in L^2(\nu)$. Melnikov–Poltoratski–Volberg (Publ. Mat. 52 (2008), arXiv:0704.0621) prove $\nu=0$ if $C_*\nu\in L^1(|\nu|)$, give examples on the line, and write that a full description of the solutions is open.
- **Theorem 1, Corollary 2.** I found no theorem of this kind for measures in the plane. For finitely many fixed arcs the form $P/\rho$ of the solutions is classical (Muskhelishvili; for Ahlfors regular arcs and $L^p$ data see arXiv:1307.5457, Theorem 2.2). On the line Poltoratski–Remling (Int. Math. Res. Not. 2011, arXiv:1005.2149, Theorem 1.1) approximate reflectionless Jacobi matrices by periodic ones with $|B\triangle P_n|\to0$, in the topology of weak convergence; this is close in spirit to Theorem 1(c) and Theorem 3(c), but the convergence in total variation and complex measures are not treated there.
- **Theorem 3(a).** The exponential representation is the standard one of Krein and Aronszajn–Donoghue for Herglotz functions; the condition (iii) as a criterion for the absence of a singular part is elementary. I did not find the statement in this form.
- **Theorem 3(b).** Injectivity of $\Phi$ and the description of $\Phi(\mathbb C_+)$ as a right-convex ("comb-like") domain are known (Melnikov–Poltoratski–Volberg, Section 5; Eremenko–Yuditskii, "Comb functions", arXiv:1109.1464). The first paper asks which comb-like domains correspond to solutions, answers this for rectifiable domains (almost every tangent is horizontal or vertical, Theorem 5.1), and says that there is no criterion for non-rectifiable ones. The criterion (T) answers this question for all finite positive measures; I found no earlier answer.
- **Theorem 4.** The passage to $G$ is the classical method for singular integral equations (Muskhelishvili, Widom). Lemma 7 is close to the theorems of Ul'yanov and Aleksandrov (Mat. Zametki 30 (1981), 59–72) that functions in $N^+$ with $|\{|w|>t\}|=o(1/t)$ are Cauchy $A$-integrals of their boundary values. I did not find Theorem 4 itself.
- For positive measures whose supports are finitely many arcs see also Martínez-Finkelshtein–Rakhmanov (Comm. Math. Phys. 302 (2011), arXiv:0902.0193), "critical measures".

**Verdict:** the main statements (Theorem 1, Corollary 2, the criterion (T), Theorem 4) appear to be new; the parts of Theorem 3 on the form of $\Phi(\mathbb C_+)$ and (E1) are known.

## 12. Disclosures

1. At about 07:07 PT, before this task was given, the end of the common log `PROGRESS.md` was displayed to me; it contained one paragraph on this problem (statements only; its main statement is the fact that the statements file allows to use).
2. Earlier on the same day `paper/cauchy-pv-zero-density/main.tex` was used as a model for the layout of another paper. Nothing of its content is used here.
3. Names of files of `targets/pv-cauchy-measures-2` appeared in a status listing at the start of my session. None of them was opened.
4. No file of this target folder was opened or listed except the two statements files; no git history was read. The web searches did not show any text of the older public copy of this repository.
