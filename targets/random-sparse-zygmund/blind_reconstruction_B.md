# Blind reconstruction B — target random-sparse-zygmund (problem N233), claims R1–R3

## 0. Protocol and reading log

**Read:** `targets/ROLES.md`; `targets/random-sparse-zygmund/blind_statements_B.md`; the paper
`paper/random-sparse-zygmund/main.tex` (the whole file; numbering checked by compiling a copy in `/tmp`); and
`targets/random-sparse-zygmund/NOTE.md`. NOTE.md is short, and one file read displayed all of it, so I also saw §§4–6 (case
split, false routes, the first-pass claim ledger). Those sections contain statements only, no proofs of R1–R3, and nothing
below uses them.

**Not opened:** `constructor_A.md`, `constructor_B.md`, `code_A/`, `code_B/`, `audit_hostile.md`, `AUDIT.md`, `blind_reconstruction.md`
(a first-pass blind file, treated as an audit file), `code_audit/`, `code_blind/`, `code_hostile_B/` (seen only as a name in
`git status`), the paper folder's `AUDIT_paper_*.md`, `REVISIONS.md`,
`STATUS.md` and `code*/` directories, and all git history. So there was **no comparison with the written proofs**. Everything below is my
own reconstruction from the statements.

**Literature used:**
- a scalar Chernoff bound (proved below);
- the binomial lower tail;
- the rectangular matrix Bernstein inequality (J. A. Tropp, *User-friendly tail bounds for sums of random matrices*, Found.
  Comput. Math. 12 (2012) 389–434, Theorem 1.6);
- in R3 only, Bourgain's Λ(q) theorem in Talagrand's form, exactly as packaged in the paper's Lemma 7.3.

**Numerics:** `code_blind_B/`, run with at most 2 BLAS threads at `nice -n 10`; every run took under 30 s. They are evidence only (§6).

Paper numbering (from the compiled `.aux`): Question 1.1 = `q:main`, Theorem 1.4 = progressions, Proposition 1.5 = short arcs,
Theorem 1.6 = many arcs, Corollary 1.7 = fixed number of arcs, Theorem 1.8 = sharp exponents, Theorem 1.9 = Bourgain, Lemma 2.3 =
Turán, Lemma 2.5 = uniform model, Lemma 2.6 = uniformization, Lemma 7.3 = Λ_q bound, (7.1) = Hölder bound, Lemma 8.1 = Fejér tail, §11 =
concluding remarks (test family).

## 1. Verdicts

| Claim | Label | One-line summary |
|---|---|---|
| R1 (fixed sets) | **[proved]** | Theorem 1 below, with the bound $s!\,(1024L_n^3/c_s(m)^2)^s\,n^{p-s(1-p)}+n^{-B}+e^{-N/4}$ for $n\ge n_0(p,s,m,B)$ and $L_n=\log(8n^{B+1})$. This is the same form as the constructor's bound, with a larger numerical constant. The sharpness remark is proved too (Corollary 3.7). As an extra, Proposition 3.8 identifies the limit: $C(E,A_n)\to1/\lambda_{s_1}(E)$ in probability. |
| R2 (polynomial families) | **[proved]** in the precise form below; **[refuted]** in one literal reading | Union bound for families of size $\le n^{A_0}$ when $s(1-p)-p>A_0$, for each fixed $m$ and uniformly in $m\in[n^{-\theta},1]$ (Corollary 4.1). Boolean combinations via an inner grid approximation (Lemma 4.2, Corollary 4.3). A positive answer to Question 1.1 restricted to these families, w.h.p. (Corollary 4.4). If "for every $m$ at once" means *all* $m\in(0,1]$ with the bound $2/c_s(m)$ on one event, the statement is false: for every $N$-subset $A$, arcs of length $\le n^{-(1-p)-\epsilon'}$ violate it (Proposition 4.5). |
| R3 (bounded-rank Bohr sets) | **[proved]**, with Bourgain–Talagrand used exactly as in the paper | Theorem 3 with $s=\lfloor (K+p)/\varepsilon\rfloor+1$ and $\kappa_{K,\eta}(m,n)\ge n^{(1-p-\varepsilon)/K}/(4\Gamma_{K,\eta}(m))$. This is larger than the claimed $\asymp n^{(1-p-\varepsilon)/K}/\log n$, so the claim follows. It is uniform over all $D\in(\mathbb Z\setminus0)^K$ through a lattice-point count. Corollary 5.5 gives $Q(\alpha)$ for every $\alpha<1$ on these sets, including the paper's §11 test family. |

**Level reached: Level 2** (R1–R3). The only claim I believe false is the literal all-$m\in(0,1]$ reading of R2's last clause.
Read as $m\ge n^{-\theta}$, or with the uniformized function $F$ of Corollary 4.4, it is true.

---

## 2. Conventions and tools

$\mathbb T=\mathbb R/\mathbb Z$ with Lebesgue measure $\mu$, $e_r(x)=e^{2\pi irx}$, and $\hat\chi_E(r)=\int_Ee_{-r}\,d\mu$. For finite
$\Lambda\subset\mathbb Z$, $T^\Lambda_E=(\hat\chi_E(\lambda'-\lambda))_{\lambda',\lambda\in\Lambda}$, so
$\langle T^\Lambda_Ec,c\rangle=\int_E|\sum_\lambda c_\lambda e_\lambda|^2d\mu$ and $C(E,\Lambda)=1/\lambda_{\min}(T^\Lambda_E)$. We use three
facts:
- $C(E,\Lambda)\le C(E,\Lambda')$ for $\Lambda\subset\Lambda'$ (a principal submatrix has larger $\lambda_{\min}$);
- $C(E,\Lambda)\le C(E',\Lambda)$ for $E'\subset E$;
- $T^{\Lambda+a}_E=T^{\Lambda}_E$ after relabelling the indices.

$N=\lfloor n^p\rfloor$, $\delta=N/n$, and $A_n$ is uniform among the $N$-subsets of $[n]$.

**Matrix facts.** For a Hermitian $X$ indexed by a finite set $V$ and $U\subset V$, let $X_U$ be the principal submatrix.
- *Compression:* $\|X_U\|\le\|X_{U'}\|$ if $U\subset U'$.
- *Pinching:* for a partition $\mathcal P$ of $V$, $\operatorname{pinch}_{\mathcal P}X=\sum_{P\in\mathcal P}1_PX1_P$ satisfies
  $\|\operatorname{pinch}_{\mathcal P}X\|=\max_P\|X_P\|\le\|X\|$.
- *Weyl:* $\lambda_{\min}(Y+Z)\ge\lambda_{\min}(Y)-\|Z\|$.
- *Off-diagonal blocks:* for $Z\in\mathbb C^{I\times J}$, the Hermitian matrix $\begin{pmatrix}0&Z\\ Z^*&0\end{pmatrix}$ has norm $\|Z\|$,
  because its square is $\operatorname{diag}(ZZ^*,Z^*Z)$.

**(T1) Turán bound** (paper Lemma 2.3). If $U\subset\mathbb Z$, $1\le|U|\le J$ and $\mu(E)\ge m$, then $T^U_E\ge c_J(m)I$, where
$c_J(m)=\frac m2(\frac m{28})^{2J-2}$. This is nonincreasing in $J$, nondecreasing in $m$, and $c_J(m)\le\frac12$.

**(T2) Uniform model** (paper Lemma 2.5). $\pi_t:=P[U\subset A_n]$ for a fixed $t$-set $U$ satisfies $\pi_t\le\delta^t$, and
$\delta\le n^{p-1}$. Also $\pi_t\ge(\delta/2)^t$ if $N\ge2t$, and $\pi_{t+u}\le\pi_t\pi_u$.

**(T3) Scalar Chernoff.** Let $X=\sum_iX_i$ with independent $X_i\in[0,b]$, $EX\le\bar\mu$, and $t>\bar\mu$. Then
$P[X\ge t]\le(e\bar\mu/t)^{t/b}$. In particular $P[X\ge\max(e^2\bar\mu,bL)]\le e^{-L}$.
*Proof.* Convexity gives $e^{\lambda x}\le1+x(e^{\lambda b}-1)/b$ on $[0,b]$, so $Ee^{\lambda X}\le\exp(\bar\mu(e^{\lambda b}-1)/b)$ for
$\lambda>0$. Choose $\lambda=b^{-1}\log(t/\bar\mu)$ in Markov's inequality to get
$P[X\ge t]\le\exp(-\tfrac tb\log\tfrac t{\bar\mu}+\tfrac{t-\bar\mu}b)\le(e\bar\mu/t)^{t/b}$. If $t=\max(e^2\bar\mu,bL)$, then either
$e\bar\mu/t\le e^{-1}$ and $t/b\ge L$, or $t=bL$ and $e\bar\mu/t\le e^{-1}$. (If $\bar\mu=0$, then $X=0$ a.s.) $\square$

**(T4) Binomial lower tail.** $P[\mathrm{Bin}(n,\theta)\le(1-\epsilon)n\theta]\le e^{-\epsilon^2n\theta/2}$. With $n\theta=2N$ and
$\epsilon=\frac12$: $P[\mathrm{Bin}(n,2N/n)<N]\le e^{-N/4}$.

**(T5) Matrix Bernstein, rectangular** (Tropp 2012, Thm 1.6). Let $Z_1,\dots,Z_M$ be independent random $d_1\times d_2$ matrices with
$EZ_i=0$ and $\|Z_i\|\le R$ a.s. Let $\sigma^2=\max\{\|\sum_iEZ_iZ_i^*\|,\|\sum_iEZ_i^*Z_i\|\}$. Then for $t\ge0$,
$P[\|\sum_iZ_i\|\ge t]\le(d_1+d_2)\exp\bigl(-\frac{t^2/2}{\sigma^2+Rt/3}\bigr)$.

**(T6) Bourgain–Talagrand** (paper Lemma 7.3, from Theorem 7.1 of the paper; used only in R3). Let $2<q<2/p$ and $\eta\in(0,1)$. There
is $n_0(q,\eta)$ such that $P[\Lambda_q(A_n)>C_q(\eta)]\le\eta$ for $n\ge n_0$, where $C_q(\eta)=2K(q)/\eta$ and
$\Lambda_q(\Lambda)=\sup\{\|f\|_q:f\in L^2_\Lambda,\|f\|=1\}$. Hölder (paper (7.1)): $|\int\psi|f|^2|\le\|\psi\|_r\|f\|_q^2$ with
$r=q/(q-2)>2$.

**(T7)** Paper Theorem 1.4(a),(c) (runs and progressions; the polynomial $e_a(1-e_d)^{\ell-1}$) and Proposition 1.5 (short arcs),
used only for the sharpness remark and the counterexample of §4.

---

## 3. R1 — fixed sets

### Theorem 1 (R1)
Let $s\in\mathbb N$ with $s(1-p)>p$, $m\in(0,1]$ and $B>0$. Put $c=c_s(m)$ and $L_n=\log(8n^{B+1})$. Let $n_0=n_0(p,s,m,B)\ge2$
be such that for all $n\ge n_0$:
$$n^{1-p}\ge2\qquad\text{and}\qquad n^{(1-p)/2}\ge4100\,L_n^2/c^2 .$$
Then for every $n\ge n_0$ and every measurable $E$ with $\mu(E)\ge m$ that is deterministic (or random and independent of $A_n$),
$$\mathbb P\Bigl[C(E,A_n)>\frac3{2c_s(m)}\Bigr]\le s!\Bigl(\frac{1024L_n^3}{c_s(m)^2}\Bigr)^sn^{p-s(1-p)}+n^{-B}+e^{-N/4}.$$
Since $\frac3{2c}<\frac2c$, $P[C(E,A_n)\ge2/c_s(m)]$ tends to $0$ uniformly in $E$, at the polynomial rate
$O((\log n)^{3s}n^{-(s(1-p)-p)})$.

Throughout the proof fix $n\ge n_0$ and $E$. Write $\mu:=\mu(E)\in[m,1]$, $a_r:=\hat\chi_E(r)$, $L:=L_n$, $c:=c_s(m)$.

### 3.1 The Fourier split
Set
$$\tau=\frac c{64L^{3/2}},\qquad S=\{r\in\mathbb Z\setminus\{0\}:|a_r|\ge\tau\}.$$
Since $\chi_E$ is real, $a_{-r}=\overline{a_r}$, so $S=-S$. By Parseval, $\sum_{r\ne0}|a_r|^2=\mu-\mu^2\le\frac14$, hence
$$|S|\le\frac1{4\tau^2}=\frac{1024L^3}{c^2}.$$
Define the $n\times n$ matrix $H=(h_{uv})_{u,v\in[n]}$ by $h_{uv}=a_{u-v}$ if $u-v\notin S\cup\{0\}$, and $h_{uv}=0$ otherwise.

- **(H1)** $H$ is Hermitian (since $a_{v-u}=\overline{a_{u-v}}$ and $S=-S$), has zero diagonal, and $|h_{uv}|<\tau$.
- **(H2)** Every row and column has Euclidean norm at most $\beta:=\frac12$: $\sum_u|h_{uv}|^2\le\sum_{r\ne0}|a_r|^2\le\frac14$.
- **(H3)** $\|H\|\le\bar h:=1+\frac1{4\tau}$.

*Proof of (H3).* Let $\varphi=\chi_E-\mu-\sum_{r\in S}a_re_r$. Then $\hat\varphi(r)=a_r$ for $r\notin S\cup\{0\}$ and $\hat\varphi(r)=0$
otherwise, so $h_{uv}=\hat\varphi(u-v)$. For $f=\sum_{u\in[n]}c_ue_u$,
$\int\varphi|f|^2=\sum_{u,v}c_v\bar c_u\hat\varphi(u-v)=\langle Hc,c\rangle$. Hence
$\|H\|=\sup_{\|c\|=1}|\langle Hc,c\rangle|\le\|\varphi\|_\infty\le1+\sum_{r\in S}|a_r|\le1+|S|^{1/2}\cdot\frac12\le1+\frac1{4\tau}$. $\square$

### 3.2 A deterministic reduction
**Lemma 3.1.** Let $A\subset[n]$, and let $\Gamma_A$ be the graph on $A$ in which $\lambda\ne\lambda'$ are adjacent iff $\lambda'-\lambda\in S$.
If every connected component of $\Gamma_A$ has at most $s$ vertices, then
$$\lambda_{\min}(T^A_E)\ge c_s(\mu)-2\|H_A\|\ge c-2\|H_A\| .$$

*Proof.* Let $\mathcal P$ be the partition of $A$ into components, $T=T^A_E$, $\mathcal B=\operatorname{pinch}_{\mathcal P}T=\bigoplus_{P}T^P_E$,
and $X=T-\mathcal B$. We have $T-H_A=\mu I+Q$, where $Q_{\lambda'\lambda}=a_{\lambda'-\lambda}1[\lambda'-\lambda\in S]$ is supported on
adjacent pairs. Adjacent pairs lie in a common component, so $T-H_A$ is block diagonal for $\mathcal P$, and therefore
$X=T-\operatorname{pinch}T=H_A-\operatorname{pinch}H_A$. Pinching gives $\|X\|\le2\|H_A\|$. Each block has $|P|\le s$, so (T1) gives
$\mathcal B\ge c_s(\mu)I\ge cI$. Weyl's inequality finishes the proof. $\square$

### 3.3 Connected configurations
**Lemma 3.2.** $\mathbb P[\Gamma_{A_n}\text{ has a component with more than }s\text{ vertices}]\le s!\,|S|^s\,n^{p-s(1-p)}$.

*Proof.* A connected graph with at least $s+1$ vertices has a connected set of exactly $s+1$ vertices (truncate a breadth-first
search). Call $U\subset[n]$ with $|U|=s+1$ *$S$-connected* if the graph on $U$ with differences in $S$ is connected. Order such a $U$ as
$u_0,u_1,\dots,u_s$ so that each $u_i$ is adjacent to some $u_{j_i}$ with $j_i<i$. Then $u_i=u_{j_i}+r_i$ with $r_i\in S$, so $U$ is
determined by $(u_0,(j_i,r_i)_{i\le s})$. Hence the number of $S$-connected sets is at most $n\prod_{i=1}^s(i|S|)=n\,s!\,|S|^s$. This is
a **deterministic** family, because $S$ depends only on $E$. Each member lies in $A_n$ with probability $\pi_{s+1}\le\delta^{s+1}$ (T2).
So the probability is at most $n\,s!\,|S|^s\,n^{-(1-p)(s+1)}=s!|S|^sn^{p-s(1-p)}$. $\square$

### 3.4 Decoupling in tail form
**Lemma 3.3.** Let $H$ be a fixed Hermitian $n\times n$ matrix with zero diagonal, let $\xi$ be a random vector in $\{0,1\}^n$ with any
distribution, $R_\xi=\operatorname{diag}(\xi)$, and $Y=R_\xi HR_\xi$. For $I\subset[n]$ write $J=[n]\setminus I$. Then for every $t>0$,
$$\mathbb P[\|Y\|>t]\le4\max_{I\subset[n]}\mathbb P\bigl[\|1_IY1_J\|>t/4\bigr].$$

*Proof.* Let $\eta$ be uniform on $\{0,1\}^n$ and independent of $\xi$, let $I_\eta=\{\eta=1\}$, and $M_\eta=1_{I_\eta}Y1_{J_\eta}$.
For $u\ne v$, $\mathbb E_\eta[1[u\in I,v\in J]+1[v\in I,u\in J]]=\frac12$, and $(M_\eta^*)_{uv}=Y_{uv}1[v\in I,u\in J]$ because $Y$ is
Hermitian. Since $Y$ and the $M_\eta$ have zero diagonal, this gives $Y=2\mathbb E_\eta[M_\eta+M_\eta^*]$. As
$\|M_\eta+M_\eta^*\|=\|M_\eta\|$ (off-diagonal block), $x:=\|Y\|\le2\mathbb E_\eta\|M_\eta\|$. Also $\|M_\eta\|\le x$ (compression).
Splitting the expectation at $t/4$ gives $x\le2(t/4+x\,P_\eta[\|M_\eta\|>t/4])$. If $x>t$, then
$P_\eta[\|M_\eta\|>t/4]\ge\frac{x-t/2}{2x}>\frac14$. Hence $1[\|Y\|>t]\le4P_\eta[\|M_\eta\|>t/4\mid\xi]$ pointwise in $\xi$. Taking
$\mathbb E_\xi$ and using Fubini, $\mathbb P[\|Y\|>t]\le4\,\mathbb E_\eta P_\xi[\|M_\eta\|>t/4]\le4\max_IP_\xi[\|1_IY1_J\|>t/4]$. $\square$

### 3.5 The one-sided estimate
**Lemma 3.4.** Let $H$ satisfy (H1)–(H3) with parameters $\tau,\beta,\bar h$. Let $\xi_1,\dots,\xi_n$ be i.i.d. Bernoulli($\theta$),
$\theta\in(0,1]$, let $Y=R_\xi HR_\xi$, and $L>0$. For every $I\subset[n]$, $J=[n]\setminus I$:
$$\mathbb P\Bigl[\|1_IY1_J\|>\theta\bar h+2\bar h\sqrt{L\theta}+\tfrac43L\rho_0\Bigr]\le2ne^{-L},\qquad \rho_0:=e\beta\sqrt\theta+\tau\sqrt L.$$

*Proof.* The families $\xi_I=(\xi_u)_{u\in I}$ and $\xi_J$ are independent. Let $G=1_IHR_\xi1_J$; it depends on $\xi_J$ only, and
$\|G\|\le\|H\|\le\bar h$. Its row $u\in I$ is $g_u^*$ with $\|g_u\|^2=\sum_{v\in J}\xi_v|h_{uv}|^2$, a sum of independent variables in
$[0,\tau^2]$ with mean at most $\theta\beta^2$ by (H1),(H2). By (T3) and a union bound over $u\in I$, the event
$\mathcal R=\{\max_u\|g_u\|\le\rho_0\}$ has $P[\mathcal R^c]\le ne^{-L}$, because $\max(e^2\theta\beta^2,\tau^2L)\le\rho_0^2$.

Now $1_IY1_J=\sum_{u\in I}\xi_ue_ug_u^*=\theta\,1_IG+\sum_{u\in I}Z_u$ with $Z_u=(\xi_u-\theta)e_ug_u^*$. Condition on $\xi_J$ with
$\mathcal R$ holding. The $Z_u$ are then independent and centered, with $\|Z_u\|\le\max_u\|g_u\|\le\rho_0$. For the variance,
$\|\sum_uEZ_uZ_u^*\|=\theta(1-\theta)\max_u\|g_u\|^2\le\theta\|G\|^2$ (a row norm is at most the operator norm), and
$\|\sum_uEZ_u^*Z_u\|=\theta(1-\theta)\|G^*G\|\le\theta\|G\|^2$. Hence $\sigma^2\le\theta\|G\|^2\le\theta\bar h^2$. Let
$t_B=2\bar h\sqrt{L\theta}+\frac43L\rho_0$. Then $t_B^2/4\ge L\theta\bar h^2$ and $t_B^2/4\ge\frac13L\rho_0t_B$, so
$\frac{t_B^2/2}{\sigma^2+\rho_0t_B/3}\ge L$. By (T5) with $R=\rho_0$ and $d_1+d_2=n$, the conditional probability of
$\|\sum_uZ_u\|\ge t_B$ is at most $ne^{-L}$. Finally $\|\theta1_IG\|\le\theta\bar h$. So
$P[\|1_IY1_J\|>\theta\bar h+t_B]\le P[\mathcal R^c]+ne^{-L}\le2ne^{-L}$. $\square$

**Corollary 3.5.** Under the hypotheses of Lemma 3.4, with $S_\xi=\{u:\xi_u=1\}$ (so $\|H_{S_\xi}\|=\|Y\|$),
$$\mathbb P[\|H_{S_\xi}\|>t_*]\le8ne^{-L},\qquad t_*=4\theta\bar h+8\bar h\sqrt{L\theta}+\tfrac{16}3L\bigl(e\beta\sqrt\theta+\tau\sqrt L\bigr).$$
*Proof.* Lemma 3.3 with $t=t_*$, then Lemma 3.4, which is uniform in $I$. $\square$

### 3.6 From selectors to the uniform model
**Lemma 3.6.** Let $2N\le n$, $\theta=2N/n$, $H$ any Hermitian matrix on $[n]$, and $t\ge0$. Then
$\mathbb P[\|H_{A_n}\|>t]\le\mathbb P[\|H_{S_\xi}\|>t]+e^{-N/4}$.

*Proof.* Let $S_\xi$ be the Bernoulli($\theta$) set. If $|S_\xi|\ge N$, let $A'$ be a uniform random $N$-subset of $S_\xi$; otherwise
let $A'$ be an independent uniform $N$-subset of $[n]$. Conditionally on $|S_\xi|=k\ge N$, $S_\xi$ is uniform among $k$-sets. So for a
fixed $N$-set $A_0$,
$P[A'=A_0\mid|S_\xi|=k]=\binom{n-N}{k-N}\big/\bigl(\binom nk\binom kN\bigr)=1/\binom nN$. Hence $A'$ has the law of $A_n$. On
$\{|S_\xi|\ge N\}$ we have $A'\subset S_\xi$, so $\|H_{A'}\|\le\|H_{S_\xi}\|$ by compression; the event is increasing. Hence
$P[\|H_{A_n}\|>t]\le P[|S_\xi|<N]+P[\|H_{S_\xi}\|>t]$, and (T4) bounds the first term by $e^{-N/4}$. $\square$

### 3.7 Proof of Theorem 1
Apply Corollary 3.5 and Lemma 3.6 to the matrix $H$ of §3.1, with $\theta=2N/n\le2n^{p-1}\le1$ (as $n^{1-p}\ge2$), $\beta=\frac12$,
$\tau=c/(64L^{3/2})$, and $\bar h=1+16L^{3/2}/c\le17L^{3/2}/c$ (because $c\le\frac12$ and $L\ge\log8>1$).

The main term is $\frac{16}3L\tau\sqrt L=\frac c{12}$. Write $\nu=n^{-(1-p)/2}$, so $\sqrt\theta\le\sqrt2\,\nu$ and $\theta\le\nu$. The
other terms are bounded as follows:
- $4\theta\bar h\le136L^2\nu/c$;
- $8\bar h\sqrt{L\theta}\le136\sqrt2L^2\nu/c\le193L^2\nu/c$;
- $\frac{16}3Le\beta\sqrt\theta=\frac{8e}3L\sqrt\theta\le10.3L\nu\le5.2L^2\nu/c$.

Their sum is at most $335L^2\nu/c\le c/12$ when $n^{(1-p)/2}\ge4020L^2/c^2$, which holds for $n\ge n_0$. Hence $t_*\le c/6$, and
$$\mathbb P[\|H_{A_n}\|>c/6]\le8ne^{-L}+e^{-N/4}=n^{-B}+e^{-N/4}.$$
By Lemma 3.2 and $|S|\le1024L^3/c^2$, the probability that $\Gamma_{A_n}$ has a component with more than $s$ vertices is at most
$s!(1024L^3/c^2)^sn^{p-s(1-p)}$. Outside both events, Lemma 3.1 gives $\lambda_{\min}(T^{A_n}_E)\ge c-c/3=\frac23c$, that is,
$C(E,A_n)\le\frac3{2c}$. Every quantity used depends on $E$ only through $\mu(E)\ge m$, so the bound is uniform in $E$. $\square$

### 3.8 Sharpness of the exponent
**Corollary 3.7.** Suppose $1/(1-p)\notin\mathbb Z$, so $s_1=\lfloor\frac1{1-p}\rfloor=\ell_1$. Then $s_1(1-p)>p$, since
$\lfloor x\rfloor>x-1$, and $s_1$ is the least $s$ allowed in Theorem 1, since $s(1-p)>p\iff s>\frac1{1-p}-1$. For every $m\in(0,1]$,
the fixed arc $E_m=[-\frac m2,\frac m2]$ satisfies, w.h.p.,
$$\gamma_{s_1}^{-1}m^{-(2s_1-1)}\le C(E_m,A_n)\le\frac3{2c_{s_1}(m)}<4\cdot28^{2s_1-2}m^{-(2s_1-1)} .$$
Consequently, let $\Phi:(0,1]\to[1,\infty)$ satisfy $\liminf_nP[C(E_m,A_n)\le\Phi(m)]>0$ for some $m$. Then
$\Phi(m)\ge\gamma_{s_1}^{-1}m^{-(2s_1-1)}$. So no bound of order $m^{-a}$ with $a<2s_1-1$ holds for fixed sets, even for single arcs
and at a fixed positive confidence level, and the exponent $2s_1-1$ is optimal.

*Proof.* Paper Theorem 1.4(a) with $\ell=\ell_1$ (where $\ell_1(1-p)<1$) shows that w.h.p. $A_n$ contains $\ell_1$ consecutive integers.
Theorem 1.4(c) with $d=1$ then gives the lower bound for all $m$ at once. The upper bound is Theorem 1 with $s=s_1$. For the
consequence: the lower-bound event has probability tending to one, so for large $n$ it meets $\{C(E_m,A_n)\le\Phi(m)\}$. $\square$

If $1/(1-p)\in\mathbb Z$, then $\ell_1=s_1-1$, and the two exponents differ by $2$. As in the paper, I make no claim in that case.

### 3.9 Extra: the limit for fixed sets
**Proposition 3.8.** Suppose $1/(1-p)\notin\mathbb Z$. For every fixed measurable $E$ with $\mu(E)>0$,
$$\lambda_{\min}(T^{A_n}_E)\ \longrightarrow\ \lambda_{s_1}(E):=\inf\{\lambda_{\min}(T^U_E):U\subset\mathbb Z,\ 1\le|U|\le s_1\}\quad\text{in probability.}$$
Here $\lambda_{s_1}(E)\ge c_{s_1}(\mu(E))>0$, so $C(E,A_n)\to1/\lambda_{s_1}(E)$ in probability. For $p<\frac23$ we have $s_1=2$, and
then $\lambda_2(E)=\mu(E)-\sup_{r\ne0}|\hat\chi_E(r)|$.

*Proof.* **Lower bound.** Repeat §§3.1–3.7 with $s=s_1$ and $\tau_n=L_n^{-2}$ in place of $c/(64L_n^{3/2})$. Then $|S|\le L_n^4/4$,
and Lemma 3.2 bounds the component event by $s_1!(L_n^4/4)^{s_1}n^{p-s_1(1-p)}\to0$. Also $\bar h\le1+L_n^2/4$, so the quantity
$t_*$ of Corollary 3.5 is at most $O(L_n^{5/2}n^{-(1-p)/2})+\frac{16}3L_n^{-1/2}\to0$. Hence $\|H_{A_n}\|\to0$ in probability. The proof
of Lemma 3.1 gives $\lambda_{\min}(T^{A_n}_E)\ge\min_P\lambda_{\min}(T^P_E)-2\|H_{A_n}\|\ge\lambda_{s_1}(E)-2\|H_{A_n}\|$.

**Upper bound.** Given $\epsilon'>0$, choose $U$ with $|U|=j\le s_1$, $\min U=0$, $\max U=d$, and
$\lambda_{\min}(T^U_E)\le\lambda_{s_1}(E)+\epsilon'$. Let $Y=\#\{a\in[n-d]:a+U\subset A_n\}$. Then $EY=(n-d)\pi_j$. Pairs with disjoint
translates contribute at most $0$ to $\operatorname{Var}Y$, because $\pi_{2j}\le\pi_j^2$. For each $a$ there are at most $j^2$ values of
$a'$ with overlapping translates, each contributing at most $\pi_j$. So $\operatorname{Var}Y\le j^2(n-d)\pi_j$, and
$P[Y=0]\le j^2/((n-d)\pi_j)\le j^22^{2j}n^{-(1-j(1-p))}(1+o(1))\to0$, since $j(1-p)\le s_1(1-p)<1$. If $Y\ge1$, monotonicity in
$\Lambda$ and translation invariance give $\lambda_{\min}(T^{A_n}_E)\le\lambda_{\min}(T^U_E)$. $\square$

### 3.10 Where the hypotheses enter
- *Independence of $E$:* the threshold set $S$ is fixed before $A_n$ is drawn. Lemma 3.2 is a union bound over a deterministic family of
  $(s+1)$-sets, and Lemmas 3.4–3.6 treat $H$ as a fixed matrix.
- *Uniform model:* the cluster event is computed directly in the uniform model through $\pi_{s+1}\le\delta^{s+1}$. The norm event is
  increasing in the index set, which is what makes the Bernoulli coupling of Lemma 3.6 legitimate. That coupling is the source of the
  $e^{-N/4}$ term.
- *Why $s(1-p)>p$:* connected $(s+1)$-configurations with differences in a fixed finite set occur with expected number
  $\asymp n^{1-(s+1)(1-p)}$.
- *Why $L^3$:* Bernstein's $R$-term $\frac43L\rho_0$ with $\rho_0\approx\tau\sqrt L$ forces $\tau\asymp c/L^{3/2}$, hence
  $|S|\lesssim L^3/c^2$.

---

## 4. R2 — polynomial families and Boolean combinations

### Corollary 4.1 (R2, first part)
Let $A_0\ge0$ and $s\in\mathbb N$ with $s(1-p)-p>A_0$. For each $n$ let $\mathcal F_n$ be a deterministic family of at most $n^{A_0}$
measurable sets.

**(a)** For every fixed $m\in(0,1]$,
$P[\exists E\in\mathcal F_n:\mu(E)\ge m,\ C(E,A_n)>\frac3{2c_s(m)}]=O\bigl((\log n)^{3s}n^{A_0+p-s(1-p)}\bigr)+n^{-1}+n^{A_0}e^{-N/4}\to0$.

**(b)** Let $\theta>0$ satisfy $A_0+2s(2s-1)\theta<s(1-p)-p$ and $4(2s-1)\theta<1-p$. Then w.h.p.
$C(E,A_n)\le\frac3{2c_s(\mu(E))}$ for all $E\in\mathcal F_n$ with $\mu(E)\ge n^{-\theta}$. Hence, on one event of probability tending to
one, for every $m\in[n^{-\theta},1]$ and every $E\in\mathcal F_n$ with $\mu(E)\ge m$: $C(E,A_n)\le\frac3{2c_s(m)}$.

*Proof.* (a) Apply Theorem 1 to each $E$ with $B=A_0+1$, and take a union bound.

(b) Apply Theorem 1 to each $E$ with $m:=\mu(E)\ge n^{-\theta}$ and $B=A_0+1$. Its proof uses only the two displayed conditions on $n$
at the given $n$, with $c=c_s(m)$. We have $c_s(\mu(E))\ge c_s(n^{-\theta})=\frac12 28^{-(2s-2)}n^{-(2s-1)\theta}$, so
$n^{(1-p)/2}\ge4100L_n^2/c_s(\mu(E))^2$ holds for all large $n$, uniformly in such $E$, because $(1-p)/2>2(2s-1)\theta$. The union bound
is
$n^{A_0}\bigl[s!(4096\cdot28^{4s-4}L_n^3)^sn^{2s(2s-1)\theta}n^{p-s(1-p)}+n^{-A_0-1}+e^{-N/4}\bigr]\to0$. $\square$

### Lemma 4.2 (inner grid approximation)
Let $M\in\mathbb N$. Call a set a *grid arc* if it is $\emptyset$, $\mathbb T$, or $[a/M,b/M]+\mathbb Z$ with integers $a\le b<a+M$.
There are at most $M^2+2$ grid arcs. Every arc $F=[a,b]+\mathbb Z$ ($a\le b<a+1$) has grid arcs $F^-\subset F\subset F^+$ with
$\mu(F\setminus F^-)\le2/M$ and $\mu(F^+\setminus F)\le2/M$:
- $F^-=[\lceil Ma\rceil/M,\lfloor Mb\rfloor/M]$, or $\emptyset$ if $\lceil Ma\rceil>\lfloor Mb\rfloor$ (then $b-a<2/M$);
- $F^+=[\lfloor Ma\rfloor/M,\lceil Mb\rceil/M]$, or $\mathbb T$ if $\lceil Mb\rceil-\lfloor Ma\rfloor\ge M$.

For $D\in\mathbb N$ we get $(F^-)^{(D)}\subset F^{(D)}\subset(F^+)^{(D)}$ and
$\mu(F^{(D)}\setminus(F^-)^{(D)})=\mu(F\setminus F^-)$, because $x\mapsto Dx$ preserves $\mu$.

### Corollary 4.3 (R2, Boolean combinations; "B2′")
Fix $k_0,j_0\in\mathbb N$, $C_0>0$, and a list $\mathcal G=\{G_1,\dots,G_{j_0}\}$ of measurable sets independent of $n$. Let
$\mathcal B_n=\mathcal B_n(k_0,C_0,\mathcal G)$ be the family of sets
$$E=\bigcup_{\sigma\in\Sigma}\ \bigcap_{l=1}^{k+j_0}Y_l^{\sigma_l}\qquad(Y^1=Y,\ Y^0=\mathbb T\setminus Y),$$
where $k\le k_0$, $\Sigma\subset\{0,1\}^{k+j_0}$, $Y_i=F_i^{(D_i)}$ for $i\le k$ with arbitrary arcs $F_i$ and integers $1\le D_i\le n^{C_0}$,
and $Y_{k+l}=G_l$. Every Boolean combination of at most $k_0$ such periodized arcs and the $G_l$ has this disjunctive normal form. Let
$s(1-p)-p>k_0C_0$ and
$$0<\theta<\theta_0:=\min\Bigl\{\frac{s(1-p)-p-k_0C_0}{4k_0+2s(2s-1)},\ \frac{1-p}{4(2s-1)}\Bigr\}.$$
Then w.h.p.: **for every $m\in[n^{-\theta},1]$ and every $E\in\mathcal B_n$ with $\mu(E)\ge m$, $C(E,A_n)\le2/c_s(m)$.** In
particular, for every fixed $m_0>0$, w.h.p. this holds for all $m\in[m_0,1]$ at once.

*Proof.* Let $M=\lceil16k_0(2s-1)n^\theta\rceil$. Map $E$ to
$E'=\bigcup_{\sigma\in\Sigma}\bigl[\bigcap_{i\le k,\sigma_i=1}(F_i^-)^{(D_i)}\cap\bigcap_{i\le k,\sigma_i=0}(\mathbb T\setminus(F_i^+)^{(D_i)})\cap\bigcap_{l}G_l^{\sigma_{k+l}}\bigr]$.
Each atom of $E'$ is contained in the corresponding atom of $E$. The difference of the two atoms lies in
$\bigcup_{i\le k}\bigl[(F_i^{(D_i)}\setminus(F_i^-)^{(D_i)})\cup((F_i^+)^{(D_i)}\setminus F_i^{(D_i)})\bigr]$. So $E'\subset E$ and
$\mu(E\setminus E')\le4k_0/M$.

The sets $E'$ form a deterministic family $\mathcal F'_n$. Each $E'$ is determined by $k\le k_0$, the grid arcs $F_i^\pm$, the
$D_i$, and $\Sigma$, so
$|\mathcal F'_n|\le(k_0+1)(M^2+2)^{2k_0}n^{C_0k_0}2^{2^{k_0+j_0}}=O(n^{k_0C_0+4k_0\theta})$. Since $\theta<\theta_0$ is strict, we can
fix $A_0'>k_0C_0+4k_0\theta$ with $A_0'+2s(2s-1)\theta<s(1-p)-p$; then $|\mathcal F'_n|\le n^{A_0'}$ for large $n$. Apply the proof of
Corollary 4.1(b) to $\mathcal F'_n$ with $A_0'$, the given $\theta$, and measure threshold $n^{-\theta}/2$ instead of $n^{-\theta}$. This
only changes $c_s$ of the threshold by the constant factor $2^{-(2s-1)}$, and the second condition on $\theta$ is part of
$\theta<\theta_0$. So w.h.p. $C(E',A_n)\le\frac3{2c_s(\mu(E'))}$ for every $E'\in\mathcal F'_n$ with $\mu(E')\ge n^{-\theta}/2$.

Now take $E\in\mathcal B_n$ with $\mu(E)\ge m\ge n^{-\theta}$. Then
$\mu(E')\ge\mu(E)-\frac{n^{-\theta}}{4(2s-1)}\ge\mu(E)(1-x)$ with $x=\frac1{4(2s-1)}$, and $\mu(E')\ge n^{-\theta}/2$. By Bernoulli's
inequality, $c_s(\mu(E'))\ge(1-x)^{2s-1}c_s(\mu(E))\ge\frac34c_s(m)$. Hence
$C(E,A_n)\le C(E',A_n)\le\frac3{2c_s(\mu(E'))}\le\frac2{c_s(m)}$. $\square$

### Corollary 4.4 (the Question restricted to $\mathcal B_n$, w.h.p.)
Under the hypotheses of Corollary 4.3, let $N^\sharp(m)=\max(\{1\}\cup\{N_{n'}:n'\in\mathbb N,\ n'^{-\theta}>m\})$, which is finite, and
$F(m)=\min\{c_s(m)/2,\ c_{N^\sharp(m)}(m)\}$. Then w.h.p. $C(E,A_n)\le1/F(\mu(E))$ for all $E\in\mathcal B_n$ with $\mu(E)>0$.

*Proof.* As in paper Lemma 2.6. For $\mu(E)=m\ge n^{-\theta}$ use Corollary 4.3. For $m<n^{-\theta}$ we have $N_n\le N^\sharp(m)$, and
(T1) gives $C(E,A_n)\le1/c_{N_n}(m)\le1/c_{N^\sharp(m)}(m)$. $\square$

The paper's §11 test family $\{x:(D_1x,D_2x)\in I_1\times I_2\}=I_1^{(D_1)}\cap I_2^{(D_2)}$ with $D_1,D_2\le n$ lies in
$\mathcal B_n(2,1,\emptyset)$. So R2 alone (take any $s$ with $s(1-p)-p>2$) already answers Question 1.1 restricted to it positively,
**with probability tending to one**, without Bourgain's theorem. R3 below extends this to unbounded $D$ and to many cells.

### Proposition 4.5 (the literal "all $m\in(0,1]$" reading is false)
Let $s\in\mathbb N$. For all large $n$ and **every** $N$-subset $A\subset[n]$, the arc $E=[0,1/n]$ satisfies $C(E,A)>2/c_s(\mu(E))$.
$E$ lies in $\mathcal B_n$ for every $k_0\ge1$ (take $D=1$), and it lies in any polynomial family that contains all arcs with endpoints in
$n^{-C_0}\mathbb Z$, $C_0\in\mathbb N$. More generally, for fixed $\epsilon'\in(0,1]$ and all large $n$, every arc of length
$m\le n^{-(1-p)-\epsilon'}$ is a counterexample, for every $N$-subset $A$.
So no event of positive probability can carry "for every $m\in(0,1]$ and every $E$ in the family with $\mu(E)\ge m$,
$C(E,A_n)\le2/c_s(m)$".

*Proof.* Paper Proposition 1.5 (valid for every $J$-subset of $[n]$ and every arc length $m\in(0,1]$) with $J=N$ and $m=1/n$ gives
$C(E,A)\ge n((N-1)!/\pi^{N-1})^2$, which is superpolynomial in $n$. On the other hand $2/c_s(1/n)=4\cdot28^{2s-2}n^{2s-1}$.

For the general case let $0<\epsilon'\le1$, $a=1-p+\epsilon'$, and let $E$ be an arc of length $m\le n^{-a}$. Write
$\ell=\log(1/m)\ge a\log n$, so $(1-p)\log n\le(1-p)\ell/a$. Using $(N-1)!\ge((N-1)/e)^{N-1}$ and $N-1\ge n^p/2$, Proposition 1.5 gives
$$\log C(E,A)\ge2(N-1)\log\frac{N-1}{e\pi nm}\ge2(N-1)\Bigl(\ell-(1-p)\log n-\log(2e\pi)\Bigr)\ge2(N-1)\Bigl(\frac{\epsilon'\ell}a-\log(2e\pi)\Bigr).$$
For large $n$ we have $\epsilon'\ell/a\ge\epsilon'\log n\ge2\log(2e\pi)$, hence $\log C(E,A)\ge(N-1)\epsilon'\ell/a\ge(N-1)\epsilon'\ell/2$. On the
other hand $\log(4\cdot28^{2s-2})\le7s$, and $\ell\ge a\log n\ge7$ for large $n$, so
$\log(2/c_s(m))=(2s-1)\ell+\log(4\cdot28^{2s-2})\le3s\ell$. Hence $C(E,A)>2/c_s(m)$ once $(N-1)\epsilon'>6s$. $\square$

---

## 5. R3 — bounded-rank Bohr-type sets

**Definitions.** A *$k$-grid set* in $\mathbb T^K$ is chosen as follows: for each $j\le K$, a partition of $\mathbb T$ into at most $k$
arcs $I^{(j)}_1,\dots,I^{(j)}_{k}$ (half-open, $[t_i,t_{i+1})$ cyclically), and a set
$B=\bigcup_{c\in\mathcal C}I^{(1)}_{c_1}\times\dots\times I^{(K)}_{c_K}$ with $\mathcal C\subset[k]^K$. The partitions and $\mathcal C$
may depend on $A_n$. Closed and half-open arcs give sets $E$ that differ by finitely many points, so they have the same $C(E,\cdot)$.
For $D\in(\mathbb Z\setminus0)^K$ write $E_{D,B}=\{x:(D_1x,\dots,D_Kx)\in B\}$ and
$S_L(D)=\{\nu\cdot D:\nu\in\mathbb Z^K,\|\nu\|_\infty\le L\}$.

### Theorem 3 (R3, "B4")
Fix $K\in\mathbb N$, $0<\varepsilon<1-p$, $q\in(2,2/p)$, $r=q/(q-2)$ and $\eta\in(0,1)$. Put
$s=\lfloor(K+p)/\varepsilon\rfloor+1$ (so $s\varepsilon>K+p$), $W_n=\lfloor n^{(1-p-\varepsilon)/K}\rfloor$ and $C=C_q(\eta)$. For
$m\in(0,1]$ let
$$\Gamma(m)=\frac{6K^2}{\pi^2}\max\Bigl\{\frac{16s^2}{c_s(m)^2},\Bigl(\frac{4C^2}{c_s(m)}\Bigr)^r\Bigr\},\qquad \kappa(m,n)=\max\bigl(\{0\}\cup\{k\in\mathbb N:\lceil k\Gamma(m)\rceil\le W_n\}\bigr).$$
For $n\ge n_0(q,\eta)$, with probability at least $1-\eta-3^K(3s)^{sK}n^{K+p-s\varepsilon}$ (that is, $1-\eta-o(1)$), the following holds:
for every $m\in(0,1]$, every $D\in(\mathbb Z\setminus0)^K$, every $k\le\kappa(m,n)$, and every $k$-grid set $B$ with $\mu(E_{D,B})\ge m$,
$$C(E_{D,B},A_n)\le2/c_s(m).$$
Moreover $\kappa(m,n)\ge\lfloor(W_n-1)/\Gamma(m)\rfloor\ge n^{(1-p-\varepsilon)/K}/(4\Gamma(m))$ once $n^{(1-p-\varepsilon)/K}\ge4\Gamma(m)+4$.
This is larger than the claimed $\asymp n^{(1-p-\varepsilon)/K}/\log n$, so R3's statement follows with $\kappa_{K,\eta}=\kappa$.

### 5.1 Lattice points
**Lemma 5.1.** If $\Lambda\subset\mathbb Z^s$ is a subgroup of rank $\rho$, then $\#(\Lambda\cap[-n,n]^s)\le(2n+1)^\rho$.

*Proof.* Let $V=\Lambda\otimes\mathbb R$, of dimension $\rho$. Pick a basis matrix and $\rho$ coordinates $R$ on which its rows are
independent. Every vector of $V$ is determined by its $R$-coordinates: if $\Lambda=M\mathbb Z^K$, the rows of $M$ are combinations of
the rows $M_R$, so $M_Rx=0\Rightarrow Mx=0$. Hence the coordinate projection maps $\Lambda\cap[-n,n]^s$ injectively into
$\mathbb Z^\rho\cap[-n,n]^\rho$. $\square$

### 5.2 Sparsity along all rank-$K$ progressions at once
**Lemma 5.2.** Let $\Omega^{G}_n$ be the event that there are **no** $D\in\mathbb Z^K$ and $U\subset A_n$ with $|U|=s+1$ and
$U-\min U\subset\{\mu\cdot D:\mu\in\mathbb Z^K,\|\mu\|_\infty\le sW_n\}$. Then $P[(\Omega^G_n)^c]\le3^K(3s)^{sK}n^{K+p-s\varepsilon}$.

*Proof.* Let $\mathcal U$ be the deterministic family of $(s+1)$-sets $U\subset[n]$ with this property for **some** $D$. Write
$U=\{u_0<u_1<\dots<u_s\}$ and $b=(u_i-u_0)_{i=1}^s\in[-n,n]^s$. Then $b=MD$ for an integer matrix $M\in\mathbb Z^{s\times K}$ whose
entries lie in $[-sW_n,sW_n]$. For fixed $M$, Lemma 5.1 applied to $M\mathbb Z^K$ (rank $\le K$) bounds the number of possible $b$ by
$(2n+1)^K$, *whatever $D$ is*. Hence $|\mathcal U|\le n(2sW_n+1)^{sK}(2n+1)^K\le3^K(3s)^{sK}n^{1+K}W_n^{sK}$. By (T2),
$P[(\Omega^G_n)^c]\le|\mathcal U|\,\delta^{s+1}\le3^K(3s)^{sK}n^{1+K+s(1-p-\varepsilon)-(1-p)(s+1)}=3^K(3s)^{sK}n^{K+p-s\varepsilon}$. $\square$

**Lemma 5.3.** On $\Omega^G_n$, for every $D\in\mathbb Z^K$ and every $1\le L\le W_n$, every connected component of the graph $\Gamma_{D,L}$
on $A_n$ has at most $s$ vertices. Here $\lambda\ne\lambda'$ are adjacent iff $\lambda'-\lambda\in S_L(D)$.

*Proof.* Otherwise there is a connected $U\subset A_n$ with $|U|=s+1$. Each $u\in U$ is joined to $\min U$ by at most $s$ steps
$\pm\nu\cdot D$ with $\|\nu\|_\infty\le L$, so $u-\min U=\mu\cdot D$ with $\|\mu\|_\infty\le sL\le sW_n$. This contradicts
$\Omega^G_n$. $\square$

*Remark (why the lattice count is needed).* For $K\ge2$, coordinates with $|D_j|>n$ cannot be discarded. For instance
$D=(n^2+1,-n^2)$ gives $(1,1)\cdot D=1\in S_1(D)$. Lemma 5.2 never sums over $D$; only the coefficient matrices $M$ are counted.

### 5.3 Fejér smoothing of grid sets
Let $F_L(t)=\sum_{|\nu|\le L}(1-\frac{|\nu|}{L+1})e_\nu(t)\ge0$ be the Fejér kernel, with $\int F_L=1$.

**Lemma 5.4.**
(0) For an arc $I$ and $L\ge1$, $\|\chi_I-F_L*\chi_I\|_2^2\le\frac6{\pi^2(L+1)}$.

(a)–(c) Let $L\in\mathbb N$, let $B$ be a $k$-grid set, $D\in(\mathbb Z\setminus0)^K$, $E=E_{D,B}$, and
$\varphi(x)=(F_L^{\otimes K}*\chi_B)(Dx)$. Then:
- (a) $0\le\varphi\le1$;
- (b) $\hat\varphi(r)=0$ for $r\notin S_L(D)$;
- (c) $\psi:=\chi_E-\varphi$ satisfies $|\psi|\le1$ and $\|\psi\|_2\le K\bigl(\frac{6k}{\pi^2(L+1)}\bigr)^{1/2}$.

*Proof.* (0) The multiplier of $F_L$ is $(1-|\nu|/(L+1))_+$, and $|\hat\chi_I(\nu)|\le1/(\pi|\nu|)$ for $\nu\ne0$. So
$\|\chi_I-F_L*\chi_I\|^2\le\sum_{1\le|\nu|\le L}\frac{1}{\pi^2(L+1)^2}+\sum_{|\nu|>L}\frac1{\pi^2\nu^2}\le\frac2{\pi^2}\bigl(\frac1{L+1}+\frac1L\bigr)\le\frac6{\pi^2(L+1)}$.
(If $I=\mathbb T$, the error is $0$.)

(a) $F_L^{\otimes K}\ge0$ has integral $1$.

(b) $F_L^{\otimes K}*\chi_B=\sum_{\|\nu\|_\infty\le L}\prod_j(1-\frac{|\nu_j|}{L+1})\hat\chi_B(\nu)e_\nu$ is a trigonometric polynomial
on $\mathbb T^K$. Evaluated at $y=Dx$ it equals $\sum_\nu(\cdots)e_{\nu\cdot D}(x)$.

(c) Let $u^{(j)}_i=F_L*\chi_{I^{(j)}_i}\ge0$, so $\sum_iu^{(j)}_i=1$. Since convolution with a product kernel factorizes, for every $y$
we have $F_L^{\otimes K}*\chi_B(y)=\sum_{c\in\mathcal C}q_y(c)$ with $q_y(c)=\prod_ju^{(j)}_{c_j}(y_j)$, a probability vector on $[k]^K$.
Also $\chi_B(y)=1[c^*\in\mathcal C]$, where $c^*=c^*(y)$ is the cell containing $y$. Hence
$|\chi_B(y)-F_L^{\otimes K}*\chi_B(y)|\le1-q_y(c^*)=1-\prod_jp_j\le\sum_j(1-p_j)$ with $p_j=u^{(j)}_{c^*_j}(y_j)\in[0,1]$.

Put $e_j(t)=1-u^{(j)}_{c_j(t)}(t)$, where $c_j(t)$ is the arc containing $t$. Then
$e_j(t)^2=(\chi_{I_{c_j(t)}}(t)-u_{c_j(t)}(t))^2\le\sum_i(\chi_{I^{(j)}_i}-u^{(j)}_i)^2(t)$, so (0) gives
$\|e_j\|_2^2\le\frac{6k}{\pi^2(L+1)}$. Now $|\psi(x)|\le\sum_je_j(D_jx)$ pointwise, and $x\mapsto D_jx$ preserves $\mu$ because
$D_j\ne0$. Hence $\|\psi\|_2\le\sum_j\|e_j\|_2$. Finally $|\psi|\le1$ by (a). $\square$

### 5.4 Proof of Theorem 3
Let $n\ge n_0(q,\eta)$ from (T6), and fix a realization in $\Omega^G_n\cap\{\Lambda_q(A_n)\le C\}$. This event has probability at least
$1-\eta-3^K(3s)^{sK}n^{K+p-s\varepsilon}$ by (T6) and Lemma 5.2. Fix $m$, $D$, $k\le\kappa(m,n)$ with $k\ge1$, and a $k$-grid set $B$ with
$\mu(E)\ge m$, where $E=E_{D,B}$. Let $c=c_s(m)$ and $L=\lceil k\Gamma(m)\rceil$, so $1\le L\le W_n$ and $L+1\ge k\Gamma(m)$. Lemma 5.4(c)
gives
$$\|\psi\|_2^2\le\frac{6kK^2}{\pi^2(L+1)}\le\frac{6K^2}{\pi^2\Gamma(m)}\le\min\Bigl\{\Bigl(\frac c{4s}\Bigr)^2,\Bigl(\frac c{4C^2}\Bigr)^r\Bigr\}.$$
Let $\Lambda_1,\dots,\Lambda_t$ be the components of $\Gamma_{D,L}$; each has at most $s$ points by Lemma 5.3. Let $f\in L^2_{A_n}$ and
write $f=\sum_if_i$ with $f_i\in L^2_{\Lambda_i}$.

1. *Exact block structure.* For $\lambda\in\Lambda_i$, $\lambda'\in\Lambda_{i'}$ with $i\ne i'$ we have $\lambda'-\lambda\notin S_L(D)$,
   so $\int\varphi e_\lambda\overline{e_{\lambda'}}=\hat\varphi(\lambda'-\lambda)=0$ by Lemma 5.4(b). Hence
   $\int\varphi|f|^2=\sum_i\int\varphi|f_i|^2$.
2. *Clusters.* By (T1) and $\|f_i\|_\infty^2\le|\Lambda_i|\,\|f_i\|^2\le s\|f_i\|^2$,
   $\int\varphi|f_i|^2=\int_E|f_i|^2-\int\psi|f_i|^2\ge(c-s\|\psi\|_1)\|f_i\|^2\ge(c-s\|\psi\|_2)\|f_i\|^2\ge\frac34c\|f_i\|^2$.
3. *Error.* By Hölder, $|\psi|\le1$ and $r>2$,
   $|\int\psi|f|^2|\le\|\psi\|_r\|f\|_q^2\le\|\psi\|_2^{2/r}C^2\|f\|^2\le\frac c4\|f\|^2$.

So $\int_E|f|^2=\int\varphi|f|^2+\int\psi|f|^2\ge\frac c2\|f\|^2$, that is, $C(E,A_n)\le2/c_s(m)$. If $k\le(W_n-1)/\Gamma$, then
$\lceil k\Gamma\rceil\le W_n$; this gives the lower bound for $\kappa$, together with $W_n\ge n^{(1-p-\varepsilon)/K}/2$. $\square$

### Corollary 5.5 (R3 consequence, "B4′")
Fix $K,k\in\mathbb N$, and let $\mathcal B_{K,k}=\{E_{D,B}:D\in(\mathbb Z\setminus0)^K,\ B\text{ a }k\text{-grid set}\}$. For every
$\alpha\in(0,1)$ there are $F_\alpha:(0,1]\to(0,\infty)$ and $n_\alpha$ such that for $n\ge n_\alpha$, with probability at least $\alpha$,
$C(E,A_n)\le1/F_\alpha(\mu(E))$ for all $E\in\mathcal B_{K,k}$ with $\mu(E)>0$. That is, Question 1.1 restricted to $\mathcal B_{K,k}$
holds at every confidence level below one.

The paper's §11 test family (boxes $B=I_1\times I_2$, $D_1,D_2\le n$) is contained in $\mathcal B_{2,2}$: each $I_j$ and its
complement partition $\mathbb T$ into $2$ arcs. So the test family is settled positively, even for all $D\in(\mathbb Z\setminus0)^2$.

*Proof.* Take $\eta=(1-\alpha)/2$ in Theorem 3. Let $N^\natural(m)=\max(\{1\}\cup\{N_{n'}:\kappa(m,n')<k\})$, which is finite because
$\kappa(m,n')\to\infty$, and $F_\alpha(m)=\min\{c_s(m)/2,c_{N^\natural(m)}(m)\}$. On the event of Theorem 3, for $\mu(E)=m$: if
$k\le\kappa(m,n)$, use Theorem 3. Otherwise $N_n\le N^\natural(m)$, and (T1) gives $C\le1/c_{N^\natural(m)}(m)$. For $n\ge n_\alpha$ the
event has probability at least $1-\eta-o(1)\ge\alpha$. $\square$

### 5.6 Remarks on R3
- **Uniformity in $D$** is exactly Lemma 5.2. The only randomness used is two events: $\Omega^G_n$ (computed in the uniform model) and
  $\{\Lambda_q(A_n)\le C\}$. Everything else is deterministic on their intersection, so $m$, $D$ and $B$ may be chosen after $A_n$.
- **Confidence level.** The $1-\eta$ is forced only by the error term $\int\psi|f|^2$, which is controlled through $\Lambda_q$; this is
  as in the paper's Theorem 1.10. The cluster part holds with probability $1-o(1)$.
- **The value of $s$.** $s=\lfloor(K+p)/\varepsilon\rfloor+1$. As $\varepsilon\uparrow1-p$ this approaches the least $s$ with
  $s(1-p)>K+p$, i.e. $(s+1)(1-p)>K+1$. That is the threshold above which $(s+1)$-point patterns with $K+1$ free integer parameters
  (a point and $K$ generators) have vanishing expected count. I make no sharpness claim for R3.
- Theorem 3 with $K=1$ is a variant of Theorem 1.6 of the paper, which allows $\asymp c_s(m)n^{1-p-\varepsilon}/\log n$ arcs on one
  event of probability $1-o(1)$. Theorem 3 has the same $s$ and removes the $\log n$, but holds at confidence $1-\eta-o(1)$. (A union of
  $k$ arcs is a union of cells of a partition into at most $2k$ arcs.) For $K=1$ the paper's Theorem 1.10 has the better range
  $n^{2(1-p)-\varepsilon}$ at confidence $1-\eta$.

---

## 6. Numerical evidence (evidence only; code and outputs in `code_blind_B/`)

- **`selftest.py`.** The exact Toeplitz construction (`common.py`) for unions of arcs and rank-2 grid sets agrees with quadrature: the
  error is $8\cdot10^{-9}$ for cell sets and $1.5\cdot10^{-5}$ for Bohr sets. The latter is the expected midpoint-rule error at
  off-grid jumps.
- **`r1_fixed_sets.py` → `r1_fixed_sets.out`** (Proposition 3.8, with 12 samples for $p=0.6$ and 6 for $p=0.7$). Medians of
  $\lambda_{\min}(T^{A_n}_E)$ rise toward the predicted limit $\lambda_{s_1}(E)$:

  | $p$ | set | $\mu$ | $\lambda_{s_1}(E)$ | median, smallest $n$ | median, largest $n$ |
  |---|---|---|---|---|---|
  | 0.6 | arc $[0,\frac12)$ | 0.5 | 0.1817 | 0.156 ($n=500$) | 0.174 ($n=16000$; max 0.1814) |
  | 0.6 | 32 of 64 cells | 0.5 | 0.3045 | 0.242 | 0.273 |
  | 0.6 | 16 of 64 cells | 0.25 | 0.1225 | 0.048 | 0.089 |
  | 0.7 | arc $[0,\frac12)$ | 0.5 | 0.0498 (attained on $\{0,1,2\}$) | 0.033 ($n=1000$) | 0.048 ($n=32000$) |

  For the cell sets at $p=0.7$, $\lambda_3$ is computed only over $r\le300$, so it is an upper bound for the true infimum. Low
  outliers (for example $0.036$ at $p=0.6$, $n\le8000$) come from runs of length 3 in $A_n$. Their probability decays only like
  $n^{p-s_1(1-p)}=n^{-0.2}$, which matches the slow rate in Theorem 1. The norm $\|H_A\|$ with $\tau=0.03$ decreases slowly with $n$
  (from 0.10 to 0.07 for the 32-cell set).
- **`r3_bohr.py` → `r3_bohr.out`** ($p=0.6$, $n=1000,2000,4000,8000$; random $D$, $D$ aligned with 2-cubes
  $\{a,a+D_1,a+D_2,a+D_1+D_2\}\subset A_n$, and $D_1$ aligned with 3-term progressions). The two set shapes are cross sets
  $\mathbb T^2\setminus[h,1-h)^2$ and boxes $[-h,h)^2$, both grid sets.
  - Cross sets aligned with 2-cubes: $\lambda_{\min}$ has median $\approx7.6\cdot10^{-3}$ at $m=\frac14$ and $\approx7.7\cdot10^{-2}$ at
    $m=\frac12$, with no trend in $n$.
  - Boxes at $m=\frac14$ aligned with progressions: median $\approx2.5\cdot10^{-2}$, with occasional values $\approx10^{-3}$.
  - The smallest value, $1.9\cdot10^{-4}$, comes from the degenerate $D=(306,918)=(d,3d)$, where $E$ is a periodized arc of measure
    $\frac16$ aligned with a 3-term progression. This is the paper's periodized-arc mechanism.

  Sampling $D$ cannot find the worst $D$, so this is evidence only.
- **`lemma_checks.py` → `lemma_checks.out`.** Lemma 5.1 holds in 300 random cases: the ratio to $(2n+1)^{\mathrm{rank}}$ is at most 1,
  with equality attained. The pointwise bound $|\psi|\le\sum_je_j(D_j\cdot)$ holds up to $1.4\cdot10^{-15}$ in 40 random cases with
  $K\le3$, $k\le5$, $L\le59$, $|D_j|<40$. The $L^2$ bound of Lemma 5.4(c) holds with ratio at most $0.41$.

---

## 7. Self-audit: points a hostile reader should check
1. **Uniform model.** Lemma 3.2 and Lemma 5.2 use $\pi_{s+1}\le\delta^{s+1}$ in the uniform model directly. Lemma 3.6 uses the
   Bernoulli coupling only for the *increasing* event $\{\|H_A\|>t\}$; the cost is $e^{-N/4}$. The $\Lambda_q$ input (T6) is the
   paper's Lemma 7.3, which is stated for the uniform model.
2. **Independence in matrix Bernstein.** Conditioning on $\xi_J$ fixes $G$, and the summands indexed by $I$ are independent of
   $\xi_J$. The row-norm event $\mathcal R$ is $\xi_J$-measurable, and Bernstein's $R=\rho_0$ is used only on $\mathcal R$.
3. **Decoupling.** Lemma 3.3 uses only $Y=2\mathbb E_\eta[M_\eta+M_\eta^*]$, $\|M_\eta\|\le\|Y\|$ and Fubini. The maximum over the
   $2^n$ partitions is a maximum of probabilities, not a union bound.
4. **R1 constants.** $c_s(m)\le\frac12$; $\bar h\le17L^{3/2}/c$; the lower-order sum is at most $335L^2n^{-(1-p)/2}/c$; $n_0$ requires
   $n^{(1-p)/2}\ge4100L^2/c^2$. The bound is stated only for $n\ge n_0(p,s,m,B)$; $n_0$ depends on $m$ but not on $E$.
5. **R2 quantifiers.** The union bounds are over deterministic families. Sets with tiny measure are excluded by $m\ge n^{-\theta}$, and
   Proposition 4.5 shows this exclusion is necessary.
6. **R3 quantifiers.** $D$ is unrestricted (Lemma 5.2); $B$, $k$ and $m$ are arbitrary on the event; $L=\lceil k\Gamma(m)\rceil\le W_n$
   is the only coupling between $k$ and the event; the block structure in step 1 of §5.4 is exact, not approximate.
7. **Not checked against the written proofs**, since those files are forbidden on this pass.

## 8. Final verdict
- **R1 [proved]**: independent reconstruction with constants of the same form; the sharpness remark is [proved]; Proposition 3.8 is an
  additional [proved] limit statement.
- **R2 [proved]** for each fixed $m$, uniformly for $m\in[n^{-\theta},1]$, and as a positive answer to the restricted Question w.h.p.
  (Corollary 4.4). **[refuted]** in the literal reading "for all $m\in(0,1]$ at once with the bound $2/c_s(m)$" (Proposition 4.5).
- **R3 [proved]**, using Bourgain–Talagrand exactly as in the paper: Theorem 3 with $s=\lfloor(K+p)/\varepsilon\rfloor+1$ and
  $\kappa\gtrsim_{m,\eta}n^{(1-p-\varepsilon)/K}$, uniformly in $D\in(\mathbb Z\setminus0)^K$. The consequence (Corollary 5.5) and the
  test family are settled positively. The test family is in fact already settled with probability tending to one by R2
  (Corollary 4.4).
- **Level 2 reached.**
