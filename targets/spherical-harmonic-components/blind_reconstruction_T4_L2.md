# Blind reconstruction of Theorem 4 (N089 = P067-Q14) — **level 2**

Role: blind reconstructor, **level 2** (definitions, constants and statements of Lemmas A, P, D, B, A\*, A″, P_h, T(a),
T(b), Proposition C and Theorem 4 were given; **no proofs**). Date: 2026-12-08.

**Read:** `targets/ROLES.md`; `NOTE.md` §§0–3 only (lines 1–64); `blind_statements_T4.md`; `data/pdf/P067.txt` (§5.2).
**Not read:** `constructor_A.md`, `constructor_A_lemmaT.md`, `audit_hostile*.md`, `AUDIT.md`, any other
`blind_reconstruction*.md`, `code_A/`, `code_blind/`, `code_hostile/`, `NOTE.md` §§4–6.
Because the written proofs were not read, the final "compare with the written proof" step of the protocol is left to
the coordinator; everything below is an independent reconstruction from the statements.

Scratch code (evidence only): `code_blind_T4_L2/` — `constants.py`, `legendre.py`, `check_band.py`, `check_cap.py`,
`check_count.py`, `check_margins_band.py`, `xcheck_mp.py`, `xcheck_c0.py`.

---

## 0. Verdicts

| Item | Verdict | Where |
|---|---|---|
| Lemma D (crossing lemma) | **VALID** — complete proof, constants have slack | §2 |
| Lemmas B, A(i), A(ii), A″, A\*, P(i)–(iii), P_h (one-dimensional) | **VALID** — complete proofs from classical inputs (§1.2) | §1.3, §3 |
| Signs (S1) band, (S2) caps | **VALID** | §4 |
| Lemma T(a) band, items 1–4, all $n\in28\mathbb N$, $n\ge1008$ | **VALID** (one necessary precision, see R1) | §5 |
| Lemma T(b) caps, items 1–4, $n\ge N_0(\eta)$; stated $N_0$ values | **VALID**; stated $N_0$ are sufficient (cosmetic point R2) | §6 |
| Item 5 (each $\Gamma_R$ is a Jordan curve and a connected component of $Z(g)$; distinct faces give disjoint components) | **VALID** | §7 |
| Proposition C (count, incl. $\rho_n$) | **VALID** | §8 |
| $c_0(1/28)=0.00108207\ldots$ and Theorem 4: $c_N\ge\frac14+c_0(\frac1{28})=0.2510821\ldots$ | **VALID** | §9 |
| **Overall (Theorem 4)** | **VALID — level 2** | |

**No stated constant or threshold had to be corrected.** Remarks (none affects the conclusion):

- **R1 (a trap in verifying (D4) at band crossings).** The global bound $|\nabla P_{\rm band}|\le n\pi_1$ of
  T(a) item 1 is *not* sufficient for the hypothesis $8\gamma^2/\sigma\le\pi_0$ of Lemma D: with
  $\gamma=\sqrt5\,n\pi_1\approx2.2n^{-5}$ one gets $8\gamma^2/\sigma\approx 40n^{-11}/\beta_*$, while $\pi_0$ can be as
  small as $\frac7{32}n^{-6}2^{-n}$. One must use the *local* bound $\gamma\le2.1\,\varepsilon nE(p_{ij})$ on the ball
  (§5.4), which works with a margin $10^{15}$ at $n=1008$. (Similarly in the caps the ratio $\gamma/\pi_0\le30(n+4)$
  from Lemma A(ii) is what makes (D4) work, §6.3.) I cannot see whether the written proof does this; the statement is
  true.
- **R2 (southern cap, cosmetic).** $h(\pi-\theta,\varphi)=(-1)^{n-m'}h(\theta,\varphi)=(-1)^{m'}h(\theta,\varphi)$; when
  $m'=n/28$ is odd, the cells that become ovals in the southern cap are those with $h<0$ (in the original
  coordinates). The count $m'(\rho_n-1)$ is unchanged (§6.6).
- **R3 (explicit $n$ versus asymptotics).** At $n=1008$ the certified count is $m(m-1)+2m'(\rho_n-1)=253{,}800
  =0.24979\,n^2<n^2/4$ (with $\rho_{1008}=5$ for $\eta=0.01$); it exceeds $n^2/4$ only for larger $n$ (in the sampled
  values from $n=2800$ on: $0.25038\,n^2$ for $\eta=0.01$, §8, §10). This is consistent with Proposition C's explicit lower-order terms and irrelevant for
  Theorem 4, which is a statement about $\limsup$.
- **R4.** In the cap part only $\kappa_h<1$ is needed for the Prüfer step; $\kappa_h\le\frac12$ is a convenient
  sufficient condition, and with it all other cap inequalities hold with margins $\ge10^{27}$ (at $n=1008$) that
  increase with $n$. So each stated $N_0(\eta)$ is the first multiple of 28 with $\kappa_h\le\frac12$ (and $\ge1008$):
  $28/q_2^{3/2}=253.2,\ 622.5,\ 2250.1,\ 6171.7$ for $\eta=0.01,0.005,0.002,0.001$.

---

## 1. Setting, classical inputs, Lemma B

### 1.1 Construction (from the statements)
$n\in28\mathbb N$, $m=n/2$ (even), $m'=n/28$, $\mu'=1/28$, $\omega=\sqrt{n+\frac12}$,
$$Y=p_n^m(\theta)\cos m\varphi,\quad E=-\sin^n\theta\cos n\varphi,\quad h=p_n^{m'}(\theta)\cos m'\varphi,\quad
g=Y+\varepsilon E+t h,\quad\varepsilon=n^{-6},\ t=2^{-n}n^{-10},$$
$P_{\rm band}=\varepsilon E+th$, $P_{\rm cap}=Y+\varepsilon E$. $p_n^\mu$ is normalised by $\int_0^\pi p^2\sin\theta\,d\theta=1$,
$p>0$ near $0$. $E=-{\rm Re}(x+iy)^n\in\mathcal H_n$, so $g\in\mathcal H_n$.

### 1.2 Classical inputs (taken from the literature, each checked)
- **(F1) Ferrers functions.** $p_n^\mu(\theta)=N_{n\mu}P_n^\mu(\cos\theta)$, $N_{n\mu}^2=\frac{2n+1}2\frac{(n-\mu)!}{(n+\mu)!}$,
  $P_n^\mu(x)=\pm(1-x^2)^{\mu/2}\frac{d^\mu}{dx^\mu}P_n(x)$. Hence $p_n^\mu=\sin^\mu\theta\cdot(\text{polynomial of degree }n-\mu
  \text{ in }\cos\theta)$ is a real trigonometric polynomial of degree $\le n$ on $\mathbb R$, with $p(-\theta)=(-1)^\mu p(\theta)$,
  $p(\pi-\theta)=(-1)^{n-\mu}p(\theta)$. The $n-\mu$ zeros of $\frac{d^\mu}{dx^\mu}P_n$ are real, simple and in $(-1,1)$
  (Rolle), so $p_n^\mu$ has exactly $n-\mu$ zeros in $(0,\pi)$, all simple.
- **(F2) Addition theorem.** For an orthonormal basis $(Y_k)$ of $\mathcal H_n$, $\sum_k|Y_k(x)|^2=\frac{2n+1}{4\pi}$; hence
  $|f(x)|\le\sqrt{\frac{2n+1}{4\pi}}\|f\|_{L^2(\mathbb S^2)}$. For $f=p_n^\mu(\theta)e^{i\mu\varphi}$, $\|f\|_2^2=2\pi$, so
  $|p_n^\mu|\le\sqrt{(2n+1)/2}=\omega$ on $[0,\pi]$, hence on $\mathbb R$ by (F1).
- **(F3) Bernstein:** $\|T'\|_\infty\le N\|T\|_\infty$ for real trigonometric polynomials of degree $\le N$.
- **(F4) Legendre equation in $\theta$:** $p''+\cot\theta\,p'+(n(n+1)-\mu^2/\sin^2\theta)p=0$. With $u=\sqrt{\sin\theta}\,p$ a
  direct computation gives $p''+\cot\theta\,p'=\sin^{-1/2}\theta\,(u''+(\frac14+\frac1{4\sin^2\theta})u)$, hence
  $u''+Qu=0$, $Q=(n+\frac12)^2-(\mu^2-\frac14)/\sin^2\theta$ (checked). $Q'=2(\mu^2-\frac14)\cos\theta/\sin^3\theta\ge0$ on
  $(0,\frac\pi2]$ for $\mu\ge\frac12$, $Q$ is symmetric about $\frac\pi2$, and $Q'$ is decreasing on $(0,\frac\pi2)$.
- **(F5) Equator values** (DLMF 14.5.1–2 for integer degree/order; checked on $P_2,P_2^2,P_3^1$):
  $|P_n^\mu(0)|=\frac{(n+\mu-1)!!}{(n-\mu)!!}$ if $n-\mu$ is even, $0$ if odd; and DLMF 14.10.5:
  $(1-x^2)\frac{d}{dx}P_n^\mu=(n+\mu)P_{n-1}^\mu-nxP_n^\mu$.
- **(F6) Wallis.** $W_a:=\frac{(2a-1)!!}{(2a)!!}$: $\frac{W_{a+1}^2(a+\frac32)}{W_a^2(a+\frac12)}=\frac{(2a+1)(2a+3)}{(2a+2)^2}<1$ and
  $W_a^2(a+\frac12)\to\frac1\pi$, so $W_a>(\pi(a+\frac12))^{-1/2}$ for all $a\ge0$.
- **(F7) ODE comparison.** Riccati comparison (if $w'=-Q-w^2$, $v'>-Q-v^2$ and $w<v$ at one point, then $w<v$ to the
  right while both exist); Sturm comparison (if $Q\ge K>0$ on an interval of length $\ge\pi/\sqrt K$ then $u$ vanishes
  there; if $Q\le K$, consecutive zeros are $\ge\pi/\sqrt K$ apart); the Prüfer transformation. Standard references:
  P. Hartman, *Ordinary Differential Equations*, Ch. XI; G. Szegő, *Orthogonal Polynomials*, §7.31 (Sonin–Pólya).
- **(F8) Topology.** A compact 1-manifold with boundary is a finite disjoint union of arcs and circles; Jordan curve and
  Schoenflies theorems in the plane; an arc in a closed disc joining two boundary points and otherwise interior
  separates the disc into two components, each containing one of the two complementary boundary arcs.

### 1.3 Lemma B — proof
Let $f\in\mathcal H_n$. For fixed $\theta$, $\varphi\mapsto f$ is a trigonometric polynomial of degree $\le n$ (since
$x\pm iy=\sin\theta e^{\pm i\varphi}$), so $|\partial_\varphi^bf|\le n^b\|f\|_\infty$ by (F3); and $\partial_\varphi$ (the
generator of rotations about the $z$-axis) commutes with $\Delta_{\mathbb S^2}$, so $\partial_\varphi^bf\in\mathcal H_n$. For
fixed $\varphi$, $\theta\mapsto(\sin\theta\cos\varphi,\sin\theta\sin\varphi,\cos\theta)$, $\theta\in\mathbb R$, is the unit-speed
parametrisation of a great circle, and the restriction of a degree-$n$ polynomial to it is a trigonometric polynomial
of degree $\le n$; hence $|\partial_\theta^a\partial_\varphi^bf|\le n^a\|\partial_\varphi^bf\|_\infty\le n^{a+b}\|f\|_\infty$. The
statements on $p_n^\mu$ follow from (F1)–(F3): $|(p_n^\mu)^{(a)}|\le n^a\omega$ on $\mathbb R$. Also
$\|Y\|_\infty,\|h\|_\infty\le\omega$, $\|E\|_\infty=1$. **VALID.**

---

## 2. Lemma D — complete proof

Notation: $J=\begin{pmatrix}0&1\\1&0\end{pmatrix}$ (orthogonal, $|Jv|=|v|$); $\|D^3F(w)\|=\sup_{|a|=|b|=|c|=1}|D^3F(w)[a,b,c]|$
(for symmetric forms this equals $\sup_{|v|=1}|D^3F(w)[v,v,v]|$). Taylor's formula at $0$ gives on $B$:
$$|F(z)-\sigma z_1z_2|\le\tfrac M6|z|^3,\qquad |\nabla F(z)-\sigma Jz|\le\tfrac M2|z|^2,\qquad\|D^2F(z)-\sigma J\|\le M|z|. \tag{2.1}$$
Hypotheses: (D1) $Mr\le\sigma/20$, (D2) $\rho\le\sigma/20$, (D3) $\gamma\le\sigma r/20$, (D4)–(D5) $8\gamma^2/\sigma\le\pi_0\le\sigma r^2/20$.

**(a)** *Nondegeneracy.* $D^2G(z)=\sigma J+\mathcal E(z)$ with $\|\mathcal E(z)\|\le Mr+\rho\le\sigma/10$ (2.1, D1, D2). By Weyl's
inequality the eigenvalues of $D^2G(z)$ lie in $[0.9\sigma,1.1\sigma]$ and $[-1.1\sigma,-0.9\sigma]$; so every critical point is
a nondegenerate saddle. *Uniqueness.* For $z\ne w$ in $B$ (convex), $\nabla G(z)-\nabla G(w)=(\sigma J+\bar{\mathcal E})(z-w)$ with
$\|\bar{\mathcal E}\|\le\sigma/10$, so $|\nabla G(z)-\nabla G(w)|\ge0.9\sigma|z-w|>0$. *Existence and location.* Let
$\Phi(z)=z-(\sigma J)^{-1}\nabla G(z)=-\sigma^{-1}J(\nabla G(z)-\sigma Jz)$. For $|z|\le2\gamma/\sigma$ ($\le r/10$ by D3):
$|\nabla G(z)-\sigma Jz|\le\frac M2|z|^2+\gamma\le\frac{2M\gamma^2}{\sigma^2}+\gamma\le\frac{\gamma}{200}+\gamma$, using
$M\le\sigma/(20r)$ and $\gamma\le\sigma r/20$. So $\Phi$ maps $\{|z|\le2\gamma/\sigma\}$ into $\{|z|\le1.005\gamma/\sigma\}$; by
Brouwer it has a fixed point $z_*$, a critical point with $|z_*|\le1.005\gamma/\sigma\le2\gamma/\sigma$. *Sign.*
$|F(z_*)|\le\frac\sigma2|z_*|^2+\frac M6|z_*|^3\le0.52\gamma^2/\sigma$ and $|P(z_*)-P(0)|\le\gamma|z_*|\le1.005\gamma^2/\sigma$; since
$|P(0)|=\pi_0\ge8\gamma^2/\sigma$, ${\rm sign}\,G(z_*)={\rm sign}\,P(0)=s$ (if $\gamma=0$ then $z_*=0$, $G(0)=P(0)$).

**(b)** On $\partial B$, $z=re^{i\alpha}$: by (2.1), (D1), (D3), (D5),
$|G(z)-\frac{\sigma r^2}2\sin2\alpha|\le\frac{Mr^3}6+\gamma r+\pi_0\le\sigma r^2(\frac1{120}+\frac1{20}+\frac1{20})$, i.e.
$G=\frac{\sigma r^2}2(\sin2\alpha+\delta(\alpha))$, $|\delta|\le0.2167$. Also
$\frac{d}{d\alpha}G(re^{i\alpha})=r\nabla G\cdot(-\sin\alpha,\cos\alpha)=\sigma r^2\cos2\alpha+e(\alpha)$ with
$|e|\le r(\frac{Mr^2}2+\gamma)\le0.075\,\sigma r^2$. Outside the four windows $|\alpha-k\frac\pi2|<0.13$ we have
$|\sin2\alpha|\ge\sin0.26=0.2571>|\delta|$, so $G\ne0$. In each window $|\cos2\alpha|\ge\cos0.26=0.966$, so
$|dG/d\alpha|\ge0.89\sigma r^2>0$, and $G$ has opposite signs at the two ends (those of $\sin2\alpha$). Hence exactly one
zero per window, and it is transversal ($\partial_\alpha G\ne0$ means $\nabla G$ is not normal to $\partial B$).

**(c)** $\nabla G\ne0$ on $Z(G)\cap\bar B$ (the only critical point has $G(z_*)\ne0$), and $Z(G)$ meets $\partial B$ transversally in
the 4 points of (b); so $Z(G)\cap\bar B$ is a compact 1-manifold with boundary equal to these 4 points, i.e. two arcs plus
possibly circles (F8). A circle $C\subset B$ bounds a disc $D\subset B$ with $G|_{\partial D}=0$, $G\not\equiv0$ on $D$; then $G$
has an interior local extremum in $D$, i.e. a critical point which is not a saddle — impossible by (a). So
$Z(G)\cap\bar B$ is two disjoint arcs, meeting $\partial B$ only at their endpoints. Their endpoints cannot interleave on
$\partial B$ (F8), so each arc joins the zeros near two *adjacent* half-axes. *Which pairing:* say $s=+1$. On the diagonal
$z=(x,x)$, $|x|\le r/\sqrt2$: $F\ge\sigma x^2-\frac M6(\sqrt2|x|)^3\ge\frac{59}{60}\sigma x^2$ (as $M|x|\le\sigma/(20\sqrt2)$) and
$P\ge\pi_0-\sqrt2\gamma|x|$, so $G\ge\frac{59}{60}\sigma x^2-\sqrt2\gamma|x|+\pi_0\ge\pi_0-0.51\gamma^2/\sigma>0$. This segment joins
$re^{i\pi/4}$ to $re^{i5\pi/4}$, points of the boundary arcs of the open quadrants $Q_1,Q_3$ where $sF>0$ (and $G>0$ there by
(b)). Hence the component of $\{G>0\}\cap\bar B$ containing the diagonal touches both of these boundary arcs, which forces
the arcs of $Z(G)$ to join $(+z_2,-z_1)$ and $(-z_2,+z_1)$: each arc cuts off one quadrant where $sF<0$. For $s=-1$ use
the antidiagonal. **Lemma D: VALID** (constants have room: (D4) is used only as $\pi_0>1.6\gamma^2/\sigma$).

For later use: in (c), the arc of $Z(G)\cap\bar B$ through the boundary zero near a half-axis $\ell$ is the one cutting off
the $sF<0$ quadrant adjacent to $\ell$, and it ends at the boundary zero near the other half-axis bounding that quadrant.

---

## 3. One-dimensional lemmas — proofs

Throughout $u=\sqrt{\sin\theta}\,p$, $u''+Qu=0$ (F4), $w=u'/u$, $\sin\theta_c=\sqrt{\mu^2-1/4}/(n+\frac12)$.

**3.1 Lemma A(i).** By (F1), $p=N\sin^\mu\theta\,\Pi(\cos\theta)$ with $\Pi(1)=\frac{d^\mu P_n}{dx^\mu}(1)\ne0$, so with the normalisation
$p>0$ near $0$: $u\sim c\,\theta^{\mu+1/2}$, $c>0$, and $w=(\mu+\frac12)/\theta+O(\theta)$. Put $a=\sqrt{-Q}$ on $(0,\theta_c]$:
$a=\sqrt{\mu^2-1/4}/\theta+O(\theta)$, so $w>a$ near $0$. On $(0,\theta_c)$, $a'=-Q'/(2a)<0=-Q-a^2$. If $\theta^*$ were the first
point with $w=a$, then $(w-a)'(\theta^*)=-a'(\theta^*)>0$, contradicting $w-a\downarrow0$ at $\theta^*$. Since $w\to-\infty$ before
any zero of $u$, $u$ has no zero and $w>a\ge0$ on $(0,\theta_c)$; at $\theta_c$, $w'\ge-w^2$ keeps $w>0$. Hence $u>0$, $u'>0$,
$w>\sqrt{-Q}$ on $(0,\theta_c]$, and $\log\frac{u(\theta_b)}{u(\theta_a)}=\int_{\theta_a}^{\theta_b}w\ge\int_{\theta_a}^{\theta_b}\sqrt{-Q}$.
**VALID.** In particular $p_n^\mu$ has no zero in $(0,\theta_c]\cup[\pi-\theta_c,\pi)$.

**3.2 Lemma A(ii) and A″** ($\mu=m=n/2$, $n\ge4$, $\theta\in(0,0.1]$; note $\sin\theta_c\ge\sqrt{15}/9>\sin0.1$). Let
$v=a+b$, $a=\sqrt{-Q}$, $b=1/\sin\theta$. Then $v'>-Q-v^2$ $\iff$ $\frac{2a}{\sin\theta}+\frac{1-\cos\theta}{\sin^2\theta}>\frac{Q'}{2a}$ $\Leftarrow$
$4a^2/\sin\theta\ge Q'$ (the dropped term is $>0$) $\iff(m^2-\frac14)(4-2\cos\theta)\ge4(n+\frac12)^2\sin^2\theta$ $\Leftarrow$
$\sin^2\theta\le\frac{n^2-1}{8(n+1/2)^2}$, true for $\sin\theta\le0.3$ when $n\ge4$. Near $0$,
$v-w\sim(\frac12-(m-\sqrt{m^2-1/4}))/\theta>0$. Riccati comparison (F7) gives $w<v$ on $(0,0.1]$. Since
$p'/p=w-\frac12\cot\theta$ and $\sqrt{m^2-1/4}<m$: $-\frac{1}{2\sin\theta}<p'/p<\frac{m+1}{\sin\theta}-\frac{\cos\theta}{2\sin\theta}\le\frac{n+2}{2\sin\theta}$, so
$$|p'|\le\tfrac{n+2}{2\sin\theta}\,p\le\tfrac{n+4}{2\sin\theta}\,p\qquad\text{on }(0,0.1].$$
For A″: by (F4), $p''=-\cot\theta\,p'+(\frac{m^2}{\sin^2\theta}-n(n+1))p$ with $0<\frac{m^2}{\sin^2\theta}-n(n+1)<\frac{n^2}{4\sin^2\theta}$ on
$(0,0.1]$, so $|p''|\le\frac{(n+2)/2+n^2/4}{\sin^2\theta}p\le\frac{(n+2)^2}{4\sin^2\theta}p$. **VALID** (numerically the ratios
$|p'|\frac{2\sin\theta}{n+4}$ and $|p''|\frac{4\sin^2\theta}{(n+2)^2}$ reach $0.9953$ and $0.9925$ at $n=1008$, $0.9986$, $0.9974$ at
$n=6188$: the constants are nearly sharp near $\theta=0$ but correct).

**3.3 Lemma A\*** ($\mu=m=n/2$, $0<\theta\le\theta_c$). By A(i) and (F2),
$p(\theta)=u(\theta)/\sqrt{\sin\theta}\le u(\theta_c)e^{-\int_\theta^{\theta_c}\sqrt{-Q}}/\sqrt{\sin\theta}$, and
$u(\theta_c)\le\sqrt{\sin\theta_c}\,\omega=(\sqrt{n^2-1}/2)^{1/2}\le\sqrt{(2n+1)/4}$. Write
$nS(\theta)-\int_\theta^{\theta_c}\sqrt{-Q}=\int_\theta^{\theta_c}(n\sigma-\sqrt{-Q})+n\int_{\theta_c}^{\pi/6}\sigma$ ($\theta_c<\pi/6$). Since
$n^2\sigma^2+Q=\frac1{4\sin^2u}+n+\frac14>0$: $0\le n\sigma-\sqrt{-Q}\le(\frac1{4\sin^2u}+n+\frac14)/(n\sigma)$. With
$\int_\theta^{\pi/6}\frac{du}{\sigma}=\int\frac{2\sin u\,du}{\sqrt{1-4\sin^2u}}={\rm arccosh}\frac{2\cos\theta}{\sqrt3}\le{\rm arccosh}\frac2{\sqrt3}=\log\sqrt3$
and $\int_\theta^{\pi/6}\frac{du}{\sigma\sin^2u}=2\,{\rm arccosh}\frac{\cot\theta}{\sqrt3}$ (substitute $x=\cot u$), the first integral is
$\le(1+\frac1{4n})\log\sqrt3+\frac1{2n}{\rm arccosh}\frac{\cot\theta}{\sqrt3}$. For the second: $\sigma$ decreases, so it is
$\le n\sigma(\theta_c)(\frac\pi6-\theta_c)$ with $\sigma(\theta_c)=\frac{\sqrt{4n+5}}{2\sqrt{n^2-1}}$ and, by the mean value theorem,
$\frac\pi6-\theta_c\le\frac2{\sqrt3}(\frac12-\sin\theta_c)\le\frac1{\sqrt3(2n-1)}$; the last inequality is equivalent (after
squaring) to $(2n+1)^2(n-1)\le(2n-1)^2(n+1)$, i.e. $-1\le1$. This gives exactly the third term of $\Delta_n(\theta)$.
So $p_n^m(\theta)\le\sqrt{\frac{2n+1}{4\sin\theta}}e^{\Delta_n(\theta)}e^{-nS(\theta)}$. $\Delta_n(\theta)$ decreases in $\theta$, so
$\Delta_n(\theta)\le\Delta_n=\Delta_n(\arcsin\mu')$ on $[\arcsin\mu',\theta_c]$. Values: $\Delta_{1008}=0.560268$,
$\Delta_{2268}=0.556197$, $\Delta_{6188}=0.553279$ (`constants.py`). **VALID.** (Numerically the bound holds with a
factor $\approx e^{-5}$ to spare at $n=1008$, `check_cap.py`.)

**3.4 Lemma P(i).** On $\{Q>0\}$, $F=u^2+u'^2/Q$ has $F'=2uu'+2u'u''/Q-u'^2Q'/Q^2=-u'^2Q'/Q^2\le0$ on
$(\theta_c,\frac\pi2]$; $F$ is symmetric about $\frac\pi2$, so $F\ge F(\frac\pi2)$ on $(\theta_c,\pi-\theta_c)$. At $\frac\pi2$:
$u=p$, $u'=p'$. *Case $n-\mu$ even:* by (F5), $p(\frac\pi2)^2=\frac{2n+1}2W_aW_b$ with $n+\mu=2a$, $n-\mu=2b$, so by (F6) and
AM–GM $p(\frac\pi2)^2\ge\frac{2n+1}{2\pi\sqrt{(a+1/2)(b+1/2)}}\ge\frac{2n+1}{\pi(n+1)}\ge\frac1\pi$. *Case $n-\mu$ odd:* $p(\frac\pi2)=0$,
$|p'(\frac\pi2)|=N|P_n^{\mu\prime}(0)|=N(n+\mu)|P^\mu_{n-1}(0)|=N\frac{(n+\mu)!!}{(n-\mu-1)!!}$, so
$p'(\frac\pi2)^2=\frac{2n+1}2\frac{(n+\mu)!!}{(n+\mu-1)!!}\frac{(n-\mu)!!}{(n-\mu-1)!!}\ge\frac{(2n+1)\sqrt{n^2-\mu^2}}\pi$ by (F6); with
$X=n^2-\mu^2\in[\frac34n^2,n^2]$ and $Q(\frac\pi2)=X+n+\frac12$: $F(\frac\pi2)\ge\frac{(2n+1)\sqrt X}{\pi(X+n+1/2)}\ge\frac1\pi$ because
$X\le n\sqrt X$ and $(n+1)\sqrt X\ge n+\frac12$. **VALID** for $1\le\mu\le n/2$, $n\ge2$. (Numerically $F(\frac\pi2)=0.735$
for $\mu=n/2$, $n=1008$.)

**3.5 Lemma P(ii) (Prüfer).** On an interval $J$ with $Q>0$, $(u,u')\ne(0,0)$, so $F>0$ and a continuous $\psi$ with
$u=F^{1/2}\sin\psi$, $u'=F^{1/2}Q^{1/2}\cos\psi$ exists. Differentiating $\tan\psi=Q^{1/2}u/u'$ and using $u''=-Qu$:
$\psi'=Q^{1/2}+\frac{Q'}{2Q^{1/2}}\frac{uu'}{u'^2+Qu^2}=Q^{1/2}+\frac{Q'}{4Q}\sin2\psi\ge(1-\kappa_J)Q^{1/2}>0$. (a) If $Q$ is
monotone on $J=[a,b]$: $|\psi(b)-\psi(a)-\int_J\sqrt Q|\le\frac14\log\frac{Q(b)}{Q(a)}$, and the number of zeros of $u$ in $J$ is
$\#(\pi\mathbb Z\cap[\psi(a),\psi(b)])$, within $1$ of $(\psi(b)-\psi(a))/\pi$. (b) At zeros, $F=u'^2/Q$. (c) If $\theta\in J$ has
no zero of $u$ within $d(\theta)$ (and ${\rm dist}(\theta,\partial J)\ge d(\theta)$), then on each side $\psi$ moves by
$\ge x:=(1-\kappa_J)\min_J\sqrt Q\cdot d(\theta)$ before reaching a multiple of $\pi$ (if the previous zero is outside $J$, use
that $\psi(\theta)-k\pi\ge\psi(\theta)-\psi(a)$ for the multiple $k\pi\le\psi(a)$); hence ${\rm dist}(\psi(\theta),\pi\mathbb Z)\ge\min(x,\frac\pi2)$ and
$|u|\ge F^{1/2}\sin\min(x,\frac\pi2)\ge\frac2\pi F^{1/2}\min(x,\frac\pi2)$. (c) does not need $Q$ monotone. **VALID.**

**3.6 Lemma P(iii) and the band slope $\beta_*$.** Let $\tau_1$ be the first zero of $u$ in $(\theta_c,\frac\pi2]$ and
$K=Q(\tau_1)=\max_{[\theta_c,\tau_1]}Q$. Compare $w=u'/u$ ($w(\theta_c)>0$ by A(i)) with $v=\cos(\sqrt K(\theta-\theta_c))$,
$w_v=v'/v$, $w_v(\theta_c)=0$: $w'=-Q-w^2\ge-K-w^2$, so $w>w_v$ until $w_v\to-\infty$ at $\theta_c+\frac\pi{2\sqrt K}$; thus
$\tau_1-\theta_c\ge\frac\pi{2\sqrt K}$. Since $Q'$ decreases, $K=\int_{\theta_c}^{\tau_1}Q'\ge(\tau_1-\theta_c)Q'(\tau_1)\ge\frac{\pi Q'(\tau_1)}{2\sqrt K}$,
i.e. $Q(\tau_1)^{3/2}\ge\frac\pi2Q'(\tau_1)$; and $|Q'|/(4Q^{3/2})$ is maximal at $\tau_1$ on $[\tau_1,\frac\pi2]$, so
$\kappa_{[\tau_1,\pi/2]}\le\frac1{2\pi}$, and by symmetry $\kappa_{[\tau_1,\pi-\tau_1]}\le\frac1{2\pi}$.
*For $\mu=m=n/2$, $n\ge38$:* $\tau_1\le\frac\pi4$. Indeed with $\theta'=\frac\pi6+0.1>\theta_c$, $Q\ge Q(\theta')\ge
n^2+n-0.7331(n^2-1)\ge0.2669n^2$ on $[\theta',\frac\pi4]$, an interval of length $0.1618\ge\pi/(0.5166n)$, so Sturm gives a
zero there. Since $\cos\theta/(2\sin^3\theta)\ge1$ on $(0,\frac\pi4]$, $Q'(\tau_1)=(n^2-1)\frac{\cos\tau_1}{2\sin^3\tau_1}\ge n^2-1$, hence
$Q(\tau_1)\ge(\frac\pi2(n^2-1))^{2/3}$. The zeros of $p_n^m$ are $\tau_1<\dots<\tau_m$, symmetric, in $[\tau_1,\pi-\tau_1]$, and
$n-m$ even gives $p(\frac\pi2)\ne0$. At each $\tau_i$: $|p'(\tau_i)|=|u'(\tau_i)|/\sqrt{\sin\tau_i}\ge|u'(\tau_i)|=\sqrt{F(\tau_i)Q(\tau_i)}
\ge\pi^{-1/2}Q(\tau_1)^{1/2}\ge\beta_*:=\pi^{-1/2}(\frac\pi2(n^2-1))^{1/3}$. **VALID.** (Numerically, $n=1008$: $\tau_1=0.53881$,
$Q(\tau_1)=5.23\cdot10^4\ge1.37\cdot10^4$, $\min_i|p'(\tau_i)|=537.6\ge\beta_*=65.93$.)

**3.7 Spacing.** $Q\le(n+\frac12)^2$, so consecutive zeros of any $p_n^\mu$ are $\ge\pi/(n+\frac12)$ apart (Sturm).

**3.8 Lemma P_h** ($\mu=m'=n/28$). Let $\theta_L=\arcsin\mu'+\eta/2$, $J_h=[\theta_L,\frac\pi2]$, $q(\theta)=1-\mu'^2/\sin^2\theta$
(increasing). (1) $\sin\theta_c(m')=\sqrt{m'^2-1/4}/(n+\frac12)<\mu'<\sin\theta_L$, so $J_h\subset(\theta_c(m'),\frac\pi2]$;
$Q_{n,m'}\ge n^2-m'^2/\sin^2\theta=n^2q(\theta)$; with $Q'\le2m'^2/\sin^3\theta$,
$\frac{|Q'|}{4Q^{3/2}}\le\frac{\mu'^2}{2n(\sin^2\theta-\mu'^2)^{3/2}}\le\frac{\mu'^2}{2n\mu'^3q_2^{3/2}}=\frac{14}{nq_2^{3/2}}=\kappa_h$ on $J_h$; and
$F\ge\frac1\pi$ on $J_h$ by P(i). (2) At a zero $\vartheta\in I_n$: $|p_h'(\vartheta)|\ge|u'(\vartheta)|=\sqrt{FQ}\ge\pi^{-1/2}nq(\vartheta)^{1/2}
\ge\beta'_*$. (3) For $\theta\in[\vartheta_i+\frac r2,\vartheta_{i+1}-\frac r2]$ (consecutive zeros in $I_n$), the distance to the zeros is
$\ge r/2$ and to $\partial J_h$ is $\ge\eta/2\ge r/2$; P(ii)(c) with $\min_{J_h}\sqrt Q\ge nq_2^{1/2}$ and
$(1-\kappa_h)nq_2^{1/2}\frac r2\le\frac\pi2$ (as $r\le\frac\pi{4(n+1)}$) gives
$|p_h|\ge|u|\ge\frac2\pi\pi^{-1/2}(1-\kappa_h)nq_2^{1/2}\frac r2=\pi^{-3/2}(1-\kappa_h)nq_2^{1/2}r$. **VALID.**

---

## 4. Signs at the crossings

**(S1) band.** $\varphi_j=\frac{(2j+1)\pi}{2m}=\frac{(2j+1)\pi}n$, so $\cos n\varphi_j=-1$ and $E(p_{ij})=\sin^n\tau_i$. Since
$\tau_i\in(\theta_c,\pi-\theta_c)$, $\sin^n\tau_i>\sin^n\theta_c=2^{-n}\big(\frac{n^2-1}{(n+1/2)^2}\big)^{n/2}$ and
$\frac n2\log\big(1-\frac{n+5/4}{(n+1/2)^2}\big)\ge-\frac n2\frac{x}{1-x}$, $x=\frac{n+5/4}{(n+1/2)^2}$, which is $\ge-0.51>\log\frac14$
for $n\ge1008$ (and the bound $\ge\frac14$ holds for all $n\ge4$; $n=4$: $0.0343\ge\frac1{64}$). So $E(p_{ij})\ge2^{-n}/4$.
$|th(p_{ij})|\le t\omega$ and $t\omega\le\varepsilon2^{-n}/32\iff32\omega\le n^4$, true; hence
$P_{\rm band}(p_{ij})\in[\frac78,\frac98]\varepsilon E(p_{ij})$, $>0$. (Same with $\sqrt{n+1}$ in place of $\omega$.) Numerically
$(2\sin\tau_1)^{1008}=2.2\cdot10^{11}$. **VALID.**

**(S2) caps.** $\varphi'_j=\frac{(2j+1)\pi}{2m'}$, $m=14m'$, $n=28m'$: $m\varphi'_j=7(2j+1)\pi$, $n\varphi'_j=14(2j+1)\pi$, so
$\cos m\varphi'_j=-1$, $\sin m\varphi'_j=0$, $\cos n\varphi'_j=1$, $\sin n\varphi'_j=0$, and
$P_{\rm cap}(q_{ij})=-(p_n^m(\vartheta_i)+\varepsilon\sin^n\vartheta_i)<0$ since $p_n^m>0$ on $(0,\theta_c]$ (A(i)). Southern cap:
$Y(\pi-\theta,\cdot)=(-1)^{n-m}Y=Y$ ($n-m=m$ even) and $E(\pi-\theta,\cdot)=E$, so the same value. **VALID.**

---

## 5. Lemma T(a) — band (items 1–4); item 5 is in §7

Data as in the statement: $\beta_*=\pi^{-1/2}(\frac\pi2(n^2-1))^{1/3}$, $r_b=\frac{\beta_*}{40\sqrt2n^2\omega}$,
$\beta_2=c_1\beta_*r_b$ with $c_1=\frac{1-1/(2\pi)}\pi=0.26765$, $\pi_1=\varepsilon+t\omega$. At $n=1008$: $\beta_*=65.933$,
$r_b=3.6122\cdot10^{-8}$, $\beta_2=6.374\cdot10^{-7}$, $\pi_1=9.533\cdot10^{-19}$, $nr_b=3.64\cdot10^{-5}$.

**5.1 Geometry.** Crossings $p_{ij}=(\tau_i,\varphi_j)$, $1\le i\le m$, $j\in\mathbb Z/2m$; $\tau_{i+1}-\tau_i\ge\frac\pi{n+1/2}$ (3.7),
$\varphi_{j+1}-\varphi_j=\frac{2\pi}n$, both $\gg r_b$. $B_{ij}\subset\{|\theta-\tau_i|<r_b,|\varphi-\varphi_j|<2r_b\}$, so the closed balls are
pairwise disjoint. Two distinct tubes meet at most in a corner point such as $(\tau_i+\frac{r_b}2,\varphi_j+r_b)$, which lies in
the open ball $B_{ij}$ (chart point $(\frac{r_b}2,\frac{r_b}2)$, norm $r_b/\sqrt2$); a tube meets only the balls at its two ends.
The short sides of every tube lie in the open end balls (chart norm $\le r_b/\sqrt2$). A point of $R_{ij}$ with
${\rm dist}(\theta,\{\tau_i,\tau_{i+1}\})\le\frac{r_b}2$ and ${\rm dist}(\varphi,\{\varphi_j,\varphi_{j+1}\})<r_b$ lies in a ball (chart norm
$<r_b/\sqrt2$); so every point of $R_{ij}\setminus(\bigcup T\cup\bigcup B)$ has ${\rm dist}(\theta,\{\tau_i,\tau_{i+1}\})\ge\frac{r_b}2$ and
${\rm dist}(\varphi,\{\varphi_j,\varphi_{j+1}\})\ge r_b$.

**5.2 Item 1 (lower bounds and perturbation).**
- *Parallel tubes.* For $|\theta-\tau_i|\le\frac{r_b}2$: $|p'(\theta)|\ge|p'(\tau_i)|-n^2\omega\frac{r_b}2\ge\beta_*(1-\frac1{80\sqrt2})\ge0.991\beta_*$
  (Lemma B, 3.6). For $\varphi-\varphi_j\in[r_b,\frac\pi m-r_b]$: $|\cos m\varphi|=|\sin m(\varphi-\varphi_j)|\ge\sin(mr_b)\ge\frac2\pi mr_b=\frac{nr_b}\pi$.
  Hence $|\partial_\theta Y|\ge0.991\beta_*\frac{nr_b}\pi\ge\frac{\beta_*nr_b}{2\pi}$.
- *Meridian tubes.* For $\theta\in[\tau_i+\frac{r_b}2,\tau_{i+1}-\frac{r_b}2]$, P(ii)(c) on $J=[\tau_1,\pi-\tau_1]$ ($\kappa_J\le\frac1{2\pi}$,
  $F\ge\frac1\pi$, $\min_J\sqrt Q=\sqrt{Q(\tau_1)}\ge\sqrt\pi\beta_*$, endpoints are zeros) gives
  $|p|\ge|u|\ge\frac2\pi\pi^{-1/2}(1-\frac1{2\pi})\sqrt{Q(\tau_1)}\frac{r_b}2\ge\beta_2$ (the minimum with $\frac\pi2$ in P(ii)(c) is not
  active since $\sqrt Q\,r_b\le(n+1)r_b\ll1$). With $|\sin m\varphi|=|\cos m(\varphi-\varphi_j)|\ge\cos(mr_b)\ge\frac12$:
  $|\partial_\varphi Y|\ge\frac{m\beta_2}2$, and $|\partial_\varphi Y|/\sin\theta\ge|\partial_\varphi Y|$.
- *Off tubes and balls* (by 5.1): $|Y|\ge\beta_2\cdot\frac{nr_b}\pi$.
- *Long sides.* $|p(\tau_i\pm\frac{r_b}2)|\ge|p'(\tau_i)|\frac{r_b}2-n^2\omega\frac{r_b^2}8\ge\beta_*r_b(\frac12-\frac1{320\sqrt2})\ge0.4977\beta_*r_b$, times
  $|\cos m\varphi|\ge\frac{nr_b}\pi$; on $\varphi=\varphi_j\pm r_b$: $|\cos m\varphi|=\sin(mr_b)\ge\frac{nr_b}\pi$ and $|p|\ge\beta_2$.
- *Perturbation.* $P_{\rm band}\in\mathcal H_n$, $\|P_{\rm band}\|_\infty\le\varepsilon+t\omega=\pi_1$, and Lemma B gives
  $|\partial_\theta P_{\rm band}|,|\partial_\varphi P_{\rm band}|\le n\pi_1$; $(n+1)\pi_1\le2n^{-5}$. **VALID.**

**5.3 Item 2 (tube arcs are graphs).** *Parallel tube.* $|\partial_\theta g|\ge\frac{\beta_*nr_b}{2\pi}-n\pi_1>0$ on $T^\parallel_{ij}$, and on the
two long sides $|Y|\ge0.4977\beta_*r_b\frac{nr_b}\pi>\pi_1\ge|P_{\rm band}|$ with opposite signs of $Y$ ($p$ changes sign at the
simple zero $\tau_i$; $\cos m\varphi\ne0$). So for each $\varphi$ there is exactly one zero $\theta=\tau_i+f(\varphi)$, $|f|<\frac{r_b}2$, and
$f\in C^1$ (implicit function theorem; $g$ is real-analytic). *Refined location:* at a zero, $|p(\theta)||\cos m\varphi|=|P_{\rm band}|\le\pi_1$,
so $|p(\theta)|\le\pi\pi_1/(nr_b)$, and $|p(\theta)|\ge0.991\beta_*|\theta-\tau_i|$; hence
$$|f|\le\delta_\parallel:=\frac{\pi\pi_1}{0.991\beta_*nr_b}\quad(=1.3\cdot10^{-15}=3.5\cdot10^{-8}r_b\text{ at }n=1008).$$
*Slope:* at a zero with $c:=|\cos m\varphi|\ge\frac{nr_b}\pi$, $|\partial_\varphi g|\le m|p|+n\pi_1\le\frac{m\pi_1}c+n\pi_1$ and
$|\partial_\theta g|\ge0.991\beta_*c-n\pi_1$, so $|f'|\le\frac{m\pi_1/c+n\pi_1}{0.991\beta_*c-n\pi_1}\lesssim\frac{2m\pi_1\pi^2}{\beta_*n^2r_b^2}$
$(=1.1\cdot10^{-7}$ at $n=1008)<\frac12$. *Meridian tube.* $|\partial_\varphi g|\ge\frac{m\beta_2}2-n\pi_1>0$, the long sides have $|Y|\ge\beta_2\frac{nr_b}\pi>\pi_1$
with opposite signs ($\cos m\varphi$ changes sign at $\varphi_j$, $p(\theta)\ne0$), so exactly one zero $\varphi=\varphi_j+f(\theta)$, $|f|<r_b$.
At a zero $|\cos m\varphi|\le\pi_1/\beta_2$, so $|f|\le\delta_\perp:=\frac{\pi\pi_1}{n\beta_2}$ ($=4.7\cdot10^{-15}$), and
$|f'|\le\frac{n\omega\pi_1/\beta_2+n\pi_1}{m\beta_2/2-n\pi_1}\approx\frac{4\omega\pi_1}{\beta_2^2}$ ($=3\cdot10^{-4}$) $<2$. Finally
$Z(g)\cap R_{ij}\subset\bigcup T\cup\bigcup B$ because off tubes and balls $|Y|\ge\beta_2\frac{nr_b}\pi>\pi_1\ge|P_{\rm band}|$. **VALID.**

**5.4 Item 3 (Lemma D at every band crossing).** Chart $z=(\theta-\tau_i,\ s(\varphi-\varphi_j)/2)$, $F(z)=Y$, $P(z)=P_{\rm band}$,
$B=B_{ij}=\{|z|<r_b\}$, with $s=-{\rm sign}(p'(\tau_i)\sin m\varphi_j)$ ($\sin m\varphi_j=\pm1$).
- $F(0)=0$, $\nabla F(0)=(p'(\tau_i)\cos m\varphi_j,\,-2smp(\tau_i)\sin m\varphi_j)=0$, $\partial_{z_1}^2F(0)=p''(\tau_i)\cos m\varphi_j=0$,
  $\partial_{z_2}^2F(0)=-4m^2p(\tau_i)\cos m\varphi_j=0$, $\partial_{z_1}\partial_{z_2}F(0)=-2smp'(\tau_i)\sin m\varphi_j=n|p'(\tau_i)|=:\sigma\ge n\beta_*$.
- $M$: $D^3F(w)[v,v,v]=\sum_{a+b=3}\binom3a v_1^a(2sv_2)^bp^{(a)}(\theta)\partial_\varphi^b\cos m\varphi$, so
  $|D^3F[v,v,v]|\le\omega(n|v_1|+2m|v_2|)^3\le2\sqrt2\,n^3\omega|v|^3$. With $M=2\sqrt2n^3\omega$: $Mr_b=\frac{n\beta_*}{20}\le\frac\sigma{20}$
  **(D1)** (this is the reason for the choice of $r_b$).
- $\rho$: the chart Hessian of $P$ has entries bounded by $n^2\pi_1,2n^2\pi_1,4n^2\pi_1$ (Lemma B), so $\rho\le5n^2\pi_1\le\sigma/20$ **(D2)**.
- $\gamma$ (**local** bound, see R1). On $B_{ij}$: $|\theta-\tau_i|<r_b$, $|\varphi-\varphi_j|<2r_b$; $|\cot|\le\cot(\theta_c-r_b)<2$, so
  $\sin^n\theta\le e^{2nr_b}\sin^n\tau_i$; $\sin(\theta_c-r_b)\ge0.4997$; $\sin n\varphi_j=0$ so $|\sin n\varphi|\le2nr_b$. Hence
  $|\partial_{z_1}P|\le\varepsilon n\sin^{n-1}\theta+tn\omega\le2.003\,\varepsilon nE(p_{ij})+tn\omega$ and
  $|\partial_{z_2}P|\le2\varepsilon n\sin^n\theta|\sin n\varphi|+2tn\omega\le4.001\,\varepsilon n^2r_bE(p_{ij})+2tn\omega$. Using
  $2^{-n}\le4E(p_{ij})$ (S1): $3tn\omega\le12n^{-4}\omega\cdot\varepsilon nE(p_{ij})$. So $\gamma\le2.1\,\varepsilon nE(p_{ij})$ for $n\ge1008$.
- $\pi_0=P_{\rm band}(p_{ij})\in[\frac78,\frac98]\varepsilon E(p_{ij})$ (S1). **(D3):** $\gamma\le2.1n^{-5}\le\sigma r_b/20$.
  **(D4):** $8\gamma^2/\sigma\le\frac{35.3\,\varepsilon^2n^2E^2}{n\beta_*}\le\pi_0$ since $\frac{35.3\,\varepsilon n}{(7/8)\beta_*}=\frac{40.3\,n^{-5}}{\beta_*}<1$.
  **(D5):** $\pi_0\le\frac98n^{-6}\le n\beta_*r_b^2/20\le\sigma r_b^2/20$.

So Lemma D applies with $s={\rm sign}\,P_{\rm band}(p_{ij})=+1$: $Z(g)\cap\bar B_{ij}$ is two disjoint arcs, each cutting off one of the
two chart quadrants where $Y<0$; the two quadrants where $Y>0$ merge. (The sign of $Y$ in a chart quadrant is the sign of
$z_1z_2$, since $Y$ has constant sign in each of the four cells at $p_{ij}$ and $F=\sigma z_1z_2+O(|z|^3)$.) **VALID.**

**5.5 Item 4 (matching).** Parallel tube $T^\parallel_{ij}$ in the chart of $B_{ij}$ (say $s=+1$; $s=-1$ is the mirror image): the arc is
$\{(f,z_2)\}$, $z_2\in[\frac{r_b}2,\frac{\pi/m-r_b}2]$, $|f|\le\delta_\parallel$, $|dz_1/dz_2|=2|f'|<10^{-6}$. Then
$\frac{d}{dz_2}(z_1^2+z_2^2)\ge2z_2-2\delta_\parallel\cdot10^{-6}>0$, $|z|<r_b$ at $z_2=\frac{r_b}2$ and $|z|\ge r_b$ at $z_2=r_b$: the arc meets
$\partial B_{ij}$ exactly once, at angle $\le\arcsin(\delta_\parallel/r_b)<10^{-7}$ from the $+z_2$ half-axis; since $Z(g)\cap\partial B_{ij}$ has
exactly one point within $0.13$ of that half-axis (Lemma D(b)), it is that point. Same at the other end ball, and for
meridian tubes (arc $\{(z_1,sf/2)\}$, $z_1\in[\frac{r_b}2,\tau_{i+1}-\tau_i-\frac{r_b}2]$, $|f|\le\delta_\perp$, monotone $|z|$, exit within
$10^{-7}$ of the $z_1$ half-axis). The portion of a tube arc inside $\bar B$ is connected (it is $\{z_2\le z_2^*\}$ for the unique
exit parameter $z_2^*$). **VALID.**

**5.6 Explicit threshold $n\ge1008$.** All inequalities used above, with $\log_{10}$ of (lower bound)/(upper bound) at $n=1008$
(`check_margins_band.py`): tube graph $11.6$; parallel long side $7.16$; meridian $11.2$; off tubes $6.89$; (D2) $14.8$;
(D3) $10.8$; (D4) $15.2$; (D5) $6.61$; (S1) $9.01$; slope $6.66$. Each ratio is a product of positive powers of $n$, $\beta_*$
(increasing) and $\omega^{-1}$ with net positive exponent (e.g. off tubes $\propto\beta_*^3n^3/\omega^2$, tube graph
$\propto\beta_*^2n^4/\omega$), so all margins increase with $n$ (at $n=6188$: $\ge9.76$; at $n=28000$: $\ge12.4$). The auxiliary
constants ($e^{2nr_b}\le1.001$, $\sin\theta_c\ge0.4997$, $12n^{-4}\omega\le10^{-9}$, $mr_b\le\frac\pi2$, $\cos mr_b\ge\frac12$) are monotone in
the right direction. Lemma T(a) items 1–4 hold for every $n\in28\mathbb N$, $n\ge1008$.

---

## 6. Lemma T(b) — caps (items 1–4); item 5 is in §7

Data as in the statement. Standing conditions for $n\ge N_0(\eta)$: $\kappa_h\le\frac12$ and the inequalities (c1)–(c11) below.
For $n\ge1008$: $nr_c\le\pi^{-1/2}/(40\sqrt2\sqrt n)\le3.2\cdot10^{-4}$, so $r_c\le\min\{\frac\eta2,\frac\pi{4(n+1)},\frac12n^{-1/2}\}$ for $\eta\ge0.001$.
Write $X_0:=\sqrt{\frac{2n+1}{4\mu'}}e^{\Delta_n}2^{-n}e^{-\sigma_1(\sqrt n-nr_c)}$ (so $\pi_1^c=(1+\varepsilon)X_0$) and
$\Lambda_n:=\pi_1^c/t=(1+\varepsilon)\sqrt{\frac{2n+1}{4\mu'}}e^{\Delta_n}n^{10}e^{-\sigma_1(\sqrt n-nr_c)}$. Every cap condition below has the form
$\Lambda_n\le(\text{explicit quantity of polynomial size in }n)$.

**6.1 Bounds on $P_{\rm cap}$ on $\Omega_c=[\theta_a-r_c,\theta_1-n^{-1/2}+r_c]\times\mathbb S^1$.** There $\sin\theta\ge\mu'$
($\theta_a-r_c>\arcsin\mu'$), $\theta<0.1<\theta_c$, and since $S'=-\sigma$ with $\sigma\ge\sigma_1$ on $(0,\theta_1]$:
$S(\theta)\ge\log2+\sigma_1(n^{-1/2}-r_c)$. Hence by A\* ($\Delta_n(\theta)\le\Delta_n$) $0<p_n^m(\theta)\le X_0$, and by
$\sin\theta\le\frac12e^{-S(\theta)}$ on $(0,\frac\pi6]$ (the function $\log\frac1{\sin\theta}-S$ has derivative
$\frac{\sqrt{1-4\sin^2\theta}-2\cos\theta}{2\sin\theta}<0$ and equals $\log2$ at $\frac\pi6$): $\sin^n\theta\le2^{-n}e^{-nS(\theta)}\le X_0$.
- $|P_{\rm cap}|\le p_n^m+\varepsilon\sin^n\theta\le\pi_1^c$.
- $|\partial_\theta P_{\rm cap}|\le|p'|+\varepsilon n\sin^{n-1}\theta\le\frac{n+4}{2\mu'}X_0+\frac{n}{\mu'}\varepsilon X_0\le\frac{n+5}{2\mu'}\pi_1^c=\pi_\theta^c$
  (A(ii); last step $\iff(n-5)\varepsilon\le1$). $|\partial_\varphi P_{\rm cap}|\le mp+n\varepsilon\sin^n\theta\le n\pi_1^c=\pi_\varphi^c$.
- Second derivatives (for (D2)): with A″, A(ii) and $\sin\theta\ge\frac1{28}$: $|Y_{\theta\theta}|\le196(n+2)^2p$, $|Y_{\theta\varphi}|\le7n(n+4)p$,
  $|Y_{\varphi\varphi}|\le\frac{n^2}4p$, $|E_{\theta\theta}|\le784n^2\sin^n\theta$, $|E_{\theta\varphi}|\le28n^2\sin^n\theta$, $|E_{\varphi\varphi}|\le n^2\sin^n\theta$.
- Local ratio (for (D4)). On a ball $B'_q$ around $q=(\vartheta,\varphi'_j)$ ($|\theta-\vartheta|<r_c$, $|\varphi-\varphi'_j|<28r_c$): integrating
  $|p'/p|\le14(n+4)$ gives $p(\theta)\le p(\vartheta)e^{14(n+4)r_c}$; $\sin^n\theta\le\sin^n\vartheta\,e^{28nr_c}$; $\sin m\varphi'_j=\sin n\varphi'_j=0$
  gives $|\sin m\varphi|\le28mr_c$, $|\sin n\varphi|\le28nr_c$. Hence, in the chart $z=(\theta-\vartheta,s(\varphi-\varphi'_j)/28)$,
  $|\nabla_zP_{\rm cap}|\le|\partial_\theta P|+28|\partial_\varphi P|\le C_\gamma\,\pi_0$, $\pi_0:=|P_{\rm cap}(q)|=p(\vartheta)+\varepsilon\sin^n\vartheta$, with
  $C_\gamma=\max\{(14(n+4)+196n^2r_c)e^{14(n+4)r_c},(28n+784n^2r_c)e^{28nr_c}\}\le30(n+4)$.

**6.2 Item 1 (lower bounds for $th$, all multiplied by $t$).**
- $T'^\parallel$: $|p_h'(\theta)|\ge\beta'_*-n^2\omega\frac{r_c}2=\beta'_*(1-\frac1{80\sqrt2})\ge0.991\beta'_*$ (P_h(2), Lemma B), and for
  $\varphi-\varphi'_j\in[14r_c,\frac\pi{m'}-14r_c]$: $|\cos m'\varphi|\ge\sin(14m'r_c)=\sin\frac{nr_c}2\ge\frac{nr_c}\pi$. So $|\partial_\theta(th)|\ge\frac{t\beta'_*nr_c}{2\pi}$.
- $T'^\perp$: $|p_h|\ge\beta_2^c$ (P_h(3), $r=r_c$), $|\sin m'\varphi|\ge\cos\frac{nr_c}2\ge\frac12$, so $|\partial_\varphi(th)|\ge\frac{tm'\beta_2^c}2$.
- Off tubes and balls in $R'_{ij}$ (same geometry as 5.1 with $14r_c$ in place of $r_b$ in $\varphi$): $|th|\ge t\beta_2^c\frac{nr_c}\pi$.
- Long sides: $|p_h(\vartheta_i\pm\frac{r_c}2)|\ge0.4977\beta'_*r_c$, times $\frac{nr_c}\pi$; on $\varphi=\varphi'_j\pm14r_c$: $|th|\ge t\beta_2^c\frac{nr_c}\pi$.
- Perturbation bounds: 6.1. **VALID.**

**6.3 Items 2–4.** The proofs of 5.3–5.5 apply verbatim with the substitutions of the statement, given:
- (c1) $\frac{t\beta'_*nr_c}{2\pi}>\pi_\theta^c$; (c2) $0.4977\beta'_*r_c\frac{nr_c}\pi>\Lambda_n$; (c3) $\frac{m'\beta_2^c}2>n\Lambda_n$; (c4) $\beta_2^c\frac{nr_c}\pi>\Lambda_n$
  (graphs exist and $Z(g)\cap R'_{ij}\subset\bigcup T'\cup\bigcup B'$).
- Refined location and slopes: on $T'^\parallel$, $|\theta-\vartheta_i|\le\delta'_\parallel:=\frac{\pi\Lambda_n}{0.991\beta'_*nr_c}$ and
  $|d\theta/d\varphi|\le\frac{\Lambda_n(\pi m'/(nr_c)+n)}{0.991\beta'_*nr_c/\pi-\frac{n+5}{2\mu'}\Lambda_n}$ (c5: $<\frac1{28}$); on $T'^\perp$,
  $|\varphi-\varphi'_j|\le\delta'_\perp:=\frac{\pi\Lambda_n}{2m'\beta_2^c}$ and $|d\varphi/d\theta|\le\frac{n\omega\Lambda_n/\beta_2^c+\frac{n+5}{2\mu'}\Lambda_n}{m'\beta_2^c/2-n\Lambda_n}$
  (c6: $<28$). In chart units both slopes are $<1$; the exit points are within angle $\ll0.13$ of the half-axes (c10:
  $\delta'_\parallel,\ \delta'_\perp/28\le10^{-3}r_c$).
- **Lemma D at every cap crossing** $q_{ij}=(\vartheta_i,\varphi'_j)$, chart ratio 28, $F=th$, $P=P_{\rm cap}$, $s$ chosen so that
  $\partial_{z_1}\partial_{z_2}F(0)=-28stm'p_h'(\vartheta_i)\sin m'\varphi'_j>0$: then $\sigma=28m't|p_h'(\vartheta_i)|=nt|p_h'(\vartheta_i)|\ge nt\beta'_*$;
  $F(0)=\nabla F(0)=0$ and the diagonal second derivatives vanish (they contain $p_h(\vartheta_i)$ or $\cos m'\varphi'_j$);
  $|D^3F[v,v,v]|\le t\omega(n|v_1|+28m'|v_2|)^3\le2\sqrt2tn^3\omega|v|^3$, so $Mr_c=tn\beta'_*/20\le\sigma/20$ **(D1)**;
  **(D2)** $\rho\le(784(n+4)^2+3136n^2\varepsilon)X_0\le785(n+4)^2X_0$, need $785(n+4)^2\Lambda_n\le n\beta'_*/20$ (c7);
  **(D3)** $\gamma\le\pi_\theta^c+28\pi_\varphi^c\le42(n+2)\pi_1^c$, need $42(n+2)\Lambda_n\le n\beta'_*r_c/20$ (c8);
  **(D4)** $8\gamma^2/\sigma\le8C_\gamma^2\pi_0^2/\sigma\le\pi_0$ $\Leftarrow$ $7200(n+4)^2\Lambda_n\le n\beta'_*$ (c9);
  **(D5)** $\pi_0\le\pi_1^c\le\sigma r_c^2/20$ $\Leftarrow$ $\Lambda_n\le n\beta'_*r_c^2/20$ (c11).
  $s={\rm sign}\,P_{\rm cap}(q_{ij})=-1$ (S2): the two chart quadrants where $th<0$ merge; each arc of $Z(g)\cap\bar B'_{ij}$ cuts off a
  quadrant where $h>0$. **VALID.**

**6.4 Margins and the thresholds $N_0(\eta)$.** `check_cap.py` evaluates (c1)–(c4), (D3)–(D5) in $\log_{10}$ (the others are
weaker or of the same type): at $(n,\eta)=(1008,0.01)$ all margins $\ge28.3$ (e.g. $\Lambda_{1008}\approx3.6\cdot10^{-38}$ against
$\beta_2^cnr_c/\pi=9.2\cdot10^{-10}$; (D2) needs $\Lambda_n\le2.2\cdot10^{-5}$); $(1008,0.005)$: $\ge27.9$; $(2268,0.002)$: $\ge58.1$;
$(6188,0.001)$: $\ge120.9$. Monotonicity: $\Lambda_nn^k$ is decreasing in $n$ as soon as $\sqrt n>2(k+11)/\sigma_1$ (all $n\ge100$
for $k\le3$; $e^{\Delta_n}$ and $e^{\sigma_1nr_c}$ decrease as well), while the right-hand sides of (c1)–(c11) are, for fixed $\eta$,
bounded below by $c(\eta)n^{-k}$ with $k\le3$ and $\kappa_h$ decreases in $n$. Hence, for each $\eta$, all conditions hold for
every $n\ge N_0(\eta)$ once they hold at $N_0(\eta)$ (the margins $\ge10^{27}$ absorb the $O(1)$ factors between the
right-hand sides and their lower bounds $c(\eta)n^{-k}$), and $\kappa_h\le\frac12$ is the binding one: $\kappa_h=0.1256$, $0.3088$,
$0.4961$, $0.4987$ at $(1008,0.01)$, $(1008,0.005)$, $(2268,0.002)$, $(6188,0.001)$, while $2240,6160$ (the previous multiples
of 28) violate it for $\eta=0.002,0.001$. **The stated $N_0$ values are correct (sufficient).** For Theorem 4 only the
existence of $N_0(\eta)<\infty$ matters, which is clear from the superpolynomial decay of $\Lambda_n$.

**6.5 Numerical confirmation of the one-dimensional inputs in the caps** (`check_cap.py`, $n=1008$): $\eta=0.01$:
$I_n=[0.04572,0.06557]$, $\rho_n=5$ (zeros $0.04727,\dots,0.06371$), $\min|p_h'|=2902\ge\beta'_*=354.9$, $\min|p_h|$ at the
ends of the cells $=2.8\cdot10^{-4}\ge\beta_2^c=1.48\cdot10^{-5}$; $\eta=0.005$: $\rho_n=6$, $\min|p_h'|=2869\ge273.0$.

**6.6 Southern cap.** Let $\iota(\theta,\varphi)=(\pi-\theta,\varphi)$ (an isometry of $\mathbb S^2$). $g\circ\iota=Y+\varepsilon E+t\tilde h$ with
$\tilde h=(-1)^{n-m'}h=(-1)^{m'}h$. All estimates above use $h$ only through $|p_h|,|p_h'|,|p_h''|$ and its zero grid, and Lemma D
is insensitive to the sign of $F$ (choose $s$ accordingly); (S2) holds unchanged. So the cap result holds for $g\circ\iota$ with
$\tilde h$: the cells where $\tilde h>0$ give components of $Z(g\circ\iota)$, whose images under $\iota$ are components of $Z(g)$ in
the southern cap; there are $m'(\rho_n-1)$ of them. When $m'$ is odd these are the cells with $h<0$ (remark R2).

---

## 7. Item 5: each certified curve is a connected component; distinct faces give disjoint components

I prove one abstract statement and apply it to the band ($\lambda=2$, $r=r_b$, $s=+1$, main term $Y$, faces with $Y<0$) and to
each cap ($\lambda=28$, $r=r_c$, $s=-1$, main term $th$, faces with $h>0$; southern cap via 6.6).

**Certification lemma.** Let $G$ be $C^1$ on an open set of $\mathbb S^2$ containing a coordinate rectangle grid with crossings
$c=(a_i,b_j)$, balls $B_c$ (chart radius $r$), parallel and meridian tubes as in T(a)/T(b). Assume:
- (G1) the closed balls are pairwise disjoint; a tube meets no closed ball other than its two end balls; two distinct
  tubes meet at most in corner points lying in open balls; the short sides of a tube lie in its open end balls;
- (G2) for each tube $T$, $Z(G)\cap T$ is the graph $A_T$ of a continuous function over the long side of $T$, with values in
  the open range (so $A_T$ avoids the long sides);
- (G3) in each ball, $Z(G)\cap\bar B_c$ consists of two disjoint arcs, meeting $\partial B_c$ only at their endpoints, which are the
  four points of Lemma D(b); each arc cuts off one of the two chart quadrants where the main term has sign $-s$
  (i.e. joins the boundary zeros near the two half-axes bounding that quadrant);
- (G4) each tube arc $A_T$ meets $\partial B_c$, for each end ball $B_c$, in exactly one point $x_{T,c}$, the Lemma-D(b) point near the
  half-axis along $T$; and $A_T\cap\bar B_c$ is connected.

For a cell $R$ of the grid on which the main term has sign $-s$, let $\Gamma_R$ be the union of the four tube arcs on the edges
of $R$ and the four *corner arcs* $C_c$ ($c$ a corner of $R$), $C_c$ being the arc of $Z(G)\cap\bar B_c$ that cuts off the quadrant of
$R$ at $c$. Then $\Gamma_R$ is a Jordan curve and a connected component of $Z(G)$, and $\Gamma_R\cap\Gamma_{R'}=\emptyset$ for distinct such
cells $R\ne R'$.

*Proof.* (i) *Gluing.* Let $e$ be an edge of $R$ with end corners $c,c'$, and $T=T_e$. By (G4), $A_T\cap\bar B_c$ is a connected
subset of $Z(G)\cap\bar B_c$ containing $x_{T,c}$, hence contained in the arc of (G3) through $x_{T,c}$. The quadrant of $R$ at $c$ is
bounded by the half-axes along the two edges $e,e'$ of $R$ at $c$, and it is a $-s$ quadrant; so by (G3) the arc through
$x_{T,c}$ is $C_c$, and $C_c$ joins $x_{T_e,c}$ to $x_{T_{e'},c}$. (ii) *Jordan.* Put $A'_e=A_{T_e}\setminus(B_c\cup B_{c'})$; since $A_{T_e}$ is
a graph over an interval and $A_{T_e}\cap\bar B_c$, $A_{T_e}\cap\bar B_{c'}$ are initial/final segments ending at $x_{T_e,c}$, $x_{T_e,c'}$,
$A'_e$ is the closed sub-arc from $x_{T_e,c}$ to $x_{T_e,c'}$. Thus $\Gamma_R=\bigcup_cC_c\cup\bigcup_eA'_e$ is a cyclic chain of 8 arcs
$C_{c_1},A'_{e_1},C_{c_2},\dots,A'_{e_4}$, consecutive ones sharing exactly one endpoint. Non-consecutive ones are disjoint:
$C_c\cap C_{c'}=\emptyset$ (disjoint closed balls); $A'_e\cap A'_{e'}=\emptyset$ (distinct tubes meet only inside open balls, which $A'$
avoids); $A'_e\cap C_{c''}=\emptyset$ for $c''$ not an end of $e$ ((G1)); and $A'_e\cap C_c\subset A_{T_e}\cap\partial B_c=\{x_{T_e,c}\}$ for $c$ an
end of $e$. So $\Gamma_R$ is a simple closed curve. (iii) *Open in $Z(G)$.* Let $x\in\Gamma_R$. If $x$ lies in an open ball $B_c$,
then $c$ is a corner of $R$ (tube arcs of $R$ meet only end balls; corner arcs lie in their own balls) and
$\Gamma_R\cap B_c=C_c\cap B_c$ by (i); the other arc of $Z(G)\cap\bar B_c$ is a compact set disjoint from $C_c$, so a neighbourhood
$V\subset B_c$ of $x$ has $Z(G)\cap V=C_c\cap V\subset\Gamma_R$. Otherwise $x$ lies on a tube arc $A_{T_e}$ (an endpoint of $C_c$ on
$\partial B_c$ is some $x_{T_e,c}\in A_{T_e}$), and $x$ is neither on a short side (those are in open balls) nor on a long side
(G2); so $x\in{\rm int}\,T_e$ and $Z(G)\cap{\rm int}\,T_e=A_{T_e}\cap{\rm int}\,T_e\subset\Gamma_R$. Hence $\Gamma_R$ is relatively open in
$Z(G)$; it is compact and connected, so it is a connected component of $Z(G)$. (iv) *Disjointness.* Distinct components are
equal or disjoint. Adjacent cells have opposite signs, so an edge $e$ of $R$ is not an edge of $R'$. $A'_e$ joins the disjoint
closed balls $\bar B_c,\bar B_{c'}$, so it contains a point $y$ outside all closed balls; $y\in{\rm int}\,T_e$ lies in no other tube
and in no closed ball, while $\Gamma_{R'}\subset\bigcup_{e'\subset\partial R'}T_{e'}\cup\bigcup_{c'}\bar B_{c'}$. So $y\notin\Gamma_{R'}$, $\Gamma_R\ne\Gamma_{R'}$,
hence $\Gamma_R\cap\Gamma_{R'}=\emptyset$. $\square$

**Verification of (G1)–(G4).** Band: (G1) is 5.1; (G2) is 5.3 ($|f|<r_b/2$, resp. $<r_b$, strictly); (G3) is 5.4 with $s=+1$ and
the quadrant-sign remark there; (G4) is 5.5. Caps: the same with 6.3; for (G1) the $\theta$-spacing of the $\vartheta_i$ is
$\ge\frac\pi{n+1/2}\gg r_c$ (3.7) and the $\varphi$-spacing $\frac{28\pi}n$ exceeds $56r_c$. Note that item 2's inclusion
$Z(g)\cap R\subset\bigcup T\cup\bigcup B$ (true, 5.3/6.3) is **not needed** for the component property; it only shows in addition
that each $\Gamma_R$ bounds a disc free of other zeros.

**Counting faces.** Band: rows $1\le i\le m-1$; in row $i$ the sign of $Y$ on $R_{ij}$ is ${\rm sign}(p|_{(\tau_i,\tau_{i+1})})\cdot{\rm sign}(\cos m\varphi|_{(\varphi_j,\varphi_{j+1})})$,
which alternates in $j\in\mathbb Z/2m$; so there are exactly $m$ faces with $Y<0$ per row, $m(m-1)$ in total. Caps: likewise
$m'(\rho_n-1)$ faces with $h>0$ (resp. $\tilde h>0$) per cap when $\rho_n\ge2$, none otherwise. The band curves lie in
$\{\theta_c-r_b\le\theta\le\pi-\theta_c+r_b\}$, the cap curves in $\{\theta\le\theta_1+r_c\}$ and its mirror image, and
$\theta_1+r_c<0.1<\theta_c-r_b$; so curves from different regions are disjoint too. **Item 5: VALID** (band and caps).

---

## 8. Proposition C (count) — proof

Let $n\in28\mathbb N$, $n\ge\max(1008,N_0(\eta))$. By §5–§7, $N(g)\ge m(m-1)+2m'(\rho_n-1)^+$ ($m(m-1)$ band components, $m'(\rho_n-1)^+$
in each cap, all pairwise disjoint).

*Lower bound for $\rho_n$.* $I_n\subset J_h$, $Q=Q_{n,m'}$ is increasing on $I_n$ and $\kappa_{I_n}\le\kappa_h\le\frac12<1$; P(ii)(a) gives
$\rho_n\ge\frac1\pi\int_{I_n}\sqrt Q-1-\frac1{4\pi}\log\frac{Q(b)}{Q(a)}$. Since $Q\ge n^2q(\theta)$ (3.8) and $0\le\sqrt{q}\le1$,
$\frac1\pi\int_{I_n}\sqrt Q\ge\frac n\pi\int_{\theta_a}^{\theta_1-n^{-1/2}}\sqrt{q}\ge\frac n\pi(I(\eta)-n^{-1/2})$; and $Q(b)\le(n+\frac12)^2$, $Q(a)\ge n^2q$, so
$\log\frac{Q(b)}{Q(a)}\le\log\frac{(1+1/(2n))^2}q\le\log\frac{(1+1/n)^2}q$. (If $I_n=\emptyset$ then $I(\eta)<n^{-1/2}$ and the bound is negative,
hence trivially true.) This is the stated bound.

*Display.* With $m=\frac n2$, $2m'=\frac n{14}$, $L:=\log\frac{(1+1/n)^2}q$ and $x^+\ge x$:
$m(m-1)+2m'(\rho_n-1)^+\ge\frac{n^2}4-\frac n2+\frac n{14}\big[\frac n\pi(I(\eta)-n^{-1/2})-2-\frac L{4\pi}\big]
=n^2\big(\frac14+\frac{I(\eta)}{14\pi}\big)-\frac{n^{3/2}}{14\pi}-n\big(\frac9{14}+\frac L{56\pi}\big)$. **Proposition C: VALID.**

Numerically (`check_count.py`) the actual $\rho_n$ exceed the bound by 2–6: $\eta=0.01$: $(n,\rho_n,\text{bound})=(1008,5,2.66)$,
$(2800,23,20.5)$, $(6188,62,58.9)$, $(11200,122,119.0)$, $(28000,336,330.1)$; $\eta=0.001$: $(1008,6,3.9)$, $(6188,71,67.2)$,
$(28000,374,368.3)$.

---

## 9. $c_0(1/28)$ and Theorem 4

**Constants** (`constants.py`, 30-digit tanh–sinh quadrature with the $\sqrt{\cdot}$ endpoint singularities split off;
independently re-done with adaptive Gauss–Kronrod in `xcheck_c0.py`, agreement to $10^{-15}$):
$\theta_1=0.0970632485134102$, $\sigma_1=\sigma(\theta_1)=5.06153922510093$, $\arcsin\frac1{28}=0.0357218823980788$,
$$I(0)=\int_{\arcsin(1/28)}^{\theta_1}\sqrt{1-\tfrac{1}{784\sin^2\theta}}\,d\theta=0.0475920237518910,\qquad
c_0(\tfrac1{28})=\frac{2}{28\pi}I(0)=\frac{I(0)}{14\pi}=0.00108207226169433 .$$
The other listed values are reproduced: $c_0(\frac1{12})=0.000257096$, $c_0(\frac1{20})=0.001008327$, $c_0(\frac1{24})=0.001078986$,
$c_0(\frac1{36})=0.001015420$, $\max_\mu c_0(\mu)\approx0.0010860$ at $\mu\approx0.0382$; among admissible $\mu'=\frac1{4k}$, $k$ odd,
$k=7$ is best ($k=5$: $0.001008$; $k=9$: $0.001015$). $I(\eta)$: $0.0431338$ ($\eta=0.01$), $0.0459302$ ($0.005$), $0.0471568$
($0.002$), $0.0474363$ ($0.001$).

**Theorem 4.** Fix $\eta\in(0,\theta_1-\arcsin\mu')$. For every $n\in28\mathbb N$ with $n\ge\max(1008,N_0(\eta))$, Proposition C gives
$\max_{\mathcal H_n}N\ge N(g)\ge n^2(\frac14+\frac{I(\eta)}{14\pi})-O_\eta(n^{3/2})$. These $n$ are infinitely many, so
$c_N=\limsup_n n^{-2}\max_{\mathcal H_n}N\ge\frac14+\frac{I(\eta)}{14\pi}$. As $\eta\downarrow0$, $I(\eta)\uparrow I(0)$ (monotone convergence, integrand
in $[0,1]$), hence
$$c_N\ \ge\ \frac14+\frac{I(0)}{14\pi}=\frac14+c_0(\tfrac1{28})=0.25108207226\ldots$$
The components counted are genuine connected components of $Z(g)$ (no nonsingularity assumption is used), so this is the
literal $c_N$ of `NOTE.md` §2. **Theorem 4: VALID.** (Equivalently, the "more precisely" form: for $n\equiv0\pmod{28}$ large there is
$g\in\mathcal H_n$ with $N(g)\ge\frac{n^2}4+c_0(\frac1{28})n^2-o(n^2)$, by a diagonal choice $\eta=\eta(n)\downarrow0$ slowly.)

---

## 10. Numerical evidence (summary; evidence only, not used in the proofs)

| Check | Result |
|---|---|
| Recurrence for normalised $p_n^\mu$ vs. arbitrary precision (`xcheck_mp.py`) | agreement $\sim10^{-13}$ (relative, in $\log|p|$) for $n\le112$ via library Legendre, and for $n=1008$ via 80-digit recurrence |
| Band, $n=1008$ / $2016$ (`check_band.py`) | $m/2$ zeros in $(\theta_c,\frac\pi2)$; $\tau_1=0.5388/0.5332\le\frac\pi4$; $Q(\tau_1)^{3/2}/(\frac\pi2Q'(\tau_1))=2.36/2.33\ge1$; $\min|p'(\tau_i)|/\beta_*=8.15/9.22$; $F(\frac\pi2)=0.735\ge\frac1\pi$; min spacing $\ge\frac\pi{n+1/2}$; $\max|p|=2.75\le\omega$ |
| Lemma A\* at $n=1008,2268,6188$ | $\log p-\log{\rm RHS}\in[-6.6,-3.4]$ on $\theta\in[0.03,\theta_c)$ |
| Lemmas A(ii), A″ at $n=1008,2268,6188$ | ratios $\le0.9953,0.9974,0.9986$ and $\le0.9925,0.9958,0.9974$ (true but nearly sharp as $\theta\to0$) |
| Band margins (`check_margins_band.py`) | all $\ge10^{6.6}$ at $n=1008$, increasing in $n$ |
| Cap margins (`check_cap.py`) | all $\ge10^{27.9}$ at $(1008,0.01),(1008,0.005)$; $\ge10^{58}$ at $(2268,0.002)$; $\ge10^{120}$ at $(6188,0.001)$ |
| Certified count / $n^2$ (`check_count.py`) | $\eta=0.001$: $0.24986,\,0.25048,\,0.25073,\,0.25083,\,0.25093$ at $n=1008,2800,6188,11200,28000$ (limit $0.2510785$ for this $\eta$; $0.2510821$ as $\eta\to0$) |

---

## 11. Final assessment (level 2)

All statements in `blind_statements_T4.md` that decide Theorem 4 were reconstructed with complete proofs from classical
inputs (§1.2): Lemma D (§2); the one-dimensional lemmas (§3); the signs (S1), (S2) (§4); Lemma T(a) items 1–4 for all
$n\in28\mathbb N$, $n\ge1008$ (§5); Lemma T(b) items 1–4 for $n\ge N_0(\eta)$, with the stated $N_0$ values confirmed (§6); item 5,
i.e. that each certified closed curve is a Jordan curve and a whole connected component of $Z(g)$ and that distinct faces
give disjoint components (§7, via a certification lemma that uses only the tube/ball descriptions); Proposition C including
the bound on $\rho_n$ (§8); and the value $c_0(1/28)=0.0010820723$ with the limit giving $c_N\ge0.2510820723$ (§9).

**Verdicts: Lemma T(a) VALID; Lemma T(b) VALID; Proposition C VALID; Theorem 4 VALID. Level 2. No constant needed
correction.** Points to check when comparing with the written proof: R1 (the hypothesis (D4) of Lemma D at band crossings
needs the local gradient bound $\gamma\le2.1\varepsilon nE(p_{ij})$, not the global $C^1$ bound; in the caps it needs the ratio bound
$\gamma\le30(n+4)\pi_0$ from Lemma A(ii)); R2 (southern cap sign convention when $m'$ is odd, cosmetic); R3 (the gain over
$n^2/4$ appears only for large $n$; at $n=1008$ the certified count is $0.24979n^2$); R4 ($\kappa_h<1$ would suffice in the
Prüfer step; $\kappa_h\le\frac12$ is what fixes the stated $N_0$).

