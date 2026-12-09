# Blind statements C — ad-regular-zbar-kernel (N053), third pass

Level 1: hypotheses and conclusions only. Reconstruct complete proofs independently, without reading `constructor_C.md`, `code_C/` or
any audit of them. You may use the verified results of the earlier passes with citations: `AUDIT.md`; the final paper
`paper/ad-regular-zbar-kernel/main.tex` (Theorems A and B for SSC self-similar sets, and its lemmas `lem:basic`, `lem:cyl`, `lem:CM`,
`lem:Pfield`, `lem:taylor`, `lem:R`, `lem:average`, Remark `rem:noline`, Proposition D); and published literature (Schief 1994 on OSC/SOSC;
Hutchinson 1981; Mauldin–Williams 1988; Mattila–Melnikov–Verdera 1996; Chousionis–Mattila; Chousionis–Urbański 2015; Cotlar's inequality
for non-homogeneous CZ operators; Mattila's book).

**Setting.** $K(z)=\bar z/z^2$, $C(z)=1/z$, $\mathcal K=\operatorname{span}_{\mathbb C}\{K,\bar K,C,\bar C\}$. "$T_k$ bounded on $L^2(\sigma)$" means
$\sup_{\varepsilon>0}\|T^\sigma_{k,\varepsilon}\|_{L^2(\sigma)\to L^2(\sigma)}<\infty$. Self-similar: $S_j(z)=r_jL_jz+b_j$ ($1\le j\le m$, $m\ge2$),
$0<r_j<1$, $L_j\in O(2)$, $\sum_jr_j=1$; $E$ the attractor, $G=\langle L_j\rangle$, $\mu=\mathcal H^1|_E/\mathcal H^1(E)$. OSC: a non-empty open $O$ with
$S_j(O)\subset O$ and $S_i(O)\cap S_j(O)=\emptyset$ for $i\ne j$.

**R1 (OSC self-similar sets).** Assume OSC and that $E$ is not contained in a line. Then (a) $T_K$ is unbounded on $L^2(\mu')$ for every
AD-regular $\mu'$ with $\operatorname{supp}\mu'=E$ (any linear parts, $G$ finite or infinite); (b) the same holds for every $k\in\mathcal K\setminus\{0\}$;
(c) if $G$ is finite, $T^*_K1=\infty$ $\mu$-a.e. and the principal values of $T_K1$ fail to exist $\mu$-a.e. (d) Among OSC self-similar 1-sets,
$T_K$ is bounded on $L^2(\mu)$ iff $E$ lies in a line.

**R2 (graph-directed OSC).** The conclusions (a), (b) of R1 hold for every vertex set $E_v$ of a strongly connected graph-directed system of
similarities with similarity dimension 1 (spectral radius 1) satisfying the graph-directed strong OSC, with $E_v$ not contained in a line.

**R3 (blow-up principle).** Let $\mu$ be a Radon measure on $\mathbb C$ with $\mu(B(z,s))\le As$ for all $z,s$, and $k\in\mathcal K\setminus\{0\}$ with
$T_k$ bounded on $L^2(\mu)$. Let $\Phi_i(z)=t_i^{-1}L_i(z-z_i)$ ($t_i>0$, $L_i\in O(2)$) and $\mu_i=t_i^{-1}(\Phi_i)_*\mu$, and suppose $\mu_i\to\nu$ vaguely
on an open set $V$. Then $\nu|_V$ is not of the form $c\,\mathcal H^1|_{E'\cap V}$ with $c>0$ and $E'$ an OSC self-similar 1-set, not contained in a
line, meeting $V$.

**Moran setting (for R4–R6).** Finitely many patterns $\mathcal P^a=(S^a_1,\dots,S^a_{m_a})$, $a\in\{1,\dots,p\}$, $m_a\ge2$, of similarities with
ratio sums $\sum_jr^a_j=1$. For $\omega\in\{1,\dots,p\}^{\mathbb N}$ and level-$n$ words $c$ ($c_l\le m_{\omega_l}$): $S^\omega_c=S^{\omega_1}_{c_1}\circ\cdots\circ S^{\omega_n}_{c_n}$;
$E_\omega=\bigcap_n\bigcup_{|c|=n}S^\omega_c(Q)$ (resp. $S^\omega_c(\bar O)$); $\mu_\omega$ the image of $\bigotimes_l(r^{\omega_l}_j)_j$ under the coding map.
*Uniform SSC:* a compact $Q$ with $S^a_j(Q)\subset Q$ and $\min_a\min_{j\ne j'}\operatorname{dist}(S^a_jQ,S^a_{j'}Q)>0$. $\Omega$ = the $\omega$-limit set of $\omega$
under the shift.

**R4 (Moran sets with a periodic point; random Moran sets).** Under uniform SSC: (a) no $E_\zeta$ lies in a line; (b) if the shift-orbit
closure of $\omega$ contains a periodic sequence, then $T_k$ is unbounded on $L^2(\mu')$ for every $k\in\mathcal K\setminus\{0\}$ and every AD-regular
$\mu'$ with support $E_\omega$; (c) consequently this holds almost surely when $\omega$ is drawn from a shift-invariant ergodic measure with full
support.

**R5 (all uniformly SSC Moran sets, kernel $K$).** Under uniform SSC, for **every** pattern sequence $\omega$ (no periodic point assumed),
$T_K$ is unbounded on $L^2(\mu')$ for every AD-regular $\mu'$ with $\operatorname{supp}\mu'=E_\omega$.

**R6 (touching Moran sets, kernel $K$).** Assume (F1) uniform OSC: one bounded open $O$ with $S^a_j(O)\subset O$ and $S^a_i(O)\cap S^a_j(O)=\emptyset$
($i\ne j$) for every $a$; (F2) uniform SOSC: there are $n_0$ and $\eta_0>0$ such that every pattern word of length $n_0$ has a word $u$ with
$\operatorname{dist}(S_u(\bar O),\mathbb C\setminus O)\ge\eta_0$; (F3) no $E_\zeta$, $\zeta\in\Omega$, lies in a line. Then $T_K$ is unbounded on $L^2(\mu')$
for every AD-regular $\mu'$ with $\operatorname{supp}\mu'=E_\omega$.

For each Ri report: proved (with your proof), false (with a counterexample), or not reconstructed; state any extra hypothesis you need.
Priority if time is short: R5, R6, R1, then R3–R4, then R2.
