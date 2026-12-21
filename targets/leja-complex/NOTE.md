STATUS: v1.1 (2026-12-07 20:50 UTC) — note-writer pass finished; ledger C1–C6 updated after constructor A pass (claims there unaudited).

# N162 / P129-Q1 — Lebesgue constants of Leja points in the complex plane

Author: Curated by Paata Ivanisvili. Locked note (note-writer, first version 2026-12-07). Catalogue: `problems/N162-*/problem.tex`,
`catalog/papers/P129.md` (P129-Q1), openness block `catalog/openness/E2_approx_fourier.md` ("### P129-Q1", status PARTIALLY SOLVED:
subexponential part solved, polynomial part open).

## 1. Source

V. Andrievskii, F. Nazarov, *A simple upper bound for Lebesgue constants associated with Leja points on the real line*, J. Approx.
Theory 275 (2022), Art. 105699; arXiv:2111.04607 (cited [AN]). Text used: arXiv v1 TeX `data/src/P129/and.naz.21.1.tex` (read in full).

Verbatim ([AN], §2 "Main results", TeX line 201, p. 5 of arXiv v1; right after the uniformly-perfect discussion, lines 188–199):

> The disadvantage of our technique is that it is unclear how to generalize it to the complex setting. The main obstacle is that the
> {\it Key Lemma} (Lemma~\ref{lem2}) fails for complex points and we do not know a good substitute for it.

Definitions (as in [AN], lines 130–140, 165–172, 188–193, 205–209; transplanted verbatim to $K\subset\mathbb C$):
- **Leja sequence** of a compact $K$: $x_0\in K$ arbitrary; for $k\ge1$, $x_k$ is a point of global maximum on $K$ of $\prod_{j<k}|x-x_j|$.
- **$\tau$-(quasi) Leja**, $0<\tau\le1$: $\prod_{j<k}|x_k-x_j|\ge\tau\max_{x\in K}\prod_{j<k}|x-x_j|$ for $k=1,\dots,n-1$ (Leja = 1-Leja).
  Białas-Cież–Calvi's *pseudo Leja sequences of Edrei growth $M_n$* (Ann. Mat. Pura Appl. 191 (2012) 53–75) are the case $\tau_n=1/M_n$.
- **Lagrange operator** $T_nf=\sum_{k<n}f(x_k)L_{k,n}$, $L_{k,n}(x)=\prod_{j<n,j\ne k}\frac{x-x_j}{x_k-x_j}$; **Lebesgue constant**
  $\Lambda_n=\|T_n\|_{C(K)\to C(K)}=\sup_{x\in K}\sum_{k<n}|L_{k,n}(x)|\le n\max_k\|L_{k,n}\|_K$.
- **Regular** $K$: the Green function $g=g_{\overline{\mathbb C}\setminus K}(\cdot,\infty)$ of the unbounded component is continuous on $\mathbb C$, $g=0$ on the
  polynomial hull $\widehat K$. $G(\delta):=\max\{g(z):\operatorname{dist}(z,K)\le2\delta\}$.
- **Uniformly perfect** (Beardon–Pommerenke): $\exists\gamma_K\in(0,1)$ with $K\cap\{\zeta:\gamma_Kr\le|x-\zeta|\le r\}\ne\emptyset$ for all $x\in K$,
  $0<r<\operatorname{diam}K$. For $K\subset\mathbb R$, [AN, line 197] cite Carleson–Totik (Acta Sci. Math. 70 (2004), pp. 562–563) for
  $G(\delta)=O(\delta^\beta)$; the planar statement "uniformly perfect $\Rightarrow$ Hölder continuous Green function" is classical
  [cited; exact reference/hypotheses to be re-checked by literature role].
- $I_\tau(y_0,\dots,y_q):=\min_{0=n_0<\dots<n_m=q}\tau^{-m}\dfrac{\prod_{l<m}\prod_{n_l\le j<n_{l+1}}|y_{n_{l+1}}-y_j|}{\prod_{j=1}^q|y_0-y_j|}$ ([AN] eq. (1), line 270).

## 2. Precise statement

**(P) Open part.** For every uniformly perfect (regular) compact $K\subset\mathbb C$ and $\tau\in(0,1]$ there are $C,A$ with
$\Lambda_n\le Cn^A$ for every $\tau$-Leja sequence; in the AN form, $\Lambda_n\le C_\tau n\,[\operatorname{diam}K\,e^{nG(\delta)}/\delta]^{A_\tau}$ for all $\delta>0$.

Reductions valid verbatim in $\mathbb C$ (re-checked in [AN] §3–4, they use no real structure):
- (R1) [AN, lines 238–271]: for a $\tau$-Leja sequence, $x\in K\setminus\{x_k,\dots,x_{n-1}\}$, $0\le k\le n-1$:
  $|L_{k,n}(x)|\le I_\tau(x_k,x_{k+1},\dots,x_{n-1},x)$.
- (R2) Separation Lemma [AN Lemma 1, proof lines 325–347]: $|x_i-x_j|\ge\Delta:=\tau\delta e^{-nG(\delta)}$ for $i\ne j<n$ (Bernstein–Walsh +
  Cauchy estimate on a disc; valid for every regular $K\subset\mathbb C$). Local version (Pouchol, Lemma 4.1, any regular $K\subset\mathbb C$):
  $\min_{k<j<n}|x_k-x_j|\ge\frac{\tau}{1+e}\rho_{1/n}(x_k)$, $\rho_t(x)=\operatorname{dist}(x,\{g=t\})$.
- (R3) Only $\widehat K$ matters for $\Lambda_n$ (maximum principle) and for $x_1,x_2,\dots$ when $\tau=1$ (they lie on the outer boundary);
  the only extra freedom is $x_0\in K$. For $\tau<1$ the points may lie in $\operatorname{int}\widehat K$.

**(CKL) Complex Key Lemma for a class $\mathcal C$ of configurations:** $I_\tau(y_0,\dots,y_q)\le C_\tau(D/\Delta)^{A_\tau}$ whenever
$(y_0,\dots,y_q)\in\mathcal C$, $|y_j-y_0|\le D$ ($1\le j\le q$), $|y_j-y_0|\ge\Delta$ ($1\le j\le q-1$). By (R1)+(R2), (CKL) for the class of
configurations $(x_k,\dots,x_{n-1},x)$ produced by $\tau$-Leja sequences on $K$ gives (P) for $K$ with $\Lambda_n\le nC_\tau(\operatorname{diam}K/\Delta)^{A_\tau}$.

**Natural partial targets** (each would be new unless noted):
- (T1) $K$ a subset of a circle: circular arcs, finite unions of arcs, Cantor sets on a circle; $\tau$-Leja on the full circle $\mathbb T$.
- (T2) Closed disc with $x_0\in\operatorname{int}\mathbb D$ (only $x_0\in\mathbb T$ is treated in the literature), and $\tau$-Leja for $\overline{\mathbb D}$.
- (T3) Finite unions of disjoint closed discs; annuli are trivial by (R3) (= disc) except for $x_0$ on the inner circle.
- (T4) Analytic Jordan curves / domains (ellipse, lemniscates $\{|p|\le1\}$), quasidiscs; analytic arcs.
- (T5) A lower bound showing a formulation fails (e.g. super-polynomial $\Lambda_n$ for some $\tau$-Leja sequence on a uniformly perfect $K$,
  or failure of (CKL) on a curve class).

## 3. Known results (exact statements)

- [AN] Thm 1/Thm 2, $K\subset\mathbb R$ regular: $\Lambda_n\le\frac{2}{\tau^2}n\big[\frac{\operatorname{diam}K}{\tau\delta}e^{nG(\delta)}\big]^{9/8+2\lambda^{-1}\log(1/\tau)}$,
  $\lambda=0.24565978\dots$ root of $e^{e^\lambda}(e^\lambda-1)=1$; $\Lambda_n=O(n^{1+(9/8)/\beta})$ if $G(\delta)=O(\delta^\beta)$; $O(n^{13/4})$ for
  finite unions of intervals. **Key Lemma** [AN Lemma 2]: $y_j\in\mathbb R$, $|y_0-y_j|\le D$ ($j\le q$), $\ge\Delta$ ($j\le q-1$) $\Rightarrow$
  $I_\tau\le\frac2{\tau^2}(D/\Delta)^{9/8+2\lambda^{-1}\log(1/\tau)}$. Universal bound (any points, any field): $I_\tau\le\tau^{-1}(2/\tau)^{q-1}$.
  *Why $\mathbb R$ is needed:* the proof splits the points into the two half-lines at $y_0=0$ and uses Elementary Inequality 1:
  for $a,b>0$, real $x\notin(-e^{-\lambda}a,e^{-\lambda}b)$, $(|x+a|/|x|)^{b/(a+b)}(|x-b|/|x|)^{a/(a+b)}\le1$ (a centred two-point law $\mu_{a,b}$ never
  costs on average). For $x\in i\mathbb R$ both ratios exceed 1, and there is no order to run the "interval shrinking" induction.
- Pouchol, arXiv:2607.01836 (2026, unrefereed): Key Lemma exponent $\gamma_\tau=\gamma^\star+2\lambda^{-1}\ln(1/\tau)$, $\gamma^\star\approx0.6304$
  (sharp up to $\gamma\ge\log_2(3/2)\approx0.585$ from $y_j=(-2)^{j-1}$); $\Lambda_n=O(n^{1+\gamma_\tau/\beta})$ for uniformly perfect $K\subset\mathbb R$,
  $O(n^{1+\gamma_\tau})$ for finite unions of intervals ($\gamma_\tau<1$). Lower bound, every nonpolar $K\subset\mathbb C$, every $\tau$-Leja sequence:
  $\limsup_n\Lambda_n\sqrt{W_n(K)/n}\ge1/\sqrt2$, $W_n=t_n(K)/\operatorname{cap}(K)^n$ (proof: $\Lambda_n\ge d_n/W_n-1$ and AM–GM on
  $\prod_k|L_{k,n}(x_n)|=d_n^{n-1}/\prod_{k<n}d_k^2$, $d_n=|\omega_n(x_n)|/\operatorname{cap}^n$). Quote ("Limitations and perspectives"): "an extension to
  more general regular compact sets $K\subset\mathbb C$ requires significantly new ideas."
- Totik, J. Approx. Theory 287 (2023) 105863: $\Lambda_n^{1/n}\to1$ for Leja and $\tau$-Leja sequences on every compact $K$ of positive capacity
  (potential theory; no polynomial rate). Earlier: Taylor–Totik, IMA J. Numer. Anal. 30 (2010) 462–486, subexponential for $[-1,1]$ and
  sets with piecewise $C^2$ outer boundary, via equidistribution + distancing rule
  $|z_{n,j}-z_{n,k}|\ge c(\sqrt{1-|z|}/n+1/n^2)$; Taylor's thesis (USF): $C^1$ arcs; Andrievskii arXiv:1612.00519: quasiconformal arcs.
- Disc $\overline{\mathbb D}$, $x_0\in\mathbb T$ only: structure (Białas-Cież–Calvi 2012; Calvi–Phung; Chkifa): $E_{2^m}=x_0\cdot\{2^m\text{-th roots of }1\}$,
  $E_{2^{m+1}}=(E_{2^m},\rho F_{2^m})$ with $\rho^{2^m}=-1$; canonical sequence $e_k=\exp(i\pi\sum_j a_j2^{-j})$ for $k=\sum_ja_j2^j$ (bit-reversal
  van der Corput); $\|\omega_k\|_{\mathbb T}=|\omega_k(e_k)|=2^{\sigma_1(k)}$; $e_{2j+1}=-e_{2j}$, $e_{2j}^2=e_j$. Bounds: Calvi–Phung (JAT 163 (2011) 608–622)
  $\Lambda_k=O(k\log k)$ and $\Lambda_{2^m-1}=2^m-1$; Chkifa (JAT 166 (2013)) $\Lambda_k\le2k$; Irigoyen (arXiv:1411.5527)
  $\sup_{j<k}\|l_{j,k}\|\le\pi e^{3\pi}$; Chkifa (arXiv:1503.01731) $\Lambda_k\le3\sqrt{k(2^{\sigma_1(k)}-1)}$; Ounaïes (arXiv:1607.02006, JAT 2017)
  $\Lambda_k\le2^{-p_0/2}k$ ($2^{p_0}\|k$), sharp. All proofs use the exact binary structure (destroyed for $x_0\notin\mathbb T$ or $\tau<1$).
- Bernstein–Walsh: $|p(z)|\le\|p\|_Ke^{\deg p\,g(z)}$. Leja/pseudo-Leja points are asymptotically distributed like $\mu_K$ (Białas-Cież–Calvi Thm 1,
  any Edrei growth); $\lim|\omega_n(x_n)|^{1/n}=\operatorname{cap}K$. No quantitative (polynomial-scale) discrepancy theorem for Leja points on
  general $K\subset\mathbb C$ is known to us.
- Pseudo-Leja literature gives no polynomial Lebesgue bound (checked: Białas-Cież–Calvi 2012 discuss only extremality and refer to Taylor–Totik).

## 4. Case split

- (a) $K\subset$ a line: [AN]/Pouchol (rotation + translation).
- (b) $K\subset$ a circle (T1). Möbius images of lines; attacked by constructor A (§2–4 of `constructor_A.md`).
- (c) $K$ with $\widehat K=\overline{\mathbb D}$ and $x_0\in\operatorname{int}\mathbb D$ (T2): $x_1,x_2,\dots\in\mathbb T$ is a weighted Leja sequence, weight $|z-x_0|$.
- (d) $\tau$-Leja for sets with interior ($\overline{\mathbb D}$, $\tau<1$): points can leave the boundary; (R1)–(R2) still hold.
- (e) Several components (T3): no single Möbius map straightens two circles.
- (f) Analytic curves/arcs (T4): straightening by conformal maps has non-zero Schwarzian; errors multiply over $\asymp q$ factors.
- (g) General uniformly perfect $K\subset\mathbb C$: (P).

## 5. Forbidden / false routes

- Arbitrary-configuration (CKL) in $\mathbb C$: asserted false by [AN] (no explicit example written there). Any route must use either the
  geometry of $K$ or the Leja property beyond (R1)–(R2), or mutual separation (R2) of all nodes (not only from $y_0$). Explicit complex
  example: golden rotation on $\mathbb T$ with $y_0=0$, $D/\Delta=1$, $I_1\approx q^{0.92}$ (`constructor_A.md` Prop. 7.4; growth [numerical]).
- Fibre/self-similarity structure ($K=p^{-1}(E)$): exact only for $z\mapsto z^2$ on the disc. For $\deg p\ge3$, or $p\ne z^2$, the product
  $|\omega_F(p(z))|\prod_{\zeta\in\text{partial fibre}}|z-\zeta|$ has non-zero tangential derivative at the fibre points, so Leja points leave
  the fibres immediately.
- "Leja points are conformally invariant": false; images of disc Leja points under the exterior map are only pseudo-Leja with
  subexponential Edrei growth in general (Białas-Cież–Calvi §3), which gives no polynomial information.
- Perturbing the disc's binary structure: the disc results use exact identities ($\Lambda_{2N,2}=\Lambda_{N,2}$); they do not survive $\tau<1$
  or $x_0\in\operatorname{int}\mathbb D$.
- Pouchol's lower bound with $W_n$ bounded only forces $\Lambda_n\gtrsim\sqrt n$ infinitely often; it cannot disprove (P).
- Numerics of $\Lambda_n$ for $n\le$ a few thousand cannot distinguish polynomial from $e^{c\sqrt{\log n}\cdots}$ growth: evidence only.

## 6. Claims ledger

| id | claim | status |
|---|---|---|
| C0 | (R1), (R2) hold for every regular $K\subset\mathbb C$ and $\tau$-Leja sequence | [proved] in [AN] (proofs use no real structure; re-checked by note-writer) |
| C1 | Möbius transfer: if $y_0,\dots,y_q$ lie on a circle $S$ and $p\in S$ is the antipode of $y_0$, $p\ne y_j$, then $I_\tau(y)\le I_\tau(\varphi(y))$ for a Möbius $\varphi:S\to\mathbb R\cup\{\infty\}$ with pole $p$ | [proved] in `constructor_A.md` Lemmas 1–2 (exact identity with one-signed factor); numerically checked; awaiting audit |
| C2 | Polynomial $\Lambda_n$ for $\tau$-Leja sequences on every regular compact $K$ contained in a circle (AN form, exponent $2\kappa$); AN bound with the real exponent $\kappa$ when $K$ is antipode-free, e.g. lies in an arc of angular length $<\pi$ ($O(n^{13/4})$ for such arcs) | [proved] in `constructor_A.md` Thms A, B, Prop. 4.1, Cor. A2; awaiting audit |
| C3 | Closed disc (or any $K$ with $\mathbb T\subset K\subset\overline{\mathbb D}$), Leja sequence with arbitrary $x_0=a\in\mathbb D$: $\Lambda_n\le C(a)n^{(1+2\kappa(\tau_a))(1+4\lvert a\rvert/(1-\lvert a\rvert^2))}$, $\tau_a=\frac{1-\lvert a\rvert}{1+\lvert a\rvert}$ | [proved] in `constructor_A.md` Thm C; awaiting audit |
| C4 | (CKL) in the AN form (separation from $y_0$ only) fails in $\mathbb C$: golden rotation $y_0=0$, $y_j=e^{2\pi i(j-1)\varphi}$ has $D/\Delta=1$ and $I_1=\min_{\text{compositions of }q-1}\prod P_{\ell_i}$ (Sudler products) $\approx q^{0.92}$ | identity [proved], growth [numerical, exact DP to $q=2\cdot10^4$]; `constructor_A.md` Prop. 7.4, §6.3 |
| C5 | (P) for finite unions of $\ge2$ disjoint discs, analytic curves, $\tau$-Leja on $\overline{\mathbb D}$ ($\tau<1$) | open; reduced to refined missing lemmas ML-2C, ML-curve, ML-disc (`constructor_A.md` §7) |
| C6 | Missing lemma CKL$_{\rm sep}$: mutual $\Delta$-separation of $y_0,\dots,y_{q-1}$ and $\lvert y_j-y_0\rvert\le D$ $\Rightarrow$ $I_\tau\le C_\tau(D/\Delta)^{A_\tau}$; it implies (P) for every regular $K\subset\mathbb C$ | implication [proved]; lemma [proved] on lines and circles; open in general; [numerical] evidence for it (`constructor_A.md` §6.4, §7). **SUPERSEDED (2026-12-20 PT): CKL$_{\rm sep}$ is false on $\overline{\mathbb D}$ and on $\mathbb C$ for every $\tau$, $A$, $C$ (binary Leja blocks stacked on concentric circles; verified, see `AUDIT.md`)** |

## Fixes after the hostile audit (2026-12-07 11:49 PT)
- F6: ledger C2 — the polynomial bound (AN form, exponent 2κ) is for τ-Leja sequences on regular compact subsets of a circle, not for every regular
  compact K ⊂ ℂ (which is the open problem (P), reduced to CKL_sep).
- F1: Proposition 4.1 requires q ≥ 2. F2: uniformly perfect ⇒ Hölder Green function: Carleson–Totik 2004, Thm 1.7 and pp. 562–563 (valid in ℂ).
- F3: Pouchol citations: arXiv:2607.01836v2, Lemma 1.1, Remark 1.1 (unrefereed; conditional). F4: Proposition 7.2 up to (A, C) ↦ (3A, 9^A C).
- F5: Proposition 7.4 proves the Sudler identity; the failure of the AN-form complex Key Lemma (growth I_1 ≈ q^{0.9}) is [numerical].

