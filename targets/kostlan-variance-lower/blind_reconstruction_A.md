Curated by Paata Ivanisvili

# Blind reconstruction A: lower bound for Var N(f_n), Kostlan's ensemble on S^m (N094)

Level: **1** (hypotheses and claimed conclusions only, from `blind_statements_A.md`).
Started: Mon Dec 21 2026, 03:45 PST.

## Reading record
Opened, in this order:
1. `targets/ROLES.md` (role "Blind reconstructor", owner directive on constants, writing rule).
2. `targets/kostlan-variance-lower/blind_statements_A.md` (my brief).
3. `problems/N094-variance-of-the-total-number-of-nodal-components/problem.tex`.
4. `problems/N096-order-of-growth-of-var-n-f-n-bogomolny-schmit-n/problem.tex`.
5. Directory listings (file names only, no file opened) of `targets/kostlan-variance/`, `targets/kostlan-lower-tail/`,
   `targets/nodal-variance/`, `targets/nodal-concentration-bf/` and `targets/kostlan-variance-lower/`.

6. `targets/kostlan-variance/AUDIT.md` (verified upper bound: what passed audit and blind reconstruction).
7. `targets/kostlan-variance/constructor_A.md`, lines 96–580 only (§§2–10: setting, facts F1–F6, Lemmas 3.1–3.6, §4 summary,
   §5, §6 Lemmas 6.1–6.4, §7, §8, §9, §10). Used: F1–F5, Lemmas 3.1, 3.4′, 3.5′ (with 3.5′.E, 3.5′.G), Lemma 6.1.
   At 04:08 PST a keyword search of the same file for the definition of $\Delta_{reg}$ also displayed its summary lines 25–26 and 65–68.
8. `targets/kostlan-lower-tail/AUDIT.md`: a keyword search only (grep for "chart", "Bargmann", "Lemma"); nothing from it is used.
9. A listing of `/tmp/lit/`, a scratch folder left by other processes, showed file names only; none of its files was opened. My own
   downloads are in `/tmp/blindA_lit/`.
10. Literature for L3: see §6.
11. At 04:13 PST a read-only `git status --short` listed untracked file names in the repository, including names in this target's
    folder; no file was opened because of it.

Not opened: every other file in `targets/kostlan-variance-lower/` (constructor report, `code_A/`, `AUDIT.md`,
`audit_hostile_A.md`), `targets/SEVENTH_PASS_CANDIDATES.md`, `targets/SIXTH_PASS_CANDIDATES.md`, `STATE.md`, `PROGRESS.md`,
`targets/whitenoise-variance-lower/`. No git command that writes was run, and no `git log` or `git show`; the only git
commands were read-only `git status` calls (item 11, and once more at 04:17 restricted to my own output paths).

**Summary of verdicts** (details in §9): L1 **VALID** (own proof, §4). L2 **VALID** (§5). L3 **split** (§6): for $m\ge3$, and
for the volume order $n^{m/2}$ in every $m\ge2$, NEW AS FAR AS WE CAN TELL; for $m=2$, a small power $n^\sigma$ is KNOWN up to a
routine adaptation of NS20 (main theorem plus its §13 on the antipodally symmetric case), so L3 as worded is not accurate for $m=2$.
Weakest points: §8.

---

## 1. Setting and notation

$m\ge2$, $n\ge3$. As in the verified file `targets/kostlan-variance/constructor_A.md` §2 (cited as **[KV]**), work on the sphere of
radius $\sqrt n$, $\mathbf M:=\mathbb S^m(\sqrt n)\subset\mathbb R^{m+1}$, with geodesic distance $d$, volume $dV$, and
$$K(x,y)=(x\cdot y/n)^n=\cos^n\!\big(d(x,y)/\sqrt n\big),\qquad f=f_X=\langle X,Y\rangle,\quad X\sim N(0,I_D),\quad D=\tbinom{n+m}{m}.$$
Then $f_X(\sqrt n\,u)\overset{d}{=}f_n(u)$ and $N(f_n)\overset d=N(X)$, where $N(\xi)$ is the number of components of $Z(f_\xi)$ for
$\xi\notin\Delta$ (discriminant). Further notation:
- $d^\pm(x,y):=\min\{d(x,y),d(x,-y)\}=\min\{d,\pi\sqrt n-d\}$ (projective distance). Since $|\cos\theta|=\cos\theta'\le e^{-\theta'^2/2}$ for
  $\theta':=\min(\theta,\pi-\theta)\in[0,\pi/2]$ ($\log\cos$ is concave with $\log\cos0=0$, $(\log\cos)'(0)=0$, $(\log\cos)''\le-1$):
  $$|K(x,y)|\le e^{-d^\pm(x,y)^2/2}.\tag{1.1}$$
- For $q\in\mathbf M$: $\varphi_q:=K(q,\cdot)=f_{Y(q)}$ (because $\langle Y(q),Y(x)\rangle=K(q,x)$), and $|Y(q)|=1$ ([KV] F1).
- $U_g(x):=(g(x),e_1g(x),\dots,e_mg(x))$ in an orthonormal frame of $T_x\mathbf M$; $H_g(x)$ the Riemannian Hessian; $C_0(g):=\{x:U_g(x)=0\}$.
  For a function $\mu$ put $\|\mu\|_{(x)}:=|U_\mu(x)|+\|H_\mu(x)\|$ (pointwise 2-jet norm).
- For $p\in\mathbf M$ fix an orthonormal frame of $T_p\mathbf M\cong\mathbb R^m$ and let $E_p(v):=\exp_p(v)=\cos\frac{|v|}{\sqrt n}\,p+\sqrt n\sin\frac{|v|}{\sqrt n}\,\frac v{|v|}$,
  $|v|\le4$ (the rescaled exponential chart).

## 2. Statements cited from verified files, with hypothesis checks

All from [KV] (audited VALID / VALID WITH FIXES (wording only) and independently reconstructed, `targets/kostlan-variance/AUDIT.md`).
- **F1** $\operatorname{Cov}U_X(x)=I_{m+1}$. **F2** $\operatorname{Var}H_X(x)(u,w)\le3$ for unit $u,w$. **F3** $f_\xi(-x)=(-1)^nf_\xi(x)$, so
  $C_0(\xi)=-C_0(\xi)$. **F4** $N(\xi)\le M_{n,m}<\infty$ for $\xi\notin\Delta$ (Milnor). **F5** rotation invariance.
  These hold for every $n\ge1$; no hypothesis to check.
- **Definitions** ([KV] §2): $\Delta:=\{\xi:C_0(\xi)\ne\emptyset\}$; $\Delta_{reg}:=\{\xi\in\Delta:\ C_0(\xi)=\{p,-p\}$ for some $p$, and $H_\xi(p)$ is
  non-degenerate$\}$; $\Delta_{sing}:=\Delta\setminus\Delta_{reg}$.
- **Lemma 3.1** (a) $\Delta$ is closed and Lebesgue-null (every $n\ge1$). (b) For $\xi_0\in\Delta_{reg}$ with $C_0(\xi_0)=\{\pm p_0\}$ there are an open
  $\mathcal U\ni\xi_0$, a smooth $p:\mathcal U\to\mathbf M$ with $p(\xi)$ a non-degenerate critical point of $f_\xi$, $c(\xi):=f_\xi(p(\xi))$, $\nabla c=Y(p(\xi))$,
  $\Delta\cap\mathcal U=\{c=0\}$, and $\mathcal U_\pm:=\{\pm c>0\}\cap\mathcal U$ connected. Hypothesis: $\xi_0\in\Delta_{reg}$ (checked where used).
- **Lemma 3.4′** $H^{D-1}(\Delta_{sing})=0$ for $n\ge3$. Hypothesis $n\ge3$: we take $n\ge n_0\ge3$.
- **Lemma 3.5′** (a) $N$ is locally constant on $\mathbb R^D\setminus\Delta$. (b) For $n\ge3$ and $\xi_0\in\Delta_{reg}$: $N\equiv N_\pm$ on $\mathcal U_\pm$
  and $|N_+-N_-|\le2$. Moreover, by its Step 1 ($Z(f_\kappa)=\{g=-\kappa\}$ near $\pm p_0$ with $g=f_{\xi_0}/k_0$ even, $k_0=K(p_0,\cdot)$,
  $k_0(p_0)=1$, and $c(\xi_0+\kappa Y(p_0))=\kappa+o(\kappa)$) and its Step 4, case $(\alpha)$: if $H_{\xi_0}(p_0)$ is positive definite (Morse index
  $0$), then $g\ge0$ near $p_0$, so $\{g=-\kappa\}$ is a small sphere for $\kappa<0$ and empty for $\kappa>0$, in each of the two antipodal
  balls, and no ports occur. Hence
  $$\textbf{(3.5′α)}\qquad \xi_0\in\Delta_{reg},\ H_{\xi_0}(p_0)>0\ \Longrightarrow\ N_-=N_++2 .$$
  Hypotheses: $n\ge3$, $\xi_0\in\Delta_{reg}$, index $0$ — checked in Step 6 below.
- **Lemma 6.1** For $q\ne\pm p$, $\rho=d(p,q)$, $\theta=\rho/\sqrt n$, $k(\rho)=\cos^n\theta$: in adapted frames
  $\operatorname{Cov}(U_X(p),U_X(q))=\begin{pmatrix}I&B\\B^T&I\end{pmatrix}$ with $\det=\det S=:s_n(\rho)$, $S=I-B^TB=S_2\oplus\tau I_{m-1}$,
  $\tau=1-\cos^{2n-2}\theta$, $S_2=\begin{pmatrix}1-k^2-k'^2&-k'(k+k'')\\-k'(k+k'')&1-k'^2-k''^2\end{pmatrix}$, and (c) the spectrum of $S$ is
  symmetric under $\rho\mapsto\pi\sqrt n-\rho$. Also from [KV] §2: $k'=-\sqrt n\sin\theta\cos^{n-1}\theta$, $k''=(n-1)\sin^2\theta\cos^{n-2}\theta-\cos^n\theta$,
  and (proof of Lemma 6.3) $k^2+k'^2=(1-u)^{n-1}(1+(n-1)u)$, $u=\sin^2\theta$. No hypothesis beyond $q\neq\pm p$.

Nothing else is transplanted. In particular, the two-point non-degeneracy needed here is **stronger** than [KV] Lemmas 6.2–6.4 (which bound
only $\sigma_2(S)$ and give $\det S>0$ only qualitatively); I prove the needed uniform bound on $\det S$ in Lemma C below.

## 3. Uniform local lemmas (my proofs)

**Lemma A (charts; uniform Bargmann–Fock limit).** For every $k$ there are $C_k,n_k$ such that for $n\ge n_k$ and every $p$:
(a) $\kappa_n(v,w):=K(E_p(v),E_p(w))$ satisfies $\|\kappa_n-\kappa_{BF}\|_{C^k(\bar B(0,4)^2)}\le C_k/n$, $\kappa_{BF}(v,w)=e^{-|v-w|^2/2}$;
(b) $(1-3/n)|\eta|\le|dE_p(v)\eta|\le|\eta|$ for $|v|\le4$; hence $E_p$ is a diffeomorphism of $\bar B(0,4)$ onto the geodesic ball
$\bar B_{\mathbf M}(p,4)$, $d(E_pv,E_pw)\le|v-w|\le(1-3/n)^{-1}d(E_pv,E_pw)$ for $|v|,|w|\le2$, and $E_p(B(v,s))\supset B_{\mathbf M}(E_pv,s/2)$ for $|v|\le2$, $s\le1$.

*Proof.* (a) With $\tilde E(a):=\cos|a|\,e_0+\sin|a|\,\hat a$ the exponential map of the unit sphere, $E_p(v)/\sqrt n=\tilde E(v/\sqrt n)$ and
$\kappa_n(v,w)=\tilde h(v/\sqrt n,w/\sqrt n)^n$, $\tilde h(a,b):=\tilde E(a)\cdot\tilde E(b)$, a real-analytic function near $0$ with
$\tilde h(a,b)=1-\frac12|a-b|^2+O(|(a,b)|^4)$ (expand $\cos|a|$ and $\sin|a|\,\hat a=a(1-|a|^2/6+\dots)$). So
$\mathcal R(a,b):=\log\tilde h(a,b)+\frac12|a-b|^2$ is analytic near $0$ with $\partial^\gamma\mathcal R=O(|(a,b)|^{(4-|\gamma|)_+})$, and
$n\log\tilde h(v/\sqrt n,w/\sqrt n)=-\frac12|v-w|^2+n\mathcal R(v/\sqrt n,w/\sqrt n)$, where the $\gamma$-th derivative of the last term is
$O(n^{1-|\gamma|/2}\,n^{-(4-|\gamma|)_+/2})=O(n^{-1})$ on $\bar B(0,4)^2$. Exponentiate. (b) In polar coordinates the pulled-back metric is
$dr^2+(\sqrt n\sin(r/\sqrt n))^2d\Omega^2$ and $1\ge\sqrt n\sin(r/\sqrt n)/r\ge1-r^2/(6n)\ge1-3/n$ for $r\le4$. A minimizing geodesic between
points of $B_{\mathbf M}(p,2)$ has length $\le4$ and stays in $\bar B_{\mathbf M}(p,4)$; pull it back. $\square$

**Lemma B (jets of $\varphi_q$).** For $n\ge n_0$, $|\alpha|\le3$, $|v|\le4$ and $p,q\in\mathbf M$:
$|\partial_v^\alpha K(q,E_p(v))|\le C\,(1+d^\pm(p,q))^3e^{-(d^\pm(p,q)-4)_+^2/4}$, and likewise $\|\varphi_q\|_{(x)}\le C(1+d^\pm(x,q))^2e^{-d^\pm(x,q)^2/4}$.

*Proof.* Put $h(v):=q\cdot E_p(v)/n=\cos\theta(v)$, $\theta(v)$ the angle between $q$ and $E_p(v)$. As $h(v)=(q/\sqrt n)\cdot\tilde E(v/\sqrt n)$,
$|\partial^\beta h|\le C_\beta n^{-|\beta|/2}$, and for $|\beta|=1$, since $\partial_j\tilde E$ is tangent at $\tilde E$ with norm $\le1$,
$|\partial_jh|\le n^{-1/2}|\sin\theta|$. By Faà di Bruno, $\partial^\alpha(h^n)$ is a sum of terms $\frac{n!}{(n-j)!}h^{n-j}\prod_{l=1}^j\partial^{\beta_l}h$ over
partitions of $\alpha$ into $j$ blocks; with $a$ blocks of size $1$ we have $|\alpha|\ge a+2(j-a)$, so the term is
$\le C\,n^{j-|\alpha|/2}|\sin\theta|^a|\cos\theta|^{n-j}\le C(\sqrt n|\sin\theta|)^a|\cos\theta|^{n-3}$. Now $\sqrt n|\sin\theta|\le d^\pm(q,E_pv)$ and
$|\cos\theta|^{n-3}\le e^{-(n-3)\theta'^2/2}\le e^{-d^\pm(q,E_pv)^2/4}$ for $n\ge6$, and $d^\pm(q,E_pv)\ge d^\pm(q,p)-4$. The pointwise jet bound
is the same computation at $v=0$ (at $v=0$ the chart Hessian is the Riemannian one). $\square$

**Packing.** If $p_1,\dots,p_k$ satisfy $d^\pm(p_i,p_j)\ge R\ge1$ ($i\ne j$), then for every $x$ and $l\ge0$,
$\#\{j:d^\pm(x,p_j)<l\}\le C_m(1+l/R)^m$ (the sets $B(\pm p_j,R/2)$ are disjoint and lie in the $d^\pm$-ball of radius $l+R/2$ about
$x$). Consequently, with Lemma B, for every $x\in\mathbf M$ and $|v|\le4$:
$$\sum_j\|\varphi_{p_j}\|_{(x)}\le C_m,\qquad \sum_{j:\,d^\pm(p_j,p_i)\ge R}\big\|\varphi_{p_j}\circ E_{p_i}\big\|_{C^3(\bar B(0,4))}\le C_me^{-R^2/32}\quad(R\ge R_0).\tag{3.1}$$
Also, by (1.1), the Gram matrix $G_{ij}=K(p_i,p_j)$ has $\|G\|\le\max_i\sum_j|G_{ij}|\le1+C_me^{-R^2/8}\le\frac54$ for $R\ge R_0$, and
$\int_{\mathbf M}|\varphi_q|\,dV\le2|\mathbb S^{m-1}|\int_0^\infty e^{-\rho^2/2}\rho^{m-1}d\rho=:C_m$ ([KV] §7; (1.1) and $\sqrt n\sin(\rho/\sqrt n)\le\rho$).

**Lemma C (uniform two-point non-degeneracy).** For every $r\in(0,1]$ there are $c(r)>0$ and $n(r)$ such that for $n\ge n(r)$ and all
$x,y\in\mathbf M$ with $d^\pm(x,y)\ge r$: $\det\operatorname{Cov}(U_X(x),U_X(y))=s_n(d(x,y))\ge c(r)$.

*Proof.* By Lemma 6.1(c) it suffices to take $\rho\in[r,\pi\sqrt n/2]$. With $u=\sin^2\theta$, $x_\rho:=(n-1)u\ge\frac{4(n-1)}{\pi^2n}\rho^2\ge\frac{8}{3\pi^2}\rho^2$
(Jordan, $n\ge3$): $\tau\ge1-e^{-x_\rho}$; $k^2+k'^2\le(1+x_\rho)e^{-x_\rho}$; and
$|k''|\le x_\rho(1-u)^{(n-2)/2}+(1-u)^{n/2}\le(1+x_\rho)e^{-x_\rho/4}$ (as $(n-2)/(2(n-1))\ge\frac14$). Let $\varepsilon:=(1+x_\rho)e^{-x_\rho/4}$. Then the
diagonal entries of $S_2$ are $\ge1-2\varepsilon$, the off-diagonal one is $\le\sqrt\varepsilon(\sqrt\varepsilon+\varepsilon)\le2\varepsilon$, so
$\det S_2\ge(1-2\varepsilon)^2-4\varepsilon^2\ge\frac12$ and $\tau\ge\frac12$ once $\varepsilon\le\frac1{10}$, i.e. for $\rho\ge\rho_1$ (an absolute constant), all $n\ge3$.
On $[r,\rho_1]$: $k,k',k''$ converge uniformly to those of $k_{BF}(\rho)=e^{-\rho^2/2}$ ($n\log\cos(\rho/\sqrt n)=-\rho^2/2+O(\rho^4/n)$ in $C^2[0,\rho_1]$), and
$\tau\to1-e^{-\rho^2}$. The limit $\det S_2^{BF}(\rho)$ is the conditional-covariance determinant of $(X(\rho),X'(\rho))$ given $(X(0),X'(0))$ for the stationary
process with covariance $e^{-s^2/2}$, whose spectral measure $N(0,1)$ has full support; a vanishing combination
$aX(0)+bX'(0)+cX(\rho)+dX'(\rho)$ would force $a+ib\lambda+(c+id\lambda)e^{i\rho\lambda}\equiv0$ on $\mathbb R$, impossible for $\rho\ne0$ unless
$a=b=c=d=0$. So $\det S_2^{BF}$ is continuous and positive on $[r,\rho_1]$, and for $n\ge n(r)$, $s_n\ge\frac12\min_{[r,\rho_1]}\det S_2^{BF}\cdot(\frac12(1-e^{-r^2}))^{m-1}$. $\square$

[numerical] `code_blind_A/two_point_det.py` evaluates $\min_{\rho\in[r,\pi\sqrt n-r]}s_n(\rho)$ for several $n$ and $r$ (§7).

**Kac–Rice tools (KR).** All fields below are, conditionally on finitely many auxiliary variables, Gaussian in $X_1$ (defined in Step 2) with
$C^\infty$ paths, defined on finite-dimensional manifolds (with boundary), and with non-degenerate one-point laws whose densities are bounded on
compacts. Under these hypotheses: a.s. there are no degenerate zeros (Bulinskaya; Azaïs–Wschebor [AW09, Prop. 6.5]); the Rice formula holds
with equality, also with bounded weights depending continuously on the point and on the path (marks), [AW09, Thms 6.2–6.4] (applied in charts);
and by monotone approximation it extends to indicator weights of closed or open sets in the needed direction. [Numbering of [AW09] from memory;
the statements are the standard ones.]

(Lemma B is stated for $|\alpha|\le3$; the same proof gives $|\partial^\alpha_vK(q,E_pv)|\le C_a(1+d^\pm(p,q))^{a}e^{-(d^\pm(p,q)-4)_+^2/4}$ for
$|\alpha|\le a$, any fixed $a$, $n\ge2a$. It is used with $a=a_m:=m+4$ in Lemma D.)

## 4. Theorem (L1) and its proof

**Theorem.** For every $m\ge2$ there are $c_m>0$ and $n_0(m)$ such that $\operatorname{Var}N(f_n)\ge c_m\,n^{m/2}$ for all $n\ge n_0(m)$.

**Mechanism in one paragraph.** Pick $k\asymp n^{m/2}$ sites, pairwise $R$-separated in $d^\pm$. Split the Kostlan coefficient vector exactly as
$X=X_1+\delta\sum_j\zeta_jY(p_j)$: a non-degenerate Gaussian "background" $X_1$ plus small independent Gaussian bumps $\delta\zeta_j\varphi_{p_j}$
at the sites. Then $\operatorname{Var}N\ge\mathbb E\operatorname{Var}(N\mid X_1)\ge\sum_i\operatorname{Var}(\mathbb E[N\mid X_1,\zeta_i]\mid X_1)$ (first-order Hoeffding
projections in the bumps, *conditionally on the background*). For each site, with probability $\asymp\delta$ the background has, near $p_i$, a
non-degenerate local minimum with value in a window of width $\asymp\delta$; then moving $\zeta_i$ across a threshold creates or destroys one
small oval at the minimum and its antipodal copy, which changes $N$ by exactly $\pm2$, with a sign fixed by the direction of the move. Everything
else that can happen along the move (other singular events anywhere on $\mathbf M$, atypical neighbouring bumps) costs $O(\delta^2)$ by a
two-point Kac–Rice bound, or a factor $e^{-cR^2}$. Each site therefore contributes $\gtrsim\delta$ to the variance. Conditioning on the
background is what defeats the level symmetry $f\mapsto-f$: a local maximum near level $0$ gives the opposite sign, but different backgrounds are
not averaged before squaring.

### Step 1 (sites)
Let $R\ge R_0$ and $n\ge n_0(R)$. Let $p_1,\dots,p_k\in\mathbf M$ be a maximal family with $d^\pm(p_i,p_j)\ge R$ for $i\ne j$. By maximality the
sets $B(p_j,R)\cup B(-p_j,R)$ cover $\mathbf M$, so $2k\,C_mR^m\ge|\mathbb S^m|n^{m/2}$, i.e. $k\ge c'_m\,n^{m/2}R^{-m}$.

### Step 2 (exact decomposition)
Let $\mathbf Y:=[Y(p_1)\cdots Y(p_k)]\in\mathbb R^{D\times k}$; $\mathbf Y^T\mathbf Y=G$ and $\|\mathbf Y\mathbf Y^T\|=\|G\|\le\frac54$ (§3). For $\delta\in(0,\frac12]$,
$\Gamma_1:=I-\delta^2\mathbf Y\mathbf Y^T\ge(1-\frac5{16})I\ge\frac12I$. Let $X_1\sim N(0,\Gamma_1)$, $\zeta=(\zeta_1,\dots,\zeta_k)\sim N(0,I_k)$ and
$\zeta'_1,\dots,\zeta'_k$ i.i.d. $N(0,1)$, all independent. Then $X:=X_1+\delta\mathbf Y\zeta\sim N(0,I_D)$, i.e. $f=f_1+\delta\sum_j\zeta_j\varphi_{p_j}$
with $f_1:=f_{X_1}$. **Property (P):** for every linear $T:\mathbb R^D\to\mathbb R^a$, $\frac12TT^T\le\operatorname{Cov}(TX_1)\le TT^T=\operatorname{Cov}(TX)$, hence
$\det\operatorname{Cov}(TX_1)\ge2^{-a}\det(TT^T)$. In particular $\operatorname{Cov}U_{f_1}(x)\ge\frac12I$; entries of $H_{f_1}(x)$ have variance $\le3$;
$\det\operatorname{Cov}(U_{f_1}(x),U_{f_1}(y))\ge2^{-2m-2}s_n(d(x,y))$; and $X_1$ (hence $X$, conditionally on $\zeta$) has a density on $\mathbb R^D$.

### Step 3 (variance reduction)
$N:=N(X)$ is a.s. defined (Lemma 3.1(a)) and bounded (F4). By the law of total variance, $\operatorname{Var}N\ge\mathbb E\operatorname{Var}(N\mid X_1)$.
Given $X_1$, $N$ is a bounded function of the independent $\zeta_1,\dots,\zeta_k$, and the first-order Hoeffding projections
$\mathbb E[N\mid X_1,\zeta_i]-\mathbb E[N\mid X_1]$ are pairwise orthogonal and orthogonal to the remainder; so
$\operatorname{Var}(N\mid X_1)\ge\sum_i\operatorname{Var}(\mathbb E[N\mid X_1,\zeta_i]\mid X_1)$. With $h_i(z):=\mathbb E[N\mid X_1,\zeta_i=z]$,
$\operatorname{Var}(h_i(\zeta_i)\mid X_1)=\frac12\mathbb E[(h_i(\zeta_i)-h_i(\zeta'_i))^2\mid X_1]$ and $h_i(\zeta_i)-h_i(\zeta_i')=\mathbb E[D_i\mid\mathcal H_i]$, where
$$\mathcal H_i:=\sigma(X_1,\zeta_i,\zeta'_i),\qquad D_i:=N(X)-N(X^{(i)}),\qquad X^{(i)}:=X+\delta(\zeta'_i-\zeta_i)Y(p_i)\ (\sim N(0,I_D)).$$
Hence
$$\operatorname{Var}N\ \ge\ \tfrac12\sum_{i=1}^k\mathbb E\big[(\mathbb E[D_i\mid\mathcal H_i])^2\big].\tag{4.1}$$

### Step 4 (the path and its jumps)
Fix $i$. Put $\xi(t):=X+t\delta(\zeta_i'-\zeta_i)Y(p_i)$, $t\in[0,1]$, so $\xi(0)=X$, $\xi(1)=X^{(i)}$, and $g_t:=f_{\xi(t)}=f_1+\mu_t$ with
$\mu_t:=\delta\sum_{j\ne i}\zeta_j\varphi_{p_j}+\delta z_t\varphi_{p_i}$, $z_t:=\zeta_i+t(\zeta_i'-\zeta_i)$. Let
$M_{tot}:=\#\{(t,x)\in[0,1]\times\mathbf M:\ U_{g_t}(x)=0\}$.

**Claim 4.1.** Almost surely $\xi(\cdot)$ meets $\Delta$ at finitely many times $t_1<\dots<t_l$, each $\xi(t_k)\in\Delta_{reg}$, $M_{tot}=2l$, and
$|D_i|\le2l=M_{tot}$.

*Proof.* Condition on $(\zeta,\zeta_i')$; then $X$ has a density and $w:=\delta(\zeta'_i-\zeta_i)Y(p_i)\ne0$ a.s. Let $\pi$ be the orthogonal projection onto
$w^\perp$. (1) The starting points whose line $\xi+\mathbb Rw$ meets $\Delta_{sing}$ form $\pi^{-1}(\pi(\Delta_{sing}))$, which is Lebesgue-null because
$H^{D-1}(\pi(\Delta_{sing}))\le H^{D-1}(\Delta_{sing})=0$ (Lemma 3.4′, $n\ge3$). (2) By Fubini and Lemma 3.1(a), a.s. the line meets $\Delta$ in a set of
length $0$. (3) $\Delta=\{\xi:\exists x,\ |x|^2=n,\ \nabla P_\xi(x)=0\}$ ($P_\xi$ the homogeneous polynomial with $f_\xi=P_\xi|_{\mathbf M}$; by Euler's identity
$\nabla P_\xi(x)=0\iff U_\xi(x)=0$) is semialgebraic (Tarski–Seidenberg), so $\{t:\xi+tw\in\Delta\}$ is a finite union of points and intervals,
hence finite by (2). (4) At each $t_k$, $\xi(t_k)\in\Delta_{reg}$; with $\mathcal U$ from Lemma 3.1(b), each one-sided piece
$\xi((t_k,t_k+\varepsilon))$, $\xi((t_k-\varepsilon,t_k))$ is connected and lies in $\mathcal U\setminus\Delta=\mathcal U_+\sqcup\mathcal U_-$, so in one of them, and by
Lemma 3.5′(b) the jump of $t\mapsto N(\xi(t))$ at $t_k$ is $0$ or $\pm(N_+-N_-)$, of modulus $\le2$. Between consecutive $t_k$ the path avoids $\Delta$
and $N(\xi(t))$ is constant (Lemma 3.5′(a)). Finally $C_0(g_{t_k})=\{\pm p\}$ has exactly two points, and $C_0(g_t)=\emptyset$ otherwise. $\square$

### Step 5 (the events)
Constants $\lambda\in(0,1]$, $\Lambda\ge1$ are fixed in Lemma D; $r:=\lambda/(4\Lambda)$. For the site $i$ put $F:=f_1\circ E_{p_i}$, $\Phi:=\varphi_{p_i}\circ E_{p_i}$ on
$\bar B(0,4)$; $\Phi(v)=\cos^n(|v|/\sqrt n)>0$ there, and $\Phi\ge\frac12$ on $B(0,1)$ for $n\ge n_0$. Let $C_\Phi:=\sup_n\|\Phi\|_{C^3(\bar B(0,4))}<\infty$
(Lemma A) and $\kappa_0:=3C_\Phi+1$.
- $T_i^0:=\{\|\nabla^3F\|_{L^\infty(B(0,3))}\le\Lambda\}\cap\{\exists v\in B(0,1):\ \nabla F(v)=0,\ \nabla^2F(v)\ge\lambda I,\ |F(v)|\le\delta\Phi(v)\}$, an event of $X_1$.
  On $T_i^0$ the set of such $v$ is finite (Lemma D(D3)); let $v^*$ be its lexicographically smallest element and $\tau^*:=-F(v^*)/(\delta\Phi(v^*))\in[-1,1]$.
- $S_i:=\{|\zeta_i|,|\zeta'_i|\le3\}\cap\big(\{\zeta_i\le\tau^*-1,\ \zeta'_i\ge\tau^*+1\}\cup\{\zeta'_i\le\tau^*-1,\ \zeta_i\ge\tau^*+1\}\big)$.
- $T_i:=T_i^0\cap S_i\in\mathcal H_i$, and $\sigma:=\operatorname{sign}(\zeta_i'-\zeta_i)$.
- $L_i:=\{\sum_{j\ne i}|\zeta_j|\,\|\varphi_{p_j}\circ E_{p_i}\|_{C^3(\bar B(0,3))}>\frac14\}$, which depends only on $(\zeta_j)_{j\ne i}$ and is independent of $\mathcal H_i$. By (3.1)
  and Markov, $P(L_i)\le4\,C_me^{-R^2/32}$. (5.1)
- Since $[\tau^*+1,3]\supset[2,3]$ and $[-3,\tau^*-1]\supset[-3,-2]$: $P(S_i\mid X_1)\ge c_S:=2P(Z\in[2,3])^2>0$ on $T_i^0$, so $P(T_i)\ge c_SP(T_i^0)$.
- On $T_i^0$ let $M_{out}:=\#\{(t,x)\in[0,1]\times\mathbf M:\ U_{g_t}(x)=0,\ x\notin E_{p_i}(B(v^*,r))\cup(-E_{p_i}(B(v^*,r)))\}$ (and $M_{out}:=0$ off $T_i^0$).

**Lemma D (local positive probability).** There are $\lambda,\Lambda,c_T,\delta_D>0$ and $n_D$, depending only on $m$, such that for all $\delta\in(0,\delta_D]$,
$n\ge n_D$, every $R\ge R_0$, every admissible configuration and every $i$: $P(T_i^0)\ge c_T\,\delta$.

*Proof.* Take $\lambda:=\frac12$. Let $Y_\circ:=\#\{v\in B(0,1):\nabla F(v)=0,\ \nabla^2F(v)>\lambda I,\ |F(v)|<\delta\Phi(v)\}$ and
$A_\Lambda:=\{\|\nabla^3F\|_{L^\infty(B(0,3))}\le\Lambda\}$; then $T_i^0\supset\{Y_\circ\ge1\}\cap A_\Lambda$.

(D0) *2-jet law.* Let $\Sigma_2(v):=\operatorname{Cov}(F(v),\nabla F(v),\nabla^2F(v))$ (chart derivatives). By Lemma A(a) (for $f$) and Lemma B with (3.1)
(for the correction $-\delta^2\sum_jj_2(\varphi_{p_j}\circ E_{p_i})(v)^{\otimes2}$), $|\Sigma_2(v)-\Sigma_2^{BF}|\le C/n+C\delta^2$ for $|v|\le1$, where for
$\kappa_{BF}$: $\operatorname{Var}F=1$, $\operatorname{Cov}(F,\nabla F)=0$, $\operatorname{Cov}\nabla F=I$, $\operatorname{Cov}(F,\partial_{ab}F)=-\delta_{ab}$,
$\operatorname{Cov}(\partial_aF,\partial_{bc}F)=0$, $\operatorname{Cov}(\partial_{ab}F,\partial_{cd}F)=\delta_{ab}\delta_{cd}+\delta_{ac}\delta_{bd}+\delta_{ad}\delta_{bc}$. So for
$\Sigma_2^{BF}$, given $(F,\nabla F)=(u,0)$, $\nabla^2F\sim-uI+W$ with $W$ symmetric, $W_{aa}\sim N(0,2)$, $W_{ab}\sim N(0,1)$ ($a<b$) independent — a
non-degenerate Gaussian on $\operatorname{Sym}_m$, so $P(-uI+W>\frac12I)\ge P(W>\frac32I)>0$ for $|u|\le1$. The conditional law $N(u\beta(\Sigma_2),\Gamma(\Sigma_2))$ depends
continuously on $\Sigma_2$ near $\Sigma_2^{BF}$, and $(\Sigma_2,u)\mapsto P(N(u\beta,\Gamma)\in O)$ is lower semicontinuous for open $O$ (portmanteau) and positive
wherever $\Gamma>0$. By compactness there are $\varepsilon_0,c_H>0$ with $P(\nabla^2F(v)>\lambda I\mid F(v)=u,\nabla F(v)=0)\ge c_H$ whenever
$|\Sigma_2(v)-\Sigma_2^{BF}|\le\varepsilon_0$ and $|u|\le1$. Choose $n_D,\delta_D$ with $C/n_D+C\delta_D^2\le\varepsilon_0$. Also the density of $(F(v),\nabla F(v))$ at
$(u,0)$ lies in $[p_{min},p_{max}]\subset(0,\infty)$ for $|u|\le1$ (its covariance is within $\varepsilon_0$ of $I_{m+1}$).

(D1) By the Rice formula for the zeros of $\nabla F$ on $B(0,1)$ with the (lower semicontinuous) mark $\mathbf 1\{\nabla^2F>\lambda I,|F|<\delta\Phi\}$,
$$\mathbb EY_\circ=\int_{B(0,1)}\int_{|u|<\delta\Phi(v)}\mathbb E\big[|\det\nabla^2F(v)|\mathbf 1\{\nabla^2F(v)>\lambda I\}\,\big|\,F(v)=u,\nabla F(v)=0\big]\,p_{(F(v),\nabla F(v))}(u,0)\,du\,dv
\ \ge\ |B(0,1)|\,\delta\,\lambda^m\,c_H\,p_{min}=:c_Y\delta,$$
using $2\delta\Phi\ge\delta$ on $B(0,1)$ and $\delta\le1$.

(D2) Given $(F(v),\nabla F(v))=(u,0)$, $F$ is Gaussian with mean $u\,a_v(\cdot)$ ($\|a_v\|_{C^{3+s}(B(0,3))}\le C$) and covariance $\le$ that of $F$. With
$s:=\lfloor m/2\rfloor+1$, Sobolev's embedding $H^s(B(0,3))\subset C^0$ and the uniform bounds on kernel derivatives of order $\le2(3+s)$ (Lemma A, and
Lemma B with $a=m+4$ and (3.1)) give $\mathbb E[\|\nabla^3F\|^2_{L^\infty(B(0,3))}\mid\cdot]\le C$ and $\mathbb E[(\det\nabla^2F(v))^2\mid\cdot]\le C$ for
$|u|\le1$. Hence, by the Rice formula with the mark $\mathbf 1_{A_\Lambda^c}$ (a functional of the path, lower semicontinuous in $C^3$) and Cauchy–Schwarz,
$\mathbb E[Y_\circ\mathbf 1_{A_\Lambda^c}]\le|B(0,1)|\,2\delta\,p_{max}\,C^{1/2}(C/\Lambda^2)^{1/2}=:C'\delta/\Lambda$.

(D3) On $A_\Lambda$, if $\nabla F(v)=\nabla F(v')=0$, $v,v'\in B(0,1)$, $\nabla^2F(v)\ge\lambda I$, then $0=\big(\int_0^1\nabla^2F(v+s(v'-v))ds\big)(v'-v)$ and the matrix is
$\ge(\lambda-\Lambda|v'-v|/2)I$, so $|v'-v|\ge2\lambda/\Lambda$. Hence $Y_\circ\mathbf 1_{A_\Lambda}\le Y_{max}:=C_m(1+\Lambda/\lambda)^m$.

Choose $\Lambda:=\max(1,2C'/c_Y)$. Then $P(T_i^0)\ge P(Y_\circ\mathbf 1_{A_\Lambda}\ge1)\ge\mathbb E[Y_\circ\mathbf 1_{A_\Lambda}]/Y_{max}\ge(c_Y-C'/\Lambda)\delta/Y_{max}\ge c_T\delta$
with $c_T:=c_Y/(2Y_{max})$. All constants depend only on $m$. $\square$

### Step 6 (deterministic local analysis on $T_i\cap L_i^c$)
Assume $\delta\le\delta_6:=\min\{\lambda/(4\kappa_0),\ \lambda^2/(16\Lambda\kappa_0),\ \lambda/(8\kappa_0^2)\}$. On $T_i\cap L_i^c$, $\Psi_t:=\mu_t\circ E_{p_i}$ satisfies
$\|\Psi_t\|_{C^3(\bar B(0,3))}\le\delta(3C_\Phi+\frac14)\le\delta\kappa_0$ for all $t\in[0,1]$ ($|z_t|\le3$ on $S_i$). Put $G_t:=g_t\circ E_{p_i}=F+\Psi_t$.
- (a) On $B(v^*,r)\subset B(0,2)$: $\nabla^2G_t\ge\lambda-\Lambda r-\delta\kappa_0\ge\frac\lambda2$. Also $|\nabla G_t(v^*)|=|\nabla\Psi_t(v^*)|\le\delta\kappa_0<\lambda r/2$, so on
  $|v-v^*|=r$, $\nabla G_t(v)\cdot(v-v^*)\ge r(\frac\lambda2r-|\nabla G_t(v^*)|)>0$: the minimum of $G_t$ on $\bar B(v^*,r)$ is attained at an interior point
  $v_t$, which is the unique critical point of $G_t$ in $B(v^*,r)$ (strict convexity), and $G_t(v^*)-|\nabla G_t(v^*)|^2/\lambda\le c(t):=G_t(v_t)\le G_t(v^*)$.
- (b) By the implicit function theorem $v_t$ is smooth and $c'(t)=\partial_tG_t(v_t)=\delta(\zeta'_i-\zeta_i)\Phi(v_t)$, with $\Phi(v_t)>0$: $c$ is strictly monotone,
  in the direction $\sigma$.
- (c) $G_t(v^*)=\delta\Phi(v^*)(z_t-\tau^*)+\delta\sum_{j\ne i}\zeta_j\Phi_j(v^*)$ with $|\delta\sum_{j\ne i}\zeta_j\Phi_j(v^*)|\le\delta/4$ on $L_i^c$
  ($\Phi_j:=\varphi_{p_j}\circ E_{p_i}$). If $\sigma=+1$ ($\zeta_i\le\tau^*-1$, $\zeta_i'\ge\tau^*+1$): $c(0)\le-\delta\Phi(v^*)+\delta/4\le-\delta/4<0$ and
  $c(1)\ge\delta/2-\delta/4-\delta^2\kappa_0^2/\lambda>0$. Symmetrically $c(0)>0>c(1)$ if $\sigma=-1$. So there is exactly one $t^*\in(0,1)$ with $c(t^*)=0$.
- (d) Critical points of $g_t$ in $E_{p_i}(B(v^*,r))$ are the images of those of $G_t$; with F3: for every $t$,
  $C_0(g_t)\cap\big(E_{p_i}(B(v^*,r))\cup-E_{p_i}(B(v^*,r))\big)=\{\pm E_{p_i}(v_{t^*})\}$ if $t=t^*$ and $=\emptyset$ otherwise.

**Consequences.** On $T_i\cap L_i^c$: (i) $M_{tot}=2+M_{out}$. (ii) If $M_{out}=0$ then $D_i=2\sigma$.

*Proof of (ii).* If $M_{out}=0$, then $C_0(g_t)=\emptyset$ for $t\ne t^*$ and $C_0(g_{t^*})=\{\pm p_0\}$, $p_0:=E_{p_i}(v_{t^*})$, and $H_{g_{t^*}}(p_0)>0$ (at a critical
point the chart Hessian represents the Riemannian Hessian in the basis $dE_{p_i}(v_{t^*})e_a$). So $\xi(t^*)\in\Delta_{reg}$ with Morse index $0$ — the
hypotheses of (3.5′α) hold ($n\ge3$). Near $\xi_0=\xi(t^*)$, Lemma 3.1(b) gives $p(\xi(t))=E_{p_i}(v_t)$ (local uniqueness of the critical point) and
$c(\xi(t))=c(t)$. If $\sigma=+1$, $\xi(t)\in\mathcal U_-$ for $t\in(t^*-\varepsilon,t^*)$ and $\in\mathcal U_+$ for $t\in(t^*,t^*+\varepsilon)$; by Lemma 3.5′(b) and
(3.5′α) $N(\xi(t))$ equals $N_-=N_++2$ resp. $N_+$ there, and it is constant on $[0,t^*)$ and on $(t^*,1]$ (Lemma 3.5′(a)). So
$D_i=N(\xi(0))-N(\xi(1))=2$. The case $\sigma=-1$ gives $D_i=-2$. $\square$

### Step 7 (error estimates)
**(E1)** $\mathbb E[M_{out}\mathbf 1_{T_i}]\le C_1\delta^2$ with $C_1$ depending only on $m$ (through $r$).

*Proof.* Condition on $\zeta_{all}:=(\zeta,\zeta'_i)$. On $\mathcal D:=\{(v,t,x)\in\bar B(0,1)\times[0,1]\times\mathbf M:\ d^\pm(E_{p_i}v,x)\ge r/2\}$ consider
$\Xi(v,t,x):=(\nabla F(v),U_{g_t}(x))\in\mathbb R^{2m+1}$. Now $(F(v),\Xi)=L_v\,(U_{f_1}(E_{p_i}v),U_{f_1}(x))+(0,0,U_{\mu_t}(x))$ with
$L_v=\operatorname{diag}(1,dE_{p_i}(v)^T,I_{m+1})$, so by (P), Lemma A(b) and Lemma C, $\det\operatorname{Cov}(F(v),\Xi)\ge(1-\frac3n)^{2m}2^{-2m-2}c(r/2)=:c_1(r)$ on
$\mathcal D$ ($n\ge n(r/2)$); in particular $\Xi$ is non-degenerate there. If $v^*\in\mathcal Y:=\{v\in B(0,1):\nabla F(v)=0,\ |F(v)|\le\delta\Phi(v)\}$ and
$U_{g_t}(x)=0$ with $x\notin\pm E_{p_i}(B(v^*,r))$, then $d^\pm(E_{p_i}v^*,x)\ge r/2$ (Lemma A(b)), so $(v^*,t,x)$ is a zero of $\Xi$ in $\mathcal D$ with mark
$\mathbf 1\{|F(v^*)|\le\delta\Phi(v^*)\}=1$. As $v^*\in\mathcal Y$ on $T_i$: $M_{out}\mathbf 1_{T_i}\le\sum_{\Xi(z)=0,\,z\in\mathcal D}\mathbf 1\{|F(v_z)|\le\delta\Phi(v_z)\}$.
At a zero, the Jacobian of $\Xi$ is block-triangular with $|\det|=|\det\nabla^2F(v)|\cdot|\delta(\zeta_i'-\zeta_i)\varphi_{p_i}(x)|\cdot|\det H_{g_t}(x)|$
(since $\nabla g_t(x)=0$, $\partial_{(t,x)}U_{g_t}(x)=\begin{pmatrix}\partial_tg_t&0\\\partial_t\nabla g_t&H_{g_t}\end{pmatrix}$). By the Rice formula with marks,
$$\mathbb E[M_{out}\mathbf 1_{T_i}\mid\zeta_{all}]\le\delta|\zeta'_i-\zeta_i|\int_{\mathcal D}|\varphi_{p_i}(x)|\int_{|u|\le\delta\Phi(v)}\mathbb E\big[|\det\nabla^2F(v)||\det H_{g_t}(x)|\ \big|\ J=j_u\big]\,p_{J}(j_u)\,du\,dv\,dt\,dV(x),$$
where $J:=(F(v),\nabla F(v),U_{f_1}(x))$ and $j_u:=(u,0,-U_{\mu_t}(x))$. Here $p_J\le(2\pi)^{-m-1}c_1(r)^{-1/2}$. Given $J=j_u$, $(\nabla^2F(v),H_{f_1}(x))$ is Gaussian
with covariance $\le$ the unconditional one (bounded entries: Lemma A, F2) and mean $A\,j_u$, $\|A\|\le C\|\operatorname{Cov}(J)^{-1}\|\le C(r)$; with
$H_{g_t}=H_{f_1}+H_{\mu_t}$, Cauchy–Schwarz and $\mathbb E\det(W+M)^2\le C_m(1+\|M\|)^{2m}$ give
$\mathbb E[\cdots\mid J=j_u]\le C(r)(2+\|\mu_t\|_{(x)})^{2m}$ for $|u|\le1$. The $u$-integral contributes a factor $\le2\delta$. Since
$\|\mu_t\|_{(x)}\le\delta(\sum_j|\zeta_j|\|\varphi_{p_j}\|_{(x)}+|\zeta'_i|\|\varphi_{p_i}\|_{(x)})$ with coefficients summing to $\le C_m$ (3.1),
$\mathbb E[|\zeta_i'-\zeta_i|(2+\|\mu_t\|_{(x)})^{2m}]\le C_m$ uniformly in $(t,x)$. With $\int_{\mathbf M}|\varphi_{p_i}|dV\le C_m$:
$\mathbb E[M_{out}\mathbf 1_{T_i}]\le C(r)\,2\delta\cdot\delta\cdot|B(0,1)|\,C_m^2=:C_1\delta^2$. $\square$

**(E2)** $\mathbb E[M_{tot}\mathbf 1_{L_i}]\le C_2\,\delta\,P(L_i)^{1/2}$ with $C_2$ depending only on $m$.

*Proof.* Conditionally on $\zeta_{all}$, the Rice formula for $(t,x)\mapsto U_{g_t}(x)$ on $[0,1]\times\mathbf M$ (density of $U_{f_1}(x)$ at any point
$\le(2\pi)^{-(m+1)/2}2^{(m+1)/2}$ by (P); conditional mean of $H_{f_1}(x)$ given $U_{f_1}(x)=-U_{\mu_t}(x)$ bounded by $C\|\mu_t\|_{(x)}$) gives
$\mathbb E[M_{tot}\mid\zeta_{all}]\le\delta\,W_i$, $W_i:=C_m|\zeta'_i-\zeta_i|\int_{\mathbf M}|\varphi_{p_i}(x)|(1+\sup_t\|\mu_t\|_{(x)})^mdV(x)$, and
$\mathbb EW_i^2\le C$ (Cauchy–Schwarz in $dV$ with $\int|\varphi_{p_i}|\le C_m$, Gaussian moments, (3.1)). As $L_i$ is $\zeta_{all}$-measurable,
$\mathbb E[M_{tot}\mathbf 1_{L_i}]\le\delta\,\mathbb E[\mathbf 1_{L_i}W_i]\le\delta P(L_i)^{1/2}(\mathbb EW_i^2)^{1/2}$. $\square$

### Step 8 (conclusion; order of constants)
On $T_i$ (by Claim 4.1, $|D_i|\le M_{tot}$ a.s., and Step 6):
- on $L_i^c\cap\{M_{out}=0\}$: $D_i-2\sigma=0$;
- on $L_i^c\cap\{M_{out}\ge1\}$: $|D_i-2\sigma|\le2+M_{tot}=4+M_{out}\le5M_{out}$;
- on $L_i$: $|D_i-2\sigma|\le2+M_{tot}$.

As $P(L_i\mid\mathcal H_i)=P(L_i)$: $|\mathbb E[D_i\mid\mathcal H_i]-2\sigma|\le2P(L_i)+Q_i$ on $T_i$, with $Q_i:=5\,\mathbb E[M_{out}\mid\mathcal H_i]+\mathbb E[M_{tot}\mathbf 1_{L_i}\mid\mathcal H_i]$.
Let $T_i':=T_i\cap\{Q_i\le\frac12\}$. If $P(L_i)\le\frac18$, then $|\mathbb E[D_i\mid\mathcal H_i]|\ge2-\frac14-\frac12\ge1$ on $T_i'$, and by Markov, (E1), (E2):
$$P(T_i\setminus T_i')\le2\,\mathbb E[Q_i\mathbf 1_{T_i}]\le10\,C_1\delta^2+2\,C_2\,\delta\,P(L_i)^{1/2}.$$
**Choice of constants (all depending only on $m$), in this order:** $\lambda,\Lambda,c_T,\delta_D,n_D$ (Lemma D); $r=\lambda/(4\Lambda)$; $\kappa_0$, $\delta_6$
(Step 6); $C_1=C_1(r)$ (E1); $c_S$ (Step 5); $\delta:=\min\{\frac12,\delta_D,\delta_6,c_Sc_T/(40C_1)\}$; $C_2$ (E2); then $R\ge R_0$ so large that
$4C_me^{-R^2/32}\le\min\{\frac18,(c_Sc_T/(8C_2))^2\}$ (so $P(L_i)$ is small by (5.1)); finally $n_0$ larger than all thresholds ($n_k$ of Lemma A for
$k\le2(m+4)$, $n(r/2)$ of Lemma C, $n_D$, $n\ge2a_m$ for Lemma B, $n_0(R)$ of Step 1). None of $C_1,c_T,C_2$ depends on $R$ or on $\delta\le\delta_D$, and the
bound on $P(L_i)$ does not depend on $\delta$, so there is no circularity. Then $P(T_i\setminus T'_i)\le\frac14c_Sc_T\delta+\frac14c_Sc_T\delta\le\frac12P(T_i)$, so
$P(T'_i)\ge\frac12c_Sc_T\delta$, and by (4.1)
$$\operatorname{Var}N(f_n)\ \ge\ \tfrac12\sum_{i=1}^kP(T'_i)\ \ge\ \tfrac14c_Sc_T\,\delta\,k\ \ge\ \tfrac14c_Sc_T\,\delta\,c'_mR^{-m}\,n^{m/2}=:c_m\,n^{m/2}\qquad(n\ge n_0).\qquad\blacksquare$$

### Checks requested by the brief
- *Antipodal symmetry* ($K(x,-y)=(-1)^nK(x,y)$; no decay between $x$ and $-x$). Sites are separated in $d^\pm$; every two-point bound (Lemma C) is
  used only for $d^\pm\ge r/2$, i.e. away from both $x$ and $-x$; the antipodal copy of the local picture is handled by F3 (the oval at $p_0$ comes
  with one at $-p_0$; the jump is exactly $\pm2$ by (3.5′α)); Kac–Rice integrals run over all of $\mathbf M$, where $|\varphi_{p_i}|$ is concentrated at
  $\pm p_i$ and integrable uniformly in $n$.
- *Uniformity in $n$.* Every local constant comes from Lemma A (kernel in charts, $C^k$-close to Bargmann–Fock with error $O(1/n)$), Lemma B and
  packing (decay of the bumps), F1–F2 (exact one-point covariances), and Lemma C (two-point determinant bounded below uniformly for
  $d^\pm\ge r/2$). The number of sites is $\ge c'_mR^{-m}n^{m/2}$ with $R$ independent of $n$.
- *Level symmetry.* No level-derivative (first-chaos) mechanism is used. The bump at $p_i$ enters linearly, but the sign of its effect
  ($+2\sigma$ for a minimum near level $0$, $-2\sigma$ for a maximum) depends on the background $X_1$, and (4.1) squares *after* conditioning on
  $X_1$. Averaging over $X_1$ first would cancel these signs, consistent with $\Pi_1N=0$.
- *Quantifiers.* See "Choice of constants": $m\to(\lambda,\Lambda,c_T)\to r\to\delta\to R\to n_0$; all constants depend on $m$ only; they are not
  effective (Lemma D uses compactness, Lemma C a continuity argument), which the brief allows.

## 5. L2 (nodal domains)

**Claim.** Almost surely the number of components of $\mathbb S^m\setminus Z(f_n)$ is $N(f_n)+1$; hence
$c_mn^{m/2}\le\operatorname{Var}(\#\text{nodal domains})=\operatorname{Var}N(f_n)\le C_mn^{m/2}$ for $n\ge n_0(m)$.

*Proof (my own).* A.s. $X\notin\Delta$ (Lemma 3.1(a)), so $Z=Z(f_X)$ is a smooth closed hypersurface of $\mathbf M\cong\mathbb S^m$ with components
$Z_1,\dots,Z_N$, each a closed connected $(m-1)$-manifold, so $H^{m-1}(Z_j;\mathbb Z/2)\cong\mathbb Z/2$ (no orientability needed with $\mathbb Z/2$
coefficients). Alexander duality with $\mathbb Z/2$ coefficients ($Z$ compact, locally contractible): $\tilde H_0(\mathbb S^m\setminus Z;\mathbb Z/2)\cong\tilde H^{m-1}(Z;\mathbb Z/2)$,
and $\tilde H^{m-1}=H^{m-1}$ because $m-1\ge1$. So $\tilde H_0(\mathbb S^m\setminus Z;\mathbb Z/2)\cong(\mathbb Z/2)^N$, i.e. $\mathbb S^m\setminus Z$ has $N+1$ components.
The variance identity is immediate; the upper bound is [KV] Theorem 1 (verified), the lower bound is §4. $\square$
(This agrees with [KV] §8.1, which uses integer coefficients and two-sidedness.)

## 6. L3: literature check

**Searches done** (Dec 21, 2026, about 03:58–04:07 PST; third-party files only in `/tmp/blindA_lit/`):
- NS20, arXiv:2006.07730, full TeX source downloaded to `/tmp`; read §1–§3 (set-up, definition of "regular", strategy), §4.2
  (non-degeneracy and decay lemmas), §12.5–12.6, and all of §13 ("The case of spherical harmonics"); located every use of the
  decay hypothesis by text search.
- BMM24, arXiv:2205.09085: §1.1–1.3 (Theorems 1.2, 1.3, Remark 1.4) and §3.3 (strategy of the positivity proof).
- McAuley, arXiv:2601.04002 (abstract, §1); Hirsch–Lachièze-Rey, arXiv:2411.11429 (abstract).
- OpenAlex: all 14 works citing NS20 (titles; none concerns Kostlan, algebraic hypersurfaces, or variance on a compact
  manifold, apart from BMM24/BMM25/McAuley, which are Euclidean).
- Four web searches (variance / number of components / Betti numbers / Kostlan / random real algebraic hypersurface / lower
  bound / sphere, with 2025–2026); hits read at abstract or introduction level: Gayet–Welschinger arXiv:1303.3035 and
  arXiv:1307.5287 (lower bounds for expected Betti numbers) and their upper-bound paper (J. Eur. Math. Soc. 2016);
  Fyodorov–Lerario–Lundberg arXiv:1404.5349; Lerario–Lundberg arXiv:1212.3823; Ancona–Letendre arXiv:1911.12182 (roots,
  $m=1$); arXiv:2402.08773 (concentration of real roots, one variable); Beliaev–Muirhead–Wigman arXiv:1709.08961 (RSW for
  Kostlan); arXiv:2604.18350 (nests and large components of Kostlan curves); arXiv:2303.11924 (zero sets of polynomial systems);
  arXiv:2512.17076 (uniform random waves); arXiv:2505.22350 (chaos decomposition of nodal volumes).

**Findings.**
1. *NS20, $m=2$.* The theorem: for an isometry-invariant ensemble on $\mathbb S^2(L)$ with $C^{3+\nu}$ covariance uniformly in
   $L$ and $|k_L(d)|\lesssim(1+d)^{-\gamma}$ for **all** $0\le d\le\pi L$, $\operatorname{Var}N\ge L^\sigma$ for some small $\sigma>0$.
   Kostlan's ensemble ($L=\sqrt n$) violates the decay hypothesis at antipodal points, so the theorem does not apply as stated
   (as the N094 sheet says). But NS20 §13 treats exactly this obstruction for spherical harmonics ($f(-x)=\pm f(x)$): work with
   antipodal pairs ("on $\mathbb{RP}^2$"), keep the coupling $\xi(-p)=\pm\xi(p)$ in the independence lemma, make the loop graph
   symmetric, discard at most 8 faces using the lemma that two closed connected symmetric subsets of $\mathbb S^2$ meet, and use
   Bernoulli variables with values in $\{0,2\}$. The only input special to spherical harmonics there is Faber–Krahn, used only to
   discard "blinking circles". For Kostlan these must be kept and treated as in NS20 §12.6 in antipodal pairs, which again gives
   independent $\{0,2\}$-valued Bernoulli variables, to which their anticoncentration lemma applies. Every use of decay that I
   located (§4.2 non-degeneracy through the local limit on discs of radius $L/2$; §8 two-point function; §10 asymptotic
   independence; one-dimensional restrictions with $|s|\le L/2$) is decorrelation at large *projective* distance, which Kostlan
   has: $|K|\le e^{-d^{\pm2}/2}$ by (1.1). Kostlan is $O(3)$-invariant with kernel smooth uniformly in $n$.
   **So for $m=2$, NS20 (Theorem + §13) gives, by a routine adaptation, $\operatorname{Var}N(f_n)\ge n^{\sigma}$ for some small,
   unquantified $\sigma>0$.** It is not stated for Kostlan anywhere I found, and I did not check NS20 line by line in this setting.
   NS20 cannot give order $n$: its fluctuations come from $|\mathrm{Cr}(\alpha)|\ge L^{c\varepsilon}$ near-critical points.
2. *NS20, $m\ge3$.* Not applicable: the argument is two-dimensional (2D Morse caricature, loop ensembles on planar graphs of
   degree four for saddles, a topological lemma on $\mathbb S^2$). Extending it would be new work.
3. *BMM24's positivity argument.* It concerns one stationary Euclidean field $f=q*W$ on growing cubes ($\beta>9d$, $\int q>0$).
   $\sigma>0$ comes from the martingale variance representation (their (3.34)), which is a by-product of their CLT proof, combined
   with a drift (level shift) of the white noise on a large box. Nothing in it is stated for a sequence of fields on a compact
   manifold. Transferring it to Kostlan on $\mathbb S^m$ needs that martingale representation on the sphere uniformly in $n$, with
   the antipodal correlation, so it does not "easily imply" L1. Also, local (box) variances cannot simply be summed into a global
   lower bound because cross-covariances may cancel; my proof avoids this through the conditional Hoeffding projections of §4.
   The same holds for BMM25 ($\operatorname{Var}/R^d\to\sigma^2\ge0$, Euclidean), McAuley 2601.04002 (Euclidean growing domains;
   manifolds are mentioned only as a possible route), and Hirsch–Lachièze-Rey 2411.11429 (Euclidean windows, Betti numbers of
   excursions).
4. *Random real algebraic geometry.* Gayet–Welschinger give expected Betti numbers $\asymp n^{m/2}$ (upper and lower bounds) and
   exponential rarefaction; Fyodorov–Lerario–Lundberg and Lerario–Lundberg give orders of $\mathbb E b_0$; Letendre and
   Letendre–Puchol treat volumes and Euler characteristics, including the variance of the volume; Ancona–Letendre and Dalmao treat
   real roots for $m=1$; Diatta–Lerario give low-degree approximation, i.e. upper or concentration bounds; Beliaev–Muirhead–Wigman
   give RSW estimates. None gives a lower bound for the variance of the component count. (Letendre, Letendre–Puchol and Diatta–Lerario
   are described from my own knowledge and the N094 sheet, not from pages fetched today.)
5. *Relation to my proof.* The mechanism of §4 (small ovals created or destroyed at near-zero non-degenerate local minima) is the
   "blinking circle" mechanism of NS20. The differences are: NS20 perturbs by an independent copy and needs a large, well-separated
   set of near-critical points with high probability, which yields $L^\sigma$ in dimension $2$. Here the exact decomposition with
   bumps at fixed sites and conditioning on the background (§4, Steps 2–3) yields a contribution $\asymp\delta$ from each of
   $\asymp n^{m/2}$ sites, in every dimension.

**Verdict on L3: split.**
- For $m\ge3$ (any power order), and for the order $n^{m/2}$ in every $m\ge2$: **NEW AS FAR AS WE CAN TELL**.
- For $m=2$ and a small power $n^{\sigma}$: **KNOWN up to a routine adaptation**, namely NS20 (J. Math. Phys. 61 (2020), 123302),
  main theorem together with its §13. It is not stated for Kostlan. L3 as worded ("$m\ge2$") is therefore not accurate for $m=2$;
  the accurate statement is "no power-order lower bound for $m\ge3$, and no lower bound of the volume order $n^{m/2}$ for any $m\ge2$".

## 7. Numerics (evidence only)

`code_blind_A/two_point_det.py`, output in `code_blind_A/two_point_det_output.txt`; run at 04:07 PST with `nice -n 10` on 2 cores,
about 5 s.
- *Check of the cited formula.* The closed form of [KV] Lemma 6.1 for $s_n(\rho)$ agrees with a direct computation of the
  $2(m+1)\times2(m+1)$ covariance determinant of $(f,\nabla f)$ at two points, from ambient derivatives of $(x\cdot y)^n/n^n$. The
  relative error is $\le6.5\cdot10^{-11}$ for $m=2,3$, $n=5,8,13,20$ and six distances, including $\rho=\pi\sqrt n-0.7$ (near-antipodal).
- *Lemma C.* $\min_{\rho\in[r,\pi\sqrt n-r]}s_n(\rho)$ for $m=2,3,4$, $n=10,\dots,10^5$, $r\in\{0.05,0.1,0.25,0.5,1\}$ is positive,
  increases with $n$, and converges to the Bargmann–Fock value; the minimum is at $\rho=r$. For example, at $r=\frac12$:
  $m=2$: $3.47\cdot10^{-5}$ ($n=10$), $5.37\cdot10^{-5}$ ($n=100$), $5.62\cdot10^{-5}$ ($n=10^5$), Bargmann–Fock value $5.62\cdot10^{-5}$;
  $m=3$: $7.0\cdot10^{-6}$, $1.18\cdot10^{-5}$, $1.243\cdot10^{-5}$, Bargmann–Fock value $1.243\cdot10^{-5}$. This is consistent with a bound
  uniform in $n$ for each fixed $r$. (The $r=0.05$ column is at the limit of double precision, because $1-k^2-k'^2$ cancels
  catastrophically there.) Near the diagonal, $s\approx0.08\,\rho^{8+2(m-1)}$, which plays no role here.

`code_blind_A/mc_var_s2.py`, output in `code_blind_A/mc_var_s2_output.txt`; run at 04:14–04:16 PST with `nice -n 10` on 2 cores.
This is a Monte Carlo estimate of $\operatorname{Var}N(f_n)$ on $\mathbb S^2$, with $N=\#\text{domains}-1$ (L2). Domains are counted on a
latitude–longitude grid of spacing about $0.1$ in rescaled units, with 4-neighbour adjacency, periodic in longitude, and the poles
joined. Tests passed:
- the fast evaluation agrees with the direct monomial sum to $3\cdot10^{-16}$;
- the pointwise variance is $1$ to 13 digits;
- the counter gives the right number of domains for $4z^3-3z$, $xz$ and $x^2+0.3-z^2$.

| $n$ | samples | $\operatorname{Var}N/n$ | s.e. | $\mathbb EN/n$ |
|---|---|---|---|---|
| 8 | 2000 | 0.307 | 0.011 | 0.427 |
| 16 | 2000 | 0.360 | 0.014 | 0.341 |
| 32 | 2000 | 0.375 | 0.012 | 0.283 |
| 64 | 2000 | 0.374 | 0.012 | 0.252 |
| 128 | 2000 | 0.366 | 0.012 | 0.235 |
| 256 | 1500 | 0.403 | 0.014 | 0.228 |

Grid check at $n=64$: a twice finer grid gives $\operatorname{Var}N/n=0.373\pm0.012$. On the same 500 polynomials, the two grids
give different $N$ in 6% of samples, almost always by $\pm2$, which fits antipodal pairs of near-degenerate saddles or tiny ovals,
since the grid is antipodally symmetric; the effect on the variance is about 1%. So $\operatorname{Var}N/n$ is flat, at about
$0.37$–$0.40$, over $8\le n\le256$. This is consistent with L1 together with the verified upper bound for $m=2$, and it is evidence
only.

## 8. Weakest points (most serious first)

1. **Kac–Rice with marks.** (E1) uses a Rice upper bound for a square Gaussian system on a $(2m+1)$-dimensional manifold with corners,
   with a closed-set mark; (D2) uses a mark that is a functional of the whole path (the $C^3$ norm), approximated monotonically. Both
   are standard, but I cite [AW09] with theorem numbers from memory and did not recheck the exact hypotheses in the book.
2. **Non-effective constants.** Lemma D (compactness over 2-jet covariances near Bargmann–Fock, and positivity of a GOE-type
   probability) and Lemma C (continuity and full support of the Bargmann–Fock spectral measure) give no numerical values. The brief
   allows this.
3. **Use of [KV] Lemma 3.5′.** The index-0 consequence (3.5′α) ($N_-=N_++2$) is read off from the proof of Lemma 3.5′ (Steps 1 and 4,
   case α), not from a separately stated item. The same holds for $H^{D-1}(\Delta_{sing})=0$ (Lemma 3.4′), which I use without
   re-proving it.
4. **Claim 4.1.** The genericity argument (projection of $\Delta_{sing}$ along the path direction; semialgebraic finiteness) is
   standard but compressed.
5. **Small technical points.**
   - The measurable choice of $v^*$ (lexicographically first point of a finite set defined by a smooth Gaussian field) is routine.
   - At the critical point $v_{t^*}\neq0$ I identify the chart Hessian with the Riemannian Hessian. This holds at critical points,
     but it is stated briefly.
   - The conditional sup bound in (D2) needs kernel derivatives of order $\le2(3+s)\le2m+8$. These come from Lemma A (any order)
     and from the extension of Lemma B to $|\alpha|\le m+4$, which is asserted with "the same proof".
6. **Lemma B bookkeeping.** The powers of $n$ in Faà di Bruno were checked once.
7. **L3 for $m=2$.** That conclusion rests on my reading of NS20 §13, which is itself only an outline in the paper. "Routine
   adaptation" is a judgement, not a verified proof.

## 9. Verdicts (level-1 reconstruction; level 1 sufficed, no level-2 statements needed)

- **L1: VALID** (own proof, §4; it uses verified [KV] F1–F5, Lemmas 3.1, 3.4′, 3.5′, 6.1, with hypotheses checked in §2).
  *Mechanism.* Take $k\asymp n^{m/2}$ sites, $R$-separated in projective distance, and split the Kostlan vector exactly as
  $X=X_1+\delta\sum_j\zeta_jY(p_j)$. Then $\operatorname{Var}N\ge\frac12\sum_i\mathbb E\big[(\mathbb E[N(X)-N(X^{(i)})\mid X_1,\zeta_i,\zeta'_i])^2\big]$, by first-order
  Hoeffding projections conditional on the background. With probability $\asymp\delta$ the background has a non-degenerate local
  minimum near $p_i$ with value in a window of width $\asymp\delta$. Moving $\zeta_i$ across the threshold then crosses $\Delta_{reg}$
  exactly once inside the local ball, at an index-0 point, so $N$ jumps by exactly $\pm2$, with the sign of the move (an oval and its
  antipodal copy). All other crossings cost $O(\delta^2)$, by a two-point Kac–Rice bound that uses a two-point determinant bound
  uniform in $n$ (Lemma C), or a factor $e^{-cR^2}$.
- **L2: VALID** (Alexander duality with $\mathbb Z/2$ coefficients: $\#$domains $=N+1$ a.s.), so $\operatorname{Var}(\#\text{domains})=\operatorname{Var}N\asymp n^{m/2}$.
- **L3: split.** For $m\ge3$, and for the volume order $n^{m/2}$ in every $m\ge2$: NEW AS FAR AS WE CAN TELL. For $m=2$, a small
  power $n^{\sigma}$ is KNOWN up to a routine adaptation: NS20, main theorem together with §13, the antipodal ("projective") case
  written for spherical harmonics. Faber–Krahn is not available for Kostlan, so the blinking-circle case must be run in antipodal
  pairs.

## 10. Progress log (Pacific time)
- 03:45 start; read ROLES, the brief, the N094/N096 sheets, `targets/kostlan-variance/AUDIT.md`, and [KV] §§2–10.
- about 03:53 §§1–3 saved; then §4 (L1) written and saved in parts.
- 04:02 §5 (L2) saved; literature search started (§6).
- 04:07 numerics run (§7); §6 saved.
- 04:11 §§7–10 saved.
- 04:14–04:16 Monte Carlo on $\mathbb S^2$ run and added to §7.
- 04:17 final pass (reading record, consistency); file complete.
