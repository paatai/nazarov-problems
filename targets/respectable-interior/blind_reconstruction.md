# Blind reconstruction (level 1) — target respectable-interior

Role: blind reconstructor, **level 1** (only the original hypotheses and the claimed conclusions R1–R3 were given; no lemma
statements). Read: `targets/ROLES.md`, `NOTE.md` §§1–3 only (lines 1–62), and the BNP source
`data/src/P045/newestlpap.tex` (§§1–5). Not read: `constructor_A.md`, `code_A/`, `NOTE.md` §§4–6, any audit file.
Status of this file: FINAL (proofs complete in §§0–3; §5 numerics are evidence only).

## Verdicts (summary)

| claim | verdict (level 1) | key idea |
|---|---|---|
| R1 | **VALID** | conformal change of variables; $V_r$, $S_r$ (exponent $1/q$), $T_r$ (exponent $1/2$) intertwine: $H_{V_r\Phi}S_r=T_rH_\Phi$, $T_r$ unitary commuting with $\mathbb P_-$ |
| R2 | **VALID** | conjugate by $V_{-r}$: $\Psi_r=V_{-r}\Phi'+\varepsilon W$ with $\Phi'$ p.b.a. concentrating at $-1$; $\liminf\operatorname{dist}\ge(d_\Phi^p+\varepsilon^pd_W^p)^{1/p}$ (dual test functions), $\limsup\|H\|\le(d_\Phi^p+\varepsilon^p\|H_W\|^p)^{1/p}$ (compactness of $H_W$ + weak limits + 3-term Hölder) |
| R3 | **VALID** | p.b.a. + weird $\Rightarrow$ every dual extremal function has rank $\ge2$ a.e. $\Rightarrow s_1(\Phi(\zeta))=s_2(\Phi(\zeta))$ a.e. $\Rightarrow\|\Phi(\zeta)-\Phi_0(\zeta)\|\ge\frac12$ a.e. |

Numerical evidence (§5, evidence only): R1 identities hold to $10^{-14}$; the R3 pointwise bound $\frac12$ is attained and never beaten. BNP's
weird functions have $1-\|H_U\|\le0.024$. For R2, the $2\times2$ family $\Phi_0+V_rU$ is still respectable at $r=0.99$. In the $3\times3$
block family of Remark 2.6 (exact finite-$r$ Hankel ceiling), the transition to weird is seen between $r=0.98$ and $0.985$
($p=2.5$ and $p=4$), and is certified, up to the numerical $\|H_U\|$, for $1-r<7.3\cdot10^{-5}$.

---

## 0. Conventions and the BNP facts used (hypotheses checked in the TeX)

$2\le p<\infty$, $\frac1p+\frac1q=\frac12$ ($q=\infty$ iff $p=2$), $p'=\frac p{p-1}\in(1,2]$. $\mathbb T$ unit circle, $m$ normalized
Lebesgue measure. Pointwise norms: operator norm $\|\cdot\|$ on $\mathbb M_{m,n}$, Euclidean $|\cdot|$ on vectors, trace norm
$\|\cdot\|_{\mathbf S_1}$ on $\mathbb M_{n,m}$. For measurable $E\subset\mathbb T$, $\|F\|_{L^s(E)}:=\|\,\mathbf 1_E\,|F|\,\|_{L^s}$ with
the relevant pointwise norm. Pairing $\langle\Phi,G\rangle=\int_{\mathbb T}\operatorname{tr}(\Phi G)\,dm$. For $f\in\mathbb C^n$,
$g\in\mathbb C^m$ (columns): $\operatorname{tr}(\Phi fg^{t})=g^{t}\Phi f$, $|g^t\Phi f|\le\|\Phi\|\,|f|\,|g|$.
$I_\delta:=\{\zeta\in\mathbb T:|\zeta+1|<\delta\}$. $d_\Phi:=\operatorname{dist}_{L^p}(\Phi,H^p(\mathbb M_{m,n}))$.

**(F1) Duality** (BNP §4, display (4.1)/(de); Hahn–Banach). For $1<p<\infty$, $(L^p(\mathbb M_{m,n}))^*=L^{p'}(\mathbf S_1^{n,m})$
isometrically via $\langle\cdot,\cdot\rangle$ (pointwise duality of operator norm and trace norm), and the annihilator of
$H^p(\mathbb M_{m,n})$ is $H^{p'}_0(\mathbb M_{n,m})$ (entrywise: $\int z^kG_{ji}\,dm=0$ for all $k\ge0$). Hence
$d_\Phi=\max\{|\langle\Phi,G\rangle|:G\in H^{p'}_0(\mathbb M_{n,m}),\ \|G\|_{L^{p'}(\mathbf S_1)}\le1\}$; the max is attained (Hahn–Banach
gives a norm-one annihilating functional with value $d_\Phi$). A maximizer with $\langle\Phi,G\rangle=d_\Phi$ is a *dual extremal function*.

**(F2) Hankel form.** For $f\in H^q(\mathbb C^n)$, $g\in H^2_0(\mathbb C^m)$: $\langle\Phi,fg^t\rangle=\int g^t\Phi f\,dm=(\Phi f,\bar g)_{L^2}
=(H_\Phi f,\bar g)_{L^2}$, because $\bar g\in H^2_-$ and $(\mathbb P_+(\Phi f),\bar g)=0$. As $g$ runs over the unit ball of $H^2_0(\mathbb C^m)$,
$\bar g$ runs over the unit ball of $H^2_-(\mathbb C^m)$, so
$\|H_\Phi\|=\sup\{|\langle\Phi,fg^t\rangle|:\ f\in H^q(\mathbb C^n),\ g\in H^2_0(\mathbb C^m),\ \|f\|_q\le1,\ \|g\|_2\le1\}$.

**(F3) Hölder** (BNP Lemma 4.3, proof). For measurable $E$: $\big|\int_E g^t\Phi f\,dm\big|\le\|\Phi\|_{L^p(E)}\|f\|_{L^q(E)}\|g\|_{L^2(E)}$
($\frac1p+\frac1q+\frac12=1$; for $q=\infty$ read $\|f\|_{L^\infty(E)}$). In particular $\|H_\Phi\|\le\|\Phi\|_p$.

**(F4) Invariance under $H^p$.** If $Q\in H^p(\mathbb M_{m,n})$, $f\in H^q(\mathbb C^n)$, then $Qf\in H^2(\mathbb C^m)$ (approximate $Q$ in $L^p$ by
analytic polynomials $Q_j$; $Q_jf\in H^2$ and $Q_jf\to Qf$ in $L^2$ by Hölder; $H^2$ is closed), so $H_{\Phi-Q}=H_\Phi$; trivially
$d_{\Phi-Q}=d_\Phi$. Hence $\Phi$ is weird iff $\Phi-Q$ is weird. Also weird $\iff$ $\|H_\Phi\|<d_\Phi$ (then automatically
$d_\Phi>0$, i.e. $\Phi\notin H^p$, since $H^p$ is closed).

**(F5) Compactness of $H_W$, in the form used** (BNP Lemma 4.1; re-proved here to cover $q=\infty$ with weak-* convergence).
Let $W\in L^p(\mathbb M_{m,n})$, $\sup_k\|f_k\|_q<\infty$, $f_k\in H^q(\mathbb C^n)$, and $f_k\to f$ weakly in $L^q$ ($q<\infty$) or weak-* in
$L^\infty=(L^1)^*$ ($q=\infty$). Then $f\in H^q$ and $H_Wf_k\to H_Wf$ in $L^2$.
*Proof.* $H^q$ is weakly (weak-*) closed (it is the joint kernel of the functionals $f\mapsto\hat f(j)$, $j<0$). If $W_N$ is a matrix
trigonometric polynomial of degree $\le N$, then for $f\in H^q$, $\mathbb P_-(W_Nf)=\sum_{l=-N}^{-1}z^l\sum_{i=0}^{N-1}\widehat{W_N}(l-i)\hat f(i)$
depends only on $\hat f(0),\dots,\hat f(N-1)$, which converge along $f_k$; so $H_{W_N}f_k\to H_{W_N}f$ in $L^2$. Trigonometric polynomials are
dense in $L^p(\mathbb M_{m,n})$ ($p<\infty$, Fejér means entrywise), and by (F3)
$\|H_Wf_k-H_Wf\|_2\le\|W-W_N\|_p(\|f_k\|_q+\|f\|_q)+\|H_{W_N}(f_k-f)\|_2$. $\square$

**(F6) BNP Theorem 4.4, implication (iii)$\Rightarrow$(i)** (hypothesis: $\Phi\in L^p\setminus H^p$). If some dual extremal function of $\Phi$ has
rank 1 on a set of positive measure, then $\|H_\Phi\|=d_\Phi$. (Checked: (iii)$\Rightarrow$(iv) because the $2\times2$ minors are in
$H^{p'/2}$ and vanish on a set of positive measure, hence identically; (iv)$\Rightarrow$(i) via BNP Thm 3.6 (`ats`, built on Lemma 3.5
`r1e`: Beurling–Lax + outer functions + Smirnov's theorem; re-checked, including $p'=2$, $q=\infty$, where $|f|\equiv1$): a rank-one
$\Psi\in H^{p'}_0(\mathbb M_{n,m})$ factors $\Psi=fg^t$, $f\in H^q(\mathbb C^n)$, $g\in H^2(\mathbb C^m)$, $\|\Psi\|_{L^{p'}}=\|f\|_q\|g\|_2$; $\Psi(0)=0$ lets one move a factor $z$
so that $g\in H^2_0$; then (F2) gives $\|H_\Phi\|\ge|\langle\Phi,\Psi\rangle|=d_\Phi$.) Contrapositive used below: **if $\Phi$ is weird, every
dual extremal function has rank $\ne1$ a.e.**

**(F7) Existence of weird functions** (BNP Lemma 5.1, Lemma 5.2 (`U`), Lemma 5.3 (`Sp`), Theorem 5.4 (`Wpb`)). The $2\times2$
unitary-valued $U=\bar zQ^{-1}A$ is p.b.a. ($\|U\|_p=d_U=1$) and weird for every $p\in[2,\infty)$; the construction does not depend on $p$.
Checked: Lemma 5.2's proof works for every $p\ge1$ (dual extremal function $AU^*=zQ$, rank 2); Theorem 5.4's proof needs only a
maximizing vector $f$ of $H_U$ and $\|f\|_2\le\|f\|_q$; for $p=2$ ($q=\infty$) a maximizing vector exists by weak-* compactness of the unit
ball of $H^\infty(\mathbb C^2)$ and (F5). **Embedding** for $m,n\ge2$: $W:=\begin{pmatrix}U&0\\0&0\end{pmatrix}\in L^p(\mathbb M_{m,n})$. For
$Q\in H^p(\mathbb M_{m,n})$ with top-left $2\times2$ block $Q_{11}$, $\|(W-Q)(\zeta)\|\ge\|(U-Q_{11})(\zeta)\|$ (norm of a submatrix), so
$d_W\ge d_U=1=\|W\|_p\ge d_W$; and $H_Wf=(H_U(f_1,f_2)^t,0)$ with $|(f_1,f_2)(\zeta)|\le|f(\zeta)|$, so $\|H_W\|\le\|H_U\|<1=d_W$. **So weird functions exist in
$L^p(\mathbb M_{m,n})$ for all $2\le p<\infty$, $m,n\ge2$.**

---

## 1. R1 — proof

For $\rho\in(-1,1)$ put $\varphi_\rho(z)=\frac{z-\rho}{1-\rho z}$, so $\varphi_\rho'(z)=\frac{1-\rho^2}{(1-\rho z)^2}$ and
$\varphi_\rho^{-1}=\varphi_{-\rho}$.

**(a) The branch.** For $|z|<1/|\rho|$, $\operatorname{Re}(1-\rho z)>0$, so $\operatorname{Arg}(1-\rho z)\in(-\frac\pi2,\frac\pi2)$ and
$\operatorname{Arg}(1-\rho z)^{-2}\in(-\pi,\pi)$: $\varphi'_\rho(z)\notin(-\infty,0]$ and
$\operatorname{Log}\varphi_\rho'(z)=\log(1-\rho^2)-2\operatorname{Log}(1-\rho z)$. Hence for every real $s\in(0,\infty]$ the principal power
$k^{(s)}_\rho(z):=\varphi_\rho'(z)^{1/s}=(1-\rho^2)^{1/s}(1-\rho z)^{-2/s}$ ($k^{(\infty)}_\rho\equiv1$) is analytic and zero-free on
$|z|<1/|\rho|$, a neighbourhood of $\overline{\mathbb D}$, and $k^{(s)}_\rho k^{(t)}_\rho=k^{(u)}_\rho$ whenever $\frac1s+\frac1t=\frac1u$
(same logarithm). In particular $k^{(p)}k^{(q)}=k^{(2)}$ and $k^{(p)}k^{(p')}=\varphi'_\rho$.

**(b) Change of variables.** For $\zeta=e^{it}\in\mathbb T$, $\varphi_\rho(e^{it})=e^{i\theta(t)}$ with $\theta$ an increasing $C^\infty$
diffeomorphism of $\mathbb R/2\pi\mathbb Z$, and differentiating, $e^{it}\varphi'_\rho(e^{it})=\theta'(t)\varphi_\rho(e^{it})$. Explicitly
$$\frac{\zeta\varphi_\rho'(\zeta)}{\varphi_\rho(\zeta)}=\frac{\zeta(1-\rho^2)}{(1-\rho\zeta)(\zeta-\rho)}=\frac{1-\rho^2}{|1-\rho\zeta|^2}=|\varphi_\rho'(\zeta)|>0
\quad(\zeta\in\mathbb T),\tag{1.1}$$
using $(1-\rho\zeta)(\zeta-\rho)=\zeta|1-\rho\zeta|^2$ on $\mathbb T$. Hence $\int h(\varphi_\rho(\zeta))|\varphi'_\rho(\zeta)|\,dm(\zeta)=\int h\,dm$ for
$h\in L^1$, and $\varphi_\rho$ preserves null sets.

**(c) The operators.** For a (matrix or vector) function $F$ on $\mathbb T$ and $s\in[1,\infty]$ put
$V^{(s)}_\rho F:=(F\circ\varphi_\rho)\,k^{(s)}_\rho$. Then $|V^{(s)}_\rho F|=|F\circ\varphi_\rho|\,|\varphi'_\rho|^{1/s}$ pointwise for any pointwise norm,
so by (b) $V^{(s)}_\rho$ is an isometry of $L^s$ (any matrix size, any pointwise norm). For $s=\infty$ it is composition with a
null-set-preserving homeomorphism, also isometric. By the chain rule $(\varphi_\rho\circ\varphi_{-\rho})'=1$, i.e.
$\varphi_\rho'(\varphi_{-\rho}(z))\,\varphi'_{-\rho}(z)=1$; so $V^{(s)}_{-\rho}V^{(s)}_\rho F=F\cdot\exp\big(\frac1s[\operatorname{Log}\varphi_\rho'(\varphi_{-\rho})+\operatorname{Log}\varphi'_{-\rho}]\big)$,
and the bracket is a logarithm of $1$ (so lies in $2\pi i\mathbb Z$) with imaginary part in $(-2\pi,2\pi)$ by (a), hence is $0$. Thus
$V^{(s)}_{-\rho}V^{(s)}_\rho=I$, and by symmetry $V^{(s)}_\rho V^{(s)}_{-\rho}=I$. So **$V^{(s)}_\rho$ is a surjective isometry with inverse $V^{(s)}_{-\rho}$.** $V_r$ of the claim is
$V^{(p)}_r$; put $S_r:=V^{(q)}_r$, $T_r:=V^{(2)}_r$.

**(d) Hardy spaces.** For $1\le s<\infty$, $H^s$ is the $L^s$-closure of analytic polynomials. If $P$ is an analytic polynomial,
$V^{(s)}_\rho P=P(\varphi_\rho)k^{(s)}_\rho$ is analytic on $|z|<1/|\rho|$, so its Taylor series converges uniformly on $\mathbb T$ and it lies in
$H^s$. By continuity $V^{(s)}_\rho(H^s)\subset H^s$, and with $\rho\to-\rho$, $V^{(s)}_\rho(H^s)=H^s$. For $s=\infty$: if $f\in H^\infty\subset H^2$,
then $f\circ\varphi_\rho=T_\rho f\cdot(k^{(2)}_\rho)^{-1}$ with $(k^{(2)}_\rho)^{-1}=(1-\rho^2)^{-1/2}(1-\rho z)$ a polynomial, so
$f\circ\varphi_\rho\in H^2\cap L^\infty=H^\infty$; again onto by symmetry.

**(e) Distance.** $V_r$ is a surjective isometry of $L^p(\mathbb M_{m,n})$ with $V_r(H^p)=H^p$, so
$\operatorname{dist}(V_r\Phi,H^p)=\inf_{F\in H^p}\|V_r\Phi-V_rF\|_p=d_\Phi$, and $V_r\Phi\notin H^p\iff\Phi\notin H^p$.

**(f) Hankel norm.** $T_r$ is unitary on $L^2(\mathbb C^m)$ with $T_r(H^2)=H^2$, hence $T_r(H^2_-)=T_r((H^2)^\perp)=(H^2)^\perp=H^2_-$ and
$T_r\mathbb P_-=\mathbb P_-T_r$. By (a), $(V_r\Phi)(S_rf)=(\Phi f)\circ\varphi_r\cdot k^{(p)}_rk^{(q)}_r=T_r(\Phi f)$. Hence
$$H_{V_r\Phi}S_rf=\mathbb P_-T_r(\Phi f)=T_rH_\Phi f,\qquad f\in H^q(\mathbb C^n).$$
Since $S_r$ maps $H^q(\mathbb C^n)$ isometrically onto itself and $T_r$ is isometric, $\|H_{V_r\Phi}\|=\|H_\Phi\|$.

Consequently $\|H_{V_r\Phi}\|<\operatorname{dist}(V_r\Phi,H^p)\iff\|H_\Phi\|<d_\Phi$: **$V_r$ (and $V_r^{-1}=V_{-r}$) maps weird functions onto weird
functions and respectable onto respectable. R1 VALID.** $\blacksquare$

**(g) Dual transform (used in R2).** For $G\in L^{p'}(\mathbf S_1^{n,m})$ put
$V^\#_\rho G:=\dfrac{z}{\varphi_\rho}\,(G\circ\varphi_\rho)\,k^{(p')}_\rho$. Since $|z/\varphi_\rho|=1$ on $\mathbb T$, $V^\#_\rho$ is an isometry of
$L^{p'}(\mathbf S_1)$; for $G=zG_1\in H^{p'}_0$, $V^\#_\rho G=z\,V^{(p')}_\rho G_1\in zH^{p'}=H^{p'}_0$ by (d). By (a), (1.1), (b):
$$\langle V_\rho\Phi,V^\#_\rho G\rangle=\int\operatorname{tr}(\Phi G)(\varphi_\rho(\zeta))\,\frac{\zeta\varphi'_\rho(\zeta)}{\varphi_\rho(\zeta)}\,dm(\zeta)
=\int\operatorname{tr}(\Phi G)(\varphi_\rho)\,|\varphi_\rho'|\,dm=\langle\Phi,G\rangle.\tag{1.2}$$

---

## 2. R2 — proof

### 2.1 Concentration lemmas
For $r\in(0,1)$ and $\zeta\in\mathbb T\setminus I_\delta$ ($|\zeta+1|\ge\delta$): $\varphi_{-r}(\zeta)-1=\frac{(1-r)(\zeta-1)}{1+r\zeta}$ and
$|1+r\zeta|\ge r|1+\zeta|-(1-r)\ge\delta/2$ once $r\ge r_\delta:=\frac{1+\delta/2}{1+\delta}$; so
$\varphi_{-r}(\mathbb T\setminus I_\delta)\subset\{\eta\in\mathbb T:|\eta-1|\le4(1-r)/\delta\}=:J_{r,\delta}$, and $m(J_{r,\delta})\to0$ as $r\to1$.

**Lemma 2.1 (mass escapes to $-1$).** Let $1\le s<\infty$, $F\in L^s$ (any size, any pointwise norm) and $\delta>0$. Then
$\|V^{(s)}_{-r}F\|_{L^s(\mathbb T\setminus I_\delta)}\to0$ and $\|V^\#_{-r}F\|_{L^{s}(\mathbb T\setminus I_\delta)}\to0$ (for $s=p'$) as $r\to1$.
*Proof.* By (b), $\|V^{(s)}_{-r}F\|^s_{L^s(\mathbb T\setminus I_\delta)}=\int_{\varphi_{-r}(\mathbb T\setminus I_\delta)}|F|^s\,dm\le\int_{J_{r,\delta}}|F|^sdm\to0$ by
absolute continuity of the integral. $V^\#$ has the same pointwise modulus as $V^{(p')}$. $\square$

**Lemma 2.2 (cross terms).** Let $X_k\in L^s$ with $\sup_k\|X_k\|_s\le C$ and $\|X_k\|_{L^s(\mathbb T\setminus I_\delta)}\to0$ for every $\delta>0$;
let $Y\in L^{s'}$, $1<s<\infty$ (pairing by trace, pointwise norms dual to each other). Then $\langle X_k,Y\rangle\to0$.
*Proof.* $|\langle X_k,Y\rangle|\le C\|Y\|_{L^{s'}(I_\delta)}+\|X_k\|_{L^s(\mathbb T\setminus I_\delta)}\|Y\|_{s'}$; let $k\to\infty$, then $\delta\to0$
($s'<\infty$, so $\|Y\|_{L^{s'}(I_\delta)}\to0$). $\square$

**Lemma 2.3 (norm splitting).** Same $X_k$ with $\sup_k\|X_k\|_s\le a$, and $Y\in L^s$, $1\le s<\infty$. Then
$\limsup_k\|X_k+Y\|_s^s\le a^s+\|Y\|_s^s$.
*Proof.* $\|X_k+Y\|^s_s=\|X_k+Y\|^s_{L^s(I_\delta)}+\|X_k+Y\|^s_{L^s(\mathbb T\setminus I_\delta)}\le(a+\|Y\|_{L^s(I_\delta)})^s+(\|Y\|_s+\|X_k\|_{L^s(\mathbb T\setminus I_\delta)})^s$
(Minkowski on each piece); $k\to\infty$, then $\delta\to0$. $\square$

### 2.2 Reduction
Let $W$ be weird, $\Phi\in L^p(\mathbb M_{m,n})$, $\varepsilon>0$; thus $d_W>h_W:=\|H_W\|$. Let $Q_\Phi$ be a best approximant of $\Phi$ (exists:
$L^p(\mathbb M_{m,n})$ is reflexive and $H^p$ is a closed subspace) and $\Phi':=\Phi-Q_\Phi$, so $\|\Phi'\|_p=d_{\Phi'}=d_\Phi$ ($\Phi'$ is p.b.a. or
$0$). By (F4), $\Phi+\varepsilon V_rW$ is weird iff $\Phi'+\varepsilon V_rW$ is; by R1 applied with $V_{-r}=V_r^{-1}$, iff
$$\Psi_r:=V_{-r}(\Phi'+\varepsilon V_rW)=\Phi_r+\varepsilon W,\qquad\Phi_r:=V_{-r}\Phi',\quad\|\Phi_r\|_p=d_\Phi,$$
is weird. By Lemma 2.1, $\Phi_r$ concentrates at $-1$: $\|\Phi_r\|_{L^p(\mathbb T\setminus I_\delta)}\to0$ for every $\delta>0$.
It suffices to show: for every sequence $r_k\uparrow1$,
$$\liminf_k d_{\Psi_{r_k}}\ \ge\ (d_\Phi^p+\varepsilon^pd_W^p)^{1/p}\quad(\text{Prop. 2.4}),\qquad
\limsup_k\|H_{\Psi_{r_k}}\|\ \le\ (d_\Phi^p+\varepsilon^ph_W^p)^{1/p}\quad(\text{Prop. 2.5}).$$
Indeed, since $\varepsilon>0$ and $d_W>h_W\ge0$, the right sides satisfy a strict inequality, so $\|H_{\Psi_{r_k}}\|<d_{\Psi_{r_k}}$ for large
$k$; if the conclusion "weird for all $r\in(r_0,1)$" failed for every $r_0$, there would be $r_k\uparrow1$ with $\Psi_{r_k}$ respectable, a
contradiction. Write $\Psi_k,\Phi_k$ for $\Psi_{r_k},\Phi_{r_k}$.

### 2.3 Lower bound for the distance
**Proposition 2.4.** $\liminf_kd_{\Psi_k}\ge(d_\Phi^p+\varepsilon^pd_W^p)^{1/p}$.
*Proof.* Let $G_W$ be a dual extremal function of $W$ ((F1); $W\notin H^p$): $G_W\in H^{p'}_0$, $\|G_W\|_{p'}=1$, $\langle W,G_W\rangle=d_W$. If
$d_\Phi>0$ let $G_\Phi$ be a dual extremal function of $\Phi'$ ($\langle\Phi',G_\Phi\rangle=d_\Phi$), else $G_\Phi:=0$. For $a,b\ge0$ put
$G_k:=a\,V^\#_{-r_k}G_\Phi+b\,G_W\in H^{p'}_0(\mathbb M_{n,m})$ ((g)). By (1.2), $\langle\Phi_k,V^\#_{-r_k}G_\Phi\rangle=\langle\Phi',G_\Phi\rangle=d_\Phi$.
By Lemma 2.1 both $\Phi_k$ and $V^\#_{-r_k}G_\Phi$ concentrate at $-1$ and are bounded, so by Lemma 2.2
$\langle W,V^\#_{-r_k}G_\Phi\rangle\to0$ and $\langle\Phi_k,G_W\rangle\to0$. Thus $\langle\Psi_k,G_k\rangle\to ad_\Phi+b\varepsilon d_W$. By Lemma 2.3 (with
$s=p'$, $X_k=aV^\#_{-r_k}G_\Phi$, $\|X_k\|_{p'}\le a$, $Y=bG_W$), $\limsup\|G_k\|_{p'}^{p'}\le a^{p'}+b^{p'}$. By (F1),
$d_{\Psi_k}\ge|\langle\Psi_k,G_k\rangle|/\|G_k\|_{p'}$, so $\liminf d_{\Psi_k}\ge(ad_\Phi+b\varepsilon d_W)/(a^{p'}+b^{p'})^{1/p'}$. Choose
$a=d_\Phi^{p-1}$, $b=(\varepsilon d_W)^{p-1}$: the ratio is $S/S^{1/p'}=S^{1/p}$, $S=d_\Phi^p+\varepsilon^pd_W^p$. $\square$

(Also $d_{\Psi_k}\le\|\Phi_k+\varepsilon(W-Q_W)\|_p$, and Lemma 2.3 gives $\limsup d_{\Psi_k}\le S^{1/p}$; so $d_{\Psi_k}\to S^{1/p}$. Not needed.)

### 2.4 Upper bound for the Hankel norm
**Proposition 2.5.** $\limsup_k\|H_{\Psi_k}\|\le(d_\Phi^p+\varepsilon^ph_W^p)^{1/p}$.
*Proof.* It suffices to prove the bound along a subsequence of an arbitrary subsequence. By (F2) choose $f_k\in H^q(\mathbb C^n)$,
$g_k\in H^2_0(\mathbb C^m)$ with $\|f_k\|_q\le1$, $\|g_k\|_2\le1$ and $|\langle\Psi_k,f_kg_k^t\rangle|\ge\|H_{\Psi_k}\|-\frac1k$. Pass to a subsequence with
$f_k\to f$ weakly in $L^q$ (weak-* if $q=\infty$; Banach–Alaoglu, separable predual) and $g_k\to g$ weakly in $L^2$; then $f\in H^q$, $g\in H^2_0$,
and for every measurable $E$: $\|f\|_{L^q(E)}\le\liminf\|f_k\|_{L^q(E)}$, $\|g\|_{L^2(E)}\le\liminf\|g_k\|_{L^2(E)}$ (multiplication by
$\mathbf 1_E$ is weakly (weak-*) continuous, norms are weakly (weak-*) l.s.c.).

*$W$-term.* By (F2), $\langle W,f_kg_k^t\rangle=(H_Wf_k,\bar g_k)$; by (F5) $H_Wf_k\to H_Wf$ in norm, and $\bar g_k\to\bar g$ weakly, so
$\langle W,f_kg_k^t\rangle\to(H_Wf,\bar g)$, and $|(H_Wf,\bar g)|\le h_W\|f\|_q\|g\|_2$.

*$\Phi_k$-term.* Fix $\delta>0$. By (F3) on $I_\delta$ and on $\mathbb T\setminus I_\delta$ and $\|\Phi_k\|_{L^p(I_\delta)}\le\|\Phi_k\|_p=d_\Phi$:
$|\langle\Phi_k,f_kg_k^t\rangle|\le d_\Phi\,\alpha_k\beta_k+\|\Phi_k\|_{L^p(\mathbb T\setminus I_\delta)}$, where
$\alpha_k:=\|f_k\|_{L^q(I_\delta)}$, $\beta_k:=\|g_k\|_{L^2(I_\delta)}$; the last term $\to0$.

*Combination* ($q<\infty$). By the discrete Hölder inequality $x_1y_1z_1+x_2y_2z_2\le\|x\|_{\ell^p}\|y\|_{\ell^q}\|z\|_{\ell^2}$,
$$d_\Phi\alpha_k\beta_k+\varepsilon h_W\|f\|_q\|g\|_2\le(d_\Phi^p+\varepsilon^ph_W^p)^{1/p}\,(\alpha_k^q+\|f\|_q^q)^{1/q}\,(\beta_k^2+\|g\|_2^2)^{1/2}.$$
Now $\|f\|_q^q=\|f\|^q_{L^q(\mathbb T\setminus I_\delta)}+\eta_f(\delta)^q$ with $\eta_f(\delta):=\|f\|_{L^q(I_\delta)}$, and
$\|f\|_{L^q(\mathbb T\setminus I_\delta)}^q\le\liminf_k\|f_k\|^q_{L^q(\mathbb T\setminus I_\delta)}$, $\alpha_k^q+\|f_k\|^q_{L^q(\mathbb T\setminus I_\delta)}=\|f_k\|_q^q\le1$, so
$\limsup_k(\alpha_k^q+\|f\|_q^q)\le1+\eta_f(\delta)^q$ (use $\limsup x_k+\liminf y_k\le\limsup(x_k+y_k)$). Likewise
$\limsup_k(\beta_k^2+\|g\|_2^2)\le1+\eta_g(\delta)^2$, $\eta_g(\delta):=\|g\|_{L^2(I_\delta)}$. Hence
$$\limsup_k\|H_{\Psi_k}\|\le\limsup_k|\langle\Psi_k,f_kg_k^t\rangle|\le(d_\Phi^p+\varepsilon^ph_W^p)^{1/p}(1+\eta_f(\delta)^q)^{1/q}(1+\eta_g(\delta)^2)^{1/2}.$$
$f,g$ do not depend on $\delta$, so $\eta_f(\delta),\eta_g(\delta)\to0$ as $\delta\to0$ (absolute continuity). ($q=\infty$, $p=2$:
$\alpha_k\le1$ and $\|f\|_\infty\le1$, so $d_\Phi\alpha_k\beta_k+\varepsilon h_W\|f\|_\infty\|g\|_2\le d_\Phi\beta_k+\varepsilon h_W\|g\|_2\le(d_\Phi^2+\varepsilon^2h_W^2)^{1/2}(\beta_k^2+\|g\|_2^2)^{1/2}$,
and conclude in the same way.) $\square$

### 2.5 Conclusion and consequences
Props. 2.4–2.5 and §2.2 prove the main assertion of R2. **Consequences.** By (F7) a weird $W\in L^p(\mathbb M_{m,n})$ exists for all
$2\le p<\infty$, $m,n\ge2$. Given $\Phi$ and $\rho>0$ take $\varepsilon=\rho/(2\|W\|_p)$: $\Phi+\varepsilon V_rW$ is weird for $r$ near 1 and
$\|\varepsilon V_rW\|_p=\varepsilon\|W\|_p<\rho$ (R1). So weird functions are dense; the respectable set (closed in $L^p\setminus H^p$ by
BNP Thm 4.4, indeed $\{\Phi:\|H_\Phi\|=d_\Phi\}$ is closed since both sides are 1-Lipschitz) has empty interior, i.e. it is **nowhere dense** in
$L^p(\mathbb M_{m,n})$; in particular $\Phi_0=\operatorname{diag}(\bar z,0)$ is not an interior point. Quantitatively (with $W$ the embedded BNP
$U$, $d_W=\|W\|_p=1$): $\Phi_0+\varepsilon V_rW$ is weird for $r$ near 1, with
$\lim_r d=(1+\varepsilon^p)^{1/p}$ and $\limsup_r\|H\|\le(1+\varepsilon^p\|H_U\|^p)^{1/p}$. **R2 VALID.** $\blacksquare$

**Remark 2.6 (exact finite-$r$ version for block-diagonal symbols; not needed above).** For $\Psi=\operatorname{diag}(\Psi_1,\Psi_2)$,
$\Psi_i\in L^p(\mathbb M_{m_i,n_i})$: $\ \|H_\Psi\|\le(\|H_{\Psi_1}\|^p+\|H_{\Psi_2}\|^p)^{1/p}$. *Proof.* $H_\Psi(f_1,f_2)=(H_{\Psi_1}f_1,H_{\Psi_2}f_2)$, so
$\|H_\Psi f\|_2^2\le h_1^2\|f_1\|_q^2+h_2^2\|f_2\|_q^2$ ($h_i:=\|H_{\Psi_i}\|$). Since $t\mapsto t^{q/2}$ is superadditive on $[0,\infty)$ ($q\ge2$),
$\|f_1\|_q^q+\|f_2\|_q^q\le\int(|f_1|^2+|f_2|^2)^{q/2}=\|f\|_q^q$; Hölder in $\mathbb R^2$ with exponents $\frac q2$ and $(\frac q2)'=\frac p2$ gives
$h_1^2x^2+h_2^2y^2\le(h_1^p+h_2^p)^{2/p}(x^q+y^q)^{2/q}$. ($q=\infty$: $\|f_i\|_\infty\le\|f\|_\infty$, and the bound reads $(h_1^2+h_2^2)^{1/2}$.) $\square$
Application ($m,n\ge3$; pad with zeros): $\Phi:=\operatorname{diag}(0,0,\bar z)$ is $\Phi_0$ up to constant permutation matrices (constant unitary
factors preserve $H^p$, distances and Hankel norms) and $W:=\operatorname{diag}(U,0)$ with $U$ the BNP function ($U$ unitary-valued, $d_U=1$,
$G_U=AU^*$, $\|G_U(\zeta)\|_{\mathbf S_1}=\operatorname{tr}A=1$). By R1, $\Phi+\varepsilon V_rW$ is weird iff $\Psi_r:=\operatorname{diag}(\varepsilon U,\,V_{-r}\bar z)$
is, and the remark gives $\|H_{\Psi_r}\|\le T:=(1+\varepsilon^p\|H_U\|^p)^{1/p}$ for **every** $r$ ($\|H_{V_{-r}\bar z}\|=\|H_{\bar z}\|=1$ by R1). Dually,
$G:=\operatorname{diag}(aG_U,\,bV^\#_{-r}z)\in H^{p'}_0$ has $\langle\Psi_r,G\rangle=a\varepsilon+b$ exactly (by (1.2); no cross terms) and
$\|G(\zeta)\|_{\mathbf S_1}=a+bP_r(\zeta)^{1/p'}$ with $P_r:=|\varphi_{-r}'|$, so
$d_{\Psi_r}\ge\mathrm{LB}(r):=\max_{a,b\ge0}(a\varepsilon+b)/\|a+bP_r^{1/p'}\|_{p'}\to(1+\varepsilon^p)^{1/p}>T$ as $r\to1$ (Lemma 2.3 with
$a=\varepsilon^{p-1},b=1$; $\|H_U\|<d_U=1$ by BNP Thm 5.4). This is a self-contained proof of the conclusion of R2 for this family, with
$r_0$ computable from 1-D integrals (§5.6).

---

## 3. R3 — proof

Let $\Phi$ be p.b.a. and weird; so $d:=d_\Phi=\|\Phi\|_p>0$.

**Step 1 (alignment).** Let $G$ be a dual extremal function (F1): $G\in H^{p'}_0(\mathbb M_{n,m})$, $\|G\|_{L^{p'}(\mathbf S_1)}=1$,
$\langle\Phi,G\rangle=d$. Then
$d=\int\operatorname{tr}(\Phi G)\le\int|\operatorname{tr}(\Phi G)|\le\int\|\Phi\|\,\|G\|_{\mathbf S_1}\le\|\Phi\|_p\|G\|_{p'}=d$, so
$|\operatorname{tr}(\Phi(\zeta)G(\zeta))|=\|\Phi(\zeta)\|\,\|G(\zeta)\|_{\mathbf S_1}$ a.e. (pointwise $|\operatorname{tr}(AB)|\le\|A\|\|B\|_{\mathbf S_1}$).

**Step 2 (rank $\ge2$).** $G\not\equiv0$, so some entry is a nonzero $H^{p'}$ function, nonzero a.e.; hence $G(\zeta)\ne0$ a.e. By (F6)
(contrapositive; $\Phi$ weird) $\operatorname{rank}G(\zeta)\ne1$ a.e. So $\operatorname{rank}G(\zeta)\ge2$ a.e.

**Step 3 (matrix lemma).** If $A\in\mathbb M_{m,n}$, $B\in\mathbb M_{n,m}$, $|\operatorname{tr}(AB)|=\|A\|\|B\|_{\mathbf S_1}$ and
$\operatorname{rank}B\ge2$, then $s_1(A)=s_2(A)$. *Proof.* If $A=0$ trivial. SVD $B=\sum_j\sigma_jx_jy_j^*$ ($x_j\in\mathbb C^n$, $y_j\in\mathbb C^m$
orthonormal, $\sigma_1\ge\sigma_2>0$). $|\operatorname{tr}(AB)|=|\sum_j\sigma_jy_j^*Ax_j|\le\sum_j\sigma_j|Ax_j|\le\|A\|\sum_j\sigma_j$; equality forces
$|Ax_j|=\|A\|$ for all $j$ with $\sigma_j>0$. So $x_1,x_2$ are orthonormal maximizing vectors; the maximizing vectors (with 0) form the top
eigenspace of $A^*A$ (Rayleigh quotient), which therefore has dimension $\ge2$: $s_1(A)=s_2(A)$. $\square$
(This is BNP Lemma 4.6's argument.) Hence $s_1(\Phi(\zeta))=s_2(\Phi(\zeta))$ for a.e. $\zeta$.

**Step 4 (distance to $\Phi_0$).** Fix such $\zeta$, put $e:=\|\Phi(\zeta)-\Phi_0(\zeta)\|$, $s:=s_1(\Phi(\zeta))=s_2(\Phi(\zeta))$. Since
$\|\Phi_0(\zeta)\|=1$: $s=\|\Phi(\zeta)\|\ge1-e$. Since $\Phi_0(\zeta)$ has rank one and $s_2(A)\le\|A-K\|$ for every rank-one $K$ (any
2-dimensional subspace $V$ meets $\ker K$ nontrivially, so $\min_{x\in V,|x|=1}|Ax|\le\|A-K\|$; Courant–Fischer): $s\le e$. So $e\ge\frac12$
for a.e. $\zeta$, whence $\|\Phi-\Phi_0\|_{L^p}\ge\frac12$ (indeed $\operatorname{ess\,inf}_\zeta\|\Phi(\zeta)-\Phi_0(\zeta)\|\ge\frac12$, so the bound
holds in every $L^s$). **R3 VALID.** $\blacksquare$

Remarks. (i) Equivalently: every p.b.a. $\Phi$ with $\|\Phi-\Phi_0\|_p<\frac12$ is respectable (such $\Phi\notin H^p$ since a p.b.a. element of
$H^p$ is $0$ and $\|\Phi_0\|_p=1$); this makes BNP's "easy" remark quantitative (radius $\frac12$). (ii) Consistency with R2: for
$\varepsilon<\frac12$ the weird functions $\Phi_0+\varepsilon V_rW$ of R2 are therefore **not** p.b.a. (iii) For $m=n=2$ the inequality is
strict: $s_1=s_2=s$ means $\Phi(\zeta)=sV$ with $V$ unitary; $e\ge\max(|s-1|,s)$ forces $s=\frac12$, and $\|\frac12V-\operatorname{diag}(\zeta^{-1},0)\|\le\frac12$
gives $|v_{11}-2\bar\zeta|\le1$, hence $v_{11}=\bar\zeta$ and $V=\operatorname{diag}(\bar\zeta,u)$; but $\frac12\operatorname{diag}(\bar z,u)$ ($|u|=1$) is
respectable ($\|H\|\ge\|H_{\bar z/2}\|=\frac12=\|\Phi\|_p\ge d_\Phi$). Whether $\frac12$ is the sharp infimum is not claimed.

---

## 4. Points where a hostile reader should look (self-audit)
1. Principal branch and orientation: handled by (a), (1.1). The only place the *phase* of $\varphi'$ matters is the duality (1.2); with
   the naive transform $(G\circ\varphi_\rho)\varphi_\rho'^{1/p'}$ the pairing would pick up the unimodular factor $\varphi_\rho(\zeta)\bar\zeta$ (by
   (1.1)) — this is why $V^\#$ carries $z/\varphi_\rho$ (confirmed numerically, 5.1).
2. $q=\infty$: weak-* compactness, (F5) for weak-* convergence, maximizing vectors in $H^\infty$ (for (F7)), and the Hölder combination with
   $\ell^\infty$ — all treated.
3. Prop. 2.5 needs *no* Hankel structure for the concentrating part: the crude bound $d_\Phi\alpha_k\beta_k$ is enough because $\Phi'$ is
   p.b.a. All the gain comes from $h_W<d_W$ through the compactness of $H_W$ (F5).
4. The decoupling $\alpha_k^q+\|f\|^q_q\lesssim1$ uses only weak l.s.c. of the *localized* norms, not a Brezis–Lieb lemma.
5. Remark 2.6 is an exact finite-$r$ analogue of Props. 2.4–2.5 when the two pieces sit in disjoint blocks ($m,n\ge3$); for $m=n=2$ no
   such splitting is available and the limiting argument of §2.3–2.4 is needed. The two routes agree on the limits (§5.6 vs. 5.4).

## 5. Numerical sanity checks [numerical — evidence only]
All code in `code_blind/` (outputs `*.out`). Uniform grids on $\mathbb T$ (trapezoid rule; all integrands real-analytic).

**5.1 R1 identities** (`check_R1.py`, `check_R1.out`; $p\in\{2,3,4,7.5\}$, $\rho\in\{0.6,-0.45,0.85\}$, random $2\times2$ trigonometric
polynomials, $M=2^{14}$): principal branch $=(1-\rho^2)^{1/s}(1-\rho z)^{-2/s}$; $k^{(p)}k^{(q)}=k^{(2)}$; (1.1); isometry of $V_\rho$; $V_\rho$(analytic
polynomial) has negative Fourier coefficients $\le10^{-14}$; intertwining $\mathbb P_-((V_\rho\Phi)(S_\rho f))=T_\rho\mathbb P_-(\Phi f)$ (rel. error
$\le10^{-14}$); $\|S_\rho f\|_q=\|f\|_q$ (for $q=\infty$ on a $2^{21}$ grid, rel. error $\le10^{-10}$); duality (1.2) to $10^{-15}$, while the naive
transform without $z/\varphi_\rho$ is off by $O(1)$ (0.37–4.2). **All pass.**

**5.2 R3 pointwise inequality** (`check_R3.py`, `check_R3.out`): $\min\{\|A-e^{i\theta}e_1e_1^*\|:\ s_1(A)=s_2(A)\}$ over
$m\times n\in\{2,3,4\}^2$ by 40 local optimizations each: $0.5000000000$ ($2\times2$) … $0.50057$ ($4\times4$, slower convergence), never below
$\frac12$; $2\cdot10^4$ random samples per size all $\ge0.545$; the value $\frac12$ is attained at $A=\operatorname{diag}(e^{i\theta}/2,1/2,0,\dots)$. The
quantitative matrix lemma $|\operatorname{tr}(AB)|\le\|A\|\|B\|_{\mathbf S_1}\big(1-(1-\frac{s_2(A)}{s_1(A)})\frac{\sigma_2(B)}{\|B\|_{\mathbf S_1}}\big)$
(von Neumann) holds on $2\cdot10^5$ random pairs.

**5.3 The BNP weird function** (`bnp_weird.py`): $B=\begin{pmatrix}\alpha&\beta\\\bar\beta&1-\alpha\end{pmatrix}$,
$\alpha=\frac12+a\cos2t$, $\beta=be^{it}$ (BNP Lemma 5.1 hypotheses hold for $a^2+b^2<\frac14$). The two Wiener–Masani factorizations are
computed by a Gram-matrix SDP (maximize $\operatorname{tr}P_{00}$; the maximizer is the outer factor's Gram matrix) + Gauss–Newton polish:
$\|\Psi^*\Psi-B\|_\infty\approx3\cdot10^{-16}$, $\|QQ^*-A^2\|_\infty\approx6\cdot10^{-16}$, zeros of $\det\Psi,\det Q$ at $|z|\approx2.09$ (outer),
$\|U^*U-I\|_\infty\approx2\cdot10^{-15}$, $AU^*=zQ$ to $10^{-15}$, $\operatorname{tr}A\equiv1$: so $G_U=AU^*$ is a rank-2 dual extremal function and
$d_U=\|U\|_p=1$ is certified. Hankel norms (`hankel.py`: L-BFGS over vector polynomials, validated to 10 digits on $\Phi_0$ and on scalar
p.b.a. symbols with known norm; all restarts agree to $\sim10^{-15}$, so these are very likely the true norms) — `scan_gap.out`:

| $(a,b)$ | $p=2.5$ | $p=3$ | $p=4$ | $p=8$ |
|---|---|---|---|---|
| (0.2, 0.2) | 0.98659 | 0.98861 | 0.99124 | 0.99545 |
| (0.3, 0.3) | 0.97638 | 0.97926 | 0.98333 | 0.99068 |
| (0.1, 0.45) | 0.99611 | 0.99674 | 0.99754 | 0.99876 |

So BNP's functions are weird but only barely ($1-\|H_U\|\le0.024$ in all tested cases).

**5.4 R2 along $r\to1$** (`check_R2b.py`, `check_R2c.py`): $\Psi_r=V_{-r}\Phi_0+\varepsilon U$ (weird iff $\Phi_0+\varepsilon V_rU$ is, by R1).
Reported: $\mathrm{LB}_{2}$ = the two-term dual test function of Prop. 2.4 (certified lower bound for the distance), $\mathrm{LB}_{opt}$ =
optimized dual lower bound (certified, `dual.py`), $\mathrm{UB}=\|\Psi_r\|_p$, $\mathrm{HL}$ = Hankel norm estimate (lower bound).

$p=2.5$, $(a,b)=(0.3,0.3)$, $\varepsilon=1$; predicted $\lim d=1.319508$, $\limsup\|H\|\le1.304063$:

| $r$ | $\mathrm{LB}_2$ | $\mathrm{LB}_{opt}$ | UB | HL | $\mathrm{LB}_{opt}-\mathrm{HL}$ |
|---|---|---|---|---|---|
| 0 | 1.209015 | 1.479560 | 1.600949 | 1.479560 | $0$ |
| 0.5 | 1.246460 | 1.484861 | 1.581031 | 1.484861 | $0$ |
| 0.8 | 1.282873 | 1.456098 | 1.534515 | 1.456099 | $-10^{-6}$ |
| 0.9 | 1.295282 | 1.427712 | 1.498200 | 1.427712 | $0$ |
| 0.95 | 1.301384 | 1.400653 | 1.464901 | 1.400654 | $-10^{-6}$ |
| 0.97 | 1.304328 | 1.383085 | 1.443073 | 1.383085 | $0$ |

(similar for $\varepsilon=0.5$, and for $p=4$, $(a,b)=(0.2,0.2)$, $\varepsilon=1$: common value $1.558,1.528,1.444,1.383,1.333,1.303$ at
$r=0,0.5,0.8,0.9,0.95,0.97$ versus predicted $\lim d=1.189207$, $\limsup\|H\|\le1.184031$.)

*Reading.* (i) For $r\le0.97$ the optimized dual bound equals the Hankel estimate to $10^{-6}$, i.e. these $\Psi_r$ are numerically
**respectable**; this does not contradict R2, which only asserts weirdness for $r>r_0$. (ii) The certified bound behaves exactly as Prop. 2.4
predicts: $\lim d-\mathrm{LB}_2(r)=0.0241,0.0181,0.0152$ at $r=0.9,0.95,0.97$, i.e. $\approx0.06(1-r)^{0.4}=0.06(1-r)^{1/p}$. (iii) The common value
$d=\|H\|$ satisfies $d-1.3195\approx0.27,0.27,0.26\times(1-r)^{0.4}$: for $r\le0.97$ the distance approaches the predicted limit roughly
like $(1-r)^{1/p}$ (for $r\ge0.98$ the local exponent grows, see 5.5). Since
$\|H\|$ must end below $1.3041$ (Prop. 2.5), it has to split off from $d$; with a limiting gap of $0.015$ and corrections of size
$\approx0.26(1-r)^{0.4}$ this happens only very close to $r=1$. (iv) The rate $(1-r)^{1/p}$ is intrinsic: the tail of the spike is
$|\varphi'_{-r}|^{1/p}\approx(1-r)^{1/p}|\zeta+1|^{-2/p}$, so all first-order cross terms with a fixed function are $\Theta((1-r)^{1/p})$.
Runs at $r=0.98,0.99$: see 5.5.

**5.5 Closer to $r=1$** (`check_R2c.py`, outputs `check_R2c_p2.5.out`, `check_R2c_p4.out`; $M=32768$, $K=N=\lfloor16/(1-r)\rfloor$; the dual
optimization is seeded with the rank-one function $fg^t$ built from the Hankel maximizer; $\varepsilon=1$):

| $p$, $(a,b)$ | $r$ | $\mathrm{LB}_2$ | $\mathrm{LB}_{opt}$ | UB | HL | $\mathrm{LB}_{opt}-\mathrm{HL}$ | $s_2/s_1$ of optimal dual | share of $\int\lvert f\rvert^q$ on $\lvert\zeta+1\rvert\le10(1-r)$ |
|---|---|---|---|---|---|---|---|---|
| 2.5, (0.3,0.3) | 0.98 | 1.306166 | 1.370855 | 1.427519 | 1.370855 | $-2\cdot10^{-13}$ | 0.000 | 0.501 |
| 2.5, (0.3,0.3) | 0.99 | 1.308649 | 1.353472 | 1.404530 | 1.353472 | $-3\cdot10^{-13}$ | 0.000 | 0.491 |
| 4, (0.2,0.2) | 0.98 | 1.224390 | 1.282733 | 1.384163 | 1.282733 | $-2\cdot10^{-10}$ | 0.000 | 0.493 |
| 4, (0.2,0.2) | 0.99 | 1.213861 | 1.255486 | 1.352331 | 1.255486 | $-5\cdot10^{-10}$ | 0.000 | 0.484 |

*Reading.* Still numerically respectable at $r=0.99$ for both $p$: the optimal dual function has rank one (BNP Thm 4.4 (iv)), and
the Hankel maximizer puts about half of its $q$-mass on the spike arc, close to the share $1/(1+\|H_U\|^p)\approx0.51$ dictated by the
equality case of the three-term Hölder inequality in Prop. 2.5. The common value $d=\|H\|$ keeps approaching $1.319508$, with local exponent
increasing from $0.42$ ($r\in[0.9,0.95]$) to $0.60$ ($r\in[0.98,0.99]$); at $r=0.99$ it is still $0.049$ above the asymptotic Hankel ceiling
$1.304063$ ($p=4$: $1.255486$ vs. $1.184031$), so for this $2\times2$ family the splitting asserted by R2 occurs beyond $r=0.99$, out of
reach of these grids. (A run at $r=0.995$ was stopped: too slow on the shared machine.) The block family below shows the crossing explicitly.

**5.6 Explicit crossing for the block family of Remark 2.6** ($m=n=3$; `check_R2_block.py`, `check_R2_block.out`). $\mathrm{LB}(r)$ by adaptive
quadrature with the cancellation-free form $P_r(e^{it})=\delta(2-\delta)/(\delta^2+4(1-\delta)\sin^2\frac t2)$, $\delta=1-r$, and breakpoints
$\delta2^k$; $T$ uses the numerical $\|H_U\|$ of 5.3. $\mathrm{LB}(r)$ depends only on $p,\varepsilon$; the threshold $T$ depends on $U$.

| $p$, $(a,b)$, $\varepsilon$ | $T$ (all $r$) | $\lim\mathrm{LB}=(1+\varepsilon^p)^{1/p}$ | $1-r_0$, where $\mathrm{LB}(r_0)=T$ |
|---|---|---|---|
| 2.5, (0.3,0.3), 1 | 1.304063 | 1.319508 | $7.3\cdot10^{-5}$ |
| 2.5, (0.3,0.3), 0.5 | 1.063548 | 1.067278 | $1.1\cdot10^{-5}$ |
| 4, (0.2,0.2), 1 | 1.184031 | 1.189207 | $6.2\cdot10^{-5}$ |
| 4, (0.2,0.2), 0.5 | 1.014755 | 1.015272 | $3.6\cdot10^{-6}$ |
| 4, (0.3,0.3), 1 | 1.179421 | 1.189207 | $2.4\cdot10^{-4}$ |
| 4, (0.3,0.3), 0.5 | 1.014299 | 1.015272 | $1.3\cdot10^{-5}$ |

For $p=2.5$, $\varepsilon=1$: $\mathrm{LB}=1.207595,\,1.272424,\,1.301770,\,1.313224,\,1.317359$ at $1-r=10^{-2},\dots,10^{-6}$ (and
$\|\Psi_r\|_p=1.295399,\dots,1.319270$, an upper bound for $d_{\Psi_r}$). $\lim\mathrm{LB}-\mathrm{LB}(r)$ drops by factors $8.3,\,9.1,\,9.5$ per two
decades of $1-r$, i.e. it is $\approx C(1-r)^{1/2}$: in the block family the two pieces interact only on the arc where they are comparable,
of length $\asymp(1-r)^{1/2}$, not through the $(1-r)^{1/p}|\zeta+1|^{-2/p}$ tail as in the $2\times2$ family. So for $r>r_0$ the function
$\Phi+\varepsilon V_rW$ ($\Phi$ the $3\times3$ copy of $\Phi_0$) is weird. This is certified up to the numerical value of $\|H_U\|$, which is the
only uncertified input (a lower estimate; all restarts agree to $10^{-15}$). $r_0$ is only a sufficient threshold: $\mathrm{LB}$ is not
optimized over all dual functions. Sanity check of Remark 2.6 (`check_R2_block_hankel.py`, `check_R2_block_hankel.out`): Hankel estimates for
$\Psi_r$ ($p=2.5$, $(0.3,0.3)$, $\varepsilon=1$) are $1.000000,\,1.051804,\,1.178540,\,1.212948,\,1.258379$ at $r=0,0.5,0.9,0.95,0.99$, all
$\le T=1.304063$ ($r=0$: $\Psi_0=\operatorname{diag}(U,\bar z)$ is respectable, $d=\|H\|=1$).

*Where the block family actually turns weird* (`check_R2_block_dual.py`, `check_R2_block_hankel.py`, `diag_block_dual.py`; outputs
`check_R2_block_dual*.out`, `check_R2_block_hankel*.out`, `diag_block_dual.out`). For block-diagonal $\Psi$ the dual problem may be restricted to
block-diagonal $G=\operatorname{diag}(G_1,g_2)$: the pinching $G\mapsto\frac12(G+J_1GJ_2)$, $J_i=\operatorname{diag}(I,-I)$, preserves $H^{p'}_0$ and
$\langle\Psi,G\rangle$ and does not increase $\|G(\zeta)\|_{\mathbf S_1}$. So $\mathrm{LB}_{blk}$ below, the optimized block dual
($G_1$, $g_2$ polynomials of degree $K=\lfloor16/(1-r)\rfloor$, $M\ge16K$), is a certified lower bound for $d$, and $d$ is the supremum of
such bounds. Moreover,
$\Psi_r$ is respectable iff some block-diagonal dual extremal has a $2\times2$ block of rank $\le1$. One direction pinches a rank-one dual
extremal (BNP Thm 4.4 (iv)). For the other, write $G_1=zuv^t$, $g_2=z\gamma$ and put $f=(u,\alpha)$, $g=z(v,\beta)$ with $\alpha$ outer,
$|\alpha|^2=|\gamma||u|/|v|$, $\beta=\gamma/\alpha$. Then $|f||g|=|u||v|+|\gamma|$ pointwise, the off-diagonal blocks pair to $0$ with $\Psi_r$, and
the entries are in $N^+\cap L^{p'}=H^{p'}$ (Smirnov). Hankel estimates use $N=\lfloor16/(1-r)\rfloor$, $M=32768$, decoupled seeds plus 2–8
random restarts, and up to 20000 L-BFGS iterations. "$\sigma_2$ share" $=\int s_2(G_1)/\int(s_1+s_2)(G_1)$ for the optimized $G_1$.

| $p$, $(a,b)$ | $r$ | two-block LB | $\mathrm{LB}_{blk}$ | HL | $\mathrm{LB}_{blk}-\mathrm{HL}$ | $\sigma_2$ share | $\|\Psi_r\|_p$ |
|---|---|---|---|---|---|---|---|
| 2.5, (0.3,0.3) | 0.5 | 1.017294 | 1.051803 | 1.051804 | $0$ | – | 1.121955 |
| 2.5, (0.3,0.3) | 0.9 | 1.098390 | 1.178539 | 1.178540 | $0$ | – | 1.240194 |
| 2.5, (0.3,0.3) | 0.95 | 1.134880 | 1.212947 | 1.212948 | $0$ | $\approx0$ | 1.264445 |
| 2.5, (0.3,0.3) | 0.98 | 1.178862 | 1.243494 | 1.243494 | $0$ | $3.8\cdot10^{-9}$ | 1.285184 |
| 2.5, (0.3,0.3) | 0.985 | 1.191293 | 1.250780 | 1.250377 | $4.0\cdot10^{-4}$ | $4.7\cdot10^{-2}$ | 1.289875 |
| 2.5, (0.3,0.3) | 0.99 | 1.207557 | 1.260437 | 1.258379 | $2.1\cdot10^{-3}$ | $8.5\cdot10^{-2}$ | 1.295399 |
| 4, (0.3,0.3) | 0.98 | 1.121775 | 1.145915 | 1.145915 | $0$ | $3.3\cdot10^{-9}$ | 1.169778 |
| 4, (0.3,0.3) | 0.985 | 1.128850 | 1.150107 | 1.149879 | $2.3\cdot10^{-4}$ | $4.6\cdot10^{-2}$ | 1.172444 |
| 4, (0.3,0.3) | 0.99 | 1.137819 | 1.155648 | 1.154492 | $1.2\cdot10^{-3}$ | $8.3\cdot10^{-2}$ | 1.175580 |

*Reading.* Up to $r=0.98$ the optimized dual meets the Hankel estimate, so $d=\|H\|$, and the $2\times2$ block of the optimal dual has rank
one: respectable. Between $r=0.98$ and $r=0.985$ the picture changes for both $p$. The certified $\mathrm{LB}_{blk}$ exceeds every Hankel
estimate found: $1.250377$ ($r=0.985$) and $1.258379$ ($r=0.99$) are reproduced with 8 random restarts, the latter also at two
resolutions. The gap grows ($4\cdot10^{-4}\to2\cdot10^{-3}$ for $p=2.5$), and a genuine second singular value appears in the dual's $2\times2$
block (largest $s_2$ $0.08$–$0.09$ at $r=0.985$ and $0.13$–$0.15$ at $r=0.99$, against $s_1\approx0.85$). (The singular-value *ratios* of the
optimized $G_1$ come out the same for $p=2.5$ and $p=4$; this is unexplained but irrelevant to the bounds, since any admissible $G$
certifies.) This is the predicted R2 transition, at an accessible $r$: these $\Psi_r$ are numerically **weird**. The only uncertified
ingredient is that HL is the true Hankel norm: at these $r$, $\mathrm{LB}_{blk}$ is still below the rigorous ceiling $T$.

## 6. Comparison with the written proof
Not performed: the task forbids reading `constructor_A.md`. The reconstruction above is independent (level 1). To be compared by the
coordinator.
