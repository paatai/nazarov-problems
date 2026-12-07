# Hostile audit B — green-potential (N006): constructor B's counterexample in the class (R4)

Curated by Paata Ivanisvili

Status: **final (version 3)**.

**Summary.** Every step of constructor B was re-derived and no gap was found. Overall verdict: **VALID WITH FIXES**, with one minor wording
fix (F1, Lemma 1.3(2): "for every $s$" should be "for a.e. $s$") and one optional wording note (F2). Per item, the class (R4), $\|H_0\|=\infty$, the failure of
(8.2), (8.3), (8.5), (8.6), the S3 claim and the no-doubling claim are VALID; boundedness is VALID WITH FIXES (F1) and conditional exactly on the
paper's Prop. 7.3. The conditional inputs are quoted exactly from the final paper. Independent numerics (constants, and direct evaluation of
$\mathcal U,\mathcal W,\mathcal V$ at 60 cone points for each of $N=13,14$) agree, with wide margins. Novelty: **NEW AS FAR AS WE CAN TELL** (§3).

**Audited version.** `targets/green-potential/constructor_B.md` (51182 bytes, md5 `785aba1c…`, 2026-12-07 09:58), with
`code_B/check_B.py` (md5 `3755414d…`). Reference: the FINAL paper `paper/green-potential/main.tex` (md5 `a4c64725…`) and its PDF.
The numbering used by constructor B was checked against the PDF: Lemma 2.6 (transfer), Prop. 4.1 (bounded weights), Lemma 6.1
(zeros), Lemma 6.2 = (G1)–(G4), Thm 6.3 (LSSU + Lacey), Prop. 6.4, Cor. 6.5, Lemma 7.1 (stage $N$), Lemma 7.2 (gluing), Prop. 7.3
(glued pair bounded), Lemma 7.4 (cones), Prop. 7.5 ($\|H_0\|\ge c_\star\sqrt N$), equations (6.1) = `eq:deltaz`, (7.1) = `eq:dnm`,
(7.3) = `eq:gradP`, (7.4) = `eq:smeared`, (7.5) = `eq:normal`, Problems 8.3, 8.4. All references in constructor B are correct.

**Method.** Every displayed inequality of constructor B §§1–7 was re-derived by hand (record below). `code_B/check_B.py` was
rerun: its output is byte-identical to `code_B/check_B_output.txt`. Independent numerics are in `code_auditB/` (§2 below).

---

## 1. Line-by-line check

### 1.1 Tools (constructor B §1.3)

* **Lemma 1.1(1)** $dm(\Phi(t))=\frac{dt}{\pi(1+t^2)}$: $\Phi'(t)=\frac{2i}{(t+i)^2}$, $|\Phi'(t)|=\frac2{1+t^2}$. Correct.
* **Lemma 1.1(2)** $a\circ\Phi=P_{\mathbb H}[a\circ\Phi]$ for every $a\in L^1(\mathbb T)$: the kernel identity
  $P_{\Phi(\zeta)}(\Phi(t))=\frac{\eta(1+t^2)}{|t-\zeta|^2}$ is pointwise in $t$, so the paper's support hypothesis in Lemma 2.6(ii) is indeed
  not needed. The derivative identity is the chain rule for $\partial_\zeta$ with $\Phi$ holomorphic ($\partial_\zeta\bar\Phi=0$). Correct.
  (This matters: $\tilde w=w+u$ does not vanish outside $\Phi([0,1])$.)
* **Lemma 1.1(3)** I recomputed $\Phi(\zeta)-\Phi(\zeta')=\frac{2i(\zeta-\zeta')}{(\zeta+i)(\zeta'+i)}$ and
  $1-\overline{\Phi(\zeta)}\Phi(\zeta')=\frac{-2i(\zeta'-\bar\zeta)}{(\bar\zeta-i)(\zeta'+i)}$; with $|\bar\zeta-i|=|\zeta+i|$ the ratio is $\frac{|\zeta-\bar\zeta'|}{|\zeta-\zeta'|}$, and
  $|\zeta-\bar\zeta'|^2=|\zeta-\zeta'|^2+4\eta\eta'$. So $G(\Phi\zeta,\Phi\zeta')=\frac12\log(1+X)$, and $\log(1+X)\ge\frac X{1+X}$. Each of the four densities
  $|b'|^2a$, $|a'||b'|$, $K|a'||b'|/b$, $K|a'||b'|/a$ carries exactly one factor $|\Phi'|^{-2}$, which cancels $dA(z')=|\Phi'|^2dA(\zeta')$.
  The definitions of $K,M,N$ agree with the paper's (§1: $M=G(K|w'||v'|/v)$, $N=G(K|w'||v'|/w)$). Correct.
* **Lemma 1.1(4)** (transfer of $(H_0f,g)$ for arbitrary weights): the proof of the paper's Lemma 2.6(ii) uses the weights only through
  $u\circ\Phi=P_{\mathbb H}[u\circ\Phi]$ and the invariance of $|w'/w||v'/v|\,dA$; with Lemma 1.1(2) both hold for all weights.
  $1-|\Phi(\zeta)|\ge\frac12(1-|\Phi(\zeta)|^2)=\frac{2\eta}{|\zeta+i|^2}\ge\frac{2\eta}9$ on $\{|\zeta|\le2\}$. Correct.
* **Lemma 1.2** $|\nabla_\zeta\frac{\eta}{|t-\zeta|^2}|=|t-\zeta|^{-2}$ (as $\frac\eta{|t-\zeta|^2}=\mathrm{Im}\frac1{t-\zeta}$); differentiation under the integral is
  dominated by $C_K(1+t^2)^{-1}$; $\int_{\mathbb R}\min(d^{-2},(t-\xi)^{-2})dt=\frac4d$. Correct.
* **Lemma 1.3(1)** (local bound) uses only unitarity of $H$ on $L^2$ and $|f|^2\le(\mathrm{ess\,sup}_\Gamma a)|f|^2a^{-1}$. Correct.
* **Lemma 1.3(2)** (far bound): $|\cot x-i|=1/|\sin x|$, $2|\sin\frac{\theta-\tau}2|=|s-t|$, Cauchy–Schwarz using $f=0$ a.e. on $\{a=0\}$
  (part of the definition of $L^2(a^{-1})$). Correct. *Wording (minor, F1):* "for every $s\in\mathbb T\setminus\Gamma$" should read "for
  a.e. $s$": $Hf=\tilde f-i\hat f(0)$ is defined a.e., and one uses the classical fact (also used in the paper's proof of (2.3)) that the
  truncated conjugate integrals converge to $\tilde f$ a.e.; at such $s\notin\Gamma$ they are eventually constant.
* **Lemma 1.4** $|\Phi(x)-\Phi(y)|^2=\frac{4(x-y)^2}{(1+x^2)(1+y^2)}$; the conformal factors cancel exactly. Combined with Lemma 1.3(2) the
  factor $4\cdot\frac1{4\pi^2}=\frac1{\pi^2}$ used in Props. 4.2, 4.3 is right.

### 1.2 The perturbation $U$ and Lemma 2.1

* Definitions: $\ell_N=\frac{c_0}4 24^{-N}=\frac{c_0}4\lambda_N3^{-N}$, $u_N=\epsilon_N/16=\frac{c_0^2}{256}9^{-N}$, $a_N=\kappa N^28^{-N}$, $b_N=\kappa2^{-N/2}$, $\kappa=\frac1{100}$.
  $U$ is well defined (dips $\subset L_N\subset A_N\subset B_N$, the $B_N$ pairwise disjoint), Borel, with values in $(0,\kappa]$.
* (1): left end of $B_N$ minus right end of $B_{N+1}$ $=\frac182^{-N}-\frac{25}{128}8^{-N}\ge\frac{39}{512}2^{-N}$ (uses $8^{-N}\le\frac142^{-N}$); right end of
  $B_1=\frac12+\frac{17}{128}+\frac18<1$; $8^{-N}\le2^{-N-2}$ iff $N\ge1$. Correct.
* (2): $|\hat z-\hat z'|\ge\lambda(\delta_z+\delta_{z'})\ge2c_0\lambda3^{-N}>2\ell_N=\frac{c_0}2\lambda3^{-N}$ (by (6.1), $k\le N-1$); half-width of $T_N(J_z)$ is
  $\lambda\epsilon_N=\frac{c_0^2}{16}\lambda9^{-N}\le\frac12\ell_N$ iff $c_03^{-N}\le2$. Correct.
* (3): $u_N\le a_N$ (trivially, $c_0^2/256<10^{-8}$); $a_N\le b_N$ iff $N^2\le(8/\sqrt2)^N$, true for all $N\ge1$. Correct.
* (4): for $\zeta\in\widehat S_z$, $\mathrm{dist}(\zeta,\mathbb R\setminus A_N)\ge\frac\lambda{16}+8^{-N}-\frac{\rho\lambda}3\ge8^{-N}$ since $\rho/3<1/16$. Correct.

### 1.3 Integrability (Lemma 3.1) — class (R4)

Recomputed: $\#\widehat Z_N=2^N-1$; $\frac{2\ell_N}{u_N}=\frac{128}{c_0}(\frac38)^N$, sum over $N$ of $2^N\cdot$ this $=\frac{384}{c_0}=279936$; $|A_N|=\frac{25}88^{-N}$,
$\sum_N\frac{25}{8\kappa N^2}=\frac{25\pi^2}{48\kappa}=514.04$; $|B_N|=\frac988^{-N}+2^{-N-1}$, $\sum_N|B_N|/b_N=144.87$; rest $\le\pi/\kappa$. Total
$\int_{\mathbb R}U^{-1}\frac{dt}{1+t^2}\le2.809\cdot10^5$, so $\int_{\mathbb T}u^{-1}dm\le8.95\cdot10^4$. Then $\tilde w^{-1},\tilde v^{-1}\le u^{-1}$, $\tilde w,\tilde v\in L^1$, $\tilde w,\tilde v\ge u>0$
everywhere, and $|\log\tilde w|\le\tilde w+\tilde w^{-1}$. **Class (R4) (hence (R2), (R3), (R5)): VALID.**

### 1.4 The splitting inequality (Lemma 4.1) — exact form and constant

For $f\in L^2((a_1+a_2)^{-1})$, $f_i=fa_i/(a_1+a_2)$: $f_i$ vanishes on $\{a_i=0\}$, $f=f_1+f_2$ a.e., and
$\sum_i\int|f_i|^2a_i^{-1}=\int|f|^2(a_1+a_2)^{-1}$ (exact). $Hf=Hf_1+Hf_2$ a.e. ($H$ linear on $L^1$, $f_i\in L^2(a_i^{-1})\subset L^1$). For each $j$:
$\|Hf\|_{L^2(b_j)}\le\sum_i\|H\|_{a_i,b_j}\|f_i\|\le(\sum_i\|H\|^2_{a_i,b_j})^{1/2}\|f\|$; squaring and summing over $j$ with
$\|Hf\|^2_{L^2(b_1+b_2)}=\sum_j\|Hf\|^2_{L^2(b_j)}$ gives
$$\|H\|^2_{a_1+a_2,\,b_1+b_2}\le\sum_{i,j}\|H\|^2_{a_i,b_j}\qquad\text{(constant 1).}$$
With $(a_1,a_2,b_1,b_2)=(w,u,v,u)$ the four pairs are $(w,v)$, $(u,v)$, $(w,u)$, $(u,u)$ exactly as in (4.1). This is a correct, precise
form of the paper's §8 remark. **VALID.**

* $(w,v)$: (C1) is verbatim the paper's Prop. 7.3: $\|H\|\le\frac2\pi(2(\mathfrak N+1)^2+3)^{1/2}$ (conditional input).
* $(u,u)$: Prop. 4.1(i) of the paper gives $\|H\|_{u,u}\le\|u\|_\infty\le\kappa$. Correct.

### 1.5 The pair $(u,v)$ (Prop. 4.2)

* **Sup bound for $v$ on copy $M$.** Constructor B uses $\sup\widehat V_M\le C_V(\frac94)^M$, $C_V=2(16/c_0^2)^{1-\alpha}=721.99$. *This bound is not stated in
  the paper* (the paper states only $V_N\le1/(2\epsilon_N)$, Lemma 7.1(a), which would be far too weak here: $a_M/(2\epsilon_M)\to\infty$). It is
  derived in one line from the paper's (G1), $\omega(B(y,t))\le4t^\alpha$, with $t=\epsilon_M$: $V_M\le2\epsilon_M^{\alpha-1}$ and $9^{1-\alpha}=\frac94$. I checked
  the derivation; it is correct, and (G1) is proved in the paper unconditionally.
* Local part: $f\mathbf 1_{\Phi(A_M)}$, $U\le a_M$ on $A_M$, target $v_M$: $\le C_V(\frac94)^Ma_M\|f\mathbf 1_{\Phi(A_M)}\|^2$. Since $(\frac94)^Ma_M=\kappa M^2(\frac9{32})^M$ the max is at
  $M=2$: $2.2844$. Correct.
* Far part: $\Gamma=\Phi(\mathbb R\setminus A_M)\cup\{1\}$ is closed and disjoint from $\Phi(\mathrm{supp}\,\widehat V_M)$; inner integral
  $\le b_M\cdot2\cdot8^M+\kappa\cdot2\cdot2^{M+2}$ by Lemma 2.1(4); times $\|\widehat V_M\|_1=8^{-M}$ gives $\pi^{-2}(2b_M+8\kappa4^{-M})$. Correct.
* Summation: $(\alpha+\beta)^2\le2\alpha^2+2\beta^2$, $A_M$ disjoint. $B_{uv}^2=4.5840$. **VALID.**

### 1.6 The pair $(w,u)$ (Prop. 4.3)

* **Sup bound for $w$ on copy $N$**: $w\le\max_zs_z/(2\epsilon_N)\le1/(2\epsilon_N)$ — exactly the paper's Lemma 7.1(a) ("$W_N\le1/(2\epsilon_N)$, as $s_z\le1$").
* (i) target dips of copy $N$ ($u=u_N=\epsilon_N/16$), source $f_N$: local bound $\frac{\epsilon_N}{16}\cdot\frac1{2\epsilon_N}=\frac1{32}$. Correct. This is the only place where
  the dip level enters, and Lemma 7.1 of constructor B (checked in §1.10) shows the dip is necessary.
* (ii) target dips of copy $N$, source other copies: $\Gamma_N$ is closed (the intervals $T_M(J_z)$ accumulate only at $0$), disjoint from
  $\Phi(\mathcal D_N)$; $d_{NM}\ge2^{-\min(N,M)-2}$ ((7.1)); $\frac95\cdot16\,(\sum_{M<N}2^{-M}+4^N\sum_{M>N}8^{-M})\le\frac{1152}{35}$. Correct.
* (iii) target $\Lambda_0$ (complement of the dips and of $-1=\Phi(0)$), source all of $f$: $\Gamma=\Phi(\{0\}\cup\bigcup T_N(J_z))$ closed, $\Gamma\cap\Lambda_0=\emptyset$
  since $T_N(J_z)\subset D_{\hat z}$. For $x\in T_N(J_z)$: $|x-y|\ge\ell_N/2$ on $A_N\setminus\mathcal D_N$, $\ge8^{-N}$ on $B_N\setminus A_N$, $\ge2^{-N-2}$ off $B_N$;
  inner integral $\le\frac{4a_N}{\ell_N}+2b_N8^N+8\kappa2^N$. Correct.
* (iv) combination: the factor 2 is applied only on the dip targets (i)+(ii), not on (iii); $\sum_N\frac2{32}\|f_N\|^2=\frac1{16}\|f\|^2$.
  $8^{-N}a_N/\ell_N=\frac{4\kappa}{c_0}N^2(\frac38)^N$, $\sum_NN^2x^N=\frac{x(1+x)}{(1-x)^3}=\frac{264}{125}$ at $x=\frac38$; $B_{wu}^2=45.0039$. **VALID.**

### 1.7 Theorem 4.4

$\|H\|^2_{\tilde w,\tilde v}\le\frac4{\pi^2}(2(\mathfrak N+1)^2+3)+4.5841+45.0039+10^{-4}\le\frac4{\pi^2}(2(\mathfrak N+1)^2+3)+49.6$. **VALID, conditional exactly
on the paper's Prop. 7.3** (i.e. on Cor. 6.5 = Thm 6.3 [LSSU]+[L] applied via Prop. 6.4), as stated.

### 1.8 The lower bound for $H_0$ (Lemmas 5.1, 5.2, Prop. 5.3)

**Lemma 5.1.** $\mathcal U=u_N+P_{\mathbb H}[g]$ with $g=U-u_N$; $g=0$ on $\mathcal D_N\supset D_{\hat z}$, $|g|\le a_N$ on $A_N\setminus\mathcal D_N$, $|g|\le b_N$ on $B_N\setminus A_N$,
$|g|\le\kappa$ off $B_N$ (Lemma 2.1(3); on other copies $0<U\le\kappa$). In the cone, $|\xi-\hat z|\le\eta$, so $|t-\hat z|\le|t-\xi|+\eta\le\sqrt2|t-\zeta|$, and
$\int_{|t-\hat z|\ge\ell_N}2|t-\hat z|^{-2}dt=4/\ell_N$. Lemma 2.1(4) (which is stated for both $A_N$ and $B_N$, and for points of the cones) gives
$\mathrm{dist}(\zeta,\mathbb R\setminus A_N)\ge8^{-N}$, $\mathrm{dist}(\zeta,\mathbb R\setminus B_N)\ge2^{-N-2}$, and Lemma 1.2 turns these into $4\cdot8^N$ and $4\cdot2^{N+2}$. Summing:
$\frac1\pi\int|g||t-\zeta|^{-2}\le\frac4\pi(\frac{a_N}{\ell_N}+b_N8^N+4\kappa2^N)=\Xi_N$; the gradient bound is Lemma 1.2, and the value bound follows from
$P_{\mathbb H}[g](\zeta)=\frac1\pi\int g(t)\frac{\eta\,dt}{|t-\zeta|^2}\le\eta\cdot\frac1\pi\int|g||t-\zeta|^{-2}dt$. The closed form of $\Xi_N/8^N$ is right; I recomputed $\Xi_{13}/8^{13}=0.018337$ and $\Xi_{12}/8^{12}=0.041517$, and each of
the three terms of $\Xi_N/8^N$ is decreasing for $N\ge3$. **VALID.**

**Lemma 5.2.** Each displayed step re-derived:
* (I) $\frac{\lambda s_z}{\pi r^2}\ge\frac{\lambda(2/9)^k}{\pi\rho^2\lambda^29^{-k-1}}=\frac{9\cdot2^k}{\pi\rho^2\lambda}\ge\frac{9\cdot8^N}{\pi\rho^2}$, so $\Xi_N\le\frac{8^N}{25}\le\frac{\pi\rho^2}{225}\frac{\lambda s_z}{\pi r^2}=\frac{\delta_1}2\frac{\lambda s_z}{\pi r^2}$.
* (II) $\frac{\lambda s_z\eta}{\pi r^2}\ge\frac{\lambda s_z}{2\pi r}\ge\frac{3(2/3)^k}{2\pi\rho}$ (using $\eta\ge r/\sqrt2$), and $u_N\cdot\frac{2\pi\rho}3(\frac32)^N=\frac{\pi c_0^2\rho}{384}6^{-N}=\delta_2$.
* (III) $P_{\mathbb H}[\widehat V_N]\ge\frac{16}{25}(\frac92)^k\frac\eta{\pi\lambda}\ge\frac{16}{25\pi}8^N\eta$ (this is (C4.d)), and $\eta\ge r/\sqrt2\ge2\sqrt2\lambda\epsilon_N$ gives $P_{\mathbb H}[\widehat V_N]\ge\frac{32\sqrt2}{25\pi}\epsilon_N$.
* (a~) $|\nabla\widetilde{\mathcal W}|\ge(\frac12-\frac{\delta_1}2)\frac{\lambda s_z}{\pi r^2}$; $\widetilde{\mathcal W}\ge\mathcal W\ge P_{\mathbb H}[\widehat W_N]\ge\frac{16}{25}\frac{\lambda s_z\eta}{\pi r^2}$ ((C4.c) with $\varphi=1$, $\varphi_z=1$, which is a
  legitimate instance of the paper's statement (c)); $\widetilde{\mathcal W}\le(3+\frac{\delta_1}2+\delta_2)\frac{\lambda s_z\eta}{\pi r^2}=3(1+\delta_3)\frac{\lambda s_z\eta}{\pi r^2}$; the ratio is
  $\frac{\frac14(1-\delta_1)}{3(1+\delta_3)\eta}=\frac{\theta_a}{12\eta}$, with $|\widetilde{\mathcal W}'|=\frac12|\nabla\widetilde{\mathcal W}|$ (the paper's convention (7.3)).
* (b~) $\partial_\eta\widetilde{\mathcal V}\ge\partial_\eta\mathcal V-|\nabla\mathcal U|\ge\frac{192}{625\pi}(\frac92)^k\lambda^{-1}-\frac{8^N}{25}$, and $(\frac92)^k\lambda^{-1}\ge8^N$; $\theta_b=1-\frac{625\pi}{25\cdot192}=1-\frac{25\pi}{192}$.
* (d~) $\widetilde{\mathcal V}\le2P_{\mathbb H}[\widehat V_N]+u_N+\Xi_N\eta$ with $u_N\le\frac{25\pi}{512\sqrt2}P_{\mathbb H}[\widehat V_N]=0.1085\,P_{\mathbb H}[\widehat V_N]$ and $\Xi_N\eta\le\frac{8^N\eta}{25}\le\frac\pi{16}P_{\mathbb H}[\widehat V_N]$.

**VALID.**

**Proposition 5.3.** Test functions as in the paper's Prop. 7.5. Since $\tilde w\ge w$, $\tilde v\ge v$ and $F$ vanishes where $W=0$,
$\|f\|^2_{L^2(\tilde w^{-1})}\le\frac1\pi\int\varphi^2\widehat W_N=\frac\lambda\pi\sum_{k<N}2^k(\frac94)^k(\frac29)^k=\frac{\lambda N}\pi$, and $\|g\|^2_{L^2(\tilde v^{-1})}\le\frac1\pi\int\widehat V_N=\frac\lambda\pi$. The transfer
(Lemma 1.1(4)) and $1-|\Phi(\zeta)|\ge\frac{2\eta}9$ on $\{|\zeta|\le2\}$ give the displayed cone integral. Per cone, the product of the four factors and
$\frac29$ is $\theta\frac{c_4}9\varphi_z\frac\eta{r^2}$; with $\int_{\widehat S_z}\eta r^{-2}dA\ge\rho\lambda|G_z|/\sqrt2$ the contribution of $z$ is $\theta\frac{c_4\rho\lambda}{27\sqrt2}2^{-k}$, the sum over
$Z_{<N}$ is $\theta\frac{c_4\rho}{27\sqrt2}\lambda N$, and dividing by $\|f\|\|g\|\le\frac{\lambda\sqrt N}\pi$ gives $\theta c_\star\sqrt N$. **VALID** (the lower bound holds for every
$N\ge13$, hence $\|H_0\|_{(\tilde w,\tilde v)}=\infty$).

**Margins (all $N\ge13$; "actual" is $N=13$).**

| ingredient | requirement | proved margin | actual margin at $N=13$ | numerics at cone points ($N=13$, §2.3) |
|---|---|---|---|---|
| Lemma 5.1 | $\lvert\nabla\mathcal U\rvert\le\Xi_N$, $\mathcal U-u_N\le\Xi_N\eta$ | — | — | max ratios $0.499$, $0.533$ |
| threshold | $\Xi_N\le8^N/25$ | $\Xi_N/8^N$ decreasing | $\Xi_{13}/8^{13}=0.0183$ ($=0.46\cdot\frac1{25}$) | — |
| (a~) | $\lvert\widetilde{\mathcal W}'\rvert/\widetilde{\mathcal W}\ge\theta_a/(12\eta)$ | $\Xi_N\le\delta_1\cdot\frac12\frac{\lambda s_z}{\pi r^2}$, $\delta_1=8.3\cdot10^{-10}$; $u_N\le10^{-21}\frac{\lambda s_z\eta}{\pi r^2}$ | same | $12\eta\lvert\widetilde{\mathcal W}'\rvert/\widetilde{\mathcal W}\ge5.76$ (needs $\ge\theta_a$) |
| (b~) | $\lvert\widetilde{\mathcal V}'\rvert\ge\theta_b\frac{96}{625\pi}(\frac92)^k\lambda^{-1}$ | $\Xi_N\le0.409\cdot\frac{192}{625\pi}8^N$ | $0.1875$ | ratio $\ge44.7$ (needs $\ge0.591$) |
| (d~) | $\widetilde{\mathcal V}\le\frac2{\theta_d}P_{\mathbb H}[\widehat V_N]$ | $u_N\le0.1085P$, $\Xi_N\eta\le0.196P$ | $u_N\le0.1085P$, $\Xi_N\eta\le0.090P$ | $\widetilde{\mathcal V}/P_{\mathbb H}[\widehat V_N]\le1.0071$ (needs $\le2.305$) |
| total | $\theta=\theta_a\theta_b\theta_d$ | $0.51278$ | — | — |

The binding constraint is (b~), as constructor B says; (b~) would already hold (with a smaller $\theta_b$) from $N=11$, where
$\Xi_N<\frac{192}{625\pi}8^N$ first holds.

### 1.9 Failure of (8.2), (8.3), (8.5), (8.6) (Lemmas 6.1, 6.2, Prop. 6.3)

Checked against the paper's display of the conditions (main.tex lines 77–88): (8.2) is $G(|v'|^2w)\le Cv$, (8.3) is $G(|w'|^2v)\le Cw$,
(8.5) is $M\le Cw$, (8.6) is $N\le Cv$, with $M=G(K|w'||v'|/v)$, $N=G(K|w'||v'|/w)$. Constructor B divides by the right weight in each case.

* **Lemma 6.1(i).** $\|\widehat W_N\|_1\le\frac95\lambda$ gives $P_{\mathbb H}[\widehat W_N](\zeta_0)\le\frac9{5\pi}$; the other copies give $\le\frac{9\lambda}{5\pi}\cdot16\sum_{M\ne N}8^{-M}4^{\min(N,M)}$
  with $\sum\le1+\frac{2^{-N}}7\le\frac87$; $\mathcal U\le\kappa$. Values $0.58296$, $0.32831$. Correct.
* **Lemma 6.1(ii).** $|\xi_0-\hat z|\le\frac\lambda2$, $r\le\frac{\rho\lambda}3$; $X\ge\frac4{1.25006}\frac\eta\lambda=3.19985\frac\eta\lambda$; $X\le\frac{4\rho/3}{(1-\rho/3)^2}=2.29\cdot10^{-4}$; $G_{\mathbb H}\ge1.5996\frac\eta\lambda$. Correct.
* **Lemma 6.2(a).** $\frac14(1-\delta_1)\frac{\lambda s_z}{\pi r^2}\cdot\theta_b\frac{96}{625\pi}(\frac92)^k\lambda^{-1}$ and $s_z(\frac92)^k=1$. Correct.
* **Lemma 6.2(b).** For $\zeta\in\widehat S'_z$, $B(\zeta,r/20)\subset\widehat S_z$ (radii in $[0.95r,1.05r]\subset[7.6\lambda\epsilon_N,0.525\rho\lambda|G_z|]$; angle moves by
  $\le\arcsin\frac1{20}<\frac\pi{12}$, so it stays in $[\frac\pi4,\frac{3\pi}4]$); $X\ge1600\cdot\frac{\sqrt3}2(\frac{\sqrt3}2-\frac1{20})=1130.7$; $G\ge3.5165$;
  $3.515\cdot\frac{\pi}{400\cdot1.1025}=0.02504$. Correct.
* **Lemma 6.2(c).** $d=\mathrm{dist}(\xi',E)\ge\delta_z-\rho|G_z|\ge\frac78c_0|G_z|$; $\epsilon_N/d\le c_03^{-N}/14$; $(\frac{14}{13})^2$ factor; layer cake with (G1) at the centre
  $\xi'\notin E$. The paper's (G1) is stated without restriction on the centre and its proof never uses $y\in E$ (and the paper itself applies (G1)
  at arbitrary $\xi$), so (C3) "for all $y\in\mathbb R$" is a faithful reading. $C_{\rm up}=3.0403\cdot10^5$. Correct (and very crude: numerically the
  ratio is $\le7.4\cdot10^{-5}$, §2.3).
* **Prop. 6.3.** The four polar integrals, $R_0\le R/2$ (from $8\epsilon_N\le\rho3^{-N}$), $8\lambda\epsilon_N\le R/4$ (from $16c_03^{-N}\le1$), $\frac R{R_0}=\frac{9^N3^{-k}}{6c_0}$,
  $\frac R{16\lambda\epsilon_N}=\frac{9^N3^{-k}}{24c_0}$, $(\frac92)^{2k}s_z9^{-k}=2^{-k}$, $\#Z_k=2^k$, and the constants $\frac32\cdot\frac{16}{25}\cdot\frac38\cdot\frac19=\frac1{25}$ (item 1),
  $\frac32\cdot\frac1{16}\cdot\frac{16}{25}\cdot2\log3=\frac3{25}\log3$ (item 2), $\frac{3\pi\theta_d}{4C_{\rm up}}\cdot\frac\pi3\cdot2\log3$ (item 3), $\frac{\pi}{2(1+\delta_3)}\cdot\frac\pi{32}\cdot\frac19$ (item 4) were all
  re-derived. $c_{82}=4.017\cdot10^{-13}$, $c_{83}=5.465\cdot10^{-3}$, $c_{85}=2.049\cdot10^{-12}$, $c_{86}=6.670\cdot10^{-17}$; the ratios after division by
  $\widetilde{\mathcal V}(\zeta_0)\le0.3284$ or $\widetilde{\mathcal W}(\zeta_0)\le0.583$ are $1.22\cdot10^{-12}N$, $9.37\cdot10^{-3}N$, $3.51\cdot10^{-12}N$, $2.03\cdot10^{-16}N$, as claimed.
  The transfer of $\mathbf K,\mathbf M,\mathbf N$ (one factor $|\Phi'|^{-2}$ per density) is Lemma 1.1(3). **VALID.**

### 1.10 Side claims (§7)

* **Lemma 7.1.** $\frac{d}{dt}\arg\Phi(t)=\frac2{1+t^2}\in[1,2]$ on $[0,1]$, so $\ell\le4\lambda\epsilon_N$; $\|\mathbf 1_I\|^2_{L^2((w+u_1)^{-1})}\le\int_Iw^{-1}=\frac{2\epsilon_N}{s_z}m(I)$; for
  $s\in I'$, $\mathrm{Re}\,Hf(s)=\tilde f(s)=\frac1{2\pi}\int_I\cot\frac{\theta-\tau}2d\tau$ (no singularity, a.e. $s$); $x\cot x\ge\cot1=0.642>\frac12$ on $(0,1]$; $\log\frac{\theta-\tau_1}{\theta-\tau_2}=\log(1+\frac\ell{\theta-\tau_2})\ge\log2$.
  For constructor B's $U$, $\Phi^{-1}(I')\subset(\hat z+\lambda\epsilon_N,\hat z+5\lambda\epsilon_N]\subset D_{\hat z}$ because $\ell_N=\frac4{c_0}3^N\lambda\epsilon_N$, so $U=u_N$ there, as Lemma 7.1
  requires. **VALID.**
* **Corollary 7.2 (S3).** `audit_hostile.md` lines 452–455 define S3 by $U=N^28^{-N}$ on $A_N$ (the $8^{-N}$-neighbourhood of $L_N$) for all
  copies $N\ge N_0$, added to both weights. The hypothesis of Cor. 7.2 ($u'\ge N^28^{-N}$ on $\Phi(A_N)$ for infinitely many $N$) is satisfied, and
  $\Phi^{-1}(I')\subset D_{\hat z}\subset L_N\subset A_N$. With the paper's $\epsilon_N=c_0^29^{-N}/16$: $B^2\ge(\frac{\log2}{2\pi})^2\frac8{c_0^2}N^2(\frac98)^N\to\infty$ ($5.82\cdot10^4$ at $N=1$, $4.04\cdot10^7$ at
  $N=13$). The caveat that S3 was written for the smoothing $\epsilon3^{-N}$ of `constructor_A.md` (line 305 there), where Lemma 7.1 gives no
  contradiction, is accurate. **VALID** (as stated: "S3 is unbounded as written with the paper's $\epsilon_N$").
* **Corollary 7.3 (no doubling).** $I\subset3I'\subset4I'=2(2I')$, so $\mu(I)\le C_d^2\mu(I')$; $W=0$ on $\Phi^{-1}(I')$ (it lies in $D_{\hat z}\setminus T_N(J_z)$; the other
  smeared atoms of copy $N$ are at distance $\ge2c_0\lambda3^{-N}-\lambda\epsilon_N$, other copies are in other $L_M$); $\mu(I)\ge\frac{m(I)}{2\epsilon_N}$; Lemma 7.1 with
  $u_1=u_2=u'$ gives $B^2\ge(\frac{\log2}{2\pi})^2(4C_d^2\epsilon_N^2)^{-1}\to\infty$. **VALID** as stated: the same function added to both weights of Theorem D
  never gives a doubling $w+u'$ with $H$ bounded. (The argument needs $u_1=u_2$; it says nothing about $(w+u_1,v+u_2)$ with $u_1\ne u_2$, nor
  about doubling of $v+u'$ alone, and constructor B does not claim more.)

### 1.11 The conditional inputs against the final paper

| constructor B | paper (main.tex) | match |
|---|---|---|
| (C1) $\lVert H\rVert\le\frac2\pi(2(\mathfrak N+1)^2+3)^{1/2}$ for the glued pair | Prop. 7.3 (line 735), verbatim | exact |
| (C2) $\lVert H\rVert\le(\lVert a\rVert_\infty\lVert b\rVert_\infty)^{1/2}$ | Prop. 4.1(i) (line 334) | exact |
| (C3) $\omega(B(y,t))\le4t^\alpha$, all $y$, $t$ | Lemma 6.2 (G1) (line 583) and its proof | exact (see §1.9) |
| (C4.a) $\lvert\nabla\mathcal W\rvert\ge\frac12\frac{\hat s}{\pi r^2}$, $\mathcal W\le3\frac{\hat s\eta}{\pi r^2}$ | proof of Lemma 7.4(a), the "Hence" display (line 794), $\hat s=\lambda s_z$ | exact |
| (C4.b) $\partial_\eta\mathcal V\ge\frac{192}{625\pi}(\frac92)^k\lambda^{-1}$ | proof of Lemma 7.4(b) (line 802): $\frac{12}{25\pi}\cdot\frac{16}{25}$ | exact |
| (C4.c) | Lemma 7.4(c) (line 770), verbatim | exact |
| (C4.d) $P_{\mathbb H}[\widehat V_N]\ge\frac{16}{25}(\frac92)^k\frac\eta{\pi\lambda}$, $\mathcal V\le2P_{\mathbb H}[\widehat V_N]$ | proof of Lemma 7.4(d) (line 806) and statement (d) | exact |
| (C4.e) disjointness, $\{\lvert\zeta\rvert\le2\}$, $\int\eta r^{-2}\ge\rho\lambda\lvert G_z\rvert/\sqrt2$, $8\epsilon_N\le\rho3^{-N}$ | statement and last paragraph of the proof of Lemma 7.4 | exact |
| $N\ge3$ in (C4) | "Fix $N\ge3$" before Lemma 7.4 | exact |

Two remarks. (i) Lemma 7.4 and its proof use only (6.1), (7.1), (7.3)–(7.5) and (G4); they do not use Theorem 6.3 or $\mathfrak N$. So the only input
that depends on the external theorem [LSSU, Thm 1.3] + [Lacey] is (C1), and it affects only the boundedness claim, exactly as for the paper's
Theorem D; the $H_0$ and Green-potential claims rest on unconditional results of the paper. (ii) Besides (C1)–(C5), constructor B also uses
unconditional elementary facts of the paper that are listed in its §1.1 or cited inline: (6.1), (7.1), $\|\widehat W_N\|_1\le\frac958^{-N}$, $\|\widehat V_N\|_1=8^{-N}$,
the supports, the test-norm computation in the proof of Prop. 7.5, and (re-proved as Lemma 1.1(4)) the proof of Lemma 2.6(ii). This is
complete; the phrase "conditional only on Prop. 7.3 and inequalities inside the proof of Lemma 7.4" in the task description is accurate if
"conditional" is read as "depends on results of the paper, of which only Prop. 7.3 is conditional on an external theorem" (optional wording
note F2).

---

## 2. Numerics (evidence only)

### 2.1 Rerun of `code_B/check_B.py`
`python3 check_B.py` (single core) reproduces `code_B/check_B_output.txt` byte for byte.

### 2.2 Independent recomputation of the constants (`code_auditB/a1_constants.py`, output `a1_constants_output.txt`)
Written from scratch (exact rationals, 50-digit floating point), not adapted from `check_B.py`:
* Lemma 2.1: all four inequalities in exact arithmetic for $N=1,\dots,200$: no violation.
* Lemma 3.1 with the exact Cayley weight $\frac{dt}{\pi(1+t^2)}$ (instead of the bound $\frac1\pi$): $\int_{\mathbb T}u^{-1}dm\le7.16\cdot10^4$ (claim $\le9\cdot10^4$).
* $C_V=721.988$, $\max_MC_V(\frac94)^Ma_M=2.2844$ ($M=2$), $B_{uv}^2=4.584018$; $\sum_N8^{-N}a_N/\ell_N=61.58592$, $B_{wu}^2=45.003869$;
  $B_{uv}^2+B_{wu}^2+\kappa^2=49.58799\le49.6$.
* $\Xi_N/8^N$: first $N$ with $\Xi_N\le8^N/25$ is $13$; first $N$ with $\Xi_N<\frac{192}{625\pi}8^N$ is $11$; decreasing from $N=2$ on (checked to $N=400$).
* $\theta_a=1-9.6\cdot10^{-10}$, $\theta_b=0.590938$, $\theta_d=0.867747$, $\theta=0.512785$; $c_\star=1.17096\cdot10^{-8}$.
* All §6 constants agree to the digits printed by constructor B; $\int_{\pi/4}^{3\pi/4}\sin^2=\frac\pi4+\frac12$; $\cot1=0.642$.
* S3 lower bound: $5.82\cdot10^4$ at $N=1$, $4.04\cdot10^7$ at $N=13$.

### 2.3 Direct evaluation at cone points (`code_auditB/a2_cones.py`, outputs `a2_cones_N13_output.txt`, `a2_cones_N14_output.txt`)
For $N=13$ and $N=14$, all atoms $Z_{<N}$ were computed as the zeros of $\mathcal H\omega$ in the gaps (Brent's method on
$[l+c_0|G|,r-c_0|G|]$; $\mathcal H\omega$ by an adaptive Cantor recursion, relative accuracy $\approx10^{-7}$; the zeros sit at relative distance
$\ge0.254$ from the gap ends, consistent with (6.1)). At $60$ distinct points of the cones $\widehat S_z$ (5 atoms: generations $k=0,1,6$, and
for $k=N-1$ the leftmost atom and the one next to $\frac13$; the atom closest to its gap end, also requested, is the leftmost one; radii $r_{\min}=4\lambda\epsilon_N$, $\sqrt{r_{\min}r_{\max}}$, $\frac12r_{\max}$,
$r_{\max}=\rho\lambda|G_z|$; angles $\frac\pi4,\frac\pi2,\frac{3\pi}4$), $\mathcal W,\nabla\mathcal W,\mathcal V,\nabla\mathcal V,P_{\mathbb H}[\widehat V_N],\mathcal U,\nabla\mathcal U$ were evaluated for the
glued pair (own atom and own dip exactly in relative coordinates; other atoms of copy $N$ and other copies as described in the script).
$\mathcal U-u_N$ is computed as a sum of nonnegative "complement" terms: computing $\mathcal U$ as $\kappa$ minus nearly equal step
contributions loses all digits below $10^{-18}$, while $u_N\approx3\cdot10^{-21}$ (a first run without this precaution showed spurious violations).
Extreme values over the sample points ($N=13$; $N=14$ is essentially identical):

| quantity | required | observed |
|---|---|---|
| $\lvert\nabla\mathcal U\rvert/\Xi_N$ | $\le1$ | $\le0.499$ |
| $(\mathcal U-u_N)/(\Xi_N\eta)$ | $\le1$ | $\le0.533$ |
| $\lvert\nabla\mathcal W\rvert/(\frac12\frac{\lambda s_z}{\pi r^2})$ (C4.a) | $\ge1$ | $\ge1.88$ |
| $\mathcal W/(3\frac{\lambda s_z\eta}{\pi r^2})$ (C4.a) | $\le1$ | $\le0.34$ |
| $\partial_\eta\mathcal V/(\frac{192}{625\pi}(\frac92)^k\lambda^{-1})$ (C4.b) | $\ge1$ | $\ge44.7$ |
| $P_{\mathbb H}[\widehat V_N]/(\frac{16}{25}(\frac92)^k\frac\eta{\pi\lambda})$ (C4.d) | $\ge1$ | $\ge21.5$ |
| $\mathcal V/(2P_{\mathbb H}[\widehat V_N])$ (C4.d) | $\le1$ | $0.500$ |
| $12\eta\lvert\widetilde{\mathcal W}'\rvert/\widetilde{\mathcal W}$ (a~) | $\ge\theta_a$ | $\ge5.76$ |
| $\lvert\widetilde{\mathcal V}'\rvert/(\frac{96}{625\pi}(\frac92)^k\lambda^{-1})$ (b~) | $\ge\theta_b=0.591$ | $\ge44.7$ |
| $\widetilde{\mathcal V}/P_{\mathbb H}[\widehat V_N]$ (d~) | $\le2/\theta_d=2.305$ | $\le1.0071$ |
| $P_{\mathbb H}[\widehat V_N]/(C_{\rm up}(\frac92)^k\frac\eta{\pi\lambda})$ (Lemma 6.2(c)) | $\le1$ | $\le7.4\cdot10^{-5}$ |

Every inequality used in §§5–6 of constructor B holds at every sample point with a wide margin. This is evidence only; the proofs in §1
above do not rely on it.

---

## 3. Literature novelty

**Question.** Is a counterexample known, with $w^{\pm1},v^{\pm1}\in L^1$ (or $w,v>0$ a.e.), to the necessity of (8.4), or of (8.2), (8.3), (8.5),
(8.6), for $H:L^2(w^{-1})\to L^2(v)$?

**Searches done (2026-12-07; downloaded sources kept in `/tmp` only).**
1. Bibliographic index (OpenAlex). NTV 1999 (J. Amer. Math. Soc. 12, DOI 10.1090/S0894-0347-99-00310-0) is `W1842691486`. All 272 citing works
   (`filter=cites:W1842691486`) were screened by title and abstract with the keywords Green function/potential, potential, necess*,
   counterexample, pivotal, energy condition, Sarason, Toeplitz, positive operator, doubling, $A_\infty$, harmonic/Poisson extension: 58 hits, each
   inspected. Full-text filter on the same set: "Green potential(s)" and "Green's potential" occur only in Petermichl–Wittwer, Studia Math. 186
   (2008) (Beurling operator, sufficient conditions only); "pivotal" occurs in 16 two-weight $T1$ papers, none about Green potentials.
2. Works citing the two-weight Hilbert transform papers: LSUT 2012 (`W1997252656`, 37 works), LSSU 2014 (`W2037177213`, 136), Lacey 2014
   (`W2962761085`, 117), Hytönen 2018 (`W1550543203`, 68), NTV 2010 = arXiv:1003.1596 (`W1750008662`, 88). Screened with pivotal, Green,
   absolutely continuous, positive a.e., doubling, $A_\infty$, counterexample, not necessary, necessity, failure: 49 hits, each inspected.
3. arXiv API: "Green potential" AND "Hilbert transform" (0 results); "Green potential" AND "two weight" (0); "Green potentials" AND weight (10,
   unrelated); "pivotal condition" (only LSUT, NTV 2010, Grigoriadis 2020 are relevant); "two weight" AND "Hilbert transform" AND counterexample;
   the same AND necessary; all 32 abstracts with "two weight" AND "Hilbert transform", newest first (to Nov 2026); "Haar multipliers" (15);
   Sarason AND Toeplitz AND weight.
4. Web search, two queries. The search engine's automatic summary asserted that NTV had shown by a counterexample that their Green-potential
   conditions are not necessary. The cited source (arXiv:2610.16123, Li–Shen–Sawyer–Wick, Oct 2026, on Green gradients of domains in
   $\mathbb R^n$) contains no such statement, and NTV themselves write that they do not know whether the conditions are necessary. Discarded.
5. Full texts read for the specific question: LSUT arXiv:1001.4043, §10 (the pivotal counterexample: Cantor measure plus point masses at the
   zeros of $\mathcal H\omega$); Lacey's primer arXiv:1304.5004, §9 (the same example; a footnote notes that for doubling $w$ the necessary energy
   condition dominates the pivotal condition); Grigoriadis arXiv:2009.12091 (for $\sigma\in A_\infty$ the two-weight $A_p$ condition implies the
   pivotal condition; for doubling measures that are not $A_\infty$ it is open whether $A_p$ controls it; the only pivotal failure cited is
   LSUT's measure pair). The earlier hostile audit (`audit_hostile.md`, Literature) had already read LSUT, LSSU, Lacey, Hytönen, NTV 2010,
   Cruz-Uribe–Martell–Pérez 2007 and Petermichl–Wittwer 2002/2008 and found no work on the necessity question.

**Findings.**
* No work found, other than the project's own paper, discusses the necessity of (8.2)–(8.6) for the Hilbert transform; a fortiori no
  counterexample with weights positive a.e. or in (R3)–(R5) is known.
* The nearest relative is the pivotal condition. `audit_hostile.md` observed that testing $H_0$ on $g=v$ controls a dual pivotal-type sum, which is
  how the LSUT pair enters Theorem D. The only known failure of the pivotal condition for a bounded pair (LSUT 2012, Thm 10.1) uses a measure with
  point masses; no absolutely continuous, a.e.-positive or (R4) version was found. For $A_\infty$ pairs (Grigoriadis) and doubling pairs (Lacey's
  primer, given boundedness) the pivotal condition cannot fail, which is consistent with constructor B's Cor. 7.3 and with the doubling cases
  being left open.
* KNOWN ingredients: the LSUT Cantor pair and its boundedness (LSUT 2012; LSSU + Lacey 2014). The smeared and glued pair, Theorem D, and the
  idea of adding a small positive function to both weights together with the four-pair splitting are from the project's own paper (§8 remark:
  "We have not carried this out").

**Novelty verdict: NEW AS FAR AS WE CAN TELL.** This covers the counterexample to the necessity of (8.4) with $\tilde w^{\pm1},\tilde v^{\pm1}\in L^1$, which
answers Problem 8.3 negatively for weights positive a.e. and for (R3), (R4), (R5). It also covers the failure of (8.2), (8.3), (8.5), (8.6) for the same
(R4) pair, which answers Problem 8.4 negatively for (R4). The side results (Lemma 7.1, Cors. 7.2, 7.3) are elementary and also new as far as we can tell.

---

## 4. Issues

* **F1 (minor wording, Lemma 1.3(2)).** Replace "For every $s=e^{i\theta}\in\mathbb T\setminus\Gamma$" by "For a.e. $s=e^{i\theta}\in\mathbb T\setminus\Gamma$ (namely at every
  $s\notin\Gamma$ where the truncated conjugate integrals converge to $\tilde f(s)$)". $Hf$ is an a.e.-defined function; the proof already shows the
  identity at exactly these points. Every use of the lemma (Props. 4.2, 4.3, Lemma 7.1) integrates in $s$, so no bound changes.
* **F2 (optional wording).** In §0 and in the ledger, say that the $H_0$ and Green-potential claims use only *unconditional* results of the paper
  (Lemma 7.4 and its proof, (G1), (6.1), (7.1), the test-norm computation of Prop. 7.5), and that the only input that rests on an external
  theorem is Prop. 7.3 (via Thm 6.3 = [LSSU] + [Lacey]), used only for boundedness. The bound $\sup\widehat V_M\le C_V(\frac94)^M$ is derived from (G1),
  not stated in the paper; constructor B's proof says so, which is enough.
* **No gap found.** Slack noticed (no action needed): $\int u^{-1}dm\le7.2\cdot10^4$ (claimed $9\cdot10^4$); (b~) holds from $N=11$ with a smaller $\theta_b$;
  at cone points the inequalities hold with factors $2$–$45$ to spare (§2.3).

---

## 5. Verdict

| item | verdict |
|---|---|
| class (R4): $\tilde w^{\pm1},\tilde v^{\pm1}\in L^1$, $\tilde w,\tilde v\ge u>0$ | **VALID** |
| boundedness, $\lVert H\rVert^2\le\frac4{\pi^2}(2(\mathfrak N+1)^2+3)+49.6$ | **VALID WITH FIXES** (F1, wording only); conditional exactly on the paper's Prop. 7.3, as Theorem D is |
| $\lVert H_0\rVert\ge0.5127\,c_\star\sqrt N$ for all $N\ge13$, so $\lVert H_0\rVert=\infty$ | **VALID** (uses only unconditional results of the paper; the (C4) inequalities are quoted exactly) |
| failure of (8.2), (8.3), (8.5), (8.6) at $z_N$, ratios $\ge1.2\cdot10^{-12}N$, $9.3\cdot10^{-3}N$, $3.5\cdot10^{-12}N$, $2.0\cdot10^{-16}N$ | **VALID** |
| S3 of `audit_hostile.md` is unbounded as written with the paper's $\epsilon_N$ | **VALID** |
| adding one function to both weights of Theorem D never gives a doubling $w+u$ with $H$ bounded | **VALID** (as stated: same function in both weights) |

**Overall: VALID WITH FIXES** (one minor wording fix, F1; F2 optional). Conditional on the paper's Prop. 7.3 (as for Theorem D), constructor B's
pair answers Problem 8.3 negatively for weights positive a.e. and for (R3), (R4), (R5), and Problem 8.4 negatively for (R4). Both problems remain
open for doubling weights. **Novelty: NEW AS FAR AS WE CAN TELL.**
