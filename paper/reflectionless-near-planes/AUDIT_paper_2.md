Curated by Paata Ivanisvili

**Verdict: ACCEPT WITH FIXES.** Fatal 0, major 1 (text of the introduction only), minor 3, cosmetic 2. All theorems and all proofs are correct as printed. The major issue: Section 1 leaves out theorems of companion papers. They contradict "we know no earlier result ...", and they make Corollary 1.3 empty for nice measures if s <= 3, or s >= d-3, or d <= 11 (issue 1).
main.tex read: md5 `27d3f4fc45f67134788596640769d00f` (commit 10264144f, 23 pages). Read from the end to the beginning. Start 30 December 2026, 10:40 PT; end 11:05 PT.
Not opened: the report of the first auditor. From the target folder I read only the novelty section of the hostile audit and the list of open parts, after my own derivations.

## 1. Table of statements
| Statement | Verdict | Remark |
|---|---|---|
| Theorem 1.1 (planes) | VALID | conclusion of (b) known for many pairs (issue 1) |
| Theorem 1.2 (light places) | VALID | the same |
| Corollary 1.3 (doubling) | VALID | no nice measure satisfies (1.5) for many pairs (issue 1) |
| Theorem 1.4 (energy at small distances) | VALID | |
| Theorem 1.5 (measures on planes) | VALID | half-space example without reference (issue 4) |
| Theorem 2.1 (= Theorem N), Lemmas 2.2 to 2.6, (2.10) | VALID | |
| Section 3: Lemma 3.2, Remark 3.3, (NM) | VALID | |
| Section 4: Lemma 4.1, (4.4) to (4.10), Proposition 4.2, Corollary 4.3 | VALID | |
| Lemma 5.1 | VALID | |
| Lemmas 6.1, 6.2, 6.3 | VALID | |
| Proposition 7.1 | VALID | order (7.1) without a circle |
| Lemmas 8.1, 8.2, Proposition 8.3 | VALID | |
| Corollary 9.1 | VALID | |
| Remarks 10.1 to 10.3 | VALID | one sentence missing in 10.1 (issue 5) |
| Section 1.4, first paragraph | FALSE as printed | issue 1 |

*Points named in the task.*
- *Compactness (topology, uniform constants).* All limits are taken in the compact space of states (weak convergence on R^d with a sphere at infinity). Uniform: Lemma 3.2(a) depends on s, d only, because the iteration goes to infinity and uses only (t1). The conditions fl_n >= delta are closed, the counts are upper semicontinuous in (S,z). Checked in Lemmas 2.2, 3.2, 5.1, 6.2, 6.3, 8.2 and Proposition 8.3; no loss of mass or energy is overlooked.
- *From near a plane to on a plane.* Lemma 6.3: the limit is a state on an n-plane or lambda = 0; Lemma 5.1 is applied to S^(z_b,1), normalized; the constant C(s,d) enters. Lemma 6.2(ii): masses off the plane carry no height. OK.
- *Known theorems on flat measures.* The paper quotes none (no Marstrand, no Preiss). Flatness comes from Proposition 4.2 and from equality in the entropy bound. The quotations that I compared with the source ([12, Lemma 2.3, Theorem 1.8], [15, Lemma 2.1, Section 1.2, (1.7), Theorem 1.4], [4], [5], [6], [9]) are correct with their hypotheses, except issues 2 and 3. [1], [3], [8], [10] are used only for standard facts; I did not open them.
- *Examples:* see 3.10, 3.4, 3.2. No statement is refuted.

## 2. Issues (complete texts; line numbers of main.tex)

**1. Major (text only). Section 1.1, line 88; Section 1.2, line 136; Section 1.4, lines 158 to 162.** Not mentioned:
- [13, Theorem 5] (= [CI], final paper): if 1 < s < d-1, s not an integer, and s <= 3, or s >= d-3, or d <= 11, then every nice reflectionless nu != 0 has nu(B(x,r)) = o(r^t), r -> 0, for nu-almost every x and all t < k. So for these pairs D_nu(z,t) <= C_z t^((k-s)/2) holds at almost every point of every such nu, without the hypotheses of Theorem 1.1(b) and Theorem 1.2, and **(1.5) holds for no nice nu != 0: Corollary 1.3 is empty for nice measures.** [13, Theorem 6]: at small scales nu is close to multiples of H^k on k-planes, in the normalization r^(-k).
- The conjecture of Mateu, Prat and Verdera is proved for d-1 < s < d (Jaye, Nazarov, Reguera, Tolsa) and for non-integer s with min(s,d-s) <= 14 or d <= 58 (companion paper on square functions, Theorems 1.2, 1.8). Then (1.5) is again impossible for nice measures (optional improvement 1). So for nice measures Corollary 1.3 has content only if d >= 59 and min(s,d-s) > 14. The sheets N041, N045 say which pairs are open; the paper does not.
- "Growth ... at all large radii" I, II (final papers): light clusters lie in thin neighbourhoods of k-planes (I, Proposition 5.3; II, Theorem 6.1); their energy does not sit at small distances (II, Theorem 4.1, a forerunner of Theorem 1.4); they are not close to an m-plane (II, Theorem 10.12, a forerunner of Theorem 1.1(a)); most scales of a measure on an m-plane are uniform, by another entropy argument (II, Lemmas 10.8, 10.10). [12, Theorem 1.9] has the last bound of Corollary 1.3 for measures with comparable balls.

*Line 88, replace the sentence "Mateu, Prat and Verdera ... of mu." by*
```latex
Mateu, Prat and Verdera \cite{MPV05} conjectured more, namely that the boundedness is equivalent to a bound for the Wolff energy of $\mu$. Both conjectures are known for $0<s<1$ \cite{MPV05}, for $d-1<s<d$ \cite{JNRT20}, and for non-integer $s\in(1,d-1)$ if $d\le58$ or $\min(s,d-s)\le14$ \cite[Theorems~1.2 and~1.8]{SQ}. For most of the other pairs they are open.
```
*Line 136, add at the end*
```latex
For many pairs $(s,d)$ no nice reflectionless measure satisfies \eqref{eq:recurrent}, see Section~\ref{ss:new}.
```
*Line 158, replace the whole paragraph by*
```latex
Jaye and Nazarov proved several general facts on reflectionless measures: weak limits \cite{JN18}, nowhere dense supports of nice measures \cite[Theorem~1.4]{JN13}, \cite[Proposition~9.2]{JN19}, and bounds at places at which the field of the outer masses is large \cite{JN18}. In \cite{RA} it is shown that at a very light place most of the mass lies near an affine subspace of dimension at most $k$. In \cite{CB} the question of Jaye and Nazarov is answered for measures whose balls of the same radius have comparable masses; for this class a bound like the last one in Corollary~\ref{cor:doubling} is \cite[Theorem~1.9]{CB}.

Let $1<s<d-1$, and let $\nu\ne0$ be nice and reflectionless. If $s\le3$, or $s\ge d-3$, or $d\le11$, then $\nu(B(x,r))=o(r^t)$ as $r\to0$ for $\nu$-almost every $x$ and every $t<k$ \cite[Theorem~5]{CI}, and at small scales $\nu$ is close to multiples of $\cH^k$ on $k$-planes, in the normalization $r^{-k}$ \cite[Theorem~6]{CI}. So for these pairs the decay in Theorems~\ref{thm:planes}(b) and~\ref{thm:light} holds at almost every point of $\nu$, without a hypothesis on planes or light places, and \eqref{eq:recurrent} is never satisfied. For nice measures these three statements are therefore of interest only for the other pairs, where $d\ge12$ and $3<s<d-3$. Theorem~\ref{thm:planes}(a) and Proposition~\ref{prop:below} are new for all pairs for which the existence of nice reflectionless measures $\nu\ne0$ is open.

For clusters of masses that are light in comparison with the field of the distant masses, forerunners of our results are in \cite{G1,G2}. Such a cluster lies in a thin neighbourhood of a $k$-plane \cite[Proposition~5.3]{G1}, \cite[Theorem~6.1]{G2}, its energy does not sit at small distances \cite[Theorem~4.1]{G2}, and for non-integer $s>3$ it is not close to an $m$-plane, in a sense that involves all larger scales \cite[Theorem~10.12]{G2}. There the cluster has to be flat up to a negative power of a large parameter. Theorems~\ref{thm:planes}(a) and~\ref{thm:energy} need no such hypothesis. For $1<s<d-1$ we know no earlier result on doubling without the assumption of comparable balls.
```
*Line 160, replace the last sentence by*
```latex
New, as far as we can tell, are Theorem~\ref{thm:energy} in this generality, the average of the energy identity over its centres with respect to the measure itself, by which an error term without sign disappears, the entropy argument in Section~\ref{sec:flat} (another entropy argument, with the heat semigroup and for a smaller class of measures on $m$-planes, is in \cite[Lemmas~10.8 and~10.10]{G2}), the treatment of the mass that escapes to infinity as a part of the limit object, and the theorems above, with the restrictions that were just described.
```
*Line 162, replace "They restrict a possible counterexample $\nu$." by*
```latex
They restrict a possible counterexample $\nu$, in particular for the pairs that are not covered by \cite{CI} and \cite{SQ}.
```
*Bibliography, five new entries*
```latex
\bibitem{JNRT20} B.~Jaye, F.~Nazarov, M.~C.~Reguera and X.~Tolsa, \emph{The Riesz transform of codimension smaller than one and the Wolff energy}, Mem. Amer. Math. Soc. \textbf{266} (2020), no.~1293; arXiv:1602.02821.
\bibitem{SQ} Curated by Paata Ivanisvili, \emph{Square functions, Riesz transforms and all odd kernels of dimension greater than one}, companion paper, 2026 (\path{paper/square-function-riesz-all-odd-kernels/main.pdf} in the same repository).
\bibitem{G1} Curated by Paata Ivanisvili, \emph{Growth of reflectionless measures for Riesz transforms at all large radii}, companion paper, 2026 (\path{paper/reflectionless-growth-all-radii/main.pdf} in the same repository).
\bibitem{G2} Curated by Paata Ivanisvili, \emph{Growth of reflectionless measures for Riesz transforms at all large radii, II: the remaining orders}, companion paper, 2026 (\path{paper/reflectionless-growth-remaining-orders/main.pdf} in the same repository).
\bibitem{RP} Curated by Paata Ivanisvili, \emph{Reflectionless measures for Riesz transforms of codimension smaller than one: product measures and concentric spheres}, companion paper, 2026 (\path{paper/reflectionless-products/main.pdf} in the same repository).
```

**2. Minor. Section 1.4, line 158.** Nowhere dense supports are not in [5] (= [JN18]; it announces the result for Part II). They are in [4, Theorem 1.4] and [6, Proposition 9.2]. The text in issue 1 has the correct citations.

**3. Minor. Section 1.1, line 88.** Prat and Tolsa [9] assume in the definition that the s-Riesz transform is bounded on L^2(nu). Replace "also for $0<s<1$ \cite{PT15}" by
```latex
also for $0<s<1$, if in addition the $s$-Riesz transform is bounded on $L^2(\nu)$ \cite{PT15}
```

**4. Minor. Section 1.3, line 155.** The half-space example is stated without proof and without reference. It is correct (own check: 3.10) and is Theorem I of a companion paper. Replace the last sentence by
```latex
It need not have a density that is locally constant: on a half-space of $\R^k$ the density $\dist(x,\partial)^{(1+s-k)/2}$ gives a reflectionless measure \cite[Theorem~I]{RP}.
```

**5. Cosmetic. Remark 10.1, line 1004.** Symmetry gives the field 0 on each plane for the sum that is symmetric about this plane. That it is the same constant on all planes needs one more sentence. Replace "..., is reflectionless by symmetry." by
```latex
..., is reflectionless. Indeed, a plane at distance $t$ acts with a normal force $c\,t^{m-s}$. The sum of these forces, taken symmetrically about one of the planes, is $0$ on this plane, and a change of the centre of the sum changes nothing, because $t^{m-s}\to0$ as $t\to\infty$. The same remark applies to the next example.
```

**6. Cosmetic. Section 7.** The number $K$ in (7.1), (7.2), (7.4) and in the parts (b) to (g) has the name of the kernel. Write $\varkappa$ for this number in lines 800 and 814 to 856 (all places where $K$ occurs there; the kernel does not occur in Section 7).

### Optional improvements
1. New Remark 10.4, which says for which pairs (1.5) is impossible (own argument; one new entry: F. Nazarov, S. Treil, A. Volberg, Cauchy integral and Calderon-Zygmund operators on nonhomogeneous spaces, Internat. Math. Res. Notices 1997, no. 15, 703-726):
```latex
\begin{remark}[Pairs for which \eqref{eq:recurrent} is impossible]\label{rem:pairs}
Let $\nu\ne0$ be nice and reflectionless, and suppose that the conjecture of Mateu, Prat and Verdera is true for $(s,d)$. Then $\int_0^1D_\nu(z,t)^2\frac{dt}t<\infty$ for $\nu$-almost every $z$. Indeed, let $\varphi(x)=(1+|x|)^{-s-1}$ and $\mu=\varphi\nu$; this is a finite nice measure without atoms. For a Lipschitz field $X$ with compact support let $Y=\varphi^2X$. Then
\[
\varphi\varphi'(X-X')=(Y-Y')-\tfrac12(\varphi^2-\varphi'^2)(X+X')-\tfrac12(\varphi-\varphi')^2(X-X') .
\]
By Lemma~\ref{lem:reflN} we have $\frac12\iint_{|x-y|\le1}K(x-y)\cdot(Y-Y')\,d\nu\,d\nu=-\int\Gamma\cdot Y\,d\nu$ with a field $\Gamma$ that does not depend on $X$, and $|\Gamma(x)|\le C_\nu(1+\log(1+|x|))$, because $\nu$ is nice. For $|x-y|\le1$ we have $|\varphi-\varphi'|\le C\varphi|x-y|$, and $\int_{|x-y|\le1}|x-y|^{1-s}d\nu(y)\le C_\nu$. The pairs with $|x-y|>1$ are estimated by the total mass of $\mu$. Hence
\[
\Bigl|\frac12\iint K(x-y)\cdot(X-X')\,d\mu\,d\mu\Bigr|\le C_\nu\int|X|\,d\mu .
\]
So the transform of $\mu$ is, in the weak sense, a bounded function on $\mu$, and by the $T1$ theorem for measures with growth \cite{NTV97} the $s$-Riesz transform is bounded on $L^2(\mu)$. By the conjecture $\int_0^1\bigl(\mu(B(z,t))t^{-s}\bigr)^2\frac{dt}t<\infty$ for $\mu$-almost every $z$.
\end{remark}
```
2. After Theorem 1.4: the exponent cannot exceed k-s. For the planes V+je, j in Z, the left side is comparable to r^(k-s).
3. Corollary 9.1: say "recurrent" (the definition in Section 1.2 has D_nu, the corollary theta_nu; both are equivalent because D_nu <= theta_nu <= 2^s D_nu(.,2 .)).

## 3. Sections, from the end to the beginning: own derivations
### 3.10 Section 10 (Remarks): VALID (10:52 PT)
- *Remark 10.1.* Periodic planes: after integration over V the force of a plane at distance t is c sgn(t)|t|^(m-s), and the sums telescope to 0, so the field is the same on all planes (not only 0 "by symmetry" on each). Heavy and light planes: the balance f(h) = h^(-a)+sum[(2jR+h)^(-a)-(2jR-h)^(-a)]+R^(a+1)sum[((2j+1)R+h/2)^(-a)-((2j+1)R-h/2)^(-a)] = 0, a = s-m, has a root in (0,2R): f -> +infinity at 0, -> -infinity at 2R; by convexity of t^(-a-1) the root is between two constants for R > 1 (numerically h = 0.67 to 1.12 for a = 1/2, R = 1.01 to 1000). The field is 0 on the heavy planes, too, so the constant is the same. D <= Cr^(m-s), A >= cr: OK.
- *Remark 10.2.* Half-space density t^b, b = (1+s-k)/2 = 1-alpha/2, alpha = k+1-s: Gamma(2-alpha/2)/Gamma(1+alpha/2) = Gamma(-alpha/2)/Gamma(alpha/2-1), so the renormalized field is 0 on the half-space (also numerically). Admissible because k+b < s+1. OK.
- *Remark 10.3.* OK (g_i = 1/(s+1) for s+1 indices).

### 3.9 Section 9 (Corollary 9.1): VALID
- E theta(0,rho)^2 = 1; |u|_(L^2(P)) <= C sum 2^(-i); G(tau_y nu,-y)theta_nu(y,1) = 1_(|y|<=R)u(nu) (own computation); E[nu(B_R)u] <= CR^s; pairs with |x-y| > 1: nu(B_R)^2. So E e_nu(R) <= CR^(2s): point 2 of STATUS is correct. (t1) by Borel-Cantelli and monotonicity.
- tau_(-y)tau_y nu = nu/theta_nu(0,1) = nu; P(B_0) = 0; (9.2) with 1_(B_0)(tau_y nu) gives 0 also if int theta_nu(y,1)dnu = infinity. (t2) and (1.5) at almost every point: OK.

### 3.8 Section 8: VALID
- *Lemma 8.1.* c for the rescaled state is (q^s/m_q)(c_1+int_(1<|y|<=q)K(-y)dlambda) -> 0; b = c.e/(ell_1+int_(|y|>1)|y|^(-s-1)dlambda). Near pairs: |x-y| <= (1+2|x|)/3 on P. Kernel bounds: in the shells (j,i) the factors are 1 for |y| >= 4(1+|x|), 2^(i-j) and 2^((i-j)(s+2)) for |y| < 4(1+|x|). |Gamma| <= Cq on supp psi_i. D and U are finite because of the factor (1+|x|/X)^(-s-3). The choice of q (small e_*) comes after t, and ell_0 does not depend on q. OK.
- *Lemma 8.2.* e_j(2) = o(M_j): n >= 2/a_2 steps fit into q <= R_*-4. At most k eigenvalues of L with modulus < c_2, because (s+1)/(1-c') < k+1 for small c'. p is chosen before R_*. OK.
- *Proposition 8.3.* Steps 1 to 5 recomputed: (8.3) needs q+R_*r_i <= 1/2, true for i >= i_2; r_i <= R_*r_(i+1) because R_* >= 8/p; the case dim W = m is excluded by (NM). Proofs of Theorem 1.2 and Corollary 1.3: OK, kappa = (s+1)eps_0/(1+eps_0).

### 3.7 Section 7 (Proposition 7.1, proof of Theorem 1.1): VALID (10:56 PT)
Every step derived again.
- (a) Each Q has one plane W_Q, so at most C vr^(-nN_2) subcubes per N_2 steps; the sum of m(Q) over V_i converges because n+eps_4 < s+1, also for the masses |y| > 2d. P(off before T) <= C'w_2^2. (b) OK, for the two values of t. (c) (1+x)/(1+1/L_1) <= x for x >= L_1; flat steps have the factor vr^n exactly in the limit; (7.4) follows with (s+1-b'-n+eps_4)V <= (n-eps_4)H+3eps_4I+C(K+1). (d) j_1-dependent events, Chernoff in j_1 classes; the telescoping sum is sum_(i<j_0)log c_i - sum_(I-j_0<=i<I)log b_i^t; A depends only on t, L_1, eps_4, vr, n. (e) n_j is measurable for i_j+N; p <= eps_4N/2; e^x <= 1+(e-1)x; maximal inequality for the supermartingale. (f), (g) OK; failure probability <= 1/4+C'e^(-c'K).
- Order (7.1): checked for each constant, no circle. delta_1 of Lemma 6.2 may be decreased for (c).
- Proof of Theorem 1.1: (a) r^(m+(s-m)/2+o(1)) <= m_r(z) <= C_zr^(m+3(s-m)/4), contradiction; (b) exponent k-s-(k-s)/2. OK.

### 3.6 Section 6: VALID
- *Lemma 6.2.* (6.3): the constant vector p_perp int J dnu goes into a_j. The scalar inequality holds with C = 1. a(q) <= (1/2)a(q+5)+C_q with t depending on s, d only; iteration to infinity because a(q) <= h_j^(-2)C_q. (ii) the measures theta_j; F_lambda-c_lambda = c'x_perp|x_perp|^(n-s-1), c' > 0; closed set inside the open one. (iii) strong L^2 convergence: OK. (iv) kernel of order s+1-n in (0,2) for n = m, k; |Lf| <= C(1+|x|)^(-s-2); 2p+n < s+3 gives p <= 1. (v) the factor C vr^(s+3)/(vr^n vr^2). vr is fixed before eps_2. OK. If h_j = 0 the set is empty.
- *Lemma 6.3.* Upper semicontinuity of the count in (S,z); limits with lambda = 0 if the planes escape. OK.

### 3.5 Section 5 (Lemma 5.1): VALID
- Topology: weak convergence on the compactified space, closed conditions fl >= delta_1. The error C vr^i of the chain comes only from cubes that meet the boundary of B_j. (i), (ii): bounds Ct uniform in j, and lambda -> lambda(closed cube) is upper semicontinuous: OK. (iii) usc of Theta at almost every S. (iv) I_0 <= n log(1/vr) in the mean, Birkhoff, Corollary 4.3 for S_0 in Z: OK; equality for all generations. (v) OK. Examples: half-space density t^b (non-flat scales of z: O(log 1/dist), integrable); products H^m x (atoms or droplets): consistent.

### 3.4 Section 4 (Lemma 4.1, Proposition 4.2, Corollary 4.3, proof of Theorem 1.5): VALID (10:59 PT)
- (4.1): the second order term of |X-w|^(1-s) at infinity is ((1-s)/2)|w|^(-s-1)(|X|^2-(s+1)(x.t)^2); its y^2-part agrees with Q because -tr L'/(1+a) = sigma'(S). So the limits of the U_j are of the form (4.1). Lemma 4.1: divergence identity checked, mollification in x only. (4.4), (4.7), (4.8): recomputed, I_g = P-2gT/r+g^2H/r^2, E = T+c_0M.
- (4.10): Hoelder on C r^(-n) sets gives the exponent 2(n+1-s). Step 1: both cases of the weights. Step 2: exponents: u is P_beta with beta = g_j >= zeta/4, tau is Q_beta with beta = 2-g_j >= s+1-n >= 100 delta_0; g_j-1/2+delta_0 < g(chi_5); four steps in the gradient estimate, 4-2g_j >= 200 delta_0. The boundary value at r = 1 is finite because |u(.,1)|_(L^2) <= C int t^(zeta/2)dt/t.
- Step 3: factor r from |chi(z)-chi(x)| <= C|x-z|, l = 1. o(Z_j) because delta(r) -> 0 and Z_j -> infinity. Step 4: F_R scales as (m/lambda(B))^3 times the integral for lambda_j. Step 5: only V_jlambda_j has to converge (Lemma 3.2(b)); dilations about two points give translations; n' = s-1+g_c, g_c is not an integer, so there is no logarithm and Q = 0; trace (n-s-1)sigma' = 0. OK.
- *Theorem 1.5 with Remark 3.3:* Lemma 3.2 is used for S (Theorem 1.4) and for S^(z_j,r_j), r_j -> 0, z_j bounded. e^(z,r)(1/r) = r^(s-1)m_r^(-2)e_lambda(B(z,1)) <= C r^(-s-3) and (3.2) needs no (t1). OK. Tests: H^m x (atoms, also accumulating), half-space density: consistent. |x|^(-a) dx on R^k is not reflectionless for a > 0 (the Riesz potential of |x|^(-a) is a nonzero multiple of |x|^(k+1-s-a)), so it is no test of the theorem.

### 3.3 Section 3: VALID
(S,z,r) -> S^(z,r) is continuous (homeomorphism of the compactified space, density with the limit r^(s+1) at infinity). Lemma 3.2: (a) iteration to infinity needs only (t1), the constant depends on s, d; (b), (c), (d) OK. (NM) from Theorem 1.1(a): OK. "Nice implies tame": OK.

### 3.2 Section 2 (Theorem N): VALID
Lemma 2.2: rank t >= s-1 > m-1; B(w,1) stays in int B because 2l+1 < 4l. Lemma 2.3: all factors 2^(i-j), 4^(j-i), 2^(i+2) recomputed; j <= i+p+2 <= -1. Lemma 2.4: 2^(b+1)N <= 2g; Psi_l(i+1) <= Psi_l(i)+|M_(i+1)|-|M_i|; 16g. Lemma 2.5: exponent -(m-2eps)L+(s-1)L = -(gamma-2eps)L. End: 2^(zeta(L_0+2)) = 2^(1/2), 2 2^(1/2) < 8; 16 4^(a_0)N <= g/4. (2.10): scaling checked. Tests: nu = |x|^(-a)dH^k on a k-plane: the energy concentrates at 0 as a -> k-(s-1)/2, but then int|Gamma|dnu = infinity for a >= k-s/2; small balls of radius delta on a lattice: energy ~ delta^(1-s), N ~ delta^(-s): no contradiction, zeta < 1 is needed.

### 3.1 Section 1
Definitions and (1.1) to (1.5): OK; the definition agrees with [6, Section 2.3]. Theorems 1.1, 1.2, 1.4, 1.5 and Corollary 1.3 are proved as stated. In the paragraph after Theorem 1.4 the remark on (s-1)-planes is correct. Section 1.5 describes the proofs correctly. Section 1.4: issue 1.
| Citation | Source | Result |
|---|---|---|
| [4] JN13, Theorem 1.1, Proposition 1.3, Theorem 1.4 | opened | reduction for s-dimensional measures, d-1 < s < d, nowhere dense support: OK |
| [5] JN18 | opened | weak limits (Section 8), non-degeneracy and porosity: OK; nowhere dense: no (issue 2) |
| [6] JN19, Question 1.2(a), Proposition 3.3, Section 1.3 | opened | OK; the question is quoted in substance, not verbatim |
| [9] PT15 | opened | extra hypothesis (issue 3) |
| [12] CB, Lemma 2.3, Theorem 1.8 | repository | OK |
| [13] CI, [11] BC, [14] NI | repository | the ranges are quoted correctly; Theorems 5, 6 of [13] are missing (issue 1) |
| [15] RA, Lemma 2.1, Section 1.2, (1.7), Theorem 1.4, Theorem 1.5 | repository | numbers and hypotheses OK; the definition with B(0,2R) agrees |
| [1], [2], [3], [7], [8], [10] | not opened | data compared with Crossref ([1] was not found there); the use of [1] (extension, a = s-n) and [3] (A_2 weight |y|^a) is standard |

## 4. Sheets and formal points
- Sheets N045, N041, N050 of the same commit: the added paragraphs agree with the paper; the statements (a), (b), (c) and the recurrent case are correct. The sheets N041 and N045 themselves say for which pairs the problem is solved, so issue 1 concerns only the paper. After the audits "draft, paper audits pending" has to be changed.
- First page and pdfauthor "Curated by Paata Ivanisvili"; acknowledgments sentence as prescribed; no e-mail address; no company or product names elsewhere; no undefined reference; all 15 references are cited; all 23 pages of the PDF looked at, no overfull line.
