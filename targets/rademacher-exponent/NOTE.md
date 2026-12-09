STATUS (2026-12-08 19:27 PT): VERIFIED (hostile + blind), three passes: exponent 4 and the dimension lemma (first pass); exponent 3 with a log log factor, κ* ≤ 3 (second pass); exponent 2, sharp, for product sets Ω₁ × G with any event, any measurable G and random constants, via the new Turán lemma for distances to a subspace (third pass; AUDIT.md). N080 PARTIAL; open: the sharp value of κ* ∈ [2, 3] and (DI₃).
STATUS (2026-12-07 23:55 UTC, note-writer): NOTE v1 complete (sections 1–6); ledger updated with the finished constructor_A.md
(A1–A9). Headline: kappa* <= 4 claimed [proved, audit pending]; missing lemma DL (A4) for kappa* <= 3. Awaiting killer/auditor.

# Target rademacher-exponent — sharp exponent $\kappa^*$ in the distributional inequality for Rademacher Fourier series (N080, catalogue P090-Q2)

Curated by Paata Ivanisvili

Claim tags: **[proved]** (with pointer to a written proof), **[conditional on X]**, **[numerical]** (evidence only, never
proof), **[failed]**, **[heuristic]** (an explanation offered as guidance, not a claim), **[to verify]**. "Source" means the
statement is quoted from the cited paper and is not re-proved here.

## 1. Source

F. Nazarov, A. Nishry, M. Sodin, *Log-integrability of Rademacher Fourier series, with applications to random analytic
functions*, Algebra i Analiz 25 (2013), no. 3, 147–184; English transl. St. Petersburg Math. J. 25 (2014), no. 3, 467–494;
arXiv:1301.0529; DOI 10.1090/S1061-0022-2014-01300-3 (catalogue `catalog/papers/P090.md`; TeX in `data/src/P090/`, main file
`Rademacher_v2b.tex`; problem sheet `problems/N080-sharp-exponent-in-the-distributional-inequality/problem.tex`; openness block
`catalog/openness/C1_random_zeros.md`, "### P090-Q2"). Below "NNS" = this paper; page numbers refer to the arXiv v1 PDF.

**Definitions (verbatim, §1.2, p. 3).**
> Let $(\Omega, \mathcal P)$ be the probability space on which the Rademacher random variables $\xi_k$ are defined. Denote by
> $Q=\Omega\times\mathbb T$ the product measure space with the product measure $\mu=\mathcal P\times m$.
>
> By $L^2_{\tt RF} \subset L^2(Q)$ we denote the closed subspace whose elements are the Rademacher Fourier series (i.e., the closed
> linear span of $\xi_k e^{2\pi {\rm i} k \theta}$), and $\|f\|_2$ always stands for the $L^2(Q)$-norm.

Here (§1.1–§2.1) $\mathbb T=\mathbb R/\mathbb Z$, $m$ = normalized Lebesgue measure on $\mathbb T$, $e(\theta)=e^{2\pi i\theta}$,
$\xi_k$ ($k\in\mathbb Z$) independent with $\mathcal P(\xi_k=\pm1)=\frac12$, $\phi_k(\omega,\theta)=\xi_k(\omega)e(k\theta)$; $\{\phi_k\}$ is
an orthonormal basis of $L^2_{\tt RF}$ and $f=\sum_k a_k\phi_k$ has $\|f\|_2^2=\sum|a_k|^2=\|f(\omega,\cdot)\|^2_{L^2(\mathbb T)}$ for
**every** $\omega$ (because $|\xi_k|=1$).

**The question (verbatim, §1.2, Theorem 1.1 and the remark after it, p. 3).**
> **Theorem 1.1.** For each $f\in L^2_{\tt RF}$ and each set $E\subset Q$ of positive measure,
> $$\int_Q |f|^2\, {\rm d}\mu \le e^{C\log^6 (\frac2{\mu (E)})} \int_E |f|^2\, {\rm d}\mu\,.$$
> The power $6$ on the RHS is not the best possible, but we will show that it cannot be replaced by any number less than $2$. Note
> that this does not contradict the possibility that the distributional inequality can be improved if one is ready to discard an
> event of small probability.

Extended form (§2.2, Theorem 2.1, p. 6): for $f\in L^2_{\tt RF}$, every *random constant* $b\in L^\infty(\Omega)$ (a function of
$\omega$ only) with $\|b\|_\infty<\frac1{20}\|f\|_2$, and every $E\subset Q$ with $\mu(E)>0$,
$\int_Q|f|^2\,d\mu\le\exp(C\log^6\frac2{\mu(E)})\int_E|f-b|^2\,d\mu$. The example is in §4 "An example" (p. 18).

## 2. Precise restatement

**Problem.** For $\kappa>0$ let $(\mathrm{DI}_\kappa)$ be the statement: *there is $C_\kappa<\infty$ such that*
$$\int_Q|f|^2\,d\mu\ \le\ \exp\Bigl(C_\kappa\log^\kappa\tfrac{2}{\mu(E)}\Bigr)\int_E|f|^2\,d\mu\qquad\forall f\in L^2_{\tt RF},\ \forall E\subset Q,\ \mu(E)>0 .$$
Since $\log\frac2{\mu(E)}\ge\log2$, $(\mathrm{DI}_\kappa)\Rightarrow(\mathrm{DI}_{\kappa'})$ for $\kappa'>\kappa$ (with
$C_{\kappa'}=C_\kappa(\log 2)^{\kappa-\kappa'}$), so the set of admissible $\kappa$ is an up-ray. Put
$\kappa^*=\inf\{\kappa:(\mathrm{DI}_\kappa)\text{ holds}\}$. "The inequality holds for every $\kappa>\kappa^*$" is then automatic; the
problem is to **determine $\kappa^*$**, at least to prove $(\mathrm{DI}_\kappa)$ for an explicit $\kappa<6$ or to show
$\kappa^*>2$. Known: $2\le\kappa^*\le6$ (NNS). Whether the infimum is attained is a secondary question.

Equivalent reformulation via the optimal constant. Let
$D(\mu_0)=\sup\{\|f\|_2^2/\int_E|f|^2:\ f\in L^2_{\tt RF}\setminus0,\ \mu(E)\ge\mu_0\}$. Then
$\kappa^*=\limsup_{\mu_0\to0}\frac{\log\log D(\mu_0)}{\log\log(1/\mu_0)}$ (provided $D(\mu_0)\to\infty$, which the example shows).

**Small-ball form.** Applying $(\mathrm{DI}_\kappa)$ with $E=\{|f|<t\|f\|_2\}$ gives
$\mu\{|f|<t\|f\|_2\}\le2\exp(-c(\log\frac1t)^{1/\kappa})$, $0<t<1$; conversely the small-ball form does not obviously imply
$(\mathrm{DI}_\kappa)$ (the set $E$ is arbitrary, not a sublevel set of $|f|$).

**Role of the exponent in the application (log-integrability).** NNS Corollary 1.2: for $\|f\|_2=1$ and $p\ge1$,
$\int_Q|\log|f||^p\,d\mu\le(Cp)^{6p}$; also with $f-b$ (Corollary 2.2). Under $(\mathrm{DI}_\kappa)$ the same derivation gives
$(Cp)^{\kappa p}$ (tail $\mu\{|f|<e^{-\lambda}\}\le2e^{-c\lambda^{1/\kappa}}$, then integrate). The example of §3.3 gives
$\sup_{\|f\|_2=1}\int_Q|\log|f||^p\ge(cp)^{2p}$ [proved, §3.3]. In the application (Kahane's question; zero counting via Jensen's
formula) only $p=1$ and the qualitative tail are used, so the value of $\kappa^*$ affects quantitative error terms (e.g. the
$\exp(-c\lambda^{1/6})$ tails in NNS 2016, AFST, and the $\log^6$ terms quoted by later users), not the qualitative theorems.

**Variants.**
- (V1, stated in the source) discard an event of small probability in $\Omega$ before asking for the inequality.
- (V2) Steinhaus or Gaussian coefficients instead of Rademacher: much easier, see §3.5 (polynomial loss for Gaussian).
- (V3) the $b$-version (Theorem 2.1) with the same exponent; every known argument treats $b$ alongside $f$.

## 3. Known results (exact statements)

### 3.1 The upper bound $\kappa^*\le6$ (source)
NNS Theorems 1.1 and 2.1 as quoted in §1. Corollaries 1.2/2.2: $\int_Q|\log|f-b||^p\,d\mu\le(Cp)^{6p}$ for $\|f\|_2=1$,
$\|b\|_\infty<\frac1{20}$.

### 3.2 Where the 6 comes from (exponent budget of the NNS proof; checked line by line in constructor_A.md §1)
Tools (NNS §2.3): Nazarov's Turán lemma (sup form and $L^2$ form, §3.4 below), Khintchine, and the bilinear Khintchine inequality
$\|\sum_{k\ne\ell}a_{k\ell}\xi_k\xi_\ell\|_{p}\le Cp(\sum|a_{k\ell}|^2)^{1/2}$.

1. *Zygmund's premise / operator $A_E$* (§2.7): $\int_E|f-b|^2\ge\mu(E)\|f\|^2+\langle A_Ef,f\rangle-2\mathrm{Re}\langle f,1_Eb\rangle$,
   $A_E(k,\ell)=\langle1_E,\phi_k\bar\phi_\ell\rangle$ ($k\neq\ell$), $\|A_E\|_{HS}^2\le\mu-\mu^2$. Large sets: $D(\mu)\le2$ for
   $\mu\ge\frac9{10}$ (§2.8).
2. *HS bound via bilinear Khintchine* (§2.9): $\|A_E\|_{HS}\le Cp\,\mu(E)^{1-\frac1{2p}}$ for all $p\ge1$.
3. *Bad subspace* (§2.10): there is $V_{E,b}\subset L^2_{\tt RF}$ with $\dim V_{E,b}\le n=[C'p^2\mu(E)^{-1/p}]$ such that
   $\|g\|^2\le\frac2{\mu(E)}\int_E|g-cb|^2$ for $g\perp V_{E,b}$. Optimizing $p\asymp\log\frac2\mu$: **$n\asymp\log^2\frac2\mu$.**
   (Counting eigenvalues by $\sigma_{m+1}^2\le\|A_E\|_{HS}^2/(m+1)$.)
4. *Small shifts* (§2.11): if $\mu(\bigcap_{k=0}^n(E-kt))\ge\frac12\mu(E)$ for $t\in(0,\tau]$ (condition $(C_\tau)$), then
   $f\in\mathrm{Exp}_{\tt loc}(n,\tau,\varkappa)$: for each $t<\tau$ some unit vector $(a_k)_{k=0}^n$ has
   $\|\sum a_kf_{kt}\|_2<\varkappa$, $\varkappa^2=\frac{4(n+1)}{\mu(E)}\int_E|f-b|^2$.
5. *Approximate spectrum, local approximation, spreading* (Lemmas 2.1–2.3, Appendices A–C): losses $(Cn)^{4n}$, $(Cn)^{2n}M^n$,
   and the spreading lemma: $\exists\tilde E\supset E$, $\mu(\tilde E)\ge\mu(E)+\frac12\Delta_{n\tau}(E)$,
   $\int_{\tilde E}|f-b|^2\le(Cn^3/\Delta^2_{n\tau})^{2n+1}(\int_E|f-b|^2+\varkappa^2)$, where
   $\Delta_s(E)=\mu((E+s)\setminus E)$. The Turán lemma enters through $(C/\gamma)^{2n+1}$ on "white" intervals.
6. *Choice of $\tau$* (§2.12): if $\max_t\Delta_t(E)\ge\frac{\mu}{2n}$ take $\Delta_{n\tau}=\frac\mu{2n}$, which makes $(C_\tau)$ hold
   by a union bound. **Gain per step $\frac{\mu}{4n}$, cost per step $\exp(Cn\log\frac n\mu)$.**
   Otherwise (§2.13–2.14) "many long sections": $\mathcal P\{m(E_\omega)>1-\frac1n\}>\frac12\mu$ and then
   $\int_Q|f|^2\le\frac4\mu\int_E|f-b|^2$ (this needs $n\gtrsim\log\frac n\mu$, via Khintchine).
7. *Difference inequality* (§2.15): $\log D(\mu)-\log D(\mu+\frac{c\mu}{n})\le Cn\log\frac p\mu$, hence
   $\log D(\mu)\lesssim\int_\mu^1\frac{n(x)^2\log(1/x)}{x}dx\lesssim p^5\mu^{-2/p}\log\frac p\mu$; $p=2\log\frac2\mu$ gives $\log^6$.

**Budget:** $6=\underbrace{2}_{n\text{ in the Turán exponent}}+\underbrace{2}_{n\text{ steps per doubling}}+\underbrace{1}_{\log(1/\mu)\text{ per step}}+\underbrace{1}_{\log(1/\mu)\text{ doublings}}$,
with $n\asymp\log^2(1/\mu)$ from item 3. Reducing $n$ to $\log(1/\mu)$ gives 4; making the gain per step $\asymp\mu$ removes one
more factor $n$.

### 3.3 The lower bound $\kappa^*\ge2$ (source, NNS §4; re-checked)
$g_N(\theta)=(\sin2\pi\theta)^{2N}=\sum_{|n|\le N}a_ne(2n\theta)$, $f_N=\sum_{|n|\le N}\xi_na_ne(2n\theta)$,
$X_N=\{\xi_n=+1\ \forall|n|\le N\}$, $E_N=X_N\times\{|\theta|\le e^{-CN}\}$. (The source writes $T_N=[-e^{CN},e^{CN}]$, a misprint for
$[-e^{-CN},e^{-CN}]$.) On $E_N$: $|f_N|=|g_N|\le(2\pi e^{-CN})^{2N}\le e^{-cN^2}$; $\mu(E_N)=2^{-2N-1}\cdot2e^{-CN}$;
$\|f_N\|_2^2=\|g_N\|^2_{L^2(\mathbb T)}=\binom{4N}{2N}4^{-2N}\ge\frac{1}{4\sqrt N}$. Hence
$\|f_N\|^2/\int_{E_N}|f_N|^2\ge\exp(c'\log^2\frac1{\mu(E_N)})$ and $(\mathrm{DI}_\kappa)$ fails for $\kappa<2$ [proved: elementary
re-check]. With $N\asymp p$ the same example gives $\int_Q|\log|f_N/\|f_N\|||^p\ge(cp)^{2p}$ [proved: elementary].
Mechanism: fixing $2N+1$ signs costs a factor $2^{-2N-1}$ in measure and reduces $f$ to a deterministic trigonometric
polynomial with $2N+1$ terms, which can be $e^{-cN^2}$-small on an arc of length $e^{-CN}$ (Remez/Turán sharpness).

### 3.4 Turán-type lemmas
- **Nazarov's Turán lemma** (St. Petersburg Math. J. 5 (1994) 663–717, Theorem 1.5; TeX `data/pdf/arch_paper.tex` l. 1237): for
  $p(t)=\sum_{k=1}^nc_ke^{i\lambda_kt}$, $c_k\in\mathbb C$, $\lambda_k\in\mathbb R$ distinct, $E\subset I=[-\frac12,\frac12]$
  measurable, $\sup_I|p|\le(316/m(E))^{n-1}\sup_E|p|$; any interval by rescaling. The exponent $n-1$ is sharp (algebraic
  polynomials of degree $n-1$, Remez/Chebyshev); the constant $316$ is not.
- **$L^2$ form** (same paper, Lemma 3.3, l. 3491): $\|p\|_{L^2(I)}\le(A\,m(I)/m(e))^{n-\frac12}\|p\|_{L^2(e)}$, $A$ absolute; NNS
  use it with $n+1$ terms (exponent $n+\frac12$).
- **Remez inequality** (sharp, algebraic polynomials of degree $N$, measurable $F\subset K$ interval):
  $\sup_K|P|\le T_N(\frac{2|K|}{|F|}-1)\sup_F|P|\le(4|K|/|F|)^N\sup_F|P|$.
- **Small exceptional sets:** Nazarov (OTAA 113, 2000): for integer frequencies on $\mathbb T$, $m(E)\ge\frac13$, $0\le q\le2$:
  $\|p\|_{L^q(\mathbb T)}\le e^{A(n-1)m(\mathbb T\setminus E)}\|p\|_{L^q(E)}$; the analogue for real frequencies is open (project
  target `turan-small-sets`).
- For the NNS application only the order $\exp(O(n\log\frac{|J|}{|E|}))$ matters; improving the constant $316$ changes nothing
  in $\kappa$.

### 3.5 Related results (Gaussian/Steinhaus/lacunary)
- **Gaussian coefficients** (V2): if $\xi_k$ are i.i.d. standard complex Gaussian then $f(\cdot,\theta)\sim N_{\mathbb C}(0,\|f\|_2^2)$
  for every $\theta$, so $|f|^2/\|f\|_2^2\sim\mathrm{Exp}(1)$ under $\mu$, and for every $E$:
  $\int_E|f|^2\ge\|f\|_2^2\int_0^{\mu(E)}\log\frac1{1-u}\,du\ge\frac12\mu(E)^2\|f\|_2^2$ (bathtub principle) — polynomial loss,
  i.e. "exponent 1" [proved: two-line computation]. Real Gaussian coefficients: $\mu\{|f|<t\|f\|_2\}\le Ct$, again polynomial
  [proved: the real part along a suitable direction is a real Gaussian of variance $\ge\frac12\|f\|_2^2$].
- **Steinhaus coefficients:** NNS §1.1 cite Offord (1967), Ullrich (1988), Favorov (1990/94) for log-integrability; the
  polynomial small-ball bound $\sup_a\mathcal P(|\sum a_k\xi_k|<t\|a\|)\le Ct$ is expected [to verify; not used].
- **Hadamard-lacunary series** (Zygmund's theorem; Nazarov's 1995 preprint "Summability of large powers of logarithm of classic
  lacunary series"): the NNS method is modelled on these; no sharp exponent is recorded locally [to verify].
- The obstruction is specific to Rademacher signs: linear forms in $\pm1$ variables have atoms, e.g.
  $\mathcal P(\xi_1-\xi_2=0)=\frac12$, so no pointwise-in-$\theta$ small-ball bound is uniform in $f$.

### 3.6 Literature status
STILL OPEN (`catalog/openness/C1_random_zeros.md`, searches of 2026-12-06): later users (NNS 2016 AFST, arXiv:1507.02340; Proc.
Edinb. Math. Soc. 2024, arXiv:2012.07453; arXiv:2610.11324 (2026); Klurman–Lamzouri–Munsch arXiv:2306.07156) all quote exponent 6
or $(Cp)^{6p}$. The source says 6 "is not the best possible" but does not say what the authors can get.

## 4. Case split

By the function:
- (F1) $f$ with at most $N\le C\log\frac2{\mu(E)}$ nonzero coefficients: $(\mathrm{DI}_2)$ holds for such $f$. Proof: each
  $f(\omega,\cdot)$ (and $f(\omega,\cdot)-b(\omega)$) is an exponential polynomial with $\le N+1$ terms and $L^2(\mathbb T)$-norm
  $\|f\|_2$, so Lemma 3.3 on $I=[0,1)$ gives $\int_{E_\omega}|f|^2\ge(m(E_\omega)/A)^{2N+1}\|f\|^2_2$ ($b=0$), and Jensen
  ($x\mapsto x^{2N+1}$ convex) gives $\int_E|f|^2\ge(\mu(E)/A)^{2N+1}\|f\|_2^2$ [proved: elementary, constructor_A.md §2.3]. So any
  example beating exponent 2 must use $f$ with $\gg\log\frac1\mu$ effective frequencies, and then Rademacher anticoncentration
  starts to act.
- (F2) general $f$: the open case.

By the set (as in NNS):
- (E0) $\mu(E)\ge\frac9{10}$: $D\le2$ (source).
- (E1) product sets $E=\Omega_1\times\mathbb T$: $\int_E|f|^2=\mu(E)\|f\|_2^2$ exactly ($A_E=0$).
- (E2) "many long sections": $\max_t\Delta_t(E)<\frac{\mu}{2n}$; loss $4/\mu$ (source, needs $n\gtrsim\log\frac n\mu$).
- (E3) $\max_t\Delta_t(E)\ge\frac\mu{2n}$: spreading steps; this is where all the loss is.

By the goal:
- (U5/U4/U3) prove $(\mathrm{DI}_\kappa)$ with $\kappa=5,4,3$; (U2) $\kappa^*=2$.
- (L) an example with loss $\exp(\log^{2+\epsilon}\frac1\mu)$; by (F1) it needs many frequencies.

## 5. Forbidden / false routes
- Proving any $\kappa<2$: impossible (§3.3).
- Pointwise-in-$\theta$ small-ball (Littlewood–Offord/Halász) bounds uniform in $f$: false for Rademacher sums (atoms; the example
  has $\mu\{|f_N|\le e^{-cN^2}\|f_N\|_2\}\ge e^{-CN}$). Halász-type bounds help only after conditioning on structure.
- Counting the bad subspace through norms of $A_E$ that ignore the sign of its eigenvalues (e.g.
  $\#\{\lambda\le-\frac\mu2\}\le(2/\mu)^{2p}\|A_E\|_{S_{2p}}^{2p}$, $p\ge1$) cannot give dimension $o(\log^2\frac1\mu)$: for
  $S=N^{-1/2}\sum_{k=1}^N\xi_ke(k\theta)$ ($N$ large) and $E=\{|S|^2>L\}$ one has $\mu\approx e^{-L}$ and
  $\|A_E\|\ge\langle A_ES,S\rangle=\int_E|S|^2-\mu\approx\mu L\asymp\mu\log\frac1\mu$ (a *positive* eigenvalue), so such bounds are
  $\ge(cL)^{2p}\ge c\log^2\frac1\mu$ [heuristic, standard computation]. Only eigenvalues of $T_E=\mu I+A_E$ *below* $\frac\mu2$ matter; see
  constructor_A.md §2 for the count $O(\log\frac1\mu)$.
- Relaxing $(C_\tau)$ to "$\Delta_s(E)\le\eta\mu$ for all $s\le n\tau$ with $\eta$ fixed implies
  $\mu(\bigcap_{k\le n}(E-kt))\ge\frac12\mu^{A}$": **false**. For $\eta\in(\frac4n,\frac12]$ and $E=\Omega_1\times\{\theta:\{q\theta\}\ge\frac\eta2\}$
  one has $\Delta_s(E)\le\eta\mu$ for all $s$, but $\bigcap_{k\le n}(E-kt)=\emptyset$ whenever $\{qt\}\in[\frac2n,\frac\eta2)$
  [failed; constructor_A.md Example 4.2]. More generally, single-scale spreading steps look hopeless on Cantor-type sets
  (constructor_A.md §4.3 [heuristic]).
- Discarding an event of small probability (V1) changes the problem; results for (V1) do not settle $\kappa^*$.
- Changing only the Turán constant $316$ (or $A$ in Lemma 3.3) does not change $\kappa$.

## 6. Claim ledger
| # | Claim | Tag | Pointer |
|---|---|---|---|
| K1 | $(\mathrm{DI}_6)$ and its $b$-version | source | NNS Thm 1.1, 2.1 |
| K2 | $(\mathrm{DI}_\kappa)$ fails for $\kappa<2$; $(cp)^{2p}$ lower bound for $\int|\log|f||^p$ | [proved] (re-check) | §3.3 |
| K3 | Gaussian analogue has polynomial loss | [proved] | §3.5 |
| K4 | (F1): $(\mathrm{DI}_2)$ for $f$ with $\le C\log\frac2\mu$ terms | [proved] | constructor_A.md §2.3 |
| K5 | Exponent budget $6=2+2+1+1$ of the NNS proof | [proved] (bookkeeping) | §3.2; constructor_A.md §1 |
| A1 | **Dimension lemma:** the spectral subspace of $T_E$ for $[0,\frac{\mu(E)}2)$ has dimension $\le C\log\frac2{\mu(E)}$ | [proved], audit pending | constructor_A.md §2 |
| A2 | **$\kappa^*\le4$:** $(\mathrm{DI}_4)$ and its $b$-version; $\int_Q|\log|f-b||^p\le(Cp)^{4p}$ | [proved], audit pending | constructor_A.md §3 |
| A3 | $(C_\tau)$ may be relaxed to $\mu(\bigcap_{k\le n}(E-kt))\ge\frac12\mu(E)^{A}$ (with $n\ge AC_2\log\frac{12}\mu$) at the cost of constants | [proved], audit pending | constructor_A.md §4.1 |
| A4 | **Missing lemma DL:** $D(\mu)\le\exp(A\log^2\frac2\mu)\,D((1+c)\mu)$. DL $\Rightarrow\kappa^*\le3$; gain $\mu n^{-\alpha}$ per $e^{O(\log^2)}$-step $\Rightarrow\kappa^*\le3+\alpha$ | DL open; implications [proved] | constructor_A.md §4.4 |
| A5 | Single-scale spreading needs $\gtrsim\log^2\frac1\mu/\log\log\frac1\mu$ steps on Cantor-type sets | [heuristic] | constructor_A.md §4.3 |
| A6 | Periodic-holes example: fixed-$\eta$ relaxation of the choice of $\tau$ fails | [proved] (route [failed]) | constructor_A.md §4.2 |
| A7 | Single-scale sets: one step gains $\frac\mu8$ at cost $e^{O(\log^2)}$ | [proved], audit pending | constructor_A.md §4.4, Lemma 4.3 |
| A8 | Polynomial-cost doubling $D(\mu)\le(2/\mu)^AD(2\mu)$ would give $\kappa^*=2$; the extremal example is consistent with it | implication [proved]; doubling open | constructor_A.md §4.4–4.5 |
| A9 | For $b=0$: near-extremal $f$ lie within $\sqrt{2\delta/\mu}\|f\|$ of $W_E$ and need $\gtrsim\frac{\log(1/\delta)}{\log(2/\mu)}$ frequencies | [proved] | constructor_A.md §5 |
