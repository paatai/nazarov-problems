# Constructor B — route R2 (topological continuation) for target flotation-continuum (P144-Q2)

Role: alternate constructor, first pass (`constructor_A.md` not read). Written 2026-12-06.
Mechanism: route R2 of NOTE.md §4. The argument proves continuity of the corrector by the parametric contraction principle,
applies a crossing lemma of plane topology to the zero set of the scalar error $E(s,\alpha)$, and uses an affine invariant.
No implicit function theorem and no differentiability in $\alpha$ are used.

Source: M. A. Alfonseca, F. Nazarov, D. Ryabogin, A. Stancu, V. Yaskin, *Two results on the homothety conjecture for convex bodies
of flotation on the plane*, Rev. Un. Mat. Argentina 69 (2026) 93–108 (`data/pdf/P144.txt`). Page numbers below are journal pages.
The Apr 2025 preprint (`data/pdf/P144_preprint.txt`) has the same §4 text on preprint pp. 11–16, and its Lemma 2.1 (p. 5) is
journal Lemma 2.3.

Tags.
- **[proved]**: complete proof in this file. It is still pending a hostile audit and a blind reconstruction (ROLES.md).
- **[quoted]**: used as a black box from the paper. The location is given and the proof was re-read.
- **[numerical]**: evidence only, used in no proof.
- **[open]**: not proved.

---

## 0. Outcome

**Theorem B** [proved; the only external inputs are the paper's Lemma 2.3 (quoted, proof re-read, §1.2) and the
Poincaré–Miranda theorem]. Fix $l=4k+1\ge5$. There are $\eta_0>0$, $s_0>0$, and for every $\eta\in(0,\eta_0]$ a number
$s_*(\eta)\in(0,s_0]$, with the following property. Let $0<s_1<s_2\le s_*(\eta)$ with $s_2\ge10s_1$. Then there is a compact
connected set
$$\mathcal C\subset Q:=[s_1,s_2]\times[\alpha_l-\eta,\alpha_l+\eta]$$
that meets both vertical sides $\{s_1\}\times[\cdot]$ and $\{s_2\}\times[\cdot]$, and for every $p=(s,\alpha)\in\mathcal C$:

- (i) the star body $K_p$ with radial function $\rho_p=1+s\cos(l\theta)+\varphi_{s,\alpha}$ (the paper's corrector, §3) is a convex
  body. It is not an ellipse and not centrally symmetric, and $K_p^{D(p)}=\cos\alpha\cdot K_p$ with
  $D(p)=\delta(\alpha)/\mathrm{vol}_2(K_p)$.
- (ii) $p\mapsto\rho_p\in C(\mathbb S^1)$ is continuous. Hence $p\mapsto K_p$ (Hausdorff metric), $p\mapsto D(p)$ and $p\mapsto\cos\alpha$ are
  continuous.
- (iii) the frequency-ratio invariant $r$ (amplitude of the $l$-th harmonic of $\rho$ divided by its mean, B18) satisfies
  $r(\{K_p:p\in\mathcal C\})\supseteq[2s_1,5s_1]$. Bodies with different $r$ are affinely non-equivalent. So choosing one
  $p_v\in\mathcal C$ with $r(K_{p_v})=v$ for each $v\in[2s_1,5s_1]$ gives continuum many pairwise affinely non-equivalent such bodies.

**Corollary B′** [proved; same inputs]. For each $\eta\in(0,\eta_0]$ there is a connected set $\mathcal C_\infty$ of solutions with the
following properties. Its $s$-projection is exactly $(0,s_*(\eta)]$. Its closure is $\mathcal C_\infty\cup\{(0,\alpha_l)\}$, so it is a
continuum emanating from the disk. Along it $K_p\to B$ as $s\to0$, and $r$ takes every value in $(0,s_*(\eta)/2]$.

**Not obtained** (beyond R2): a single-valued continuous branch $s\mapsto\alpha(s)$, and pairwise non-equivalence for distinct $s$. The
smallest missing statement is Lemma (M) in §8. B23 shows that inside the family, affine equivalence is exact dilation. Gaps found in the
paper are listed in §9; all are minor, and all are repaired here.

How the task's four steps map to this file:

| task step | where |
|---|---|
| (1) $E$ continuous on $Q$; opposite signs on the horizontal sides | B10, B11 |
| (2) zero set contains a connected set meeting both vertical sides | B12–B15 (self-contained, modulo Poincaré–Miranda) |
| (3) $K_{s,\alpha}$ continuous in $(s,\alpha)$ (parametric fixed point; hypotheses checked) | B3–B9 |
| (4) affine $\Rightarrow$ similarity; invariant; interval of positive length; continuum many classes | B16–B20 |

### Claim ledger
| ID | statement (short) | tag |
|---|---|---|
| P-L | paper's Lemma 2.3 (quasi-differential estimate) | [quoted], p. 97, proof pp. 98–100 re-read, no error found |
| B1 | sign of $\mu_l$ around $\alpha_l$; $\mu_l'(\alpha_l)<0$ | [proved] |
| B2 | $\lvert\mu_k\rvert\ge c_l$ on $\mathcal K=l\mathbb Z_{\ge0}\setminus\{l\}$ near $\alpha_l$ (multiplier part of Claim 4.1) | [proved] |
| B3 | sup-norm form of P-L; Lipschitz bounds for $\rho\mapsto\rho_\delta$ and $F_\alpha$; $0<t_-\le\rho_\delta\le1+\Gamma$ | [proved from P-L] |
| B4 | $\alpha\mapsto F_\alpha(\rho)$ Lipschitz, uniformly in $\rho$ | [proved from B3] |
| B5 | $S_\alpha=(\cos\alpha-T_\alpha)^{-1}$ on $C_l'$, uniformly bounded and continuous in $\alpha$ (Claim 4.1 + p. 107) | [proved from B2] |
| B6 | uniform contraction of $H(s,\alpha,\cdot)$ on one common ball (uniform Claim 4.2) | [proved] |
| B7 | parametric contraction principle | [proved] (standard) |
| B8 | $(s,\alpha)\mapsto H(s,\alpha,\varphi)$ continuous, uniformly in $\varphi$ | [proved] |
| B9 | $(s,\alpha)\mapsto\varphi_{s,\alpha},\rho_{s,\alpha},K_{s,\alpha}$ continuous; $\lVert\varphi_{s,\alpha}\rVert\le\frac43\kappa s^{3/2}$; equals the paper's $\varphi_s$ | [proved] |
| B10 | $E$ continuous; $F_\alpha(\rho_{s,\alpha})=E\cos l\theta$; $\lvert E-\mu_l(\alpha)s\rvert\le C_Es^{3/2}$ | [proved] |
| B11 | $E>0$ on $\alpha=\alpha_l-\eta$, $E<0$ on $\alpha=\alpha_l+\eta$, for $0<s\le s_*(\eta)$; zeros satisfy $\lvert\alpha-\alpha_l\rvert\le C s^{1/2}$ | [proved] |
| B12 | quasi-components in compact Hausdorff spaces are connected | [proved] (classical) |
| B13 | separation lemma (Whyburn) | [proved] (classical) |
| PM | Poincaré–Miranda theorem, $n=2$ | [quoted standard theorem] |
| B14 | crossing lemma | [proved from B13, PM] |
| B15 | zero set of $E$ in $Q$ contains a continuum meeting both vertical sides | [proved] |
| B16 | every zero gives a convex, $D_l$-symmetric body homothetic to its body of flotation | [proved] |
| B17 | affine map between centred isotropic bodies is $x\mapsto\lambda Ux$, $U\in O(2)$; $l$-fold symmetry with $l\ge3$ implies centred and isotropic | [proved] |
| B18 | invariant $r$: similarity-invariant, continuous; $r(K_{s,\alpha})=s/(1+m_{s,\alpha})\in[s/2,2s]$ | [proved] |
| B19 | solutions are non-elliptic and not centrally symmetric; different $r$ implies affinely non-equivalent | [proved] |
| B20 | Theorem B | [proved modulo P-L] |
| B21 | boundary-bumping lemma (special case) | [proved] |
| B22 | Corollary B′ | [proved modulo P-L] |
| B23 | inside the family, affine equivalence $\iff$ $\rho_q=(s_q/s_p)\rho_p$ | [proved] |
| M | single-valued branch with Lipschitz mean gives a continuous pairwise non-equivalent family | [open] |
| N1 | numerics for $\beta_l,\alpha_l,\mu_l'(\alpha_l),c_l$ | [numerical] |

NOTE.md ledger correspondence: F1 = B9 + B10. F2 = B17 (the paper's claim needs one correction: reflections are allowed). F3 = B18.
F4 (R2 version) = B20 + B22. The R1 "continuous family in $s$" version is (M), still open.

---

## 1. Setting and the input quoted from the paper

### 1.1 Notation (all from the paper)
- $e(\theta)=(\cos\theta,\sin\theta)$ and $W^\pm(\theta,t)=\{x:\pm(\langle x,e(\theta)\rangle-t)\ge0\}$. A *body* is a nonempty compact set
  with connected interior that is the closure of its interior. For a body $K$ and $0<\delta<\mathrm{vol}_2K$, $t_K(\theta)$ is the
  unique $t$ with $\mathrm{vol}_2(K\cap W^+(\theta,t))=\delta$, and $K_\delta=\bigcap_\theta W^-(\theta,t_K(\theta))$ (pp. 93–94).
  Also $K^D=K_{D\,\mathrm{vol}_2K}$.
  Uniqueness of $t_K(\theta)$ holds for all bodies, convex or not. Indeed, if $V(t)=\mathrm{vol}_2(K\cap W^+(\theta,t))$ equalled
  $\delta\in(0,\mathrm{vol}_2K)$ on $[t_1,t_2]$ with $t_1<t_2$, the open strip $\{t_1<\langle x,e\rangle<t_2\}$ would miss $\mathrm{int}K$. By
  connectedness $\mathrm{int}K$ would then lie on one side of the strip, forcing $V(t_1)=\mathrm{vol}_2K$ or $V(t_2)=0$.
- Radial function $\rho_K(\theta)=\max\{t\ge0:te(\theta)\in K\}$ (p. 94). For a positive continuous $2\pi$-periodic $\rho$ put
  $K[\rho]=\{te(\theta):0\le t\le\rho(\theta)\}$. This is a body, star-shaped with respect to $0$, with radial function $\rho$. Write
  $\rho_\delta$ for the radial function of $K[\rho]_\delta$.
- $\delta(\alpha)=\alpha-\sin\alpha\cos\alpha=\mathrm{vol}_2(B\cap W^+(\theta,\cos\alpha))$, the relation between $\alpha$ and $\delta$ of p. 94
  and Figure 1. We have $\delta'(\alpha)=2\sin^2\alpha\in(0,2]$. In Lemma 2.3 and in §4 of the paper, $\rho_\delta$ means $\rho_{\delta(\alpha)}$.
- Fix $l=4k+1\ge5$. $C_l$ is the space of continuous even $\frac{2\pi}l$-periodic functions with the sup norm $\lVert\cdot\rVert$, and
  $C_l'=\{f\in C_l:f\perp\cos(l\theta)\}$ (p. 104). Set $a_l(g)=\frac1\pi\int_0^{2\pi}g\cos(l\theta)\,d\theta$ and $Pg=g-a_l(g)\cos(l\theta)$.
  Since $g\in C_l$ is even, its $l$-th harmonic is $a_l(g)\cos(l\theta)$, so $Pg=0\iff g=a_l(g)\cos(l\theta)$, and
  $\lVert P\rVert_{C_l\to C_l}\le3$ (p. 104).
  $(L^2_l)'$ is the $L^2$ analogue, with $\lVert f\rVert_{L^2}^2=\int_0^{2\pi}\lvert f\rvert^2$. The inclusion $\iota:C_l'\to(L^2_l)'$ has
  $\lVert\iota\rVert\le\sqrt{2\pi}$.
- $T_\alpha f(\theta)=\frac1{2\sin\alpha}\int_{\theta-\alpha}^{\theta+\alpha}f$ and $\tilde T_\alpha=2\sin\alpha\,T_\alpha$. Then
  $T_\alpha\cos(k\theta)=\frac{\sin k\alpha}{k\sin\alpha}\cos(k\theta)$ and $T_\alpha1=\frac\alpha{\sin\alpha}$. Also
  $\lVert T_\alpha\rVert_{C\to C}=\frac\alpha{\sin\alpha}\le\frac\pi2$.
- $F_\alpha(\rho)=\cos\alpha\,\rho-\rho_{\delta(\alpha)}$, $\mu_k(\alpha)=\cos\alpha-\frac{\sin k\alpha}{k\sin\alpha}$ for $k\ge1$, and
  $\mu_0(\alpha)=\cos\alpha-\frac\alpha{\sin\alpha}$ (p. 103). Set $\mathcal K=\{k\in l\mathbb Z_{\ge0}:k\ne l\}$.
- $\alpha_l=\frac\pi2-\frac{\beta_l}l$, where $\beta_l\in(0,\frac\pi2)$ solves $\cos\beta=\frac l2\sin\frac{2\beta}l$ (p. 103).
- The paper's corrector map is $H_s(\varphi)=\varphi-SPF_\alpha(1+s\cos(l\theta)+\varphi)$ on a ball of $C_l'$ (p. 105). Its fixed point
  $\varphi_s$ satisfies $F_\alpha(1+s\cos l\theta+\varphi_s)=E(s,\alpha)\cos(l\theta)$ (p. 106).

### 1.2 The single analytic black box
**P-L** [quoted] (journal Lemma 2.3, p. 97; preprint Lemma 2.1, p. 5). *For every compact interval $I\subset(0,\frac\pi2)$ there exist
$\gamma=\gamma(I)\in(0,1)$ and $L=L(I)\in(0,\infty)$ with the following property. Let $\alpha\in I$ and $0<\Gamma<\gamma$, and let
$K_1,K_2$ be star-shaped bodies with continuous radial functions $\rho_1,\rho_2$ satisfying $\lVert\rho_j-1\rVert_C\le\Gamma$. Then
$$\Big|\rho_{1,\delta}(\theta)-\rho_{2,\delta}(\theta)-\frac1{2\sin\alpha}\int_{\theta-\alpha}^{\theta+\alpha}(\rho_1-\rho_2)\Big|\le
L\big(\Gamma\lVert\rho_1-\rho_2\rVert_{L^1}+Q_{L\sqrt\Gamma}\lvert\rho_1-\rho_2\rvert(\theta)\big),$$
where $Q_\sigma f(\theta)=\int_{\theta-\alpha-\sigma}^{\theta-\alpha+\sigma}f+\int_{\theta+\alpha-\sigma}^{\theta+\alpha+\sigma}f$.*
The text extraction drops the absolute-value bars. The last sentence of the proof (p. 100: "Exchanging the roles of ρ1 and ρ2, we get
the bound from the other side") shows the bound is two-sided.

Check of the proof (pp. 96–100). I re-read Claim 2.1, Claim 2.2 and the proof of Lemma 2.3 step by step:
- the inclusion–exclusion identity;
- the inclusion $((1+\Gamma)B\setminus(1-\Gamma)B)\cap(W^+(\theta,t)\triangle C_\alpha(\theta))\subset C_{\alpha_+}(\theta)\setminus C_{\alpha_-}(\theta)$,
  which the paper justifies by Figure 2. I verified it analytically: a point at angle $\varphi$ from $e(\theta)$ with
  $\lvert x\rvert\le1+\Gamma$ in $W^+\setminus C_\alpha$ has $\cos\varphi\ge t/(1+\Gamma)\ge\cos\alpha_+$. One with $\lvert x\rvert\ge1-\Gamma$
  in $C_\alpha\setminus W^+$ has $\cos\varphi<t/(1-\Gamma)\le\cos\alpha_-$;
- the chord-length bounds $2\sin\alpha\pm L\Gamma$;
- the elementary inequality "$ax-b\lvert x\rvert\le y+z\Rightarrow x\le\frac ya+\frac{2b}{a^2}\lvert y\rvert+\frac2az$";
- the restriction $\lvert\theta-\theta'\rvert\le L\sqrt\Gamma$ in $\rho_\delta(\theta)=\min_{\theta'}t(\theta')/\cos(\theta'-\theta)$.

I found no error. Everything else in the paper's §4 that is needed is re-proved below in uniform form (B2–B11).

---

## 2. Uniform estimates

### 2.1 Multipliers
**B1** [proved] (sign of $\mu_l$). Put $h(\beta)=\cos\beta-\frac l2\sin\frac{2\beta}l$ on $[0,\frac\pi2]$. Then $h(0)=1>0$,
$h(\frac\pi2)=-\frac l2\sin\frac\pi l<0$, and $h'(\beta)=-\sin\beta-\cos\frac{2\beta}l<0$ (because $\frac{2\beta}l\le\frac\pi5$). So $h$
has exactly one zero $\beta_l\in(0,\frac\pi2)$. For $\alpha\in(\frac\pi2-\frac\pi{2l},\frac\pi2)$ write $\alpha=\frac\pi2-\frac\beta l$ with
$\beta\in(0,\frac\pi2)$. Since $l\equiv1\pmod4$, $\sin(l\alpha)=\sin(2k\pi+\frac\pi2-\beta)=\cos\beta$. Also $\sin\alpha=\cos\frac\beta l$
and $\cos\alpha=\sin\frac\beta l$. Hence
$$\mu_l(\alpha)=\sin\tfrac\beta l-\frac{\cos\beta}{l\cos(\beta/l)}=-\frac{h(\beta)}{l\cos(\beta/l)} .$$
Consequences:
- $\mu_l(\alpha_l)=0$;
- $\mu_l>0$ on $(\frac\pi2-\frac\pi{2l},\alpha_l)$ and $\mu_l<0$ on $(\alpha_l,\frac\pi2)$;
- since $d\beta/d\alpha=-l$ and $h(\beta_l)=0$, $\ \mu_l'(\alpha_l)=h'(\beta_l)/\cos(\beta_l/l)=-\frac{\sin\beta_l+\cos(2\beta_l/l)}{\cos(\beta_l/l)}<0$.

This is the paper's transversality ("$c=c(l)\neq0$", p. 104). It also proves the sign change used on p. 107.

**B2** [proved] (re-proof of the multiplier part of Claim 4.1, pp. 104–105). There are $\eta_1>0$ and $c_l>0$ such that
$\lvert\mu_k(\alpha)\rvert\ge c_l$ for all $k\in\mathcal K$ and $\lvert\alpha-\alpha_l\rvert\le\eta_1$.

*Proof.* Take $\eta_1<\alpha_l/2$ so small that $[\alpha_l-\eta_1,\alpha_l+\eta_1]\subset(\frac\pi2-\frac\pi{2l},\frac\pi2)$. Put
$c^*=\cos(\alpha_l+\eta_1)>0$ and $a=\alpha_l-\eta_1$.
- $k=0$: $\lvert\mu_0(\alpha)\rvert=\frac\alpha{\sin\alpha}-\cos\alpha\ge1-\cos\alpha\ge1-\cos a>0$.
- $k=ml$ with $m\ge2$. For $m\ge2$ and $\sin x\ne0$, induction gives $\lvert\sin(mx)\rvert<m\lvert\sin x\rvert$:
  $\lvert\sin((m+1)x)\rvert\le\lvert\sin mx\rvert\lvert\cos x\rvert+\lvert\sin x\rvert\le m\lvert\sin x\rvert\lvert\cos x\rvert+\lvert\sin x\rvert$,
  which is $<(m+1)\lvert\sin x\rvert$ because $\lvert\cos x\rvert<1$. Now
  $\sin(l\alpha_l)=\cos\beta_l>0$. Hence $\frac{\sin(ml\alpha_l)}{ml\sin\alpha_l}<\frac{\sin(l\alpha_l)}{l\sin\alpha_l}=\cos\alpha_l$, that is,
  $\mu_{ml}(\alpha_l)>0$.
- For $m\ge m_0:=\lceil 4/(l\,c^*\sin a)\rceil$ and $\alpha\in[a,\alpha_l+\eta_1]$:
  $\big\lvert\frac{\sin ml\alpha}{ml\sin\alpha}\big\rvert\le\frac1{ml\sin a}\le\frac{c^*}4$, so $\mu_{ml}(\alpha)\ge\frac34c^*$.
- The finitely many continuous functions $\mu_{ml}$ with $2\le m<m_0$ are positive at $\alpha_l$, hence bounded below on a smaller
  neighbourhood. Shrink $\eta_1$ accordingly. $\square$

### 2.2 Fixing the parameter window and $\gamma$
Fix $\eta_0\in(0,\eta_1]$ such that $\mu_l'\le\frac12\mu_l'(\alpha_l)<0$ on $J_0:=[\alpha_l-\eta_0,\alpha_l+\eta_0]$ (possible by B1 and
continuity). Put $a_{\min}=\alpha_l-\eta_0$ and $\delta_{\min}=\delta(a_{\min})>0$. Let $L_0=\max(1,L(J_0))$ from P-L, and fix
$\gamma\in(0,1/4]$ with:
- $\gamma\le\gamma(J_0)$;
- $(1-\gamma)^2>2\delta(\alpha_l+\eta_0)/\pi$. This is possible because $\delta<\pi/2$ on $J_0$.

P-L still holds after decreasing $\gamma$.

### 2.3 Nonlinear estimates
**B3** [proved from P-L]. Let $\alpha\in J_0$, let $\rho_1,\rho_2$ be positive continuous, and put $\Gamma:=\max_j\lVert\rho_j-1\rVert<\gamma$.
Write $\delta=\delta(\alpha)$ and $\mathcal N_\alpha(\rho_1,\rho_2):=\rho_{1,\delta}-\rho_{2,\delta}-T_\alpha(\rho_1-\rho_2)$. Then:

- (a) $\lVert\mathcal N_\alpha(\rho_1,\rho_2)\rVert\le L_1\sqrt\Gamma\,\lVert\rho_1-\rho_2\rVert$, with $L_1:=L_0(2\pi+4L_0)$. This is the
  sup-norm form stated on p. 104.
- (b) $\lVert\rho_{1,\delta}-\rho_{2,\delta}\rVert\le L_2'\lVert\rho_1-\rho_2\rVert$ with $L_2'=\frac\pi2+L_1$, and
  $\lVert F_\alpha(\rho_1)-F_\alpha(\rho_2)\rVert\le L_2\lVert\rho_1-\rho_2\rVert$ with $L_2=1+L_2'$.
- (c) $1_\delta\equiv\cos\alpha$. Hence $F_\alpha(1)=0$ and $\lVert F_\alpha(\rho_1)\rVert\le L_2\lVert\rho_1-1\rVert$.
- (d) $0<t_-\le\rho_{1,\delta}\le1+\Gamma$ for a constant $t_->0$, and $K[\rho_1]_\delta$ is a convex body.
- (e) If $\rho_1\in C_l$, then $\rho_{1,\delta}\in C_l$, so $F_\alpha$ maps $C_l$ (near $1$) into $C_l$ (p. 104).

*Proof.*
(a) If $\Gamma=0$ there is nothing to prove. Otherwise apply P-L with any $\Gamma'\in(\Gamma,\gamma)$ and use
$\lVert f\rVert_{L^1}\le2\pi\lVert f\rVert$ and $Q_\sigma\lvert f\rvert\le4\sigma\lVert f\rVert$. The right-hand side is then at most
$L_0(2\pi\Gamma'+4L_0\sqrt{\Gamma'})\lVert f\rVert\le L_1\sqrt{\Gamma'}\lVert f\rVert$, because $\Gamma'<1$. Let $\Gamma'\downarrow\Gamma$.

(b) Use (a), $\lVert T_\alpha\rVert\le\pi/2$ and $\sqrt\Gamma\le1$.

(c) Every line $\langle x,e(\theta)\rangle=\cos\alpha$ cuts area $\delta(\alpha)$ from $B$. So $t_B\equiv\cos\alpha$ and
$B_\delta=\bigcap_\theta W^-(\theta,\cos\alpha)=\cos\alpha\,B$.

(d) Let $K=K[\rho_1]$, so $(1-\Gamma)B\subset K\subset(1+\Gamma)B$.
- Lower bound. $(1-\Gamma)^2\delta(\beta_-)=\delta$ defines $\beta_-<\pi/2$ (second condition on $\gamma$). Put
  $t_-=(1-\Gamma)\cos\beta_->0$, the level at which $(1-\Gamma)B$ has cap area $\delta$. Suppose $t_K(\theta)<t_-$. Since
  $\mathrm{vol}_2(K\cap W^+)\ge\mathrm{vol}_2((1-\Gamma)B\cap W^+)$, and the cap area of $(1-\Gamma)B$ is strictly decreasing on
  $(-(1-\Gamma),1-\Gamma)$, the area at $t_K(\theta)$ would exceed $\delta$, a contradiction. (If $t_K\le-(1-\Gamma)$, the area is at least
  $\pi(1-\Gamma)^2>\delta$.) So $t_K\ge t_-$, which gives $t_-B\subset K_\delta$.
- Upper bound. $\rho_{K_\delta}(\theta)\le t_K(\theta)$ because $K_\delta\subset W^-(\theta,t_K(\theta))$. Also
  $t_K(\theta)<\max_{y\in K}\langle y,e(\theta)\rangle\le1+\Gamma$, because the cap area is $0$ beyond the support value.
- $K_\delta$ is an intersection of half-planes, it is bounded, and it contains $t_-B$. So it is a convex body with continuous radial
  function.

(e) Let $U$ be the rotation by $2\pi/l$ or the reflection $\theta\mapsto-\theta$, and suppose $UK=K$. Then
$\mathrm{vol}_2(K\cap W^+(U\theta,t))=\mathrm{vol}_2(K\cap W^+(\theta,t))$, so $t_K(U\theta)=t_K(\theta)$ and $UK_\delta=K_\delta$. $\square$

**B4** [proved; re-derivation of the paper's p. 106 argument, with explicit hypotheses]. For $\alpha,\alpha'\in J_0$ and positive
continuous $\rho$ with $\lVert\rho-1\rVert\le\gamma/2$:
$$\lVert\rho_{\delta(\alpha')}-\rho_{\delta(\alpha)}\rVert\le L_3'\lvert\alpha'-\alpha\rvert\quad\text{and}\quad
\lVert F_{\alpha'}(\rho)-F_\alpha(\rho)\rVert\le L_3\lvert\alpha'-\alpha\rvert,$$
with $L_3'=2(2+3L_2')/\delta_{\min}$ and $L_3=2+L_3'$.

*Proof.* Scaling identity: $(tM)_{t^2\delta}=t\,M_\delta$ for any body $M$ and $t>0$. Indeed, areas scale by $t^2$, so
$t_{tM}(\theta)=t\,t_M(\theta)$, and $\bigcap_\theta W^-(\theta,t\,t_M(\theta))=t\bigcap_\theta W^-(\theta,t_M(\theta))$. In radial functions,
$\rho_{t^2\delta}=t\,(t^{-1}\rho)_\delta$ (p. 106).

Step 1: $\lvert\alpha'-\alpha\rvert\le\varepsilon_1:=\gamma\delta_{\min}/16$. Put $\delta=\delta(\alpha)$ and $t=(\delta(\alpha')/\delta)^{1/2}$.
Then $\lvert t-1\rvert\le\lvert t^2-1\rvert\le2\lvert\alpha'-\alpha\rvert/\delta_{\min}\le\gamma/8$. Hence
$\lVert t^{-1}\rho-1\rVert\le\frac{\gamma/2+\gamma/8}{1-\gamma/8}<\gamma$. Write
$$\rho_{\delta(\alpha')}-\rho_\delta=(t-1)(t^{-1}\rho)_\delta+\big[(t^{-1}\rho)_\delta-\rho_\delta\big].$$
- By B3(d), $\lVert(t^{-1}\rho)_\delta\rVert\le1+\gamma\le2$.
- By B3(b), $\lVert(t^{-1}\rho)_\delta-\rho_\delta\rVert\le L_2'\lvert t^{-1}-1\rvert\lVert\rho\rVert\le3L_2'\lvert t-1\rvert$.

So $\lVert\rho_{\delta(\alpha')}-\rho_{\delta(\alpha)}\rVert\le(2+3L_2')\cdot\frac2{\delta_{\min}}\lvert\alpha'-\alpha\rvert$.

Step 2: for general $\alpha,\alpha'$, subdivide $[\alpha,\alpha']$ into steps of length at most $\varepsilon_1$, keep the same $\rho$, and sum.
Finally use $\lvert\cos\alpha'-\cos\alpha\rvert\lVert\rho\rVert\le2\lvert\alpha'-\alpha\rvert$. $\square$

### 2.4 The inverse $S_\alpha$
**B5** [proved from B2; paper's Claim 4.1 (pp. 104–105) and its continuity argument (pp. 106–107)]. For $\alpha\in J_0$, the operator
$\cos\alpha\,\mathrm{Id}-T_\alpha$ is a bijection of $C_l'$ with inverse $S_\alpha$. Moreover
$M_S:=\sup_{J_0}\lVert S_\alpha\rVert_{C_l'\to C_l'}<\infty$, and $\alpha\mapsto S_\alpha\in\mathcal L(C_l')$ is continuous (Hölder-$\frac12$)
on $J_0$.

*Proof.*
- Inverse on $L^2$. On $(L^2_l)'$, with basis $\{\cos k\theta\}_{k\in\mathcal K}$, the operator $\cos\alpha-T_\alpha$ is diagonal with
  entries $\mu_k(\alpha)$, and $\lvert\mu_k(\alpha)\rvert\ge c_l$ by B2. So its inverse $S^{(2)}_\alpha$ has norm at most $c_l^{-1}$.
- $T_\alpha$ from $L^2$ to $C$. $T_\alpha$ maps $(L^2_l)'$ boundedly into $C_l'$: by Cauchy–Schwarz,
  $\lvert T_\alpha f(\theta)\rvert\le\frac{\sqrt{2\alpha}}{2\sin\alpha}\lVert f\rVert_{L^2}$. Moreover $T_\alpha f$ is continuous, even and
  $\frac{2\pi}l$-periodic when $f$ is, and stays orthogonal to $\cos l\theta$ because $T_\alpha$ is self-adjoint.
- Inverse on $C$. For $g\in C_l'$ put $S_\alpha g:=\frac1{\cos\alpha}(g+T_\alpha S^{(2)}_\alpha g)\in C_l'$. This is the paper's resolvent
  identity (p. 105). From $(\cos\alpha-T_\alpha)S^{(2)}_\alpha g=g$ we get $S_\alpha g=S^{(2)}_\alpha g$ a.e. Hence
  $(\cos\alpha-T_\alpha)S_\alpha=\mathrm{Id}=S_\alpha(\cos\alpha-T_\alpha)$ on $C_l'$, and
  $\lVert S_\alpha\rVert\le\frac1{\cos\alpha}\big(1+\frac{\sqrt{2\alpha}\sqrt{2\pi}}{2c_l\sin\alpha}\big)$.
- Continuity of $S^{(2)}_\alpha$. $\lVert S^{(2)}_\alpha-S^{(2)}_{\alpha'}\rVert\le c_l^{-2}\sup_{\mathcal K}\lvert\mu_k(\alpha)-\mu_k(\alpha')\rvert\le
  c_l^{-2}L_\mu\lvert\alpha-\alpha'\rvert$. Here $L_\mu=\sup_{k,\alpha}\lvert\mu_k'(\alpha)\rvert<\infty$, because
  $\mu_k'=-\sin\alpha-\frac{\cos k\alpha}{\sin\alpha}+\frac{\sin k\alpha\cos\alpha}{k\sin^2\alpha}$ for $k\ge1$, and $\mu_0$ is smooth on
  $J_0$.
- Continuity of $T_\alpha$. $\lVert\tilde T_\alpha-\tilde T_{\alpha'}\rVert_{L^2\to C}\le\sqrt{2\lvert\alpha-\alpha'\rvert}$ (Cauchy–Schwarz on two
  intervals of total length $2\lvert\alpha-\alpha'\rvert$, p. 107), and $\lVert\tilde T_\alpha\rVert_{L^2\to C}\le\sqrt\pi$.
- Conclusion. Expanding $S_\alpha-S_{\alpha'}$ using $S_\alpha=\frac1{\cos\alpha}(\mathrm{Id}+T_\alpha S^{(2)}_\alpha\iota)$ gives four terms. Each
  tends to $0$ in $\mathcal L(C_l')$ as $\alpha'\to\alpha$. $\square$

### 2.5 Constants
Put $\kappa=3M_SL_1$, $\Gamma_0=\min\{\gamma/4,\,1/(32\kappa^2)\}$ and $s_0=\min\{\Gamma_0,(\Gamma_0/(2\kappa))^{2/3}\}$. Then:
- (K1) $s_0+\Gamma_0\le\gamma/2$;
- (K2) $\kappa\sqrt{s_0+\Gamma_0}\le\kappa\sqrt{2\Gamma_0}\le\frac14$;
- (K3) $\kappa s_0^{3/2}\le\Gamma_0/2$.

---

## 3. The corrector: one common ball and the parametric contraction principle

Let $\Lambda=[0,s_0]\times J_0$ and $X=\{\varphi\in C_l':\lVert\varphi\rVert\le\Gamma_0\}$. $X$ is complete, since $C_l'$ is a closed
subspace of $C(\mathbb R/2\pi\mathbb Z)$. For $(s,\alpha)\in\Lambda$ and $\varphi\in X$, the function $\rho=1+s\cos l\theta+\varphi$ lies in
$C_l$ and satisfies $\lVert\rho-1\rVert\le s+\Gamma_0\le\gamma/2$, so B3 and B4 apply. Put
$$H(s,\alpha,\varphi)=\varphi-S_\alpha PF_\alpha(1+s\cos(l\theta)+\varphi).$$
This is the paper's $H_s$ (p. 105) with the dependence on $\alpha$ made explicit. By B3(e) and B5, $H(s,\alpha,X)\subset C_l'$.

**B6** [proved; uniform version of Claim 4.2, pp. 105–106]. For all $(s,\alpha)\in\Lambda$:
- (a) $\lVert H(s,\alpha,0)\rVert\le\kappa s^{3/2}$;
- (b) $\lVert H(s,\alpha,\varphi_1)-H(s,\alpha,\varphi_2)\rVert\le\frac14\lVert\varphi_1-\varphi_2\rVert$ on $X$;
- (c) $H(s,\alpha,X)\subset X$.

*Proof.* We have the identity $F_\alpha(\rho_1)-F_\alpha(\rho_2)=(\cos\alpha-T_\alpha)(\rho_1-\rho_2)-\mathcal N_\alpha(\rho_1,\rho_2)$.

(a) Take $\rho_1=1+s\cos l\theta$ and $\rho_2=1$. Then $F_\alpha(1+s\cos l\theta)=s\mu_l(\alpha)\cos l\theta-\mathcal N_\alpha$, and
$P\cos l\theta=0$. So $H(s,\alpha,0)=S_\alpha P\mathcal N_\alpha$, and B3(a) with $\Gamma=s$ gives the bound
$M_S\cdot3\cdot L_1s^{3/2}$.

(b) Here $\rho_1-\rho_2=\varphi_1-\varphi_2\in C_l'$, so $S_\alpha P(\cos\alpha-T_\alpha)(\varphi_1-\varphi_2)=\varphi_1-\varphi_2$. Hence
$H(\varphi_1)-H(\varphi_2)=S_\alpha P\mathcal N_\alpha(\rho_1,\rho_2)$. Its norm is at most $3M_SL_1\sqrt{s+\Gamma_0}\lVert\varphi_1-\varphi_2\rVert$,
which is at most $\frac14\lVert\varphi_1-\varphi_2\rVert$ by (K2).

(c) $\lVert H(\varphi)\rVert\le\kappa s^{3/2}+\frac14\Gamma_0\le\frac34\Gamma_0$ by (K3). $\square$

**B7** [proved; standard]. *Parametric contraction principle.* Let $(X,d)$ be complete and $\Lambda$ a metric space. Let
$H:\Lambda\times X\to X$ satisfy $d(H(\lambda,x),H(\lambda,y))\le q\,d(x,y)$ with $q<1$ independent of $\lambda$, and suppose
$\lambda\mapsto H(\lambda,x)$ is continuous for each $x$. Then the fixed point $x(\lambda)$ is continuous, with
$d(x(\lambda),x(\lambda_0))\le(1-q)^{-1}d\big(H(\lambda,x(\lambda_0)),H(\lambda_0,x(\lambda_0))\big)$.

*Proof.* $d(x(\lambda),x(\lambda_0))\le d(H(\lambda,x(\lambda)),H(\lambda,x(\lambda_0)))+d(H(\lambda,x(\lambda_0)),H(\lambda_0,x(\lambda_0)))$,
and the first term is at most $q\,d(x(\lambda),x(\lambda_0))$. $\square$

**B8** [proved]. For $\varphi\in X$ and $(s,\alpha),(s',\alpha')\in\Lambda$:
$$\lVert H(s,\alpha,\varphi)-H(s',\alpha',\varphi)\rVert\le\omega(\lvert s-s'\rvert,\lvert\alpha-\alpha'\rvert)
:=\tfrac32L_2\gamma\,\omega_S(\lvert\alpha-\alpha'\rvert)+3M_S\big(L_2\lvert s-s'\rvert+L_3\lvert\alpha-\alpha'\rvert\big),$$
where $\omega_S(b)=\sup\{\lVert S_\alpha-S_{\alpha'}\rVert:\alpha,\alpha'\in J_0,\lvert\alpha-\alpha'\rvert\le b\}\to0$ by B5 and compactness.

*Proof.* Let $\rho=1+s\cos l\theta+\varphi$ and $\rho'=1+s'\cos l\theta+\varphi$. Then
$H(s,\alpha,\varphi)-H(s',\alpha',\varphi)=-(S_\alpha-S_{\alpha'})PF_\alpha(\rho)-S_{\alpha'}P\big(F_\alpha(\rho)-F_{\alpha'}(\rho')\big)$. Use:
- $\lVert F_\alpha(\rho)\rVert\le L_2\gamma/2$ (B3(c));
- $\lVert F_\alpha(\rho)-F_{\alpha'}(\rho)\rVert\le L_3\lvert\alpha-\alpha'\rvert$ (B4);
- $\lVert F_{\alpha'}(\rho)-F_{\alpha'}(\rho')\rVert\le L_2\lvert s-s'\rvert$ (B3(b), since $\lVert\cos l\theta\rVert=1$). $\square$

**B9** [proved]. Let $\varphi_{s,\alpha}$ be the unique fixed point of $H(s,\alpha,\cdot)$ in $X$. Put
$\rho_{s,\alpha}=1+s\cos l\theta+\varphi_{s,\alpha}$ and $K_{s,\alpha}=K[\rho_{s,\alpha}]$. Then:
- (a) $\lVert\varphi_{s,\alpha}\rVert\le\frac43\kappa s^{3/2}$, since $\lVert\varphi\rVert\le\frac14\lVert\varphi\rVert+\kappa s^{3/2}$; and
  $\varphi_{0,\alpha}=0$, since $H(0,\alpha,0)=-S_\alpha PF_\alpha(1)=0$.
- (b) $(s,\alpha)\mapsto\varphi_{s,\alpha}\in C_l'$ is uniformly continuous on $\Lambda$, with
  $\lVert\varphi_{s,\alpha}-\varphi_{s',\alpha'}\rVert\le\frac43\omega(\lvert s-s'\rvert,\lvert\alpha-\alpha'\rvert)$. This follows from B7 with
  B6(b), (c) and B8.
- (c) $(s,\alpha)\mapsto\rho_{s,\alpha}\in C_l$ is continuous, and so is $(s,\alpha)\mapsto K_{s,\alpha}$ in the Hausdorff metric, since
  $d_H(K[\rho],K[\rho'])\le\lVert\rho-\rho'\rVert$. (For $te(\theta)\in K[\rho]$, the point $\min(t,\rho'(\theta))e(\theta)\in K[\rho']$ is
  within $\lVert\rho-\rho'\rVert$; then argue symmetrically.)
- (d) Consistency with the paper: any fixed point of $H(s,\alpha,\cdot)$ of norm at most $\Gamma_0$ equals $\varphi_{s,\alpha}$. In
  particular the paper's $\varphi_s$ (p. 106), which lies in the ball of radius $2L(\alpha,l)s^{3/2}$, coincides with $\varphi_{s,\alpha}$
  once $2L(\alpha,l)s^{3/2}\le\Gamma_0$.

The hypotheses of B7 have been checked from the paper's estimates as follows.
- $X$ is common to all parameters and complete.
- Self-map and a uniform contraction constant $q=\frac14$: B6, from P-L via B3 and Claim 4.1 via B5.
- Continuity in the parameter: B8, from P-L via B3 and B4, and B5.

---

## 4. Step (1): the scalar error $E$

**B10** [proved]. Define $E(s,\alpha)=a_l\big(F_\alpha(\rho_{s,\alpha})\big)$ on $\Lambda$. Then:
- (a) $F_\alpha(\rho_{s,\alpha})=E(s,\alpha)\cos(l\theta)$, so this is the paper's $E$ (p. 106), and $E(s,\alpha)=F_\alpha(\rho_{s,\alpha})(0)$;
- (b) $E$ is continuous on $\Lambda$;
- (c) $\lvert E(s,\alpha)-\mu_l(\alpha)s\rvert\le C_Es^{3/2}$ on $\Lambda$, with $C_E=L_1+\frac43\kappa L_2$ (cf. p. 107).

*Proof.*
(a) The fixed-point equation gives $S_\alpha PF_\alpha(\rho_{s,\alpha})=0$. Applying $\cos\alpha-T_\alpha$ gives $PF_\alpha(\rho_{s,\alpha})=0$.
Since $F_\alpha(\rho_{s,\alpha})\in C_l$ by B3(e), §1.1 gives the claim.

(b) $\lvert E(s,\alpha)-E(s',\alpha')\rvert\le\lVert F_\alpha(\rho_{s,\alpha})-F_{\alpha'}(\rho_{s',\alpha'})\rVert\le L_3\lvert\alpha-\alpha'\rvert+L_2\lVert\rho_{s,\alpha}-\rho_{s',\alpha'}\rVert$
by B4 and B3(b). This tends to $0$ by B9(c).

(c) $F_\alpha(\rho_{s,\alpha})=s\mu_l(\alpha)\cos l\theta-\mathcal N_\alpha(1+s\cos l\theta,1)+\mathcal R$. Here
$\lVert\mathcal N_\alpha\rVert\le L_1s^{3/2}$ (B3(a)), and $\mathcal R=F_\alpha(\rho_{s,\alpha})-F_\alpha(1+s\cos l\theta)$ has norm at most
$L_2\lVert\varphi_{s,\alpha}\rVert\le\frac43\kappa L_2s^{3/2}$. Evaluate (a) at $\theta=0$. $\square$

**B11** [proved]. For $\eta\in(0,\eta_0]$ put $m_\eta=\min\{\mu_l(\alpha_l-\eta),-\mu_l(\alpha_l+\eta)\}$. By B1 and the choice of $\eta_0$,
$m_\eta\ge\frac12\lvert\mu_l'(\alpha_l)\rvert\eta>0$. Put $s_*(\eta)=\min\{s_0,(m_\eta/(2C_E))^2\}$. Then for $0<s\le s_*(\eta)$:
$$E(s,\alpha_l-\eta)\ge\tfrac12m_\eta s>0,\qquad E(s,\alpha_l+\eta)\le-\tfrac12m_\eta s<0 .$$
So for $0<s_1<s_2\le s_*(\eta)$, $E$ is continuous on $Q=[s_1,s_2]\times[\alpha_l-\eta,\alpha_l+\eta]$, positive on the lower horizontal side
and negative on the upper one. This is task step (1).

For each fixed $s$ the intermediate value theorem then gives the paper's $\alpha(s)$ (p. 107). Moreover, every zero $(s,\alpha)\in\Lambda$ of
$E$ satisfies $\lvert\alpha-\alpha_l\rvert\le\frac{2C_E}{\lvert\mu_l'(\alpha_l)\rvert}s^{1/2}$. Indeed
$\lvert\mu_l(\alpha)\rvert\ge\frac12\lvert\mu_l'(\alpha_l)\rvert\lvert\alpha-\alpha_l\rvert$ on $J_0$ by the mean value theorem.

---

## 5. Step (2): a crossing lemma of plane topology

**B12** [proved; classical, cf. Engelking, *General Topology*, §6.1]. In a compact Hausdorff space $X$, the quasi-component
$\mathcal Q(x)=\bigcap\{C:C\text{ clopen},\,x\in C\}$ is connected.

*Proof.* Suppose $\mathcal Q(x)=Q_1\sqcup Q_2$ with $Q_1,Q_2$ closed and nonempty, and $x\in Q_1$. By normality choose disjoint open
$U_i\supset Q_i$. The closed sets $C\setminus(U_1\cup U_2)$, for $C$ clopen containing $x$, have empty intersection. By compactness a finite
intersection $C'$ of such $C$ satisfies $C'\subset U_1\cup U_2$. Then $C'\cap U_1=C'\setminus U_2$ is clopen and contains $x$. Hence
$\mathcal Q(x)\subset U_1$, so $Q_2=\emptyset$, a contradiction. $\square$

**B13** [proved; Whyburn's separation lemma]. Let $X$ be compact Hausdorff and $A,B\subset X$ disjoint and closed, and suppose no
connected subset of $X$ meets both. Then $X=X_A\sqcup X_B$ with $X_A,X_B$ clopen, $A\subset X_A$ and $B\subset X_B$.

*Proof.* Let $a\in A$. $\mathcal Q(a)$ is connected (B12) and contains $a$, so it misses $B$. The closed sets $C\cap B$, for $C$ clopen
containing $a$, have empty intersection in the compact set $B$. So some clopen $C_a\ni a$ misses $B$. Finitely many $C_{a_i}$ cover $A$.
Put $X_A=\bigcup_iC_{a_i}$ and $X_B=X\setminus X_A$. $\square$

**PM** [quoted; standard, equivalent to Brouwer's fixed point theorem]. C. Miranda, *Un'osservazione su un teorema di Brouwer*, Boll. Un.
Mat. Ital. (2) 3 (1940) 5–7; short proof in W. Kulpa, *The Poincaré–Miranda theorem*, Amer. Math. Monthly 104 (1997) 545–550.
Case $n=2$: let $\Phi=(\Phi_1,\Phi_2):[a,b]\times[c,d]\to\mathbb R^2$ be continuous, with $\Phi_1(a,y)\le0\le\Phi_1(b,y)$ for all $y$ and
$\Phi_2(x,c)\le0\le\Phi_2(x,d)$ for all $x$. Then $\Phi$ has a zero.

**B14** [proved from B13 and PM] (crossing lemma). Let $f:R=[a,b]\times[c,d]\to\mathbb R$ be continuous with $f<0$ on $[a,b]\times\{c\}$ and
$f>0$ on $[a,b]\times\{d\}$. Then $Z=f^{-1}(0)$ contains a compact connected set meeting both $\{a\}\times[c,d]$ and $\{b\}\times[c,d]$.

*Proof.* $Z$ is compact. Put $A=Z\cap(\{a\}\times[c,d])$ and $B=Z\cap(\{b\}\times[c,d])$. Suppose no connected subset of $Z$ meets both.
By B13, $Z=Z_A\sqcup Z_B$ with $Z_A\supset A$ and $Z_B\supset B$ compact. Put $M_1=(\{a\}\times[c,d])\cup Z_A$ and
$M_2=(\{b\}\times[c,d])\cup Z_B$.

These are compact and nonempty, and they are disjoint: $Z_B\cap(\{a\}\times[c,d])\subset Z_B\cap A=\emptyset$, and symmetrically. So
$g=\frac{d(\cdot,M_1)-d(\cdot,M_2)}{d(\cdot,M_1)+d(\cdot,M_2)}$ is continuous, with $g=-1$ on $M_1$ and $g=+1$ on $M_2$.

PM applied to $\Phi=(g,f)$ gives $z$ with $f(z)=0$ and $g(z)=0$. But $f(z)=0$ means $z\in Z\subset M_1\cup M_2$, so $\lvert g(z)\rvert=1$, a
contradiction. Hence some connected $C\subset Z$ meets $A$ and $B$. Its closure, which lies in $Z$, is the required compact connected
set. $\square$

**B15** [proved]. Apply B14 to $f=-E$ on $Q$ from B11, with $(x,y)=(s,\alpha)$. The zero set $\{E=0\}\cap Q$ contains a compact connected
$\mathcal C$ meeting $\{s_1\}\times[\alpha_l-\eta,\alpha_l+\eta]$ and $\{s_2\}\times[\alpha_l-\eta,\alpha_l+\eta]$. This is task step (2).

---

## 6. Step (4): solution bodies, affine rigidity, and the invariant

**B16** [proved]. Let $(s,\alpha)\in\Lambda$ with $s>0$ and $E(s,\alpha)=0$. Put $K=K_{s,\alpha}$ and $\delta=\delta(\alpha)$. Then:
- (a) $K_\delta=\cos\alpha\cdot K$, that is, $K^D=\cos\alpha\cdot K$ with $D=\delta(\alpha)/\mathrm{vol}_2K\in(0,1)$;
- (b) $K$ is a convex body (p. 107: "and, therefore, convex as well");
- (c) $K$ is invariant under the rotation $R_{2\pi/l}$ and under $(x,y)\mapsto(x,-y)$;
- (d) $(1-\frac\gamma2)B\subset K\subset(1+\frac\gamma2)B$.

*Proof.*
(a) $F_\alpha(\rho_{s,\alpha})=0$ (B10(a)) says $\rho_{K_\delta}=\cos\alpha\,\rho_K$. Both $K_\delta$ (B3(d)) and $\cos\alpha K$ are star bodies
determined by their continuous radial functions. Also $D<1$, because $\delta<\pi/2<\pi(1-\gamma/2)^2\le\mathrm{vol}_2K$.

(b) $K=(\cos\alpha)^{-1}K_\delta$, and $K_\delta$ is a convex body.

(c) $\rho_{s,\alpha}\in C_l$.

(d) $\lVert\rho_{s,\alpha}-1\rVert\le s+\Gamma_0\le\gamma/2$. $\square$

**B17** [proved] (task step (4), first part; NOTE F2).
- (a) Let $K,K'\subset\mathbb R^2$ be compact with nonempty interior. Suppose both are *centred* (centroid $0$) and *isotropic* in the
  sense of p. 101, i.e. the inertia matrix $\mathcal I(K)=\int_Kyy^{\mathsf T}dy$ equals $c_K\mathrm{Id}$, and likewise for $K'$. If
  $A(x)=Mx+b$ with $\det M\ne0$ maps $K$ onto $K'$, then $b=0$ and $M=\lambda U$ with $\lambda=\lvert\det M\rvert^{1/2}$ and $U\in O(2)$.
- (b) If $l\ge3$ and $R_{2\pi/l}K=K$, then $K$ is centred and isotropic.

So any affine map between two bodies $K_p,K_q$ of B16 is $x\mapsto\lambda Ux$ with $U$ a rotation **or a reflection**.

*Proof.*
(a) Centroids: the centroid of $A(K)$ is $M\cdot\mathrm{cen}(K)+b$, because $A$ pushes the uniform measure forward to the uniform
measure. So $b=0$. Inertia: $\mathcal I(MK)=\lvert\det M\rvert M\mathcal I(K)M^{\mathsf T}$. So
$c_{K'}\mathrm{Id}=\lvert\det M\rvert c_KMM^{\mathsf T}$ with $c_K>0$, hence $MM^{\mathsf T}=\kappa'\mathrm{Id}$ with $\kappa'>0$. Taking
determinants gives $\kappa'=\lvert\det M\rvert$. Then $U=M/\sqrt{\kappa'}$ is orthogonal.

(b) Let $R=R_{2\pi/l}$. The centroid $c$ satisfies $Rc=c$, and $1$ is not an eigenvalue of $R$, so $c=0$. Next,
$\mathcal I(K)=R\mathcal I(K)R^{\mathsf T}$, so $\mathcal I(K)$ commutes with $R$. If $\mathcal I(K)$ had two distinct eigenvalues, $R$ would
preserve each one-dimensional eigenspace and so have a real eigenvector. A rotation by $2\pi/l\in(0,\pi)$ has none. Hence $\mathcal I(K)$
is scalar.

Finally, B16(c) gives the hypotheses of (b) for $K_p$ and $K_q$. $\square$

**B18** [proved] (NOTE F3). For a compact $K$, star-shaped with respect to $0$, with continuous positive $\rho_K$, put
$a_0(K)=\frac1{2\pi}\int_0^{2\pi}\rho_K$ and $A_l(K)=\frac1\pi\big\lvert\int_0^{2\pi}\rho_K(\theta)e^{-il\theta}d\theta\big\rvert$. $A_l$ is the
amplitude $\sqrt{a^2+b^2}$ of the $l$-th harmonic $a\cos l\theta+b\sin l\theta$. Put $r(K)=A_l(K)/a_0(K)$. This is the paper's "ratio of the
total size of the component of $\rho$ at the $l$-th frequency to the size of the component at the 0-th frequency" (pp. 107–108).
Using $L^2$ norms instead multiplies $r$ by $1/\sqrt2$ and changes nothing below.

- (i) $r(\lambda UK)=r(K)$ for $\lambda>0$ and $U\in O(2)$. Here $\rho_{\lambda UK}=\lambda\,\rho_K\circ U^{-1}$; $U^{-1}e(\theta)$ is
  $e(\theta-\psi)$ for a rotation and $e(\psi-\theta)$ for a reflection. The $l$-th coefficient becomes $e^{-il\psi}\hat\rho(l)$ or
  $e^{-il\psi}\overline{\hat\rho(l)}$ (since $\rho$ is real), with the same modulus. The mean is unchanged, and dilation scales numerator and
  denominator equally.
- (ii) $\lvert r(K)-r(K')\rvert\le\frac{2+r(K')}{a_0(K)}\lVert\rho_K-\rho_{K'}\rVert$. So $r$ is continuous for the sup norm of radial functions.
- (iii) For $(s,\alpha)\in\Lambda$ with $s>0$: $r(K_{s,\alpha})=\frac s{1+m_{s,\alpha}}$, where $m_{s,\alpha}=\frac1{2\pi}\int\varphi_{s,\alpha}$ and
  $\lvert m_{s,\alpha}\rvert\le\frac43\kappa s^{3/2}\le\frac23\Gamma_0\le\frac\gamma6$. In particular $\frac s2\le r(K_{s,\alpha})\le2s$, which is
  the paper's bound (p. 108). The computation: $\varphi\in C_l'$ is orthogonal to $\cos l\theta$ and, being even, to $\sin l\theta$, so the
  $l$-th harmonic of $\rho_{s,\alpha}$ is exactly $s\cos l\theta$ and $A_l=s$.
- (iv) $(s,\alpha)\mapsto r(K_{s,\alpha})$ is continuous on $(0,s_0]\times J_0$, by (ii) and B9(c).

**B19** [proved]. Let $p,q$ be zeros of $E$ in $\Lambda$ with $s>0$.
- (a) $K_p$ is not an ellipse. If $K_p=A(B)$, then B17 applied to $B$ and $K_p$ gives $K_p=\lambda B$, so $\rho_p$ is constant; but
  $A_l(K_p)=s>0$.
- (b) $K_p$ is not centrally symmetric. A centre of symmetry would be the centroid $0$, so $\rho_p(\theta+\pi)=\rho_p(\theta)$. Since $l$ is
  odd, $\cos l(\theta+\pi)=-\cos l\theta$, which would force $a_l(\rho_p)=0\ne s$.
- (c) If $r(K_p)\ne r(K_q)$, then $K_p$ and $K_q$ are affinely non-equivalent, by B17 and B18(i).

---

## 7. Main theorem and the branch from the disk

**B20 = Theorem B** (§0) [proved modulo P-L].

*Proof.* Take $\eta_0$ and $s_0$ from §2. For $\eta$ and $0<s_1<s_2\le s_*(\eta)$, let $\mathcal C$ be the continuum of B15.
- (i) follows from B16 and B19(a), (b).
- (ii) follows from B9(c), together with the continuity of $\mathrm{vol}_2K[\rho]=\frac12\int\rho^2$ in the sup norm.
- (iii): by B18(iv), $p\mapsto r(K_p)$ is continuous on the connected set $\mathcal C$, so its image is an interval. Pick
  $p_1\in\mathcal C$ with $s=s_1$ and $p_2\in\mathcal C$ with $s=s_2$. By B18(iii), $r(K_{p_1})\le2s_1$ and
  $r(K_{p_2})\ge s_2/2\ge5s_1$. Hence $r(\mathcal C)\supseteq[2s_1,5s_1]$.

For each $v$ in this interval pick $p_v$ with $r(K_{p_v})=v$; this needs no choice, e.g. take the lexicographically least point of the
compact set $r^{-1}(v)\cap\mathcal C$. By B19(c) the bodies $K_{p_v}$ are pairwise affinely non-equivalent. So $v\mapsto[K_{p_v}]$ injects
$[2s_1,5s_1]$ into the set of affine classes. There are at most continuum many classes, since bodies are determined by continuous
functions. $\square$

With the sharper bound $\lvert m\rvert\le\gamma/6$, the interval $r(\mathcal C)$ has nonempty interior as soon as
$s_2/s_1>(1+\gamma/6)/(1-\gamma/6)$, a threshold that is at most $25/23$ because $\gamma\le1/4$. The factor $10$ is not needed.

**B21** [proved; special case of the boundary-bumping theorem, cf. Nadler, *Continuum Theory*, Ch. V]. Let $X$ be a compact connected
metric space, $p\ne q$ points of $X$, and $Y$ the component of $X\setminus\{p\}$ containing $q$. Then $p\in\overline Y$.

*Proof.* Suppose $d(p,Y)>2\varepsilon>0$. Put $X'=\{x:d(x,p)\ge\varepsilon\}$ (compact) and $A'=\{x:d(x,p)=\varepsilon\}$. Then $Y\subset X'$.
The component of $q$ in $X'$ is connected, lies in $X\setminus\{p\}$ and contains $Y$, so it equals $Y$. And $Y\cap A'=\emptyset$.

By B13 in $X'$, applied to $\{q\}$ and $A'$, there is a set $V$, clopen in $X'$, with $q\in V$ and $V\cap A'=\emptyset$. $V$ is closed in
$X$. Also $V\subset O:=\{d>\varepsilon\}$, which is open in $X$ and contained in $X'$. Writing $V=X'\cap W$ with $W$ open in $X$ gives
$V=W\cap O$, so $V$ is open in $X$. So $V$ is a nonempty proper clopen subset of $X$ (it omits $p$), contradicting connectedness. $\square$

**B22 = Corollary B′** [proved modulo P-L]. Fix $\eta\in(0,\eta_0]$ and put $s_*=s_*(\eta)$ and $J=[\alpha_l-\eta,\alpha_l+\eta]$. Then there is a
connected $\mathcal C_\infty\subset\{(s,\alpha)\in(0,s_*]\times J:E=0\}$ such that:
- (a) its $s$-projection is $(0,s_*]$;
- (b) $\overline{\mathcal C_\infty}=\mathcal C_\infty\cup\{(0,\alpha_l)\}$;
- (c) $d_H(K_p,B)\le s+\frac43\kappa s^{3/2}\to0$ along it;
- (d) $r(\{K_p:p\in\mathcal C_\infty\})\supseteq(0,s_*/2]$.

*Proof.*
- Set $\tilde E=E/s$ for $s>0$ and $\tilde E(0,\alpha)=\mu_l(\alpha)$. By B10(c),
  $\lvert\tilde E(s,\alpha)-\mu_l(\alpha_0)\rvert\le C_Es^{1/2}+\lvert\mu_l(\alpha)-\mu_l(\alpha_0)\rvert$, so $\tilde E$ is continuous on
  $[0,s_*]\times J$.
- $\tilde E$ is at least $m_\eta/2$ on $\alpha=\alpha_l-\eta$ and at most $-m_\eta/2$ on $\alpha=\alpha_l+\eta$ (B11, and B1 at $s=0$).
- B14 gives a continuum $\mathcal C_0\subset\tilde E^{-1}(0)$ meeting $s=0$ and $s=s_*$. By B1, $\tilde E^{-1}(0)\cap\{s=0\}=\{p_0\}$ with
  $p_0=(0,\alpha_l)$. So $p_0\in\mathcal C_0$, and $\mathcal C_0$ contains a point $q$ with $s=s_*$.
- Let $\mathcal C_\infty$ be the component of $\mathcal C_0\setminus\{p_0\}$ containing $q$. By B21, $p_0\in\overline{\mathcal C_\infty}$.
  Components are closed in $\mathcal C_0\setminus\{p_0\}$, so (b) holds.
- (a): the projection is connected, contains $s_*$, and has infimum $0$. (c) follows from B9(a).
- (d): $r$ is continuous on $\mathcal C_\infty$ with values in $[s/2,2s]$. Its image is an interval containing $r(K_q)\ge s_*/2$ and values
  tending to $0$. $\square$

---

## 8. What R2 does not give, and the precise missing lemma

**B23** [proved]. Let $p=(s,\alpha)$ and $q=(s',\alpha')$ be zeros of $E$ in $\Lambda$ with $s,s'>0$. Then $K_p$ and $K_q$ are affinely
equivalent if and only if $\rho_q=\frac{s'}s\rho_p$, i.e. $K_q=\frac{s'}sK_p$. In that case
$\lvert\frac{s'}s-1\rvert\le\frac{16}3\kappa\max(s,s')^{3/2}$.

*Proof.* The "if" direction is trivial. For "only if", B17 gives $A=\lambda U$.
- If $U$ is the rotation by $\psi$, then $\rho_q(\theta)=\lambda\rho_p(\theta-\psi)$. If $U$ is a reflection, then
  $\rho_q(\theta)=\lambda\rho_p(\psi-\theta)=\lambda\rho_p(\theta-\psi)$, because $\rho_p$ is even.
- The $l$-th complex Fourier coefficients are $\hat\rho_p(l)=s/2$ and $\hat\rho_q(l)=s'/2$. So $e^{-il\psi}=s'/(\lambda s)>0$, hence
  $e^{-il\psi}=1$ and $\psi\in\frac{2\pi}l\mathbb Z$. Then $\rho_p(\cdot-\psi)=\rho_p$, so $\rho_q=\lambda\rho_p$ with $\lambda=s'/s$.
- Comparing means gives $1+m_q=\frac{s'}s(1+m_p)$, and B18(iii) gives the bound. $\square$

So inside the family, coincidences of affine class are exact dilations with ratio $1+O(s^{3/2})$. Such a dilation would make $K_p$
homothetic to its bodies of flotation at two levels, $\delta(\alpha)$ (ratio $\cos\alpha$) and $\delta(\alpha')(s/s')^2$ (ratio $\cos\alpha'$),
by the scaling identity of B4. The two levels are distinct when $s\ne s'$: equal levels force $\cos\alpha=\cos\alpha'$, hence $\alpha=\alpha'$
and $s=s'$. R2 cannot exclude this, because it has no control of how many zeros $\alpha$ there are for a given $s$.

**Lemma (M)** [open; R1 territory, not attempted]. There exist $s^\dagger\in(0,s_0]$, an interval $J^\dagger\ni\alpha_l$, and a continuous
$\alpha^\dagger:(0,s^\dagger]\to J^\dagger$ with the following two properties.
- $\{E=0\}\cap((0,s^\dagger]\times J^\dagger)=\mathrm{graph}\,\alpha^\dagger$.
- $m(s):=m_{s,\alpha^\dagger(s)}$ satisfies $\lvert m(s)-m(s')\rvert<\frac{\lvert s-s'\rvert}{2\max(s,s')}$ for $s\ne s'$.

Under (M), $s\mapsto K_s:=K_{s,\alpha^\dagger(s)}$ is a continuous family (B9), and its members are pairwise affinely non-equivalent for
distinct $s$. Proof: for $s<s'$, $r(s)=r(s')$ iff $(s'-s)(1+m(s))=s(m(s')-m(s))$, which (M) excludes since $1+m\ge\frac12$; then apply
B23. The first part of (M) would follow from strict monotonicity of $E(s,\cdot)$. That in turn needs a mixed estimate
$\lvert[E-s\mu_l](s,\alpha)-[E-s\mu_l](s,\alpha')\rvert=o(s)\lvert\alpha-\alpha'\rvert$, which P-L does not provide: its error terms at
$\alpha$ and $\alpha'$ are different functions and cannot be subtracted. B11 shows only that all zeros lie in
$\lvert\alpha-\alpha_l\rvert\le Cs^{1/2}$.

---

## 9. Gaps and imprecisions in the paper itself (journal pages; all minor, all repaired above)

- **G1** (p. 107, "Thus, the fixed point φs also depends on α continuously."). The contraction ball of Claim 4.2 has radius
  $\Gamma=2L(\alpha,l)s^{3/2}$, which depends on $\alpha$. The parametric contraction principle needs one invariant set and one
  contraction constant for all parameters. The ingredients are stated (p. 106: "L(α, l) stays bounded and γ(α) stays separated from 0 as
  long as α stays close to αl"), but the common ball is not. Repaired by B6, with the fixed ball $X$ of radius $\Gamma_0$, and the identity
  in B9(d).
- **G2** (pp. 106–107). Continuity is proved only in $\alpha$ for fixed $s$. Joint continuity in $(s,\alpha)$, needed for any connectedness
  argument, is not addressed. Repaired by B8, since $s$ enters only through $F_\alpha(1+s\cos l\theta+\varphi)$, which is Lipschitz in $s$.
- **G3** (p. 106, scaling argument). The bound "$\lVert\rho_{t^2\delta}-\rho_\delta\rVert_C\le\dots\le L\lvert t^2-1\rvert$" is local: it needs
  $t^{-1}\rho$ to stay in the range of Lemma 2.3. It also uses $\lVert(t^{-1}\rho)_\delta\rVert_C\le2$ without proof. Repaired by B3(d)
  ($\rho_\delta\le1+\Gamma$) and by globalising through subdivision (B4).
- **G4** (p. 107, "the only chance to map it affinely to another Ks′ … is to use a combination of rotation and dilation (any other affine
  transformation will destroy the isotropic position or shift Ks off center, or both)"). This is stated without proof, and it is
  incomplete: reflections are also possible, since $(x,y)\mapsto(x,-y)$ maps $K_s$ onto itself. The invariant is reflection-invariant,
  so the conclusion survives. Proof in B17 and B18(i).
- **G5** (pp. 107–108). "Total size" is undefined, and "this ratio for Ks lies between s/2 and 2s" is not proved. With the amplitude it
  equals $s/(1+m_{s,\alpha})$ with $\lvert m\rvert\le\frac43\kappa s^{3/2}$ (B18(iii)); with $L^2$ norms it equals $s/(\sqrt2(1+m))$. Both
  lie in $[s/2,2s]$.
- **G6** (p. 104, "actually even a countable set (indexed by l) of one-parametric (with parameter s) families of solutions"). The rigorous
  part (p. 107) gives, for each small $s$, at least one $\alpha(s)$ via the intermediate value theorem, but neither uniqueness nor
  continuity of $\alpha(s)$. So "one-parametric family" is not established; this is exactly P144-Q2. R2 gives a connected set, not a
  curve (§8).
- **G7** (p. 93, "for every θ ∈ R, there is a unique t(θ)"). This is used for star-shaped, possibly non-convex bodies. It is true by
  connectedness of the interior (§1.1), but the paper does not justify it. Also, the requirement that $\gamma(I)$ in Lemma 2.3 enforce the
  hypothesis of Claim 2.1 (which gives $t_->0$) is implicit. Not a gap in substance.

No error was found in Lemma 2.3, Claims 2.1, 2.2, 4.1, 4.2, or in the asymptotics $E=\mu_ls+O(s^{3/2})$.

---

## 10. Numerical sanity checks [numerical; used in no proof]
Python/scipy, double precision. $\beta_l$ was found by Brent's method on $h$. $c_l$ here is
$\min(\lvert\mu_0(\alpha_l)\rvert,\min_{2\le m\le2\cdot10^5}\mu_{ml}(\alpha_l))$, evaluated at $\alpha_l$ only. "Sign pattern" means $\mu_l>0$ on
a 20001-point grid left of $\alpha_l$ and $\mu_l<0$ right of it, inside $(\frac\pi2-\frac\pi{2l},\frac\pi2)$.

| $l$ | $\beta_l$ | $\alpha_l$ | $\mu_l'(\alpha_l)$ (B1 formula = finite difference) | $c_l$ (argmin) | $\mu_0(\alpha_l)$ | sign pattern |
|---|---|---|---|---|---|---|
| 5 | 0.7456521 | 1.4216659 | −1.652643 | 0.047775 ($m=2$) | −1.2890 | yes |
| 9 | 0.7410831 | 1.4884538 | −1.667206 | 0.026724 ($m=2$) | −1.4113 | yes |
| 13 | 0.7400396 | 1.5138702 | −1.670549 | 0.018530 ($m=2$) | −1.4594 | yes |
| 21 | 0.7394502 | 1.5355844 | −1.672440 | 0.011481 ($m=2$) | −1.5013 | yes |
| 101 | 0.7391009 | 1.5634785 | −1.673561 | 0.002388 ($m=2$) | −1.5562 | yes |

$\beta_l\to0.7390851$, the root of $\cos\beta=\beta$, as stated on p. 103. These numbers agree with B1 and B2. They say nothing about the
constants of Lemma 2.3, which are not explicit in the paper and are not needed.

## Post-audit fixes (applied by the coordinator, 2026-12-06 00:05 PT, from audit_hostile_B.md)
1. The bound on zeros in B11 is stated for s > 0 only (at s = 0, E ≡ 0).
2. The connected set C_∞ is not closed; wherever the word "continuum" (compact connected set) is used for it, read "the closure of
   C_∞", which is a continuum meeting both vertical sides. Neither fix affects any argument.
