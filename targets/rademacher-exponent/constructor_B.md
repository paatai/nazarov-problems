STATUS (2026-12-08, constructor B, second pass): COMPLETE — main claim kappa* <= 3 (Theorem B, log D <~ log^3 loglog) [proved, audit pending]; DL itself and (DI_3) exactly remain open.

# Constructor B (second pass) — rademacher-exponent (N080 / P090-Q2): Problem DL and $\kappa^*\le3$

Curated by Paata Ivanisvili

Tags: **[proved]** (full proof below), **[sketch]**, **[conjecture]**, **[numerical]** (evidence only), **[failed]**,
**[heuristic]**. Numbering of the paper `paper/rademacher-exponent/main.tex` ("the paper"): Lemma 4.2/4.3/4.4 = NNS Lemmas
2.1/2.2/2.3 (approximate spectrum, local approximation, spreading), Lemma 5.1 = parameters $B$, $n(x)=\lceil BL(x)\rceil$,
$L(x)=\log\frac{12}{x}$, Lemma 5.2 = small shifts, Lemma 5.3 = spreading step, Lemma 5.4 = many long sections, Proposition 5.5 =
recursion, Problem 7.4 = DL, Proposition 7.5 = DL $\Rightarrow\kappa^*\le3$, Heuristic 7.7 = Cantor obstruction. "NNS" =
Nazarov–Nishry–Sodin, arXiv:1301.0529 (TeX in `data/src/P090/`; Appendix C = `appendices_inp_file_v1_3.tex`, lines 591–801).

## 0. Summary

- **Theorem B [proved, audit pending].** There is an absolute constant $C$ such that for every $f\in L^2_{\tt RF}$, every random
  constant $b$ with $\|b\|_\infty<\frac1{20}\|f\|$ and every measurable $E\subset Q$ with $\mu(E)>0$,
  $$\int_Q|f|^2\,d\mu\le\exp\Bigl(C\log^3\frac2{\mu(E)}\cdot\log\Bigl(e+\log\frac2{\mu(E)}\Bigr)\Bigr)\int_E|f-b|^2\,d\mu .$$
  Hence $(\mathrm{DI}_\kappa)$ holds for every $\kappa>3$, i.e. **$\kappa^*\le3$** (the infimum; whether $(\mathrm{DI}_3)$ itself
  holds is left open by the $\log\log$ factor). Also DL holds up to a factor $\log\log$: $D(\nu)\le\exp(A\log^2\frac2\nu\log(e+\log\frac2\nu))\,D(\min\{2\nu,\frac9{10}\})$.
- **The new ingredient (Lemma B1) [proved].** A sharper count of the gain in the white-interval step of the NNS spreading lemma
  (NNS Lemma C.2): the losses caused by black intervals are $2\mu(E\cap B)+\frac{n}{\gamma M}\mu(E)$ instead of $\gamma+\frac nM$.
  They are proportional to $\mu(E)$, so the white threshold $\gamma$ and the scale ratio $M$ may be taken polynomial in $n$
  instead of polynomial in $\mu(E)$, **unless** a $\frac1{16n}$-fraction of $E$ sits in sparse grid intervals. In that case a
  step with a very low white threshold ($\gamma'=\mu^2$) **at least doubles** the measure.
- **Mechanism.** Each spreading step is now either *cheap* (cost $e^{O(n\log n)}$, gain $\frac{\mu}{4n}$, as in NNS) or
  *sparse* (cost $e^{O(n\log\frac1\mu)}$, gain $\ge\mu$). With $n\asymp\log\frac1\mu$ (dimension lemma) the cheap steps cost
  $e^{O(\log^2\log\log)}$ per doubling and the sparse steps $e^{O(\log^2)}$ per doubling: total $\log^3\log\log$. The budget
  $4=1+1+1+1$ of the paper becomes $3^+=1+1+0^++1$: the per-step factor $\log\frac1\mu$ is replaced by $\log n$.
- **Side results.** Theorem B4 [proved]: if the progression condition holds at scale $\tau$, one white-interval step on the trivial
  grid gives the inequality with $\exp(C\log\frac2\mu\log\frac2{\mu\tau})$, with no recursion. Corollary B4' [proved]: sets whose
  sections are unions of arcs of length $\ge\ell$ satisfy the inequality with $\exp(C\log\frac2\mu\log\frac2{\mu\ell})$, which is exponent
  $2$ for $\ell\ge\mu^{O(1)}$. Remark B6 [proved]: $E=(\text{atom of finitely many signs})\times G$ with arbitrary $G$, including the
  Cantor sets of Heuristic 7.7, has exponent 2. Heuristic 7.7 revisited [heuristic]: the Cantor-type sets block single-scale steps
  **below 3**, not below 4. The missing lemma for $\kappa^*<3$ (Conjecture B7): steps gaining $\mu\log^{-1+\delta}\frac2\mu$, beyond the
  union bound, i.e. genuinely multi-scale spreading.
- Sanity check of Lemma B1 on 1600 random and near-extremal discrete sets: no violation [numerical]
  (`code_B/check_lemmaB1.py`, output `code_B/check_lemmaB1_out.txt`).
- **Audit targets.** The whole improvement rests on Lemma B1 (§2, elementary) and on using NNS Lemma C.1 with a white threshold and a
  scale ratio chosen independently of $\Delta$ (§1; its proof imposes no relation between them). The rest is bookkeeping (§§3–4).

## 1. Setup (as in the paper, §§2, 4, 5)

$D(\nu)$ = supremum of $\|f\|^2/\int_E|f-b|^2$ over admissible triples $(E,f,b)$ with $\mu(E)\ge\nu$ (paper Def. 2.3);
$D$ is non-increasing, $D\le2$ on $[\frac9{10},1]$ (Lemma 2.4), and $D(\nu)<\infty$ for every $\nu>0$ (paper Theorem 1.1, or NNS
Theorem 2.1). $\Delta_s(E)=\mu((E+s)\setminus E)$. $n=n(x)=\lceil BL(x)\rceil$ with $L(x)=\log\frac{12}x$; Lemma 5.1:
(N1) $n\ge d(\frac x2)$, (N2) $n\ge5$, (N3) $n\ge160(1+\log\frac{2n}x)$ for $x<\frac9{10}$, (N4) $BL\le n\le2BL$,
$n(\cdot)$ non-increasing; $\psi(x)=x(1+\frac1{4n(x)})$ is increasing. Condition $(\mathrm C_E)$: $\max_t\Delta_t(E)\ge\frac{x}{2n(x)}$.

**Grids, white and black intervals.** For $N\in\mathbb N$ let $\mathcal J_N=\{J_i=[\frac iN,\frac{i+1}N):0\le i<N\}$ (indices mod $N$),
$\ell_N=\frac1N$. For a measurable $E\subset Q$, $\omega\in\Omega$, $J\in\mathcal J_N$ put $\rho_\omega(J)=m(E_\omega\cap J)/\ell_N$. For
$\gamma\in(0,1]$, $J$ is *$\omega$-white* if $\rho_\omega(J)\ge\gamma$ and *$\omega$-black* otherwise; $W_\gamma=\bigcup_J\{\omega:\rho_\omega(J)\ge\gamma\}\times J$,
$B_\gamma=Q\setminus W_\gamma$ (both measurable, as in NNS App. C, because $\omega\mapsto m(E_\omega\cap J)$ is measurable).

**Cited result (NNS Lemma C.1; `appendices_inp_file_v1_3.tex` l. 619–691).** *There is an absolute constant $C_W\ge1$ with the
following property. Let $g\in\mathrm{Exp}_{\tt loc}(n,\tau,\eps,L^2(\Omega))$, $\tau<1$, let $M>1$ with $N:=\frac1{M\tau}\in\mathbb N$, let
$\gamma\in(0,1)$, let $E\subset Q$ be measurable, $b\in L^2(\Omega)$, and let $W_\gamma$ be defined with the grid $\mathcal J_N$. Then*
$$\int_{W_\gamma}|g-b|^2\,d\mu\le\Bigl(\frac{C_W}{\gamma}\Bigr)^{2n+1}\Bigl[\int_{W_\gamma\cap E}|g-b|^2\,d\mu+M^{2n+1}\int_{W_\gamma}\Phi^2\,d\mu\Bigr],$$
*where $\Phi\ge0$ is the error function of Lemma 4.3 (for this $M$), $\|\Phi\|\le(C_2n)^{2n}\eps$.* Its proof (local approximation
$|g-p^J|\le M^n\Phi$ on $J$, Nazarov's $L^2$ Turán lemma for $p^J-b$, of order $\le n+1$, on each white $J$, and
$|p^J-b|\le|g-b|+M^n\Phi$) uses no relation between $\gamma$, $M$, $n$, $\mu(E)$; NNS assume $\gamma\in(0,1)$, and all our
thresholds ($n^{-3}$, $x^2$, $\frac\mu2$) are $<1$. $N=1$ (one interval $J=\mathbb T$, $M=\frac1\tau$) is allowed (NNS print
$M^{2n+1}$; the proof gives $M^{2n}$, paper Remark 4.5(c); we use the printed, weaker form). **The set $W_\gamma$ depends only on
$E$, $\gamma$ and $N$**, not on $g$, $b$, $\eps$. NNS Lemma C.2 (the gain $\mu(W\cap E^c)\ge\Delta_{n\tau}(E)-(\gamma+\frac nM)$)
is **not** used; it is replaced by Lemma B1.

## 2. Lemma B1: a sharper count of the gain

**Lemma B1 [proved].** Let $E\subset Q$ be measurable, $N\in\mathbb N$, $\ell=\ell_N=\frac1N$, $0\le s\le\ell$ and
$\gamma,\beta\in(0,1]$. Then
$$\Delta_s(E)\le\mu(W_\gamma\setminus E)+\mu(E\cap B_\gamma)+\mu(E\cap B_\beta)+\frac{s}{\beta\ell}\,\mu(E).$$
In particular ($\beta=\gamma$): $\mu(W_\gamma\setminus E)\ge\Delta_s(E)-2\mu(E\cap B_\gamma)-\frac{s}{\gamma\ell}\mu(E)$. If $N=1$ the last term
can be dropped.

*Proof.* Fix $\omega$ and write $G=E_\omega$, $W=(W_\gamma)_\omega$, $B=(B_\gamma)_\omega$. Then
$$m((G+s)\setminus G)=m((G+s)\cap G^c\cap W)+m((G+s)\cap G^c\cap B)\le m(W\setminus G)+\sum_{J\ \omega\text{-black}}m((G+s)\cap J).$$
Let $J=J_i=[a,a+\ell)$ be black. Then $m((G+s)\cap J)=m(G\cap(J-s))=m(G\cap[a-s,a+\ell-s))\le m(G\cap[a-s,a))+m(G\cap J)$ because
$0\le s\le\ell$. Since $[a-s,a)\subset J_{i-1}$ (indices mod $N$), $m(G\cap[a-s,a))\le\min\{s,\,m(G\cap J_{i-1})\}$. Summing over black $J$:
$$\sum_{J\text{ black}}m((G+s)\cap J)\le m(G\cap B)+\sum_{i=0}^{N-1}\min\{s,\,m(G\cap J_i)\},$$
since $i\mapsto i-1$ is injective. In the last sum, the indices with $m(G\cap J_i)\ge\beta\ell$ number at most $m(G)/(\beta\ell)$ and
contribute at most $s\,m(G)/(\beta\ell)$; the others contribute at most $\sum_{i:\,m(G\cap J_i)<\beta\ell}m(G\cap J_i)=m(G\cap(B_\beta)_\omega)$.
Hence $m((G+s)\setminus G)\le m(W\setminus G)+m(G\cap B)+m(G\cap(B_\beta)_\omega)+\frac{s}{\beta\ell}m(G)$; integrate over $\omega$.
If $N=1$, $J=\mathbb T$ and $m((G+s)\cap\mathbb T)=m(G)=m(G\cap B)$ when $\mathbb T$ is black, so the sum over black $J$ is at most
$m(G\cap B)$. $\square$

*Comparison.* NNS bound the black contribution by $(\frac{n\tau}{M\tau}+\gamma)\,m(B_\omega)\le\frac nM+\gamma$ (Lemma C.2), which
forces $\gamma\le\frac\Delta8$ and $M\ge\frac{8n}\Delta$ with $\Delta=\Delta_{n\tau}(E)$ ($=\frac{\mu}{2n}$ in Lemma 5.3); this is the source of the
per-step factor $\exp(O(n\log\frac n\mu))$. In Lemma B1 both error terms carry the factor $\mu(E)$ (or are the mass of $E$ in
sparse intervals), so $\gamma$ and $M$ can be chosen depending on $n$ only.

*Numerical sanity check [numerical].* `code_B/check_lemmaB1.py` evaluates both sides exactly on a discretization of $\mathbb T$
($2^{14}$ cells) for 1600 random sets (unions of random arcs, random dust, Cantor-type intersections of periodic sets, mixtures),
random grids, shifts and thresholds: no violation, $\max\Delta/\mathrm{RHS}=0.667$. For $E$ = every other grid interval (full
intervals followed by empty ones) the only nonzero term on the right is the leak term $\frac{s}{\beta\ell}\mu(E)$ and the ratio is
$0.5$ for every tested $N$ and $s$; so the leak term cannot be dropped (and the constant in it is sharp up to the factor 2).

## 3. Lemma B2: every spreading step is cheap or sparse

**Choice of the threshold scale.** Let $x_*\in(0,\frac1{100}]$ be an absolute constant such that for $0<x\le x_*$:
$64B\,x\log\frac{12}x\le1$ and $L(x)\ge2e$. (It exists: $x\mapsto x\log\frac{12}x$ is increasing on $(0,1]$, its derivative being
$\log\frac{12}x-1>0$, and tends to $0$.) Then, by (N4), for $0<x\le x_*$:
$$32\,n(x)\,x\le64B\,L(x)\,x\le1,\qquad\log L(x)\ge\log(2e)>1. \tag{3.1}$$
For $n\in\mathbb N$ and $x\in(0,1]$ put $\gamma_n=n^{-3}$, $M_n=8n^5$ and
$$K_C(x)=1+(C_Wn^3)^{2n+1}\Bigl[1+(16n^5)^{2n+1}(C_2n)^{4n}\frac{4(n+1)}x\Bigr],\quad K_S(x)=1+\Bigl(\frac{C_W}{x^2}\Bigr)^{2n+1}\Bigl[1+(16n^5)^{2n+1}(C_2n)^{4n}\frac{4(n+1)}x\Bigr],$$
with $n=n(x)$. Both are non-increasing in $x$ (all factors are $\ge1$ and increase with $n$ and with $\frac1x$, and $n(\cdot)$ is
non-increasing).

**Lemma B2 [proved].** Let $(E,f,b)$ be admissible with $x=\mu(E)\le x_*$, let $n=n(x)$, and suppose that $E$ satisfies
$(\mathrm C_E)$. Then
$$\|f\|^2\le\max\Bigl\{K_C(x)\,D\bigl(\psi(x)\bigr),\ K_S(x)\,D(2x)\Bigr\}\int_E|f-b|^2\,d\mu .$$
(Note $\psi(x)\le\frac54x<\frac9{10}$ and $2x<\frac9{10}$.) Moreover $\log K_C(x)\le C_5L(x)\log L(x)$ and $\log K_S(x)\le C_5L(x)^2$
for $0<x\le x_*$, with an absolute constant $C_5$.

*Proof.* **Common part (as in Lemma 5.3).** Let $s_0$ be the least $s\in(0,\frac12]$ with $\Delta_s(E)=\frac x{2n}$ and $\tau=\frac{s_0}n\le\frac1{2n}$.
For $t\in(0,\tau]$, $\mu(\bigcap_{k=0}^n(E-kt))\ge x-\sum_{k=1}^n\Delta_{kt}(E)\ge\frac x2$, so by (N1) and Lemma 5.2 (with $\varrho=\frac x2$)
$f\in\mathrm{Exp}_{\tt loc}(n,\tau,\eps,L^2(\Omega))$ for every $\eps>\eps_0$, $\eps_0^2=\frac{4(n+1)}x\int_E|f-b|^2\,d\mu$. Choose the grid:
if $M_n\tau\le1$, let $N=\lfloor\frac1{M_n\tau}\rfloor\ge1$ and $M=\frac1{N\tau}$, so that $M_n\le M<2M_n$ (because
$N\le\frac1{M_n\tau}<N+1\le2N$); if $M_n\tau>1$, let $N=1$ and $M=\frac1\tau$, so that $2n\le M<M_n$. In both cases
$1<M\le16n^5$, $N=\frac1{M\tau}\in\mathbb N$, $\ell:=\ell_N=M\tau\ge n\tau=s_0$, and either $N=1$ or $M\ge M_n$. Let
$\beta_E:=\mu(E\cap B_{\gamma_n})$ (grid $\mathcal J_N$): the mass of $E$ in grid intervals where its density is $<n^{-3}$.

For any $\gamma\in(0,1)$ put $\widetilde E=E\cup W_\gamma$ (measurable, independent of $\eps$). By NNS Lemma C.1 with $g=f$ and
$\int_{W_\gamma\cap E}\le\int_E$,
$$\int_{\widetilde E}|f-b|^2\le\int_E|f-b|^2+\Bigl(\frac{C_W}\gamma\Bigr)^{2n+1}\Bigl[\int_E|f-b|^2+(16n^5)^{2n+1}(C_2n)^{4n}\eps^2\Bigr]$$
for every $\eps>\eps_0$; letting $\eps\downarrow\eps_0$,
$$\int_{\widetilde E}|f-b|^2\,d\mu\le\Bigl(1+\Bigl(\frac{C_W}\gamma\Bigr)^{2n+1}\Bigl[1+(16n^5)^{2n+1}(C_2n)^{4n}\frac{4(n+1)}x\Bigr]\Bigr)\int_E|f-b|^2\,d\mu. \tag{3.2}$$
(If $\int_E|f-b|^2=0$ the same limit gives $\int_{\widetilde E}|f-b|^2=0$.) The triple $(\widetilde E,f,b)$ is admissible, so
$\|f\|^2\le D(\mu(\widetilde E))\int_{\widetilde E}|f-b|^2$.

**Case (C): $\beta_E\le\frac{x}{16n}$.** Take $\gamma=\gamma_n=n^{-3}$; (3.2) gives the factor $K_C(x)$. By Lemma B1 with
$s=s_0=n\tau\le\ell$ and $\beta=\gamma=n^{-3}$:
$$\mu(\widetilde E\setminus E)=\mu(W_\gamma\setminus E)\ge\Delta_{s_0}(E)-2\beta_E-\frac{s_0}{\gamma\ell}x\ \ge\ \frac x{2n}-\frac x{8n}-\frac x{8n}=\frac x{4n},$$
because $\Delta_{s_0}(E)=\frac x{2n}$, $2\beta_E\le\frac x{8n}$, and $\frac{s_0}{\gamma\ell}=\frac{n^4}{M}\le\frac{n^4}{8n^5}=\frac1{8n}$ if $N\ge2$
(then $M\ge M_n$), while for $N=1$ the last term is absent. So $\mu(\widetilde E)\ge\psi(x)$ and $\|f\|^2\le K_C(x)D(\psi(x))\int_E|f-b|^2$.

**Case (S): $\beta_E>\frac x{16n}$.** Take $\gamma=x^2$; (3.2) gives the factor $K_S(x)$. Fix $\omega$ and write
$\rho(J)=\rho_\omega(J)$. Every grid interval with $x^2\le\rho(J)<n^{-3}$ is white for the threshold $x^2$ and satisfies
$m(J\setminus E_\omega)=(1-\rho(J))\ell\ge\frac{1-n^{-3}}{n^{-3}}\rho(J)\ell=(n^3-1)\,m(E_\omega\cap J)$. Hence
$$m\bigl((W_{x^2})_\omega\setminus E_\omega\bigr)\ge(n^3-1)\Bigl[m\bigl(E_\omega\cap(B_{n^{-3}})_\omega\bigr)-m\bigl(E_\omega\cap(B_{x^2})_\omega\bigr)\Bigr].$$
Since $m(E_\omega\cap(B_{x^2})_\omega)=\sum_{J:\rho(J)<x^2}\rho(J)\ell<x^2$, integration over $\omega$ gives
$\mu(\widetilde E\setminus E)\ge(n^3-1)(\beta_E-x^2)>(n^3-1)(\frac x{16n}-x^2)\ge(n^3-1)\frac x{32n}\ge x$, using $x\le\frac1{32n}$ from
(3.1) and $n\ge6$. So $\mu(\widetilde E)\ge2x$ and $\|f\|^2\le K_S(x)D(2x)\int_E|f-b|^2$.

**Bounds for $K_C,K_S$.** Let $L=L(x)$, $0<x\le x_*$, so $L\ge2e$, $\log L\ge1$, $n\le2BL$ and $\log n\le\log(2B)+\log L$. For
$X,Y\ge1$, $\log(1+X(1+Y))\le\log4+\log X+\log Y$. With $X=(C_Wn^3)^{2n+1}$ and $Y=(16n^5)^{2n+1}(C_2n)^{4n}\frac{4(n+1)}x$:
$\log X\le5BL(\log C_W+3\log(2B)+3\log L)$, $\log Y\le5BL(\log16+5\log(2B)+5\log L)+8BL(\log C_2+\log(2B)+\log L)+\log(12BL)+L$.
Each term is at most a constant times $L\log L$ (as $L\ge1$, $\log L\ge1$), whence $\log K_C(x)\le C_5L\log L$. For $K_S$, replace $X$
by $(C_W/x^2)^{2n+1}$, $\log X\le5BL(\log C_W+2L)$; so $\log K_S(x)\le C_5L^2$ (using $L\log L\le L^2$). $\square$

*Remark (why case (S) is cheap per unit of gain).* Case (S) costs $\exp(O(n\log\frac1x))$, the same as one step of the paper's
Lemma 5.3, but it at least **doubles** the measure, while Lemma 5.3 gains only the factor $1+\frac1{4n}$. Case (C) gains the same
$\frac x{4n}$ as Lemma 5.3 at the much smaller cost $\exp(O(n\log n))$. (In case (S) we used $n\ge BL(x)\ge6$, from (N4).)

## 4. The recursion and Theorem B

**Proposition B3 [proved].** Let $\Lambda_*=\log D(x_*)$ (an absolute constant, finite by paper Theorem 1.1). For $0<x\le x_*$,
$$D(x)\le\max\Bigl\{e^{\Lambda_*},\ \frac3x,\ K_C(x)\,D(\psi(x)),\ K_S(x)\,D(2x)\Bigr\}.$$

*Proof.* Let $(E,f,b)$ be admissible with $y=\mu(E)\ge x$. If $y>x_*$, the ratio $\|f\|^2/\int_E|f-b|^2$ is at most $D(x_*)$.
If $y\le x_*$ ($<\frac9{10}$), then either $E$ fails $(\mathrm C_E)$ and the ratio is $\le\frac3y\le\frac3x$ by Lemma 5.4, or Lemma B2
applies at $y$: the ratio is at most $\max\{K_C(y)D(\psi(y)),K_S(y)D(2y)\}\le\max\{K_C(x)D(\psi(x)),K_S(x)D(2x)\}$, because $K_C,K_S$
are non-increasing, $\psi$ is increasing and $D$ is non-increasing. Take the supremum over admissible triples. $\square$

**Theorem B [proved, audit pending].** Let $C_6=\max\{1,\frac{BC_5}{0.29}\}$ and $F(x)=\Lambda_*+C_6\,L(x)^3\log L(x)$ for
$x\in(0,1]$. Then $\log D(x)\le F(x)$ for every $x\in(0,1]$. Consequently there is an absolute constant $C$ such that
$$\log D(\nu)\le C\log^3\frac2\nu\cdot\log\Bigl(e+\log\frac2\nu\Bigr)\qquad(0<\nu\le1),$$
which is the inequality stated in §0 (with random constants), and $(\mathrm{DI}_\kappa)$ holds for every $\kappa>3$: $\kappa^*\le3$.

*Proof.* Put $\phi(u)=u^3\log u$, increasing for $u\ge1$ with $\phi'(u)=3u^2\log u+u^2\ge3u^2\log u$; $F$ is non-increasing in $x$
and $F\ge\Lambda_*\ge0$ (note $L(x)\ge\log12>1$, and $\Lambda_*\ge0$ since $D\ge1$). For $x>x_*$: $\log D(x)\le\log D(x_*)=\Lambda_*\le F(x)$.

Suppose $S=\{x\in(0,x_*]:\log D(x)>F(x)\}\ne\emptyset$ and let $x^\#=\sup S\in(0,x_*]$. Choose $x\in S$ with $x\ge\frac{x^\#}2$ and
$x>x^\#/(1+\frac1{4n(x^\#/2)})$ (possible by the definition of the supremum). Since $n(x)\le n(x^\#/2)$, we get
$\psi(x)\ge x(1+\frac1{4n(x^\#/2)})>x^\#$ and $2x>x^\#$; hence $\log D(\psi(x))\le F(\psi(x))$ and $\log D(2x)\le F(2x)$ (a point
$y>x^\#$ is either $>x_*$ or in $(0,x_*]\setminus S$). By Proposition B3,
$$\log D(x)\le\max\bigl\{\Lambda_*,\ \log\tfrac3x,\ \log K_C(x)+F(\psi(x)),\ \log K_S(x)+F(2x)\bigr\}.$$
We show that each of the four terms is $\le F(x)$, a contradiction with $x\in S$. Write $L=L(x)\ge2e$.
1. $\Lambda_*\le F(x)$: clear.
2. $\log\frac3x\le L\le L^3\log L\le F(x)$, as $C_6\ge1$, $L\ge1$, $\log L\ge1$.
3. $L(x)-L(\psi(x))=\log(1+\frac1{4n})\ge\frac1{4n}-\frac1{32n^2}\ge\frac1{5n}\ge\frac1{10BL}$ (by (N4)), and on
   $[L(\psi(x)),L]$ every $u$ satisfies $u\ge L-\frac1{4n}\ge L-0.01$, so $u^2\ge0.99L^2$ and $\log u\ge\log L-0.002\ge0.99\log L$
   (as $\log L\ge1$); thus $\phi'(u)\ge2.9L^2\log L$. By the mean value theorem,
   $F(x)-F(\psi(x))\ge C_6\cdot2.9L^2\log L\cdot\frac1{10BL}\ge\frac{0.29C_6}{B}L\log L\ge C_5L\log L\ge\log K_C(x)$.
4. $L(x)-L(2x)=\log2$, and on $[L-\log2,L]$: $u\ge L-0.7\ge0.87L$ (as $L\ge2e>5.4$) and $\log u\ge\log L-0.14\ge0.86\log L$; thus
   $\phi'(u)\ge3(0.87)^2(0.86)L^2\log L\ge1.9L^2\log L$ and $F(x)-F(2x)\ge C_6\log2\cdot1.9L^2\log L\ge1.3C_6L^2\ge C_5L^2\ge\log K_S(x)$.

Hence $S=\emptyset$. For the displayed consequence: if $\nu>x_*$, $\log D(\nu)\le\Lambda_*$ and $\log^3\frac2\nu\log(e+\log\frac2\nu)\ge(\log2)^3$.
If $\nu\le x_*\le\frac1{100}$, then $L(\nu)=\log6+\log\frac2\nu\le\frac{\log12}{\log2}\log\frac2\nu\le3.6\log\frac2\nu$ and
$\log L(\nu)\le\log3.6+\log\log\frac2\nu\le3\log(e+\log\frac2\nu)$. So $\log D(\nu)\le\Lambda_*+3\cdot3.6^3C_6\log^3\frac2\nu\log(e+\log\frac2\nu)$,
and the constant $\Lambda_*$ is absorbed. Finally, for $\kappa>3$ we have $\log^3y\cdot\log(e+\log y)\le C'_\kappa\log^\kappa y$ for $y\ge2$,
which gives $(\mathrm{DI}_\kappa)$ (take $b=0$). $\square$

**Corollary B3' (DL up to $\log\log$) [proved].** There is an absolute $A$ with
$D(\nu)\le\exp\bigl(A\log^2\frac2\nu\log(e+\log\frac2\nu)\bigr)\,D(\min\{2\nu,\frac9{10}\})$ for $\nu\in(0,\frac9{10})$.
*Proof.* For $\nu>x_*$ it follows from $D(\nu)\le e^{\Lambda_*}$ and $D\ge1$. For $\nu\le x_*$, unroll Proposition B3 starting at
$x_0=\nu$: along every branch, each step goes from $x$ to $\psi(x)$ (factor $K_C(x)\le K_C(\nu)$) or to $2x$ (factor
$K_S(x)\le K_S(\nu)$), or terminates with $e^{\Lambda_*}$ or $\frac3x\le\frac3\nu$. A branch reaches $[2\nu,4\nu)$ (or $(x_*,1]$) after at
most $\lceil\log2/\log(1+\frac1{4n(\nu)})\rceil\le4n(\nu)+1$ steps of the first kind and at most one of the second kind before
passing $2\nu$. Since $D$ is non-increasing, $D(y)\le D(2\nu)$ for $y\ge2\nu$, and so
$\log D(\nu)\le\max\{\Lambda_*,\log\frac3\nu\}+(4n(\nu)+1)\log K_C(\nu)+\log K_S(\nu)+\log D(\min\{2\nu,\frac9{10}\})$, where we used
$D\ge1$ to combine the terminal cases. By (N4) and Lemma B2 the prefactor is $O(L^2\log L)$ with $L=L(\nu)$. $\square$

*Remark (relation to Problem 7.4).* Proposition 7.5(a) of the paper turns Problem 7.4 (DL with $\log^2$) into $\kappa^*\le3$ with
$\log D\le C\log^3$; Corollary B3' is DL with $\log^2\cdot\log\log$, and Theorem B is the corresponding $\log^3\log\log$. Problem 7.4
itself (without the $\log\log$) remains open; see §7 for where the $\log\log$ comes from.

## 5. Corollaries of Theorem B

**Corollary B5 [proved].** There are absolute constants $C,c>0$ such that for $f\in\mathcal R\mathcal F$, a random constant $b$ with
$\|b\|_\infty<\frac1{20}\|f\|$, and every measurable $E\subset Q$ with $\mu(E)>0$:
(a) $\int_Q|f|^2\,d\mu\le\exp\bigl(C\log^3\frac2{\mu(E)}\log(e+\log\frac2{\mu(E)})\bigr)\int_E|f-b|^2\,d\mu$; $(\mathrm{DI}_\kappa)$ for every $\kappa>3$.
(b) $\mu\{|f-b|<e^{-\lambda}\|f\|\}\le2\exp\bigl(-c(\lambda/\log(e+\lambda))^{1/3}\bigr)$ for $\lambda\ge0$.

*Proof.* (a) is Theorem B ($(E,f,b)$ is admissible if $f\ne0$). (b) As in the paper's proof of Corollary 1.2(b): let
$F=\{|f-b|<e^{-\lambda}\|f\|\}$, $\nu=\mu(F)>0$ and $\Lambda=\log\frac2\nu\ge\log2$; (a) applied to $E=F$ gives
$2\lambda\le C\Lambda^3\log(e+\Lambda)$. Put $c=\min\{\log2,C^{-1/3}\}$ and $u=(\lambda/\log(e+\lambda))^{1/3}$. If $\lambda<1$, then
$u<1$ and $2e^{-cu}\ge2e^{-\log2}=1\ge\nu$. If $\lambda\ge1$ and $\Lambda<cu$, then $\Lambda<u\le\lambda$, so
$C\Lambda^3\log(e+\Lambda)<Cc^3u^3\log(e+\lambda)\le\lambda<2\lambda$, a contradiction. Hence $\Lambda\ge cu$, i.e. $\nu\le2e^{-cu}$. $\square$

**Corollary B5(c) [proved].** There is an absolute $C'$ such that for $\|f\|=1$, $\|b\|_\infty<\frac1{20}$ and $p\ge1$:
$\int_Q|\log|f-b||^p\,d\mu\le(C'p)^{3p}\log^p(e+p)$. (Paper Corollary 1.2(c): $(C'p)^{4p}$.)

*Proof.* Let $h=\log\frac1{|f-b|}$ on $\{|f-b|<1\}$, $h=0$ elsewhere; by (b), $\mu\{h>\lambda\}\le2e^{-c(\lambda/\log(e+\lambda))^{1/3}}$.
The function $\lambda\mapsto\log(e+\lambda)/\sqrt\lambda$ is decreasing on $(0,\infty)$ (with $y=e+\lambda$, the sign of its derivative is that
of $2(y-e)-y\log y$, and $y\log y-2y+2e$ equals $e$ at $y=e$ and is increasing for $y\ge e$). Let $A\ge1$ be an absolute constant
fixed below, $\lambda_p=(Ap)^3\log(e+p)$ and $R=(\lambda_p/\log(e+\lambda_p))^{1/3}$. For $\lambda\ge\lambda_p$ the monotonicity gives
$(\lambda/\log(e+\lambda))^{1/3}\ge R(\lambda/\lambda_p)^{1/6}$. Hence, substituting $\lambda=\lambda_pv^6$,
$$\int_Qh^p\,d\mu\le\lambda_p^p+2\lambda_p^p\int_1^\infty6p\,v^{6p-1}e^{-cRv}\,dv\le\lambda_p^p\bigl(1+2\cdot6p\,\Gamma(6p)(cR)^{-6p}\bigr)\le\lambda_p^p\Bigl(1+2\Bigl(\frac{12p}{cR}\Bigr)^{6p}\Bigr),$$
using $\Gamma(y)\le2(2y)^{y-1}$ (paper, proof of Corollary 1.2(c)). Since $\log(e+\lambda_p)\le\log(e+A^3)+4\log(e+p)\le(4+\log(e+A^3))\log(e+p)$,
we have $R\ge Ap/(4+\log(e+A^3))^{1/3}$, and $\frac{12p}{cR}\le\frac{12(4+\log(e+A^3))^{1/3}}{cA}\le1$ for a suitable absolute $A$. So
$\int_Qh^p\le3(Ap)^{3p}\log^p(e+p)$. The part on $\{|f-b|\ge1\}$ is at most $p^p$, exactly as in the paper. $\square$

**Corollary B3' (weak DL)** was proved in §4: $D(\nu)\le\exp(A\log^2\frac2\nu\log(e+\log\frac2\nu))D(\min\{2\nu,\frac9{10}\})$.

## 6. Theorem B4: one step suffices at a polynomial progression scale (exponent 2 for coarse sets)

**Theorem B4 [proved].** Let $(E,f,b)$ be admissible with $0<\mu=\mu(E)<1$, let $\sigma\ge1$, $n=n_\sigma(\mu)=\lceil\sigma BL(\mu)\rceil$
and $\tau\in(0,1)$, and suppose that $\mu(\bigcap_{k=0}^n(E-kt))\ge\frac12\mu^\sigma$ for all $t\in(0,\tau]$. Then
$$\|f\|^2\le\exp\Bigl(C_7\,\sigma L\Bigl(L+\log\sigma+\log\frac1\tau\Bigr)\Bigr)\int_E|f-b|^2\,d\mu,\qquad L=L(\mu)=\log\frac{12}\mu,$$
with an absolute constant $C_7$. In particular, if $\tau\ge\mu^{A}$ and $\sigma\le A$, then $\|f\|^2\le\exp(C_A\log^2\frac2\mu)\int_E|f-b|^2$.

*Proof.* By paper Lemma 7.1(i), $f\in\mathrm{Exp}_{\tt loc}(n,\tau,\eps,L^2(\Omega))$ for every $\eps>\eps_1$,
$\eps_1^2=\frac{4(n+1)}{\mu^\sigma}\int_E|f-b|^2$. Apply NNS Lemma C.1 with $N=1$ (one interval $J=\mathbb T$), $M=\frac1\tau>1$ and
$\gamma=\frac\mu2$. Then $W:=W_\gamma=\Omega_W\times\mathbb T$ with $\Omega_W=\{\omega:m(E_\omega)\ge\frac\mu2\}$, and
$$\int_W|f-b|^2\le\Bigl(\frac{2C_W}\mu\Bigr)^{2n+1}\Bigl[\int_E|f-b|^2+\tau^{-(2n+1)}(C_2n)^{4n}\eps^2\Bigr].$$
Since $\mu=\int_\Omega m(E_\omega)\,dP\le\frac\mu2+P(\Omega_W)$, we have $P(\Omega_W)\ge\frac\mu2$. For every $\omega$,
$\|f(\omega,\cdot)\|_{L^2(\mathbb T)}=\|f\|$ (as $|\xi_k|=1$), so $\int_{\mathbb T}|f(\omega,\theta)-b(\omega)|^2dm(\theta)\ge(\|f\|-|b(\omega)|)^2\ge(\frac{19}{20})^2\|f\|^2$.
Hence $\int_W|f-b|^2\ge\frac\mu2(\frac{19}{20})^2\|f\|^2$. Letting $\eps\downarrow\eps_1$,
$$\|f\|^2\le\frac2\mu\Bigl(\frac{20}{19}\Bigr)^2\Bigl(\frac{2C_W}\mu\Bigr)^{2n+1}\Bigl[1+\tau^{-(2n+1)}(C_2n)^{4n}\frac{4(n+1)}{\mu^\sigma}\Bigr]\int_E|f-b|^2\,d\mu .$$
With $2n+1\le5\sigma BL$, $\log n\le\log(2B)+\log\sigma+\log L$ and $\log L\le L$, the logarithm of the constant is at most
$C_7\sigma L(L+\log\sigma+\log\frac1\tau)$. $\square$

*Comments.* (i) Unlike paper Lemma 7.1(ii) and Lemma 5.3, Theorem B4 needs no spreading and no recursion: the white part for the
trivial grid already carries a proportion $\ge\frac\mu2(\frac{19}{20})^2$ of $\|f\|^2$, because every full section carries
$(\frac{19}{20})^2\|f\|^2$. The price is $M^{2n+1}=\tau^{-(2n+1)}$, affordable exactly when $\tau$ is polynomial in $\mu$.
(ii) The constant does not depend on $\Delta$ or on $(\mathrm C_E)$.

**Corollary B4' [proved] (coarse sets).** Let $\ell\in(0,1)$ and let $E\subset Q$ be measurable with $0<\mu(E)<1$ such that for a.e.
$\omega$ every connected component of $E_\omega$ is an arc of length $\ge\ell$ (finitely many components; no separation or
comparability of lengths is assumed). Then for admissible $(E,f,b)$,
$$\|f\|^2\le\exp\Bigl(C_8\log\frac2\mu\cdot\log\frac2{\mu\ell}\Bigr)\int_E|f-b|^2\,d\mu .$$
In particular sets whose sections are unions of arcs of length $\ge\mu^A$ satisfy the inequality with exponent $2$
(optimal by the NNS example, whose sets $X_N\times[-e^{-CN},e^{-CN}]$ are of this form with $\ell\approx\mu^{C}$).

*Proof.* Let $n=n(\mu)$ ($\sigma=1$) and $\tau=\frac\ell{2n}<1$. For $t\le\tau$ and a component $I=[a,a+\ell']$ of $E_\omega$, every
$\theta\in[a,a+\ell'-nt]$ has $\theta+kt\in I$ for $0\le k\le n$, and $\ell'-nt\ge\frac{\ell'}2$; summing over components,
$m(\bigcap_k(E_\omega-kt))\ge\frac12m(E_\omega)$, so $\mu(\bigcap_k(E-kt))\ge\frac\mu2$. Theorem B4 with $\sigma=1$ gives the constant
$\exp(C_7L(L+\log\frac{2n}\ell))$, and $\log(2n)\le\log(4B)+\log L\le C+L$, $L\le3.6\log\frac2\mu$. $\square$

This generalizes paper Lemma 7.3 (separated arcs of comparable lengths, one step with gain $\frac18$) to a full exponent-2 bound
for arbitrary unions of arcs of length $\ge\mu^A$, with no iteration. Combined with the Cantor discussion below it locates the
difficulty of $(\mathrm{DI}_2)$ precisely in sets whose progression scale $\tau(E)$ is super-polynomially small in $\mu(E)$.

**Remark (a reduction for Problem 7.4) [proved].** For admissible $(E,f,b)$ with $x=\mu(E)$ small and $(\mathrm C_E)$, let $s_0$ be
as in Lemma 5.3 and $\tau=s_0/n$. By Theorem B4 with $\sigma=1$ (the progression condition with $\varrho=\frac x2$ holds at scale
$\tau$, as in the proof of Lemma B2), $\log(\|f\|^2/\int_E|f-b|^2)\le C_7L(L+\log\frac n{s_0})$. So sets with
$s_0(E)\ge\exp(-L(x)^2)$ already satisfy $(\mathrm{DI}_3)$ exactly, and sets with $s_0(E)\ge x^A$ satisfy $(\mathrm{DI}_2)$; any counterexample to
$(\mathrm{DI}_3)$ (or to $\log D\lesssim\log^3$) must involve sets whose relevant shift scale is $\le e^{-c\log^2(1/\mu)}$.

## 7. Limits: the $\log\log$, Cantor-type sets, and what $\kappa^*<3$ would need

**7.1 Where the $\log\log$ comes from.** [proved, as an upper-bound accounting] In Theorem B every doubling of the measure costs at
most one sparse step, $e^{O(nL)}=e^{O(L^2)}$, and at most $4n+1$ cheap steps of cost $e^{O(n\log n)}$ each, i.e. $e^{O(L^2\log L)}$;
summing over the $O(L)$ doublings gives $L^3\log L$. The factor $\log n$ in the cheap step has three sources: the Turán factor
$(C_Wn^3)^{2n+1}$ (white threshold $\gamma=n^{-3}$), the scale factor $M^{2n+1}$ with $M\ge8n^5$ (forced by the leak term
$\frac{n}{\gamma M}\mu(E)$ of Lemma B1), and $(C_2n)^{4n}$ from NNS Lemma 2.2 (built on the loss $(C_1n)^{4n}$ of Lemma 2.1). Taking
$\gamma\asymp1$ would make the Turán factor $e^{O(n)}$, but $M\gtrsim n^2/\gamma$ and $(C_2n)^{4n}$ remain. [heuristic] **Within the NNS
local-approximation framework every step costs at least $e^{cn\log n}$** (we did not try to sharpen NNS Lemmas 2.1–2.2): the extrapolation
factor $M^{2n}$ from scale $\tau$ to scale $M\tau$ is intrinsic to the local approximation, and for a fixed grid the leak term of
Lemma B1 (sharp, §8) forces $M\ge8n^2/\gamma$. Hence $(\mathrm{DI}_3)$ exactly (and Problem 7.4 exactly) would follow from either
(a) a step of cost $e^{O(n)}$ and gain $\gtrsim\frac\mu n$, which needs both a way around the leak term (e.g. a grid adapted to $E$)
and an $e^{O(n)}$ substitute for NNS Lemmas 2.1–2.2, or (b) cheap steps of cost $e^{O(n\log n)}$ gaining $\gtrsim\frac{\log n}{n}\mu(E)$.
[Both implications follow from the argument of §4; neither hypothesis is known.]

**7.2 Cantor-type sets, revisited [heuristic].** Take the family of paper Heuristic 7.7: $E=\Omega_1\times G$,
$G=\bigcap_{j\le J}\{\{q_j\theta\}\ge\eta\}$, $q_j\mid q_{j+1}$ with huge ratios, $\frac{K\log n}n\le\eta\le\frac12$. As explained there
(Example 7.2 together with the three-gap theorem: for typical $t$ the points $\{kq_Jt\}$, $k\le n$, have gaps $O(\frac{\log n}n)<\eta$),
the progression condition, even relaxed as in Lemma 7.1, forces $n\tau\lesssim q_J^{-1}$. In the scheme of §§3–4 the grid length is
$M\tau\le16n^5\tau\ll q_{J-1}^{-1}$, so a step fills at most the holes of level $J$: gain factor $\le(1-\eta)^{-1}$ up to edge effects.
The step is *cheap* (grid intervals lie in the solid part, density $\approx1-\eta$, or inside a lower-level hole, density 0), so the
cost is $e^{O(n\log n)}$ and not the $e^{2n\log\frac1{\eta\mu}}$ of Heuristic 7.7 (that bound came from $M\gtrsim\frac1{\eta\mu}$, which
Lemma B1 removes). With $m(G)=\sqrt\mu$ one needs about $\frac{L}{2\eta}$ steps, so the scheme costs
$\exp\bigl(\Theta(\frac{nL\log n}\eta)\bigr)=\exp(\Theta(n^2L/K))=\exp(\Theta(\log^3\frac1\mu))$ for $\eta=\frac{K\log n}n$.

Conclusions [heuristic]: (i) the paper's statement "single-scale spreading cannot beat exponent 4" is superseded; (ii) one level
down, the same family shows that **single-scale steps with per-step cost $\ge e^{cn}$ cannot give an exponent below 3** (they give at
least $\log^3/\log\log$ on it). So $\kappa^*<3$ through spreading needs steps that fill holes at many levels at once.

**Remark B6 [proved]: the Cantor family is not extremal for the inequality.** Let $X$ be an atom of $\sigma(\xi_j:j\in S)$ (all $\xi_j$,
$j\in S$, fixed), $|S|=s$, and let $G\subset\mathbb T$ be any measurable set, $E=X\times G$, $\mu=2^{-s}m(G)$. For $f\in L^2_{\tt RF}$ write
$f=p_S+r$ with $p_S=\sum_{j\in S}\xi_ja_je(j\theta)$, which is a deterministic exponential polynomial with $s$ frequencies on $X$. The
$\xi_j$, $j\notin S$, are independent of $X$, so $\int_E|f|^2\,d\mu=2^{-s}\bigl[\int_G|p_S|^2\,dm+m(G)\|r\|^2\bigr]$. Nazarov's $L^2$ Turán
lemma (paper Theorem 2.6, on $[0,1)$ with $e=G$, $A\ge2$) gives $\int_G|p_S|^2\ge(\frac{m(G)}{A})^{2s}\|p_S\|^2$, hence
$\|f\|^2\le2^s(\frac{A}{m(G)})^{2s}\int_E|f|^2\le\exp(C\log^2\frac2\mu)\int_E|f|^2$, as $s\le\log_2\frac1\mu$ and $m(G)\ge\mu$. So the
Cantor sets of Heuristic 7.7 with $\Omega_1$ an atom (as in the NNS extremal example $X_N\times[-e^{-CN},e^{-CN}]$) satisfy the
inequality with exponent $2$. They are hard for the **method**, not for the inequality.

**7.3 The general budget and the missing lemma for $\kappa^*<3$ [heuristic + conjecture].** By paper Proposition 7.5(c) and the proof
of Proposition 7.5(a), a doubling inequality $D(\nu)\le e^{O(\log^{2-\delta}(2/\nu))}D(2\nu)$ would give $\kappa^*\le3-\delta$. In
any spreading scheme a doubling costs about $\frac1g\times(\text{cost per step})$, where $g$ is the relative gain per step. The cost per
step is at least $e^{cn}$ for Turán-type arguments of order $n$, and $n\gtrsim L$ is forced because the dimension lemma is sharp
(paper Proposition 3.3: $\dim W_E\ge\log_2\frac1{\mu(E)}-1$ for suitable $E$). So one needs $g\ge L^{-1+\delta}$, while the union bound
of Lemma 5.3 gives $g\asymp\frac1n\asymp\frac1L$, and Example 7.2 shows that $\Delta_s(E)$ alone cannot give more. **Conjecture B7
(multi-scale spreading lemma):** there are $\delta>0$ and $C$ such that for every admissible $(E,f,b)$ with $\mu=\mu(E)\le\frac12$ and
$\|f\|^2>\frac C\mu\int_E|f-b|^2$, and every $\eps>0$, there is $\widetilde E\supset E$ with
$\mu(\widetilde E)\ge\mu(1+\log^{-1+\delta}\frac2\mu)$ and $\int_{\widetilde E}|f-b|^2\le e^{C\log(2/\mu)\log\log(e/\mu)}\int_E|f-b|^2+\eps$.
By the argument of §4 it would give $\log D(\nu)\lesssim\log^{3-\delta}\frac2\nu\log\log\frac e\nu$, hence $\kappa^*\le3-\delta$. We have no
proof; Remark B6 suggests that the right object is the joint structure of $E$ in $\omega$ and $\theta$, which the white-interval
step ignores.

**7.4 Other routes, checked [failed / not promising].** (a) *Dimension bound.* Sharp up to the constant (paper Proposition 3.3),
so $n\asymp L$ cannot be lowered; an improvement of the Hanson–Wright step changes only $B$. (b) *Relaxed progression condition*
(Lemma 7.1). It lets the progressions occupy only a $\mu^{\sigma-1}$ fraction of $E$, but on the Cantor family the progressions are
empty for typical steps (Example 7.2), so it does not enlarge $\tau$ there. (c) *Direct use of Theorem B4 at every scale.* It needs
a polynomial progression scale and fails exactly on sets with fine structure (Remark after Corollary B4'). (d) *Turán with small
exceptional sets* (Nazarov: cost $e^{O(n\eta)}$ on intervals of density $1-\eta$) makes the Turán factor negligible on dense white
intervals, but the approximation losses of §7.1 remain.

## 8. Numerics

- **Lemma B1 [numerical, consistent with the proof].** `code_B/check_lemmaB1.py` (output `code_B/check_lemmaB1_out.txt`) checks
  $\Delta_s(E)\le\mu(W_\gamma\setminus E)+\mu(E\cap B_\gamma)+\mu(E\cap B_\beta)+\frac{s}{\beta\ell}\mu(E)$ exactly on $\mathbb Z/2^{14}$
  (one section; the inequality is integrated over $\omega$ anyway) for 1600 random sets of four kinds (random intervals, dust,
  Cantor-type, mixtures), random $N$, $s\le\ell$, $\gamma,\beta$: no violation, maximal ratio $0.667$. Near-extremal alternating
  configurations give ratio $0.5$ (only the leak term is nonzero), so the leak term is necessary.
- **Not done.** We did not compute bottom eigenvectors of $T_E$ for Cantor-type sets (paper Problem 8.2). Remark B6 shows that for
  $E=(\text{atom})\times G$ the problem reduces to a deterministic Turán problem with exponent 2, so the natural numerical families
  are not informative about $\kappa^*$; sets with genuinely joint $(\omega,\theta)$ structure need $2^{K}$-dimensional $\omega$-spaces
  for $K$ frequencies, beyond a small scratch computation.

## 9. Openness re-check (2026-12-08)

Web searches on 2026-12-08 (queries: Rademacher Fourier series distributional inequality exponent; log-integrability of Rademacher
Fourier series 2026; small ball $\exp(-c\lambda^{1/3})$ Rademacher; spreading lemma / small shifts improvements) found **no work newer
than 2026-12-06** on the exponent. The literature bound is still NNS's $\log^6$ (arXiv:1301.0529; Algebra i Analiz 25 (2013)), with the
lower bound 2. Recent but unrelated items found: Letwin–Sawhney, arXiv:2604.19294 (April 2026; lower envelope of Littlewood polynomials on
$[-1,1]$, Gaussian small-ball constant $\frac2{3\pi^2}\log^3$, a different problem); arXiv:2608.17197 (August 2026; natural boundaries for
lacunary series, uses the Nazarov–Turán lemma); arXiv:2509.02729 (convergent points of random power series). Caveat: search indexing
may lag by a few days. Status: $\kappa^*$ is open; $2\le\kappa^*\le4$ by the verified first pass, and $\kappa^*\le3$ by Theorem B here
**if Theorem B survives audit**.

## 10. Claims ledger

| # | Claim | Status |
|---|---|---|
| B1 | Lemma B1: $\Delta_s(E)\le\mu(W_\gamma\setminus E)+\mu(E\cap B_\gamma)+\mu(E\cap B_\beta)+\frac s{\beta\ell}\mu(E)$ for $s\le\ell$ (no leak term if $N=1$) | [proved]; [numerical] check, 1600 sets |
| B2 | Lemma B2: each step is cheap ($K_C=e^{O(L\log L)}$, measure $\ge\psi(x)$) or sparse ($K_S=e^{O(L^2)}$, measure $\ge2x$) | [proved] |
| B3 | Proposition B3: $D(x)\le\max\{e^{\Lambda_*},\frac3x,K_C(x)D(\psi(x)),K_S(x)D(2x)\}$ for $x\le x_*$ | [proved] |
| B | Theorem B: $\log D(\nu)\le C\log^3\frac2\nu\log(e+\log\frac2\nu)$; $(\mathrm{DI}_\kappa)$ for all $\kappa>3$; $\kappa^*\le3$ | [proved, audit pending] |
| B3' | Weak DL: $D(\nu)\le\exp(A\log^2\frac2\nu\log(e+\log\frac2\nu))D(\min\{2\nu,\frac9{10}\})$ | [proved] |
| B5 | Small ball $\le2\exp(-c(\lambda/\log(e+\lambda))^{1/3})$; log-moments $\le(C'p)^{3p}\log^p(e+p)$ | [proved] (given Theorem B) |
| B4 | Theorem B4: progression condition at scale $\tau$ gives $\exp(C\sigma L(L+\log\sigma+\log\frac1\tau))$ with no recursion | [proved] |
| B4' | Unions of arcs of length $\ge\ell$: $\exp(C\log\frac2\mu\log\frac2{\mu\ell})$; exponent 2 if $\ell\ge\mu^{A}$ | [proved] |
| R | Counterexamples to $\log D\lesssim\log^3$ need shift scale $s_0(E)<e^{-\log^2(1/\mu)}$ | [proved] |
| B6 | $E=(\text{atom})\times G$, any $G$ (incl. Cantor): exponent 2 | [proved] |
| H1 | Paper Heuristic 7.7 ("single scale cannot beat 4") superseded; the same family blocks single-scale steps below 3 | [heuristic] |
| H2 | Within the NNS approximation framework each step costs $\ge e^{cn\log n}$; removing the $\log\log$ needs $e^{O(n)}$ steps (beating the leak term and NNS Lemmas 2.1–2.2) or gains $\gtrsim\frac{\log n}n\mu$ | [heuristic] (the conditional implications: [sketch]) |
| B7 | Multi-scale spreading lemma (gain $\mu\log^{-1+\delta}\frac2\mu$ at cost $e^{O(L\log L)}$) $\Rightarrow\kappa^*\le3-\delta$ | [conjecture] (implication [sketch]) |
| DL | Problem 7.4 exactly ($\log^2$, no $\log\log$) and $(\mathrm{DI}_3)$ exactly | open |
| O1 | Improving the dimension bound / Hanson–Wright step | [failed]: the bound is sharp (paper Proposition 3.3) |
| O2 | Relaxed progression condition (Lemma 7.1) to enlarge $\tau$ on Cantor sets | [failed] (Example 7.2) |
