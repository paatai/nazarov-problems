# Blind statements A — bonnesen-klee-uniqueness (N109)

Level 1: hypotheses and conclusions only. Reconstruct complete proofs independently, without reading `constructor_A.md` or any
audit. You may use the VERIFIED results of the companion target `targets/bonnesen-constant-sections/` (N110), listed in its `AUDIT.md`
("Coordinator's verdict"), with citations: the second-order defect $P_K-M_K=\frac12V_f+O(\varepsilon^3)$, the bilinear form $B$ with
$V_\varphi=B(\varphi,\varphi)$ and its properties (equivariance, $B(\ell,\cdot)=0$ for $\ell\in H_1$, degree bound, top component
$\mathrm{proj}_{k+l}B(\varphi,\chi)=\beta_{k,l}\,\mathrm{proj}_{k+l}(\varphi\chi)$ for $\varphi\in H_k,\chi\in H_l$ with
$\beta_{k,l}=2\pi kl[P_{k+l-2}(0)-P_{k-1}(0)P_{l-1}(0)]$), the mirror-hyperplane theorem, and the finite-dimensional local theorem. Re-prove
anything else.

**Setting.** $K\subset\mathbb R^d$ convex body, $M_K$ maximal section function, $P_K$ projection function. $H_k$ = spherical harmonics of
degree $k$ on $S^2$, $\mathcal P_L=\bigoplus_{k\le L}H_k$.

**R1.** For odd $k,l\ge3$, $\beta_{k,l}\ne0$, with sign $(-1)^{(k+l-2)/2}$; $\beta_{1,l}=\beta_{k,1}=0$.

**R2 (second-order uniqueness for polynomials).** If $\varphi,\psi$ are odd functions on $S^2$ with finite spherical-harmonic expansions and
$V_\varphi\equiv V_\psi$, then $\psi=\varphi$ or $\psi=-\varphi$ modulo $H_1$.

**R3 (finite-dimensional local uniqueness).** For every $L$ there is $\varepsilon_L>0$ such that: if $K_1,K_2\subset\mathbb R^3$ are convex bodies
whose support functions (with respect to some origins) satisfy $h_{K_i}-1\in\mathcal P_L$ and $\|h_{K_i}-1\|_{L^2(S^2)}<\varepsilon_L$, and
$M_{K_1}\equiv M_{K_2}$, $P_{K_1}\equiv P_{K_2}$, then $K_2=K_1+x$ or $K_2=-K_1+x$ for some $x\in\mathbb R^3$.

**R4 (analytic families).** If $f_1,f_2:(-\varepsilon_0,\varepsilon_0)\to\mathcal P_L$ are real-analytic with $f_i(0)=0$, $h_{K_i(s)}=1+f_i(s)$
convex bodies with $M_{K_1(s)}\equiv M_{K_2(s)}$ and $P_{K_1(s)}\equiv P_{K_2(s)}$ for all $s$, then one sign works for all small $s$:
either $K_2(s)=K_1(s)+x(s)$ for all small $s$, or $K_2(s)=-K_1(s)+x(s)$ for all small $s$.

**R5 (bodies of revolution).** Let $K_1\subset\mathbb R^d$ be a convex body of revolution about $\ell=\mathbb Re$ and $K_2$ a convex body with
$M_{K_2}\equiv M_{K_1}$, $P_{K_2}\equiv P_{K_1}$. (a) If $d\ge4$, a translate of $K_2$ is a body of revolution about $\ell$. (b) If $d=3$, after a
translation $h_{K_2}(x)=z(x)+q(x_h)$ with $z$ rotation-invariant about $\ell$, $x_h$ the projection of $x$ to $e^\perp$, and $q$ 1-homogeneous
and odd on $e^\perp$; the faces $F_{K_2}(\pm e)$ are planar convex sets of constant width; and $K_2$ is a body of revolution iff $q$ is linear.
In particular a strictly convex $K_2$ is a body of revolution.

**R6 (mirror).** If $K_1\subset\mathbb R^d$ ($d\ge3$) is symmetric in a hyperplane with normal $u_0$ and $M_{K_2}\equiv M_{K_1}$,
$P_{K_2}\equiv P_{K_1}$, then $M_{K_2}(u_0)=P_{K_2}(u_0)$; hence a maximal section of $K_2$ orthogonal to $u_0$ projects onto the whole
projection $K_2|u_0^\perp$.

For each Ri report: proved (with your proof), false (with a counterexample), or not reconstructed; state any extra hypothesis.
