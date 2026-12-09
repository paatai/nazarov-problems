# Blind reconstruction C — target rademacher-exponent (N080), third pass

**Role:** blind reconstructor C. **Level:** I received the statements R1–R5 without proofs (`blind_statements_C.md`). R1 and R2
are key-lemma statements, so this is level 2 in the sense of `targets/ROLES.md`.
**Read:** `targets/ROLES.md`, `blind_statements_C.md`, `paper/rademacher-exponent/main.tex` (version 2), `NOTE.md` §§1–3 (lines
1–150), `data/src/P090/` (NNS: §§2.1–2.3 of `Rademacher_v2b.tex` and §4 = `section_Two-examples_v1_1.tex`).
**Not read:** `constructor_C.md`, `code_C/`, `audit_hostile_C.md`, `code_hostile_C/`, their git history, or any other
constructor/audit/reconstruction file of this target. So the comparison below covers only the *stated* constants, not the
constructor's written proof.
**Scratch code:** `code_blind_C/`: `check_r1_r3.py`, `adversarial_r3.py`, `nns_family_r5.py`, with outputs in `*.out`. The
numerics are evidence only and are not used in any proof.

## Summary

| Claim | Status | What I obtain (compared with the stated form) |
|---|---|---|
| R1 | **[proved]** | exactly $\int_GF\ge(m(G)/A)^{2d+1}\int_0^1F$; the exponent $2d+1$ is optimal up to the value of $A$ |
| R2 | **[proved]** | exactly $\dim 1_{[0,p/2)}(S)\ell^2<c_0^{-1}\log(6/p)$, same $c_0$; the order $\log\frac1p$ is attained |
| R3 | **[proved]** | exactly $\int_E\lvert f-b\rvert^2\ge\frac{p^2}{10}(g/A)^{2d+3}\lVert f\rVert^2$; consequences with $C=2c_0^{-1}+4$, $C'=C\log_2 6\,\log_2(2A)$; for $b=0$ also $\frac{p^2}4(g/A)^{2d+1}$ |
| R4(a) | **[proved]** | constant $C'$ of R3 |
| R4(b) | **[proved]** | $C=\log_2 10+3\log_2A$ (no $c_0$ needed: $d=\max(s-1,0)$ exactly) |
| R4(c) | **[proved]** | $C_{A'}=2C'A'^2+20$ suffices; then $\lVert f\rVert^2\le2\exp(C'A'^2\log^2\frac2{\mu(E)})\int_E\lvert f-b\rvert^2$ |
| R5 | **[proved]** | NNS sets $E_N$ (product sets): ratio $\ge\exp(\frac17\log^2\frac2{\mu(E_N)})$ for every $N\ge1$, with $b=0$ |

**I found no false claim.** One point of method matters. In R3 a naive reduction to R1 (bad subspace $W_S+\mathbb C h_b$ inside
$\ell^2(\mathbb Z)$) fails, because the averaged distance can vanish (Remark 3.3). I add one extra coordinate carrying $b$; the
hypothesis $\|b\|_\infty\le\|f\|/20$ is then used only in the frequency-0 block.

---

## 0. Conventions and the results used

- $Q=\Omega\times\mathbb T$, $\mu=\mathcal P\otimes m$, $\varphi_k=\xi_ke(k\theta)$, $L^2_{\tt RF}$, random constants: as in the
  paper. Hilbert spaces are complex, inner products are linear in the first slot. $f=\sum_ka_k\varphi_k$, $\|f\|^2=\sum_k|a_k|^2$.
  $\mathbb T$ is identified with $[0,1)$.
- *Admissible* is used as in `blind_statements_C.md`: $\mu(E)>0$, $f\in L^2_{\tt RF}\setminus\{0\}$, $b\in L^\infty(\Omega)$
  with $\|b\|_\infty\le\|f\|/20$. This is non-strict, so slightly weaker than the paper's strict inequality; every proof below
  uses only "$\le$".
- **(T)** The paper's Theorem `thm:turanL2` ([Na, Ch. III, Lemma 3.3]). If $p(x)=\sum_{k=1}^nc_ke^{i\omega_kx}$ with distinct
  real $\omega_k$, $I$ is an interval and $e\subset I$ has $m(e)>0$, then
  $\int_I|p|^2\le(A\,m(I)/m(e))^{2n-1}\int_e|p|^2$. We may take $A\ge2$. Since then $A\,m(I)/m(e)\ge2>1$, the exponent may be
  enlarged.
- **(B)** Lemma `lem:basic`(c): for $m$-a.e. $\theta$, $f(\cdot,\theta)=\sum_ka_ke(k\theta)\xi_k$ in $L^2(\Omega)$.
- **(HW)** The paper's Theorem `thm:HW` (Hanson–Wright in the form of [RV, Thm 1.1]), applied to Rademacher vectors, with
  $K=\|\xi_1\|_{\psi_2}$, $K_1=\max(K^4,K^2)$ and $c_0=\min\{1,c_{\rm HW}/(16K_1)\}$ as in Lemma `lem:lowertail`.
- **(SG)** Lemma `lem:subgauss`(b): if $\mu(F)\le\eta\le4$ then $\int_F|f|^2\le4\eta(1+\log\frac4\eta)\|f\|^2$.
- **Spectral facts.** Let $T\ge0$ be bounded self-adjoint on $H$ and $c>0$. The subspaces $1_{[0,c)}(T)H$ and
  $1_{[c,\infty)}(T)H$ are orthogonal, $T$-invariant and span $H$. We have $\langle Tw,w\rangle<c\|w\|^2$ for
  $0\ne w\in1_{[0,c)}(T)H$, and $\langle Th,h\rangle\ge c\|h\|^2$ for $h\in1_{[c,\infty)}(T)H$.
  - **(F1)** If $Y\subset H$ is a subspace with $\langle Ty,y\rangle<c\|y\|^2$ for all $0\ne y\in Y$, then
    $\dim Y\le\dim1_{[0,c)}(T)H$. Reason: the projection $1_{[0,c)}(T)$ is injective on $Y$, because its kernel
    $1_{[c,\infty)}(T)H$ meets $Y$ only in $0$.
  - **(F2)** For $z\in H$ write $z=w+h$ with $h=1_{[c,\infty)}(T)z$. Then
    $\langle Tz,z\rangle=\langle Tw,w\rangle+\langle Th,h\rangle\le c(\|z\|^2-\|h\|^2)+\|T\|\,\|h\|^2$. Hence, if $\|T\|>c$,
    $$\operatorname{dist}\bigl(z,1_{[0,c)}(T)H\bigr)^2=\|h\|^2\ge\frac{\langle Tz,z\rangle-c\|z\|^2}{\|T\|-c}.$$
  - **(F3)** For every $z$: $\langle Tz,z\rangle\ge\langle Th,h\rangle\ge c\,\operatorname{dist}(z,1_{[0,c)}(T)H)^2$.

---

## 1. R1 — Turán lemma for the distance to a subspace — **[proved]**

**Lemma 1.1 (Gram determinant via Cauchy–Binet).** Let $I$ be countable with a fixed enumeration, let $y\in\ell^2(I)$, and let
$v_1,\dots,v_d$ be an orthonormal basis of a subspace $V\subset\ell^2(I)$, with $d\ge0$. Let $A$ be the $I\times(d+1)$ matrix
with columns $y,v_1,\dots,v_d$. For a $(d+1)$-element set $S\subset I$, let $A_S$ be the square submatrix with rows in $S$, in
enumeration order. Then
$$\operatorname{dist}(y,V)^2=\sum_{S\subset I,\ |S|=d+1}|\det A_S|^2 .$$

*Proof.* (i) Let $G=(\langle a_s,a_r\rangle)_{r,s=0}^d$ be the Gram matrix of $a_0=y$, $a_j=v_j$. Then
$G=\begin{pmatrix}\|y\|^2&\beta^*\\\beta&I_d\end{pmatrix}$ with $\beta_j=\langle y,v_j\rangle$. Taking the Schur complement of
$I_d$,
$\det G=\|y\|^2-\sum_j|\langle y,v_j\rangle|^2=\bigl\|y-\sum_j\langle y,v_j\rangle v_j\bigr\|^2=\operatorname{dist}(y,V)^2$.

(ii) If $I$ is finite, then $G=A^*A$, and the Cauchy–Binet formula gives
$\det(A^*A)=\sum_S\det\bigl((A_S)^*\bigr)\det A_S=\sum_S|\det A_S|^2$.

(iii) If $I$ is infinite, let $I_N$ consist of the first $N$ indices and $A^{(N)}$ be the rows of $A$ in $I_N$. The entries of
$(A^{(N)})^*A^{(N)}$ are inner products of truncations, so they converge to those of $G$. Since $\det$ is continuous, (ii)
gives $\det G=\lim_N\sum_{S\subset I_N}|\det A_S|^2$. This limit equals $\sum_{S\subset I}|\det A_S|^2$ by monotone
convergence, because every finite $S$ lies in $I_N$ for large $N$. ∎

(For $d=0$ the formula reads $\|y\|^2=\sum_i|y_i|^2$. If $|I|=d$ then $V=\ell^2(I)$, and both sides vanish.)

**Proof of R1.** Fix an orthonormal basis $v_1,\dots,v_d$ of $V$. Lemma 1.1 with $y=x(\theta)$ gives
$F(\theta)=\sum_S|p_S(\theta)|^2$ with $p_S(\theta)=\det A_S(\theta)$. Only the first column of $A_S(\theta)$ depends on
$\theta$. Writing $S=\{s_1,\dots,s_{d+1}\}$ in enumeration order and expanding along that column,
$$p_S(\theta)=\sum_{r=1}^{d+1}(-1)^{r+1}\det M_{S,r}\;\alpha_{s_r}\,e(\lambda_{s_r}\theta),\qquad M_{S,r}=\bigl(v_j(s_t)\bigr)_{t\ne r,\ 1\le j\le d}\ \ (\text{independent of }\theta).$$
Collect equal frequencies: $p_S(\theta)=\sum_{\nu\in\Lambda_S}C_{S,\nu}e(\nu\theta)$ with $\Lambda_S=\{\lambda_s:s\in S\}$, so
$|\Lambda_S|\le d+1$. Let $n_S$ be the number of nonzero $C_{S,\nu}$.

- If $n_S=0$, then $p_S\equiv0$.
- Otherwise $p_S$ is an exponential polynomial of order $n_S\le d+1$ with purely imaginary exponents $2\pi i\nu$. Applying (T)
  on $I=[0,1]$ with $e=G$,
  $$\int_G|p_S|^2\,dm\ \ge\ \Bigl(\frac{m(G)}A\Bigr)^{2n_S-1}\int_0^1|p_S|^2\,dm\ \ge\ \Bigl(\frac{m(G)}A\Bigr)^{2d+1}\int_0^1|p_S|^2\,dm .$$
  The second inequality holds because $m(G)/A\le\frac12<1$ and $2n_S-1\le2d+1$.

$F$ is continuous: $\theta\mapsto x(\theta)\in\ell^2(I)$ is continuous by dominated convergence, and $\operatorname{dist}(\cdot,V)$
is 1-Lipschitz. All terms are non-negative, so summing over the countably many $S$ (Tonelli) gives
$\int_GF\,dm\ge(m(G)/A)^{2d+1}\int_0^1F\,dm$. ∎

**Remarks.**

(a) The number of frequencies of $x$ plays no role (there may be infinitely many, with repetitions). Each Plücker coordinate
$p_S$ involves at most $d+1$ of them.

(b) *The exponent $2d+1$ is optimal up to the value of $A$.* Take $I=\{0,\dots,d\}$, $\lambda_i=i$,
$u=(d+1)^{-1/2}(1,\dots,1)$, $V=u^\perp$ and $\alpha_i=\binom di(-1)^{d-i}(d+1)^{1/2}$. Then
$F(\theta)=|\langle x(\theta),u\rangle|^2=|e(\theta)-1|^{2d}=(2\sin\pi\theta)^{2d}$. For $G=[0,\varepsilon)\cup(1-\varepsilon,1)$,
$\int_GF\le2\varepsilon(2\pi\varepsilon)^{2d}$, while $\int_0^1F=\binom{2d}d\ge1$. Numerically (`check_r1_r3.out` (2)) the
log–log slopes of $\int_GF/\int F$ against $m(G)$ are 2.995, 4.987 and 6.980 for $d=1,2,3$.

---

## 2. R2 — dimension lemma for events — **[proved]**

*Setting.* Let $L^2(\Omega_1)=L^2(\Omega_1,\mathcal P|_{\Omega_1})$ and $J:\ell^2(\mathbb Z)\to L^2(\Omega_1)$,
$Jc=(\sum_kc_k\xi_k)|_{\Omega_1}$ (the series converges in $L^2(\Omega)$). Then $\|Jc\|\le\|c\|$. Put $S=J^*J$, so that
$\langle Sc,c\rangle=\int_{\Omega_1}|\sum_kc_k\xi_k|^2d\mathcal P$, $0\le S\le I$, $S_{kl}=\mathbb E[1_{\Omega_1}\xi_k\xi_l]$
(real) and $\langle Se_k,e_k\rangle=p$. Let $W_S=1_{[0,p/2)}(S)\ell^2(\mathbb Z)$.

**Lemma 2.1 (lower tail with $\theta$ frozen).** Let $d\ge1$ and let $u_1,\dots,u_d\in\ell^2(\mathbb Z)$ be orthonormal. Put
$Z_j=\sum_ku_{j,k}\xi_k$ (convergent in $L^2(\Omega)$) and $K=\sum_{j=1}^d|Z_j|^2$. Then
$\mathcal P\{K<\frac34d\}\le2e^{-c_0d}$.

*Proof.* This is the proof of the paper's Lemma `lem:lowertail` at the single point $\theta=0$; I repeat it.

*Truncation.* Let $Z_j^N=\sum_{|k|\le N}u_{j,k}\xi_k$ and $K^N=\sum_j|Z_j^N|^2$. Since
$\mathbb E\bigl||Z|^2-|Z'|^2\bigr|\le\|Z-Z'\|_2(\|Z\|_2+\|Z'\|_2)$, we get $\|K-K^N\|_{L^1}\to0$.

*Matrix form.* Let $U$ be the $(2N+1)\times d$ matrix $U_{kj}=u_{j,k}$ and $M=UU^*$. Then $K^N=\sum_{k,l}\xi_k\xi_lM_{kl}$, and:
- $U^*U\le I$, because $\|Uc\|^2=\sum_{|k|\le N}|\sum_jc_ju_{j,k}|^2\le\|\sum_jc_ju_j\|^2=\|c\|^2$;
- hence $\|M\|\le1$ and $\|M\|_{\rm HS}^2=\operatorname{tr}(U^*U)^2\le\operatorname{tr}U^*U\le d$;
- $\operatorname{tr}M=\sum_{|k|\le N}\sum_j|u_{j,k}|^2=:d_N\uparrow d$.

$\operatorname{Im}M$ is antisymmetric and $\xi$ is real, so $K^N=\xi^{\sf T}R\xi$ with $R=\operatorname{Re}M$ real symmetric.
Moreover $\|R\|\le1$, $\|R\|_{\rm HS}\le\sqrt d$ and $\mathbb E\,\xi^{\sf T}R\xi=d_N$.

*Tail bound.* Let $0<\delta<d/8$, choose $N$ with $d_N\ge d-\delta$, and put $t=\frac d4-2\delta>0$. On
$\{K^N<\frac34d+\delta\}$ we have $d_N-K^N>t$. So by (HW),
$\mathcal P\{K^N<\frac34d+\delta\}\le2\exp[-c_{\rm HW}\min(t^2/(K^4d),t/K^2)]$. Hence
$$\mathcal P\{K<\tfrac34d\}\le2\exp\bigl[-c_{\rm HW}\min(t^2/(K^4d),t/K^2)\bigr]+\delta^{-1}\|K-K^N\|_{L^1}.$$
Let $N\to\infty$, then $\delta\to0$. Since $\min(\frac d{16K^4},\frac d{4K^2})\ge\frac d{16K_1}$, the bound becomes
$\mathcal P\{K<\frac34d\}\le2e^{-c_0d}$. ∎

**Proof of R2.** Let $d\ge1$ be an integer with $d\le\dim W_S$, and let $u_1,\dots,u_d$ be orthonormal in $W_S$.

- With $K$ as in Lemma 2.1, $\int_{\Omega_1}K\,d\mathcal P=\sum_j\langle Su_j,u_j\rangle<\frac{dp}2$.
- Since $K\ge0$, Lemma 2.1 gives
  $\int_{\Omega_1}K\ge\frac34d\,\mathcal P(\Omega_1\cap\{K\ge\frac34d\})\ge\frac34d\,(p-2e^{-c_0d})$.

Comparing, $\frac p4<\frac32e^{-c_0d}$, that is, $d<c_0^{-1}\log\frac6p$. This holds for every integer $d\le\dim W_S$. So $W_S$
is finite-dimensional and $\dim W_S<c_0^{-1}\log(6/p)$; the case $\dim W_S=0$ is trivial since $\log(6/p)>0$. Also
$\langle Sc,c\rangle\ge\frac p2\|c\|^2$ for $c\perp W_S$. ∎

**Remarks.**

(a) R2 is not a formal special case of Theorem `thm:dim`. For $E=\Omega_1\times\mathbb T$ one gets $T_E=pI$, and
$E=\Omega_1\times[-\varepsilon,\varepsilon]$ gives a bound that blows up as $\varepsilon\to0$. Its proof, however, is that of
Theorem `thm:dim` with $\theta$ frozen.

(b) *Sharpness.*
- If $\Omega_1$ is an atom of $s\ge1$ signs ($p=2^{-s}$), then $\dim W_S=s-1=\log_2\frac1p-1$ (Lemma 4.1).
- If $\Omega_1=A_d=\{\xi_{2j}=\xi_{2j+1},\ j<d\}$ ($p=2^{-d}$), then $1_{A_d}=\prod_j\frac{1+\xi_{2j}\xi_{2j+1}}2$ gives
  $S=p\bigl(I+\sum_{j<d}(E_{2j,2j+1}+E_{2j+1,2j})\bigr)$, so $0$ is an eigenvalue of multiplicity $d=\log_2\frac1p$.

So the order $\log\frac1p$ is attained, and $c_0^{-1}\ge1/\log2$.

---

## 3. R3 — product sets, power 2 — **[proved]**

**Theorem 3.1.** Let $E=\Omega_1\times G$ with $p=\mathcal P(\Omega_1)>0$ and $g=m(G)>0$, let $(E,f,b)$ be admissible, and let
$d=\dim W_S$ (R2). Then
$$\int_E|f-b|^2\,d\mu\ \ge\ \frac{p^2}{10}\Bigl(\frac gA\Bigr)^{2d+3}\|f\|^2 ,\qquad\text{and if }b=0:\quad \int_E|f|^2\,d\mu\ \ge\ \frac{p^2}{4}\Bigl(\frac gA\Bigr)^{2d+1}\|f\|^2 .$$

*Proof.* **Step 0 (normalisation).** Both sides are 2-homogeneous in $(f,b)$, so we may assume $\|f\|=1$. Then
$\sum_k|a_k|^2=1$ and $\|b\|_\infty\le\frac1{20}$.

**Step 1 (lifting $b$ to an extra coordinate).** Let $H'=\ell^2(\mathbb Z)\oplus\mathbb C=\ell^2(\mathbb Z\sqcup\{*\})$,
$\beta=\sqrt p/20>0$, and
$$J':H'\to L^2(\Omega_1),\qquad J'(c,\gamma)=Jc-\frac\gamma\beta\,b|_{\Omega_1}.$$
Since $\|b\|_{L^2(\Omega_1)}^2=\int_{\Omega_1}|b|^2\le p/400=\beta^2$, we have
$\|J'(c,\gamma)\|\le\|c\|+|\gamma|\le\sqrt2\,\|(c,\gamma)\|$. So $S'=J'^*J'$ satisfies $0\le S'\le2I$.

Let $x(\theta)=(a_ke(k\theta))_{k\in\mathbb Z}$ and $x'(\theta)=(x(\theta),\beta)$. Then
$J'x'(\theta)=(\sum_ka_ke(k\theta)\xi_k)|_{\Omega_1}-b|_{\Omega_1}$, which by (B) equals $(f(\cdot,\theta)-b)|_{\Omega_1}$ for
a.e. $\theta$. By Tonelli,
$$\int_E|f-b|^2d\mu=\int_G\|J'x'(\theta)\|^2\,dm(\theta)=\int_G\langle S'x'(\theta),x'(\theta)\rangle\,dm(\theta).$$

**Step 2 (bad subspace in $H'$).** Let $W'=1_{[0,p/2)}(S')H'$.

*Claim: $\dim W'\le d+1$.* Let $Y=\{c:(c,0)\in W'\}$. For $0\ne c\in Y$,
$\langle Sc,c\rangle=\|Jc\|^2=\langle S'(c,0),(c,0)\rangle<\frac p2\|c\|^2$, so (F1) gives $\dim Y\le\dim W_S=d$. Now
$W'\cap(\ell^2\oplus0)$ is the kernel of the functional $(c,\gamma)\mapsto\gamma$ on $W'$, so it has codimension $\le1$ in $W'$.
Hence $\dim W'\le d+1$. (In particular $W'$ is finite-dimensional.)

By (F3), $\langle S'y',y'\rangle\ge\frac p2\operatorname{dist}(y',W')^2$ for every $y'\in H'$. Therefore
$$\int_E|f-b|^2d\mu\ \ge\ \frac p2\int_G\operatorname{dist}(x'(\theta),W')^2\,dm(\theta).$$

**Step 3 (R1).** $x'(\theta)=(\alpha'_ie(\lambda'_i\theta))_{i\in I'}$ is of the form in R1, with $I'=\mathbb Z\sqcup\{*\}$,
$\alpha'=(a,\beta)$, $\lambda'_k=k$ and $\lambda'_*=0$; the frequency $0$ is repeated, which R1 allows. Apply R1 with
$V=W'$ of dimension $d'\le d+1$. Since $g/A\le\frac12$,
$$\int_G\operatorname{dist}(x'(\theta),W')^2dm\ \ge\ \Bigl(\frac gA\Bigr)^{2d'+1}\int_0^1\operatorname{dist}(x'(\theta),W')^2dm\ \ge\ \Bigl(\frac gA\Bigr)^{2d+3}\int_0^1\operatorname{dist}(x'(\theta),W')^2dm.$$

**Step 4 (averaging over $\theta$).** Let $P'$ be the orthogonal projection onto $W'^\perp$, and let
$z_0=(a_0e_0,\beta)\in H'$. Then $P'x'(\theta)=\sum_{k\ne0}a_ke(k\theta)P'e_k+P'z_0$, where $e_k$ stands for $(e_k,0)$.

*Parseval.* For each $\theta$ the series converges in $H'$, being the image under $P'$ of an orthogonal series. Its partial sums
are Cauchy in $L^2([0,1];H')$, because
$\int_0^1\|\sum_{K<|k|\le K'}a_ke(k\theta)P'e_k\|^2d\theta=\sum_{K<|k|\le K'}|a_k|^2\|P'e_k\|^2$ by orthogonality of the
$e(k\theta)$; the cross terms with $P'z_0$ vanish likewise. Hence
$$\int_0^1\operatorname{dist}(x'(\theta),W')^2\,d\theta=\sum_{k\ne0}|a_k|^2\|P'e_k\|^2+\|P'z_0\|^2 .$$

*Block bounds.* By (F2) with $\|S'\|\le2$, $\|P'z\|^2\ge\frac12\bigl(\langle S'z,z\rangle-\frac p2\|z\|^2\bigr)$.
- For $k\ne0$: $\langle S'e_k,e_k\rangle=\|Je_k\|^2=\int_{\Omega_1}\xi_k^2=p$, so $\|P'e_k\|^2\ge p/4$.
- For $z_0$: $J'z_0=a_0\xi_0-b$ on $\Omega_1$, and pointwise $|a_0\xi_0-b|\ge|a_0|-\frac1{20}$. So
  $\langle S'z_0,z_0\rangle\ge p(|a_0|-\frac1{20})_+^2$, and $\|z_0\|^2=|a_0|^2+\frac p{400}$. Hence
  $\|P'z_0\|^2\ge\max\{0,\frac p2[(|a_0|-\frac1{20})_+^2-\frac{|a_0|^2}2-\frac p{800}]\}$.

*Combining.* With $t=|a_0|\in[0,1]$ and $p\le1$, the right side of Parseval is at least $p\,\Phi(t)$, where
$\Phi(t)=\frac{1-t^2}4+\max\{0,\frac12[(t-\frac1{20})_+^2-\frac{t^2}2-\frac1{800}]\}$.
- If $t\le\frac1{20}$: $\Phi(t)\ge\frac{1-1/400}4>\frac15$.
- If $t>\frac1{20}$: $(t-\frac1{20})^2-\frac{t^2}2-\frac1{800}=\frac{t^2}2-\frac t{10}+\frac1{800}$, so
  $\Phi(t)\ge\frac14-\frac t{20}+\frac1{1600}\ge\frac15+\frac1{1600}$.

Therefore $\int_0^1\operatorname{dist}(x'(\theta),W')^2d\theta\ge p/5$.

**Step 5.** Steps 2–4 give $\int_E|f-b|^2\ge\frac p2\cdot(\frac gA)^{2d+3}\cdot\frac p5=\frac{p^2}{10}(\frac gA)^{2d+3}$.

**The case $b=0$.** Here no lifting is needed. Steps 2–3 hold in $\ell^2(\mathbb Z)$ with $W_S$ (dimension $d$) in place of
$W'$, and with $J$, $S$ in place of $J'$, $S'$. In Step 4, (F2) with $\|S\|\le1$ gives
$\|1_{[p/2,1]}(S)e_k\|^2\ge\frac{p/2}{1-p/2}\ge\frac p2$ for every $k$. So the averaged distance is $\ge p/2$, and
$\int_E|f|^2\ge\frac p2(\frac gA)^{2d+1}\frac p2$. ∎

**Corollary 3.2 (the consequences in R3).** In the setting of Theorem 3.1, with $\Lambda=\log\frac2{\mu(E)}$,
$$\|f\|^2\le\exp\Bigl(C\log\frac6p\,\log\frac{2A}g\Bigr)\int_E|f-b|^2\le\exp(C'\Lambda^2)\int_E|f-b|^2,\qquad C=2c_0^{-1}+4,\ \ C'=C\log_26\,\log_2(2A).$$

*Proof.* Write $\ell_p=\log\frac6p\ge\log6$ and $\ell_g=\log\frac{2A}g\ge\log4>1$. By Theorem 3.1,
$\log\frac{\|f\|^2}{\int_E|f-b|^2}\le\log10+2\log\frac1p+(2d+3)\log\frac Ag$. Now:
- $\log10+2\log\frac1p<2\ell_p\le2\ell_p\ell_g$, because $\log10<2\log6$;
- by R2, $(2d+3)\log\frac Ag\le(2c_0^{-1}\ell_p+3)\ell_g\le(2c_0^{-1}+\frac3{\log6})\ell_p\ell_g$, and $\frac3{\log 6}<1.68$.

Adding gives the first inequality with $C=2c_0^{-1}+4$. For the second, use $\mu(E)=pg\le\min(p,g)$ and
$\Lambda\ge\log2$:
- $\ell_p\le\log3+\Lambda\le\log_26\cdot\Lambda$;
- $\ell_g\le\log A+\Lambda\le\log_2(2A)\cdot\Lambda$. ∎

**Remark 3.3 (why the extra coordinate is needed).** The obvious route stays in $\ell^2(\mathbb Z)$. Decompose
$b|_{\Omega_1}=b_1+Jh_b+b_3$ along $J(W_S)\oplus J(W_S^\perp)\oplus(\cdots)^\perp$; then
$\|Jy-b\|^2\ge\frac p2\operatorname{dist}(y,W_S+h_b)^2\ge\frac p2\operatorname{dist}(y,W_S+\mathbb Ch_b)^2$, and one applies R1
with $V=W_S+\mathbb Ch_b$. This loses everything: for $f=\varphi_k$ and $b=\varepsilon\xi_k$ one has $e_k\in V$, so the averaged
distance $\sum_k|a_k|^2\operatorname{dist}(e_k,V)^2$ vanishes, although $\int_E|\varphi_k-\varepsilon\xi_k|^2\ge(1-\varepsilon)^2pg$.
The affine set $W_S+h_b$ becomes linear in $H'$, but the lower bound then has to be checked in the frequency-0 block, where $b$
can cancel $a_0\xi_0$ in $L^2$ but not pointwise. That block is the only place where $\|b\|_\infty\le\|f\|/20$ is used.

---

## 4. R4 — consequences — **[proved]**

**(a) Unions of $K$ product sets.** Let $E=\bigcup_{i=1}^KR_i$ with $R_i=\Omega_i\times G_i$. Since
$\mu(E)\le\sum_i\mu(R_i)$, some $i$ has $\mu(R_i)\ge\mu(E)/K>0$. Then $R_i\subset E$, $(R_i,f,b)$ is admissible, and
Corollary 3.2 gives
$\int_E|f-b|^2\ge\int_{R_i}|f-b|^2\ge e^{-C'\log^2(2/\mu(R_i))}\|f\|^2\ge e^{-C'\log^2(2K/\mu(E))}\|f\|^2$. ∎

**(b) Sections depending on $s$ signs.** *Hypothesis made precise:* $J\subset\mathbb Z$ with $|J|=s\ge0$; for
$\epsilon\in\{\pm1\}^J$ let $X_\epsilon=\{\xi_j=\epsilon_j\ \forall j\in J\}$, so $\mathcal P(X_\epsilon)=2^{-s}$. There are
measurable $G_\epsilon\subset\mathbb T$ with $E_\omega=G_\epsilon$ for a.e. $\omega\in X_\epsilon$. By Fubini, $E$ coincides
with $\bigcup_\epsilon X_\epsilon\times G_\epsilon$ up to a $\mu$-null set.

**Lemma 4.1.** For an atom $X=X_\epsilon$ (so $p=2^{-s}$),
$\langle Sc,c\rangle=p\bigl(|\sum_{j\in J}\epsilon_jc_j|^2+\sum_{k\notin J}|c_k|^2\bigr)$. Hence $W_S=\epsilon^\perp\cap\ell^2(J)$
and $d=\dim W_S=\max(s-1,0)$.

*Proof.* On $X$, $\sum_kc_k\xi_k=\sum_{j\in J}\epsilon_jc_j+\sum_{k\notin J}c_k\xi_k$. The second sum is an $L^2$-limit of
functions of $(\xi_k)_{k\notin J}$, so it is independent of $X$, has mean $0$ and has second moment
$\sum_{k\notin J}|c_k|^2$. The cross term therefore has zero expectation. So $S=p(\epsilon\epsilon^{\sf T}\oplus I)$, whose
eigenvalues are $ps\ (\ge p)$ on $\epsilon$, $0$ on $\epsilon^\perp\cap\ell^2(J)$, and $p$ on $\ell^2(\mathbb Z\setminus J)$. ∎

*Proof of (b).* $\mu(E)=2^{-s}\sum_\epsilon m(G_\epsilon)\le\max_\epsilon m(G_\epsilon)=m(G_{\epsilon^*})=:g$. Apply
Theorem 3.1 to $X_{\epsilon^*}\times G_{\epsilon^*}\subset E$ (up to a null set), with $p=2^{-s}$ and $d=\max(s-1,0)$, so
$2d+3\le2s+3$. Since $g/A<1$ and $g\ge\mu(E)$,
$$\int_E|f-b|^2\ \ge\ \frac{4^{-s}}{10}\Bigl(\frac{\mu(E)}A\Bigr)^{2s+3}\|f\|^2 .$$
With $\Lambda=\log\frac2{\mu(E)}\ge\log2$:
- $\log10\le\log_210\cdot\Lambda$;
- $s\log4\le2s\Lambda$;
- $\log\frac A{\mu(E)}=\log\frac A2+\Lambda\le\log_2A\cdot\Lambda$.

So the logarithm of the constant is at most $(\log_210+2s+(2s+3)\log_2A)\Lambda\le(s+1)(\log_210+3\log_2A)\Lambda$. ∎

(This contains Remark `rem:atom` of the paper, i.e. the case $b=0$ and a single atom, and extends it to random constants $b$.
For $s\ge1$, Theorem 3.1 gives the exponent $2d+3=2s+1$ for general $b$, and $2d+1=2s-1$ for $b=0$; above, $2s+3$ is used only
to cover $s=0$ in the same formula.)

**(c) Stability.** *Statement made precise:* for every $A'\ge1$ there is $C_{A'}$ with the following property. Let $E$ be
measurable with $\mu(E)>0$, let $R=\Omega_1\times G$ with $\mu(R)\ge\mu(E)^{A'}$, and suppose
$\delta=\mu(R\setminus E)\le e^{-C_{A'}\Lambda^2}$, where $\Lambda=\log\frac2{\mu(E)}$. Then for every admissible $(E,f,b)$,
$\|f\|^2\le2e^{C'A'^2\Lambda^2}\int_E|f-b|^2\le e^{(C'A'^2+1/\log2)\Lambda^2}\int_E|f-b|^2$. One may take
$C_{A'}=2C'A'^2+20$. If $A'<1$, then $\mu(R)\ge\mu(E)^{A'}\ge\mu(E)$, so the case $A'=1$ applies.

*Proof.* Let $a=C'A'^2$.

*Main term.* $\log\frac2{\mu(R)}\le\log2+A'\log\frac1{\mu(E)}\le A'\Lambda$, and $(R,f,b)$ is admissible. So by
Corollary 3.2, $\int_R|f-b|^2\ge e^{-a\Lambda^2}\|f\|^2$.

*Error term.* If $\delta>0$, then (SG) with $\eta=\delta\le4$ gives
$\int_{R\setminus E}|f-b|^2\le2\int_{R\setminus E}|f|^2+2\delta\frac{\|f\|^2}{400}\le9\,\delta(1+\log\frac4\delta)\|f\|^2$.

*Comparing the two.* The map $t\mapsto t(1+\log\frac4t)$ increases on $(0,4]$. Put $\delta_0=e^{-(2a+20)\Lambda^2}$ and
$v=(a+20)\Lambda^2\ge20\log^22>9.6$. Then
$$9\delta(1+\log\tfrac4\delta)\le9\delta_0\bigl(1+\log4+(2a+20)\Lambda^2\bigr)\le\tfrac12e^{-a\Lambda^2}\cdot18\,(2.39+2v)e^{-v}\le\tfrac12e^{-a\Lambda^2}\cdot0.03 .$$
Hence $\int_E|f-b|^2\ge\int_R|f-b|^2-\int_{R\setminus E}|f-b|^2\ge\frac12e^{-a\Lambda^2}\|f\|^2$. Finally $2\le e^{\Lambda^2/\log2}$. ∎

---

## 5. R5 — sharpness within product sets — **[proved]**

**Proposition 5.1.** For $N\ge1$ let:
- $\varepsilon_N=e^{-N}/(2\pi)\ (<\frac18)$;
- $X_N=\{\xi_{2n}=1,\ |n|\le N\}$, so $\mathcal P(X_N)=2^{-(2N+1)}$;
- $E_N=X_N\times[-\varepsilon_N,\varepsilon_N]$, a product set: event times arc;
- $g_N(\theta)=\sin^{2N}(2\pi\theta)=\sum_{|n|\le N}a_ne(2n\theta)$ and $f_N=\sum_{|n|\le N}a_n\varphi_{2n}$.

Then $\|f_N\|^2\ge e^{4N^2}\int_{E_N}|f_N|^2$ and $\log\frac2{\mu(E_N)}\le4.92N$. Hence
$$\frac{\|f_N\|^2}{\int_{E_N}|f_N|^2}\ \ge\ \exp\Bigl(\frac17\log^2\frac2{\mu(E_N)}\Bigr)\qquad(N\ge1).$$
Consequently, for $\kappa<2$ no bound $\|f\|^2\le\exp(C_\kappa\log^\kappa\frac2{\mu(E)})\int_E|f-b|^2$ can hold for all product
sets $E$, even with $b=0$. Together with R3, the optimal power within product sets is exactly $2$.

*Proof.* Expanding $((e(\theta)-e(-\theta))/2i)^{2N}$ shows that $g_N$ has only the frequencies $2n$, $|n|\le N$. On
$X_N\times\mathbb T$ we have $\xi_{2n}=1$, so $f_N=g_N$ there.

- *Norm.* By Wallis,
  $\|f_N\|^2=\int_0^1\sin^{4N}(2\pi\theta)\,d\theta=\binom{4N}{2N}16^{-N}\ge\frac1{2\sqrt{2N}}$. This uses
  $\binom{2m}m4^{-m}\ge\frac1{2\sqrt m}$, which follows by induction from $\frac{2m+1}{2m+2}\ge\sqrt{\frac m{m+1}}$.
- *Integral over $E_N$.* For $|\theta|\le\varepsilon_N$, $|g_N(\theta)|^2\le(2\pi\varepsilon_N)^{4N}=e^{-4N^2}$, so
  $\int_{E_N}|f_N|^2\le\mu(E_N)e^{-4N^2}$.
- *Measure.* $\mu(E_N)=2^{-2N}e^{-N}/(2\pi)$, and $2\sqrt{2N}\,\mu(E_N)<1$.

Hence the ratio is $\ge e^{4N^2}$. Next, $\log\frac2{\mu(E_N)}=\log(4\pi)+(1+2\log2)N\le4.92N$, so
$4N^2\ge\frac4{24.2}\log^2\frac2{\mu(E_N)}\ge\frac17\log^2\frac2{\mu(E_N)}$. Since $\mu(E_N)\to0$, for $\kappa<2$ we eventually
have $C_\kappa\log^\kappa\frac2{\mu(E_N)}<\frac17\log^2\frac2{\mu(E_N)}$. ∎

**Finer sharpness within product sets.**

(i) *The two-parameter form in R3 is sharp up to the value of $C$.* For $E=X_N\times[-\varepsilon,\varepsilon]$ with
$\varepsilon\le\min(\frac1{4\pi^2},\frac1A)$, the same computation gives
$\log(\text{ratio})\ge4N\log\frac1{2\pi\varepsilon}\ge2N\log\frac1\varepsilon$. On the other hand
$\log\frac6p\cdot\log\frac{2A}g\le3.88N\cdot2\log\frac1\varepsilon$, using $\log\frac6p=\log6+(2N+1)\log2\le3.88N$ and
$\log\frac{2A}g=\log\frac A\varepsilon\le2\log\frac1\varepsilon$. So the ratio is $\ge\exp(\frac14\log\frac6p\log\frac{2A}g)$. Numerically (`nns_family_r5.out`) the quotient
$\log(\text{ratio})/(\log\frac1p\log\frac1g)$ lies in $[2.24,2.74]$; it tends to $2/\log2\approx2.89$.

(ii) *The exponent of $g$.* $X_N$ is an atom of $s=2N+1$ signs, so $d=2N$ (Lemma 4.1). The $b=0$ bound of Theorem 3.1 is
$\frac{p^2}4(g/A)^{4N+1}$, and this family has $\int_E|f_N|^2/\|f_N\|^2\le2\sqrt{2N}\,p\,g\,(\pi g)^{4N}$. So the power
$g^{2d+1}$ is attained. The stated $2d+3$, for general $b$, is within $2$ of it.

**Check against NNS §4 and the paper.**
1. NNS prints $T_N=[-e^{CN},e^{CN}]$; it should be $[-e^{-CN},e^{-CN}]$. The paper notes this, and it is confirmed in
   `section_Two-examples_v1_1.tex`.
2. NNS writes $f_N=\sum\xi_na_ne(2n\theta)$, i.e. the sign $\xi_n$ at frequency $2n$. This is not literally in $L^2_{\tt RF}$
   with $\varphi_k=\xi_ke(k\theta)$. By relabelling it has the same law as $\sum a_n\varphi_{2n}$ with
   $X_N=\{\xi_{2n}=1\}$, which is the paper's version.
3. NNS: "$\mu(E_N)\ge2^{-(2N+1)}e^{-CN}\ge e^{-CN}$". The last inequality is false as written, since the same $C$ is reused;
   in fact $\mu(E_N)=2^{-2N}e^{-CN}\ge e^{-(C+2\log2)N}$. This is harmless, and the paper writes $\mu(E_N)\ge e^{-C'N}$.
4. "$\|g_N\|^2\ge c/N$" is true (even $\ge1/(2\sqrt{2N})$). "$\int_{E_N}|f_N|^2\le e^{-cN^2}\mu(E_N)$" is true (even
   $e^{-2cN^2}$).
5. The NNS conclusion (the power $2-\epsilon$ fails) is correct, and the family consists of product sets $X_N\times T_N$. The
   paper's §1.4, Remark `rem:coarse`(b) and Proposition `prop:few` are consistent with Proposition 5.1.

---

## 6. Comparison of constants (mine vs stated)

- **R1:** identical, $(m(G)/A)^{2d+1}$, with the same $A$. The exponent is optimal (Remark 1(b)).
- **R2:** identical, $\dim<c_0^{-1}\log(6/p)$, with the same $c_0=\min\{1,c_{\rm HW}/(16K_1)\}$.
- **R3:** identical, $\frac{p^2}{10}(g/A)^{2d+3}$. The $\frac1{10}$ arises as $\frac12$ (spectral gap $p/2$) $\times$
  $\frac15$ (averaged distance $\ge p/5$, with $\beta^2=p\|f\|^2/400$). Additional facts:
  - for $b=0$: $\frac{p^2}4(g/A)^{2d+1}$;
  - $C=2c_0^{-1}+4$ and $C'=(2c_0^{-1}+4)\log_26\,\log_2(2A)$, both absolute.
- **R4(a):** $C=C'$. **R4(b):** $C=\log_210+3\log_2A$. **R4(c):** $C_{A'}=2C'A'^2+20$, final constant
  $C'A'^2+1/\log2$.
- **R5:** $c=\frac17$ for $N\ge1$. Asymptotically $\log(\text{ratio})/\log^2\frac2\mu\to4/(1+2\log2)^2\approx0.70$; the
  numerics give $0.369,\dots,0.671$ for $N=1,\dots,32$.

## 7. Numerical evidence (not used in any proof)

- `check_r1_r3.out`:
  - (1) The Cauchy–Binet identity of Lemma 1.1 holds with worst relative error $1.6\cdot10^{-15}$ (random complex
    $\alpha$, repeated real frequencies, $d$ up to 6).
  - (2) R1 local exponents: slopes $2.995/4.987/6.980$ against $2d+1=3/5/7$.
  - (3) Finite model $\Omega=\{\pm1\}^7$: 400 events (random, atoms, pair events, threshold events) $\times$ 3 coefficient
    types $\times$ 4 kinds of $b$ (zero, random, aligned with $a_0\xi_0$, aligned with $f(\cdot,0)$). Results:
    $\dim W'\le d+1$ always; $\|J'x'\|^2/(\frac p2\operatorname{dist}^2)\ge1.31$; Parseval agrees with direct
    $\theta$-averaging to $7\cdot10^{-15}$; $\|S'\|\le2$; the minimum of the averaged distance$/(p\|f\|^2)$ is $0.451$
    (proof: $\ge0.2$).
- `adversarial_r3.out`: Nelder–Mead over $(a,b)$, $\Omega=\{\pm1\}^5$, 8 events, 25 starts each. The minimum of the averaged
  distance$/(p\|f\|^2)$ is $0.506$ (proof: $\ge0.2$).
- `nns_family_r5.out`: exact (50-digit) ratios for the NNS family; see §5.

## 8. Verdict

**VALID** for R1–R5 as stated in `blind_statements_C.md`. Each claim was reconstructed independently from the allowed sources
(level 2), with exactly the stated constants in R1–R3. R4 is reconstructed in a precise form (stated above), and R5 is checked
against NNS §4 and the paper. No claim is false. The only defects found are the known misprints of NNS §4 (items 1–3 of §5); the
paper already corrects them.
