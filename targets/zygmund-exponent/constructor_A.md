STATUS (2026-12-08 03:26 UTC, constructor A): full pass written (§§0–8); numerics §7 done; self-audit done (citations to N93
re-checked line by line); not yet audited (AUDIT.md). Open: (ML1)–(ML3), β<2 for general E.

# Constructor A — zygmund-exponent (N133 / P005-Q4): optimal exponent $\beta^*$ in Nazarov's quantitative Zygmund theorem

Curated by Paata Ivanisvili

Mechanism assigned: budget analysis of Nazarov's proof of Theorem 3.6 and the analogue of the N080 "dimension lemma"; look for
a dimension/counting/trace improvement or isolate the missing lemma.

**Summary.**
- (A1) [proved, bookkeeping] Budget: N93's proof gives $C(E,\Lambda)\le\exp\{B'R^2\mu^{-2}\log(BR/\mu)\}$, and
  $2=1$ (bad-subspace dimension $n\asymp R/\mu$ in the Turán exponent) $+\,1$ (gain $\mu/(4n)$ per step, so $\asymp n$ steps per doubling).
- (A2) [proved, elementary] $\beta^*\ge1$ already for Sidon spectra ($R=1$) and arcs: $D_1(m)\ge\exp(c_1/m)$, $c_1=\frac2{3\pi e^2}$; one infinite
  Sidon set works for a sequence of arcs. Self-contained (Erdős–Turán blocks + vanishing to high order).
- (A3) [conditional on (N93-P), the case $M\tau>1$ of N93's periodic Corollary 3.5, see §3] **One-step bound:** $C(E,\Lambda)\le(A''n^2/(\tau\mu))^{2n}(1+\frac{4(n+1)}\mu)$,
  $n=[8R/\mu]$, for any $\tau\le1$ with $(C_\tau)$. Consequences:
  - arcs: $\log C\lesssim\frac R\mu\log\frac R\mu$;
  - unions of $K$ arcs: $\log C(E,\Lambda)\le\frac{32R}\mu\log\frac{A_1R^3K}{\mu^5}+\log\frac{A_1R}{\mu^2}$, exponentially better in $K$ than
    the longest-arc bound;
  - **spectra in an interval of length $N$: $\log C(E,\Lambda)\le\frac{32R}\mu\log\frac{A_1R^3N}{\mu^5}+\log\frac{A_1R}{\mu^2}$ for every
    measurable $E$**, i.e. exponent 1 up to $\log N$, uniformly in $\Lambda\in\mathcal Z_R\cap[a,a+N]$;
  - structural consequence: any configuration with $\log C\ge\mu^{-\beta}$, $\beta>1$, needs spectral span
    $\ge\exp(c\mu^{1-\beta}/R)$, a set $E$ with no "thick" half at scales $\ge\exp(-c\mu^{1-\beta}/R)$, and $(C_\tau)$-scale
    $\tau_E\le\exp(-c\mu^{1-\beta}/R)$.
- (A4) [proved] **Dimension obstruction:** for Sidon spectra and arcs, $T_E$ has $\ge\frac1{24\pi e\,\mu}$ eigenvalues $\le\mu\,p4^{1-p}$
  ($\le\mu/4$), against N93's $\dim V_E\le4R/\mu$. So the N080 mechanism (shrink the bad subspace) is unavailable; this holds for every
  threshold $\ge e^{-c/\mu}$.
- (A5) [proved parts + heuristic] **Scale-crossing obstruction:** the factor $M^n$ of N93 Lemma 3.2 is sharp up to one power of $M$ (Chebyshev). Multi-scale
  "Swiss cheese" sets ($\asymp n$ levels of holes of density $\frac1{n+1}$ at well-separated scales) have $\tau_E\le d_L/(n+1)$. On them the
  one-step bound, the $K$-arc bound and (heuristically) Nazarov's iteration all give exactly $\exp(\Theta(n^2\log\frac n\mu))$.
- (A6) Missing lemma. (ML1) doubling: $D_R(\mu)\le e^{AR\mu^{-1}\log(AR/\mu)}D_R((1+c)\mu)$ implies $\beta^*=1$ [implication proved].
  (ML2) gain $\mu/n^{\alpha}$ per step implies $\beta^*\le1+\alpha$ [proved]. (ML3) the Swiss-cheese case, a necessary special case of
  $\beta^*<2$ [open]. No $\beta<2$ for all $E$ was obtained [open].

---------------------------------------------------------------------------------------------------------------------------

## 0. Notation and conventions
$\mathbb T=\mathbb R/\mathbb Z$, $\mu$ = Lebesgue measure, $e_r(x)=e^{2\pi irx}$, $L^2_\Lambda$, $T_E$, $C(E,\Lambda)=1/\min\sigma(T_E)$,
$R=R(\Lambda)$, $\mathcal Z_R$, $D_R(m)$ as in NOTE §2. N93 = Nazarov's draft (`data/pdf/arch_paper.tex`, line numbers "l."),
N95 = the 1995 preprint. For $E$ with $\mu=\mu(E)\le\frac{4R}{4R+1}$ put $n=n_R(\mu)=[8R/\mu]$ ($\ge8$),
$E_t=\bigcap_{k=0}^n(E-kt)$ (N93 writes $e^{-2\pi ikt}E$), and
$$(C_\tau):\quad\mu(E_t)\ge\tfrac12\mu(E)\ \ \forall t\in(0,\tau),\qquad \tau_E=\sup\{\tau\in(0,1]:(C_\tau)\text{ holds}\}.$$
$\tau_E>0$ always: $\mu(E\setminus E_t)\le\sum_{k=1}^n\mu(E\setminus(E-kt))\to0$ as $t\to0$ (continuity of translation in $L^1$), and
$(C_{\tau_E})$ holds (the condition for all $\tau<\tau_E$ gives it for all $t<\tau_E$). $A,A',A'',B,\dots$ are absolute constants from N93
(their values are irrelevant for exponents). $C(E,N+\Lambda)=C(E,\Lambda)$ (multiplication by $e_N$), and $C(E,\Lambda)\le C(E',\Lambda)$ if
$E'\subset E$; $C(E,\Lambda)\ge C(E,\Lambda')$ if $\Lambda'\subset\Lambda$.

## 1. Where the exponent 2 comes from (A1) [proved: bookkeeping of N93 l. 3907–4262]

N93's proof (re-read line by line; structure in NOTE §3.1) has three ingredients per step, for a current set $E$ of measure $\mu$:

1. **Bad subspace (uses (3.1)).** $\|Q_E\|_{HS}^2\le R\mu(1-\mu)$, so outside a subspace of dimension
   $n(E)=[4R(1-\mu)/\mu]$ one has $\|g\|^2\le\frac2\mu\int_E|g|^2$ (l. 3996–4011). With $(C_\tau)$, $n(E_t)\le n=[8R/\mu]$ and
   $f\in EP^n_{\rm loc}(\tau,\kappa)$, $\kappa^2=\frac{4(n+1)}\mu\int_E|f|^2$ (l. 4024–4073).
2. **Turán step.** Corollary 3.5′ (l. 3889–3900): with $\nu=\mu((\mathbb T\setminus E)\setminus((\mathbb T\setminus E)+n\tau))$, the set grows by
   $\ge\nu/2$ at cost $(A'''n^3/\nu^2)^{2n}(1+\frac{4(n+1)}\mu)$.
3. **Choice of $\tau$.** The union bound (l. 4096–4107) forces $\nu=\frac\mu{2n}$ (l. 4108–4130).

Hence one step gains $\frac\mu{4n}\ge\frac{\mu^2}{32R}$ at cost $W(\mu)=(4A'''n^5/\mu^2)^{2n}(1+\frac{4(n+1)}\mu)\le(BR/\mu)^{120R/\mu}$
(l. 4132–4160). With $\psi=\log C$: $\psi(\mu)-\psi(\mu+\frac{\mu^2}{32R})\le120\frac R\mu\log\frac{BR}\mu$. The difference lemma
(l. 4190–4211, applied with $P=2^4$ since $d(\mu)\le\mu$) gives
$$\psi(\mu)\le\sup_{[\mu_*,1)}\psi+16\int_\mu^1 3840\frac{R^2}{x^3}\log\frac{BR}x\,dx\le\log\frac{8R+2}{4R}+30720\frac{R^2}{\mu^2}\log\frac{BR}\mu ,$$
so $C(E,\Lambda)\le\exp\{B'R^2\mu^{-2}\log(BR/\mu)\}$ (B′ absolute). Exponent count:
$$\log C\ \approx\ \underbrace{n\log\tfrac n\mu}_{\text{cost per step}}\times\underbrace{\tfrac{\mu}{\mu/(4n)}}_{\text{steps per doubling}}\ \asymp\ n^2\log\tfrac1\mu,
\qquad n\asymp\tfrac R\mu .$$
The geometric sum over doublings costs only a constant factor. **To get $\beta<2$ one must either lower $n$ (impossible, §4) or raise the
gain per step above $\mu/n^{1-\delta}$ (§6), or cross scales more cheaply (§5).** N93 states this himself (l. 4087–4095, quoted in NOTE §1).
Comparison with N080 ($6=2+2+1+1$, $n\asymp\log^2$): there, the dimension was not sharp; here it is.

## 2. Lower bound: $\beta^*\ge1$ for Sidon spectra on arcs (A2) [proved, elementary]

**Lemma 2.1 (Erdős–Turán).** For an odd prime $p$, $S_p=\{2pk+(k^2\bmod p):0\le k\le p-1\}\subset[0,2p^2)$ is a Sidon set
($N_{S_p}(r)\le1$ for $r\ne0$), $|S_p|=p$, and consecutive elements differ by $\ge p+1$.
*Proof.* Write $s_i=2pk_i+q_i$, $q_i\equiv k_i^2$, $0\le q_i<p$. If $s_1-s_2=s_3-s_4$ then
$2p(k_1-k_2-k_3+k_4)=q_2+q_3-q_1-q_4\in(-2p,2p)$, so $k_1+k_4=k_2+k_3=:\sigma$ and $q_1+q_4=q_2+q_3$, whence
$k_1^2+k_4^2\equiv k_2^2+k_3^2$ and $k_1k_4\equiv k_2k_3\pmod p$. Thus $\{k_1,k_4\}$ and $\{k_2,k_3\}$ are the root multisets of
$z^2-\sigma z+k_1k_4$ over $\mathbb F_p$, hence equal (all $k_i\in[0,p-1]$). Either $(k_1,k_4)=(k_2,k_3)$, i.e. $s_1=s_2$ (difference 0),
or $(k_1,k_4)=(k_3,k_2)$, i.e. the same pair. Gaps: $2p+q_{k+1}-q_k\ge2p-(p-1)$. ∎

**Lemma 2.2 (vanishing to high order).** Let $W\subset[a-H,a+H]\cap\mathbb Z$, $|W|=k\ge2$, $x_0\in\mathbb R$. There is
$f\in L^2_W$, $\|f\|_2=1$, with $|f(x)|\le\sqrt k\,(2\pi H|x-x_0|)^{k-1}/(k-1)!\le\sqrt k\,(2\pi eH|x-x_0|/(k-1))^{k-1}$ for all real $x$.
*Proof.* Choose a unit $c\in\mathbb C^W$ with $\sum_wc_w(w-a)^je^{2\pi iwx_0}=0$ for $j=0,\dots,k-2$ ($k-1$ equations, $k$ unknowns).
For $f=\sum c_we_w$ and $h(x)=e^{-2\pi iax}f(x)$: $h^{(j)}(x_0)=(2\pi i)^je^{-2\pi iax_0}\sum_wc_w(w-a)^je^{2\pi iwx_0}=0$ ($j\le k-2$) and
$|h^{(k-1)}|\le(2\pi H)^{k-1}\sum|c_w|\le(2\pi H)^{k-1}\sqrt k$. Taylor's formula with integral remainder and $(k-1)!\ge((k-1)/e)^{k-1}$. ∎

**Proposition 2.3.** (i) For every prime $p\ge3$ and the arc $J_p=[-\ell_p/2,\ell_p/2]$, $\ell_p=\frac2{3\pi e^2p}$:
$C(J_p,S_p)\ge\frac{3\pi}2e^{2p}\ge\exp\{\frac4{3\pi e^2\,\mu(J_p)}\}$. (ii) $D_1(m)\ge\exp(c_1/m)$ for $0<m\le\frac1{9\pi e^2}$, $c_1=\frac2{3\pi e^2}$.
In particular $\beta^*_1\ge1$, and $\beta^*_{\rm arc}\ge1$ already for $R=1$.
*Proof.* (i) Lemma 2.2 with $W=S_p$, $a=H=p^2$, $k=p$, $x_0=0$; for $p\ge3$, $\frac{p^2}{p-1}\le\frac32p$, so on $J_p$
$|f|\le\sqrt p(3\pi ep|x|)^{p-1}\le\sqrt pe^{-(p-1)}$; $\int_{J_p}|f|^2\le\ell_ppe^{-2(p-1)}=\frac2{3\pi e^2}e^{-2(p-1)}$. (ii) By Bertrand pick a prime
$p\in(\frac1{3\pi e^2m},\frac2{3\pi e^2m}]$ (then $p>3$ because $\frac1{3\pi e^2m}\ge3$); then $\ell_p\ge m$ and
$D_1(m)\ge C(J_p,S_p)\ge e^{2p}\ge e^{c_1/m}$. ∎

**Lemma 2.4 (one infinite Sidon set).** Define inductively $X_1=0$; $p_l$ = a prime $>\max(2X_l+1,p_{l-1})$; $B_l=5p_l^2+S_{p_l}$;
$X_{l+1}=\max B_l$; $\Lambda_\infty=\bigcup_lB_l$. Then $R(\Lambda_\infty)=1$ and $C(J_{p_l},\Lambda_\infty)\ge\exp\{\frac4{3\pi e^2\mu(J_{p_l})}\}$.
*Proof.* Let $r>0$, $x-y=r$, $x\in B_l$, $y\in B_{l'}$, so $l\ge l'$. If $l=l'$: $r\in[p_l+1,2p_l^2)$. If $l>l'$: $y\le X_l<p_l/2$, so
$r\in[5p_l^2-X_l,7p_l^2)\subset(4p_l^2,7p_l^2)$. Since $p_{l+1}>2X_{l+1}\ge10p_l^2$, the intervals $[p_l+1,2p_l^2)$, $(4p_l^2,7p_l^2)$,
$[p_{l+1}+1,\dots)$ are disjoint and increasing; so $r$ determines $l$ and the type. Type $l=l'$: unique by Lemma 2.1. Type $l>l'$: two
representations $(x,y)\neq(x',y')$ would give $0<|x-x'|=|y-y'|\le X_l<p_l+1$, against the gap bound. The last claim follows from
Proposition 2.3 since $L^2_{B_l}\subset L^2_{\Lambda_\infty}$ and $C(E,N+S)=C(E,S)$. ∎

*Remarks.* (a) This replaces N93's random set and Mandelbrojt's theorem by an explicit argument, with exponent exactly 1 (not
$1-\varepsilon$) and $R=1$. (b) The mechanism: a block of $k$ frequencies of span $\asymp k^2$ (the Zygmund maximum) supports
$k-1$ vanishing conditions at a point. An arc of length $\asymp1/k$ then carries smallness $e^{-ck}$. (c) Combined with Mandelbrojt
(NOTE §3.2), $\beta^*_{\rm arc}=1$.

## 3. The one-step bound and its consequences (A3)

**Theorem A.** Let $\Lambda\in\mathcal Z_R$ and $E\subset\mathbb T$ with $0<\mu=\mu(E)\le\frac{4R}{4R+1}$, $n=[8R/\mu]$, and let
$\tau\in(0,1]$ satisfy $(C_\tau)$. Then for every $f\in L^2_\Lambda$
$$\|f\|_2^2\le\Bigl(\frac{A''n^2}{\tau\mu}\Bigr)^{2n}\Bigl(1+\frac{4(n+1)}\mu\Bigr)\int_E|f|^2 .$$
[conditional on (N93-P) below; $A''$ is N93's absolute constant.] Equivalently
$\log C(E,\Lambda)\le2n\log\frac{A''n^2}{\tau_E\mu}+\log(1+\frac{4(n+1)}\mu)$.

**(N93-P)** (N93 l. 3795–3876, in the proof of the periodic Corollary 3.5; derived there from Lemmas 3.1–3.3 via inequality (**),
l. 3580–3591). Let $\tilde E\subset\mathbb T$, $0<\mu(\tilde E)<1$, $\tau\le1$, $f\in EP^n_{\rm loc}(\tau,\kappa)$ (1-periodic), and
$\int_{\mathbb T\setminus\tilde E}|f|^2\le\tilde\kappa^2$. With $M'=1/\tau$ and $\gamma'=\mu(\mathbb T\setminus\tilde E)$, each period is a white interval and
$\int_0^1|f|^2\le(A''n^2M'/\gamma')^{2n}(\tilde\kappa^2+\kappa^2)$. This is stated verbatim at l. 3862–3866 ("Inequality (**) takes the form …").
N93 only uses it inside Corollary 3.5 and does not state it as a numbered result, so we tag dependence on it explicitly.

*Proof.* (1) Shift step (N93 l. 4024–4073), verbatim in our notation. Put $\tilde\kappa^2=\int_E|f|^2$. For $t\in(0,\tau)$ and
$k\le n$: $\int_{E_t}|f(\cdot+kt)|^2\le\int_E|f|^2$ since $E_t+kt\subset E$. By $(C_\tau)$, $n(E_t)=[4R(1-\mu(E_t))/\mu(E_t)]\le[8R/\mu]=n$,
so some unit $(a_k)$ makes $g=\sum_ka_kf(\cdot+kt)\perp V_{E_t}$ (it is in $L^2_\Lambda$, a translation-invariant space). By N93 ($*$)
for $E_t$: $\|g\|^2\le\frac2{\mu(E_t)}\int_{E_t}|g|^2\le\frac4\mu(n+1)\tilde\kappa^2=:\kappa^2$ (Cauchy–Schwarz). So
$f\in EP^n_{\rm loc}(\tau,\kappa)$, viewed as a 1-periodic function on $\mathbb R$.
(2) N93 §§3.1–3.2 hold in the periodic setting for $\tau\le1$ (l. 3795–3826: "The arguments in §§3.1 and 3.2 will need no
correction…"). They give an essential spectrum $\lambda_1,\dots,\lambda_n\in\mathbb R$ and $\Phi$ with $\|\Phi\|_{L^2(0,1)}\le\{200(n+1)\}^{2n}\kappa$
such that on every interval $J$ of length $\le M\tau$ ($M\ge1$), $|f-p^{(J)}|\le M^n\Phi$ for an exponential polynomial $p^{(J)}$ with
spectrum $\{\lambda_j\}$.
(3) Apply (N93-P) with $\tilde E=\mathbb T\setminus E$, $M'=1/\tau\ge1$, $\gamma'=\mu(E)=\mu$: the single period $J=[0,1)$ is white, and
$\int_0^1|f|^2\le(A''n^2/(\tau\mu))^{2n}(\tilde\kappa^2+\kappa^2)=(A''n^2/(\tau\mu))^{2n}(1+\frac{4(n+1)}\mu)\int_E|f|^2$. ∎

(The point is to use the case $M\tau>1$ of N93's periodic Corollary 3.5 at the first step, with an arbitrary admissible $\tau$, instead
of iterating. N93 states the case but never uses it this way.)

**Corollary A1 (arcs).** If $E$ is an arc, $\mu\le\frac{4R}{4R+1}$: $E_t$ is an arc of length $\mu-nt$, so $\tau_E\ge\frac\mu{2n}$ and
$\log C(E,\Lambda)\le\frac{16R}\mu\log\frac{1024A''R^3}{\mu^5}+\log(1+\frac{36R}{\mu^2})$. [conditional on (N93-P)] Mandelbrojt gives
$\exp(\mathrm{const}/\mu)$ without the log (NOTE §3.2). With §2, $\beta^*_{\rm arc}=1$.

**Corollary A2 (arcs of length $\ge\ell$).** If $E$ is a disjoint union of arcs $I_i=[a_i,b_i]$ each of length $\ge\ell$ and
$\mu\le\frac{4R}{4R+1}$, then $\tau_E\ge\frac\ell{2n}$ and
$$C(E,\Lambda)\le\Bigl(\frac{2A''n^3}{\ell\mu}\Bigr)^{2n}\Bigl(1+\frac{4(n+1)}\mu\Bigr),\qquad
\log C(E,\Lambda)\le\frac{16R}\mu\log\frac{1024A''R^3}{\mu^4\ell}+\log\Bigl(1+\frac{36R}{\mu^2}\Bigr).$$
*Proof.* If $nt\le\ell/2$ and $x\in I_i$ with $x\le b_i-nt$ then $x+kt\in I_i$ for all $k\le n$, so
$E\setminus E_t\subset\bigcup_i(b_i-nt,b_i]$, of measure $\le\#\{i\}\,nt\le\frac\mu\ell nt\le\frac\mu2$. Apply Theorem A with $\tau=\frac\ell{2n}\le1$. ∎

**Corollary A3 ($K$ arcs).** If $E$ is a union of at most $K$ arcs, $\mu=\mu(E)$, then
$$\log C(E,\Lambda)\le\frac{32R}\mu\log\frac{A_1R^3K}{\mu^5}+\log\frac{A_1R}{\mu^2}\qquad(A_1\text{ absolute}).$$
*Proof.* Let $E'$ be the union of the arcs of $E$ of length $\ge\frac\mu{2K}$. Then $\mu(E\setminus E')<\frac\mu2$, so $\mu'=\mu(E')>\frac\mu2$, and
$C(E,\Lambda)\le C(E',\Lambda)$. If $\mu'>\frac{4R}{4R+1}$, $C(E')\le\frac2{\mu'}$ (N93 ($*$) with $V_{E'}=0$). Otherwise apply Corollary A2 to $E'$
with $\ell=\frac\mu{2K}$, $\mu'\ge\frac\mu2$, $n'=[8R/\mu']\le16R/\mu$. ∎

Compare: the longest arc has length $\ge\mu/K$, giving only $\log C\lesssim\frac{RK}\mu\log\frac{RK}\mu$. Corollary A3 is exponentially better in $K$.

**Corollary A4 (spectra of bounded span).** If $\Lambda\in\mathcal Z_R$ and $\Lambda\subset[a,a+N]$ ($N\ge1$), then for every measurable $E$,
$\mu(E)=\mu>0$:
$$\log C(E,\Lambda)\le\frac{32R}\mu\log\frac{A_1R^3N}{\mu^5}+\log\frac{A_1R}{\mu^2}.$$
*Proof.* $\sup_{\mu(E)\ge m}C(E,\Lambda)=\sup_{f\ne0}\|f\|^2/\inf_{\mu(E)\ge m}\int_E|f|^2$. For fixed $f$, $P=|f|^2$ is a real trigonometric
polynomial with spectrum in $\Lambda-\Lambda\subset[-N,N]$. If $P\equiv s$ is constant then $\int_E|f|^2=s\mu(E)\ge m\|f\|^2$. Otherwise the
infimum is attained at a sublevel set $F=\{P\le s\}$ with $\mu(F)=m$ (bathtub; level sets of a nonconstant trigonometric polynomial are
finite). $P-s\not\equiv0$ has at most $2N$ zeros on $\mathbb T$ ($e_N(P-s)$ is an algebraic polynomial of degree $\le2N$ in $e^{2\pi ix}$), so
$F$ is a union of at most $N$ arcs up to a finite set. Hence $\|f\|^2/\int_F|f|^2\le C(F,\Lambda)$; apply Corollary A3 with $K=N$. ∎

*Remarks.* (a) Compare: Turán alone ($|\Lambda|\le1+\sqrt{2RN}$ terms; N93 Thm 1.5 / Lemma 3.3) gives $\log C\lesssim\sqrt{RN}\log\frac1\mu$; N93
gives $\frac{R^2}{\mu^2}\log\frac R\mu$. Corollary A4 beats both when $\log N\ll1/\mu\ll\sqrt N$. It is sharp up to the logarithm for
$\Lambda=S_p$ ($N=2p^2$, Proposition 2.3). (b) Uniformity is the point: for one fixed finite $\Lambda$, Turán already gives a polynomial
bound. Corollary A4 says that the restricted extremal function $\sup\{C(E,\Lambda):\Lambda\in\mathcal Z_R,\ \Lambda\subset[a,a+N(\mu)],\ \mu(E)\ge\mu\}$
has exponent 1 if $\log N(\mu)=\mu^{-o(1)}$, and exponent $\le1+\alpha$ if $\log N(\mu)\le\mu^{-\alpha}$. (c) Novelty: not stated in N93, N95,
or Sartori 2023 (literature check pending).

**Corollary A5 (structure of hypothetical near-extremizers).** Let $\beta>1$, $\Lambda\in\mathcal Z_R$, $\mu(E)=\mu$ small, $0\ne f\in L^2_\Lambda$
with $\|f\|^2\ge\exp(\mu^{-\beta})\int_E|f|^2$. Then, with $c=1/(64R)$ and $\mu\le\mu_0(R,\beta)$:
(i) spec$\,f$ is not contained in any interval of length $N$ with $\log N\le c\mu^{1-\beta}$;
(ii) $E$ has no subset of measure $\ge\mu/2$ that is a union of arcs of length $\ge\ell$ with $\log\frac1\ell\le c\mu^{1-\beta}$; in particular
$E$ is not a union of $\le\exp(c\mu^{1-\beta})$ arcs;
(iii) $\tau_E\le\exp(-c\mu^{1-\beta})$.
*Proof.* (i) Apply Corollary A4 to $\Lambda\cap[a,a+N]$. (ii) Corollaries A2/A3 for the subset (then $C(E)\le C(\text{subset})$). (iii) Theorem A.
In each case the bound is $\le\exp(\frac{32R}\mu\cdot c\mu^{1-\beta}(1+o(1)))<\exp(\mu^{-\beta})$ for small $\mu$. ∎
[conditional on (N93-P)] So any example with $\beta^*>1$, and any obstruction to $\beta^*<2$, lives on sets with structure at
scales $\le\exp(-c\mu^{1-\beta})$ and on spectra of super-exponential span. N93's random/Mandelbrojt example (arcs) cannot be pushed past
exponent 1.

## 4. The dimension route is closed (A4) [proved, elementary]

N080 went from $6$ to $4$ by showing the bad subspace (spectral subspace of $T_E$ for $[0,\mu/2)$) has dimension $O(\log\frac2\mu)$
rather than the HS count $O(\log^2)$. The analogue here would be $\dim<\!\!<R/\mu$. It is false.

**Proposition 4.1.** For a prime $p\ge3$, let $J$ be an arc of length $\mu=\frac1{12\pi ep}$. Then $T_J$ on $L^2_{S_p}$ (and on
$L^2_{\Lambda}$ for any $\Lambda\supset S_p+N$, e.g. $\Lambda_\infty$ of Lemma 2.4, with $J=J'$ of length $\frac1{12\pi ep_l}$) has at least
$\lceil p/2\rceil\ge\frac1{24\pi e\mu}$ eigenvalues $\le\mu\,p\,4^{1-p}\ (\le\mu/4)$, counted with multiplicity.
*Proof.* Let $m=\lfloor p/2\rfloor\ge1$ and $V=\{f\in L^2_{S_p}:h^{(j)}(0)=0,\ j<m\}$, $h=e_{-p^2}f$. Then $\dim V\ge p-m\ge\lceil p/2\rceil$.
As in Lemma 2.2, $|f(x)|\le\sqrt p(2\pi p^2|x|)^m/m!\,\|f\|\le\sqrt p(2\pi ep^2|x|/m)^m\|f\|\le\sqrt p(6\pi ep|x|)^m\|f\|$ (as $m\ge\frac{p-1}2\ge\frac p3$).
On $J=[-\mu/2,\mu/2]$, $6\pi ep|x|\le\frac14$, so $\int_J|f|^2\le\mu p16^{-m}\|f\|^2\le\mu p4^{1-p}\|f\|^2\le\frac\mu4\|f\|^2$ ($p\le4^{p-2}$ for $p\ge3$).
Min–max gives the eigenvalue count; for $\Lambda\supset S_p+N$ use $e_NV\subset L^2_\Lambda$. ∎

Consequences. (a) N93's $\dim V_E\le4R/\mu$ is sharp up to the absolute factor $96\pi e$, already for $R=1$ and arcs. (b) Lowering the
threshold to any $\eta\mu$ with $\eta\ge p4^{1-p}=e^{-\Omega(1/\mu)}$ does not help: the count stays $\ge c/\mu$. (c) Hence trace,
Hanson–Wright, or $\Lambda(p)$ counting cannot beat $n\asymp1/\mu$ for the whole class. For $S_p$, the $\Lambda(q)$ constant of $DS_p$
($p(p-1)$ elements in $[-2p^2,2p^2]$) is $\gtrsim p^{1-2/q}$, consistent with N95. (d) A second, softer example with $R\le2$:
$\Lambda=\bigcup_{j\le J}\{N_j,N_j+j\}$, $N_j$ super-lacunary, $J=c/\mu$. It has $\asymp1/\mu$ eigenvalues $\asymp c^2\mu$ on an arc; there $C$ is
only polynomial, so a large bad subspace does not by itself mean a large $C$ [heuristic computation, not used]. **So the whole gap $1\to2$
lies in the number of steps (the gain per step), as N93 l. 4087–4095 says.**

## 5. Scale crossing and multi-scale sets (A5)

**5.1 The $M^n$ loss is sharp [proved, classical].** N93 Lemma 3.2 transports the EP approximation from scale $\tau$ to $M\tau$ at cost
$M^{n}$, where N93's exponential polynomials have $n$ frequencies $\lambda_1,\dots,\lambda_n$. The Chebyshev polynomial $T_{n-1}$ is a
locally uniform limit of such exponential polynomials (frequencies $\to0$, divided differences). It has $\sup_{[-1,1]}|T_{n-1}|=1$ and
$T_{n-1}(M)\ge\frac12M^{n-1}$ for $M\ge1$. So the loss $(cM)^{n-1}$ is intrinsic to "EP approximation with $n$ frequencies at one scale". Hence [heuristic]: any argument
that moves smallness through EP$^n_{\rm loc}$ approximations, one scale at a time, pays $\gtrsim n$ per unit of $\log(\text{scale})$
crossed. For N93's iteration this is $\asymp n\log\frac n\mu$ per step (white intervals of length $\le16n^2\tau/\mu$). For Theorem A it is
$2n\log\frac1{\tau_E}$.

**5.2 Swiss cheese sets.** Fix $\rho\in(0,1)$, periods $d_1>d_2>\dots>d_L$ with $d_j/d_{j+1}=Q\in\mathbb N$ and $\rho Q\in\mathbb N$, an arc
$I=[0,Md_1]$ ($M\in\mathbb N$), and put $H_j=\{x\in I:x\bmod d_j\in[0,\rho d_j)\}$, $E_{\rm SC}=I\setminus\bigcup_jH_j$. Writing $x/d_1\bmod1$ in base $Q$,
$x\notin H_j$ iff the $j$-th digit is $\ge\rho Q$. The digits are independent and uniform, so $\mu(E_{\rm SC})=\mu(I)(1-\rho)^L$ exactly.

**Lemma 5.1 [proved].** Let $n=[8R/\mu(E_{\rm SC})]$. Assume $\rho\ge\frac1{n+1}$ (e.g. $\rho=\frac1{n_0+1}$ with $n_0\le8R/\mu(I)$) and
$d_1<\frac12\mu(E_{\rm SC})$. Then $\tau_{E_{\rm SC}}\le\frac{d_L}{n+1}$.
*Proof.* Take $t=\frac{d_j}{n+1}$. For $x\in E_{\rm SC}$, the points $x+kt$, $0\le k\le n$, are equally spaced mod $d_j$ with spacing
$\frac{d_j}{n+1}\le\rho d_j$, so some $x+k_0t$ has residue in $[0,\rho d_j)$. If $x+k_0t\in I$ it lies in $H_j$, so $x\notin E_t$. Otherwise
$x>\sup I-nt$. Hence $\mu(E_t)\le nt<d_j<\frac12\mu(E_{\rm SC})$, so $(C_\tau)$ fails for every $\tau>t$. ∎

With $\rho=\frac1{n+1}$ and $L=n$ levels, $\mu(E_{\rm SC})\approx\mu(I)/e$, $\log\frac1{\tau_E}\ge(L-1)\log Q$. Theorem A then gives only
$\exp(2n(n-1)\log Q)$. $E_{\rm SC}$ is a union of $\asymp\mu(I)/d_L$ arcs, so Corollary A3 gives the same order. For N93's iteration
[heuristic, first step proved by Lemma 5.1]: step $j$ must take $n\tau_j<d_{L-j+1}$, its white intervals have length
$\le16n^2\tau_j/\mu<d_{L-j}$ once $Q>16n^2/\mu$, so step $j$ fills essentially only level $L-j+1$. That is $L\asymp n$ steps of cost $e^{cn\log(n/\mu)}$.
**All available bounds give exactly $\exp(\Theta(n^2\log\frac n\mu))$ on $E_{\rm SC}$ ($Q\asymp n^2/\mu$), i.e. exponent 2.** Two variants:
periodic holes (above), and random dust (holes at random positions, density $\frac1{n+1}$ per level). In the random variant the union bound
of N93 l. 4100–4107 is asymptotically sharp: a progression of $n+1$ points at step $\gg d_j$ avoids level $j$ with probability
$\approx(1-\rho)^{n+1}\approx e^{-1}$ [heuristic, standard].

**5.3 Is $E_{\rm SC}$ genuinely bad? [heuristic].** Probably not. Its measure is $\asymp\mu(I)$, and Turán-type lemmas depend only on
measure. Block spectra (super-lacunary unions of Sidon blocks) decouple the levels: cross terms average out, and each block feels
essentially one level, so $C\approx\max_jC(E,B_j)$. Exploiting all $n$ levels at once would need coherent multi-scale products
$\prod_j(1-e_{D_j})$. These violate $R<\infty$ beyond $\log_2R+1$ factors: for dissociated $D_1,\dots,D_L$ the subset sums have
$R=2^{L-1}$ (the difference $D_1$ has $2^{L-1}$ representations). For the periodic variant with $M\ge2n$ periods, the single large
shift $t=d_1$ (the common period) satisfies $\mu(\bigcap_{k\le n}(E-kd_1))\ge\mu(E)(1-\frac nM)\ge\mu/2$. On each coset $x+d_1\mathbb Z$, $f$ is
then an approximate linear recurrence, and a discrete Turán lemma applies with density $\approx e^{-1}$. But the recurrence errors
accumulate over the $M$ points of a coset like $M^n$, unless the characteristic roots are separated. So this does not close the case
either (§8).

## 6. Missing lemmas and what they would give

**Proposition 6.1 (implications) [proved].** Let $0<c\le1$, $A\ge1$, $\alpha\in[0,1]$.
(a) (ML1, doubling) If $D_R(\mu)\le\exp\{A\frac R\mu\log\frac{AR}\mu\}D_R((1+c)\mu)$ for all $\mu\le\mu_R$, then
$\log D_R(\mu)\le\frac{(1+c)A}c\frac R\mu\log\frac{AR}\mu+\log D_R(\mu_R)$, hence $\beta^*=1$ (with §2).
(b) (ML2, gain $\mu/n^\alpha$) If for every $E$ with $\mu(E)=\mu\le\mu_R$ and every $f\in L^2_\Lambda$ ($\Lambda\in\mathcal Z_R$) there is $E_1\supset E$ with
$\mu(E_1\setminus E)\ge c\mu(\mu/R)^\alpha$ and $\int_{E_1}|f|^2\le\exp\{A\frac R\mu\log\frac{AR}\mu\}\int_E|f|^2$, then
$\log D_R(\mu)\le A'R^{1+\alpha}\mu^{-1-\alpha}\log\frac{AR}\mu$, hence $\beta^*\le1+\alpha$.
*Proof.* (a) $\mu_j=(1+c)^j\mu$ up to $\mu_R$: $\sum_jA\frac R{\mu_j}\log\frac{AR}{\mu_j}\le A\frac R\mu\log\frac{AR}\mu\sum_j(1+c)^{-j}$.
(b) N93's difference lemma (l. 4190–4211) with $d(\mu)=c\mu^{1+\alpha}R^{-\alpha}$,
$f(\mu)=AR^{1+\alpha}c^{-1}\mu^{-2-\alpha}\log\frac{AR}\mu$, $P=2^{3+\alpha}$ (as $d(\mu)\le\mu$), $\int_\mu^1f\lesssim R^{1+\alpha}\mu^{-1-\alpha}\log\frac{AR}\mu$. ∎

N93's step is (b) with $\alpha=1$. N95's Λ(p) step is $n\asymp\mu^{-2/p}$ with gain $\mu/n$, giving $4/p$.

**(ML3) Swiss-cheese lemma [open].** For $E_{\rm SC}$ with $L\asymp n$ levels, $\rho=\frac1{n+1}$, $Q\ge16n^2/\mu$ (periodic or random holes):
$C(E_{\rm SC},\Lambda)\le\exp(o(n^2))$ uniformly in $\Lambda\in\mathcal Z_R$. Since $n\asymp R/\mu$, (ML3) is a *necessary* special case of $\beta^*<2$, and
every tool we know gives exactly $n^2$ there (§5.2). It is the smallest concrete open case found.

**Equivalent local form of (ML1) [proved: the reduction is formal].** (ML1) holds iff there is a "relative Zygmund–Remez inequality":
for every $E$ of measure $\mu$ there is $E^+\supset E$, $\mu(E^+)\ge(1+c)\mu$, with $\int_{E^+}|f|^2\le e^{A\frac R\mu\log\frac{AR}\mu}\int_E|f|^2$ for all
$f\in L^2_\Lambda$ (up to the value of $A$). ⇐: $\|f\|^2\le D_R((1+c)\mu)\int_{E^+}|f|^2$ gives (ML1). ⇒: by (a),
$D_R(\mu)\le e^{A'\frac R\mu\log\frac{A'R}\mu}$; take $E^+=\mathbb T$. The Swiss-cheese case is $E^+=I$ (filled arc): "smallness on $E_{\rm SC}$
propagates to $I$ at cost $e^{o(n^2)}$".

**What would not suffice.** (i) Any improvement of $n$ (§4: impossible). (ii) Any improvement of constants. (iii) A better one-step
bound in $\tau_E$ alone. No bound of the form $e^{F(\mu)\log(1/\tau_E)}$ can be uniform, since at fixed $\mu$ the scale $\tau_E$ can be
arbitrarily small (Lemma 5.1 with $L=2$ and $Q\to\infty$). A uniform proof must be scale-free, like N93's measure-based iteration, but with
gain $\gg\mu/n$.

## 7. Numerics (evidence only) [numerical]
Script `code_A/check_A.py` (mpmath 1.3.0, single-threaded, working precision $30+2p$ digits; runtime < 1 s). The matrix of $T_J$ on
$L^2_{S_p}$ for $J=[-\ell/2,\ell/2]$ has entries $\ell$ on the diagonal and $\sin(\pi(s-s')\ell)/(\pi(s-s'))$ off it. Eigenvalues are from `mp.eigsy`.

1. Lemma 2.1: $S_p$ is Sidon with minimal gap $\ge p+1$ for $p=3,5,\dots,37$ (all 11 primes tested).
2. Proposition 2.3, $\ell_p=\frac2{3\pi e^2p}$: claimed $\lambda_{\min}\le\frac2{3\pi e^2}e^{-2(p-1)}$, i.e. $\ell_p\log C\ge\frac4{3\pi e^2}=0.0574$.

   | $p$ | 3 | 5 | 7 | 11 | 13 | 17 | 19 | 23 |
   |---|---|---|---|---|---|---|---|---|
   | $\lambda_{\min}$ | 2.0e-7 | 7.7e-13 | 2.1e-18 | 2.5e-29 | 1.2e-34 | 1.6e-45 | 5.4e-51 | 9.3e-62 |
   | bound | 5.3e-4 | 9.6e-6 | 1.8e-7 | 5.9e-11 | 1.1e-12 | 3.6e-16 | 6.7e-18 | 2.2e-21 |
   | $\ell_p\log C$ | 0.147 | 0.160 | 0.167 | 0.172 | 0.173 | 0.174 | 0.175 | 0.175 |

   The bound holds with a large margin; the true constant in $\log C(J_p,S_p)\approx c/\ell_p$ appears to be $c\approx0.18$, about three
   times the proved $0.0574$.
3. Proposition 4.1, arc of length $\mu=\frac1{12\pi ep}$: the number of eigenvalues $\le\mu p4^{1-p}$ is $2,4,5,8,10,12,14,17$ for
   $p=3,5,7,11,13,17,19,23$, against the claimed $\lceil p/2\rceil=2,3,4,6,7,9,10,12$. The number of eigenvalues $\le\mu/4$ is
   $p-1$ or $p-2$ (of $p$). So the dimension lower bound $\asymp1/\mu$ holds with room to spare.
4. Lemma 5.1 (exact computation on a grid; holes and shifts are unions of grid cells): for $(n,Q,L)=(3,4,2),(4,5,2),(3,4,3)$ with
   $\rho=\frac1{n+1}$, $\mu(E_{\rm SC})/\mu(I)=(1-\rho)^L$ exactly. At $t=\frac{d_L}{n+1}$, $\mu(E_t)=0$. At $t=\frac{d_L}{2(n+1)}$,
   $\mu(E_t)/\mu(E)=\frac12$ exactly. Scanning all grid shifts $t=\frac c{16}\cdot\frac{d_L}{n+1}$ ($n=3$) and $t=\frac c{20}\cdot\frac{d_L}{n+1}$ ($n=4$), the first
   shift with $\mu(E_t)<\frac12\mu(E)$ is $c=9$, resp. $c=11$. So on these grids $\tau_{E_{\rm SC}}\approx\frac{d_L}{2(n+1)}$, and the bound of
   Lemma 5.1 is sharp up to a factor $\approx2$.

## 8. Attempts that failed [failed]
1. **Dimension reduction (N080 mechanism).** Closed by §4.
2. **Relaxing $(C_\tau)$.** (a) "For most $t$": N93's §3.1 averages over $t$, but on random dust the union bound is sharp for most
   $t$, so nothing is gained (§5.2). (b) Threshold $\mu(E_t)\ge\mu/K$ instead of $\mu/2$: then $n(E_t)\le4RK/\mu$, so the progression
   needs $n_K+1\approx Kn/2$ points. A random-dust level with hole density $\rho$ lets a fraction $\approx e^{-\rho n_K}$ of $E$ survive, so it
   breaks the relaxed condition as soon as $\rho\gtrsim\frac{2\log K}{Kn}$. That is a weaker requirement on the adversary than
   $\rho\gtrsim\frac1n$, so relaxing the threshold makes the scale problem worse, not better. (The same computation applies to $\mu(E_t)\ge\mu^A$.)
3. **Bigger white intervals at one step.** Taking $M$ larger in Corollary 3.5′ costs $M^{2n}$, which is exactly the cost of crossing the
   same scales over several steps (§5.1). No gain.
4. **A single large shift and cosets.** If one $t$ satisfies $\mu(\bigcap_{k\le n}(E-kt))\ge\mu/2$, then $f(x+mt)$ is an approximate linear
   recurrence in $m$ on each coset, and a discrete Turán lemma applies. But (i) for random-dust $E$ no large $t$ satisfies this, and
   (ii) errors accumulate like $W^n$ over windows of length $W$ unless the characteristic roots are $\gg1/n^{O(1)}$-separated, which
   nothing guarantees.
5. **Λ(p)/local Λ(p) for $D\Lambda$.** Only arcs see $D\Lambda\cap[-1/\mu,1/\mu]$. General $E$ have Fourier mass at all frequencies, and
   $D\Lambda$ can contain $\mathbb N$ (§4(d)).
6. **Lattice-restricted shifts on the periodic Swiss cheese (attack on (ML3)).** Fix a level $j<L$ and steps $t\in d_{j+1}\mathbb Z\cap(0,\frac{d_j}{4n}]$.
   Then $x+kt\equiv x\pmod{d_i}$ for every finer level $i>j$. The progression $x,\dots,x+nt$ has length $\le d_j/4$, so it can enter a hole
   of level $i\le j$ only if $x$ lies within $nt$ to the left of it. These left neighbourhoods are unions of whole $d_{j+1}$-periods, where
   the levels $>j$ have density exactly $(1-\rho)^{L-j}$. Counting as in Lemma 5.1 (assume $L\le n$, so $(1-\rho)^{-j}\le e$; $\rho\le\frac19$;
   $Q\ge9$): level $j$ contributes $\le\frac{nt}{(1-\rho)d_j}\mu(E)\le\frac{\mu(E)}{4(1-\rho)}$, level $i<j$ contributes $\le\frac e4Q^{-(j-i)}\mu(E)$,
   and the right end of $I$ contributes $\le nt\le\frac{d_1}4<\frac{\mu(E)}8$. So $\mu(E\setminus E_t)\le(\frac9{32}+\frac e{32}+\frac18)\mu(E)<\frac12\mu(E)$
   [proved], i.e. a discrete $(C_\tau)$ holds along the lattice $d_{j+1}\mathbb Z$. A discrete analogue of N93 §§3.1–3.3
   on the cosets $x+d_{j+1}\mathbb Z$ would then fill level $j$ at cost $e^{O(n\log n)}$ [heuristic, not carried out]. But each level needs
   its own lattice. Steps that are not multiples of $d_{j+1}$ hit level-$(j+1)$ holes for most $x$, by the spacing argument of Lemma 5.1.
   So the route makes $L\asymp n$ separate passes of the order-$n$ machinery and again gives $e^{\Theta(n^2\log n)}$. A Turán-type
   lemma valid simultaneously along nested lattices would be needed; we could not formulate one that is both plausible and sufficient.
   The obstruction is the local-to-global step: on all of $I$, an $n$-term exponential polynomial would satisfy Turán with cost
   $e^{O(n)}$ (the set has relative density $\approx e^{-1}$). Here $f$ is an $n$-term exponential polynomial only on windows of length
   $\lesssim\tau_E$, and extending the approximation costs $M^{n-1}$ (§5.1).

## Ledger (constructor A)
Per `targets/ROLES.md`, "[proved]" below means "complete proof written here". None of these claims has been through a hostile
audit or blind reconstruction (`AUDIT.md`) yet. Novelty of A3a–A3d and A2 is not yet checked (`literature.md`).

| # | Claim | Tag | Where |
|---|---|---|---|
| A1 | Budget $2=1+1$; explicit $\exp\{B'R^2\mu^{-2}\log(BR/\mu)\}$ | [proved] (bookkeeping of N93) | §1 |
| A2 | $D_1(m)\ge e^{c_1/m}$; infinite Sidon $\Lambda_\infty$ with $C(J_{p_l})\ge e^{c/\mu}$; $\beta^*_{\rm arc}=1$ (with Mandelbrojt) | [proved] (upper half: source) | §2 |
| A3 | Theorem A (one-step bound) | [conditional on (N93-P)]; shift step re-proved | §3 |
| A3a | Arcs: $\log C\lesssim\frac R\mu\log\frac R\mu$ | [conditional on (N93-P)] | Cor. A1 |
| A3b | Unions of arcs of length $\ge\ell$; $K$ arcs: $\log C\le\frac{32R}\mu\log\frac{A_1R^3K}{\mu^5}+O(\log\frac R\mu)$ | [conditional on (N93-P)] | Cor. A2–A3 |
| A3c | Spectra of span $N$: $\log C\le\frac{32R}\mu\log\frac{A_1R^3N}{\mu^5}+O(\log\frac R\mu)$ for all $E$ | [conditional on (N93-P)] | Cor. A4 |
| A3d | Near-extremizers for $\beta>1$ need span $\ge e^{c\mu^{1-\beta}}$, $\tau_E\le e^{-c\mu^{1-\beta}}$ | [conditional on (N93-P)] | Cor. A5 |
| A4 | Bad-subspace dimension $\ge\frac1{24\pi e\mu}$ (Sidon, arcs); dimension route closed | [proved] | §4 |
| A5 | $M^{n-1}$ loss sharp; $\tau_{E_{\rm SC}}\le d_L/(n+1)$; all known bounds give $e^{\Theta(n^2\log)}$ on $E_{\rm SC}$ | [proved] (Lemma 5.1, Chebyshev); iteration count [heuristic]; sharpness of Lemma 5.1 up to factor 2 [numerical] | §5, §7 |
| A2n, A4n | Margins in Prop. 2.3 ($\ell_p\log C\approx0.175$ vs $0.057$) and Prop. 4.1 (count $\approx0.75p$ vs $p/2$), $p\le23$ | [numerical] | §7 |
| A6 | (ML1)⇒$\beta^*=1$; (ML2)⇒$\beta^*\le1+\alpha$ | implications [proved]; lemmas [open] | §6 |
| A7 | (ML3) Swiss-cheese lemma (necessary for $\beta^*<2$) | [open] | §6 |
| A8 | $\beta<2$ for all $E$ | [open] (not obtained) | — |
