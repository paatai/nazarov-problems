# Blind statements E — chemotaxis-bound (N178), fifth pass

Level 1: hypotheses and conclusions only. Reconstruct proofs independently, without reading `constructor_E.md`, `code_E/` or any audit of
them. You MAY read `NOTE.md`, `AUDIT.md` (up to and including "Coordinator's verdict, fourth pass"), the verified write-ups `constructor_A.md`
to `constructor_D.md` and their audit and blind reports (`audit_hostile_D.md`, `blind_reconstruction_D.md`), the paper
`paper/chemotaxis-bound/main.tex`, and the published literature. Owner directive: any absolute constants suffice.

**Setting** (as in `blind_statements_D.md`). $X$ solves $dX=\nabla H(X)\,dt+\sqrt2\,dB$ in $\mathbb R^2$ with the radial potential (4.11) of the source,
parameter $\gamma$; $p_t(x,y)$ its transition density; $\|P_t\|_{1\to\infty}=\operatorname{ess\,sup}_{x,y}p_t(x,y)$; $N(\gamma,T)=\sup_{t\ge T}\|P_t\|_{1\to\infty}$. $R=|X|$,
$D_t(r_0,r)$ the density of $R_t$ w.r.t. $r\,dr$, $A_t=\int_0^tR_u^{-2}du$, $\vartheta(a)=\sum_{l\in\mathbb Z}e^{-l^2a}$, $\tau_a$ the hitting time of the level $a$ by $R$.
Verified results you may use as black boxes (check their exact hypotheses in the files): the first pass (Theorem A1, Proposition C, the drawup
lemma of `constructor_A.md`); the third pass (`constructor_C.md`: Theorem 5.1, Theorem 4.1, Corollary 4.2, Lemmas 4.3 and 4.5 with SOME absolute
constant in the density bound $\le C_A\gamma^{1/2}$ of $\tau_a$ on $[\frac12,\infty)$, Remark 2.3); the fourth pass (`constructor_D.md`: the skew product Lemma 2.1
for $t>0$, Theorem D1, Corollary D1′, Lemma 3.1, Proposition 4.3, Theorem D2: $\|P_t\|_{1\to\infty}\le C\gamma^{3/4}$ for $t\ge2$).

**R1 (main bound).** There is an absolute constant $C$ such that $\|P_t\|_{1\to\infty}\le C\gamma^{1/2}\log\gamma$ for all $\gamma\ge100$ and $t\ge2$.

**R2 (the exponent).** Consequently, with Theorem A1 at $T=2$, $\lim_{\gamma\to\infty}\log N(\gamma,2)/\log\gamma=\frac12$.

**R3 (an angular-weighted short-time bound from a circle).** For a level $a$ in the relevant range (say $1\le a$), every $h\ge0$ supported in a thin shell just
inside the circle $\{|z|=a\}$, every $\alpha>0$ and $0<V\le2$:
$\int_0^V\mathbb E_a\big[\vartheta(\alpha+A_v)\,h(R_v)\big]dv\le C\big(1+\log^+\frac V\alpha+\vartheta(\alpha)\,\varepsilon(\gamma,V)\big)\int h(\rho)\rho\,d\rho$, with an absolute $C$ and an error
$\varepsilon(\gamma,V)$ that is exponentially small in $\gamma$. (Unlike the false lemma (M2D) of the fourth pass, the angular weight $\alpha>0$ removes the diagonal
singularity.) State precisely the shell and the range of $a$ you use.

**R4 (upcrossings).** For $\gamma>8$, $c\ge1$, $0<r\le c$ and $V>0$: $\mathbb P_r(\tau_{2c}<V)\le C(1+V)\gamma^2e^{-3\gamma/32}$ (any exponentially small bound in $\gamma$
suffices for R1).

For each Ri report: proved (with your proof), false (with a counterexample), or not reconstructed; state any extra hypothesis you need.
Priority: R1, R4, R3, R2. Numerics are allowed as evidence only (one or two threads, each run under 10 minutes).
