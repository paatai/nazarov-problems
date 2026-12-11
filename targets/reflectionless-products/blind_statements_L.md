# Blind statements L (twelfth pass) — reflectionless-products (N060)

Curated by Paata Ivanisvili

Level 1 blind reconstruction: prove each statement R1–R6 yourself. You may use the verified results of the paper
`paper/reflectionless-products/main.tex` (version 9, FINAL) as black boxes, with exact numbers/labels, including Section 15
(Lemma periodic, Lemma potential, Corollary periodic, Lemma nomerge and its proof, Theorem ND and its proof) and the unmarked
results of Section 16 (Proposition 16.2, Lemmas 16.5–16.10, Theorem 16.12). Do not open `constructor_L.md`, `code_L/`,
`audit_hostile_L.md`, `AUDIT.md`, `NOTE.md` or `STATE.md`. Report for each statement: PROVED (with your proof), PROVED WITH
CORRECTION (state the correction), NOT RECONSTRUCTED (what is missing), or FALSE (counterexample).

## Notation

$0<\beta<1$; $\Phi_1$ is the 1-periodic kernel of Lemma periodic (odd, $\Phi_1=0$ on $\frac12\mathbb Z$, real-analytic and strictly
decreasing on $(0,1)$, $\Phi_1>0$ on $(0,\frac12)$); $\psi=-\Phi_1'>0$ on $(0,1)$; $\kappa_\beta=(1-\beta)^{1/\beta}$.
$\Omega_n=\{q\in\mathbb R^n:q_0<q_1<\dots<q_{n-1}<q_0+1\}$; indices mod $n$ with $q_{r+n}=q_r+1$; weights $c\in(0,\infty)^n$ with
$c_{r+n}=c_r$. Field $E_q(x)=\sum_{\sigma=0}^{n-1}c_\sigma\Phi_1(x-q_\sigma)$. **Equilibrium** for $c$: $q\in\Omega_n$ with $E_q(q_r)=0$
for every $r$ (by Corollary periodic these are exactly the $k$-reflectionless 1-periodic discrete measures
$\nu_q=\sum_rc_r\sum_j\delta_{q_r+j}$; the common value of $E_q$ at the particles is automatically $0$). Gaps $\gamma_r=q_{r+1}-q_r$.
"Merging" particles $r,r+1$ (or a block of consecutive particles) means replacing them by one particle whose weight is the sum.

## R1 (one-sided Riemann inequality)
For $0<W\le1$, $0\le t\le1-W$ and $0<\kappa\le\kappa_\beta$: $\ \Phi_1(t+\kappa W)\ge\frac1W\int_t^{t+W}\Phi_1(z)\,dz$.

## R2 (uniqueness and the merging lemma)
(a) For every $n\ge1$ and $c\in(0,\infty)^n$ an equilibrium exists, and two equilibria for the same $c$ differ by a constant.
(b) Let $q^{**}$ be an equilibrium for $c^{**}$ ($n$ particles) and $B=\{b,\dots,b+p-1\}$, $2\le p<n$, consecutive particles of equal
weight $m$ at $y_i=q^{**}_{b+i-1}$, with $y_{i+1}-y_i\ge\ell>0$ for $1\le i<p$. Let $q^*$ be an equilibrium for the weights with $B$
merged into one atom $a$ of weight $pm$. If $q^{**}_{b+p}-y_p\ge\ell$, then $q^*_{a+1}-q^*_a\ge\kappa_\beta p\ell$; if $y_1-q^{**}_{b-1}\ge\ell$,
then $q^*_a-q^*_{a-1}\ge\kappa_\beta p\ell$.

## R3 (monotone harmonic measure)
(a) $\psi$ is strictly log-convex on $(0,1)$.
(b) For $n\ge3$, $q\in\Omega_n$ (not necessarily an equilibrium), $c\in(0,\infty)^n$ and an index $r$, let $\eta$ be the function on
$\mathbb Z/n\mathbb Z$ with $\eta_r=0$, $\eta_{r+1}=1$ and $\sum_{\tau\ne\sigma}c_\tau\psi(q_\sigma-q_\tau)(\eta_\sigma-\eta_\tau)=0$ for every
$\sigma\notin\{r,r+1\}$ (here $\psi$ is extended 1-periodically and evenly, i.e. $\psi(q_\sigma-q_\tau)$ means $\psi$ at the representative in
$(0,1)$). Then $\eta$ exists, is unique, and $1=\eta_{r+1}>\eta_{r+2}>\dots>\eta_{r+n-1}>\eta_{r+n}=0$.

## R4 (merging never shrinks the other gaps)
Let $q^{**}$ be an equilibrium for $c$ ($n\ge3$) and $q^*$ the equilibrium for the weights with particles $r,r+1$ merged. Then every
gap between two consecutive particles $\sigma,\sigma+1\notin\{r,r+1\}$ is at least as large in $q^*$ as in $q^{**}$. Consequently, merging
any block of consecutive particles does not decrease any gap between two consecutive particles outside the block.

## R5 (the gap theorem)
(a) Let $N\ge2$, $m=1/N$, $c\in(m\mathbb Z_{\ge1})^n$ with $\sum c=1$ ("units" = particles of weight $m$, "atoms" = weight $\ge2m$), and
$q$ the equilibrium. Then every unit–unit gap is $\ge m$; every gap between an atom of weight $W$ and a neighbouring unit is
$\ge\kappa_\beta W$; every gap between neighbouring atoms of weights $W,W'$ is $\ge2\kappa_\beta^2\max(W,W')$.
(b) For every $n\ge1$ and every $c\in(0,\infty)^n$, the equilibrium satisfies $q_{r+1}-q_r\ge\kappa_\beta^2(c_r+c_{r+1})/\sum_sc_s$ for all $r$.

## R6 (consequence for (NS))
Let $\nu_\star$ be 1-periodic, locally finite, satisfying (★) (every interval of positive $\nu_\star$-mass contains an atom), with
$(\nu_\star)_{\rm na}\ne0$ and $M_\star=\nu_\star([0,1))$, discretized as in Theorem 16.12(a). Then the measure $\nu=T_\#\nu_\star$ for the limit
minimizer $T$ is $k$-reflectionless, satisfies $\nu(\{\tau:0<|\tau-t|<r\})\le(2M_\star/\kappa_\beta^2)\,r$ for $t\in\operatorname{supp}\nu$, $0<r\le1$,
satisfies (H1), and has $\nu(A''\cap[0,1))=(\nu_\star)_{\rm na}([0,1))>0$. In particular statement (NS) of the paper (stated under (H1))
is false.
