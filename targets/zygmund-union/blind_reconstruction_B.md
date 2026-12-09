# Blind reconstruction B — zygmund-union (problem N132), claims R1–R3

Role: blind reconstructor B (second pass), 2026-12-09. Statements reconstructed: `blind_statements_B.md` (R1, R2, R3).

**What I read.** `targets/ROLES.md`, `blind_statements_B.md`, the whole final paper `paper/zygmund-union/main.tex`, and
`NOTE.md`. Disclosure: the file viewer showed all of `NOTE.md`, so I also saw §§4–7 (case split, forbidden routes, the claims ledger
C1–C9 with one-line statements and no proofs). None of R1–R3 appears there, and nothing from §§4–7 is used below.
**Not opened:** `constructor_A.md`, `constructor_B.md`, `code_A/`, `code_B/`, `audit_hostile.md`, `AUDIT.md`, `code_audit/`,
`blind_reconstruction.md`, `code_blind/`, the paper's `AUDIT_paper_*.md`, `REVISIONS.md`, `STATUS.md`, `paper/zygmund-union/code/`, and
no git history. Scratch code and outputs: `code_blind_B/` (each `*.py` has a matching `*.out`).

## Verdict summary

| Claim | Status | Basis |
|---|---|---|
| R1 (Lemma D, reduction) | **[proved]** | an elementary padding lemma (§1) and Lemma 2.1 of the paper |
| R2 (Proposition F) | **[proved]**, modulo the paper's Theorem 1.5, Lemma 2.2(b) and Lemma 2.4 | Fourier perturbation (§2): at the frequencies of $\Lambda-\Lambda$ the texture $H$ acts only through $\mu(H)$, up to $O(k_1/q)$ per coefficient |
| R3(a) | **[proved]** by hand (§3.2), and by two independent exhaustive computer checks | splitting of progressions (§3.1) |
| R3(b) | **[proved]**, computer-assisted with rigorous ball arithmetic (§3.3–3.5) | the given witness reconstructed; own witnesses found, giving the sharper bound $c_{9.1}(1/4)\le1.3889\cdot10^{-16}$ |

**Level reached: Level 2** (R1–R3). **No claim found false.** On wording: the two numbers in R3(b) are not equivalent
(§3.6); both hold for the given witness.

## 0. Conventions and cited results

$\mathbb T=\mathbb R/\mathbb Z$ with Lebesgue measure $\mu$, $e_r(x)=e^{2\pi i r x}$, $\hat g(r)=\int g\,e_{-r}\,d\mu$,
$\hat\chi_E(r)=\int_E e_{-r}\,d\mu$. $N_\Lambda(r)$ and $R(\Lambda)$ are as in (1.1) of the paper (ordered pairs); since
$N_\Lambda(-r)=N_\Lambda(r)$, $R(\Lambda)=\sup_{r>0}N_\Lambda(r)$. $C(E,\Lambda)\in[1,\infty]$ is the best constant in (1.2), so
$1/C(E,\Lambda)=\inf\{\int_E|f|^2/\|f\|^2: 0\ne f\in L^2_\Lambda\}$ (with $1/\infty=0$), and $C(E,\emptyset)=1$.

*Test case* (paper §9): $A\subset\mathbb Z$ is finite with $R(A)\le1$, $i:A\to\mathbb N=\{1,2,\dots\}$, and $B=\{a+i(a):a\in A\}$
has $\#A$ elements, is disjoint from $A$, and has $R(B)\le2$. Such $(A,B)$ is a *test-case pair*; in the *Sidon variant*
$R(B)\le1$ is required instead. The best constant in Question 9.1 is
$$c_{9.1}(m)=\inf\Bigl\{\tfrac{\int_E|f|^2d\mu}{\|f\|^2}:(A,B)\text{ test-case pair},\ \mu(E)=m,\ 0\ne f\in L^2_{A\cup B}\Bigr\}
=\frac1{T(m)},\qquad T(m):=\sup\{C(E,A\cup B)\},$$
the supremum over the same data; $c'_{9.1}$ and $T'$ are the same objects for the Sidon variant. Further,
$\Phi_{1,2}(m)=\sup\{C(E,\Lambda_1\cup\Lambda_2):R(\Lambda_1)\le1,\ R(\Lambda_2)\le2,\ \mu(E)\ge m\}$, and $\Phi_{1,1}(m)$ is the
same with $R(\Lambda_2)\le1$ (this is $\Phi_1$ of the paper).

Results of the paper used, with their hypotheses:
- **Lemma 2.1.** (a) $C(E,\Lambda)$ is nonincreasing in $E$ and nondecreasing in $\Lambda$, $R$ is nondecreasing, and
  $\sup_{\mu(E)\ge m}C(E,\Lambda)=\sup_{\mu(E)=m}C(E,\Lambda)$. (b) $C(E,\Lambda)=\sup\{C(E,\Lambda'):\Lambda'\subset\Lambda$ finite$\}$.
  (d) $\Lambda_1\cup\Lambda_2=\Lambda_1\sqcup(\Lambda_2\setminus\Lambda_1)$, with $R(\Lambda_2\setminus\Lambda_1)\le R(\Lambda_2)$.
- **Lemma 2.2(b)** with $J=2$: if $\Lambda\subset\Gamma_1\cup\Gamma_2$ with $\Gamma_j\in\mathcal Z_R$, then $\|f\|_4^2\le2(1+R)^{1/2}\|f\|^2$ for $f\in L^2_\Lambda$.
- **Lemma 2.4** (Turán): for distinct $\nu_1,\dots,\nu_J$ and $\mu(E)=m>0$,
  $\int_E|\sum a_je_{\nu_j}|^2\ge c_J(m)\sum|a_j|^2$, where $c_J(m)>0$ is explicit, nonincreasing in $J$ and nondecreasing in $m$.
- **Theorem 1.5**: for all $\Lambda_1,\Lambda_2\in\mathcal Z_R$, $D\in\mathbb N$, $F\in\mathcal A_k$ with $\mu(F)>0$ and
  $E=\{x:Dx\in F\}$, $C(E,\Lambda_1\cup\Lambda_2)\le F^{\rm arc}_{R,k}(\mu(E))<\infty$.

## 1. R1 (Lemma D): the reduction — [proved]

**Lemma 1.1 (padding).** Let $S\subset[-M,M]\cap\mathbb Z$ be finite with $M\in\mathbb N$, let $k\ge0$ and
$Z=\{z_j=M4^j:1\le j\le k\}$. Then $R(S\cup Z)\le\max\{R(S),1\}$ and $R(S\cup(-Z))\le\max\{R(S),1\}$.

*Proof.* Since $N_{-T}(r)=N_T(r)$, the second claim is the first one applied to $-S$. Let $r>0$ and $(x,y)\in(S\cup Z)^2$ with
$x-y=r$. Every element of $Z$ exceeds every element of $S$ ($z_j\ge4M>M$), so either $x,y\in S$, in which case $r\le2M$, or $x=z_j$
for some $j$ and $y\in S\cup\{z_l:l<j\}$. In the latter case $r\in I_j:=[3M4^{j-1},\,M4^j+M]$: if $y\in S$ then
$r\in[M4^j-M,M4^j+M]$ and $M4^j-M\ge3M4^{j-1}$; if $y=z_l$ with $l<j$ then $r\in[z_j-z_{j-1},z_j-z_1]\subset I_j$. The intervals
$[1,2M],I_1,I_2,\dots$ are pairwise disjoint, because $2M<3M=\min I_1$ and $\max I_j=M4^j+M<3M4^j=\min I_{j+1}$. So $r$ determines
the case. If $r\le2M$, all representations lie in $S^2$, and there are at most $N_S(r)\le R(S)$ of them. If $r\in I_j$, then $x=z_j$
and $y=z_j-r$, so there is exactly one. $\square$

**Lemma 1.2 (embedding into a test case).** Let $S_1,S_2\subset\mathbb Z$ be finite and disjoint, not both empty, with $R(S_1)\le1$ and
$R(S_2)\le\rho\in\{1,2\}$. Let $M=\max(\{1\}\cup\{|s|:s\in S_1\cup S_2\})$, $S_1=\{a_1<\dots<a_p\}$, $S_2=\{b_1<\dots<b_n\}$,
$X=\{x_j=-M4^j:1\le j\le n\}$, $Y=\{y_j=M4^j:1\le j\le p\}$, $A=S_1\cup X$, $B=S_2\cup Y$, $i(x_j)=b_j-x_j$ and $i(a_j)=y_j-a_j$.
Then $(A,B)$ is a test-case pair (a Sidon-variant pair if $\rho=1$) with $S_1\subset A$ and $S_2\subset B$.

*Proof.* $A$ is finite and $R(A)\le\max\{R(S_1),1\}=1$, and $R(B)\le\max\{R(S_2),1\}\le\rho$, both by Lemma 1.1. We have
$i(x_j)=b_j+M4^j\ge3M>0$ and $i(a_j)=M4^j-a_j\ge3M>0$, so $i:A\to\mathbb N$. The map $a\mapsto a+i(a)$ sends $x_j\mapsto b_j$ and
$a_j\mapsto y_j$; these $n+p$ values are distinct because $S_2\subset[-M,M]$ and $Y\subset[4M,\infty)$. So $B=\{a+i(a):a\in A\}$ and
$\#B=\#A$. Finally $A\cap B=\emptyset$, because $S_1\cap S_2=\emptyset$, $S_1\cup S_2\subset[-M,M]$, $X\subset(-\infty,-4M]$ and
$Y\subset[4M,\infty)$. $\square$

(Lemma 1.2 is also checked on 2975 random instances by `code_blind_B/check_padding.py`, and on every witness in §3 by
`certify_witness.py`. This is evidence only; the proof above is complete.)

**Proposition R1.** For every $m\in(0,1)$, $c_{9.1}(m)=1/\Phi_{1,2}(m)$ and $c'_{9.1}(m)=1/\Phi_{1,1}(m)$. Consequently, Question 9.1 has a
positive answer if and only if $\Phi_{1,2}(m)<\infty$ for all $m\in(0,1)$, that is, the uniform inequality holds for unions of one Sidon set
and one set with $R\le2$. Likewise, its Sidon variant is equivalent to $\Phi_{1,1}<\infty$ on $(0,1)$, the uniform inequality for unions of
two Sidon sets.

*Proof.* We show $T(m)=\Phi_{1,2}(m)$, which gives the first equality since $c_{9.1}(m)=1/T(m)$.

$T(m)\le\Phi_{1,2}(m)$: a test-case pair has $R(A)\le1$ and $R(B)\le2$, and $\mu(E)=m$ implies $\mu(E)\ge m$.

$\Phi_{1,2}(m)\le T(m)$: let $R(\Lambda_1)\le1$, $R(\Lambda_2)\le2$, $\mu(E)\ge m$ and $\Lambda=\Lambda_1\cup\Lambda_2$. By Lemma 2.1(a) there is
$E'\subset E$ with $\mu(E')=m$, and $C(E,\Lambda)\le C(E',\Lambda)$. By Lemma 2.1(d), $\Lambda=\Lambda_1\sqcup\Lambda_2'$ with
$\Lambda_2'=\Lambda_2\setminus\Lambda_1$ and $R(\Lambda_2')\le2$. By Lemma 2.1(b), $C(E',\Lambda)=\sup C(E',\Lambda')$ over finite
$\Lambda'\subset\Lambda$. If $\Lambda'=\emptyset$, then $C(E',\Lambda')=1\le1/m\le T(m)$, using the test case $A=\{0\}$, $i(0)=1$ and
$f=e_0$. Otherwise, $S_1=\Lambda'\cap\Lambda_1$ and $S_2=\Lambda'\cap\Lambda_2'$ are finite and disjoint, with $R(S_1)\le1$ and
$R(S_2)\le2$. Lemma 1.2 gives a test-case pair $(A,B)$ with $\Lambda'\subset A\cup B$, and by monotonicity in $\Lambda$,
$C(E',\Lambda')\le C(E',A\cup B)\le T(m)$. Hence $C(E,\Lambda)\le T(m)$.

The Sidon variant is the same argument with $\rho=1$ in Lemma 1.2. The equivalences follow because
$c_{9.1}(m)>0\iff\Phi_{1,2}(m)<\infty$. $\square$

*Remarks.* (i) The test case $A=\{0\}$, $B=\{1\}$ and an arc give $c_{9.1}(m)\le\beta(m)=m-\sin(\pi m)/\pi$, as in Remark 6.3 of the
paper. (ii) Lemma 4.1 of the paper (gluing) preserves $R(\cdot)\le1$ and $R(\cdot)\le2$ separately for the two parts. So, exactly as in
Theorem 1.1, a negative answer to Question 9.1 at some $m_0$ yields one pair $\Lambda_1$ (Sidon) and $\Lambda_2$ ($R\le2$) with
$\sup_{\mu(E)=m_0}C(E,\Lambda_1\cup\Lambda_2)=\infty$. This is not needed for R1.

## 2. R2 (Proposition F) — [proved], modulo Theorem 1.5, Lemma 2.2(b) and Lemma 2.4

**Setting.** $k_1,R\in\mathbb N$ and $m\in(0,1)$. $\Lambda_1,\Lambda_2\in\mathcal Z_R$ are finite, $\Lambda=\Lambda_1\cup\Lambda_2$, and
$d=\operatorname{diam}\Lambda=\max\Lambda-\min\Lambda$. Further $F_1\in\mathcal A_{k_1}$, $H\subset\mathbb T$ is measurable, $D_1,D_2\in\mathbb N$
with $D_1\mid D_2$ and $D_2\ge2d$, and $q=D_2/D_1\in\mathbb N$. Put $E_1=\{x:D_1x\in F_1\}$ and $E=E_1\cap\{x:D_2x\in H\}$, and assume
$\mu(E)\ge m$. Disjointness of $\Lambda_1,\Lambda_2$ is not needed.

**Fourier facts.**
- (F1) For $g\in L^1(\mathbb T)$ and $D\in\mathbb N$, the coefficients of $x\mapsto g(Dx)$ are $\hat g(n/D)$ if $D\mid n$ and $0$ otherwise.
  Substituting $x=(y+j)/D$ on $[j/D,(j+1)/D)$ gives
  $\int_0^1g(Dx)e^{-2\pi inx}dx=\bigl(\frac1D\sum_{j=0}^{D-1}e^{-2\pi inj/D}\bigr)\int_0^1g(y)e^{-2\pi iny/D}dy$, and the bracket is
  $1$ if $D\mid n$ and $0$ otherwise.
- (F2) If $F\in\mathcal A_k$ and $s\ne0$, then $|\hat\chi_F(s)|\le k/(\pi|s|)$. Either $F=\mathbb T$, so $\hat\chi_F(s)=0$, or $F$ is a
  disjoint union of $c\le k$ closed arcs $[a,b]$ with $0\le b-a<1$, and
  $|\int_a^be^{-2\pi isx}dx|=|e^{-2\pi isb}-e^{-2\pi isa}|/(2\pi|s|)\le1/(\pi|s|)$.
- (F3) For $\varphi,\psi\in L^\infty(\mathbb T)$, $\widehat{\varphi\psi}(r)=\sum_n\hat\varphi(r-n)\hat\psi(n)$, absolutely convergent. Indeed
  $\widehat{\varphi\psi}(r)=\langle\varphi,\bar\psi e_r\rangle$ and $\widehat{\bar\psi e_r}(n)=\overline{\hat\psi(r-n)}$; then apply Parseval
  and Cauchy–Schwarz.
- (F4) $\sum_{t\ne0}|\hat\chi_H(t)|/|t|\le\bigl(\sum_{t\ne0}|\hat\chi_H(t)|^2\bigr)^{1/2}\bigl(\sum_{t\ne0}t^{-2}\bigr)^{1/2}=(\mu(H)-\mu(H)^2)^{1/2}\,\pi/\sqrt3\le\pi/(2\sqrt3)$.

**Lemma 2.1′ (texture lemma).** Let $r\in\mathbb Z$ with $|r|\le d$. If $D_1\nmid r$, then $\hat\chi_E(r)=\hat\chi_{E_1}(r)=0$. If $D_1\mid r$, then
$|\hat\chi_E(r)-\mu(H)\hat\chi_{E_1}(r)|\le k_1/(\sqrt3\,q)$. Moreover $|\mu(E)-\mu(H)\mu(F_1)|\le k_1/(2\sqrt3\,q)$.

*Proof.* Let $\varphi=\chi_{E_1}$ and $\psi(x)=\chi_H(D_2x)$, so $\chi_E=\varphi\psi$. By (F1), $\hat\varphi(n)=\hat\chi_{F_1}(n/D_1)$ for
$D_1\mid n$ (and $0$ otherwise), and $\hat\psi(D_2t)=\hat\chi_H(t)$ (and $\hat\psi=0$ off $D_2\mathbb Z$). By (F3),
$$\hat\chi_E(r)=\sum_{t\in\mathbb Z}\hat\varphi(r-D_2t)\,\hat\chi_H(t)=\mu(H)\hat\chi_{E_1}(r)+\sum_{t\ne0}\hat\varphi(r-D_2t)\,\hat\chi_H(t).$$
Since $D_1\mid D_2t$, every term vanishes when $D_1\nmid r$, and so does $\hat\chi_{E_1}(r)$. Let $D_1\mid r$ and
$s_t=(r-D_2t)/D_1=r/D_1-qt$. For $t\ne0$, $|s_t|\ge q|t|-|r|/D_1\ge q|t|-q/2\ge q|t|/2$, because $|r|\le d\le D_2/2=qD_1/2$. By (F2),
$|\hat\varphi(r-D_2t)|=|\hat\chi_{F_1}(s_t)|\le2k_1/(\pi q|t|)$, and (F4) gives the bound
$\frac{2k_1}{\pi q}\cdot\frac{\pi}{2\sqrt3}=\frac{k_1}{\sqrt3q}$. For $r=0$ we have $|s_t|=q|t|$, which gives
$|\mu(E)-\mu(H)\mu(F_1)|\le\frac{k_1}{\pi q}\cdot\frac{\pi}{2\sqrt3}$. $\square$

**Lemma 2.2′.** For $f\in L^2_\Lambda$,
$\bigl|\int_E|f|^2-\mu(H)\int_{E_1}|f|^2\bigr|\le\varepsilon_q\|f\|^2$ with $\varepsilon_q=2k_1(1+R)^{1/2}\sqrt{2/(3q)}$.

*Proof.* $u=|f|^2$ is a real trigonometric polynomial with $\operatorname{spec}u\subset\Lambda-\Lambda\subset[-d,d]$. Parseval gives
$\int gu=\sum_{|r|\le d}\hat g(r)\overline{\hat u(r)}$ for $g\in L^2$. So the left side equals $|\sum_{|r|\le d}\hat w(r)\overline{\hat u(r)}|$,
where $\hat w(r)=\hat\chi_E(r)-\mu(H)\hat\chi_{E_1}(r)$, and it is at most $(\sum_{|r|\le d}|\hat w(r)|^2)^{1/2}\|u\|_2$. By Lemma 2.1′,
$\hat w(r)\ne0$ only for $r\in D_1\mathbb Z\cap[-d,d]$. There are $2\lfloor d/D_1\rfloor+1\le2\lfloor q/2\rfloor+1\le q+1\le2q$ such $r$,
each with $|\hat w(r)|\le k_1/(\sqrt3q)$. So $\sum|\hat w|^2\le2k_1^2/(3q)$. Finally $\|u\|_2=\|f\|_4^2\le2(1+R)^{1/2}\|f\|^2$ by
Lemma 2.2(b). $\square$

**Proof of R2.** Put
$$K_1=F^{\rm arc}_{R,k_1}(m),\qquad q_0=\Bigl\lceil\frac{128}{3}\,\frac{k_1^2(1+R)K_1^2}{m^2}\Bigr\rceil,\qquad J_0=\lceil q_0/2\rceil,\qquad
\Phi_F(k_1,R,m)=\max\Bigl\{\frac{4K_1}{m},\ \frac1{c_{J_0}(m)}\Bigr\}.$$

*Step 1: $C(E_1,\Lambda)\le K_1$.* We have $\mu(F_1)=\mu(E_1)\ge\mu(E)\ge m$. If $F_1=\mathbb T$, let $F_1'$ be an arc of length $m$. Otherwise
write $F_1=\bigcup_{i\le c}[\alpha_i,\beta_i]$ ($c\le k_1$, disjoint) and let $F_1'=\bigcup_i[\alpha_i,\alpha_i+\theta(\beta_i-\alpha_i)]$ with
$\theta=m/\mu(F_1)$. Then $F_1'\in\mathcal A_{k_1}$, $F_1'\subset F_1$ and $\mu(F_1')=m$. With $E_1'=\{x:D_1x\in F_1'\}\subset E_1$,
Lemma 2.1(a) and Theorem 1.5 give $C(E_1,\Lambda)\le C(E_1',\Lambda)\le F^{\rm arc}_{R,k_1}(m)$.

*Step 2: $q\ge q_0$.* Then $\varepsilon_q^2=8k_1^2(1+R)/(3q)\le m^2/(16K_1^2)$, that is, $\varepsilon_q\le m/(4K_1)$. Since $K_1\ge1$,
$1+R\ge2$ and $m<1$, also $q\ge q_0\ge k_1/(\sqrt3m)$, so by Lemma 2.1′,
$\mu(H)\ge\mu(H)\mu(F_1)\ge\mu(E)-k_1/(2\sqrt3q)\ge m/2$. By Lemma 2.2′ and Step 1, for $f\in L^2_\Lambda$,
$$\int_E|f|^2\ge\mu(H)\int_{E_1}|f|^2-\varepsilon_q\|f\|^2\ge\Bigl(\frac m{2K_1}-\frac m{4K_1}\Bigr)\|f\|^2=\frac m{4K_1}\|f\|^2,$$
so $C(E,\Lambda)\le4K_1/m$.

*Step 3: $q<q_0$.* $\chi_E$ is $1/D_1$-periodic: both $\chi_{F_1}(D_1x)$ and $\chi_H(D_2x)$ are, as $D_1\mid D_2$. So $\hat\chi_E$ vanishes off
$D_1\mathbb Z$. Let $\Lambda_\rho=\Lambda\cap(D_1\mathbb Z+\rho)$ for $0\le\rho<D_1$ and write $f=\sum_\rho f_\rho$ with
$f_\rho\in L^2_{\Lambda_\rho}$. Then $\int_Ef_\rho\overline{f_{\rho'}}=\sum c_\lambda\overline{c_{\lambda'}}\hat\chi_E(\lambda'-\lambda)=0$ for
$\rho\ne\rho'$, so $\int_E|f|^2=\sum_\rho\int_E|f_\rho|^2$. The elements of $\Lambda_\rho$ are congruent mod $D_1$ and lie in an interval of
length $d\le qD_1/2$, so $\#\Lambda_\rho\le\lfloor q/2\rfloor+1\le\lfloor(q_0-1)/2\rfloor+1=J_0$. Choose $E'\subset E$ with $\mu(E')=m$.
Lemma 2.4 and the monotonicity of $c_J$ in $J$ give $\int_E|f_\rho|^2\ge\int_{E'}|f_\rho|^2\ge c_{J_0}(m)\|f_\rho\|^2$. Summing over $\rho$,
$C(E,\Lambda)\le1/c_{J_0}(m)$.

In both cases $C(E,\Lambda)\le\Phi_F(k_1,R,m)$, which depends only on $k_1$, $R$ and $m$. $\square$

*Remarks.* (i) Sanity check: for $F_1=\mathbb T$ we have $\hat\chi_{F_1}(s)=0$ for $s\ne0$, so the error vanishes and
$C(E,\Lambda)=1/\mu(H)$ exactly. (ii) The proof is a perturbation of Theorem 1.5 with no new mechanism. At the resolution of $\Lambda$
(frequencies $\le D_2/2$), the set $E$ looks like $\mu(H)\chi_{E_1}$ up to $O(k_1/q)$ per Fourier coefficient. So R2 does not reach
the hard regime of Question 9.1, which is sets with unboundedly many arcs at the resolution of $\Lambda$. (iii) The two Fourier
estimates of Lemma 2.1′ and the Cauchy–Schwarz step of Lemma 2.2′ were checked numerically on 300 random instances
(`check_R2_perturbation.py`; worst ratios to the proved bounds 0.30, 0.45 and 0.97). This is evidence only.

## 3. R3 (Proposition C) — [proved], computer-assisted

### 3.1 Progressions and splittings
A *splitting* of a finite $P\subset\mathbb Z$ is a partition $P=S_1\sqcup S_2$ with $R(S_1)\le1$ and $R(S_2)\le2$. Write $[0,l)=\{0,\dots,l-1\}$.

**Lemma 3.1.** (i) If a test-case union $A\cup B$ contains an $l$-term progression $\{a+dj:0\le j<l\}$ with $d\ne0$, then $[0,l)$ has a
splitting. (ii) If $[0,l)$ has a splitting, some test-case union contains $[0,l)$, hence an $l'$-term progression for every $l'\le l$.
(iii) If $[0,l)$ has no splitting, neither has $[0,l')$ for any $l'\ge l$.

*Proof.* (i) Replacing $(a,d)$ by $(a+d(l-1),-d)$, assume $d\ge1$. Put $S_1=\{j:a+dj\in A\}$ and $S_2=\{j:a+dj\in B\}$. These partition
$[0,l)$ because $A\cap B=\emptyset$. The map $(j,j')\mapsto(a+dj,a+dj')$ is injective and sends pairs with difference $r\ne0$ to pairs with
difference $dr\ne0$. Hence $N_{S_1}(r)\le N_A(dr)\le1$ and $N_{S_2}(r)\le N_B(dr)\le2$. (ii) This is Lemma 1.2 with $\rho=2$.
(iii) Restrict a splitting of $[0,l')$ to $[0,l)$; $R$ is monotone. $\square$

### 3.2 The splittings of $[0,10)$ and $[0,9)$
**Proposition 3.2.** $[0,10)$ has no splitting. $[0,9)$ has exactly 14 splittings, for instance $S_1=\{0,1,4,6\}$ (positive differences
$1,4,6,3,5,2$, all distinct) and $S_2=\{2,3,5,7,8\}$ (positive differences $1,3,5,6,2,4,5,2,3,1$, each value at most twice).

*Hand proof that $[0,10)$ has no splitting.* Suppose $\{0,\dots,9\}=S_1\sqcup S_2$ with $R(S_1)\le1$ and $R(S_2)\le2$.
1. $\#S_1\le4$: a 5-element Sidon set has 10 distinct positive differences, so its diameter is at least $10>9$.
2. $\#S_2\le6$: each $r\in\{1,\dots,8\}$ is the difference of at most 2 pairs of $S_2$, and $r=9$ of at most one pair, $(9,0)$. So
   $\binom{\#S_2}2\le17<\binom72$. Hence $\#S_1=4$ and $\#S_2=6$.
3. Let $S_2=\{s_1<\dots<s_6\}$ with gaps $g_i=s_{i+1}-s_i$. The five pairs $(s_{i+1},s_i)$ are distinct, so no value occurs three times
   among the gaps. In increasing order, $g_{(1)},g_{(2)}\ge1$, then $g_{(3)},g_{(4)}\ge2$, then $g_{(5)}\ge3$. So $\sum g_i\ge9$. Since
   $\sum g_i=s_6-s_1\le9$, the multiset of gaps is $\{1,1,2,2,3\}$, and $s_1=0$, $s_6=9$.
4. The values 1 and 2 already occur twice among the gaps, so no pair $(s_j,s_i)$ with $j\ge i+2$ has difference $\le2$. Its difference is
   at least 2, with equality only when two adjacent gaps are both 1, so the two 1-gaps are not adjacent. The value 3 occurs once among
   the gaps. A pair $(s_{i+2},s_i)$ has difference 3 iff $\{g_i,g_{i+1}\}=\{1,2\}$; three consecutive gaps sum to at least
   $1+1+2>3$. So at most one adjacent pair of gaps is $\{1,2\}$.
5. Every neighbour of a 1-gap is a 2 or the 3, and the 3 has at most two neighbours. If both 1's are interior, they have four neighbour
   slots, at least two of them 2's, which is excluded. If exactly one 1 is at an end, there are three slots, so the 3 must be adjacent
   to both 1's; this gives $(1,3,1,2,2)$ or its reverse. If both 1's are at the ends, the 3 must be next to one of them; this gives
   $(1,3,2,2,1)$ or $(1,2,2,3,1)$.
   - $(1,3,1,2,2)$: $S_2=\{0,1,4,5,7,9\}$ and $4-0=5-1=9-5=4$, so $N_{S_2}(4)=3$. The reverse is the mirror image $x\mapsto9-x$ and fails too.
   - $(1,2,2,3,1)$: $S_2=\{0,1,3,5,8,9\}$ and $S_1=\{2,4,6,7\}$, with $4-2=6-4$, so $S_1$ is not Sidon.
   - $(1,3,2,2,1)$: $S_2=\{0,1,4,6,8,9\}$ and $S_1=\{2,3,5,7\}$, with $5-3=7-5$, so $S_1$ is not Sidon.

   Every case is contradictory. $\square$

*Computer verification.* `split_check.py` counts the splittings of $[0,l)$ for $l\le12$ in two independent ways: brute force over all
$2^l$ subsets, and a depth-first assignment with incremental difference counters. Both give
2, 4, 7, 12, 19, 26, 27, 22, 14, 0, 0, 0 for $l=1,\dots,12$; the 14 splittings of $[0,9)$ are listed in `split_check.out`.
`check_hand_proof.py` confirms step 5: the only 6-element subsets of $[0,10)$ with $R\le2$ are $\{0,1,3,5,8,9\}$ and $\{0,1,4,6,8,9\}$,
and their complements have $R=2$.

**Corollary 3.3 (R3(a)).** Some test-case union contains an $l$-term arithmetic progression if and only if $l\le9$. This follows from
Lemma 3.1 and Proposition 3.2. An explicit test-case pair containing $\{0,\dots,8\}$ (Lemma 1.2 with $M=8$):
$A=\{-8192,-2048,-512,-128,-32,0,1,4,6\}$, $B=\{2,3,5,7,8,32,128,512,2048\}$, with displacements
$i(-32)=34$, $i(-128)=131$, $i(-512)=517$, $i(-2048)=2055$, $i(-8192)=8200$, $i(0)=32$, $i(1)=127$, $i(4)=508$, $i(6)=2042$.

*What this bounds.* By Lemma 2.1(a),(c) (paper §9, "Progressions give upper bounds"), a progression of length $l$ in $A\cup B$ gives only the
bound $c_{9.1}(m)\le v_l(m)$. By Corollary 3.3, progressions alone can never give anything better than $v_9$ for test-case unions. For an arc of
length $1/4$, $v_9\le1.1770\cdot10^{-11}$ (`check_progressions.py`); the unattainable 10-term value would be $4.95\cdot10^{-13}$. As a check
of conventions, the same script reproduces the paper's $v_2,\dots,v_8$ at $m=1/4$ to the printed digits ($0.02492$, $1.471\cdot10^{-3}$,
$7.263\cdot10^{-5}$, $3.348\cdot10^{-6}$, $1.489\cdot10^{-7}$, $6.479\cdot10^{-9}$, $2.777\cdot10^{-10}$).

### 3.3 Certificate method for R3(b)
Let $J=[-1/8,1/8]$. Every arc of length $1/4$ gives the same constant, because $f\mapsto f(\cdot-\alpha)$ preserves $L^2_S$ and norms. For
finite $S\subset\mathbb Z$ let $M_S=(\hat\chi_J(y-x))_{x,y\in S}$, with $\hat\chi_J(r)=\sin(\pi r/4)/(\pi r)$ and $\hat\chi_J(0)=1/4$. This
matrix is real symmetric, and for real $v\in\mathbb R^S\setminus\{0\}$ and $f=\sum_xv_xe_x$ we have $\int_J|f|^2=v^{\mathsf T}M_Sv$ and
$\|f\|^2=v^{\mathsf T}v$. Hence, for every test-case pair with $S\subset A\cup B$ (so $f\in L^2_{A\cup B}$, $\mu(J)=1/4$):
$$c_{9.1}(1/4)\le\frac{v^{\mathsf T}M_Sv}{v^{\mathsf T}v}=:\mathrm q(v),\qquad C(J,A\cup B)\ge C(J,S)\ge1/\mathrm q(v).$$
No eigenvalue routine has to be trusted. `certify_witness.py` proceeds as follows:
1. It takes $v$ as the bottom eigenvector computed by mpmath at 100 digits and rounds it to exact dyadic rationals with 200-bit mantissas.
2. It encloses the entries of $M_S$ in Arb balls at 512 bits, using `sin_pi` and $\pi$.
3. It encloses $\mathrm q(v)$ in a ball.

Two independent cross-checks: Arb's verified eigenvalue enclosure (`acb_mat.eig(algorithm="rump")`, which raises an error if it cannot
isolate the eigenvalues) gives the same $\lambda_{\min}(M_S)$; and direct 60-digit quadrature of $\int_J|f|^2$ (`check_quadrature.py`)
agrees with the eigenvalue to 15 digits. The script also builds the padded test-case pair (Lemma 1.2) and verifies it by exact integer
arithmetic: $R(A)\le1$, $R(B)\le2$, $i\ge1$, $B=\{a+i(a)\}$, $\#B=\#A$, $A\cap B=\emptyset$.

### 3.4 The given witness ($J_A$, $J_B$) — reconstructed
$J_A=\{1,5,6,8,14,24,35,49,61\}$ is Sidon (its 36 positive differences are distinct), $J_B=\{2,3,4,7,10,12,16,23,33,47,59\}$ has $R=2$,
and the two are disjoint ($R(J_A\cup J_B)=13$). The padded pair, with $M=61$, is
$A=J_A\cup\{-61\cdot4^j:1\le j\le11\}$ and $B=J_B\cup\{61\cdot4^j:1\le j\le9\}$, with
$i(-61\cdot4^j)=b_j+61\cdot4^j$ (where $b_j$ is the $j$-th element of $J_B$) and $i(a_j)=61\cdot4^j-a_j$ (where $a_j$ is the $j$-th element
of $J_A$). It is listed in full in `certify_witness.out`. For $S=J_A\cup J_B$ (20 elements):
$$\mathrm q(v)\in[2.1211083565432522108\cdot10^{-15}\pm1.3\cdot10^{-35}],\qquad 1/\mathrm q(v)\in[4.7145163372496886\cdot10^{14}\pm4\cdot10^{-6}].$$
The Arb eigenvalue enclosure gives the same $\lambda_{\min}$, and $\lambda_2=3.07\cdot10^{-12}$, so the bottom eigenvalue is simple and well
separated. Hence $c_{9.1}(1/4)\le2.12111\cdot10^{-15}<2.1212\cdot10^{-15}$ and $C(J,A\cup B)\ge4.7145\cdot10^{14}\ge4.7\cdot10^{14}$:
**R3(b) holds as stated.**

### 3.5 Own witnesses
`greedy_search.py` grows $S=S_1\sqcup S_2$ ($S_1$ Sidon, $R(S_2)\le2$) inside a window. It starts from the splitting $\{0,1,4,6\}\sqcup\{2,3,5,7,8\}$
of $[0,9)$ and, at each step, adds the admissible element that minimizes $\lambda_{\min}(M_S)$. This is a heuristic; its outputs were then
certified as in §3.3.
- **20 elements**, window $[-4,64]$: $S_1=\{0,1,4,6,13,21,31,50,64\}$, $S_2=\{-4,2,3,5,7,8,15,23,32,36,46\}$. Here
  $\mathrm q(v)\in[1.6939003112193608455\cdot10^{-15}\pm3.7\cdot10^{-35}]$, so $C(J,A\cup B)\ge5.9035\cdot10^{14}$.
- **26 elements**, window $[-20,120]$: $S_1=\{-10,0,1,4,6,13,21,40,58,83,107\}$, $S_2=\{-8,-4,2,3,5,7,8,15,23,32,49,71,91,105,119\}$. Here
  $\mathrm q(v)\in[1.3888146263431505521\cdot10^{-16}\pm2.6\cdot10^{-36}]$, so $c_{9.1}(1/4)\le1.3889\cdot10^{-16}$ and
  $C(J,A\cup B)\ge7.2003\cdot10^{15}$.

The padded test-case pairs are in `certify_witness.out`.

*Interpretation (evidence only).* These are upper bounds on $c_{9.1}(1/4)$ and say nothing about whether $c_{9.1}(1/4)>0$. For arcs,
Theorem 1.5 with $k=1$ gives $C(J,\Lambda_1\cup\Lambda_2)\le F^{\rm arc}_{2,1}(1/4)$ for all $\Lambda_i\in\mathcal Z_2$, so arcs alone can never
produce a counterexample, and the greedy values saturate: $1.46\cdot10^{-16}$ at 20 elements and $1.39\cdot10^{-16}$ at 26 in the window
$[-20,120]$. The witnesses beat the progression bound $v_9\approx1.18\cdot10^{-11}$ by factors of about $5.5\cdot10^3$ (given), $7\cdot10^3$
(own, 20 elements) and $8.5\cdot10^4$ (own, 26 elements). The small values come from a dense core near the origin (a split $[0,9)$ plus
nearby points), not from sparse Erdős–Turán-type sets as in Table 1.

### 3.6 Remarks on the wording of R3(b)
- The two numbers are not equivalent. $C\ge4.7\cdot10^{14}$ gives only $c_{9.1}(1/4)\le1/(4.7\cdot10^{14})\approx2.1277\cdot10^{-15}$. The
  stronger bound $2.1212\cdot10^{-15}$ holds for the given witness with relative margin about $4\cdot10^{-5}$, which is still rigorous
  because the ball radius is $10^{-35}$. Consistent wording would be "$C(J,A\cup B)\ge4.714\cdot10^{14}$, hence
  $c_{9.1}(1/4)\le2.1212\cdot10^{-15}$".
- The constant is far from optimal for the test-case family: own witnesses give $1.3889\cdot10^{-16}$.
- R3(a) does not need a computer: the hand proof of Proposition 3.2 suffices.

## 4. Comparison with the written proofs; verdicts
The constructors' files are off-limits for this pass, so I could not compare line by line; the reconstruction above uses only the
statements, the paper and published facts. Verdicts on the claims as stated:
- R1: **VALID**.
- R2: **VALID**, modulo Theorem 1.5, Lemma 2.2(b) and Lemma 2.4 of the paper.
- R3(a): **VALID**, with a computer-free proof.
- R3(b): **VALID**, rigorous ball-arithmetic certificate, with the wording remark of §3.6.

Level 2 reached. If the written proof of R2 goes through a new expansion argument, the perturbation proof of §2 is a shorter
alternative: it needs only the statement of Theorem 1.5.

## 5. Files (`code_blind_B/`)
| file | content |
|---|---|
| `split_check.py` / `.out` | splittings of $[0,l)$, $l\le12$: two independent exhaustive methods |
| `check_hand_proof.py` / `.out` | 6-element $R\le2$ subsets of $[0,10)$ and their complements (cross-check of the hand proof) |
| `check_padding.py` / `.out` | Lemma 1.2 on 2975 random instances |
| `check_R2_perturbation.py` / `.out` | numerical check of Lemmas 2.1′ and 2.2′ (evidence only) |
| `certify_witness.py` / `.out` | rigorous certificates (Arb Rayleigh-quotient balls and verified eigenvalue enclosures); padded test-case pairs |
| `check_quadrature.py` / `.out` | quadrature cross-check of $\int_J|f|^2$ |
| `check_progressions.py` / `.out` | $\lambda_{\min}$ for progressions with an arc of length $1/4$; comparison with the paper's $v_l$ |
| `greedy_search.py`, `greedy_cap20.out`, `greedy_cap30.out` | own-witness search (heuristic) |
