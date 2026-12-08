# constructor_B — skeleton-topology (N068), second pass: the configuration Θ

Curated by Paata Ivanisvili.

**Outcome.** Θ occurs with positive probability in the skeleton of the Gaussian entire function
[computer-assisted, rigorous]. The proof applies Theorem soft to an explicit real polynomial $g$ of degree 199
(coefficients in `code_B/g125_coeffs.txt`). For three of its zeros, $g$ satisfies (S1)–(S4) and its patch is Θ. All the
analytic input is certified with Arb ball arithmetic (python-flint 0.9.0) by `code_B/cert_theta.py`, whose log is
`code_B/cert_theta_log.txt` ("RESULT: CERTIFIED"). By Proposition prop:theta-intro this answers [Iva1, Question 12.4]
**negatively**: with positive probability $K$ has a local maximum $m$ with $\deg(m)-M(m)>\ell(m)$. Question 12.5 itself
stays open, because Θ is now known not to be an almost sure restriction.

Notation as in `paper/skeleton-topology/main.tex`: $U_g=\log|g|-\frac12|z|^2$, $L=g'/g$, $w=L'$, $G=L-\bar z=\overline{\nabla U_g}$,
so $\langle\nabla U_g,n\rangle=\operatorname{Re}(Gn)$; $\operatorname{Hess}U_g\,h=-h+\overline{wh}$, eigenvalues $-1\pm|w|$, unstable
direction of a saddle $e_+=e^{-i\arg w/2}$, stable direction $e_-=ie_+$. Θ = triangle $m,u,\mathsf w$ plus three edges
$m$–$v$ inside it, all three bounded faces marked (main.tex line 843). The triangle vertex the paper calls $w$ is written
$\mathsf w$ here, to keep it apart from $w=L'$.

## 0. Openness re-check (2026-12-08) [checked]
Web and arXiv searches turned up nothing newer than 2026-12-06 on Question 12.5, on [Iva1, Q12.4], or on Θ. The searches
covered the GEF gradient-flow skeleton, NSV Question 12.5, loops and degrees of maxima of the GEF potential, and
gravitational allocation for GEF zeros.

## 1. Main result

**Theorem B.** [computer-assisted, rigorous] Let $g(z)=\sum_{k=0}^{199}c_kz^k$, where $c_k$ are the IEEE doubles listed
in `code_B/g125_coeffs.txt` (exact dyadic rationals, all real). Let $F=\{a,\bar a,b\}$ with $a\approx4.465769+0.731926i$ and
$b\approx6.273705$. Then $g$ satisfies (S1)–(S4) of Theorem soft for $F$, and the patch $(\Gamma_g,\{B_g(a),B_g(\bar a),B_g(b)\})$
is equivalent to Θ. Hence Θ occurs with positive probability in the skeleton $K$ of the GEF.

**Corollary B.** [computer-assisted, rigorous; uses Theorem soft and Proposition prop:theta-intro, both proved in the paper]
With positive probability $K$ has a local maximum $m$ with $\deg(m)-M(m)>\ell(m)$. So [Iva1, Question 12.4] has a
negative answer. This also settles the dichotomy in main.tex lines 222, 846, 860 and §10(2): Θ is not excluded, which is
consistent with Conjecture A.

(The coefficients are $c_k=\mathrm{fl}(\xi_k\,e^{-\frac12\log\Gamma(k+1)})$ with $\xi$ the first 200 entries of
`numpy.random.default_rng(125).standard_normal(260)`, i.e. a truncated real-coefficient GEF sample. Only the file is
used. Any polynomial with these exact coefficients works, and nothing depends on how they were produced.)

### The certified objects (all coordinates from the log)
| name | type | centre (±1e-10) | $|w|$ |
|---|---|---|---|
| $m$ | max, real | 2.786870057810203 | 0.079160 |
| $s_2$ | saddle, real, $w>1$ | 4.763095680943765 | 2.050690 |
| $v$ | max, real | 5.055160334277836 | 0.097413 |
| $t_2$ | saddle, real, $w<-1$ | 6.972121046665878 | 4.317652 |
| $s_1$, $\bar s_1$ | saddles | 5.294019406799350 ± 0.659764171179302i | 1.286678 |
| $t_1$, $\bar t_1$ | saddles | 6.158094364167030 ± 0.785686496221182i | 3.464856 |
| $u$, $\bar u$ | maxima | 8.092892591512186 ± 1.983233324582581i | 0.386811 |
| $a$, $\bar a$ | simple zeros | 4.465769114750366 ± 0.731925527373085i | $|g'|\approx5.2\cdot10^4$ |
| $b$ | simple zero, real | 6.273704867035624 | $|g'|\approx3.6\cdot10^8$ |

The patch: $e_1=\overline{\sigma(s_1\to m)\cup\{s_1\}\cup\sigma(s_1\to v)}$, $e_2=[m,v]$ (edge of $s_2$), $e_3=\bar e_1$;
$f_1=\overline{\sigma(t_1\to m)\cup\{t_1\}\cup\sigma(t_1\to u)}$, $f_2$ = edge of $t_2$ (from $u$ to $\bar u$, crossing $\mathbb R$
vertically at $t_2$), $f_3=\bar f_1$. Vertices $m,v,u,\bar u$; the triangle is $T=f_1\cup f_2\cup f_3$ with vertices
$m,u,\bar u$; the theta $C\cup e_2$ with $C=e_1\cup e_3$ sits inside it. Faces: $B(a)$ bounded by $e_1,e_2$; $B(\bar a)$
bounded by $e_2,e_3$; $B(b)$ bounded by $e_1,e_3,f_1,f_2,f_3$.

## 2. Certified facts (C1)–(C6) [computer-assisted, rigorous]
All of these are checked by `cert_theta.py` (+ `cert_theta_W.py`, run in the same process). §3 lists the methods and
error bounds.

- **(C1) Krawczyk.** Each of $m,v,s_2,t_2,s_1,t_1,u$ is the unique zero of $G$ in the square of half-width $10^{-10}$
  about the centre above, with the $|w|$-interval shown ($|w|<1$ for the maxima, $>1$ for the saddles: nondegenerate). The same
  holds for the zeros $a,b$ of $g$, which are simple. The squares about real centres are symmetric under conjugation, so
  the unique point in them is real. Moreover $w(s_2)>1$, $w(t_2)<-1$, $m<s_2<v<b<t_2$ and $m<\operatorname{Re}a<v$.
- **(C2) Trapping disks.** On $D(m,0.1)$, $D(v,0.08)$, $D(u,0.1)$ (centres as above) $g\ne0$ and $\sup|w|\le0.2474$,
  $0.5386$, $0.5090$ respectively.
- **(C3) Saddle cones.** For each of the five upper separatrices (two at $s_1$, two at $t_1$, the upward one at $t_2$),
  a cone $K=\{s+\alpha e_++\beta e_-:0<\alpha\le A,\ |\beta|\le\kappa\alpha\}$ is certified. Parameters: $(\kappa,A)=(0.05,0.015)$
  at $s_1$ and $(0.1,0.05)$ at $t_1,t_2$, valid for every $s$ in the Krawczyk square. On it
  $\varepsilon:=\sup|w-\tilde w|$ satisfies $\varepsilon(1+\kappa^2)<2\kappa|\tilde w|$ and $\varepsilon\sqrt{1+\kappa^2}<|\tilde w|-1$
  (the values of $\varepsilon$ are 0.0617, 0.0627, 0.1438, 0.1655, 0.1041). Here $\tilde w=|w(\tilde s)|\,e_+^{-2}$, which
  makes $e_+$ an exact eigenvector. The two cones at $s_1$ have opposite axes, $e_+\approx\mp(0.0404+0.9992i)$ for the
  branches to $v$ and to $m$; so do the two at $t_1$, $e_+\approx\pm(0.9874+0.1584i)$ for $u$ and $m$; at $t_2$, $e_+=i$.
  So distinct branches are certified.
- **(C4) Initial boxes and tubes.** For each of the five, there is an initial rectangle $P_1$ ($\alpha\in[A-0.15A,A+0.4A]$,
  $|\beta|\le2\kappa A$) containing the cone's exit face in its interior. It is followed by a chain of strictly convex
  quadrilaterals $P_2,\dots,P_N$, with 151, 529, 254, 656 and 256 pieces for $s_1\to v$, $s_1\to m$, $t_1\to u$, $t_1\to m$,
  $t_2\to u$ (max gate width ≤ 0.048). Consecutive pieces share a gate. On every gate $\nabla U$ points forward, and on
  every side wall and on the entrance of $P_1$ it points strictly inward. The last gate lies in the trapping disk of the
  target maximum. No piece contains any of the 10 critical points (distance ≥ 0.021).
- **(C5) Region W.** $\mathbb C$ is gridded by squares of side 1/64 on $[1.5,9.5]\times[-3.5,3.5]$, symmetric about $\mathbb R$.
  Mark every square meeting the bounding box of a piece of the enclosure $E_T$ of $T$ (cones, $P_1$'s and tubes of $f_1,f_2$
  and their mirror images, plus the squares around $D(m,0.1)$ and $D(u,0.1)$). $W$ is the union of the 41,024 squares not
  reached by 4-connected flood fill from the frame through unmarked squares. Let $W^+=W\cup$ (the 4 squares
  met by the enclosure $E_{e_1}$ of $e_1$ but outside $W$). **On $W^+$ the zeros of $g$ are exactly $a,\bar a,b$, and
  the critical points of $U_g$ are exactly the 10 listed.** The uniqueness disks used for this are $D(p,0.04)$ for the
  saddles ($|w|\ge1.11$ on them), the trapping disks for the maxima, and $D(a,0.02)$, $D(b,0.02)$, on which $g$ is injective.
  Every piece of $E_{e_1}$ lies in $W^+$.
- **(C6) Segment.** The vertical segment $\{\operatorname{Re}a+iy:0\le y\le\operatorname{Im}a\}$ is disjoint from
  $E_{e_1}$ (vertical gap ≥ 0.95).

## 3. How (C1)–(C6) are certified, with error bounds

**Ball evaluation.** `ballg.py` uses Arb at 128 bits. With the exact coefficients it precomputes $g^{(j)}/j!$ as
`acb_poly` for $j\le J+2$, $J=12$. On a disk $Q=D(c,\rho)$ ($c$ an exact double point, $\rho<1/2$):
1. $t_j=g^{(j)}(c)/j!$ (balls), $\lambda=t_1/t_0=L(c)$, and $\varphi(h)=e^{-\lambda h}g(c+h)=\sum\varphi_jh^j$ with
   $\varphi_j=\sum_{i\le j}t_i(-\lambda)^{j-i}/(j-i)!$, so that $\varphi_1=0$ and $2\varphi_2/\varphi_0=w(c)$.
   Factoring out $e^{\lambda h}$ removes the large correlated growth of $g$ and $g'$; the resulting radii are close to optimal:
   $G$-radius $\approx(1+|w|)\rho$.
2. Tail by Cauchy on $|h|=R=1$: $|\varphi_j|\le M_\varphi R^{-j}$ with $M_\varphi=e^{|\lambda|R}P_{\rm abs}(|c|+R)$, $P_{\rm abs}(t)=\sum|c_k|t^k$.
   With $x=\rho/R$, the tails of $\varphi,\varphi',\varphi''$ beyond order $J$ are bounded by $M_\varphi\sum_{j>J}x^j$,
   $M_\varphi\sum_{j>J}jx^{j-1}$ and $M_\varphi\sum_{j>J}j(j-1)x^{j-2}$ (closed forms in the code).
3. Hence $\varphi\in B(\varphi_0,e_0)$, $\varphi'\in B(0,e_1)$, $\varphi''\in B(2\varphi_2,e_2)$ on $Q$, where $e_i$ is the
   Taylor sum of $|\varphi_j|\rho^{\cdot}$ plus the tail. If $m_0:=|\varphi_0|-e_0>0$, then $g\ne0$ on $Q$ and
   $G(Q)\subset B\big(G(c),\,e_1/m_0+\rho\big)$ (from $G(c+h)=G(c)+\varphi'/\varphi-\bar h$), and
   $w(Q)\subset B\big(w(c),\,(e_2|\varphi_0|+2|\varphi_2|e_0)/(|\varphi_0|m_0)+(e_1/m_0)^2\big)$.
4. Near zeros of $g$ a plain form is used: $g$, $g'$ on $Q$ are enclosed by Taylor sums of $|t_j|\rho^j$ plus Cauchy
   tails with $M=P_{\rm abs}(|c|+1)$. Then $H=g'-\bar zg$ (whose zeros off $Z(g)$ are the critical points) is excluded by
   $|H(c)|>e_{g'}+(|c|+\rho)e_g+\rho|g(c)|$, and $g$ by $|g(c)|>e_g$.
All comparisons use the lower and upper endpoints of the balls.

**(C1)** For critical points, 2D Krawczyk for $(\operatorname{Re}G,\operatorname{Im}G)$ is used, with Jacobian
$\begin{pmatrix}\operatorname{Re}w-1&-\operatorname{Im}w\\ \operatorname{Im}w&\operatorname{Re}w+1\end{pmatrix}$. The interval Jacobian
comes from the $w$-enclosure on the disk through the square, and $Y$ is the inverse of the float midpoint Jacobian. The
condition checked is $K(X)\subset\operatorname{int}X$. For zeros, complex Krawczyk on a disk: $|y g(\tilde z)|+q r<r$ with
$q\ge|1-yg'(X)|$.

**(C2) ⇒ trapping.** On $|z-\tilde m|=r$, $\nabla U(z)=M_z(z-m)$, where $M_z$ is the Hessian averaged over $[m,z]$, so
$M_z=-I+A$ with $\|A\|\le q:=\sup_D|w|$. This gives $\langle\nabla U,z-\tilde m\rangle\le-(1-q)r^2+(1+q)\delta r<0$ for
$\delta=|m-\tilde m|\le1.5\cdot10^{-10}$. So $D$ is forward invariant. $G$ is injective on $D$, since
$G(z_2)-G(z_1)=w_{\rm av}h-\bar h$ with $h=z_2-z_1$ and $|w_{\rm av}|\le q$, so $|G(z_2)-G(z_1)|\ge(1-q)|h|$. Hence $m$
is the only critical point in $D$, and every orbit entering $D$ converges to $m$. [proved, given (C2)]

**(C3) ⇒ cone invariance.** In coordinates $z=s+\alpha e_++\beta e_-$, $\dot z=\tilde H(z-s)+\overline{E(z-s)}$ with
$|E|\le\varepsilon$. On the side $\beta=\kappa\alpha$:
$\frac{d}{dt}(\beta-\kappa\alpha)\le-\alpha\,(2\kappa|\tilde w|-\varepsilon(1+\kappa^2))<0$, and symmetrically on the other side.
In $K$, $\dot\alpha\ge\alpha(|\tilde w|-1-\varepsilon\sqrt{1+\kappa^2})>0$. The branch of $W^u(s)$ tangent to $+e_{+,\rm exact}$
(which differs from $e_+$ by an angle $\ll\arctan\kappa$) is therefore in $K$ for $t\to-\infty$. It stays in $K$ and leaves
through the exit face $\alpha=A$ in finite time. [proved, given (C3)]

**(C4) ⇒ tubes.** Each piece is checked as follows.
- Every gate, wall, and face of $P_1$ is an exact segment between two doubles.
- The condition $\operatorname{Re}(Gn)>0$ is checked with $n=\pm i(Q-P)$ computed exactly in Arb. The check covers the
  segment by disks $D(\text{mid},\tfrac12|Q-P|(1+10^{-9})+10^{-13})$ and bisects up to 14 times; 8,480 segment checks
  were needed in total.
- Strict convexity and the inclusion of the cone's exit region (padded by $3\cdot10^{-10}$) in $\operatorname{int}P_1$
  are tested exactly with rationals on the double coordinates.

A trajectory inside a piece cannot leave through a wall or through the entrance gate, since the flow points strictly
inward there. It must leave in finite time, because the closed piece contains no critical point (by (C5), the pieces lie
in $W^+$ and avoid the 10 known points). So it leaves through the exit gate into the next piece. The last gate lies in a
trapping disk. Hence the separatrix converges to the target maximum, and it is contained in its enclosure. [proved, given (C4), (C5)]

How the tubes were built (numerical; it does not enter the proof): a centre orbit and two side curves solving
$\dot z=T\pm0.05\,iT$ ($T$ the unit ascending direction) are integrated by RK4 with turning-angle step control. Gates are
placed on normals of the centre orbit wherever the width or the direction changes by more than 4% / 0.02 rad, or after
0.01 of arclength. The outward drift makes the walls inward-pointing even where the flow expands transversally, for
instance where $f_1$ passes 0.07 from $s_1$.

**(C5) ⇒ exclusion.** Each square of $W^+$ in the closed upper half-plane (20,512 squares, 20,604 evaluations,
quadtree depth ≤ 7, 0 failures) is accepted if one of the following holds:
- $g\ne0$ and $G\ne0$ on the square, by the $\varphi$-form;
- $g\ne0$ and the square lies in a uniqueness disk of a known critical point;
- by the plain form, $g\ne0$ (or the square lies in a uniqueness disk of a known zero) and $H\ne0$.

The lower half follows by conjugation ($G(\bar z)=\overline{G(z)}$, and $W$ is symmetric; this was checked).

## 4. From (C1)–(C6) to Theorem B [proved]
1. **Edges of $T$.** By (C2)–(C5), the five upper separatrices converge as named. By symmetry the downward separatrix of
   $t_2$ is the mirror of the upward one and ends at $\bar u$. A trajectory through a non-real regular point never meets
   $\mathbb R$: otherwise it would be conjugation-invariant, hence real. So $f_1\setminus\{m\}$ lies in the upper half-plane,
   $f_2\cap\mathbb R=\{t_2\}$, and $T=f_1\cup f_2\cup f_3$ is a Jordan curve (distinct trajectories are disjoint) with
   $T\cap\mathbb R=\{m,t_2\}$.
2. **Symmetric Jordan curves.** If a Jordan curve $J=\bar J$ meets $\mathbb R$ exactly in $p<q$, then
   $\operatorname{int}J\cap\mathbb R=(p,q)$. Proof: $\operatorname{int}J$ is connected and conjugation-invariant. If it
   missed $\mathbb R$, it would split into two nonempty open halves, which is impossible. The unbounded intervals lie in
   $\operatorname{ext}J$. So $\operatorname{int}T\cap\mathbb R=(m,t_2)$.
3. **$\overline{\operatorname{int}T}\subset W$.** $T\subset E_T\subset$ marked squares. A chain of unmarked squares from the
   frame into $\operatorname{int}T$ would give a path from outside to inside missing $T$. So $W\supset\overline{\operatorname{int}T}$.
4. **Edge $e_2$.** $[m,v]\subset\overline{\operatorname{int}T}\subset W$ contains no zero and no critical point except
   $m,s_2,v$ (C5). Since $w(s_2)>1$ is real, $\operatorname{Hess}U(s_2)=\operatorname{diag}(w-1,-w-1)$, so the unstable
   direction is $\mathbb R$. Each ascending branch is conjugation-invariant, hence real, so the branches are $(m,s_2)$ and
   $(s_2,v)$, ending at $m$ and $v$.
5. **Theta.** $C=e_1\cup e_3$ is a Jordan curve with $C\cap\mathbb R=\{m,v\}$, so $\operatorname{int}C\cap\mathbb R=(m,v)$.
   $C\cap T=\{m\}$, because $v\in(m,t_2)\subset\operatorname{int}T$ and distinct trajectories are disjoint. Hence
   $C\setminus\{m\}\subset\operatorname{int}T$ (it is connected and contains $v$), and $T\setminus\{m\}\subset\operatorname{ext}C$
   (it is connected and contains $t_2>v$).
6. **Faces.** $\Gamma=T\cup C\cup e_2$ is connected with $V=4$ and $E=6$, so it has $F=4$ faces. They are:
   $\Phi=\operatorname{int}C\cap\{\operatorname{Im}>0\}$ (bounded by $e_1\cup e_2$; θ-curve lemma), $\bar\Phi$,
   $\Psi=\operatorname{int}T\setminus\overline{\operatorname{int}C}$ (bounded by $C\cup T$, with $\overline\Psi$ pinched
   at $m$), and $\operatorname{ext}T$.
7. **Zeros in faces.** By (C6), $[\operatorname{Re}a,a]$ misses $e_1$. It misses $e_3$ because $e_3$ lies in the lower
   half-plane, and $\operatorname{Re}a\in(m,v)\subset\operatorname{int}C$. Hence $a\in\Phi$ and $\bar a\in\bar\Phi$.
   Also $b\in(v,t_2)\subset\Psi$. By (C5) the bounded faces contain no other zeros, and no critical points (the 10 lie on $\Gamma$).
8. **Basins = faces.** Each bounded face $Y$ is a flow-invariant open set (its boundary consists of orbits and critical
   points) with exactly one zero and no critical point. A descending orbit in $Y$ cannot accumulate at a maximum, nor at
   a saddle (that would put it on an ascending separatrix, which lies in $\Gamma$). So it reaches the zero, and $Y\subset B(a_Y)$.
   Conversely $B(a_Y)$ is connected and misses $\Gamma$, so $B(a_Y)=Y$. (This is the argument of the paper's Lemma triangle.)
9. **Hypotheses and Θ.** (S1) and (S3) follow from (C1) and (C5): the critical points on $\overline\Phi\cup\overline{\bar\Phi}\cup\overline\Psi$
   are the 10 nondegenerate ones. (S2) holds because the basins are the bounded faces. (S4) holds because every edge is
   a pair of ascending separatrices ending at maxima, so $\Gamma$ contains no saddle–saddle connection. The facial walks
   are $(e_1,e_2)$, $(e_2,e_3)$, $(e_1,e_3,f_3,f_2,f_1)$ and the outer face $(f_1,f_2,f_3)$. These are those of Θ
   ($m\leftrightarrow m$, $v\leftrightarrow v$, $\{u,\bar u\}\leftrightarrow\{u,\mathsf w\}$). An equivalence follows from
   the Jordan–Schoenflies theorem: map $T$ to the triangle; $\overline{\operatorname{int}C}$ is a closed disk meeting $T$
   only at $m$; $e_2$ is a cross-cut of it. Θ is mirror-symmetric, so orientation is not an issue. Theorem soft then gives
   positive probability. $\square$

## 5. Why the real model: a symmetric mechanism, and numerics
**Lemma 1.** [proved] Let $g$ have real coefficients. Let $m<s_2<v$ be consecutive critical points of $U|_{\mathbb R}$,
with $m,v$ nondegenerate maxima of $U$, $s_2$ a nondegenerate saddle with $w(s_2)>1$, and $g\ne0$ on $[m,v]$. Suppose the
zero $a$ at the upper side of $e_{s_2}$ has $\partial B(a)$ made of exactly two edges, and $\deg v=3$. Then all three
edges at $v$ end at $m$, and $B(a)$, $B(\bar a)$ are both bounded by two edges, so $v$ is a theta vertex.
*Proof.* As in step 4, $e_{s_2}=[m,v]$. The other edge $e$ of $\partial B(a)$ closes the boundary walk, so it joins $v$
to $m$. $\bar e$ is also an edge, and $B(\bar a)$ is bounded by $[m,v]$ and $\bar e$. So the three edges at $v$ are
$[m,v],e,\bar e$. $\square$

So in the real model one bigon forces the second by symmetry. This explains why thetas, absent among 3018 degree-3
vertices of the GEF (paper §9), show up readily in real samples.

Real-coefficient search [numerical] (`code_B/real_theta_search.py`, the paper's pipeline with real $N(0,1)$ coefficients,
radius 12, window $|z|<7$). The bigon-face histograms (0,1,2,3) of degree-3 maxima, for real and off-axis maxima:

| seeds | real deg-3 maxima | real histogram | off-axis deg-3 maxima | off-axis histogram | thetas | output |
|---|---|---|---|---|---|---|
| 1–200 | 45 | (40,4,1,0) | 135 | (127,8,0,0) | 1 (seed 125) | `rts_1_200.txt` |
| 201–2000 | 449 | (418,30,1,0) | 1197 | (1113,84,0,0) | 1 (seed 1830) | `rts_201_2000.txt` |
| 2001–6000 | 937 | (874,58,5,0) | 2614 | (2472,142,0,0) | 5 (2093, 2855, 3496, 4738, 5613) | `rts_2001_6000.txt` |

All 7 thetas are real. For seeds 125 and 1830 an independent re-trace (`theta_explore.py`, Dormand–Prince with
tolerance 1e-12; outputs `explore_125.txt`, `explore_1830.txt`) shows the patch is exactly Θ. Seed 1830 is nearly
degenerate ($|w(v)|=0.9625$), so seed 125 was certified.

## 6. Remarks and caveats
- **Trust base.** The proof relies on Arb and python-flint being correct, and on `ballg.py` / `cert_theta*.py` being
  correct. It has not been re-implemented independently. The non-ball parts are float bookkeeping with margins far
  above rounding: grid bounding boxes are padded by 1e-9 against gaps of at least 1/64, and the separations (≥ 0.021
  from known critical points; 0.95 for the segment in (C6)) are large. All proof-relevant convexity and inclusion tests
  are exact. Re-run: `cd code_B && nice -n 10 python3 cert_theta.py cert_theta_log.txt` (about 70 s on one core,
  needs python-flint, numpy, scipy).
- Only five separatrices are certified. The other edges come from symmetry ($e_3,f_3$, the lower branch of $t_2$) and
  from the real-axis argument ($e_2$). Descending separatrices are not needed.
- **Paper edits implied** (not made; coordinator's call): main.tex line 222 ("We do not know which, if either, is
  true"), line 846 ("We do not know whether Θ occurs"), line 860, and §10(2) are now resolved. Θ occurs, and
  [Iva1, Q12.4] is answered negatively. Conjecture A and Question 12.5 remain open.
- **Cosmetic, Figure 1(d)**: the theta edges are drawn with `bend left=40` / `bend right=40`, so they leave $m$ at
  ±40°. The triangle sides leave at ±27.5° (to $(2.5,\pm1.3)$). As drawn, each outer theta edge crosses a triangle side
  twice (out near $m$, back in near $x\approx0.55$). `bend left=20` fixes this.
- The optional blind check of the hostile-only items (§1.3(ii), C4a, C4b, C4d, C6, Proposition H) was **not done** for
  lack of time.

## Claims ledger
| # | claim | tag |
|---|---|---|
| 0 | No newer work on Q12.5 / Θ / [Iva1, Q12.4] found (2026-12-08) | [checked] |
| 1 | (C1) Krawczyk enclosures of the 10 critical points and 3 zeros; types; reality; real order | [computer-assisted, rigorous] |
| 2 | (C2) trapping disks at $m,v,u$ | [computer-assisted, rigorous] |
| 3 | (C3) cone conditions at $s_1$ (both branches), $t_1$ (both), $t_2$ (up) | [computer-assisted, rigorous] |
| 4 | (C4) initial boxes and tube chains for the five separatrices | [computer-assisted, rigorous] |
| 5 | (C5) $W$ and $W^+$; exclusion: only $a,\bar a,b$ and the 10 critical points | [computer-assisted, rigorous] |
| 6 | (C6) segment $[\operatorname{Re}a,a]$ misses $e_1$'s enclosure | [computer-assisted, rigorous] |
| 7 | Trapping, cone invariance and tube lemmas (§3) | [proved] |
| 8 | Topological reduction (§4, steps 1–9) from (C1)–(C6) | [proved] |
| 9 | **Theorem B: Θ occurs with positive probability** | [computer-assisted, rigorous] |
| 10 | **Corollary B: [Iva1, Q12.4] has a negative answer** | [computer-assisted, rigorous] (with Prop. theta-intro) |
| 11 | Lemma 1 (real-symmetric theta mechanism) | [proved] |
| 12 | Real-model theta frequencies; seeds 125, 1830 numerically exact Θ | [numerical] |
| 13 | Exclusion route (Θ excluded a.s.) | [failed]: false by 9; index, flux and area counts gave no obstruction |
| 14 | Figure 1(d) drawing flaw | [checked] (TikZ geometry) |
| 15 | Blind check of hostile-only items | not attempted |
