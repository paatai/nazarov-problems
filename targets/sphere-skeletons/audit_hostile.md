# Hostile audit (with literature check) — sphere-skeletons (N069 = P037-Q7)

**Status: FINAL (2026-12-07 19:06 UTC).** No fatal error. Fixes F1–F5 are minor, F6 is cosmetic. Literature: Theorem 4 is
partly known (the same bound holds for $N=3,4$ by a quadratic bound from 2000) and new for $N\ge5$ as far as we can tell.

Auditor: hostile auditor with literature check. Version audited: `constructor_A.md` as of 2026-12-07 17:17 (41046 bytes) and
`NOTE.md` as of 17:16 (11890 bytes). All numerics use independent code in `code_audit/` (single-threaded, about 100 kB). No file
of `code_A/` was imported or run.

## 0. Verdicts

| item | verdict | fixes / remarks |
|---|---|---|
| Thm 1(a) $S=N+M-2$ | VALID | known (Poincaré–Hopf; index relation also in DSZ04, Kidambi–Newton) |
| Thm 1(b) structure, $G=K^*$ | VALID | — |
| Thm 1(c) areas $4\pi/N$ | VALID | known: HPZ Prop. 1 |
| Thm 1(d) isthmus / 2-cuts | VALID | — |
| Thm 1(e) zero-free bulb | VALID WITH FIXES | F1, F2 (wording, one missing justification) |
| Thm 1(f) loops on $S^2$ | VALID | — |
| Prop. 2 (a.s. nondegenerate) | VALID | known in an equivalent form (Sun 2013, Thm 1.4) |
| Prop. 3 (realisation principle) | VALID | standard (Peixoto) |
| Lemma P / Corollary | correctly tagged as missing / conditional | F3: the covering sentence must be indexed by the connection |
| Lemma 3.1 | VALID | — |
| Lemma 3.2 | VALID | its proof does not use the normalisation; see F4 |
| Thm 4 ($M\le2N-4$, $S\le3N-6$, $\#\mathrm{crit}\le5N-10$) | VALID | F6 is cosmetic only |
| Lemma 3.3 | VALID | avoids the gap in Khavinson–Neumann noted by Luce–Sète–Liesen |
| Thm 5 (i), (ii) | VALID | — |
| Thm 5 (iii) | VALID WITH FIX | F4 (one sentence on the scope of Lemmas 3.1–3.2) |
| §5.1 dipoles | VALID | — |
| §5.2 Platonic (tetra/octa/icosa) | VALID | cube/dodecahedron: [numerical], reproduced independently |
| §5.3 petals | VALID WITH FIXES | F4, F5 (non-nesting of the loops) |
| §5.3 wheels | [numerical], reproduced for $N=4,5,6$ | not claimed as proved |
| §5.4 nested chains | VALID | — |

**No fatal error.** All fixes are local and fully specified in §1, and none changes a statement.

Literature, in short (details in §4):
- Thm 1(c) is HPZ Prop. 1.
- Prop. 2 is Sun 2013, Thm 1.4, transported to root coordinates.
- The method of Lemmas 3.1–3.3 and Thm 4 is Khavinson–Neumann's.
- The maximum/saddle criterion of Lemma 3.2 is known in an equivalent local form, as Thm 2 of a 2017 paper on Husimi functions (L8).
- The quadratic bound $\#\mathrm{crit}\le(N-1)^2+1$ is known: Kidambi's 1999 thesis, Prop. 4.1, published as Kidambi–Newton, Physica D 2000, for stagnation points of point vortices on $S^2$. For $N=3,4$ it already gives $5N-10$, hence also $M\le2N-4$.
- **For $N\ge5$, Theorem 4 is new as far as we can tell.** So are the fixed-point reformulation for this potential, Thm 1(f), the skeleton statements of Thm 5 and the §5 families.

## 1. Fixes (all minor, fully specified)

**F1 (Thm 1(e), proof).** The proof says "$K\setminus\bar e_s$ is connected (or empty), contains $m'$ and misses $J$". But $\bar e_s\ni m'$, so
this set does not contain $m'$. Replace with: *deleting the open edge $e_s$ splits $K$ into the components $\{m\}$ and $K'\ni m'$; $K'$
is connected (because $K$ is connected and $e_s$ is an isthmus) and $K'\cap J=\emptyset$ (because $K\cap J=\{s\}$).* The rest of the
argument is unchanged.

**F2 (Thm 1(e), the parenthesis on limiting directions).** $J=\delta_1\cup\delta_2\cup\{s,a_i\}$ is a Jordan curve whatever the
directions, since it consists of two disjoint open arcs with common endpoints. Distinct limiting directions at $a_i$ are needed only for
$\theta\in(0,2\pi)$ and for the flux $-\theta+o(1)$. The given reason ("$X=-\nabla\log|x-a_i|+O(1)$ and every trajectory arrives with a
limiting direction") does not show that *distinct* trajectories arrive with *distinct* directions. Add the following argument.
- $DY(a_i)=-c_i\,\mathrm{Id}$, so $a_i$ is a hyperbolic star node.
- By Hartman's $C^1$-linearisation theorem in dimension 2 (Hartman 1960), the flow near $a_i$ is $C^1$-conjugate to $\dot x=-c_ix$.
- For $\dot x=-c_ix$, distinct trajectories are distinct rays, and a $C^1$ diffeomorphism maps distinct rays to curves with distinct tangents at $a_i$.

**F3 (§2, "Saddle connections" paragraph).** The sentence "$\mathcal C$ is covered by countably many such neighbourhoods, and in each it is
contained in a finite union of zero sets of functions $\Delta$" is not justified as written. Near $a_0$, a configuration can have a
connection that is absent at $a_0$. For example, near a chain $s\to s'\to s''$ at $a_0$ a connection $s\to s''$ can appear, and it lies in
the zero set of no $\Delta$ defined at $a_0$. The fix is to index by the connection:
- For $a\in\mathcal C$ and a connection $c$ at $a$ (a separatrix branch of $s$ ending at $s'$), let $\mathcal C_c$ be the set of nearby $a'$ at which the continued branch connects the continued saddles.
- Then $\mathcal C_c\cap N_a\subset\{\Delta_{a,c}=0\}$. If $\Delta_{a,c}(a')\ne0$, the branch passes $s'(a')$ off its stable curve and leaves a neighbourhood of $s'$ at a level strictly below $U(s')$ (or above, for an ascending branch), so it cannot converge to $s'$.
- Saddle labels are local, so there are finitely many connection types per neighbourhood. Lindelöf's theorem then gives a countable family of pairs $(a,c)$ whose sets cover $\mathcal C$.

This affects only the conditional Corollary, because Lemma P is declared missing anyway.

**F4 (Thm 5(iii) and §5.3).** Both use $R=p'/(Np-zp')$ with $\deg p=N-1$ (a zero at $\infty$), which is outside the normalisation of
§3. Add one sentence:
- The derivation in Lemma 3.1 ($2\partial_zV=0\iff\bar z=R(z)$ on $\mathbb C\setminus\{\alpha_i\}$) holds for any polynomial $p$ of degree $N$ or $N-1$, with $V=\log|p|-\frac N2\log(1+|z|^2)$.
- So does the proof of Lemma 3.2: the identity $2\partial_zV=\varphi(R-\bar z)$ with $\varphi=(Np-zp')/(p(1+|z|^2))$, and $\varphi(z_0)=N(1+|z_0|^2)^{-2}$ at critical points.
- When $\infty$ is a zero it is not a critical point, so no critical point is missed.

I checked both computations under this reading (§2.6).

**F5 (§5.3, last sentence of the petal proof).** "Each loop crosses its ray only at $0$ and at $\rho_0\omega^k$, so it encloses exactly
the zero $r\omega^k$" only shows that the loop $J_k$ separates $r\omega^k$ from $\infty$. Add the following.
- Every zero ray and every bisecting ray is a mirror line, hence invariant. So the ascending separatrices of $s_k$ (which are not contained in a ray) meet no ray except at their endpoint $0$, and $J_k\cap\mathrm{ray}_j=\{0\}$ for $j\ne k$.
- Hence $\mathrm{ray}_j\setminus\{0\}$, which contains $r\omega^j$, lies in the component of $S^2\setminus J_k$ that contains $\infty$. So does $J_j\setminus\{0\}$, because it contains $s_j\in\mathrm{ray}_j$.
- So the loops are not nested. Each bounds a face of degree 1 containing one zero, and the face containing $\infty$ has degree $m$.

(Theorem 1(b),(f) alone do not distinguish petals from other bouquets such as nested chains.)

**F6 (Thm 4, cosmetic).** "$c\in\operatorname{crit}Q$ means $R'(c)=0$ or $(R^*)'(R(c))=0$" should be read with spherical critical
points, i.e. local degree $\ge2$; this includes poles of order $\ge2$ and $\infty$. Indeed $\deg_cQ=\deg_cR\cdot\deg_{R(c)}R^*$ and
$\operatorname{crit}R^*=\overline{\operatorname{crit}R}$, so the argument is unchanged.

(Side remark on `NOTE.md`, which is not a claim under audit. Ledger L2's "2-edge cut ⇔ double edge of $G$" needs "minimal". Theorem 1(d) of the constructor states it correctly.)

## 2. Proof check, item by item

### 2.1 Theorem 1: transfer from the plane
The duty asked whether the planar structure theorem transfers, so I checked the following points.
- **Intrinsic setting.** Every proof in Theorem 1 is written on $S^2$, with the spherical gradient, $Y=\prod_j|x-a_j|^2X$, Poincaré–Hopf, Alexander duality, and Green's formula with $\Delta_SU=-N/2$. No chart is used. The point $\infty$ is an ordinary point of $S^2$.
- **Chart versus sphere.** The chart and spherical gradients differ by the conformal factor $(1+|z|^2)^2/4$. Unparametrised trajectories, critical points and indices therefore coincide, and Theorem 1 never mixes the two.
- **Compactness.** Compactness only simplifies matters: finitely many critical points, and no escape to infinity, which the planar proof had to control.
- **New phenomenon.** The genuinely new case is the loop at a degree-2 vertex for $N=2$, and (f) handles it.

(a) I recomputed $Y$ near $a_i$:
- the $i$-th term of $X$ is $P_xa_i/|x-a_i|^2$;
- $P_{a_i+\varepsilon v}a_i=-\varepsilon v+O(\varepsilon^2)$;
- hence $DY(a_i)=-c_i\mathrm{Id}$ with $c_i=\prod_{j\ne i}|a_i-a_j|^2$.

Maxima are hyperbolic sources: $DY=\lambda\cdot(-\mathrm{Hess}\,U)$ with $\lambda>0$. Saddles have index $-1$. Poincaré–Hopf then gives
$N+M-S=2$. Only nondegeneracy is used. Correct.

(b) Correct, step by step:
- the decomposition $S^2=\bigsqcup B_i\sqcup K$;
- continuity of the entrance time, using transversality on $\partial D_i$;
- the deformation retraction $B_i\to\bar D_i$, so $B_i$ is a disc;
- $K$ is a compact, locally contractible, proper subset, so Alexander duality (Hatcher Thm 3.44) gives $\tilde H^0(K)\cong\tilde H_1(S^2\setminus K)=0$, i.e. $K$ is connected (Euler's formula is an alternative);
- the dual-map construction.

(c) This is HPZ Prop. 1 (any $n$ distinct points). In the direct Green proof, $\partial B_i$ consists of finitely many trajectory arcs
(an isthmus edge with $B_i$ on both sides is a slit, counted on both sides) on which $\partial_nU=0$. The inner circle gives flux
$-2\pi+o(1)$. Correct.

(d) Diestel Prop. 4.6.1, applied to the connected plane multigraph $G$ with $G^*=K$: cycles of length 1 and 2 correspond to loops and double edges. Correct.

(e) Correct after F1 and F2.
- The edge $e_s$ crosses $J$ transversally at $s$, because the stable and unstable curves of a hyperbolic saddle are transverse. So $m$ and $m'$ lie in different components of $S^2\setminus J$.
- $D\setminus(\sigma_m\cup\{m\})$ is connected, misses $K$, and is adjacent to $\delta_1\subset B_i$, so it lies in $B_i$.
- Green on $D\setminus D_\varepsilon(a_i)$ gives $|D|=2\theta/N$.

(f) Correct.
- A zero-free component would have area 0 by Green.
- $\deg m=2$: any path from another vertex would have to end with an edge at $m$, and the loop is the only one. So $K=\bar e_s$ and $N=2$.
- $\deg m=3$: the third half-edge belongs to a non-loop edge, which lies on no cycle, so it is an isthmus. This is purely combinatorial.

### 2.2 Propositions 2, 3; Lemma P
**Prop. 2.** $\partial_{\alpha_1}F=(z-\alpha_1)^{-2}\ne0$, so $Z=F^{-1}(0)$ is a $2N$-manifold.
- $d\pi$ fails to be onto exactly where $D_zF$ is singular.
- $D_zF$ is singular exactly when $\det\mathrm{Hess}\,V=|F_{\bar z}|^2-|F_z|^2=0$, where $F=V_x-iV_y$.
- Sard's theorem then shows that the configurations with a degenerate critical point form a null set.
- $\infty$ is critical iff $\sum\alpha_i=0$ (in $\zeta=1/z$, the gradient at $0$ is $-\frac12\sum\alpha_i$), which is a null set.

Correct.

**Prop. 3.** Correct. For $a$ MS, $Y_a$ is Morse–Smale:
- the zeros are hyperbolic;
- there are no periodic orbits, since $U$ is strictly monotone along nonconstant orbits;
- there are no saddle connections;
- the limit sets are singular points.

Peixoto's structural stability then applies, and the conjugating homeomorphism carries $K_a$ to $K_{a'}$. "Positive probability $\iff$ realised by an MS configuration" holds because the skeleton is defined only for MS configurations.

**Lemma P.** It is honestly declared missing, and the Corollary is conditional. The analytic dependence of $\Delta$ on parameters is standard (analytic stable-manifold theorem). See F3 for the covering sentence. The Melnikov remark and the great-circle obstruction are heuristic and correctly labelled as such.

### 2.3 Lemmas 3.1, 3.2
**Lemma 3.1.**
- $\deg R=N-1$ exactly, and $p'$ and $Np-zp'$ have no common zero.
- $R(\alpha_i)=-1/\alpha_i\ne\bar\alpha_i$.
- Poles are not fixed, because $f(\text{pole})=\infty$.
- $f(\infty)=\overline{N/c_{N-1}}$ is finite, so $\infty$ is not fixed.
- The normalisation is achieved by rotating a point that is neither a zero nor a critical point to $\infty$.

Correct.

**Lemma 3.2.**
- $\varphi(R-\bar z)=\big(p'(1+|z|^2)-N\bar zp\big)/\big(p(1+|z|^2)\big)=2\partial_zV$.
- At a zero of $R-\bar z$: $F_z=\varphi R'$ and $F_{\bar z}=-\varphi$.
- $\det\mathrm{Hess}\,V=|F_{\bar z}|^2-|F_z|^2$, by comparing with the real Jacobian of $(V_x,-V_y)$.
- $\varphi(z_0)=N(1+|z_0|^2)^{-2}$, and the trace is $\Delta V=-2\varphi<0$. So $|R'|<1$ gives a maximum and $|R'|>1$ a saddle.

Correct.

Chart-free form (my check): on the round metric, $\det\mathrm{Hess}_S=(N/4)^2(1-|R'|^2)$ and the eigenvalues are $\frac N4(-1\pm|R'|)$. This
matches the Platonic eigenvalues of §5.2, with $|R'|=\sqrt3,\ 5/3,\ 1.6398$, and the numerics of §3.1.

### 2.4 Theorem 4 (the main new claim). Checked hard; VALID.
- $Q=f\circ f=R^*\circ R$ has degree $(N-1)^2\ge4$ for $N\ge3$, so Fatou's theorem (Milnor §8) applies.
- At a nondegenerate maximum $z_0\in\mathbb C$: $(R^*)'(R(z_0))=(R^*)'(\bar z_0)=\overline{R'(z_0)}$. So $Q'(z_0)=|R'(z_0)|^2<1$ and $z_0$ is attracting, superattracting if $R'(z_0)=0$.
- **$f(A_0)\subset A_0$.** $f\circ Q=Q\circ f$ and $f(z_0)=z_0$, so $f$ maps the basin of $z_0$ into itself. $f(A_0)$ is connected and contains $z_0$, so it lies in $A_0$.
- Fatou gives a critical point $c\in A_0$ of $Q$. Either $c\in\operatorname{crit}R$, or $R(c)\in\operatorname{crit}R^*$, in which case $f(c)\in\operatorname{crit}R$ and $f(c)\in f(A_0)\subset A_0$. (F6: use local degrees.)
- Distinct maxima have disjoint immediate basins, which gives an injection into $\operatorname{crit}R$. Riemann–Hurwitz gives $|\operatorname{crit}R|\le2(N-1)-2=2N-4$.
- Degenerate maxima are not counted, as the statement says. $N=2$ is correctly excluded: $Q$ is Möbius, and $M=1>0=2N-4$.
- With $S=N+M-2$ this gives $S\le3N-6$ and $\#\mathrm{crit}\le5N-10$.

Attempts to break it, all unsuccessful:
- **A maximum at $\infty$.** Excluded by the normalisation.
- **Two maxima sharing a basin.** Impossible: distinct attracting fixed points have disjoint basins.
- **Critical points of $R$ at poles.** Counted by Riemann–Hurwitz on $\widehat{\mathbb C}$. Remark (1) is right that double poles are zeros of $Npp''-(N-1)p'^2$: if $B=Np-zp'$ and $B'$ vanish at $z_1\ne0$, then $Npp''=(N-1)p'^2$ there.
- **Numerical counterexamples.** None (§3.2).

### 2.5 Lemma 3.3. VALID.
**Setup.**
- $F=R-\bar z$ has $\det DF=|R'|^2-1$. This does not vanish identically on any open set, otherwise $R$ would be affine.
- Each nondegenerate zero persists under small perturbations $w$, by the inverse function theorem.
- Near a further zero $x^*$ there are regular points of $F$ arbitrarily close, so $F(U^*)$ contains balls arbitrarily close to $0$.
- A Sard-regular $w$ in such a ball, with $|w|<\eta$, gives at least $k+1$ zeros, all nondegenerate.

**Fixed points of $f_w=\overline{R-w}$.**
- They are exactly the zeros of $F-w$: poles map to $\infty$, and $f_w(\infty)$ is finite.
- The index at a fixed point is $\mathrm{sign}(1-|R'|^2)$, because an antilinear $v\mapsto\overline{av}$ has eigenvalues $\pm|a|$.
- $L(f_w)=1+\deg f_w=1-n$.
- Thm 4 applied to $R-w$ gives $n_+\le2n-2$. So $k+1\le2n_++n-1\le5N-10$.

The gap Luce–Sète–Liesen (2015) found in Khavinson–Neumann's Main Lemma is avoided: that step needed regularity of the transformed function $1/r(1/w)-\bar w$, whereas here the Lefschetz count is done on $\widehat{\mathbb C}$ directly.

### 2.6 Theorem 5 and §5. Every computation redone by hand.
**Thm 5 (i), (ii).**
- (i) $P_xa=0\iff x=\pm a$.
- (ii) After the rotation, $|r|<1$. Then $R=-z/r^2$, $|R'(0)|=r^{-2}>1$, and at $\infty$, $V=-(1+r^2)\xi^2-(1-r^2)\eta^2+O(|\zeta|^3)$. $V(iy)=\log\frac{y^2+r^2}{1+y^2}$ increases in $y^2$.
- Correct.

**Thm 5 (iii).**
- *Six maps.* Two vertices and three edges give theta, digon+loop (the loop must sit in one digon face; the two choices are homeomorphic, and interleaving is non-planar), dumbbell, and the two lollipops. With $M=1$, a "nested" and a "side-by-side" bouquet coincide on $S^2$ after renaming the darts. The list of six is complete, and the duals are as stated.
- *Family $\{t,-t,\infty\}$, critical points.* $R=2z/(z^2-3t^2)$ and $R'=-(2z^2+6t^2)/(z^2-3t^2)^2$. The critical points are $0$, $\pm\sqrt{2+3t^2}$, and $\pm i\sqrt{2-3t^2}$ (the last pair only when $t^2<2/3$).
- *Family, derivative values.* $|R'(0)|=\frac2{3t^2}$, $|R'(\pm x_0)|=1+3t^2$ and $|R'(\pm iy_0)|=|1-3t^2|$, all confirmed.
- *Morse–Smale.* The invariant real circle contains every saddle's stable curve, and the half-planes are invariant. Both are correct.
- Fix F4 applies to the use of Lemma 3.2 here.

**§5.1 dipoles.**
- $Np-zp'=-Nr^N$, so $R=-z^{N-1}/r^N$, with $|R'(s_k)|=N-1$ and $R'(0)=0$.
- Along the meridian through $s_k$, $\frac{d}{d\rho}V\propto\rho^{N-2}-r^N$. So $s_k$ is a minimum along its meridian, and its ascending branches run to $0$ and to $\infty$.
- MS holds, and the face count is correct.
- VALID.

**§5.2 Platonic.**
- Symmetry gives the face centres and edge midpoints as critical points, with Hessian $-\frac N4\mathrm{Id}$ at face centres.
- The edge-midpoint eigenvalues are $(-1-\sqrt3,\sqrt3-1)$ (tetra) and $(-4,1)$ (octa) by hand, and $(-7.91935, 1.91935)$ (icosa) numerically.
- That gives $5N-10$ nondegenerate critical points, so Lemma 3.3 excludes any others.
- The mirror circles contain the edge arcs and the midpoint–face-centre arcs. For example, for the tetrahedron the circle through $m_{12}$ has the order $v_3, m_{34}, v_4, -v_3, m_{12}, -v_4$, so the arcs from $m_{12}$ to $-v_3$ and to $-v_4$ contain no other critical point.
- VALID.

**§5.3 petals.**
- $R=mz^{m-1}/(z^m-Nr^m)$, and the critical equation reduces to $e^{im\phi}\rho^{m-2}(m-\rho^2)=-Nr^m$.
- There is a unique $\rho_0>\sqrt m$ with $\rho_0>r$. On the bisecting rays, $\max h=2(m-2)^{(m-2)/2}$ at $\rho^2=m-2$.
- $R'(\rho_0)=-(\rho_0^2-m+1)$.
- The proof is complete after F4 and F5.

**§5.4 nested chains.**
- $R_a(\varepsilon w)=\varepsilon^{-1}R_b(w)$; the implicit function theorem at the simple zeros of $p_b'$ applies; the solution is real by uniqueness.
- $R_b(\infty)=N/c_{N-1}(b)\ne0$, which needs $\sum b_i\ne0$.
- $C^1$ and $C^2$ convergence holds on the annulus and near $\infty$. Near $\infty$ the limit $-\frac N2\log(1+|\zeta|^2)$ is uniformly concave near $0$, so there is exactly one critical point.
- The skeleton argument via the invariant real circle is correct.
- VALID.

## 3. Independent numerics (`code_audit/`)
Code:
- `crit.py` contains two independent critical-point finders:
  - Riemannian Newton on $S^2$ from Fibonacci grids plus starts near zeros, with Riemannian Hessians;
  - an algebraic finder: the roots of the degree-$(N-1)^2+1$ numerator of $R^*(R(z))=z$, kept if they are fixed points of $f$ to chordal accuracy $10^{-9}$ after Newton polishing.
- `skel.py` is the skeleton classifier:
  - separatrices are integrated with DOP853 at rtol $10^{-11}$ on $S^2\subset\mathbb R^3$, with trapping discs;
  - the rotation system comes from crossing angles, the faces are the orbits of $\sigma\alpha$, and a canonical code is attached;
  - each result is checked: $N$ faces, and face degrees equal to the degrees of the zeros in $G$.
- Drivers: `test_lemmas.py`, `diag_mismatch.py`, `adversarial_M.py`, `test_families.py`, `test_chain.py`, `sample_types.py`.

### 3.1 Lemmas 3.1–3.3, Theorem 4 on random configurations
| N | trials | classification mismatches | finder disagreements |
|---|---|---|---|
| 3 | 100 | 0 | 0 |
| 4 | 100 | 0 | 0 |
| 5 | 80 | 0 | 1 |
| 6 | 60 | 0 | 2 |
| 8 | 30 | 0 | 13 |

- At every critical point, the type from the Riemannian Hessian agrees with the type from $|R'|\lessgtr1$.
- $\det\mathrm{Hess}_S=(N/4)^2(1-|R'|^2)$ holds to relative error $<10^{-6}$.
- Poincaré–Hopf holds, $M\le2N-4$, and $\#\mathrm{crit}\le5N-10$.
- All 16 finder disagreements are numerical: the polynomial root finder loses roots at degree 50. In all 16 cases the union of the two finders satisfies Poincaré–Hopf.

### 3.2 Adversarial search for $M>2N-4$
For $N=4,\dots,20$, I started from log-energy minimisers (3 restarts) with 4 perturbations each. **No violation.** Best $M$ found:

| N | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| best M | 4 | 5 | 8 | 7 | 10 | 11 | 12 | 11 | 20 | 15 | 16 | 16 | 20 | 19 | 22 | 20 | 26 |

$M=2N-4$ is reached only at $N=4,6,12$ (the Platonic configurations, with $5N-10$ critical points). This is consistent with
Remark (3). Whether $2N-4$ is attained for other $N\ge5$ is open.

### 3.3 Explicit families (all OK)
| family | parameters | result |
|---|---|---|
| $N=1$, $N=2$ | — | as in Thm 5 |
| $\{t,-t,\infty\}$ | $t=0.3,0.6,0.8$ | theta |
| $\{t,-t,\infty\}$ | $t=0.83,1.0,1.5$ | figure-eight (threshold $\sqrt{2/3}=0.8165$) |
| dipoles | $N=3,4,5,7$; $r=0.5,1,2$ | $D_N$ |
| petals | $(N,r)=(3,0.9),(4,1.0),(5,1.2),(6,1.3)$ | face degrees $1,\dots,1,m$ |
| pyramids below threshold | $(4,0.707)$, $(5,0.8)$, $(6,0.9)$ | wheels $W_3=K_4$, $W_4$, $W_5$ (vertex and face degrees $3,\dots,3,m$) |
| nested chains | $N=3..6$; $\varepsilon=0.1,0.03$ | face degrees $1,1,2,\dots,2$ |
| Platonic, randomly rotated | — | tetra → $K_4$ (4, 6); octa → cube (8, 12); icosa → dodecahedron (20, 30); cube → octahedron (6, 12); dodeca → icosahedron (12, 30), as $(M,S)$ |

- The pyramid rows support the [numerical] wheel claim.
- Edge-midpoint Hessians: tetra $(-2.73205, 0.73205)$, octa $(-4,1)$, icosa $(-7.91935, 1.91935)$.
- The classifier flagged near-ties of crossing angles only next to the $t^2=2/3$ pitchfork, which is expected.
- One bug in my classifier (the trapping radius around zeros) was fixed before these runs.

### 3.4 Random type sampling ($N=3,4$)
This is a sanity check of the constructor's §6 table and of Conjecture C. 70% of configurations are uniform and 30% clustered (a
random subset shrunk towards one point). Only configurations with $M\ge2$ are classified, because $M=1$ forces a bouquet whose dual is a
tree.
- $N=3$, 3000 samples (seed 21): $M$ histogram $\{1:2920,\ 2:80\}$. 75 of the 80 configurations with $M=2$ were classified, and **all are theta**. The other 5 were flagged by my classifier for a near-tie of crossing angles at one maximum. (At an anisotropic node, separatrices arrive tangent to the slow eigendirection, so their crossing points on a small trapping circle can nearly coincide.) Re-check (`replay_fail.py`):
  - 4 of the 5 give a consistent theta (faces $2,2,2$) at some setting.
  - The fifth has maximum degrees $3,3$ and a rotation system with a single face. That is only possible for the theta graph with two tied darts swapped: every rotation system of a dumbbell is planar.

  So **all 80 configurations with $M=2$ are theta**. No non-simple $G$.
- $N=4$, 2000 samples (seed 22): $M$ histogram $\{1:1877,\ 2:121,\ 3:2\}$. 103 of the 123 configurations with $M\ge2$ were classified. Types seen:
  - $D_4$ (degrees $4,4$; faces $2,2,2,2$): 79;
  - theta-with-loop (degrees $3,5$; faces $1,2,2,3$): 22;
  - dual of the diamond (degrees $3,3,4$; faces $2,2,3,3$): 2.

  The other 20 were flagged, all for crossing-angle near-ties. On re-check every one gives a consistent predicted type at some setting (13 $D_4$, 7 theta-with-loop). Totals over all 123: $D_4$ 92, theta-with-loop 29, dual of the diamond 2. **No non-simple $G$, and no type outside the six of Conjecture C.** Together with the families of §3.3 (nested chain, petals, $K_4$), all six predicted $N=4$ maps were seen, consistent with the constructor's §6.

## 4. Literature check
| # | query / source | result |
|---|---|---|
| L1 | NSV07 (GAFA 17), Question 12.6; all works citing it (OpenAlex W2080797741: 71 works, titles and abstracts screened) | Nobody addresses the topology of the skeleton or gives a deterministic bound on $M$. |
| L2 | Holden–Peres–Zhai, Ann. Probab. 2021 (arXiv:1704.08238), and the PNAS 2018 version | Prop. 1: basins of any $n$ distinct points have equal area, which is Thm 1(c). Thm 4: $n/(C\log n)\le\mathbb E M\le Cn/\log n$, stated as an answer to NSV07 Q12.6, with $M$ a priori in $\mathbb N\cup\{\infty\}$. No deterministic bound. Open problems (§9) are not on topology. |
| L3 | Chatterjee–Peled–Peres–Romik, Ann. Math. 172 (2010); GAFA 20 (2010) | Poisson points in $\mathbb R^d$, $d\ge3$. Nothing on $S^2$ or on counts. |
| L4 | Khavinson–Neumann, PAMS 134 (2006); Khavinson–Świątek, PAMS 131 (2003); Rhie (astro-ph/0305166); Luce–Sète–Liesen, CMFT 15 (2015) | The method: $\le5n-5$ zeros of $r(z)-\bar z$, at most $2n-2$ of them with $|r'|<1$, and sharpness. Luce–Sète–Liesen correct the Main Lemma. |
| L5 | Bergweiler–Eremenko, "Green's function and anti-holomorphic dynamics on a torus", PAMS 144 (2016); arXiv:2508.17604 (sum of two Green functions); Lundberg–Ramachandran, "A note on the critical points of the localization landscape" (arXiv:1907.08376); Khavinson–Lundberg–Perry (arXiv:2302.04339) | The same anti-holomorphic-dynamics method for other potentials: the torus Green function has $\le5$ critical points; the landscape (torsion) function on special domains has critical-point bounds; logharmonic valence. None treats $V$ or $S^2$. |
| L6 | Douglas–Shiffman–Zelditch, CMP 252 (2004) Cor. 5 and JDG 72 (2006) | $e^{V}=|s|_{h^N}$ for $s\in H^0(\mathbb{CP}^1,\mathcal O(N))$. Expected numbers of saddles and maxima ($4(N-1)^2/(3N-2)$, $N^2/(3N-2)$) for the SU(2) Gaussian ensemble, and the index relation $N_+-N_-=N-2$. No deterministic bound. |
| L7 | Sun, arXiv:1303.5349 (2013) | Spherical Gauss–Lucas location theorem (Thm 1.3). Thm 1.4: almost every section of $\mathcal O(m)$ has only nondegenerate critical points, which is Prop. 2 after the change of variables roots ↔ coefficients (a local diffeomorphism off the diagonals). No count. |
| L8 | Chryssomalakos–Guzmán–Serrano-Ensástiga, "Geometry of spin coherent states" (arXiv:1710.11326) | The Husimi function $H_\Psi(n)=|\langle n|\Psi\rangle|^2$ of a spin-$s$ state ($N=2s$) equals $C\,e^{2V}$, where the $a_i$ are the zeros of $H_\Psi$ (the antipodes of the Majorana stars, or their conjugates, depending on the convention). **Thm 2** expands $\Psi=\sum\rho_me^{i\alpha_m}|n_0,m\rangle$. A non-minimum critical point $n_0$ satisfies $\rho_{s-1}=0$. It is a maximum iff $\sqrt s\rho_s>\sqrt{2s-1}\rho_{s-2}$ and a saddle iff $<$. With $n_0$ at $z=0$ these say $c_1=0$ and $2|c_2|<N|c_0|$, i.e. $|R'(0)|<1$ since $R'(0)=2c_2/(Nc_0)$. So **Lemma 3.2's criterion is known in an equivalent local form.** The global form $\bar z=R(z)$ with one rational map, and any count, are absent. |
| L9 | Point vortices on $S^2$: R. Kidambi, PhD thesis, USC 1999, Ch. 4, Prop. 4.1; Kidambi–Newton, Physica D 140 (2000) | The stream function of $N$ identical vortices is a multiple of $U$, so stagnation points are exactly the critical points of $U$. Prop. 4.1 (general strengths, by elimination): at most $N^2-2N+2=(N-1)^2+1$ stagnation points; for $N=3$, 1, 3 or 5 stagnation points; 12 "primitive" streamline (level-set) topologies for 3 vortices, which is a different object from the gradient skeleton. I read the thesis (OCR); the journal version was not accessed. |
| L10 | Targeted searches for deterministic bounds on maxima or critical points of $|s|_{FS}$, the Husimi function, and stagnation points ("$2N-4$", "$5N-10$", "$3N-6$", "number of local maxima", "Fubini–Study") | Nothing beyond L9. |

Several search-engine summary paragraphs asserted results that no source contains. Examples: "at most $2N-1$ critical points of
$|s|^2$", "universal deterministic bound $N$ on local maxima", "the Husimi function has exactly one maximum", "$5n-5$ stagnation points
for $n$ vortices". Some of these are false: the octahedron has $M=8$ with $N=6$, and the icosahedron has 50 critical points with $N=12$. **None of them is cited.**

**Conclusions per claim.**
- Thm 1(a): known (Poincaré–Hopf; DSZ04 index relation; Kidambi's centre/saddle count).
- Thm 1(b), (d), (e): transfer of the project's planar paper using standard tools; new in this setting as far as we can tell.
- Thm 1(c): **known** (HPZ Prop. 1).
- Thm 1(f): new as far as we can tell (elementary).
- Prop. 2: **known** in an equivalent form (Sun 2013, Thm 1.4; implicit in DSZ04). The constructor's proof is a correct self-contained re-proof.
- Prop. 3: standard (Peixoto).
- Lemmas 3.1–3.2: **partly known**.
  - The pointwise criticality condition and the maximum/saddle criterion are known in an equivalent local form (L8, Thm 2: $\rho_{s-1}=0$, $\sqrt s\rho_s\gtrless\sqrt{2s-1}\rho_{s-2}$).
  - The global reformulation, with critical points as the fixed points of the single anti-holomorphic map $\overline{R}$, $R=p'/(Np-zp')$ of degree $N-1$, is new for this potential as far as we can tell. It is the analogue of the lens-equation set-up (KN) and of the potentials in L5.
- Thm 4: **partly known**.
  - The method is KN's.
  - The quadratic bound $\#\mathrm{crit}\le(N-1)^2+1$ is known (L9; it is also immediate from $\deg Q=(N-1)^2$). It equals $5N-10$ for $N=3,4$ and so gives $M\le2N-4$ there.
  - For $N\ge5$, the bounds $M\le2N-4$, $S\le3N-6$, $\#\mathrm{crit}\le5N-10$ are **new as far as we can tell**, as is their sharpness at $N=6,12$.
- Lemma 3.3: a re-proof of KN's count in the needed form (known technique; it avoids the gap in the original Main Lemma).
- Thm 5: (i)–(ii) are elementary; (i) is also in Kidambi's Prop. 4.1(3). In (iii), the counts for $N=3$ (3 or 5 critical points, $M\in\{1,2\}$) are **known** (L9). The skeleton statements (figure-eight and theta realised, $\mathcal T_3$ within the six maps) are new as far as we can tell.
- §5 families: the skeleton statements are new as far as we can tell. The critical points of the Platonic configurations follow from symmetry; they are fixed equilibria of identical vortices and may appear in the point-vortex literature, which was not searched exhaustively.

**Recommendation.** In the ledger, change A7's "new for this model" to: "partly known: $\le(N-1)^2+1$ critical points by
Kidambi–Newton 2000 (equal to $5N-10$ for $N=3,4$); new for $N\ge5$". Other citations to add:
- HPZ Prop. 1 for A1(c);
- Sun 2013 Thm 1.4 for A3;
- Chryssomalakos–Guzmán–Serrano-Ensástiga Thm 2 for the local criterion in A6 (then A6 becomes "partly known");
- Kidambi–Newton for the $N=3$ counts in A10.
