# Blind statements P (sixteenth pass) — reflectionless-products (N060)

Curated by Paata Ivanisvili

Level 1 blind reconstruction: prove each statement R1–R5 yourself. You may use the verified (unmarked) results of the FINAL paper
`paper/reflectionless-products/main.tex` (version 13) as black boxes, citing exact labels — in particular Sections 19 and 20 (window
machinery, the continuum window equilibrium and its properties, Theorem 19.12, Lemma 20.1, Proposition 20.2 except its †-marked converse,
Lemma 20.3, Theorem 20.6, Theorem 20.8, Corollary 20.9), the half-line results and the field formulas. Results marked † or ‡ (e.g. Lemma 20.4,
Lemma 20.5, Proposition 20.10, Remark 20.11, the self-similar corollary of the paper if marked †) are NOT black boxes; prove what you need.
Do not open `constructor_P.md`, `code_P/`, `audit_hostile_P.md`, `AUDIT.md`, `NOTE.md` or `STATE.md`. Report for each statement: PROVED
(with your proof), PROVED WITH CORRECTION, NOT RECONSTRUCTED (what is missing), or FALSE (counterexample).

## Setting

$\nu$ is $k$-reflectionless on $\mathbb R$, not a single atom; $S=\operatorname{supp}\nu$, $A$ the atoms, $A'=\bar A\setminus A$, $E(I)$ the energy of $\nu$ on $I\times I$ off the
diagonal (kernel $|t-\tau|^{-\beta}$). **Edge setting:** $x=\inf S>-\infty$ with $x\in A'$; $b>x$ is an endpoint of finite upper density; $\Omega=(a,b]$
with $a<x$ far enough to the left (so $\nu$ vanishes near $a$ and $\Omega$ is a good window); $\mu_{\rm eq}$ is the continuum window equilibrium of
Section 19 (mass $m_\Omega=\nu(\Omega)$ on $[a,b]$), with support $[\alpha,\alpha']$, density $f_{\rm eq}$ and quantile function $Q_{\rm eq}$; $q^{\mathcal P}$ are the discrete
window minimizers of Section 19 and $R_q$ their quantile step functions.

## R1 (the window equilibrium leaves the far wall, and no stragglers)
In the edge setting, for $a$ far enough to the left: $\alpha>a$; and for partitions $\mathcal P_n$ of $(0,m_\Omega)$ with largest cell length $\to0$, the first
particle of $q^{\mathcal P_n}$ tends to $\alpha$, and $\sup_{0<v\le u}|R_{q^{\mathcal P_n}}(v)-Q_{\rm eq}(v)|\to0$ for every $u<m_\Omega$.

## R2 (the density of the window equilibrium at its soft edge)
In the edge setting: $\int(y-\alpha)^{-\beta}\,d\mu_{\rm eq}(y)<\infty$, and $f_{\rm eq}(t)=O\bigl((t-\alpha)^{\beta/2}\bigr)$ as $t\downarrow\alpha$; in particular $f_{\rm eq}$ is bounded on
$(\alpha,Q_{\rm eq}(u)]$ for every $u<m_\Omega$.

## R3 (a uniqueness lemma)
Let $\nu_0\ge0$ be a finite measure carried by a bounded open interval $(c,d)$ such that $G(t)=\int k(t-y)\,d\nu_0(y)$ is constant for Lebesgue-almost
every $t\in(c,d)$, and $\int(y-c)^{-\beta}d\nu_0(y)<\infty$, $\int(d-y)^{-\beta}d\nu_0(y)<\infty$. Then $\nu_0=0$.

## R4 ((H1) at a finite end of the support; hence everywhere)
In the edge setting, $E((x-r,x+r))<\infty$ for some $r>0$; the same holds at $x=\sup S<\infty$ with $x\in A'$. Consequently (with Corollary 20.9)
every $k$-reflectionless measure satisfies (H1).

## R5 (self-similar measures)
Let $\nu$ be $k$-reflectionless, not a multiple of $\delta_0$, with $\nu(\lambda B)=\lambda^\kappa\nu(B)$ for all Borel $B$ and some $\lambda>1$. Then $\nu$ satisfies (H1)
(prove this directly, without R4, if you can; otherwise derive it from R4).
