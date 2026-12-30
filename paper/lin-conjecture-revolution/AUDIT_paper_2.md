Curated by Paata Ivanisvili

# N100: second hostile audit of `paper/lin-conjecture-revolution/main.tex` (Lin's boundary uniqueness conjecture, domains of revolution)

* Audited file: `main.tex` md5 1af47c3f1c448adf4fc3ef41ef5cfbef, 8 pages. My own build (three runs): 8 pages, no warnings, no undefined references.
* Time: 29 December 2026, 16:58 to 17:23 PT. A patch with all replacements: `EX/n100_n121_code_audit2/n100_fixes.diff`. No computation was needed.
* I read the whole paper line by line. I did not read any file with the ending `_paper_1.md`, nor the audits and reconstructions of the target.

## Verdict: ACCEPT WITH FIXES

Fatal 0, major 0, minor 3, cosmetic 4. Theorems 1 and 2 are proved; I found no gap in Lemma 4.1, Proposition 5.2 and Proposition 6.1, also not for domains G that are Lipschitz only near Gamma. The three minor issues concern the text around the theorems: one sentence claims more than Theorem 1 (U must be invariant), the abstract speaks of Lipschitz domains in R^d while Theorem 1 speaks of the profile G (a short lemma is needed, proof below), and the description of the known cases ("nearly flat at small scales near almost every point") is literally true for every Lipschitz domain and has to be made precise.

## Table: place, what was checked, result

| place | what was checked | result |
|---|---|---|
| Abstract | against Theorems 1 and 2 | issues 2 and 3 |
| 1.1, quotation | word for word against the TeX source of arXiv:2104.09012, Section 2.1 | correct |
| 1.1, credits | [Tol] (introduction: Lin, Dini domains [AE], [KN], convex [AEK], plane), [AEK] (introduction: the case h >= 0, Theorem 3: convex), [Cai] (Definition 1.2, Corollary 1.5), [QZ] (abstract), [CJPP], [JT] (both say: open for large constants), [Tol] for the gradient = normal derivative times normal | correct; "nearly flat" needs a definition and a reason (issue 3) |
| 1.2, definition of a Lipschitz part, Theorem 1 | quantifiers, meaning of h = 0 on U, E not measurable | correct; first sentence too strong (issue 1) |
| 1.2, the axis is no restriction | removing the axis does not disconnect (codimension d-1 >= 2) | correct, but the Lipschitz condition for the profile is not discussed (issue 2) |
| 1.2, example | G is a domain (|phi| <= rho < 3 on (1,2)); tangents of slope 1 and -1 near every point are orthogonal, so in every coordinate system the Lipschitz constant is at least 1, in the plane and also in R^d | correct |
| 1.2, d_1 = 1 in Theorem 2(a) | two domains of revolution about the x'-axis | correct |
| 1.3, [BLRR, Remark 4.3.2] | number and content in the arXiv version | correct |
| 2.1 | (2.1), equality for equal angles, distance to the boundary, d sigma = c rho^{d-2} ds d omega, the set of points with nontangential limit 0 is Borel (countable intersections and unions of relatively closed sets) | correct |
| Lemma 2.1 | cone conditions of Omega from those of G, the domain W, h_eps -> 0 a.e. on the part in U, Dahlberg, dominated convergence, regular point | correct |
| 2.3 | existence of P_0 (countable covering), (2.2) on 5r_0, closure of D(4r_0) in G and Gamma, (2.3) | correct |
| 2.4 | eigenvalues k(k+d-3) >= k^2, sum of squares N_k, Laplace operator, |h_kj| <= M, continuity up to Gamma (dominated convergence) | correct |
| Lemma 3.1 | L_k beta, 2ck(d-2)+4ck = 2cdk, bracket negative for small c, boundary of D(4r_0), maximum principle on a set with several components, exponent 12ck r_0^2 | correct |
| Section 4, (4.1) | all boundary points regular (also over the points of Gamma on the circle), H_kj continuous on the closure | correct |
| Lemma 4.1 | see P1 below; [Mat, Theorem 2.12] seen in the book | correct |
| Lemma 5.1 | ball inside Omega and V, gradient estimate, Harnack for Theta, a point with |Y| >= 1 | correct |
| Proposition 5.2 | constants independent of k, j, n; diagonal subsequence; uniform sum; harmonic extension to |xi| < e^{c_0/2}; connected sphere for d = 3 (circle) | correct |
| Gamma_E | Fubini, positive length near P_0 | correct |
| Proposition 6.1 | see P4 below; [Pom, Theorem 6.8] is the theorem of F. and M. Riesz (confirmed by three papers that quote it) | correct; one half sentence is missing (issue 4) |
| End of the proof | (6.1), formula for w, constant C'(k) allowed, v constant and 0, unique continuation in the connected set Omega | correct |
| Section 7.1 | equation of the coefficients, barrier, product harmonics, equation for v, connected orbits | correct; barrier only claimed (issue 5) |
| Section 7.2 | lambda^2, barrier with lower bound of lambda, |f| subharmonic, Lemma 4.1 in R^{m+2} with m+2 >= 3, equation for v | correct (issue 6) |
| References | Crossref records of the ten published articles, arXiv sources of [BLRR], [Cai], [CJPP], [JT], [LMNN], [QZ], [Tol] | correct |

## Issues

All replacements were put into a copy of the paper and compiled (patch: `n100_fixes.diff`): 9 pages, no warnings except one page that is 1.1 pt too high, all old numbers of theorems, lemmas, sections and formulas unchanged (new: Section 2.5, Lemma 2.2, formula (2.6)).

**Issue 1 (minor). Section 1.2, first sentence: "We prove the conjecture for domains of revolution."** This is more than Theorem 1. In the conjecture U is an arbitrary relatively open subset of the boundary; in Theorem 1 U is a union of orbits (the abstract and the end of Section 1.3 say so). For an open set U that is not invariant nothing is proved: then h vanishes only on a part of each orbit, and the components h_kj need not vanish on Gamma. Replace the sentence by
```latex
We prove the conjecture for domains of revolution $\Omega$ and for sets $U$ that are also invariant under the rotations.
```

**Issue 2 (minor). Abstract, and Section 1.2 ("Theorem 1 can be applied to it"): from Lipschitz domains in R^d to the profile G.** The abstract is about a Lipschitz domain in R^d that is invariant under rotations. Theorem 1 assumes that the profile curve Gamma is locally a Lipschitz graph in the half-plane. That the first implies the second is true but is not said or proved; it is not completely obvious, because the direction of the graph in R^d may have a component along the orbit. (a) Add at the end of Section 2 (directly before Section 3):
```latex
\subsection{Lipschitz domains of revolution}\label{ss:rev}
The following lemma is used only in the remark on Lipschitz domains of $\R^d$ after Theorem~\ref{t:main}.

\begin{lemma}\label{l:profile}
Let $\widetilde\Omega\subset\R^d$ be a domain that is invariant under the rotations about the axis, let $G=\{(|x'|,z):(x',z)\in\widetilde\Omega,\ x'\ne0\}$, and let $x_1=[P_1,\omega_1]\in\partial\widetilde\Omega$ with $P_1=(\rho_1,z_1)\in H$. If $\widetilde\Omega$ is near $x_1$, in suitable orthonormal coordinates of $\R^d$, the set above the graph of a Lipschitz function, then $G$ is near $P_1$, in suitable orthonormal coordinates of the plane, the set above the graph of a Lipschitz function.
\end{lemma}
\begin{proof}
By assumption there is an open convex cone $\cC\subset\R^d$ with the vertex $0$ such that every $v\in\cC$ has a neighbourhood $\mathcal V\subset\cC$ and numbers $c,\tau_0>0$ with the following property: if $v_1\in\mathcal V$, $0<\tau<\tau_0$, and $y$ is close to $x_1$, then
\begin{equation}\label{e:cone}
B(y+\tau v_1,c\tau)\subset\widetilde\Omega\ \text{ if }y\in\overline{\widetilde\Omega},\qquad B(y-\tau v_1,c\tau)\cap\widetilde\Omega=\emptyset\ \text{ if }y\notin\widetilde\Omega .
\end{equation}
Let $T=\{(\xi,0):\xi\perp\omega_1\}$ be the tangent space of the orbit of $x_1$, and for $v=(v',v_d)$ let $\pi(v)=(\ip{v'}{\omega_1},v_d)\in\R^2$; the kernel of $\pi$ is $T$. For $v=(\xi,0)\in T$ the point $x_1+\tau v$ belongs to the orbit of $(\sqrt{\rho_1^2+\tau^2|\xi|^2},z_1)$, and the distance of this point from $P_1$ is at most $\tau^2|\xi|^2/(2\rho_1)$. So by \eqref{e:dist} the distance of $x_1+\tau v$ from $\partial\widetilde\Omega$ is $O(\tau^2)$, and $v\notin\cC$ by \eqref{e:cone}. Hence $\cC\cap T=\emptyset$, and $\pi(\cC)$ is an open convex cone in the plane that does not contain $0$.

Let $v\in\cC$. If we move the point $[Q,\omega_1]$ by $\tau v$, then the corresponding point of $H$ moves by $\tau\pi(v)+O(\tau^2)$. So for $Q$ close to $P_1$ and small $\tau>0$ \eqref{e:cone} and \eqref{e:dist} give $Q+\tau\pi(v)\in G$ if $Q\in\overline G$, and $Q-\tau\pi(v)\notin G$ if $Q\notin G$. This holds uniformly for all vectors in a neighbourhood of $v$. So near $P_1$ the set $G$ satisfies the interior and the exterior cone condition with fixed cones about the directions $\pi(v)$ and $-\pi(v)$, and it is there the set above the graph of a Lipschitz function in the direction $\pi(v)$.
\end{proof}
The same proof, with the tangent space of the orbits of the larger group in place of $T$, gives the corresponding statement for Theorem~\ref{t:var}(a).
```
(b) In Section 1.2 replace `This is no restriction: if $\widetilde\Omega$ is a domain that is invariant under the rotations about the axis, then $\widetilde\Omega\setminus\{x'=0\}$ is connected, because $d\ge3$, and Theorem~\ref{t:main} can be applied to it.` by
```latex
This is no restriction: if $\widetilde\Omega$ is a domain that is invariant under the rotations about the axis, then $\widetilde\Omega\setminus\{x'=0\}$ is connected, because $d\ge3$, and it has the form $\{(|x'|,z)\in G\}$. If, moreover, $\widetilde\Omega$ is a Lipschitz domain in $\R^d$ and $\widetilde U\subset\partial\widetilde\Omega$ is relatively open and invariant under the rotations, then $\Gamma=\{(|x'|,z):(x',z)\in\widetilde U,\ x'\ne0\}$ is a Lipschitz part of $\partial G$ by Lemma~\ref{l:profile}, and $\sigma(\widetilde U\cap\{x'=0\})=0$. So Theorem~\ref{t:main} contains the conjecture for all Lipschitz domains of revolution and all invariant sets $\widetilde U$.
```
With this text also the condition "does not meet the line" in the abstract can be dropped (it does no harm).

**Issue 3 (minor). Abstract, Section 1.1, Section 1.2, end of Section 1.3: "nearly flat at small scales near almost every point".** By Rademacher's theorem the boundary of *every* Lipschitz domain is close to a plane at small scales near almost every point. So the sentence of the abstract, read literally, does not separate the known cases from the general case. What is meant (and is true) is the statement after the colon in Section 1.1: near almost every point the boundary is the graph of a function with a small Lipschitz constant. For convex and quasiconvex domains this needs a reason, which is missing (it is short, see P6 below). It is also what one needs for the claim that the example of Section 1.2 lies in none of the known classes.
(a) In the abstract replace the sentence `For $d\ge3$ the known cases ... of $U$.` by
```latex
For $d\ge3$ the known cases for functions that change sign concern domains whose boundary is, near almost every point of $U$ and in suitable coordinates, the graph of a function with a small Lipschitz constant.
```
(b) In Section 1.1 add `\label{ss:conj}` to the heading, and replace `In all these cases $\partial\Omega$ is nearly flat at small scales near $\sigma$-almost every point of $U$: in suitable coordinates it is there the graph of a function with a small Lipschitz constant.` by
```latex
In all these cases $\partial\Omega$ is nearly flat near $\sigma$-almost every point of $U$ in the following sense: in suitable coordinates it is there the graph of a function with a small Lipschitz constant. (By Rademacher's theorem every Lipschitz domain has a tangent plane at $\sigma$-almost every boundary point, but this is much less.) For convex and for quasiconvex domains this follows from the definition \cite[Definition~1.2]{Cai}: there are $r_0>0$ and a continuous function $\omega$ with $\omega(r)\to0$ for $r\to0$ such that every $x\in\partial\Omega$ has a unit vector $n(x)$ with
\[
\ip{y-x}{n(x)}\le|y-x|\,\omega(|y-x|)\qquad\text{for all }y\in\Omega\text{ with }|y-x|<r_0 ;
\]
for convex domains $\omega=0$. If $x_j\to x$ and $n(x_j)\to n$, then this inequality holds also for $x$ and $n$. So, if $\partial\Omega$ has a tangent plane at $x$, then $n$ is the outer normal at $x$; hence the outer normals at the points near $x$, where they exist, are close to the outer normal at $x$.
```
(The number 1.2 is the one of the arXiv version of [Cai]; please compare with the journal.)
(c) In Section 1.2 replace `The boundary need not be flat anywhere. For example,` by
```latex
The boundary need not be nearly flat anywhere. For example,
```
(d) At the end of Section 1.3 replace `in domains whose boundary is nowhere flat.` by
```latex
in domains whose boundary is nowhere nearly flat in the sense of Section~\ref{ss:conj}.
```

**Issue 4 (cosmetic). Proof of Proposition 6.1, continuity of F.** The point Q belongs to the closure of the cone C_P, but the uniform convergence was stated for the open cone. Replace `So $|Q-P|\to0$ as $Q\to P'$, and $F(Q)\to0$ by the uniform convergence.` by
```latex
So $|Q-P|\to0$ as $Q\to P'$, and $F(Q)\to0$ by the uniform convergence, which holds also for the points of the closure of $\cC_P$ in $D$, because $F$ is continuous in $D$.
```

**Issue 5 (cosmetic). Section 7.1: the barrier is only claimed.** Replace `The coefficient of $f$ in the last term is at least $cq^2$ near $P_0$. So Lemma~\ref{l:decay} holds with $q$ in place of $k$, with the same barrier.` by
```latex
The coefficient of $f$ in the last term is at least $c_1q^2$ in $B(P_0,4r_0)$ with $c_1>0$. For the barrier $\beta=\exp(cq(|P-P_0|^2-16r_0^2))$ and $q\ge1$ the other terms are at most $\beta q^2\,(2c\,(d_1+d_2)+64c^2r_0^2)$, because $|r-r_1|\le r$ and $|\rho-\rho_1|\le\rho$ there, where $P_0=(r_1,\rho_1)$. So for small $c$ Lemma~\ref{l:decay} holds with $q$ in place of $k$.
```

**Issue 6 (cosmetic). Section 7, case (b).** The functions cos and sin for n and -n are the same up to the sign, and [P,y] with y in the torus is not a point of R^{m+2}. Replace `and $[P,y]=(P,y)$.` by
```latex
and $[P,y]=(P,y)$, that is, we regard $h$, $E$ and $\Omega$ modulo $\Lambda$.
```
and `where $n\ne0$ belongs to the dual lattice.` by
```latex
where $n\ne0$ belongs to the dual lattice (one vector from each pair $\pm n$).
```
Moreover, a "Lipschitz part" was defined only for G in the half-plane H. In Theorem 2(b) replace `$\Gamma$ is a Lipschitz part of its boundary, and` by
```latex
$\Gamma\subset\partial G$ is a Lipschitz part of its boundary (defined in the same way), and
```

**Issue 7 (cosmetic). Section 1.1, the plane: no reference.** Replace `In the plane the conjecture is true, by complex analysis.` by
```latex
In the plane the conjecture is true, by complex analysis; see \cite[Section~1]{Tol}.
```
(Optional: S. Vita, *Boundary unique continuation in planar domains by conformal mapping*, DOI 10.1112/blms.70356, arXiv:2405.04388, gives a proof for planar chord arc domains.)

## Own derivations of the decisive steps

**P1. Lemma 4.1.** Let x in U and V, kappa > 1, y in Omega, r = dist(y,dOmega), |y-x| < kappa r, R = 2(kappa+1)r, B = B(x,R) with closure in V. Theta, extended by 0, is continuous in V (boundary points in V are points of U, and they are regular) and subharmonic (at a point where Theta = 0 the mean value inequality is trivial, elsewhere Theta is harmonic). With mu = Delta Theta >= 0, supported in the closed set U in V, Theta = g - int_B G_B(.,xi) dmu(xi) in B, g >= 0 harmonic. Take x* = x-(r/2)e, e the graph direction; then |x*-x| < r and dist(x*,xi) >= cr for all xi in the closure of Omega. As Theta(x*) = 0, g(x*) = int G_B(x*,xi) dmu <= C r^{2-d} mu(B); here d >= 3 is used. Both y and x* are in B(x,R/2), so by Harnack Theta(y) <= g(y) <= C g(x*). Hence
Theta(y)/r <= C r^{1-d} mu(B) <= C_kappa mu(B)/sigma(U cap B), because sigma(U cap B) <= C R^{d-1}.
If y -> x in the cone with the aperture kappa, then R -> 0, and by the differentiation theorem the right side has a finite limit for sigma-almost every x; the exceptional set does not depend on kappa. So the radius that depends on y does no harm. The Lipschitz graph is used only inside V: for x*, for the upper bound of sigma(U cap B), and for the regularity. *The exceptional set is really needed:* over a re-entrant corner of G with the opening angle beta > pi, Theta is of the order r^{pi/beta}, and Theta/r is not bounded; so Z contains such corners.

**P2. Decay up to the boundary.** For beta = exp(ck(|P-P_0|^2-16r_0^2)): L_k beta/beta = 4ck+4c^2k^2|P-P_0|^2+2ck(d-2)(rho-rho_0)/rho-mu_k/rho^2 <= k^2(2dc+64c^2r_0^2-4/(9rho_0^2)). The function +-h_k-M beta satisfies L_k >= 0, is continuous on the closure of D(4r_0) and <= 0 on its boundary (0 on Gamma, |h_k| <= M = M beta on the circle). The weak maximum principle for operators with a nonpositive zero order term holds on every bounded open set, component by component. Then |H_k| <= N_k^{1/2} M e^{-c_0k} on the boundary of Omega cap V, and 0 on U, so |H_k| <= N_k^{1/2} M e^{-c_0k} Theta. Both functions vanish at U, so the quotient by the distance is controlled by P1, *with a constant that does not depend on k*. This is the point that makes the proof work: the interior gradient estimate alone would give e^{-c_0k}/dist, which is not bounded.

**P3. Proposition 5.2.** For P not in Z and Q_n -> P in a cone, |a_kj(Q_n)| <= C_P N_k^{1/2} e^{-c_0k} for all k, j, n. So the functions a(Q_n,.) have uniformly convergent expansions with a common majorant N_k^2 e^{-c_0k}; along a subsequence they converge uniformly to alpha, whose coefficients satisfy the same bound; so alpha is the restriction of a harmonic function in a ball of radius e^{c_0/2} > 1 of R^{d-1}. At the points of E_P the pointwise limit is 0, because [Q_n,omega] -> [P,omega] with |[Q_n,omega]-[P,omega]| = |Q_n-P| < kappa delta(Q_n) = kappa dist([Q_n,omega],dOmega). E_P has positive measure, S^{d-2} is connected for d >= 3 (for d = 3 it is the circle), so alpha = 0. The limit is the same for every subsequence, so a_kj -> 0 in every cone.

**P4. Proposition 6.1, second proof of the last step.** After the similarity principle F = w e^{-S} is holomorphic in D, S is bounded, |F| -> 0 in the cones C_P uniformly for P in the compact set X (Egorov; the functions sup{|F(Q)|: Q in C_P, |Q-P| < 1/n} are lower semicontinuous in P). D_X is the region between the graphs of phi_X and of a constant over an interval; so it is a Lipschitz domain, and F is bounded and continuous on its closure, with F = 0 on X. By Dahlberg's theorem (in the plane: Lavrentiev) X has positive harmonic measure in D_X. The subharmonic function log|F| is bounded above and -inf on X; so F = 0. This avoids the conformal map and agrees with the text. D_X lies in D for small tau, because it is above the graph of phi and near P_2, and only the graph near P_1 is used; the rest of the boundary of D plays no role.

**P5. Lipschitz domains of R^d (issue 2).** The proof is in the replacement text. The decisive point: a direction v that is tangent to the orbit cannot belong to the cone of directions of the graph, because along the tangent of an orbit one stays at the distance O(tau^2) from the boundary, while along a cone direction the distance is at least c tau. So the cone projects to a cone of the half-plane that does not contain 0. The converse (Lipschitz profile gives a Lipschitz domain) is in the proof of Lemma 2.1.

**P6. "Nearly flat" for quasiconvex domains (issue 3).** Definition 1.2 of [Cai]: in suitable coordinates at x the boundary is y_d = phi(y') with phi(0) = 0 and phi(y') >= -|y'| omega(|y'|) for |y'| < r_0, with omega and r_0 independent of x. With n(x) = -e_d this is <y-x,n(x)> <= |y-x| omega(|y-x|) for y in Omega. The inequality is stable under limits x_j -> x, n(x_j) -> n. If the boundary has a tangent plane at x with the outer normal nu, then x+rho v is in Omega for every v with <v,nu> < 0 and small rho; so <v,n> <= 0 for all these v, that is n = nu. By compactness n(y) -> nu as y -> x. The same argument at y itself shows that n(y) is the outer normal at almost every y. So in the original Lipschitz coordinates the gradient of the graph function is, near x, almost everywhere close to a constant, and after a rotation the Lipschitz constant is small. Hence the claim of the paper is true for this class, and for convex domains (omega = 0). It would be false for a definition in which the direction n may depend also on the scale r: a Lipschitz function may have the slopes 1 and -1 on sets of positive measure in every interval and still be close to affine functions at all small scales (sketch: phi' = lim M_n, M_0 = 0, M_{n+1} = M_n+eps_n(1-M_n^2)cos(2^{k_n}s), eps_n -> 0, sum eps_n^2 = infinity, k_n growing very fast; M_n behaves like a bounded martingale and tends to 1 or -1 almost everywhere). So the definition should be quoted, as in the replacement text.

**P7. Theorem 2.** (a) With f = r^k rho^l v: f_rr+(d_1-1)f_r/r = r^k rho^l [v_rr+(2k+d_1-1)v_r/r+k(k+d_1-2)v/r^2], and the same for rho; so the terms of order zero cancel. The barrier: the coefficient mu'_k/r^2+mu''_l/rho^2 is at least (k^2+l^2)/R^2 >= q^2/(2R^2), if r, rho <= R near P_0. Product harmonics |xi|^k Y'(xi/|xi|) |eta|^l Y''(eta/|eta|) are harmonic in each variable; the majorant is C(1+q)^N e^{-c_0q/2} for |xi|, |eta| <= e^{c_0/2}. (b) With f = e^{lambda x_1} v: Delta f-lambda^2 f = e^{lambda x_1}(Delta v+2 lambda v_{x_1}), |dbar w| = lambda |v_{x_1}| <= lambda |w|. Theta(P,y) = theta(P) is harmonic in D(2r_0) x R^m, mu is invariant under translations in y, and P1 applies in R^{m+2}, m+2 >= 3. The number of n with |n| <= T grows like a power of T, so all sums converge.

## Attempts to break the theorems with bad domains G
1. *Boundary far from Gamma arbitrary (cusps, slits, infinitely many pieces, points on the axis, G unbounded).* For Q in D(2r_0) the nearest boundary point of G is at a distance less than 2r_0, so it lies in B(P_0,4r_0), hence on Gamma; the axis is farther away. All estimates are inside B(P_0,5r_0). From the rest of G only the connectedness is used, in the last step. No contradiction.
2. *D(r) not connected.* Possible for a zigzag graph. The maximum principle and the harmonic measure are used for open sets, component by component; the sawtooth domain lies in one component, and the unique continuation is done in Omega. Harmless.
3. *Both sides of Gamma in G (slit).* Excluded by the definition of a Lipschitz part.
4. *Corners.* They are in Z or not; in any case they form a set of length 0 (see P1).
5. *E not measurable, or E small in each orbit.* E is replaced by the Borel set of all points with limit 0; sigma(E) > 0 gives a set of P of positive length with |E_P| > 0.
6. *h large elsewhere.* The bound |h| <= M is used only over B(P_0,5r_0). So Theorem 1 remains true if h is only bounded near every point of U (optional remark for the authors).

## Is any claim stronger than what is proved?
Issues 1 to 3. The title, Theorems 1 and 2 and the last sentence of Section 1.3 ("it gives nothing for general Lipschitz domains") are exact. What stays open: general Lipschitz domains with a large constant, and also domains of revolution with a set U that is not a union of orbits.

## Not checked
The originals of [Lin], [AE], [KN], [BW], [Dah] were not opened; their content is confirmed by the introductions of [Tol], [AEK], [Cai], [QZ], [JT]. The journal version of [Cai] was not compared with the arXiv version. A short search for earlier results on the conjecture in domains with symmetry gave nothing; [JT] and [CJPP] (December 2026) still call the case of a large constant open.
