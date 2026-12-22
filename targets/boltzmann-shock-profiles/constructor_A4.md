Curated by Paata Ivanisvili

# Structure of the hard-sphere shock profile: bounded density, continuity in $L^1((1+|v|^2)dv)$, strong convergence at infinity, locally finite entropy (N183)

Constructor A, report 4. Started 05:10 PT, Tuesday 22 December 2026. It uses `constructor_A2.md` (quoted as A2, version with md5 c901abeb73a17991e7e731b71d69dcaa); notation of A2.

**Status: PROVED, conditional on A2 (whose audits are running); audit pending.** The profile of A2, Theorem 5, has a bounded density, is continuous in $x$ with values in $L^1((1+|v|^2)dv)$, converges to $M_\pm$ in this space, and has locally finite entropy. So it is a solution of the problem in the form in which it is stated in the list "AIM — Open Applied Problems" (S. Brunton, M. Colbrook, M. de Hoop, G. Stepaniants, A. Townsend, R. Ward, 2026, entry 378; also OP-00577 at clopen.solutions): *"For every $\mathcal M>1$, does there exist a nonnegative profile $F(z,v)$, continuous in $z$ with values in $L^1((1+|v|^2)dv)$, with locally finite entropy, solving the profile equation in the sense of distributions, such that $F(z,\cdot)\to M_\pm$ in $L^1((1+|v|^2)dv)$ as $z\to\pm\infty$?"*
**Not claimed:** uniqueness, monotonicity, stability, smoothness.

---

## 1. Claim

> **Theorem 6.** Let $M_\pm$ be as in A2, Theorem 5 (hard spheres, every Mach number larger than $1$). The profile $f$ constructed in A2, Section 8, has (after a change on a null set) the following properties, with constants that depend only on the fluxes $J=(j,P,E)$ and on $H$.
> (a) $\sup_x\rho(x)\le R_J$, $\ \sup_x\int_{|v|>B}|v|^2f(x,v)\,dv\le C_JB^{-3/2}$ for $B\ge1$, and $\int_{|\xi|<r}f(x,v)\,dv\le C_Jr$ for all $x$ and $0<r\le1$.
> (b) $x\mapsto f(x,\cdot)$ is uniformly continuous on $\mathbb R$ with values in $L^1((1+|v|^2)dv)$.
> (c) $f(x,\cdot)\to M_-$ as $x\to-\infty$ and $f(x,\cdot)\to M_+$ as $x\to+\infty$ in $L^1((1+|v|^2)dv)$.
> (d) $\int_{x_1}^{x_2}\int f|\log f|\,dv\,dx<\infty$ for all $x_1<x_2$, and $\sup_x\int Q^\pm(f,f)(x,v)\,dv<\infty$; $\ \xi\partial_xf=Q(f,f)$ holds in the sense of distributions on $\mathbb R\times\mathbb R^3$ (and in the mild sense).

*Ledger.* All statements: [proved, conditional on A2].

*Idea.* All bounds are proved for the profiles $f_n$ of the truncated equations, uniformly in $n$. (i) By compactness every position sees a fixed amount of fast particles; so the absorption per unit length in $x$ is at least $c_1>0$ for all particles. (ii) If the one-sided flux $\mathsf j=\int|\xi|f$ is large at one point, then it is large on an interval of fixed length in $s$, because $|\mathsf j'|\le C\int|v|f\le C\sup\mathsf j$; then $\rho\ge\mathsf j^2/P$ is large there, which is excluded by compactness. So $\int|v|f$ is bounded. (iii) Then the emission of slow particles is at most $C\rho\min(\rho,1/|\xi|)$, and at the maximum of $\rho$ the mass in a small neighbourhood is too small to produce the maximum.

---

## 2. Uniform bounds for the truncated profiles

Let $f_n$, $n\ge n_0$, be the regular orbits of A2, Proposition 7.1, so $\int D_nds\le H$, $\int|v|^2f_n\,dv\le C_0P$ (A2, Lemma 4.1) and $\rho_n\ge j^2/P$. Let $\Lambda=C_0P^2/j^2$. "$n$ large" means $n\ge n_1$ with $n_1$ depending only on $J$; $C_J,c_J>0$ depend only on $J$ and $H$ (and $H$ is determined by $J$).

**Lemma 1.** *There are $n_1$, $c_*>0$ and a function $K:(0,1]\to(0,\infty)$ such that for all $n\ge n_1$ and $s\in\mathbb R$: (i) $|\{s'\in[s,s+1]:\rho_n(s')>K(\epsilon)\}|\le\epsilon$ for every $\epsilon\in(0,1]$; (ii) $\int_Of_n(s,v)\,dv\ge c_*$ for $O=\{1<|v_\perp|<2,\ 1<\xi<2\}$.*

*Proof.* (i) If this fails for some $\epsilon$, there are $K_k\to\infty$, $n_k$ and $s_k$ that violate it. Since $\rho_n\le n^2P$, $n_k\to\infty$, and this contradicts Step 2(i) in the proof of A2, Proposition 6.3, applied to $f_{n_k}(s_k+\cdot)$. (ii) For fixed $n\ge3$ the integral is bounded below, because $f_n$ is bounded below by a positive constant on $V_n\supset O$. If (ii) fails, there are $n_k\to\infty$ and $s_k$ with $\int_Of_{n_k}(s_k,v)dv\to0$. By A2, Proposition 6.3 and Step 1 of its proof, a subsequence of $f_{n_k}(s_k+\cdot)$ converges to some $f\in\mathcal X_H$, and for every $s$ the measures $f_{n_k}(s_k+s,\cdot)dv$ converge vaguely on $\{\xi\ne0\}$ to a measure $f(s,dv)$ such that $s\mapsto\int\psi f(s,dv)$ is continuous for $\psi\in C_c(\{\xi\ne0\})$. So $f(0,O)=0$. But $f>0$ almost everywhere (A2, Lemma 6.6), and $\xi\partial_sf\ge-\alpha f\ge-Cf$ on $O$; so for $0\le\psi\in C_c(O)$, $\psi\not\equiv0$, and almost every $s\in(-1,0)$ we get $\int\psi f(0,dv)\ge e^{-C}\int\psi f(s,v)dv>0$. Contradiction. $\square$

**Lemma 2 (absorption).** *Let $n$ be large. (i) $\rho_n(s)\,\alpha_n(s,v)\ge c_1:=\frac{c_*}{8}$ for all $s\in\mathbb R$, $v\in V_n$. (ii) If $|\xi|\le\frac{|v|}{100}$, then $\alpha_n(s,v)\ge0.4\,|v|$. (iii) $\alpha_n(s,v)\le|v|+\Lambda^{1/2}+1$.*

*Proof.* (i) $\rho\alpha\ge\int_O|v-v_*|p_nf_*dv_*$. Rotate $v_*\in O$ about the axis: for the half of the angles with $v_\perp\cdot v_{*\perp}\le0$ we have $|\mathsf g|\ge|v_{*\perp}|\ge1$, and then $p_n\ge\frac12d(v_*)-\frac4n\ge\frac14$ by A2, (3.7). (ii) $\int|v|^2\hat f\le\Lambda$, so $A(s)\ge1-\Lambda/n^2\ge0.99$ in A2, (4.2), and $\alpha\ge\frac12\cdot0.99|v_\perp|-\frac4n$. Here $|v_\perp|\ge0.99|v|$, and $|v|\ge100|\xi|\ge\frac{100}n$ gives $\frac4n\le0.04|v|$. (iii) is clear. $\square$

**Lemma 3 (first moment).** *$\sup_s\int|v|f_n(s,v)\,dv\le C_J$ for $n$ large.*

*Proof.* Let $\mathsf j(s)=\int|\xi|f_ndv$, $m_1(s)=\int|v|f_ndv$, $W=\sup_s\mathsf j$, $\mathsf m=\sup_sm_1$; both are finite. *Step 1: $\mathsf m\le CW+2$.* Let $r=\frac1{120}$. The particles with $|\xi|\ge r|v|$ contribute at most $\mathsf j/r$ to $m_1(s)$. For $|\xi|<r|v|$ use A2, (3.8) with $t\to\infty$ and Lemma 2(ii); by A2, (3.4) their contribution is at most
$$\sum_\pm\int_0^\infty\iint(f\hat f_*)(s\pm t)\int_{\mathbb R}\sup_{w\le\sqrt S}\psi_t(\eta,w)\,d\eta\,dvdv_*dt+C(\log n)\,\kappa_n\sup\rho_n,\qquad\psi_t(\eta,w)=\frac w{|\eta|}e^{-0.4wt/|\eta|}\mathbf 1\{|\eta|<rw\}.$$
(The last term comes from $\kappa_nM_n[f]$: for $|\xi|<r|v|$ in $V_n$ we have $\frac{|v|}{|\xi|}\in[\frac1r,n^2]$ and $\int_0^\infty\sup_{1/r\le y\le n^2}ye^{-0.4yt}dt\le C\log n$. It is at most $1$ for $n$ large, since $\kappa_n\rho_n\le n^{-8}P$.) As in A2, (4.1), with $\eta=\sqrt Sx$, $w=y|\eta|$, $c=0.4$: the inner integral is $\sqrt S\,\beta_1(t)$, $\beta_1(t)=\int_{|x|\le r}\sup_{1/r\le y\le1/|x|}ye^{-cyt}dx$. For fixed $x$ the supremum is at most $\frac1{|x|}$ for $t\le\frac{|x|}c$, at most $\frac1{ect}$ for $\frac{|x|}c<t\le\frac rc$ and at most $\frac1re^{-ct/r}$ for $t>\frac rc$; its integral over $t$ is at most $\frac1c(2+\log\frac r{|x|})$, so $\int_0^\infty\beta_1dt\le\frac{6r}c$. Since $\iint f\hat f_*\sqrt S\le2m_1$, the contribution is at most $\frac{24r}c\mathsf m+1=60r\,\mathsf m+1=\frac12\mathsf m+1$. So $\mathsf m\le\frac Wr+\frac12\mathsf m+1$.
*Step 2.* $\mathsf j$ is Lipschitz with $|\mathsf j'|\le\int(g+\alpha f)dv=2\int\alpha f\,dv\le2\iint f\hat f_*|\mathsf g|+2\kappa_n\rho\le4m_1+1\le C(W+1)$, because $\int(g-\alpha f)dv=0$. Assume $W\ge1$ and choose $s_0$ with $\mathsf j(s_0)\ge\frac12W$. There is an absolute $h\in(0,1)$ with $\mathsf j\ge\frac14W$ on $[s_0,s_0+h]$. By Cauchy–Schwarz $\mathsf j^2\le\rho_nP$, so $\rho_n\ge\frac{W^2}{16P}$ on this interval. By Lemma 1(i) $\frac{W^2}{16P}\le K(\frac h2)$. So $W\le C_J$, and by Step 1 $\mathsf m\le C_J$. $\square$

**Lemma 4 (density).** *$\sup_s\rho_n(s)\le R_J$ for $n$ large.*

*Proof.* Fix $n$, write $f=f_n$ and use $x=\int_0^s\frac{ds'}{\rho_n}$; since $\frac{j^2}P\le\rho_n\le n^2P$ this is a bi-Lipschitz change of variables. In $x$ the equation is $\xi\partial_xf=\tilde q-\nu f$ with $\nu=\rho\alpha\ge c_1$ and $\tilde q=\rho g=Q_n^+(f,f)+\kappa_n\rho M_n[f]$. Let $N=\sup\rho$, assume $N\ge1$, and choose $x_1$ with $\rho(x_1)\ge\frac N2$.
*(1) Mass of small intervals.* For every $\epsilon\in(0,1]$ there is $\delta(\epsilon)>0$, depending only on $J$ and $\epsilon$, such that $\int_I\rho\,dx\le\epsilon$ for all intervals $I$ of length $2\delta(\epsilon)$. Otherwise there is an interval $[s,s+\epsilon]$ with $\int_s^{s+\epsilon}\frac{ds'}{\rho}\le2\delta(\epsilon)$; but by Lemma 1(i) this integral is at least $\frac\epsilon2/K(\frac\epsilon2)$. Take $\delta(\epsilon)=\frac{\epsilon}{8K(\epsilon/2)}$.
*(2) Emission.* By (B) in A2, 3.2, for every $\xi$
$$\int Q_n^+(f,f)(x,\xi,v_\perp)dv_\perp\le\iint ff_*\mathbf 1\{|\xi|\le\sqrt S\}dvdv_*\le2\rho\int_{|v|\ge|\xi|/\sqrt2}f\,dv\le C_1\rho(x)\min\Big(N,\frac1{|\xi|}\Big),\qquad C_1=C_1(J),$$
by Lemma 3.
*(3)* The part $|\xi|\ge r$ of $\rho(x_1)$ is at most $P/r^2$. For the part $|\xi|<r$ use Duhamel's formula on $[x_1-\delta,x_1]$ (for $\xi>0$) and $[x_1,x_1+\delta]$ (for $\xi<0$) and $\nu\ge c_1$:
$$\int_{|\xi|<r}f(x_1,v)dv\le2Ne^{-c_1\delta/r}+\sum_\pm\int_0^\delta C_1\rho(x_1\pm y)\,k_N(y)\,dy+\frac{C\log n}{c_1}\kappa_nN^2,\qquad k_N(y)=\int_0^\infty\min\big(N,\tfrac1\xi\big)e^{-c_1y/\xi}\frac{d\xi}\xi .$$
(For the last term: $\int\rho M_n[f]dv=\rho^2\le N^2$ and $\int_0^\infty\sup_{1/n\le|\xi|\le1}\frac{e^{-c_1y/|\xi|}}{|\xi|}dy\le\frac{C\log n}{c_1}$ for $n$ large.) Splitting at $\xi=\frac1N$ we get with $z=c_1Ny$ and $E_1(z)=\int_z^\infty e^{-t}\frac{dt}t$ that $k_N(y)\le N\big(E_1(z)+\min(1,\frac1z)\big)$. Let $\epsilon_1\in(0,1)$. Since $E_1(z)\le\log(1+\frac1z)$, $\int_{\{z\le\epsilon_1\}}k_Ndy\le\frac{\epsilon_1}{c_1}(3+\log\frac1{\epsilon_1})$, and $k_N\le\frac{2N}{\epsilon_1}$ for $z\ge\epsilon_1$. So the sum over $\pm$ is at most
$$2C_1N\,\frac{\epsilon_1}{c_1}\Big(3+\log\frac1{\epsilon_1}\Big)+\frac{2C_1N}{\epsilon_1}\int_{|y|\le\delta}\rho(x_1+y)dy .$$
Choose $\epsilon_1=\epsilon_1(J)$ such that the first term is at most $\frac N{16}$, then $\delta=\delta(\epsilon)$ with $\epsilon=\frac{\epsilon_1}{32C_1}$, so that the second term is at most $\frac N{16}$, then $r=r(J)$ with $2e^{-c_1\delta/r}\le\frac1{16}$. Since $\frac{C\log n}{c_1}\kappa_nN\le\frac{C\log n}{c_1}n^{-8}P\le\frac1{16}$ for $n$ large, $\frac N2\le\frac P{r^2}+\frac N4$, i.e. $N\le\frac{4P}{r^2}$. $\square$

**Lemma 5.** *For $n$ large and all $s,s'\in\mathbb R$: (i) $\int_{|\xi|<r}f_n(s,v)dv\le C_Jr$ for $0<r\le1$; (ii) $\int_{|v|>B}|v|^2f_n(s,v)dv\le C_JB^{-3/2}$ for $B\ge1$; (iii) $\int_{|\xi|\ge r}|f_n(s,v)-f_n(s',v)|dv\le\frac{C_J}r|s-s'|$ for $0<r\leq1$.*

*Proof.* (i) By (2) and $\nu\ge c_1$ (Duhamel on the half-lines) $\int_{|\xi|<r}f_ndv\le\frac{2r}{c_1}C_1R_J^2+\frac{C\log n}{c_1}\kappa_nR_J^2$ (we may assume $R_J\ge1$). The left side is $0$ if $r\le\frac1n$, and $\kappa_n\log n\le r$ otherwise. (iii) $|\partial_sf|\le\frac{g+\alpha f}{|\xi|}$ and $\int(g+\alpha f)dv\le4m_1+1\le C_J$. (ii) Let $e_B=\sup_s\int_{|v|>B}|v|^2f_ndv\le C_0P$. Let $r\le\frac1{100}$. *Particles with $|\xi|<r|v|$, $|v|>B$:* as in the proof of A2, Lemma 4.1 (with $c=0.4$ by Lemma 2(ii)); if $|v'|>B$, then $S>B^2$, so in (4.1) of A2 the pairs with $S>B^2$ suffice, and $\iint f\hat f_*S\mathbf 1\{S>B^2\}\le4\int_{|v|>B/\sqrt2}|v|^2f$. The contribution is at most $\frac{10r}{0.4}\cdot2\cdot4e_{B/\sqrt2}+Cn\kappa_n\leq200r\,e_{B/\sqrt2}+Cn^{-9}$. *Particles with $|\xi|\ge r|v|$, $|v|>B\ge B_J:=1+\Lambda^{1/2}$:* here $\frac1{|\xi|}\int_0^1\alpha\,dt'\le\frac{2|v|+1}{r|v|}\leq\frac3r$ by Lemma 2(iii), so $f(s,v)\le e^{3/r}f(s\pm t,v)$ for $0\le t\le1$ (sign $+$ for $\xi>0$), and by A2, Lemma 5.1 the contribution is at most $e^{3/r}\cdot2C_JB^{-3/2}$. With $r=\frac1{400}$: $e_B\le\frac12e_{B/\sqrt2}+C_JB^{-3/2}$ for $B_J\le B\le n$ (and $e_B=0$ for $B>n$). Since $\frac12(\sqrt2)^{3/2}<1$, induction gives $e_B\le C_JB^{-3/2}$. $\square$

---

## 3. Proof of Theorem 6

Let $f\in\mathcal X_H$ be the profile of A2, 8.3: it is the limit of $\tilde f_k=f_{n_k}(s_k+\cdot)$, $n_k\to\infty$, in the sense that $\tilde f_k(s,\cdot)dv\to f(s,\cdot)dv$ narrowly for almost every $s$. By Lemma 5(i),(ii) and $\rho\le R_J$ the total masses near $\{\xi=0\}$ and near infinity are uniformly small; so with the vague convergence for *every* $s$ (A2, Step 1 of 6.3) we get narrow convergence for every $s$. The bounds of Lemmas 4 and 5 pass to the limit: for (iii) note that $\int\psi(f(s,v)-f(s',v))dv$, $|\psi|\le1$ continuous with compact support in $\{|\xi|>r\}$, is the limit of the same expressions for $\tilde f_k$. So for all $s,s'$ (first for the measures $f(s,dv)$)

(3.1) $\rho\le R_J,\quad\int_{|\xi|<r}f(s,dv)\le C_Jr,\quad\int_{|v|>B}|v|^2f(s,dv)\le C_JB^{-3/2},\quad\|(f(s)-f(s'))\mathbf 1_{\{|\xi|>r\}}\|_{TV}\le\frac{C_J}r|s-s'|.$

For $B\ge1$, $0<r\le1$ therefore
$$\int(1+|v|^2)\,|f(s)-f(s')|(dv)\le2(1+B^2)C_Jr+4C_JB^{-3/2}+(1+B^2)\frac{C_J}r|s-s'| .$$
The right side is as small as we want if we choose first $B$, then $r$, then $|s-s'|$. So $s\mapsto f(s,\cdot)$ is uniformly continuous in the norm of $L^1((1+|v|^2)dv)$; since $f(s,\cdot)$ has a density for almost every $s$, it has one for every $s$. Because $\frac{j^2}P\le\rho\le R_J$, $x(s)$ is bi-Lipschitz. This proves (a) and (b).

(c) Let $s_k\to+\infty$. By A2, 8.4, for a subsequence $f(s_k+s,\cdot)\to M_+$ in $L^1(\mathbb R^3)$ for almost every $s$. By the uniform continuity this holds for $s=0$ too, and by the uniform bound of the tails in (3.1) the convergence takes place in $L^1((1+|v|^2)dv)$. The case $s_k\to-\infty$ is the same.

(d) *Collision terms.* $\int Q^+(f,f)dv=\int\nu(f)f\,dv\le\iint ff_*(|v|+|v_*|)\leq2R_J\int|v|f\,dv\le C_J$. *Equation in the sense of distributions.* The equation holds for test functions with compact support in $\mathbb R\times\{\xi\ne0\}$. Let $\Psi\in C_c^\infty(\mathbb R\times\mathbb R^3)$ and $\chi_\epsilon(\xi)=\chi(\xi/\epsilon)$, $\chi$ smooth, $\chi=0$ near $0$ and $\chi=1$ for $|\xi|\ge1$. Since no derivative in $\xi$ occurs in the equation, $\iint\big(\xi f\partial_x\Psi+Q(f,f)\Psi\big)\chi_\epsilon\,dvdx=0$; let $\epsilon\to0$ and use $\xi f,Q^\pm(f,f)\in L^1_{loc}(\mathbb R\times\mathbb R^3)$.
*Entropy.* By (b) and (c) the set $\{f(s,\cdot):s\in\mathbb R\}$ is relatively compact in $L^1(\mathbb R^3)$, and every element of its closure is a density with mass at least $j^2/P$. Hence there are $\lambda,c_2,B_2>0$ such that $|\{|v_*|\le B_2:f(s,v_*)\ge\lambda\}|\ge c_2$ for all $s$. Let $\Lambda_0\ge1$ and $E_s=\{f(s,\cdot)>\Lambda_0\}$, $|E_s|\le R_J/\Lambda_0$. For fixed $v$ and $\sigma$ the maps $v_*\mapsto v'$ and $v_*\mapsto v_*'$ are injective up to null sets and have the Jacobians $\frac18(1-\sigma\cdot\frac{\mathsf g}{|\mathsf g|})$ and $\frac18(1+\sigma\cdot\frac{\mathsf g}{|\mathsf g|})$. So for $\eta\in(0,1)$ the measure of the set of all $(v_*,\sigma)$ with $|\sigma\cdot\frac{\mathsf g}{|\mathsf g|}|\le1-\eta$ and ($v'\in E_s$ or $v_*'\in E_s$) is at most $\frac{16}\eta|E_s|$. Therefore we can fix $\eta,\eta_0>0$ and $\Lambda_0$, independent of $s$ and $v$, such that for all $s,v$ the set
$$\mathcal G_{s,v}=\{(v_*,\sigma):|v_*|\le B_2,\ f(s,v_*)\ge\lambda,\ |v-v_*|\ge\eta_0,\ f(s,v')\le\Lambda_0,\ f(s,v_*')\le\Lambda_0\}$$
has measure at least $\frac{c_2}2$. If $f(s,v)\ge\Lambda_1$ with $\Lambda_1$ large, then on $\mathcal G_{s,v}$ we have $ff_*\ge2f'f_*'$ and $\log\frac{ff_*}{f'f_*'}\ge\log\frac{\lambda f}{\Lambda_0^2}\ge\frac12\log f$. Hence
$$4\rho D(f(s))\ge\int_{\{f\ge\Lambda_1\}}\int_{\mathcal G_{s,v}}|\mathsf g|\,\frac{ff_*}2\cdot\frac{\log f}2\,d\bar\sigma dv_*dv\ge\frac{\eta_0\lambda c_2}8\int_{\{f(s,\cdot)\ge\Lambda_1\}}f\log f\,dv .$$
So $\int_{s_1}^{s_2}\int f\log^+f\,dvds\le C(H+|s_2-s_1|)$. Finally $\int f\log^-f\,dv\le\int f|v|^2dv+\int_{\{f<e^{-|v|^2}\}}f\log\frac1fdv\leq C_0P+C$. $\square$

---

## 4. Remarks

1. The bounds of Section 2 hold for every translate of every $f_n$, $n\ge n_1$; so they hold for *every* limit of the approximation procedure of A2.
2. What is still open for the hard-sphere profile: smoothness, exponential convergence, uniqueness up to translation, stability, monotonicity of $\rho$, $u$ and $T$. By (c) the profile converges to its end states in $L^1((1+|v|^2)dv)$, which is the kind of a priori information that is assumed in the results of A. Pogan and K. Zumbrun on exponential decay (arXiv:1607.03028; they need convergence in a Maxwellian-weighted $L^2$ space).

## 5. Steps that an auditor should attack hardest

1. Lemma 1(ii): that the vague limit at the single position $s=0$ charges $O$.
2. Lemma 3, Step 2: the lower bound of $\mathsf j$ on an interval of absolute length.
3. Lemma 4: the bound $k_N(y)\le N(E_1(z)+\min(1,1/z))$, the order of the choices $\epsilon_1,\delta,r$, and that they do not depend on $n$ and $N$.
4. Lemma 5(ii): the induction in $B$.
5. Section 3(d): the lower bound of $D$ by $\int f\log f$, uniformly in $v$.

## Errata after the audit

*Added on 22 December 2026, 07:39 PT. The version that was audited and is quoted in the reports has the md5 7f2f00c56f6e506a2bceca98f9e74e59; nothing above this line was changed.*

The hostile audit (`audit_hostile_A4.md`, 05:58 PT) and the blind reconstruction of level 1 (`blind_reconstruction_A4.md`, 06:32 PT; other proofs of Lemmas 1–5 and of Theorem 6) confirm Theorem 6. The hypotheses (T1)–(T6) of the blind reconstruction were compared with A2 line by line (`AUDIT.md`, Section "The hypotheses (T1)–(T6)"). No step of the proof changes. A2 is verified, so "conditional on A2" is superseded (W5): Theorem 6 is **verified**. W1–W5 are the numbers of the audit.

1. **W1 (quotation at the top).** The sentence in quotation marks is the text of OP-00577, which imports entry 378. The entry itself says: "Does there exist a nonnegative stationary planar profile $F(z,v)$ satisfying […] such that $F(z,\cdot)\to M_\pm$ in $L^1((1+|v|^2)\,dv)$ as $z\to\pm\infty$? Require continuity into this weighted space, locally finite entropy and a distributional solution of the profile equation." The conditions are the same.
2. **W2 (Remark 2 in Section 4).** The results of Pogan–Zumbrun (arXiv:1607.03028, Corollary 1.4) and Nazarov–Zumbrun (arXiv:2203.14862, Theorem 1.3) need $f-M_\pm$ in $L^2$ with the weight $M_\pm^{-1}$, which is much more than (c). For $T_+>2T_-$ (Mach number larger than $1.939$) this is false at $-\infty$: the profile is not in $L^2(M_-^{-1}dv)$ at any $x$ (S2 of the audit; checked by both auditors of the paper draft as its Proposition 11.1). Smoothness and exponential convergence are proved in `constructor_A5.md` without this space.
3. **W3 (constants).** $R_J$, $C_J$ come from a compactness argument (Lemma 1) and are not explicit. To have constants that depend on $J$ and $H$ only, apply Lemma 1 to all regular orbits with $\int D_n\,ds\le H$. (An explicit form $\rho\le C(j^2/P)e^{CH/j}$ is in `../boltzmann-shock-profiles-2/blind_reconstruction_A.md`, 6.1.)
4. **W4.** Lemma 1(ii): the continuity in $s$ is Step 5 of A2, 6.3. Lemma 4: $r\le1$ is chosen (used in the last term).
