# Constructor C (third pass): crossing numbers and the ℝ⁶ connection problem (Lemma M₆)

Curated by Paata Ivanisvili

STATUS. Nothing here is audited. Problem N112 remains OPEN. Target: Lemma M₆ of `constructor_B.md` §9: every (BP5) body of
revolution in ℝ⁶ with $R=Z=1$ has $\mu_1:=\int_0^{\pi/2}\rho(\psi)^5\sin\psi\,d\psi=1$ (equivalently $r_e=1$).
Tags: [proved] (proof written here), [conditional on X], [numerical] (evidence only), [failed].

## Summary

1. **Theorem C1** [proved] (§3). Let $n=2k+2\ge4$ be even and let $K\subset\mathbb R^n$ be an origin-symmetric convex body of
   revolution solving (BP5), normalized by $R=Z=1$. If $\rho-1$ has finitely many sign changes on $(0,\pi/2)$, then $K$ is the
   unit ball. Equivalently, without normalization: a (BP5) body of revolution $K\ne E_{R,Z}$ crosses the ellipsoid $E_{R,Z}$
   infinitely often in every open meridian quadrant. No smoothness is assumed.
   The proof has two ingredients. The first is a planar crossing lemma (Lemma 1.1): for planar convex bodies, $h_M-h_N$ and
   $\rho_M-\rho_N$ have the same number of cyclic sign changes. The second is a Rolle chain applied to the sign-change form of
   (BP5) (Lemma 2.1). In that form the radial side is a $k$-fold derivative of the support side, and the support side vanishes at
   both ends.
2. **Consequences** [proved, given C1] (§4).
   - Lemma M₆ holds for every (BP5) body of revolution in ℝ⁶ with finitely many crossings.
   - Every (BP5) body of revolution in an even dimension whose meridian support function or radial function is real-analytic
     on $[0,\pi/2]$ is an ellipsoid. This makes `constructor_B.md` T4.1(c) unconditional and reproves Paper 95 Thm C(d) ($n=4$)
     by a different route.
   - In ℝ⁴ the C^∞ problem (Lemma F) reduces to bodies with infinitely many crossings.
3. **Where a counterexample to M₆ must live** [proved] (Prop. 4.4).
   - If $r_e\ne1$, then $h-1$ and $\rho-1$ have definite signs near both ends of the quadrant.
   - So a (BP5) body in ℝ⁶ with $\mu_1\ne1$ must have infinitely many crossings, and they accumulate only at interior points.
   - At such a point $\alpha^*$ the meridian is tangent to the unit circle with $h-1=o(|\alpha-\alpha^*|^k)$, and the crossings
     of $\rho-1$ accumulate at the reflected angle $\frac\pi2-\alpha^*$ (Prop. 4.5).
4. **Numerics** [numerical] (§6). Two discretizations were used: a radial-function class, and a class that is convex by
   construction. Methods were least squares with continuation in $\mu_1$, deflated random starts and refinement.
   - No non-ellipsoidal solution was found.
   - The minimal (BP5) defect subject to $\mu_1=m$ is about $(0.21$–$0.24)|m-1|$ for $|m-1|\le0.05$ and does not change under
     refinement.
   - All ingredients of C1 were tested on random data, with no violations.
5. **Smallest missing lemma** (§8). Interior non-oscillation: for a (BP5) body of revolution in ℝ⁶ with $R=Z=1$, the sign
   changes of $\rho-1$ do not accumulate at a point of the open interval $(0,\pi/2)$. Interior real-analyticity of the meridian
   would imply it. With it, M₆ follows (C1 + Prop. 4.4). Finiteness of the crossings near the two ends would then give the full
   ellipsoid conclusion.

## 0. Setting and notation

Notation of `constructor_B.md` §0.
- $K\subset\mathbb R^n$ is an origin-symmetric convex body of revolution about $e_n$, with meridian $M=K\cap\mathrm{span}(e_1,e_n)$.
- $\rho(\psi)$ is the radial function at angle $\psi$ from the axis, and $h(\alpha)$ is the support function at normal angle
  $\alpha$ from the axis.
- $g(z)=\rho(\arccos z)^{n-1}$, $H(s)=h(\arcsin s)$, $u=1/H$, and $Q=(0,\pi/2)$ is the open quadrant of directions.

For a body of revolution, $h_K=h_M$ and $\rho_K=\rho_M$ on directions of the meridian plane, because rotating $x\in K$ about the
axis into the half-plane of $\theta$ does not decrease $\langle x,\theta\rangle$. For $n=2k+2$, Paper 95 Lemma 3.1 and
`constructor_B.md` (0.1) give
$$I_k(s):=\int_0^s g(z)(s^2-z^2)^{k-1}dz=C'\frac{s^{2k-1}}{H(s)},\qquad C'=\beta_kR^{n-1}Z,\qquad
\beta_k=\int_0^1(1-x^2)^{k-1}dx=\frac{(2k-2)!!}{(2k-1)!!}.\tag{0.1}$$
(BP5) is $GL(n)$-invariant, and $T=\mathrm{diag}(R^{-1},\dots,R^{-1},Z^{-1})$ maps $K$ to a (BP5) body of revolution with $R=Z=1$
(B, Remark 3.5). Normalized: $C'=\beta_k$, and for the ball $g\equiv1$, $I_k=\beta_ks^{2k-1}$. In ℝ⁶ ($k=2$): $C'=\frac23$ and
$I_2(s)=\frac23s^3u(s)$. Moreover $\mu_2=\int_0^1g(1-z^2)=\frac23$ and $r_e=3\mu_1-2$ (B, Prop. 2.1), so M₆ $\iff r_e=1$.

## 1. Sign changes and the planar crossing lemma

**Definition.** For a real function $\varphi$ on an interval $I$, $S^-_I(\varphi)\in\{0,1,2,\dots,\infty\}$ is the supremum, over
finite $x_1<\dots<x_m$ in $I$, of the number of sign changes of $(\varphi(x_1),\dots,\varphi(x_m))$ after zeros are discarded.
For $\varphi$ on the circle $S^1$, $S^-_{\rm cyc}(\varphi)$ is the same supremum over cyclically ordered finite sets, counting the
change between the last and the first term; it is even or $\infty$. Refining a finite set never decreases its count. An
orientation-preserving or orientation-reversing homeomorphism of the interval does not change $S^-$.

We say *the sign changes of $\varphi$ accumulate at $x^*\in\bar I$* if $S^-_{U\cap I}(\varphi)=\infty$ for every neighbourhood
$U$ of $x^*$. By compactness, $S^-_I(\varphi)=\infty$ for a bounded interval $I$ iff the sign changes accumulate at some point
of $\bar I$. Indeed, cover $\bar I$ by finitely many open intervals with finite counts. Then $S^-_I$ is at most the sum of the
counts plus the number of overlaps, because each overlap contributes at most one sign change between consecutive intervals.

**Lemma 1.1 (crossing lemma).** [proved] Let $M,N\subset\mathbb R^2$ be convex bodies with $0\in\mathrm{int}\,M\cap\mathrm{int}\,N$.
Regard $h_M,h_N,\rho_M,\rho_N$ as functions of the direction $u\in S^1$. Then
$$S^-_{\rm cyc}(h_M-h_N)=S^-_{\rm cyc}(\rho_M-\rho_N)\qquad(\text{in }\{0,2,4,\dots\}\cup\{\infty\}).$$

*Proof.* **Step 1:** $S^-_{\rm cyc}(h_M-h_N)\le S^-_{\rm cyc}(\rho_M-\rho_N)$.
Let $L=\mathrm{conv}(M\cup N)$. Then $h_L=\max(h_M,h_N)$ and $0\in\mathrm{int}\,L$. Let $u_1,\dots,u_{2q}$ be in strict
counterclockwise cyclic order, with $(h_M-h_N)(u_j)>0$ for odd $j$ and $<0$ for even $j$. Choose support points:
- for odd $j$, $x_j\in M$ with $\langle x_j,u_j\rangle=h_M(u_j)$;
- for even $j$, $x_j\in N$ with $\langle x_j,u_j\rangle=h_N(u_j)$.

In both cases $\langle x_j,u_j\rangle=h_L(u_j)$, so $x_j\in\partial L$ and $u_j$ is an outer normal of $L$ at $x_j$.

For odd $j$, $x_j\notin N$, because $\langle x_j,u_j\rangle=h_M(u_j)>h_N(u_j)$. Put $\theta_j=x_j/|x_j|$. Since $x_j\in\partial M$
and $N$ is star-shaped about $0$, $\rho_M(\theta_j)=|x_j|>\rho_N(\theta_j)$. In the same way $\rho_N(\theta_j)>\rho_M(\theta_j)$
for even $j$. In particular consecutive points $x_j\ne x_{j+1}$ (indices mod $2q$).

Monotonicity: parametrize $\partial L$ by polar angle, $\psi\mapsto\rho_L(\psi)(\cos\psi,\sin\psi)$, a homeomorphism
$S^1\to\partial L$. The normal cone at the point with polar angle $\psi$ is a closed arc $[n_-(\psi),n_+(\psi)]$ of length $<\pi$.
The classical fact we use is that the outer normal of a closed convex curve turns monotonically: after lifting,
$n_-(\psi)\le n_+(\psi)\le n_-(\psi')$ for $\psi<\psi'<\psi+2\pi$, with total turn $2\pi$. Equivalently, the curvature measure
of $\partial L$ is nonnegative with total mass $2\pi$; this is the planar case of the monotonicity of
$\partial h_L=F(L,\cdot)$, Schneider, *Convex Bodies*, 2nd ed., Thm 1.7.4. Since $u_j$ lies in the normal cone at $x_j$ and the
$u_j$ are in strict counterclockwise order, the polar angles have lifts
$\tilde\theta_1\le\tilde\theta_2\le\dots\le\tilde\theta_{2q}\le\tilde\theta_1+2\pi$. Consecutive points are distinct, including
$x_{2q}\ne x_1$, so all these inequalities are strict, and $\theta_1,\dots,\theta_{2q}$ are in strict cyclic order. At these
directions $\rho_M-\rho_N$ alternates in sign, so $S^-_{\rm cyc}(\rho_M-\rho_N)\ge2q$.

**Step 2:** the reverse inequality, by polarity. $M^\circ=\{y:\langle x,y\rangle\le1\ \forall x\in M\}$ is a convex body with
$0\in\mathrm{int}\,M^\circ$, $\rho_{M^\circ}=1/h_M$, and $h_{M^\circ}=1/\rho_M$ (Schneider (1.52), with $M^{\circ\circ}=M$).
Hence:
- $\rho_M-\rho_N$ has the sign of $h_{N^\circ}-h_{M^\circ}$;
- $h_M-h_N$ has the sign of $\rho_{N^\circ}-\rho_{M^\circ}$.

Step 1 for the pair $(N^\circ,M^\circ)$ gives $S^-_{\rm cyc}(\rho_M-\rho_N)\le S^-_{\rm cyc}(h_M-h_N)$. ∎

*Numerical check* (`code_C/test_signchanges.py`) [numerical]: 500 random pairs (polygons, smooth bodies, ellipses, discs) had
equal counts. Both $h$ and $\rho$ are exact for convex hulls of finite sets. One coarse-grid mismatch, at a near-tangency with
$\min|\rho_M-\rho_N|=5\cdot10^{-7}$, disappears after local refinement to spacing $2\cdot10^{-7}$ (4 = 4). Histogram of
$S^-_{\rm cyc}$: {0:120, 2:112, 4:199, 6:51, 8:13, 10:4, 12:1}.

**Lemma 1.2 (quadrant version).** [proved] Let $M$ be a planar convex body symmetric in both coordinate axes with
$0\in\mathrm{int}\,M$, and let $Q$ be an open quadrant of directions. Then $S^-_Q(h_M-1)=S^-_Q(\rho_M-1)$ in $[0,\infty]$.

*Proof.* Let $\varphi$ be $h_M-1$ or $\rho_M-1$. It is continuous on $S^1$ and even under both axis reflections. We claim
$S^-_{\rm cyc}(\varphi)=4S^-_Q(\varphi)$.
- ($\ge$) Reflect a witness set of $Q$ into the four quadrants. The terms nearest an axis direction on either side are mirror
  images with equal values, so no change occurs there.
- ($\le$) Refine any finite cyclic witness set $W$ to its orbit under the two reflections, which does not decrease its count.
  If an axis direction $a$ with $\varphi(a)\ne0$ belongs to the set, replace it by $a\pm\varepsilon$, with $\varepsilon$ so
  small that $\varphi$ has the sign of $\varphi(a)$ on $[a-\varepsilon,a+\varepsilon]$; the count does not change. In the
  resulting symmetric set, the nearest nonzero terms on the two sides of an axis direction are mirror images, so there is no
  change across an axis. The count is then $4$ times the count in $Q$, which is at most $4S^-_Q(\varphi)$. (For a meridian with
  $R=Z=1$, $\varphi$ vanishes at the axis directions anyway.)

Now apply Lemma 1.1 with $N$ the unit disc. ∎ *Check* [numerical]: 500 random doubly symmetric bodies with $R=Z=1$ had equal
quadrant counts (one coarse-grid mismatch resolved by refinement). Histogram of $S^-_Q(\rho-1)$: {0:85, 1:205, 2:144, 3:55,
4:10, 6:1}.

## 2. (BP5) in sign-change form; the Rolle step

**Lemma 2.1.** [proved] Let $n=2k+2\ge4$ and let $K$ be a (BP5) body of revolution with $R=Z=1$. Put $f=g-1$, which is
continuous on $[0,1]$, and for $1\le j\le k$
$$J_j(s)=\int_0^s f(z)(s^2-z^2)^{j-1}dz\qquad(0\le s\le1).$$
(a) $J_k(s)=\beta_k s^{2k-1}\big(u(s)-1\big)$ on $[0,1]$, and $J_k(0)=J_k(1)=0$.
(b) $S^-_{(0,1)}(J_k)=S^-_Q(h-1)$ and $S^-_{(0,1)}(f)=S^-_Q(\rho-1)$.
(c) $J_1\in C^1[0,1]$ with $J_1'=f$. For $2\le j\le k$, $J_j$ is continuous on $[0,1]$ and, as a function of $t=s^2$, is $C^1$ on
$(0,1]$ with $dJ_j/dt=(j-1)J_{j-1}$. All $J_j(0)=0$.

*Proof.* (a) Subtract the ball identity $\int_0^s(s^2-z^2)^{k-1}dz=\beta_ks^{2k-1}$ from (0.1), using $C'=\beta_k$. Then
$J_k(1)=\beta_k(1/H(1)-1)=\beta_k(1/R-1)=0$.
(b) $\mathrm{sign}\,J_k(s)=\mathrm{sign}(1-H(s))$. The map $s\mapsto\alpha=\arcsin s$ is increasing from $(0,1)$ onto $Q$, with
$H(s)=h(\alpha)$. Likewise $\mathrm{sign}f(z)=\mathrm{sign}(\rho(\arccos z)-1)$, and $z\mapsto\arccos z$ is decreasing from
$(0,1)$ onto $Q$.
(c) $J_j$ is a polynomial in $s^2$ whose coefficients are $\int_0^sf(z)z^{2i}dz\in C^1$. Differentiation gives
$J_j'(s)=2s(j-1)J_{j-1}(s)$, since the integrand vanishes at $z=s$ for $j\ge2$. This is B's Lemma 2.0 with $g$ replaced by $f$,
and positivity is not used there. ∎

**Lemma 2.2 (Rolle step).** [proved] Let $\varphi\in C[0,1]\cap C^1(0,1)$ with $\varphi(0)=0$, $\varphi\not\equiv0$ on $(0,1)$,
and $S^-_{(0,1)}(\varphi)\ge m$ for some $m\ge 0$. Then
(i) $S^-_{(0,1)}(\varphi')\ge m$;
(ii) if also $\varphi(1)=0$, then $S^-_{(0,1)}(\varphi')\ge m+1$.

*Proof.* Choose $0<t_1<\dots<t_{m+1}<1$ with $\varphi(t_i)\ne0$ alternating in sign; for $m=0$ take one point with
$\varphi(t_1)\ne0$. Apply the mean value theorem:
- on $[0,t_1]$ it gives $\xi_0$ with $\mathrm{sign}\,\varphi'(\xi_0)=\mathrm{sign}\,\varphi(t_1)$;
- on $[t_i,t_{i+1}]$ it gives $\xi_i$ with $\mathrm{sign}\,\varphi'(\xi_i)=\mathrm{sign}\,\varphi(t_{i+1})$;
- in case (ii), on $[t_{m+1},1]$ it gives $\xi_{m+1}$ with $\mathrm{sign}\,\varphi'(\xi_{m+1})=-\mathrm{sign}\,\varphi(t_{m+1})$.

The values of $\varphi'$ at $\xi_0<\xi_1<\cdots$ alternate in sign: there are $m+1$ of them, or $m+2$ in case (ii). ∎

*Check* (`code_C/test_rolle.py`) [numerical]: for $k=1,2,3$, 300 random $f$ each with $J_k(1)=0$ gave 0 violations of
$S^-(f)\ge S^-(J_k)+1$; equality held in 271, 236 and 203 cases.

## 3. Theorem C1

**Theorem C1.** [proved] Let $n=2k+2\ge4$ and let $K\subset\mathbb R^n$ be an origin-symmetric convex body of revolution solving
(BP5), normalized by $R=Z=1$. If $S^-_Q(\rho-1)<\infty$, or equivalently (Lemma 1.2) $S^-_Q(h-1)<\infty$, then $K=B^n$.

*Proof.* Let $m=S^-_Q(\rho-1)<\infty$ and suppose $K\ne B^n$.
- By Lemma 1.2 and Lemma 2.1(b), $S^-_{(0,1)}(J_k)=S^-_Q(h-1)=m$.
- $J_k\not\equiv0$ on $(0,1)$. Otherwise $H\equiv1$, so $h\equiv1$ on $Q$, hence on $S^1$ by symmetry and continuity, and
  $K=B^n$.
- Regard $J_k,\dots,J_1$ as functions of $t=s^2\in[0,1]$, which does not change $S^-$. Here $J_k(0)=J_k(1)=0$, and
  $dJ_j/dt=(j-1)J_{j-1}$ (Lemma 2.1(c)).
- For $k\ge2$, Lemma 2.2(ii) gives $S^-(J_{k-1})\ge m+1$. Then Lemma 2.2(i) applies repeatedly, because each $J_j(0)=0$ and
  $J_j\not\equiv0$ (it has a sign change). This gives $S^-(J_1)\ge m+1$. Finally Lemma 2.2(i) in the variable $s$, with
  $J_1(0)=0$ and $J_1'=f$, gives $S^-_{(0,1)}(f)\ge m+1$.
- For $k=1$, Lemma 2.2(ii) applied to $J_1$ in $s$ gives $S^-_{(0,1)}(f)\ge m+1$ directly.

But $S^-_{(0,1)}(f)=S^-_Q(\rho-1)=m$ by Lemma 2.1(b), a contradiction. ∎

Remarks on the proof.
- (a) No constants enter beyond $C'=\beta_kR^{n-1}Z$. No regularity of $K$ is assumed: $f$ is continuous because $\rho$ is.
- (b) Both normalizations are used. $R=1$ gives $J_k(1)=0$. $Z=1$ makes the comparison body the same unit disc on the support
  side ($1/H$ against $1$) and on the radial side ($g$ against $1$), which Lemma 1.2 needs.
- (c) Convexity enters only through Lemma 1.1. The lemma is false for star bodies, and the unconstrained least-squares
  minimizers of §6.2 are non-convex, consistent with this.
- (d) Evenness of $n$ enters through the integer-order chain $J_k\to J_{k-1}\to\dots\to f$ (§5).

## 4. Consequences

**Corollary 4.1 (unnormalized form).** [proved] Let $n\ge4$ be even and let $K$ be a (BP5) body of revolution with equatorial
radius $R$ and polar radius $Z$. If $\rho_K-\rho_{E_{R,Z}}$ (equivalently $h_K-h_{E_{R,Z}}$) has finitely many sign changes on
$Q$, then $K=E_{R,Z}$.
*Proof.* With $T$ as in §0, $\rho_{TK}(Tv/|Tv|)=|Tv|\rho_K(v)$ and $\rho_{TE}\equiv1$. So $\rho_{TK}-1$ at $Tv/|Tv|$ has the sign
of $(\rho_K-\rho_E)(v)$. Similarly $h_{TK}(v)-1=h_K(Tv)-h_E(Tv)$, using $T=T^{\mathsf T}$. The map $v\mapsto Tv/|Tv|$ is an
increasing homeomorphism of $Q$. Apply C1. ∎

**Corollary 4.2 (analytic meridians, every even dimension).** [proved] Let $n\ge4$ be even and let $K$ be a (BP5) body of
revolution whose meridian support function is real-analytic in the normal angle on $[0,\pi/2]$ (the hypothesis of B's T4.1), or
whose radial function is real-analytic on $[0,\pi/2]$. Then $K$ is an ellipsoid.
*Proof.* The 1-homogeneous extension of $h$ is real-analytic on $\mathbb R^2\setminus0$ near the quadrant, and $h_{TK}(v)=h_K(Tv)$.
So $h_{TK}-1$ is real-analytic on a neighbourhood of $[0,\pi/2]$. It is either $\equiv0$ or has finitely many zeros there. Apply
C1. The radial case is identical. ∎
This makes B's T4.1(c) unconditional, since B's identities (3.1) hold for such $K$. For $n=4$ it gives Paper 95 Thm C(d), for
meridians analytic in the above sense, without jets.

**Corollary 4.3 (Lemma M₆ under finiteness).** [proved] Every (BP5) body of revolution in ℝ⁶ with $R=Z=1$ and finitely many
crossings satisfies $\mu_1=1$, $r_e=1$; in fact $K=B^6$. For general even $n$, (3.1) holds under the same hypothesis.

**Proposition 4.4 (a counterexample to M₆ oscillates in the interior).** [proved] Let $n=2k+2\ge6$, let $K$ be (BP5) with
$R=Z=1$, and suppose $r_e\ne1$; for $n=6$ this means $\mu_1\ne1$. Put $\sigma=\mathrm{sign}(r_e-1)$. Then for some $\delta>0$:
- (a) $h-1$ has sign $\sigma$ on $(\frac\pi2-\delta,\frac\pi2)$, near the equatorial normal;
- (b) $\rho-1$ has sign $\sigma$ on $(\frac\pi2-\delta,\frac\pi2)$, near the equatorial direction;
- (c) $h-1$ has sign $-\sigma$ on $(0,\delta)$, near the polar normal.

Hence, if $K\ne B^n$, the infinitely many sign changes of $h-1$ given by C1 accumulate only at interior points of $Q$.

*Proof.*
(a) B's Prop. 2.1 (no smoothness) gives $h(\frac\pi2-\beta)=\cos\beta+\frac{r_e}2\beta^2+o(\beta^2)$, so
$h-1=\frac{r_e-1}2\beta^2+o(\beta^2)$.

(b) A corner at the equator would give $h(\frac\pi2-\beta)=\cos\beta$ near $0$, so $r_e=0$, contradicting $r_e>0$. So $e_1$ is the
only normal at $(1,0)$, and support points $x(u)\to(1,0)$ as $u\to e_1$ (Prop. 2.1(a): $K$ is strictly convex).
- If $\sigma=+1$: for $u$ near $e_1$, $\langle x(u),u\rangle=h(u)>1$, so $|x(u)|>1$. By monotonicity and continuity of
  $u\mapsto x(u)/|x(u)|$, these directions fill a punctured neighbourhood of the equatorial direction, so $\rho>1$ there.
- If $\sigma=-1$: $h<1$ near $e_1$, so $\rho_{M^\circ}=1/h>1$ near $e_1$. Then $h_{M^\circ}(v)\ge\rho_{M^\circ}(v)>1$, so
  $\rho_M=1/h_{M^\circ}<1$ there.

(c) For small $s$, $J_k(s)=\int_0^sf(z)(s^2-z^2)^{k-1}dz$ involves only $f$ on $(0,s)$. By (b), $f=g-1$ has sign $\sigma$ there,
because $z$ small corresponds to $\psi=\arccos z$ near $\frac\pi2$. So $\mathrm{sign}(1-H(s))=\mathrm{sign}J_k(s)=\sigma$, i.e.
$h-1$ has sign $-\sigma$ near $\alpha=0$. ∎

(c) agrees with B's Prop. 2.2 ($h-1=\frac{1/r_e-1}2\alpha^2+o(\alpha^2)$ when $\partial M$ is twice differentiable at the equator),
but needs no smoothness.

**Proposition 4.5 (structure at an interior accumulation point).** [proved] Let $n=2k+2\ge4$, $R=Z=1$. Suppose sign changes of
$h-1$ accumulate at $\alpha^*\in Q$. Then:
- (a) $h-1=o(|\alpha-\alpha^*|^k)$, so the meridian is tangent to the unit circle at polar angle $\alpha^*$;
- (b) sign changes of $\rho-1$ accumulate at the reflected angle $\frac\pi2-\alpha^*$.

*Proof.* (a) Between two consecutive alternating witnesses there is a zero of $h-1$, so zeros of $h-1$ accumulate at $\alpha^*$
and $h(\alpha^*)=1$. We have $h\in C^k$ near $\alpha^*$ (B, Prop. 1.2). Rolle between consecutive zeros, applied repeatedly,
gives zeros of $h^{(j)}$ accumulating at $\alpha^*$, so $h^{(j)}(\alpha^*)=0$ for $1\le j\le k$. The support point at $\alpha^*$
is then $h\nu+h'\nu'=\nu(\alpha^*)$.
(b) Subtract the ball case from B's Euler form (1.1) (with $C'=\beta_k$) and use B's Lemma 1.1,
$P_k(\delta)W=s\,\frac{d^k}{dt^k}[t^{k-1/2}W]$:
$$(k-1)!(g-1)=2\beta_kP_k(\delta)[u-1]=2\beta_k\,s\,\frac{d^k}{dt^k}\big[t^{k-1/2}(u-1)\big].$$
Sign changes of $t^{k-1/2}(u-1)$ accumulate at $t^*=\sin^2\alpha^*$. The local form of Lemma 2.2 uses the mean value theorem
between alternating witnesses inside any neighbourhood. With $u\in C^k(0,1]$, it carries the accumulation to the $k$-th
derivative. So sign changes of $g-1$ accumulate at $s^*=\sin\alpha^*$, i.e. those of $\rho-1$ accumulate at
$\psi=\arccos s^*=\frac\pi2-\alpha^*$. ∎

So a counterexample to M₆ has a nonempty interior accumulation set. At each of its points the tangency is of order $k$
($h-1=o(|\alpha-\alpha^*|^k)$), and through (1.1) the set is paired with its reflection $\alpha\mapsto\frac\pi2-\alpha$. We found
no contradiction in this structure [failed].
The reverse implication (accumulation of $\rho-1$ at $\psi^*$ implies accumulation of $h-1$ at $\psi^*$) is plausible from a
local form of Lemma 1.1 at tangency points but is not proved here.

**Remark 4.6 (ℝ⁴ and C^∞).** For $n=4$ the open case of Paper 95 is C^∞ meridians (Lemma F, flat perturbations). By C1, a
non-ellipsoidal C^∞ solution in ℝ⁴ must cross $E_{R,Z}$ infinitely often. For $n=6$, a C^∞ counterexample either has $r_e\ne1$,
and then oscillates in the interior (Prop. 4.4), or has $r_e=1$. In the second case B's Cor. 3.3 gives infinite-order contact at
both ends, and it must still cross $E_{R,Z}$ infinitely often.

## 5. What does not work, and why

- **Odd $n$** [failed]. (BP5) reads $\int_0^sf(z)(s^2-z^2)^{p}dz=\beta s^{n-3}(u-1)$ with $p=\frac{n-4}2\notin\mathbb Z$. In
  $t=s^2$ the left side is a Riemann–Liouville integral of order $p+1$ of $f(\sqrt\tau)/\sqrt\tau$. The integer steps work as in
  Lemma 2.2. The remaining half step would need a variation-diminishing property of the Abel kernel $(t-\tau)_+^{-1/2}$, and this
  kernel is not even TP₂. For $\tau_1<\tau_2<t_1<t_2$, $(t_1-\tau_1)(t_2-\tau_2)-(t_1-\tau_2)(t_2-\tau_1)=(\tau_2-\tau_1)(t_2-t_1)>0$,
  so the $2\times2$ minor of $(t-\tau)^{-1/2}$ is negative.
- **First route** (superseded). The kernel $(s^2-z^2)_+^{k-1}$ is totally positive on $(0,\infty)^2$. In log variables it is
  $e^{2(k-1)\sigma}\phi(\sigma-\zeta)$ with $\phi(t)=(1-e^{-2t})_+^{k-1}$, whose Laplace transform is
  $\propto1/\prod_{j<k}(\lambda+2j)$, a Pólya frequency function by Schoenberg's theorem. Extending $f$ by $0$ to $(1,\infty)$
  makes $J_k$ a polynomial in $s^2$ for $s\ge1$; in ℝ⁶ it is $J_2=(\mu_1-1)(s^2-1)$. Variation diminishing (Karlin, *Total
  Positivity* I, Ch. 5, Thm 3.1: kernel TP$_r$, $f$ bounded measurable with $S^-(f)\le r-1$, absolutely convergent integral
  $\Rightarrow$ $S^-(Kf)\le S^-(f)$) plus Lemma 1.2 then gives $\mu_1=1$ under finiteness. In ℝ⁸ it gives only one of the two
  identities (3.1). The Rolle chain of §2 is sharper, because it uses $J_k(1)=0$ at the top of the chain. Random checks of the
  first route [numerical]: 3000 minors of $(s^2-z^2)_+$ of orders 2–6 were all $\ge0$, and 300 random $f$ gave 0
  variation-diminishing violations.
- **Comparison with other ellipsoids.** The comparison body in C1 must have the same $C'$ and the same $R$, which forces the
  ball. The family $E_t$ with $t^{n-1}Z_t=1$ (same $C'$) loses $J(1)=0$ and gives no extra sign change.
- **Removing finiteness** [failed]. By Props. 4.4–4.5, a counterexample to M₆ oscillates around the unit circle near interior
  points, with $h-1=o(|\alpha-\alpha^*|^k)$ there. We did not prove interior regularity beyond B's $h\in C^k(0,\pi)$.
  - A bootstrap of (1.1) along the reflection would gain $k-1$ derivatives per step, provided the curvature stays positive and
    finite along the orbit. This is not checked here.
  - Even C^∞ would not suffice: non-oscillation needs something like real-analyticity.
  - (1.1) is a differential equation coupled through polarity to a reflected argument, and analyticity of its solutions is not
    automatic.
  - Lemma 1.1 is global: it matches the support side near the polar normal with the radial side near the equator. So the
    counting argument does not localize to subintervals.

## 6. Numerics [numerical]

All runs used `nice -n 10`, one or two threads and time limits. Code and outputs are in `code_C/`. Numerics are evidence only.

### 6.1 Discretizations and checks
- **Radial class** (`bp6.py`). $\log\rho(\psi)=(1-x^2)Q(x)$, $x=\cos2\psi$, with $Q$ a Chebyshev series of $M$ terms; this
  gives $R=Z=1$ exactly. $A(\sin\alpha)$ is computed by Gauss–Legendre quadrature of (0.1) and $h_{\rm pred}=\beta/A$. The
  residual compares $\log\rho$ with the radial function of the envelope of $h_{\rm pred}$ at collocation points, and the
  Jacobian is computed by complex step.
  - Checks (`test_bp6.txt`): the ball residual is $\le1.7\cdot10^{-15}$ for $n=4,6,8$, and ellipsoids give $\le7.8\cdot10^{-15}$.
  - The complex-step Jacobian agrees with finite differences to $5\cdot10^{-10}$.
  - At the ball the degree-4, 6, 8 multipliers are $1.428571, 0.761905, 1.151515=1+5\lambda_{2m}$ ($10/7$, $16/21$, $38/33$,
    B Remark 3.6), to $7.7\cdot10^{-13}$.
  - The smallest singular value at the ball is $0.088/0.033/0.019$ for $M=8/16/24$: the ball is isolated after normalization.
- **Convex class** (`bp6conv.py`). The logarithm of the curvature radius is a Chebyshev series in $t=\cos2\alpha$. $h$ is
  obtained by spectral integration, and $R=Z=1$ is imposed by a penalty. $g$ is evaluated by inverting the polar angle of the
  support point, and the residual is $\log(hA/(\beta ZR^{5}))$.
  - Checks (`test_bp6conv.txt`): ball $1.1\cdot10^{-14}$; ellipses $(1,0.5),(1,1.8),(0.8,1.3)$ give $\le4.4\cdot10^{-15}$, with
    $R,Z$ recovered.
  - An independent second evaluation (cubic spline of $\rho$ plus direct quadrature) agrees to $1.65\cdot10^{-14}$ on a body
    with defect $0.16$.
  - The Jacobian check gives $3.3\cdot10^{-8}$.

### 6.2 Continuation in $\mu_1$, radial class (non-convex shapes allowed)
Least squares of the residual plus $10^3(\mu_1-m)$, Levenberg–Marquardt, $M=16$ (`continuation_mu1.py`). Here eps is the maximum
residual on a fine grid.

| $m$ | 0.75 | 0.9 | 0.95 | 0.975 | 1 | 1.025 | 1.05 | 1.1 | 1.6 |
|---|---|---|---|---|---|---|---|---|---|
| eps | 2.94 | 4.6e-2 | 1.18e-2 | 5.5e-3 | 1e-15 | 5.3e-3 | 2.4e-2* | 0.32 | 0.82 |

\* At $m=1.05$ the solver jumped to a worse branch. The value at $M=8,12$ is $1.09\cdot10^{-2}$, $1.07\cdot10^{-2}$.

Refinement at $m=0.95$ (`refine_check.py`): eps $=0.01179, 0.01177, 0.01176, 0.01175, 0.01175$ for $M=8,12,16,24,32$, so the
value has converged and is positive. Every minimizer with $m\ne1$ is non-convex: the minimal curvature of the meridian ranges
from $-0.88$ to $-1.7\cdot10^4$ over the table. At $m=0.95$ it lies between $-0.8$ and $-5.4$ for $M=8$–$32$, attained near
$\psi\approx0.1$–$0.2$.

### 6.3 Convex class: continuation, random deflated starts, long polish
- **Continuation** (`search_conv.py cont N`; penalty $10^2(\mu_1-m)$, steps $0.025$). Both runs were stopped by their time
  limits before reaching the $m<1$ branch: $N=12$ at $m=1.375$, $N=20$ at $m=1.225$.

  | $m$ | 1.025 | 1.05 | 1.075 | 1.1 | 1.15 | 1.2 | 1.25 | 1.3 | 1.375 |
  |---|---|---|---|---|---|---|---|---|---|
  | eps, $N=12$ | 5.45e-3 | 1.07e-2 | 1.53e-2 | 1.95e-2 | 2.83e-2 | 5.80e-2 | 0.110 | 0.160 | 0.234 |
  | eps, $N=20$ | 5.33e-3 | 1.05e-2 | 1.53e-2 | 1.96e-2 | 2.97e-2 | 5.59e-2 | — | — | — |

  The two resolutions agree to a few percent, so the constrained minimal defect is resolved.

  For $m\ge1.15$ the minimal curvature radius tends to $0$ ($\sim10^{-7}$): the minimizers run into the boundary of the convex
  class. For $m\le1.1$ the maximal residual sits at the equatorial normal $\alpha=\pi/2$.
- **Random deflated starts** (`search_conv.py rand 12 40 1`). The residual was multiplied by $(1/|c|^2+1)$, where $c=0$ is the
  ball, and the result was then polished without deflation (200 evaluations). 26 starts finished within the time limit, at
  amplitudes $0.3$–$1.5$ times $j^{-1.2}$. After polishing, their defect lies in $[2.8\cdot10^{-4},8.2\cdot10^{-3}]$ with
  $|\mu_1-1|\le0.026$; all are near-ball bodies. Solutions have defect $\sim10^{-15}$ at this resolution.
- **Long polish** (`polish_best.py`, output `polish_best_N12_s1.txt`). The three lowest-defect starts were polished for up to
  5 rounds of 300 evaluations each. All three converge to the ball: defect $5.6\cdot10^{-16}$–$8.9\cdot10^{-16}$, $|c|<10^{-3}$,
  $\mu_1=1.00000$. So the near-ball minima were unconverged approaches to the ball, not separate local minima.

### 6.4 Interpretation
- The minimal defect at $\mu_1=m$ is $\approx(0.21$–$0.24)|m-1|$ for $|m-1|\le0.05$, about the same in both classes and
  stable under refinement.
- No non-ellipsoidal (BP5) body was found, convex or not, and there is no candidate counterexample.
- The C1 mechanism is visible: a solution with $\mu_1\ne1$ would need $S^-(\rho-1)>S^-(h-1)$, which Lemma 1.1 forbids for convex
  bodies, and the unconstrained minimizers are indeed non-convex.

### 6.5 Tests of the proof ingredients and final numerical status
- Lemma 1.1, Lemma 1.2 and Lemma 2.2: see §§1–2 (1000 bodies and 900 functions, 0 violations after refinement).
- **End-to-end** (`test_endtoend.py`, output `test_endtoend.txt`). This tests the inequality behind C1 on 300 random convex
  meridians with $R=Z=1$ and $J_k[f](1)=0$, which are not solutions (150 each for $k=1,2$):
  $$S^-_{(0,1)}\big(\beta_ks^{2k-1}(1/H-1)\big)=S^-_Q(h-1)=S^-_Q(\rho-1)\ge S^-_{(0,1)}(J_k[f])+1.$$
  - Method: the boundary is parametrized exactly by $x(\alpha)=h\nu+h'\nu'$, and one trapezoid rule on $1.6\cdot10^5$ exact
    nodes is used for every integral in $z$, including the moment constraint.
  - Result: 0 mismatches of $S(h-1)=S(\rho-1)$, 0 Rolle violations and 0 end-to-end violations. Histogram of
    $(S(h-1),S(\rho-1),S(J_k))$: $k=1$: {(1,1,0):131, (2,2,1):6, (3,3,0):5, (3,3,2):5, (4,4,1):1, (4,4,3):2}; $k=2$:
    {(1,1,0):120, (2,2,0):9, (2,2,1):11, (3,3,0):3, (3,3,1):4, (3,3,2):3}.
  - A first version of this test computed $\rho$ by a discrete minimum, which is biased upward by $\sim10^{-7}$, and zeroed the
    moment with a different quadrature than the one used for $J_1$. For $k=1$ it reported 52 "violations", all of them spurious
    sign changes of $J_1\sim(1-s)^2$ near $s=1$. They disappear with the exact parametrization above.
- **Status.** Every solution found by any method (continuation, deflation, long polish, two discretizations, resolutions up to
  $M=32$ / $N=20$) is the ball. The defect needed to force $\mu_1=m\ne1$ is positive, linear in $|m-1|$ near $1$, and stable
  under refinement. No candidate counterexample.

## 7. Ledger

| # | claim | dimension | tag |
|---|---|---|---|
| L1.1 | $S^-_{\rm cyc}(h_M-h_N)=S^-_{\rm cyc}(\rho_M-\rho_N)$, planar convex bodies, $0$ interior | plane | [proved] (+ 500 random pairs) |
| L1.2 | quadrant version, doubly symmetric $M$ against the disc | plane | [proved] (+ 500 bodies) |
| L2.1 | $J_k=\beta_ks^{2k-1}(1/H-1)$, $J_k(0)=J_k(1)=0$; sign correspondences | $n=2k+2$ | [proved] |
| L2.2 | Rolle step | — | [proved] (+ 900 cases) |
| C1 | finitely many crossings $\Rightarrow$ ball ($R=Z=1$); no smoothness | even $n\ge4$ | [proved] |
| C4.1 | finitely many crossings of $\partial E_{R,Z}$ $\Rightarrow$ $K=E_{R,Z}$ | even $n\ge4$ | [proved] |
| C4.2 | meridian $h$ or $\rho$ real-analytic on $[0,\pi/2]$ $\Rightarrow$ ellipsoid (B T4.1(c) unconditional; Paper 95 C(d)) | even $n\ge4$ | [proved] |
| C4.3 | M₆ (and (3.1)) under finiteness | $n=6$ (even $n$) | [proved] |
| P4.4 | $r_e\ne1$ $\Rightarrow$ definite signs at both ends; counterexample to M₆ oscillates at interior points | even $n\ge6$ | [proved] |
| P4.5 | interior accumulation at $\alpha^*$: $h-1=o(\lvert\alpha-\alpha^*\rvert^k)$; accumulation of $\rho-1$ at $\frac\pi2-\alpha^*$ | even $n\ge4$ | [proved] |
| — | M₆ in general | $n=6$ | [conditional on Lemma N₆ (§8)] |
| — | every (BP5) body of revolution is an ellipsoid | even $n$ | [conditional on finiteness of crossings]; open |
| §5 | odd $n$ via the same chain | odd $n$ | [failed]: Abel kernel not TP₂ |
| §5 | first route (TP + Karlin variation diminishing): $\mu_1=1$ under finiteness; one identity in ℝ⁸ | $n=6,8$ | [proved modulo Karlin Ch. 5 Thm 3.1]; superseded by C1 |
| N | no non-ellipsoidal solution; constrained minimal defect $\approx(0.21$–$0.24)\lvert\mu_1-1\rvert$, resolution-stable | $n=6$ | [numerical] |

## 8. The smallest missing lemma

**Lemma N₆ (interior non-oscillation).** For every (BP5) body of revolution in ℝ⁶ normalized by $R=Z=1$, the sign changes of
$\rho-1$ do not accumulate (§1) at any point of the open interval $(0,\pi/2)$. By Prop. 4.5(b) the same then holds for $h-1$.
The converse direction is not proved.

- *Lemma N₆ $\Rightarrow$ M₆.* Suppose $\mu_1\ne1$, i.e. $r_e\ne1$.
  - Prop. 4.4(a),(c): $h-1$ has a definite sign near both ends, so its sign changes do not accumulate at $0$ or $\frac\pi2$.
  - Lemma N₆ with Prop. 4.5(b): they do not accumulate inside either.
  - By compactness (§1), $S^-_Q(h-1)<\infty$. C1 gives $K=B^6$, contradicting $\mu_1\ne1$.
- *A sufficient condition.* Real-analyticity of $\partial M$ on the open meridian arc implies Lemma N₆. Note that it is not B's
  T4.1 hypothesis, which requires analyticity up to the poles and equator.
- *After M₆.* For C^∞ meridians, B's Cor. 3.3 gives infinite-order contact at the ends. The full ellipsoid conclusion then needs
  finiteness near the ends in this flat case (Remark 4.6). For general even $n$, the analogue of Lemma N₆ together with
  finiteness at the ends is exactly what C1 needs.

Why this is the right size. Theorem 3.2 of `constructor_B.md` shows that nothing local at the ends forces M₆. C1 shows that
global oscillation is the only remaining way to fail, and the obstruction has explicit structure (Props. 4.4–4.5): tangencies of
order $k$ to the circle, paired by the reflection $\alpha\mapsto\frac\pi2-\alpha$.
