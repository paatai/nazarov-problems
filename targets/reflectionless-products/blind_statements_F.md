# Blind statements F — reflectionless-products (N060), sixth pass

Level 1: hypotheses and conclusions only. Reconstruct proofs independently, without reading `constructor_F.md`, `code_F/` or any audit of
them. You MAY read `NOTE.md`, `AUDIT.md` (up to and including "Coordinator's verdict, fifth pass" and its correction), `constructor_D.md`,
`constructor_E.md` and their audit and blind reports, the final paper `paper/reflectionless-products/main.tex` (version 5), and the published
literature.

**Setting** (as in the paper). $\beta\in(0,1)$, $k(t)=\operatorname{sign}(t)|t|^{-\beta}$, $k(0)=0$. $\nu$ is a positive Radon measure on $\mathbb R$ with restricted growth
$\int(1+|t|)^{-1-\beta}d\nu<\infty$ and (H1): $\iint_{I\times I}|k(t-\tau)|\,d\nu(t)\,d\nu(\tau)<\infty$ for every bounded interval $I$. $W_\nu$ is the (renormalized) field of
eq:field; $\nu$ is $k$-reflectionless iff $W_\nu=c$ $\nu$-a.e. for a constant $c$ (Lemma lem:pointwise). You may use the verified results of the paper (in particular
Lemma lem:pointwise, the admissibility of atoms, the translation and reflection invariances, Theorem AC (= AC0), Theorem R, Corollaries W′, M′, Theorem V′,
Proposition M, Theorem T; Theorem X′ is one-pass).

**R1 (atoms are isolated).** If $\nu$ is $k$-reflectionless with (H1), then every atom $p$ of $\nu$ is an isolated point of $\operatorname{supp}\nu$: there is $\varepsilon>0$ with
$\nu\big((p-\varepsilon,p+\varepsilon)\setminus\{p\}\big)=0$. (No lower mass bound, no condition on the closure of the atoms, no absolute continuity.)

**R2 (consequences).** Under (H1), for $k$-reflectionless $\nu\ne0$:
(a) no atom lies in the interior of $\operatorname{supp}\nu$; for every open interval $J\subset\operatorname{supp}\nu$, $W_\nu$ is Lebesgue-a.e. constant on $J$ and $\nu|_J$ has a continuous
positive density (Lemma AC in full);
(b) (Problem prob:full under (H1)) if $\operatorname{supp}\nu=\mathbb R$, then $\nu=b\,m_1$ for some $b>0$;
(c) if $\operatorname{supp}\nu=[0,\infty)$, then $\nu=b\,t_+^{\beta/2}dt$;
(d) every bounded gap of $\operatorname{supp}\nu$ has an isolated endpoint (an atom).

**R3 (a quantitative form).** If $0$ is an atom of weight $w$ and the gap of $\operatorname{supp}\nu$ to its right has length $g\in(0,g_0]$, then
$w\le K\big(\int_{(g,1/2]}\min\{1,(g/\tau)^\beta\}\,d\nu(\tau)+C_1g^\beta\big)$ with $K$ depending only on $\beta$ and $C_1$ depending only on $c$ and on $\nu$ outside $[-\frac12,\frac12]$.

For each Ri report: proved (with your proof), false (with a counterexample), or not reconstructed; state any extra hypothesis you need.
Priority: R1, R2, R3. Numerics are allowed as evidence only (one or two threads, each run under 10 minutes).
