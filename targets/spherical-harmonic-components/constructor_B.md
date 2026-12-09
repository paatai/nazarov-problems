# Constructor B (second pass) — N089: a better constant for the two-scale construction

Curated by Paata Ivanisvili

Role: constructor B, second pass (ROLES.md). Inputs read: `NOTE.md`, `AUDIT.md`,
`constructor_A.md` §5, `constructor_A_lemmaT.md`, the paper draft `paper/spherical-harmonic-components/main.tex` (revision 1)
and its `code/`. Scratch code and outputs: `code_B/`. Tags: **[proved]**, **[computer-assisted, rigorous]** (interval
arithmetic, outward rounding), **[sketch]**, **[numerical]**, **[failed]**.

Status: complete (2026-12-09). Outcome: the best order ratio is $m/m'=13$, giving $c_0(\frac1{26})=0.0010859512827\ldots$
(§1, rigorous). **Theorem B** (§3): $c_N\ge\frac14+c_0(\frac1{26})=0.2510859512827\ldots$, with all constants explicit. It holds
for all $n\ge1014$ in $26\mathbb N$ at $\eta=0.005$ ($N_0(0.002)=2340$, $N_0(0.001)=6396$), and the count exceeds
$\frac n2(\frac n2+1)$ for every $n\ge2158$ in $26\mathbb N$. The proof needs a new crossing mechanism for odd ratios (shifted
crossings); the paper's cap argument fails there. A three-scale construction gains only about $1.4\cdot10^{-8}$ [sketch, §4].
N089 is still open (§5). The ledger is at the end.

## 0. Plan
1. What the cap sign argument really needs; the admissible order ratios L = m/m′; c_0(1/(2L)) in high precision.
2. Which steps of Lemma T depend on μ′; re-check for the best ratio.
3. Theorem B for the best ratio, with constants, N_0 and the first degree beating m(m+1).
4. Three-scale outlook.
5. Openness re-check.

Notation as in the paper draft: $g=Y+\varepsilon E+th$, $Y=p_n^m(\theta)\cos m\varphi$ ($m=n/2$), $E=-\sin^n\theta\cos n\varphi$,
$h=p_n^{m'}(\theta)\cos m'\varphi$, $\varepsilon=n^{-6}$, $t=2^{-n}n^{-10}$, $p:=p_n^m$, $p_h:=p_n^{m'}$, $\omega=\sqrt{n+\frac12}$;
$L:=m/m'$ (order ratio), $\mu'=m'/n=1/(2L)$, chart ratio $\lambda=n/m'=2L$. Cap crossings $c=(\vartheta_i,\varphi'_j)$,
$\varphi'_j=(2j+1)\pi/(2m')$, $\vartheta_i$ the zeros of $p_h$ in $I_n=[\arcsin\mu'+\eta,\theta_1-n^{-1/2}]$.

---------------------------------------------------------------------------------------------------------------------------

## 1. What the cap sign argument needs; admissible ratios; $c_0$ for each

### 1.1 The requirement
In a cap the grid of $F=th$ (latitudes $\vartheta_i$, meridians $\varphi'_j$) is resolved by $P_{\rm cap}=Y+\varepsilon E$. A cell
$R$ of sign $\sigma_R$ becomes an oval exactly when the resolver has sign $-\sigma_R$ at all four corners. Two cells sharing a
side have opposite signs and share two corners, so at most one of them can be an oval; hence at most half of the cells of a
grid can become ovals, and **all cells of one sign** become ovals iff the resolver has **one sign at all crossings of the
cap** (each cap separately; the two caps may differ). This is what the count $2m'(\rho_n-1)$ needs, and nothing else about
the ratio enters the sign argument. [proved; elementary]

Values at a cap crossing ($\cos m'\varphi'_j=0$, $\sin m'\varphi'_j=(-1)^j$):
$$Y(c)=p(\vartheta_i)\cos\big(L(2j+1)\tfrac\pi2\big),\qquad \varepsilon E(c)=-\varepsilon\sin^n\vartheta_i\cos\big(L(2j+1)\pi\big).$$
In the cap $p(\vartheta)\ge e^{-nS(\vartheta)}n^{-O(1)}$ while $\sin^n\vartheta\le2^{-n}e^{-nS(\vartheta)}$ (paper Lemma 4.12(b)), so $|Y|\gg|\varepsilon E|$
wherever $\cos(L(2j+1)\pi/2)$ is not tiny.

### 1.2 The three cases [proved for the statements used; see §3 for the odd case]
- **$L$ non-integer** ($L=a/b$ in lowest terms, $b\ge2$; $m'$ must be a multiple of $b$). As $j$ runs over a period, the
  angles $L(2j+1)\pi/2$ mod $2\pi$ run over all odd multiples of $\pi/(2b)$ if $a$ is odd; over the odd multiples of $\pi/b$
  if $a=2a'$ with $a'$ odd ($b\ge3$ odd); over all multiples of $2\pi/b$ if $4\mid a$ ($b\ge3$ odd). Each of these sets
  contains angles with $\cos\ge\sin\frac\pi{2b}>0$ and angles with $\cos\le-\sin\frac\pi{2b}$, so $\cos(L(2j+1)\pi/2)$ takes
  **both signs** in every row, with $|Y(c)|\gg|\varepsilon E(c)|$ at those crossings. The resolver sign then depends on the column,
  and only column-intervals $[\varphi'_j,\varphi'_{j+1}]$ with equal end signs carry ovals. Example $L=27/2$: the sign
  pattern is $-,+,+,-$ (period 4), so only half of the column intervals carry ovals and the cap gain halves. **Not
  admissible for a full checkerboard.** [proved for the pattern claim; the "only these cells" bound is the oval criterion above]
- **$L=2k$ even.** $\cos(k(2j+1)\pi)=(-1)^k$ and $\cos(2k(2j+1)\pi)=1$: $Y(c)=(-1)^kp(\vartheta_i)$, $\varepsilon E(c)=-\varepsilon\sin^n\vartheta_i$.
  - $k$ odd ($L\equiv2$ mod 4, e.g. $L=14$): both negative; this is the verified construction.
  - $k$ even ($L\equiv0$ mod 4, e.g. $L=12,16$): $P_{\rm cap}(c)=p(\vartheta_i)-\varepsilon\sin^n\vartheta_i>0$ as soon as
    $p\ge2\varepsilon\sin^n$ on the cap. This holds with an exponential margin: with $P_n^{(m)}$ the $m$-th derivative of the
    Legendre polynomial (degree $m$, zeros $x_i=\cos\tau_i$, $\tau_i>\theta_c(m)$) one has
    $p(\theta)=\sqrt{\tfrac{2n+1}2\tfrac{(n-m)!}{(n+m)!}}\,\sin^m\theta\,P_n^{(m)}(1)\prod_i\frac{\cos\theta-x_i}{1-x_i}$, each factor of the
    product is $\ge1-\frac{1-\cos0.1}{1-\cos\theta_c}\ge0.96$ for $\theta\le0.1$, and Stirling gives
    $\sin^n\theta/p(\theta)\le\mathrm{poly}(n)\,(0.04)^{m}$ on $(0,0.1]$. So $k$ even is admissible too (resolver $+Y$). [sketch;
    not needed below, because the best even ratio is $L=14$ anyway]
- **$L$ odd.** $\cos(L(2j+1)\pi/2)=0$: **$Y$ vanishes at every cap crossing** — in fact $Y$ and $h$ both vanish identically
  on the $2m'$ cap meridians $\varphi=\varphi'_j$ (as $\cos m\varphi=T_L(\cos m'\varphi)$ with $T_L$ odd). And
  $\cos(L(2j+1)\pi)=-1$, so $\varepsilon E(c)=+\varepsilon\sin^n\vartheta_i>0$ at **every** cap crossing, in both caps.
  The resolver $\varepsilon E$ is tiny, much smaller than the gradient of $Y$ at $c$ ($\approx m p$), so Lemma D / the diagonal
  estimate cannot be applied with $F=th$, $P=Y+\varepsilon E$: condition (K3) fails by a factor $e^{cn}$ (§3.1). What saves the
  argument is that $\tilde F:=th+Y$ vanishes on the meridians: its crossings are only **shifted along the meridian** by an
  exponentially small amount, its Hessian there is still purely off-diagonal in the chart, and $\varepsilon E$ resolves the
  shifted crossings with sign $+$. With corner cuts of the octagons moved to the shifted crossings, the paper's certification
  goes through (§3). **Admissible.** [proved, §3]

So the admissible ratios are exactly the integers $L\ge6$ ($L\ge6$ is needed for $\mu'=1/(2L)<\sin\theta_1=0.09691$, i.e. a
nonempty cap). "Twice an odd number" is a convenience of the proof for $L=14$, not a constraint.

### 1.3 $c_0(1/(2L))$ in high precision [numerical, 50 digits; closed form of paper Lemma 4.12(d), cross-checked by quadrature to $10^{-51}$; `code_B/ratios.txt`]
$\theta_1=0.0970632485134102288184519\ldots$

| $L$ | $\mu'$ | $c_0(\mu')$ | resolver at cap crossings |
|---|---|---|---|
| 6 | 1/12 | 0.000257096 | $Y+\varepsilon E<0$ |
| 9 | 1/18 | 0.000924483 | $\varepsilon E>0$ (odd) |
| 10 | 1/20 | 0.001008327 | $Y+\varepsilon E<0$ |
| 11 | 1/22 | 0.001055797 | $\varepsilon E>0$ |
| 12 | 1/24 | 0.001078986 | $Y>0$ ($k$ even) |
| **13** | **1/26** | **0.0010859512827312068166** | $\varepsilon E>0$ (odd) |
| 14 | 1/28 | 0.0010820722616943343980 | $Y+\varepsilon E<0$ (verified construction) |
| 15 | 1/30 | 0.001070974 | $\varepsilon E>0$ |
| 16 | 1/32 | 0.001055124 | $Y>0$ |
| 18 | 1/36 | 0.001015420 | $Y+\varepsilon E<0$ |
| 20 | 1/40 | 0.000971184 | $Y>0$ |

(all $6\le L\le40$ in `code_B/ratios.txt`; $c_0(1/(2L))$ is unimodal in $L$ with maximum at $L=13$.)
- Supremum over real $\mu$: $\mu^*=0.03823350828357551574\ldots=1/26.15506776367638\ldots$, $c_0(\mu^*)=0.00108598278412523701\ldots$
- $c_0(1/26)-c_0(1/28)=3.8790210\cdot10^{-6}$ (**+0.358 %**); $c_0(\mu^*)-c_0(1/26)=3.15\cdot10^{-8}$.
- Best in each family: odd $L$: 13; $L\equiv2$ (4): 14; $L\equiv0$ (4): 12.
- **[computer-assisted, rigorous]** (`code_B/certify_B.txt` [1]): $c_0(\frac1{26})\in0.001085951282731206816640896\pm10^{-27}$,
  $c_0(\frac1{26})-c_0(\frac1{28})>3.879\cdot10^{-6}$, and $c_0(\frac1{2L})<c_0(\frac1{26})$ for every integer $6\le L\le40$,
  $L\ne13$. For $L\ge41$, $c_0(\frac1{2L})\le\frac{2\mu}\pi\theta_1=\frac{\theta_1}{L\pi}\le7.6\cdot10^{-4}<c_0(\frac1{26})$
  (the integrand of $G_\mu$ is $\le1$ on an interval of length $<\theta_1$). For $L\le5$ the cap is empty. So **$L=13$ is
  the best integer ratio**, rigorously.

**Conclusion of §1.** The best admissible ratio is $L=13$ ($m'=n/26$), and it is within $3.2\cdot10^{-8}$ of the best real
ratio, so within the two-scale scheme nothing further can be gained by the choice of $m'$. The gain over $L=14$ is small in
absolute terms ($3.9\cdot10^{-6}$), but it is the optimum of the scheme, and the proof costs one new lemma (§3).

---------------------------------------------------------------------------------------------------------------------------

## 2. Which steps of Lemma T depend on $\mu'$, and do they go through for $L=13$?

References: Lemma T (a), (b) and Lemma T0 of `constructor_A_lemmaT.md`; the corresponding statements of the paper draft
(revision 1), which replaces the tube analysis by octagons (Proposition 5.3) and the counting lemma (Lemma 2.2). The proof
of Theorem B in §3 is written in the paper's octagon framework.

| step | depends on $\mu'$ or $L$? | for $L=13$ | status |
|---|---|---|---|
| **(a) band**: Lemma P$^*$ (zeros of $p_n^{n/2}$; paper assumes $n\equiv0$ (4)) | no $\mu'$; the parity of $m$ enters only in the symmetry $\tau_{m+1-i}=\pi-\tau_i$ | holds for odd $m$ too: $p(\pi-\theta)=-p(\theta)$ has the same zeros; Lemmas P$_{\rm i}$ (both parities of $n-\mu$ are treated there), P$_{\rm iii}$ are parity-free | [proved] |
| (a) Lemma S1 (band resolver), local gradient bound, (B0)–(B4), Prop. 6.3 | $h$ enters only through $\Vert h\Vert_\infty\le\omega$ and Bernstein, $\vert\nabla h\vert\le n\omega$ | unchanged; (B0)–(B4) hold for all $n\ge1008$ (paper Lemma 6.1, certified) | [proved] |
| (a) Lemma T0 steps (e1)–(e4), tubes, matching, components | no | unchanged | [proved] |
| **(b) caps**: Lemma P$_h$ | $q,q_2,\beta'_*$ through $\mu'$; $\kappa_h=1/(2\mu'nq_2^{3/2})$ | $\kappa_h=13/(nq_2^{3/2})$ | [proved] (formulas generic) |
| (b) Fact Z (zero spacing) | needs $m'\ge1$ | ok | [proved] |
| (b) Lemma A$^*$, cap size of $P_{\rm cap}$ | $\sqrt{(2n+1)/(4\mu')}$; $\Delta_n(\arcsin\mu')$ contains $\operatorname{arccosh}(\cot(\arcsin\mu')/\sqrt3)=\operatorname{arccosh}\sqrt{(4L^2-1)/3}$ | $\sqrt{6.5(2n+1)}$, $\operatorname{arccosh}15$ | [proved] |
| (b) **Lemma S2** (sign of $P_{\rm cap}$ at the crossings) | $L\bmod4$ | true in a degenerate form: $Y(c)=0$, $P_{\rm cap}(c)=+\varepsilon\sin^n\vartheta>0$ at every crossing | [proved, Lemma M] |
| (b) **local gradient bound in the caps** ((K3) via $G_1$, $\lambda^2=784$) | $\lambda=2L$, and the size of $Y$ at $c$ | **fails** for odd $L$: $\gamma_c\ge\vert\partial_{z_2}Y(c)\vert=13np(\vartheta)$ while $\pi_0(c)=\varepsilon\sin^n\vartheta$; (K3) is false (by $10^{776}$ at the first crossing for $n=1014$) | [failed] (numerical, `spot_L13.txt`) |
| (b) Lemma D / diagonal estimate at the crossings | where the crossing is | replaced: diagonal estimate at the **shifted crossing** $\tilde c$, for $\tilde F=th+Y$, $\tilde P=\varepsilon E$, with $Mr\le\sigma/10$ | [proved, §3] |
| (b) octagons (corner cuts) / Lemma T0 tube geometry | no | corner cuts through $\tilde c$; edge margins $r/2\to3r/8$ | [proved, §3] (octagons); tube version [sketch, §3.9] |
| (b) conditions (C0)–(C6) | numbers; (C4) is the failing (K3) | (C0′), (C1)–(C3), (C5′), (C6′), new (C7)–(C10) with margin $2r_c$ | [computer-assisted, rigorous] |
| (b) southern cap | parities of $n-m$, $n-m'$ | $g\circ\iota=(-1)^{m'}(Y+th)+\varepsilon E$: same structure, resolver sign $+$ | [proved, §3.6] |
| count, Prop. 8.1 | generic in $\mu'$; $2m'=n/L$ | $2m'=n/13$; count $>m(m+1)$ iff $\rho_n^->14$ | [proved] |
| monotonicity of all ratios in $n$ | no | same factor analysis | [proved, §3.7] |

So: **part (a) does not depend on $\mu'$ at all**; in part (b) everything except the crossing analysis is the same
argument with new numbers, and the crossing analysis needs the new mechanism of §3.

---------------------------------------------------------------------------------------------------------------------------

## 3. Theorem B ($m'=n/26$)

### 3.0 Statement

Let $n\in26\mathbb N$, $m=n/2=13m'$, $m'=n/26$, $\mu'=\frac1{26}$, $\omega=\sqrt{n+\frac12}$, $\varepsilon=n^{-6}$,
$t=2^{-n}n^{-10}$, and
$$g_n=p_n^m(\theta)\cos m\varphi-\varepsilon\sin^n\theta\cos n\varphi+t\,p_n^{m'}(\theta)\cos m'\varphi=Y+\varepsilon E+th .$$
For $0<\eta<\theta_1-\arcsin\frac1{26}$ let $\rho_n$ be the number of zeros of $p_h:=p_n^{m'}$ in
$I_n=[\arcsin\frac1{26}+\eta,\ \theta_1-n^{-1/2}]$, and
$$\rho_n^-=\frac n\pi\big(I(\eta)-n^{-1/2}\big)-1-\frac1{4\pi}\log\frac{(1+1/n)^2}{q},\qquad
I(\eta)=\int_{\arcsin\frac1{26}+\eta}^{\theta_1}\sqrt{1-\frac1{676\sin^2\theta}}\,d\theta,\quad q=1-\frac1{676\sin^2(\arcsin\frac1{26}+\eta)} .$$

**Theorem B** [proved; the finitely many numerical inequalities are computer-assisted, rigorous]. Let $n\in26\mathbb N$,
$n\ge1014$, and let $\eta$ satisfy (C0′)–(C10) of §3.2 at $n$. This holds for all $n\ge N_0(\eta)$ in $26\mathbb N$, where
$N_0(0.005)=1014$, $N_0(0.002)=2340$, $N_0(0.001)=6396$; and for $\eta=0.0025$ it holds for all $n\ge2158$. Then
$$N(g_n)\ \ge\ m(m-1)+2m'(\rho_n-1)^+\ \ge\ m(m-1)+\frac n{13}\big(\lceil\rho_n^-\rceil-1\big)^+$$
$$\ge\ n^2\Big(\frac14+\frac{I(\eta)}{13\pi}\Big)-\frac{n^{3/2}}{13\pi}-n\Big(\frac{17}{26}+\frac1{52\pi}\log\frac{(1+1/n)^2}q\Big).$$
Consequently:
1. $\liminf_{n\in26\mathbb N}N(g_n)/n^2\ge\frac14+c_0(\frac1{26})$, hence
   $$c_N\ \ge\ \frac14+c_0\Big(\frac1{26}\Big)=0.25108595128273120681664\ldots\qquad(\text{gain }3.879\cdot10^{-6}\text{ over }\tfrac14+c_0(\tfrac1{28})).$$
2. For every $n=2k\in26\mathbb N$ with $n\ge2158$: $N(g_n)\ge k(k+1)+\frac n{13}$, and there is a nonsingular $g\in\mathcal H_n$
   with $D(g)\ge k^2+k+1+\frac n{13}$. For $n=2158$ ($k=1079$, $m'=83$): $N(g_n)\ge1\,165\,486$ and $D(g)\ge1\,165\,487$,
   while $k^2+k+1=1\,165\,321$.

Remarks. (i) The threshold in item 2 is $\rho_n^->14$ (for $L=14$ it is $\rho_n^->15$): the count exceeds $m(m+1)$ iff
$\frac n{13}(\lceil\rho_n^-\rceil-1)>n$. (ii) With the conditions as stated, $n=2132$ does not reach $\rho^->14$ for any
$\eta$ on a $10^{-5}$-grid [numerical, `scan_L13.txt`], so 2158 is the first degree in $26\mathbb N$ for this proof; the
paper's 2128 (for $L=14$) and this result together cover $28\mathbb N\cap[2128,\infty)$ and $26\mathbb N\cap[2158,\infty)$.
(iii) At accessible degrees $L=14$ gives more components: the $L=13$ count has the larger $n^{3/2}$ loss
($\frac1{13\pi}$ vs $\frac1{14\pi}$), and it overtakes the $L=14$ count only between $n=10^5$ and $2\cdot10^5$
[numerical, `code_B/compare_B.txt`]. The gain is in the limit constant.

### 3.1 New one-dimensional input

**Lemma D3** [proved]. Let $n\ge4$ be even, $m=n/2$, $p=p_n^m$. For $0<\theta\le0.1$:
$|p''(\theta)|\le(n/\sin\theta)^2p(\theta)$ and $|p'''(\theta)|\le(n/\sin\theta)^3p(\theta)$.

*Proof.* $p>0$ on $(0,0.1]$ (Lemma A$_{\rm i}$; $0.1<\theta_c(m)$), and $|p'|\le\frac{n+4}{2\sin\theta}p$ (Lemma A$_{\rm ii}$;
its proof does not use the parity of $m$). The Legendre equation gives $p''=-\cot\theta\,p'+Vp$ with
$V=m^2/\sin^2\theta-n(n+1)$; on $(0,0.1]$, $m^2/\sin^2\theta\ge25n^2\ge n(n+1)$, so $0\le V\le\frac{n^2}{4\sin^2\theta}$. Hence
$|p''|\le\frac p{\sin^2\theta}\big(\frac{n+4}2+\frac{n^2}4\big)\le\frac{n^2}{\sin^2\theta}p$. Differentiating,
$p'''=-\cot\theta\,p''+\csc^2\theta\,p'+Vp'+V'p$ with $|V'|=\frac{2m^2\cos\theta}{\sin^3\theta}\le\frac{n^2}{2\sin^3\theta}$, so
$$|p'''|\le\frac p{\sin^3\theta}\Big[\big(\tfrac{n+4}2+\tfrac{n^2}4\big)+\tfrac{n+4}2+\tfrac{n^2}4\cdot\tfrac{n+4}2+\tfrac{n^2}2\Big]
=\frac p{\sin^3\theta}\Big(\frac{n^3}8+\frac54n^2+n+4\Big)\le\frac{n^3}{\sin^3\theta}p .$$
The last two scalar inequalities hold for $n\ge3$ (exact check in `certify_B.txt` [4], and the differences are increasing). $\square$

### 3.2 Constants and conditions (cap)

Fix $\eta\in(0,\theta_1-\arcsin\mu')$; $\theta_a=\arcsin\mu'+\eta$, $q=q(\theta_a)$, $q_2=q(\arcsin\mu'+\frac\eta2)$ with
$q(\theta)=1-\mu'^2/\sin^2\theta$;
$$\beta'=\pi^{-1/2}nq^{1/2},\quad r=r_c=\frac{\beta'}{40\sqrt2\,n^2\omega},\quad \kappa_h=\frac{13}{nq_2^{3/2}},\quad
\beta_2^c=\pi^{-3/2}(1-\kappa_h)nq_2^{1/2}r,$$
$$\tilde I=[\theta_a-2r,\ \theta_1-n^{-1/2}+2r],\quad \underline s=\sin(\theta_a-2r),\quad
\Delta_n=\big(1+\tfrac1{4n}\big)\log\sqrt3+\tfrac{\operatorname{arccosh}15}{2n}+\tfrac{n\sqrt{4n+5}}{2\sqrt3\sqrt{n^2-1}(2n-1)},$$
$$X=n^{10}e^{-\sigma_1(\sqrt n-2nr)},\quad \Lambda_p=\sqrt{6.5(2n+1)}\,e^{\Delta_n}X,\quad \Lambda=(1+\varepsilon)\Lambda_p,\quad
G_E=e^{nr/\underline s}\big(n/\underline s+676\,n^2r\big).$$
Conditions:
- (C0′) $4r\le\eta$; (C1) $\kappa_h\le\frac12$; (C2) $\theta_a<\theta_1-n^{-1/2}$; (C3) $4(n+1)r\le\pi$;
- (C5′) $\Lambda<\frac34\cdot0.495\,\beta'r\cdot\frac{nr}\pi$; (C6′) $\Lambda<\frac34\beta_2^c\cdot\frac{nr}\pi$;
- (C7) $104\,\Lambda_p<0.991\,\beta'r$; (C8) $\Lambda_p\big(13n/\underline s+8788\,\beta'/\omega\big)\le0.491\,\beta'$;
- (C9) $16\,G_E^2\,\varepsilon X\le n\beta'$; (C10) $2r\sqrt n<1$.

**Size bounds on $\tilde I$** [proved]. By (C0′), $\theta\ge\arcsin\mu'+\frac\eta2$, so $\sin\theta\ge\underline s>\mu'$ on
$\tilde I$; by (C10), $\theta\le\theta_1<0.1<\theta_c(m)$ and $\theta_1-\theta\ge n^{-1/2}-2r>0$. Lemma A$^*$ (with
$\Delta_n(\theta)\le\Delta_n(\arcsin\mu')=\Delta_n$ and $\cot(\arcsin\frac1{26})/\sqrt3=15$), Lemma S(b), (c) give, for
$\theta\in\tilde I$,
$$0<p(\theta)\le\sqrt{\tfrac{2n+1}{4\mu'}}e^{\Delta_n}e^{-nS(\theta)}\le t\Lambda_p,\qquad
\sin^n\theta\le2^{-n}e^{-nS(\theta)}\le tX,\qquad |Y+\varepsilon E|\le t\Lambda .\tag{3.1}$$
(Here $e^{-nS(\theta)}\le2^{-n}e^{-\sigma_1(\sqrt n-2nr)}$ and $t=2^{-n}n^{-10}$; also $X\le\Lambda_p$.)

### 3.3 The meridian structure for odd ratio

**Lemma M** [proved]. Let $\varphi'_j=\frac{(2j+1)\pi}{2m'}$, $j\in\mathbb Z/2m'$, and $\psi=\varphi-\varphi'_j$. Then
$$h=-(-1)^jp_h(\theta)\sin m'\psi,\qquad Y=-(-1)^jp(\theta)\sin m\psi,\qquad E=\sin^n\theta\cos n\psi .$$
Hence $\tilde F:=th+Y$ vanishes identically on the $2m'$ meridians $\varphi=\varphi'_j$, is odd in $\psi$, and
$$\partial_\psi\tilde F(\theta,\varphi'_j)=-(-1)^jm't\,a_*(\theta),\qquad a_*:=p_h+\frac{13}t\,p,\qquad \varepsilon E(\theta,\varphi'_j)=\varepsilon\sin^n\theta>0 .$$

*Proof.* $m'\varphi'_j=(2j+1)\frac\pi2$; $m\varphi'_j=13(2j+1)\frac\pi2=m'\varphi'_j+6(2j+1)\pi\equiv m'\varphi'_j\pmod{2\pi}$;
$n\varphi'_j=13(2j+1)\pi\equiv\pi$. Expand the cosines; $m/m'=13$. $\square$

(For general odd $L$ the same holds with $a_*=p_h\pm Lp/t$, sign $(-1)^{(L-1)/2}$.)

**Lemma SC (shifted crossings)** [proved]. Assume (C0′), (C1), (C7), (C8), (C10). Let $\vartheta_i\in I_n$ be a zero of
$p_h$ and $J_i=[\vartheta_i-\frac r2,\vartheta_i+\frac r2]$. Then $a_*$ has exactly one zero $\tilde\vartheta_i$ in $J_i$;
$|\tilde\vartheta_i-\vartheta_i|<\frac r8$; $a_*'(\tilde\vartheta_i)$ has the sign of $p_h'(\vartheta_i)$, and
$$|a_*'(\tilde\vartheta_i)|\ \ge\ 0.991\,\beta'-\frac{13n\Lambda_p}{\underline s}\ \ge\ \frac{\beta'}2\Big(1+\frac{17576\,\Lambda_p}\omega\Big).$$

*Proof.* $J_i\subset\tilde I$. By Lemma P$_h$(2) (needs $\kappa_h<1$), $|p_h'(\vartheta_i)|\ge\beta'$; by Bernstein,
$|p_h''|\le n^2\omega$, and $n^2\omega\frac r2=\frac{\beta'}{80\sqrt2}$, so on $J_i$ the derivative $p_h'$ has the sign of
$p_h'(\vartheta_i)$ and $|p_h'|\ge(1-\frac1{80\sqrt2})|p_h'(\vartheta_i)|\ge0.991\beta'$. By (3.1) and Lemma A$_{\rm ii}$
($|p'|\le\frac n{\underline s}p$ on $\tilde I$), $|a_*-p_h|\le13\Lambda_p$ and $|a_*'-p_h'|\le13n\Lambda_p/\underline s$ on
$J_i$. By the mean value theorem $|p_h(\vartheta_i\pm\frac r8)|\ge0.991\beta'\frac r8$, with opposite signs, and
$13\Lambda_p<0.991\beta'\frac r8$ by (C7); so $a_*(\vartheta_i\pm\frac r8)$ have opposite signs and $a_*$ has a zero in
$(\vartheta_i-\frac r8,\vartheta_i+\frac r8)$. On $J_i$, $|a_*'|\ge0.991\beta'-13n\Lambda_p/\underline s>0$ with the sign of
$p_h'$, by (C8); so $a_*$ is strictly monotone on $J_i$. The last inequality is (C8) rearranged. $\square$

### 3.4 Crossing data at the shifted crossings

For a cap crossing $c=(\vartheta_i,\varphi'_j)$ put $\tilde c=(\tilde\vartheta_i,\varphi'_j)$ and use the chart
$$z=\big(\theta-\tilde\vartheta_i,\ s_c(\varphi-\varphi'_j)/26\big),\qquad s_c:=-(-1)^j\operatorname{sign}p_h'(\vartheta_i),\qquad \tilde B=\{|z|<r\} .$$
This is the paper's chart at $c$ for $F=th$ (there $\partial_{z_1}\partial_{z_2}(th)(c)=-s_c(-1)^jnt\,p_h'(\vartheta_i)>0$),
translated along the meridian by $\tilde\vartheta_i-\vartheta_i$.

**Lemma CD** [proved]. Assume the conditions of §3.2. Then:
- (a) $\tilde F(\tilde c)=0$, $\nabla_z\tilde F(\tilde c)=0$, and $D_z^2\tilde F(\tilde c)=\tilde\sigma J$ with
  $\tilde\sigma=nt|a_*'(\tilde\vartheta_i)|\ge\frac12nt\beta'$;
- (b) $|D_z^3\tilde F(z)[k,k,k]|\le\tilde M|k|^3$ on $\tilde B$ with $\tilde M=2\sqrt2\,n^3t(\omega+17576\Lambda_p)$, and $\tilde Mr\le\tilde\sigma/10$;
- (c) $\tilde P:=\varepsilon E$ has $\tilde P(\tilde c)=\varepsilon\sin^n\tilde\vartheta_i=:\tilde\pi_0>0$,
  $|\nabla_z\tilde P|\le\tilde\gamma:=G_E\tilde\pi_0$ on $\tilde B$, and $8\tilde\gamma^2\le\tilde\sigma\tilde\pi_0$.

*Proof.* In the chart, $\psi=26s_cz_2$, so by Lemma M
$$\tilde F=-(-1)^js_c\big[t\,p_h(\tilde\vartheta_i+z_1)\sin(nz_2)+p(\tilde\vartheta_i+z_1)\sin(13nz_2)\big].$$
(a) $\tilde F$ and $\partial_{z_1}^k\tilde F$ vanish at $z_2=0$; $\partial_{z_2}^2\tilde F(0)=0$ by oddness;
$\partial_{z_2}\tilde F(0)=-(-1)^js_cnt\,a_*(\tilde\vartheta_i)=0$; and
$\partial_{z_1}\partial_{z_2}\tilde F(0)=-(-1)^js_cnt\,a_*'(\tilde\vartheta_i)=nt|a_*'(\tilde\vartheta_i)|$ by the choice of $s_c$ and
Lemma SC. (b) On $\tilde B$, $\theta\in(\tilde\vartheta_i-r,\tilde\vartheta_i+r)\subset\tilde I$. For $k+l=3$,
$|\partial_{z_1}^k\partial_{z_2}^l\tilde F|\le t\,n^k\omega\,n^l+(n/\underline s)^k\,t\Lambda_p\,(13n)^l\le n^3t(\omega+26^3\Lambda_p)$, by
Bernstein for $p_h$, Lemma D3, (3.1) and $n/\underline s<26n$. As in the paper,
$|D^3\tilde F[k,k,k]|\le n^3t(\omega+17576\Lambda_p)(|k_1|+|k_2|)^3\le\tilde M|k|^3$. Then
$\tilde Mr=\frac{nt\beta'}{20}(1+\frac{17576\Lambda_p}\omega)\le\frac{nt}{10}|a_*'(\tilde\vartheta_i)|=\frac{\tilde\sigma}{10}$ by Lemma SC.
(c) $E=\sin^n\theta\cos n\psi$; $\partial_{z_1}E=n\sin^{n-1}\theta\cos\theta\cos n\psi$ and
$\partial_{z_2}E=-26s_cn\sin^n\theta\sin n\psi$ with $|\sin n\psi|\le26nr$ on $\tilde B$. So
$|\nabla_z\varepsilon E|\le\varepsilon n\sin^n\theta(\frac1{\underline s}+676nr)$, and $\sin^n\theta\le\sin^n\tilde\vartheta_i\,e^{nr/\underline s}$
(the logarithmic derivative is $n\cot\theta\le n/\underline s$). Hence $|\nabla_z\tilde P|\le G_E\tilde\pi_0$. Finally
$\tilde\pi_0\le\varepsilon tX$ by (3.1), so $8\tilde\gamma^2=8G_E^2\tilde\pi_0^2\le8G_E^2\varepsilon tX\,\tilde\pi_0\le\frac12nt\beta'\tilde\pi_0\le\tilde\sigma\tilde\pi_0$ by (C9). $\square$

**Lemma 5.1′ (diagonal estimate, $Mr\le\sigma/10$)** [proved]. Under the hypotheses of the paper's Lemma 5.1 with
$Mr\le\sigma/20$ replaced by $Mr\le\sigma/10$: $s(F+P)(z)>\frac78\pi_0$ on $\{z_2=sz_1\}\cap B$.

*Proof.* As in the paper: for $z=(\xi,s\xi)$, $sF\ge\sigma\xi^2-\frac{\sqrt2}3M|\xi|^3\ge\frac{29}{30}\sigma\xi^2$ (since
$M|\xi|<Mr/\sqrt2\le\sigma/(10\sqrt2)$), $sP\ge\pi_0-\sqrt2\gamma|\xi|$, and minimising,
$s(F+P)\ge\pi_0-\frac{15}{29}\frac{\gamma^2}\sigma\ge\pi_0(1-\frac{15}{232})>\frac78\pi_0$. $\square$

So at every shifted crossing, $g=\tilde F+\tilde P>\frac78\tilde\pi_0>0$ on the diagonal $\{z_2=z_1\}\cap\tilde B$ (here $s=+1$).

### 3.5 Shifted octagons (northern cap)

Use the paper's $x$-coordinates $x=(\theta,\varphi/26)$; cells $R=R_{ij}=[\vartheta_i,\vartheta_{i+1}]\times[\varphi'_j,\varphi'_{j+1}]$,
$1\le i<\rho_n$; $\hat R$ the rectangle; $e_{R,c}=(\epsilon_1,\epsilon_2)/\sqrt2$ the diagonal unit vector at the corner $c$
pointing into $\hat R$. Define
$$\hat D_R=\big(\hat R+[-\tfrac r2,\tfrac r2]^2\big)\cap\bigcap_{c}\{x:\langle x-\tilde c,e_{R,c}\rangle\ge0\} .$$

**Proposition B** [proved]. Assume (C0′)–(C10) and $\rho_n\ge2$. For every cell $R$ on which $th<0$, $g_n>0$ on
$\partial D_R$ and $g_n(x_R)<0$ ($x_R$ the centre); the $m'(\rho_n-1)$ sets $D_R$ are closed discs with pairwise disjoint
interiors, contained in $\{\theta_a-r\le\theta\le\theta_1-n^{-1/2}+r\}$.

*Proof.* *Geometry.* Near a corner $c$ write $u=\epsilon_1(x_1-c_1)$, $v=\epsilon_2(x_2-c_2)$ and $d=\epsilon_1(\tilde\vartheta_i-\vartheta_i)$,
$|d|<\frac r8$. The cut removes $\{u,v\ge-\frac r2,\ u+v<d\}$, a triangle with legs $r+d<\frac{9r}8$. The sides of $\hat R$
are $\ge\min(\frac\pi{n+1/2},\frac\pi n)>4r$ (Fact Z, (C3)), so the four triangles are disjoint and $\hat D_R$ is a convex
octagon. Its straight edges are: two parallel edges $\{u=-\frac r2\}$ with $v\ge d+\frac r2\ge\frac{3r}8$ at both ends, i.e.
at $x_1=\vartheta_i-\frac r2$, $\vartheta_{i+1}+\frac r2$ and at distance $\ge\frac{3r}8$ in $x_2$ from both meridians; and two
meridian edges $\{v=-\frac r2\}$, at distance $\ge\frac{3r}8$ in $x_1$ from $\vartheta_i,\vartheta_{i+1}$. The diagonal edge at $c$
is $\tilde\Lambda_{R,c}=\{\langle x-\tilde c,e_{R,c}\rangle=0\}\cap\partial\hat D_R$; on it $|x_1-\tilde\vartheta_i|\le\frac r2+|d|\le\frac{5r}8$. As
in the paper, $D_R$ is a closed disc lying in $\tilde I\times\mathbb R/2\pi\mathbb Z$.

*Straight edges.* On a parallel edge, $|\cos m'\varphi|\ge\sin(\frac{3nr}8)\ge\frac{3nr}{4\pi}$ ($\frac{3nr}8\le\frac\pi2$ by (C3)) and
$|p_h|\ge0.495\beta'r$ (slope lemma); so $|th|\ge\frac34\cdot0.495\,t\beta'r\frac{nr}\pi>t\Lambda\ge|Y+\varepsilon E|$ by (C5′) and (3.1).
On a meridian edge, $|\cos m'\varphi|=\sin\frac{nr}2\ge\frac{nr}\pi$, and $|p_h|\ge\frac34\beta_2^c$, by Lemma P$_{\rm ii}$(c) on
$J_h$ exactly as in Lemma P$_h$(3) but with distance $\ge\frac{3r}8$ to the zeros and to $\partial J_h$ (and $\kappa_h\le\frac12$).
So $|th|\ge\frac34t\beta_2^c\frac{nr}\pi>t\Lambda$ by (C6′). On both kinds, exactly one factor of $th$ has changed sign relative
to $R$ ((Z) and Fact Z), so $th>0$ there, and $g_n>0$.

*Diagonal edges.* In the chart at $\tilde c$, $x-\tilde c=(z_1,s_cz_2)$, so
$\tilde\Lambda_{R,c}\subset\{\epsilon_1z_1+\epsilon_2s_cz_2=0\}=\{z_2=-\epsilon_1\epsilon_2s_cz_1\}$. The paper's sign argument at the
unshifted corner $c$ for $F=th$ (same $s_c$) gives $\epsilon_1\epsilon_2s_c=\operatorname{sign}(th|_R)=-1$. So
$\tilde\Lambda_{R,c}\subset\{z_2=z_1\}$, with $|z|\le\sqrt2\cdot\frac{5r}8<r$, and $g_n>0$ there by Lemma CD and Lemma 5.1′.

*Centre.* $|\cos m'\varphi(x_R)|=1$ and $|p_h(x_R)|\ge\beta_2^c$, so $|th(x_R)|\ge t\beta_2^c>t\Lambda$ and $g_n(x_R)<0$.

*Disjointness.* As in the paper: non-neighbouring cells have disjoint enlarged rectangles. Diagonal neighbours $R,R'$ share
a corner $c$, hence the same $\tilde c$ (the shift depends only on the row), and $e_{R',c}=-e_{R,c}$; so
$\hat D_R\subset\{\langle x-\tilde c,e\rangle\ge0\}$ and $\hat D_{R'}\subset\{\langle x-\tilde c,e\rangle\le0\}$. $\square$

### 3.6 Southern cap, band, and the count

*Southern cap* [proved]. With $\iota(\theta,\varphi)=(\pi-\theta,\varphi)$: $p\circ\iota=(-1)^{n-m}p=(-1)^{m'}p$ and
$p_h\circ\iota=(-1)^{n-m'}p_h=(-1)^{m'}p_h$ ($n-m=13m'$, $n-m'=25m'$), $E\circ\iota=E$. So
$g_n\circ\iota=(-1)^{m'}\tilde F+\varepsilon E$. The function $(-1)^{m'}\tilde F$ has the same shifted crossings (the same
$a_*$ up to sign), the same $\tilde\sigma,\tilde M$ (with $s_c$ replaced by $(-1)^{m'}s_c$), and the resolver $\varepsilon E$ is
unchanged, with sign $+1$. Sections 3.4–3.5 apply verbatim to $g_n\circ\iota$, with the cells on which $(-1)^{m'}th<0$; the
images under $\iota$ are $m'(\rho_n-1)$ octagons in the southern cap with $g_n>0$ on the boundary and $g_n<0$ at the centre.

*Band* [proved]. The paper's Proposition 6.3 applies verbatim: (B0)–(B4) hold for $n\ge1008$ (paper Lemma 6.1, certified),
Lemma P$^*$ holds for odd $m$ (§2), and $th$ enters only through $|th|\le t\omega$, $|\nabla_z(th)|\le3tn\omega$. This gives $m(m-1)$
octagons in $\{\tau_1-r_b\le\theta\le\pi-\tau_1+r_b\}$ with $g_n>0$ on the boundaries and $g_n<0$ at the centres;
$\tau_1>\theta_c(m)>0.52$, so they are disjoint from the cap octagons ($\theta<0.1$, $\theta>\pi-0.1$).

*Count* [proved]. The counting lemma (paper Lemma 2.2) gives $N(g_n)\ge K=m(m-1)+2m'(\rho_n-1)^+$, and Corollary 2.3 gives a
nonsingular $g$ with $D(g)\ge K+1$. Proposition 8.1 (generic in $\mu'$; needs $\kappa_h\le\frac12$) gives
$\rho_n\ge\lceil\rho_n^-\rceil$, and $2m'=\frac n{13}$; expanding $\frac n{13}(\rho_n^--1)$ gives the displayed lower bound.
Item 1: for fixed $\eta$, all conditions hold for large $n$ (§3.7), so $\liminf N(g_n)/n^2\ge\frac14+\frac{I(\eta)}{13\pi}$;
let $\eta\to0$ and use $\frac{G_{\mu'}(\theta_1)}{13\pi}=\frac{2\mu'}\pi G_{\mu'}(\theta_1)=c_0(\mu')$. Item 2: with $\eta=0.0025$,
$\rho^-_{2158}=14.1073818\ldots>14$ (certified) and $\rho_n^-$ increases in $n\ge1014$ (its derivative in $n$ is positive for
$n>1/(4I^2)=130.5$); so $\lceil\rho_n^-\rceil\ge15$ and $K\ge m(m-1)+\frac n{13}\cdot14=m(m+1)+\frac n{13}$ (as
$\frac{14n}{13}-2m=\frac n{13}$). $\square$

### 3.7 Monotonicity, $N_0(\eta)$ and the certificate [proved; computer-assisted, rigorous]

Every ratio (left side/right side) of (C0′)–(C10) is nonincreasing in $n$ for fixed $\eta$, by the factor analysis of the
paper's Lemma 7.2. With $r=q^{1/2}/(40\sqrt{2\pi}\,n\omega)$: $r$, $nr$, $(n+1)r$, $r\sqrt n$, $\kappa_h$, $\varepsilon$,
$\Delta_n$ and $G_E/n$ decrease, and $\underline s$ increases. The ratios are, up to constants and nonincreasing factors:
(C5′), (C6′) $\propto\Lambda\,(n+\frac12)$ (the latter divided by $1-\kappa_h$); (C7) $\propto\Lambda_p\,\omega$; (C8)
$=\Lambda_p\big(13\sqrt\pi/(\underline s\,q^{1/2})+8788/\omega\big)/0.491$; (C9) $\propto(G_E/n)^2n^4e^{-\sigma_1\sqrt n}e^{2\sigma_1nr}$. Also
$\sqrt{2n+1}\,(n+\frac12)\,n^{10}e^{-\sigma_1\sqrt n}$ and $n^4e^{-\sigma_1\sqrt n}$ decrease for $\sqrt n>23/\sigma_1$ (logarithmic
derivatives $\le11.5/n-\sigma_1/(2\sqrt n)$). (C2) has ratio $\theta_a/(\theta_1-n^{-1/2})$, which decreases. So the conditions hold
for all $n\ge N$ in $26\mathbb N$ once they hold at $N$. For fixed $\eta$, the ratio of (C2) tends to $\theta_a/\theta_1<1$ and
all the others tend to $0$ (those of (C5′)–(C9) like $e^{-\sigma_1\sqrt n}n^{O(1)}$), so every admissible $\eta$ has a finite
$N_0(\eta)$.

Certified in interval arithmetic (`code_B/certify_B.py` → `certify_B.txt`, 72 checks, all pass; 60-digit intervals, exact
rational comparisons):

| $(n,\eta)$ | $\kappa_h$ | $\Lambda_p\le$ | largest ratios | $\rho_n^-$ |
|---|---|---|---|---|
| (1014, 0.005) | 0.31526 | $2.3\cdot10^{-38}$ | (C2) 0.6621, (C1) 0.6305; others $\le1.2\cdot10^{-4}$ | 2.538 |
| (2158, 0.0025) | 0.39099 | $4.9\cdot10^{-67}$ | (C1) 0.7820, (C2) 0.5424 | **14.1074** |
| (2340, 0.002) | 0.49685 | $6.9\cdot10^{-71}$ | (C1) 0.99370, (C2) 0.5298 | 16.138 |
| (6396, 0.001) | 0.49965 | $9.1\cdot10^{-136}$ | (C1) 0.99929, (C2) 0.4668 | 63.294 |

The new conditions (C7)–(C9) have ratios $\le6.4\cdot10^{-32}$, $\le6.7\cdot10^{-35}$, $\le3.5\cdot10^{-54}$ already at $n=1014$.
As for $L=14$, the binding condition is (C1). By the floating-point scan [numerical, `scan_L13.txt`], (C1) fails at
$N_0-26$ for $\eta=0.002$ and $0.001$; one also finds $N_0(0.01)=1014$, $N_0(0.003)=1326$, $N_0(0.0015)=3536$, and the
conditions hold at $N_0+962k$ up to $2\cdot10^5$ (a consistency check of the monotonicity argument).

### 3.8 Evidence at an actual crossing [numerical]

`code_B/spot_L13.py` (1300 digits, $n=1014$, $\eta=0.005$, first cap row, $j=0$; `spot_L13.txt`):
- $\vartheta_1=0.04495698\ldots$, $p(\vartheta_1)/t=9.2\cdot10^{-139}$, $\varepsilon E(c)=5.6\cdot10^{-1385}$;
  $g(c)/(\varepsilon E(c))=1$, since $Y=h=0$ on the meridian;
- the shift is $\tilde\vartheta_1-\vartheta_1=4.335\cdot10^{-141}$, equal to $-13p/(tp_h')$ to all printed digits;
- Newton for $\nabla g=0$ converges to $\tilde c$ (to $10^{-1050}$): a saddle with $g=\varepsilon E(\tilde c)>0$, as Lemma CD
  predicts;
- on the diagonal through $\tilde c$, $g>0$ at all 56 sample points ($|\xi|\le\frac{5r}8$, and at the scale of the shift);
- on the diagonal through the **unshifted** $c$, $g$ dips to $-1.2\cdot10^{774}\,\varepsilon E(c)$ at distance $\delta/2$ from $c$.
  So the paper's argument with $F=th$, $P=Y+\varepsilon E$ really fails, and the shift is necessary.

### 3.9 The tube version (Lemma T(b) of constructor A) [sketch]

For the component-by-component description of Lemma T(b), the tube steps 1–3 of Lemma T0 work unchanged with $F=th$,
$P=P_{\rm cap}$. The ball step needs Lemma D (all of (D1)–(D5)) for $(\tilde F,\varepsilon E)$ on balls centred at $\tilde c$. These
balls are shifted by $<\frac r8$, which changes the matching step (Step 4) only by constants. I have not checked
(D1)–(D5) for $(\tilde F,\varepsilon E)$. This is not needed for Theorem B: the octagon argument gives $N(g_n)\ge K$ directly.

---------------------------------------------------------------------------------------------------------------------------

## 4. Three-scale outlook [sketch; the numbers are numerical evaluations of heuristic formulas]

Scripts: `code_B/threescale_B.py` → `threescale_B.txt`, `code_B/tradeoff_B.py` → `tradeoff_B.txt`. All rates are exponential
rates in $n$; factors $e^{o(n)}$ are ignored; $\eta\to0$, so $\theta_a=\arcsin\mu'$.

### 4.1 Where extra ovals could come from
Outside the band ($\theta_c(m)<\theta<\pi-\theta_c(m)$, $\theta_c(n/2)=\frac\pi6$) and the cap grids ($\theta_a\le\theta\le\theta_1$ and
the mirror image), the nodal set of $g_n$ consists of arcs of meridians, not closed curves. Two regions are unused:
(i) the annulus $\theta_1<\theta<\frac\pi6$, where $Y$ is in its forbidden zone and $p\approx e^{-nS(\theta)}\gg2^{-n}$;
(ii) the polar sub-caps $\theta<\theta_a$, where $h$ is in its forbidden zone and $Z(th)$ consists of the $2m'$ half-meridians
$\cos m'\varphi=0$. (The edge strips of widths $n^{-1/2}$ and $\eta$ cost $O(n^{3/2})+O(\eta n^2)$ and are already in Theorem B.)

### 4.2 The annulus is blocked [sketch]
Let $k=\sum_\mu a_\mu p_n^\mu(\theta)\cos(\mu\varphi+\alpha_\mu)$ be any further term with $\sup_{\rm band}|k|\le\varepsilon2^{-n}n^{-C}$
(this is the sufficient condition under which the band count survives, and it is how $th$ is treated). Each Fourier
mode is bounded by the row supremum, $|a_\mu p_n^\mu(\theta)|\le\sup_\varphi|k(\theta,\cdot)|$. For $\mu>n/2$ the oscillatory zone of
$p_n^\mu$ lies inside the band and $|p_n^\mu|$ increases on $(0,\arcsin\frac\mu n)$; for $\mu\le n/2$, $\max_\theta|p_n^\mu|$ exceeds its
band maximum by at most a factor $n^{O(1)}$ (turning-point amplitude). Hence $|k|\le2^{-n}n^{O(1)}$ on $\theta\le\frac\pi6$, and
the same holds for $\nabla k$ with one more factor $n$. On $\theta_1+\delta<\theta<\frac\pi6$ one has $p\ge2^{-n}e^{c(\delta)n}$, so the
nodal set of $Y+(\text{all other terms})$ there lies within $e^{-c(\delta)n}$ of the meridians of $Y$ and is transversal to the
latitudes ($|\partial_\varphi Y|=mp$ on them): arcs, no closed curves. So the annulus contributes nothing unless band rows
near the band edge are given up. That trade (paper, remark `rem:tradeoff`) gains $3.6\cdot10^{-7}$ for $L=14$ and
$4.3\cdot10^{-7}$ for $L=13$ (optimum $s-\frac12=1.46\cdot10^{-4}$; `tradeoff_B.txt`) [numerical, heuristic as in the paper].

### 4.3 Sub-caps: the genuine three-scale construction
Add a fourth term $u\,k$, $k=p_n^{m''}(\theta)\cos m''\varphi$, $m''=\mu''n$, with $m'/m''$ **even**. At the $k$-crossings
$\varphi''_j=(2j+1)\pi/(2m'')$ one then has $\cos m'\varphi''_j=(-1)^{m'/(2m'')}$, and $p_h>0$ in its forbidden zone, so $th$ has
one sign at all $k$-crossings and resolves the $k$-grid. It changes sign at distance $\frac\pi{2m'}$ in $\varphi$, but the
octagons around the $k$-crossings can be taken exponentially small, because $|uk|\ge e^{\delta n}|th|$ in the bulk of the
sub-cap. Requirements:
- (a) at the innermost cap rows, $k=O(1)$ with varying sign, so $u\lesssim R(\theta_a)$, where $R$ is the cap resolver;
- (b) $uk$ must dominate $th\approx2^{-n}e^{-nS_{\mu'}(\theta)}$. Here $S_\mu(\theta)=\int_\theta^{\arcsin\mu}\sqrt{\mu^2/\sin^2v-1}\,dv$ is
  the forbidden-zone rate of $p_n^{\mu n}$, with $S_{1/2}=S$.

So the sub-cap is $\{\theta<\theta_2\}$ with $S_{\mu'}(\theta_2)=\frac1n\log\big(2^{-n}/R(\theta_a)\big)$. By the same count as for
$c_0$, it carries about $n^2\max_{\mu''}\frac{2\mu''}\pi G_{\mu''}(\theta_2)\approx0.1154\,\theta_2^2\,n^2$ ovals (both hemispheres), with the
optimum at $\mu''\approx0.395\,\theta_2$. As a check, $0.1154\,\theta_1^2=0.001087$, against $c_0(\mu^*)=0.001086$.

Everything depends on the resolver at the innermost cap rows:

| resolver $R$ at the inner cap rows | $\frac1n\log\frac{2^{-n}}{R(\theta_a)}$ | $\theta_2$, gain ($L=13$) | $\theta_2$, gain ($L=14$) |
|---|---|---|---|
| as in Theorem B: $\varepsilon E$ (odd $L$), $Y$ (even $L$) | $S(\theta_a)$, resp. $S(\theta_a)-\log2$ | $2.8\cdot10^{-15}$, $9\cdot10^{-31}$ | $2.4\cdot10^{-8}$, $7\cdot10^{-17}$ |
| **dedicated** $w=v\,p_n^{M}(\theta)\cos M\varphi$, $M=4m'$ | $S_{M/n}(\theta_a)$ | $3.49\cdot10^{-4}$, **$1.41\cdot10^{-8}$** | $3.25\cdot10^{-4}$, $1.22\cdot10^{-8}$ |
| dedicated, $M=6m'$, $8m'$ | $S_{M/n}(\theta_a)$ | gains $1.4\cdot10^{-12}$, $3\cdot10^{-17}$ | gains $1.2\cdot10^{-12}$, $3\cdot10^{-17}$ |
| reduced $w$, $M=2m'$ ($M/n<\sin\theta_1$) | $S(\theta_c(M))+S_{M/n}(\theta_a)$, $-\log2$ for even $L$ | $8.8\cdot10^{-12}$, $9\cdot10^{-24}$ | $1.6\cdot10^{-4}$, $2.8\cdot10^{-9}$ |

*The dedicated resolver.* Take $M=2k'm'$ with $M/n>\sin\theta_1$, so the whole cap lies in the forbidden zone of $p_n^M$ and
$p_n^M>0$ there, increasing towards the cap edge. Take $|v|\approx t\,n^{-C}$. Then:
- At every cap crossing $\cos M\varphi'_j=(-1)^{k'}$ and $\partial_\varphi w=0$, so $w$ has one sign at all cap crossings. Choose
  $\operatorname{sign}v$ so that this is the sign of the resolver of Theorem B: $+$ for odd $L$, $-$ for $L\equiv2$ (mod 4).
  For odd $L$, $w$ simply joins the resolver: $\tilde F=th+Y$ and the shifted crossings $\tilde c$ of §3 are unchanged, and
  $\tilde P=\varepsilon E+w>0$.
- $w$ changes sign only at distance $\frac\pi{2M}\gg r_c$ from the cap meridians.
- $|w|\le v\omega\ll\varepsilon2^{-n}$ in the band.
- $w\ll\sigma r^2$ in the diagonal estimates, and $|\nabla w|\lesssim nw$, so the (K3)-type condition $8\gamma^2\le\sigma\pi_0$ holds.

The smallest admissible $M$ is $4m'$ for $11\le L\le20$ and $2m'$ for $L\le10$ ($1/L<\sin\theta_1$ iff $L\ge11$).

*The reduced variant* ($M/n<\sin\theta_1$). Here $p_n^M$ oscillates on the outer cap rows $\theta>\theta_c(M)=\arcsin\frac Mn$. There
$w$ must stay below the resolver of Theorem B, which is $Y\approx e^{-nS}$ for even $L$ but only $\varepsilon E\approx2^{-n}e^{-nS}$ for
odd $L$. So the reduced variant pays only for even $L$ with $\theta_c(2m')$ close to $\theta_1$.

*All ratios* (totals $c_0+$ the best sub-cap gain, same script):

| $L$ | 10 | 11 | 12 | **13** | 14 | 15 | 16 |
|---|---|---|---|---|---|---|---|
| best design | ded. $2m'$ | ded. $4m'$ | red. $2m'$ | ded. $4m'$ | ded. $4m'$ | ded. $4m'$ | ded. $4m'$ |
| best gain | $2.7\cdot10^{-5}$ | $1.9\cdot10^{-8}$ | $5.0\cdot10^{-7}$ | $1.41\cdot10^{-8}$ | $1.22\cdot10^{-8}$ | $1.06\cdot10^{-8}$ | $9.4\cdot10^{-9}$ |
| $c_0+$ gain | 0.00103517 | 0.00105582 | 0.00107948 | **0.00108597** | 0.00108208 | 0.00107098 | 0.00105513 |

So $L=13$ stays best, and the heuristic three-scale constant is
$$c_N\ \gtrsim\ \tfrac14+c_0(\tfrac1{26})+1.4\cdot10^{-8}\approx0.2510859653 .$$
(Here $m'/m''\approx279$ must be even, e.g. $280$, so $n\in7280\,\mathbb N$. The sub-cap has $\approx5\cdot10^{-5}n$ rows of $\approx2.8\cdot10^{-4}n$ cells, and
the gain $1.4\cdot10^{-8}n^2$ exceeds the $n^{3/2}/(13\pi)$ edge loss of Theorem B only for $n\gtrsim3\cdot10^{12}$.)

*Further levels.* For small angles $S_\mu(\theta)\approx\mu F(\theta/\mu)$ with $F(y)=\operatorname{arccosh}\frac1y-\sqrt{1-y^2}$, so the sub-cap problem
is scale invariant. The next level, with a dedicated resolver $p_n^{4m''}$, has $\theta_3/\mu''=\theta_2/\mu'=0.0091$, so
$\theta_3\approx0.0036\,\theta_2$ and the gain is about $1.3\cdot10^{-5}$ times the previous one, about $2\cdot10^{-13}$. The nested
construction converges at once, to $+1.4\cdot10^{-8}$.

### 4.4 Verdict [sketch]
The best three-scale design found gains about $1.4\cdot10^{-8}$. That is $0.4\%$ of the ratio gain of §1
($3.88\cdot10^{-6}$) and $3\%$ of the band/cap trade-off ($4.3\cdot10^{-7}$). A proof would need:
- upper and lower forbidden-zone bounds (of the Lemma A$^*$ type) for $p_n^{m'}$ and $p_n^{4m'}$ of general order;
- an oscillation lemma (of the Lemma P type) for $p_n^{m''}$ in the sub-cap;
- a third crossing analysis with resolver $th$;
- size bookkeeping across four scales;
- $n\in7280\,\mathbb N$.

**Not noticeable; not attempted.** If one more constant digit is wanted, the band/cap trade-off of 4.2 ($4.3\cdot10^{-7}$)
is the larger and simpler target.

---------------------------------------------------------------------------------------------------------------------------

## 5. Openness re-check [sketch: literature search, not exhaustive]

Searches on 2026-12-09 (web: "spherical harmonics maximal number of nodal components lower bound improvement n^2/4 2026";
"arXiv 2026 spherical harmonic many nodal domains ovals construction Eremenko Jakobson Nadirashvili improvement"), on top of
the arXiv and web checks of `NOTE.md` §0 (2026-12-08). Found:
- Eremenko–Jakobson–Nadirashvili, *On nodal sets and nodal domains on $S^2$ and $\mathbb R^2$* (Ann. Inst. Fourier 2007):
  $\sim n^2/4$ ovals; upper bounds via Courant/Karpushkin and Pleijel ($\approx0.69n^2$); "it seems difficult to determine the
  largest possible number of components".
- Leydold (1993/96) and Bérard–Helffer (arXiv:1407.5564): Leydold's conjecture on $\max D$, proved only for $n\le6$.
- Chanillo–Logunov–Malinnikova–Mangoubi (J. Differential Geom. 126 (2024)): a local Courant bound, unrelated to the
  global maximum.
- arXiv:2609.10775: the "ovals problem" for curves (a curvature Schrödinger operator), unrelated.
- arXiv:2501.06352: prescribed nodal sets for non-round metrics, unrelated.

No improvement of $c_N\ge\frac14$ by others, and no determination of $c_N$, was found. **N089 is still open.**
$c_N\in[\frac14+c_0(\frac1{26}),\,0.6917-\delta]$, where the lower bound is this file (unpublished) and improves the paper
draft's $\frac14+c_0(\frac1{28})$; the upper bound is from the literature (`NOTE.md` §0).

---------------------------------------------------------------------------------------------------------------------------

## Claims ledger

| # | claim | where | tag |
|---|---|---|---|
| 1 | All cells of one sign of a cap grid become ovals iff the resolver has one sign at all crossings of that cap; at most half the cells can be ovals | §1.1 | [proved] |
| 2 | Non-integer $L$: the resolver takes both signs in every row (pattern claim), so no full checkerboard | §1.2 | [proved] |
| 3 | $L\equiv0$ (mod 4) is admissible with resolver $+Y$ ($p\ge2\varepsilon\sin^n\theta$ on the cap) | §1.2 | [sketch] |
| 4 | Odd $L$: $Y=h=0$ on the cap meridians, $\varepsilon E=+\varepsilon\sin^n\vartheta$ at all cap crossings, in both caps | §1.2, Lemma M | [proved] |
| 5 | $c_0(\frac1{26})=0.001085951282731206816640896\pm10^{-27}$; $L=13$ is the best integer ratio; $c_0(\frac1{26})-c_0(\frac1{28})>3.879\cdot10^{-6}$ | §1.3, `certify_B.txt` [1] | [computer-assisted, rigorous] |
| 6 | Real supremum $\mu^*=1/26.155\ldots$, $c_0(\mu^*)-c_0(\frac1{26})=3.15\cdot10^{-8}$; the 50-digit table | §1.3, `ratios.txt` | [numerical] |
| 7 | Band part (a) of Lemma T is independent of $\mu'$; Lemma P$^*$ holds for odd $m$ | §2 | [proved] |
| 8 | The paper's cap gradient bound (K3)/(C4) fails for odd $L$ at the unshifted crossings (by $10^{776}$ at $n=1014$) | §2, §3.8 | [failed] (numerical, `spot_L13.txt`) |
| 9 | Lemma D3 ($\vert p''\vert\le(n/\sin\theta)^2p$, $\vert p'''\vert\le(n/\sin\theta)^3p$ on $(0,0.1]$) | §3.1 | [proved] |
| 10 | Lemma M, Lemma SC, Lemma CD (a)–(c), Lemma 5.1′ (diagonal estimate with $Mr\le\sigma/10$) | §3.3–3.4 | [proved] |
| 11 | Proposition B: shifted octagons, ovals = cells with $th<0$ (north), $(-1)^{m'}th<0$ (south) | §3.5–3.6 | [proved] |
| 12 | Southern cap $g\circ\iota=(-1)^{m'}(Y+th)+\varepsilon E$; band count for $m$ odd; the count $N\ge m(m-1)+2m'(\rho_n-1)^+$ | §3.6 | [proved] |
| 13 | Monotonicity in $n$ of all condition ratios | §3.7 | [proved] |
| 14 | (C0′)–(C10) at $(1014,0.005)$, $(2158,0.0025)$, $(2340,0.002)$, $(6396,0.001)$; $\rho^-_{2158}(0.0025)=14.107>14$ (72 checks) | §3.7, `certify_B.txt` | [computer-assisted, rigorous] |
| 15 | **Theorem B**: $c_N\ge\frac14+c_0(\frac1{26})=0.2510859512827\ldots$; $N_0(0.005)=1014$, $N_0(0.002)=2340$, $N_0(0.001)=6396$; for $n\in26\mathbb N$, $n\ge2158$: $N(g_n)\ge k(k+1)+\frac n{13}$, and a nonsingular $g$ with $D\ge k^2+k+1+\frac n{13}$ | §3.0 | [proved] + [computer-assisted, rigorous] |
| 16 | $N_0(0.01)=1014$, $N_0(0.003)=1326$, $N_0(0.0015)=3536$; failure at $N_0-26$; $n=2132$ fails on the $\eta$-grid | §3.0, §3.7, `scan_L13.txt` | [numerical] |
| 17 | $L=14$ gives more components than $L=13$ below $n\approx10^5$–$2\cdot10^5$ | §3.0, `compare_B.txt` | [numerical] |
| 18 | At $n=1014$: shift $4.335\cdot10^{-141}=-13p/(tp_h')$; saddle at $\tilde c$ with $g=\varepsilon E(\tilde c)>0$; $g>0$ on the shifted diagonal | §3.8, `spot_L13.txt` | [numerical] |
| 19 | Tube version of Lemma T(b) for odd $L$ | §3.9 | [sketch] |
| 20 | Annulus barrier: band-safe terms are $\le2^{-n}n^{O(1)}$ on $\theta\le\frac\pi6$, so no closed curves in $\theta_1+\delta<\theta<\frac\pi6$ | §4.2 | [sketch] |
| 21 | Band/cap trade-off for $L=13$: $+4.3\cdot10^{-7}$ | §4.2, `tradeoff_B.txt` | [numerical] (heuristic formula) |
| 22 | Three-scale construction: best gain $\approx1.4\cdot10^{-8}$ (dedicated resolver $p_n^{4m'}$, $L=13$); $\le10^{-16}$ without a dedicated resolver; $L=13$ stays best; further levels $\approx2\cdot10^{-13}$ | §4.3, `threescale_B.txt` | [sketch] (numbers [numerical]) |
| 23 | N089 still open; no improvement of $\frac14$ by others found | §5 | [sketch] (literature search, not exhaustive) |
