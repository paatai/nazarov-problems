# Blind statements F — chemotaxis-bound (N178), sixth pass

Level 1: hypotheses and conclusions only. Reconstruct proofs independently, without reading `constructor_F.md`, `code_F/` or any audit of
them. You MAY read `NOTE.md`, `AUDIT.md` (up to and including "Coordinator's verdict, fifth pass"), the verified write-ups `constructor_A.md`
to `constructor_E.md` and their audit and blind reports, the paper `paper/chemotaxis-bound/main.tex` (version 5, FINAL), and the published
literature. Owner directive: any absolute constants suffice (the threshold γ₀ may be huge).

**Setting** (as in `blind_statements_E.md`). $X$ solves $dX=\nabla H(X)\,dt+\sqrt2\,dB$ in $\mathbb R^2$ with the radial potential (4.11) of the source,
parameter $\gamma$; $p_t$ its transition density; $\|P_t\|_{1\to\infty}=\operatorname{ess\,sup}_{x,y}p_t(x,y)$; $N(\gamma,T)=\sup_{t\ge T}\|P_t\|_{1\to\infty}$. $R=|X|$, $D_t(r_0,r)$
the density of $R_t$ w.r.t. $r\,dr$, $\tau_a$ the hitting time of the level $a$ by $R$, $r_1=2^{-1/2}$, $\mathcal A_t=\int_0^tR_u^{-2}du$. Verified results of the
first to fifth passes may be used as black boxes, within their exact hypotheses (in particular Theorem A1, Proposition C, the drawup lemma of
`constructor_A.md`; Theorems 4.1, 5.1 and J (the arrival-density bound), Corollary 4.2, Lemma 4.5 of `constructor_C.md`, with the dependence
noted in the fifth-pass verdict; the fifth pass's Theorem E: $\|P_t\|_{1\to\infty}\le C\gamma^{1/2}\log\gamma$ for $\gamma\ge100$, $t\ge2$, and its lemmas).

**R1 (the factor $\log\gamma$ is needed).** There are absolute constants $c>0$ and $\gamma_0$ such that for all $\gamma\ge\gamma_0$ and $1\le T\le\gamma^{1/2}$ there is a bounded,
compactly supported probability density $\rho_0$ with $\|P_T\rho_0\|_\infty\ge c\,\gamma^{1/2}\,T^{-1}\log\gamma$. (In particular the factor $\log\gamma$ of the fifth-pass bound
cannot be removed.)

**R2 (the upper bound from time 1).** There is an absolute constant $C$ such that $\|P_t\|_{1\to\infty}\le C\gamma^{1/2}\log\gamma$ for all $\gamma\ge100$ and $t\ge1$.

**R3 (exact order on $[1,2]$).** Consequently, for $\gamma\ge\gamma_0$ and every $t\in[1,2]$: $c\,\gamma^{1/2}\log\gamma\le\|P_t\|_{1\to\infty}\le C\gamma^{1/2}\log\gamma$.

**R4 (the radial bound from time ¼).** For $\gamma\ge100$ and $t\ge\frac14$: $D_t(r_0,r)\le K\gamma^{1/4}$ for all $r_0,r>0$, with an absolute $K$.

**R5 (rim kernel from below).** For $\gamma$ large, $8/\gamma\le v\le c_1$ (an absolute $c_1>0$) and $r_1-c_2\sqrt v\le\rho\le r_1$ (an absolute $c_2>0$):
$D_v(r_1,\rho)\ge c_3\,v^{-1/2}$ with an absolute $c_3>0$.

**R6 (time to reach the plateau).** $\mathbb E_1\tau_{r_1}\le C\gamma^{-1}\log\gamma$ for $\gamma$ large, with an absolute $C$.

For each Ri report: proved (with your proof), false (with a counterexample), or not reconstructed; state any extra hypothesis you need.
Priority: R1, R2, R4, R5, R6, R3. Numerics are allowed as evidence only (one or two threads, each run under 10 minutes).
