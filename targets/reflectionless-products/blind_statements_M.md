# Blind statements M (thirteenth pass) — reflectionless-products (N060)

Curated by Paata Ivanisvili

Level 1 blind reconstruction: prove each statement R1–R6 yourself. You may use the verified (unmarked) results of the FINAL paper
`paper/reflectionless-products/main.tex` (version 10) as black boxes, citing exact numbers/labels — in particular Section 15
(rearrangement class $\mathcal T$, the energy $\mathcal I$ of Lemma rearr, Lemma potential, Proposition minrefl, Lemma nomerge, Theorem ND),
Section 16 (Proposition 16.2 and the straddle function, Lemma 16.5 (PLG ⟹ (H1)), Lemmas 16.7 and 16.8, Theorem 16.12(a)), Section 17
(Corollary 17.17, the gap law for discrete equilibria), and Theorem A with Remark reduction. Results marked † or ‡ in the paper are not
black boxes: if you need one, prove it. Do not open `constructor_M.md`, `code_M/`, `audit_hostile_M.md`, `AUDIT.md`, `NOTE.md` or
`STATE.md`. Report for each statement: PROVED (with your proof), PROVED WITH CORRECTION (state the correction), NOT RECONSTRUCTED (what is
missing), or FALSE (counterexample).

## Notation

$0<\beta<1$, $k(t)=\operatorname{sign}(t)|t|^{-\beta}$, $\kappa_\beta=(1-\beta)^{1/\beta}$. $\Phi_1$, $\mathcal V$ as in Lemmas periodic and potential.
$\mathcal T$: nondecreasing $T:\mathbb R\to\mathbb R$ with $T(x+1)=T(x)+1$. For a $1$-periodic locally finite $\nu$, $\mathcal I_\nu(T)=\frac12\iint_{[0,1)^2}\mathcal V(T(x)-T(y))\,d\nu(x)\,d\nu(y)$
(the energy of Lemma rearr with reference measure $\nu_\star=\nu$). $X$, $X^\pm$ and $\mathcal W_\nu$: the straddle functions (open, resp. half-open
short arcs) and their mean, as in Proposition 16.2. PLG$(M)$: $\nu(\{\tau:0<|\tau-t|<r\})\le Mr$ for $t\in\operatorname{supp}\nu$, $0<r\le1$.
Throughout, $\nu\ne0$ is $1$-periodic, locally finite and $k$-reflectionless, and $M=\nu([0,1))$.

## R1 (straddle bounds everywhere)
$X(p)\le\mathcal W_\nu$, $X^+(p)\le\mathcal W_\nu$ and $X^-(p)\le\mathcal W_\nu$ for every $p\in\mathbb T$.

## R2 (reflectionless measures minimize their own energy)
(a) $\mathcal I_\nu(T)\ge\mathcal I_\nu(\mathrm{id})$ for every $T\in\mathcal T$.
(b) Consequently, a $1$-periodic locally finite measure $\nu\ne0$ is $k$-reflectionless if and only if $\mathrm{id}$ minimizes $\mathcal I_\nu$ over $\mathcal T$.

## R3 (the minimizers)
The minimizers of $\mathcal I_\nu$ over $\mathcal T$ are exactly the $T\in\mathcal T$ such that $T-\mathrm{id}$ is constant $\nu$-almost everywhere.

## R4 (discrete approximation, linear growth, bounded density)
(a) $\nu$ is the vague limit of discrete $1$-periodic $k$-reflectionless configurations with mass $\le M$ per period, which (for the $n$-th
one) contain the first $n$ atoms of $\nu$ (in a fixed enumeration of the atoms in $[0,1)$) with their exact weights.
(b) $\nu$ satisfies PLG$(2M/\kappa_\beta^2)$, hence (H1), and $\nu_{\rm na}\le(2M/\kappa_\beta^2)\,m_1$; in particular the non-atomic part of $\nu$ is
absolutely continuous with a bounded density.

## R5 (gap laws)
(a) For every atom $a$ of $\nu$: $\nu\bigl((a-g,a+g)\setminus\{a\}\bigr)=0$ with $g=\kappa_\beta^2\nu(\{a\})/M$.
(b) For all $t<t'$ in $\operatorname{supp}\nu$ with $t'-t<1$: $t'-t\ge\frac{\kappa_\beta^2}{M}\bigl(\nu(\{t\})+\nu(\{t'\})+2\nu((t,t'))\bigr)$.
(c) $|[0,1)\setminus\operatorname{supp}\nu|\ge\kappa_\beta^2\,\nu_{\rm at}([0,1))/M$, where $\nu_{\rm at}$ is the atomic part of $\nu$.

## R6 (consequences)
(a) If $\nu\ne0$ is $P$-periodic ($P>0$) and $k$-reflectionless with mean density $\bar D=\nu([0,P))/P$, then $\nu(\{0<|\tau-t|<r\})\le(2\bar D/\kappa_\beta^2)r$
for $t\in\operatorname{supp}\nu$, $0<r\le P$; $\nu$ satisfies (H1); $\nu_{\rm na}\le(2\bar D/\kappa_\beta^2)m_1$; and every atom $a$ has
$\nu((a-g_a,a+g_a)\setminus\{a\})=0$ with $g_a=\kappa_\beta^2\nu(\{a\})/\bar D$.
(b) Let $d\ge2$, $s\in(d-1,d)$, $\beta=s-d+1$, and let $\mu\ne0$ be reflectionless for the $s$-Riesz transform in $\mathbb R^d$ and invariant under the
translations by the vectors of a hyperplane $L$ and under one translation by a vector $v\notin L$. Then, after a rotation taking $L$ to
$\mathbb R^{d-1}\times\{0\}$, $\mu=\sum_a\nu(\{a\})\mathcal H^{d-1}|_{\mathbb R^{d-1}\times\{a\}}+\rho(x_d)\,dm_d$ with $0\le\rho\le2\bar D/\kappa_\beta^2$ ($\nu$ the
one-dimensional factor, $P$-periodic with $P$ the last coordinate of the rotated $v$, $\bar D$ its mean density), and each weighted
hyperplane $\mathbb R^{d-1}\times\{a\}$ is the only part of $\operatorname{supp}\mu$ in the slab $\{|x_d-a|<\kappa_\beta^2\nu(\{a\})/\bar D\}$.
(c) Hence for periodic $k$-reflectionless measures on the line: (H1-loc) holds, and the singular part of $\nu$ (with respect to $m_1$) is
purely atomic.
