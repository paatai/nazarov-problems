# Blind statements E — reflectionless-products (N060), fifth pass

Level 1: hypotheses and conclusions only. Reconstruct proofs independently, without reading `constructor_E.md`, `code_E/` or any audit of
them. You MAY read `NOTE.md`, `AUDIT.md` (up to and including "Coordinator's verdict, fourth pass"), `constructor_D.md`, the final paper
`paper/reflectionless-products/main.tex` (version 4; its numbered results are verified), and the published literature.

**Setting** (as in the paper). $\beta\in(0,1)$, $\sigma=\beta/2$, $k(t)=\operatorname{sign}(t)|t|^{-\beta}$, $k(0)=0$. $\nu$ is a positive Radon measure on $\mathbb R$ with
restricted growth $\int(1+|t|)^{-1-\beta}d\nu<\infty$ and (H1): $\iint_{I\times I}|k(t-\tau)|\,d\nu(t)\,d\nu(\tau)<\infty$ for every bounded interval $I$. $W_\nu$ is the
(renormalized) field of eq:field; $\nu$ is $k$-reflectionless iff $W_\nu=c$ $\nu$-a.e. for a constant $c$ (Lemma lem:pointwise). $\nu$ is $\sigma$-harmonic on an open set $O$ iff
$W_\nu$ is Lebesgue-a.e. constant on each component of $O$ (Lemma lem:derivative(b)). $A$ denotes the set of atoms of $\nu$. You may use the verified results of the
paper (Lemmas lem:pointwise, lem:field, lem:derivative, lem:gap, lem:weyl, lem:edge; Proposition M; Theorems F, T, U, X; Corollary Y; Remark rem:V(b)).

**R1 (maximum principle on atom-free intervals).** Let $\nu$ be $k$-reflectionless with (H1), $c$ the $\nu$-a.e. value of $W_\nu$, and $I$ a bounded open interval with
$\nu(I)>0$ such that $\nu|_I$ has no atoms. Put $V(x)=\int_{x_0}^x(W_\nu-c)\,dt$ ($x_0\in I$). Then $V(y)=\max_{\bar I}V$ for $\nu$-a.e. $y\in I$.

**R2 (Lemma AC on atom-free intervals).** Let $\nu$ be $k$-reflectionless with (H1) and let $J\subset\operatorname{supp}\nu$ be an open interval containing no atom of $\nu$.
Then $W_\nu=c$ Lebesgue-a.e. on $J$, $\nu$ is $\sigma$-harmonic on $J$, and $\nu|_J=\rho\,dt$ with $\rho$ continuous and strictly positive on $J$.

**R3 (structure).** Let $\nu$ be $k$-reflectionless with (H1).
(a) On every component $O$ of $\mathbb R\setminus\bar A$, $\operatorname{supp}\nu\cap O$ is empty or a nondegenerate relatively closed subinterval $\Lambda$ of $O$, and $\nu|_O$ is
absolutely continuous with a density continuous and positive on the interior of $\Lambda$.
(b) The singular continuous part of $\nu$ is carried by $\bar A$ (so it vanishes if $\bar A$ is countable).
(c) Every atom in the interior of $\operatorname{supp}\nu$ is a two-sided accumulation point of atoms; hence if such an atom exists, $\bar A\cap\operatorname{int}\operatorname{supp}\nu$
has no isolated points and is uncountable.
(d) For an open interval $J\subset\operatorname{supp}\nu$: $W_\nu$ is Lebesgue-a.e. constant on $J$ if and only if $J$ contains no atom.

**R4 (consequences).** Under (H1), for $k$-reflectionless $\nu\ne0$:
(i) if $\nu$ has no atoms, then $\nu$ is $c\,m_1$, $c\,(t-p)_+^{\beta/2}dt$ or $c\,(p-t)_+^{\beta/2}dt$;
(ii) (Problem prob:full under (H1)) if $\operatorname{supp}\nu=\mathbb R$ and $\bar A$ is countable (e.g. finitely many atoms), then $\nu=c\,m_1$;
(iii) if $\operatorname{supp}\nu=[0,\infty)$ and $(0,\infty)$ contains no atom, then $\nu=b\,t_+^{\beta/2}dt$.

**R5 (a weaker hypothesis than absolute continuity).** If $J\subset\operatorname{supp}\nu$ is an open interval and at every $x\in J$ the measure $\nu$ with any atom at $x$
removed satisfies $\nu((x-s,x+s)\setminus\{x\})\ge s^a$ for some $a<\infty$ along a sequence $s\downarrow0$, then $W_\nu=c$ Lebesgue-a.e. on $J$.

For each Ri report: proved (with your proof), false (with a counterexample), or not reconstructed; state any extra hypothesis you need.
Priority: R1, R2, R3, R4, then R5. Numerics are allowed as evidence only (one or two threads, each run under 10 minutes).
