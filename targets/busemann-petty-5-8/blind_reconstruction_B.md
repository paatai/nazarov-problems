# Blind reconstruction B (level 1) — busemann-petty-5-8 (N112), second pass: bodies of revolution in higher dimensions

Curated by Paata Ivanisvili

- **Date:** 2026-12-10.
- **Level:** 1 (statements R1–R5 of `blind_statements_B.md` only; no lemma statements of the constructor were supplied or used).
- **What was read:** `targets/ROLES.md`; `blind_statements_B.md`; `NOTE.md`; `constructor_A.md`; `paper/busemann-petty-5/main.tex`
  (§1 with Theorems A–C; §2: Lemma `lem:deriv`, Theorem `thm:kink`, Corollaries `cor:faces`, `cor:smooth`, `cor:rev`; §3:
  Lemmas `lem:section`, `lem:even`, Proposition `prop:endpoints`, §3.2, Lemmas `lem:R4`, `lem:curv`, `lem:triangular`,
  `lem:relations`, the proof of Theorem C, Remark `rem:stops`); `AUDIT.md` (see the independence statement);
  E. A. Coddington and N. Levinson, *Theory of Ordinary Differential Equations* (1955), Chapter 13, §4, pp. 329–337
  (from a scan kept outside the repository).
- **Independence statement.** I did not open `constructor_B.md`, `code_B/`, `audit_hostile_B.md` or `code_hostile_B/`.
  One disclosure: the file reader returned `AUDIT.md` in full, so I saw the two short paragraphs "Second pass (constructor B …)"
  and "Launched (…)". They contain only a list of claim names and statements (no proofs, no computations); the only items in
  them that go beyond `blind_statements_B.md` are the names of some claims, the range "n = 6..24" for the stable-manifold
  argument and "even n ≤ 122" for a Perron argument, the pointer "Coddington–Levinson Ch. 13 §4", and the name of an open
  "Lemma M₆" (a moment identity in ℝ⁶). Every proof below was built from the statements alone.
- **Git:** no git commands that write were run. Files written: this report and `code_blind_B/` only.
- **Status:** complete.

## Summary table

| | Verdict | Extra hypotheses needed | Constants checked (all agree with the statements) |
|---|---|---|---|
| **R3** | **proved** | none. Holds for every $n\ge3$, indeed for the reduced equation with any real $n>2$; a limit $b_0=\pm\infty$ is also excluded | $C=Z\kappa_{n-1}R^{n-1}$; planar constant $C_2=2RZ$ (Radon $\Leftrightarrow Hu=RZ$ confirmed); $b\equiv Z^{-2}-R^{-2}$; under twice differentiability at $(R,0)$, $\lim b=\kappa_e/R-R^{-2}$ |
| **R2** | **proved** | none. (a) holds for every real $n>4$; "strictly convex" follows from the paper's Corollary `cor:rev` (built on Theorem `thm:kink`, not on Alfonseca–Kim). (b) needs nothing beyond the stated twice differentiability. (c) is (a) rewritten | $r_e=(n-4)R(\mu'/\mu-1)$; $H'(1^-)=(n-3)R-(n-4)R\mu'/\mu$; $\mu=N_{(n)}ZR^{n-2}$; for the ellipsoid $\mu'/\mu=1+Z^2/((n-4)R^2)$ (closed form and numerics); $h(\alpha)=Z\cos\alpha+\frac12RZ\kappa_e\alpha^2+o(\alpha^2)$; $r_er_p=RZ$ |
| **R1** | **proved** | none | $\delta=s^2\frac{d}{d(s^2)}=\frac s2\frac{d}{ds}$; $P_k(x)=\prod_{i=1}^k(x+i-\frac12)=(x+\frac12)_k$; $C'=C/c_n=N_kZR^{n-1}=R\int_0^1g(1-z^2)^{k-1}dz$ with $N_k=\frac{(2k-2)!!}{(2k-1)!!}$; $H\in C^k(0,1]$ |
| **R4** | **proved** for $k=2,3$ and every $2\le k\le 11$ ($n=6,\dots,24$), with no regularity assumption. Also proved for $k=1$ (elementary) and $12\le k\le 64$ ($n\le130$, Perron route) | none | characteristic polynomial $\prod_{j=0}^{k-1}(\nu+2j+1)=(2k+1)!!$ confirmed; $\operatorname{Re}\nu\le2$ with equality only at the simple root $\nu=2$ (proof); $\nu=2$ is the only root with $\operatorname{Re}\nu\ge0$ for every $k\le11$ (exact Routh–Hurwitz), and this fails from $k=12$ on (2 more roots for $12\le k\le55$, 4 more for $56\le k\le64$) |
| **R5** | **verified (true)** | — | jet space over $(R,Z)$ $\cong\{a_1<0\}\times\mathbb{R}^{k-2}$, dimension $k-1$ (a half-line for $n=6$); pivots $N_kR^{2k+1}r_p^{2m}$ and $C'r_e^{2m}/R^2$; for $n=6$: $\int_0^1g=\frac{R^3Z(4Ra_1-1)}{6a_1}$, $\int_0^1z^2g=-\frac{R^3Z}{6a_1}$ |

**No statement was found false, none needs an extra hypothesis, and no constant differs.** Two clarifications. In R2(a),
"strictly convex without Alfonseca–Kim" still uses the paper's own face theorem (Corollary `cor:rev`). In R4, the claim
"$\nu=2$ is the only root with $\operatorname{Re}\nu\ge0$" is sharp at $k=11$: for $k=12$ a complex pair with
$\operatorname{Re}\nu\approx0.0113$ appears. That is why $k\ge12$ needs the Perron route and the support-line bound.

---

## 0. Setting and facts used throughout

Notation as in the statement and in §3.1 of the paper. $M=K\cap\operatorname{span}(e_1,e_n)$, with coordinates $(x,y)$, is
symmetric in both axes. $\rho(\psi)$ is the radial function at angle $\psi$ from the axis, and $h(\alpha)$ the support function
at the normal making angle $\alpha$ with the axis. Further $u(s)=\rho(\arccos s)$, $g=u^{n-1}$, $H(s)=h(\arcsin s)$ for
$s\in[0,1]$, $R=\rho(\pi/2)=h(\pi/2)$ and $Z=\rho(0)=h(0)$. The function $u$ is continuous and positive on $[0,1]$ and
Lipschitz on $[0,1)$, with $u(0)=R$ and $u(1)=Z$. Write $\kappa_{n-1}=\operatorname{vol}_{n-1}(B^{n-1})$. For real $n>2$ let
$N_{(n)}=\int_0^1(1-x^2)^{(n-4)/2}dx$ and let $m_n$ be the probability measure $(1-x^2)^{(n-4)/2}dx/N_{(n)}$ on $[0,1]$.
For $n=2k+2$ write $N_k:=N_{(n)}=\int_0^1(1-x^2)^{k-1}dx=\frac{(2k-2)!!}{(2k-1)!!}$.

**(F1) Section function** (Lemma `lem:section`; re-derived: the unit vectors of $\theta^\perp$, for $\theta$ at angle $\alpha$
from the axis, are $w\cos t+\eta\sin t$ with $|\langle\cdot,e_n\rangle|=s|\cos t|$, $s=\sin\alpha$):
$A_K(\theta)=\mathcal{A}_n[g](s)=c_n\int_0^1g(sx)(1-x^2)^{(n-4)/2}dx$ with $c_n=2|S^{n-3}|/(n-1)$. Since
$|S^{n-2}|=|S^{n-3}|\int_{-1}^1(1-x^2)^{(n-4)/2}dx$ and $\kappa_{n-1}=|S^{n-2}|/(n-1)$, we get $c_nN_{(n)}=\kappa_{n-1}$, so
$$\mathcal{A}_n[g](s)=\kappa_{n-1}\int_0^1g(sx)\,dm_n(x).$$
(The identity $\kappa_{n-1}/c_n=N_k$ was also checked exactly for $n=4,6,\dots,26$: `r1_euler.txt` (d).) So (BP5) is
$H(s)\mathcal{A}_n[g](s)=C$ for $0\le s\le1$.

**(F2) Constants** (Proposition `prop:endpoints`). At $s=0$, $C=Z\kappa_{n-1}R^{n-1}$; at $s=1$, $C=Rc_n\mu$ with
$\mu=\int_0^1g(z)(1-z^2)^{(n-4)/2}dz$. Hence $\mu=N_{(n)}ZR^{n-2}$ for every solution.

**(F3) Radon meridians (the "(check)" in the statement).** For $\theta=(\sin\alpha,\cos\alpha)$ the chord $M\cap\theta^\perp$
has direction $(\cos\alpha,-\sin\alpha)$, at an angle $\psi$ from the axis with $|\cos\psi|=\sin\alpha=s$. By the double
symmetry its length is $2u(s)$, and $h_M(\theta)=H(s)$. So the planar (BP5) for $M$ reads $2H(s)u(s)=C_2$ on $[0,1]$ (by
symmetry this covers all directions), and $s=0$ gives $C_2=2ZR$. Hence **$M$ is a Radon curve iff $H(s)=RZ/u(s)$ on
$[0,1]$**, as stated. Since $\rho_{M^\circ}=1/h_M$, this is the same as $M^\circ=(RZ)^{-1}\sigma M$ with $\sigma(x,y)=(y,x)$;
§1.5 uses this form to build examples.

**(F4) Ellipsoids.** For $E_{R,Z}=\{|x'|^2/R^2+x_n^2/Z^2\le1\}$: $u_E(s)^{-2}=R^{-2}+(Z^{-2}-R^{-2})s^2$ and
$H_E(s)^2=Z^2+(R^2-Z^2)s^2$, so $H_Eu_E=RZ$ and the meridian ellipse is a Radon curve. Its curvature radii are $Z^2/R$ at
$(R,0)$ and $R^2/Z$ at $(0,Z)$.

**(F5) Lemma L1 (substitution).** For real $n>2$ and $\gamma>-1$, $\int_0^1(1+\gamma x^2)^{-(n-1)/2}dm_n(x)=(1+\gamma)^{-1/2}$.

*Proof.* $y=x\sqrt{1+\gamma}/\sqrt{1+\gamma x^2}$ is an increasing bijection of $[0,1]$, with
$1-y^2=(1-x^2)/(1+\gamma x^2)$ and $dy/dx=\sqrt{1+\gamma}\,(1+\gamma x^2)^{-3/2}$. With $p=(n-4)/2>-1$,
$N_{(n)}=\int_0^1(1-y^2)^pdy=\sqrt{1+\gamma}\int_0^1(1-x^2)^p(1+\gamma x^2)^{-p-3/2}dx$, and $p+\frac32=\frac{n-1}2$. ∎

**(F6) Consequences.** For $b\in\mathbb{R}$ let $u_b(s)=(R^{-2}+bs^2)^{-1/2}$ on $\{R^{-2}+bs^2>0\}$. L1 with
$\gamma=bR^2s^2>-1$ gives
$$\int_0^1u_b(sx)^{n-1}\,dm_n(x)=R^{n-1}(1+bR^2s^2)^{-1/2}=R^{n-2}u_b(s).\tag{0.1}$$
For $b=Z^{-2}-R^{-2}$, (0.1) and (F4) give $H_E\,\mathcal{A}_n[u_E^{n-1}]=\frac{RZ}{u_E}\,\kappa_{n-1}R^{n-2}u_E=Z\kappa_{n-1}R^{n-1}$:
**$E_{R,Z}$ satisfies (BP5) in every dimension** (numerical confirmation in §6).

**(F7) Reduced equation.** If $K$ satisfies (BP5) and $M$ is a Radon curve, inserting $H=RZ/u$ and $C=Z\kappa_{n-1}R^{n-1}$
into (F1) gives
$$\int_0^1u(sx)^{n-1}\,dm_n(x)=R^{n-2}u(s)\qquad(0\le s\le1).\tag{RE}$$
(RE) is invariant under $u(s)\mapsto u(\lambda s)$ (it is a Mellin convolution), and (0.1) says that $u_b$ solves it for
every $b$, including $b<-R^{-2}$ on the interval where $u_b$ is defined.

**(F8) Support-line bound.** $M\subset\{|x|\le R\}$ because $h(\pi/2)=R$. The boundary point in direction $\arccos s$ is
$u(s)(\sqrt{1-s^2},s)$, so $u(s)\sqrt{1-s^2}\le R$. With $b(s):=(u(s)^{-2}-R^{-2})/s^2$ for $0<s\le1$, this says
$b(s)\ge-R^{-2}$.

---

## 1. R3 — proved

**Theorem R3.** Let $K\subset\mathbb{R}^n$, $n\ge3$, be an origin-symmetric convex body of revolution satisfying (BP5) whose
meridian is a Radon curve. If $\lim_{s\to0^+}b(s)$ exists in $[-\infty,+\infty]$, then $b\equiv Z^{-2}-R^{-2}$ on $(0,1]$ and
$K=E_{R,Z}$.

The proof uses only (RE), the continuity and positivity of $u$, and $u(0)=R$. So it applies verbatim to positive continuous
solutions of (RE) for any real $n>2$.

**Lemma 1.1 (comparison).** Let $u>0$ be continuous on $[0,1]$ with $u(0)=R$, satisfying (RE) on $(0,1]$, and let
$0<\sigma\le1$.
(a) If $b(t)\le b(\sigma)$ for all $t\in(0,\sigma]$, then $b\equiv b(\sigma)$ on $(0,\sigma]$.
(b) If $b(t)\ge b(\sigma)$ for all $t\in(0,\sigma]$, then $b\equiv b(\sigma)$ on $(0,\sigma]$.

*Proof.* Put $\beta=b(\sigma)$, so that $u(\sigma)=u_\beta(\sigma)$.

(a) For $t\in(0,\sigma]$ we have $R^{-2}+\beta t^2\ge R^{-2}+b(t)t^2=u(t)^{-2}>0$, so $u_\beta$ is defined on $[0,\sigma]$
and $u\ge u_\beta$ there, with equality at $t=0$. Since $R^{-2}+\beta\sigma^2>0$, (0.1) applies at $s=\sigma$:
$$R^{n-2}u(\sigma)=\int_0^1u(\sigma x)^{n-1}dm_n\ \ge\ \int_0^1u_\beta(\sigma x)^{n-1}dm_n=R^{n-2}u_\beta(\sigma)=R^{n-2}u(\sigma).$$
So equality holds. The difference of the integrands is continuous and $\ge0$, and $m_n$ has a positive density on $(0,1)$.
Hence $u(\sigma x)=u_\beta(\sigma x)$ for all $x\in[0,1]$, that is, $b\equiv\beta$ on $(0,\sigma]$.

(b) Now $u(t)^{-2}\ge R^{-2}+\beta t^2$. The right side is positive on $[0,\sigma]$: at $t=\sigma$ it equals
$u(\sigma)^{-2}>0$; if $\beta<0$ it decreases in $t$; if $\beta\ge0$ it is at least $R^{-2}$. So $u\le u_\beta$ on
$[0,\sigma]$, and the same equality argument applies. ∎

**Proof of R3.** Let $b_0=\lim_{s\to0^+}b(s)$.

*$b_0$ finite.* Suppose $b(\sigma_0)>b_0$ for some $\sigma_0$. Extend $b$ continuously to $[0,\sigma_0]$ by $b(0)=b_0$. Its
maximum, which is at least $b(\sigma_0)>b_0$, is attained at some $\sigma\in(0,\sigma_0]$. Lemma 1.1(a) gives
$b\equiv b(\sigma)$ on $(0,\sigma]$, hence $b_0=b(\sigma)>b_0$, a contradiction. The case $b(\sigma_0)<b_0$ is symmetric
(minimum and Lemma 1.1(b)). So $b\equiv b_0$ and $u=u_{b_0}$ on $[0,1]$; then $u(1)=Z$ gives $b_0=Z^{-2}-R^{-2}$. By (F4)
$u=u_E$, the meridians coincide, and $K=E_{R,Z}$.

*$b_0=+\infty$.* Then $b$ attains its infimum over $(0,1]$ at some $\sigma$, and Lemma 1.1(b) gives $b\equiv b(\sigma)$ on
$(0,\sigma]$, contradicting $b\to+\infty$.

*$b_0=-\infty$.* Excluded by (F8), or symmetrically by Lemma 1.1(a). ∎

**Corollary 1.2 (twice differentiable at $(R,0)$).** Suppose that near $(R,0)$ the meridian is the graph $x=X(y)$ with
$X(y)=R-\frac{\kappa_e}2y^2+o(y^2)$; since $X$ is even and concave, this is twice differentiability at $0$. Then
$b(s)\to\kappa_e/R-R^{-2}$, so R3 applies, and a posteriori $\kappa_e=R/Z^2$. The same holds if
$u(s)=R+\frac12u''(0)s^2+o(s^2)$, in which case $b\to-u''(0)/R^3$.

*Proof.* The boundary point in direction $\arccos s$ is $(X(y),y)$ with $y=u(s)s$, so
$u^2(1-s^2)=X(us)^2=R^2-R\kappa_eu^2s^2+o(s^2)$. With $u^2s^2=R^2s^2+o(s^2)$ this gives
$u^2=R^2+R^2(1-R\kappa_e)s^2+o(s^2)$ and $u^{-2}=R^{-2}-R^{-2}(1-R\kappa_e)s^2+o(s^2)$, that is, $b(s)\to\kappa_e/R-R^{-2}$. ∎

**Corollary 1.3 (shape of a hypothetical counterexample).** If a non-ellipsoidal solution with a Radon meridian exists, then
$\liminf_{t\to0}b(t)<b(\sigma)<\limsup_{t\to0}b(t)$ for every $\sigma\in(0,1]$, and $\liminf_{t\to0}b(t)\ge-R^{-2}$.

*Proof.* Suppose $b(\sigma)\ge\limsup_{t\to0}b$. Then $\sup_{(0,\sigma]}b$ is attained in $(0,\sigma]$: if it were approached
only as $t\to0$, it would equal $\limsup_0b\le b(\sigma)$ and so be attained at $\sigma$. Lemma 1.1(a) then makes $b$
constant near $0$, the limit exists, and R3 gives an ellipsoid. The $\liminf$ case is symmetric, and the last claim is
(F8). ∎

**Remark 1.4 (role of $n$).** The strictness in Lemma 1.1 uses only that $m_n$ has a positive density. As $n\downarrow2$,
$m_n\to\delta_1$ and (RE) degenerates to $u=u$. This is consistent with every Radon curve solving the planar problem, as the
paper notes after (`eq:volterra`).

### 1.5 Numerical illustration (`r3_radon_curve.py`, output `r3_radon_curve.txt`)

Take $R=Z=1$; this is no loss, since the Radon property and (BP5) are invariant under $\operatorname{diag}(R,\dots,R,Z)$.
Let $\gamma_1$ be the equatorial arc with support function $h_1(\theta)=1+A\sin^2\theta+B\sin^4\theta$ for
$\theta\in[0,\theta_*]$, where $\theta$ is the normal angle from $e_1$. Put $\gamma_2=\sigma\gamma_1^\circ=\{(\sin\theta,\cos\theta)/h_1(\theta)\}$.
The two arcs join in a $C^1$ way at the self-conjugate point iff $\gamma_1(\theta_*)=(\sin\theta_*,\cos\theta_*)/h_1(\theta_*)$.
These two equations fix $B$ and $\theta_*$ for given $A$, and the union of the reflected arcs is then a Radon curve.
For $A=0.25$ one gets $B=-0.439767719993$ and $\theta_*=0.937552451379$; the curve is convex and differs from the circle by
up to $0.0355$. The radial function was computed by ray/polygon intersection and the support function by maximisation,
independently of the construction. Results:

- planar Radon residual $\max|Hu-1|=2.0\cdot10^{-10}$;
- (BP5) residual $\max_s|H\mathcal{A}_n[u^{n-1}]/C-1|$ = 0.0374, 0.0639, 0.0842, 0.1004, 0.1135, 0.1249 for $n=3,\dots,8$.
  So a non-elliptic Radon meridian does not solve (BP5) for $n\ge3$;
- the sign mechanism of Lemma 1.1, tested *without* assuming (RE): at 322 of the 324 grid points $s\in[0.005,1]$ where $b$
  attains its running maximum, the defect $D_n(s)=\int_0^1u(sx)^{n-1}dm_n-u(s)$ is positive, for each of $n=3,4,6,8$. The two
  exceptions are at $s\le0.0075$, where $|D_n|\approx2\cdot10^{-10}$ is at the discretisation level. Along this curve $b$
  rises from $-1/3$ ($=\kappa_e/R-R^{-2}$ with $\kappa_e=1/(1+2A)$) to $0.105$ and then returns to $b(1)=0$.

---

## 2. R2 — proved

Throughout this section $K$ is an origin-symmetric convex body of revolution satisfying (BP5). The meridian is *not* assumed
to be a Radon curve.

### 2.1 Part (a)

**Theorem R2(a).** Let $n>4$ (in particular any integer $n\ge5$), $p=\frac{n-4}2$, $\mu=\int_0^1g(1-z^2)^pdz$ and
$\mu'=\int_0^1g(1-z^2)^{p-1}dz$. Then:
1. $\mu'<\infty$, and $r_e:=(n-4)R(\mu'/\mu-1)$ satisfies $0<r_e<\infty$;
2. $H$ is $C^1$ near $s=1$, with $H'(1^-)=(n-3)R-(n-4)R\mu'/\mu$;
3. $h(\frac\pi2+\beta)=R\cos\beta+\frac{r_e}2\beta^2+o(\beta^2)$ as $\beta\to0$;
4. the equator is not a ridge: the normal cone at $Re_1$ is the ray $\mathbb{R}_+e_1$;
5. $K$ is strictly convex, by Corollary `cor:rev` of the paper and without the Alfonseca–Kim theorem;
6. if moreover the meridian is twice differentiable at $(R,0)$, its curvature there is $1/r_e$.

*Proof.* (1) Since $p-1>-1$ and $g$ is bounded, $\mu'<\infty$. Also $\mu'-\mu=\int_0^1gz^2(1-z^2)^{p-1}dz>0$ because $g>0$, so
$0<r_e<\infty$.

(2) By (F1), $\mathcal{A}_n[g](s)=c_ns^{3-n}G(s)$ with $G(s)=\int_0^sg(z)(s^2-z^2)^pdz$. Together with (BP5) and $C=Rc_n\mu$,
$$H(s)=R\mu\,\frac{s^{n-3}}{G(s)}\qquad(0<s\le1).\tag{2.1}$$
For $0\le z<s$ we have $(s^2-z^2)^p=\int_z^s2pt(t^2-z^2)^{p-1}dt$ (here $p>0$). Tonelli's theorem (nonnegative integrand)
gives $G(s)=\int_0^s\Gamma(t)dt$ with
$\Gamma(t)=2pt\int_0^tg(z)(t^2-z^2)^{p-1}dz=2pt^{2p}\int_0^1g(tx)(1-x^2)^{p-1}dx$. By dominated convergence ($(1-x^2)^{p-1}$
is integrable) $\Gamma$ is continuous on $[0,1]$. So $G\in C^1[0,1]$, $G(1)=\mu$ and $G'(1)=2p\mu'=(n-4)\mu'$.
Differentiating (2.1) at $s=1$ gives $H'(1^-)=R\,\frac{(n-3)\mu-(n-4)\mu'}{\mu}$.

(3) For small $\beta\ge0$, $h(\frac\pi2-\beta)=H(\cos\beta)=R+H'(1^-)(\cos\beta-1)+o(\beta^2)=R-\frac{H'(1^-)}2\beta^2+o(\beta^2)$.
By the symmetry of $K$ in $e_n^\perp$, $h(\frac\pi2+\beta)=h(\frac\pi2-\beta)$. Subtracting $R\cos\beta=R-\frac R2\beta^2+O(\beta^4)$
leaves the coefficient $\frac12(R-H'(1^-))=\frac12(n-4)R(\mu'/\mu-1)=\frac{r_e}2$.

(4) The normal cone $N$ at $Re_1$ lies in $\operatorname{span}(e_1,e_n)$. As in the proof of Corollary `cor:rev`:
$K\cap e_n^\perp$ is the ball of radius $R$, whose normal cone at $Re_1$ within $e_n^\perp$ is $\mathbb{R}_+e_1$. Also $N$ is
symmetric under $e_n\mapsto-e_n$. If $N$ were not a ray, it would contain $e_1\cos\nu+e_n\sin\nu$ for $|\nu|\le\nu_0$ with
some $\nu_0>0$, and then $h(\frac\pi2+\beta)=R\cos\beta$ for $|\beta|\le\nu_0$ (as in §3.2 of the paper). This contradicts
(3), because $r_e>0$.

(5) Corollary `cor:rev` is proved from Theorem `thm:kink`, Corollary `cor:faces` and the countability of facets, with no use
of [AK15]. It says that every face other than $F(K,\pm e_n)$ is a point, and that $F(K,e_n)$ is not a point iff the equator
is a ridge. By (4) all faces are points. A segment in $\partial K$ would lie in an exposed face, so $K$ is strictly convex.

(6) By (3), $h$ is differentiable at $\pi/2$ with $h'(\pi/2)=0$. By [Sch14, Thm 1.7.2], $h_M'(e_1;\pm e_n)=h_{F(M,e_1)}(\pm e_n)$,
so $F(M,e_1)=\{(R,0)\}$ and Lemma `lem:curv` applies. If $\kappa_e=0$, then $(h(\frac\pi2+\beta)-R\cos\beta)/\beta^2\to\infty$,
contradicting (3). So $\kappa_e>0$ and $\frac1{2\kappa_e}=\frac{r_e}2$. ∎

**Remarks.** (1) *The limit $n\downarrow4$.* The measures $2p(1-z^2)^{p-1}dz$ on $[0,1]$ have total mass
$\Gamma(\frac12)\Gamma(p+1)/\Gamma(p+\frac12)\to1$ and concentrate at $z=1$. So $(n-4)\mu'\to g(1)=Z^3$ and
$\mu\to\int_0^1g=ZR^2$ (Lemma `lem:R4`), and $r_e\to Z^2/R$, the value that is forced in $\mathbb{R}^4$ (Theorem C(a)). For
$n>4$, $r_e$ depends on the global ratio $\mu'/\mu$; this is where the free jet parameter of R5 comes from.
(2) Theorem B of the paper uses [AK15] only to exclude a ridge. By (4)–(5) this use can be avoided for every $n\ge5$; for
$n=4$, Lemma `lem:R4` of the paper already does so. For $n=3$ the question stays open (part (a) needs $p>0$).

### 2.2 Part (b)

**Theorem R2(b).** Let $n\ge3$, and suppose the meridian is twice differentiable at $(R,0)$ and at $(0,Z)$:
$X(y)=R-\frac{\kappa_e}2y^2+o(y^2)$ and $Y(x)=Z-\frac{\kappa_p}2x^2+o(x^2)$ with $\kappa_e,\kappa_p\ge0$. Then
$\kappa_e,\kappa_p>0$, and $r_er_p=RZ$ for $r_e=1/\kappa_e$, $r_p=1/\kappa_p$.

*Proof.* *Step 1 (from the equator to the polar support function; uses only the hypothesis at $(R,0)$).* As in Corollary
1.2, $u(z)^2=R^2(1+(1-R\kappa_e)z^2)+o(z^2)$, so $g(z)=R^{n-1}\big(1+\frac{n-1}2(1-R\kappa_e)z^2\big)+o(z^2)$. Now
$\int_0^1x^2dm_n=\frac{B(3/2,\,p+1)}{B(1/2,\,p+1)}=\frac1{2p+3}=\frac1{n-1}$, so by (F1)
$\mathcal{A}_n[g](s)=\kappa_{n-1}R^{n-1}\big(1+\frac12(1-R\kappa_e)s^2\big)+o(s^2)$. By (BP5) and (F2),
$$H(s)=Z\big(1-\tfrac12(1-R\kappa_e)s^2\big)+o(s^2),\qquad h(\alpha)=Z\cos\alpha+\tfrac12RZ\kappa_e\,\alpha^2+o(\alpha^2).\tag{2.2}$$
*Step 2 (the polar face is a point).* By (2.2), $h'(0^+)=0$. Since $h'(0^+)=\max\{x:(x,Z)\in F(M,e_n)\}$ [Sch14, Thm 1.7.2]
and $F(M,e_n)$ is symmetric, $F(M,e_n)=\{(0,Z)\}$.
*Step 3.* Apply Lemma `lem:curv` at $(0,Z)$, after a rotation by $\pi/2$; its hypothesis "the only point with that outer
normal" is Step 2. If $\kappa_p=0$, then $(h(\alpha)-Z\cos\alpha)/\alpha^2\to\infty$, contradicting (2.2). So $\kappa_p>0$ and
$\frac1{2\kappa_p}=\frac12RZ\kappa_e$, that is, $r_p=RZ\kappa_e$. As $r_p\in(0,\infty)$, $\kappa_e>0$ and $r_er_p=RZ$. ∎

For $n\ge5$, parts (a)(6) and (b) combine to $r_p=RZ/r_e=Z/\big((n-4)(\mu'/\mu-1)\big)$.

### 2.3 Part (c)

The ellipse value of the equatorial curvature radius is $Z^2/R$ (F4). By (a), for $n>4$:
$r_e=Z^2/R\iff(n-4)R(\mu'/\mu-1)=Z^2/R\iff\mu'/\mu=1+\frac{Z^2}{(n-4)R^2}$, as stated.

*Independent check on $E_{R,Z}$.* $E_{R,Z}$ satisfies (BP5) by (F6), so (a) must give $Z^2/R$. Directly: with
$\gamma=R^2/Z^2-1$, L1 gives $\mu=R^{n-1}N_{(n)}(1+\gamma)^{-1/2}$. For $\mu'$ use
$\int_0^1(1+\gamma x^2)^{-a}(1-x^2)^cdx=\frac12B(\frac12,c+1)\,{}_2F_1(a,\frac12;c+\frac32;-\gamma)$ with $a=\frac{n-1}2$,
$c=p-1$, $c+\frac32=a-1$, and ${}_2F_1(a,\frac12;a-1;z)=(1-z)^{-3/2}\big(1-z+\frac{z}{2(a-1)}\big)$ (from
$\frac{d}{dz}[z^{a-1}(1-z)^{-1/2}]=(a-1)z^{a-2}\,{}_2F_1(a,\frac12;a-1;z)$). This gives
$\mu'=R^{n-1}\frac12B(\frac12,p)(1+\gamma)^{-3/2}\big(1+\gamma\frac{n-4}{n-3}\big)$. Since $B(\frac12,p)/B(\frac12,p+1)=\frac{n-3}{n-4}$,
we get $\frac{\mu'}{\mu}-1=\frac1{(n-4)(1+\gamma)}=\frac{Z^2}{(n-4)R^2}$, as it must be. Numerically (30 digits),
$r_e=Z^2/R$ to all digits for $n=5,\dots,14$ and three pairs $(R,Z)$ (`r2_r3_numerics.txt` §3).

For $n=6$ ($p=1$): $\mu=\int_0^1g(1-z^2)=\frac23ZR^4$ by (F2), $\mu'=\int_0^1g$, and the condition reads
$\int_0^1g=\frac23ZR^4+\frac13Z^3R^2$, which is $\int_0^1g=1$ for $R=Z=1$.

---

## 3. R1 — proved

Let $n=2k+2$ with $k\ge1$, so $p=k-1$. Write $t=s^2$, $I_k(s)=\int_0^sg(z)(s^2-z^2)^{k-1}dz$ (so
$\mathcal{A}_n[g](s)=c_ns^{1-2k}I_k(s)$), $D_k=\frac{d}{ds}\big(\frac1{2s}\frac{d}{ds}\big)^{k-1}=2s\big(\frac{d}{dt}\big)^k$,
and $\delta=t\frac{d}{dt}=\frac s2\frac{d}{ds}$.

**Lemma 3.1.**
(a) For continuous $g$ and $j\ge1$, $\frac1{2s}\frac{d}{ds}\int_0^sg(z)(s^2-z^2)^jdz=j\int_0^sg(z)(s^2-z^2)^{j-1}dz$. Hence
$(\frac{d}{dt})^{k-1}I_k=(k-1)!\int_0^{\sqrt t}g$, $D_kI_k=(k-1)!\,g$ on $(0,1]$, $I_k\in C^k(0,1]$, and
$(\frac{d}{dt})^kI_k=(k-1)!\,g(\sqrt t)/(2\sqrt t)$.
(b) For $F\in C^k(0,1]$, $D_k[s^{2k-1}F]=2P_k(\delta)F$ with $P_k(x)=\prod_{i=1}^k(x+i-\frac12)=(x+\frac12)_k$.
(c) The kernel of $D_k$ on $C^k(0,1]$ is $\{q(s^2):q\in\mathbb{R}[t],\ \deg q<k\}$.

*Proof.* (a) Leibniz's rule (the boundary term vanishes for $j\ge1$), iterated. (b) We have
$t^k(\frac{d}{dt})^k=\delta(\delta-1)\cdots(\delta-k+1)$ and $\delta t^a=t^a(\delta+a)$, so
$(\frac{d}{dt})^k[t^{k-\frac12}F]=t^{-\frac12}\prod_{j=0}^{k-1}(\delta+k-\frac12-j)F$; also $D_k=2t^{1/2}(\frac{d}{dt})^k$.
(c) $D_kf=0$ iff $(\frac{d}{dt})^kf=0$ on $(0,1]$. ∎

All three identities were also checked by computer algebra: (a) for a generic $g$ of degree 6 and $k\le6$, and (b) for a
generic $F$ and $k\le7$ (`r1_euler.txt` (a), (b)).

**Theorem R1.** An origin-symmetric convex body of revolution $K\subset\mathbb{R}^{2k+2}$ satisfies (BP5) with constant $C$
iff $1/H\in C^k(0,1]$ and
$$(k-1)!\,g=2C'\,P_k(\delta)\Big[\frac1H\Big]\quad\text{on }(0,1],\qquad C'=\frac C{c_n}.\tag{3.1}$$
Necessarily $C'=N_kZR^{n-1}=R\int_0^1g(z)(1-z^2)^{k-1}dz$, where
$N_k=\int_0^1(1-x^2)^{k-1}dx=\frac{(2k-2)!!}{(2k-1)!!}=\frac{2^{k-1}(k-1)!}{(2k-1)!!}$. For a solution, $H\in C^k(0,1]$ and
$H^{(k)}$ is locally Lipschitz on $(0,1)$.

*Proof.* (⇒) (BP5) and (F1) give $I_k(s)=C's^{2k-1}/H(s)$ on $(0,1]$. By Lemma 3.1(a) the left side is in $C^k(0,1]$, so
$1/H=C'^{-1}s^{1-2k}I_k\in C^k(0,1]$, and $H\in C^k(0,1]$ because $I_k>0$. Applying $D_k$ and Lemma 3.1(a), (b) gives (3.1).
The local Lipschitz property of $H^{(k)}$ follows from $(\frac{d}{dt})^kI_k=(k-1)!\,g(\sqrt t)/(2\sqrt t)$ and the Lipschitz
continuity of $u$ on $[0,1-\epsilon]$.

(⇐) If (3.1) holds, then $D_k[I_k-C's^{2k-1}/H]=0$ by Lemma 3.1(a), (b), so $I_k-C's^{2k-1}/H=q(s^2)$ with $\deg q<k$
(Lemma 3.1(c)). Both terms on the left are $O(s^{2k-1})=O(t^{k-\frac12})$ as $t\to0$ ($g$ is bounded and $H$ is bounded below
by a positive constant), and a polynomial of degree at most $k-1$ that is $O(t^{k-1/2})$ vanishes. So $H\mathcal{A}_n[g]=C$
on $(0,1]$, and at $s=0$ by continuity.

*Constants.* $C'=N_kZR^{n-1}$ follows from (F2) and $c_nN_k=\kappa_{n-1}$ (F1). $N_k$ is the Wallis integral:
$N_k=\frac{2k-2}{2k-1}N_{k-1}$ and $N_1=1$. ∎

*Equivalent normalisations.* With $\vartheta=s\frac{d}{ds}=2\delta$, $2P_k(\delta)=2^{1-k}\prod_{i=1}^k(\vartheta+2i-1)$, so
(3.1) reads $(k-1)!\,g=2^{1-k}C'\prod_{i=1}^k(\vartheta+2i-1)[1/H]$. By Lemma 3.1(b), (3.1) is the paper's Lemma `lem:even`,
$\rho^{n-1}=\frac{C}{c_n(k-1)!}D_k[s^{n-3}/H]$. For $k=1$ it is $g=C'(s/H)'$ with $C'=ZR^3$, i.e. the paper's (`eq:R4`)
differentiated.

*Check on ellipsoids* (`r1_euler.txt` (c)). With $1/H_E=(Z^2+(R^2-Z^2)s^2)^{-1/2}$ and $g_E=u_E^{2k+1}$, (3.1) with
$C'=N_kZR^{n-1}$ holds identically for $k=1,\dots,12$ (exact rational-function computation).

---

## 4. R4 — proved for $2\le k\le11$ (also for $k=1$ and $12\le k\le64$)

**Theorem R4.** Let $n=2k+2$ with $1\le k\le64$, and let $K\subset\mathbb{R}^n$ be an origin-symmetric convex body of
revolution satisfying (BP5) whose meridian is a Radon curve. Then $K=E_{R,Z}$. No regularity is assumed.

The proof has six parts: reduction to an autonomous ODE (4.1); location of the roots (4.2); convergence of the phase point
(4.3); the stable-manifold argument for $2\le k\le11$ (4.4); the Perron argument for $k\le64$ (4.5); and the elementary case
$k=1$ (4.6).

### 4.1 Reduction to an autonomous ODE

Put $w=u/R$. (RE) reads $\frac1{N_k}\int_0^1w(sx)^{2k+1}(1-x^2)^{k-1}dx=w(s)$, that is,
$I_k[w^{2k+1}](s)=N_ks^{2k-1}w(s)$. By Lemma 3.1, $w\in C^k(0,1]$, and applying $D_k$ gives
$$P_k(\delta)w=(\tfrac12)_k\,w^{2k+1}\quad\text{on }(0,1],\qquad\text{since}\quad\frac{(k-1)!}{2N_k}=\frac{(2k-1)!!}{2^k}=(\tfrac12)_k.\tag{4.1}$$
With $\tau=-\log s^2\in[0,\infty)$ we have $\delta=-\frac{d}{d\tau}$, and (4.1) becomes the autonomous equation
$\prod_{i=1}^k(i-\frac12-\frac{d}{d\tau})w=(\frac12)_kw^{2k+1}$ of order $k$, with leading coefficient $(-1)^k$. Moreover
$w\to1$ as $\tau\to\infty$, and $w\equiv1$ is an equilibrium. The explicit functions $w_\beta(\tau)=(1+\beta e^{-\tau})^{-1/2}$
(that is, $u_b/R$ with $\beta=bR^2$) solve (4.1) on $\{1+\beta e^{-\tau}>0\}$ for every $\beta\in\mathbb{R}$: by (0.1) they
solve (RE), hence (4.1). This was also checked symbolically for $k\le12$ (`r1_euler.txt` (e)).

*Linearisation at $1$.* With $v=w-1$, $\prod(i-\frac12-\frac{d}{d\tau})v=(2k+1)(\frac12)_kv+O(v^2)$. For $v=e^{\lambda\tau}$
and $\lambda=-\nu/2$ the characteristic equation is
$$Q_k(\nu):=\prod_{j=0}^{k-1}(\nu+2j+1)-(2k+1)!!=0,\tag{4.2}$$
because $\prod_{i=1}^k(\frac\nu2+i-\frac12)=2^{-k}\prod_{j=0}^{k-1}(\nu+2j+1)$ and $2^k(2k+1)(\frac12)_k=(2k+1)!!$. This is the
characteristic polynomial of the statement. The root $\nu=2$ ($\lambda=-1$) corresponds to $s^2$, the direction of the family
$w_\beta$.

### 4.2 Location of the roots

- **(R-i)** $Q_k(2)=\prod_{j=0}^{k-1}(2j+3)-(2k+1)!!=0$ and $Q_k'(2)=\sum_j\prod_{i\ne j}(2i+3)>0$, so $\nu=2$ is a simple root.
- **(R-ii)** If $Q_k(\nu)=0$ and $\operatorname{Re}\nu\ge2$, then $|\nu+2j+1|\ge\operatorname{Re}\nu+2j+1\ge2j+3$ for every $j$,
  so $|\prod(\nu+2j+1)|\ge(2k+1)!!$, with equality only if all these inequalities are equalities, i.e. $\nu$ is real and
  equal to $2$. Hence $\operatorname{Re}\nu\le2$, with equality only at $\nu=2$, as stated.
- **(R-iii)** On $(-1,\infty)$ the product $\prod(\nu+2j+1)$ increases strictly from $0$ to $\infty$, so $\nu=2$ is the only
  real root greater than $-1$.
- **(R-iv)** Exact computation for $S_k=Q_k/(\nu-2)$ and all $k\le64$ (`r4_roots.py`, rational arithmetic). The Routh array
  never has a zero pivot, so the number of sign changes in its first column equals the number of roots with
  $\operatorname{Re}\nu>0$, and there are no roots on $i\mathbb{R}$. Independently,
  $\gcd(\operatorname{Re}S_k(i\omega),\operatorname{Im}S_k(i\omega))=1$ over $\mathbb{Q}$ (no imaginary roots) and
  $\gcd(Q_k,Q_k')=1$ (all roots simple). Numerical roots to 60 digits agree with every count.

| $k$ ($n$) | roots of $S_k$ with $\operatorname{Re}\nu>0$ | largest $\operatorname{Re}\nu$ among the roots $\ne2$ |
|---|---|---|
| 2 (6) | 0 | −6 |
| 3 (8) | 0 | −5.5 |
| 4 (10) | 0 | −4 |
| 5 (12) | 0 | −2.8506 |
| 6 (14) | 0 | −2.0321 |
| 7 (16) | 0 | −1.4388 |
| 8 (18) | 0 | −0.99551 |
| 9 (20) | 0 | −0.65443 |
| 10 (22) | 0 | −0.38509 |
| 11 (24) | 0 | −0.16764 |
| 12 (26) | 2 | +0.011265 |
| 13–55 (28–112) | 2 | increasing; 1.4544 at $k=55$ |
| 56–64 (114–130) | 4 | increasing; 1.5100 at $k=64$ |

Closed forms: $Q_2=(\nu-2)(\nu+6)$. $Q_3=(\nu-2)(\nu^2+11\nu+45)$, so the other roots are $\frac{-11\pm i\sqrt{59}}2$. For
$Q_4$, put $m=\nu+4$: $(m^2-1)(m^2-9)-945=(m^2-36)(m^2+26)$, so the roots are $2,\,-10,\,-4\pm i\sqrt{26}$.

In terms of $\lambda=-\nu/2$: for $2\le k\le11$ the linearisation has the single eigenvalue $\lambda=-1$ with negative real
part, and $k-1$ eigenvalues with $\operatorname{Re}\lambda>0$. For $12\le k\le64$ it has in addition 2 or 4 non-real
eigenvalues with $-1<\operatorname{Re}\lambda<0$. For every $k\le64$ no eigenvalue lies on $i\mathbb{R}$.

### 4.3 The phase point tends to the equilibrium

**Lemma 4.3.** $\delta^jw(s)\to0$ as $s\to0^+$ for $1\le j\le k-1$. Hence $Y(\tau):=(w-1,\dot w,\dots,w^{(k-1)})(\tau)\to0$
as $\tau\to\infty$ (dot $=d/d\tau=-\delta$).

*Proof.* Let $G_w=w^{2k+1}$, which is continuous on $[0,1]$ with $G_w(0)=1$. For $W\in C^1[0,1]$ put
$J_W(s)=\int_0^1G_w(sx)W(x)dx=s^{-1}\int_0^sG_w(z)W(z/s)dz$. Differentiating,
$$\delta J_W=\int_0^1G_w(sx)\Big(-\partial_x\frac{xW(x)}2\Big)dx+\tfrac12G_w(s)W(1).$$
Let $W_0=(1-x^2)^{k-1}/N_k$ and $W_j=-\partial_x(\frac x2W_{j-1})$. Then $W_j$ has a zero of order $k-1-j$ at $x=1$, so
$W_j(1)=0$ for $j\le k-2$. By (RE), $w=J_{W_0}$, and therefore $\delta^jw=J_{W_j}$ for $j\le k-1$. As $s\to0$,
$J_{W_j}(s)\to G_w(0)\int_0^1W_j=-\frac12W_{j-1}(1)=0$ for $1\le j\le k-1$. ∎

### 4.4 Stable-manifold argument ($2\le k\le11$)

*Cited theorem* (Coddington–Levinson, Ch. 13, §4). Consider $x'=Ax+f(t,x)$ (their (4.1)) under the following assumptions:
$f$ is continuous in $(t,x)$ for small $|x|$ and $t\ge0$; for every $\varepsilon>0$ there are $\delta,T$ such that
$|f(t,\tilde x)-f(t,x)|\le\varepsilon|\tilde x-x|$ for $|x|,|\tilde x|\le\delta$ and $t\ge T$ (their (4.2); it suffices that
$f_x$ exists and $f_x=o(1)$ as $|x|\to0$, uniformly in $t$); $f(t,0)=0$; $A$ and $f$ are real.

**Theorem 4.1** (p. 330). If $k'$ characteristic roots of $A$ have negative real parts and the other $n'-k'$ have positive
real parts, then for any large $t_0$ there is a real $k'$-dimensional manifold $S$ containing the origin such that every
solution with $\varphi(t_0)\in S$ satisfies $\varphi(t)\to0$ as $t\to\infty$. Moreover there is an $\eta$ such that no
solution that is near the origin but not on $S$ at $t=t_0$ can satisfy $|\varphi(t)|\le\eta$ for all $t\ge t_0$. More
precisely, there is a real nonsingular $P$ with $PAP^{-1}=\operatorname{diag}(B_1,B_2)$, where $B_1$ carries the roots with
negative real parts, such that in the coordinates $y=Px$ the manifold is the graph $y_j=\psi_j(y_1,\dots,y_{k'})$, $j>k'$, of
continuous functions defined for small $|y_i|$. From the proof (pp. 331–333): the solutions starting on $S$ are the solutions
$\theta(t,a)$ of their integral equation (4.11); they satisfy $|\theta(t,a)|<2K|a|e^{-\alpha(t-t_0)}$ with $\alpha>0$ (their
(4.12)); and every solution with $|p(t_0)|$ small and $|p(t)|\le\delta$ for $t\ge t_0$ is one of them.

For autonomous $f$, (4.2) holds with $T=0$, and the integral equation is invariant under $(t,t_0)\mapsto(t+c,t_0+c)$. Hence
$S$, $\eta$ and all constants are independent of $t_0$.

*Application.* Write (4.1) as $\dot Y=AY+f(Y)$, where $A$ is the companion matrix of the linearisation and
$f(Y)=(0,\dots,0,F(Y_1))$ with $F(v)=(-1)^k(\frac12)_k\big[(1+v)^{2k+1}-1-(2k+1)v\big]$, a polynomial with $F(0)=F'(0)=0$.
All hypotheses hold. By 4.2, for $2\le k\le11$ we have $k'=1$, so $S$ is a curve: a graph over the coordinate $y_1=\ell(Y)$
along the eigenvector $v_s=(1,-1,1,\dots)$ of $\lambda=-1$, where $\ell$ is the corresponding spectral coordinate and
$\ell(v_s)\ne0$.

1. *The explicit curve is the stable manifold.* Let $Y_\beta=(w_\beta-1,\dot w_\beta,\dots)(0)$. Since
   $\partial_\beta Y_\beta|_{\beta=0}=-\frac12v_s$, the map $\beta\mapsto\ell(Y_\beta)$ has a nonzero derivative at $0$, so
   for small $\beta_1>0$ the image of $(-\beta_1,\beta_1)$ contains an interval $(-c_1,c_1)$. Also $|Y_\beta(\tau)|\le C|\beta|e^{-\tau}$,
   so choose $\beta_1$ such that the phase points of $w_\beta$ stay below $\min(\eta,\delta)$ for all $\tau\ge0$ when
   $|\beta|<\beta_1$. For such $\beta$, the time-shifted solution $\tau\mapsto w_\beta(\tau-\tau_0)$ takes the value $Y_\beta$
   at $\tau_0$ and stays within $\eta$ afterwards, so $Y_\beta\in S$.
2. *The solution lies on $S$.* By Lemma 4.3, choose $\tau_0$ such that $|Y(\tau)|\le\eta$ for $\tau\ge\tau_0$, $|Y(\tau_0)|$
   is as small as needed, and $|\ell(Y(\tau_0))|<c_1$. Then $Y(\tau_0)\in S$.
3. *Identification.* $S$ is a graph over $y_1$, so $Y(\tau_0)$ is the only point of $S$ with $y_1=\ell(Y(\tau_0))$. By step 1
   this point is $Y_\beta$ for some $|\beta|<\beta_1$. By uniqueness for the (polynomial) ODE,
   $w(\tau)=w_\beta(\tau-\tau_0)=w_{\beta'}(\tau)$ with $\beta'=\beta e^{\tau_0}$, on the common interval of existence. If
   $1+\beta'\le0$, then $w_{\beta'}$ blows up at $\tau_1=\log(-\beta')\in[0,\tau_0)$, whereas $w$ is bounded on $[0,\tau_0]$;
   this is impossible. So $w=w_{\beta'}$ on $[0,\infty)$, i.e. $u=u_b$ on $(0,1]$ with $b=\beta'/R^2$. Finally $u(1)=Z$ gives
   $b=Z^{-2}-R^{-2}$, so $K=E_{R,Z}$. ∎ (case $2\le k\le11$)

This argument uses neither (F8) nor R3.

### 4.5 Perron argument ($12\le k\le64$; it also covers $2\le k\le11$)

This argument uses only the hyperbolicity of the equilibrium (no roots of $Q_k$ on $i\mathbb{R}$, true for $k\le64$ by
(R-iv)), facts (R-i)–(R-iii), the bound (F8), and R3.

*Step 1 (exponential decay).* As in 4.4(2), $Y(\tau_0)\in S$, where now $\dim S=1+m$ with $m\in\{2,4\}$. So
$Y(\tau)=\theta(\tau,a)$, and by (4.12) $|Y(\tau)|\le2K|a|e^{-\alpha(\tau-\tau_0)}$. If $Y\equiv0$ on $[\tau_0,\infty)$, then
by uniqueness $w\equiv1$ on $[0,\infty)$, $b\equiv0$, and R3 applies. Otherwise $Y$ never vanishes, and
$\frac{d}{d\tau}|Y|\ge-L|Y|$ near $0$ ($L$ a Lipschitz constant of the vector field). Hence
$b_*:=\limsup_{\tau\to\infty}\tau^{-1}\log|Y(\tau)|\in[-L,-\alpha]$.

*Step 2 (Perron; Coddington–Levinson, Theorem 4.3, p. 335).* Hypotheses: $\limsup_{t\to\infty}\frac{\log|\varphi(t)|}{t}=b<0$
(their (4.18)); for every $\varepsilon>0$ there are $\delta,T$ with $|f(t,x)|\le\varepsilon|x|$ for $|x|<\delta$, $t\ge T$
(here $|f(Y)|=O(|Y|^2)$); $k'$ characteristic roots have negative real parts $\mu_1\le\dots\le\mu_{k'}<0$ and the others have
nonnegative real parts. Conclusion: $b=\mu_j$ for some $j\le k'$, or $\varphi\equiv0$. Combined with (R-ii) and (R-iii), this
gives
$b_*\in\{-1\}\cup\{-\frac12\operatorname{Re}\nu:\ Q_k(\nu)=0,\ \nu\notin\mathbb{R},\ 0<\operatorname{Re}\nu<2\}$.

*Step 3 (leading term).* Let $E_0$ be the sum of the eigenspaces of $A$ for eigenvalues with real part $b_*$, and $E_\pm$ the
sums for real parts above and below $b_*$; write $\Pi_0,\Pi_\pm$ for the spectral projections (all eigenvalues are simple).
For small $\varepsilon>0$, $|Y(\tau)|\le C_\varepsilon e^{(b_*+\varepsilon)\tau}$ and $|f(Y)|\le Ce^{2(b_*+\varepsilon)\tau}$.
Variation of constants gives:
- $\Pi_+Y(\tau)=-\int_\tau^\infty e^{A(\tau-\sigma)}\Pi_+f\,d\sigma=O(e^{2(b_*+\varepsilon)\tau})$ (the boundary term at
  $\infty$ vanishes once $\varepsilon$ is smaller than the gap above $b_*$);
- $\Pi_-Y(\tau)=O\big(e^{\max(b_*-\gamma,\ 2b_*+2\varepsilon)\tau}\big)$, where $b_*-\gamma$ is the largest real part below
  $b_*$;
- $\Pi_0Y(\tau)=e^{A\tau}c+O(e^{(2b_*+2\varepsilon)\tau})$ with $c=\Pi_0Y(0)+\int_0^\infty e^{-A\sigma}\Pi_0f\,d\sigma$.

Hence $Y(\tau)=e^{A\tau}c+O(e^{(b_*-\eta)\tau})$ for some $\eta>0$, and $c\ne0$ by the definition of $b_*$.

*Step 4 ($b_*>-1$ is impossible).* In this case $E_0$ consists of non-real eigenvalues $b_*\pm i\omega_j$ with distinct
$\omega_j>0$. Companion eigenvectors have the form $(1,\lambda,\dots,\lambda^{k-1})$, so the first component is
$w-1=e^{b_*\tau}T(\tau)+O(e^{(b_*-\eta)\tau})$ with $T(\tau)=\sum_j(\alpha_je^{i\omega_j\tau}+\bar\alpha_je^{-i\omega_j\tau})\not\equiv0$.
$T$ has mean $0$ and mean square $2\sum|\alpha_j|^2>0$, so $\limsup_{\tau\to\infty}T>0$. (Otherwise $T\le\varepsilon'$
eventually for every $\varepsilon'>0$; then the mean of $|T|=2T^+-T$ would vanish, and so would the mean of
$T^2\le\|T\|_\infty|T|$.) Hence $w-1\ge c'e^{b_*\tau}$ with $c'>0$ along a sequence $\tau\to\infty$. But (F8) gives
$w=u/R\le(1-s^2)^{-1/2}\le1+s^2=1+e^{-\tau}$ for $s^2\le\frac12$, and $b_*>-1$. Contradiction.

*Step 5 ($b_*=-1$).* By (R-ii) the only eigenvalue with real part $-1$ is the simple eigenvalue $\lambda=-1$. So
$w-1=c_1e^{-\tau}+O(e^{-(1+\eta)\tau})$, i.e. $w(s)=1+c_1s^2+O(s^{2+2\eta})$, and $R^2b(s)=(w^{-2}-1)/s^2\to-2c_1$. The limit
exists, and R3 gives $K=E_{R,Z}$. ∎

The same five steps prove R4 for every even $n$ for which $Q_k$ has no purely imaginary root. This was verified exactly for
$k\le64$ and not attempted beyond.

### 4.6 The case $k=1$ ($n=4$)

Here (4.1) is $\frac s2w'+\frac12w=\frac12w^3$, i.e. $s\,(w^{-2})'=2(w^{-2}-1)$. So $w^{-2}=1+\beta s^2$: every solution of
(RE) is some $u_b$, and $u(1)=Z$ gives $E_{R,Z}$. This is the paper's Theorem C(e).

### 4.7 Numerical evidence (`r4_ode_numerics.py`, output `r4_ode_numerics.txt`)

(a) For $k=2$, shooting for the stable manifold at $\tau=0$ (bisection on the escape direction) reproduces the explicit value
$w_\beta'(0)=\frac\beta2(1+\beta)^{-3/2}$ for $\beta\in\{-0.6,-0.3,0.4,1.5,4\}$, with errors at most $9\cdot10^{-14}$.
(b) For $k=2,3,4$, integrating backward in $\tau$ from $1\pm10^{-7}v_s$ until $|w-1|\approx0.1$, the orbit stays on the
curve $\{(w_\beta,\dot w_\beta,\dots)\}$ to within $1.1\cdot10^{-13}$.

---

## 5. R5 — verified (true)

### 5.1 The formal problem

Let $n=2k+2$. A *formal jet over $(R,Z)$* consists of:
- even formal series $X(y)=R+\sum_{j\ge1}a_jy^{2j}$ (near the equator $\partial M$ is $x=X(y)$) and
  $Y(x)=Z+\sum_{j\ge1}b_jx^{2j}$ (near the pole it is $y=Y(x)$), with $a_1<0$ and $b_1<0$;
- reals $\mu_0,\mu_2,\dots,\mu_{2k-2}$, standing for the moments $\int_0^1z^{2i}g(z)dz$;

such that the two relations (i), (ii) below hold identically.

From $X$ one obtains formal series for: $u(z)$, from $u\sqrt{1-z^2}=X(uz)$; $g=u^{2k+1}$; and the support function
$\tilde H(w)$ at the normal $(\sqrt{1-w^2},w)$, i.e. the maximum of $X(y)\sqrt{1-w^2}+yw$. From $Y$ one obtains: $\rho(v)$,
from $\rho\sqrt{1-v^2}=Y(\rho v)$; $\tilde g(v)=\rho^{2k+1}/\sqrt{1-v^2}$; and the polar support function $H(s)$ at the normal
$(s,\sqrt{1-s^2})$. Let $B_j=\int_0^1x^{2j}(1-x^2)^{k-1}dx$, $c_j=\int_0^1t^{2j+1}(t^2-1)^{k-1}dt$ and $C'=N_kZR^{2k+1}$. The
relations are:

- (i) (the end $s\to0$): $\Phi(s)H(s)=C'$, where $\Phi(s)=\sum_jB_j[g]_{2j}s^{2j}$;
- (ii) (the end $s=\sqrt{1-w^2}\to1$):
  $\displaystyle\sum_{i=0}^{k-1}\binom{k-1}i(-1)^i(1-w^2)^{k-1-i}\mu_{2i}-\sum_jc_j[\tilde g]_{2j}w^{2j+2k}=\frac{C'(1-w^2)^{k-1/2}}{\tilde H(w)}$.

*Derivation.* By R1, (BP5) is $I_k(s)=C's^{2k-1}/H(s)$. Relation (i) is this identity divided by $s^{2k-1}$, using
$I_k(s)=s^{2k-1}\int_0^1g(sx)(1-x^2)^{k-1}dx$. For (ii), split
$I_k(s)=\int_0^1g(z)(s^2-z^2)^{k-1}dz-\int_s^1g(z)(s^2-z^2)^{k-1}dz$ and expand the first integral. In the second substitute
$z=\sqrt{1-v^2}$ ($v$ is the sine of the angle from the axis), so that $s^2-z^2=v^2-w^2$ and $dz=-v\,dv/\sqrt{1-v^2}$; this
gives $\int_0^w\tilde g(v)\,v\,(v^2-w^2)^{k-1}dv=\sum_jc_j[\tilde g]_{2j}w^{2j+2k}$. Finally $H(\sqrt{1-w^2})=\tilde H(w)$.

Every solution whose meridian is $C^\infty$ near $(R,0)$ and $(0,Z)$ yields a formal jet: its Taylor series together with its
moments, and $a_1,b_1<0$ by R2(b). For $k=1$ this is the system of the paper's Lemma `lem:relations`, up to the variable
$w=\sin\beta$.

### 5.2 Triangular structure

**Lemma 5.1.** For $m\ge1$:
- $[g]_{2m}=(2k+1)R^{2k+2m}a_m+(\text{terms in }a_1,\dots,a_{m-1})$;
- $[\tilde g]_{2m}=(2k+1)Z^{2k+2m}b_m+(\text{terms in }b_1,\dots,b_{m-1})$.

For $m\ge2$:
- $[\tilde H]_{2m}=r_e^{2m}a_m+(\text{terms in }a_{<m})$;
- $[H]_{2m}=r_p^{2m}b_m+(\text{terms in }b_{<m})$,

where $r_e=-1/(2a_1)$ and $r_p=-1/(2b_1)$. Also $[\tilde H]_2=\frac12(r_e-R)$ and $[H]_2=\frac12(r_p-Z)$.

*Proof.* As in the paper's Lemma `lem:triangular`: the implicit function theorem for the radial functions, and the envelope
theorem $\partial\tilde H/\partial a_m=y(w)^{2m}\sqrt{1-w^2}$ with maximiser $y(w)=r_ew+O(w^3)$, with the exponent $2k+1$ in
place of $3$. Using the variables $w=\sin\beta$ and $s=\sin\alpha$ instead of the angles changes only lower-order terms. The
factor $(1-v^2)^{-1/2}$ in $\tilde g$ involves no coefficient. ∎

**Theorem R5.** For $k\ge2$, the map sending a formal jet to $(a_1,\dots,a_{k-1})$ is a bijection from the set of formal jets
over $(R,Z)$ onto $\{a_1<0\}\times\mathbb{R}^{k-2}$. So for $n=6$ the formal jet space over $(R,Z)$ is the half-line
$\{a_1<0\}$, and for $k=1$ it is a single point, the ellipse (the paper's Theorem C(c)). The ellipsoid $E_{R,Z}$ is the point
whose $a_j$ are the Taylor coefficients of $R\sqrt{1-y^2/Z^2}$, e.g. $a_1=-\frac R{2Z^2}$ and $a_2=-\frac R{8Z^4}$.

*Proof.* The coefficient of order $2m\ge2$ in (i) is $\sum_{j=0}^mB_j[g]_{2j}[H]_{2m-2j}=0$. In (ii) the polynomial part has
degree $k-1$ in $w^2$, and the $\tilde g$-sum starts at $w^{2k}$. By Lemma 5.1:
- (ii)$_0,\dots,$(ii)$_{k-1}$ involve $a_1,\dots,a_{k-1}$ (through $\tilde H$) and the moments. The map from
  $(\mu_0,\dots,\mu_{2k-2})$ to the coefficients of $\sum_i\binom{k-1}i(-1)^i(1-w^2)^{k-1-i}\mu_{2i}$ is triangular, with
  diagonal entries $\pm\binom{k-1}i\ne0$. So these $k$ equations determine the $k$ moments from $a_1,\dots,a_{k-1}$.
- (i)$_1$, namely $\frac12N_kR^{2k+1}(r_p-Z)+B_1[g]_2Z=0$, determines $r_p$, hence $b_1$, from $a_1$. This is R2(b):
  $r_er_p=RZ$.
- (i)$_m$ for $m\ge2$ is affine in $b_m$ with slope $N_kR^{2k+1}r_p^{2m}\ne0$; its other unknowns are $a_{\le m}$ and
  $b_{<m}$. It determines $b_m$.
- (ii)$_m$ for $m\ge k$ involves $a_{\le m}$ and $[\tilde g]_{2(m-k)}$ (hence $b_{\le m-k}$), and is affine in $a_m$ with
  slope $C'r_e^{2m}/R^2\ne0$. It determines $a_m$.

Solve in this order: first the moments; then, for $m=1,\dots,k-1$, $b_m$ from (i)$_m$; then, for each $m\ge k$, $a_m$ from
(ii)$_m$ and $b_m$ from (i)$_m$. Every equation is used exactly once, and every unknown other than $a_1,\dots,a_{k-1}$ is
determined exactly once. Conversely, any choice of $a_1<0$ and $a_2,\dots,a_{k-1}$ produces a formal jet through this
recursion. ∎

### 5.3 Computer algebra (`r5_jets.py`, exact arithmetic)

The script builds all the series from symbolic $a_j$, $b_j$, $\mu_{2i}$ and solves the equations stage by stage. At each
stage it asserts that the equation is affine in the expected unknown and free of the later ones, and it prints the pivots. At
the end it checks that *every* coefficient of (i) and (ii) up to the computed order vanishes identically in the free
parameters, and that the ellipse values reproduce $E_{R,Z}$.

| $n$ | $(R,Z)$ | computed up to | free parameters | all relations hold identically | ellipse reproduced |
|---|---|---|---|---|---|
| 6 | symbolic | $y^8$ | $a_1$ | yes | yes |
| 6 | $(2,3)$ | $y^{20}$ | $a_1$ | yes | yes |
| 6 | $(5/4,2/3)$ | $y^{16}$ | $a_1$ | yes | yes |
| 8 | $(2,3)$ | $y^{14}$ | $a_1,a_2$ | yes | yes |
| 10 | $(2,3)$ | $y^{12}$ | $a_1,a_2,a_3$ | yes | yes |

For $n=6$ with symbolic $R,Z$:
$$\mu_0=\int_0^1g=\frac{R^3Z(4Ra_1-1)}{6a_1},\quad \mu_2=\int_0^1z^2g=-\frac{R^3Z}{6a_1},\quad b_1=\frac1{4RZa_1},$$
$$a_2=-\frac{a_1^2(6Z^4a_1^2-R^2)}{R^3},\qquad b_2=\frac{(3Z^2a_1-2R)(3Z^2a_1+2R)}{56R^4Z^3a_1^2}.$$
The pivots are $\frac{R^3Z}{24\cdot4^{m-2}a_1^{2m}}=\frac{C'r_e^{2m}}{R^2}$ for (ii)$_m$ and
$\frac{32}3\,4^{m-2}R^{2m+5}Z^{2m}a_1^{2m}=N_2R^5r_p^{2m}$ for (i)$_m$, as predicted. Moreover, identically in $a_1$, the jet
value $r_e=-1/(2a_1)$ equals $(n-4)R(\mu'/\mu-1)$ with $\mu'=\mu_0$ and $\mu=\mu_0-\mu_2$ (R2(a)), and $r_er_p=RZ$ (R2(b)).
At the ellipse value $a_1=-R/(2Z^2)$: $a_2=-R/(8Z^4)$ and $\mu_0=\frac23ZR^4+\frac13Z^3R^2$.

### 5.4 Consequence

In $\mathbb{R}^4$ the formal argument closes (Theorem C(c)) because the jet space is a point. For $n=2k+2\ge6$, $k-1$ further
conditions are needed, and local expansions at the two ends cannot supply them. For $n=6$ a single global identity suffices
formally. Since $\mu_0$ is a Möbius function of $a_1$, $\int_0^1g=\frac23ZR^4+\frac13Z^3R^2$ holds iff $a_1=-\frac R{2Z^2}$,
iff $r_e=Z^2/R$ (the condition of R2(c)); for $R=Z=1$ it reads $\int_0^1g=1$. This agrees with the count "$k+1$" in the
paper's Remark `rem:stops`(2) once $R$ and $Z$ are allowed to vary.

---

## 6. Numerical checks (summary)

All runs used `nice -n 10`, a single thread and `timeout`.

| check | result | file |
|---|---|---|
| ellipsoids satisfy (BP5), $n=3,\dots,12$, $3.5$, $6.25$, two pairs $(R,Z)$, 30 digits | $\max\lvert HA/C-1\rvert\le4\cdot10^{-31}$ for $n\ge4$; $4\cdot10^{-26}$ at $n=3.5$ and $2\cdot10^{-17}$ at $n=3$ (endpoint-singular weight) | `r2_r3_numerics.txt` §1 |
| $u_b$ solves (RE), $bR^2\in\{-3,-1.5,-0.5,1.18,8.45\}$, $n\in\{3,4,5,6,7.5,10\}$ | relative error $\le1.7\cdot10^{-29}$ ($n\ge4$), $1.4\cdot10^{-16}$ ($n=3$) | `r2_r3_numerics.txt` §2 |
| R2(a) on ellipsoids, $n=5,\dots,14$, three pairs $(R,Z)$ | $r_e=Z^2/R$ and $H'(1)=(R^2-Z^2)/R$ to all digits | `r2_r3_numerics.txt` §3 |
| (2.2) on ellipsoids | remainder $/s^2\to0$ like $s^2$ | `r2_r3_numerics.txt` §4 |
| non-elliptic Radon meridian | planar residual $2\cdot10^{-10}$; (BP5) residual $0.037$–$0.125$ for $n=3$–$8$; comparison signs as in Lemma 1.1 | `r3_radon_curve.txt` |
| operator identities, Euler form on ellipsoids, $\kappa_{n-1}/c_n=N_k$, $w_\beta$ and the indicial polynomial, $k\le12$ | all residuals exactly $0$ | `r1_euler.txt` |
| roots of $Q_k$, $k\le64$ | table in §4.2 | `r4_roots_k16.txt`, `r4_roots_k64.txt` |
| reduced ODE: shooting and stable manifold | errors $\le1.1\cdot10^{-13}$ | `r4_ode_numerics.txt` |
| formal jets, $n=6,8,10$ | table in §5.3 | `r5_jets_*.txt` |

## 7. Code (`code_blind_B/`)

- `r1_euler.py` → `r1_euler.txt`: Lemma 3.1, (3.1) on ellipsoids, constants, $w_\beta$ and the indicial polynomial (exact).
- `r2_r3_numerics.py` → `r2_r3_numerics.txt`: ellipsoids and (BP5), $u_b$ and (RE), R2(a)–(b) on ellipsoids (30 digits).
- `r3_radon_curve.py` → `r3_radon_curve.txt`: the non-elliptic Radon meridian of §1.5.
- `r4_roots.py K` (here $K=16$ and $64$) → `r4_roots_k16.txt`, `r4_roots_k64.txt`: exact Routh arrays, imaginary-axis gcd
  test, squarefreeness, and 60-digit roots.
- `r4_ode_numerics.py` → `r4_ode_numerics.txt`: §4.7.
- `r5_jets.py k N R Z` (or `r5_jets.py k N sym`; coefficients up to $y^{2N}$) → `r5_jets_n6_N10_R2_Z3.txt`,
  `r5_jets_n6_N8_R5o4_Z2o3.txt`, `r5_jets_n6_N4_symbolic.txt`, `r5_jets_n8_N7_R2_Z3.txt`, `r5_jets_n10_N6_R2_Z3.txt`.

References outside the paper: E. A. Coddington, N. Levinson, *Theory of Ordinary Differential Equations* (1955), Ch. 13, §4,
Theorems 4.1 and 4.3 and the proof of 4.1, pp. 329–335. R. Schneider, *Convex Bodies: The Brunn–Minkowski Theory*, 2nd ed.
(2014), Theorem 1.7.2. [AK15] M. A. Alfonseca, J. Kim, Canad. J. Math. 67 (2015) (not used).
