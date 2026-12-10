# Blind statements B — projection-body-fixed-points (N108), second pass

Level 1: hypotheses and conclusions only. Reconstruct complete proofs independently, without reading `constructor_B.md`, `code_B/`,
`audit_hostile_B.md`, `code_hostile_B/` or any other audit of the second pass. You may read `NOTE.md`, `AUDIT.md` (first-pass sections only),
the final paper `paper/projection-body-fixed-points/main.tex` (Paper 94: its definitions, Lemma on the decomposition of $\mu\wedge\mu$, Theorem A and
the structure theorem are verified), and published literature (Schneider, *Convex Bodies: the Brunn–Minkowski Theory*, 2nd ed.; Gardner,
*Geometric Tomography*; Goodey–Weil on cosine and spherical Radon transforms; Petty 1971; Saroglou–Zvavitch 2017; Ivaki's local uniqueness
theorem for $\Pi^2K=cK$ near the ball). Cite every outside result with an exact reference and check that its hypotheses hold.

**Setting.** $\sigma$ is spherical Lebesgue measure on $S^2$, $ds$ arc length on great circles. $\mathcal C\mu(u)=\int|\langle u,v\rangle|\,d\mu(v)$ (cosine
transform), $\mathcal R\varphi(u)=\int_{S^2\cap u^\perp}\varphi\,ds$ (Funk transform). $Z(\mu)$ is the zonoid with $h_{Z(\mu)}=\mathcal C\mu$ ($\mu$ even).
$h_{\Pi K}(u)=\mathrm{vol}_2(K|u^\perp)=\frac12\mathcal CS_K(u)$. A zonoid of revolution about $e_3$ with absolutely continuous generating measure is
$K=Z(\psi(v_3^2)\sigma)$, with $\psi\ge0$ on $[0,1]$ and $t=v_3^2$ ($t=0$ at the equator). Define, for $0<s\le1$,
$$W(s)=\tfrac2\pi\int_0^1\sqrt{\tfrac{1-x}{x}}\,\psi(sx)\,dx,\qquad U(s)=\tfrac2\pi\int_0^1\sqrt{\tfrac{x}{1-x}}\,\psi(sx)\,dx,$$
and $W(0)=U(0)=\psi(0)$ when $\psi$ is continuous. For $\psi\equiv1$, $W=U=1$ and $K=2\pi B$.

**R1 (scalar equation).** Let $\psi\in C[0,1]$, $\psi\ge0$, $\psi\not\equiv0$, and $K=Z(\psi(v_3^2)\sigma)$. Then $\Pi K=2\pi^2K$ if and only if
$$\psi(1-s)=U(s)\,W(s)\qquad(0\le s\le1).\tag{E}$$
Moreover $U=W+2sW'$ on $(0,1]$, and (E) is equivalent to $sW(s)^2=\int_{1-s}^1\psi(t)\,dt$ for $0\le s\le1$ (E'). Check every normalizing constant.
Give the geometric meaning of (E') if you find one.

**R2 (Jensen inequality).** Let $K\subset\mathbb R^3$ be origin-symmetric with $S_K=f\sigma$, $f$ continuous and positive, and $\Pi K=\pi K$. Then for every
$u\in S^2$: $\log f(u)\ge\frac1\pi\mathcal R(\log f)(u)$ and $\sqrt{f(u)}\le\frac1{2\pi}\mathcal Rf(u)$. Consequently $\int_{S^2}\log f\,d\sigma\le0$, with equality
iff $K$ is the unit ball. (No rotational symmetry is assumed.)

**R3 (regularity).** Let $\psi\ge0$, $\psi\not\equiv0$, $\psi\in L^p(0,1)$ for some $p>2$, satisfy (E') for all $s\in(0,1]$. Then $\psi$ agrees a.e. with a
strictly positive function in $C^\infty[0,1]$, $K\in C^\infty_+$, and every $C^k$ norm of $\psi$ is bounded in terms of $k$, $p$ and $\|\psi\|_{L^p}$.
Also explain whether $\Pi K=2\pi^2K$ implies (E') for such $\psi$ (not only for continuous $\psi$).

**R4 (near the ball).** Fix $p>2$. For every $M>0$ there is $\varepsilon(M)>0$ such that: if $K=Z(\psi(v_3^2)\sigma)$ satisfies $\Pi K=2\pi^2K$,
$\|\psi\|_{L^p}\le M$, and $d_H(K,2\pi B)<\varepsilon(M)$, then $K=2\pi B$. You may use Ivaki's local uniqueness theorem; state precisely the version you
use (which neighbourhood, which equation) with its reference.

**R5 (monotone theorem).** Let $\psi\ge0$, $\psi\not\equiv0$, $\int_0^1\psi\,t^{-1/2}dt<\infty$, satisfy (E') for $s\in(0,1]$. If the running mean
$A_e(\tau)=\tau^{-1}\int_0^\tau\psi$ is monotone on $(0,1]$ (for instance if $\psi$ is monotone), then $\psi=1$ a.e.

**R6 (polynomials and jets).** (a) If $\psi\not\equiv0$ is a polynomial solving (E') (no sign condition), then $\psi\equiv1$. (b) If $\psi\in C^\infty[0,1]$
solves (E'), with $a_k=\psi^{(k)}(0)/k!$ and $a'_j=(-1)^j\psi^{(j)}(1)/j!$, then $a'_j=(j+1)\sum_{k+l=j}b_kb_la_ka_l$ with $b_k=C_k/4^k$ ($C_k$ the
Catalan numbers); in particular $\psi(1)=\psi(0)^2$, $\psi'(1)=-\psi(0)\psi'(0)$, $\psi''(1)=\frac34\psi(0)\psi''(0)+\frac38\psi'(0)^2$.

**R7 (type $(\mathcal C_n)$ is impossible).** For no $n\ge2$ does a convex body $K=Z(\mu)\subset\mathbb R^3$ of type $(\mathcal C_n)$ (Paper 94, Theorem A(iii):
$\mu_d\ne0$, $n$ atoms on one rich circle $L$, the other $n-1$ circles charged by $\mu_\ell$ all passing through one common atom $z_*\in L$) satisfy
$\Pi^2K=cK$; hence none satisfies $\Pi K=TK$. (Hint, optional: compare the line part on a circle through $z_*$ and the support value at its pole.)
State precisely what you prove; if you can say anything about type $(\mathcal P_n)$, $n\ge3$, state it too.

**R8 (sign-changing solutions; numerical).** Equation (E), without the sign condition $\psi\ge0$, has a real-analytic nonconstant solution with
$\psi(0)\approx5.070034786528$, $\psi(1)=\psi(0)^2$, negative exactly on an interval $\approx(0.129,0.793)$. Find it (or another nonconstant solution)
independently with your own discretization, report its residual and its stability under refinement, and say whether you find any POSITIVE nonconstant
solution.

For each Ri report: proved (with your proof), false (with a counterexample), or not reconstructed; state any extra hypothesis you need and check every
constant. Priority if time is short: R1, R2, R5, R6, R3, R7, R4, R8. Write `blind_reconstruction_B.md` incrementally; put code in `code_blind_B/`.
