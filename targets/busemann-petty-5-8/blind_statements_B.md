# Blind statements B — busemann-petty-5-8 (N112), second pass (bodies of revolution in higher dimensions)

Level 1: hypotheses and conclusions only. Reconstruct complete proofs independently, without reading `constructor_B.md`, `code_B/`,
`audit_hostile_B.md` or `code_hostile_B/`. You may read `NOTE.md`, `AUDIT.md` (sections up to and including "Coordinator's note after the paper
audits"), `constructor_A.md`, the final paper `paper/busemann-petty-5/main.tex` (Paper 95, verified: §3 notation, Lemma `lem:section`, Lemma
`lem:even` (the operator $D_k$), Theorem C for $n=4$), and published literature (Coddington–Levinson, *Theory of Ordinary Differential Equations*,
for the stable manifold theorem and Perron's theorem; Alfonseca–Kim 2015; ANRY21). Cite every outside result exactly and check its hypotheses.

**Setting (Paper 95, §3).** $K\subset\mathbb R^n$, $n\ge3$, origin-symmetric convex body of revolution about the $x_n$-axis solving (BP5):
$h_K(\theta)\,\mathrm{vol}_{n-1}(K\cap\theta^\perp)\equiv C$. Meridian $M$, $\rho(\psi)$ (radial, angle $\psi$ with the axis), $h(\alpha)$ (support, normal angle
$\alpha$), $g(z)=\rho(\arccos z)^{n-1}$, $H(s)=h(\arcsin s)$, $R=\rho(\pi/2)$, $Z=\rho(0)$, and (Lemma `lem:section`) $H(s)\,\mathcal A_n[g](s)=C$ with
$\mathcal A_n[g](s)=c_n\int_0^1g(sx)(1-x^2)^{(n-4)/2}dx$. $E_{R,Z}$ is the ellipsoid of revolution with the same axes. The meridian $M$ is a
*Radon curve* if it solves the planar case of (BP5); equivalently $H(s)=RZ/u(s)$ with $u(s)=\rho(\arccos s)$ (check this equivalence).

**R1 (Euler form, even $n$).** For $n=2k+2\ge4$, (BP5) for bodies of revolution is equivalent to a linear Euler-type differential equation
expressing $g$ through $1/H$: with $\delta$ an Euler operator in a suitable variable and a polynomial $P_k$ of degree $k$, $(k-1)!\,g=2C'P_k(\delta)[1/H]$
for a constant $C'$. Derive the exact form (from Lemma `lem:even`), identify $P_k$ and $C'$, and show $H\in C^k(0,1]$.

**R2 (endpoint curvatures).** (a) For $n\ge5$, with $p=\frac{n-4}2$, $\mu=\int_0^1g(z)(1-z^2)^pdz$, $\mu'=\int_0^1g(z)(1-z^2)^{p-1}dz$ and
$r_e:=(n-4)R(\mu'/\mu-1)$: $0<r_e<\infty$ and $h(\frac\pi2+\beta)$ expands at the equatorial normal as $R\cos\beta+\frac{r_e}2\beta^2+o(\beta^2)$ (no
smoothness assumed); hence the equator is not a ridge and $K$ is strictly convex (without using Alfonseca–Kim). (b) For $n\ge3$, if $\partial M$ is twice
differentiable at $(R,0)$ and at $(0,Z)$, then the curvature radii $r_e$ (equator) and $r_p$ (pole) satisfy $r_er_p=RZ$. (c) For $E_{R,Z}$, $r_e=Z^2/R$;
so for a solution, $r_e=Z^2/R$ iff $\mu'/\mu=1+Z^2/((n-4)R^2)$.

**R3 (Radon meridians with one-point regularity, every $n\ge3$).** If $K$ solves (BP5) and its meridian is a Radon curve, and if
$b_0=\lim_{s\to0}b(s)$ exists, where $b(s)=(u(s)^{-2}-R^{-2})/s^2$ — in particular if $\partial M$ is twice differentiable at $(R,0)$ — then $K=E_{R,Z}$.
(Hint, optional: compare $u$ with the family $u_b(s)=(R^{-2}+bs^2)^{-1/2}$, which solve the reduced equation on their domain, including for $b<-R^{-2}$
continued as far as defined.)

**R4 (even $n$, no regularity).** For $n=2k+2$, $k=2,3$ (i.e. $n=6,8$) — and, if you can, for all $k\le11$ — every (BP5) body of revolution with
Radon meridian is $E_{R,Z}$, with no regularity assumption. A claim says: the reduced equation becomes an autonomous ODE of order $k$ in
$\tau=-\log s^2$ whose linearization at $u\equiv R$ has characteristic roots $\nu$ of $\prod_{j=0}^{k-1}(\nu+2j+1)=(2k+1)!!$, all with
$\mathrm{Re}\,\nu\le2$, equality only at the simple root $\nu=2$; and for $k\le11$, $\nu=2$ is the only root with $\mathrm{Re}\,\nu\ge0$ (so a stable
manifold argument applies), while for larger $k$ (up to $60$) a Perron-type argument plus the support-line bound $b\ge-R^{-2}$ is used. Check the
characteristic polynomial and the root claims for $k\le11$ (exactly, e.g. Routh–Hurwitz), and give the argument.

**R5 (jets, $n=6$).** For $n=6$, the Taylor jets of a smooth solution at the pole and at the equator are not determined by $(R,Z)$ alone: the formal jet
space over $(R,Z)$ is one-dimensional ($\mathbb R^{k-1}$ for $n=2k+2$), so the $\mathbb R^4$ jet argument (Paper 95, Theorem C(c),(d)) cannot close.
Verify (symbolically, to a moderate order) or refute.

For each Ri report: proved, false (counterexample), or not reconstructed; extra hypotheses; constants checked. Priority: R3, R2, R1, R4, R5. Write
`blind_reconstruction_B.md` incrementally; code in `code_blind_B/`.
