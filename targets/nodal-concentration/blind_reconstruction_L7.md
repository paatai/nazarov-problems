# Blind reconstruction (level 1) — Lemma 7 "local Bezout bound"

Role: blind reconstructor, **level 1** (only hypotheses + claimed conclusion + the strategy sketch in the task message).
Read: `targets/ROLES.md`, `NOTE.md` §§1–3, source NS 2009 (`data/src/P040/main.tex`, §§2–4).
Not read: `constructor_A.md`, `audit_hostile.md`, `blind_reconstruction.md`, `AUDIT.md`, any code in the target folder.
Scratch/numerics: `/tmp/l7/` (not in the repository).

## 0. Claim under examination (as given to me)
$\mathcal H_n$ = spherical harmonics of degree $n$, $u=P|_{\mathbb S^2}$ with $P$ a homogeneous harmonic polynomial of degree $n$ on
$\mathbb R^3$, $0$ a regular value of $u$, $n\ge n_0$. $d$ = geodesic distance, $D(z,\rho)$ / $\bar D(z,\rho)$ = open / closed geodesic disk.
$K_0(u;z)=\#\{\Gamma \text{ component of } Z(u): d(\Gamma,z)<2/n\}$, $s_A(u;z)=\max\{|u(x)|: 2/n\le d(x,z)\le 3/n\}$.

**Claim (Lemma 7).** There are absolute $n_0,C_{10},C_{11}$ such that for $n\ge n_0$, $u$ as above, $z\in\mathbb S^2$ and $r\in[2/n,3/n]$ with
$m_r:=\max_{\partial D(z,r)}|u|>0$:
$$K_0(u;z)\le C_{10}+C_{11}\log\frac{\sup_{\bar D(z,36/n)}|u|}{m_r};\qquad\text{in particular}\qquad K_0(u;z)\le C_{10}+C_{11}\log\frac{\sup_{\bar D(z,36/n)}|u|}{s_A(u;z)}.$$

## 1. Verdict: **VALID** (claim true; independent proof with explicit constants below)

- The radius $36/n$ suffices with a large margin. The proof needs only $\bar D(z,R_*/n)$ with $R_*=3\cosh\tau+n_0\arcsin(\kappa/n_0)$, where $\tau$ is the
  strip half-width and $\kappa/n$ the ball radius (see §2). With the suggested $s=1/100$ ($\tau=2s=0.02$) one can take $R_*=4.003$. With
  $\tau=0.02$ and the suggested balls of radius $16/n$, $R_*=19.07$. More generally, **any fixed $R>3$** works, with constants depending on $R$.
- Two sets of constants (both with $\#\{\text{components inside }D(z,r)\}\le 20$, from the explicit $c_{FK}=4\pi/9$; in general $9\pi/c_{FK}$):

| parameters | $\tau$ | ball $\rho$ | $n_0$ | radius $R_*$ (units $1/n$) | $\log C_M$ | $C_{11}=C_J$ | $C_{10}=20+C_J\log C_M$ |
|---|---|---|---|---|---|---|---|
| (A) "$s=1/100$" | $0.02$ | $1/n$ | $10$ | $4.003$ | $1.281$ | $5.94\cdot10^{215}\approx e^{496.84}$ | $7.61\cdot10^{215}$ |
| (B) "wide strip" | $1.5$ | $28.5/n$ | $100$ | $35.958<36$ | $31.157$ | $1.053\cdot10^{4}$ | $3.28\cdot10^{5}$ |

- Quantitative caveat: with $s=1/100$ the two-constants step costs $C_J\approx e^{\pi^2/\tau}=e^{\pi^2/(2s)}\approx e^{493}$. This is absolute, but
  astronomically large. Since $36/n$ allows a strip of half-width $\tau=1.5$, choice (B) gives $C_{11}\approx 10^4$ with the same radius $36/n$.
  For the abstract zero-count lemma, $C_J(\tau)$ must blow up as $\tau\to0$. Rigorously, $g=\cos\varphi$ forces
  $C_J(\tau)\ge 2/\log\cosh\tau\approx 4/\tau^2$. Heuristically (zeros clustered at distance $\pi$, Green's function of the strip), the true
  growth is $\gtrsim e^{\pi^2/(2\tau)}$; this is not proved.

## 2. Reconstructed theorem (explicit form)
Let $c_{FK}>0$ be such that every nodal domain of every $u\in\mathcal H_n$ has (standard, $|\mathbb S^2|=4\pi$) area $\ge c_{FK}n^{-2}$.
Fix $\tau>0$, $\kappa>0$, $\ell\in(0,\tau/2)$ and an integer $n_0\ge2$ with $n_0>\kappa$, such that
$$q:=\frac{9e\sinh\tau}{2\kappa}<1 .$$
Put
$$R_*:=3\cosh\tau+n_0\arcsin\frac{\kappa}{n_0},\qquad C_M:=\frac{\exp\!\big(\kappa+\tfrac{9\sinh^2\tau}{2n_0}\big)}{1-q},\qquad
C_J:=\frac{\sum_{j=-p}^{p}(1+K_j)}{\log\frac{\tau}{2\ell}},\quad K_j:=\frac{\tau}{\ell}\,e^{\pi(2|j|+1)\ell/\tau},\quad p:=\Big\lceil\frac{\pi/\ell-1}{2}\Big\rceil .$$
**Theorem.** For $n\ge n_0$, nonsingular $u\in\mathcal H_n$, $z\in\mathbb S^2$, $r\in[2/n,3/n]$ with $m_r>0$:
$$K_0(u;z)\;\le\;\frac{9\pi}{c_{FK}}+C_J\log C_M+C_J\log\frac{\sup_{\bar D(z,R_*/n)}|u|}{m_r}.$$
If $R_*\le36$, the right-hand side is $\le C_{10}+C_{11}\log\big(\sup_{\bar D(z,36/n)}|u|/m_r\big)$ with $C_{10}=9\pi/c_{FK}+C_J\log C_M$, $C_{11}=C_J$.
The $s_A$ version follows (§3.5). The numbers in the table in §1 are this theorem evaluated at:
(A) $\tau=0.02,\kappa=1,n_0=10,\ell=\tau/(2e)$ ($p=427$); (B) $\tau=1.5,\kappa=28.5,n_0=100,\ell=\pi/9$ ($p=4$).
Computed with 30-digit `mpmath` (script `/tmp/l7/constants.py`).

## 3. Proof

### 3.0 Notation, parametrisation
Fix an orthonormal frame $(z,e_1,e_2)$ of $\mathbb R^3$ and extend $P$ to $\mathbb C^3$ as a polynomial. For $\varphi\in\mathbb C$ let
$$\gamma(\varphi)=\cos r\,z+\sin r\,(\cos\varphi\,e_1+\sin\varphi\,e_2),\qquad g(\varphi):=P(\gamma(\varphi)).$$
For real $\varphi$, $|\gamma(\varphi)|=1$ and $\gamma(\varphi)\cdot z=\cos r$, so $\gamma$ maps every half-open interval of length $2\pi$ bijectively onto
$\partial D(z,r)$, and $g=u\circ\gamma$ there. $g$ is a polynomial of degree $\le n$ in $(\cos\varphi,\sin\varphi)$, i.e. a trigonometric polynomial.
Hence $g$ is entire, $2\pi$-periodic and real on $\mathbb R$, and $m:=\max_{\mathbb R}|g|=m_r>0$, attained at some $\varphi_0\in\mathbb R$. Since $g\not\equiv0$,
it has finitely many zeros per period. Note $r\le3/n\le3/2<\pi/2$.

### 3.1 Step 1: splitting the components; area count
Since $0$ is a regular value, $Z(u)$ is a finite disjoint union of smooth Jordan curves, which are its components. Let $\Gamma$ be one with
$d(\Gamma,z)<2/n$. By compactness some $x\in\Gamma$ has $d(x,z)<2/n\le r$, so $\Gamma$ meets the open disk $D(z,r)$. If $\Gamma\not\subset D(z,r)$, the
continuous function $d(\cdot,z)$ on the connected set $\Gamma$ takes values $<r$ and $\ge r$, hence the value $r$. So each such $\Gamma$ is of
**type (a)**, $\Gamma\subset D(z,r)$, or of **type (b)**, $\Gamma\cap\partial D(z,r)\neq\emptyset$.

*Type (b).* Distinct components are disjoint and each type-(b) one contains a point $\gamma(\varphi)$, $\varphi\in[\varphi_0-\pi,\varphi_0+\pi)$, with $g(\varphi)=0$. So
$\#(b)\le N:=$ number of zeros of $g$ in $[\varphi_0-\pi,\varphi_0+\pi)$, counted with multiplicity. Tangential contacts count as zeros too, so
"meets" (not "crosses") is the right condition.

*Type (a).* $E:=\mathbb S^2\setminus D(z,r)$ is nonempty, closed and connected. For type-(a) $\Gamma$, the Jordan curve theorem splits $\mathbb S^2\setminus\Gamma$
into two components, each with boundary $\Gamma$. Let $O(\Gamma)\supset E$ be one and $I(\Gamma)$ the other, so $I(\Gamma)\subset D(z,r)$.
Take $x\in\Gamma$. Since $\nabla u(x)\ne0$ and the other components of $Z(u)$ are at positive distance from $\Gamma$, there is a small
coordinate disk $B\ni x$ in which $Z(u)\cap B=\Gamma\cap B$ is a diameter. Then $B\setminus Z(u)$ has two connected pieces. Each piece lies in $I(\Gamma)$ or $O(\Gamma)$, and since $x\in\partial I(\Gamma)$ at least one lies in
$I(\Gamma)$. That piece lies in a nodal domain $\Omega(\Gamma)$. Being connected, disjoint from $\Gamma$ and meeting $I(\Gamma)$, it satisfies
$\Omega(\Gamma)\subset I(\Gamma)\subset D(z,r)$ and $x\in\overline{\Omega(\Gamma)}$.

*Injectivity.* Let $\Gamma\neq\Gamma'$ be of type (a); then $\Gamma'\subset I(\Gamma)$ or $\Gamma'\subset O(\Gamma)$.
(i) Suppose $\Gamma'\subset I(\Gamma)$. The set $\overline{O(\Gamma)}=O(\Gamma)\cup\Gamma$ is connected, disjoint from $\Gamma'$, and contains $E\subset O(\Gamma')$.
So $\Gamma\subset O(\Gamma')$, i.e. $\Gamma\cap\overline{I(\Gamma')}=\emptyset$. Hence $\overline{\Omega(\Gamma')}$ does not meet $\Gamma$, while
$\overline{\Omega(\Gamma)}$ does.
(ii) $\Gamma\subset I(\Gamma')$: symmetric.
(iii) Otherwise $\Gamma'\subset O(\Gamma)$ and $\Gamma\subset O(\Gamma')$. Then $\overline{I(\Gamma)}$ is connected, disjoint from $\Gamma'$, and contains $\Gamma\subset O(\Gamma')$,
so $I(\Gamma)\cap I(\Gamma')=\emptyset$.
In all cases $\Omega(\Gamma)\ne\Omega(\Gamma')$. These nodal domains are pairwise disjoint subsets of $D(z,r)$, and
$\operatorname{Area}D(z,r)=2\pi(1-\cos r)\le\pi r^2\le9\pi/n^2$. Hence
$$\#(a)\le 9\pi/c_{FK}.$$
*Explicit $c_{FK}$ (remark).* By Sperner's spherical Faber–Krahn inequality, a nodal domain has area at least that of the cap whose first
Dirichlet eigenvalue is $n(n+1)$. That cap is $\{\theta<\theta_1\}$, where $\theta_1$ is the first zero of $P_n(\cos\theta)$ (positive eigenfunction).
By Szegő Thm 6.21.2 (quoted in NS §2.1), $\theta_1>\pi/(2n+1)$. So area $\ge2\pi(1-\cos\frac{\pi}{2n+1})\ge\frac{4\pi}{(2n+1)^2}\ge\frac{4\pi}{9n^2}$, i.e.
$c_{FK}=4\pi/9$ and $\#(a)\le81/4$, so $\#(a)\le20$. If "area" is normalised by $\sigma(\mathbb S^2)=1$, replace $9\pi/c_{FK}$ by $9/(4c_{FK})$.

### 3.2 Step 2 (Lemma A): complexification bound
**Lemma C (Cauchy estimate, explicit).** Let $H$ be harmonic on $\mathbb R^3$, $x\in\mathbb R^3$, $\rho>0$, $|e|=1$, $k\ge1$. Then
$|\partial_e^kH(x)|\le(3k/(2\rho))^k\max_{\bar B(x,\rho)}|H|$.
*Proof.* Apply the mean value property to the harmonic function $\partial_eH$ on $B(x,t)$, then the divergence theorem:
$\partial_eH(x)=|B_t|^{-1}\int_{\partial B(x,t)}H\,(e\cdot\nu)\,dS$. Hence
$|\partial_eH(x)|\le\frac{\max|H|}{|B_t|}\int_{\partial B_t}|e\cdot\nu|=\frac{2\pi t^2}{4\pi t^3/3}\max|H|=\frac{3}{2t}\max_{\partial B(x,t)}|H|$.
Apply this $k$ times to $\partial_e^{j}H$, $j=k-1,\dots,0$, with $t=\rho/k$. The balls stay inside $\bar B(x,\rho)$. $\square$

**Lemma A.** For $n\ge n_0$ and $|\operatorname{Im}\varphi|\le\tau$: $|g(\varphi)|\le C_M\sup_{\bar D(z,R_*/n)}|u|$. Hence $M:=\sup_{|\operatorname{Im}\varphi|\le\tau}|g|\le C_MS$, where $S:=\sup_{\bar D(z,R_*/n)}|u|$.

*Proof.* Write $\varphi=\theta+iy$, $|y|\le\tau$. Using $\cos(\theta+iy)=\cos\theta\cosh y-i\sin\theta\sinh y$ and
$\sin(\theta+iy)=\sin\theta\cosh y+i\cos\theta\sinh y$, we get $\gamma(\varphi)=X+iY$ with
$X=\cos r\,z+\sin r\cosh y\,(\cos\theta e_1+\sin\theta e_2)$ and $Y=\sin r\sinh y\,(-\sin\theta e_1+\cos\theta e_2)$. Consequently:
1. $|Y|=\sin r\,|\sinh y|\le\frac3n\sinh\tau$.
2. $|X|^2=1+\sin^2r\sinh^2y$, so $1\le|X|\le1+\frac{9\sinh^2\tau}{2n^2}$.
3. $\angle(X,z)=\arctan(\cosh y\tan r)\le r\cosh y\le\frac{3\cosh\tau}{n}$. Indeed $f(c)=\arctan(c\tan r)$ is concave on $c>0$, $f(1)=r$ and
   $f'(1)=\sin r\cos r\le r$, so $f(c)\le cr$ for $c\ge1$.

Since $t\mapsto P(X+tY)$ is a polynomial, Taylor's formula is exact: $P(X+iY)=\sum_{k=0}^n\frac{i^k}{k!}|Y|^k\partial_e^kP(X)$, $e=Y/|Y|$.
Let $\rho=\kappa/n$. By Lemma C and $k^k/k!\le e^k$,
$$|g(\varphi)|\le\max_{\bar B(X,\rho)}|P|\sum_{k\ge0}\Big(\frac{3e|Y|}{2\rho}\Big)^k\le\frac{\max_{\bar B(X,\rho)}|P|}{1-q},\qquad \frac{3e|Y|}{2\rho}\le\frac{9e\sinh\tau}{2\kappa}=q<1 .$$
For $p\in\bar B(X,\rho)$: $|p|\ge1-\kappa/n>0$ and $P(p)=|p|^n u(p/|p|)$. Also
$|p|^n\le(1+\kappa/n+\frac{9\sinh^2\tau}{2n^2})^n\le\exp(\kappa+\frac{9\sinh^2\tau}{2n_0})$, and
$$d(p/|p|,z)=\angle(p,z)\le\angle(p,X)+\angle(X,z)\le\arcsin\tfrac{\kappa}{n}+\tfrac{3\cosh\tau}{n}\le\tfrac{R_*}{n}.$$
Here $\angle(p,X)\le\arcsin(\rho/|X|)$ for $\rho<|X|$, and $n\arcsin(\kappa/n)\le n_0\arcsin(\kappa/n_0)$ for $n\ge n_0$ because $\arcsin(x)/x$ increases.
Hence $\max_{\bar B(X,\rho)}|P|\le\exp(\kappa+\frac{9\sinh^2\tau}{2n_0})\,S$. $\square$

*Remark (radius bookkeeping).* The radial deviation $||p|-1|\le\kappa/n+O(n^{-2})$ enters only through the factor $|p|^n\le e^{\kappa+o(1)}$, never
through the angular radius. The angular radius is $\angle(X,z)+\angle(p,X)\le(3\cosh\tau+\kappa)/n+O(n^{-3})$. With $\tau=0.02$ and $\kappa=16$
(the suggested $16/n$ balls) this is $19.07/n$ for $n\ge100$, with $q=0.0153$. The figure $36\approx19+17$ looks like the angular radius
plus the radial deviation $|t-1|\le17/n$. That is an over-estimate, but a harmless one.

### 3.3 Step 3 (Lemma P): propagation of smallness (two constants in a half-strip)
**Lemma P.** Let $g$ be entire, $\tau>0$, $M:=\sup_{|\operatorname{Im}\zeta|\le\tau}|g|<\infty$, and $m:=\sup_{\mathbb R}|g|=|g(\varphi_0)|>0$ with $\varphi_0\in\mathbb R$.
Let $J=[c-\ell,c+\ell]\subset\mathbb R$ and $D:=|c-\varphi_0|$. Then
$$\max_J|g|\;\ge\;m\,(m/M)^{K},\qquad K:=\frac{\tau}{\ell}\exp\Big(\frac{\pi(D+\ell)}{\tau}\Big).$$
*Proof.* Let $\varepsilon:=\max_J|g|$. Then $\varepsilon>0$, since otherwise $g\equiv0$. Assume $\varepsilon<m$ (else trivial) and set
$L_1=\log(m/\varepsilon)>0$, $L_2=\log(M/m)\ge0$, $v=\log|g|$ (subharmonic, upper semicontinuous, $v\le\log M$ on the closed strip).
On $S_+=\{0<\operatorname{Im}\zeta<\tau\}$ let $\omega_J$ be the harmonic measure of $J$ (on the bottom side). Via $\zeta\mapsto e^{\pi\zeta/\tau}$ onto the
upper half-plane, $\omega_J(\xi+i\eta)=\int_JP_\eta(x-\xi)\,dx$ with Poisson kernel
$$P_\eta(x)=\frac{\sin(\pi\eta/\tau)}{2\tau\,[\cosh(\pi x/\tau)-\cos(\pi\eta/\tau)]},\qquad\int_{\mathbb R}P_\eta=1-\eta/\tau$$
(normalisation checked by quadrature). Define on $S_+$ the bounded harmonic function
$$h(\zeta)=\log m-L_1\,\omega_J(\zeta)+L_2\operatorname{Im}\zeta/\tau .$$
Note $h\ge\log m-L_1=\log\varepsilon$. Boundary behaviour:
- $h\to\log m$ at $x\in\mathbb R\setminus J$, and there $\limsup v\le v(x)\le\log m$;
- $h\to\log\varepsilon$ at $x\in J^\circ$, and there $\limsup v\le\log\varepsilon$;
- at the endpoints of $J$, $\limsup v\le\log\varepsilon\le\liminf h$;
- $h\to\log M\ge\limsup v$ on the top line.

$v-h$ is subharmonic and bounded above on $S_+$, and its $\limsup$ is $\le0$ at every finite boundary point. The point $\infty$ is polar, so the
extended maximum principle (e.g. Ransford, *Potential Theory in the Complex Plane*, Thm 3.6.9) gives $v\le h$ on $S_+$. By reflection
($\zeta\mapsto\overline{g(\bar\zeta)}$ is entire with modulus $|g(\bar\zeta)|$), $v(\zeta)\le h(\bar\zeta)$ on $S_-$.
Now use the sub-mean-value property at $\varphi_0$ with radius $\eta\in(0,\tau/2]$; the two half-circles give the same bound:
$$\log m=v(\varphi_0)\le\frac1\pi\int_0^\pi h(\varphi_0+\eta e^{i\theta})d\theta=\log m-L_1W+L_2\frac{2\eta}{\pi\tau},\qquad W:=\frac1\pi\int_0^\pi\omega_J(\varphi_0+\eta e^{i\theta})\,d\theta.$$
To bound $W$ from below, use $\cosh A-\cos b\le2e^{|A|}$ and $\sin(\pi\eta'/\tau)\ge2\eta'/\tau$ for $\eta'=\eta\sin\theta\le\tau/2$. For
$x\in J$, $|x-\xi|\le D+\ell+\eta$, so
$\omega_J(\varphi_0+\eta e^{i\theta})\ge\frac{\ell\eta\sin\theta}{\tau^2}e^{-\pi(D+\ell+\eta)/\tau}$, whence $W\ge\frac{2\ell\eta}{\pi\tau^2}e^{-\pi(D+\ell+\eta)/\tau}$.
Therefore $L_1\le\frac{2\eta}{\pi\tau W}L_2\le\frac\tau\ell e^{\pi(D+\ell+\eta)/\tau}L_2$. Letting $\eta\downarrow0$ gives $L_1\le KL_2$. $\square$

(Checked numerically: the exact $W$, by quadrature, exceeds the lower bound by a factor of about 10–50 in four test configurations;
`/tmp/l7/check_harmonic_measure.py`.)

### 3.4 Step 4 (Lemma Z): zero count on one period
**Lemma Z.** Let $g$ be entire, $2\pi$-periodic, $g\not\equiv0$, with $\tau,M,m,\varphi_0$ as in Lemma P, $0<\ell<\tau/2$, and $p,K_j,C_J$ as in §2.
Then $N:=\#\{\text{zeros of }g\text{ in }[\varphi_0-\pi,\varphi_0+\pi)\}$ (with multiplicity) satisfies $N\le C_J\log(M/m)$.

*Proof.* Let $J_j=[\varphi_0+(2j-1)\ell,\varphi_0+(2j+1)\ell]$ for $|j|\le p$. Their union contains $[\varphi_0-\pi,\varphi_0+\pi]$ because $(2p+1)\ell\ge\pi$.
Pick $a_j\in J_j$ with $|g(a_j)|=\varepsilon_j:=\max_{J_j}|g|$. Lemma P with $D=2|j|\ell$ gives $\log(M/\varepsilon_j)\le(1+K_j)\log(M/m)$, and in
particular $\varepsilon_j>0$. By Jensen's formula on $\bar B(a_j,\tau)$, which lies in the closed strip since $a_j\in\mathbb R$, every zero in
$\bar B(a_j,2\ell)\supset J_j$ contributes at least $\log(\tau/2\ell)$. So
$\#\{\text{zeros in }J_j\}\le\log(M/\varepsilon_j)/\log(\tau/2\ell)$. Summing over $j$ gives the claim. $\square$

*Why a single Jensen disk cannot replace Lemma P.* A disk centred at $\varphi_0$ containing a full period needs radius $>\pi$, so the strip would need
half-width $\tau>\pi$. In Lemma A ($\kappa>9e\sinh\tau/2$) that forces $R_*>3\cosh\pi+12.2\sinh\pi\approx176$, i.e. a radius of
at least $176/n$. Within $36/n$ we have $\tau\lesssim1.55$. So some propagation step (here: harmonic measure, uniform over arcs up to distance $\pi$ from $\varphi_0$) is unavoidable.

### 3.5 Step 5: assembly; the $s_A$ corollary
Combine Step 1 with Lemmas Z and A, using $m=m_r$:
$$K_0\le\#(a)+\#(b)\le\frac{9\pi}{c_{FK}}+N\le\frac{9\pi}{c_{FK}}+C_J\log\frac{M}{m_r}\le\frac{9\pi}{c_{FK}}+C_J\log C_M+C_J\log\frac{S}{m_r}.$$
If $R_*\le36$ then $S\le\sup_{\bar D(z,36/n)}|u|$, which proves the theorem and the claim.
*$s_A$ version.* The annulus $\{2/n\le d(\cdot,z)\le3/n\}$ is compact, so $s_A=|u(x^*)|$ with $r^*:=d(x^*,z)\in[2/n,3/n]$. Then
$m_{r^*}=s_A$: we have $m_{r^*}\ge|u(x^*)|$, and the circle lies in the annulus. If $s_A>0$, apply the theorem with $r=r^*$. If $s_A=0$, then
$u\equiv0$ by analyticity, which is excluded. $\square$

## 4. Constants and the radius question
- Choice (A), $\tau=0.02$, $\kappa=1$, $n\ge10$: $q=0.2447$, $R_*=4.0023$ ($4.048$ already for $n\ge2$), $\log C_M=1.2808$, $\ell=\tau/(2e)$, $p=427$,
  $C_J=5.94\cdot10^{215}$.
- Choice (B), $\tau=1.5$, $\kappa=28.5$, $n\ge100$: $q=0.9139$, $R_*=35.958$, $\log C_M=31.156$, $\ell=\pi/9$, $p=4$, $C_J=10529.4$,
  $C_{10}=20+C_J\log C_M=328{,}076$.
- Any radius $R>3$: take $\tau\downarrow0$ and $\kappa\downarrow9e\sinh\tau/2\approx12.2\tau$, so $R_*\to3$, with constants depending on $R-3$.
  Hence $36/n$ is far from critical.
- $C_J$ grows like $e^{\pi^2/\tau}$ in this argument. The harmonic measure of a far arc in a strip decays exponentially in (distance)/(width),
  so the harmonic-measure route with $s=1/100$ inevitably gives an astronomically large $C_{11}$; heuristically, so does any proof of the
  abstract lemma at that width. This is harmless for "absolute constants", but relevant if a later step uses the size of $C_{11}$ (e.g. a
  tail bound for $K_0$ through $e^{-K_0/C_{11}}$).

## 5. Numerical sanity checks [numerical] (`/tmp/l7/check_sh.py`, evidence only)
Random $u\in\mathcal H_{80}$, built as Gaussian combinations of $4n+20$ zonal harmonics at random centres and evaluated at complex points by
the homogenised Legendre recurrence; 12 random $(z,r)$:
- $\max\log(M/\sup_{\bar D(z,R_*/n)}|u|)=-0.007$ for (A), against the proved $\log C_M=1.28$; and $=4.60$ for (B), against the proved $31.16$.
- 2–6 zeros of $u$ on $\partial D(z,r)$, with $\log(\sup_{\bar D(z,36/n)}|u|/m_r)\in[0.12,1.46]$.
- $\log(M_{\tau=0.02}/m_r)\in[0.0004,0.0015]$ while there are 2–6 zeros, so a large $C_J$ at small $\tau$ is genuinely needed.

## 6. Checkpoints for comparison with the written proof (I did not read it)
1. **Radius:** the angular radius needed is $r\cosh(2s)+\arcsin\rho$. The radial deviation $|t-1|$ enters only through $t^n$ and need not be
   added. With $s=1/100$ and $\rho=16/n$ the radius is $\le19.07/n$, so $36/n$ is sufficient. If the written proof turns a chordal bound $36/n$
   into a geodesic one, that step is off by a factor $1+O(n^{-2})$, which is immaterial here.
2. **Cauchy constant:** $C=3/2$ works for directional derivatives (Lemma C). The textbook bound $(2^{d+1}dk/\rho)^k$, i.e. $C=48$ in $d=3$, with
   $|Y|\le0.06/n$, needs $\rho\approx16/n$ for ratio $1/2$. That is presumably where "$16/n$" comes from, and it is consistent.
3. **Two-constants step:** it must be uniform over arcs at distance up to $\pi$ from the maximum point. With $s=1/100$ the harmonic-measure
   constant is of order $e^{\pi^2/(2s)}$. Any value below $2/\log\cosh(2s)\approx10^4$ is impossible for the abstract lemma ($\cos\varphi$). If a
   moderate value is claimed, check where the exponential decay of harmonic measure went.
4. **Area count:** check the normalisation of $c_{FK}$ ($4\pi$ vs $1$) and the injectivity of "curve $\mapsto$ inner nodal domain" for nested curves (§3.1).
5. **Wording:** "every other component crosses $\partial D(z,r)$" should read "meets" (tangential contacts are double zeros of $g$ and are counted anyway).
6. **Hypotheses:** $m_r>0$ is used only to get $g\not\equiv0$; $n_0$ is needed for $\rho<1\le|X|$ and $r<\pi/2$; $n_0=10$ for (A) and $n_0=100$ for (B).

Tags: Lemma 7 (as stated, radius $36/n$) — **[proved]** here, independent of the written proof; numerics in §5 are [numerical] only.
