STATUS (2026-12-08, blind reconstructor, level 1): COMPLETE. Z1, Z2, Z4, Z5, Z6 VALID with complete own proofs; Z3 INCONCLUSIVE (proved:
the claim when $nL\rho\le1/(4e)$, a lower bound matching it up to the logarithm, the obstruction for $\rho=1/(n+1)$, and the reduction to the
missing lemma (ML) of §3.3).

# Blind reconstruction (level 1) — target zygmund-exponent, claims Z1–Z6

Curated by Paata Ivanisvili

Level: 1 (statements only). Read: `blind_statements.md`, `NOTE.md` §§1–5 only, N93 (`data/pdf/arch_paper.tex`, l. 400–470,
1105–1260, 1695–1735, 2905–4262). Not read: `constructor_A.md`, `constructor_B.md`, `code_A/`, `code_B/`, NOTE §6, `AUDIT.md`,
any audit file. All proofs below are my own; N93 is cited only through numbered results whose statements are quoted in §0.

## Verdict table

| Claim | Verdict | Key idea |
|---|---|---|
| Z1 | VALID | Lemma 1.1 (bad subspace, Hilbert–Schmidt bound) + Lemma 1.2 (shift step, $\kappa^2=\frac{4(n+1)}\mu\int_E\lvert f\rvert^2$) + Prop. 1.3, an own proof of the periodic one-period estimate (Lindelöf selection; periodic Lemma 3.1 with threshold $(\delta/14)^n$; essential spectrum via a good $t_0$; Lemma 3.2 on the whole period, uniform error; Lemma 3.3 extended to $\ker D$). $A''=1.6\cdot10^5A_3$. |
| Z2 | VALID | Arcs: $\tau=\mu/(2n)$. $K$ arcs: $\mu(E\setminus E_t)\le Knt$, $\tau=\mu/(2Kn)$ (gives 16 in place of 32). Span $N$: bathtub, since a sublevel set of $\lvert f\rvert^2$ is $\le N$ arcs. Exponent exactly 1 on arcs (with Z4). |
| Z3 | INCONCLUSIVE | Proved: the claim when $nL\rho\le1/(4e)$ (then $(C_{\mu/4n})$ holds); $\log C\ge2/(3\pi e^3\mu)$ (Z4); for $\rho=1/(n+1)$ no subset of $E_{SC}$ has $(C_\tau)$ for any $\tau>d_L/(n+1)$, on admissible families with $Q\to\infty$, so Z1/Z2 cannot give uniformity in $Q$; periodization lemma, reducing Z3 to the $I$-cut lemma (ML). Missing: a lattice-shift version of Prop. 1.3, i.e. averaging over integer multiples (no analogue of [L2.1]) and a discrete $L^2$ Turán inequality. |
| Z4 | VALID | $S_p$ is Sidon ($R=1$); test vector with $p-1$ vanishing moments about the midpoint; Taylor remainder $\le\lvert y\rvert^m/m!$, $m!\ge(m/e)^m$; gives $C\ge\frac{3\pi}2e^{2p}$. |
| Z5 | VALID | The subspace $W$ with $(p-1)/2$ vanishing moments has $\dim W\ge\lceil p/2\rceil$ and $\int_J\lvert f\rvert^2\le\frac\mu4\lVert f\rVert^2$ on it (Taylor bound); min–max gives $\ge\lceil p/2\rceil$ eigenvalues $\le\mu/4$. So every admissible bad subspace has dimension $\ge1/(24\pi e\mu)$, and Lemma 1.1's $N(J)\asymp1/\mu$ is optimal in $\mathcal Z_1$ (the Rademacher comparison was not checked). |
| Z6 | VALID | (a) geometric sum over $\mu_k=(1+c)^k\mu$; (b) difference inequality $\psi(\mu)\le w(\mu)+\psi(\mu+d(\mu))$ compared with $\int_\mu^1x^{-2-\alpha}\log\frac{AR}x\,dx$. |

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
($n\ge1$). So $4\|\Phi\|^2\le(18\cdot6\pi\cdot224\,n^2/\tau)^{2n}\kappa^2\le(7.7\cdot10^4n^2/\tau)^{2n}\kappa^2$ ($18\cdot6\pi\cdot224<7.61\cdot10^4$). With
$2\le2^{2n}$, $(A_3/\mu(e))^{2n-1}\le(A_3/\mu(e))^{2n}$, $\tau\le1$, $n\ge1$: $\|f\|_2^2\le(2\cdot7.7\cdot10^4A_3n^2/(\tau\mu(e)))^{2n}(\int_e|f|^2+\kappa^2)$,
and $2\cdot7.7\cdot10^4\le1.6\cdot10^5$ gives (1.1). $\square$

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

---

## 2. Z2 (consequences) — VALID

Throughout, for $\mu(E)>\frac{4R}{4R+1}$ Lemma 1.1 gives $C(E,\Lambda)\le2/\mu$, which is below every bound stated (all have
$\log C\ge\log(A_1R/\mu^2)\ge\log(2/\mu)$); so assume $\mu\le\frac{4R}{4R+1}$, $n=[8R/\mu]$. We use $1+\frac{4(n+1)}\mu\le1+\frac{32R}{\mu^2}+\frac4\mu\le\frac{37R}{\mu^2}$
and $n\le8R/\mu$. Put $A_1:=1024A''$ ($\ge37$).

**(a) Arcs.** If $E=[a,a+\mu)$, then for $0<t$ and $x\in[a,a+\mu-nt)$ all $x+kt$ ($0\le k\le n$) lie in $E$, so $E_t\supset[a,a+\mu-nt)$ and
$(C_\tau)$ holds with $\tau=\mu/(2n)\le1$. Z1 gives
$$\log C(E,\Lambda)\le2n\log\frac{2A''n^3}{\mu^2}+\log\frac{37R}{\mu^2}\le\frac{16R}\mu\log\frac{A_1R^3}{\mu^5}+\log\frac{A_1R}{\mu^2}
\le B_0\frac R\mu\log\frac R\mu$$
with an absolute $B_0$ (use $\log(A_1R^3/\mu^5)\le5\log(A_1R/\mu)$ and $R/\mu\ge\frac54$). Hence for every $\beta>1$ and every $R$,
$C(E,\Lambda)\le\exp(B\mu^{-\beta})$ on arcs, i.e. $\beta^*_{\rm arc}\le1$. Conversely Z4 (§4) gives, for $R=1$, arcs $J_p$ with
$\log C(J_p,S_p)\ge2p=\frac4{3\pi e^2\mu(J_p)}$; for $\beta<1$ no $B$ satisfies $\exp(B\mu(J_p)^{-\beta})\ge C(J_p,S_p)$ for all $p$. So the
exponent on arcs is exactly $1$ (already within $\mathcal Z_1$). [The upper bound also follows from Mandelbrojt's theorem quoted in
NOTE §1, but with untracked constants; the proof here is self-contained modulo [T1.4], [L2.1], [L3.3].]

**(b) Unions of at most $K$ arcs.** Merging overlapping arcs, $E=\bigsqcup_{i\le K'}[a_i,b_i)$ mod 1 with $K'\le K$ (null sets do not
affect $C$; $E\ne\mathbb T$ as $\mu<1$). For $0\le s<1$: $[a_i,b_i)\setminus([a_i,b_i)-s)\subset[b_i-s,b_i)$. If $x\in E\setminus E_t$, then $x\in[a_i,b_i)$
for some $i$ and $x+kt\notin E\supset[a_i,b_i)$ for some $1\le k\le n$, so $x\in[b_i-kt,b_i)\subset[b_i-nt,b_i)$. Hence $\mu(E\setminus E_t)\le Knt$ and
$(C_\tau)$ holds with $\tau=\mu/(2Kn)\le1$. Z1 gives
$$\log C(E,\Lambda)\le2n\log\frac{2KA''n^3}{\mu^2}+\log\frac{37R}{\mu^2}\le\frac{16R}\mu\log\frac{A_1R^3K}{\mu^5}+\log\frac{A_1R}{\mu^2},$$
which is the claim with $16$ in place of $32$ (the logarithm is $\ge0$, so the claimed bound with $32R/\mu$ follows).

**(c) Spectra of bounded span.** Let $\Lambda\in\mathcal Z_R$, $\Lambda\subset[a,a+N]$, $N\ge1$, $E$ measurable with $0<\mu<1$, and $0\ne f\in L^2_\Lambda$
(a trigonometric polynomial). $h=|f|^2=\sum_{\lambda,\lambda'}\hat f(\lambda)\overline{\hat f(\lambda')}e_{\lambda-\lambda'}$ is a real trigonometric polynomial of degree
$\le N$. If $h$ is constant, $\int_E|f|^2=\mu\|f\|^2$. Otherwise every level set $\{h=s\}$ is finite, so $s\mapsto\mu\{h<s\}$ is continuous,
nondecreasing, from $0$ to $1$; choose $s$ with $\mu(G)=\mu$, $G=\{h<s\}$. Bathtub:
$\int_Eh-\int_Gh=\int_{E\setminus G}h-\int_{G\setminus E}h\ge s(\mu(E\setminus G)-\mu(G\setminus E))=0$. As in Step (1a), $G$ (open, $\ne\mathbb T$, endpoints of its
arcs are zeros of the degree-$\le N$ real trigonometric polynomial $h-s\not\equiv0$, shared endpoints have even multiplicity) is a
union of at most $N$ arcs. By (b) with $K=N$: $\|f\|^2\le C(G,\Lambda)\int_G|f|^2\le C(G,\Lambda)\int_E|f|^2$ with
$\log C(G,\Lambda)\le\frac{32R}\mu\log\frac{A_1R^3N}{\mu^5}+\log\frac{A_1R}{\mu^2}$. Taking the supremum over $f$ gives the claim. $\square$

---

## 3. Z3 (Swiss cheese) — INCONCLUSIVE

**Notation.** $q_j:=1/d_j=Q^{j-1}/d_1\in\mathbb N$. $P_j:=\{x\in\mathbb T: x\bmod d_j\notin[\frac{(1-\rho)d_j}2,\frac{(1+\rho)d_j}2)\}$ (well defined on $\mathbb T$ because
$q_j\in\mathbb N$), $P_{\ge\ell}:=\bigcap_{\ell\le j\le L}P_j$, so $E_{SC}=I\cap P_{\ge1}$. Since $(1\mp\rho)Q/2\in\mathbb N$, the endpoints of the level-$j$ holes
are multiples of $d_{j+1}$, so $I\cap P_1\cap\dots\cap P_j$ (and $P_\ell\cap\dots\cap P_j$) is a union of $d_{j+1}$-cells $[md_{j+1},(m+1)d_{j+1})$, and $P_{j+1}$
occupies the fraction $1-\rho$ of each such cell; this gives $\mu(E_{SC})=Md_1(1-\rho)^L$ and $\mu(P_{\ge\ell})=(1-\rho)^{L-\ell+1}\ge1/e$. Write $|I|=Md_1$;
then $\mu\le|I|=\mu(1-\rho)^{-L}\le e\mu$. (The hypothesis $d_1<\mu/2$ is implied by the others: $d_1=|I|/M\le e\mu/8$.) As in §2 we may assume
$\mu\le\frac{4R}{4R+1}$ (otherwise $C\le2/\mu$).

### 3.1 The claim holds when $nL\rho\le1/(4e)$ (proved)

**Proposition 3.1.** *If moreover $nL\rho\le\frac1{4e}$, then $E_{SC}$ satisfies $(C_\tau)$ with $\tau=\mu/(4n)$, and for every $\Lambda\in\mathcal Z_R$*
$$\log C(E_{SC},\Lambda)\le\frac{16R}\mu\log\frac{2A_1R^3}{\mu^5}+\log\frac{A_1R}{\mu^2},$$
*uniformly in $Q,M,d_1,L$ (and without using $Q\ge16n^2$, $L\le n$, $M\ge8$, $4\mid\rho Q$).*

*Proof.* Let $E=E_{SC}$, $t\in(0,\tau)$. If $x\in E\setminus E_t$ then $x\in E$ and $x+kt\notin E$ for some $1\le k\le n$, so either $x+kt\notin I$ or
$x+kt\in\mathbb T\setminus P_j$ for some $j$. (i) $\{x\in I:\exists s\in(0,nt],\,x+s\notin I\}\subset[\max(0,|I|-nt),|I|)$ (if $0\le x<|I|-nt$ then
$x+s\in(x,|I|)\subset I$ for all $s\in(0,nt]$), a set of measure $\le nt$. (ii) For fixed $j,k$: $(\mathbb T\setminus P_j)-kt$ is $d_j$-periodic of density $\rho$, and
$I$ is a union of $|I|/d_j\in\mathbb N$ whole periods, so $\mu(I\cap((\mathbb T\setminus P_j)-kt))=\rho|I|$. Summing over $1\le k\le n$, $1\le j\le L$:
$$\mu(E\setminus E_t)\le nt+nL\rho|I|\le nt+e\mu nL\rho<\frac\mu4+\frac\mu4 .$$
So $\mu(E_t)>\mu/2$. Z1 with $\tau=\mu/(4n)\le1$: $\log C\le2n\log\frac{4A''n^3}{\mu^2}+\log\frac{37R}{\mu^2}$, and $4A''n^3/\mu^2\le2048A''R^3/\mu^5=2A_1R^3/\mu^5$,
$2n\le16R/\mu$. $\square$

### 3.2 For $\rho=1/(n+1)$ the route through Z1/Z2 is closed (proved)

**Proposition 3.2.** *Let $\rho=\frac1{n+1}$ and $t^*=\frac{d_L}{n+1}$. For every measurable $E'\subset E_{SC}$ and every integer $n'\ge n$,
$\bigcap_{k=0}^{n'}(E'-kt^*)=\emptyset$. Hence no $E'\subset E_{SC}$ satisfies $(C_\tau)$ (with its own $n'=[8R/\mu(E')]\ge n$) for any $\tau>t^*$.*

*Proof.* Put $u=\frac{d_L}{2(n+1)}$; then $t^*=2u$, $d_L=2(n+1)u$, and the level-$L$ hole residues are $[\frac{(1-\rho)d_L}2,\frac{(1+\rho)d_L}2)=[nu,(n+2)u)$.
For $x\in[0,1)$ let $y_k=x+2ku\in\mathbb R$, $0\le k\le n$. The residues $y_k\bmod d_L$ form a coset of the subgroup $2u\mathbb Z/2(n+1)u\mathbb Z$, which has
exactly $n+1$ elements, and a half-open interval of length $2u$ contains exactly one element of each such coset; so $y_k\bmod d_L\in[nu,(n+2)u)$ for
some $k\le n$. As $q_L\in\mathbb N$, $(y_k\bmod1)\bmod d_L=y_k\bmod d_L$, so $y_k\bmod1\notin P_L\supset E_{SC}\supset E'$, i.e. $x\notin E'-kt^*$. $\square$

**Admissible families.** Let $R\ge1$, $n\ge22R$, $1\le L\le n$, $s\ge4n$ be integers, $\rho=\frac1{n+1}$, $Q=4(n+1)s$. Then $\rho Q=4s$, $(1-\rho)Q/2=2ns\in\mathbb N$,
$Q\ge16n^2$, $(1-\rho)^{-L}=(1+\frac1n)^L\le e$, $\rho\le\frac19$. Put $a=8R(1+\frac1n)^L/(n+1)\le8eR/(22R+1)<1$ and $b=\min\{8R(1+\frac1n)^L/n,1\}>a$. Choose
$N_1\in\mathbb N$ with $N_1(b-a)\ge1$, $N_1a\ge8$, and $M=\lfloor bN_1\rfloor$, $d_1=1/N_1$: then $M>bN_1-1\ge aN_1\ge8$ and $Md_1\in(a,b]$, so $Md_1\le1$ and
$\mu=Md_1(1-\rho)^L\in(\frac{8R}{n+1},\frac{8R}n]$, i.e. $[8R/\mu]=n$, and $\mu\le\frac8{22}<\frac{4R}{4R+1}$. All hypotheses of Z3 hold, and $Q$ is arbitrarily large.

**Consequences.** On these families: (a) Z1 can be applied to $E'\subset E_{SC}$ (and $C(E_{SC})\le C(E')$) only with $\tau\le t^*$, and then its bound
is at least $2n\log\frac1{t^*}=2n[(L-1)\log Q+\log\frac1{d_1}+\log(n+1)]\to\infty$ as $s\to\infty$ ($L\ge2$). (b) Each component of $E_{SC}$ lies in a level-$L$
white interval of length $(1-\rho)d_L<d_L$, so $E_{SC}$ has $K\ge\mu/d_L$ components and the Z2(b) bound is $\ge\frac{32R}\mu(L-1)\log Q$. (c) Z2(c) does not
apply ($\Lambda\in\mathcal Z_R$ is arbitrary). These are statements about *upper bounds*: they do not show that $C(E_{SC},\Lambda)$ is large, only that Z3
needs an ingredient beyond Z1/Z2 (consistent with NOTE (E3)). For general $\rho\in(\frac{1-1/(2e)}{n+1},\frac1{n+1}]$, $E_{SC}$ itself fails $(C_\tau)$ for
$\tau>\rho d_L$: at $t=\rho d_L$ the translates by $-kt$ ($0\le k\le n$) of the level-$L$ hole residues tile an interval of length $(n+1)\rho d_L\le d_L$,
so $\mu((E_{SC})_t)\le|I|(1-(n+1)\rho)\le e\mu(1-(n+1)\rho)<\mu/2$.

**Lower bound (proved; Z3 would be sharp up to the logarithm).** If $|I|\le\frac1{6\pi e^2}$, Bertrand gives a prime $p\in(x,2x]$, $x=\frac1{3\pi e^2|I|}\ge2$,
so $p\ge3$ and $|J_p|=\frac2{3\pi e^2p}\ge|I|$. Translations act unitarily on $L^2_\Lambda$ and $C(\cdot,\Lambda)$ is decreasing for inclusion, so by Z4
$C(E_{SC},S_p)\ge C(I,S_p)\ge C(J_p,S_p)\ge\frac{3\pi}2e^{2p}$ and $\log C(E_{SC},S_p)\ge2p\ge\frac2{3\pi e^2|I|}\ge\frac2{3\pi e^3\mu}$ (here $R(S_p)=1$).

### 3.3 Reduction to the "$I$-cut" (proved) and the missing step

**Lemma 3.3 (periodization).** *Let $q=1/d\in\mathbb N$ and $F\subset\mathbb T$ measurable with $F+d=F$. Then $C(F,\Lambda)\le D_R(\mu(F))$ for $\Lambda\in\mathcal Z_R$.*

*Proof.* For $f=\sum a_\lambda e_\lambda\in L^2_\Lambda$ and $c\in\{0,\dots,q-1\}$ let $f_c=\sum_{\lambda\equiv c\,(q)}a_\lambda e_\lambda$. Then $f_c(x)=e^{2\pi icx}g_c(qx)$ with
$g_c=\sum_{\lambda\equiv c}a_\lambda e_{(\lambda-c)/q}\in L^2_{\Lambda'_c}$, $\Lambda'_c=(\Lambda\cap(c+q\mathbb Z)-c)/q\subset\mathbb Z$, and $N_{\Lambda'_c}(r)\le N_\Lambda(qr)\le R$, so $\Lambda'_c\in\mathcal Z_R$.
Since $f_c(y+jd)=e^{2\pi icj/q}f_c(y)$, for $c\ne c'$: $\int_Ff_c\overline{f_{c'}}=\int_{F\cap[0,d)}f_c\overline{f_{c'}}\sum_{j=0}^{q-1}e^{2\pi i(c-c')j/q}=0$. With
$F'=\{z\in[0,1):z/q\in F\}$ we have $x\in F\iff qx\bmod1\in F'$, $\mu(F')=\mu(F)$, and $\int_F|g_c(qx)|^2dx=\int_{F'}|g_c|^2$. Hence
$\int_F|f|^2=\sum_c\int_{F'}|g_c|^2\ge D_R(\mu(F))^{-1}\sum_c\|g_c\|^2=D_R(\mu(F))^{-1}\|f\|^2$. $\square$

Since $P_{\ge1}$ is $d_1$-periodic with $\mu(P_{\ge1})\ge1/e$, $C(P_{\ge1},\Lambda)\le D_R(1/e)<\infty$ ([T3.6]); $E_{SC}=I\cap P_{\ge1}$ and
$C(E_{SC},\Lambda)\le K\cdot D_R(1/e)$, where $K=K(E_{SC},\Lambda):=\sup_f\int_{P_{\ge1}}|f|^2/\int_{E_{SC}}|f|^2\le C(E_{SC},\Lambda)$. So, up to the constant
$\log D_R(1/e)$ (depending on $R$ only), **Z3 is equivalent to the missing lemma**

> **(ML)** $\log K(E_{SC},\Lambda)\le B(R)\frac R\mu\log\frac R\mu$ for all admissible Swiss cheeses and $\Lambda\in\mathcal Z_R$,

i.e. cutting the periodic set $P_{\ge1}$ down to the arc $I$ costs only $e^{O(n\log n)}$. (Reading "O" in Z3 with a constant depending on $R$; with an
absolute constant one would also need $\log D_R(1/e)=O(R\log R)$, which I cannot show.)

**Lattice shifts are good (proved).** (i) If $M\ge2n$ and $t=jd_1$, $1\le j\le M/(2n)$: $P_{\ge1}$ is $t$-invariant and $[0,|I|-nt)$ is a union of
$d_1$-cells, so $(E_{SC})_t\supset[0,|I|-nt)\cap P_{\ge1}$ has measure $\ge(|I|-nt)(1-\rho)^L\ge\mu/2$. (ii) For any $M$ and $t=jd_2$,
$1\le j\le\frac{M(1-\rho)Q}{2(M+1)n}$ (at least $6n$ values, by $M\ge8$, $\rho\le\frac19$, $Q\ge16n^2$): $A:=I\cap P_1$ consists of $M+1$ intervals
$[a_i,b_i)$ with endpoints in $d_2\mathbb Z$ and total length $M(1-\rho)d_1$; $P_{\ge2}$ is $t$-invariant; so $(E_{SC})_t\supset\bigcup_i[a_i,b_i-nt)\cap P_{\ge2}$,
of measure $\ge(\mu(A)-(M+1)nt)(1-\rho)^{L-1}\ge\mu/2$. In both cases Lemma 1.2 applies verbatim (its proof uses only $\mu(E_t)\ge\mu/2$ for the given
$t$): for each such $t$ some unit $a(t)$ has $\|\sum_ka_k(t)S_{kt}f\|^2\le\frac{4(n+1)}\mu\int_{E_{SC}}|f|^2$. (This is presumably the role of
$Q\ge16n^2$ and $M\ge8$.) With $d=d_1$, $J=\lfloor M/(2n)\rfloor$ in case (i) and $d=d_2$, $J\ge6n$ in case (ii, used when $M<2n$, so $d_1>\mu/(2n)$), one has
$q/J\le Cn^2/\mu$ in both cases.

**The missing step.** What would close (ML) is a *lattice version of Proposition 1.3*: if $q=1/d\in\mathbb N$, $J\ge2n$, and for every
$j\in\{1,\dots,J\}$ a unit $a^{(j)}\in\mathbb C^{n+1}$ satisfies $\|\sum_ka^{(j)}_kS_{kjd}f\|\le\kappa$, then for $F$ $d$-periodic and $A$ a union of $d$-cells,
$\int_F|f|^2\le(Cnq/(J\mu(A)))^{Cn}(\int_{A\cap F}|f|^2+\kappa^2)$. With the bound $q/J\le Cn^2/\mu$ above this gives (ML) and hence Z3. I could not prove
it. The proof of Proposition 1.3 breaks at two places:

- (α) Steps (1b) and (2a) average over $t\in(\tau/2,\tau)$ and use [L2.1] to show that a fixed frequency difference $\Delta$ satisfies $\|t\Delta\|>\delta$ for
  most $t$. For $t=jd$ only $\Delta\bmod q$ matters, and if $\Delta\equiv qa/b\pmod q$ with $b\ge2$ small, then $\|jd\Delta\|=0$ for every $j\in b\mathbb Z$: a
  proportion about $1/b$ of the shifts cannot separate this pair. With $n(n+1)/2$ pairs the union bound in (1b) and the choice of $t_0$ in (2a) fail, and
  I know no replacement with polynomial losses.
- (β) Step 4 would need, on each fibre $\{y+md:m\in\mathbb Z_q\}$, an $L^2$ Turán inequality for $n$-term (quasi-)exponential sums in $m$, from the index set of
  $A$ (a union of at most $M+1$ blocks of density $\mu(A)$) to all of $\mathbb Z_q$, with constant $e^{O(n\log(1/\mu))}$. [L3.3] is continuous and does
  not give this directly.

(The fibrewise use is legitimate: the essential set and $t_0$ in Proposition 1.3 depend only on the coefficient choices, not on $f$.) Heuristically
the multiscale holes should not create bad functions: for $\rho\le1/(n+1)\le1/(4R+1)$, Lemma 1.1 gives $C(P_j,\Lambda)\le2/(1-\rho)$, so no
single-scale component can concentrate on the holes. But I have neither a proof of (ML) nor a counterexample. **Verdict: INCONCLUSIVE.** Proved here:
Proposition 3.1 (the claim when $nL\rho\le1/(4e)$), Proposition 3.2 with the admissible families, the lower bound $\log C\ge2/(3\pi e^3\mu)$, and the
reduction Z3 $\Leftrightarrow$ (ML). Missing: the lattice version of Proposition 1.3 (items (α), (β)).

---

## 4. Z4 (lower bound on arcs for Sidon spectra) — VALID

Let $p\ge3$ be prime, $r_k=k^2\bmod p\in[0,p-1]$, $a_k=2pk+r_k$ ($0\le k<p$), $S_p=\{a_k\}$ (distinct: $a_k\in[2pk,2pk+p-1]$).

*$S_p$ is Sidon and $R(S_p)=1$.* If $a_k+a_l=a_{k'}+a_{l'}$, then $2p(k+l-k'-l')=r_{k'}+r_{l'}-r_k-r_l\in(-2p,2p)$, so $k+l=k'+l'$ and
$r_k+r_l=r_{k'}+r_{l'}$; hence $k^2+l^2\equiv k'^2+l'^2$ and $2kl\equiv2k'l'$ (mod $p$), so $kl\equiv k'l'$ ($p$ odd), and $\{k,l\},\{k',l'\}$ are
the root multisets in $\mathbb F_p$ of the same quadratic; as $0\le k,l,k',l'<p$, $\{k,l\}=\{k',l'\}$. If $a_k-a_l=a_{k'}-a_{l'}\ne0$ then
$a_k+a_{l'}=a_{k'}+a_l$, so $\{k,l'\}=\{k',l\}$; $k=l$ is impossible, hence $(k,l)=(k',l')$. So $N_{S_p}(r)\le1$ for $r\ne0$, with equality
for some $r$ ($p\ge2$ elements): $R(S_p)=1$.

*The test function.* Let $c=\frac12(\min S_p+\max S_p)$; since $\max S_p-\min S_p\le2p(p-1)+p-1<2p^2$, $|a_k-c|<p^2$ for all $k$. Choose
$0\ne(c_k)_{k<p}$ with $\sum_kc_k(a_k-c)^j=0$ for $j=0,1,\dots,p-2$ ($p-1$ homogeneous equations, $p$ unknowns), and
$f=\sum_kc_ke_{a_k}\in L^2_{S_p}$, $\|f\|_2^2=\sum|c_k|^2>0$. For real $y$ and $m\ge1$, $|e^{iy}-\sum_{j<m}(iy)^j/j!|\le|y|^m/m!$. The moment conditions
kill the Taylor terms of order $\le p-2$ of $e^{-2\pi icx}f(x)=\sum_kc_ke^{2\pi i(a_k-c)x}$, so
$$|f(x)|\le\sum_k|c_k|\frac{(2\pi|a_k-c||x|)^{p-1}}{(p-1)!}.$$
On $J_p=\{|x|\le\frac1{3\pi e^2p}\}$ (length $\mu(J_p)=\frac2{3\pi e^2p}$): $2\pi|a_k-c||x|<\frac{2\pi p^2}{3\pi e^2p}=\frac{2p}{3e^2}\le\frac{p-1}{e^2}$ (as $p\ge3$), and
$(p-1)!\ge((p-1)/e)^{p-1}$, so $|f(x)|\le e^{-(p-1)}\sum_k|c_k|\le e^{-(p-1)}\sqrt p\,\|f\|_2$. Therefore
$\int_{J_p}|f|^2\le\mu(J_p)\,p\,e^{-2(p-1)}\|f\|_2^2$ and
$$C(J_p,S_p)\ge\frac{e^{2p-2}}{p\,\mu(J_p)}=\frac{e^{2p-2}\cdot3\pi e^2p}{2p}=\frac{3\pi}2e^{2p}.\qquad\square$$
Consequence: $\log C(J_p,S_p)\ge2p=\frac4{3\pi e^2}\mu(J_p)^{-1}$ with $\mu(J_p)\to0$, so for $\beta<1$ no $B$ works even for $R=1$ and arcs:
$\beta^*\ge\beta^*_{1,\rm arc}\ge1$. (Numerically the true $C(J_p,S_p)$ is much larger; see §7.)

---

## 5. Z5 (the dimension route fails) — VALID

Let $p\ge3$ be prime, $\mu=\frac1{12\pi ep}$, $J$ an arc of length $\mu$. Translating $J$ by $s$ conjugates $T_J$ by the unitary
$e_\lambda\mapsto e^{2\pi i\lambda s}e_\lambda$ of $L^2_{S_p}$, so assume $J=\{|x|\le\mu/2\}$. Let $m=\frac{p-1}2=\lfloor p/2\rfloor$ and
$W=\{\sum_kc_ke_{a_k}:\sum_kc_k(a_k-c)^j=0,\ 0\le j\le m-1\}$, so $\dim W\ge p-m=\lceil p/2\rceil$. For $f\in W$ and $x\in J$, as in §4,
$|f(x)|\le\sqrt p\|f\|_2\,(2\pi p^2\cdot\frac\mu2)^m/m!$, and $\pi p^2\mu=\frac p{12e}$, $m!\ge(m/e)^m$, $m\ge p/3$ give
$(\frac p{12e})^m(\frac em)^m=(\frac p{12m})^m\le4^{-m}$. Hence $\int_J|f|^2\le\mu\,p\,16^{-m}\|f\|^2=\mu\,p\,4^{-(p-1)}\|f\|^2\le\frac\mu4\|f\|^2$
(since $p\le4^{p-2}$ for $p\ge3$). By the min–max principle for the self-adjoint $T_J$ on the $p$-dimensional $L^2_{S_p}$, the $k$-th
smallest eigenvalue is $\le\max_{f\in W,\|f\|=1}\langle T_Jf,f\rangle\le\mu/4$ for $k\le\dim W$: at least $\lceil p/2\rceil\ge\frac p2=\frac1{24\pi e\mu}$
eigenvalues are $\le\mu/4$. $\square$

Meaning, made precise: if $V\subset L^2_{S_p}$ is any subspace with $\int_J|g|^2\ge\frac\mu2\|g\|^2$ for all $g\perp V$, then $W\cap V^\perp=0$, so
$\dim V\ge\dim W\ge\frac1{24\pi e\mu}$. Since $R(S_p)=1$, the dimension $N(J)=[4(1-\mu)/\mu]$ of Lemma 1.1 is optimal up to the
absolute factor $\approx96\pi e$ for this spectrum: no argument that keeps N93's scheme "(*) off a bad subspace" can use a bad
subspace of dimension $o(1/\mu)$ for the whole class $\mathcal Z_1$. (The comparison with the Rademacher setting in the claim is
interpretive and was not checked.)

---

## 6. Z6 (implications) — VALID

Facts used: $D_R$ is nonincreasing, $D_R\ge1$, and $D_R(m)<\infty$ for $m>0$ by [T3.6] ($R(\Lambda)\in\{0,\dots,R\}$ for $\Lambda\in\mathcal Z_R$, so
$B(\varepsilon,R(\Lambda))$ takes finitely many values; $\#\Lambda\le1$ gives $C=1/\mu(E)$). $\mu_*:=\frac{4R}{4R+1}$; $\log D_R\le\log(2/\mu_*)$ on
$[\mu_*,1]$ by Lemma 1.1. The hypotheses are read "for every $R$, with constants that may depend on $R$" (this is what $\beta^*$
needs).

**(a)** Assume: for each $R$ there are $A\ge1$, $c>0$, $\mu_0\in(0,1)$ with $D_R(\mu)\le\exp\{A\frac R\mu\log\frac{AR}\mu\}D_R((1+c)\mu)$ for
$0<\mu\le\mu_0$. Let $\mu_k=(1+c)^k\mu$ and $K=\min\{k:\mu_k>\mu_0\}$. For $k<K$ the hypothesis applies at $\mu_k$; summing,
$$\log D_R(\mu)\le\sum_{k<K}A\frac R{\mu_k}\log\frac{AR}{\mu_k}+\log D_R(\mu_K)\le\frac{A(1+c)}c\,\frac R\mu\log\frac{AR}\mu+\log D_R(\mu_0)$$
($\log\frac{AR}{\mu_k}\le\log\frac{AR}\mu$, geometric sum, $D_R(\mu_K)\le D_R(\mu_0)<\infty$). For $\mu\ge\mu_0$, $\log D_R(\mu)\le\log D_R(\mu_0)$. So for
every $\beta>1$ there is $B$ with $C(E,\Lambda)\le D_R(\mu(E))\le\exp(B\mu(E)^{-\beta})$: $\beta^*\le1$, and with Z4, $\beta^*=1$. $\square$

**(b)** Hypothesis: $\alpha\ge0$, and for each $R$ there are $A\ge e$, $c\in(0,1]$ such that for all $\Lambda\in\mathcal Z_R$ and $E$ with
$0<\mu=\mu(E)<\mu_*$ there is $E_1\supset E$ with $\mu(E_1\setminus E)\ge d(\mu):=c\mu(\mu/R)^\alpha$ and
$\int_{E_1}|f|^2\le\exp\{A\frac R\mu\log\frac{AR}\mu\}\int_E|f|^2$ for $f\in L^2_\Lambda$ (enlarging $A$ only weakens the hypothesis, so $A\ge e$ is
harmless; the hypothesis forces $\mu+d(\mu)\le\mu(E_1)\le1$). Put $\psi=\log D_R$ and $w(m)=A\frac Rm\log\frac{AR}m$; $w$ is decreasing on
$(0,1]$ and $m\mapsto m+d(m)$ is increasing. If $\mu(E)=m'\in[\mu,\mu_*)$ then $C(E,\Lambda)\le e^{w(m')}C(E_1,\Lambda)\le e^{w(\mu)}D_R(\mu+d(\mu))$; if
$m'\ge\mu_*$ then $C(E,\Lambda)\le2/\mu_*$. Hence, for $\mu<\mu_*$, $\psi(\mu)\le w(\mu)+\max\{\psi(\mu+d(\mu)),\log\frac2{\mu_*}\}$ (the
difference inequality of N93, l. 4180–4211, re-proved here). Iterate $\mu_0=\mu$, $\mu_{k+1}=\mu_k+d(\mu_k)$ until $\mu_K\ge\mu_*$
($d\ge d(\mu)>0$ on $[\mu,1]$, so $K<\infty$, and $\mu_K\le1$): $\psi(\mu)\le\sum_{k<K}w(\mu_k)+\log\frac2{\mu_*}$ (using $\psi\le\log\frac2{\mu_*}$ on
$[\mu_*,1]$). Let $F(x)=x^{-2-\alpha}\log\frac{AR}x$, decreasing on $(0,1]$ (its derivative is $-x^{-3-\alpha}[(2+\alpha)\log\frac{AR}x+1]<0$). Then
$w(\mu_k)=\frac{AR^{1+\alpha}}c\,d(\mu_k)F(\mu_k)$. Since $d(m)\le cm$ for $m\le1\le R$, $\mu_{k+1}\le2\mu_k$; and since
$\log\frac{AR}{\mu_{k+1}}\ge\log A\ge1$, $\log\frac{AR}{\mu_k}\le\log\frac{AR}{\mu_{k+1}}+\log2\le2\log\frac{AR}{\mu_{k+1}}$. So $F(\mu_k)\le P\,F(\mu_{k+1})$ with
$P=2^{3+\alpha}$, and $d(\mu_k)F(\mu_k)\le P\,d(\mu_k)F(\mu_{k+1})\le P\int_{\mu_k}^{\mu_{k+1}}F$ ($F$ decreasing). Summing,
$$\psi(\mu)\le\frac{PAR^{1+\alpha}}c\int_\mu^1F(x)dx+\log\frac2{\mu_*}\le\frac{PAR^{1+\alpha}}{c(1+\alpha)}\mu^{-1-\alpha}\log\frac{AR}\mu+\log\frac2{\mu_*}.$$
Hence for every $\beta>1+\alpha$ some $B=B(R,\beta)$ gives $C(E,\Lambda)\le\exp(B\mu(E)^{-\beta})$: $\beta^*\le1+\alpha$. $\square$
(Sanity check: N93's step has $\alpha=1$, $c=1/32$ and gives $\beta^*\le2$.)

---

## 7. Numerics (evidence only)

`code_blind/check_blind.py` is single-threaded and runs in about 1 s. It uses mpmath with 80–120 digits for the ill-conditioned Gram matrices
$\langle T_Je_b,e_a\rangle=\sin(\pi(a-b)\mu)/(\pi(a-b))$. Its output is in `code_blind/output.txt`.

- **Z4** ($|J_p|=2/(3\pi e^2p)$). For $p=3,5,7,11,13$: $\log C(J_p,S_p)=15.40,\ 27.89,\ 40.71,\ 65.85,\ 78.13$, against the claimed lower bound
  $\log(\frac{3\pi}2e^{2p})=7.55,\ 11.55,\ 15.55,\ 23.55,\ 27.55$. The moment-vanishing test vector of §4 alone gives
  $\log(1/\text{Rayleigh quotient})=14.60,\ 24.95,\ 35.39,\ 55.50,\ 65.19$, which is above the bound in every case.
- **Z5** ($\mu=1/(12\pi ep)$). For $p=3,5,7,11,13,17,19,23,29,31$ the number of eigenvalues $\le\mu/4$ is $2,4,6,10,12,15,17,21,27,29$ (that is,
  $p-1$ or $p-2$), against the claimed $\lceil p/2\rceil$.
- **Z3** (exact grid model). Parameters: $n=8$, $\rho=1/9$, $Q=1152$, $L=2$, $M=8$, $d_1=1/64$, grid unit $u=d_L/18$, $\mu=0.098765$ (matching
  the formula). The ratio $\mu(E_t)/\mu$ is $0.4995$ at $t=u$, exactly $0$ at $t=2u=t^*$ (Proposition 3.2), $0.37$ at $3u$, $0.12$ at $5u$ and $0.87$ at $9u$.
  For lattice shifts $t=jd_2$ it is $0.99, 0.93, 0.86, 0.84, 0.68$ at $j=1, 8, 16, 18, 36$; §3.3(ii) guarantees $\ge\frac12$ for $j\le56$, and the
  value at $j=72$ is $0.38$. In the regime of Proposition 3.1 ($\rho=1/192$, $nL\rho=0.083\le1/(4e)$, $\mu=0.495$), the minimum of the ratio over
  13 shifts in $(0,\mu/(4n))$ is $0.70\ge\frac12$.
