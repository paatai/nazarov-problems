# Blind reconstruction A — `bonnesen-klee-uniqueness` (N109)

**Level reached: 1.**

Read: `targets/ROLES.md`; `targets/bonnesen-klee-uniqueness/blind_statements_A.md`; `problems/N109-…/problem.tex` up to "Our progress"
(that section says "No progress yet"); and, for the verified tools, `targets/bonnesen-constant-sections/AUDIT.md` and
`targets/bonnesen-constant-sections/blind_reconstruction_A.md`. **Not opened:** `constructor_A.md`, `NOTE.md`, any audit of this target, and `code_A/`.
So there is no comparison with the written proof; the verdicts come from the reconstruction alone. Code and outputs are in `code_blind_A/`
(run at `nice -n 10`, at most 2 threads).

## Summary of verdicts

| | verdict | extra hypotheses / remarks |
|---|---|---|
| R1 | **[proved]** | None. $\beta_{1,l}=\beta_{k,1}=0$ for every $k,l$. |
| R2 | **[proved]** | None. Main step: $V_\varphi-V_\psi=B(\varphi-\psi,\varphi+\psi)$, and $B$ has no zero divisors on odd polynomials modulo $H_1$ (Lemma 2.2). This settles all cross terms, the $H_1$ ambiguity and the sign at once. |
| R3 | **[proved]** | None; $\varepsilon_L$ is not explicit. One ingredient goes beyond the verified tools, and I prove it here: $f\mapsto M_{K_f}$ is $C^3$ on a ball of $\mathcal P_L$ (Lemma 3.3). Combined with the evenness of the cubic remainder $E$, it gives $\lvert E(f_1)-E(f_2)\rvert\lesssim\varepsilon\Vert a\Vert\Vert b\Vert$, with $a,b$ the sum and difference of the odd parts. The $\pm$ ambiguity is handled by the product $\Vert a\Vert\Vert b\Vert$, not by a sign choice. |
| R4 | **[proved]** | None. In fact one sign works on the whole interval on which the hypotheses hold, not only for small $s$. |
| R5 | **[proved]** | None. Only $M_{K_2}=M_{K_1}$ and $P_{K_2}=P_{K_1}$ on the great sphere $S^{d-1}\cap e^\perp$ are used. Additional conclusion: $K_2\vert e^\perp$ has constant width. In (b), "body of revolution" is read as "a translate is a body of revolution about $\ell$". The equivalence also holds for an arbitrary axis (5.6). |
| R6 | **[proved]** | None. Valid in every $d\ge2$; only the values at $u_0$ are used. |

Dependencies: R2 relies on R1 and Lemmas 2.1–2.2; R3 relies on R1, Lemma 2.2 and the tools T1–T2; R4 relies on R3; R5 relies on R6 and Lemma 5.1.

---

## 0. Conventions, tools, standard facts

$C_u=S^2\cap u^\perp$, with arc length $ds$ and $|C_u|=2\pi$. For $g\in C^1(S^2)$ and $v\in C_u$, $\partial_ug(v)=\langle\nabla_Sg(v),u\rangle$ and $\partial_\tau g(v)=\langle\nabla_Sg(v),\tau\rangle$, where $\tau$
is the unit tangent of $C_u$ at $v$. $Rg(u)=\int_{C_u}g\,ds$. $\sigma g=g(-\,\cdot)$, $g_{\rm e}=\frac12(g+\sigma g)$, $g_{\rm o}=\frac12(g-\sigma g)$. $\pi_k$ is the $L^2$ projection onto
$H_k$. $\Vert\cdot\Vert$ is the $L^2(S^2)$ norm, $\Vert\cdot\Vert_\infty$ the sup norm, $\Vert g\Vert_{C^1}=\max(\Vert g\Vert_\infty,\Vert\nabla_Sg\Vert_\infty)$; $\Vert g\Vert_{C^2}$ as in N110 (sup norms of $\bar g,\nabla\bar g,\nabla^2\bar g$ on
$S^2$, where $\bar g(x)=g(x/|x|)$). Further,
$$V_g(u)=\int_{C_u}(\partial_ug-m_u)^2ds,\quad m_u=\tfrac1{2\pi}\int_{C_u}\partial_ug\,ds,\qquad B(g_1,g_2)(u)=\int_{C_u}\partial_ug_1\,\partial_ug_2\,ds-\tfrac1{2\pi}\int_{C_u}\partial_ug_1\,ds\int_{C_u}\partial_ug_2\,ds,$$
so $B$ is the symmetric bilinear form with $B(g,g)=V_g$. Also $\tilde Q(g_1,g_2)(u)=\int_{C_u}(g_1g_2-\partial_\tau g_1\partial_\tau g_2)\,ds$ and $Q(g)=\tilde Q(g,g)$. Both satisfy
$|B(g_1,g_2)(u)|,|\tilde Q(g_1,g_2)(u)|\le4\pi\Vert g_1\Vert_{C^1}\Vert g_2\Vert_{C^1}$. When $h(x)=|x|(1+\bar f(x))$ is a support function, $K_f$ denotes its body. $W_{\rm o}=\bigoplus_{3\le k\le L,\ k\ \rm odd}H_k$.

**Verified tools** (N110, `AUDIT.md`, "Coordinator's verdict"; numbering of N110 `blind_reconstruction_A.md`):
- **T1** (defect, N110 Prop. 3.4). There are absolute constants $\varepsilon_0,C_0$ such that, if $\Vert f\Vert_{C^2}\le\varepsilon\le\varepsilon_0$, then $1+f$ is the support function of a convex body $K_f$ with
  $(1-\varepsilon)B\subset K_f\subset(1+\varepsilon)B$, and $\sup_u|P_{K_f}(u)-M_{K_f}(u)-\frac12V_f(u)|\le C_0\varepsilon^3$. (Convexity is N110 3.1: $\nabla^2h(v)|_{v^\perp}=(1+f)I+\nabla^2\bar f|_{v^\perp}\ge(1-2\varepsilon)I$.)
- **T2** (the form $B$, N110 §4.2–4.3). (a) $B(\ell,\cdot)=0$ for $\ell\in H_1$. (b) For $\varphi\in H_k$, $\chi\in H_l$: $B(\varphi,\chi)\in\bigoplus_{j\le k+l}H_j$. (c) $\pi_{k+l}B(\varphi,\chi)=\beta_{k,l}\,\pi_{k+l}(\varphi\chi)$, where
  $\beta_{k,l}=2\pi kl[P_{k+l-2}(0)-P_{k-1}(0)P_{l-1}(0)]$. All three are re-checked numerically in §6, including $k\ne l$.
- T3 (mirror theorem) and T4 (finite-dimensional local theorem) are not used. R6 re-proves the mechanism of T3.

**Standard facts.**
- (F1) Funk–Hecke [Groemer, *Geometric Applications of Fourier Series and Spherical Harmonics*, §3.4; Gardner, *Geometric Tomography*, App. C]: $RY=2\pi P_n(0)Y$ for
  $Y\in H_n$, with $P_n(0)=0$ for odd $n$ and $P_{2j}(0)=(-1)^j\binom{2j}j4^{-j}$. Hence $R$ kills odd functions, and on even elements of $\mathcal P_L$ we have $\Vert Rg\Vert\ge\lambda_L\Vert g\Vert$ with
  $\lambda_L=2\pi\min_{2j\le L}\binom{2j}j4^{-j}>0$.
- (F2) Support functions [Schneider, *Convex Bodies*, 2nd ed., Thm 1.7.1, Thm 1.7.2, Cor. 1.7.3]. A body is determined by $h_K$; $h_{K+x}=h_K+\langle x,\cdot\rangle$; $h_{-K}=h_K\circ(-I)$;
  $h_{K|u^\perp}=h_K\circ\pi_u$, where $\pi_u$ is the orthogonal projection onto $u^\perp$; if $h_K$ is differentiable at $y\ne0$, then $F(K,y)=\{\nabla h_K(y)\}$. A convex function that is differentiable on an open set is $C^1$ there
  [Rockafellar, *Convex Analysis*, Thm 25.5]. $h_K$ is Lipschitz with constant $\max_{x\in K}|x|$.
- (F3) Planar area. If a planar convex body has a $C^2$ support function $p(\theta)$ (with respect to any interior origin), its area is $\frac12\int_0^{2\pi}(p^2-p'^2)d\theta$. Indeed the boundary is
  $x(\theta)=pe+p'e'$, $x'=(p+p'')e'$, and $\frac12\int\det(x,x')=\frac12\int p(p+p'')$; then integrate by parts.
- (F4) Fischer decomposition [Axler–Bourdon–Ramey, *Harmonic Function Theory*, Ch. 5], over $\mathbb R$ and over $\mathbb C$: $\mathcal P_n=\mathcal H_n\oplus q\mathcal P_{n-2}$, with
  $q=|x|^2$. The restriction of $\mathcal P_n$ to $S^2$ lies in $\bigoplus_{j\le n,\,j\equiv n\,(2)}H_j$, and $\pi_n(p|_{S^2})$ is the restriction of the $\mathcal H_n$-component of $p$.
- (F5) On the finite-dimensional space $\mathcal P_L$, $\Vert g\Vert_{C^j}\le C_{L,j}\Vert g\Vert$.

**0.1 Parity.** Let $g_1$ be even and $g_2$ odd, both $C^1$. Parametrize $C_u$ by $w(\theta)$, so that $w(\theta+\pi)=-w(\theta)$ and $\tau(\theta+\pi)=-\tau(\theta)$. Then
$\nabla_Sg_1(-v)=-\nabla_Sg_1(v)$ and $\nabla_Sg_2(-v)=\nabla_Sg_2(v)$. Consequently $\partial_ug_1$, $g_2$ and $\partial_\tau g_2$ are $\pi$-antiperiodic in $\theta$, while $g_1$, $\partial_\tau g_1$ and $\partial_ug_2$ are $\pi$-periodic.
Hence $\int_{C_u}\partial_ug_1=0$, $\int_{C_u}\partial_ug_1\partial_ug_2=0$, $\tilde Q(g_1,g_2)=0$ and $Rg_2=0$. So **$B(g_1,g_2)=0$, $V_g=V_{g_{\rm e}}+V_{g_{\rm o}}$, and
$Q(g)=Q(g_{\rm e})+Q(g_{\rm o})$.** Also $V_{\sigma g}=V_g$ (from the previous identity and $V_{-g_{\rm o}}=V_{g_{\rm o}}$), and $B(\cdot,\cdot)(-u)=B(\cdot,\cdot)(u)$ (because $C_{-u}=C_u$ and $\partial_{-u}=-\partial_u$).

**Lemma L** (linear algebra; re-proved). Let $n\ge3$, $G:S^{n-1}\to\mathbb R^n$ and $m:S^{n-1}\to\mathbb R$ satisfy $\langle G(w),u\rangle=m(u)$ for all orthonormal pairs $(w,u)$.
Then there is $z$ with $m=\langle z,\cdot\rangle$ and $G(w)-z\in\mathbb Rw$ for all $w$.
*Proof.* Put $\tilde m(x)=|x|m(x/|x|)$ and $\tilde m(0)=0$. For fixed $w$, $\tilde m=\langle G(w),\cdot\rangle$ on $w^\perp$. Given $x,y$, choose a unit $w\perp x,y$ (possible since $n\ge3$). Then
$\tilde m$ is additive and homogeneous on $\mathrm{span}(x,y)\subset w^\perp$, so $\tilde m$ is linear, say $\tilde m=\langle z,\cdot\rangle$. Then $\langle G(w)-z,u\rangle=0$ for all unit $u\perp w$. $\square$

---

## R1. $\beta_{k,l}\neq0$ with sign $(-1)^{(k+l-2)/2}$ for odd $k,l\ge3$; $\beta_{1,l}=\beta_{k,1}=0$

**Verdict: [proved].** Since $P_0(0)=1$, $\beta_{1,l}=2\pi l[P_{l-1}(0)-P_{l-1}(0)]=0$, and likewise $\beta_{k,1}=0$, for every $k,l\ge1$. Now let $k=2a+1$ and $l=2b+1$ with $a,b\ge1$.
Then $k+l-2=2(a+b)$, and (F1) gives
$$\beta_{k,l}=2\pi kl\,\frac{(-1)^{a+b}}{4^{a+b}}\Big[\tbinom{2a+2b}{a+b}-\tbinom{2a}a\tbinom{2b}b\Big].$$
By Vandermonde, $\binom{2a+2b}{a+b}=\sum_j\binom{2a}j\binom{2b}{a+b-j}$, with nonnegative terms. The term $j=a$ is $\binom{2a}a\binom{2b}b$, and the term $j=a-1$ is $\binom{2a}{a-1}\binom{2b}{b+1}>0$
because $a\ge1$ and $b+1\le2b$. So the bracket is positive and $\operatorname{sign}\beta_{k,l}=(-1)^{a+b}=(-1)^{(k+l-2)/2}$. $\square$
For example, $\beta_{3,3}=\frac{9\pi}4$ and $\beta_{3,5}=-\frac{15\pi}4$. The exact check over all 900 odd pairs $3\le k,l\le61$ is in `code_blind_A/check_R1_beta.txt`.

---

## 2. Two lemmas on $B$; R2

**Lemma 2.1 (null cone).** If $0\ne Y\in H_k$ and $0\ne Z\in H_l$, then $\pi_{k+l}(YZ)\ne0$.
*Proof.* Let $\Phi,\Psi$ be the harmonic homogeneous extensions. By (F4), $\Phi\Psi=\mathcal H+q\mathcal R$ with $\mathcal H\in\mathcal H_{k+l}$, and $\pi_{k+l}(YZ)=\mathcal H|_{S^2}$. If $\mathcal H=0$,
then $q\mid\Phi\Psi$ in $\mathbb C[x_1,x_2,x_3]$. The form $q$ has rank 3. A product of two linear forms has rank $\le2$, so $q$ is irreducible, hence prime in this UFD. Therefore $q\mid\Phi$, say.
Division by $q$ preserves real coefficients and homogeneity, so $\Phi\in\mathcal H_k\cap q\mathcal P_{k-2}=\{0\}$ (directness in (F4)). This is a contradiction. $\square$

**Lemma 2.2 (no zero divisors).** Let $a,b$ be odd spherical polynomials with $a,b\notin H_1$, and let $k,l$ be their top degrees, so $k,l\ge3$ are odd. Then
$\pi_{k+l}B(a,b)=\beta_{k,l}\,\pi_{k+l}(a_kb_l)\ne0$. In particular, **$B(a,b)\equiv0$ for odd polynomials $a,b$ implies $a\in H_1$ or $b\in H_1$.**
*Proof.* $B(a,b)=\sum_{i,j}B(a_i,b_j)$. By T2(b), $B(a_i,b_j)\in\bigoplus_{m\le i+j}H_m$, and $i+j<k+l$ unless $(i,j)=(k,l)$. So $\pi_{k+l}B(a,b)=\pi_{k+l}B(a_k,b_l)$,
which equals $\beta_{k,l}\pi_{k+l}(a_kb_l)$ by T2(c). This is nonzero by R1 and Lemma 2.1. If $a\in H_1$ (or $b\in H_1$), then $B(a,b)=0$ by T2(a). $\square$

**Corollary 2.3 (quantitative form).** For $L\ge3$, $c_L:=\min\{\Vert B(a,b)\Vert_\infty:\ a,b\in W_{\rm o},\ \Vert a\Vert=\Vert b\Vert=1\}>0$, and $\Vert B(a,b)\Vert_\infty\ge c_L\Vert a\Vert\,\Vert b\Vert$ on
$W_{\rm o}\times W_{\rm o}$. Indeed $B$ is continuous on the finite-dimensional space, the product of unit spheres is compact, and Lemma 2.2 applies. (Numerically, in $L^2$ norm, $c_3\approx1.28$ and
$c_5\approx0.25$; see §6.)

### R2. **Verdict: [proved].** No extra hypothesis.
Let $\varphi,\psi$ be odd with finite expansions and $V_\varphi\equiv V_\psi$. Because $B$ is symmetric and bilinear,
$$0=V_\varphi-V_\psi=B(\varphi,\varphi)-B(\psi,\psi)=B(\varphi-\psi,\ \varphi+\psi).$$
Both factors are odd polynomials. By Lemma 2.2, $\varphi-\psi\in H_1$ or $\varphi+\psi\in H_1$, i.e. $\psi=\varphi$ or $\psi=-\varphi$ modulo $H_1$. $\square$

*How the three requested points are handled.* **Cross terms.** The factorization is an exact identity, and Lemma 2.2 retains every pair $(i,j)$; only the pair $(k,l)$ reaches degree $k+l$. **$H_1$.** By
T2(a) the $H_1$-components of $\varphi,\psi$ are invisible. They are genuinely undetermined, since they correspond to translations, and they drop out because $\beta_{1,\cdot}=0$. **Sign.** Lemma 2.2 makes one *whole* factor vanish
modulo $H_1$, so a single sign is chosen once, for all degrees. An equivalent descending induction runs as follows. Fix the sign at the top degree $L$, using $\pi_{2L}(\varphi_L^2)=\pi_{2L}(\psi_L^2)\Rightarrow\psi_L=\pm\varphi_L$ (Lemma 2.1 applied to
$(\varphi_L-\psi_L)(\varphi_L+\psi_L)$). Then, if the components above degree $m$ already agree, the degree-$(L+m)$ part of $B(\varphi-\psi,\varphi+\psi)$ is $2\beta_{m,L}\pi_{L+m}((\varphi_m-\psi_m)\varphi_L)$, which
forces $\psi_m=\varphi_m$ for $m\ge3$. At $m=1$ the coefficient $\beta_{1,L}$ vanishes.

---

## R3. Finite-dimensional local uniqueness

**Verdict: [proved].** No extra hypothesis; $\varepsilon_L$ is obtained from the constants below and is not explicit.

### 3.1 Normalization
If $h_{K_i-o_i}=1+f_i$, replace $K_i$ by $K_i-o_i$; the conclusion is invariant. Translating further by the $H_1$-part of $f_i$ (F2) changes $f_i$ into
$f_i-\pi_1f_i$, which does not increase the $L^2$ norm. It leaves $M,P$ and the conclusion unchanged. **So assume $f_1,f_2\in\mathcal P_L\ominus H_1$** and set $\varepsilon:=\max_i\Vert f_i\Vert$.
Write $f_i=f_{i\rm e}+\varphi_i$ with $\varphi_i\in W_{\rm o}$, and put
$$d_{\rm e}=f_{1\rm e}-f_{2\rm e},\qquad a=\varphi_1+\varphi_2,\qquad b=\varphi_1-\varphi_2\qquad(\Vert f_{i\rm e}\Vert,\Vert\varphi_i\Vert\le\varepsilon).$$
Since $h_{-K}=\sigma h_K$, the goal is to show **$d_{\rm e}=0$ and ($a=0$ or $b=0$)**. Then $f_2=f_1$, so $K_2=K_1$, or $f_2=\sigma f_1$, so $K_2=-K_1$, in the normalized
position; in the original position $K_2=\pm K_1+x$. Let $\Gamma=4\pi C_{L,1}^2$, so that $\Vert B(x,y)\Vert_\infty,\Vert\tilde Q(x,y)\Vert_\infty\le\Gamma\Vert x\Vert\Vert y\Vert$ on $\mathcal P_L$. Let $r_0>0$ satisfy $C_{L,2}r_0\le\min(\varepsilon_0,\frac18)$;
then every $f\in\mathcal P_L$ with $\Vert f\Vert<r_0$ defines a body $K_f$ (T1).

### 3.2 Lemma (exact projection formula)
For $\Vert f\Vert<r_0$: $P_{K_f}=\pi+Rf_{\rm e}+\frac12Q(f_{\rm e})+\frac12Q(f_{\rm o})$.
*Proof.* $K_f|u^\perp$ has support function $h|_{u^\perp}$, which is $C^\infty$ on $C_u$ (F2). By (F3), $P_{K_f}(u)=\frac12\int_{C_u}((1+f)^2-(\partial_\tau f)^2)=\pi+Rf+\frac12Q(f)$.
Finally $Rf=Rf_{\rm e}$ and $Q(f)=Q(f_{\rm e})+Q(f_{\rm o})$ by (F1) and 0.1. $\square$

### 3.3 Lemma (smoothness of $M$ on $\mathcal P_L$)
There are $r_1\in(0,r_0)$ and $C_3<\infty$, depending on $L$, such that for each $u\in S^2$ the map $f\mapsto M_{K_f}(u)$ is $C^3$ on $\mathcal U=\{f\in\mathcal P_L:\Vert f\Vert<r_1\}$, and
$|D_f^3M_{K_f}(u)[g_1,g_2,g_3]|\le C_3\Vert g_1\Vert\Vert g_2\Vert\Vert g_3\Vert$ for all $f\in\mathcal U$ and $u\in S^2$.

*Proof.* (a) In a basis of $\mathcal P_L$ made of restrictions of polynomials, $H(f,x):=|x|(1+f(x/|x|))$ is $C^\infty$ on $\mathcal P_L\times(\mathbb R^3\setminus0)$. For $R\in SO(3)$ put $u=Re_3$,
$w(\theta)=R(\cos\theta,\sin\theta,0)^T$, $\tau=w'$, and $g(f,R,t,\theta,s)=H(f,w(\theta)+su)-st$.

(b) Let $\Vert f\Vert<r_0$ and $|t|<\frac12$. Decompose $u$ along $v=(w+su)/|w+su|$; the tangential part has length $(1+s^2)^{-1/2}$. Hence
$\partial_s^2g=\langle\nabla^2H(w+su)u,u\rangle\ge\frac34(1+s^2)^{-3/2}>0$. Also $g/|s|\to H(f,\pm u)\mp t\ge\frac78-\frac12>0$ as $s\to\pm\infty$. So $s\mapsto g$ has a unique minimizer $s^*$.
It is the unique zero of $\partial_sg$, and it is nondegenerate. By the implicit function theorem and uniqueness, $s^*$ is $C^\infty$ in $(f,R,t,\theta)$.

(c) *Duality.* For $x\in L_t:=K_f\cap\{\langle x,u\rangle=t\}$ and every $s$, $\langle x,w\rangle=\langle x,w+su\rangle-st\le g(s)$. Conversely, $x^*=\nabla_xH(f,w+s^*u)$ lies in $K_f$ (F2). It satisfies
$\langle x^*,u\rangle=t$ (from $\partial_sg=0$) and $\langle x^*,w\rangle=g(s^*)$ (Euler). So $p:=g|_{s=s^*}$ is the support function of $L_t-tu\subset u^\perp$ in direction $w(\theta)$, and
$\partial_\theta p=\partial_\theta g|_{s^*}$. $L_t$ has interior points because $K_f\supset\frac78B$. By (F3), $A(f,R,t):=\frac12\int_0^{2\pi}(p^2-(\partial_\theta p)^2)d\theta=\mathrm{area}(L_t)$, and $A$ is
$C^\infty$ (differentiation under the integral sign).

(d) $A(0,R,t)=\pi(1-t^2)$, so $\partial_t^2A(0,\cdot,\cdot)=-2\pi$. By continuity and compactness of $SO(3)\times[-\frac14,\frac14]$, there is $r_2\in(0,r_0)$ with $\partial_t^2A\le-\pi$ on
$\{\Vert f\Vert\le r_2\}\times SO(3)\times[-\frac14,\frac14]$.

(e) Take $r_1\le r_2$ with $C_{L,0}r_1<\frac1{64}$, and put $\eta=\Vert f\Vert_\infty$. If $|t|\ge\frac14$, then $\mathrm{area}(L_t)\le\pi((1+\eta)^2-\frac1{16})<\pi(1-\eta)^2\le\mathrm{area}(L_0)$, since
$4\eta<\frac1{16}$. So $M_{K_f}(u)=\max_{|t|\le1/4}A$. By strict concavity the maximum is attained at a unique interior point $t^*(f,R)$, the nondegenerate zero of $\partial_tA$. By the implicit function theorem $t^*$ is $C^\infty$, and so is
$M_{K_f}(u)=A(f,R,t^*(f,R))$.

(f) $D_f^3$ of this function is continuous in $(f,R)$. Shrink $r_1$ to $r_1/2$ and use compactness of $\{\Vert f\Vert\le r_1/2\}\times SO(3)$; every $u$ equals $Re_3$ for some $R$. $\square$

### 3.4 Lemma (the cubic remainder)
Let $E(f):=M_{K_f}-P_{K_f}+\frac12V_f$ for $f\in\mathcal U$. Then, uniformly in $u$:
(i) $E(\sigma f)=E(f)$; (ii) $\Vert D^2E(f)\Vert\le C_3\Vert f\Vert$; (iii) $\Vert DE(f)\Vert\le\frac12C_3\Vert f\Vert^2$. Operator norms are taken with respect to $\Vert\cdot\Vert$ on $\mathcal P_L$.
*Proof.* (i) $K_{\sigma f}=-K_f$ by (F2); $M_{-K}=M_K$ and $P_{-K}=P_K$; and $V_{\sigma f}=V_f$ by 0.1. (ii)–(iii) For fixed $u$, $P_{K_f}(u)$ and $V_f(u)$ are quadratic polynomials in $f$, so
$D^3E=D^3M$, which is bounded by $C_3$ (Lemma 3.3). By T1 and (F5), $|E(f)(u)|\le C_0C_{L,2}^3\Vert f\Vert^3$. For fixed $g$, the $C^3$ function $e(s)=E(sg)(u)$ is $O(|s|^3)$, so
$e(0)=e'(0)=e''(0)=0$. Polarizing gives $E(0)=0$, $DE(0)=0$ and $D^2E(0)=0$. Then $D^2E(f)=\int_0^1D^3E(sf)[f,\cdot,\cdot]ds$ and $DE(f)=\int_0^1D^2E(sf)[f,\cdot]ds$. $\square$

### 3.5 Lemma (difference of an even function)
Let $g$ be $C^2$ and even on a symmetric convex set containing the points used below, and let $x,y$ be given. Then
$|g(x)-g(y)|\le\frac12\sup\Vert D^2g\Vert\cdot\Vert x+y\Vert\,\Vert x-y\Vert$, where the sup is over $\{\frac{s(x+y)\pm t(x-y)}2:\ s,t\in[0,1]\}$.
*Proof.* Put $\alpha=x+y$, $\beta=x-y$ and $G(\alpha,\beta)=g(\frac{\alpha+\beta}2)-g(\frac{\alpha-\beta}2)$. Then $G(\alpha,0)=0$, and $G(0,\beta)=g(\beta/2)-g(-\beta/2)=0$ by evenness. Hence
$G(\alpha,\beta)=\int_0^1\!\int_0^1\partial_s\partial_tG(s\alpha,t\beta)\,ds\,dt$, and
$\partial_s\partial_tG(s\alpha,t\beta)=\frac14\big(D^2g(\tfrac{s\alpha+t\beta}2)+D^2g(\tfrac{s\alpha-t\beta}2)\big)[\alpha,\beta]$. $\square$

### 3.6 Proof of R3
Assume $3\varepsilon<r_1$ (so every point used below lies in $\mathcal U$) and $\sqrt{4\pi}\,\Gamma\varepsilon\le\lambda_L/2$.

*Projection equation.* By Lemma 3.2 and $P_{K_1}=P_{K_2}$,
$$Rd_{\rm e}=\tfrac12\big(Q(f_{2\rm e})-Q(f_{1\rm e})\big)+\tfrac12\big(Q(\varphi_2)-Q(\varphi_1)\big)=-\tfrac12\tilde Q(d_{\rm e},f_{1\rm e}+f_{2\rm e})-\tfrac12\tilde Q(b,a).$$
By (F1), $\lambda_L\Vert d_{\rm e}\Vert\le\sqrt{4\pi}\cdot\frac12(2\Gamma\varepsilon\Vert d_{\rm e}\Vert+\Gamma\Vert a\Vert\Vert b\Vert)$. Hence
$$\Vert d_{\rm e}\Vert\le K_1\Vert a\Vert\Vert b\Vert,\qquad K_1:=\sqrt{4\pi}\,\Gamma/\lambda_L. \tag{3.1}$$

*Defect equation.* $P_{K_i}-M_{K_i}=\frac12V_{f_i}-E(f_i)$, and the left sides agree. By 0.1, $V_{f_1}-V_{f_2}=B(d_{\rm e},f_{1\rm e}+f_{2\rm e})+B(b,a)$. Hence
$$\Vert B(b,a)\Vert_\infty\le2\Gamma\varepsilon\Vert d_{\rm e}\Vert+2\Vert E(f_1)-E(f_2)\Vert_\infty. \tag{3.2}$$

*Remainder.* Split $E(f_1)-E(f_2)=[E(f_{1\rm e}+\varphi_1)-E(f_{2\rm e}+\varphi_1)]+[E(f_{2\rm e}+\varphi_1)-E(f_{2\rm e}+\varphi_2)]$. On the segment in the first bracket, points have norm $\le2\varepsilon$.
By the mean value theorem and 3.4(iii), the first bracket is $\le2C_3\varepsilon^2\Vert d_{\rm e}\Vert$. For the second, $g(\varphi):=E(f_{2\rm e}+\varphi)$ is even on $W_{\rm o}$ by 3.4(i), because $\sigma(f_{2\rm e}+\varphi)=f_{2\rm e}-\varphi$.
The points of Lemma 3.5 satisfy $\Vert f_{2\rm e}+\frac{sa\pm tb}2\Vert\le\varepsilon+\Vert\varphi_1\Vert+\Vert\varphi_2\Vert\le3\varepsilon$. By 3.4(ii) and 3.5 the second bracket is $\le\frac32C_3\varepsilon\Vert a\Vert\Vert b\Vert$.

*Conclusion.* By Corollary 2.3, (3.2), the remainder bounds and (3.1),
$$c_L\Vert a\Vert\Vert b\Vert\le\Vert B(b,a)\Vert_\infty\le\big(2\Gamma\varepsilon K_1+4C_3\varepsilon^2K_1+3C_3\varepsilon\big)\Vert a\Vert\Vert b\Vert .$$
Choose $\varepsilon_L$ so small that the bracket is $<c_L$ and the two standing assumptions hold. Then $\Vert a\Vert\Vert b\Vert=0$, and (3.1) gives $d_{\rm e}=0$. So $a=0$ or $b=0$, which is the claim
(§3.1). For $L\le2$, $W_{\rm o}=0$, and (3.1) alone gives $d_{\rm e}=0$. $\square$

### 3.7 Remarks on the $\pm$ ambiguity and on compactness
- No sign is chosen in advance. The estimate controls the product $\Vert\varphi_1+\varphi_2\Vert\cdot\Vert\varphi_1-\varphi_2\Vert$, which vanishes on both branches $K_2=\pm K_1$. It also stays meaningful when
  $\varphi_1\approx\pm\varphi_2$, or when both odd parts are tiny compared with the even parts. If both $a$ and $b$ vanish, both signs work.
- A proof by contradiction with a blow-up has two pitfalls. (1) The sign must be chosen separately for each $n$, e.g. so that $\langle\varphi_1^n,\varphi_2^n\rangle\ge0$, before passing to a subsequence.
  (2) T1 alone, $|E|=O(\varepsilon^3)$, cannot control $E(f_1)-E(f_2)$ at the scale of $\Vert a\Vert\Vert b\Vert$. This fails when $\Vert f_1-f_2\Vert\ll\varepsilon^2$, or when the odd parts are $\lesssim\varepsilon^2$; a first-derivative
  bound $\varepsilon^2\min(\Vert a\Vert,\Vert b\Vert)$ is too weak there. Lemmas 3.3–3.5 supply the missing bound $\lesssim\varepsilon\Vert a\Vert\Vert b\Vert$. The numerics in §6(iii) show that this bound is attained in order, uniformly in the size of the odd parts.
- Compactness enters only through the finite-dimensional constants $c_L$, $C_{L,j}$ and $C_3$.

---

## R4. Analytic families

**Verdict: [proved].** No extra hypothesis.
Choose $s_0>0$ with $\Vert f_i(s)\Vert<\varepsilon_L$ for $|s|<s_0$; this is possible by continuity and $f_i(0)=0$. Put $g_i(s)=f_i(s)-\pi_1f_i(s)$, again real-analytic with values in $\mathcal P_L$, and
$\phi_\pm(s)=\Vert g_2(s)-g_1(s)\Vert^2$, respectively $\Vert g_2(s)-\sigma g_1(s)\Vert^2$. These are real-analytic scalar functions. By R3 (in the normalized form of §3.1), $\phi_+(s)\phi_-(s)=0$ for $|s|<s_0$.
Real-analytic functions on an interval form an integral domain, so $\phi_+\equiv0$ or $\phi_-\equiv0$ on $(-s_0,s_0)$, and hence on the whole interval by the identity theorem. If $\phi_+\equiv0$, then $K_2(s)=K_1(s)+x(s)$ with
$\langle x(s),\cdot\rangle=\pi_1f_2(s)-\pi_1f_1(s)$. If $\phi_-\equiv0$, then $K_2(s)=-K_1(s)+x(s)$ with $\langle x(s),\cdot\rangle=\pi_1f_2(s)+\pi_1f_1(s)$; here $h_{-K_1}=1+\sigma g_1-\pi_1f_1$. In both cases
$x(s)$ is real-analytic. $\square$
*Remark.* Applying R3 only at each $s$ separately allows the sign to switch, for example at zeros of the odd part. Analyticity rules this out.

---

## 5. R6, then R5

**Lemma 5.1 (equality case).** Let $K\subset\mathbb R^d$ be a convex body, $u\in S^{d-1}$, and suppose $M_K(u)=P_K(u)$. Let $t$ be a maximizer. The section function is upper semicontinuous, so a maximizer exists: if
$t_n\to t$, then eventually $\pi_u(K\cap H_{u,t_n})\subset\pi_u(K\cap H_{u,t})+\delta B$, and $\mathrm{vol}(S+\delta B)\downarrow\mathrm{vol}(S)$. Then $S=K\cap H_{u,t}$ satisfies $\pi_uS=\pi_uK$, i.e.
$$\pi_uK+tu\subset K,\qquad\text{equivalently}\qquad h_K(y+\lambda u)\ge h_K(y)+\lambda t\quad(y\perp u,\ \lambda\in\mathbb R). \tag{$*$}$$
*Proof.* $\pi_uS\subset\pi_uK$ are compact convex sets of equal positive volume. A point of $\mathrm{relint}\,\pi_uK\setminus\pi_uS$ would have a neighbourhood in $\pi_uK\setminus\pi_uS$, which is impossible. So
$\pi_uK=\pi_uS$, and $\pi_uK+tu=S\subset K$. Then $(*)$ follows from $h_{\pi_uK+tu}(x)=h_K(\pi_ux)+t\langle x,u\rangle$ (F2). $\square$

### R6. **Verdict: [proved].** No extra hypothesis; valid for every $d\ge2$.
Let $K_1$ be symmetric in $H=\{\langle x,u_0\rangle=s\}$, with reflection $\rho$. For $x\in K_1$, the midpoint $\frac12(x+\rho x)=x-(\langle x,u_0\rangle-s)u_0$ lies in $K_1\cap H$ and has the same projection as $x$.
So $\pi_{u_0}(K_1\cap H)=\pi_{u_0}K_1$, and $P_{K_1}(u_0)=A_{K_1}(u_0,s)\le M_{K_1}(u_0)\le P_{K_1}(u_0)$. Hence $M_{K_2}(u_0)=M_{K_1}(u_0)=P_{K_1}(u_0)=P_{K_2}(u_0)$, and by Lemma 5.1 every maximal section
of $K_2$ orthogonal to $u_0$ projects onto $K_2|u_0^\perp$. $\square$

### Set-up for R5
$E=e^\perp$, $x=x_ee+x_h$. A body of revolution about $\ell$ is $SO(E)$-invariant. For a unit $u\in E$, the reflection $\rho_u$ in $u^\perp\supset\ell$ maps each $x$ into its $SO(E)$-orbit, because $SO(E)$ is transitive
on the spheres of $E$ ($\dim E\ge2$). So $K_1$ is symmetric in every hyperplane $u^\perp$ with $u\in S(E)$. By R6 and Lemma 5.1, **$(*)$ holds for $h=h_{K_2}$, every unit $u\in E$ and some $t(u)$.**

**Lemma 5.3 (latitude lemma).** Let $d\ge3$, and let $h=h_K$ satisfy $(*)$ for every unit $u\in E$. Then:
(i) $h(w)+h(-w)=2c>0$ for all unit $w\in E$, i.e. $K|E$ has constant width $2c$;
(ii) $k(x):=h(x)-h(x_h)$ depends only on $(x_e,|x_h|)$;
(iii) if $d\ge4$, then $h(y)=c|y|+\langle z_0,y\rangle$ on $E$ for some $z_0\in E$.

*Proof.* Let $\Lambda=\max_K|x|$. Fix orthonormal $w,u\in E$, let $\gamma(\alpha)=\cos\alpha\,w+\sin\alpha\,u$, and for $|\beta|<\frac\pi2$ let $v_\beta(\alpha)=\cos\beta\,\gamma(\alpha)+\sin\beta\,e$ and
$g_\beta=h\circ v_\beta$, a Lipschitz function. The unit vector $\gamma'(\alpha)\in E$ is orthogonal to $v_\beta(\alpha)$ and to $v_\beta(\alpha+\pi)$. We have
$v_\beta(\alpha+\delta)=v_\beta(\alpha)+\delta\cos\beta\,\gamma'(\alpha)+O(\delta^2)$ and $v_\beta(\alpha+\pi+\delta)=v_\beta(\alpha+\pi)-\delta\cos\beta\,\gamma'(\alpha)+O(\delta^2)$, with $|O(\delta^2)|\le\delta^2$. So $(*)$ with $u=\gamma'(\alpha)$ gives,
for all real $\delta$,
$$g_\beta(\alpha+\delta)-g_\beta(\alpha)\ge\delta\cos\beta\,t(\gamma'(\alpha))-\Lambda\delta^2,\qquad g_\beta(\alpha+\pi+\delta)-g_\beta(\alpha+\pi)\ge-\delta\cos\beta\,t(\gamma'(\alpha))-\Lambda\delta^2 .$$
Letting $\delta\to0^\pm$: at every point of differentiability, $g_\beta'(\alpha)=\cos\beta\,t(\gamma'(\alpha))$ and $g_\beta'(\alpha+\pi)=-\cos\beta\,t(\gamma'(\alpha))$. Lipschitz functions are differentiable a.e. and
are integrals of their derivatives. Hence (a) $g_0(\alpha)+g_0(\alpha+\pi)$ is constant, and (b) $g_\beta-\cos\beta\,g_0$ is constant in $\alpha$; call this constant $\kappa(\beta)$. Any two unit vectors of $E$ lie on a common great circle $\gamma$, so
both constants are independent of the circle. (i) is (a), with $c>0$ because $K$ has interior points. (ii) For $x_h\ne0$ write $x=|x|(\cos\beta\,w+\sin\beta\,e)$ with $w=x_h/|x_h|$. Then
$h(x)=|x|(\cos\beta\,h(w)+\kappa(\beta))=h(x_h)+|x|\kappa(\beta)$, and on the axis $k=h$. (iii) $L=K|E$ has support function $h|_E$ and constant width $2c$, so $L+(-L)=2cB_E$. Every face
$F(L,y)$ is a point, because $F(L,y)+F(-L,y)=F(2cB_E,y)$ is a point. Hence $h|_E$ is differentiable on $E\setminus0$ and is $C^1$ (F2). For orthonormal $w,u\in E$, $(*)$ with $y=w$ says that
$\lambda\mapsto h(w+\lambda u)-\lambda t(u)$ is minimal at $0$, so $\langle\nabla(h|_E)(w),u\rangle=t(u)$. Lemma L in $E$ ($\dim E\ge3$) gives $z_0$ with $\nabla(h|_E)(w)-z_0\in\mathbb Rw$. So
$h|_E-\langle z_0,\cdot\rangle$ has zero tangential gradient on the connected sphere $S(E)$; it is therefore constant, and the constant is $c$ by (i). $\square$

### R5(a) ($d\ge4$). **Verdict: [proved].**
By Lemma 5.3, $h_{K_2}(x)-\langle z_0,x\rangle=c|x_h|+k(x)$, which is invariant under $O(E)$ acting trivially on $\ell$. So $K_2-z_0$ is a body of revolution about $\ell$ (F2). $\square$

### R5(b) ($d=3$). **Verdict: [proved].**
By Lemma 5.3(i)–(ii), $h:=h_{K_2}$ satisfies $h(x)=h(x_h)+k(x)$ and $h(y)+h(-y)=2c|y|$ on $E$. Put $q(y)=\frac12(h(y)-h(-y))$ for $y\in E$; it is odd, 1-homogeneous and Lipschitz, and
$h|_E=c|\cdot|+q$. Set $z(x)=c|x_h|+k(x)$, which is rotation-invariant about $\ell$. Then **$h(x)=z(x)+q(x_h)$**, with no translation needed; translations only add a linear term to $q$ and a multiple of $x_e$ to $z$.
- *$z$ is a support function.* $z=\frac1{2\pi}\int_0^{2\pi}h\circ R_\theta\,d\theta$, where $R_\theta$ is the rotation about $\ell$, because $\int_0^{2\pi}q(R_\theta y)d\theta=0$ by oddness. So $z$ is convex and 1-homogeneous, $z=h_Z$
  (F2), and $Z$ is rotation-invariant.
- *Faces.* By Schneider Thm 1.7.2, $h_{F(K_2,e)}(y)=h'(e;y)=z'(e;y)+q(y_h)$, since $q((e+\lambda y)_h)=\lambda q(y_h)$. Moreover $z'(e;\cdot)=h_{F(Z,e)}$, and $F(Z,e)$ is a rotation-invariant compact convex set in
  $\{x_e=z(e)\}$, i.e. a disc of some radius $r_+\ge0$ centred on $\ell$. So $h_{F(K_2,e)}(y)=h(e)y_e+r_+|y_h|+q(y_h)$. Hence $F(K_2,e)$ is a planar convex set in $\{x_e=h(e)\}$ with
  width $2r_+$ in every direction, i.e. of constant width (a point if $r_+=0$). The same holds for $F(K_2,-e)$, with some radius $r_-$ and the same $q$.
- *Revolution iff $q$ linear.* If $q=\langle a,\cdot\rangle$, then $K_2-a=Z$. Conversely, if $K_2-x_0$ is a body of revolution about $\ell$, then $q-\langle x_{0,h},\cdot\rangle$ equals a rotation-invariant function of $x$ minus $z$.
  So it is a function of $|x_h|$ alone, and it is odd; hence it vanishes.
- *Strictly convex $\Rightarrow$ revolution.* Then $F(K_2,e)$ is a point, so $r_+|y|+q(y)$ is linear on $E$. Its even part $r_+|y|$ must then vanish, and $q$ is linear. $\square$

**5.6 Remark (any axis).** Suppose $K_2$ is a body of revolution about a line $\ell'$ not parallel to $\ell$. The even part $h_{\rm e}=\frac12(h+\sigma h)=\frac12(z+\sigma z)$ of $h=h_{K_2}$ is translation-invariant. It is
invariant under the rotations about $\mathbb Re$ and about the direction of $\ell'$. These two one-parameter groups generate a dense subgroup of $SO(3)$: two independent elements of $\mathfrak{so}(3)\cong(\mathbb R^3,\times)$ generate
$\mathfrak{so}(3)$. So $h_{\rm e}$ is constant, $K_2$ has constant width, hence is strictly convex, and $q$ is linear by (b). So "body of revolution iff $q$ linear" holds for every axis.

---

## 6. Numerical and computer-algebra checks (`code_blind_A/`; evidence only, not used in the proofs)

| script (output `.txt`) | what is checked | result |
|---|---|---|
| `check_R1_beta.py` | exact rationals: $\beta_{1,l}=\beta_{k,1}=0$ for $k,l\le61$; sign, nonvanishing, closed form and Vandermonde bracket for all 900 odd pairs $3\le k,l\le61$; $P_n(0)$ from the Legendre recursion | 0 failures; e.g. $\beta_{3,5}=-\frac{15\pi}4$, $\beta_{5,5}=\frac{425\pi}{64}$ |
| `check_B_bilinear.py` | independent quadrature, with $\partial_u$ computed from the harmonic polynomials. T2(b): $B(Y,Z)\in\bigoplus_{j\le k+l,\ j\ \rm even}H_j$. T2(c): $\pi_{k+l}B=\beta_{k,l}\pi_{k+l}(YZ)$ for $(k,l)=(2,2),(3,3),(3,5),(5,3),(3,7),(5,5),(4,6),(5,7),(3,9)$. Also $B(\text{even},\text{odd})=0$, $B(H_1,\cdot)=0$, and a minimization estimate of $c_L$ | all identities hold to $\le4\times10^{-14}$ relative. Local minima of $\Vert B(a,b)\Vert_{L^2}$ on $\Vert a\Vert=\Vert b\Vert=1$: $1.2832$ ($L=3$, $\dim W_{\rm o}=7$) and $0.2531$ ($L=5$, $\dim 18$), identical over 12 restarts. Typical values are 5.0 and 7.5. |
| `check_R3_remainder.py` | $L=5$; $M_{K_f}$ computed from sections (convex duality, spectral quadrature), $E=M-P+\frac12V$. (i) $E(f_{\rm e}+\varphi)=E(f_{\rm e}-\varphi)$. (ii) $E(sg)/s^3$. (iii) $\sup_u\lvert E(f_{\rm e}+\varphi_1)-E(f_{\rm e}+\varphi_2)\rvert$ against $\varepsilon\Vert a\Vert\Vert b\Vert$ and against $\Vert B(a,b)\Vert_\infty$, on both branches $\varphi_2\approx\mp\varphi_1$, for $\varepsilon=\Vert f_{\rm e}\Vert\in\{0.1,0.05,0.025\}$ and odd-part size $\rho\in\{10^{-2},10^{-3}\}$ | (i) $4\times10^{-16}$, against $\lvert E\rvert\approx5\times10^{-3}$. (ii) $2.59\to2.61$, bounded. (iii) $\lvert\Delta E\rvert/(\varepsilon\Vert a\Vert\Vert b\Vert)$ is independent of $\rho$ to 3 digits and lies between 7.6 and 13.4. $\lvert\Delta E\rvert/\Vert B(a,b)\Vert_\infty$ is $0.41,\,0.15,\,0.066$ for $\varepsilon=0.1,0.05,0.025$, i.e. proportional to $\varepsilon$, as the proof of R3 requires. The first-derivative bound degrades like $\varepsilon^2/\rho$. |

## 7. Points an auditor may want to re-check
- **R2/R3** rest on Lemma 2.2. The only external inputs are T2(b),(c) and R1; Lemma 2.1 uses primality of $|x|^2$ in $\mathbb C[x_1,x_2,x_3]$. Evenness of the degrees is used only to
  guarantee top degrees $\ge3$; for even top degrees, $\beta_{k,l}$ can vanish (e.g. $\beta_{2,3}=0$, consistent with $B(\text{even},\text{odd})=0$).
- **R3**: the step beyond the tools is Lemma 3.3, $C^3$-dependence of $M_{K_f}(u)$ on $f\in\mathcal P_L$, uniformly in $u$. It uses the nondegenerate minimizer $s^*$ (convex duality for
  sections), (F3), and strict concavity of the section area for $|t|\le\frac14$ near the ball. The 2-jet of $E$ vanishes because T1's constant is uniform: $|E(f)|\le C\Vert f\Vert^3$.
- **R3** needs evenness of $E$ in the odd variable (Lemma 3.4(i)). Without it, the bound on the second bracket would be $\varepsilon^2\Vert b\Vert$ instead of $\varepsilon\Vert a\Vert\Vert b\Vert$, which is useless on the
  branch $\varphi_2\approx-\varphi_1$.
- **R5** uses only the data on $S^{d-1}\cap e^\perp$, through R6. In $d=3$ the conclusion is sharp for that data: the Reuleaux-triangle prism $T\times[-1,1]$ satisfies $(*)$ for every horizontal
  $u$, by the double-normal property of constant-width sets, and has the form $z+q$ with $q\ne$ linear. This says nothing about whether a matching body of revolution $K_1$ exists.
