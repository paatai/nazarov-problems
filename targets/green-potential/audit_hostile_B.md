# Hostile audit B — green-potential (N006): constructor B's counterexample in the class (R4)

Curated by Paata Ivanisvili. Status: **in progress (version 1, partial save)**.

**Audited version.** `targets/green-potential/constructor_B.md` (51182 bytes, md5 `785aba1c…`, 2026-12-07 09:58), with
`code_B/check_B.py` (md5 `3755414d…`). Reference: the FINAL paper `paper/green-potential/main.tex` (md5 `a4c64725…`) and its PDF.
The numbering used by constructor B was checked against the PDF: Lemma 2.6 (transfer), Prop. 4.1 (bounded weights), Lemma 6.1
(zeros), Lemma 6.2 = (G1)–(G4), Thm 6.3 (LSSU + Lacey), Prop. 6.4, Cor. 6.5, Lemma 7.1 (stage $N$), Lemma 7.2 (gluing), Prop. 7.3
(glued pair bounded), Lemma 7.4 (cones), Prop. 7.5 ($\|H_0\|\ge c_\star\sqrt N$), equations (6.1) = `eq:deltaz`, (7.1) = `eq:dnm`,
(7.3) = `eq:gradP`, (7.4) = `eq:smeared`, (7.5) = `eq:normal`, Problems 8.3, 8.4. All references in constructor B are correct.

**Method.** Every displayed inequality of constructor B §§1–7 was re-derived by hand (record below). `code_B/check_B.py` was
rerun: its output is byte-identical to `code_B/check_B_output.txt`. Independent numerics are in `code_auditB/` (§3 below).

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

*(Sections 1.8–1.11, numerics, literature and the verdict follow in the next save.)*
