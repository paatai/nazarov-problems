# Blind statements F2 — reflectionless-products (N060), sixth pass, clean confirmation of R1

Level 1: hypotheses and conclusion only. This is a clean re-run of statement R1 of `blind_statements_F.md`. The reconstructor works from an
isolated packet: the audit record cut before the sixth pass (`AUDIT_upto_pass5.md`), `NOTE.md` as of the fifth pass, the final paper of
version 5 (`paper_v5_main.tex`), `ROLES.md`, and the published literature. No other project file may be opened or searched.

**Setting** (as in the paper). $\beta\in(0,1)$, $k(t)=\operatorname{sign}(t)|t|^{-\beta}$, $k(0)=0$. $\nu$ is a positive Radon measure on $\mathbb R$ with restricted growth
$\int(1+|t|)^{-1-\beta}d\nu<\infty$ and (H1): $\iint_{I\times I}|k(t-\tau)|\,d\nu(t)\,d\nu(\tau)<\infty$ for every bounded interval $I$. $W_\nu$ is the (renormalized) field of
eq:field; $\nu$ is $k$-reflectionless iff $W_\nu=c$ $\nu$-a.e. for a constant $c$ (Lemma lem:pointwise). You may use the verified results of the paper (in particular
Lemma lem:pointwise, the admissibility of atoms, the translation and reflection invariances, Theorem AC (= AC0), Theorem MP, Theorem R, Corollaries W′, M′, Theorem V′,
Proposition M, Theorem T); Theorem X′ and anything marked (†) are one-pass and may not be used.

**R1 (atoms are isolated).** If $\nu$ is $k$-reflectionless with (H1), then every atom $p$ of $\nu$ is an isolated point of $\operatorname{supp}\nu$: there is $\varepsilon>0$ with
$\nu\big((p-\varepsilon,p+\varepsilon)\setminus\{p\}\big)=0$. (No lower mass bound, no condition on the closure of the atoms, no absolute continuity.)

Report: proved (with your complete proof), false (with a counterexample), or not reconstructed; state any extra hypothesis you need.
Numerics are allowed as evidence only (one thread, each run under 10 minutes).
