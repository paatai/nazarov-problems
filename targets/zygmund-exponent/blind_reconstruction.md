STATUS (2026-12-08, blind reconstructor, level 1): IN PROGRESS — §0–§1 (Z1) written; Z2–Z6 being written.

# Blind reconstruction (level 1) — target zygmund-exponent, claims Z1–Z6

Curated by Paata Ivanisvili

Level: 1 (statements only). Read: `blind_statements.md`, `NOTE.md` §§1–5 only, N93 (`data/pdf/arch_paper.tex`, l. 400–470,
1105–1260, 1695–1735, 2905–4262). Not read: `constructor_A.md`, `constructor_B.md`, `code_A/`, `code_B/`, NOTE §6, `AUDIT.md`,
any audit file. All proofs below are my own; N93 is cited only through numbered results whose statements are quoted in §0.

## Verdict table (provisional)

| Claim | Verdict | Key idea |
|---|---|---|
| Z1 | VALID (provisional) | Lemma 1.2 (shift step) + Prop. 1.3 (own proof of the one-period estimate: periodic Lemma 3.1, essential spectrum, Lemma 3.2 on the whole period, Lemma 3.3) |
| Z2 | (in progress) | |
| Z3 | (in progress) | |
| Z4 | (in progress) | |
| Z5 | (in progress) | |
| Z6 | (in progress) | |

---

## 0. Conventions and the N93 results used

$\mathbb T=\mathbb R/\mathbb Z\cong[0,1)$, $\mu$ = Lebesgue measure, $e_r(x)=e^{2\pi i rx}$, $\hat f(m)=\int_{\mathbb T}f\,e_{-m}\,d\mu$,
$(S_sf)(x)=f(x+s)$, $E-s=\{x:x+s\in E\}$, so $E_t=\bigcap_{k=0}^n(E-kt)$ (N93 writes $e^{-2\pi ikt}E$). $\theta_\tau(x)=\min(1,\tau|x|)$.
$R\ge1$ is an integer ($R(\Lambda)=0$ iff $\#\Lambda\le1$, a trivial case). $C(E,\Lambda)$, $N_\Lambda$, $\mathcal Z_R$, $D_R$ as in the task file.

Numbered results of N93 that are used (statements as in the archived draft; nothing else from N93 is used):

- **[T1.4] Theorem 1.4** (l. 1114–1125). If $p(z)=\sum_{k=1}^{N}c_kz^{m_k}$ ($m_1<\dots<m_N$ integers) and $E\subset\mathbb T$ is measurable, then
  $\|p\|_W:=\sum_k|c_k|\le\{14/\mu(E)\}^{N-1}\sup_E|p|$.
- **[L2.1] Lemma 2.1, second inequality** (l. 1703–1713). If $\varphi:\mathbb R\to[0,\infty)$ is summable and $\varepsilon>0$, then
  $\int_1^2\sum_{k\in\mathbb Z\setminus\{0\}}\varphi\bigl(\frac k{\varepsilon v}\bigr)dv\le4\varepsilon\int_{\mathbb R}\varphi$.
- **[L3.2] Lemma 3.2** (l. 3346–3356). If $D=\prod_{j=1}^N(\frac d{dx}-2\pi i\lambda_j)$, $\lambda_j\in\mathbb R$, and $Df=g$ on $J=[a,b]$, then there is
  $p$ with $Dp=0$ on $\mathbb R$ and $\sup_J|f-p|\le|J|^{N-1}\int_J|g|$. (N93 says "exponential polynomial with spectrum $\lambda_1,\dots,\lambda_N$";
  when the $\lambda_j$ repeat this must be read as $\ker D$. The proof is five lines and is reproduced in Step 3 below.)
- **[L3.3] Lemma 3.3** (l. 3491–3501). If $p(x)=\sum_{k=1}^Nc_ke^{i\omega_kx}$ with $\omega_k\in\mathbb R$, $I\subset\mathbb R$ an interval and $e\subset I$,
  $\mu(e)>0$, then $\|p\|_{L^2(I)}\le\{A_3\mu(I)/\mu(e)\}^{N-\frac12}\|p\|_{L^2(e)}$, with an absolute constant $A_3\ge1$.
- **[T3.6] Theorem 3.6** (l. 3754–3764), used only to know that $D_R(m)<\infty$ for every $m>0$ (in Z3, Z6).

Not used: Lemma 3.1, Lemma 3.4, Corollaries 3.5/3.5′, the white/black intervals, the maximal function. The periodic statements
that N93 makes only inside the proof of Theorem 3.6 (l. 3795–3876, "all the results of §§3.1–3.3 remain valid for
$L^2_{\rm per}$", and the case "$M\tau>1$: each period being white") are replaced by Proposition 1.3, proved here in full.

Small slips in N93 noticed while re-proving (none affects a claim): (i) l. 4002 should read $\sigma_{n+1}^2\le R\mu(1-\mu)/(n+1)$
(the conclusion $|\sigma_{n+1}|\le\mu/2$ is right); (ii) l. 3120–3140: with the constant $16e/\pi\approx13.8$ of Theorem 1.4 the
arcs of $\{|q_t|<(\delta/4e)^n\}$ are not shown to have length $\le2\pi\delta$; the threshold $(\delta/14)^n$ works (Step 1a);
(iii) l. 3323: "$\le\delta^{-2n}\kappa$" should be $\delta^{-2n}\kappa^2$; (iv) l. 3228: "difference $t_0$" means $1/t_0$;
(v) see the remark on Lemma 3.2 above and Lemma 1.5.

---

## 1. Z1 (one-step bound) — VALID

### Lemma 1.1 (bad subspace; N93 l. 3911–4011, own proof)
Let $\Lambda\in\mathcal Z_R$, $F\subset\mathbb T$ measurable, $m=\mu(F)\in(0,1)$, $N(F)=[4R(1-m)/m]$. There is a subspace $V_F\subset L^2_\Lambda$
with $\dim V_F\le N(F)$ such that $\int_F|g|^2\ge\frac m2\|g\|^2$ for all $g\in L^2_\Lambda\ominus V_F$. If $m\ge\frac{4R}{4R+1}$ one can take $V_F=0$;
in particular $C(F,\Lambda)\le 2/m$ then.

*Proof.* $T_F=P_\Lambda\chi_F|_{L^2_\Lambda}$ has matrix $\langle T_Fe_{\lambda'},e_\lambda\rangle=\hat\chi_F(\lambda-\lambda')$, diagonal $m$. $Q_F:=T_F-mI$ is
self-adjoint with zero diagonal and
$\|Q_F\|_{HS}^2=\sum_{\lambda\ne\lambda'}|\hat\chi_F(\lambda-\lambda')|^2=\sum_{r\ne0}N_\Lambda(r)|\hat\chi_F(r)|^2\le R\sum_{r\ne0}|\hat\chi_F(r)|^2=R(m-m^2)$
(Parseval). So $Q_F$ is compact; let $s_1\ge s_2\ge\dots$ be the moduli of its eigenvalues (with multiplicity, padded by zeros).
Then $(N+1)s_{N+1}^2\le\sum_{i\le N+1}s_i^2\le Rm(1-m)$; for $N=N(F)$ we have $N+1>4R(1-m)/m$, hence $s_{N+1}<m/2$. Let $V_F$ be
spanned by eigenvectors of the $N$ eigenvalues of largest modulus (fewer if $Q_F$ has rank $<N$). For $g\perp V_F$,
$|\langle Q_Fg,g\rangle|\le s_{N+1}\|g\|^2$, so $\int_F|g|^2=\langle T_Fg,g\rangle=m\|g\|^2+\langle Q_Fg,g\rangle\ge\frac m2\|g\|^2$. If $m\ge\frac{4R}{4R+1}$ then
$\|Q_F\|\le\|Q_F\|_{HS}\le\sqrt{Rm(1-m)}\le m/2$ (equivalent to $R(1-m)\le m/4$). $\square$

### Lemma 1.2 (shift step; N93 l. 4024–4073, own proof)
Let $\Lambda\in\mathcal Z_R$, $0<\mu=\mu(E)\le\frac{4R}{4R+1}$, $n=[8R/\mu]$, and assume $(C_\tau)$. Then for every $f\in L^2_\Lambda$ and every
$t\in(0,\tau)$ there is a unit vector $a\in\mathbb C^{n+1}$ with
$$\Bigl\|\sum_{k=0}^na_kS_{kt}f\Bigr\|_2^2\le\kappa^2:=\frac{4(n+1)}{\mu}\int_E|f|^2 .$$
*Proof.* Fix $t$, put $F=E_t$, $m=\mu(F)\in[\mu/2,\mu]\subset(0,1)$. Then $N(F)\le[4R/m]\le[8R/\mu]=n$. The linear map
$a\mapsto\Pi_{V_F}\sum_ka_kS_{kt}f$ from $\mathbb C^{n+1}$ into $V_F$ ($\dim\le n$) has a nontrivial kernel; take a unit $a$ in it and put
$g=\sum_ka_kS_{kt}f$. Then $g\in L^2_\Lambda$ (translations preserve the spectrum) and $g\perp V_F$. For $x\in F$ all points $x+kt$
($0\le k\le n$) lie in $E$, and by Cauchy–Schwarz $|g(x)|^2\le\sum_k|f(x+kt)|^2$; hence
$\int_F|g|^2\le\sum_k\int_{E-kt}|f(x+kt)|^2dx=(n+1)\int_E|f|^2$. Lemma 1.1: $\|g\|^2\le\frac2m\int_F|g|^2\le\frac4\mu(n+1)\int_E|f|^2$. $\square$

**Definition.** For $f\in L^2(\mathbb T)$, $n\ge1$, $\tau,\kappa>0$: $f\in EP^n(\tau,\kappa)$ if for every $t\in(0,\tau)$ some unit $a(t)\in\mathbb C^{n+1}$
satisfies $\|\sum_{k=0}^na_k(t)S_{kt}f\|_{L^2(\mathbb T)}\le\kappa$ (the periodic version of N93's $EP^n_{\rm loc}$). With $q_a(z)=\sum_ka_kz^k$,
$\|\sum_ka_kS_{kt}f\|_2^2=\sum_{m\in\mathbb Z}|\hat f(m)|^2|q_a(e^{2\pi imt})|^2$.

### Proposition 1.3 (one-period estimate — the "whole period is one white interval" regime)
Let $n\ge1$, $\tau\in(0,1]$, $f\in EP^n(\tau,\kappa)$ and $e\subset\mathbb T$ measurable with $\mu(e)>0$. Then
$$\|f\|_2^2\le 2\Bigl(\frac{A_3}{\mu(e)}\Bigr)^{2n-1}\Bigl[\int_e|f|^2+4(n+1)^2\Bigl(\frac{6\pi}\tau\Bigr)^{2n}c_n^2\kappa^2\Bigr],\qquad
c_n^2:=\bigl(8(n+1)\,14^{2n}+1\bigr)\bigl(8n(n+1)\bigr)^{2n},$$
and consequently, with the absolute constant $A'':=1.6\cdot10^5A_3$,
$$\|f\|_2^2\le\Bigl(\frac{A''n^2}{\tau\mu(e)}\Bigr)^{2n}\Bigl(\int_e|f|^2+\kappa^2\Bigr).\tag{1.1}$$

*Proof.* **Step 0 (measurable selection).** Fix $\varepsilon>0$, $\kappa_\varepsilon=\kappa+\varepsilon$. For each $t\in(0,\tau)$ the map
$s\mapsto\sum_ka_k(t)S_{ks}f$ is continuous $\mathbb R\to L^2(\mathbb T)$, so its norm is $<\kappa_\varepsilon$ on an open interval $U_t\ni t$. By
Lindelöf, $(0,\tau)\subset\bigcup_iU_{t_i}$ for a sequence $t_i$; put $\tilde a(s)=a(t_i)$ with $i$ minimal such that $s\in U_{t_i}$. Then
$\tilde a$ is Borel, unit-valued, and $\|\sum_k\tilde a_k(s)S_{ks}f\|\le\kappa_\varepsilon$ for all $s\in(0,\tau)$. Write $q_s=q_{\tilde a(s)}$.
(At the single point $t_0$ chosen in Step 2 the original $a(t_0)$ with bound $\kappa$ is used.) We prove the proposition with
$\kappa_\varepsilon$ in place of $\kappa$ and let $\varepsilon\to0$ at the end (the final inequality does not involve $\varepsilon$-dependent objects).

**Step 1 (periodic Lemma 3.1: concentration of $\hat f$).** Let $\delta=\frac1{8n(n+1)}$, $\eta=(\delta/14)^n$ and
$\rho^2(\lambda)=\frac1\tau\int_0^\tau|q_s(e^{2\pi is\lambda})|^2ds$ ($\lambda\in\mathbb R$). The integrand is Borel in $(s,\lambda)$, bounded by
$(\sum_k|\tilde a_k|)^2\le n+1$ and continuous in $\lambda$, so $\rho^2$ is continuous, and by Tonelli
$\sum_m|\hat f(m)|^2\rho^2(m)=\frac1\tau\int_0^\tau\sum_m|\hat f(m)|^2|q_s(e^{2\pi ism})|^2ds\le\kappa_\varepsilon^2$.

(1a) *For each $s$, $U_s:=\{z\in\mathbb T:|q_s(z)|<\eta\}$ is a union of at most $n$ open arcs, each of normalized length $\le\delta$.*
$h(\vartheta)=|q_s(e^{2\pi i\vartheta})|^2-\eta^2$ is a real trigonometric polynomial of degree $\le n$ with mean $1-\eta^2>0$, so it is not
identically zero, has at most $2n$ zeros counted with multiplicity, and $U_s\ne\mathbb T$. $U_s$ is open, hence a disjoint union of open
arcs whose endpoints are zeros of $h$; an endpoint shared by two arcs of $U_s$ is a zero where $h$ does not change sign, hence of
even multiplicity $\ge2$. Counting endpoints with these weights, $2\#\{\text{arcs}\}\le2n$. If $V$ is one of the arcs, $\ell=\mu(V)$,
then [T1.4] applied to $q_s$ ($\le n+1$ terms) and $E=V$ gives
$1=(\sum|\tilde a_k|^2)^{1/2}\le\|q_s\|_W\le(14/\ell)^n\sup_V|q_s|\le(14/\ell)^n\eta=(\delta/\ell)^n$, so $\ell\le\delta$.

(1b) *If $\xi_1<\dots<\xi_{n+1}$ are real with $\xi_{j+1}-\xi_j\ge2\delta/\tau$, then $\sum_j\rho^2(\xi_j)\ge\eta^2/4$.* Let $s\in(\tau/2,\tau)$
with $\sum_j|q_s(e^{2\pi is\xi_j})|^2<\eta^2$. All $n+1$ points $e^{2\pi is\xi_j}$ lie in $U_s$, so two of them ($j'<j''$) lie in one arc of
length $\le\delta$: $|s\xi_{j''}-s\xi_{j'}-k|\le\delta$ for some $k\in\mathbb Z$, i.e. $|\xi_{j''}-\xi_{j'}-k/s|\le\delta/s<2\delta/\tau$. As
$\xi_{j''}-\xi_{j'}\ge2\delta/\tau$, $k\ge1$ and $k/s\in G:=\bigcup_{j'<j''}(\xi_{j''}-\xi_{j'}-\frac{2\delta}\tau,\xi_{j''}-\xi_{j'}+\frac{2\delta}\tau)$,
$\mu(G)\le\frac{n(n+1)}2\frac{4\delta}\tau\le\frac1{4\tau}$. By [L2.1] with $\varphi=\chi_G$, $\varepsilon=\tau/2$ (substitute $s=\frac\tau2v$):
$\int_{\tau/2}^\tau\sum_{k\ne0}\chi_G(k/s)ds\le\tau^2\mu(G)\le\tau/4$. So such $s$ form a set of measure $\le\tau/4$, and on the rest of
$(\tau/2,\tau)$ (measure $\ge\tau/4$) the sum is $\ge\eta^2$. Hence $\sum_j\rho^2(\xi_j)\ge\frac1\tau\cdot\frac\tau4\eta^2$.

(1c) *$S:=\{\lambda\in\mathbb R:\rho^2(\lambda)\le\eta^2/(8(n+1))\}$ is covered by $r\le n$ intervals $J_i=[\xi_i,\xi_i+2\delta/\tau)$.* $S$ is closed.
If $S$ is unbounded below or contains $n+1$ points with gaps $\ge2\delta/\tau$, (1b) gives $\eta^2/4\le(n+1)\eta^2/(8(n+1))$, absurd.
Put $\xi_1=\min S$, $\xi_{i+1}=\min(S\cap[\xi_i+2\delta/\tau,\infty))$ while this set is nonempty; the $\xi_i$ have gaps $\ge2\delta/\tau$, so
there are $r\le n$ of them, and every $\lambda\in S$ lies in $J_i$ for the largest $i$ with $\xi_i\le\lambda$.

(1d) $\sum_{m\in\mathbb Z\setminus\bigcup_iJ_i}|\hat f(m)|^2\le\sum_{m\notin S}|\hat f(m)|^2\le\frac{8(n+1)}{\eta^2}\sum_m|\hat f(m)|^2\rho^2(m)\le8(n+1)\eta^{-2}\kappa_\varepsilon^2$.

**Step 2 (essential spectrum).** *There are $\lambda_1,\dots,\lambda_n\in\mathbb R$ with*
$$\sum_{m\in\mathbb Z}|\hat f(m)|^2\prod_{j=1}^n\theta_\tau(m-\lambda_j)^2\le\kappa'^2:=c_n^2\kappa_\varepsilon^2 .\tag{1.2}$$
(2a) Let $\tilde S=\bigcup_i\tilde J_i$, $\tilde J_i=(\xi_i-\frac\delta\tau,\xi_i+\frac{3\delta}\tau)$ (the $\frac\delta\tau$-neighbourhood of $J_i$), and
$\tilde G=\tilde S-\tilde S$, a symmetric set with $\mu(\tilde G)\le r^2\frac{8\delta}\tau\le\frac{8\delta n^2}\tau$. If an arithmetic progression with
difference $1/s$ meets $\tilde S$ twice, then $k/s\in\tilde G$ for some $k\ne0$, hence also $-k/s\in\tilde G$ and $\sum_{k\ne0}\chi_{\tilde G}(k/s)\ge2$. By
[L2.1] the set of such $s\in(\tau/2,\tau)$ has measure $\le\frac12\tau^2\mu(\tilde G)\le4\delta n^2\tau<\tau/2$. Fix $t_0\in(\tau/2,\tau)$ outside it,
and $a=a(t_0)$ from the hypothesis: $\sum_m|\hat f(m)|^2|q(e^{2\pi it_0m})|^2\le\kappa^2$, $q=q_a$.

(2b) Let $d=\deg q\le n$ and $q(z)=\alpha\prod_{j=1}^d(z-z_j)$; put $\zeta_j=z_j/|z_j|$ ($\zeta_j=1$ if $z_j=0$) and $p(z)=\prod_{j\le d}(z-\zeta_j)$.
For $|w|=1$ and $r_0\ge0$, $|w-1|/|w-r_0|\le2/(1+r_0)$ (the ratio squared is $(2-2c)/(1+r_0^2-2r_0c)$, $c=\operatorname{Re}w$, decreasing in $c$).
Hence $|p/q|\le|\alpha|^{-1}\prod_j\frac2{1+|z_j|}$ on $\mathbb T$, while $1\le\sup_{\mathbb T}|q|\le|\alpha|\prod_j(1+|z_j|)$; so $|p|\le2^d|q|\le2^n|q|$ on $\mathbb T$
and $\sum_m|\hat f(m)|^2|p(e^{2\pi it_0m})|^2\le4^n\kappa^2$. ($d=0$: $p\equiv1$.)

(2c) The real zeros of $\lambda\mapsto p(e^{2\pi it_0\lambda})$ are $d$ progressions $\lambda_j^0+\frac1{t_0}\mathbb Z$ with $e^{2\pi it_0\lambda_j^0}=\zeta_j$. Each
meets $\tilde S$ at most once; let $\lambda_j$ be that point if it exists, otherwise $\lambda_j=\lambda_j^0$; for $d<j\le n$ let $\lambda_j$ be arbitrary.
Then $|p(e^{2\pi it_0\lambda})|=\prod_{j\le d}2|\sin\pi t_0(\lambda-\lambda_j)|$.

(2d) Let $\lambda\in\bigcup_iJ_i$ and $j\le d$. A point of $\lambda_j+\frac1{t_0}\mathbb Z$ at distance $<\delta/\tau$ from $\lambda$ lies in $\tilde S$, hence equals
$\lambda_j$. So $\operatorname{dist}(\lambda,\lambda_j+\frac1{t_0}\mathbb Z)\ge\min(\delta/\tau,|\lambda-\lambda_j|)\ge\frac\delta\tau\theta_\tau(\lambda-\lambda_j)$ (as $\delta<1$), and
using $|\sin\pi x|\ge2\operatorname{dist}(x,\mathbb Z)$ and $t_0>\tau/2$: $|\sin\pi t_0(\lambda-\lambda_j)|\ge2t_0\frac\delta\tau\theta_\tau(\lambda-\lambda_j)\ge\delta\theta_\tau(\lambda-\lambda_j)$.
Thus $|p(e^{2\pi it_0\lambda})|\ge(2\delta)^d\prod_{j\le d}\theta_\tau(\lambda-\lambda_j)\ge(2\delta)^n\prod_{j\le n}\theta_\tau(\lambda-\lambda_j)$ ($2\delta<1$, $\theta_\tau\le1$).

(2e) Therefore $\sum_{m\in\bigcup J_i}|\hat f(m)|^2\prod_j\theta_\tau(m-\lambda_j)^2\le(2\delta)^{-2n}4^n\kappa^2=\delta^{-2n}\kappa^2$, and by (1d) (and
$\theta_\tau\le1$) the sum over the other $m$ is $\le8(n+1)14^{2n}\delta^{-2n}\kappa_\varepsilon^2$. Adding gives (1.2).

**Step 3 (decomposition; Lemma 3.2 on the whole period).** Put $I_k=(\lambda_k-\frac1\tau,\lambda_k+\frac1\tau)$, $\tilde I_k=(\lambda_k-\frac2\tau,\lambda_k+\frac2\tau)$,
$E_0=\mathbb R\setminus\bigcup_kI_k$, $E_k=I_k\setminus\bigcup_{j<k}I_j$ ($1\le k\le n$), and $f_k=\sum_{m\in E_k\cap\mathbb Z}\hat f(m)e_m$. Then $f=\sum_{k=0}^nf_k$ in
$L^2$, $f_1,\dots,f_n$ are trigonometric polynomials ($E_k\cap\mathbb Z$ is finite), and by (1.2) each $\|\hat f_k\prod_j\theta_\tau(\cdot-\lambda_j)\|_{\ell^2}\le\kappa'$.
On $E_0$ all $|m-\lambda_j|\ge1/\tau$, so $\prod_j\theta_\tau=1$ and $\|f_0\|_2\le\kappa'$. For $k\ge1$ let $n_k=\#\{j:\lambda_j\in\tilde I_k\}\in[1,n]$,
$D_k=\prod_{j:\lambda_j\in\tilde I_k}(\frac d{dx}-2\pi i\lambda_j)$, $g_k=D_kf_k$, so $\hat g_k(m)=(2\pi i)^{n_k}\prod_{\lambda_j\in\tilde I_k}(m-\lambda_j)\hat f_k(m)$. For
$m\in I_k$: if $\lambda_j\in\tilde I_k$ then $|m-\lambda_j|<3/\tau$ and $\theta_\tau(m-\lambda_j)\ge\tau|m-\lambda_j|/3$; if $\lambda_j\notin\tilde I_k$ then
$|m-\lambda_j|>1/\tau$ and $\theta_\tau(m-\lambda_j)=1$. Hence $|\hat g_k(m)|\le(6\pi/\tau)^{n_k}\prod_{j=1}^n\theta_\tau(m-\lambda_j)|\hat f_k(m)|$ and
$\|g_k\|_2\le(6\pi/\tau)^{n_k}\kappa'\le(6\pi/\tau)^n\kappa'$ ($\tau\le1$).

[L3.2] on $J=[0,1]$ (proof: with $(\mathcal R_jh)(x)=e^{2\pi i\lambda_jx}\int_0^xe^{-2\pi i\lambda_jy}h(y)dy$ one has $(\frac d{dx}-2\pi i\lambda_j)\mathcal R_jh=h$
and $\sup_J|\mathcal R_jh|\le\int_J|h|$; so $\varphi=\mathcal R_{j_1}\cdots\mathcal R_{j_{n_k}}g_k$ solves $D_k\varphi=g_k$ — the factors commute — and
$\sup_J|\varphi|\le|J|^{n_k-1}\int_J|g_k|$; take $p_k=f_k-\varphi\in\ker D_k$) gives $p_k\in\ker D_k$ with
$\sup_{[0,1]}|f_k-p_k|\le\int_0^1|g_k|\le\|g_k\|_2\le(6\pi/\tau)^n\kappa'$. The multiset $\{\lambda_j:\lambda_j\in\tilde I_k\}$ is a sub-multiset of
$\{\lambda_1,\dots,\lambda_n\}$, so $D_k$ divides $D:=\prod_{j=1}^n(\frac d{dx}-2\pi i\lambda_j)$ and $p:=\sum_{k\ge1}p_k\in\ker D$. For a.e. $x\in[0,1]$,
$$|f(x)-p(x)|\le\Phi(x):=|f_0(x)|+n(6\pi/\tau)^n\kappa',\qquad\|\Phi\|_{L^2(0,1)}\le(n+1)(6\pi/\tau)^n\kappa'.$$

**Step 4 (Turán on the period).** By Lemma 1.5 below (Lemma 3.3 for $\ker D$) with $I=[0,1]$ and $e\subset[0,1)$:
$\|p\|_{L^2(0,1)}\le(A_3/\mu(e))^{n-\frac12}\|p\|_{L^2(e)}\le(A_3/\mu(e))^{n-\frac12}(\|f\|_{L^2(e)}+\|\Phi\|_2)$. Since $\|f\|_2\le\|p\|_{L^2(0,1)}+\|\Phi\|_2$
and $(A_3/\mu(e))^{n-1/2}\ge1$: $\|f\|_2\le(A_3/\mu(e))^{n-\frac12}(\|f\|_{L^2(e)}+2\|\Phi\|_2)$; squaring,
$\|f\|_2^2\le2(A_3/\mu(e))^{2n-1}(\int_e|f|^2+4\|\Phi\|_2^2)$, which is the first inequality (with $\kappa_\varepsilon$; let $\varepsilon\to0$).

**Step 5 (constants).** $c_n^2\le9(n+1)14^{2n}(8n(n+1))^{2n}\le9(n+1)(224n^2)^{2n}$ and $4(n+1)^2\cdot9(n+1)=36(n+1)^3\le6^{2n}8^n\le18^{2n}$
($n\ge1$). So $4\|\Phi\|^2\le(18\cdot6\pi\cdot224\,n^2/\tau)^{2n}\kappa^2\le(7.6\cdot10^4n^2/\tau)^{2n}\kappa^2$, and with $2\le2^{2n}$,
$(A_3/\mu(e))^{2n-1}\le(A_3/\mu(e))^{2n}$, $\tau\le1$, $n\ge1$ we get (1.1). $\square$

### Lemma 1.5 (Lemma 3.3 for quasi-polynomials)
Let $\lambda_1,\dots,\lambda_N\in\mathbb R$ (repetitions allowed), $D=\prod_j(\frac d{dx}-2\pi i\lambda_j)$, $Dp=0$ on $\mathbb R$, $I$ a bounded interval,
$e\subset I$ with $\mu(e)>0$. Then $\|p\|_{L^2(I)}\le\{A_3\mu(I)/\mu(e)\}^{N-\frac12}\|p\|_{L^2(e)}$.

*Proof.* Put $\lambda_j^\varepsilon=\lambda_j+j\varepsilon$; for small $\varepsilon>0$ these are distinct. Let $p_\varepsilon$ solve $D_\varepsilon p_\varepsilon=0$ with the same
Cauchy data as $p$ at the left end of $I$. The coefficients of $D_\varepsilon$ (elementary symmetric functions of the $2\pi i\lambda_j^\varepsilon$) tend to
those of $D$, so by Grönwall for the companion first-order system, $p_\varepsilon\to p$ uniformly on $I$. Each $p_\varepsilon$ is
$\sum_jc_j^\varepsilon e^{2\pi i\lambda_j^\varepsilon x}$, so [L3.3] applies to it; let $\varepsilon\to0$. $\square$

### Theorem Z1
*There is an absolute $A''$ such that for $\Lambda\in\mathcal Z_R$, $0<\mu=\mu(E)\le\frac{4R}{4R+1}$, $n=[8R/\mu]$ and $\tau\in(0,1]$ with $(C_\tau)$:*
$\|f\|_2^2\le(A''n^2/(\tau\mu))^{2n}(1+4(n+1)/\mu)\int_E|f|^2$ *for all $f\in L^2_\Lambda$.*

*Proof.* By Lemma 1.2, $f\in EP^n(\tau,\kappa)$ with $\kappa^2=\frac{4(n+1)}\mu\int_E|f|^2$ ($n\ge8R\ge8$). Apply (1.1) with $e=E$. $\square$

**Comparison with the claim/N93.** Exactly the claimed inequality, with $A''=1.6\cdot10^5A_3$. The periodic estimate needed is
Proposition 1.3 (N93 states it only inside the proof of Theorem 3.6, l. 3854–3876, via white intervals of length $M'\tau=1$). The
proof above is simpler than the route through §3.2: on the single interval $J=[0,1]$ Lemma 3.2 gives a *uniform* error
$\int_0^1|g_k|\le\|g_k\|_2$, so no maximal function and no white/black decomposition are needed. The hypothesis $\tau\le1$ is used
only to absorb $(6\pi/\tau)^{n_k}\le(6\pi/\tau)^n$ and the coefficient $2(A_3/\mu)^{2n-1}$ of $\int_e|f|^2$ into $(A''n^2/(\tau\mu))^{2n}$
(for $\tau\to\infty$ the bound must not tend to $0$: $f=$ one exponential has $\kappa=0$ for all $\tau$).
