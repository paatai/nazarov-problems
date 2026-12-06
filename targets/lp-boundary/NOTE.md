# Target lp-boundary — convergence time to the p-harmonic extension with boundary (P142-Q2)

Author: Curated by Paata Ivanisvili. Status: literature verdict PARTIALLY SOLVED (catalog/openness/G_prob_comb.md, block P142-Q2). Note written
2026-12-06 by the note-writer (also constructor A). Claim tags: [proved] (after audit), [proved, unaudited], [conditional on X],
[numerical], [failed], [open], [to prove].

## 1. Source (verbatim)
G. Amir, F. Nazarov, Y. Peres, *Convergence rate of ℓ^p-energy minimization on graphs: sharp polynomial bounds and a phase
transition at p = 3*, arXiv:2508.19411 (v1, Aug 2025), §6 "Open problems and concluding remarks", eq. (133), Question 6.2 and the
two paragraphs after it, p. 41 (TeX: `data/src/P142/main.tex`, lines 2644–2671):

> Similar to the Lipschitz learning dynamics, the dynamics \eqref{eq:pdef} for $1<p<\infty$ can also be considered with prescribed
> boundary values. It is not hard to show that given boundary values $f_0|_B$, the dynamics converge to a limiting profile which is
> the unique $p$-harmonic extension $h_p$ of the values on the boundary to the whole graph [...]. It is natural to ask how quickly the
> dynamics converge towards the unique $p$-harmonic extension $h_p$. To this end, we define the $\epsilon$-approximation time by:
> $$\tau_p^*(\epsilon):= \min\{t\geq 0 :\, \|f_t -h_p\|_\infty \leq \epsilon\}\, .$$
> **Question 6.2.** Given $1<p<\infty$, what can be said about the asymptotics of $\tau_p^*(\epsilon)$?
>
> For $p>2$, we expect that there are absolute constants $C_p,\beta^*_p$ such that for every connected graph $G=(V\cup B,E)$ with
> $|V|=n$ inner vertices, every initial profile $f_0:V\cup B \rightarrow [0,1]$ and every $\epsilon>0$,
> $$\mathbb E[\tau_p^*(\epsilon) ] < C_p n^{\beta^*_p} \log\frac{1}{\epsilon}\, ;$$
> we conjecture that this holds with $\beta^*_p=\beta_p$.
>
> For $1<p<2$, a simple examples with $|V|=|B|=2$ shows that the dependence on $\epsilon$ is not logarithmic [...]
> $\tau_p^*(\epsilon) \ge c_p \epsilon^{\frac{p-2}{p-1}}$.

Here $\beta_p=\max\{\frac{2p}{p-1},3\}$ (Theorem 1.2 of the same paper).

## 2. Precise statements, notation, interpretation
**Model** (ANP eq. (pdef) + §1.3 boundary convention; identical to Gan–Peres–Zuo (GPZ) eq. (1.1)). $G=(V,E)$ finite, connected,
simple; $V=I\sqcup B$, $I\ne\varnothing\ne B$. I write $I$ for ANP's "$V$" (inner vertices), $n:=|I|$ **(interior count, ANP's
convention)**, $N:=|V|$ (GPZ's "$n$"). Initial profile $f_0:V\to[0,1]$, boundary data $\varphi:=f_0|_B$ (never updated). At each step
$t\ge1$ an independent uniform $v_t\in I$ is set to $m_{v_t}(f_{t-1})$, $m_v(f):=\arg\min_y\sum_{u\sim v}|y-f(u)|^p$ (unique; lies in
$[\min_{u\sim v}f(u),\max_{u\sim v}f(u)]$). $h$ = unique function $p$-harmonic on $I$ with $h|_B=\varphi$ (GPZ Claims 2.5, 2.6).
$\tau(\epsilon):=\min\{t\ge0:\|f_t-h\|_\infty\le\epsilon\}$. Edges inside $B$ play no role. Interior data: $d_I(v)$ = number of
interior neighbours, $k_v$ = number of boundary neighbours, $E_I$ = interior edges, $D:=\max(1,2|E_I|/n)$ (interior average degree).
$F_*(n,p,D)=n^{-\beta_p}(D/n)^{-\theta_p}$, $\theta_p=\max\{\frac{3-p}{p-1},0\}$ for $p\ge2$ (GPZ (1.4)).

**Ambiguities and fixed interpretation.**
1. "every $\epsilon>0$": literally false. For $\epsilon\ge1$ the right side is $\le0$ while $\tau=0$ (strict "<" fails); for
   $\epsilon\in(\frac12,1)$, on the path with both ends in $B$, $\varphi=0$, $f_0=1$ on $I$, no interior vertex can drop below
   $\epsilon$ before its first update, so $\mathbb E\tau(\epsilon)\ge nH_n$ while $C_pn^{\beta_p}\log(1/\epsilon)\to0$ as
   $\epsilon\uparrow1$. **Fix:** $\epsilon\in(0,\frac12]$ (GPZ's range), equivalently $\log(1/\epsilon)$ replaced by $\log(2/\epsilon)$.
2. "absolute constants $C_p$": constants depending only on $p$.
3. $n$ counts **interior** vertices only (ANP); GPZ's theorems use $N=|V|$.

**(S1) Conjecture (ANP, $p>2$).** $\sup\{\mathbb E\tau(\epsilon): |I|=n,\ f_0\in[0,1]^V\}\le C_pn^{\beta_p}\log(2/\epsilon)$ for all
$n\ge1$, $\epsilon\in(0,\frac12]$, with no restriction on $|B|$ or on the boundary degrees.
**(S1') Remaining gap after GPZ** (for $|B|=O(n)$): remove the additive $n^{\beta_p}\log n$, i.e. prove $\mathbb E\tau(\frac14)\le
C_pn^{\beta_p}$ and per-scale uniformity in $\epsilon$.
**(S2) Interior-only version.** Any bound of the form $C_p\,n^{\beta_p}\cdot\mathrm{polylog}(n/\epsilon)$ with $n=|I|$, uniform in
$|B|$ and in the boundary degrees (GPZ explicitly disclaim this).

## 3. Known results (verified in the sources; GPZ = C. Gan, Y. Peres, J. Zuo, arXiv:2512.05424v2, 3 Nov 2026, unrefereed;
page numbers of our compilation of the v2 source, kept in /tmp)
- **GPZ Theorem 1.2** (p. 2), $N=|V|$, $\epsilon\in(0,\frac12]$: (a) $1<p<2$: $\mathbb E\tau\le C_pN^{\beta_p}\epsilon^{-(2-p)/(p-1)}$;
  (b) $p\ge2$: $\mathbb E\tau\le C_pN^{\beta_p}\log(N/\epsilon)$. Lower bounds: $p\ge2$: a graph with $|V|\le N$ and an $f_0$ with
  $\tau(\frac12)\ge c_pN^{\beta_p}$ for every update sequence (Theorem 4.2, p. 32: ANP's no-boundary examples with one pinned vertex, so
  $|I|=|V|-1$); $1<p<2$: jointly sharp in $N,\epsilon$ (Theorem 4.8). Quotes (p. 2): "For $p\ge2$ and fixed $\epsilon$, they match up to
  the logarithmic factor in the upper bound." / "We do not claim an $|I|$-only bound when the boundary can be arbitrarily larger
  than the interior."
- **GPZ Theorem 1.3** (p. 3): same with $N^{\beta_p}$ replaced by $F_*(N,p,D_G)^{-1}$, $D_G=2|E|/N$; lower bounds for every $2\le
  D\le N$. **Corollary 1.4**: constant boundary data, $1<p<2$: $\log(1/\epsilon)/F_*$ (proof by affine rescaling — valid only
  because $h$ is constant).
- **GPZ Proposition 3.2** (p. 12): for $p\ge2$ and $f$ $p$-superharmonic in $I$, $\mathbb E[\mathcal E_p(f)-\mathcal E_p(f^\sharp)]\ge
  c_pF_*(N,p,D_G)(\mathcal E_p(f)-\mathcal E_p(h))$; the $\log(N/\epsilon)$ comes from Markov's inequality with $\mathcal E_p(f_0)\le N^2$
  and $\mathcal E_p(f)-\mathcal E_p(h)\ge c\,\epsilon^pN^{-p}D_G^{-1}$ when $\|f-h\|_\infty>\epsilon$ (proof of Thm 1.3(b), p. 28).
- **GPZ Proposition 1.6 / 5.1** ($p=2$): $\mathbb E\tau_2(\epsilon)\le 4t_B|I|\log(N/\epsilon)$, $t_B=\max_{v\in I}\mathbb E_v\tau_B$;
  for $f_0=\mathbb 1_I$: $\mathbb E\tau_2(\epsilon)\ge\max\{(1-\epsilon)t_B|I|/2,\ |I|H_{|I|}\}$. **Remark 5.6** (p. 47): on the star
  (centre in $B$) a log factor is necessary in any bound with prefactor $|I|t_B$; "This example does not settle whether the
  logarithmic factor in the coarser worst-case bound of Theorem 1.3(b) can be removed."
- **GPZ §6** (p. 48): Question 6.1 (approximate monotonicity in $p$ of $T_p(G,B,\epsilon)$), Question 6.2 (graph-dependent bounds).
- ANP Theorem 1.7 ($p=\infty$, interior count $n$): $\mathbb E\tau^*(\epsilon)\le1+2n^3\log(ne/\epsilon)$; $\tau^*(\frac12)\ge cn^3$ on a
  segment. No-boundary: ANP Thm 1.2/1.9 ($n^{\beta_p}\log(n/\epsilon)$, sharp exponent). ANP Thm 5.1 (cycle, all $p$, any update
  sequence): $\mathrm{osc}(f_t)\ge\frac12$ for $t\le n^3/2048$. All lower bounds for $p\ge2$ in ANP and GPZ are at a fixed threshold;
  neither paper has a lower bound growing with $\log\frac1\epsilon$ for $p\ge2$.
- Openness check (2026-12-06): no other work; GPZ v2 states the log factor and the $|I|$-only bound as not established.

## 4. Case split
(a) $p=2$ (linear): tractable — a Green-function ($\ell^1$-drift) argument avoids both $\log n$ and $|B|$.
(b) $p>2$, every interior vertex of degree $\le2$ in $G$: the $p$-mean of $\le2$ numbers is their average, so (a) applies (covers ANP's extremal
    family for $p\ge3$, cycles/segments).
(c) $p>2$, constant boundary data: $h$ constant, dynamics of $f-h$ scale-invariant; one scale suffices; energy/Nash argument.
(d) $p>2$ general: the per-scale problem (from $h+\delta\mathbb 1_I$ down to $h+\frac\delta2\mathbb 1_I$) is not scale-invariant; this is
    the core difficulty (missing lemma ML below).
(e) interior-only (S2) for $p\ge2$: warm-up (every vertex updated once) + interior-only Poincaré / bottleneck estimates.
(f) $1<p<2$: outside the conjecture; not attacked.

## 5. Forbidden / false routes
- Energy decay + Markov/union bounds lose $\log(\Phi_0/\Phi_{\min})$: the energy gap $\Phi$ of a state with $\|f-h\|_\infty\ge\epsilon$
  can be $\asymp\epsilon^pn^{1-p}$ (path) while $\Phi_0$ is $\ge$ const, so any argument "rate $\times$ log of energy ratio" gives
  $\log n$. Removing $\log n$ needs a drift bounded below while $\|f-h\|_\infty\ge\epsilon$ (as in (a)) or a Nash-type decay.
- Rescaling $f-h$ (GPZ Cor. 1.4) is valid only for constant $h$ ($p\ne2$).
- A bound $C\,|I|\,t_B\log(1/\epsilon)$ is false (star; GPZ Rem. 5.6): only the worst case over graphs can be log-free.
- Linear potentials $\sum_vw(v)(f-h)(v)$ with fixed weights do not give per-state drift bounds for $p>2$ (the $p$-charge can
  concentrate on one vertex of a clique; constructor A §6) [heuristic].
- The literal "every $\epsilon>0$" statement is false (§2).

## 6. Claims ledger (proofs in constructor_A.md; nothing here is audited yet)
- C1 [proved, unaudited] (T1) $p=2$, $\epsilon\in(0,1)$: $\mathbb E\tau_2(\epsilon)\le 2n\,\mathrm{Tr}(\mathcal G)\lceil\log_2\frac1\epsilon\rceil\le2n^4\lceil\log_2\frac1\epsilon\rceil$,
  $\mathcal G$ the Green function of SRW killed on $B$, $n=|I|$; no $|B|$-dependence; order $n^4$ attained (lollipop).
- C2 [proved, unaudited] (C1) any $p>1$, every interior vertex has degree $\le2$ **in $G$** (boundary neighbours counted; with "$\le2$ interior
  neighbours" the claim is false for $p\in(1,2)$: $K_4$ with two boundary vertices, blind reconstruction §2): $\mathbb E\tau_p(\epsilon)\le 2n^3\lceil\log_2\frac1\epsilon\rceil$.
- C3 [proved, unaudited] (T2) (S2) for $p\ge2$: $\mathbb E\tau_p(\epsilon)\le2nH_n+C_pF_*(n,p,D)^{-1}\log\frac{2n}\epsilon\le C_p'n^{\beta_p}\log\frac{2n}\epsilon$,
  $n=|I|$, $D$ = interior average degree, uniform in $B$.
- C4 [proved, unaudited] (T3) reduction: $\mathbb E\tau_p(\epsilon)\le\sum_{k<\lceil\log_2(1/\epsilon)\rceil}(S^+(2^{-k})+S^-(2^{-k}))$, where $S^\pm(\delta)$ =
  mean time from $h\pm\delta\mathbb 1_I$ to $\|f-h\|_\infty\le\delta/2$. Hence (S1) follows from ML: $S^\pm(\delta)\le C_pn^{\beta_p}$ uniformly.
- C5 [proved, unaudited] (T4) $p\ge2$, constant boundary data: $\mathbb E\tau_p(\epsilon)\le nH_n+C_pF_*(n,p,D)^{-1}(1+\log D+\log\frac1\epsilon)$;
  $=O(n^3\log\frac2\epsilon)$ (no $\log n$) when $D=O(1)$.
- C6 [open] ML for $p>2$ with non-constant data. [numerical] on lollipops, brooms, dumbbells, binary trees ($n\le64$,
  $p\in\{2.5,3,4\}$, $\delta=2^{-k}$, $k\le10$): $\max_kS^+(2^{-k})/S^+(1)\le1.11$, not growing with $n$.
- C7 [open] removal of $\log D$ in C5 for dense graphs; $1<p<2$ interior-only analogue; a joint lower bound
  $c\,n^{\beta_p}\log\frac1\epsilon$ for $2<p<3$ (nonlinear extremal graphs) and $c\,n^4\log\frac1\epsilon$ at $p=2$.
- C8 [proved, unaudited] (Prop. L) cycle $C_{n+1}$ with one pinned vertex (value 0), $f_0=\mathbb 1_I$, any $p>1$, $n\ge2$,
  $\frac12e^{-n^2/1510}\le\epsilon\le\frac14$: $\mathbb E\tau_p(\epsilon)\ge\frac{n^3}{13}\log\frac1{2\epsilon}-1$ (second moment of the sine-mode martingale).
  With C2: on ANP's $p\ge3$ extremal family $\mathbb E\tau_p(\epsilon)\asymp n^3\log\frac1\epsilon$, so for $p\ge3$ the conjectured form is
  sharp in both $n$ and $\epsilon$. [numerical] the slope of $\mathbb E\tau$ in $\log\frac1\epsilon$ equals $n/\mu$ to $\le0.2\%$ ($n=16,32,64$).

## 7. Ledger updates
- 2026-12-06 04:25 PT — blind reconstruction (level 1, `blind_reconstruction.md`): T1 (C1) VALID; C1 (C2) VALID with the hypothesis
  "degree ≤ 2 in G" (wording fixed above); Prop. L (C8) VALID (independent proof with constant ≈ 0.147 instead of 1/13; ε ≤ 1/2 suffices);
  T3 (C4) VALID; T2 (C3) and T4 (C5) INCONCLUSIVE — no error found, but both rest on GPZ Prop. 3.9 (λ ≥ Φ_B/|I|) and the inequalities
  (U), (Br) of the unrefereed GPZ preprint, which were not re-derived. Hostile audit + literature pending.
