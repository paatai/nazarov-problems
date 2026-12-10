# Constructor G (seventh pass): Lemma S, target `projection-body-fixed-points` (N108)

Curated by Paata Ivanisvili

Status of the target: **Lemma S is not proved here.** This pass proves a new sufficient condition localized to the
equatorial half (Theorem G1), a non-nesting principle for solutions of $\Pi K=TK$ and $\Pi^2K=cK$ in every dimension
$d\ge3$ (Theorem G2), and a classification of the simplest hypothetical counterexamples (Proposition G3). It isolates
one missing lemma (§6).

References "Paper 94" are to `paper/projection-body-fixed-points/main.tex` (version 4), cited by its LaTeX labels.
"[B]" and "[C]" are `constructor_B.md` and `constructor_C.md`. Numerical scripts are in `code_G/`.

---

## 0. Summary

Throughout, $w(x)=\frac2\pi\sqrt{(1-x)/x}$ and $u(x)=\frac2\pi\sqrt{x/(1-x)}$ on $(0,1)$. Both are positive with
$\int_0^1w=\int_0^1u=1$. For $\psi\in C[0,1]$,
$$W(s)=\int_0^1w(x)\psi(sx)\,dx,\qquad U(s)=\int_0^1u(x)\psi(sx)\,dx,$$
and the scalar equation is
$$\textup{(E)}\qquad \psi(1-s)=U(s)W(s).$$
By Paper 94 (Prop. `prop:reduction`, Lemma `lem:L1`, Thm. `thm:regularity`, and §`sec:open`, "What is proved, and what
is missing"), for zonoids whose generating measure has a density in $L^p(\mathbb S^2)$ with $p>2$, Lemma S is equivalent
to the statement that $\psi\equiv1$ is the only positive $C^\infty[0,1]$ solution of (E).

| # | Statement | Tag |
|---|---|---|
| G0 | Differentiated equation: for $\psi\in C^1[0,1]$ solving (E) on an interval $I$, $\ \psi'(1-s)=-\int_0^1[W(s)u(x)+U(s)w(x)]\,x\,\psi'(sx)\,dx$ on $I$. | [proved] |
| **G1** | **Reflection at the self-dual point.** Let $\psi\in C^1[0,1]$, real-valued, solve (E) for $0\le s\le\frac12$, with $U(\frac12)>0$ and $W(\frac12)>0$ (automatic if $\psi\ge0$, $\psi\not\equiv0$ on $[0,\frac12]$). If $\psi$ is monotone on $[0,\frac12]$, then $\psi\equiv1$. | [proved] |
| G1.1 | Every positive nonconstant $C^1$ solution of (E) has $\psi'$ taking both signs in $(0,\frac12)$, hence a local extremum there (latitude strictly between $0^\circ$ and $45^\circ$). | [proved] |
| G1.2 | Geometric form: if the generating measure of a zonoid of revolution $Z$ with $\Pi Z=\operatorname{diag}(a,a,b)Z$ has an $L^p$ density ($p>2$), and the curvature function of the normalized body $DZ$ is monotone in the polar angle $\theta$ of the normal on $[\frac\pi4,\frac\pi2]$, then $Z$ is an ellipsoid. | [proved] |
| G1.3 | The hypothesis $U(\frac12)>0$ cannot be dropped: the sign-changing analytic solution $S_1$ of Paper 94 is strictly decreasing on $[0,\frac12]$, but $U(\frac12)=-0.6187<0$. | [numerical] |
| **G2** | **Non-nesting.** In $\mathbb R^d$, $d\ge3$: two convex bodies with $\Pi K=TK$, $\Pi L=TL$ (same $T\in GL(d)$), or with $\Pi^2K=cK$, $\Pi^2L=cL$ (same $c$), are never nested unless equal. More generally, a sub-solution contained in a solution equals it, and so does a super-solution containing a solution. | [proved] |
| G2.1 | Consequences for $\Pi^2K=cK$ in $\mathbb R^3$: the John ellipsoid has volume $\le\frac{4c}{3\pi^2}$ and the Löwner ellipsoid $\ge\frac{4c}{3\pi^2}$; every inscribed (circumscribed) origin-symmetric prism has volume $\le c/8$ ($\ge c/8$). In each case equality holds only if $K$ is that ellipsoid or prism. | [proved] |
| G2.2 | Consequences for Lemma S: a strictly convex solution $\hat K$ of $\Pi\hat K=\pi\hat K$ crosses (neither contains nor lies in) $B^3$, every rotation of the cylinder $C^*=\frac{\sqrt\pi}2B^2\times[-\frac\pi4,\frac\pi4]$, every rotation of the cube $[-\frac\pi4,\frac\pi4]^3$, every origin-centred ellipsoid of volume $\lvert B^3\rvert$ (other than $\hat K$) and every origin-symmetric prism of volume $\pi^3/8$. For bodies of revolution, $\frac\pi4<\int_0^1\psi<\frac\pi2$. | [proved] |
| G3 | Simplest counterexamples: a positive nonconstant $C^1$ solution of (E) that is unimodal has its peak in $(0,\frac12)$ and $\psi(0)<1$; one that is U-shaped has its bottom in $(0,\frac12)$ and $\psi(0)>1$. A monotone one does not exist. | [proved] |
| G4 | Exact Minkowski identity: $4\pi\bar f(\bar f-1)=\frac1{8\pi^2}\sum_{k\ge1}(2k(2k+1)-2)\lambda_{2k}^2\lVert f_{2k}\rVert_2^2$ for the curvature function $f$ of a $C^2_+$ solution of $\Pi\hat K=\pi\hat K$, where $\lambda_n$ are the cosine-transform eigenvalues. It gives only $\bar f\ge1$. | [proved], known in substance |
| — | Failed routes: Hilbert metric, integrated identities, Jensen family, zero counting against known solutions, total positivity, monotone iteration, ellipsoid/cylinder comparison (§5). | [failed] |
| — | Missing lemma (§6): every positive solution of (E) is monotone on $[0,\frac12]$. By G1 this is sufficient (and, trivially, necessary) for Lemma S in the $L^p$ class. | open |

No positive nonconstant solution of (E) was found or claimed.

---

## 1. Setting and facts used

**Facts from Paper 94** (all proved there):

* **(F1)** Thm. `thm:scalar`: for $\psi\in C[0,1]$, $\psi\ge0$, $\psi\not\equiv0$, and $K=Z(\psi(v_3^2))$, $\Pi K=2\pi^2K$
  if and only if (E) holds. The body $\hat K=K/2\pi$ has curvature function $\psi(v_3^2)$ and principal radii $U(s)$,
  $W(s)$ at the normals of polar angle $\theta$, $s=\sin^2\theta$ (Prop. `prop:forms`(d)).
* **(F2)** Thm. `thm:regularity`: if $\psi\ge0$, $\psi\not\equiv0$, $\psi\in L^p(0,1)$ with $p>2$, and (E$'$) holds,
  then $\psi$ agrees a.e. with a positive function in $C^\infty[0,1]$ solving (E).
* **(F3)** Proof of Thm. F (§"Proofs of Theorems E, F and G") with Prop. `prop:reduction` and Lemma `lem:L1`: if $Z$ is
  a zonoid of revolution about $\mathbb Re_3$ with $\Pi Z=\operatorname{diag}(a,a,b)Z$ and an absolutely continuous
  generating measure, there is $D=\operatorname{diag}(\alpha',\alpha',\beta')$ such that $K=DZ$ satisfies
  $\Pi K=2\pi^2K$, $K=Z(\psi(v_3^2))$, and (E$'$) holds. $Z$ is an ellipsoid if and only if $\psi\equiv1$ a.e. An
  $L^p(\mathbb S^2)$ density gives $\psi\in L^p(0,1)$, since
  $\int_{\mathbb S^2}\lvert\psi(v_3^2)\rvert^p=2\pi\int_0^1\lvert\psi\rvert^pt^{-1/2}dt\ge2\pi\lVert\psi\rVert_p^p$.
  Linear maps preserve $L^p$ densities (§`sec:open`).
* **(F4)** Thm. `thm:jensen` (Theorem G): for the curvature function $f$ of $\hat K$, $\int_{\mathbb S^2}\log f\le0$,
  with equality only for $\hat K=B^3$. Remark `rem:moments`(a) (Minkowski): $\langle f\rangle\ge1$.
* **(F5)** Prop. `prop:jets`: $\psi(1)=\psi(0)^2$ and $\psi'(1)=-\psi(0)\psi'(0)$ for smooth solutions.

**Lemma G0 (differentiated equation)** [proved]. Let $\psi\in C^1[0,1]$ and $0<\sigma\le1$. Then $U,W\in C^1[0,1]$ with
$$W'(s)=\int_0^1w(x)\,x\,\psi'(sx)\,dx,\qquad U'(s)=\int_0^1u(x)\,x\,\psi'(sx)\,dx .$$
If (E) holds for $s\in[0,\sigma]$, then for $s\in[0,\sigma]$ (one-sided at $s=\sigma$)
$$\textup{(E}''\textup{)}\qquad \psi'(1-s)=-\int_0^1k_s(x)\,x\,\psi'(sx)\,dx,\qquad k_s(x):=W(s)u(x)+U(s)w(x).$$

*Proof.* $\partial_s[\psi(sx)]=x\psi'(sx)$ is bounded by $\lVert\psi'\rVert_\infty$, and $u,w\in L^1(0,1)$, so
differentiation under the integral sign is justified by dominated convergence. The same bound and continuity of
$\psi'$ give continuity of $U'$ and $W'$. Differentiate both sides of (E) on $[0,\sigma]$. The left side
$s\mapsto\psi(1-s)$ has derivative $-\psi'(1-s)$, and the right side has derivative $U'W+UW'$. At $s=\sigma$ both sides
are $C^1$ functions on $[0,1]$ that agree on $[0,\sigma]$, so their left derivatives at $\sigma$ agree, and these equal
the two-sided derivatives. $\square$

**Remark (structure of (E)).** For $s\le\frac12$, the values $U(s)$ and $W(s)$ only involve $\psi$ on $[0,s]\subseteq[0,\frac12]$.
So (E) on $[0,\frac12]$ simply *defines* $\psi$ on $[\frac12,1]$ from $\psi_0=\psi|_{[0,1/2]}$. The case $s=\frac12$ of
(E$''$) is the condition that the glued function is differentiable at the self-dual point $t=\frac12$. Theorem G1 says
that, under the sign condition (H) below, this $C^1$ matching is incompatible with monotonicity of $\psi_0$ unless
$\psi_0\equiv1$.

---

## 2. Theorem G1: reflection at the self-dual point

**Theorem G1** [proved]. Let $\psi\in C^1[0,1]$ be real-valued and satisfy (E) for $0\le s\le\frac12$. Assume
$$U(\tfrac12)>0\quad\text{and}\quad W(\tfrac12)>0. \tag{H}$$
If $\psi$ is monotone on $[0,\frac12]$, then $\psi\equiv1$ on $[0,1]$.

Hypothesis (H) holds whenever $\psi\ge0$ on $[0,\frac12]$ and $\psi\not\equiv0$ on $[0,\frac12]$: then $\psi>0$ on a
nondegenerate interval $J\subseteq[0,\frac12]$, and $W(\frac12)=\int_0^1w(x)\psi(x/2)dx\ge\int_{2J}w(x)\psi(x/2)dx>0$,
because $w>0$ on $(0,1)$ and $\psi(x/2)\ge0$. The same argument gives $U(\frac12)>0$.

*Proof.* By (H), $k(x):=k_{1/2}(x)=W(\frac12)u(x)+U(\frac12)w(x)>0$ for $x\in(0,1)$. Lemma G0 with $\sigma=\frac12$,
at $s=\frac12$, gives
$$\psi'(\tfrac12)=-\int_0^1k(x)\,x\,\psi'(x/2)\,dx. \tag{2.1}$$
*Case 1: $\psi$ nondecreasing on $[0,\frac12]$.* Then $\psi'\ge0$ on $[0,\frac12]$; at $t=\frac12$ this is the left
derivative, a limit of nonnegative difference quotients, and it equals $\psi'(\frac12)$ because $\psi\in C^1[0,1]$.
The integrand in (2.1) is continuous and $\ge0$ on $(0,1)$, so the right side is $\le0$ while the left side is $\ge0$.
Hence $\psi'(\frac12)=0$ and $\int_0^1k(x)x\psi'(x/2)dx=0$. A nonnegative continuous integrand with zero integral
vanishes identically, and $k(x)x>0$ on $(0,1)$, so $\psi'(x/2)=0$ for $x\in(0,1)$. By continuity $\psi'\equiv0$ on
$[0,\frac12]$.
*Case 2: $\psi$ nonincreasing on $[0,\frac12]$.* All signs reverse: the left side of (2.1) is $\le0$, the right side
$\ge0$, and again $\psi'\equiv0$ on $[0,\frac12]$.
In both cases $\psi\equiv c$ on $[0,\frac12]$, and $c=U(\frac12)>0$ by (H). For $s\in[0,\frac12]$ we have
$sx\in[0,\frac12]$, so $U(s)=W(s)=c$, and (E) gives $\psi(1-s)=c^2$. Thus $\psi=c^2$ on $[\frac12,1]$. Continuity at
$\frac12$ gives $c=c^2$, so $c=1$ and $\psi\equiv1$. $\square$

**Corollary G1.1** [proved]. Let $\psi\in C^1[0,1]$ be a positive nonconstant solution of (E). Then there are
$t_\pm\in(0,\frac12)$ with $\psi'(t_-)<0<\psi'(t_+)$. In particular $\psi$ has a local extremum at some point of
$(0,\frac12)$: on the segment between $t_-$ and $t_+$ it attains an interior minimum (if $t_-<t_+$) or maximum (if
$t_+<t_-$). In terms of $\hat K$: the curvature function of $\hat K$ has a local extremum along each meridian at some
latitude strictly between $0^\circ$ and $45^\circ$.

*Proof.* Otherwise $\psi'\ge0$ or $\psi'\le0$ on $(0,\frac12)$, hence on $[0,\frac12]$ by continuity. Then $\psi$ is
monotone on $[0,\frac12]$, and Theorem G1 gives $\psi\equiv1$. $\square$

**Corollary G1.2 (geometric form)** [proved]. Let $Z\subset\mathbb R^3$ be a zonoid of revolution about $\mathbb Re_3$
with $\Pi Z=\operatorname{diag}(a,a,b)Z$, whose generating measure has a density in $L^p(\mathbb S^2)$ for some $p>2$.
Let $D$ be as in (F3), so $\Pi(DZ)=2\pi^2DZ$. If the curvature function of $DZ$, as a function of the polar angle
$\theta\in[0,\frac\pi2]$ of the normal, is monotone on $[\frac\pi4,\frac\pi2]$ (the zone $\lvert v_3\rvert\le2^{-1/2}$),
then $Z$ is an ellipsoid.

*Proof.* By (F3) and (F2), $K=DZ=Z(\psi(v_3^2))$ with $\psi$ positive and $C^\infty[0,1]$ solving (E), after
modification on a null set. The curvature function of $K$ is $4\pi^2\psi(v_3^2)$ (it is $(2\pi)^2$ times that of
$\hat K$, by (F1)). With $t=\cos^2\theta$, which decreases strictly on $[0,\frac\pi2]$, monotonicity in $\theta$ on
$[\frac\pi4,\frac\pi2]$ is monotonicity of $\psi$ on $[0,\frac12]$. Theorem G1 gives $\psi\equiv1$, and (F3) shows $Z$
is an ellipsoid. $\square$

**Remarks.**

1. *Comparison with Paper 94, Thm. `thm:monotone`.* That theorem assumes the running mean $A_\psi$ is monotone on all
   of $(0,1]$. G1 assumes $\psi$ itself is monotone on half the interval. Neither hypothesis implies the other.
2. *Why $t=\frac12$.* (E$''$) at a general $s\ge\frac12$ gives the same conclusion when $\psi$ is monotone on $[0,s]$,
   since $1-s\in[0,s]$ and $k_s>0$ for positive $\psi$. $s=\frac12$ is the smallest such interval. At $s=1$ this is a
   one-line proof that a monotone positive solution is constant. For $s<\frac12$ the point $1-s$ lies outside $[0,s]$,
   and (E$''$) only transfers sign information: if $\psi'\ge0$ on $[0,s]$ then $\psi'(1-s)\le0$.
3. *What the proof uses.* Only the first-order matching at $t=\frac12$ and (E) on $[0,\frac12]$. The jets (F5) are the
   analogous expansions at the endpoints $t=0,1$, which "do not close up" (Paper 94, §`sec:failed`). The midpoint is the
   smallest $s$ at which (E$''$) expresses $\psi'(1-s)$ through $\psi'$ on an interval containing $1-s$.
4. **Sharpness (G1.3)** [numerical]. The sign-changing solution $S_1$ of Paper 94, Table `tab:signed`
   ($\psi(0)=5.0700347870\ldots$), satisfies (E), is real-analytic near $[0,1]$, and is strictly decreasing on
   $[0,\frac12]$: on $5001$ equispaced points, $\psi'\in[-148.36,\,-0.15702]$, with the maximum at $t=\frac12$. But
   $U(\frac12)=-0.618695$ and $W(\frac12)=1.327833$, so (H) fails and $k_{1/2}$ changes sign at
   $x=-U/(W-U)\approx0.318$. (E$''$) holds on $S_1,S_2,S_3$ with maximal relative residual $\le6\times10^{-13}$ on
   $2001$ points of $[0,1]$. At $s=\frac12$, $\psi'(\frac12)+W U'+U W'$ is $3\times10^{-11}$, $1.2\times10^{-12}$ and
   $9\times10^{-11}$ for $S_1,S_2,S_3$. For $S_2$, $U(\frac12)=-0.501$ and $W(\frac12)=-1.595$; for $S_3$,
   $U(\frac12)=0.0994$ and $W(\frac12)=-1.151$. ($S_2$ and $S_3$ are not monotone on $[0,\frac12]$.) Script:
   `code_G/reflection_check.py`, output `code_G/reflection_check.json`, data read from the stored 40-digit Chebyshev
   coefficients of the blind reconstruction. These are double-precision checks of numerically found solutions, evidence
   only. They show that G1 is false for real-valued solutions without (H), and that a proof of Lemma S along these
   lines must use the positivity of the kernel at $t=\frac12$.
5. *G1 uses self-duality; no analogue for $\Pi^2K=cK$* [proved]. For a zonoid of revolution $K=Z(\psi(v_3^2))$ with
   continuous $\psi\ge0$, the proof of Thm. `thm:scalar` gives $\Pi K=Z(2\pi^2\varphi(v_3^2))$ with
   $\varphi:=(U W)[\psi](1-\cdot)$. So $\Pi^2K=cK$ is the coupled system $\varphi=\mathcal T\psi$,
   $\lambda\psi=\mathcal T\varphi$, with $\mathcal T\psi=(UW)[\psi](1-\cdot)$ and a constant $\lambda>0$. Lemma G0 at
   $s=\frac12$ now gives $\varphi'(\frac12)=-\int k^{\psi}_{1/2}x\psi'(x/2)dx$, where $k^\psi$ is built from $\psi$. If
   $\psi$ is monotone on $[0,\frac12]$, this only says that $\varphi'(\frac12)$ has the opposite sign, which is no
   contradiction. Ellipsoids of revolution realize it. For $E=\operatorname{diag}(a,a,b)B^3$,
   $\psi_E(t)\propto((1-t)/a^2+t/b^2)^{-2}$ is monotone on $[0,1]$, decreasing if $a>b$ (Paper 94, after Thm.
   `thm:scalar`). Since $\Pi E=\pi\operatorname{diag}(ab,ab,a^2)B^3$ has the reciprocal aspect ratio, $\psi_{\Pi E}$ is
   monotone in the opposite sense. G1 works because for (E) the two functions coincide ($\varphi=\psi$).

---

## 3. Theorem G2: non-nesting

Let $d\ge3$, let $\mathcal K^d$ be the convex bodies (compact, convex, with interior points) in $\mathbb R^d$, and let
$h_{\Pi K}(u)=\operatorname{vol}_{d-1}(K|u^\perp)$. Recall: $\Pi K\in\mathcal K^d$ is origin-symmetric,
$\Pi(\lambda K)=\lambda^{d-1}\Pi K$, and $\Pi(AK)=\lvert\det A\rvert A^{-t}\Pi K$ (Paper 94, (`eq:affine`)).

**Lemma G2.0** [proved]. Let $L\subseteq K$ be in $\mathcal K^d$, $d\ge3$.
(a) $\Pi L\subseteq\Pi K$.
(b) If $h_K(v)>h_L(v)$ for a unit vector $v$, then $h_{\Pi K}(u)>h_{\Pi L}(u)$ for every unit $u\perp v$.
(c) If $h_K>h_L$ on $\mathbb S^{d-1}\cap H$ for a hyperplane $H\ni0$, then there is $\varepsilon>0$ with
$(1+\varepsilon)\Pi L\subseteq\Pi K$.
(d) If $L\ne K$, then $(1+\varepsilon)\,\Pi(S\Pi L)\subseteq\Pi(S\Pi K)$ for every $S\in GL(d)$ and some
$\varepsilon=\varepsilon(S)>0$.

*Proof.* (a) $L|u^\perp\subseteq K|u^\perp$.

(b) Let $u\perp v$. The projections $A=L|u^\perp\subseteq B=K|u^\perp$ are convex bodies of the $(d-1)$-space
$u^\perp$, and $v\in u^\perp$ gives $h_B(v)=h_K(v)>h_L(v)=h_A(v)$, so $A\ne B$. Pick $y\in B\setminus A$. Since $B$ is
the closure of its relative interior and $\mathbb R^{d}\setminus A$ is open, there is $y'\in\operatorname{relint}B\setminus A$,
and a small $(d-1)$-ball around $y'$ lies in $B\setminus A$. Hence $\operatorname{vol}_{d-1}B>\operatorname{vol}_{d-1}A$.

(c) Let $w\in\mathbb S^{d-1}$. Since $\dim(H\cap w^\perp)\ge d-2\ge1$, there is a unit $v\in H\cap w^\perp$. By (b),
applied with this $v$ and $u=w$, $h_{\Pi K}(w)>h_{\Pi L}(w)$. Both support functions are continuous and positive on the
compact sphere, so $\min_w h_{\Pi K}(w)/h_{\Pi L}(w)=:1+\varepsilon>1$.

(d) By separation there is a unit $v$ with $h_K(v)>h_L(v)$, so by (b) $h_{\Pi K}>h_{\Pi L}$ on $\mathbb S^{d-1}\cap v^\perp$.
Since $h_{S\Pi K}(y)=h_{\Pi K}(S^ty)$, we get $h_{S\Pi K}>h_{S\Pi L}$ on $\mathbb S^{d-1}\cap H$ with the hyperplane
$H=S^{-t}(v^\perp)$. Also $S\Pi L\subseteq S\Pi K$ by (a). Apply (c). $\square$

**Theorem G2 (non-nesting and strict comparison)** [proved]. Let $d\ge3$ and $K,L\in\mathcal K^d$ with $L\subseteq K$.
1. If $\Pi K=TK$ and $\Pi L=TL$ for the same $T\in GL(d)$, then $L=K$.
2. If $\Pi^2K=cK$ and $\Pi^2L=cL$ for the same $c>0$, then $L=K$.
3. If $\Pi^2K=cK$ and $\Pi^2L\supseteq cL$ (sub-solution), then $L=K$. Likewise, if $\Pi^2L=cL$ and
   $\Pi^2K\subseteq cK$ (super-solution), then $L=K$. The same holds for $\Pi\,\cdot=T\,\cdot$ with "$\supseteq TL$" and
   "$\subseteq TK$".

*Proof.* (2) and (3). Suppose $L\ne K$. Let $\lambda^*=\max\{\lambda>0:\lambda L\subseteq K\}$; the maximum exists and is
finite because $L$ has interior points, $K$ is compact, and the set is closed. By Lemma G2.0(d) with $S=I$,
$(1+\varepsilon)\Pi^2L\subseteq\Pi^2K$, so in case (3) $(1+\varepsilon)cL\subseteq(1+\varepsilon)\Pi^2L\subseteq\Pi^2K=cK$.
Hence $\lambda^*\ge1+\varepsilon>1$. By Lemma G2.0(a) and homogeneity, $\lambda^*L\subseteq K$ implies
$(\lambda^*)^{(d-1)^2}\Pi^2L\subseteq\Pi^2K$, so $(\lambda^*)^{(d-1)^2}cL\subseteq cK$ and
$(\lambda^*)^{(d-1)^2}\le\lambda^*$. Since $(d-1)^2>1$, this gives $\lambda^*\le1$, a contradiction. Case (2) is the
special case $\Pi^2L=cL$. The super-solution case is symmetric: from $\lambda^*L\subseteq K$,
$cK\supseteq\Pi^2K\supseteq(\lambda^*)^{(d-1)^2}\Pi^2L=(\lambda^*)^{(d-1)^2}cL$, and
$(1+\varepsilon)cL=(1+\varepsilon)\Pi^2L\subseteq\Pi^2K\subseteq cK$.

(1) Put $S=T^{-1}$, so $K=S\Pi K$ and $L=S\Pi L$. Then $K=S\Pi(S\Pi K)$ and $L=S\Pi(S\Pi L)$. If $L\ne K$, Lemma
G2.0(d) gives $(1+\varepsilon)L\subseteq K$, so $\lambda^*>1$. On the other hand, $\lambda^*L\subseteq K$ gives
$(\lambda^*)^{d-1}L=S\Pi(\lambda^*L)\subseteq S\Pi K=K$, so $(\lambda^*)^{d-1}\le\lambda^*$ and $\lambda^*\le1$, since
$d-1>1$. The sub- and super-solution versions are the same computation. $\square$

**Remarks.**
* In the plane the statement fails: for origin-symmetric $K\subset\mathbb R^2$, $\Pi K$ is $2K$ rotated by $\frac\pi2$,
  so every such $K$ solves $\Pi^2K=4K$. The proof breaks exactly at Lemma G2.0(c), where $H\cap w^\perp$ can be $\{0\}$:
  two great circles always meet, but two pairs of antipodal points need not.
* *Consequence for the classification problem (FP).* For each $T$ the solution set $\{K:\Pi K=TK\}$ is an antichain under
  inclusion. The same holds for $\{K:\Pi^2K=cK\}$ for each $c$.

**Corollary G2.1 (volume bounds for $\Pi^2K=cK$ in $\mathbb R^3$)** [proved]. Let $K\in\mathcal K^3$ with $\Pi^2K=cK$.
Then $K$ is origin-symmetric, since $\Pi^2K$ is.
(a) Every origin-centred ellipsoid $E\subseteq K$ has $\lvert E\rvert\le\frac{4c}{3\pi^2}$, and every origin-centred
ellipsoid $E\supseteq K$ has $\lvert E\rvert\ge\frac{4c}{3\pi^2}$, with equality only if $K=E$. In particular, for the
John ellipsoid $J(K)$ and the Löwner ellipsoid $L(K)$ (both origin-centred, by uniqueness and symmetry),
$\lvert J(K)\rvert\le\frac{4c}{3\pi^2}\le\lvert L(K)\rvert$, with strict inequalities unless $K$ is an ellipsoid.
(b) Every prism $P=A(D\times[-1,1])$ ($A\in GL(3)$, $D\subset\mathbb R^2$ an origin-symmetric convex body) with
$P\subseteq K$ has $\lvert P\rvert\le c/8$. If $P\supseteq K$, then $\lvert P\rvert\ge c/8$. Equality holds only for $K=P$.

*Proof.* For an ellipsoid $E=AB^3$, $\Pi^2E=\lvert\det A\rvert\,\pi^3E$ by (`eq:affine`) and $\Pi B^3=\pi B^3$, so
$c_E=\pi^3\lvert E\rvert/\lvert B^3\rvert=\frac{3\pi^2}4\lvert E\rvert$. For prisms, Paper 94 Cor. `cor:prism` gives
$\Pi(D\times[-h,h])=(4hR_{90}D)\times[-\lvert D\rvert,\lvert D\rvert]$. Applying it twice and using $R_{180}D=-D=D$ gives
$\Pi^2(D\times[-h,h])=16h\lvert D\rvert\,(D\times[-h,h])$, so $c_P=8\lvert P\rvert$; (`eq:affine`) extends this to
linear images. If $E\subseteq K$ and $\lvert E\rvert>\frac{4c}{3\pi^2}$, the dilate $E'=\lambda E$ with
$\lvert E'\rvert=\frac{4c}{3\pi^2}$ ($\lambda<1$) solves $\Pi^2E'=cE'$ and $E'\subsetneq K$, contradicting G2(2). If
$\lvert E\rvert=\frac{4c}{3\pi^2}$, G2(2) gives $E=K$. The other cases are identical. $\square$

**Corollary G2.2 (consequences for Lemma S)** [proved]. Let $\hat K\in\mathcal K^3$ be strictly convex with
$\Pi\hat K=\pi\hat K$, so also $\Pi^2\hat K=\pi^3\hat K$.
(a) The following bodies solve $\Pi X=\pi X$ (and so $\Pi^2X=\pi^3X$): $B^3$; $C^*=\frac{\sqrt\pi}2B^2\times[-\frac\pi4,\frac\pi4]$;
the cube $Q^*=[-\frac\pi4,\frac\pi4]^3$; and all their rotations. The bodies solving $\Pi^2X=\pi^3X$ include all
origin-centred ellipsoids of volume $\lvert B^3\rvert$ and all origin-symmetric prisms of volume $\pi^3/8$ (by G2.1).
$\hat K$ crosses (neither contains nor lies in) each of these bodies that is different from $\hat K$. Since $\hat K$ is
strictly convex, this includes all the cylinders, cubes and prisms. In particular $\min h_{\hat K}<1<\max h_{\hat K}$
unless $\hat K=B^3$.
(b) If $\hat K=Z(\psi(v_3^2))/2\pi$ is a body of revolution, with $\psi$ a positive continuous solution of (E) and
$m:=\int_0^1\psi$, then $h_{\hat K}(e_1)=\sqrt m$, $h_{\hat K}(e_3)=m$ and
$$\frac\pi4<m<\frac\pi2 .$$
So $h_{\hat K}(e_1)-1$ and $h_{\hat K}(e_3)-1$ have the same sign; if it is nonzero, $h_{\hat K}-1$ changes sign at
least twice on a meridian $\theta\in[0,\frac\pi2]$, by (a).
(c) For every $z\in(0,m)$, the radius $r(z)>0$ of the horizontal section of $\hat K$ at height $z$ satisfies
$2\pi r(z)^2z<\pi^3/8$, since the cylinder $r(z)B^2\times[-z,z]$ is a prism contained in $\hat K$ ($r$ is even,
concave, hence nonincreasing on $[0,m]$). Every inscribed ellipsoid
$\operatorname{diag}(\alpha,\alpha,\beta)B^3$ has $\alpha^2\beta<1$ unless $\hat K=B^3$.

*Proof.* (a) $\Pi B^3=\pi B^3$. By Cor. `cor:prism`, $\Pi(\rho B^2\times[-h,h])=4h\rho B^2\times[-\pi\rho^2,\pi\rho^2]$,
which equals $\pi(\rho B^2\times[-h,h])$ if and only if $h=\frac\pi4$ and $\rho^2=h$. Similarly $\Pi[-a,a]^3=4a^2[-1,1]^3$,
which equals $\pi[-a,a]^3$ if and only if $a=\frac\pi4$. Rotations commute with $\Pi$. Then apply G2(1) with $T=\pi I$,
and G2.1. Crossing $B^3$ means $h_{\hat K}-1$ takes both signs.
(b) $h_{\hat K}(e_3)=\frac1{2\pi}\int_{\mathbb S^2}\lvert v_3\rvert\psi(v_3^2)d\sigma=\int_{-1}^1\lvert z\rvert\psi(z^2)dz=m$,
by Archimedes. $h_{\hat K}(e_1)=r(\frac\pi2)=W(1)$ by Prop. `prop:forms`(d), and $W(1)^2=m$ by (E$'$) at $s=1$. Let
$\Delta=\hat K\cap e_1^\perp$. For a body of revolution about $e_3$, $\Delta=\hat K|e_1^\perp$: each horizontal slice is
a disc centred on the axis, whose projection onto $e_1^\perp$ equals its section. So
$\lvert\Delta\rvert=h_{\Pi\hat K}(e_1)=\pi h_{\hat K}(e_1)=\pi\sqrt m$. The convex set $\Delta$ is symmetric in both
axes of $e_1^\perp=\operatorname{span}(e_2,e_3)$. Its half-width $r(z)$ is even and concave in $z$, hence maximal at
$z=0$, so $(\pm\sqrt m,0)\in\Delta$. Its top is $(0,\pm m)\in\Delta$: the set of points of $\hat K$ at maximal height is
a disc or point centred on the axis. Hence $\Delta$ contains the rhombus $R$ with vertices $(\pm\sqrt m,0)$, $(0,\pm m)$
and lies in the rectangle $[-\sqrt m,\sqrt m]\times[-m,m]$. $\hat K$ is strictly convex (Lemma `lem:L1`: $h_{\hat K}\in C^1$),
so $\Delta$ is strictly convex and equals neither. Strict inclusion of convex bodies gives strict inequality of areas
(proof of G2.0(b)), so $2m^{3/2}<\pi m^{1/2}<4m^{3/2}$. (c) The cylinder is a prism of $\mathbb R^3$, so G2.1(b) with
$c=\pi^3$ applies; equality is excluded because $\hat K$ is strictly convex. The ellipsoid statement is G2.1(a) with
$c=\pi^3$. $\square$

**Remarks on G2.2.**
* The bounds are not sharp enough to decide anything. $B^3$ and $C^*$ satisfy all of them except strict convexity (for
  $C^*$, $h(e_3)=h(e_1)^2=\frac\pi4$ is the endpoint, its meridian section being the rectangle). All four sign-changing
  solutions have $m\in(0.62,0.85)$ (Paper 94, Table `tab:signed`). $S_2$ and $S_3$ have $m<\frac\pi4$, but they do not
  give convex bodies anyway.
* *Zero counting fails as a route (§5):* $B^3$ and $C^*$ are two solutions with the same $T=\pi I$ that cross each other
  exactly twice on a meridian, so "solutions cross at most once" is false.

---

## 4. Proposition G3: the simplest hypothetical counterexamples; Proposition G4

**Proposition G3** [proved]. Let $\psi\in C^1[0,1]$ be a positive nonconstant solution of (E).
(a) $\psi$ is not monotone on $[0,1]$, nor on $[0,\frac12]$.
(b) If $\psi$ is unimodal (nondecreasing on $[0,t_1]$, nonincreasing on $[t_1,1]$), then $t_1\in(0,\frac12)$,
$\psi(0)<1$, $\psi(1)=\psi(0)^2<\psi(0)$, and $\max\psi=\psi(t_1)>1$.
(c) If $\psi$ is U-shaped (nonincreasing on $[0,t_1]$, nondecreasing on $[t_1,1]$), then $t_1\in(0,\frac12)$,
$\psi(0)>1$, $\max\psi=\psi(1)=\psi(0)^2$, and $\min\psi=\psi(t_1)<1$.

*Proof.* (a) is Theorem G1. In (b) and (c), $t_1\ge\frac12$ or $t_1=0$ would make $\psi$ monotone on $[0,\frac12]$.
(E) at $s=0$ gives $\psi(1)=U(0)W(0)=\psi(0)^2$.
(b) $\min\psi=\min(\psi(0),\psi(1))$. If $\psi(0)\ge1$, then $\psi(1)\ge1$ and $\psi\ge1$, so $\int\log f\ge0$ for
$f=\psi(v_3^2)$. By (F4) equality holds and $\hat K=B^3$, a contradiction. Then $\psi>1$ somewhere, since otherwise
$\langle f\rangle\le1$, forcing $f\equiv1$ by (F4, Minkowski) and continuity.
(c) $\max\psi=\max(\psi(0),\psi(0)^2)$. If $\psi(0)\le1$ then $\psi\le1$, so $\langle f\rangle\le1$; with
$\langle f\rangle\ge1$ (F4) this forces $\psi\equiv1$. And $\min\psi<1$, since $\psi\ge1$ is excluded as in (b). $\square$

Neither case (b) nor case (c) is excluded by (E$''$): in case (b), for $s\le t_1$, (E$''$) gives $\psi'(1-s)\le0$, which
is consistent with the shape; similarly in case (c). We could not exclude them (§6).

**Proposition G4 (exact Minkowski identity)** [proved; known in substance]. Let $\hat K$ be an origin-symmetric body
of class $C^2_+$ with $\Pi\hat K=\pi\hat K$ and curvature function $f$, so that $\hat K=Z(f)/2\pi$: by (`eq:cauchy`),
$\Pi\hat K=Z(\frac12f)$. Write $f=\sum_{k\ge0}f_{2k}$ in even spherical harmonics, and let $\bar f=\langle f\rangle$ and
$\lambda_n=2\pi\int_{-1}^1\lvert t\rvert P_n(t)\,dt$ (the cosine-transform eigenvalues). Then
$$4\pi\,\bar f(\bar f-1)=\frac1{8\pi^2}\sum_{k\ge1}\big(2k(2k+1)-2\big)\lambda_{2k}^2\,\lVert f_{2k}\rVert_{L^2(\mathbb S^2)}^2 .$$

*Proof.* $h=h_{\hat K}=\frac1{2\pi}\mathcal Cf$, so by Funk–Hecke $h_n=\frac{\lambda_n}{2\pi}f_n$. Minkowski's formula for
$C^2$ support functions gives $S(\hat K)=3V(B^3,\hat K,\hat K)=\frac12\int_{\mathbb S^2}h\,(\Delta_{\mathbb S^2}h+2h)\,d\sigma$,
with $-\Delta h_n=n(n+1)h_n$. Also $S(\hat K)=\int f=4\pi\bar f$. Expanding in harmonics, the $n=0$ term is
$\lVert h_0\rVert^2=\lVert f_0\rVert^2=4\pi\bar f^2$ (as $\lambda_0=2\pi$), and the others give the right side with a
minus sign. Rearranging gives the identity. $\square$

All coefficients on the right are $\ge0$, so G4 gives $\bar f\ge1$, Remark `rem:moments`(a), as an identity. Equality
forces $f$ to be constant, since $\lambda_{2k}\ne0$. G4 quantifies $\bar f-1$ but says nothing about
$\langle\log f\rangle$; see §5(b).

**Remark (Cauchy–Binet form)** [proved; known in substance]. By Lemma `lem:curv` and Prop. `prop:radii`, the matrix of
principal radii of $\hat K=Z(f)/2\pi$ at $u$ is $\frac1\pi M_f(u)$ with $M_f(u)=\int_{u^\perp\cap\mathbb S^2}f(v)\,v\otimes v\,d\lambda(v)$.
Cauchy–Binet for $2\times2$ determinants turns $\Pi\hat K=\pi\hat K$ into
$$f(u)=\frac1{2\pi^2}\iint_{(u^\perp\cap\mathbb S^2)^2}f(v)f(v')\sin^2\angle(v,v')\,d\lambda(v)\,d\lambda(v'),\qquad u\in\mathbb S^2,$$
a quadratic self-convolution on great circles (check: $f\equiv1$ gives $\frac1{2\pi^2}\cdot2\pi\cdot\pi=1$). Jensen's
inequality applied to this form, with the probability measure $\propto\sin^2\angle(v,v')\,d\lambda\,d\lambda$, gives
$\log f(u)\ge\frac1\pi\int_{u^\perp}\log f\,d\lambda$, which is (F4). We found no further positivity in this form beyond
G1–G4.

---

## 5. Routes that failed in this pass

(a) **Hilbert metric / nonlinear Perron–Frobenius** [failed]. $\Phi:\psi\mapsto(UW)(1-\cdot)$ is order-preserving and
homogeneous of degree $2$, so Hilbert's projective metric gives only the Lipschitz constant $2$. This is the
"Contraction" route of Paper 94, §`sec:failed`. Uniqueness theorems for positive eigenvectors of order-preserving maps
need homogeneity of degree $\le1$. The degree-$1$ map $\sqrt{\Phi}$ has different fixed points ($\Phi(\psi)=\psi^2$),
so it does not apply. Nothing new here.

(b) **Integrated identities** [failed]. Integrating the equation against $1$, or expanding Minkowski's formula, gives
G4, i.e. $\bar f\ge1$. Jensen's inequality (F4) is itself the integral of a pointwise consequence of the equation, and
its direction is opposite to S$^*$. The moments $\langle f^\alpha\rangle$ only give the convexity statements of Remark
`rem:moments`(c).

(c) **Zero counting / comparison with known solutions** [failed]. G2 forces crossings with every known solution, but
since $B^3$ and $C^*$ cross each other exactly twice, no Sturm-type bound "two solutions cross at most once" holds. The
crossing counts do not forbid a third solution.

(d) **Total positivity / variation diminishing** [failed]. One would like the linear operators $\psi\mapsto U,W$ to
decrease the number of sign changes of $\psi'$ (or of $\psi-c$), so that (E) could bound the number of critical points
and combine with G1/G3. In the variables $\sigma=\log s$, $\eta=\log y$, both operators are convolutions in $\sigma-\eta$,
and total positivity of order $2$ means log-concavity of $\tau\mapsto u(e^{-\tau})$, resp. $w(e^{-\tau})$, on
$\tau>0$. Since $\frac{d^2}{d\tau^2}\big[\pm\frac12\log(1-e^{-\tau})\big]=\mp\frac{e^\tau}{2(e^\tau-1)^2}$, the kernel of $W$
is log-concave, but the kernel of $U$ is strictly log-convex on $\tau>0$ and vanishes for $\tau<0$. So $\psi\mapsto U$
is neither totally positive of order $2$ nor of reverse-rule type, and the standard variation-diminishing theory does
not apply to it. The product $UW$ does not preserve sign-change counts in any case. The sign-changing solutions
$S_1$–$S_4$ show that, without positivity, the count can grow.

(e) **Monotone iteration with sub/super-solutions** [failed]. G2(3) gives a strict comparison principle, but we know no
convex body $X$ with $\Pi X\supseteq\pi X$ (a sub-solution) that fits inside a hypothetical second solution $\hat K$
without being one. For instance $\Pi(rB^3)=\pi r^2B^3\supseteq\pi rB^3$ only for $r\ge1$, and then $rB^3\not\subseteq\hat K$
by G2.2(a). The homogeneity of degree $2$ makes small dilates super-solutions, not sub-solutions.

(f) **Comparison families** [failed]. Comparing $\hat K$ with the one-parameter family of ellipsoids of revolution of
volume $\lvert B^3\rvert$, or with cylinders of volume $\pi^3/8$, gives the crossing statements of G2.2 but no pointwise
control of $\psi$.

---

## 6. The smallest missing lemma

**Missing Lemma G (equatorial monotonicity).** Every positive solution $\psi\in C^\infty[0,1]$ of (E) is monotone on
$[0,\frac12]$.

*Sufficiency* [proved]. By Theorem G1 and (F2)/(F3), Missing Lemma G implies Lemma S for zonoids of revolution whose
generating measure has a density in $L^p(\mathbb S^2)$, $p>2$. It is also trivially implied by Lemma S. Compared with
the two known sufficient conditions, it is localized: S$^*$ is a global integral inequality, and Thm. `thm:monotone`
requires the running mean to be monotone on all of $(0,1]$. Missing Lemma G asks for a pointwise sign of $\psi'$ on
the equatorial half only, the half on which (E) involves nothing but $\psi|_{[0,1/2]}$.

By Proposition G3, a weaker first target would be to exclude the two one-critical-point shapes: unimodal with peak in
$(0,\frac12)$ and $\psi(0)<1$; U-shaped with bottom in $(0,\frac12)$ and $\psi(0)>1$.

*Evidence for.*
1. It holds for $\psi\equiv1$. Near the ball there are no other solutions (Paper 94, Cor. `cor:nearball`).
2. No positive nonconstant solution was found in any search of Paper 94 (Table `tab:searches`: about $13{,}000$
   positivity-preserving Levenberg–Marquardt runs in $\log\psi$ across three independent implementations; every valid
   run reaches $\psi\equiv1$ or stalls at residual $\ge0.43$) [numerical].
3. G1 shows that the only obstruction is an interior extremum in $(0,\frac12)$. G3 shows that one critical point forces
   rigid sign data at the endpoints, and (E$''$) transfers sign information from $[0,s]$ to $1-s$.

*Evidence against, or difficulty.*
1. Without positivity the statement is false: $S_2$ has its minimum at $t\approx0.18\in(0,\frac12)$, and $S_3$ has
   $\psi'$ of both signs on $[0,\frac12]$ [numerical]. A proof must use positivity, and G1.3 shows it must use it at
   least through the sign of $U(\frac12)$.
2. It is equivalent to Lemma S on the class in question, so it is not easier in a formal sense; its merit is its local
   form, suitable for a maximum-principle argument on $[0,\frac12]$. Such an argument has to handle the nonlocal
   dependence of $\psi|_{[1/2,1]}$ on $\psi|_{[0,1/2]}$ through (E) on $[\frac12,1]$, which is where all the coupling
   lies.
3. Jensen's pointwise consequences (i), (ii) of (E) (Paper 94, §`sec:failed`) admit large positive non-solutions, so
   they cannot be the only input. A proof has to use (E) itself, as G1 does through the exact first-order relation at
   $t=\frac12$.

---

## 7. Novelty remarks

* **G0** is the first derivative of (E). It is elementary; the paper's jets (Prop. `prop:jets`) are the analogous
  expansions at $s=0$.
* **G1, G1.1, G1.2** are new as far as we know. The mechanism is the first-order reflection at the self-dual point
  $t=\frac12$ of (E), with the positive kernel $k_{1/2}$. We have not seen it in Paper 94, in [B] or [C], or in the
  literature cited by Paper 94.
* **G2** is elementary. The monotonicity of $\Pi$ under inclusion is classical, and the two-step strict expansion
  argument is standard in spirit. We have not found the non-nesting statement, or the volume bounds G2.1, stated in the
  literature cited by Paper 94, but they may well be known. The planar counterexample shows that $d\ge3$ is essential.
* **G2.2(b)** ($\frac\pi4<m<\frac\pi2$) is new as far as we know and is elementary.
* **G3** is new and elementary given G1 and (F4).
* **G4** is known in substance: it is the spherical harmonic form of the Minkowski inequality used in Remark
  `rem:moments`(a), here as an identity.
* We have not used, and do not rely on, the unrefereed 2026 preprints cited in Paper 94 as [MS26] and [CFLXX26],
  except as referenced there.

---

## 8. Ledger

| Item | Statement (short) | Status | Where |
|---|---|---|---|
| G0 | (E$''$): $\psi'(1-s)=-\int k_s x\psi'(sx)$ | [proved] | §1 |
| G1 | monotone on $[0,\frac12]$ + (H) $\Rightarrow\psi\equiv1$ | [proved] | §2 |
| G1.1 | $\psi'$ changes sign in $(0,\frac12)$ for positive nonconstant solutions | [proved] | §2 |
| G1.2 | geometric form ($L^p$ density, curvature monotone on $[\frac\pi4,\frac\pi2]$) | [proved] | §2 |
| G1.3 | (H) cannot be dropped ($S_1$ decreasing on $[0,\frac12]$, $U(\frac12)<0$) | [numerical] | §2, `code_G/` |
| G1, Rem. 5 | the reflection mechanism gives no contradiction for $\Pi^2K=cK$; ellipsoids of revolution realize the allowed sign pattern | [proved] | §2 |
| G2 | non-nesting for $\Pi K=TK$, $\Pi^2K=cK$, $d\ge3$; strict comparison | [proved] | §3 |
| G2.1 | John/Löwner and prism volume bounds for $\Pi^2K=cK$ | [proved] | §3 |
| G2.2 | crossing with $B^3$, $C^*$, $Q^*$, ellipsoids, prisms; $\frac\pi4<m<\frac\pi2$ | [proved] | §3 |
| G3 | one-critical-point shapes: peak/bottom in $(0,\frac12)$, $\psi(0)\lessgtr1$ | [proved] | §4 |
| G4 | exact Minkowski identity | [proved], known in substance | §4 |
| (a)–(f) | Hilbert metric, integrated identities, zero counting, total positivity, monotone iteration, comparison families | [failed] | §5 |
| Missing Lemma G | positive solutions are monotone on $[0,\frac12]$ | open (sufficient by G1) | §6 |
| Lemma S | | open | |
| Lemma S$^*$ | | open | |
