# Blind reconstruction C2 — ad-regular-zbar-kernel (N053), third pass

Role: blind reconstructor (replaces the earlier blind run on `blind_statements_C.md`, which produced no output).
Level: **1** (statements R1–R6 only). Started 2026-12-09 22:31 UTC; final version 23:15 UTC.

Read: `blind_statements_C.md`, `NOTE.md`, `AUDIT.md`, `paper/ad-regular-zbar-kernel/main.tex`, `targets/ROLES.md`.
Not read: `constructor_C.md`, `code_C/`, `audit_hostile_C.md`, `code_hostile_C/`, their git history, and the other pass files.
Scratch code: `code_blind_C2/`.

## Status table (final)

| statement | status |
|---|---|
| R5 (uniform SSC Moran, kernel K, every ω) | **reconstructed** (full proof, §R5) |
| R6 (touching Moran, uniform OSC + SOSC) | **reconstructed** (outline with all key estimates, §R6; two steps marked ⚠); gives $T^*_K1=\infty$ a.e. |
| R1 (OSC self-similar) | **reconstructed**: (a), (c) [for any $G$], (d) via §R6; (b) in outline (vector kernel / averaging) |
| R3 (blow-up principle) | **reconstructed** from R1(b) |
| R4 (Moran with periodic point; random) | **reconstructed** (from [P, Theorem B] by weak limits) |
| R2 (graph-directed) | outline only; hypothesis "graph-directed strong OSC" ambiguous (both readings sketched) |

Paper lemmas are cited as [P, lem:xxx]. "Uniform" constants depend only on the finite family of patterns.

---

## R5 — reconstructed

**Statement.** Uniform SSC (compact $Q$, $S^a_j(Q)\subset Q$, $\delta_1:=\min_a\min_{j\ne j'}\operatorname{dist}(S^a_jQ,S^a_{j'}Q)>0$),
$\sum_j r^a_j=1$ for every $a$. For every $\omega$, $T_K$ is unbounded on $L^2(\mu')$ for every AD-regular $\mu'$ with $\operatorname{supp}\mu'=E_\omega$.

Notation. $D=\operatorname{diam}Q$, $r_{\max}=\max r^a_j<1$, $r_{\min}=\min r^a_j$. For a sequence $\zeta$ and an admissible word $c$ ($c_l\le m_{\zeta_l}$,
$|c|=n$): $S^\zeta_c$, ratio $r^\zeta_c$, linear part $L^\zeta_c$, twist $\varepsilon^\zeta_c:=\varepsilon_{L^\zeta_c}$ (the isometry of [P, (2.1)]),
$E^\zeta_c=S^\zeta_c(E_{\sigma^n\zeta})$. Coding map $\pi_\zeta$; $\mathbb P_\zeta=\bigotimes_l(r^{\zeta_l}_j)_j$; $\mu_\zeta=(\pi_\zeta)_*\mathbb P_\zeta$.
Cylinder sums: $\Psi^\zeta_u(x)=\int_{E_\zeta\setminus E^\zeta_u}K(x-y)\,d\mu_\zeta(y)$, $T^{(n)}_\zeta1(x)=\Psi^\zeta_{\xi|n}(x)$ for $x=\pi_\zeta(\xi)$,
$F_\zeta=T^{(1)}_\zeta1$.

### Step 0. Moran versions of the elementary facts (proofs = the paper's, with uniform constants)
(M0a) For each $n$ the cylinders $E^\zeta_c$, $|c|=n$, partition $E_\zeta$; $\operatorname{dist}(E^\zeta_c,E_\zeta\setminus E^\zeta_c)\ge r^\zeta_c\delta_1$
(proof of [P, lem:basic(b)]: if $y\notin E_c$, let $k$ be maximal with $y\in E_{c|k}$; then $y$ and $E_c$ lie in different first-level images
$S_{c|k}S^{\zeta_{k+1}}_j(Q)$); $\pi_\zeta$ is a homeomorphism; $\operatorname{supp}\mu_\zeta=E_\zeta$; no atoms;
$\mu_\zeta|_{E^\zeta_c}=r^\zeta_c\,(S^\zeta_c)_*\mu_{\sigma^n\zeta}$ (conditioning a product measure on its first $n$ coordinates).

(M0b) Uniform AD-regularity: $\mu_\zeta(B(z,s))\le As$ for all $z,s$, $\mu_\zeta(B(x,s))\ge s/A$ for $x\in E_\zeta$, $0<s\le D$, with $A$
independent of $\zeta$ (stopping-word proof of [P, lem:basic(c)]; it uses only $\delta_1$, $D$, $r_{\min}$). Hence (as [P, lem:basic(d)]) an
AD-regular $\mu'$ with $\operatorname{supp}\mu'=E_\omega$ equals $g\mu_\omega$ with $c^{-1}\le g\le c$, and it suffices to treat $\mu_\omega$.

(M0c) Twisted change of variables: $K(S^\zeta_ca-S^\zeta_cb)=(r^\zeta_c)^{-1}\varepsilon^\zeta_cK(a-b)$, and the recursion ([P, lem:cyl(a)])
$\Psi^\zeta_{uv}(p)=\Psi^\zeta_u(p)+\varepsilon^\zeta_u\Psi^{\sigma^{|u|}\zeta}_v((S^\zeta_u)^{-1}p)$. In particular
$T^{(n)}_\zeta1(x)=F_\zeta(x)+\varepsilon^{\zeta}_{\xi_1}T^{(n-1)}_{\sigma\zeta}1(\sigma x)$, $\sigma x:=(S^{\zeta_1}_{\xi_1})^{-1}x$.

(M0d) [P, lem:cyl(b),(c)] and [P, lem:ball] hold verbatim with uniform constants: $|\Psi^\zeta_u(p)-\Psi^\zeta_u(p')|\le C_{\rm osc}=20AD/\delta_1$ on
$E^\zeta_u$; $F_\zeta$ is $L_F$-Lipschitz on each first-level cylinder, $L_F=12/\delta_1^2$; and for $v$ a prefix of $v'$ and $p\in E^\zeta_{v'}$,
$|\int_{E^\zeta_v\setminus E^\zeta_{v'}}K(p-y)d\mu_\zeta|\le 2T^*_K1(p)+2/\delta_1$ ($T^*$ w.r.t. $\mu_\zeta$).

(M0e) Environment continuity (coupling). If $\zeta|N=\zeta'|N$, $N\ge|u|$, $x=\pi_\zeta(\xi)\in E^\zeta_u$, $x'=\pi_{\zeta'}(\xi')$ with $\xi'|N=\xi|N$, then
$|\Psi^\zeta_u(x)-\Psi^{\zeta'}_u(x')|\le\eta_N(u):=24\,r_{\max}^ND/(r^\zeta_u\delta_1)^2$ once $2r_{\max}^ND\le r^\zeta_u\delta_1/2$.
Proof: couple $y=\pi_\zeta(\eta)$, $y'=\pi_{\zeta'}(\eta')$ with $\eta'|N=\eta|N$ (same law on the first $N$ coordinates, since
$\zeta|N=\zeta'|N$); then $|y-y'|,|x-x'|\le r_{\max}^ND$, $y\notin E_u\iff y'\notin E_u$, $|x-y|\ge r_u\delta_1$, and $|DK(w)|\le3/|w|^2$ on the
segment. Consequently $F$, $T^{(n)}$ are continuous on $\mathcal X$ (below), and $\zeta\mapsto E_\zeta$ is Hausdorff-continuous.

(M0f) (= R4(a)) No $E_\zeta$ lies in a line; hence none lies in a finite union of lines. Proof of the first claim: [P, rem:noline] verbatim,
using (M0a), (M0b) (if $E_\zeta\subset\mathbb R$, $\mu_\zeta\asymp$ Lebesgue on $E_\zeta$; at a density point $x$ the gap
$(\max E_u,\max E_u+r_u\delta_1)$, $u=x|n$, occupies a fixed proportion $\delta_1/(2(D+\delta_1))$ of $B(x,r_u(D+\delta_1))$). Second claim:
[P, lem:basic(e)]: a small cylinder around a point lying on exactly one of the lines lies in that line, so some $E_{\sigma^n\zeta}$ lies in a
line. Also every $E_\zeta$ is totally disconnected (cylinders are clopen with diameters $\to0$), contains no segment, $m_2(E_\zeta)=0$.

(M0g) Lemma taylor, Moran form: if $f$ is real-analytic on an open $U\supset E_\zeta$ and $f=0$ on $E_\zeta$, then $f\equiv0$ on every
component of $U$ meeting $E_\zeta$. Proof of [P, lem:taylor]: blowing up at $x\in E_\zeta$ along $S^\zeta_{\xi|n}$ gives
$|P_{k_0}(L^\zeta_{\xi|n}(y-x_n))|=O(r^\zeta_{\xi|n})$ uniformly in $y\in E_{\sigma^n\zeta}$, $x_n=(S^\zeta_{\xi|n})^{-1}x$; along a subsequence
$L\to L_*$, $\sigma^n\zeta\to\zeta_*$, $x_n\to x_*$, $E_{\sigma^n\zeta}\to E_{\zeta_*}$ (Hausdorff, M0e), so $E_{\zeta_*}$ lies in the zero set of
$P_{k_0}(L_*(\cdot-x_*))$, a finite union of lines, contradicting (M0f).

### Step 1 (replaces the fixed-point / CM criterion). Bounded twisted cylinder sums on the ω-limit set
**Lemma 1.** If $\sup_\varepsilon\|T^{\mu_\omega}_{K,\varepsilon}\|=\Theta<\infty$, then for every $\zeta\in\Omega$ (the ω-limit set of $\omega$),
$\sup_{n}\sup_{x\in E_\zeta}|T^{(n)}_\zeta1(x)|\le B:=2\Theta_*+C_{\rm osc}+2/\delta_1$, where $\Theta_*=\|T^*_K1\|_{L^2(\mu_\omega)}<\infty$ (Cotlar,
[P, lem:cotlar], $\mu_\omega$ has linear growth).

*Proof.* Fix $\zeta\in\Omega$, $n$, $x=\pi_\zeta(\xi)$, $u=\xi|n$, $A_0=|\Psi^\zeta_u(x)|$, and $N\ge n$. Since $\zeta\in\Omega$ there are
$t_1<t_2<\dots$, $t_{i+1}\ge t_i+n$, with $(\sigma^{t_i}\omega)|N=\zeta|N$. Let $B_i\subset E_\omega$ be the set of points whose $\omega$-coding
has the block $u$ in positions $t_i+1,\dots,t_i+n$ ($u$ is admissible there). For $p\in B_i$, with $v$ the first $t_i$ letters of its coding,
(M0c) gives $\int_{E^\omega_v\setminus E^\omega_{vu}}K(p-y)d\mu_\omega=\varepsilon^\omega_v\Psi^{\sigma^{t_i}\omega}_u((S^\omega_v)^{-1}p)$; by (M0d)
(oscillation) and (M0e) its modulus is $\ge A_0-C_{\rm osc}-\eta_N(u)$, so by (M0d) (ball comparison) $T^*_K1(p)\ge(A_0-C_{\rm osc}-\eta_N(u)-2/\delta_1)/2$.
Under the product measure the events $B_i$ depend on disjoint blocks of coordinates, hence are independent, and
$\mu_\omega(B_i)=r^\zeta_u>0$ (the weights in these positions are those of $\zeta|n$). By the second Borel–Cantelli lemma
$\mu_\omega(\bigcup_iB_i)=1$. Since $\mu_\omega(\mathbb C)=1$, $A_0\le2\Theta_*+C_{\rm osc}+2/\delta_1+\eta_N(u)$; let $N\to\infty$. $\square$

*Where stationarity was used and how it is replaced.* In the paper, the CM criterion [P, lem:CM] needs a word $w$ with $S_w(E)\subset E$, a fixed
point $x_w\in E$ and $\varepsilon_w=\mathrm{id}$, so that $\Psi_{w^n}(x_w)=n\Phi(w)$; its contrapositive is "bounded ⇒ $\Phi(w)=0$". In a Moran set
there is no such $w$ (no cylinder map sends $E_\omega$ into itself), and none is needed: Lemma 1 is the contrapositive in the form
"bounded ⇒ all twisted cylinder sums bounded" ([P, lem:M1]); in the periodic case it contains the CM criterion, since $\Phi(w)\neq0$ makes
$|T^{(n|w|)}1(x_w)|=n|\Phi(w)|$ unbounded. The two stationary inputs of [P, lem:M1] are replaced as follows: the copy of the cylinder used for
transport sits in the environment $\sigma^{t_i}\omega$, which only agrees with $\zeta$ on $N$ letters (error $\eta_N\to0$ by M0e); and the
full-measure set of [P, lem:blocks] is replaced by independence of the blocks at the return times $t_i$ of $\omega$ to the cylinder $[\zeta|N]$
(Borel–Cantelli). Twists are isometries, so no restriction to words with $\varepsilon_w=\mathrm{id}$ (and no finiteness of $G$) is needed.

### Step 2 (replaces the Livšic step). A Lipschitz coboundary along one backward orbit of environments
Let $\lambda$ be an ergodic $\sigma$-invariant probability on $\Omega$ ($\Omega$ is compact, non-empty, $\sigma(\Omega)=\Omega$). Let
$\mathcal X=\{(\zeta,\xi):\zeta\in\Omega,\ \xi_l\le m_{\zeta_l}\ \forall l\}$ (compact, product topology), $\tau(\zeta,\xi)=(\sigma\zeta,\sigma\xi)$,
$m=\int\mathbb P_\zeta\,d\lambda(\zeta)$. Since $\sigma_*\mathbb P_\zeta=\mathbb P_{\sigma\zeta}$, $\tau_*m=m$. On functions on $\mathcal X$ put
$F(\zeta,\xi)=F_\zeta(\pi_\zeta\xi)$, $T^{(n)}(\zeta,\xi)=T^{(n)}_\zeta1(\pi_\zeta\xi)$, $(Ug)(\zeta,\xi)=\varepsilon^\zeta_{\xi_1}g(\tau(\zeta,\xi))$. By (M0c),
$T^{(n)}=F+UT^{(n-1)}$, and $|T^{(n)}|\le B$ on $\mathcal X$ by Lemma 1.

*Natural extension.* $\hat\Omega=\{\hat\zeta\in\{1..p\}^{\mathbb Z}:\ (\hat\zeta_l)_{l\ge1-k}\in\Omega\ \forall k\}$ with the natural extension $\hat\lambda$
of $\lambda$ (ergodic); $\hat{\mathcal X}=\{(\hat\zeta,\hat\xi):\hat\zeta\in\hat\Omega,\ \hat\xi\in\prod_{l\in\mathbb Z}\{1..m_{\hat\zeta_l}\}\}$,
$\hat m=\int\hat{\mathbb P}_{\hat\zeta}\,d\hat\lambda$, $\hat{\mathbb P}_{\hat\zeta}=\bigotimes_{l\in\mathbb Z}(r^{\hat\zeta_l}_j)_j$, two-sided shift $\hat\tau$
(invertible, $\hat m$-preserving), projection $P(\hat\zeta,\hat\xi)=(\hat\zeta_{\ge1},\hat\xi_{\ge1})$, $P\hat\tau=\tau P$, $P_*\hat m=m$.
For $\hat\zeta$ write $\zeta^{(k)}=(\hat\zeta_l)_{l\ge1-k}$ and, for past letters $\hat\xi_{\le0}$,
$\Phi_k=S^{\hat\zeta_{1-k}}_{\hat\xi_{1-k}}\circ\dots\circ S^{\hat\zeta_0}_{\hat\xi_0}$, which maps $E_{\zeta^{(0)}}$ onto the cylinder
$E^{\zeta^{(k)}}_{\hat\xi_{1-k}\cdots\hat\xi_0}$ of $E_{\zeta^{(k)}}$; $P\hat\tau^{-k}(\hat\zeta,\hat\xi)$ is the point $\Phi_k(\pi_\zeta\xi)$ of $E_{\zeta^{(k)}}$.

*$\hat m$ is ergodic.* Let $A$ be $\hat\tau$-invariant, $f=1_A$, $\bar f(\hat\zeta)=\hat{\mathbb P}_{\hat\zeta}(A_{\hat\zeta})$. Since the shift maps
$\hat{\mathbb P}_{\hat\zeta}$ to $\hat{\mathbb P}_{\hat\sigma\hat\zeta}$, $\bar f$ is $\hat\sigma$-invariant, hence $\equiv c$. Approximate $f$ in $L^2(\hat m)$
within $\epsilon$ by $g$, $0\le g\le1$, depending on $\hat\zeta$ and $\hat\xi_{-M..M}$. For $n>2M$, $g$ and $g\circ\hat\tau^n$ depend on disjoint
blocks of $\hat\xi$, which are independent under $\hat{\mathbb P}_{\hat\zeta}$, so $\int g\,g\circ\hat\tau^n d\hat m=\int\bar g\,\bar g\circ\hat\sigma^n d\hat\lambda$.
Hence $c=\int f\,f\circ\hat\tau^nd\hat m=\int\bar f\,\bar f\circ\hat\sigma^nd\hat\lambda+O(\epsilon)=c^2+O(\epsilon)$, so $c\in\{0,1\}$.

**Lemma 2 (Livšic, Moran).** Under Lemma 1 there is $\hat\zeta\in\hat\Omega$ and, for every $k\ge-1$, an $L'$-Lipschitz function
$\tilde h_{\zeta^{(k)}}:E_{\zeta^{(k)}}\to\mathbb C$ ($\zeta^{(-1)}:=\sigma\zeta^{(0)}$; $L'=L_Fr_{\max}/(1-r_{\max})$) such that for every
$k\ge0$ and every $y\in E_{\zeta^{(k)}}$ (first letter $y_1$):
$$\tilde h_{\zeta^{(k)}}(y)=F_{\zeta^{(k)}}(y)+\varepsilon^{\zeta^{(k)}}_{y_1}\tilde h_{\zeta^{(k-1)}}(\sigma y).\qquad(\ast)$$
Consequently, for every choice of past letters and $x\in E_{\zeta^{(0)}}$:
$T^{(k)}_{\zeta^{(k)}}1(\Phi_kx)=\tilde h_{\zeta^{(k)}}(\Phi_kx)-\varepsilon_{\Phi_k}\tilde h_{\zeta^{(0)}}(x)$.

*Proof.* (i) Cesàro means $h_N=N^{-1}\sum_{n\le N}T^{(n)}$ satisfy $|h_N|\le B$ and $h_N-F-Uh_N=-N^{-1}UT^{(N)}$, of sup norm $\le B/N$. $U$ is the
adjoint (real pairing) of $f\mapsto\mathcal L(\varepsilon^Tf)$, $\mathcal L$ the transfer operator of $\tau$ on $L^1(m)$; so $U$ is weak-$*$
continuous and a weak-$*$ limit point $h$ ($L^1(m)$ separable) satisfies $|h|\le B$, $h=F+Uh$ $m$-a.e. — exactly [P, lem:livsic].
(ii) Backward orbits. If the equation holds at $P\hat\tau^{-s}\hat y$, $1\le s\le k$, for $\hat y=(\hat\zeta,\hat\xi_{\le0}\xi)$ and
$\hat y'=(\hat\zeta,\hat\xi_{\le0}\xi')$ (same environment, same past letters), then, iterating and using that twists are isometries and that
$\Phi_sx,\Phi_sx'$ lie in one first-level cylinder of $E_{\zeta^{(s)}}$ at distance $\le r_{\max}^s|x-x'|$:
$|h(P\hat y)-h(P\hat y')|\le|h(P\hat\tau^{-k}\hat y)-h(P\hat\tau^{-k}\hat y')|+L'|x-x'|$.
(iii) Recurrence. Lusin: compact $\Lambda\subset\mathcal X$, $m(\Lambda)>1/2$, $h|_\Lambda$ uniformly continuous. By Birkhoff for $\hat\tau^{-1}$
(ergodic) and $\hat m(P^{-1}\Lambda)=m(\Lambda)$, $\hat m$-a.e. $\hat y$ visits $P^{-1}\Lambda$ under $\hat\tau^{-k}$ with frequency $m(\Lambda)>1/2$;
and $\hat m$-a.e. $\hat y$ has no backward image in $P^{-1}\{h\ne F+Uh\}$. Since past and future letters are independent under
$\hat{\mathbb P}_{\hat\zeta}$, Fubini gives: for $\hat\lambda$-a.e. $\hat\zeta$ there is a $\mathbb P_\zeta$-full set of futures $\xi$ such that a.e. past
is good for $\xi$; for two such $\xi,\xi'$ choose a common good past. Then infinitely many $k$ have both backward points in $\Lambda$; they agree
in the environment and in the first $k$ letters, so their distance in $\mathcal X$ tends to 0, and (ii) gives
$|h(\zeta,\xi)-h(\zeta,\xi')|\le L'|\pi_\zeta\xi-\pi_\zeta\xi'|$. So for $\hat\lambda$-a.e. $\hat\zeta$, $h(\zeta,\cdot)\circ\pi_\zeta^{-1}$ agrees
$\mu_\zeta$-a.e. with a unique $L'$-Lipschitz $\tilde h_\zeta$ on $E_\zeta$ ($\operatorname{supp}\mu_\zeta=E_\zeta$).
(iv) One good orbit. By $\hat\sigma$-invariance of $\hat\lambda$, for $\hat\lambda$-a.e. $\hat\zeta$ the statement of (iii) holds simultaneously for all
$\zeta^{(k)}$, $k\ge-1$, and $h(\zeta^{(k)},\cdot)=F+Uh$ holds $\mathbb P_{\zeta^{(k)}}$-a.e. for all $k\ge0$ (Fubini on $m=\int\mathbb P_\zeta d\lambda$). Fix
such $\hat\zeta$. Then $(\ast)$ holds $\mu_{\zeta^{(k)}}$-a.e. (null sets pull back to null sets under $\sigma$, as $\sigma_*\mu_{\zeta^{(k)}}=\mu_{\zeta^{(k-1)}}$),
both sides are continuous on $E_{\zeta^{(k)}}$ ($F$ is continuous on the clopen first-level cylinders), so $(\ast)$ holds everywhere. The
coboundary formula follows by iterating $(\ast)$ along $\Phi_kx\mapsto\Phi_{k-1}x\mapsto\dots\mapsto x$ and comparing with (M0c). $\square$

*Where stationarity was used and how it is replaced.* [P, lem:livsic] solves one cohomological equation over the full shift, with the natural
extension the two-sided Bernoulli shift, and gets a Lipschitz solution on all of $E$. Here the cocycle lives over the skew product
$(\mathcal X,\tau,m)$ over the ω-limit set $(\Omega,\lambda)$ with Bernoulli fibres; its natural extension is the skew product over the two-sided
subshift $(\hat\Omega,\hat\lambda)$, ergodic by the fibrewise-independence argument above; the backward-orbit Lipschitz estimate needs the
same environment for the two points, which is why the common good past is chosen inside one fibre. The output is weaker than in the
self-similar case — a Lipschitz solution only along $\hat\lambda$-almost every backward orbit of environments — but one such orbit suffices.

### Step 3 (replaces the cones $\mathcal C_J$). Cones indexed by pasts
Fix $\hat\zeta$ from Lemma 2, $\zeta=\zeta^{(0)}$, and any past letters $\hat\xi_{\le0}$; call the pair a *past* $\mathbf p$. Put
$\mathcal C_k=\Phi_k^{-1}(E_{\zeta^{(k)}})$ and $\nu_k=(r_{\Phi_k})^{-1}(\Phi_k^{-1})_*\mu_{\zeta^{(k)}}$. By (M0a) $\nu_{k+1}|_{\mathcal C_k}=\nu_k$, so
$\nu_{\mathbf p}:=\lim\nu_k$ is a Radon measure with $\nu_{\mathbf p}|_{E_\zeta}=\mu_\zeta$, carried by $\mathcal C_{\mathbf p}=\bigcup_k\mathcal C_k$, with
$\nu_{\mathbf p}(B(z,s))\le As$ (each $\nu_k$ has the same growth constant). (In the self-similar case with past $J^\infty$ this is the paper's
$\nu_J$.) By (M0a), the part $\mathcal C_l\setminus\mathcal C_{l-1}$ (pull-back of the sibling first-level cylinders of $E_{\zeta^{(l)}}$) is at distance
$\ge\delta_1/r_{\Phi_l}$ from $\mathcal C_{l-1}$, and $\operatorname{diam}\mathcal C_l\le D/r_{\Phi_l}$. Hence:
(C1) $\mathcal C^{\rm ext}_{\mathbf p}:=\mathcal C_{\mathbf p}\setminus E_\zeta$ is a locally finite union of compact pieces, closed, with
$\operatorname{dist}(E_\zeta,\mathcal C^{\rm ext}_{\mathbf p})\ge\delta_1/r_{\max}$; each piece is similar to a subset of some $E_{\zeta'}$, so is $0$-dimensional,
of zero area, segment-free;
(C2) *cluster property*: $\operatorname{dist}(\mathcal C_k,\mathcal C_{\mathbf p}\setminus\mathcal C_k)\ge\delta_1/r_{\Phi_{k+1}}\to\infty$.
Cone field (base point $q\in E_\zeta$): $\tilde G_{\mathbf p}(z)=\int_{\mathcal C^{\rm ext}_{\mathbf p}}[K(z-y)-K(q-y)]\,d\nu_{\mathbf p}(y)$, $z\notin\mathcal C^{\rm ext}_{\mathbf p}$.
Exactly as [P, lem:field] (only linear growth of $\nu_{\mathbf p}$ and $\operatorname{dist}(q,\mathcal C^{\rm ext})>0$ are used): absolutely and locally
uniformly convergent; $\tilde G_{\mathbf p}=\mathcal A+\bar z\mathcal B$ with $\mathcal A,\mathcal B$ holomorphic off $\mathcal C^{\rm ext}_{\mathbf p}$; locally
integrable on $\mathbb C$; and, as [P, lem:Pfield], $\partial_{\bar z}^2\tilde G_{\mathbf p}=-\pi\,\partial_z\nu_{\mathbf p}|_{\mathcal C^{\rm ext}}$ in $\mathcal D'$.

**Lemma 3 (cone field = coboundary).** For every past $\mathbf p$ over the environment $\hat\zeta$ of Lemma 2 and every $x\in E_\zeta$:
$\tilde G_{\mathbf p}(x)=\tilde h_\zeta(q)-\tilde h_\zeta(x)$. In particular the restriction of the cone field to $E_\zeta$ does not depend on the
past letters.

*Proof.* Substituting $y=\Phi_ky'$ and using (M0c), $T^{(k)}_{\zeta^{(k)}}1(\Phi_kx)=\varepsilon_{\Phi_k}\int_{\mathcal C_k\setminus E_\zeta}K(x-y')\,d\nu_{\mathbf p}(y')$.
With Lemma 2, $\int_{\mathcal C_k\setminus E_\zeta}[K(x-y)-K(q-y)]d\nu_{\mathbf p}=\varepsilon_{\Phi_k}^{-1}[\tilde h_{\zeta^{(k)}}(\Phi_kx)-\tilde h_{\zeta^{(k)}}(\Phi_kq)]-\tilde h_\zeta(x)+\tilde h_\zeta(q)$.
The bracket is at most $L'r_{\max}^k|x-q|$; the left side tends to $\tilde G_{\mathbf p}(x)$ by absolute convergence. $\square$
(This is [P, lem:spiral] with arbitrary pasts in place of the periodic past $J^\infty$.)

### Step 4 (rigidity; replaces [P, prop:key] and [P, lem:commutator])
**Lemma 4.** For two pasts $\mathbf p,\mathbf p'$ over $\hat\zeta$, $\nu_{\mathbf p}=\nu_{\mathbf p'}$.
*Proof.* $f=\tilde G_{\mathbf p}-\tilde G_{\mathbf p'}$ vanishes on $E_\zeta$ (Lemma 3) and is real-analytic on $U=\mathbb C\setminus X$,
$X=\mathcal C^{\rm ext}_{\mathbf p}\cup\mathcal C^{\rm ext}_{\mathbf p'}$. $X$ is closed, a countable union of closed $0$-dimensional sets, hence $0$-dimensional
(sum theorem) and does not separate the plane [HW41, Ch. IV]: $U$ is connected. By (M0g) $f\equiv0$ on $U$, so a.e. Then
$0=\partial_{\bar z}^2f=-\pi\partial_z\lambda$, $\lambda=\nu_{\mathbf p}|_{\mathcal C^{\rm ext}}-\nu_{\mathbf p'}|_{\mathcal C'^{\rm ext}}$; $\partial_z$ is elliptic, so
$\lambda$ is smooth, and it vanishes on the dense open set $\mathbb C\setminus X$; so $\lambda=0$. Both measures equal $\mu_\zeta$ on $E_\zeta$. $\square$

**Lemma 5 (symmetry contradiction).** Lemma 4 is impossible.
*Proof.* Fix a past $\mathbf p$, $\nu=\nu_{\mathbf p}$, $\mathcal C=\operatorname{supp}\nu$. For $k\ge1$ let $\mathbf p^{[k]}$ differ from $\mathbf p$ only in the
letter at position $1-k$ (possible since $m_a\ge2$), with maps $\Phi'_k$. Both cones are built from the same deeper cone
$\nu^{(k)}$ (environment $\hat\sigma^{-k}\hat\zeta$, past $\hat\xi_{\le -k}$): $\nu_{\mathbf p}=r_{\Phi_k}^{-1}(\Phi_k^{-1})_*\nu^{(k)}$,
$\nu_{\mathbf p^{[k]}}=r_{\Phi'_k}^{-1}(\Phi_k'^{-1})_*\nu^{(k)}$. By Lemma 4 they are equal, so $g_k:=\Phi_k'^{-1}\Phi_k$ satisfies
$(g_k)_*\nu=(r_{\Phi'_k}/r_{\Phi_k})\nu$ and $g_k(\mathcal C)=\mathcal C$. Let $\mathcal G$ be the group of similarities preserving $\mathcal C$.
(a) $\mathcal G$ contains no translation $t\ne0$: by (C2) choose $k$ with $\delta_1/r_{\Phi_{k+1}}>|t|$; every point of $\mathcal C_k+t\subset\mathcal C$ is within
$|t|$ of $\mathcal C_k$, so $\mathcal C_k+t\subset\mathcal C_k$, impossible for a non-empty compact set.
(b) Hence all non-identity orientation-preserving elements of $\mathcal G$ have a common fixed point $c^*$: two of them,
$z\mapsto a_i(z-c_i)+c_i$ ($a_i\neq1$), with $c_1\ne c_2$ would have the translation by $(1-a_1)(1-a_2)(c_1-c_2)\ne0$ as commutator.
(c) $\mathcal G$ is infinite: $g_k(E_\zeta)$ lies in the image under $\Phi_k'^{-1}$ of a first-level cylinder of $E_{\zeta^{(k)}}$ different from the one
containing $\Phi'_k(E_\zeta)$, so $\delta_1/r_{\Phi'_k}\le\operatorname{dist}(g_k(E_\zeta),E_\zeta)\le D/r_{\Phi'_k}$, and these ranges are disjoint for $k$'s far apart.
So the orientation-preserving subgroup (index $\le2$) is non-trivial and, conjugating it, every element of $\mathcal G$ fixes $c^*$.
(d) With $D^*=\max_{z\in E_\zeta}|z-c^*|$ and $\rho_k=r_{\Phi_k}/r_{\Phi'_k}$ the ratio of $g_k$:
$\delta_1/r_{\Phi'_k}\le\operatorname{dist}(g_k(E_\zeta),E_\zeta)\le(\rho_k+1)D^*$, i.e. $\delta_1\le(r_{\Phi_k}+r_{\Phi'_k})D^*\le2r_{\max}^kD^*$, false for large $k$. $\square$

**Conclusion.** If $T_K$ were bounded on $L^2(\mu')$, then (M0b) on $L^2(\mu_\omega)$, so Lemma 1, Lemma 2, Lemma 3, Lemma 4 hold, contradicting
Lemma 5. Hence R5. $\blacksquare$

*Where stationarity was used and how it is replaced (cones and rigidity).* The paper's cone $\mathcal C_J=\bigcup_nS_J^{-n}E$ needs a self-map
$S_J$ of $E$; its comparison of two cones uses two homothety (or rotation) words $J,J'$ and the commutator of $S_J,S_{J'}$, which preserve
the common cone. Here cones are indexed by points of the natural extension (blow-ups of $E_{\zeta^{(k)}}$ along the cylinders $\Phi_k(E_\zeta)$);
Lemma 3 shows the field on $E_\zeta$ is past-independent; Lemma 4 then identifies the cones; and the symmetries $g_k$ come from changing one
past letter. No map preserves a cone a priori; the contradiction uses the cluster property (C2) (no translations) plus the commutator and a
size count, instead of "the cone is invariant under a contraction and $E$ has no segment".

*Twist averaging.* Not needed for R5: $T_{K\circ L}f=\varepsilon_L T_Kf$ (or $\varepsilon_L\overline{T_K\bar f}$) has the same norm, and Steps 1–4 work
with arbitrary isometric twists, so the group generated by the $L^a_j$ (finite or not) plays no role. [P, lem:average] is only used in the
paper to split a kernel of $\mathcal K$ into frequencies; for R5 there is nothing to split. (For general $k\in\mathcal K$ on Moran sets
without periodic points see the remark in §R4.)

*Remark (self-similar case).* For $p=1$ this gives a second proof of the unboundedness part of [P, Theorem A] for all $G$ (no homothety
words, no CM criterion); with the dichotomy of §R6 (SSC remark) it also gives $T^*_K1=\infty$ a.e. for all $G$.

---

## R6 — reconstructed (outline with every key estimate; less-checked points marked ⚠)

**Statement.** (F1) uniform OSC with a bounded open $O$; (F2) uniform SOSC with $n_0,\eta_0$; (F3) no $E_\zeta$, $\zeta\in\Omega$, in a line.
Then $T_K$ is unbounded on $L^2(\mu')$ for every AD-regular $\mu'$ with support $E_\omega$. In fact the proof gives $T^*_K1=\infty$ $\mu_\omega$-a.e.

Notation as in §R5 with $Q$ replaced by $\bar O$, $D=\operatorname{diam}O$, $\rho(z)=\operatorname{dist}(z,\mathbb C\setminus O)$. For $x\in E^\zeta_c$ put
$\sigma^{|c|}x=(S^\zeta_c)^{-1}x$ and $d_c(x)=\operatorname{dist}(x,E_\zeta\setminus E^\zeta_c)$. A word $s$ of length $n_0$ is *special after position $n$*
(of $\zeta$) if it is admissible for $\zeta_{n+1}\cdots\zeta_{n+n_0}$ and $\operatorname{dist}(S^{\sigma^n\zeta}_s(\bar O),\mathbb C\setminus O)\ge\eta_0$; by (F2) one
exists after every position.

*What breaks.* The SSC proof uses $\delta_1$ in four places: oscillation / ball comparison / M1 (cylinders relatively open and
$\delta_1$-separated), the sup bound of Lemma 1, the global Lipschitz Livšic solution, and the cluster property plus the bound
$\operatorname{dist}(g_k E_\zeta,E_\zeta)\ge\delta_1/r_{\Phi'_k}$. Sup bounds really fail under OSC: for $E=[0,1]$, $S_{1,2}(x)=(x+\{0,1\})/2$, $O=(0,1)$ and
the Hilbert kernel, $\Psi_{1^n}(x)=\int_{2^{-n}}^1dy/(x-y)\to-\infty$ as $x\uparrow2^{-n}$, while the operator is bounded; and the Livšic solution is
$\log\frac{x}{1-x}$, singular at $\partial O$. Each use is replaced by a *special-block* version: separation holds only deep inside $O$, and
special blocks put the relevant points deep inside $O$, with positive frequency.

### Step T0. Elementary facts under (F1)–(F3)
(T0a) For incomparable words $c,c'$, $S_c(O)\cap S_{c'}(O)=\emptyset$; $E^\zeta_c\subset S_c(\bar O)$; $E_\zeta\setminus E^\zeta_c\subset\mathbb C\setminus S_c(O)$. Hence
$d_c(x)\ge r_c\,\rho(\sigma^{|c|}x)$ for $x\in E^\zeta_c$. If $\sigma x\in O$ then $x\in S_{x_1}(O)$, which misses all $S_j(\bar O)$, $j\ne x_1$, so the first letter
of $x$ is unique and $E_\zeta=E_{x_1}$ near $x$.

(T0b) *Special blocks isolate.* If $s$ is special after position $|c|$, then $\operatorname{dist}(E^\zeta_{cs},E_\zeta\setminus E^\zeta_c)\ge
\operatorname{dist}(S_{cs}(\bar O),\mathbb C\setminus S_c(O))\ge r_c\eta_0$; also $\operatorname{dist}(E_{cs},E_{c'})\ge r_c\eta_0$ for every $c'$ of length $|c|$, $c'\ne c$.

(T0c) *Boundary layer.* $\mu_\zeta(\{\rho<r_{\min}^{Jn_0}\eta_0\})\le(1-r_{\min}^{n_0})^J$, i.e. $\mu_\zeta(\{\rho<d\})\le Cd^\alpha$ uniformly in $\zeta$
($\alpha=\log\frac1{1-r_{\min}^{n_0}}/(n_0\log\frac1{r_{\min}})$). Proof: if the aligned block $jn_0+1..(j+1)n_0$ ($j<J$) of the coding of $x$ is special, then
$x\in S_{x|jn_0}S_s(\bar O)$, so $\rho(x)\ge\operatorname{dist}(x,\mathbb C\setminus S_{x|jn_0}(O))\ge r_{\min}^{jn_0}\eta_0$; the aligned blocks are independent under
$\mathbb P_\zeta$, each special with probability $\ge r_{\min}^{n_0}$. Consequences: $\mu_\zeta(\partial O)=0$; $\mu_\zeta(E_c\cap E_{c'})=0$ for $c\ne c'$ of
equal length (common points lie in $S_c(\partial O)$); $\mu_\zeta|_{E_c}=r_c(S_c)_*\mu_{\sigma^n\zeta}$; $\pi_\zeta$ is injective off a null set; $\mu_\zeta(O)=1$;
$\int\log_+^2(1/\rho)\,d\mu_\zeta\le C$ uniformly.

(T0d) Uniform AD-regularity (OSC volume argument: the sets $S_c(O)$ of a stopping antichain with $r_c\asymp s$ are disjoint and contain discs of
radius $\asymp s$, so boundedly many meet $B(z,s)$); $\operatorname{supp}\mu_\zeta=E_\zeta$; reduction from $\mu'$ to $\mu_\omega$ as in (M0b).
The coupling estimate (M0e) and Hausdorff continuity of $\zeta\mapsto E_\zeta$ hold with $\delta_1$ replaced by $\eta_0$ at deep points
($d_H(E_\zeta,E_{\zeta'})\le2r_{\max}^ND$ if $\zeta|N=\zeta'|N$).

(T0e) *Pure unrectifiability.* For $\zeta\in\Omega$, $\mu_\zeta(\Gamma)=0$ for every rectifiable curve $\Gamma$. Otherwise take $x$ a point of density of
$\mu_\zeta|_\Gamma$ (so $\mu_\zeta(B(x,s)\setminus\Gamma)=o(s)$) where $\Gamma$ has an approximate tangent line $\ell$ (so
$\mu_\zeta(\Gamma\cap B(x,s)\setminus\ell_{o(s)})\le A\mathcal H^1(\dots)=o(s)$). The cylinders $E^\zeta_{x|n}\subset B(x,r_{x|n}D)$ have mass $r_{x|n}$ and
carry all but $o(r_{x|n})$ of it in the strip of width $o(r_{x|n})$ about $\ell$. Rescale by $(S^\zeta_{x|n})^{-1}$; along a subsequence
$\sigma^n\zeta\to\zeta_*\in\Omega$, $\mu_{\sigma^n\zeta}\to\mu_{\zeta_*}$ weakly (coupling), so $\mu_{\zeta_*}$ is carried by a line and
$E_{\zeta_*}=\operatorname{supp}\mu_{\zeta_*}$ lies in it, contradicting (F3) (this is the proof of [P, lem:pu]). ⚠ density/tangent step not written in
full. Consequences for $\zeta\in\Omega$: $E_\zeta$ lies in no finite union of lines; contains no segment and no non-degenerate continuum
(a continuum in $E_\zeta$ has finite length, hence is rectifiable and has positive $\mu_\zeta$-mass, since $\mu_\zeta\asymp\mathcal H^1|_{E_\zeta}$); so $E_\zeta$ is
totally disconnected, $0$-dimensional, $m_2(E_\zeta)=0$.

(T0f) *Lemma taylor, local form.* If $f$ is real-analytic on a connected open $U$, $x\in E_\zeta\cap U$ ($\zeta\in\Omega$), and $f=0$ on
$E_\zeta\cap B(x,r)$ for some $r>0$, then $f\equiv0$ on $U$: if the Taylor series of $f$ at $x$ were non-zero, the blow-up of (M0g) at $x$ (cylinders
$E_{x|n}\subset B(x,r)$ for large $n$) would put $E_{\zeta_*}$, $\zeta_*\in\Omega$, in the zero set of a non-zero homogeneous polynomial, a finite union
of lines, contradicting (T0e); so $f\equiv0$ near $x$, and on $U$ by the identity theorem.

### Step 6.1 (replaces Lemma 1): a dichotomy with $L^2$ output
Kernel estimate (checked numerically, `code_blind_C2/checks.txt`): $|K(w_1)-K(w_2)|\le3|w_1-w_2|/\min(|w_1|,|w_2|)^2$; the same holds for
$C,\bar K,\bar C$. With (T0d): $\int_{|x-y|\ge d}|x-y|^{-2}d\mu_\zeta\le4A/d$ and $\int_{d\le|x-y|\le R}|x-y|^{-1}d\mu_\zeta\le2A(1+\log_2(R/d))$.

Call $(\zeta,u,x)$ *good* if $\zeta\in\Omega$, $u$ begins with a word special after position $0$, and $x\in E^\zeta_{us'}$ with $s'$ special after position
$|u|$. Then $d_u(x)\ge r_u\eta_0$ (T0a, T0b), so for good $x,x'\in E_{us'}$: $|\Psi_u(x)-\Psi_u(x')|\le3r_uD\cdot8A/(r_u\eta_0)=24AD/\eta_0$.
Let $\mathcal B=\sup|\Psi^\zeta_u(x)|$ over good triples.

**Lemma 6.1.** (a) If $\mathcal B=\infty$, then $T^*_K1=\infty$ $\mu_\omega$-a.e. (b) If $\mathcal B<\infty$, then
$\sup_{\zeta\in\Omega}\sup_n\|T^{(n)}_\zeta1\|_{L^2(\mu_\zeta)}\le C(\mathcal B)$.

*Proof.* (a) Given a good triple with $|\Psi^\zeta_u(x)|=A_0$: run the proof of Lemma 1 with the block $us'$ in place of $u$ (return times $t_i$ of
$\omega$ to $[\zeta|N]$, $N\ge|us'|$, independent blocks, Borel–Cantelli). A.e. $p\in E_\omega$ has $us'$ at positions $t_i+1..t_i+|us'|$ for infinitely
many $i$; for such $p$ with prefix $v$ ($|v|=t_i$), $p$ is deep in $E_v$ ($d_v(p)\ge r_v\eta_0$, as $u$ begins with a special word) and in $E_{vu}$
($d_{vu}(p)\ge r_{vu}\eta_0$, because of $s'$). The oscillation bound and the coupling give
$|\int_{E_v\setminus E_{vu}}K(p-y)d\mu_\omega|\ge A_0-24AD/\eta_0-\eta_N$, and the proof of [P, lem:ball] (it only uses
$B(p,r_v\eta_0)\cap E\subset E_v$, $B(p,r_{vu}\eta_0)\cap E\subset E_{vu}$) gives $T^*_K1(p)\ge(A_0-24AD/\eta_0-\eta_N-2/\eta_0)/2$. Let $A_0\to\infty$.
(b) Fix $\zeta\in\Omega$, $n$, $x=\pi_\zeta\xi$; let $a$ be the first multiple of $n_0$ with $\xi_{a+1..a+n_0}$ special ($\mathbb P_\zeta(a\ge jn_0)\le(1-r_{\min}^{n_0})^j$).
If $a+n_0\le n$: by (M0c) $\Psi_{\xi|n}(x)=\Psi_{\xi|a}(x)+\varepsilon\Psi^{\sigma^a\zeta}_w(y)$, $w=\xi_{a+1..n}$, $y=\sigma^ax$. First,
$|\Psi_{\xi|a}(x)|\le2A(1+\log_2(D/(r_{\min}^a\eta_0)))$ since $d_{\xi|a}(x)\ge r_{\xi|a}\eta_0$. Second, take a good point $y'\in E_{ws'}$; then
$|\Psi_w(y')|\le\mathcal B$ and, splitting $E\setminus E_w$ at $|z-y|=2r_wD$ (far part: kernel estimate, $\le24A$; near part: the two log bounds with
$d_w(y)\ge r_w\rho(\sigma^nx)$ and $|y'-z|\ge r_w\eta_0$), $|\Psi_w(y)-\Psi_w(y')|\le C(1+\log_+(1/\rho(\sigma^nx)))$.
If $a+n_0>n$: $|\Psi_{\xi|n}(x)|\le2A(1+\log_2(D/(r_{\min}^n\rho(\sigma^nx))))\le C(1+a+\log_+(1/\rho(\sigma^nx)))$.
So $|T^{(n)}_\zeta1(x)|\le\mathcal B+C(1+a(\xi)+\log_+(1/\rho(\sigma^nx)))$; $a$ has a geometric tail and $\sigma^nx\sim\mu_{\sigma^n\zeta}$, so (T0c) gives the
bound. $\square$

If $T_K$ is bounded on $L^2(\mu_\omega)$, Cotlar gives $T^*_K1\in L^2(\mu_\omega)$, so $\mathcal B<\infty$ by (a). Steps 6.2–6.5 show that $\mathcal B<\infty$
is impossible; hence $T^*_K1=\infty$ a.e. and R6 follows. *Assume $\mathcal B<\infty$ from now on.*

### Step 6.2 (replaces Lemma 2): Livšic with $L^2$ data, locally Lipschitz solution
(i) Cesàro means $h_N$ of $T^{(n)}$ are bounded in $L^2(m)$ by 6.1(b), and $\|h_N-F-Uh_N\|_{L^2(m)}\le C/N$ ($U$ is an isometry of $L^2(m)$:
$\tau_*m=m$, twists isometric). A weak limit $h$ satisfies $h=F+Uh$ $m$-a.e.
(ii) For $a,b$ in one first-level cylinder $E^{\zeta'}_j$: $|F_{\zeta'}(a)-F_{\zeta'}(b)|\le24A|a-b|/\min(d_j(a),d_j(b))$.
(iii) Backward orbits. For a past ($\hat\xi_{\le0}$ over $\hat\zeta$) and $x\in E_\zeta$: $d(\Phi_sx):=\operatorname{dist}(\Phi_sx,E_{\zeta^{(s)}}\setminus
E_{\hat\xi_{1-s}})\ge\max\{r_{\Phi_s}\rho(x),\,r_{\min}^{j_s}\eta_0\}$, where, if the past letters at levels $l+n_0,\dots,l+1$ ($l+n_0<s$) form a special word,
$j_s=s-l-n_0$ for the largest such $l$ (by (T0b) applied in $E_{\zeta^{(s)}}$ with $c$ = letters at levels $s,\dots,l+n_0+1$). For $\mathbb P$-a.e. past,
$j_s\le s_0+\theta s$ for $s\ge s_0(\text{past})$, where $\theta>0$ is fixed with $r_{\max}r_{\min}^{-\theta}<1$ (Borel–Cantelli on aligned blocks; the law of
$s_0$ has tails bounded uniformly in $\hat\zeta$). Hence for $\rho(x),\rho(x')\ge\eta$:
$$\sum_{s\ge1}|F(\Phi_sx)-F(\Phi_sx')|\le24A\,|x-x'|\sum_s\frac{r_{\Phi_s}}{\min(d(\Phi_sx),d(\Phi_sx'))}\le24A\Lambda(\text{past},\eta)|x-x'|,$$
$\Lambda=s_0/\eta+\eta_0^{-1}r_{\min}^{-s_0}\sum_s(r_{\max}r_{\min}^{-\theta})^s<\infty$.
(iv) Recurrence as in Lemma 2(iii), with the common good past chosen in addition inside $\{\Lambda(\cdot,\eta)\le\Lambda_0(\eta)\}$, a set of
conditional probability $\ge1/2$ uniformly in $\hat\zeta$ (choice of $\Lambda_0$); this is compatible with "a.e. past is good for $\xi$ and for $\xi'$".
Output: for $\hat\lambda$-a.e. $\hat\zeta$ and all $k\ge-1$, $h(\zeta^{(k)},\cdot)\circ\pi^{-1}$ is $L_\eta$-Lipschitz ($L_\eta=24A\Lambda_0(\eta)$) on a full-measure
subset of $E_{\zeta^{(k)}}\cap\{\rho\ge\eta\}$ for every $\eta=1/m$; since full-measure subsets of the relatively open sets $E\cap\{\rho>\eta\}$ are dense, $h$
has a representative $\tilde h_{\zeta^{(k)}}$ on $E_{\zeta^{(k)}}\cap O$, $L_\eta$-Lipschitz on $E\cap\{\rho>\eta\}$.
(v) $(\ast)$ holds at every $y\in E_{\zeta^{(k)}}$ with $\sigma y\in O$ (unique first letter by (T0a); $F$, $\sigma$, $\tilde h_{\zeta^{(k)}}$ at $y\in O$ and
$\tilde h_{\zeta^{(k-1)}}$ at $\sigma y$ are continuous there; equality a.e.).
⚠ (iv) is the step I checked least: the measurability/uniformity bookkeeping is as in Lemma 2 but not written line by line.

### Step 6.3 (replaces Step 3): cones with special pasts
Fix $\hat\zeta$ from 6.2, $\zeta=\zeta^{(0)}$, a base point $q\in E_\zeta\cap O$ ($\ne\emptyset$ by T0c) and levels $n_0<k_1<k_2<\cdots$,
$k_{i+1}-k_i>2n_0+2$. $\mathcal P$ = pasts whose letters at levels $k_i-1,\dots,k_i-n_0$ form a special word (for the patterns there), for every $i$;
all other letters free. Cones $\mathcal C_k$, $\nu_{\mathbf p}$ as in §R5 ($\nu_{k+1}|_{\mathcal C_k}=\nu_k$ by T0c).
(C1′) $\nu^{\rm ext}_{\mathbf p}=\nu_{\mathbf p}-\mu_\zeta$ (a positive measure, by the null overlaps of T0c) is carried by the union of closed pieces
$X_{\mathbf p}=\bigcup_k\Phi_k^{-1}\big(\bigcup_{j\ne\hat\xi_{1-k}}E^{\zeta^{(k)}}_j\big)$, and the $k$-th piece lies in
$\Phi_k^{-1}(\mathbb C\setminus S_{\hat\xi_{1-k}}(O))=\Phi_{k-1}^{-1}(\mathbb C\setminus O)\subset\mathbb C\setminus O$ (T0a and $\Phi_{k-1}(O)\subset O$).
(C2′) With $k=k_i-n_0-1$, $K=k_i-1$: $\operatorname{dist}(\mathcal C_k,\mathcal C_{\mathbf p}\setminus\mathcal C_K)\ge\eta_0/r_{\Phi_K}$ (T0b in $E_{\zeta^{(K')}}$, $K'>K$, pulled back).
Hence $\mathcal C_{\mathbf p}$ and $X_{\mathbf p}$ are closed and locally finite unions of compact pieces, each similar to a compact subset of some $E_{\zeta'}$,
$\zeta'\in\Omega$; so $X_{\mathbf p}$ is $0$-dimensional (sum theorem), does not separate the plane, has zero area, and contains no segment (Baire).
Cone field $\tilde G_{\mathbf p}(z)=\int[K(z-y)-K(q-y)]d\nu^{\rm ext}_{\mathbf p}(y)$: bianalytic on $\mathbb C\setminus X_{\mathbf p}\supseteq O$; [P, lem:field,
lem:Pfield] apply (linear growth; $\operatorname{dist}(q,X_{\mathbf p})\ge\rho(q)>0$).

**Lemma 6.4.** For $\mathbf p\in\mathcal P$ and $x\in E_\zeta\cap O$: $\tilde G_{\mathbf p}(x)=\tilde h_\zeta(q)-\tilde h_\zeta(x)$.
*Proof.* The coboundary identity $T^{(k)}_{\zeta^{(k)}}1(\Phi_kx)=\tilde h_{\zeta^{(k)}}(\Phi_kx)-\varepsilon_{\Phi_k}\tilde h_\zeta(x)$ holds for $x\in E_\zeta\cap O$
(iterate $(\ast)$ at $\Phi_sx$, whose $\sigma$-image $\Phi_{s-1}x$ lies in $O$). As in Lemma 3 the remainder after $k$ levels is
$|\tilde h_{\zeta^{(k)}}(\Phi_kx)-\tilde h_{\zeta^{(k)}}(\Phi_kq)|$. At $k=k_i-1$ both points lie in $S_s(\bar O)$, $s$ special, where $\rho\ge\eta_0$; so the
remainder is $\le L_{\eta_0/2}\,r_{\Phi_{k_i-1}}|x-q|\to0$. $\square$

**Lemma 6.5 (rigidity).** For $\mathbf p,\mathbf p'\in\mathcal P$: $\nu_{\mathbf p}=\nu_{\mathbf p'}$. *Proof.* $f=\tilde G_{\mathbf p}-\tilde G_{\mathbf p'}$ is real-analytic on the
connected open $U=\mathbb C\setminus(X_{\mathbf p}\cup X_{\mathbf p'})\supseteq O$ and vanishes on $E_\zeta\cap O$ (Lemma 6.4), which contains
$E_\zeta\cap B(x,r)$ for any $x\in E_\zeta\cap O$ and $r<\rho(x)$; (T0f) gives $f\equiv0$ on $U$,
so a.e.; $0=\partial^2_{\bar z}f=-\pi\partial_z(\nu^{\rm ext}_{\mathbf p}-\nu^{\rm ext}_{\mathbf p'})$, and the support argument (or [P, lem:R]) gives equality. $\square$

**Lemma 6.6 (symmetry contradiction).** Fix $\mathbf p\in\mathcal P$; let $\mathbf p^{[i]}\in\mathcal P$ change only the letter at level $k_i$ (not in a
special block). By Lemma 6.5 and the common deeper cone, $g_i=\Phi_{k_i}'^{-1}\Phi_{k_i}$ maps $\mathcal C=\operatorname{supp}\nu_{\mathbf p}$ onto itself.
(a′) *No translation* $t\ne0$ preserves $\mathcal C$ (blow-down replaces the cluster property): with $k,K$ as in (C2′), $\mathcal C_k+jt\subset\mathcal C_K$
for $|j|<\eta_0/(|t|r_{\Phi_K})$; applying $\Phi_K$: $E^{\zeta^{(K)}}_s+j\tau_i\subset E_{\zeta^{(K)}}$, $\tau_i=r_{\Phi_K}L_{\Phi_K}t$, for $|j\tau_i|<\eta_0$. Along a
subsequence $\zeta^{(K_i)}\to\zeta_*\in\Omega$, $E^{\zeta^{(K_i)}}_{s_i}\to A_*\ne\emptyset$, $\tau_i/|\tau_i|\to e$, $|\tau_i|\to0$, and Hausdorff continuity gives
$A_*+[-\eta_0/2,\eta_0/2]e\subset E_{\zeta_*}$, a segment, contradicting (T0e).
(b), (c) as in Lemma 5: common fixed point $c^*$ of the symmetry group of $\mathcal C$.
(d′) The letters $j\ne j'$ at level $k_i$ are followed inward by the special word at levels $k_i-1..k_i-n_0$, so by (T0b)
$\operatorname{dist}(\Phi_{k_i}E_\zeta,\Phi'_{k_i}E_\zeta)\ge r_{\min}\eta_0$, whence $r_{\min}\eta_0/r_{\Phi'_{k_i}}\le\operatorname{dist}(g_iE_\zeta,E_\zeta)\le(\rho_i+1)D^*$ and
$r_{\min}\eta_0\le(r_{\Phi_{k_i}}+r_{\Phi'_{k_i}})D^*\le2r_{\max}^{k_i}D^*\to0$. $\square$

**Conclusion.** $\mathcal B<\infty$ is impossible, so $T^*_K1=\infty$ $\mu_\omega$-a.e. and $T_K$ is unbounded on $L^2(\mu')$. $\blacksquare$
Where the hypotheses enter: (F2) gives (T0b), (T0c), the depth of good points, the special pasts and (C2′); (F3) gives pure unrectifiability,
which replaces the SSC facts (no segment, totally disconnected, not in finitely many lines) in (T0f), in the connectivity of $U$ and in (a′).
Some non-collinearity hypothesis is necessary: $[0,1]$ is an OSC self-similar set on which $T_K$ (a multiple of the Hilbert transform) is
bounded.

*SSC remark (by-product).* Under uniform SSC the same dichotomy holds with $\mathcal B=\sup$ of all cylinder sums over $\zeta\in\Omega$ (proof of
Lemma 1 without $\Theta$), and Steps 2–5 of §R5 use only $\mathcal B<\infty$. Hence $T^*_K1=\infty$ a.e. for every uniformly SSC Moran set, and
for every SSC self-similar set with **any** $G$. For self-similar sets this already follows from the paper's own proof (see Discrepancy 2),
although the paper lists it as open (sec:open item 3). ⚠ flag for audit.

---

## R1 — reconstructed: (a), (c), (d) via §R6; (b) in outline

*Reduction to (F1)–(F3) with $p=1$.* By [Sch94] OSC implies SOSC: an open $O''$ with $S_j(O'')\subset O''$ disjoint and $O''\cap E\ne\emptyset$.
Put $O=O''\cap B$, $B=B(c,R)\supset E$ with $R\ge\max_j|S_jc-c|/(1-r_j)$ (so $S_j(B)\subset B$): bounded, OSC, $E\cap O\ne\emptyset$. For $x\in E\cap O$ and
a word $u$ with $x\in E_u$, $r_uD<\rho(x)/2$: $\operatorname{dist}(S_u(\bar O),\mathbb C\setminus O)\ge\rho(x)/2=:\eta_0$, so (F2) holds with $n_0=|u|$. (F3) is the
hypothesis ($\Omega$ is one point).

(a), (c) [stronger than stated: any $G$]. §R6 gives $T^*_K1=\infty$ $\mu$-a.e., hence unboundedness. Principal values fail a.e.: $T_{K,\varepsilon}1(x)$
is bounded for $\varepsilon$ bounded below, so $\sup_\varepsilon|T_{K,\varepsilon}1(x)|=\infty$ forces divergence as $\varepsilon\to0$. (Independent check of the
p.v. part: Huovinen's theorem with pure unrectifiability (T0e)/[Mat82] gives failure on a set of positive measure, and the zero-one law of
[P, sec:open item 3] holds under OSC because the recursion $T_{K,\varepsilon}1(x)=\Psi_j(x)+\varepsilon_{L_j}T_{K,\varepsilon/r_j}1(S_j^{-1}x)$ holds for
$\varepsilon<d_j(x)$, positive a.e. by (T0c).) The CM/fixed-point route of [P, lem:CM] and [CU15, Thm 4.1] is not needed.

(b) $k\in\mathcal K\setminus\{0\}$. *Finite $G$:* run §R6 for the vector kernel $\mathbf k=(k\circ g)_{g\in G}$ as in [P, Theorem B, Steps 1–2]: localization
(null overlaps by T0c) gives $T_{k\circ g}$ bounded for all $g$, so $T^*_{\mathbf k}1\in L^2$; twists are permutation matrices (isometries); the kernel
estimate holds for $\mathcal K$; cone fields are sums of bianalytic and anti-bianalytic functions, so real-analytic off $X_{\mathbf p}$; Lemma 6.5 uses
(T0f) and [P, lem:R] componentwise ($X_{\mathbf p}\cup X_{\mathbf p'}$ is closed, of empty interior, contains no line); Lemma 6.6 is unchanged.
*Infinite $G$:* [P, lem:average] holds verbatim under OSC (localization only), so $T_{aK}$, $T_{c\bar K}$, $T_{bC}$, $T_{d\bar C}$ are bounded; (a)
excludes $a\ne0$ or $c\ne0$ ($T_{\bar K}f=\overline{T_K\bar f}$); [MMV96] plus (T0e) excludes $b\ne0$ or $d\ne0$.
⚠ The vector-valued version of 6.1–6.6 was not written out; I see no new difficulty.

(d) If $E\subset c+\mathbb Re$, then $K(x-y)=\bar e^{3}/(t-s)$ for $x=c+te$, $y=c+se$: a multiple of the Hilbert kernel; $\mu$ is normalized
Lebesgue measure on $E\subset\mathbb R$, and truncated Hilbert transforms are uniformly bounded on $L^2(\mathbb R)$, hence on $L^2(\mu)$.
Conversely (a). (Under SSC $E$ never lies in a line, [P, rem:noline]; under OSC it can, e.g. $[0,1]$.)

---

## R3 — reconstructed (from R1(b))

Suppose $\nu|_V=c\,\mathcal H^1|_{E'\cap V}$. (1) $T^{\mu_i}_{k\circ L_i^{-1},\varepsilon}f(\Phi_ix)=T^\mu_{k,t_i\varepsilon}(f\circ\Phi_i)(x)$ and
$\|f\circ\Phi_i\|^2_{L^2(\mu)}=t_i\|f\|^2_{L^2(\mu_i)}$, so $T_{k\circ L_i^{-1}}$ is bounded on $L^2(\mu_i)$ with the norm $\Theta$ of $T^\mu_k$; pass to
$L_i\to L_*$, so $k_i:=k\circ L_i^{-1}\to k_*:=k\circ L_*^{-1}\in\mathcal K\setminus\{0\}$ ($\mathcal K$ is finite-dimensional and $O(2)$-invariant).
(2) Weak limits: with smooth truncations (equivalent to sharp ones up to $O(A)$ by linear growth), the bilinear forms
$\iint\varphi_\varepsilon(x-y)k_i(x-y)f(y)g(x)\,d\mu_id\mu_i$, $f,g$ continuous with compact support in $V$, converge to the $\nu$-forms with $k_*$, and
$\|f\|_{L^2(\mu_i)}\to\|f\|_{L^2(\nu)}$; so $T_{k_*}$ is bounded on $L^2(\nu|_{V'})$ for $V'\Subset V$. (3) Pick a cylinder $E'_u\subset V'$ (it exists since
$E'$ meets $V$); restriction gives $T_{k_*}$ bounded on $L^2(\mathcal H^1|_{E'_u})$; since $\mathcal H^1|_{E'_u}=r_u(S_u)_*\mathcal H^1|_{E'}$ (OSC), $T_{k_*\circ L_u}$
is bounded on $L^2(\mathcal H^1|_{E'})$, $k_*\circ L_u\in\mathcal K\setminus\{0\}$, contradicting R1(b). (For SSC $E'$ use [P, Theorem B] instead of R1(b).)

## R4 — reconstructed

(a) = (M0f). (b) Let $\zeta^*=\bar b$ ($|b|=q$) be periodic in the orbit closure of $\omega$; then $\zeta^*\in\Omega$ (if $\zeta^*=\sigma^n\omega$, then
$\sigma^{n+jq}\omega=\zeta^*$ for all $j$). If $T_k$ is bounded on $L^2(\mu')$, it is bounded on $L^2(\mu_\omega)$ (M0b); localization to the clopen
cylinders (M0a, M0c) gives $T_{k\circ L^\omega_c}$ bounded on $L^2(\mu_{\sigma^n\omega})$, $|c|=n$, with uniform norms. Along $\sigma^{n_i}\omega\to\zeta^*$ and
$L^\omega_{c_i}\to L_*$, the weak-limit argument of R3(2) ($\mu_{\sigma^{n_i}\omega}\to\mu_{\zeta^*}$ weakly by M0e) gives $T_{k\circ L_*}$ bounded on
$L^2(\mu_{\zeta^*})$. Now $E_{\zeta^*}$ is the SSC self-similar set of the IFS $\{S^{\zeta^*}_c:|c|=q\}$ (ratio sum $1$) and $\mu_{\zeta^*}$ its natural
measure; it is not in a line (M0f); [P, Theorem B] (any $G$) gives a contradiction. (c) For $\omega$ drawn from an ergodic shift-invariant
measure with full support, Birkhoff gives a dense orbit a.s.; its closure is the full shift and contains periodic points.

*Remark (general $k\in\mathcal K$ without periodic points: not reconstructed).* If the group generated by all $L^a_j$ is finite, I expect
§R5 to go through for a vector kernel indexed by the (orbit-invariant, constant-cardinality) sets $G_\zeta=\{g: T_{k\circ g}$ bounded on
$\mu_\zeta\}$, but I did not check it. For infinite groups the obstacle is [P, lem:average]: localization in a Moran set changes the environment
together with the twist, so there is no single measure on which $T_{k\circ g}$ is bounded for $g$ in a coset of an infinite closed group; one
would need an equidistribution statement for the skew extension of $(\Omega,\sigma)$ by $\overline G$.

---

## R2 — reconstructed in outline (reading-dependent)

*Reading.* "Graph-directed strong OSC" is ambiguous: (i) graph-directed SSC (images of distinct edges from one vertex disjoint), or
(ii) graph-directed OSC with open sets $O_v$ and $E_v\cap O_v\ne\emptyset$ (SOSC). I treat (i) fully in outline and (ii) by the §R6 changes.

*Coding.* Points of $E_v$ are coded by infinite edge paths from $v$; $\mu_v\propto\mathcal H^1|_{E_v}$ is the image of a Markov measure (Perron–Frobenius
weights $r_e\theta_w/\theta_v$, $e:v\to w$, $A\theta=\theta$ for $A_{vw}=\sum_{e:v\to w}r_e$, spectral radius 1). Cylinders are similar copies of the $E_w$; under
(i) they are clopen and $\delta_1$-separated.
*Lemma 1:* $T_K$ bounded on $\mu_v$ ⇒ bounded on every $\mu_w$ (strong connectivity, localization, isometric twists) ⇒ all cylinder sums
bounded (the block $u$ recurs a.s. along the irreducible Markov chain; strong Markov property replaces independence).
*Lemma 2:* the cocycle lives over the one-sided Markov shift (ergodic, possibly periodic — irrelevant); natural extension = two-sided Markov
shift; past and future are independent given the vertex at time 0, so the common-good-past argument works and gives an $L'$-Lipschitz
$\tilde h_w$ on every $E_w$, with $(\ast)$ everywhere (no environment restriction: the environment is the vertex, determined by the path).
*Cones* are indexed by backward paths ending at $v$; Lemmas 3–4 hold verbatim.
*Symmetries:* changing one past edge may be impossible (no parallel edges). Instead: some vertex $u$ has two out-edges $e\ne e'$ (otherwise
$E_v$ is a point); by strong connectivity and padding with cycles (lengths congruent modulo the period), there are two paths
$\gamma\ne\gamma'$ of equal length $\ell$ from $u$ to a common vertex starting with $e$, $e'$. Inserting $\gamma$ or $\gamma'$ (reversed, as past
blocks) at sparse levels gives pasts $\mathbf p,\mathbf p^{[i]}$ with $\Phi_{k_i}(E_v)$, $\Phi'_{k_i}(E_v)$ in different first-level pieces at the outermost
changed level and ratio quotient in $[r_{\min}^\ell,r_{\min}^{-\ell}]$; Lemma 5 goes through ($\delta_1\le(r_{\Phi_{k_i}}+r_{\Phi'_{k_i}})D^*\to0$).
*(b):* the linear parts of cycles at a vertex generate a group whose closure is finite (then all $G_w=\{L_\gamma:\gamma:v\to w\}$ are finite, of
equal cardinality, and right multiplication by $L_e$ permutes them: vector kernel) or contains $SO(2)$ (averaging on a single $\mu_w$ as in
[P, lem:average]; [MMV96] for the Cauchy parts).
Under reading (ii): combine with §R6 (special blocks = paths whose image lies $\eta_0$-deep in $O_w$; strong connectivity gives their positive
frequency). ⚠ Outline only; not checked in detail.

---

## Discrepancies / remarks

1. **No contradiction with the paper found.** Every paper lemma I used ([P, lem:basic, lem:cyl, lem:ball, lem:cotlar, lem:blocks, lem:M1,
   lem:livsic, lem:field, lem:Pfield, lem:taylor, lem:R, lem:average, lem:pu, lem:spiral, Theorem B]) is used in its stated form or with $\delta_1$
   replaced by a uniform Moran constant.
2. **The paper understates its own Theorem A (sec:open item 3).** The proof of [P, lem:M1] shows, without using boundedness, that
   $|T^{(n)}1(x)|=A_0$ for one $x,n$ forces $T^*_K1\ge(A_0-C_{\rm osc}-3/\delta_1)/2$ on a full-measure set; and the proof of the first part of
   Theorem A uses boundedness only through $B<\infty$ ([P, lem:livsic] assumes only $B<\infty$; lem:spiral and prop:key are geometric).
   So either $B=\infty$ and $T^*_K1=\infty$ a.e., or $B<\infty$ and the paper's contradiction applies: $T^*_K1=\infty$ a.e. (hence principal values
   fail a.e.) for every SSC self-similar set and **every** $G$, including infinite $G$, which the paper lists as open.
   **The reconstruction also claims more than the paper proves**, which should be audited first: $T^*_K1=\infty$ a.e. for touching
   self-similar sets (sec:open item 2, via R6 with $p=1$) and for uniformly SSC Moran sets without periodic points and touching Moran sets
   (part of item 1). The key new ingredients are: the dichotomy of Lemma 1 / Lemma 6.1 (bounded cylinder sums, or $T^*_K1=\infty$ a.e.),
   cones indexed by pasts (no homothety words), past-independence of the cone field on $E_\zeta$ (Lemma 3/6.4), and the symmetry
   contradiction from changing one past letter.
3. ⚠ Least-checked steps: §R6 Step 6.2(iv) (recurrence with the extra restriction on pasts); (T0e) density/tangent step; vector-valued
   version for R1(b) in the touching case; all of R2.
4. Minor: the proof of [P, lem:M1] uses $3/\delta_1$ where [P, lem:ball] gives $2/\delta_1$ (harmless).
5. R2's hypothesis "graph-directed strong OSC" should be disambiguated in the statement file.
