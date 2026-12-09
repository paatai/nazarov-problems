# constructor_B — zygmund-union (N132), second pass

Version 3 (2026-12-09, about 10:25 UTC; version 1 about 09:20, version 2 about 09:45). Sources read: `NOTE.md`, `AUDIT.md`, `constructor_A.md`,
`audit_hostile.md`, `blind_reconstruction.md`, and the FINAL paper `paper/zygmund-union/main.tex`. Numbering below is the
paper's: Lemma 2.1 = `lem:elem`, Lemma 2.2 = `lem:L4`, Lemma 2.3 = `lem:bathtub`, Lemma 2.4 = `lem:turan`, Lemma 2.5 = `lem:HS`,
Prop. 3.4 = Nazarov's scheme, Lemma 4.1 = `lem:glue`, Lemma 5.1 = `lem:clusters`, Thm 1.2 = translates, Thm 1.3 = anchored,
Cor. 5.3 = `cor:heavy`, Lemma 6.1 = `lem:scale`, Thm 1.5 = arcs, Thm 1.6 = essential spectrum, Thm 1.7 = reformulations,
Question 9.1 = the test case. Code: `code_B/`.

Mechanism of this pass: **reduction of the test case to a clean subproblem, transference to tori, a structured-approximant
version of Lemma 6.1, block analysis of the cross compression, counting-form numerics, and certified cluster bounds.**
Labels: [proved] / [sketch] / [conjecture] / [numerical] / [failed]. Nothing here has been audited.

**Outcome in one paragraph.** Question 9.1 is *not* decided. (i) [proved] Question 9.1 is equivalent to the strong form (S)
for all pairs $\Lambda_1\in\mathcal Z_1$, $\Lambda_2\in\mathcal Z_2$ (§B1): the displacement structure is no restriction, so
the test case is the $(R_1,R_2)=(1,2)$ case of Nazarov's question, and its $R(B)\le1$ variant is exactly the case of **two
Sidon sets**. (ii) [proved] The problem transfers between $\mathbb T$ and $\mathbb T^k$, and two-scale configurations in $\mathbb Z$
are equivalent to configurations in $\mathbb Z^2$ (§B2). (iii) [proved] A version of Lemma 6.1 with arbitrary $[0,1]$-valued
approximants (Lemma B, §B3) gives a bound on the bad subspace (eigenvalues of $T_E$ below $\beta(m)-\eta$) that holds uniformly over
**Bohr sets of bounded rank and complexity with arbitrary frequencies**. These sets can have unboundedly many arcs and are not dilates of
bounded-complexity sets. The full inequality on this class reduces to an expansion lemma (Missing Lemma E), which I could not
prove. (iv) [proved] Block structure of the cross compression in the test case (§B4). What is missing there is an assembly
lemma (Missing Lemma A), which is *equivalent* to a positive answer to Question 9.1. This is the exact missing statement.
(v) [numerical] Counting-form numerics up to $\#(A\cup B)=302$, rank-2 Bohr sets and block spreads (§B7.1–B7.4) show no growth
of the bad subspace. Every small eigenvalue found is explained by a local cluster of a few frequencies (a progression or a dense
cluster), seen through a dilated arc or a fibre product. Such a cluster is bounded below by Lemma 2.4, and the dilated-arc sets lie in
the class of Thm 1.5. (vi) [proved, computer-assisted] A progression in a
test-case union has at most 9 terms, and 9 occurs. The best constant of Question 9.1 satisfies $c_{9.1}(1/4)\le2.1212\cdot10^{-15}$
(interval-arithmetic certificate, §B7.5). (vii) [proved, elementary] Proposition F (§B2) gives uniform constants for
$E=\{D_1x\in F_1\}\cap\{D_2x\in H\}$ with $F_1\in\mathcal A_{k_1}$, $H$ an *arbitrary* measurable set, and $D_1\mid D_2\ge2\operatorname{diam}\Lambda$.
This is an explicit class outside Thm 1.5: $E$ can have unboundedly many arcs, or infinitely many components. It is cheap, though,
because texture below the scale $1/\operatorname{diam}\Lambda$ is invisible to $L^2_\Lambda$. (viii) Openness re-check (§B9):
no work after 2026-12-06 found; open as far as we can tell.

---

## B0. The test case (Question 9.1) and notation
$A\subset\mathbb Z$ finite Sidon ($R(A)\le1$), $i:A\to\mathbb N$, $B=\{b_a:=a+i(a)\}$, $\#B=\#A=:N$, $A\cap B=\emptyset$, $R(B)\le2$;
$I:=i(A)$, $A_d:=i^{-1}(d)$, $B_d:=A_d+d$. $f=g+h=\sum_{a\in A}e_a\,p_a$ with $p_a=c_a+d_ae_{i(a)}$.
$\rho_{12}(r)=\#\{(a,b)\in A\times B:b-a=r\}$; anchored part $\rho^{\rm an}(r)=\#A_r$; unanchored part
$\rho^{\rm un}(r)=\#\{(a,a'):a\ne a',\ b_{a'}-a=r\}\le\#I$ (paper: $K_\varphi\le\#i(A)$).
$X_E=P_B\chi_EP_A$, $\beta(m)=m-\sin(\pi m)/\pi$, $s(E)=\sup_{r\ne0}|\hat\chi_E(r)|\le\sin(\pi m)/\pi$.

## B1. The test case is the $(1,2)$ case of the general question  [proved]

**Lemma D.** For $m\in(0,1)$ let $\Phi_{1,2}(m)=\sup\{C(E,\Lambda_1\cup\Lambda_2):R(\Lambda_1)\le1,\ R(\Lambda_2)\le2,\ \mu(E)\ge m\}$
and let $c_{9.1}(m)$ be the best constant in Question 9.1. Then $c_{9.1}(m)=1/\Phi_{1,2}(m)$. Likewise, Question 9.1 with
$R(B)\le2$ replaced by $R(B)\le1$ is equivalent to (S) for unions of **two Sidon sets**.

*Proof.* "$\ge$": every test-case pair is such a pair. "$\le$": by Lemma 2.1(a),(b),(d) it suffices to take finite disjoint
$A\in\mathcal Z_1$, $B\in\mathcal Z_2$, say $\#A=n_A$, $\#B=n_B$. Choose $L>10(\max|A|+\max|B|+1)$ and put
$A'=A\cup\{-L8^j:1\le j\le n_B\}$, $B'=B\cup\{L^28^j:1\le j\le n_A\}$, so $\#A'=\#B'=n_A+n_B$. The new differences in $A'$ are
$\pm L(8^l-8^j)$ and $\pm(a+L8^j)$. Those of the second kind lie in the disjoint windows $L8^j\pm L/10$ and determine $(a,j)$. Those of the
first kind have distinct base-8 patterns and stay at distance $\ge8L$ from every $L8^{j'}$ (since $8^l\ne8^j+8^{j'}$). None is in $A-A$.
So $R(A')\le1$, and likewise $N_{B'}=N_B$ on $B-B$ and every new difference in $B'$ has one representation, so $R(B')\le2$; clearly
$A'\cap B'=\emptyset$. Sort $A'=\{a_1<\dots<a_n\}$, $B'=\{b_1<\dots<b_n\}$. For $j\le n_B$, $a_j\le-8L<\min B\le b_j$; for $j>n_B$, $a_j\in A$ and
$b_j\ge8L^2>\max A$. So $i(a_j):=b_j-a_j\in\mathbb N$ is admissible and $(A',B')$ is a test-case pair. By Lemma 2.1(a),
$C(E,A'\cup B')\ge C(E,A\cup B)$. $\square$

*Consequences.* (1) The partial results listed in §9 (bounded $\#i(A)$, the anchoring $a+i(a)\mapsto a$) depend on a choice of
bijection $A\to B$ that carries no structure; only $\min_\varphi K_\varphi$ over *all* anchorings (Thm 1.3) and bounded
cluster structures (Lemma 5.1) are intrinsic. (2) By Lemma 4.1 (gluing preserves $R(\Lambda_1)\le1$ and $R(\Lambda_2)\le2$
separately), a negative answer to Question 9.1 yields one pair $\Lambda_1\in\mathcal Z_1$, $\Lambda_2\in\mathcal Z_2$ for which (W)
fails (the argument of Thm 1.1 verbatim). (3) The *simplest* undecided case is therefore **two Sidon sets** ($R_1=R_2=1$);
the $R(B)\le2$ test case contains it.

## B2. Transference to tori and faithful two-dimensional models  [proved]

Let $k\ge1$. For $\Lambda\subset\mathbb Z^k$ define $N_\Lambda,R(\Lambda)$ as in (1.1) with differences in $\mathbb Z^k$, and $C(F,\Lambda)$
for $F\subset\mathbb T^k$ as in (1.2). Put $\varphi_M(n)=\sum_{j=1}^kn_jM^{j-1}$ and $\psi_M(x)=(x,Mx,\dots,M^{k-1}x)$.

**Lemma T.** (a) Let $\tilde\Lambda_1,\tilde\Lambda_2\subset\mathbb Z^k$ be finite, $F\subset\mathbb T^k$ with $\mu(F)=m\in(0,1)$,
$\varepsilon>0$. For $M$ large, $\Lambda_j=\varphi_M(\tilde\Lambda_j)$ satisfy $R(\Lambda_j)=R(\tilde\Lambda_j)$, and there is $E\subset\mathbb T$
with $\mu(E)=m$ and $C(E,\Lambda_1\cup\Lambda_2)\ge(1-\varepsilon)C(F,\tilde\Lambda_1\cup\tilde\Lambda_2)$. Hence (S) on $\mathbb T$ implies (S)
on $\mathbb T^k$ with the same $\Phi_R$; the converse is trivial ($\Lambda\times\{0\}$, $E\times\mathbb T^{k-1}$).
(b) (two-scale equivalence) Let $k=2$, $\tilde\Lambda\subset[0,N_1)\times\mathbb Z$ finite and $M>4\pi N_1\#\tilde\Lambda/\varepsilon$ (and
$M>2\max|n|_\infty$ over $\tilde\Lambda-\tilde\Lambda$). For every $E\subset\mathbb T$ there is $\tilde E\subset\mathbb T^2$ with
$\mu(\tilde E)=\mu(E)$ and $|\int_E|f|^2-\int_{\tilde E}|F|^2|\le\varepsilon\|f\|^2$, where $f=F\circ\psi_M$, $F\in L^2_{\tilde\Lambda}$.
So, as $M\to\infty$, the extremal constants of $\varphi_M(\tilde\Lambda)$ on $\mathbb T$ converge to those of $\tilde\Lambda$ on $\mathbb T^2$.

*Proof.* (a) If $M>2\max\{|n|_\infty:n\in\tilde\Lambda-\tilde\Lambda\}$, then $\varphi_M$ is injective on $\tilde\Lambda-\tilde\Lambda$ (balanced base-$M$
digits), so $N_{\Lambda_j}(\varphi_M(r))=N_{\tilde\Lambda_j}(r)$, disjointness is preserved, and $p=P\circ\psi_M$ has $\|p\|=\|P\|$ for
$P\in L^2_{\tilde\Lambda}$. Take $P$ with $\int_F|P|^2\le(1+\varepsilon/3)\|P\|^2/C(F,\cdot)$ and a finite union of boxes $F'$ with
$\mu(F\triangle F')$ small and $\mu(F')=m$; then $\int_{F'}|P|^2$ is close to $\int_F|P|^2$ ($P$ is bounded). For a trigonometric polynomial
$G$ on $\mathbb T^k$, $\int_{\mathbb T}G\circ\psi_M=\hat G(0)$ once $M$ exceeds twice its degree; sandwiching the Riemann-integrable
functions $\chi_{F'}$ and $\chi_{F'}|P|^2$ between trigonometric polynomials gives $\mu(\psi_M^{-1}F')\to m$ and
$\int_{\psi_M^{-1}F'}|p|^2\to\int_{F'}|P|^2$. Adjust the measure to exactly $m$ (remove a subset, or add a set of measure $\delta$, which costs at most $\|P\|_\infty^2\delta$).
(b) Write $x=(j+u)/M$, $0\le j<M$, $u\in[0,1)$, so $Mx\equiv u$ and $\int_E|f|^2=\int_0^1\frac1M\sum_j\chi_E(\frac{j+u}M)|F(\frac{j+u}M,u)|^2du$.
Let $\tilde E=\{(x_1,u):x_1\in[\frac{j+u}M,\frac{j+u+1}M)\text{ for some }j\text{ with }\frac{j+u}M\in E\}$; then $\mu(\tilde E)=\mu(E)$, and since
$|\partial_{x_1}|F|^2|\le4\pi N_1\|F\|_\infty^2\le4\pi N_1\#\tilde\Lambda\,\|F\|^2$, replacing the sample by the cell average costs at most
$4\pi N_1\#\tilde\Lambda\|F\|^2/M$. Combine with (a). $\square$

*Consequences.* (1) A counterexample to Question 9.1 may be built on $\mathbb T^2$, for instance in the **parabola model**
$A=\{(n,n^2)\}$, $B=\{(n,n^2+\phi(n))\}$, $\phi(n)\ge1$ (Sidon in $\mathbb Z^2$; under $\varphi_M$ this is $A=\{n+Mn^2\}$ with displacements
$M\phi(n)$). In this model $\rho^{\rm un}(k,s)=\#\{x:k(2x+k)+\phi(x+k)=s\}$, which is large only at short horizontal distances $|k|\le\max\phi/2$,
and heavy differences come exactly from pieces where $\phi$ is affine with slope in $-2\mathbb Z$ (pieces of translates).
(2) **Independent-fibre model.** For $A\subset\mathbb Z$ Sidon and any $i:A\to\mathbb Z\setminus\{0\}$, let $\tilde\Lambda=A\times\{0\}\cup\{(a,i(a))\}$
(both pieces are Sidon in $\mathbb Z^2$). Then for $F\subset\mathbb T^2$ with $\mu(F)=m$: $\int_F|F|^2\ge\kappa_1(m/2)\beta(m/2)\|F\|^2$, where
$1/\kappa_1(t)$ is Nazarov's constant for $R=1$ and measure $t$. *Proof:* slice in $y$. $F(\cdot,y)=\sum_ap_a(y)e_a$ has Sidon spectrum, so
$\int_{F_y}|F(\cdot,y)|^2\ge\kappa_1(\mu(F_y))\sum_a|p_a(y)|^2$. The set $Y=\{y:\mu(F_y)\ge m/2\}$ has $\mu(Y)\ge m/2$, and
$\int_Y|c_a+d_ae_{i(a)}|^2\ge\beta(m/2)(|c_a|^2+|d_a|^2)$ by Lemma 2.3(c). This model has $K_\varphi\le1$ and its one-dimensional images are
covered by Thm 1.3; it is recorded because the constant is of Nazarov's quality (no Proposition 3.4 on top), and because it shows
what is lost in one dimension: the test case is the image of this model under the non-injective map $(n_1,n_2)\mapsto n_1+n_2$.

**Proposition F (arbitrary texture below the scale of $\Lambda$)** [proved; elementary]. For $k_1,R\in\mathbb N$ and $m\in(0,1)$ there is
$\Phi_F=\Phi_F(k_1,R,m)$ with the following property. Let $\Lambda_1,\Lambda_2\in\mathcal Z_R$ be finite and disjoint, $\Lambda=\Lambda_1\cup\Lambda_2$,
$F_1\in\mathcal A_{k_1}$, $H\subset\mathbb T$ *any* measurable set, $D_1\mid D_2$ with $D_2\ge2\operatorname{diam}\Lambda$, and
$E=\{D_1x\in F_1\}\cap\{D_2x\in H\}$ with $\mu(E)\ge m$. Then $C(E,\Lambda)\le\Phi_F$. One can take $\Phi_F=\max\{2M_1/m,\ 1/c_{J_0}(m)\}$, where
$M_1=F^{\rm arc}_{R,k_1}(m)$, $K=\frac4{\sqrt3}k_1(1+R)^{1/2}$, $J_0=\lfloor((2KM_1m^{-1/2}+1)^2+1)/2\rfloor$, and $c_J$ is as in Lemma 2.4.

*Proof.* (i) $D_1=1$, $D=D_2$. Expanding $\chi_H(Dx)$ in its Fourier series gives
$\int_E|f|^2=\mu(H)\int_{F_1}|f|^2+\sum_{n\ne0}\hat\chi_H(n)\,\widehat{\chi_{F_1}|f|^2}(-nD)$. Here
$\widehat{\chi_{F_1}|f|^2}(\xi)=\sum_{r\in\Lambda-\Lambda}\widehat{|f|^2}(r)\hat\chi_{F_1}(\xi-r)$, $|\hat\chi_{F_1}(\eta)|\le k_1/(\pi|\eta|)$, and $|nD-r|\ge|n|D/2$
for $n\ne0$. Also $\sum_r|\widehat{|f|^2}(r)|\le(2\operatorname{diam}\Lambda+1)^{1/2}\|f\|_4^2$ and $\|f\|_4^2\le2(1+R)^{1/2}\|f\|^2$ (write $f=f_1+f_2$ and use
$\|f_j\|_4^4\le(1+R)\|f_j\|^4$). By Cauchy–Schwarz in $n$, $\sum_{n\ne0}|\hat\chi_H(n)|^2\le\mu(H)$ and $\sum_{n\ne0}n^{-2}=\pi^2/3$,
$$\Bigl|\int_E|f|^2-\mu(H)\int_{F_1}|f|^2\Bigr|\le K\mu(H)^{1/2}(2\operatorname{diam}\Lambda+1)^{1/2}D^{-1}\|f\|^2 .$$
Since $\mu(F_1),\mu(H)\ge\mu(E)\ge m$, the main term is $\ge\mu(H)\|f\|^2/M_1$ by Thm 1.5 (after shrinking $F_1$ to measure $m$, Lemma 2.1(a)).
If $D\ge2KM_1(2\operatorname{diam}\Lambda+1)^{1/2}m^{-1/2}$, the error is at most half the main term, so $C(E,\Lambda)\le2M_1/m$. Otherwise
$t=(2\operatorname{diam}\Lambda+1)^{1/2}$ satisfies $t^2-1\le D<2KM_1m^{-1/2}t$, so $\#\Lambda\le\operatorname{diam}\Lambda+1\le J_0$, and Lemma 2.4 gives
$C(E,\Lambda)\le1/c_{J_0}(m)$.
(ii) General $D_1\mid D_2$. Split $f=\sum_\rho f_\rho$ by residues of the frequencies mod $D_1$. Since $\chi_E$ has spectrum in $D_1\mathbb Z$,
$\int_E|f|^2=\sum_\rho\int_E|f_\rho|^2$. Write $f_\rho(x)=e(\rho x)g_\rho(D_1x)$ with $g_\rho\in L^2_{\Lambda'_\rho}$, $\Lambda'_\rho=(\Lambda\cap(\rho+D_1\mathbb Z)-\rho)/D_1$.
Then $\int_E|f_\rho|^2=\int_G|g_\rho|^2$ with $G=F_1\cap\{(D_2/D_1)y\in H\}$, $\mu(G)=\mu(E)$. Each $\Lambda'_\rho$ is a disjoint union of two
sets in $\mathcal Z_R$ with $\operatorname{diam}\Lambda'_\rho\le\operatorname{diam}\Lambda/D_1$, so $D_2/D_1\ge2\operatorname{diam}\Lambda'_\rho$, and (i) applies to each $\rho$. $\square$
[numerical] check of the displayed estimate: `code_B/check_propF.py` computes the exact norm of $T_E-\mu(H)T_{F_1}$ on $L^2_\Lambda$. It
uses 120 random cases with $H$ a union of 1–3 arcs and 120 with $H$ a union of 40–400 random arcs, two disjoint Sidon sets, and
$D\in\{2,4,16\}\cdot\operatorname{diam}\Lambda$. The norm is at most $0.095$ times the bound (few arcs) and $0.024$ times the bound (many arcs)
(`check_propF_out.txt`).

*Scope.* $H$ is arbitrary, so $E$ need not be a finite union of arcs. Even when it is, it need not be a dilate of a bounded-complexity
set. For instance, $\{x\in[0,\frac12]:Dx\bmod1<\frac12\}$ is not of the form $\{D'x\in F\}$ with $F\in\mathcal A_k$ unless $k\ge D/4$:
invariance under $x\mapsto x+1/D'$ with $D'\ge2$ is impossible for a set of positive measure inside $[0,\frac12]$. So Proposition F lies
outside Thm 1.5, uniformly in the scales and in $H$. It is cheap, however. $T_E$ depends only on $\hat\chi_E$ on $\Lambda-\Lambda$, and there
the texture at scale $1/D_2\le1/(2\operatorname{diam}\Lambda)$ only multiplies $\hat\chi_{F_1}$ by $\mu(H)$, up to the displayed error. The difficulty of (S) is located at scales
between $1/\operatorname{diam}\Lambda$ and $1$, where $E$ can have unboundedly many arcs visible to $L^2_\Lambda$. This statement does not
touch that regime.

## B3. Lemma 6.1 with structured approximants; bounded-rank Bohr sets  [proved]

**Lemma B.** Let $\Lambda_1,\Lambda_2\in\mathcal Z_R$ be disjoint, $\Lambda=\Lambda_1\cup\Lambda_2$, $\mu(E)=m$, and let $\Phi$ be a real
trigonometric polynomial with $0\le\Phi\le1$ and $\operatorname{spec}\Phi\subset P$, where $P=-P\ni0$ is finite. Put $\Delta=(P-P)\setminus\{0\}$,
$B_i=\{\lambda\in\Lambda_i:\lambda-\lambda''\in\Delta\text{ for some }\lambda''\in\Lambda_i\}$, $B=B_1\cup B_2$, $\varepsilon=\|\chi_E-\Phi\|_2$. Then
(a) $\#B\le2R\,\#\Delta$; (b) $\int_E|g|^2\ge\bigl(\beta(m-\varepsilon)-2(1+R)^{1/2}\varepsilon\bigr)\|g\|^2$ for all $g\in L^2_{\Lambda\setminus B}$;
(c) hence $\operatorname{rank}\mathbf 1_{[0,\beta(m-\varepsilon)-2(1+R)^{1/2}\varepsilon)}(T_E)\le2R\,\#\Delta$.

*Proof.* (a) Each $\lambda\in B_i$ is the first entry of a pair in $\Lambda_i^2$ with difference in $\Delta$; there are at most
$R\#\Delta$ such pairs. (b) Let $\lambda\ne\lambda'$ in $\Lambda^0=\Lambda\setminus B$ with $\lambda'-\lambda\in P$. They lie in different $\Lambda_i$
(otherwise $\lambda-\lambda'\in P\setminus\{0\}\subset\Delta$, as $0\in P$). If $\lambda\in\Lambda_1\cap\Lambda^0$ had two such partners
$\lambda_1'\ne\lambda_2'$, then $\lambda_1'-\lambda_2'\in\Delta$ and $\lambda_1'\in B_2$; symmetrically for $\Lambda_2$. So these pairs form a matching, and
for a trigonometric polynomial $g=\sum_{\Lambda^0}c_\lambda e_\lambda$,
$\int\Phi|g|^2=\hat\Phi(0)\|g\|^2+\sum_{\rm pairs}2\operatorname{Re}(c_\lambda\bar c_{\lambda'}\hat\Phi(\lambda'-\lambda))$. The proof of Lemma 2.3(a) uses
only $0\le\chi_E\le1$ (the bathtub inequality $\int(\Phi-\chi_U)(u-t)\le0$), so $|\hat\Phi(r)|\le\sin(\pi\hat\Phi(0))/\pi$ for $r\ne0$; hence
$\int\Phi|g|^2\ge\beta(\hat\Phi(0))\|g\|^2$. Lemma 2.2(b) with $J=2$ gives $|\int(\chi_E-\Phi)|g|^2|\le2(1+R)^{1/2}\varepsilon\|g\|^2$, and
$\hat\Phi(0)\ge m-\|\chi_E-\Phi\|_1\ge m-\varepsilon$ with $\beta$ increasing. Extend by continuity. (c) The range of the spectral
projection meets $L^2_{\Lambda^0}$ only in $0$. $\square$

Lemma 6.1(a),(b) is the case $P=[-L,L]$, $\Phi=\sigma_L\chi_E$ (there $\#\Delta=4L$, $\#B\le8LR$).

**Corollary B (bounded-rank Bohr sets).** For $\rho,k\in\mathbb N$ let $\mathfrak B_{\rho,k}$ be the family of sets
$E=\{x\in\mathbb T:D_jx\in F_j\ (1\le j\le\rho)\}$ with arbitrary $D_1,\dots,D_\rho\in\mathbb Z\setminus\{0\}$ and $F_j\in\mathcal A_k$. For every
$\eta>0$ there is $N=N(R,\rho,k,m,\eta)$, **independent of the $D_j$**, such that
$\operatorname{rank}\mathbf 1_{[0,\beta(m)-\eta)}(T_E)\le N$ on $L^2_\Lambda$ for all $\Lambda\in\mathcal U_R$ and all $E\in\mathfrak B_{\rho,k}$ with $\mu(E)=m$.
One may take $N=2R(4L+1)^\rho$ with $L=\lceil(2\rho k(2+2(1+R)^{1/2})/(\pi\eta))^2\rceil$.

*Proof.* $\Phi(x)=\prod_j(\sigma_L\chi_{F_j})(D_jx)$ takes values in $[0,1]$ and has spectrum in $P=\{\sum_jD_jr_j:|r_j|\le L\}$, so
$\#\Delta\le(4L+1)^\rho$. Since $|\prod a_j-\prod b_j|\le\sum|a_j-b_j|$ for $a_j,b_j\in[0,1]$ and $x\mapsto D_jx$ preserves $L^2$ norms,
$\varepsilon\le\sum_j\|\chi_{F_j}-\sigma_L\chi_{F_j}\|\le2\rho k/(\pi\sqrt L)$ (Lemma 6.1(c)). Finally $\beta(m-\varepsilon)\ge\beta(m)-2\varepsilon$ because $0\le\beta'\le2$. $\square$

The same holds for $E=\{x:(D_1x,\dots,D_\rho x)\in F\}$ with $F\subset\mathbb T^\rho$ a union of $\le k$ boxes ($\Phi=1-\prod_l(1-\prod_j\cdots)$,
$\#\Delta\le(4kL+1)^\rho$).

*What this does and does not give.* For $\rho\ge2$, $\mathfrak B_{\rho,k}$ contains sets with arbitrarily many arcs that are not
of the form $\{Dx\in F\}$, $F\in\mathcal A_{k'}$. These are the sets that §9 and §10 single out as necessary for a counterexample, and on them the
counting half of Nazarov's scheme ((N2), even at the sharp threshold $\beta(m)-\eta$) holds uniformly. Equivalently: **for any $E$ with
more than $2R(4L+1)^\rho$ eigenvalues of $T_E$ below $\beta(m)-\eta$, $\chi_E$ is at $L^2$-distance $\ge\eta/(2+2(1+R)^{1/2})$ from every
$[0,1]$-valued trigonometric polynomial with spectrum in a rank-$\rho$ progression $\sum_jD_j[-L,L]$.** It does *not* give
$C(E,\Lambda)\le F(m)$ on $\mathfrak B_{\rho,k}$, $\rho\ge2$, because the expansion step leaves the class:

**Missing Lemma E (expansion inside $\mathfrak B_{\rho,k}$)** [conjecture]. A version of Step 3 in the proof of Thm 1.5 whose output
set lies in $\mathfrak B_{\rho,k'}$ with $k'$ depending only on $(\rho,k,m,R)$ and whose constant is independent of the $D_j$.
*Why the proof of Thm 1.5 does not give it* [failed]: the inner sets $G^\flat_t$ do stay in the class
($G^\flat_t=\{x:D_jx\in F_j^\flat(nt|D_j|)\ \forall j\}$), but to keep $\mu(G^\flat_t)\ge m/2$ one needs $nt\lesssim m/(k\sum_j|D_j|)$. Then
$\tau\sim1/\sum|D_j|$ in Lemma 3.3. With $P\le k$ white arcs, the constant $(A''n^2M'/\gamma)^{2n}$ has $M'=1/(P\tau)\sim\sum|D_j|$; with
$P\sim k\sum|D_j|$, the union of white arcs is not in the class. For $\rho=1$ the paper avoids this by the residue
decomposition (Step 0 of Thm 1.5), which has no analogue for $\rho\ge2$.

## B4. The cross compression in the test case  [proved]

Rows of $X_E$ split along $B=\bigsqcup_{d\in I}B_d$: $X_E=\sum_dX^{(d)}$ with $X^{(d)}=P_{B_d}\chi_EP_A$, ranges mutually orthogonal, so
$$|X_E|^2=\sum_{d\in I}|X^{(d)}|^2 .$$
$X^{(d)}=\hat\chi_E(d)J_d+Y_d$, where $J_d:e_a\mapsto e_{a+d}$ ($a\in A_d$) is a partial isometry and $Y_d$ has entries $\hat\chi_E(d+a'-a)$,
$a'\in A_d$, $a\ne a'$. These are values at pairwise distinct frequencies $\notin\{0,d\}$ (Sidon; and $d+a'-a=0$ would mean $b_{a'}\in A$), so
$\|Y_d\|_{HS}^2\le m(1-m)$. Consequences:
1. $\|\sum_d\hat\chi_E(d)J_d\|\le s(E)$, and by Weyl's inequality for singular values
   $\#\{j:\sigma_j(X_E)>m-\delta\}\le\#I\cdot m(1-m)/(\beta(m)-\delta)^2$ for $\delta<\beta(m)$: Lemma S (Thm 1.7(c)) with a count linear
   in $\#I$, which is the content of Thm 1.2 for this family.
2. $X^{(d)}$ is the cross compression of the translate pair $(A,\,A_d+d)\subset A\cup(A+d)$. By Thm 1.2 and the proof of Thm 1.7
   (a)$\Rightarrow$(c) applied to this single pair, each block has at most $N_2(m)$ singular values above $m-\delta_2(m)$, uniformly in $d$
   and in $A$.
3. What is missing is therefore only the *assembly*: blocks with orthogonal ranges and a common domain $L^2_A$, and the same
   multiplier $\chi_E$:

**Missing Lemma A** [conjecture]. There are $\delta(m)>0$ and $N(m)<\infty$ such that $\operatorname{rank}\mathbf 1_{(m-\delta,\infty)}\bigl((\sum_d|X^{(d)}|^2)^{1/2}\bigr)\le N(m)$
for all test-case pairs and $\mu(E)=m$. By Thm 1.7 and Lemma D this is *equivalent* to a positive answer to Question 9.1. It does not follow
from item 2 for abstract operators (row-orthogonal blocks with bounded individual counts can have an unbounded joint count). Any proof has to use that all
blocks are compressions of one multiplication operator. The Hilbert–Schmidt route is exhausted: $\sum_d\|Y_d\|_{HS}^2$ can be of order $\#I\cdot m$.

## B5. Combinatorial constraints on bad configurations  [proved]

1. *Energy.* $\sum_r\rho_{12}(r)^2\le3N^2$ ($a=a'$ forces $b=b'$; for $a\ne a'$ use $N_A\le1$, $N_B\le2$); for two Sidon sets, $\le2N^2$.
   Hence $\#\{r:\rho_{12}(r)\ge K\}\le3N^2/K^2$.
2. *No 4-cycles.* For fixed $A$ Sidon, the bipartite graph between $B$ and any set $V$ of shifts ($b\sim v$ iff $b-v\in A$) has no $C_4$
   ($b-v,\ b'-v',\ b-v',\ b'-v\in A$ gives a nontrivial additive quadruple in $A$ unless $b=b'$ or $v=v'$). By Kővári–Sós–Turán, if $T$ shifts each have
   $\rho_{12}\ge K$ then $TK\le C(N\sqrt T+T)$.
3. *Cluster obstruction.* If $T$ differences have $\rho_{12}\ge K$, then every partition of $A\cup B$ into clusters of size $\le J$ has
   inter-cluster multiplicity $N'(r)\ge K-N(J-1)/T$ at one of them (at most $N(J-1)$ cross pairs are covered). So Lemma 5.1
   with bounded clusters needs $TK\lesssim NJ$. Items 1–2 allow $TK\gg N$ (e.g. $T\approx N$, $K\approx\sqrt N$). Whether test-case pairs (or pairs
   of Sidon sets) with $TK\gg NJ$ for all bounded $J$ exist, i.e. pairs that **no** bounded cluster structure covers, I do not know.
   In the parabola model, $\phi$ affine on blocks only gives $TK\approx N$ (each $b$ lies in one heavy difference). [conjecture: such pairs exist,
   e.g. from point–curve incidence structures over $\mathbb F_p^2$; not constructed]
4. Bounded large-distance multiplicity, a bounded number of heavy differences, or clusters given by the components of the $K$-heavy cross graph with
   bounded $R$ are all reducible to Thm 1.3 / Cor. 5.3 / Lemma 5.1 with Nazarov's Theorem 3.6. They are **not new classes**.
   A complete bipartite heavy structure ($A_0\times B_0$ with all differences heavy) is impossible: Sidon forces $\#(B_0-A_0)\gtrsim K^2/2$.

## B6. Strong Lemma S  [conjecture], with the cases that are proved

**Conjecture S$^+$.** For all $R$, $m\in(0,1)$, $\eta>0$ there is $N^+(R,m,\eta)$ with $\operatorname{rank}\mathbf 1_{[0,\beta(m)-\eta)}(T_E)\le N^+$
for all $\Lambda\in\mathcal U_R$ and all $E$ with $\mu(E)=m$.

S$^+$ implies (S) (it is Thm 1.7(b) with $K=1/(\beta(m)-\eta)$). The threshold $\beta(m)$ cannot be raised (Remark 6.2: $\beta(m)\in\sigma_{\rm ess}$
for $\{4^j\}\cup\{4^j+1\}$ and an arc). Proved cases [proved]:
(i) single spectra ($m-\eta$ instead of $\beta(m)-\eta$; $N^+\le Rm(1-m)/\eta^2$, Remark 3.5);
(ii) two-element clusters with $N'\le R'$ (translates, injective anchorings): Lemma 5.1 run with Lemma 2.5 at level $\eta$ and $c=\beta(m)$
(Lemma 2.3(c)) gives $N^+\le R'm(1-m)/\eta^2$;
(iii) every fixed $E$ (Thm 1.6: $\inf\sigma_{\rm ess}\ge m-s(E)\ge\beta(m)$);
(iv) $E\in\mathfrak B_{\rho,k}$ uniformly in the frequencies (Corollary B), in particular $E\in\mathcal A_k$ and $E=\{Dx\in F\}$.
S$^+$ is what the numerics below test, since it can be measured.

## B7. Numerics  [numerical] (evidence only; values are upper bounds for infima over $E$, except in B7.5)

*Code.* `code_B/zyg.py` (exact Gram matrices of cell unions, exact cell integrals of $\sum_j|f_j|^2$, monotone alternation),
`families.py` (test families; every family is checked for $R(A)\le1$, $R(B)\le2$, $A\cap B=\emptyset$), `exp1.py`–`exp6.py`, `exp5r.py`,
`verify5.py`; checks in `test_core.py` (two-point arc gives $0.0249209209607235$ vs $\beta(1/4)=0.024920920960723486$; the cell
integrals sum to $\|C\|^2$ with error $0.0$). All runs at $m=1/4$, one thread, `nice 10`, `timeout 600`. The Gram entries are in closed
form, so double precision is reliable above about $10^{-13}$. Smaller eigenvalues are recomputed in 30–60 digits (mpmath), and the bounds
of B7.5 are certified with ball arithmetic (arb, 200 bits). `BBuilder.ok` was corrected during this pass. The old check missed the
case where the new element is the midpoint of two old ones, which raises one difference count by 2. The rerun of exp3 at $p=31,53$ gives
output identical up to timings (`exp3_m025_p31_53_v2.txt`), and the families at $p=31,101$ were regenerated and checked directly. So the
earlier families already satisfied $R(B)\le2$.

*Relation to the paper.* §9 of the paper reports alternation numerics for $p\le31$ ($\#S\le62$), the progression bounds $v_l$
(two digits, $l\le8$), and the fact that most minimizers are dilated arcs. New here: sizes up to $\#S=302$; the counting form; rank-2
Bohr sets (outside Thm 1.5); the block spread of $X_E$; the longest progression in a test-case union; certified cluster bounds below $v_9$.

### B7.1 Counting form (exp2, exp3)
$\Theta_k(E)=\frac1k\sum_{j\le k}\lambda_j(T_E)$ is concave in $\chi_E$. It is minimized by alternation (bathtub step on
$\sum_{j\le k}|f_j|^2$), and $\lambda_k\ge\Theta_k$. Test families: `rand` (random displacements in $[1,2p]$), `distinct` (pairwise distinct
displacements, $\#I=p$), `adv` (greedy displacements maximizing unanchored hits on 64 heavy targets; $K^{\rm un}$ up to 14). Controls:
`sidon` (one Sidon set, split in halves) and `shift` ($A_p\cup(A_p+1)$). $A=A_p$ (Erdős–Turán), $\#S=2p$, $k\in\{1,2,4,8\}$
($\{1,4,8\}$ at $p=151$). Files: `exp2_p17_31.txt`, `exp3_m025_p31_53.txt`, `exp3_m025_p101.txt`, `exp3_m025_p151_*.txt`.

| $p$ ($\#S$) | max $n(<\beta/2)$, test families | max $n(<0.9\beta)$, test families | $n(<0.9\beta)$, shift | min $\lambda_1$, test families | $\Theta_8$, test families |
|---|---|---|---|---|---|
| 31 (62) | 2 | 4 | 9 | $1.4712\cdot10^{-3}$ | 0.038–0.065 |
| 53 (106) | 2 | 4 | 10 | $7.2630\cdot10^{-5}$ (`rand`, 4-term progression, $d=69$) | 0.025–0.034 |
| 101 (202) | 2 | 4 | 9 | $1.4723\cdot10^{-3}$ | 0.022–0.033 |
| 151 (302) | 1 | 4 | 8 | $1.4609\cdot10^{-3}$ | 0.022–0.025 |

($\beta(1/4)=0.02492$.) The counts below $\beta/2$ and $0.9\beta$ do not grow with $\#S$ and stay below the translate control.
Pushing 8 eigenvalues down at once keeps their mean near $\beta(m)$. This is consistent with Conjecture S$^+$ at threshold $\beta(m)$
(B6). exp1/exp2 ($p\le31$): heavy single differences ($K^{\rm un}=10$–$15$) do not lower $\lambda_{\min}$.
$\Theta_{16}\in[0.09,0.13]$ for test families, $[0.020,0.024]$ for shift, $[0.17,0.18]$ for Sidon.

### B7.2 What the minimizers are
At $k=1$ every minimizer found is a dilated arc $\{dx\in I\}$ or a dilate of a few-arc set, as in the paper. Let
$\mu_0(l,m)$ be the smallest eigenvalue of the $l\times l$ matrix $\bigl(\sin(\pi(j-j')m)/(\pi(j-j'))\bigr)_{j,j'<l}$, that is, the arc
value of an $l$-term progression. In 40 digits: $\mu_0(2,\frac14)=\beta(\frac14)=0.024920920960723$, $\mu_0(3,\frac14)=1.47115094242153\cdot10^{-3}$,
$\mu_0(4,\frac14)=7.26274635859397\cdot10^{-5}$, $\mu_0(5,\frac14)=3.34777848186382\cdot10^{-6}$, $\mu_0(6,\frac14)=1.48911147700\cdot10^{-7}$,
$\mu_0(7,\frac14)=6.47887533943\cdot10^{-9}$, $\mu_0(8,\frac14)=2.77664272999\cdot10^{-10}$, $\mu_0(9,\frac14)=1.17701207838\cdot10^{-11}$.
The observed minima are within 1% of these values. Shift gives $1.4712\cdot10^{-3}=\mu_0(3)$ (5 digits) at every $p$. The test families
give $1.4609\cdot10^{-3}$–$1.4742\cdot10^{-3}$ at $p=31,101,151$: a 3-term progression, slightly perturbed by other elements of the same
residue class or by the grid. `rand` at $p=53$ gives $7.2630\cdot10^{-5}=\mu_0(4)$ (4 digits). So these minima come from 3- and 4-term
progressions in $A\cup B$ seen through a dilated arc, the mechanism of the paper's $v_l$. These sets are covered by Thm 1.5, so these numbers say nothing about a counterexample.
They show that the alternation finds the progression mechanism and nothing stronger.

### B7.3 Rank-2 Bohr sets (exp4; `exp4_p31.txt`, `exp4_p53.txt`, `exp4_p101.txt`)
The test sets are $E=\{x:(D_1x-t_1)\bmod1<c,\ (D_2x-t_2)\bmod1<c/a\}$ with $\mu(E)=1/4$ exactly (on the grid), under the restriction
$(D_1+D_2)/\gcd(D_1,D_2)\ge12$, which excludes dilates of sets with few arcs. The pairs $(D_1,D_2)$ come from the 8 most frequent
differences of $S$ plus 10 random pairs. There are 16 phases and $a\in\{\frac12,1,2\}$, about 1800 sets per family, with $p=31,53,101$
and the families `rand`, `distinct`, `adv`.
- In-class minimum of $\lambda_1$: between $5.39\cdot10^{-3}$ and $5.96\cdot10^{-3}$ in 7 of the 9 runs; the other two give $2.12\cdot10^{-2}$ and $3.52\cdot10^{-2}$. Medians lie in $[0.041,0.050]$. The maximum over the class of $n(<\beta/2)$ is 2, and of $n(<0.9\beta)$ also 2.
- *Fibre prediction* [sketch]. Let $d_i=D_i/\gcd(D_1,D_2)$ and let $f$ live on a progression of step $D_1$, so that $|f|^2=|P(D_1x)|^2$. Then
  $\int_E|f|^2=\sum_{t\in\mathbb Z}\hat G(td_2,-td_1)$ with $G=\chi_{I_1}|P|^2\otimes\chi_{I_2}$ (up to the phases). The $t=0$ term is
  $|I_2|\int_{I_1}|P|^2$, and the rest is $O(\|f\|^2/(d_1d_2))$. For a 3-term progression with the best shape $(|I_1|,|I_2|)=(2^{-3/2},2^{-1/2})$
  ($a=\frac12$, or $a=2$ with the roles exchanged), the limit is $|I_2|\,\mu_0(3,|I_1|)=0.0060688327$ (40 digits). Pairs give
  $|I_2|\beta(|I_1|)=0.048325$. The observed minima lie 2%–11% below $6.07\cdot10^{-3}$, consistent with the $O(1/(d_1d_2))$ correction at
  $d_1+d_2\ge12$, and the medians are close to $0.048$.
- Alternation started at the best Bohr sets reaches values $1.19\cdot10^{-3}$–$7.5\cdot10^{-3}$. In 7 of 9 runs it ends at a set whose
  number of arcs is exactly $D_1$ or $D_2$ (a dilate $\{Dx\in F\}$); in the other two it ends at sets with 198 and 11553 arcs. The
  optimization leaves the class toward dilates.

### B7.4 Block spread of $X_E$ (exp4)
At the best set of each run, take the top four singular vectors $v$ of $X_E$. Let $w_d=\|X^{(d)}v\|^2/\|X_Ev\|^2$ (B4) and
$n_{\rm eff}=1/\sum_dw_d^2$. In all 9 runs $n_{\rm eff}\in[1.00,2.78]$ and the largest block weight is $\ge0.46$.
$\sigma_1(X_E)\in[0.176,0.323]$, and $\sigma_2,\sigma_3,\sigma_4$ are often within 1% of $s(E)=\sin(\pi/4)/\pi=0.22508$ (the essential-norm bound
of Thm 1.6). So no large singular value is carried by many blocks. The abstract obstruction to Missing Lemma A (many blocks, each
contributing a little to one singular vector) does not occur in these examples.

### B7.5 Longest progressions and a certified upper bound for $c_{9.1}(1/4)$ (exp5, exp5r, exp6, verify5)  [proved, computer-assisted]

**Proposition C.** (a) Some test-case union $A\cup B$ contains an $l$-term progression $a+d\{0,\dots,l-1\}$ ($d\ge1$) if and only if $l\le9$.
(b) The best constant of Question 9.1 at $m=1/4$ satisfies $c_{9.1}(1/4)\le2.1212\cdot10^{-15}$. That is, there are test-case pairs
and an arc $J$ of length $1/4$ with $C(J,A\cup B)\ge4.7\cdot10^{14}$.

*Proof.* (a) Let $a+dj\in A\cup B$ for $0\le j<l$, and put $J_A=\{j:a+dj\in A\}$, $J_B=[0,l)\setminus J_A$. Since $j\mapsto a+dj$
multiplies differences by $d$, $J_A$ is Sidon and $R(J_B)\le2$. An exhaustive check of all $2^l$ labelings (`verify5.py`; also exact
backtracking in `exp5.py`) shows that $[0,10)$ admits no such splitting, while $[0,9)=\{0,1,4,6\}\sqcup\{2,3,5,7,8\}$ does. The
property passes to sub-runs, so $l\le9$. Conversely, a splitting gives the pair $(a+dJ_A,a+dJ_B)$, which is disjoint with $R\le1$ and
$R\le2$. The padding in the proof of Lemma D extends it to a test-case pair containing it.
(b) Put $J_A=\{1,5,6,8,14,24,35,49,61\}$ (Sidon) and $J_B=\{2,3,4,7,10,12,16,23,33,47,59\}$ ($R(J_B)=2$), disjoint, and
$S_*=J_A\sqcup J_B$ ($\#S_*=20$, $R(S_*)=13$). By Lemma D there is a test-case pair with $J_A\subset A$, $J_B\subset B$. Let $J=[-\frac18,\frac18]$.
By Lemma 2.1(a), $\min\sigma(T_J)$ on $L^2_{A\cup B}$ is at most $\langle T_Jv,v\rangle/\|v\|^2$ for every $v\in L^2_{S_*}$. Here
$\langle T_Je_s,e_t\rangle=\sin(\pi(s-t)/4)/(\pi(s-t))$. For $v$ the rounded bottom eigenvector, the Rayleigh quotient, enclosed in ball
arithmetic, is $2.12110835654\cdot10^{-15}\pm3.3\cdot10^{-27}$. $\square$

*Remarks* [numerical]. The 60-digit eigenvalue for $S_*$ is $2.12110835654325\cdot10^{-15}$. The progression bound $\mu_0(9,\frac14)=1.18\cdot10^{-11}$
is weaker by a factor of about $5500$, so dense non-progression clusters are far worse than progressions. Best certified value found in
$[0,W)$, by annealing (W ≤ 32) and greedy growth from the previous optimum (W = 40, 64):

| $W$ | 12 | 16 | 20 | 24 | 32 | 40 | 64 |
|---|---|---|---|---|---|---|---|
| value | $1.139\cdot10^{-12}$ | $1.392\cdot10^{-13}$ | $1.473\cdot10^{-14}$ | $9.332\cdot10^{-15}$ | $7.773\cdot10^{-15}$ | $2.741\cdot10^{-15}$ | $2.121\cdot10^{-15}$ |
| $\#S$ | 10 | 11 | 13 | 14 | 14 | 16 | 20 |

(Annealing at $W=48$ found only $1.97\cdot10^{-14}$, so these searches are not converged.) The decrease slows down. The last steps add
isolated far elements. Heuristically their effect is second order in $\hat\chi_J$, that is, of size about $1/{\rm distance}^2$. For comparison, the same search for *one* spectrum with $R(S)\le R_0$ gives $3.09\cdot10^{-3}$ ($R_0=1$),
$2.22\cdot10^{-5}$ ($R_0=2$) and $4.99\cdot10^{-7}$ ($R_0=3$) (`exp6_single.txt`). The run $[0,12)$ ($R=11$) gives $\mu_0(12,\frac14)=8.59\cdot10^{-16}$.
So the test-case clusters behave like single spectra with the same *local* multiplicity, and nothing specific to unions is visible.
By Thm 1.5 with $k=1$ the cluster constants are bounded below uniformly in $W$ (by an astronomically small number). The data are
consistent with this but cannot confirm it.

*Meaning.* If $c_{9.1}(1/4)>0$, it is at most $2.1\cdot10^{-15}$. This makes quantitative the paper's remark that finite experiments cannot
separate a small $c(m)$ from $0$. It does not bear on the answer.

### B7.6 What the numerics do and do not show
- The bad subspace does not grow with $\#S$ up to 302 in the test families: counts are $\le2$ below $\beta/2$ and $\le4$ below $0.9\beta$.
- All small eigenvalues found are explained by local clusters seen through a dilated arc or a fibre product. No eigenvector spread over
  many displacement blocks was found ($n_{\rm eff}\le2.8$).
- The numerics cannot see a counterexample of the kind that Thms 1.3 and 1.5 leave open. Such an example needs $R(A\cup B)\to\infty$ with
  $\min_\varphi K_\varphi\to\infty$, and sets $E$ far from dilates of bounded-complexity sets, while the alternation drifts to dilates.

## B8. Failed routes  [failed]
- Hilbert–Schmidt counts for the unanchored part (B4, consistent with A7.4 of `constructor_A.md`).
- Rank-2 Bohr sets via Step 0 of Thm 1.5: no residue decomposition (B3).
- Lacunary $\Lambda_2$ with $\Lambda_1\in\mathcal Z_R$: the natural anchoring has $K\sim\log|r|$, unbounded.
- Hierarchical clusters: do not reduce multiplicities at large distances.
- Random displacements: $\max\rho^{\rm un}\sim\log N/\log\log N$, so Cor. 5.3 does not apply, and no other route was found.
- Slicing in one dimension: the test case is the image of the (proved) independent-fibre model under a non-injective map (B2).
- Rank-2 Bohr sets as candidate counterexamples (B7.3). The minima are fibre products of 3-term progressions, and alternation leaves the class.
- Moving Proposition F into the interaction range $1\ll D_2\ll\operatorname{diam}\Lambda$. Then terms with $nD_2\in\Lambda-\Lambda$ survive in the
  expansion, and the bounded-diameter alternative in step (i) no longer closes. This is the rank-2 Bohr regime of Missing Lemma E.
- Local annealing for $c_{9.1}$ at $W=48$ did not converge (B7.5). The bound in Proposition C(b) comes from greedy growth.

## B9. Openness re-check (2026-12-09)  [checked]
- *arXiv listings* (export interface, newest entries by submission date): math.CA (window back to 2026-11-22), math.CO (to 12-05),
  math.FA (to 11-30), math.NT (to 12-01), math.CV (to 11-19). Titles and abstracts were filtered for lacunar-, Zygmund, Sidon,
  uncertaint-, Turán, Nazarov, Hadamard, Logvinenko, exponential sum, trigonometric, spectral gap, sparse spectrum, $\Lambda(p)$, Remez.
  I read the title and the opening of the abstract of every match submitted on or after 2026-12-06. None is about Zygmund or Nazarov
  inequalities for (unions of) lacunary, Sidon or $\mathcal Z_R$ spectra. The hits were on: sign
  uncertainty constants on finite groups, Calderón–Zygmund operators, Hardy spaces of Jacobians, Hurwitz stability, Turán-type expressions
  for Gegenbauer polynomials, Hadamard matrices, Turán numbers of graphs, the multiplier conjecture, uncertainty for Hermite transforms,
  Brown–Halmos theory, exponential sums modulo $2^n$, and iterative functional equations.
- *Targeted searches* (arXiv API, sorted by submission date): `abs:lacunary` (newest hit 2026-12-03, unrelated), `all:Zygmund AND
  all:lacunary` (newest 2026-10-29, unrelated), `Nazarov AND lacunary` (newest a 2023 survey), `abs:uncertainty AND abs:lacunary`
  (2010, 2002), `abs:Nazarov AND abs:Turan` (2013). A query `abs:Sidon` was rate-limited and is not counted. General web searches returned
  only works already cited in the paper or in `NOTE.md`.
- *Conclusion.* No work after 2026-12-06 settles Question 9.1, Lemma S, or the general union question. Open as far as we can tell.
  This check is limited: it covers listing windows of a few weeks and keyword search only.

## Claims ledger (version 3)
| # | claim | label |
|---|---|---|
| 1 | Lemma D: Question 9.1 ⇔ (S) for $\mathcal Z_1\times\mathcal Z_2$; $R(B)\le1$ variant ⇔ two Sidon sets | [proved] |
| 2 | Lemma T: transference $\mathbb T^k\leftrightarrow\mathbb T$; two-scale equivalence | [proved] |
| 3 | Independent-fibre model on $\mathbb T^2$, constant $\kappa_1(m/2)\beta(m/2)$ | [proved] (not new in 1D) |
| 4 | Lemma B (structured approximants) | [proved] |
| 5 | Corollary B: uniform S$^+$ count on $\mathfrak B_{\rho,k}$, independent of frequencies | [proved] |
| 6 | Missing Lemma E (expansion in $\mathfrak B_{\rho,k}$) | [conjecture]; obstruction [failed] |
| 7 | Block structure $|X_E|^2=\sum_d|X^{(d)}|^2$, count $\le\#I\,m(1-m)/(\beta-\delta)^2$ | [proved] |
| 8 | Missing Lemma A ⇔ Question 9.1 | [proved] equivalence; lemma [conjecture] |
| 9 | Energy, no-$C_4$, cluster obstruction | [proved] |
| 10 | Existence of pairs with no bounded cluster structure | [conjecture] |
| 11 | Conjecture S$^+$; cases (i)–(iv) | [conjecture]; cases [proved] |
| 12 | No growth of the bad subspace in test families up to $\#S=302$ ($\le2$ eigenvalues below $\beta/2$, $\le4$ below $0.9\beta$, $k\le8$) | [numerical] |
| 13 | Minimizers at $k=1$ are progressions seen through dilated arcs (values within 1% of $\mu_0(3)$, $\mu_0(4)$) | [numerical]; mechanism already in the paper's §9 |
| 14 | Rank-2 Bohr class: minima $\approx$ fibre prediction $6.07\cdot10^{-3}$, counts $\le2$; alternation leaves the class | [numerical]; prediction [sketch] |
| 15 | Block spread $n_{\rm eff}\le2.8$ at near-extremal sets | [numerical] |
| 16 | Proposition C(a): progressions in test-case unions have length $\le9$, and 9 occurs | [proved, computer-assisted] |
| 17 | Proposition C(b): $c_{9.1}(1/4)\le2.1212\cdot10^{-15}$ (20-point cluster, ball-arithmetic certificate) | [proved, computer-assisted] |
| 18 | Proposition F: uniform constants for $\{D_1x\in F_1\}\cap\{D_2x\in H\}$, $F_1\in\mathcal A_{k_1}$, $H$ arbitrary, $D_1\mid D_2\ge2\operatorname{diam}\Lambda$ | [proved]; elementary, outside Thm 1.5 |
| 19 | Openness re-check on 2026-12-09: nothing after 2026-12-06 | [checked], limited to listings and keywords |

Nothing in this file has been through a hostile audit or a blind reconstruction.
