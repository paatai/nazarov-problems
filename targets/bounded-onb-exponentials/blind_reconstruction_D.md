# Blind reconstruction D — `bounded-onb-exponentials` (N187), statements R1–R4

Curated by Paata Ivanisvili

**Level reached: 1** (R1, R4). **Level reached: 2** (R2, R3): see the section "Level 2 (R2, R3)" at the end. It supersedes the level-1 verdicts for R2 and R3: both are now [proved].

Sources read: `targets/ROLES.md`, `blind_statements_D.md`, `AUDIT.md`, and `paper/bounded-onb-exponentials/main.tex` (version 2). Results of the paper are cited by their labels. Not read: `constructor_D.md`, `audit_hostile_D.md`, `code_D/`. Literature used: Watson's inequality for $J_\nu^2+Y_\nu^2$ (as quoted in the paper), the Bessel recurrences, the power series of $J_\nu$, and Chebyshev's growth inequality for polynomials outside an interval. Code and its text outputs are in `code_blind_D/`; the numerics there are evidence only and are not used in any proof.

## Verdicts

| | verdict | constant | extra hypotheses |
|---|---|---|---|
| R1 ($m=2$) | **[proved]**, with a worse explicit constant | $C=177$ (claimed $8.88$) | none |
| R2 ($m=3$) | **[not reconstructed]** | — | missing step: Lemma S(3) of §4 |
| R3 (all $m$) | **[not reconstructed]** for $m\ge3$; proved for $m\le2$ | $C(1)=3.31$ (Theorem D), $C(2)=177$ | missing step: Lemma S($m$), $m\ge3$ |
| R4 | **[proved]** qualitatively. The constant is explicit under an extra hypothesis | $C(m,\varepsilon)<\infty$ in general. Explicit: $C=\max\{(9/8)^{1/4},\,1.3618\sqrt m\,(1+a(\delta_\varepsilon))/c_R(m)\}$ | explicit only for $\Lambda=\tfrac32D\ge\Lambda_1(m,\varepsilon)$ (§2.3); also explicit for $m=2$ when $\varepsilon\ge0.6541$ ($C=10.72$) |

As instructed, "a worse explicit constant counts as a reconstruction of the qualitative statement". R1 is reconstructed in this sense: an absolute explicit constant, 177 instead of 8.88. For R4, a non-explicit constant does not meet "an explicit $C(m,\varepsilon)$". R4 is therefore reconstructed only as the qualitative statement "$C(m,\varepsilon)<\infty$ exists", together with an explicit constant on the subrange $\Lambda\ge\Lambda_1(m,\varepsilon)$.

The second sentence of R3 ("consequently … $\tilde C(\min(n,m))$") is proved in §1.2, assuming the first. So R3 holds for every pair $(n,m)$ with $\min(n,m)\le2$.

## 0. Conventions and normalisation

I follow the paper: $e_\xi(x)=e^{i\xi x}$, $I=[0,1]$, $3I=[-1,2]$.
- $\Xi=\Xi_{n,m,D}$ is the point $0$ with multiplicity $n$ together with $D$ with multiplicity $m$.
- $\mathcal H=\mathcal P_{n-1}\oplus e_D\mathcal P_{m-1}$; for $D=0$, $\mathcal H=\mathcal P_{n+m-1}$.
- Notation from Section `sec:onepoint`: $W_L$, $t_L=(2x-1)/L$, $\mu=\frac2\pi\sqrt{1-t^2}\,dt$, $U_k$, $b_L=(1-L^{-2})^{-1/2}$, and (`eq:CL`). Also $\Lambda=LD/2$, $E=e^{i\Lambda t}$, $c_j=i^jJ_j(\Lambda)$, and $\Pi=\Pi_n$, the orthogonal projection of $L^2(\mu)$ onto $\mathcal P_{n-1}$.

`blind_statements_D.md` writes $e^{2\pi iDx}$. R1–R3 quantify over all $D\in\mathbb R$, so they do not depend on the normalisation ($D\mapsto2\pi D$). The R4 threshold $|D|\ge(1+\varepsilon)(n+m)/\sqrt2$ is the natural one for $e^{iDx}$, and I prove R4 in that normalisation. That version implies the $e^{2\pi iDx}$ version, because $2\pi|D|\ge|D|$.

## 1. Reductions (proved, all $n,m\ge1$)

**1.1 The cases $D=0$ and $D<0$.** For $D=0$, Proposition `prop:poly` gives a 1-good pair. For $D<0$, $\Xi_{n,m,D}=-\Xi_{n,m,-D}$, and Lemma `lem:invariance`(ii) gives the same constant.

**1.2 Symmetry $n\leftrightarrow m$.** As multisets, $\Xi_{n,m,D}-D=\Xi_{m,n,-D}$. By Lemma `lem:invariance`(i),(ii), $\Xi_{n,m,D}$ and $\Xi_{m,n,D}$ have good pairs with the same constants. Hence, if the first sentence of R3 holds, $\Xi_{n,m,D}$ has a $C(\min(n,m))$-good pair. Indeed, if $n<m$, apply the first sentence with the roles $(n,m)\to(m,n)$. Since $C(\min(n,m))\le\tilde C(\min(n,m))$, the second sentence of R3 follows.

**1.3 Reduction to the complement $V$ (the step behind eq. (CL)).** Let $1<L\le3$ and $D\neq0$.
- Under $x\mapsto t=t_L(x)$ we have $e_D(x)=e^{iD/2}E(t)$, and polynomials of degree $<m$ in $x$ are exactly the polynomials of degree $<m$ in $t$. So $\mathcal H$ corresponds to $\mathcal P_{n-1}\oplus E\,\mathcal P_{m-1}$, and $L^2(W_L)$ corresponds to $L^2(\mu)$.
- The orthogonal complement of $\mathcal P_{n-1}$ is
$$V=(I-\Pi)(E\mathcal P_{m-1})=\operatorname{span}\{r_l:=(I-\Pi)(EU_l),\ l<m\}=\operatorname{span}\{\partial_\Lambda^jR,\ j<m\},\qquad R=(I-\Pi)E,$$
using $\partial_\Lambda(Eq)=iEtq$ and the fact that $\Pi$ commutes with $\partial_\Lambda$.
- $\dim V=m$, because $Eq\in\mathcal P_{n-1}$ is impossible for $q\ne0$ and $\Lambda\neq0$.

So $\{U_k\circ t_L\}_{k<n}\cup\{e^{iD/2}v_j\circ t_L\}$ is an orthonormal basis of $\mathcal H$ in $L^2(W_L)$ for any orthonormal basis $(v_j)$ of $V$ in $L^2(\mu)$. It is bounded on $I$ by $B=\max\{b_L,\kappa\}$, where
$$\kappa:=\sup_{v\in V,\ \|v\|_\mu=1}\ \sup_{|t|\le1/L}|v(t)|=\sup_{|t|\le 1/L}K_V(t,t)^{1/2}.$$
Then (`eq:CL`) (Lemma `lem:rescale`) gives a $C$-good pair with $C=\max\{b_L^{1/2},B(m_LM_L)^{1/4}\}$. Two bounds for $\kappa$ are used:
- **(a) Gram bound.** Suppose $f_0,\dots,f_{m-1}$ span $V$, their Gram matrix has $\lambda_{\min}\ge\lambda>0$, and $\sup_{|t|\le1/L}|f_l|\le s$. For a unit vector $v=\sum x_lf_l$ we have $\|x\|_2^2\le1/\lambda$, so $|v(t)|\le\|x\|_2(\sum_l|f_l(t)|^2)^{1/2}$ and hence $\kappa\le s\sqrt{m/\lambda}$. For $f_l=r_l$ the Gram matrix is $\mathrm{Id}-X^*X$ with $X_{kl}=c_{k-l}-c_{k+l+2}$ ($k<n$, $l<m$), and $\lambda_{\min}=\min_{q\in\mathcal P_{m-1}}\|(I-\Pi)(Eq)\|_\mu^2/\|q\|_\mu^2$.
- **(b) Coefficient bound.** Write $v=\sum_{k\ge n}a_kU_k$ with $a_k=\langle v,U_k\rangle_\mu$. Then $\kappa\le b_L\sup_{v\in V}\|a(v)\|_{\ell^1}/\|a(v)\|_{\ell^2}$. This holds because the series converges absolutely and uniformly on $[-1/L,1/L]$ (where $|U_k|\le b_L$) whenever $\sum|a_k|<\infty$, and its sum equals $v$ there by continuity, exactly as in the proof of Theorem `thm:D`.

**1.4 Compactness for fixed $(n,m)$ (proved, non-explicit).** For fixed $n,m\ge1$ there is $C^*(n,m)<\infty$ such that $\Xi_{n,m,D}$ has a $C^*(n,m)$-good pair for every $D\in\mathbb R$.

*Proof.*
1. Every $\Xi_{n,m,D}$ has some $C_D$-good pair. Take $w=\mathbf 1_{3I}$ and any orthonormal basis of $\mathcal H$ in $L^2(3I)$; its elements are continuous, hence bounded on $I$.
2. By Lemma `lem:open`, there is a neighbourhood $\mathcal U_D$ of the vector $\xi(D)=(0,\dots,0,D,\dots,D)\in\mathbb R^{n+m}$ in which every multiset has a $(C_D+1)$-good pair. Since $D'\mapsto\xi(D')$ is continuous, this holds for all $D'$ in an open interval around $D$, including $D=0$.
3. For $|D|\ge D_*:=4.6\max(n,m)^2$, Theorem `thm:C` (two clusters, $n_*=\max(n,m)$) gives $(9/8)^{1/4}$.
4. Finitely many of these intervals cover $[-D_*,D_*]$. $\square$

## 2. Supercritical regime: R4 [proved, qualitatively]

Take $L=3$, so $\Lambda=\frac32D$, $\varphi_0=\arccos\frac13$ and $\sin\varphi_0=\frac{2\sqrt2}3=b_3^{-1}$. The R4 hypothesis $\sqrt2D\ge(1+\varepsilon)(n+m)$ is equivalent to $\Lambda\sin\varphi_0\ge(1+\varepsilon)(n+m)$. By §1.1 we may take $D>0$.

**2.1 Remainders.** Put $\delta_\varepsilon=\varphi_0-\arcsin\big(\sin\varphi_0/(1+\varepsilon)\big)\in(0,\varphi_0)$. Then $\Lambda\sin(\varphi_0-\delta_\varepsilon)\ge n+m\ge n+l+1$ for all $l<m$.

The first assertion of Proposition `prop:remainders` holds for **every** $l\ge0$, not only for $l<n$. In its proof, (`eq:projformula`) is valid for all $l$. For $p=-n+l+1>0$ the hypothesis (`eq:JAhyp`) is automatic by the remark after Lemma `lem:JA`; otherwise it follows from the hypothesis for $p=-n-l-1$. Hence
$$\sup_{|t|\le1/3}|r_l|\le s_\varepsilon:=b_3\,(1+a(\delta_\varepsilon))\qquad(l<m).$$

**2.2 Gram lower bound (test function and non-stationary phase).**
- Let $s_1=\sin\varphi_0/(1+\varepsilon/2)$ and $t_1=\sqrt{1-s_1^2}>\frac13$.
- Let $\chi(t)=S\big((t_1-|t|)/(t_1-\frac13)\big)$, where $S(u)=0$ for $u\le0$, $S(u)=1$ for $u\ge1$, and $S(u)=6u^5-15u^4+10u^3$ in between. Then $\chi\in C^2$, $0\le\chi\le1$, $\chi=1$ on $[-\frac13,\frac13]$ and $\operatorname{supp}\chi\subset[-t_1,t_1]$.
- Put $\tilde\chi(\varphi)=\chi(\cos\varphi)$, $g_0(\varepsilon)=\sin\varphi_0\cdot\frac{\varepsilon/2}{(1+\varepsilon/2)(1+\varepsilon)}$, and
$$K(\varepsilon)=\frac1{2\pi}\Big[\frac{\|\tilde\chi''\|_{1}}{g_0^2}+\frac{3\|\tilde\chi'\|_{1}+\|\tilde\chi\|_{1}}{g_0^3}+\frac{3\|\tilde\chi\|_1}{g_0^4}\Big]$$
($L^1(-\pi,\pi)$ norms).
- Let $c_R(m)=\big(\tfrac{3\pi}{4\sqrt{8/9}}\,m^2\,T_{m-1}(3)^2\big)^{-1}\ \ge\ \big(2.5\,m^2(3+\sqrt8)^{2m-2}\big)^{-1}$.

*Claim.* For $\Lambda\ge1$ in the R4 range, $\lambda_{\min}\ge\big(c_R-2\sqrt m\,K\Lambda^{-3/2}\big)_+^2$.

*Proof.*
- (i) *Remez step.* For $q\in\mathcal P_{m-1}$ we have $\int\chi|q|^2d\mu\ge c_R\|q\|_\mu^2$. On $J=[-\frac13,\frac13]$ the Legendre kernel gives $\|q\|_{L^\infty(J)}^2\le\frac{m^2}{|J|}\int_J|q|^2dt$, and $d\mu\ge\frac2\pi\sqrt{8/9}\,dt$ on $J$. Chebyshev's inequality gives $\|q\|_{L^\infty[-1,1]}\le T_{m-1}(3)\|q\|_{L^\infty(J)}$, and $\mu$ is a probability measure.
- (ii) *Duality.* $\|(I-\Pi)(Eq)\|\,\|\chi q\|\ge|\langle (I-\Pi)Eq,E\chi q\rangle|\ge\int\chi|q|^2d\mu-\|q\|\,\|\Pi(E\chi q)\|$, and $\|\chi q\|\le\|q\|$. Hence $\|(I-\Pi)(Eq)\|\ge(c_R-\beta)\|q\|$ with $\beta=\sup_q\|\Pi(E\chi q)\|/\|q\|$.
- (iii) *Fourier picture.* Let $T$ be as in the proof of `prop:remainders` and $Q=Tq=\sum_{l<m}b_l\sin((l+1)\varphi)$. Then $\langle E\chi q,U_k\rangle_\mu=\frac1\pi\int_{-\pi}^\pi e^{i\Lambda\cos\varphi}\tilde\chi Q\sin((k+1)\varphi)\,d\varphi$, a combination of the Fourier coefficients $\widehat{E\tilde\chi}(s)$ with $|s|\le n+m$ for $k<n$. So $|\langle E\chi q,U_k\rangle|\le2M\sum|b_l|\le2\sqrt m\,M\|q\|$ with $M=\max_{|s|\le n+m}|\widehat{E\tilde\chi}(s)|$, and therefore $\beta\le2\sqrt{mn}\,M$.
- (iv) *Non-stationary phase.* Let $\Phi=\Lambda\cos\varphi-s\varphi$. On $\operatorname{supp}\tilde\chi=\{|\sin\varphi|\ge s_1\}$,
$$|\Phi'|\ge\Lambda s_1-(n+m)\ge\Lambda s_1-\Lambda\sin\varphi_0/(1+\varepsilon)=\Lambda g_0,$$
and $|\Phi''|,|\Phi'''|\le\Lambda$. Two integrations by parts, with $\mathcal L^2f=-\big[f''/\Phi'^2-3f'\Phi''/\Phi'^3-f\Phi'''/\Phi'^3+3f\Phi''^2/\Phi'^4\big]$, give $M\le K(\varepsilon)\Lambda^{-2}$ for $\Lambda\ge1$.
- (v) Since $n<\Lambda$, $\beta\le2\sqrt m\,K\Lambda^{-3/2}$. $\square$

**2.3 Conclusion.** Let $\Lambda_1(m,\varepsilon)=\max\{1,(4\sqrt m\,K(\varepsilon)/c_R(m))^{2/3}\}$.
- **Explicit part.** If $\Lambda\ge\Lambda_1$, then $\lambda_{\min}\ge c_R^2/4$. By §1.3(a), $\kappa\le 2\sqrt m\,s_\varepsilon/c_R$, so $\Xi$ has a $C$-good pair with
$$C_{\rm expl}(m,\varepsilon)=\max\{(9/8)^{1/4},\ 0.64195\cdot2\sqrt m\,b_3(1+a(\delta_\varepsilon))/c_R(m)\}=\max\{(9/8)^{1/4},\,1.3618\sqrt m\,(1+a(\delta_\varepsilon))/c_R(m)\}.$$
- **Remaining part.** If $\Lambda<\Lambda_1$ in the R4 range, then $n+m\le\Lambda\sin\varphi_0/(1+\varepsilon)<\Lambda_1$, so only the finitely many $n<\Lambda_1$ occur. For these, §1.4 gives $C^*(n,m)$.

So R4 holds with $C(m,\varepsilon)=\max\{C_{\rm expl},\max_{n<\Lambda_1}C^*(n,m)\}<\infty$, uniformly in $n$ and $D$.

**Not reconstructed:** an explicit constant on the bounded set $\{n+m<\Lambda_1,\ \Lambda<\Lambda_1\}$. The missing step is an explicit lower bound for $\lambda_{\min}(\mathrm{Id}-X^*X)$ there. Positivity is clear; an explicit value is not.

*Special cases that are explicit for all $n$:*
- $m=1$: Theorem `thm:D`.
- $m=2$ and $\varepsilon\ge\sqrt2/0.855-1=0.6541$: §3.2 applies to the whole R4 range with $n\ge2$ ($C=10.72$), and $n=1$ is Theorem `thm:D` by §1.2.

## 3. $m=2$: R1 [proved] with $C=177$

By §1.1–1.2, assume $D>0$ and $n\ge2$. For $n=1$, $\Xi_{1,2,D}\cong\Xi_{2,1,D}=\Xi_{2,D}$, which has a $3.31$-good pair by Theorem `thm:D`.

### 3.1 Subcritical lemma for $m=2$ (Lemma S2)

**Lemma S2.** Let $n\ge2$, $0<\theta\le0.98$, $0<\Lambda\le\theta(n+1)$, $r=r_\theta$, $c_r=\frac{1+r^2}{1-r^2}$,
$$A_0=\frac1{1-r}+\frac r{3(1-r)^2},\qquad A_1'=\frac1{(1-r)^2}+\frac{1+r}{3(1-r)^3}.$$
Then every $v\in V=(I-\Pi_n)(E\mathcal P_1)$ satisfies $\sum_{k\ge n}|a_k(v)|\le K_2\|a(v)\|_2$ with
$$K_2=\max\{A_0+2c_rA_1',\ (3c_r+1)A_0+2c_r\,r\,A_1'\}.$$
For $\theta=0.9$ this gives $r=0.626789$ and $K_2=84.984<85$.

*Proof.*
1. *Coefficients.* $V=\operatorname{span}\{R,\partial_\Lambda R\}$ by §1.3. By (`eq:gamma`), $a_k(R)=\gamma_k=i^kg_k$ with $g_k=\frac{2(k+1)}\Lambda J_{k+1}(\Lambda)>0$ for $k\ge n$ (Lemma `lem:besselratio`(b)). Also $a_k(\partial_\Lambda R)=\partial_\Lambda\gamma_k=i^kg_k'$, by differentiating $\langle E,U_k\rangle_\mu$ under the integral. Using $J_\nu'=\frac\nu\Lambda J_\nu-J_{\nu+1}$, we get $g_k'/g_k=\rho_k:=\frac k\Lambda-q_{k+1}$, where $q_\nu=J_{\nu+1}(\Lambda)/J_\nu(\Lambda)\in(0,r]$ for $\nu\ge n+1$ (Lemma `lem:besselratio`(b)). Thus $|a_k(\alpha R+\beta\partial_\Lambda R)|=g_k|\alpha+\beta\rho_k|$.
2. *$q_\nu$ is nonincreasing for $\nu\ge n+1$.* We have $q_\nu=f_\nu(q_{\nu+1})$ with $f_\nu(x)=\Lambda/(2(\nu+1)-\Lambda x)$, which is increasing in $x$ and satisfies $f_\nu\ge f_{\nu+1}$. If $q_{\nu+1}\ge q_{\nu+2}$, then $q_\nu=f_\nu(q_{\nu+1})\ge f_\nu(q_{\nu+2})\ge f_{\nu+1}(q_{\nu+2})=q_{\nu+1}$. The power series gives $q_\nu=\frac{\Lambda}{2(\nu+1)}(1+O(\nu^{-2}))$, so $q_\nu-q_{\nu+1}=\frac{\Lambda}{2(\nu+1)(\nu+2)}+O(\nu^{-3})>0$ for all large $\nu$. Downward induction from arbitrarily large $\nu$ finishes the proof.
3. *Increments of $\rho$.* Let $d_\nu=q_\nu-q_{\nu+1}\ge0$. From $\frac1{q_{\nu+1}}-\frac1{q_\nu}=\frac2\Lambda+d_{\nu+1}$ we get $d_\nu=q_\nu q_{\nu+1}(\frac2\Lambda+d_{\nu+1})\le r^2(\frac2\Lambda+d_{\nu+1})$. Iterating, and using $d_{\nu+J}\le q_{\nu+J}\to0$, gives $d_\nu\le\frac{2r^2}{(1-r^2)\Lambda}$. Since $\rho_{k+1}-\rho_k=\frac1\Lambda+d_{k+1}$, with $h=1/\Lambda$ we get
$$h\le\rho_{k+1}-\rho_k\le c_rh\qquad(k\ge n).$$
4. *Decay.* Let $s=q_{n+1}\le r$. Then $g_{k+1}/g_k=\frac{k+2}{k+1}q_{k+1}\le\frac{k+2}{k+1}s$, so $g_{n+j}\le\frac{n+1+j}{n+1}s^jg_n$. Hence
$$G_0:=\sum_{k\ge n}g_k\le A_0g_n,\qquad G_1:=\sum_{k\ge n}(k-n)g_k\le sA_1'g_n\le A_1'g_{n+1},$$
using $g_{n+1}=\frac{n+2}{n+1}sg_n$, $n+1\ge3$, and $\sum jx^j$, $\sum j^2x^j$. Also $G_1\le rA_1'g_n$.
5. *Case analysis.* Let $x_k=g_k|\alpha+\beta\rho_k|$, $S_1=\sum x_k$ and $S_2=(\sum x_k^2)^{1/2}\ge\max_kx_k$. If $\beta=0$, then $S_1/S_2\le G_0/g_n\le A_0$. Otherwise normalise $\beta=1$ and put $c=-\alpha$.
   - (A) $\operatorname{Re}c\le\rho_n$. Let $\delta=|\rho_n-c|$. Then $|\rho_k-c|\le c_rh(k-n)+\delta$, so $S_1\le A_0g_n\delta+c_rhA_1'g_{n+1}$. Also $S_2\ge x_n=g_n\delta$ and $S_2\ge x_{n+1}\ge g_{n+1}(\rho_{n+1}-\rho_n)\ge g_{n+1}h$. Hence $S_1\le(A_0+c_rA_1')S_2$.
   - (B1) $\operatorname{Re}c>\rho_n$, and the index $k^*$ of the $\rho_k$ nearest to $\operatorname{Re}c$ is $n$. The bound on $S_1$ is as in (A), and $x_{n+1}\ge g_{n+1}\frac{\rho_{n+1}-\rho_n}2\ge\frac12g_{n+1}h$. Hence $S_1\le(A_0+2c_rA_1')S_2$.
   - (B2) $k^*>n$. Let $\delta_I=|\operatorname{Im}c|$. Then $|\rho_k-\operatorname{Re}c|\ge\frac12|\rho_k-\rho_{k^*}|\ge\frac h2|k-k^*|$ and $|\rho_{k^*}-\operatorname{Re}c|\le\frac{c_rh}2$. So $|\rho_k-c|\le c_rh|k-k^*|+\frac{c_rh}2+\delta_I$, and with $|k-k^*|\le(k-n)+(k^*-n)$,
$$S_1\le c_rh\,(G_1+(k^*-n)G_0)+\tfrac{c_rh}2G_0+\delta_IG_0.$$
     Also $S_2\ge x_n\ge g_n\max\{\frac h2(k^*-n),\delta_I\}$. Term by term, $S_1\le(2c_rrA_1'+2c_rA_0+c_rA_0+A_0)S_2$. $\square$

**Consequence (S2).** Take $L=1.1$ and $D\le\frac{18}{11}(n+1)$, so that $\Lambda=0.55D\le0.9(n+1)$. By §1.3(b), $\kappa\le b_{1.1}K_2$, so $B=b_{1.1}K_2=2.400397\cdot84.984=203.996$. Then (`eq:CL`) gives
$$C\le\max\{b_{1.1}^{1/2},\,203.996\cdot(m_{1.1}M_{1.1})^{1/4}\}=203.996\cdot0.864347=176.33.$$

### 3.2 Supercritical bound for $m=2$ (Frobenius norm and Watson's inequality)

Take $L=3$ and $D\ge(n+2)/0.855$, i.e. $v_2:=(n+2)/\Lambda\le0.57$. Let $F(v)=\arcsin v-v\sqrt{1-v^2}$, which is increasing.

1. *Columns of $X$.* For $X_{k0}=\gamma_k$, step (iii) of the proof of Theorem `thm:D` gives $\sum_{k<n}|X_{k0}|^2\le\frac4\pi F(\frac{n+1}\Lambda)$. For $X_{k1}=c_{k-1}-c_{k+3}$ we have $|X_{k1}|=\big|\frac{2k}\Lambda J_k-\frac{2(k+2)}\Lambda J_{k+2}\big|$. This uses $J_{k-1}+J_{k+1}=\frac{2k}\Lambda J_k$, and for $k=0$, $c_{-1}=c_1$. Minkowski's inequality and Watson's inequality, with the same integral comparison (indices $\le n+1<\Lambda$), give $\sum_{k<n}|X_{k1}|^2\le\frac4\pi\big(\sqrt{F(\frac n\Lambda)}+\sqrt{F(v_2)}\big)^2\le\frac{16}\pi F(v_2)$.
2. *Gram bound.* $\lambda_{\min}\ge1-\|X\|_F^2\ge1-\frac{20}\pi F(0.57)=0.120393$.
3. *Remainders.* With $\delta=0.62$ we have $\Lambda\sin(\varphi_0-0.62)\ge0.573654\,\Lambda>n+2$. Proposition `prop:remainders` with $l\in\{0,1\}$ (here $l<n$) gives $|r_l|\le b_3(1+2.86)=4.09415$ on $[-\frac13,\frac13]$.
4. *Conclusion.* By §1.3(a), $\kappa\le4.09415\sqrt{2/0.120393}=16.687$, so $C\le16.687\cdot(m_3M_3)^{1/4}=16.687\cdot0.64194=10.72$.

### 3.3 Assembly

For $n\ge2$ the two ranges overlap: $\frac{18}{11}(n+1)\ge\frac{n+2}{0.855}$ holds iff $n\ge1.506$. Hence, for all $n\ge1$ and $D\in\mathbb R$, $\Xi_{n,2,D}$ has a $C$-good pair with
$$C\le\max\{1,\ 3.31,\ 176.33,\ 10.72\}<177.$$
The bound is uniform across the transition region $D\approx n$. With $L=1.1$, the subcritical lemma holds for all $\Lambda\le0.9(n+1)$, whatever the size of the Christoffel function. The decimal constants are reproduced in `code_blind_D/m2_constants.py`. The value $1-\frac{20}{\pi}F(0.57)$ is not sharp: numerically $\lambda_{\min}\ge0.719$ on the sampled range.

## 4. Subcritical regime for $m\ge3$: the missing step (R2, R3)

**Lemma S($m$) (not proved for $m\ge3$).** There is $K_m<\infty$ such that, for all $n\ge2$ and $0<\Lambda\le0.9(n+1)$, every $v\in(I-\Pi_n)(e^{i\Lambda t}\mathcal P_{m-1})$ satisfies $\sum_{k\ge n}|\langle v,U_k\rangle_\mu|\le K_m\|v\|_\mu$.

Status of Lemma S($m$):
- $m=1$ is in the proof of Theorem `thm:D` ($K_1=A_0$).
- $m=2$ is Lemma S2 ($K_2<85$).

**Lemma S($m$) implies R3 for this $m$.**
- If $n<7m$: §1.4.
- If $n\ge7m$ and $D\le\frac{18}{11}(n+1)$: use $L=1.1$, §1.3(b) and (`eq:CL`), giving $C\le b_{1.1}K_m\cdot0.8644$.
- If $n\ge7m$ and $D>\frac{18}{11}(n+1)$: $\sqrt2D>2.314(n+1)\ge2(n+m)$, so §2 with $\varepsilon=1$ applies.

The same argument with $m=3$ would give R2 qualitatively. R2's explicit constant would in addition need an explicit supercritical bound for small $n$ (§2.3).

**Why the $m=2$ proof does not extend directly.** For $m=3$ the coefficients of $v$ are $g_kP_k$ with $P_k=\alpha+\beta\rho_k+\gamma(\rho_k^2+\partial_\Lambda\rho_k)$. One needs $\partial_\Lambda\rho_k=-k/\Lambda^2-\partial_\Lambda q_{k+1}$ and its differences in $k$ to be controlled relative to the quadratic part. That requires bounds on $\partial_\Lambda q_\nu$ and $\Delta_\nu\partial_\Lambda q_\nu$, obtainable in principle from the continued fraction but not derived here. For general $m$ one needs a Remez-type inequality, uniform in $n$ and $\Lambda$, for the system $(g_k^{(j)}/g_k)_{j<m}$. The cruder Gram bound of §1.3(a) cannot work here: the Gram matrix of $\{\partial^j_\Lambda R\}$ is hierarchically degenerate (relative scales of order $n^{-1}$ per degree), so $\lambda_{\min}$ is useless without the hierarchy.

## 5. Numerical evidence (not used in proofs; `code_blind_D/`)

**Setup.**
- `scan_V.py`: the coefficient matrix $X$ and the Gram–Schmidt basis of $V$ for $W_L$, with $L\in\{1.1,1.24,1.5,2,2.5,3\}$ and grids of $D$. Bessel values come from Miller's backward recurrence, normalised by $J_0+2\sum J_{2k}=1$ and checked against direct sums.
- It reproduces the paper's $m=1$ values: $1.5028$ for the rule $L=1.24$/$L=3$, and about $1.03$ for $L=3$.

**Results.**
- Good-pair constants, with the best $L$ per $D$:
  - $\max_D\min_LC\le1.0746$ for $m=2,3$ with $n\le256$ (`scan_m23.txt`);
  - the same bound for $m=4$ with $n\le128$, and for $m=6$ with $n\le64$ (`scan_m46.txt`, `scan_m6_rest.txt`).
- Regimes separately, up to $n=1024$ (`regimes.txt`), with $\varepsilon=0.05$ for the supercritical regime:

  | $m$ | $\max\sup_IK_V^{1/2}$, subcritical | $\max\sup_IK_V^{1/2}$, supercritical | $\min\lambda_{\min}$, supercritical |
  |---|---|---|---|
  | 2 | 2.27 | 2.62 | 0.137 |
  | 3 | 2.56 | 3.07 | 0.019 |
  | 4 | 2.69 | 3.07 | 0.0019 |

- Lemma S2 ingredients (`m2_check.txt`):
  - $q_\nu$ is nonincreasing;
  - $\Lambda d_\nu\le0.98\cdot\frac{2r^2}{1-r^2}$;
  - the sampled $\max\|a\|_1/\|a\|_2$ is $3.06$, against the proved $85$.

No counterexample to R1–R4 is indicated. The claimed constants $8.88$ and $5266$ are consistent with the data.

---

# Level 2 (R2, R3)

**Level reached: 2** (for R2 and R3). The level-1 verdicts for R1 and R4 are unchanged; the level-1 verdicts "[not reconstructed]" for R2 and R3 are superseded by this section.

Additional source: `blind_statements_D_level2.md` (statements only). Not read: `constructor_D.md`, `audit_hostile_D.md`, `code_D/`. New code and outputs: `code_blind_D/level2_check.py` → `level2_check.txt`, `code_blind_D/r2_constants.py` → `r2_constants.txt` (numerical evidence and decimal constants only).

## Verdicts

| item | verdict | remarks |
|---|---|---|
| Lemma S | **[proved]** | (a)–(d) exactly as stated |
| Lemma R1 | **[proved]** | with $\beta=\theta/r$, $c'=2/(\beta^2-\theta^2)$, $\kappa=r^2$ (§L2.0) |
| Lemma H | **[proved]** | elementary |
| Lemma E | **[proved]** | $a_-=0.160706$ reproduced exactly |
| Prop. HD$_3$ | **[proved]** | I get $T_0\le2.619$, $T_1\le13.389$, $T_2\le18.565$, which imply the claimed bounds |
| Lemma A | **[proved]**, with the extra hypothesis $0<\rho\le(1-\theta)/2=0.1373$ | (a) fails for large $n$ if $\rho>(1-\theta)/2$; $\rho$ is not defined in the paper |
| Lemma T | **[proved]** | (b) with the same $\rho$ |
| Lemma Z | **[proved]** | constants $C_{j,l}$ not explicit; they depend only on $j,l,\theta,\rho$ |
| Prop. HD$_m$ | **[proved]** | $N(m)$ and $T(m)$ not explicit |
| **R2** | **[proved]** | explicit $C=2190$, within the claimed $5266$. Uses the inequality (`eq:BE`) quoted in the paper (Borwein–Erdélyi) for $n<25168$ |
| **R3** | **[proved]**, qualitative | $C(m)<\infty$, not explicit; uses (`eq:BE`) for finitely many $n$ |

No statement was found false.

## L2.0 Setting and constants

Throughout §§L2.1–L2.9, except Lemma S:
- $n\ge2$, $\theta=0.7254$, $0<\Lambda\le\theta(n+1)$, and $r=r_\theta=0.4296560$, as in the proof of Theorem `thm:D`;
- $q_\nu=J_{\nu+1}(\Lambda)/J_\nu(\Lambda)$, $d_\nu=q_\nu-q_{\nu+1}$ and $e_\nu=d_\nu-d_{\nu+1}$;
- $\sigma_k=k/\Lambda-q_{k+1}$ and $\gamma_k=\frac{2(k+1)}{\Lambda}i^kJ_{k+1}(\Lambda)$, the paper's (`eq:gamma`).

Lemma `lem:besselratio`(b) gives $J_\nu(\Lambda)>0$ and $0<q_\nu\le r$ for $\nu\ge n+1$.

The constants $\beta,c',c'',\kappa,\rho$ are not defined in the paper. The stated values identify them uniquely and consistently (`level2_check.txt`):

| constant | value | how it is identified |
|---|---|---|
| $\beta=\theta/r=2-\theta r$ | $1.688328$ | ($r=\theta/(2-\theta r)$) |
| $c'=2/(\beta^2-\theta^2)$ | $0.860495$ | then $c_\Delta=c'\theta^2=2r^2/(1-r^2)=0.452797$, as stated in Lemma T(a) |
| $\kappa=r^2$ | $0.184604$ | gives $c''=3.066299$ and $a_-=0.160706$, the stated value to all six digits |
| $\rho$ | any $0<\rho\le(1-\theta)/2$ | this is exactly the condition needed for Lemma A(a) |

The basic identities, valid for $\nu\ge n+1$, follow from $J_{\nu}+J_{\nu+2}=\frac{2(\nu+1)}\Lambda J_{\nu+1}$:
$$\text{(I0)}\ \ \frac1{q_\nu}=\frac{2(\nu+1)}\Lambda-q_{\nu+1},\qquad \text{(I1)}\ \ d_\nu=q_\nu q_{\nu+1}\Big(\frac2\Lambda+d_{\nu+1}\Big),\qquad \text{(I2)}\ \ e_\nu=q_{\nu+1}\Big[(d_\nu+d_{\nu+1})\Big(\frac2\Lambda+d_{\nu+1}\Big)+q_{\nu+2}e_{\nu+1}\Big].$$
- (I1) follows from $\frac1{q_{\nu+1}}-\frac1{q_\nu}=\frac2\Lambda+d_{\nu+1}$.
- (I2) is (I1) at $\nu$ minus (I1) at $\nu+1$, written with $q_\nu-q_{\nu+2}=d_\nu+d_{\nu+1}$.
- (I3) Since $q_{\nu+1}\le r$ and $\Lambda\le\theta(\nu+1)$, (I0) gives $q_\nu\le\Lambda/(\beta(\nu+1))$. Hence $q_{\nu}q_{\nu+1}\le r^2$, and for $s\ge n$
$$|\gamma_{s+1}/\gamma_s|=\tfrac{s+2}{s+1}q_{s+1}\le\Lambda/(\beta(s+1))\le r.$$

## L2.1 Lemma S [proved]

(a) We have $\partial_\Lambda E=itE$, so $p(-i\partial_\Lambda)E=pE$. Differentiating $\gamma_k(\Lambda)=\int EU_k\,d\mu$ under the integral gives the formula. The case $p=U_l$ is $X_{kl}$.

(b) Since $(I-\Pi)$ does not change the coefficients with $k\ge n$, the coefficient sequences of $V=(I-\Pi)(E\mathcal P_{m-1})$ are those of $Et^j$, namely $(-i\partial_\Lambda)^j\gamma_k$, and their linear combinations.

(c) We have $\partial_\Lambda\log\gamma_k=-\frac1\Lambda+\frac{J'_{k+1}}{J_{k+1}}$. With $J'_\nu=\frac\nu\Lambda J_\nu-J_{\nu+1}$ this equals $\frac k\Lambda-q_{k+1}=\sigma_k$. Then $\partial^j e^f=e^fY_j(f',\dots,f^{(j)})$ (Faà di Bruno). For the special cases: $U_1(-i\partial)=-2i\partial$ and $U_2(-i\partial)=-4\partial^2-1$.

(d) $\partial_\Lambda q_\nu=1-\frac{2\nu+1}\Lambda q_\nu+q_\nu^2$, from the two derivative formulas. So
$$-\partial_\Lambda\sigma_k=\frac k{\Lambda^2}+1-\frac{2k+3}\Lambda q_{k+1}+q_{k+1}^2.$$
This equals $\varepsilon_k$ because $1=q_{k+1}\big(\frac{2(k+2)}\Lambda-q_{k+2}\big)$ by (I0). $\square$

## L2.2 Lemma R1 [proved]

**Positivity.** Iterating (I1) gives $d_\nu=\sum_{i<M}(\text{positive products of }q\text{'s})\frac2\Lambda+\big(\prod_{s=0}^{2M-1}q_{\nu+s}\big)d_{\nu+M}$. The last term tends to 0, since $|d|\le1$ and $q\le r<1$. So $d_\nu>0$; this also re-proves that $q_\nu$ is nonincreasing. The same iteration of (I2), whose first bracket is positive, gives $e_\nu>0$.

**Upper bounds.** Put $\hat d_\nu=d_\nu(\nu+1)(\nu+2)/\Lambda$. By (I1) and (I3), with $\Lambda^2\le\theta^2(\nu+2)(\nu+3)$,
$$\hat d_\nu\le\beta^{-2}(2+\theta^2\hat d_{\nu+1}).$$
Iterating, $\hat d_\nu\le\frac{2/\beta^2}{1-\theta^2/\beta^2}+(\theta/\beta)^{2M}\hat d_{\nu+M}$. Here $\theta/\beta=r$ and $\hat d_{\nu+M}\le(\nu+M+2)/\beta$ grows only linearly, so $\hat d_\nu\le2/(\beta^2-\theta^2)=c'$.

Consequently $\Delta_k=\sigma_{k+1}-\sigma_k=1/\Lambda+d_{k+1}$ and $d_{k+1}\le c'\Lambda/((k+2)(k+3))\le c'\theta^2/\Lambda$.

For (b): by (a), $d_\nu+d_{\nu+1}\le 2c'\Lambda/((\nu+1)(\nu+3))$, $\frac2\Lambda+d_{\nu+1}\le(2+c'\theta^2)/\Lambda$ and $q_{\nu+1}\le\Lambda/(\beta(\nu+2))$. So the first part of (I2) is at most
$$\frac{2c'(2+c'\theta^2)}{\beta}\cdot\frac{\Lambda}{(\nu+1)(\nu+2)(\nu+3)}=\frac{(2+c'\theta^2)(4+2c'\theta^2)}{\beta^3}\cdot\frac{\Lambda}{(\nu+1)(\nu+2)(\nu+3)},$$
using $c'\beta^2=2+c'\theta^2$. With $q_{\nu+1}q_{\nu+2}\le r^2$ and the same iteration (the tail tends to 0), $e_\nu\le c''\Lambda/((\nu+1)(\nu+2)(\nu+3))$ with $c''$ as stated and $\kappa=r^2$. $\square$

Numerically the ratios of $d_j$ and $e_j$ to their bounds reach $0.996$ and $0.989$, so the constants are nearly sharp.

## L2.3 Lemma E [proved]

From the definition of $\varepsilon_k$, together with $q_{k+2}d_{k+2}-q_{k+1}d_{k+1}=-q_{k+2}e_{k+1}-d_{k+1}^2$,
$$\Lambda^2(\varepsilon_{k+1}-\varepsilon_k)=1-\Lambda d_{k+1}-\Lambda^2q_{k+2}e_{k+1}-\Lambda^2d_{k+1}^2 .$$
- The three subtracted terms are positive (L2.2), which gives the upper bound $1$.
- By R1 and $\Lambda\le\theta(k+2)$ they are at most $c'\theta^2$, $rc''\theta^3$ and $c'^2\theta^4$, which gives the lower bound $-a_-$. $\square$

Numerically the observed range is $[-0.1447,\,1]$.

## L2.4 Lemma A [proved, with $0<\rho\le(1-\theta)/2$]

(a) On $\mathcal D(\mu_0)$ we have $|\Lambda'|\le\Lambda+\rho\mu_0\le(\theta+\rho)\mu_0$ and $|\mu+j|\ge(1-\rho)\mu_0+j$. Hence
$$|a_j|<\frac{(\theta+\rho)^2}{4(1-\rho)^2}\le\frac14$$
exactly when $\rho\le(1-\theta)/2$. For $\rho>(1-\theta)/2$, take $\mu=(1-\rho)\mu_0$, $\Lambda=\theta\mu_0$, $\Lambda'=\Lambda+\rho\mu_0$ and $\mu_0=n+1\to\infty$; then $|a_1|\to(\theta+\rho)^2/(4(1-\rho)^2)>\frac14$, so (a) fails.

(b) The denominator is $1+K_{j\ge1}(b_j/1)$ with $b_j=-a_j$ and $|b_j|\le\frac14$. Worpitzky's theorem (uniform version) then gives:
- the continued fraction converges uniformly on every set where $|b_j|\le\frac14$ for all $j$;
- all approximants and the limit $w$ satisfy $|w|\le\frac12$.

So every approximant denominator is nonzero; also $\mu+j\ne0$. The approximants are analytic, and the uniform limit $Q$ is analytic in the interior and continuous on $\mathcal D(\mu_0)$. Moreover $|Q|\le\frac{|\Lambda'|}{2|\mu+1|}\cdot\frac1{1-1/2}=\frac{|\Lambda'|}{|\mu+1|}\le\frac{(\theta+\rho)\mu_0}{(1-\rho)\mu_0+1}<1$, and the last inequality again uses $\rho\le(1-\theta)/2$.

(c) Worpitzky gives convergence but not the value, so the value is identified separately. Put $S_j(w)=\Lambda'/(2(\mu+j)-\Lambda'w)$. The $J$-th approximant is $Q_J=S_1\circ\dots\circ S_J(0)$. For real $\mu\ge n+1$ and $0<\Lambda'\le\theta(n+1)\le\theta(\mu+j)$:
- $S_j$ maps $[0,r]$ into $[0,r]$, since $r=\theta/(2-\theta r)$, and $S_j(0)>0$;
- $S_j$ is a contraction on $[0,1]$ with constant $(\theta/(2-\theta))^2$.

The true ratios $\tilde q_{\mu+j}=J_{\mu+j+1}(\Lambda')/J_{\mu+j}(\Lambda')$ lie in $(0,r]$. This is the real-order version of Lemma `lem:besselratio`, with the same proof: part (a) there is stated for real $\nu\ge\frac12$, and the recurrence (DLMF 10.6.1) and $\tilde q\to0$ hold for real orders. They satisfy $\tilde q_{\mu+j-1}=S_j(\tilde q_{\mu+j})$. Hence $|Q_J-\tilde q_\mu|\le(\theta/(2-\theta))^{2J}\to0$, which proves $Q=\tilde q_\mu\in(0,r]$.

The functional equation follows by passing to the limit in $Q_J(\mu)=S_1(Q_{J-1}(\mu+1))$; this works for complex arguments as well. $\square$

## L2.5 Lemma T [proved]

$\tau(k)=k-\Lambda q_{k+1}=\Lambda\sigma_k$ by A(c), and $\tau$ is real-analytic by A(b).

(a) Let $u(\mu)=-\Lambda\partial_\mu Q(\mu;\Lambda)$. Differentiating the functional equation gives $u(\mu)=Q(\mu)^2(2+u(\mu+1))$. Iterating, using $Q\le r$ and $u(\mu+M)\le\Lambda/(\rho(\mu+M))\to0$ (Cauchy's estimate, $|Q|<1$), we get $0<u\le2r^2/(1-r^2)=c_\Delta$. Then $\tau'(\nu)=1+u(\nu+1)\in[1,1+c_\Delta]$.

(b) For $l\ge2$, $\tau^{(l)}(\nu)=-\Lambda\partial_\mu^lQ(\nu+1)$. Cauchy's estimate on $|\mu-\mu_0|\le\rho\mu_0$, with $\mu_0=\nu+1$ and $|Q|<1$, gives $|\tau^{(l)}|\le\Lambda\,l!\,(\rho(\nu+1))^{-l}\le l!\,\theta\rho^{-l}(\nu+1)^{1-l}$, since $\Lambda\le\theta(n+1)\le\theta(\nu+1)$.

The statements about the inverse $\nu(x)$ follow from $\nu'=1/\tau'(\nu)$ and induction (inverse function rule). $\square$

## L2.6 Lemma Z [proved; $C_{j,l}$ not explicit]

Put $\sigma(\nu;\Lambda')=\nu/\Lambda'-Q(\nu+1;\Lambda')$ and
$$s_i(\nu)=\Lambda^{i+1}\partial^i_{\Lambda'}\sigma|_{\Lambda'=\Lambda}=(-1)^ii!\,\nu-h_i(\nu),\qquad h_i=\Lambda^{i+1}\partial^i_{\Lambda'}Q(\nu+1;\Lambda')|_{\Lambda'=\Lambda}.$$

**Agreement at integers.** For integers $k\ge n$, $Q(k+1;\Lambda')$ and $J_{k+2}(\Lambda')/J_{k+1}(\Lambda')$ are both analytic near $\Lambda'=\Lambda$ (since $J_{k+1}(\Lambda)>0$), and they agree on $(0,\Lambda]$ by A(c). By the identity theorem $s_i(k)=\Lambda^{i+1}\partial^i_\Lambda\sigma_k$. The $\Lambda'$-disc of Lemma A contains non-admissible and complex $\Lambda'$; analyticity there comes from the continued fraction, not from the Bessel ratio.

**Symbol bounds.** Points $(\mu,\Lambda)$ with $|\mu-\mu_0|\le\rho\mu_0/2$ have a bidisc of radii $\rho\mu_0/2$ inside $\mathcal D(\mu_0)$. Cauchy's estimates there give $|h_i^{(l)}(\nu)|\le l!\,i!\,\theta^{i+1}(2/\rho)^{l+i}(\nu+1)^{1-l}$. So each $s_i$ is a *symbol of order 1*: $|s_i^{(l)}|\le C_{i,l}(\nu+1)^{1-l}$.

**Bell structure.** By weighted homogeneity of the complete Bell polynomials ($x_i$ has weight $i$),
$$\mathcal Y_j=\Lambda^jY_j(\sigma,\partial\sigma,\dots)=Y_j(s_0,s_1,\dots,s_{j-1}),$$
with $s_0=\tau$. Every monomial of $Y_j$ other than $x_1^j$ has at most $j-1$ factors. Products of symbols add orders (Leibniz), so $\zeta_j:=Y_j(s_0,\dots)-s_0^j$ is a symbol of order $j-1$.

**Composition.** Composing with $\nu(x)$ preserves the order, by Faà di Bruno and Lemma T: a term $f^{(p)}(\nu)\prod\nu^{(i_t)}$ with $\sum i_t=l$ has order $(j-1-p)+(p-l)$. This gives (6.4). All constants depend only on $j,l,\theta,\rho$; they are uniform in $n\ge2$ and $\Lambda\in(0,\theta(n+1)]$, including $\Lambda\to0$. $\square$

## L2.7 Lemma H [proved]

The head map $v\mapsto(v_{n+j})_{j<m}$ is onto $\mathbb C^m$, because the $v^{(i)}$ exist, and $\dim V=m$. So it is bijective, and $v=\sum_iv_{n+i}v^{(i)}$ for every $v\in V$.

On $I$, i.e. $|t|\le1/L$, we have $|v^{(i)}|\le b_L\sum_k|v^{(i)}_k|\le b_L(1+T_i)$. By Cauchy–Schwarz and $\sum_i|v_{n+i}|^2\le\|v\|_\mu^2$, the Christoffel function of $V$ is at most $B_V^2$ on $I$. So every orthonormal basis of $V$ is bounded by $B_V$ there. $\square$

## L2.8 Proposition HD$_3$ [proved, with the smaller constants $2.619$, $13.389$, $18.565$]

Put $x_k=\tau(k)=\Lambda\sigma_k$ and $y_k=\Lambda^2\varepsilon_k$. By Lemma S(b),(c), $\Lambda^2Y_2=x^2-y$, so the coefficient sequences of $V$ ($m=3$) are exactly
$$w_k=\gamma_k\big(B_0+B_1x_k+B_2(x_k^2-y_k)\big),\qquad B\in\mathbb C^3.$$
For $k\ge n$, Lemmas R1 and E give
- (F1) $x_{k+1}-x_k\in[1,1+c_\Delta]$;
- (F2) $y_{k+1}-y_k\in[-a_-,1]$;
- (F3) $|\gamma_k/\gamma_{n+i}|\le r^{k-n-i}$ for $k\ge n+i$, by (I3).

**Construction of the dual vectors.** Fix $i$. Let $[f]$ be the second divided difference on the nodes $x_n,x_{n+1},x_{n+2}$, let $\ell_j$ be the Lagrange basis on these nodes, and let $L[y]$ be the quadratic interpolant of $y$.
1. Put $B_2=[e_i]/(1-[y])$ and $P(x)=\ell_i(x)+B_2L[y](x)$. Then $P$ is quadratic with leading coefficient $[e_i]+B_2[y]=B_2$.
2. So $G_i:=P(x)-B_2y\in\operatorname{span}\{1,x,x^2-y\}$ satisfies $G_i(x_{n+j})=\delta_{ij}$.
3. Then $v^{(i)}_k=(\gamma_k/\gamma_{n+i})G_i(x_k)$ lies in $V$ and satisfies $v^{(i)}_{n+j}=\delta_{ij}$.

The denominator is safe. Both slopes of $y$ lie in $[-a_-,1]$ by (F1),(F2), and $x_{n+2}-x_n\ge2$, so $|[y]|\le(1+a_-)/2$ and $1-[y]\ge(1-a_-)/2=0.419647$. This is where $a_-<1$ is used.

**Tail bounds.** For $k=n+u$, $u\ge3$, write $G_i(x_k)=\ell_i(x_k)-B_2\,(y_k-L[y](x_k))$, with
$$y_k-L[y](x_k)=(y_k-y_{n+2})-s_2(x_k-x_{n+2})-[y](x_k-x_{n+2})(x_k-x_{n+1}),$$
where $s_2\in[-a_-,1]$ is the last slope. By (F1),(F2):
- $|y_k-L[y](x_k)|\le(u-2)\big[(1+c_\Delta+a_-)+\tfrac{1+a_-}2(1+c_\Delta)^2(u-1)\big]$;
- $|\ell_i(x_k)|\le(1+c_\Delta)^2\pi_i(u)$, with $\pi_0=\frac{(u-1)(u-2)}2$, $\pi_1=u(u-2)$ and $\pi_2=\frac{u(u-1)}2$;
- $|[e_i]|\le(\frac12,1,\frac12)_i$.

With (F3),
$$T_i=\sum_{u\ge3}|v^{(i)}_{n+u}|\le\sum_{u\ge3}r^{u-i}\Big[(1+c_\Delta)^2\pi_i(u)+\tfrac{2|[e_i]|}{1-a_-}(u-2)\big((1+c_\Delta+a_-)+\tfrac{1+a_-}2(1+c_\Delta)^2(u-1)\big)\Big].$$
This evaluates to $T_0\le2.619$, $T_1\le13.389$, $T_2\le18.565$ (`level2_check.py`; geometric series, the truncation error is below $10^{-100}$). These imply the claimed $21.976$, $91.913$ and $96.472$.

Numerically, on a grid with $n\le1000$, $\sup T_i=(0.42,\,2.49,\,4.31)$. Two independent computations of $v^{(i)}$, from the Bessel matrix $c_{k-l}-c_{k+l+2}$ and from the node form, agree to $6\cdot10^{-5}$. $\square$

## L2.9 Proposition HD$_m$ [proved; $N(m)$, $T(m)$ not explicit]

Fix $m$. Below, $C$ denotes constants depending only on $m$ and $\theta$ (with $\rho=(1-\theta)/2$). Let $N_0=n+1$ and $X=\tau(n)$; then $0.35N_0\le X\le N_0$ for $n\ge2$.

By Lemma S(b),(c) and Lemma Z, every $w\in V$ has $w_k=\gamma_k\Phi(x_k)$, where
$$\Phi(x)=\sum_{j<m}B_j\big(x^j+\tilde\zeta_j(x)\big),\qquad \tilde\zeta_j=\zeta_j\circ\nu .$$
1. **Taylor expansion at $X$.** For $y\ge0$, $\Phi(X+y)=\sum_{i<m}c_iy^i+R(y)$ with
   $$c=D^{-1}(\hat B+E)DB,\qquad D=\operatorname{diag}(N_0^i),\quad \hat B_{ij}=\tbinom ji(X/N_0)^{j-i}\mathbf 1_{i\le j},\quad |E_{ij}|=\big|N_0^{i-j}\tilde\zeta_j^{(i)}(X)/i!\big|\le C/N_0 .$$
   By (6.4) and $\nu\ge n$ on $[X,\infty)$, the Taylor remainder of $\tilde\zeta_j$ is at most $CN_0^{j-1-m}y^m$, so $|R(y)|\le CN_0^{-1-m}y^m\sum_jN_0^j|B_j|$.
2. **Inverting the change of basis.** $\hat B$ is unipotent with bounded entries. Hence for $N_0\ge N_1(m)$, $\|(\hat B+E)^{-1}\|\le C$, so $\sum_jN_0^j|B_j|\le CN_0^{m-1}\sum_i|c_i|$, and therefore $|R(y)|\le CN_0^{-2}y^m\sum_i|c_i|$.
3. **Head.** The nodes $y_i=x_{n+i}-X\in[i,(1+c_\Delta)i]$ ($i<m$) have gaps $\ge1$ (Lemma T(a)). So the inverse Vandermonde matrix is bounded by $A_m\le m(1+1.46m)^{m-1}$. Hence $\sum|c_i|\le A_m\big(\max_i|\Phi(x_{n+i})|+CN_0^{-2}\sum|c_i|\big)$, and for $N_0\ge N(m)$, $\sum|c_i|\le2A_m\max_i|\Phi(x_{n+i})|$.
4. **Tail.** For $k\ge n+m$, $y_k\le(1+c_\Delta)(k-n)$ gives $|\Phi(x_k)|\le C(1+k-n)^m\max_i|\Phi(x_{n+i})|$.
5. **Decay of $\gamma$.** $|\Phi(x_{n+i})|=|w_{n+i}|/|\gamma_{n+i}|\le|w_{n+i}|/|\gamma_{n+m-1}|$ and $|\gamma_k/\gamma_{n+m-1}|\le r^{k-n-m+1}$ by (I3). Therefore
   $$\sum_{k\ge n+m}|w_k|\le C\sum_{p\ge1}r^p(m+p)^m\max_{i<m}|w_{n+i}|=:T(m)\max_{n\le k<n+m}|w_k| .$$

Only upper bounds on the ratios $\gamma_{k+1}/\gamma_k$ are used. So the super-geometric decay for small $\Lambda$, which is what defeated the level-1 Gram approach, does no harm.

**Consequences.** The head map is injective on $V$, hence bijective. The dual vectors exist with $T_i\le T(m)$, and Lemma H gives the bound $b_{1.24}\sqrt m(1+T(m))$. In particular, the level-1 missing Lemma S($m$) holds for $\theta=0.7254$ and $n\ge N(m)$, with $K_m=m+T(m)$. $\square$

## L2.10 R2 [proved, $C=2190$]

Let $m=3$. By §1.1–1.2 of level 1, $D=0$ gives $1$, $D<0$ reduces to $D>0$, and $n=1$ gives $\Xi_{1,3,D}\cong\Xi_{3,1,D}$, which has constant $3.31$ by Theorem `thm:D`. Let $n\ge2$ and $D>0$.

- **Below, $D\le1.17(n+1)$.** Take $L=1.24$, so $\Lambda=0.62D\le\theta(n+1)$. HD$_3$ and Lemma H give $B_V=b_{1.24}\big(\sum(1+T_i)^2\big)^{1/2}=41.53$. With the Chebyshev block (bounded by $b_{1.24}$), (`eq:CL`) gives $C\le41.53\cdot0.88857=36.90$.
- **Above, $D>1.17(n+1)$, $n\ge n_1=25168$.** Use the level-1 explicit R4 argument (§2.2–2.3) with $m=3$ and $\varepsilon=0.63$. Replace the Remez constant by the exact value $c_R(3)=\lambda_{\min}\big(\int_{-1/3}^{1/3}U_aU_b\,d\mu\big)_{a,b<3}=0.0041612$; the entries have closed forms via $t=\cos\varphi$, see `r2_constants.py`. Then:
  - $K(\varepsilon)=5575.7$ and $\Lambda_1=44170.7$;
  - for $n\ge n_1$, $\Lambda=1.5D>1.755(n+1)\ge\Lambda_1$, and $\sqrt2D>1.6546(n+1)\ge1.63(n+3)$ for $n\ge132$, so the R4 hypothesis holds;
  - hence $C\le C_{\rm expl}=0.64195\cdot2\sqrt3\,b_3(1+a(\delta_\varepsilon))/c_R=2189.2$.
- **Finitely many $n$: $2\le n<n_1$.** Use the weight $\mathbf 1_{3I}$ and any orthonormal basis of $\mathcal H$ in $L^2(3I)$. The inequality (`eq:BE`) quoted in the paper (Borwein–Erdélyi) gives $K_{\mathbf 1_{3I}}(x,x)\le N$ on $I$. It extends from $N$ distinct frequencies to multisets by uniform limits on $3I$, via the map $\Phi$ of Proposition `prop:limits`. So $C\le\sqrt{n+3}\le\sqrt{25170}=158.7$.

Altogether $\Xi_{n,3,D}$ has a $2190$-good pair for all $n\ge1$ and $D\in\mathbb R$. This is explicit, and the claimed $5266$ follows a fortiori.

**Note on the correction to level 1 §2.2(iv).** The bound $M\le K(\varepsilon)\Lambda^{-2}$ holds for all $\Lambda>0$: all three terms carry exactly $\Lambda^{-2}$, and the extra $\Lambda^{-1}$ written at level 1 was a harmless overestimate. The level-1 $K(\varepsilon)$ formula is the one used here.

## L2.11 R3 [proved, qualitative]

Fix $m$, and take $n\ge n_*(m)=\max\{N(m),10m\}$ and $D>0$.
- **Below, $D\le1.17(n+1)$:** HD$_m$ with $L=1.24$ gives $C\le\max\{b_{1.24}^{1/2},\,0.88857\,b_{1.24}\sqrt m(1+T(m))\}$.
- **Above, $D>1.17(n+1)$:** $\sqrt2D>1.6546(n+1)\ge1.5(n+m)$ because $n\ge9.71m$, so level-1 R4 with $\varepsilon=\frac12$ gives the constant $C(m,\frac12)<\infty$.
- **Remaining cases:** for $n<n_*(m)$, the bound (`eq:BE`) gives $\sqrt{n+m}$; $D\le0$ and the symmetry are as in level 1.

Hence $C(m)<\infty$ for all $n$ and $D$. It is not explicit, because $N(m)$, $T(m)$ and the small-$\Lambda$ part of $C(m,\frac12)$ are not. The "consequently" clause follows by level-1 §1.2. With HD$_3$, R2 above gives the explicit $C(3)=2190$.

## L2.12 Hypothesis checks requested by the coordinator

- **Worpitzky in Lemma A.** The theorem applies to $1+K(-a_j/1)$ and needs $\sup_j|a_j|\le\frac14$ on the whole domain. Uniformly in $\mu_0\ge n+1$, this holds exactly when $\rho\le(1-\theta)/2$. It gives convergence, uniformity, analyticity of the limit and $|{\rm tail}|\le\frac12$, but not the identification with $J_{\mu+1}/J_\mu$. That identification needs the separate contraction argument of A(c), with positivity of $J_\mu$ for real orders from Lemma `lem:besselratio`(a).
- **Uniformity in $n$ and $\Lambda$.** Every constant in §§L2.2–L2.9 depends only on $\theta$ (and on $m,j,l$ where indicated). The bounds use only $\Lambda\le\theta(n+1)\le\theta(\nu+1)$ and $n\ge2$. The limit $\Lambda\to0$ is harmless: the node functions tend to $\tau(\nu)=\nu$, and the decay of $\gamma$ enters only through upper bounds.
- **Transition $D\approx n$.** At level 2 the below regime ends at $D=1.17(n+1)$, where R4 takes over for $n\ge n_*(m)$ (respectively $n\ge n_1$ for R2). The window between $1.17(n+1)$ and the R4 threshold is empty for these $n$.
