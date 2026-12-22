Curated by Paata Ivanisvili

# Blind reconstruction A — problem N223 (slug lattice-lebesgue-general-2), level 1

**Input and disclosure.** Task received 07:24 PT, 22 December 2026. Opened: the rules file and `blind_statements_A.md` (md5 8afddfc8be82f6aba1dd889fe9c0de26). **`blind_hints_A.md` was not opened: level 1, no hints used.** No other file of the target folder, no sheet, no paper of this project on the subject and no git history was opened; from an automatic listing of changed files at the start of the session I knew only a few file names (one of them in `paper/lattice-lebesgue/`), no contents. A first version with complete proofs of all statements (Sections 1–5) was saved at 07:53 PT; later changes there are only corrections of wording and precision. The literature was searched after that (07:59–08:04 PT, Section 9); no search result showed text of a copy of this repository. Remarks 8.1–8.4 were found afterwards (08:00–08:15 PT), while comparing with the literature, and are not needed for the verdicts. Own numerics: `code_blind_A/`.

## 0. Verdicts

| Claim | Verdict | Remark |
|---|---|---|
| Lemma E | **VALID** | the proof gives $\ge\frac{1-10^{-7}}\pi\ln\frac76-\frac{13}{L_2}>0.048$; numerically $0.16$–$0.19$ |
| Theorem X | **VALID** | for quadrants even $\tau=0.0486$ is admissible |
| Theorem Y(a) | **VALID** | the proof gives any constant below $\frac{0.035}{16\ln^22}=0.0045$ |
| Theorem Y(b) | **VALID** | a second, very short proof gives $\liminf\ge\frac1{\pi^2}$ (8.1) |
| Corollary Z, disc version | **VALID** | from Y(a); but here a classical argument gives much more, $\ge cK^{-1/2}N^{1/2}(\ln N)^{-3/2}$ (8.2) |
| Corollary Z, corner version | **VALID** | from Y(b) |

No correction of the statements is needed. Suggestions for the presentation are in Section 8: a simpler proof and a better constant for Y(b); and a wider class of cusps in Corollary Z, for which the classical argument of 8.2 does not apply.

**Route.** (i) An exact formula for one-sided sums (Abel summation) gives Lemma E and the quadrant bound. (ii) Theorem X: a positive convolution kernel, overlap at most $2\cdot2=4$, and Cauchy–Schwarz on $D_{a,d}$. (iii) Y: about $\log_2^2N$ pairs for a corner, about $\frac14\log_2^2N$ pairs for a curved edge. In the curved case the model edge is the tangent at a point $\xi$ with $g'(\xi)\approx L_2/L_1$, and $\xi$ is chosen by **averaging the junk over $\xi$**; the slack $\frac56\le|\alpha|\frac{L_1}{L_2}\le\frac65$ is what makes room for the averaging. (iv) Corollary Z: the junk of the cusps is counted with (C1), (C2).

## 1. Notation and identities

$L_1=2^a$, $L_2=2^d$. We have $0\le\hat\beta\le1$, $\hat\beta(y)\le\frac{64}{\pi^2y^2}$, and Poisson summation (both sides are continuous and have the same Fourier coefficients) gives for $L\ge1$
$$P_L(\phi):=\sum_{m\in\mathbb Z}\hat\beta(m/L)e(m\phi)=L\sum_{j\in\mathbb Z}\beta(L(\phi-j))\ge0,\qquad\int_{\mathbb T}P_L=1,\qquad P_L(\phi)=0\text{ if }\|\phi\|\ge\tfrac1{8L}. \tag{1.1}$$
In particular $\sum_m\hat\beta(m/L)=P_L(0)=8L$. Let $c_0=8/\pi$ and $\omega_L(m)=\min(1,(c_0L/m)^2)$, so $w_{a,d}(m)\le\omega_{L_1}(m_1)\omega_{L_2}(m_2)$. For $L\ge2^{10}$:
$$\sum_m\omega_L(m)^2\le7L,\qquad\sum_{|m|\ge M}\omega_L(m)^2\le C\,L\,(L/M)^3\quad(M\ge1), \tag{1.2}$$
with an absolute $C$ (for $M\ge c_0L+1$ compare with $2\int_{M-1}^\infty(c_0L/x)^4dx$; for smaller $M$ use the first bound). Below $C$ denotes absolute constants, possibly different at each place.

**Lemma 1.** Let $L\ge1$, $n\in\mathbb Z$, $\|t\|>\frac1{8L}$, $\theta(s)=t-s/L$. Then
$$\sum_{m\ge n}\hat\beta(\tfrac mL)e(mt)=\int\beta(s)\frac{e(n\theta(s))}{1-e(\theta(s))}ds=\tfrac12\hat\beta(\tfrac nL)e(nt)+\tfrac i2\int\beta(s)e(n\theta(s))\cot(\pi\theta(s))ds .$$
*Proof.* The left side converges absolutely; by Abel's theorem it is the limit for $r\to1^-$ of $\sum_{m\ge n}\hat\beta(m/L)e(mt)r^{m-n}=\int\beta(s)\frac{e(n\theta)}{1-re(\theta)}ds$ (insert $\hat\beta(m/L)=\int\beta(s)e(-ms/L)ds$, geometric series). On $\operatorname{supp}\beta$, $\|\theta(s)\|\ge\|t\|-\frac1{8L}>0$, so $|1-re(\theta)|$ is bounded below uniformly in $r,s$ and dominated convergence applies. Finally $\frac1{1-e(\theta)}=\frac12+\frac i2\cot\pi\theta$ and $\int\beta(s)e(n(t-\frac sL))ds=e(nt)\hat\beta(\frac nL)$. $\square$

## 2. The model integrals

On $D_{a,d}$ write $t_i=u_i/L_i$ with $\frac12\le|u_i|<1$. Note $|S_a|=\frac1{L_1}$, $|S_d|=\frac1{L_2}$, $|D_{a,d}|=\frac1{L_1L_2}$.

**Lemma Q.** For a quadrant $S$ at $v$ and $a,d\ge14$: $\int_{D_{a,d}}|\sum_{k\in S}w_{a,d}(k-v)e(k\cdot t)|dt\ge0.0486$.

*Proof.* Let $g_L(t)=\sum_{m\ge0}\hat\beta(m/L)e(mt)$. The sum over the quadrant factorizes, with modulus $|g_{L_1}(\sigma_1t_1)||g_{L_2}(\sigma_2t_2)|$. By Lemma 1 with $n=0$ (the first term is the real number $\frac12$), $|g_L(t)|\ge|\operatorname{Im}g_L(t)|=\frac12|\int\beta(s)\cot(\pi(t-\frac sL))ds|$. For $2^{-a-1}\le t<2^{-a}$, $L=2^a$, the points $t-\frac sL$ lie in $(0,\frac12)$, where $\cot(\pi\cdot)$ is convex; $\beta$ is a probability density with mean $0$, so by Jensen $|g_L(t)|\ge\frac12\cot\pi t$. With $g_L(-t)=\overline{g_L(t)}$: $\int_{S_a}|g_{L_1}|\ge\int_{2^{-a-1}}^{2^{-a}}\cot(\pi t)dt=\frac1\pi\ln(2\cos(\pi2^{-a-1}))>0.2206$ for $a\ge14$. The square is $>0.0486$. $\square$

**Lemma E — proof.** *Reductions.* Complement: $\sum_{k\in\mathbb Z^2}w(k-v)e(k\cdot t)=e(v\cdot t)P_{L_1}(t_1)P_{L_2}(t_2)=0$ on $D_{a,d}$ by (1.1), so $S$ and $\mathbb Z^2\setminus S$ give the same modulus there. Sign of $\alpha$: the substitution $m_1\to-m_1$, $t_1\to-t_1$ preserves $\hat\beta$ and $D_{a,d}$, so let $\alpha>0$. Put $\alpha'=\alpha L_1/L_2\in[\frac56,\frac65]$, $m=k-v$ and
$$G(t)=\sum_{m_2\ge y_0+\alpha m_1}\hat\beta(\tfrac{m_1}{L_1})\hat\beta(\tfrac{m_2}{L_2})e(m\cdot t)\quad\text{(absolutely convergent)},\qquad n(m_1)=\lceil y_0+\alpha m_1\rceil .$$
Fix $t\in D_{a,d}$ and $\theta=\theta(s)=t_2-s/L_2$; then $\frac3{8L_2}\le|\theta|\le\frac9{8L_2}$ and $\theta$ has the sign of $t_2$. Lemma 1 in $m_2$, for each $m_1$, gives $G=A+B$ with
$$A=\tfrac12\sum_{m_1}\hat\beta(\tfrac{m_1}{L_1})\hat\beta(\tfrac{n(m_1)}{L_2})e(m_1t_1+n(m_1)t_2),\qquad B=\tfrac i2\int\beta(s)\cot(\pi\theta)\sum_{m_1}\hat\beta(\tfrac{m_1}{L_1})e(m_1t_1+n(m_1)\theta)ds .$$
*Errors.* (i) $|A|\le\frac12\cdot8L_1=4L_1$. (ii) $n(m_1)=y_0+\alpha m_1+r$ with $r\in[0,1)$. As $|\cot\pi\theta|\le\frac1{\pi|\theta|}$ and $|e(x)-1|\le2\pi|x|$, replacing $e(r\theta)$ by $1$ changes $B$ by at most $\frac12\cdot\frac1{\pi|\theta|}\cdot8L_1\cdot2\pi|\theta|=8L_1$. After this the sum over $m_1$ is $e(y_0\theta)P_{L_1}(t_1+\alpha\theta)$. (iii) Replacing $e(y_0\theta)$ by $1$ costs at most $|y_0|\int\beta(s)P_{L_1}(t_1+\alpha\theta(s))ds$, whose integral over $D_{a,d}$ is at most $|S_d|=\frac1{L_2}$. Since $|D_{a,d}|=\frac1{L_1L_2}$, the total error after integration over $D_{a,d}$ is at most $\frac{4+8+1}{L_2}=\frac{13}{L_2}$:
$$\int_{D_{a,d}}|G|\ge\int_{D_{a,d}}|B_1|-\frac{13}{L_2},\qquad B_1=\tfrac i2\int\beta(s)\cot(\pi\theta)P_{L_1}(t_1+\alpha\theta)ds .$$
*Main term.* The integrand of $B_1$ has constant sign, so $|B_1|=\frac12\int\beta|\cot\pi\theta|P_{L_1}(t_1+\alpha\theta)ds$. Since $\pi|\theta|\le2.2\cdot10^{-4}$, $|\cot\pi\theta|\ge\frac{1-10^{-7}}{\pi|\theta|}$. Since $|t_1|+|\alpha\theta|\le\frac{1+1.35}{L_1}<\frac12$, only the term $j=0$ of (1.1) is present: $P_{L_1}(t_1+\alpha\theta)=L_1\beta(u_1+\alpha'(u_2-s))$. With $dt=\frac{du}{L_1L_2}$ and $\frac1{|\theta|}=\frac{L_2}{|u_2-s|}$,
$$\int_{D_{a,d}}|B_1|\ge\frac{1-10^{-7}}{2\pi}\mathcal I(\alpha'),\quad\mathcal I(\alpha')=\int\beta(s)\int_{\frac12\le|u_2|<1}\frac1{|u_2-s|}\int_{\frac12\le|u_1|<1}\beta(u_1+\alpha'(u_2-s))du_1du_2ds .$$
The parts $u_2>0$ and $u_2<0$ are equal (substitute $(u,s)\to(-u,-s)$). For $u_2>0$ put $c=\alpha'(u_2-s)>0$; if $\frac58\le c\le\frac78$, the interval $[-1,-\frac12]$ of $u_1$ contains $-c+[-\frac18,\frac18]$ and the inner integral is $\ge1$. Since $\frac{du_2}{u_2-s}=\frac{dc}c$,
$$\mathcal I(\alpha')\ge2\int\beta(s)\ln^+\frac{\min(\frac78,\alpha'(1-s))}{\max(\frac58,\alpha'(\frac12-s))}ds\ge2\ln\tfrac76 ,$$
because for $|s|\le\frac18$, $\frac56\le\alpha'\le\frac65$ all four quotients are $\ge\frac76$: $\frac{7/8}{5/8}=\frac75$; $\alpha'(\frac12-s)\le\frac65\cdot\frac58=\frac34=\frac67\cdot\frac78$; $\alpha'(1-s)\ge\frac56\cdot\frac78=\frac76\cdot\frac58$; $\frac{1-s}{1/2-s}\ge\frac76\iff s\ge-\frac52$. Hence
$$\int_{D_{a,d}}|G|\ge\frac{1-10^{-7}}\pi\ln\frac76-\frac{13}{2^{14}}>0.04906-0.00080>0.048>0.035.\qquad\square$$

## 3. Theorem X — proof

Let $f=\sum_{k\in R}e(k\cdot t)$ and, for $(a,d)\in P$, $v=v_{a,d}$, $F_{a,d}(t)=\sum_{k\in R}w_{a,d}(k-v)e(k\cdot t)$. Then $F_{a,d}=f*\Psi$ with $\Psi(t)=\sum_kw_{a,d}(k-v)e(k\cdot t)=e(v\cdot t)P_{L_1}(t_1)P_{L_2}(t_2)$, so $|F_{a,d}|\le|f|*(P_{L_1}\otimes P_{L_2})$ and ($P_L$ is even)
$$\sum_{(a,d)\in P}\int_{D_{a,d}}|F_{a,d}|\le\int_{\mathbb T^2}|f(s)|\sum_{(a,d)\in P}(\mathbf 1_{S_a}*P_{2^a})(s_1)(\mathbf 1_{S_d}*P_{2^d})(s_2)ds\le4\|R\| .$$
Indeed $0\le\mathbf 1_{S_a}*P_{2^a}\le1$, and by (1.1) this function vanishes at $s_1$ unless $3\cdot2^{-a-3}<\|s_1\|<9\cdot2^{-a-3}$; for given $s_1$ the numbers $2^{-a-3}$ lie in an open interval whose endpoints have ratio $3<4$, so at most two $a$ occur. The same holds for $d$, so the sum over $P$ is at most $2\cdot2$.

Let $G_{a,d}=\sum_{k\in S_{a,d}}w_{a,d}(k-v)e(k\cdot t)$. By Cauchy–Schwarz and Parseval,
$$\int_{D_{a,d}}|F_{a,d}-G_{a,d}|\le|D_{a,d}|^{1/2}\Bigl(\sum_{k\in R\triangle S_{a,d}}w_{a,d}(k-v)^2\Bigr)^{1/2}=\delta_{a,d}(R\triangle S_{a,d},v)^{1/2}.$$
Hence $\int_{D_{a,d}}|F_{a,d}|\ge[\tau(S_{a,d})-\delta_{a,d}(R\triangle S_{a,d},v)^{1/2}]_+$ by Lemma Q and Lemma E. Sum over $P$ and divide by $4$. $\square$

## 4. Theorem Y — proof

$R=\mathbb Z^2\cap(NW+z)$ is finite. For $k\in\mathbb Z^2$ write $\frac{k-z}N=p_0+(\xi',\eta')$; let $T_N=\{k:|\xi'|,|\eta'|\le r_0\}$, $\Omega_N=\{k:\frac{k-z}N\in\Omega\}\subset T_N$. For $k\in T_N$: $k\in R\triangle\Omega_N\iff k\in J_{N,z}$. So for a model $S$ at $v$
$$L_1L_2\,\delta_{a,d}(R\triangle S,v)\le\underbrace{\sum_{k\notin T_N}w(k-v)^2}_{\Sigma_{\rm out}}+\underbrace{\sum_{k\in T_N\cap(\Omega_N\triangle S)}w(k-v)^2}_{\Sigma_{\rm geo}}+\underbrace{\sum_{k\in J_{N,z}}w(k-v)^2}_{\Sigma_J}. \tag{4.1}$$
By Theorem X it is enough to find many pairs with models for which $\delta\le10^{-4}$.

### 4.1. Part (b), the corner

Let $q=z+Np_0$, $v=(\lceil q_1\rceil,\lceil q_2\rceil)$, $S=\{k:k_1\ge v_1,k_2\ge v_2\}$. Since $k_i=q_i+N(\cdot)_i$ and $k_i\ge q_i\iff k_i\ge v_i$, we have $S\cap T_N=\Omega_N$: $\Sigma_{\rm geo}=0$. Let $\varepsilon,\epsilon_3\in(0,\frac18]$ be absolute constants fixed below, $s,L$ from the hypothesis for this $\varepsilon$, and
$$P_N=\{(a,d):\max(2^{14},L\ln^2N)\le2^a,2^d\le\epsilon_3Ns\},\qquad\#P_N\ge(\log_2N-2\log_2\ln N-C(\epsilon_3,s,L))^2 .$$
For $k\in\mathbb Z^2$ let $j_i(k)=\min\{j\ge0:|k_i-q_i|\le2^jL_i\}$.
- *$k\in J$ with $2^{j_i(k)}L_i\le Ns$, $i=1,2$.* The hypothesis with $\ell_i=2^{j_i}L_i/N\in[\frac{L\ln^2N}N,s]$ shows that at most $\varepsilon2^{j_1+j_2}L_1L_2$ such $k$ have $j_i(k)=j_i$. For them $|k_i-v_i|\ge2^{j_i-1}L_i-1$ if $j_i\ge1$, so $w(k-v)^2\le C2^{-4j_1-4j_2}$. The sum over $j_1,j_2\ge0$ is $\le C\varepsilon L_1L_2$.
- *All other $k\in J$ and all $k\notin T_N$* satisfy $|k_i-q_i|>\frac{Ns}2$ for some $i$ (if $k\notin T_N$, use $r_0\ge4s$). By (1.2) they contribute at most $CL_1L_2\bigl((\frac{L_1}{Ns})^3+(\frac{L_2}{Ns})^3\bigr)\le C\epsilon_3^3L_1L_2$.

So $\delta\le C(\varepsilon+\epsilon_3^3)\le10^{-4}$ for suitable absolute $\varepsilon,\epsilon_3$, and
$$\|R\|\ge\tfrac14(0.017-0.01)\,\#P_N=\frac{0.007}{4\ln^22}(1-o(1))\ln^2N\ge0.0036(1-o(1))\ln^2N ,$$
uniformly in $z$; this is $\ge10^{-3}\ln^2N$ for $N\ge N_0$. $\square$

### 4.2. Part (a), the curved edge

**Step 0 (reduction).** $g''$ is continuous without zeros, so it has a constant sign. The reflection $(x_1,x_2)\to(x_1,-x_2)$ preserves $\|\cdot\|$, maps $\mathbb Z^2\cap(NW+z)$ to a set of the same kind, and turns the hypothesis for $g$ into the hypothesis for $-g$ (with above and below exchanged). So let $\lambda\le g''\le\Lambda$. Then $\lambda\xi\le g'(\xi)\le\Lambda\xi$ and $0\le g(\xi)\le\frac\Lambda2\xi^2$ for $0\le\xi\le r_0$.

**Step 1 (parameters and pairs).** Let $\mu=\frac\lambda{5\Lambda}\le\frac15$. Fix $\epsilon_2\in(0,\frac1{12(1+\Lambda)}]$ and $\varepsilon>0$ (chosen in Step 6 in terms of $\lambda,\Lambda$ only). Take $s,L$ from the hypothesis for this $\varepsilon$; then $s'\in(0,s]$ with $1.2s'\le\frac{r_0}4$, $\Lambda(1.2s')^2\le\frac{r_0}4$, $\lambda s'\le\frac12$; then an integer $d_*\ge20$ with $2^{d_*}\ge L$ and $7\cdot2^{-d_*}\le10^{-5}$. Let $P_N$ be the set of pairs $(a,d)$, $a=d+j$, with
$$d\ge d_*,\qquad\Lambda N^{-1/2}\le2^{-j}\le\lambda s',\qquad\frac{\Lambda L_1^2}{NL_2}=\frac{\Lambda2^{d+2j}}N\le\epsilon_2 .$$
Then $j\ge1$, $a>d\ge20$. For fixed $j$ the admissible $d$ are all integers between $d_*$ and $\log_2N-2j-\log_2\frac\Lambda{\epsilon_2}$, and $j$ runs over all integers between $\log_2\frac1{\lambda s'}$ and $\frac12\log_2N-\log_2\Lambda$. Summing, $\#P_N\ge\frac14\log_2^2N-C'\log_2N$, with $C'$ depending on the parameters but not on $N$, $z$.

**Step 2 (models).** Fix $(a,d)\in P_N$, $\rho=2^{-j}=\frac{L_2}{L_1}$. Let $g'(\xi_0)=\rho$; by Step 0, $\xi_0\in[\frac\rho\Lambda,\frac\rho\lambda]\subset[N^{-1/2},s']$. On $I_0=[\xi_0,(1+\mu)\xi_0]$ we have $\rho\le g'\le\rho+\Lambda\mu\xi_0\le\frac65\rho$. Moreover
$$\frac{L_1}{Nr_0}\le\frac{L_1}{N\xi_0}\le\frac{\Lambda L_1^2}{NL_2}\le\epsilon_2,\qquad\frac{N\xi_0^2}{L_2}\ge\frac{NL_2}{\Lambda^2L_1^2}\ge\frac1{\Lambda\epsilon_2}\ge12 . \tag{4.2}$$
For $\xi\in I_0$ put $q=z+N(p_0+(\xi,g(\xi)))$, $\alpha=g'(\xi)$, $v_1=\lfloor q_1\rfloor$, $v_2=\lfloor q_2-\alpha(q_1-v_1)\rfloor$, $y_0=q_2-v_2-\alpha(q_1-v_1)\in[0,1)$, and let $S(\xi)$ be $\{k:k_2-v_2\ge y_0+\alpha(k_1-v_1)\}$ if $\Omega$ is above the graph, its complement if $\Omega$ is below. Since $\alpha\frac{L_1}{L_2}\in[1,\frac65]$, this is a matched edge at $v(\xi)$. By the choice of $y_0$, the inequality is $k_2-q_2\ge\alpha(k_1-q_1)$, that is $\eta'\ge\ell_\xi(\xi'):=g(\xi)+g'(\xi)(\xi'-\xi)$: the boundary line is the tangent at $\xi$.

**Step 3 ($\Sigma_{\rm out}$).** As $\xi\le1.2s'\le\frac{r_0}4$ and $0\le g(\xi)\le\frac{r_0}8$, a point $k\notin T_N$ has $|k_i-v_i|\ge\frac{Nr_0}2$ for some $i$ ($N$ large). By (1.2) and (4.2), $\Sigma_{\rm out}\le C\epsilon_2^3L_1L_2$ for every $\xi\in I_0$.

**Step 4 ($\Sigma_{\rm geo}$).** By convexity and Taylor's formula $0\le g(\xi')-\ell_\xi(\xi')\le\frac\Lambda2(\xi'-\xi)^2$. So $T_N\cap(\Omega_N\triangle S(\xi))$ lies in $\{\ell_\xi(\xi')\le\eta'\le g(\xi')\}$, and in the column $k_1=v_1+m_1$ it has at most $\frac\Lambda{2N}(|m_1|+1)^2+1$ points, because $N|\xi'-\xi|=|k_1-q_1|\le|m_1|+1$. As $\sum_{m}\omega_{L_1}(m)^2(|m|+1)^2\le CL_1^3$,
$$\Sigma_{\rm geo}\le\frac{C\Lambda L_1^3}N+7L_1\le(C\epsilon_2+7\cdot2^{-d_*})L_1L_2\qquad\text{for every }\xi\in I_0.$$

**Step 5 ($\Sigma_J$, averaged over $\xi\in I_0$).** For $k\in T_N$ let $\Delta_k=N(\eta'-g(\xi'))$, the signed vertical distance (in lattice units) to the dilated curve. Let $\xi\in I_0$, $m=k-v(\xi)$ and $\gamma=N(g-\ell_\xi)(\xi')$. From $k_2-q_2=N(\eta'-g(\xi))=\Delta_k+\gamma+\alpha(k_1-q_1)$ and $q_2-v_2=y_0+\alpha(q_1-v_1)$,
$$m_2=\Delta_k+\alpha m_1+\gamma+y_0,\qquad0\le\gamma\le\tfrac\Lambda{2N}(|m_1|+1)^2,\quad0\le y_0<1. \tag{4.3}$$
Let $H=\min(\frac{3L_2}{\epsilon_2},\frac{N\xi_0^2}2)$ and $D_k=\min(|\Delta_k|,H)$. *Claim:* for $N\ge\Lambda$,
$$\text{either }|m_1|\ge\frac{D_kL_1}{5L_2},\quad\text{or }|m_2|\ge\tfrac12|\Delta_k|-2 . \tag{4.4}$$
Indeed let $|m_1|<\frac{D_k}{4\alpha}$ (if this fails, the first alternative holds, as $\alpha\le\frac{6L_2}{5L_1}$). Then $\alpha|m_1|\le\frac{|\Delta_k|}4$, and with $(|m_1|+1)^2\le2m_1^2+2$, $\alpha\ge\frac{L_2}{L_1}$: $\gamma\le\frac\Lambda N\cdot\frac{D_k^2L_1^2}{16L_2^2}+\frac\Lambda N\le\frac{\epsilon_2D_k}{16L_2}D_k+1\le\frac3{16}|\Delta_k|+1$. So $|m_2|\ge(1-\frac14-\frac3{16})|\Delta_k|-2$.

For each integer $n$ the set $\{\xi\in I_0:v_1(\xi)=n\}$ is an interval of length at most $\frac1N$. Hence for every $k$
$$\int_{I_0}w(k-v(\xi))^2d\xi\le\frac1N\sum_{n\in\mathbb Z}\omega_{L_1}(k_1-n)^2\sup_{\xi\in I_0,\,v_1(\xi)=n}\omega_{L_2}(k_2-v_2(\xi))^2 . \tag{4.5}$$

*Near junk:* $k\in J$, $\frac{\xi_0}8\le\xi'\le8\xi_0$, $|\Delta_k|\le H$. Let $\mathcal C_0$ be the class $|\Delta_k|\le L_2$ and $\mathcal C_i$, $i\ge1$, the class $2^{i-1}L_2<|\Delta_k|\le2^iL_2$. Then $\int_{I_0}w(k-v(\xi))^2d\xi\le\frac{CL_1}N2^{-3i}$ for $k\in\mathcal C_i$: for $i=0$ use $\omega_{L_2}\le1$ and (1.2) in (4.5); for $i\ge1$ the $n$ with $|k_1-n|\ge\frac{D_kL_1}{5L_2}\ge\frac{2^{i-1}L_1}5$ contribute at most $\frac1N\cdot CL_12^{-3i}$ by (1.2), and for all other $n$ (4.4) gives $|k_2-v_2(\xi)|\ge2^{i-2}L_2-2$, so the supremum in (4.5) is at most $C2^{-4i}$. The class $\mathcal C_i$ (if not empty) is counted by the hypothesis with $x=\xi_0\in[N^{-1/2},s]$, $h=2^iL_2/N$: here $h\ge\frac LN$ because $L_2\ge2^{d_*}\ge L$, and $h\le\xi_0^2$ because $2^iL_2\le2H\le N\xi_0^2$ for $i\ge1$ and $L_2\le N\xi_0^2$ by (4.2). So $\#\mathcal C_i\le\varepsilon N\xi_02^iL_2$, and
$$\int_{I_0}\sum_{k\text{ near}}w(k-v(\xi))^2d\xi\le\sum_{i\ge0}\varepsilon N\xi_02^iL_2\cdot\frac{CL_1}N2^{-3i}\le C\varepsilon\,\xi_0L_1L_2=\frac{C\varepsilon}\mu|I_0|L_1L_2 .$$
*Far points:* all $k\in T_N$ with $\frac{\xi_0}8\le\xi'\le8\xi_0$, $|\Delta_k|>H$. Here $D_k=H$, so by (4.4) and (1.2), for every $\xi\in I_0$, $\sum w(k-v(\xi))^2\le CL_1L_2(\frac{L_2}H)^3\le C(1+\Lambda)^3\epsilon_2^3L_1L_2$, since $\frac{L_2}H\le\max(\frac{\epsilon_2}3,2\Lambda\epsilon_2)$ by (4.2).
*Points with $\xi'\notin[\frac{\xi_0}8,8\xi_0]$:* $|\xi'-\xi|\ge\frac78\xi_0$ for all $\xi\in I_0$, so $|m_1|\ge\frac78N\xi_0-1\ge\frac12N\xi_0$, and for every $\xi$ the sum is $\le CL_1L_2(\frac{L_1}{N\xi_0})^3\le C\epsilon_2^3L_1L_2$.

$v(\cdot)$ is a Borel function and $J$ is finite, so there is $\xi^*\in I_0$ with
$$\Sigma_J(\xi^*)\le\frac1{|I_0|}\int_{I_0}\Sigma_J(\xi)d\xi\le C\Bigl(\frac\varepsilon\mu+(1+\Lambda)^3\epsilon_2^3\Bigr)L_1L_2 .$$

**Step 6 (conclusion).** With the model $S(\xi^*)$ at $v(\xi^*)$: $\delta\le C\bigl(\epsilon_2+(1+\Lambda)^3\epsilon_2^3+\frac{\Lambda\varepsilon}\lambda\bigr)+10^{-5}\le10^{-4}$, if first $\epsilon_2$ and then $\varepsilon$ are chosen small in terms of $\lambda,\Lambda$. (Order of choice: $\epsilon_2,\varepsilon$; $s,L$; $s',d_*$; $N_0$. Nothing depends on $z$.) By Theorem X,
$$\|R\|\ge\tfrac14(0.035-0.01)\bigl(\tfrac14\log_2^2N-C'\log_2N\bigr)\ge0.0032\ln^2N-C''\ln N\ge10^{-3}\ln^2N\qquad(N\ge N_0).\qquad\square$$

*Why averaging.* The hypothesis controls the junk only in strips $B(x,h)$ of length $\sim Nx\gg L_1$. All of it could sit next to one prescribed point $v$; but not next to most of the $\gtrsim\mu N\xi_0/L_1$ separated positions $v(\xi)$, $\xi\in I_0$.

## 5. Corollary Z — proof

### 5.1. Disc version

Use Y(a) with $p_0=(0,1)$, $r_0=\frac12$, $g(\xi)=\sqrt{1-\xi^2}-1$: $g(0)=g'(0)=0$, $1\le|g''|=(1-\xi^2)^{-3/2}\le(\frac43)^{3/2}$, $Q_0=Q_*$, $\Omega=\{\eta<g(\xi)\}=D\cap Q_*$ (points of $Q_*$ have positive second coordinate). As $W_0\triangle D\subset\bigcup_i\overline{C_i}$, the junk region $Q_*\cap(W\triangle\Omega)$ lies in $\bigcup_i\overline{C_i}$.

*Facts on $\overline{C_i}$.* $\varphi$ is increasing; $\overline{C_i}$ lies over $|\xi-x_i|\le\varphi(h_i)$; its points have second coordinate $y$ with $\epsilon_i(y-Y_i)\in[0,h_i]$; over this interval $|\sqrt{1-\xi^2}-Y_i|\le0.27\varphi(h_i)$. By (C2), $\varphi(h_i)\le\varphi(|x_i|)\le e^{-4}|x_i|$.

Fix $\varepsilon>0$. Let $N\ge L$, $N^{-1/2}\le x\le s$, $\frac LN\le h\le x^2$. If $\overline{C_i}$ meets $B(x,h)$, then $x_i\in I':=[\frac x9,9x]$ and so $h_i\le9x$. We count the $k$ with $\frac{k-z}N\in B(x,h)\cap\bigcup\overline{C_i}$.

1. *Cusps with $h_i<\frac1N$* (there may be infinitely many): all their points are within vertical distance $\frac2N$ of the circle. This gives at most $5$ points per column, together at most $5(8Nx+1)\le45Nx$.
2. *Cusps with $h_i\ge\frac1N$.* $\overline{C_i}$ meets at most $2N\varphi(h_i)+1$ columns, and in each column has at most $N\min(h_i,2h)+1\le4N\min(h_i,h)$ points in the strip. By (C1), the number of these cusps with $h_i\in[2^{-n-1},2^{-n})$ is at most $K(18x2^n+n+2)$. Here $2^{-n}>\frac1N$ and $2^{-n}\le18x$.
 - The term $1$ (columns): $\sum_i4N\min(h_i,h)\le4KN\sum_{0\le n<\log_2N}(18x2^n+n+2)\min(2^{-n},h)\le4KN\bigl[18x(\log_2(Nh)+3)+h(\log_2N+4)^2\bigr]$.
 - The term $2N\varphi(h_i)$: $\sum_i8N^2\varphi(h_i)\min(h_i,h)\le8N^2h\sum_{2^{-n}\le18x}K(18x2^n+n+2)2^{-n}e^{-2^n}\le8N^2h\cdot36Kx\bigl(\log_2\tfrac1{18x}+4\bigr)e^{-1/(18x)}$.

Each of the three totals is at most $\frac\varepsilon4N^2xh$ if: $L\ge\frac{180}\varepsilon$; $576K(\log_2u+3)\le\varepsilon u$ for $u\ge L$ (used for $u=Nh$); $32K(\log_2N+4)^2\le\varepsilon N^{1/2}$ for $N\ge L$ (used with $Nx\ge N^{1/2}$); and $s\le\frac1{128}$ is so small that $288K(\log_2\frac1{18x}+4)e^{-1/(18x)}\le\frac\varepsilon4$ for $x\le s$. So the hypothesis of Y(a) holds and Y(a) gives (N) with $10^{-3}$. $\square$

### 5.2. Corner version

Use Y(b) with $p_0=0$, $r_0=\frac12$; $\Omega=[0,1]^2\cap Q_0=[0,\frac12]^2$, and the junk region lies in the union of the closed cusps. (Another convention for the boundary changes at most the lattice points on the two lines $\xi'=0$, $\eta'=0$: at most $2N\ell_1+2N\ell_2+2$ points in the box, which is covered below.) Let $\frac{L\ln^2N}N\le\ell_1,\ell_2\le s\le\frac18$. By symmetry consider the vertical cusps. If $\overline{C_i}$ meets the box $|\xi'|\le\ell_1$, $|\eta'|\le\ell_2$, then $x_i\le1.02\ell_1$, $h_i\le1.02\ell_1$. As in 5.1 the number of lattice points is at most
$$5(2N\ell_1+1)+4KN\bigl[2.04\ell_1(\log_2(N\ell_2)+3)+\ell_2(\log_2N+4)^2\bigr]+CKN^2\ell_1\ell_2\bigl(\log_2\tfrac1{\ell_1}+4\bigr)e^{-1/(2.04\ell_1)} .$$
Every term is $\le\frac\varepsilon{10}N^2\ell_1\ell_2$ if $L$ is large (use $N\ell_2\ge L$ for the first two terms and $N\ell_1\ge L\ln^2N$ for the third) and $s$ is small (fourth term). So Y(b) applies. $\square$

The third term comes from the summand $\log_2\frac2s$ of (C1), i.e. from cusps that accumulate at the corner; this is the only place where the lower limit $\frac{L\ln^2N}N$ (instead of $\frac LN$) is used.

## 6. Special and degenerate cases

- $R=\emptyset$: $\|R\|=0$. Here $\delta\approx(\frac83)^2$ for a quadrant and $\approx\frac12(\frac{16}3)^2$ for an edge, so $\delta^{1/2}>2.6\gg\tau$ and Theorem X gives $0$, as it must. The same happens for fixed $R$ and $a$ or $d\to\infty$.
- $W=[0,1]^2$: the exact order is $\frac{16}{\pi^4}\ln^2N=0.164\ln^2N$; consistent with $10^{-3}$ and with $\frac1{\pi^2}=0.101$ of 8.1.
- $J=\emptyset$ in Y(a): the true order is at least $N^{1/2}$ (known, Section 9); Y(a) is of interest only because of the junk.
- $W$ is arbitrary, even non-measurable, outside $Q_0$; only finiteness of $R$ is used. For $W=\mathbb Q^2\cap[0,1]^2$, (N) is false ($N$ rational and $z$ with irrational coordinates: $R=\emptyset$), and the hypothesis of Y fails, as it must.
- The lower limit $h\ge\frac LN$ in Y(a) cannot be replaced by $h\ge\frac1N$ in the application: for dyadic bases and heights, $N=2^m$, $z=0$, the ratio count$/(N^2xh)$ is $1.68$ for $Nh=1$ and decays like $\frac{\log_2(Nh)}{Nh}$ (`check_chain.out`).
- Corollary Z is not void: $x_i=r2^{-n}$ ($r$ odd, $n\ge3$), $h_i=2^{-n}/16$ satisfies (C1), (C2); the bases are dense in the arc, so no piece of $\partial W$ near $(0,1)$ is a smooth curve.

## 7. Numerics (evidence only)

- `check_models.py/.out`: Lemma 1 against direct sums (error $\le2\cdot10^{-7}$); quadrant $0.2219$ per factor, product $0.0492$; matched edge for $(L_1,L_2)=(64,64),(128,32)$, $\alpha'=\frac56,1,\frac65$, $y_0=0,0.7$: $0.1616,0.1939,0.1616$, equal to $\mathcal I(\alpha')/(2\pi)$.
- `check_chain.py/.out`: the disc with $N=2^{30}$, random $z$, $v$ at the tangency point of slope $-L_2/L_1$: $\int_{D_{a,d}}|F_{a,d}|=0.194$ for nine pairs, as for the model; $\delta\le1.3\cdot10^{-3}$; the integral is $0.015$ for slope ratio $2$ or $\frac12$ and $0.0000$ for $3$, $4$, $\frac14$ (matching is necessary). Counts for the dense dyadic cusps.
- `check_dual.py/.out`: inequality (8.1) for $60$ sets and all $v$ (largest ratio $0.26$); the disc with and without the dyadic cusps, $N=64,\dots,1024$: norm$/\sqrt N$ between $1.99$ and $2.09$ in all cases (compare 8.2).

## 8. Remarks for the coordinator (with proofs; not needed for the verdicts)

### 8.1. Y(b) in ten lines, with the constant $1/\pi^2$

**Proposition.** Under the hypothesis of Y(b), $\liminf_{N\to\infty}\inf_z\|\mathbb Z^2\cap(NW+z)\|/\ln^2N\ge\frac1{\pi^2}$. The count is needed only for $N^{-1+\tau(N)}\le\ell_1,\ell_2\le s$, where $\tau(N)\to0$ as $N\to\infty$ ($\tau$ may depend on $\varepsilon$; in Y(b), $N^{\tau(N)}=L\ln^2N$).

*Proof.* We may assume $N^{\tau(N)}\to\infty$. Let $\sigma(t)=\frac12-t$ on $(0,1)$, $1$-periodic: $|\sigma|\le\frac12$, $\hat\sigma(0)=0$, $\hat\sigma(n)=\frac1{2\pi in}$. Pairing $\sum_{k\in R}e(k\cdot t)$ with $e(v\cdot t)\sigma(t_1)\sigma(t_2)$ gives for every finite $R$ and every $v\in\mathbb Z^2$
$$\|R\|\ge\frac1{\pi^2}\Bigl|\sum_{k\in R,\ k_1\ne v_1,k_2\ne v_2}\frac1{(k_1-v_1)(k_2-v_2)}\Bigr| . \tag{8.1}$$
Take $R,q,v$ as in 4.1 and $m=k-v$. The points of $\Omega_N$ give $\bigl(\sum_{1\le m\le Nr_0-1}\frac1m\bigr)^2=\ln^2N-O(\ln N)$, up to $O(\ln N)$ for the last row and column. The points of $R\setminus T_N$, and the $k\in J$ with $|k_i-q_i|>\frac{Ns}2$ for some $i$, give $O(\ln N)$, because then $\frac{Ns}2-1\le|m_i|\le C_WN$ for this $i$ and $\sum\frac1{|m_i|}=O(1)$. The $k\in J$ with $|k_i-q_i|\le N^{\tau(N)}$ for some $i$ give at most $C(\tau(N)\ln N+1)\ln N=o(\ln^2N)$. The remaining $k\in J$ are covered by at most $(\log_2N+1)^2$ sets $\frac{\ell_i}2<|(\frac{k-z}N-p_0)_i|\le\ell_i$, $i=1,2$, with $\ell_i\in\{2^{-j}s:j\ge0\}$ and $\ell_i\ge N^{-1+\tau(N)}$; each contains at most $\varepsilon N^2\ell_1\ell_2$ of them, and there $|m_i|\ge\frac{N\ell_i}2-1\ge\frac{N\ell_i}4$. So together they give at most $16\varepsilon(\log_2N+1)^2$. All bounds are uniform in $z$. Hence the $\liminf$ is at least $\frac1{\pi^2}(1-\frac{16\varepsilon}{\ln^22})$ for every $\varepsilon>0$. $\square$

So the corner version of Corollary Z also holds with every constant below $\frac1{\pi^2}$. One sees that for (N) with some constant much less is needed: $\limsup_N\sup_z\frac1{\ln^2N}\sum_{k\in J,\,m_1m_2\ne0}\frac1{|m_1m_2|}<1$. (8.1) is the test function of Hardy's inequality in each variable.

### 8.2. In the disc version of Corollary Z the norm is almost $N^{1/2}$

**Proposition.** In the disc version there are an absolute $c>0$ and $N_1(K)$ with $\|\mathbb Z^2\cap(NW+z)\|\ge cK^{-1/2}N^{1/2}(\ln N)^{-3/2}$ for $N\ge N_1(K)$ and all $z$.

*Proof.* Let $\delta=\frac1{4\ln N}$, $M=\delta N$, $p_0=(0,1)$, $q=z+Np_0$, $\chi\in C_c^\infty(\mathbb R^2)$, $0\le\chi\le1$, $\chi=1$ on $|y|\le1$, $\chi=0$ for $|y|\ge2$; $R=\mathbb Z^2\cap(NW+z)$, $A=\mathbb Z^2\cap(ND+z)$, $F=\sum_{k\in R}\chi(\frac{k-q}M)e(k\cdot t)$, $F_0$ the same sum over $A$.
(1) By Poisson summation $\sum_k\chi(\frac{k-q}M)e(k\cdot t)$ has $L^1(\mathbb T^2)$ norm $\le\|\hat\chi\|_1$, so $\|F\|_1\le C\|R\|$.
(2) If $|k-q|<2M$ and $k\in R\triangle A$, then $\frac{k-z}N\in\overline{C_i}$ for some $i$ with $|x_i|\le2.1\delta$, so $h_i\le2.1\delta$ and $N\varphi(h_i)\le2.1\delta N^{1-4/2.1}<\frac14$: $\overline{C_i}$ meets at most one lattice column. As in 5.1 the number of these $k$ is at most $5(4M+1)+\sum_{h_i\ge1/N}2Nh_i\le CKM\ln N$ (use (C1) with $|I'|=4.2\delta$). So $\|F-F_0\|_2\le C(KM\ln N)^{1/2}$.
(3) Let $g=\chi(\frac{\cdot-q}M)\mathbf 1_{ND+z}$ on $\mathbb R^2$, $I(t)=\int g(x)e(x\cdot t)dx$, $\Pi(t)=\int_{[-\frac12,\frac12]^2}e(x\cdot t)dx$, $|\Pi|\le1$, and let $[x]$ be the lattice point nearest to $x$. Then $\Pi F_0-I$ is the Fourier integral of $g([x])-g(x)$, which is $\le1$ on a set of measure $CM$ (points at distance $\le1$ from the arc) and $\le\frac CM$ on a set of measure $CM^2$. So for every measurable $E\subset[-\frac12,\frac12]^2$: $\int_E|F|\ge\int_E|\Pi F|\ge\int_E|I|-C|E|^{1/2}(KM\ln N)^{1/2}$.
(4) Let $T\ge1$, $\omega=(\sin\theta_0,\cos\theta_0)$, $|\theta_0|\le\frac\delta4$, $g_0(y)=\chi(\frac{y-p_0}\delta)$. From $e(T\omega\cdot y)=\frac1{2\pi iT}\nabla\cdot(\omega e(T\omega\cdot y))$,
$$\int_Dg_0e(T\omega\cdot y)dy=\frac1{2\pi iT}\Bigl[\int_{\partial D}g_0(\omega\cdot n)e(T\omega\cdot y)d\sigma-\int_D(\omega\cdot\nabla g_0)e(T\omega\cdot y)dy\Bigr].$$
On $\partial D$, $y=(\sin\theta,\cos\theta)$, the first integral is $\int a(\theta)e(T\cos(\theta-\theta_0))d\theta$ with a bump $a$ of width $\delta$, $a(\theta_0)=1$; stationary phase (scale $\theta-\theta_0=\delta u$, large parameter $T\delta^2$) gives modulus $T^{-1/2}(1+O(\frac1{T\delta^2}))$. In the second one use the identity once more: the boundary part has $|\theta|\ge\delta$, where the phase has derivative $\ge cT\delta$, and is $O(\frac1{T\delta^2})$; the interior part is $O(1)$; so the second integral is $O(\frac1T)$. Hence the modulus is $\ge\frac1{4\pi T^{3/2}}$ if $T\delta^2\ge C$. By scaling, $|I(t)|\ge\frac{N^{1/2}}{4\pi|t|^{3/2}}$ if $N|t|\delta^2\ge C$ and the angle between $t$ and the vertical is $\le\frac\delta4$.
(5) Let $\kappa=\frac{c_5}{K\ln N}$, $E=\{\frac\kappa2\le|t|\le\kappa,\ \text{angle}\le\frac\delta4\}$, $|E|=\frac3{16}\kappa^2\delta$. Then $\int_E|I|\ge c\kappa^{1/2}\delta N^{1/2}$ and the error in (3) is $\le C\kappa\delta(KN\ln N)^{1/2}=Cc_5^{1/2}\kappa^{1/2}\delta N^{1/2}$, at most half of the main term if $c_5$ is small. So $\|R\|\ge c\kappa^{1/2}\delta N^{1/2}$. $\square$

This is the classical scheme for curved boundaries (localize; $L^2$ bound for the error; stationary phase). It works because $\varphi(t)=te^{-1/t}$ is so thin that in a neighbourhood of size $\frac c{\ln N}$ every cusp is thinner than one lattice column. **So the disc version is true but is not a good illustration of Y(a).**

### 8.3. A better illustration: fat cusps

**Proposition.** Corollary Z (both versions) holds, with the same proof, for every non-decreasing $\varphi>0$ on $(0,\frac1{64}]$ with $\varphi(t)\le\frac t9$ for which $\rho^*(t)=\sup_{0<u\le t}\frac{\varphi(u)}u$ satisfies $\sum_{n\ge6}\rho^*(2^{-n})<\infty$; for example $\varphi(t)=\min(\frac t9,t(\ln\frac1t)^{-1-\nu})$, $\nu>0$.

*Proof.* In 5.1 only the last term changes. A cusp that meets $B(x,h)$ still has $x_i\in[\frac x9,9x]$, because $\varphi(h_i)\le\frac{h_i}9\le\frac{|x_i|}9$. With $2^{-n_0}\le18x$, $n_0$ minimal, the term is at most $8N^2hK\bigl[18x\sum_{n\ge n_0}\rho^*(2^{-n})+\sum_{n\ge n_0}(n+2)2^{-n}\rho^*(2^{-n})\bigr]\le CKN^2xh\bigl[\sum_{n\ge n_0}\rho^*(2^{-n})+(n_0+2)\rho^*(2^{-n_0})\bigr]$. Both terms in the bracket tend to $0$ as $x\to0$, the second because $\frac{n_0}2\rho^*(2^{-n_0})\le\sum_{n_0/2\le n\le n_0}\rho^*(2^{-n})$. The corner is the same with $x_i\le1.13\ell_1$. $\square$

For $\varphi(t)=t(\ln\frac1t)^{-1-\nu}$ the argument of 8.2 breaks down: at every scale $\delta$ the junk near $p_0$ can have a proportion of the area that decays only like a power of $\ln\frac1\delta$, instead of $O(KM\ln N)$ points, and then (heuristically) the same computation gives only a small power of $\ln\frac1\delta$ per dyadic scale $\delta$, for small $\nu$ less than $\ln^2N$ in total. I suggest to state Corollary Z for this class.

### 8.4. A dual form of Theorem X (sketch, not used)

The sets $D_{a,d}$ are disjoint, so with a fixed smooth even bump $\psi$, $0\le\psi\le1$, supported in $\frac12\le|u|\le1$, the function $\Phi=\sum_Pc_{a,d}e(v_{a,d}\cdot t)\psi(L_1t_1)\psi(L_2t_2)\operatorname{sgn}(t_2)$ (for quadrants with $\operatorname{sgn}(t_1)\operatorname{sgn}(t_2)$), $|c_{a,d}|=1$, has $|\Phi|\le1$. Pairing gives $\|R\|\ge\sum_P(c-C\delta'_{a,d})_+$, where $\delta'$ is the normalized count of $R\triangle S$ with a rapidly decaying weight: no overlap factor $\frac14$, linear in the junk, but constants that are less explicit.

## 9. Literature (searched 07:59–08:04 PT, after the proofs were written)

- **Origin.** V. A. Yudin (Math. Notes 25 (1979), 63–65; quoted from the survey below): $\ge c\ln^nN$ for convex closed bounded sets containing a ball. In the survey of Liflyand, *Lebesgue constants of multiple Fourier series* (Online J. Anal. Comb. 1 (2006), no. 5, Section 4.2, read at the source), a conjecture of Nazarov is recorded: the only assumption should be that the generating set contains a ball; "This conjecture is a natural extension of the Littlewood conjecture. This problem is still open." Property (N) is this statement for $n=2$, with uniformity in the translation $z$ in addition. I found no later proof or counterexample.
- **Caution.** Ash and De Carli (Trans. Amer. Math. Soc. 2009, doi 10.1090/S0002-9947-09-04627-3), Section 1.3, write about bounded sets with non-empty interior: "When $p=1$, the expected lower bound estimate of $\gamma\log^m(1+N)$ is valid", without proof or reference; later in the introduction they refer to the survey above for *convex* sets. The survey says that the non-convex case is open. A paper should mention this sentence.
- **Curved boundary.** If $\partial W$ contains a smooth piece with non-zero curvature, the norm is $\ge cN^{1/2}$ (survey, Theorem 1.3; Liflyand, Ramm, Zaslavsky, survey Theorem 4.2). This covers $J=\emptyset$ in Y(a), not the sets of Corollary Z, whose boundary has no smooth piece near $(0,1)$ when the bases are dense; but see 8.2.
- **Littlewood type.** McGehee, Pigno, Smith (Ann. of Math. 113 (1981), 613–618): $\|\sum u_je(a_jt)\|_1\ge c\sum|u_j|/j$. Hanson (arXiv 2003.01561, IMRN 2022), Theorem 1.2: $\|A\|\ge c\sum_j\frac1j\|A_j\|$, $A_j$ the $j$-th non-empty column; earlier Petridis (arXiv 1110.2014). This gives (N) at once for convex $W$, and whenever, counted from one side, all but $N^{1-c}$ of the non-empty columns contain at least $N^c$ points. It does not give Theorem Y: there $W$ is arbitrary outside $Q_0$ and the first $\sim N$ non-empty columns may contain only junk.
- **Polygons.** $\asymp\ln^2N$ (Belinsky, Podkorytov, Yudin–Yudin; asymptotics: Skopina, Nazarov–Podkorytov 1995; Kolomoitsev–Lomako, Trans. Amer. Math. Soc. 370 (2018)). Intermediate growth for convex sets: Podkorytov 1984.

**Verdict on novelty.** I found neither Theorem X nor Theorem Y nor Corollary Z in the literature. Y(b) is a short consequence of the classical test function of Hardy's inequality (8.1), so its novelty is modest. Y(a) with junk of small density at all scales appears to be new; the disc version of Corollary Z as stated is weaker than what the classical method gives (8.2), but the version of 8.3 is, as far as I see, not reached by the known methods listed above.
