# Blind reconstruction — N089 (= P067-Q14), statements H1 and H2

- **Role:** blind reconstructor, **level 1** (I was given only the original hypotheses and the two claimed conclusions;
  no lemma statements, no proofs).
- **Read:** `targets/ROLES.md`; `NOTE.md` §§0–3 only; `data/pdf/P067.txt` (§5, printed pp. 21–23); published literature
  (cited where used).
- **Not read:** `NOTE.md` §§4–6, `constructor_A.md`, `constructor_A_lemmaT.md`, `audit_hostile.md`, anything in `code_A/`.
  Hence the comparison "independent reconstruction vs. written proof" required by `ROLES.md` is **not** made here; it is left
  to the coordinator.
- **Scratch code:** `code_blind/` (small scripts, run at `nice -n 10` on at most 2 cores).

## Verdicts (summary; details in §§1–4)

| statement | verdict | key idea |
|---|---|---|
| H1 | **VALID** | every point of $Z(g)$ sees both signs of $g$ (strong maximum principle), so each component of $Z(g)$ survives small perturbations; nonsingular harmonics are dense (parametric transversality); for nonsingular $g$, Alexander duality gives $D=N+1$ |
| H2 | **VALID** | structural stability of $Z(Y)$ away from its singular points + "no nodal domain in a small disc" (Poincaré inequality); then count latitude edges: every oval of a nearby nonsingular $g$ uses $\ge1$ latitude edge, at most $2m$ ovals use exactly one (each such oval uses two of the $4m$ polar meridian edges), and there are $2m(n-m)$ latitude edges, so $N\le m(n-m)+m$ |

---

## 0. Conventions and standard facts used

$\lambda:=n(n+1)$. Spherical coordinates $x=(\sin\theta\cos\varphi,\sin\theta\sin\varphi,\cos\theta)$, metric
$d\theta^2+\sin^2\theta\,d\varphi^2$; $\mathrm N=e_3$, $\mathrm S=-e_3$. "Disc" $B(x,\rho)$ = open geodesic disc.
$\mathcal H_n$, $Z(g)$, $N(g)$, $D(g)$, "nonsingular" are as in `NOTE.md` §2. Since $N(-g)=N(g)$ and $D(-g)=D(g)$, the sign
convention for $P_n^m$ is irrelevant; I use $P_n^m(t)=(1-t^2)^{m/2}P_n^{(m)}(t)$.

- **(F1) Finite dimension.** $\dim\mathcal H_n=2n+1$, $\mathcal H_n$ is invariant under $g\mapsto g\circ R$, $R\in SO(3)$, and
  $\{P_n^k(\cos\theta)\cos k\varphi,\ P_n^k(\cos\theta)\sin k\varphi\}$ is a basis. All norms on $\mathcal H_n$ are equivalent;
  in particular every continuous seminorm (e.g. $\|g\|_{C^0(S^2)}$, or $\sup_K|\partial_\theta g|$, $\sup_K|\partial_\varphi g|$
  for a compact $K\subset\{0<\theta<\pi\}$) is $\le C\|g\|$ for any fixed norm $\|\cdot\|$.
- **(F2) Unique continuation.** If $g\in\mathcal H_n$ vanishes on a nonempty open $V\subset S^2$, then $g=0$. (The homogeneous
  polynomial $p$ with $p|_{S^2}=g$ vanishes on the open cone $\{tv:t>0,v\in V\}\subset\mathbb R^3$, hence $p\equiv0$.)
- **(F3) Strong maximum principle** (E. Hopf; Gilbarg–Trudinger, *Elliptic PDE of second order*, Thm. 3.5). If $L=a^{ij}\partial_{ij}+b^i\partial_i$
  is uniformly elliptic with bounded coefficients on a connected open set $\Omega$, $Lu\le0$ in $\Omega$ and $u$ attains its
  minimum over $\Omega$ at an interior point, then $u$ is constant. In local coordinates $\Delta_{S^2}$ has this form (no
  zero-order term).
- **(F4) Plane topology.** Jordan curve theorem and Schoenflies theorem in $S^2$; Alexander duality (Hatcher, *Algebraic Topology*,
  Thm. 3.44): for a compact, locally contractible, nonempty proper $K\subset S^2$, $\tilde H_0(S^2\setminus K;\mathbb Z)\cong\check H^1(K;\mathbb Z)$.
  **Crossing lemma** (H. Maehara, Amer. Math. Monthly 91 (1984) 641–643, lemma used there, proved from Brouwer's fixed point
  theorem): in the square $[-1,1]^2$, a path joining the left side to the right side and a path joining the bottom side to the
  top side intersect.
- **(F5) Courant's nodal domain theorem** (Courant–Hilbert, Vol. I, Ch. VI §6; Chavel, *Eigenvalues in Riemannian Geometry*,
  Ch. I): an eigenfunction of $-\Delta$ on a closed surface with eigenvalue $\lambda_k$ (eigenvalues listed with multiplicity,
  $\lambda_1<\lambda_2\le\dots$) has at most $k$ nodal domains. On $S^2$, $\lambda=n(n+1)$ first occurs at index
  $k=1+\sum_{l<n}(2l+1)=n^2+1$, hence $D(g)\le n^2+1$ for every $g\in\mathcal H_n\setminus\{0\}$.
- **(F6)** A compact smooth 1-manifold without boundary is a finite disjoint union of circles (Milnor, *Topology from the
  differentiable viewpoint*, Appendix).
- **(F7) Sard / dimension count.** If $E$ is a smooth (second countable) manifold with $\dim E<d$ and $\pi:E\to\mathbb R^d$ is
  smooth, then $\pi(E)$ has Lebesgue measure $0$ (every point is critical).
- **(F8)** In a compact Hausdorff space the component of a point equals its quasi-component (the intersection of all clopen
  sets containing it) (Engelking, *General Topology*, Thm. 6.1.23).

---

## 1. Statement H1 — proof

Throughout §1, $n\ge1$ (for $n=0$, $\mathcal H_0$ = constants, $Z(g)=\emptyset$ for $g\ne0$, $N=0$, $D=1$, every $g\ne0$ is
nonsingular, and everything is trivial).

**Lemma 1.1 (sign change at every nodal point).** Let $g\in\mathcal H_n\setminus\{0\}$, $x_0\in Z(g)$ and $V\ni x_0$ open.
Then $V$ contains points with $g>0$ and points with $g<0$.

*Proof.* Take $\rho\in(0,\pi/2)$ with $B=B(x_0,\rho)\subset V$. Suppose $g\ge0$ on $B$. Then $\Delta g=-\lambda g\le0$ on $B$,
and $g$ attains its minimum over $B$, namely $0$, at the interior point $x_0$. In stereographic coordinates $z$ centred at $x_0$
(projection from $-x_0$), $B$ is a Euclidean disc and $\Delta_{S^2}=\tfrac14(1+|z|^2)^2\Delta_{\mathbb R^2}$, so $g$ is
superharmonic in the Euclidean sense there, and (F3) (here just the classical strong minimum principle) gives $g\equiv0$ on $B$;
by (F2) $g=0$, a contradiction. Applying this to $-g$ excludes $g\le0$ on $B$. $\square$

**Lemma 1.2 (separating finitely many components).** Let $Z\subset S^2$ be compact and $K_1,\dots,K_k$ distinct components of
$Z$. There are pairwise disjoint open sets $U_1,\dots,U_k\subset S^2$ with $K_i\subset U_i$ and $Z\subset U_1\cup\dots\cup U_k$.

*Proof.* Fix $x_i\in K_i$. For $i\ne j$, $x_j\notin K_i$, which by (F8) is the quasi-component of $x_i$; so there is a set
$C_{ij}$, clopen in $Z$, with $x_i\in C_{ij}$, $x_j\notin C_{ij}$. As $K_i$ is connected and meets the clopen set $C_{ij}$,
$K_i\subset C_{ij}$; as $K_j$ is connected and meets the clopen set $Z\setminus C_{ij}$, $K_j\cap C_{ij}=\emptyset$. Put
$C_i=\bigcap_{j\neq i}C_{ij}$ (clopen, $\supset K_i$, disjoint from $K_j$ for $j\ne i$), then $E_1=C_1\cup\big(Z\setminus\bigcup_l C_l\big)$,
$E_i=C_i\setminus(C_1\cup\dots\cup C_{i-1})$ for $i\ge2$. The $E_i$ are clopen in $Z$ (hence compact), pairwise disjoint, cover
$Z$, and $K_i\subset E_i$ (because $K_i\cap C_l=\emptyset$ for $l\ne i$). With $d=\min_{i\ne j}\operatorname{dist}(E_i,E_j)>0$,
$U_i=\{x:\operatorname{dist}(x,E_i)<d/3\}$ works. $\square$

**Proposition 1.3 (components survive small perturbations).** Let $g\in\mathcal H_n\setminus\{0\}$ and let $K_1,\dots,K_k$ be
distinct components of $Z(g)$. For any norm $\|\cdot\|$ on $\mathcal H_n$ there is $\eta>0$ such that every $g'\in\mathcal H_n$
with $\|g'-g\|<\eta$ satisfies $N(g')\ge k$.

*Proof.* Take $U_1,\dots,U_k$ from Lemma 1.2 (with $Z=Z(g)$). For each $i$ pick $x_i\in K_i$ and a closed disc
$\bar B_i=\bar B(x_i,\rho_i)\subset U_i$. By Lemma 1.1 there are $p_i,q_i\in\bar B_i$ with $g(p_i)>0>g(q_i)$. The set
$F=S^2\setminus(U_1\cup\dots\cup U_k)$ is compact and disjoint from $Z(g)$, so $c:=\min_F|g|>0$ (put $c=\infty$ if $F=\emptyset$).
Let $c'=\min_i\min(g(p_i),-g(q_i))>0$ and, using (F1), $\eta>0$ such that $\|h\|<\eta\Rightarrow\|h\|_{C^0(S^2)}<\min(c,c')$.
If $\|g'-g\|<\eta$ then: (a) $g'\ne0$ on $F$, so $Z(g')\subset\bigcup U_i$; (b) $g'(p_i)>0>g'(q_i)$, and $\bar B_i$ is
path-connected, so $g'$ vanishes somewhere in $\bar B_i\subset U_i$. Every component of $Z(g')$ is connected and contained in
the disjoint union of the open sets $U_i$, hence in exactly one $U_i$; by (b) each $U_i$ contains at least one component. So
$Z(g')$ has at least $k$ components. $\square$

**Lemma 1.4 (nonsingular harmonics are dense).** The set $\Sigma_n=\{g\in\mathcal H_n:\exists x,\ g(x)=0,\ \nabla g(x)=0\}$ has
Lebesgue measure zero (it is also closed). Hence nonsingular harmonics are dense in $\mathcal H_n$.

*Proof.* For $x\in S^2$ let $L_x:\mathcal H_n\to\mathbb R\times T_x^*S^2$, $L_x g=(g(x),d_xg)$. *$L_x$ is onto.* Pick
$R\in SO(3)$ with $Re_3=x$. Then $(g\circ R)(e_3)=g(x)$ and $d_{e_3}(g\circ R)=d_xg\circ dR_{e_3}$ with $dR_{e_3}$ an isomorphism,
and $g\mapsto g\circ R$ is an automorphism of $\mathcal H_n$ (F1); so it suffices to take $x=e_3$, where
$T_{e_3}S^2=\mathrm{span}(e_1,e_2)$. The elements $F_0=P_n(x_3)$, $F_1=x_1P_n'(x_3)$, $F_2=x_2P_n'(x_3)$ of $\mathcal H_n$
(these are $P_n^0(\cos\theta)$, $P_n^1(\cos\theta)\cos\varphi$, $P_n^1(\cos\theta)\sin\varphi$ written on $S^2$) satisfy, with
$P_n(1)=1$, $P_n'(1)=n(n+1)/2\ne0$:
$L_{e_3}F_0=(1,0,0)$, $L_{e_3}F_1=(0,\tfrac{n(n+1)}2,0)$, $L_{e_3}F_2=(0,0,\tfrac{n(n+1)}2)$
(the tangential derivative at $e_3$ of a function on $S^2$ equals the derivative of any smooth extension in the directions $e_1,e_2$;
$\partial_{x_1}P_n(x_3)=0$, etc.). So $L_{e_3}$ has rank 3.
*Dimension count.* Let $E=\{(x,g)\in S^2\times\mathcal H_n: g(x)=0,\ d_xg=0\}$. Over a coordinate chart $(u_1,u_2)$ on
$W\subset S^2$, $E\cap(W\times\mathcal H_n)=\Psi^{-1}(0)$ with $\Psi(x,g)=(g(x),\partial_{u_1}g(x),\partial_{u_2}g(x))$; $\Psi$ is
smooth and its partial differential in $g$ is (in coordinates) $L_x$, which is onto, so $0$ is a regular value and $E$ is a
smooth submanifold of dimension $2+(2n+1)-3=2n$. $\Sigma_n=\pi(E)$ with $\pi(x,g)=g$ smooth; since $2n<2n+1$, (F7) gives
$|\Sigma_n|=0$. Closedness: if $g_k\in\Sigma_n$, $g_k\to g$, with witnesses $x_k\to x$ (subsequence), then $g(x)=0$, $\nabla g(x)=0$
by uniform convergence of $g_k,\nabla g_k$ (F1). $\square$

**Lemma 1.5 ($N=D-1$ for nonsingular $g$).** If $g\in\mathcal H_n$ is nonsingular, then $Z(g)$ is a disjoint union of $N(g)<\infty$
smooth Jordan curves and $D(g)=N(g)+1$.

*Proof.* $0$ is a regular value of $g:S^2\to\mathbb R$, so $Z(g)$ is a compact smooth 1-submanifold; by (F6) it is a finite
disjoint union of circles $\Gamma_1,\dots,\Gamma_N$, $N=N(g)\ge1$ ($Z(g)\neq\emptyset$ since $\int_{S^2}g=0$, $g\ne0$). $Z(g)$ is
locally contractible and $\ne S^2$, so (F4) gives $\tilde H_0(S^2\setminus Z(g))\cong\check H^1(Z(g))\cong\mathbb Z^{N}$. The open
set $S^2\setminus Z(g)$ is locally path-connected, so its components are its path components and their number is
$1+\operatorname{rank}\tilde H_0=N+1$. $\square$

**Theorem 1.6 (H1).** (i) For every $g\in\mathcal H_n\setminus\{0\}$, $N(g)\le n^2$; in particular $N(g)<\infty$.
(ii) For every $g\in\mathcal H_n\setminus\{0\}$ and every norm on $\mathcal H_n$ there is $\eta>0$ with $N(g')\ge N(g)$ whenever
$\|g'-g\|<\eta$. (iii) $\max_{g\in\mathcal H_n\setminus\{0\}}N(g)$ exists and is attained by a nonsingular harmonic.
(iv) For nonsingular $g$, $N(g)=D(g)-1$, and $\max_gN(g)=\max\{D(g)-1:\ g\in\mathcal H_n\ \text{nonsingular}\}$.

*Proof.* (i) If $Z(g)$ had $k$ distinct components, Proposition 1.3 gives $\eta$; by Lemma 1.4 pick a nonsingular $g'$ with
$\|g'-g\|<\eta$; then $k\le N(g')=D(g')-1\le n^2$ by Lemma 1.5 and (F5). So $Z(g)$ has at most $n^2$ components.
(ii) Proposition 1.3 with $k=N(g)$, which is finite by (i).
(iii) By (i), $N$ takes values in $\{0,\dots,n^2\}$ on $\mathcal H_n\setminus\{0\}$, so $M=\max N$ exists; let $N(g_*)=M$.
Take $\eta$ from (ii) for $g_*$ and (Lemma 1.4) a nonsingular $g'$ with $\|g'-g_*\|<\eta$; then $M\ge N(g')\ge N(g_*)=M$.
(iv) The first claim is Lemma 1.5. By (iii), $M=\max\{N(g):g\text{ nonsingular}\}=\max\{D(g)-1:g\text{ nonsingular}\}$. $\square$

*Remarks on H1.* (1) The proof uses (F5) only to get finiteness of $N(g)$ for singular $g$; alternatively one may quote
finiteness of the number of components of a real algebraic set (Whitney 1957, or the Milnor–Thom bound). (2) Note that (i) is
obtained *without* the inequality $N\le D-1$ for singular $g$. (3) Only the sup-norm closeness was used, so any norm works by (F1).

**Verdict H1: VALID** (complete independent proof above).

---

## 2. Statement H2 — proof

Fix $1\le m\le n$ and $Y=Y_{n,m}=P_n^m(\cos\theta)\cos m\varphi$.

### 2.1 The nodal picture of $Y$

Write $Y(\theta,\varphi)=f(\theta)\cos m\varphi$ with $f(\theta)=\sin^m\theta\;Q(\cos\theta)$, $Q:=P_n^{(m)}$ (a polynomial of degree
$n-m$).

*Fact 2.1.* $Q$ has exactly $n-m$ zeros $1>t_1>\dots>t_{n-m}>-1$, all simple. (Proof: $P_n$ has $n$ simple zeros in $(-1,1)$;
by Rolle, $P_n^{(k)}$ has a zero strictly between consecutive zeros of $P_n^{(k-1)}$, i.e. at least $n-k$ distinct zeros in
$(-1,1)$; as $\deg P_n^{(k)}=n-k$ these are all its zeros and they are simple. Induct on $k\le m$.)

Put $\theta_i=\arccos t_i$, so $0<\theta_1<\dots<\theta_{n-m}<\pi$, and $\theta_0:=0$, $\theta_{n-m+1}:=\pi$. For $0<\theta<\pi$,
$f(\theta)=0\iff\theta\in\{\theta_1,\dots,\theta_{n-m}\}$, and $f'(\theta_i)=-\sin^{m+1}\theta_i\,Q'(t_i)\neq0$.
Put $\varphi_j=(2j+1)\pi/(2m)$, $j\in\mathbb Z/2m$: these are the zeros of $\cos m\varphi$ in $\mathbb R/2\pi$, and
$\sin m\varphi_j=\pm1$. Since $m\ge1$, $Y(\mathrm N)=Y(\mathrm S)=0$. Hence
$$Z(Y)=\textstyle\bigcup_{i=1}^{n-m}L_i\ \cup\ \bigcup_{j\in\mathbb Z/2m}M_j,\qquad L_i=\{\theta=\theta_i\},\quad M_j=\{\varphi=\varphi_j,\ 0\le\theta\le\pi\}$$
($n-m$ latitude circles and $2m$ meridian half-circles from N to S). Crossings $X_{ij}=(\theta_i,\varphi_j)$. *L-edges*: the
$2m(n-m)$ arcs of the $L_i$ between consecutive crossings; *M-edges*: the $2m(n-m+1)$ arcs $\{\varphi=\varphi_j,\theta_i\le\theta\le\theta_{i+1}\}$,
$0\le i\le n-m$; the $4m$ M-edges with $i=0$ or $i=n-m$ (incident to a pole) are *polar*. (For $m=1$ the poles are regular points
of $Z(Y)$; this plays no role below.)

### 2.2 Two topological/analytic tools

**Lemma E (no small nodal domains).** Let $g\in\mathcal H_n\setminus\{0\}$, $x\in S^2$, $0<\rho\le 1/(n+1)$. No nodal domain of
$g$ is contained in $B(x,\rho)$.

*Proof.* Let $\Omega\subset B(x,\rho)$ be a nodal domain and $u=g\mathbf 1_\Omega$. $u$ is Lipschitz on $S^2$: if $y\in\Omega$,
$z\notin\bar\Omega$, the minimizing geodesic from $y$ to $z$ meets $\partial\Omega\subset Z(g)$ at some $w$, so
$|u(y)-u(z)|=|g(y)-g(w)|\le\|\nabla g\|_\infty d(y,z)$; the other cases are clear. Hence $u\in H^1(S^2)$, $\nabla u=\mathbf 1_\Omega\nabla g$
a.e. (on $\{u=0\}$, $\nabla u=0$ a.e.: Gilbarg–Trudinger Lemma 7.7). Integrating by parts on the closed surface,
$\int|\nabla u|^2=\int\langle\nabla u,\nabla g\rangle=-\int u\,\Delta g=\lambda\int u^2$, and $u\not\equiv0$.
Choose a great circle $C$ through $x$ and coordinates $(\alpha,\beta)$, $\alpha\in(-\tfrac\pi2,\tfrac\pi2)$ the signed distance to $C$,
$\beta\in\mathbb R/2\pi$; metric $d\alpha^2+\cos^2\alpha\,d\beta^2$, area $\cos\alpha\,d\alpha\,d\beta$. Points of $B(x,\rho)$ have
$|\alpha|<\rho$, so $u=0$ for $|\alpha|\ge\rho$. For a.e. $\beta$, $\alpha\mapsto u(\alpha,\beta)$ is Lipschitz on $[-\rho,\rho]$ and
vanishes at $\pm\rho$, so $\int|\partial_\alpha u|^2d\alpha\ge(\pi/2\rho)^2\int u^2d\alpha$. Therefore
$$\lambda\!\int\! u^2=\!\int\!|\nabla u|^2\ \ge\!\iint|\partial_\alpha u|^2\cos\alpha\,d\alpha d\beta\ \ge\ \cos\rho\Big(\frac{\pi}{2\rho}\Big)^2\!\iint u^2\,d\alpha d\beta\ \ge\ \frac{\pi^2\cos\rho}{4\rho^2}\int u^2 .$$
With $\rho\le1/(n+1)\le1/2$: $\pi^2\cos\rho/(4\rho^2)\ge 2.16\,(n+1)^2>n(n+1)=\lambda$, a contradiction. $\square$

**Lemma P (no crossing pairing).** Let $Q\subset S^2$ be a closed coordinate rectangle $\{|\theta-\theta_*|\le\delta,|\varphi-\varphi_*|\le\delta\}$
($0<\theta_*\pm\delta<\pi$) and let $p_{\rm N},p_{\rm E},p_{\rm S},p_{\rm W}$ be interior points of its sides
$\{\theta=\theta_*-\delta\}$, $\{\varphi=\varphi_*+\delta\}$, $\{\theta=\theta_*+\delta\}$, $\{\varphi=\varphi_*-\delta\}$. There are no two disjoint
arcs in $Q$, one joining $p_{\rm N}$ to $p_{\rm S}$ and one joining $p_{\rm W}$ to $p_{\rm E}$.

*Proof.* In the coordinates $(\varphi,\theta)$, $Q$ is affinely a square; the two arcs would be a bottom-to-top path and a
left-to-right path, which must intersect (crossing lemma, (F4)). $\square$

### 2.3 A neighbourhood of $Z(Y)$ and the choice of $U$

Let $\mathrm{gap}=\min_{0\le i\le n-m}(\theta_{i+1}-\theta_i)>0$. Fix $\delta>0$ with
(δ1) $\delta<\mathrm{gap}/3$; (δ2) $\delta<\pi/(4m)$; (δ3) $\delta<1/(2n+2)$; (δ4) $f'\neq0$ on $[\theta_i-\delta,\theta_i+\delta]$,
$1\le i\le n-m$ (possible as $f'(\theta_i)\neq0$). Angles $\varphi$ are taken mod $2\pi$. Define the closed pieces
- caps $C_{\rm N}=\{\theta\le\delta\}$, $C_{\rm S}=\{\theta\ge\pi-\delta\}$;
- boxes $Q_{ij}=\{|\theta-\theta_i|\le\delta,\ |\varphi-\varphi_j|\le\delta\}$ ($1\le i\le n-m$);
- L-strips $R^L_{ij}=\{|\theta-\theta_i|\le\delta,\ \varphi_j+\delta\le\varphi\le\varphi_{j+1}-\delta\}$ ($1\le i\le n-m$);
- M-strips $R^M_{ij}=\{\theta_i+\delta\le\theta\le\theta_{i+1}-\delta,\ |\varphi-\varphi_j|\le\delta\}$ ($0\le i\le n-m$).

(δ1)–(δ2) make all these nondegenerate with pairwise disjoint interiors ($\varphi_{j+1}-\varphi_j=\pi/m>2\delta$). Each side of a box
is an entire end-side of an adjacent strip: the side $\theta=\theta_i-\delta$ of $Q_{ij}$ is the end $\theta=\theta_i-\delta$ of
$R^M_{i-1,j}$, the side $\theta=\theta_i+\delta$ is the end of $R^M_{ij}$, the sides $\varphi=\varphi_j\mp\delta$ are the ends of
$R^L_{i,j-1}$, $R^L_{ij}$. The ends $\theta=\delta$ of $R^M_{0j}$ lie on $\partial C_{\rm N}$, the ends $\theta=\pi-\delta$ of
$R^M_{n-m,j}$ on $\partial C_{\rm S}$. Let $W$ be the union of all pieces and $K=S^2\setminus\operatorname{int}W$.

(G1) $Z(Y)\subset\operatorname{int}W$: poles are interior to caps; a point of $L_i$ lies in the interior of a box or of an L-strip,
or on the common side of a box and an L-strip, in which case the union of these two pieces is a neighbourhood of it; likewise for
points of $M_j$ (box / M-strip / cap, e.g. $C_{\rm N}\cup R^M_{0j}$ is a neighbourhood of $(\delta,\varphi_j)$). So $K$ is compact, $K\cap Z(Y)=\emptyset$ and $c_K:=\min_K|Y|>0$. Note that the points of $\partial C_{\rm N}$
with $|\varphi-\varphi_j|>\delta$ for all $j$ belong to $K$ (the points $(\delta+s,\varphi)$, $s>0$ small, lie in no piece), and so
do the long sides of all strips (the points just outside a long side lie in no piece).

(G2) On $R^L_{ij}$: $\partial_\theta Y=f'(\theta)\cos m\varphi$ with $f'\ne0$ (δ4) and $\cos m\varphi\ne0$ (no $\varphi_k$ in
$[\varphi_j+\delta,\varphi_{j+1}-\delta]$), so $|\partial_\theta Y|\ge c_1>0$; and $f(\theta_i\pm\delta)$ are nonzero of opposite signs
($f$ strictly monotone on $[\theta_i-\delta,\theta_i+\delta]$, vanishing only at $\theta_i$), while $\cos m\varphi$ has constant sign on
$[\varphi_j+\delta,\varphi_{j+1}-\delta]$; so $Y(\theta_i-\delta,\cdot)$ and $Y(\theta_i+\delta,\cdot)$ have opposite constant signs there,
with $|Y|\ge c_2>0$.

(G3) On $R^M_{ij}$: $\partial_\varphi Y=-mf(\theta)\sin m\varphi$ with $f\neq0$ on $[\theta_i+\delta,\theta_{i+1}-\delta]$ and
$|\sin m\varphi|\ge\cos(\pi/4)$ for $|\varphi-\varphi_j|\le\delta$ (δ2), so $|\partial_\varphi Y|\ge c_3>0$; and
$\cos(m\varphi_j\pm m\delta)=\mp\sin(m\varphi_j)\sin(m\delta)$ are nonzero of opposite signs, so $Y(\cdot,\varphi_j\pm\delta)$ have
opposite constant signs on $[\theta_i+\delta,\theta_{i+1}-\delta]$, with $|Y|\ge c_4>0$.

(G4) Each box lies in $B(X_{ij},\rho_n)$ and each cap in $B(\text{pole},\rho_n)$, where $\rho_n:=1/(n+1)$: for $(\theta,\varphi)\in Q_{ij}$,
$d\big((\theta,\varphi),X_{ij}\big)\le|\theta-\theta_i|+\sin\theta_i|\varphi-\varphi_j|\le2\delta<\rho_n$ by (δ3).

Let $\varepsilon_0=\min(c_K,c_1,c_2,c_3,c_4)$. By (F1) there is $\eta_0>0$ such that $\|g-Y\|<\eta_0$ implies
$\|g-Y\|_{C^0(S^2)}<\varepsilon_0$ and $|\partial_\theta(g-Y)|,|\partial_\varphi(g-Y)|<\varepsilon_0$ on $\{\delta\le\theta\le\pi-\delta\}$.
Define
$$U:=\{g\in\mathcal H_n:\ \|g-Y\|<\eta_0\}\qquad(\text{open; }0\notin U\text{ since }|Y|\ge c_K\ge\varepsilon_0\text{ on }K\neq\emptyset).$$

### 2.4 Structure of $Z(g)$ for $g\in U$

(S0) $g\ne0$ on $K$, so $Z(g)\subset\operatorname{int}W$.

(S1) $Z(g)\cap R^L_{ij}$ is the graph $\{\theta=h(\varphi)\}$ of a $C^1$ function on $[\varphi_j+\delta,\varphi_{j+1}-\delta]$ with
$|h-\theta_i|<\delta$. Indeed, for fixed $\varphi$, $\partial_\theta g$ has the constant sign of $\partial_\theta Y$ (as
$|\partial_\theta(g-Y)|<c_1$) and $g(\theta_i\pm\delta,\varphi)$ has the sign of $Y(\theta_i\pm\delta,\varphi)$ (as $|g-Y|<c_2$),
these two signs being opposite (G2); so there is exactly one zero, and the implicit function theorem gives $h\in C^1$. Call this arc the **L-piece** of the L-edge.

(S2) Likewise $Z(g)\cap R^M_{ij}$ is a graph $\{\varphi=k(\theta)\}$, $|k-\varphi_j|<\delta$, over $[\theta_i+\delta,\theta_{i+1}-\delta]$:
the **M-piece** (polar M-piece if $i\in\{0,n-m\}$).

(S3) For each box $Q=Q_{ij}$, $Z(g)\cap\partial Q$ consists of exactly four points $p_{\rm N},p_{\rm E},p_{\rm S},p_{\rm W}$, one interior
point of each side (by (S1), (S2), since each side is an end-side of a strip); at each of them $Z(g)$ is a $C^1$ curve crossing the
side transversally (it is locally a graph over the coordinate along which the side is not constant, because $\partial_\varphi g\ne0$,
resp. $\partial_\theta g\ne0$, there). $p_{\rm N},p_{\rm S}$ are endpoints of M-pieces (on meridian $j$), $p_{\rm W},p_{\rm E}$ of L-pieces
(on latitude $i$).

(S4) For each cap $C$, $Z(g)\cap\partial C$ consists of exactly $2m$ points, the endpoints of the $2m$ polar M-pieces at $C$
(points of $\partial C$ outside the M-strips lie in $K$), with transversal crossing.

(S5) **If moreover $g$ is nonsingular**: $Z(g)\cap Q_{ij}$ is the union of two disjoint arcs, each joining one of $p_{\rm N},p_{\rm S}$
to one of $p_{\rm E},p_{\rm W}$; and $Z(g)\cap C$ is the union of $m$ disjoint arcs joining the $2m$ points of (S4) in pairs.

*Proof of (S5).* Let $P$ be a box or a cap (a closed topological disc) and $F=Z(g)\cap\partial P$ (4 or $2m$ points). By Lemma 1.5
$Z(g)$ is a finite disjoint union of smooth circles. For a circle $\Gamma\subset Z(g)$, $\Gamma\cap\partial P\subset F$ is finite and
$\Gamma\setminus F$ is a finite union of open arcs, each inside $\operatorname{int}P$ or inside $S^2\setminus P$; by transversality,
at each point of $F$ exactly one of the two adjacent arcs of $\Gamma$ enters $P$. Hence $Z(g)\cap P$ = ($|F|/2$ closed arcs with
endpoints in $F$, each point of $F$ being an endpoint of exactly one of them) $\sqcup$ (circles $\Gamma\subset\operatorname{int}P$).
*No circle in $\operatorname{int}P$:* $S^2\setminus\operatorname{int}P$ is connected and misses $\Gamma$, so by the Jordan curve theorem
one component $\Delta$ of $S^2\setminus\Gamma$ satisfies $\Delta\subset\operatorname{int}P$. By (F2) some $y\in\Delta$ has $g(y)\ne0$; its
nodal domain $\Omega$ is connected and disjoint from $\Gamma\subset Z(g)$, so $\Omega\subset\Delta\subset P\subset B(\cdot,\rho_n)$ (G4),
contradicting Lemma E. For a box, $|F|=4$, so there are two arcs; by Lemma P they do not realise the pairing
$\{p_{\rm N}p_{\rm S},\,p_{\rm W}p_{\rm E}\}$; the two remaining pairings are as stated. $\square$

So, for nonsingular $g\in U$, $Z(g)$ is the union of the following arcs ("pieces"): $2m(n-m)$ L-pieces, $2m(n-m+1)$ M-pieces
(strip pieces), two box pieces per box and $m$ cap pieces per cap. Every endpoint of a piece is an endpoint of exactly one strip
piece and exactly one box/cap piece (by (S3)–(S5)), and pieces meet only at endpoints. Hence every component (oval) $\gamma$ of
$Z(g)$ is a cyclic chain of pieces in which strip pieces and box/cap pieces alternate; in particular **every oval contains a strip
piece**, and every piece lies on exactly one oval.

### 2.5 The count

For an oval $\gamma$ let $\ell(\gamma)$ be the number of L-pieces on $\gamma$; then $\sum_\gamma\ell(\gamma)=2m(n-m)$.

**Case $m<n$.**

*Claim A: $\ell(\gamma)\ge1$ for every oval.* $\gamma$ contains a strip piece. If it is an L-piece we are done. If it is an M-piece,
one of its endpoints lies on a box (every M-edge has an endpoint at a crossing because $n-m\ge1$), the box piece of $\gamma$ at that
point ends (S5) at a point $p_{\rm E}$ or $p_{\rm W}$, which is an endpoint of an L-piece of $\gamma$.

*Claim B: if $\ell(\gamma)=1$, then $\gamma$ contains two distinct polar M-pieces.* Let the L-piece of $\gamma$ lie on the L-edge of
$L_i$ between $X_{ij}$ and $X_{i,j+1}$; its endpoints are $p_{\rm E}(Q_{ij})$ and $p_{\rm W}(Q_{i,j+1})$. By (S5) the box piece of
$\gamma$ at $p_{\rm E}(Q_{ij})$ ends at $p_{\rm N}(Q_{ij})$ or $p_{\rm S}(Q_{ij})$, the endpoint of an M-piece $\mu\subset\gamma$ on meridian
$j$. If $\mu$ were not polar, its other endpoint would be $p_{\rm S}(Q_{i-1,j})$ or $p_{\rm N}(Q_{i+1,j})$, and by (S5) the box piece
there leads to an L-piece on $L_{i\mp1}$, a second L-piece on $\gamma$ — impossible. So $\mu$ is polar. The same argument at
$p_{\rm W}(Q_{i,j+1})$ gives a polar M-piece $\mu'\subset\gamma$ on meridian $j+1\ne j$. $\square$

Let $N_1=\#\{\gamma:\ell(\gamma)=1\}$. There are $4m$ polar M-pieces, each on exactly one oval, so Claim B gives $N_1\le 2m$.
By Claim A all other ovals have $\ell\ge2$, hence
$$2m(n-m)=\sum_\gamma\ell(\gamma)\ \ge\ N_1+2\,(N(g)-N_1)\quad\Longrightarrow\quad N(g)\le m(n-m)+\tfrac{N_1}{2}\le m(n-m)+m=m(n-m+1).$$

**Case $m=n$.** There are no latitudes and no boxes; $Z(g)$ consists of $2n$ M-pieces, each joining $\partial C_{\rm N}$ to
$\partial C_{\rm S}$, and $n$ cap pieces in each cap. Every oval contains an M-piece; an oval with exactly one M-piece would be that
M-piece plus one cap piece joining its two endpoints, which lie in different caps — impossible. So every oval contains $\ge2$
M-pieces and $N(g)\le 2n/2=n=m(n-m+1)$.

### 2.6 Conclusion (H2) and removal of nonsingularity

**Theorem 2.2 (H2).** With $U$ as in §2.3, $N(g)\le m(n-m+1)$ for every $g\in U$.

*Proof.* §2.5 proves this for nonsingular $g\in U$. For arbitrary $g\in U$, Theorem 1.6(ii) gives $\eta>0$ with $N(g')\ge N(g)$ for
$\|g'-g\|<\eta$; the open set $U\cap\{\|g'-g\|<\eta\}\ni g$ contains a nonsingular $g'$ (Lemma 1.4), so
$N(g)\le N(g')\le m(n-m+1)$. $\square$

*Remarks.* (1) For $n=2m$ the bound is $m(m+1)$, attained by the EJN perturbation (`NOTE.md` §3), so it is sharp there; in general
equality in §2.5 forces $N_1=2m$ and $\ell(\gamma)=2$ for all other ovals. (2) $\max_m m(n-m+1)=\lfloor (n+1)^2/4\rfloor$, attained
at $m=\lceil n/2\rceil$ (and, for even $n$, also at $m=n/2+1$): no small perturbation of a separable harmonic $Y_{n,m}$ beats
$\lfloor (n+1)^2/4\rfloor$ (the same holds near every rotation $Y_{n,m}\circ R$, since $N(g\circ R)=N(g)$).
(3) (Side remark, not used.) The bound is not always attained: $(n,m)=(3,2)$ gives $4$, while for $n=3$ every nonsingular $g$
has $N\le3$: $Z(g)$ double covers the real cubic $\{p=0\}\subset\mathbb{RP}^2$, which has no real singular point, hence (Harnack
for degree 3; a cubic singular only at a conjugate pair of points is a line plus a conic) at most one oval besides its
pseudo-line; the oval lifts to two components, the pseudo-line to one. See also §3. (4) The neighbourhood $U$ is not quantified
(it depends on $c_1,\dots,c_4,c_K$); H2 is a purely local statement and says nothing about harmonics far from all $Y_{n,m}$ and
their rotations.

**Verdict H2: VALID** (complete independent proof above; numerical/combinatorial sanity checks in §3).

---

## 3. Numerical and combinatorial sanity checks (evidence only, not part of the proofs)

All code in `code_blind/` (run at `nice -n 10`, ≤ 2 threads).

**3.1 Counting step, exhaustively** (`comb_check.py`). Model of §2.4: every box resolved by one of the two planar pairings, every
cap by any non-crossing perfect matching of its $2m$ ports (Catalan many), loops counted by traversal. Exhaustive for
$(n,m)\in\{(1,1),(2,1),(2,2),(3,1),(3,2),(3,3),(4,1),\dots,(4,4),(5,1),\dots,(5,5),(6,1),(6,2),(6,5),(6,6),(7,1)\}$ (up to
$1.8\cdot10^6$ configurations for $(6,5)$): **maximum number of loops $=m(n-m+1)$ in every case, no violation**; loops with
$\ell=0$ occur only for $m=n$ (no latitudes, as expected); $\max N_1\le 2m$ always. $2\cdot10^5$ random configurations each for
$(6,3),(6,4),(7,3),(7,4),(7,6),(8,4)$: no violation. (Curiosity: allowing also the non-planar box pairing, excluded by Lemma P,
creates loops with $\ell=0$ but did not produce violations for $(2,1),(3,1),(3,2),(4,2)$; Lemma P is used in Claim A, not
necessarily needed for the final inequality.)

**3.2 Generic small perturbations with genuine harmonics** (`num_check.py a`). For $\varepsilon\to0$, the topology of
$Z(Y+\varepsilon h)$ is fixed by $\operatorname{sign}h(X_{ij})$ ($h(X)>0$ merges the positive quadrants at $X$) and
$\operatorname{sign}h(\text{pole})$ (the polar region takes that sign). 20000 Gaussian random $h\in\mathcal H_n$ per $(n,m)$, all
$1\le m\le n\le8$ (720000 samples): **no count above $m(n-m+1)$**. LP: an $h$ negative at all crossings and both poles exists
(so, by the generic model, the bound is attained, all positive cells becoming ovals; grid-confirmed for the cases listed in
3.3) for $(2,1),(2,2),(4,1),(4,2),(4,3),(4,4),(6,1),(6,3),(6,4),(6,6),
(8,1),(8,2),(8,4),(8,7),(8,8)$; for odd $n$ never ($h(\mathrm S)=-h(\mathrm N)$). Examples where the generic maximum stays below
the bound: $(3,2)$: 3 vs 4; $(5,3)$: 7 vs 9; $(7,3)$: 13 vs 15 (EJN's $(k+1)(4k+2)+1=13$ for $n=7$).

**3.3 Fine-grid validation** (`num_check.py c`, `extra_check.py`). Nodal domains counted on a $700\times1400$ $(\theta,\varphi)$
grid ($\varphi$ periodic; polar rows checked for resolution), $N=D-1$. The grid gives $D(Y)=2m(n-m+1)$ exactly for all tested
$(n,m)$. For 40 random $h$ (ten $(n,m)$ with $n\le6$) and $\varepsilon\in\{10^{-2},3\cdot10^{-3}\}$ (sup-norms normalised to 1), the
grid count of $N(Y+\varepsilon h)$ agrees with the generic model of 3.2 in **all** cases. LP-extremal $h$: grid counts
$N=4,6,6,12,12,14,20$ for $(n,m)=(4,1),(4,2),(4,3),(6,3),(6,4),(8,2),(8,4)$ at $\varepsilon\in\{3\cdot10^{-2},10^{-2},3\cdot10^{-3}\}$
— **equal to $m(n-m+1)$**, so the bound is sharp there (for $(8,4)$ this is the EJN value $m(m+1)=20$). Non-generic $h$ with
$h(\mathrm N)=h(\mathrm S)=0$ (pole structure governed by higher jets), 12 samples each for $(4,3),(5,3),(5,4),(6,3),(6,4)$ at
$\varepsilon\in\{3\cdot10^{-2},10^{-2}\}$: maxima $4,7,7,8,10$ against bounds $6,9,8,12,12$ — no violation.

What the numerics do **not** show: anything about the size of $U$, or about harmonics far from $Y_{n,m}$.

---

## 4. Verdicts (level 1)

- **H1: VALID.** Independent complete proof in §1 (Lemma 1.1 sign change via the strong maximum principle; Lemma 1.2 clopen
  separation; Proposition 1.3 local stability; Lemma 1.4 density of nonsingular harmonics by a dimension count, using that
  $g\mapsto(g(x),d_xg)$ is onto; Lemma 1.5 Alexander duality; Theorem 1.6). Ingredients cited with hypotheses: Hopf's maximum
  principle, Alexander duality, Sard, Courant (only for finiteness), components = quasi-components.
- **H2: VALID.** Independent complete proof in §2: structural stability of $Z(Y_{n,m})$ off its singular points (monotonicity in
  strips), Lemma E (no nodal domain inside a disc of radius $\le1/(n+1)$, by a one-dimensional Poincaré inequality) to exclude
  closed curves inside crossing boxes and polar caps, Lemma P (planarity of box pairings), and the latitude-edge count
  $N\le m(n-m)+N_1/2\le m(n-m+1)$; singular $g$ handled by H1. The bound is sharp at least for
  $(n,m)=(4,1),(4,2),(4,3),(6,3),(6,4),(8,2),(8,4)$ (numerical, §3.3) and for $n=2m$ (EJN).
- Comparison with the constructor's written proof: **not performed** (reading it is forbidden for this role); to be done by the
  coordinator.
