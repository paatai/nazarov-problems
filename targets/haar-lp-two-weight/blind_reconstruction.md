# Blind reconstruction — two-weight $L^p$ bounds for the Haar multiplier family

**Role:** blind reconstructor. **Level: 1.** I was given only the setting and the three claims, with no key lemmas.

**Inputs used.** `targets/ROLES.md`; the problem sheet `problems/N004-two-weight-l-p-p-2-bounds-for-the-haar-multiplie/problem.tex`;
the source TeX of Nazarov–Treil–Volberg (arXiv:math/9711209) in `data/src/P011/`; the project's $p=2$ paper
`paper/five-conditions/main.pdf`; and literature downloaded to `/tmp` only: S. Treil, arXiv:1201.1455 (used for the exact
statement of [Tr] below) and J. Lai–S. Treil, arXiv:1507.05570 (used only for comparison, Remark 6.4). I did not open, list or
search any other file in `targets/haar-lp-two-weight/`. I did not read any state or progress file, or any git history. So the role
description's step "compare with the written proof" was **not** carried out (the task forbids reading that proof). The verdicts
rest on the independent reconstruction alone.

---

## 0. Verdicts and mechanisms (summary)

| Claim | Verdict |
|---|---|
| Theorem B: $(a_p)\iff(b_p)$, with constants depending only on $p$ | **VALID** |
| Theorem C: $\mathfrak N\approx_p[w,v]_{p,p}+C_{B2}^{1/p}+C_{B3}^{1/p'}+C_{B4}^{1/p}+C_{B5}^{1/p'}+C_{LT}^{(p-2)/(2p)}$ for $p>2$ (dual statement for $p<2$) | **VALID** |
| Corollary (reduction to (M1), (M2)) | **VALID** (formal consequence of Theorem C) |

**Mechanism.** Everything rests on the $L^p$ version of the "disbalanced Haar" splitting of Nazarov–Treil–Volberg (NTV):
$$\Delta_I(fw)=\Delta_Iw\,\langle f\rangle^w_I+\lambda^w_I\,D^w_If,\qquad \varepsilon_I=\varepsilon^v_I+\tfrac12p_I\chi_I ,$$
which writes $T_\sigma(fw)=\Sigma_1+\Sigma_2+\Sigma_3+\Sigma_4$. Here $\Sigma_1,\Sigma_2$ are $v$-martingale transforms, $\Sigma_3$ is
the adjoint of the paraproduct of the swapped problem, and $\Sigma_4$ is the positive operator $T_0$. At $p=2$ NTV used
orthogonality; here it is replaced by Burkholder's square-function inequality.

* **Theorem B.** On the test function $\chi_Jw$ only $\Sigma_2$ and $\Sigma_4$ survive, plus a constant on $J$ coming from the ancestors of
  $J$. So (A1) $\iff$ (B1)+(B2)+(B4), by Burkholder and Khintchine. By the symmetry $(v,w,p)\leftrightarrow(w,v,p')$,
  (A2) $\iff$ (B1)+(B3)+(B5).
* **Theorem C, upper bound.**
  * $\Sigma_1$ is bounded by the quadratic $A_p$ constant. This uses Burkholder twice and the identity
    $\lambda^w_I|D^w_If|=2\langle w\rangle_{I_\pm}|d^w_If|$ on $I_\pm$.
  * For $\Sigma_2$, Jensen's inequality $\langle f\rangle^2\le\langle f^2\rangle$ reduces it to a positive dyadic operator on
    $L^{p/2}$. Its two testing conditions (Treil's theorem) are exactly (B2) and $C_{LT}$.
  * $\Sigma_3$ is a quadratic embedding at exponent $p'\le2$. A stopping-time argument shows it needs only (B3).
  * $\Sigma_4$ is handled by Treil's theorem with (B4) and (B5).
* **Theorem C, lower bound.**
  * $[w,v]_{p,p}\lesssim\mathfrak N$, because the Haar projections are R-bounded (average over the signs $\sigma$, then apply
    Khintchine).
  * (B2)–(B5) are $\lesssim\mathfrak N$ by Theorem B.
  * For $C_{LT}$: the terms $\Sigma_1,\Sigma_3,\Sigma_4$ are already $\lesssim\mathfrak N$, hence so is $\Sigma_2$.
    1. Burkholder from below then gives a degenerate square function, with weights $|\varepsilon^v_I|^2$.
    2. The pointwise inequality $\chi_I\le2|\varepsilon^v_I|^2+\frac12p_I^2\chi_I$ lets $T_0$ absorb the defect, which gives the full
       quadratic estimate (Q).
    3. A Carleson embedding $L^p(w)\to\ell^2$ with $2<p$ forces a balayage function into $L^{p/(p-2)}(w)$. Testing it with
       $h=\chi_J$ gives exactly $C_{LT}$.

---

## 1. Setting and conventions

The notation is that of the task. In addition:

* $\mathcal D(J)=\{I\in\mathcal D:\ I\subseteq J\}$, and $\widehat Q$ is the dyadic parent of $Q$.
* $\varepsilon_I=\chi_{I_-}-\chi_{I_+}$, so $h_I=|I|^{-1/2}\varepsilon_I$. For $u\in L^1_{\rm loc}$:
$$(u,h_I)=\tfrac12|I|^{1/2}\Delta_Iu,\qquad (u,h_I)h_I=\tfrac12\,\Delta_Iu\;\varepsilon_I. \tag{1.1}$$
* For a weight $\mu\in\{v,w\}$, $K\in\mathcal D$ and $f\in L^1_{\rm loc}(\mu)$ (that is, $f\mu\in L^1_{\rm loc}$):
  * $\langle f\rangle^\mu_K=\mu(K)^{-1}\int_Kf\mu$ and $D^\mu_If=\langle f\rangle^\mu_{I_-}-\langle f\rangle^\mu_{I_+}$;
  * $\lambda^\mu_I=\langle\mu\rangle_{I_-}\langle\mu\rangle_{I_+}/\langle\mu\rangle_I$ and $r^\mu_I=\Delta_I\mu/\langle\mu\rangle_I$, so that $r^v_I=p_I$ and $r^w_I=q_I$;
  * $\varepsilon^\mu_I=\varepsilon_I-\tfrac12r^\mu_I\chi_I$ and $d^\mu_If=\sum_\pm(\langle f\rangle^\mu_{I_\pm}-\langle f\rangle^\mu_I)\chi_{I_\pm}$.
* Since $v,w$ are locally integrable and positive a.e., $0<\mu(I)<\infty$ for every $I\in\mathcal D$. Hence
  $\langle\mu\rangle_{I_\pm}>0$, $|r^\mu_I|<2$, and every quantity above is finite. Also $L^s(\mu)\subset L^1_{\rm loc}(\mu)$ for
  $s\ge1$.
* For $1<s<\infty$, write $s'=s/(s-1)$ and $s^*=\max(s,s')$.

*Forms of the conditions used (those of the task).* Here $p_I=\Delta_Iv/\langle v\rangle_I$ and $q_I=\Delta_Iw/\langle w\rangle_I$.
Each condition is required for all $J\in\mathcal D$, and $C_{Bk}$ denotes the best constant.
$$\text{(B1)}\ \langle v\rangle_J\langle w\rangle_J^{p-1}\le C_{B1};\qquad
\text{(B2)}\ \int_J\Big(\sum_{I\in\mathcal D(J)}|\Delta_Iw|^2\chi_I\Big)^{p/2}v\le C_{B2}\,w(J);\qquad
\text{(B3)}\ \int_J\Big(\sum_{I\in\mathcal D(J)}|\Delta_Iv|^2\chi_I\Big)^{p'/2}w\le C_{B3}\,v(J);$$
$$\text{(B4)}\ \int_J\Big(\sum_{I\in\mathcal D(J)}|p_Iq_I|\langle w\rangle_I\chi_I\Big)^{p}v\le C_{B4}\,w(J);\qquad
\text{(B5)}\ \int_J\Big(\sum_{I\in\mathcal D(J)}|p_Iq_I|\langle v\rangle_I\chi_I\Big)^{p'}w\le C_{B5}\,v(J).$$
* $[w,v]_{p,p}$ is the best constant in
  $\|(\sum_Q(a_Q\langle w\rangle_Q)^2\chi_Q)^{1/2}\|_{L^p(v)}\le C\|(\sum_Qa_Q^2\chi_Q)^{1/2}\|_{L^p(w)}$ over finitely supported
  $(a_Q)_{Q\in\mathcal D}$, $a_Q\ge0$.
* $C_{LT}=\sup_J\frac1{v(J)}\int_J\big(\sum_{I\in\mathcal D(J)}\frac14|\Delta_Iw|^2\frac{\langle v\rangle_I}{\langle w\rangle_I}\chi_I\big)^{p/(p-2)}w$
  for $p>2$.

At $p=2$ these are the five NTV conditions (1.1)–(1.3), (T1), (T2) of the project's $p=2$ paper, in the normalization
$f\in L^2(w)\leftrightarrow fw\in L^2(w^{-1})$. A different fixed normalization (for instance a factor $\frac14$ inside a sum)
changes the constants below by factors depending only on $p$, so no verdict depends on it.

**1.1 Truncation convention.** For a finite $\mathcal A\subset\mathcal D$ and $\sigma\in\{-1,1\}^{\mathcal D}$ put
$T^{\mathcal A}_\sigma u=\sum_{I\in\mathcal A}\sigma_I(u,h_I)h_I$. The operator inequalities in (E$_p$), (A1$_p$), (A2$_p$) are read
a priori on truncations, uniformly in $\mathcal A$ and $\sigma$:
$$\mathfrak N=\sup_{\mathcal A,\sigma}\|T^{\mathcal A}_\sigma(\cdot\,w)\|_{L^p(w)\to L^p(v)},\quad
C_{A1}=\sup_{J,\mathcal A,\sigma}\frac{\int_J|T^{\mathcal A}_\sigma(\chi_Jw)|^pv}{w(J)},\quad
C_{A2}=\sup_{J,\mathcal A,\sigma}\frac{\int_J|T^{\mathcal A}_\sigma(\chi_Jv)|^{p'}w}{v(J)} .$$
This is the standard meaning. Suppose the full operators $T_\sigma(fw)$ are defined, for instance as a.e. limits of truncations along a
fixed exhaustion $\mathcal A_n\uparrow\mathcal D$. Then Fatou's lemma bounds them by the truncation supremum. Conversely,
$T^{\mathcal A}_\sigma=\frac12(T_{\sigma'}+T_{\sigma''})$, where $\sigma'=\sigma$ on $\mathcal A$ and $+1$ off $\mathcal A$, and
$\sigma''=\sigma$ on $\mathcal A$ and $-1$ off $\mathcal A$. So the two readings give the same constants. The quantities in $(b_p)$,
$[w,v]_{p,p}$ and $C_{LT}$ are sums of nonnegative terms. They need no convention, and by monotone convergence it suffices to
bound their finite subsums uniformly.

**1.2 Duality and the swap.** For finite $\mathcal A$,
$$\int T^{\mathcal A}_\sigma(fw)\,g\,v=\sum_{I\in\mathcal A}\sigma_I(fw,h_I)(gv,h_I)=\int f\,w\,T^{\mathcal A}_\sigma(gv). \tag{1.2}$$
Hence $\|T^{\mathcal A}_\sigma(\cdot w)\|_{L^p(w)\to L^p(v)}=\|T^{\mathcal A}_\sigma(\cdot v)\|_{L^{p'}(v)\to L^{p'}(w)}$. That is,
(E$_p$) for $(v,w)$ with constant $\mathfrak N$ is the same statement as (E$_{p'}$) for the swapped pair $(w,v)$, with the same
constant. Under the swap $(v,w,p)\to(w,v,p')$:
* (A1$_p$) and (A2$_{p'}$) exchange roles, and so do (B2)↔(B3) and (B4)↔(B5);
* (B1) becomes $\langle w\rangle_J\langle v\rangle_J^{p'-1}\le C$. Since $(p-1)(p'-1)=1$, this is (B1) with constant $C^{p-1}$.

---

## 2. Cited results (with exact hypotheses)

**[Kh] Khintchine's inequality** (sharp constants: U. Haagerup, Studia Math. 70 (1981), 231–283; upper bound for $s\ge2$:
A. Bonami, Ann. Inst. Fourier 20 (1970)). For $0<s<\infty$ there are $0<A_s\le1\le B_s<\infty$ with the following property. For
real $a_1,\dots,a_n$ and independent symmetric $\pm1$ variables $r_1,\dots,r_n$,
$$A_s\big(\textstyle\sum a_j^2\big)^{1/2}\le\big(\mathbb E|\sum a_jr_j|^s\big)^{1/s}\le B_s\big(\textstyle\sum a_j^2\big)^{1/2}.$$
One may take $A_s=1$ for $s\ge2$ and $A_s\ge A_1=2^{-1/2}$ for $1\le s\le2$; and $B_s=1$ for $s\le2$, $B_s\le\sqrt{s-1}$ for
$s\ge2$.

**[Bu] Burkholder's square-function inequality** (D. L. Burkholder, *Martingale transforms*, Ann. Math. Statist. 37 (1966),
1494–1504, Theorem 9; sharp transform constant: D. L. Burkholder, Ann. Probab. 12 (1984), 647–702).
* *Hypotheses.* $(\Omega,\mathcal F,P)$ is a probability space with $\sigma$-algebras $\mathcal F_0\subseteq\dots\subseteq\mathcal F_K$.
  The real integrable functions $d_1,\dots,d_K$ satisfy: $d_k$ is $\mathcal F_k$-measurable and $\mathbb E[d_k|\mathcal F_{k-1}]=0$.
  Let $1<s<\infty$, $F=\sum_kd_k$ and $S=(\sum_k|d_k|^2)^{1/2}$.
* *Conclusion.* $\beta_s^{-1}\|S\|_s\le\|F\|_s\le\beta_s\|S\|_s$, where $\beta_s=\beta_{s'}$ depends only on $s$.
* *An admissible value.* The 1984 theorem gives $\|\sum\epsilon_kd_k\|_s\le(s^*-1)\|F\|_s$ for fixed signs $\epsilon_k\in\{\pm1\}$
  (and the converse, since the transform is an involution). Randomize the signs and apply [Kh] pointwise. This gives
  $\beta_s=(s^*-1)\max(B_s,A_s^{-1})\le\sqrt2\,(s^*-1)\sqrt{\max(s,2)}$.
* Both inequalities are homogeneous in $P$, so they hold for every finite positive measure in place of $P$.

**[Do] Doob's maximal inequality** (J. L. Doob, *Stochastic Processes*, 1953, Ch. VII, Thm. 3.4).
* *Statement.* For a martingale $(F_k)_{k\le K}$ on a probability space and $1<s<\infty$: $\|\max_k|F_k|\|_s\le s'\|F_K\|_s$.
* *Dyadic form used.* Let $\sigma$ be a weight, $J\in\mathcal D$, $g\in L^s(\sigma)$, and
  $M^\sigma_Jg:=\sup_{I\in\mathcal D(J)}\langle|g|\rangle^\sigma_I\chi_I$. Then $\|M^\sigma_Jg\|_{L^s(\sigma)}\le s'\|g\chi_J\|_{L^s(\sigma)}$.
  To see this, apply Doob on $(J,\sigma\,dx/\sigma(J))$ to the martingale $\mathbb E[|g|\chi_J\,|\,\mathcal F_k]$, $k\le K$, and let
  $K\to\infty$ by monotone convergence.

**[Tr] Two-weight theorem for positive dyadic operators.** S. Treil, *A remark on two weight estimates for positive dyadic
operators*, Abel Symp. 9 (2015), 185–195, arXiv:1201.1455, Theorem 2.1. It was first proved in general by
Lacey–Sawyer–Uriarte-Tuero, arXiv:0911.3437, and for exponent 2 by NTV.
* *Hypotheses.* $\alpha_I\ge0$ for $I\in\mathcal D$; $\mu,\nu$ are Radon measures on $\mathbb R$; $1<r<\infty$.
* *Conclusion.* The following are equivalent:
  * (i) $\sum_I\big(\int_If\,d\mu\big)\big(\int_Ig\,d\nu\big)\alpha_I\le C_1\|f\|_{L^r(\mu)}\|g\|_{L^{r'}(\nu)}$ for all $f,g\ge0$;
  * (ii) for every $I_0\in\mathcal D$,
$$\int_{I_0}\Big(\sum_{I\in\mathcal D(I_0)}\alpha_I\mu(I)\chi_I\Big)^rd\nu\le C_2^r\mu(I_0),\qquad
\int_{I_0}\Big(\sum_{I\in\mathcal D(I_0)}\alpha_I\nu(I)\chi_I\Big)^{r'}d\mu\le C_2^{r'}\nu(I_0).$$
* Moreover $C_2\le C_1\le C_T(r)\,C_2$, where $C_T(r)$ depends only on $r$. An explicit value can be read off from Treil's
  Proposition 2.2 (constants $A=2^{1+1/r}r'$, $B=4(r')^r$) and its dual, after normalizing $C_2=1$ by scaling $\alpha$:
  $C_T(r)\le2^{1+1/r}r'+4(r')^r+2^{1+1/r'}r+4r^{r'}$.
* In Treil's notation $I\subset I_0$ includes $I=I_0$. The testing conditions are *local*: they involve only $I\subseteq I_0$ and
  integration over $I_0$.

*Form used here.* Take $\mu=w\,dx$, $\nu=v\,dx$ and $\alpha_I=\tau_I/|I|$, and let $T_\tau u=\sum_I\tau_I\langle u\rangle_I\chi_I$.
By duality and positivity (with $|T_\tau(Fw)|\le T_\tau(|F|w)$),
$$\|T_\tau(Fw)\|_{L^r(v)}\le C_T(r)\max\big(\mathfrak T^{1/r},\mathfrak T_*^{1/r'}\big)\|F\|_{L^r(w)},$$
$$\mathfrak T=\sup_J\frac1{w(J)}\int_J\Big(\sum_{I\in\mathcal D(J)}\tau_I\langle w\rangle_I\chi_I\Big)^rv,\qquad
\mathfrak T_*=\sup_J\frac1{v(J)}\int_J\Big(\sum_{I\in\mathcal D(J)}\tau_I\langle v\rangle_I\chi_I\Big)^{r'}w .$$

**Not used:** Stein's inequality, Vuorinen's theorems, extrapolation. The Lai–Treil theorem is not used as a black box: the special
cases needed are proved below (Lemmas 4.3, 4.4, 4.5(b)) and compared with it in Remark 6.4.

---

## 3. Exact identities

**Lemma 3.1.** Let $\mu\in\{v,w\}$, $I\in\mathcal D$ and $f\in L^1_{\rm loc}(\mu)$.

* (a) $\Delta_I(f\mu)=\Delta_I\mu\,\langle f\rangle^\mu_I+\lambda^\mu_I\,D^\mu_If$, and
  $0<\lambda^\mu_I=\langle\mu\rangle_I\big(1-\tfrac14(r^\mu_I)^2\big)\le\langle\mu\rangle_I$.
* (b) $\varepsilon^\mu_I=\langle\mu\rangle_{I_+}/\langle\mu\rangle_I$ on $I_-$, $\varepsilon^\mu_I=-\langle\mu\rangle_{I_-}/\langle\mu\rangle_I$ on
  $I_+$, and $\varepsilon^\mu_I=0$ off $I$. Hence:
  * $\int\varepsilon^\mu_I\,\mu=0$ and $|\varepsilon^\mu_I|\le2\chi_I$;
  * pointwise,
$$\chi_I\le2|\varepsilon^\mu_I|^2+\tfrac12(r^\mu_I)^2\chi_I. \tag{3.1}$$
* (c) $\int f\mu\,\varepsilon^\mu_I=\frac12|I|\,\lambda^\mu_I\,D^\mu_If$.
* (d) $d^\mu_If=\frac12D^\mu_If\;\varepsilon^\mu_I$. Consequently $\lambda^\mu_I|D^\mu_If|\,\chi_{I_\pm}=2\langle\mu\rangle_{I_\pm}|d^\mu_If|\,\chi_{I_\pm}$.

*Proof.* Write $a_\pm=\langle\mu\rangle_{I_\pm}$, $a=\langle\mu\rangle_I=\frac12(a_-+a_+)$, $F_\pm=\langle f\rangle^\mu_{I_\pm}$ and
$D=F_--F_+$. Then $F=\langle f\rangle^\mu_I=(a_-F_-+a_+F_+)/(2a)$, which gives $F_--F=\frac{a_+}{2a}D$ and $F_+-F=-\frac{a_-}{2a}D$.

* (a) $\langle f\mu\rangle_{I_\pm}=a_\pm F_\pm$. Hence
  $\Delta_I(f\mu)=a_-F_--a_+F_+=(a_--a_+)F+a_-\frac{a_+}{2a}D+a_+\frac{a_-}{2a}D=\Delta_I\mu\,F+\frac{a_-a_+}aD$. Moreover
  $a_-a_+=a^2-\frac14(a_--a_+)^2=a^2(1-\frac14(r^\mu_I)^2)$, and this is positive.
* (b) On $I_-$: $1-\frac{a_--a_+}{2a}=\frac{a_+}a$. On $I_+$: $-1-\frac{a_--a_+}{2a}=-\frac{a_-}a$. Then
  $\int\varepsilon^\mu_I\mu=\frac{|I|}2(a_-\frac{a_+}a-a_+\frac{a_-}a)=0$, and $|\varepsilon^\mu_I|\le\max(a_\pm)/a\le2$. For (3.1):
  on $I$, $1=|\varepsilon_I|\le|\varepsilon^\mu_I|+\frac12|r^\mu_I|$, and $(x+y)^2\le2x^2+2y^2$.
* (c) $\int f\mu\,\varepsilon^\mu_I=\frac{|I|}2\big(a_-F_-\frac{a_+}a-a_+F_+\frac{a_-}a\big)=\frac{|I|}2\frac{a_-a_+}aD$.
* (d) On $I_-$, $d^\mu_If=\frac{a_+}{2a}D=\frac12D\varepsilon^\mu_I$; on $I_+$, $d^\mu_If=-\frac{a_-}{2a}D=\frac12D\varepsilon^\mu_I$. Therefore on
  $I_\pm$: $2a_\pm|d^\mu_If|=a_\pm\frac{a_\mp}a|D|=\lambda^\mu_I|D|$. ∎

**Lemma 3.2 (four-term decomposition).** Let $\mathcal A\subset\mathcal D$ be finite, $\sigma\in\{\pm1\}^{\mathcal D}$,
$f\in L^1_{\rm loc}(w)$ and $g\in L^1_{\rm loc}(v)$; all sums run over $I\in\mathcal A$. Define
$$\Sigma_1=\tfrac12\sum\sigma_I\lambda^w_ID^w_If\,\varepsilon^v_I,\quad \Sigma_2=\tfrac12\sum\sigma_I\Delta_Iw\,\langle f\rangle^w_I\,\varepsilon^v_I,\quad
\Sigma_3=\tfrac14\sum\sigma_Ip_I\lambda^w_ID^w_If\,\chi_I,\quad \Sigma_4=\tfrac14\sum\sigma_Ip_Iq_I\langle fw\rangle_I\chi_I,$$
$$\Sigma_2^*(g)=\tfrac12\sum\sigma_I\Delta_Iv\,\langle g\rangle^v_I\,\varepsilon^w_I .$$
Then:
* (i) $T^{\mathcal A}_\sigma(fw)=\Sigma_1+\Sigma_2+\Sigma_3+\Sigma_4$ pointwise;
* (ii) $\int\Sigma_3\,g\,v=\int f\,w\,\Sigma_2^*(g)$.

*Proof.* (i) By (1.1) and Lemma 3.1(a),(b),
$(fw,h_I)h_I=\frac12\big(\Delta_Iw\langle f\rangle^w_I+\lambda^w_ID^w_If\big)\big(\varepsilon^v_I+\frac12p_I\chi_I\big)$. Expand the
product and use $p_I\Delta_Iw\langle f\rangle^w_I=p_Iq_I\langle fw\rangle_I$.

(ii) $\int\Sigma_3gv=\frac14\sum\sigma_Ip_I\lambda^w_ID^w_If\,|I|\langle gv\rangle_I$ and $p_I\langle gv\rangle_I=\Delta_Iv\langle g\rangle^v_I$.
By Lemma 3.1(c) for $\mu=w$, $\int fw\,\Sigma^*_2(g)=\frac12\sum\sigma_I\Delta_Iv\langle g\rangle^v_I\cdot\frac12|I|\lambda^w_ID^w_If$. The two
expressions coincide. ∎

*Remark.* Combining (1.2) with Lemma 3.1(a) applied to both $\Delta_I(fw)$ and $\Delta_I(gv)$ gives the symmetric bilinear form
$\int T^{\mathcal A}_\sigma(fw)gv=\sum\sigma_I\frac{|I|}4\Delta_I(fw)\Delta_I(gv)=B_1+B_2+B_3+B_4$, with $B_i=\int\Sigma_igv$. The swap
$(v,w,p,f,g)\leftrightarrow(w,v,p',g,f)$ fixes $B_1$ and $B_4$ and exchanges $B_2$ with $B_3$. This is the $L^p$ form of NTV's
splitting $\Sigma_1+\dots+\Sigma_4$ ([NTV97, §2]).

---

## 4. Analytic lemmas

**Lemma 4.1 (Burkholder for disbalanced Haar sums).** Let $\mu\in\{v,w\}$, $1<s<\infty$, $\mathcal A$ finite and $c_I\in\mathbb R$.
Then
$$\beta_s^{-1}\Big\|\Big(\sum_{\mathcal A}c_I^2|\varepsilon^\mu_I|^2\Big)^{1/2}\Big\|_{L^s(\mu)}\le\Big\|\sum_{\mathcal A}c_I\varepsilon^\mu_I\Big\|_{L^s(\mu)}
\le\beta_s\Big\|\Big(\sum_{\mathcal A}c_I^2|\varepsilon^\mu_I|^2\Big)^{1/2}\Big\|_{L^s(\mu)}\le2\beta_s\Big\|\Big(\sum_{\mathcal A}c_I^2\chi_I\Big)^{1/2}\Big\|_{L^s(\mu)},$$
and for $f\in L^s(\mu)$: $\|(\sum_{I\in\mathcal A}|d^\mu_If|^2)^{1/2}\|_{L^s(\mu)}\le2\beta_s\|f\|_{L^s(\mu)}$.

*Proof.* The maximal elements $J_1,\dots,J_m$ of $\mathcal A$ are pairwise disjoint. Every function involved splits into pieces
supported in the $J_i$, so (raise to the power $s$ and add) it suffices to treat the elements of $\mathcal A$ inside one $J$.
* *Setup.* On $(J,\mu\,dx/\mu(J))$ let $\mathcal F_k$ be generated by the dyadic subintervals of $J$ of length $2^{-k}|J|$. Put
  $d_{k+1}=\sum\{c_I\varepsilon^\mu_I:\ I\in\mathcal A,\ |I|=2^{-k}|J|\}$.
* *Martingale property.* Each such $\varepsilon^\mu_I$ is $\mathcal F_{k+1}$-measurable, supported on the atom $I$ of $\mathcal F_k$,
  and has $\mu$-mean $0$ on $I$ (Lemma 3.1(b)). So $\mathbb E[d_{k+1}|\mathcal F_k]=0$, and the martingale starts at $0$. Within one
  generation the supports are disjoint, so $|d_{k+1}|^2=\sum c_I^2|\varepsilon^\mu_I|^2$ over that generation.
* *Conclusion.* [Bu], which is homogeneous in the measure, gives the first two inequalities. The third is $|\varepsilon^\mu_I|\le2\chi_I$.
* *Last claim.* Fix $J$ and $K$ so large that every element of $\mathcal A$ inside $J$ has length $>2^{-K}|J|$. Set
  $E_kf=\mathbb E[f\chi_J|\mathcal F_k]$. The martingale differences of $(E_kf-E_0f)_{k\le K}$ are
  $\sum_{|I|=2^{-k+1}|J|}d^\mu_If$, so
$$\Big\|\Big(\sum_{I\in\mathcal A,I\subseteq J}|d^\mu_If|^2\Big)^{1/2}\Big\|_{L^s(\mu)}\le\beta_s\|E_Kf-E_0f\|_{L^s(\mu|_J)}\le2\beta_s\|f\chi_J\|_{L^s(\mu)} .$$
  The last step uses that conditional expectations contract $L^s$. Then sum over the $J_i$. ∎

**Lemma 4.2 (R-boundedness of the Haar projections; necessity of the quadratic $A_p$).** Assume $\mathfrak N<\infty$.

* (a) For finitely many pairs $(R_j,f_j)$, $j=1,\dots,n$, with $R_j\in\mathcal D$ (repetitions allowed) and $f_j\in L^p(w)$:
$$\Big\|\Big(\sum_j|(f_jw,h_{R_j})h_{R_j}|^2\Big)^{1/2}\Big\|_{L^p(v)}\le\frac{B_p}{A_p}\,\mathfrak N\,\Big\|\Big(\sum_j|f_j|^2\Big)^{1/2}\Big\|_{L^p(w)} .$$
* (b) $[w,v]_{p,p}\le2(B_p/A_p)\,\mathfrak N$.
* (c) $C_{B1}\le[w,v]_{p,p}^p$.

*Proof.*
* (a) Let $\mathcal A=\{R_1,\dots,R_n\}$, and let $(\epsilon_I)_{I\in\mathcal A}$ and $(r_j)_{j\le n}$ be independent families of
  symmetric $\pm1$ variables (variables $\omega$ and $t$).
  * Since $\mathbb E_\omega[\epsilon_R\epsilon_I]=\delta_{RI}$, we have $(u,h_R)h_R=\mathbb E_\omega[\epsilon_RT^{\mathcal A}_\epsilon u]$ for
    $R\in\mathcal A$. By linearity,
    $\sum_jr_j(t)(f_jw,h_{R_j})h_{R_j}=\mathbb E_\omega\big[T^{\mathcal A}_\epsilon\big(F_{t,\omega}w\big)\big]$ with
    $F_{t,\omega}=\sum_jr_j(t)\epsilon_{R_j}(\omega)f_j$.
  * Minkowski's inequality, Jensen's inequality and the definition of $\mathfrak N$ give
    $\|\sum_jr_j(t)(f_jw,h_{R_j})h_{R_j}\|_{L^p(v)}^p\le\mathfrak N^p\,\mathbb E_\omega\|F_{t,\omega}\|^p_{L^p(w)}$.
  * Take $\mathbb E_t$. For fixed $\omega$, $(r_j\epsilon_{R_j}(\omega))_j$ has the same law as $(r_j)_j$, so
    $\mathbb E_t\mathbb E_\omega\|F_{t,\omega}\|^p=\mathbb E_t\|\sum_jr_jf_j\|^p_{L^p(w)}$.
  * Apply [Kh] pointwise on both sides, then Fubini.
* (b) For $Q\in\mathcal D$ and $a_Q\ge0$, (1.1) gives
  $(a_Q\chi_Qw,h_{\widehat Q})h_{\widehat Q}=\frac12\Delta_{\widehat Q}(a_Q\chi_Qw)\varepsilon_{\widehat Q}=\pm\frac12a_Q\langle w\rangle_Q\,\varepsilon_{\widehat Q}$,
  because $Q$ is a half of $\widehat Q$ and $\chi_Qw$ vanishes on the other half. Its modulus is $\ge\frac12a_Q\langle w\rangle_Q\chi_Q$.
  Apply (a) to the pairs $(\widehat Q,a_Q\chi_Q)$, $Q$ in a finite set, and conclude by monotone convergence.
* (c) Use a single $Q$ with $a_Q=1$: $\langle w\rangle_Q^pv(Q)\le[w,v]^p_{p,p}w(Q)$. ∎

**Lemma 4.3 (quadratic embedding at exponents $\le2$).** Let $1<s\le2$, let $\sigma,\omega$ be weights, $a_I\ge0$, and
$A=\sup_J\sigma(J)^{-1}\int_J\big(\sum_{I\in\mathcal D(J)}a_I^2\chi_I\big)^{s/2}\omega$. Then for $g\in L^s(\sigma)$,
$$\Big\|\Big(\sum_{I\in\mathcal D}a_I^2(\langle g\rangle^\sigma_I)^2\chi_I\Big)^{1/2}\Big\|_{L^s(\omega)}\le2^{1+1/s}\,s'\,A^{1/s}\,\|g\|_{L^s(\sigma)} .$$

*Proof.* By monotone convergence it suffices to sum over a finite $\mathcal A$. We may assume $g\ge0$, since
$|\langle g\rangle|\le\langle|g|\rangle$. Fix a maximal element $J$ of $\mathcal A$.

* *Stopping tree.* Let $\mathcal F_0=\{J\}$. The stopping children $\mathrm{ch}(F)$ of $F$ are the maximal dyadic $F'\subsetneq F$
  with $\langle g\rangle^\sigma_{F'}>2\langle g\rangle^\sigma_F$, and $\mathcal F=\bigcup_k\mathcal F_k$. For $I\in\mathcal D(J)$ let
  $\pi(I)$ be the minimal $F\in\mathcal F$ containing $I$. Then $\langle g\rangle^\sigma_I\le2\langle g\rangle^\sigma_{\pi(I)}$:
  otherwise $I$ would lie in a stopping child of $\pi(I)$. (If $\langle g\rangle^\sigma_{\pi(I)}=0$, then $g=0$ $\sigma$-a.e. on $\pi(I)$.)
* *Sparseness.* $\sum_{F'\in\mathrm{ch}(F)}\sigma(F')<\sum\int_{F'}g\sigma/(2\langle g\rangle^\sigma_F)\le\sigma(F)/2$. So the sets
  $E_F=F\setminus\bigcup\mathrm{ch}(F)$ are pairwise disjoint and satisfy $\sigma(E_F)\ge\sigma(F)/2$.
* *Estimate.* Since $s/2\le1$, $(\sum x_F)^{s/2}\le\sum x_F^{s/2}$. Therefore
$$\Big(\sum_{I\in\mathcal A(J)}a_I^2(\langle g\rangle^\sigma_I)^2\chi_I\Big)^{s/2}\le2^s\sum_{F\in\mathcal F}(\langle g\rangle^\sigma_F)^s\Big(\sum_{I\in\mathcal D(F)}a_I^2\chi_I\Big)^{s/2}.$$
  Integrate against $\omega$, use the hypothesis on each $F$, then sparseness and [Do]:
$$\le2^sA\sum_F(\langle g\rangle^\sigma_F)^s\sigma(F)\le2^{s+1}A\sum_F\int_{E_F}(M^\sigma_Jg)^s\sigma\le2^{s+1}(s')^sA\int_Jg^s\sigma .$$
  Sum over the maximal $J$, which are disjoint. ∎

**Lemma 4.4 (necessity in the Carleson embedding with $q<s$).** Let $\sigma$ be a weight, $1\le q<s<\infty$, $\mathcal A$ finite
and $\mu_I\ge0$ for $I\in\mathcal A$. Suppose $\sum_{I\in\mathcal A}\mu_I(\langle f\rangle^\sigma_I)^q\le K\|f\|^q_{L^s(\sigma)}$ for
all bounded $f\ge0$ with bounded support. Then
$$\Big\|\sum_{I\in\mathcal A}\frac{\mu_I}{\sigma(I)}\chi_I\Big\|_{L^{s/(s-q)}(\sigma)}\le\frac{s}{s-q}\,K .$$

*Proof.* Put $a_I=\mu_I/\sigma(I)$, $\varphi=\sum_{\mathcal A}a_I\chi_I$, $\rho=s/(s-q)>1$, and $\varphi^\uparrow(I)=\sum_{I'\in\mathcal A,I'\supseteq I}a_{I'}$.

* *Pointwise inequality.* Fix $x$ and list the elements of $\mathcal A$ containing $x$ as a chain $I_1\supsetneq\dots\supsetneq I_m$,
  with partial sums $S_k=\sum_{j\le k}a_{I_j}=\varphi^\uparrow(I_k)$. By the mean value theorem ($\rho\ge1$),
  $\varphi(x)^\rho=\sum_k(S_k^\rho-S_{k-1}^\rho)\le\rho\sum_ka_{I_k}S_k^{\rho-1}$. Integrating against $\sigma$:
  $\int\varphi^\rho\sigma\le\rho\sum_I\mu_I\varphi^\uparrow(I)^{\rho-1}$.
* *Test function.* Let $f=\varphi^{1/(s-q)}$, which is bounded with bounded support. Since $\varphi\ge\varphi^\uparrow(I)$ on $I$,
  $(\langle f\rangle^\sigma_I)^q\ge\varphi^\uparrow(I)^{q/(s-q)}=\varphi^\uparrow(I)^{\rho-1}$. Hence
  $\int\varphi^\rho\sigma\le\rho K\|f\|^q_{L^s(\sigma)}=\rho K\big(\int\varphi^\rho\sigma\big)^{q/s}$.
* *Conclusion.* The integral is finite, and $1-q/s=1/\rho$, so $\|\varphi\|_{L^\rho(\sigma)}\le\rho K$. ∎

**Lemma 4.5.**

* (a) **($T_0$.)** For $f\in L^p(w)$ and $g\in L^{p'}(v)$:
  $\sum_{I\in\mathcal D}|p_Iq_I|\,|I|\,\langle|f|w\rangle_I\langle|g|v\rangle_I\le K_0\|f\|_{L^p(w)}\|g\|_{L^{p'}(v)}$, with
  $K_0:=C_T(p)\max(C_{B4}^{1/p},C_{B5}^{1/p'})$. Consequently
  $\|\sum_{I\in\mathcal A}|p_Iq_I|\langle|f|w\rangle_I\chi_I\|_{L^p(v)}\le K_0\|f\|_{L^p(w)}$ and $\|\Sigma_4\|_{L^p(v)}\le\frac14K_0\|f\|_{L^p(w)}$.
* (b) **(Quadratic paraproduct, $p>2$.)** For $f\in L^p(w)$:
$$\Big\|\Big(\sum_{I\in\mathcal D}|\Delta_Iw|^2(\langle f\rangle^w_I)^2\chi_I\Big)^{1/2}\Big\|_{L^p(v)}\le K_{\rm par}\|f\|_{L^p(w)},\quad
K_{\rm par}:=C_T(p/2)^{1/2}\max\big(C_{B2}^{1/p},\,2C_{LT}^{(p-2)/(2p)}\big).$$

*Proof.*
* (a) Apply [Tr] with $r=p$, $\mu=w$, $\nu=v$, $\alpha_I=|p_Iq_I|/|I|$, to $|f|$ and $|g|$. Then $\alpha_Iw(I)=|p_Iq_I|\langle w\rangle_I$ and
  $\alpha_Iv(I)=|p_Iq_I|\langle v\rangle_I$, so the testing conditions (ii) are exactly (B4) and (B5). The consequences follow by
  duality.
* (b) By Cauchy–Schwarz, $(\langle f\rangle^w_I)^2\le\langle f^2\rangle^w_I$, so
  $\sum|\Delta_Iw|^2(\langle f\rangle^w_I)^2\chi_I\le T_\tau(f^2w)$ with $\tau_I=|\Delta_Iw|^2/\langle w\rangle_I$. Apply [Tr] with
  $r=p/2>1$:
  * $\tau_I\langle w\rangle_I=|\Delta_Iw|^2$, so $\mathfrak T=C_{B2}$;
  * $\tau_I\langle v\rangle_I=|\Delta_Iw|^2\langle v\rangle_I/\langle w\rangle_I$ and $r'=p/(p-2)$, so $\mathfrak T_*=4^{p/(p-2)}C_{LT}$;
  * hence $\|T_\tau(f^2w)\|_{L^{p/2}(v)}\le C_T(p/2)\max(C_{B2}^{2/p},4C_{LT}^{(p-2)/p})\|f\|^2_{L^p(w)}$.

  Finally use $\|(\cdot)^{1/2}\|_{L^p}=\|\cdot\|^{1/2}_{L^{p/2}}$. ∎

---

## 5. Theorem B

**Proposition 5.1 ((A1) $\Rightarrow$ (B1), (B2), (B4)).** The following bounds hold:
$$C_{B1}\le2^pC_{A1},\qquad C_{B2}\le2^pA_p^{-p}C_{A1},\qquad C_{B4}^{1/p}\le4\big(C_{A1}^{1/p}+\beta_pC_{B2}^{1/p}\big)\le4\big(1+2\beta_p/A_p\big)C_{A1}^{1/p}.$$

*Proof.*
* *(B1).* Take $\mathcal A=\{J^{(1)}\}$, the parent of $J$. On $J$, (1.1) gives
  $|T^{\mathcal A}_\sigma(\chi_Jw)|=\frac12|\Delta_{J^{(1)}}(\chi_Jw)|=\frac12\langle w\rangle_J$. So
  $2^{-p}\langle w\rangle_J^pv(J)\le C_{A1}w(J)$, that is, $\langle v\rangle_J\langle w\rangle_J^{p-1}\le2^pC_{A1}$.
* *(B2).* Let $\mathcal A\subseteq\mathcal D(J)$ be finite. For $I\subseteq J$, $\Delta_I(\chi_Jw)=\Delta_Iw$, so on $J$:
  $T^{\mathcal A}_\sigma(\chi_Jw)=\sum_{\mathcal A}\sigma_I\frac12\Delta_Iw\,\varepsilon_I$. Average over $\sigma\in\{\pm1\}^{\mathcal A}$ and
  apply [Kh] pointwise ($|\varepsilon_I|=\chi_I$):
  $A_p^p2^{-p}\int_J(\sum_{\mathcal A}|\Delta_Iw|^2\chi_I)^{p/2}v\le C_{A1}w(J)$. Let $\mathcal A\uparrow\mathcal D(J)$.
* *(B4).* With the same $\mathcal A$, Lemma 3.2(i) for $f=\chi_J$ gives $D^w_I\chi_J=0$ and $\langle\chi_J\rangle^w_I=1$ for $I\subseteq J$.
  Hence on $J$:
$$T^{\mathcal A}_\sigma(\chi_Jw)=\tfrac12\sum_{\mathcal A}\sigma_I\Delta_Iw\,\varepsilon^v_I+\tfrac14\sum_{\mathcal A}\sigma_Ip_Iq_I\langle w\rangle_I\chi_I. \tag{5.1}$$
  Choose $\sigma_I=\operatorname{sgn}(p_Iq_I)$. Then (5.1), the triangle inequality, Lemma 4.1 ($\mu=v$, $c_I=\frac12\sigma_I\Delta_Iw$) and
  (B2) give
  $\frac14\|\sum_{\mathcal A}|p_Iq_I|\langle w\rangle_I\chi_I\|_{L^p(v)}\le(C_{A1}w(J))^{1/p}+\beta_p(C_{B2}w(J))^{1/p}$. Let
  $\mathcal A\uparrow\mathcal D(J)$, and finally insert $C_{B2}^{1/p}\le2A_p^{-1}C_{A1}^{1/p}$. ∎

**Proposition 5.2 ((B1), (B2), (B4) $\Rightarrow$ (A1)).** $C_{A1}^{1/p}\le C_{B1}^{1/p}+\beta_pC_{B2}^{1/p}+\frac14C_{B4}^{1/p}$.

*Proof.* Fix $J$, a finite $\mathcal A$ and $\sigma$. Every $I\in\mathcal A$ with $(\chi_Jw,h_I)\ne0$ satisfies $I\subseteq J$ or
$I\supsetneq J$.
* *Ancestors.* For $I=J^{(k)}$, $k\ge1$, the function $(\chi_Jw,h_I)h_I$ is constant on $J$, with modulus
  $\frac12\cdot2^{1-k}\langle w\rangle_J$. So these terms add up on $J$ to a constant $c$ with $|c|\le\langle w\rangle_J$, and
  $\int_J|c|^pv\le\langle w\rangle_J^pv(J)\le C_{B1}w(J)$.
* *Subintervals.* The terms with $I\subseteq J$ are given by (5.1) restricted to $\mathcal A\cap\mathcal D(J)$. Lemma 4.1 and (B2)
  bound the first sum by $\beta_p(C_{B2}w(J))^{1/p}$, and (B4) bounds the second by $\frac14(C_{B4}w(J))^{1/p}$.

Minkowski's inequality finishes the proof. ∎

**Proof of Theorem B.** By Propositions 5.1–5.2, (A1) $\iff$ (B1)+(B2)+(B4), with constants depending only on $p$. By the swap of
§1.2, (A2) $\iff$ (B1)+(B3)+(B5), with:
* $C_{B1}\le2^pC_{A2}^{p-1}$, $C_{B3}\le2^{p'}A_{p'}^{-p'}C_{A2}$ and $C_{B5}^{1/p'}\le4(1+2\beta_p/A_{p'})C_{A2}^{1/p'}$;
* $C_{A2}^{1/p'}\le C_{B1}^{1/p}+\beta_pC_{B3}^{1/p'}+\frac14C_{B5}^{1/p'}$.

Here $(\langle w\rangle\langle v\rangle^{p'-1})^{p-1}=\langle v\rangle\langle w\rangle^{p-1}$ and $p'(p-1)=p$. Hence $(a_p)\iff(b_p)$.
Trivially (E$_p$) $\Rightarrow(a_p)$, with $C_{A1}\le\mathfrak N^p$ (test $f=\chi_J$ and restrict the integral to $J$) and
$C_{A2}\le\mathfrak N^{p'}$ (by (1.2)). ∎

---

## 6. Theorem C ($p>2$)

### 6.1 Upper bound

Fix a finite $\mathcal A$, $\sigma$ and $f\in L^p(w)$. By Lemma 3.2(i), $\|T^{\mathcal A}_\sigma(fw)\|_{L^p(v)}\le\sum_{i=1}^4\|\Sigma_i\|_{L^p(v)}$.

* **$\Sigma_1$.**
  1. By Lemma 4.1 ($\mu=v$), $\|\Sigma_1\|\le\beta_p\|(\sum_{\mathcal A}(\lambda^w_ID^w_If)^2\chi_I)^{1/2}\|_{L^p(v)}$.
  2. By Lemma 3.1(d), $\sum_{\mathcal A}(\lambda^w_ID^w_If)^2\chi_I=4\sum_{Q\in\mathrm{ch}(\mathcal A)}(a_Q\langle w\rangle_Q)^2\chi_Q$, where
     for $Q\in\mathrm{ch}(I)$, $a_Q$ is the constant value of $|d^w_If|$ on $Q$. Distinct $I$ have distinct children, and
     $\sum_{Q\in\mathrm{ch}(\mathcal A)}a_Q^2\chi_Q=\sum_{I\in\mathcal A}|d^w_If|^2$.
  3. By the definition of $[w,v]_{p,p}$ and Lemma 4.1 ($\mu=w$):
     $\|\Sigma_1\|\le2\beta_p[w,v]_{p,p}\|(\sum_{\mathcal A}|d^w_If|^2)^{1/2}\|_{L^p(w)}\le4\beta_p^2[w,v]_{p,p}\|f\|_{L^p(w)}$.
* **$\Sigma_2$.** By Lemma 4.1 and Lemma 4.5(b),
  $\|\Sigma_2\|\le\beta_p\|(\sum|\Delta_Iw|^2(\langle f\rangle^w_I)^2\chi_I)^{1/2}\|_{L^p(v)}\le\beta_pK_{\rm par}\|f\|$.
* **$\Sigma_3$.** By duality and Lemma 3.2(ii),
  $\|\Sigma_3\|_{L^p(v)}=\sup_{\|g\|_{L^{p'}(v)}\le1}|\int fw\,\Sigma_2^*(g)|\le\|f\|_{L^p(w)}\sup_g\|\Sigma_2^*(g)\|_{L^{p'}(w)}$. Next apply
  Lemma 4.1 ($\mu=w$, $s=p'$) and Lemma 4.3 ($s=p'\le2$, $\sigma=v$, $\omega=w$, $a_I=|\Delta_Iv|$, $A=C_{B3}$, $s'=p$):
$$\|\Sigma_2^*(g)\|_{L^{p'}(w)}\le\beta_p\Big\|\Big(\sum|\Delta_Iv|^2(\langle g\rangle^v_I)^2\chi_I\Big)^{1/2}\Big\|_{L^{p'}(w)}\le2^{1+1/p'}p\,\beta_p\,C_{B3}^{1/p'}\|g\|_{L^{p'}(v)} .$$
* **$\Sigma_4$.** By Lemma 4.5(a), $\|\Sigma_4\|\le\frac14K_0\|f\|$.

Hence
$$\mathfrak N\le4\beta_p^2[w,v]_{p,p}+\beta_pC_T(p/2)^{1/2}\big(C_{B2}^{1/p}+2C_{LT}^{(p-2)/(2p)}\big)+2^{1+1/p'}p\,\beta_pC_{B3}^{1/p'}
+\tfrac14C_T(p)\big(C_{B4}^{1/p}+C_{B5}^{1/p'}\big). \tag{6.1}$$
The estimates for $\Sigma_1,\Sigma_3,\Sigma_4$ do not use $C_{B2}$ or $C_{LT}$; this is used in 6.2.

### 6.2 Lower bound

Assume $\mathfrak N<\infty$. Recall $A_p=1$ and $A_{p'}\ge2^{-1/2}$.

* **(L1)** By Lemma 4.2(b), $[w,v]_{p,p}\le2B_p\mathfrak N$.
* **(L2)** $C_{A1}\le\mathfrak N^p$ and $C_{A2}\le\mathfrak N^{p'}$. Proposition 5.1 and its swap give:
  * $C_{B2}^{1/p}\le2\mathfrak N$ and $C_{B3}^{1/p'}\le2\sqrt2\,\mathfrak N$;
  * $C_{B4}^{1/p}\le4(1+2\beta_p)\mathfrak N$ and $C_{B5}^{1/p'}\le4(1+2\sqrt2\beta_p)\mathfrak N$.

  Hence $K_0\le4C_T(p)(1+2\sqrt2\beta_p)\mathfrak N$.
* **(L3) $C_{LT}$.**
  1. *Bound on $\Sigma_2$.* For $f\in L^p(w)$, Lemma 3.2(i) gives $\Sigma_2=T^{\mathcal A}_\sigma(fw)-\Sigma_1-\Sigma_3-\Sigma_4$. By the
     $\Sigma_1,\Sigma_3,\Sigma_4$ parts of 6.1 together with (L1) and (L2), $\|\Sigma_2\|_{L^p(v)}\le K_1\mathfrak N\|f\|_{L^p(w)}$, where
     $K_1=1+8\beta_p^2B_p+2^{5/2+1/p'}p\,\beta_p+C_T(p)(1+2\sqrt2\beta_p)$.
  2. *Degenerate square function.* The lower inequality of Lemma 4.1, with $c_I=\frac12\sigma_I\Delta_Iw\langle f\rangle^w_I$, gives
     $\|(\sum_{\mathcal A}|\Delta_Iw|^2(\langle f\rangle^w_I)^2|\varepsilon^v_I|^2)^{1/2}\|_{L^p(v)}\le2\beta_pK_1\mathfrak N\|f\|$.
  3. *Full quadratic estimate (Q).* By (3.1) with $\mu=v$, by $p_I^2|\Delta_Iw|^2(\langle f\rangle^w_I)^2=(p_Iq_I\langle fw\rangle_I)^2$, and by
     $\ell^2\le\ell^1$:
$$\Big(\sum_{\mathcal A}|\Delta_Iw|^2(\langle f\rangle^w_I)^2\chi_I\Big)^{1/2}\le\sqrt2\Big(\sum_{\mathcal A}|\Delta_Iw|^2(\langle f\rangle^w_I)^2|\varepsilon^v_I|^2\Big)^{1/2}+\tfrac1{\sqrt2}\sum_{\mathcal A}|p_Iq_I|\langle|f|w\rangle_I\chi_I .$$
     With Lemma 4.5(a) this yields
$$\Big\|\Big(\sum_{I\in\mathcal A}|\Delta_Iw|^2(\langle f\rangle^w_I)^2\chi_I\Big)^{1/2}\Big\|_{L^p(v)}\le K_2\,\mathfrak N\,\|f\|_{L^p(w)},\qquad K_2=2\sqrt2\beta_pK_1+2\sqrt2C_T(p)(1+2\sqrt2\beta_p). \tag{Q}$$
  4. *Carleson embedding.* Fix $J$, a finite $\mathcal A\subseteq\mathcal D(J)$, $h=v(J)^{-(p-2)/p}\chi_J$ (so
     $\|h\|_{L^{p/(p-2)}(v)}=1$) and $\mu_I=|\Delta_Iw|^2\int_Ihv$. For bounded $f\ge0$ with bounded support, Hölder's inequality
     with exponents $p/2$ and $p/(p-2)$, together with (Q), gives
     $\sum_{\mathcal A}\mu_I(\langle f\rangle^w_I)^2=\int(\sum_{\mathcal A}|\Delta_Iw|^2(\langle f\rangle^w_I)^2\chi_I)hv\le K_2^2\mathfrak N^2\|f\|^2_{L^p(w)}$.
  5. *Conclusion.* Lemma 4.4 ($\sigma=w$, $q=2$, $s=p$) gives
     $\|\sum_{\mathcal A}(\mu_I/w(I))\chi_I\|_{L^{p/(p-2)}(w)}\le\frac p{p-2}K_2^2\mathfrak N^2$, where
     $\mu_I/w(I)=v(J)^{-(p-2)/p}|\Delta_Iw|^2\langle v\rangle_I/\langle w\rangle_I$. Raise to the power $p/(p-2)$, let
     $\mathcal A\uparrow\mathcal D(J)$, and divide by $4^{p/(p-2)}v(J)$:
$$C_{LT}^{(p-2)/(2p)}\le\Big(\frac{p}{4(p-2)}\Big)^{1/2}K_2\,\mathfrak N .$$

(L1)–(L3) bound every term on the right of Theorem C by $c(p)\mathfrak N$. Together with (6.1) this proves Theorem C for $p>2$. ∎

### 6.3 The case $1<p<2$

By §1.2, $\mathfrak N(v,w,p)=\mathfrak N(w,v,p')$ with $p'>2$. Applying 6.1–6.2 to $(w,v,p')$ gives
$$\mathfrak N\approx_p[v,w]_{p',p'}+C_{B3}^{1/p'}+C_{B2}^{1/p}+C_{B5}^{1/p'}+C_{B4}^{1/p}+(C_{LT}^\sharp)^{(p'-2)/(2p')}.$$
* $[v,w]_{p',p'}$ is the best constant in
  $\|(\sum(a_Q\langle v\rangle_Q)^2\chi_Q)^{1/2}\|_{L^{p'}(w)}\le C\|(\sum a_Q^2\chi_Q)^{1/2}\|_{L^{p'}(v)}$.
* $C^\sharp_{LT}=\sup_J\frac1{w(J)}\int_J(\sum_{I\subseteq J}\frac14|\Delta_Iv|^2\frac{\langle w\rangle_I}{\langle v\rangle_I}\chi_I)^{p'/(p'-2)}v$.

This is the "dual statement"; nothing further needs proof.

### 6.4 Remarks

* (i) **Comparison with Lai–Treil.** Lemma 4.5(b) together with steps 3–5 of (L3) shows the following. For $p>2$, the estimate
  $\|(\sum|\Delta_Iw|^2\langle f\rangle_I^{w\,2}\chi_I)^{1/2}\|_{L^p(v)}\lesssim\|f\|_{L^p(w)}$ holds iff (B2) holds and
  $C_{LT}<\infty$. This is the special case $b_I=|\Delta_Iw|\chi_I$ (constant on $I$) of Lai–Treil, arXiv:1507.05570, Thm 1.9, whose
  condition (1.11) reads $4^{p/(p-2)}C_{LT}$ in our notation. In this special case Jensen's inequality reduces the problem to a
  classical positive dyadic operator. Lai–Treil need "shifted" positive operators because their $b_I$ may vary on the children.
* (ii) $\Sigma_2$ itself has the non-constant symbol $|\Delta_Iw|\,|\varepsilon^v_I|$, with
  $|\varepsilon^v_I|=\langle v\rangle_{I_\mp}/\langle v\rangle_I$ on $I_\pm$. Step 3 of (L3) is what lets one pass to the constant
  symbol, at the price of $T_0$. The correction term $\frac12p_I^2\chi_I$ in (3.1) matters only on a half where $|\varepsilon^v_I|$ is
  small, which forces $|p_I|$ close to $2$.
* (iii) (B1) is absent from Theorem C because $C_{B1}\le[w,v]^p_{p,p}$ (Lemma 4.2(c)).
* (iv) The necessity constant for $C_{LT}$ grows like $(p-2)^{-1/2}$ as $p\downarrow2$, and $C_T(p/2)$ in (6.1) also blows up. Both
  are harmless for "$\approx_p$" at fixed $p>2$. I did not check whether the blow-up is necessary.

---

## 7. Corollary (reduction)

Fix $p>2$. Write $\mathbf C=(C_{B1},\dots,C_{B5})$ and quantify over all admissible pairs with $\mathbf C$ finite. "(b$_p$) implies
(E$_p$) quantitatively" means: there is $\Phi:[0,\infty)^5\to[0,\infty)$ with $\mathfrak N\le\Phi(\mathbf C)$ for all such pairs.

* ($\Rightarrow$) By 6.2, $[w,v]_{p,p}\le2B_p\mathfrak N\le2B_p\Phi(\mathbf C)=:\Phi_1(\mathbf C)$ and
  $C_{LT}\le\big(\frac p{4(p-2)}\big)^{p/(p-2)}(K_2\Phi(\mathbf C))^{2p/(p-2)}=:\Phi_2(\mathbf C)$.
* ($\Leftarrow$) By (6.1),
  $\mathfrak N\le4\beta_p^2\Phi_1+\beta_pC_T(p/2)^{1/2}(C_{B2}^{1/p}+2\Phi_2^{(p-2)/(2p)})+2^{1+1/p'}p\beta_pC_{B3}^{1/p'}+\frac14C_T(p)(C_{B4}^{1/p}+C_{B5}^{1/p'})=:\Phi(\mathbf C)$.

So the corollary is a formal consequence of both directions of Theorem C. (The same holds verbatim for $1<p<2$ with the data of
§6.3.) ∎

---

## 8. Constants and their dependence on $p$

The ingredients are: $A_s,B_s$ (Khintchine), $\beta_s\le\sqrt2(s^*-1)\sqrt{\max(s,2)}$ (Burkholder), $C_T(r)$ (Treil), and
Doob's constant $s'$.

| Implication | Bound |
|---|---|
| (A1)⇒(B1) | $C_{B1}\le2^pC_{A1}$ |
| (A1)⇒(B2) | $C_{B2}\le2^pA_p^{-p}C_{A1}$ |
| (A1)⇒(B4) | $C_{B4}^{1/p}\le4(1+2\beta_p/A_p)C_{A1}^{1/p}$ |
| (A2)⇒(B1),(B3),(B5) | $C_{B1}\le2^pC_{A2}^{p-1}$, $C_{B3}\le2^{p'}A_{p'}^{-p'}C_{A2}$, $C_{B5}^{1/p'}\le4(1+2\beta_p/A_{p'})C_{A2}^{1/p'}$ |
| (b)⇒(A1) | $C_{A1}^{1/p}\le C_{B1}^{1/p}+\beta_pC_{B2}^{1/p}+\frac14C_{B4}^{1/p}$ |
| (b)⇒(A2) | $C_{A2}^{1/p'}\le C_{B1}^{1/p}+\beta_pC_{B3}^{1/p'}+\frac14C_{B5}^{1/p'}$ |
| Theorem C, upper bound | (6.1) |
| Theorem C, lower bound | $[w,v]\le2B_p\mathfrak N$; $C_{B2}^{1/p}\le2\mathfrak N$; $C_{B3}^{1/p'}\le2\sqrt2\mathfrak N$; $C_{B4}^{1/p},C_{B5}^{1/p'}\le4(1+2\sqrt2\beta_p)\mathfrak N$; $C_{LT}^{(p-2)/(2p)}\le(\frac p{4(p-2)})^{1/2}K_2\mathfrak N$ |

All bounds are homogeneous under $(v,w)\mapsto(\lambda v,\kappa w)$: every side scales like $\lambda^{1/p}\kappa^{1/p'}$ after the
indicated powers. I checked this for each line as a consistency test.

---

## 9. Numerical sanity checks (evidence only, not part of the proofs)

Script: `/tmp/blind_code/check_identities.py`, scratch, not saved in the repository.
* *Setup.* 300 random pairs and functions, piecewise constant on dyadic intervals of $[0,1)$ of depth 2–6, from three families
  (uniform, log-normal with large spread, and nearly singular $v$ with $w\approx v^{-1}$). Random signs.
* *Checks (floating point):*
  * Lemma 3.1(a)–(d);
  * the pointwise decomposition $T^{\mathcal A}_\sigma(fw)=\Sigma_1+\dots+\Sigma_4$;
  * the bilinear identity $B=B_1+\dots+B_4$ and the representations $B_i=\int\Sigma_igv$;
  * the inequality (3.1).
* *Result.* The maximal scaled discrepancy was $\le3\cdot10^{-15}$. The maximum of $\chi_I-2|\varepsilon^v_I|^2-\frac12p_I^2$ was
  $\le0$ (up to $10^{-11}$). No check failed.

A second script, `/tmp/blind_code/check_lemmas.py`, covers 400 random trees each of depth 2–7, with log-normal weights and Cauchy
data.
* Lemma 4.3: the ratio of the left side to $2^{1+1/s}s'A^{1/s}\|g\|$ never exceeded $0.18$.
* Lemma 4.4: the pointwise inequality $\varphi^\rho\le\rho\sum a_I\varphi^\uparrow(I)^{\rho-1}$ held everywhere (equality where
  only one interval is active). The chain $\int\varphi^\rho\sigma\le\rho\sum\mu_I(\langle f\rangle^\sigma_I)^q$ with
  $f=\varphi^{1/(s-q)}$ held with ratio $\le0.78$.

These checks test the algebra and the two embedding lemmas only. They say nothing about the external theorems [Bu], [Tr].

## 9a. Points a written proof must handle (for the coordinator's comparison step)

While reconstructing, I found three places where a natural shortcut is false. A written proof should be checked at these points.

1. **$\Sigma_1$.** The coefficient is $\lambda^w_ID^w_If$, not $\langle w\rangle_ID^w_If$, and one must use Lemma 3.1(d),
   $\lambda^w_I|D^w_If|=2\langle w\rangle_{I_\pm}|d^w_If|$ on $I_\pm$. The cruder bound
   $\|(\sum|D^w_If|^2\chi_I)^{1/2}\|_{L^p(w)}\lesssim\|f\|_{L^p(w)}$ is **false**. For example, $f=M\chi_{I_+}$ gives
   $\int_I|D^w_If|^pw=M^pw(I)$, while $\|f\|^p=M^pw(I_+)$, and $w(I)/w(I_+)$ can be arbitrarily large.
2. **Necessity of $C_{LT}$.** Burkholder's lower bound applied to $\Sigma_2$ gives only the degenerate square function with weights
   $|\varepsilon^v_I|^2=(\langle v\rangle_{I_\mp}/\langle v\rangle_I)^2$ on $I_\pm$, not (Q). The passage to (Q) needs (3.1) together
   with the boundedness of $T_0$, which is itself $\lesssim\mathfrak N$ through (B4), (B5) and Treil's theorem. A proof that claims
   (Q) directly "by Burkholder" has a gap there, although the gap is fixable as in step 3 of (L3).
3. **R-boundedness.** For $[w,v]_{p,p}\lesssim\mathfrak N$, the two children of one parent use the same Haar projection, so the
   R-boundedness estimate must allow repeated indices (Lemma 4.2(a) does). Treating only distinct projections needs a split into
   left and right children, which costs a factor of at most $2^{1/2}$.

Two further points are not pitfalls but must be right. First, the positive-operator theorem must be the version with *local*
testing (sums over $I\subseteq J$, integrals over $J$); Treil's Theorem 2.1 is of that form. Second, the $\Sigma_3$ term for $p>2$
uses an embedding at exponent $p'<2$, which needs only (B3). At exponent $>2$ the analogous embedding needs an extra adjoint
condition (Lai–Treil).

---

## 10. Verdicts (level 1)

* **Theorem B — VALID.** Reconstructed with explicit constants (§5). (A1) is equivalent to (B1)+(B2)+(B4), and (A2) to
  (B1)+(B3)+(B5). The tools are the identity (5.1), Burkholder's inequality and Khintchine's inequality.
* **Theorem C — VALID** for $p>2$ (§6.1–6.2), and for $1<p<2$ in the stated dual form (§6.3).
  * Upper bound: Burkholder, the quadratic $A_p$ constant, Treil's theorem at exponents $p$ and $p/2$, and a stopping-time quadratic
    embedding at exponent $p'\le2$.
  * Lower bound: R-boundedness of the Haar projections, Theorem B, and the chain: $\Sigma_2$ bounded $\Rightarrow$ degenerate
    square function $\Rightarrow$ (Q) via (3.1) and $T_0$ $\Rightarrow$ $C_{LT}$ via the Carleson-embedding necessity with exponents
    $(2,p)$.
* **Corollary — VALID**, as a formal consequence of Theorem C (§7).

No missing step was found. The cited external results are [Kh], [Bu], [Do] and [Tr], with hypotheses as stated in §2; all are
satisfied (Radon measures $w\,dx$, $v\,dx$; finite martingales on $(J,\mu\,dx/\mu(J))$). One reading convention is needed: the
operator conditions are a priori bounds on finite truncations (§1.1), which is equivalent to the usual reading. The claims do not
decide whether $(b_p)$ alone implies (E$_p$). By the corollary, that question is exactly whether (M1) and (M2) hold.
