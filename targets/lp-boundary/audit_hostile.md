# Hostile audit — lp-boundary (P142-Q2), constructor A

Author: Curated by Paata Ivanisvili. Role: hostile auditor with literature duty. Date: 2026-12-06.

**Audited version.** `targets/lp-boundary/constructor_A.md` at commit `2994394` (sha256 prefix `631399c9a8069eb0`, unchanged in
the working tree) with `code_A/`; `NOTE.md` sha256 prefix `5c37d98fd2aa2b25`.
**Sources.** ANP = arXiv:2508.19411 (`data/src/P142/main.tex`). GPZ = arXiv:2512.05424v2 (e-print read in `/tmp`). Gan =
arXiv:2609.03856 (e-print read in `/tmp`). EPP = D. Elboim, Y. Peres, R. Peretz, *The asynchronous DeGroot dynamics*, Random
Structures Algorithms 65 (2024), arXiv:2209.05764 (e-print read in `/tmp`). Web searches: asynchronous DeGroot dynamics with stubborn
agents, randomized Gauss–Seidel for Laplacian systems, lower bounds for averaging processes.
**Simulations.** Independent code (not `code_A`), kept outside the repository in `/tmp/audit_h/sim/`; the kernel is reproduced in
Appendix B. No git write command was run, and this is the only file written.

## 0. Verdicts

| claim | constructor label (NOTE ledger) | verdict | novelty |
|---|---|---|---|
| (1) $p=2$: $\mathbb E\tau\le2n\,\mathrm{Tr}\,\mathcal G\lceil\log_2\frac1\epsilon\rceil\le2n^4\lceil\log_2\frac1\epsilon\rceil$, no $\log n$, no $\lvert B\rvert$; $n^4$ attained | T1 (C1) | **VALID** | **NEW**, incremental (mechanism known, §3.5) |
| (2) every interior degree $\le2$, any $p$: $2n^3\lceil\log_2\frac1\epsilon\rceil$ | Cor 1 (C2) | **VALID** | **NEW**, minor (immediate from T1) |
| (3) pinned cycle: $\mathbb E\tau_p(\epsilon)\ge\frac{n^3}{13}\log\frac1{2\epsilon}-1$ for $\frac12e^{-n^2/1510}\le\epsilon\le\frac14$; joint sharpness for $p\ge3$ | Prop L (C8) | **VALID** (vacuous for $n\le32$, edit F4) | **NEW** in this literature; standard method (Wilson's) |
| (4) $p\ge2$: $2nH_n+C_pn^3D^{\theta_p}\log\frac{2n}\epsilon$, uniform in $\lvert B\rvert$ | T2 (C3) | **VALID** | **NEW** as a statement (GPZ explicitly decline it); proof is GPZ's plus one new lemma |
| (5) constant boundary data, $p\ge2$: $\log n$ replaced by $\log D$ | T4 (C5) | **VALID** | **NEW** |
| (6) reduction of the conjecture to a per-scale lemma | T3, ML (C4, C6) | T3 **VALID**; ML is **open** and correctly tagged | T3 **KNOWN** technique (dyadic restart); ML open |

**No fatal error found.** I re-derived every inequality and constant in T1, Cor 1, Prop L, Lemmas 3.1–3.3, Prop 3.4, T2,
Lemmas 5.1–5.2, T4 and T3 (§2). Simulations agree with every bound (§4). None of the edits below changes a statement.

**Requested edits (minor, fully specified).**
- **F1 (T1 numerics: §2 "Sharpness" and §7).** `code_A/bdyn.py::lollipop_bd` attaches a second boundary vertex to clique vertex 0.
  On those "lollipops" $t_B\approx m^2$ and $nt_B/n^4\le0.016$, so they do not probe the $n^4$ regime that the preceding sentence is
  about. Rename them, and add the single-boundary lollipop: there $nt_B\approx0.13n^4$, and
  $\mathbb ET(\epsilon)/(2n\,\mathrm{Tr}\,\mathcal G\lceil\log_2\frac1\epsilon\rceil)=0.33$–$0.35$ for $n=16,\dots,64$ and
  $\epsilon=2^{-1},\dots,2^{-16}$ (§4.1).
- **F2 (T1 novelty: §0 item 1).** Cite EPP Thm 2.1(b) / Thm 1.2(i). It is boundary-free and log-free, with the same dyadic restart,
  and GPZ quote it in their §1 background as $\mathbb E\tau_2^{\rm cons}(\epsilon)\le4n^3D\lceil\log_2\frac1\epsilon\rceil$. Also state
  that GPZ's own proof of their Thm 1.3(a) already gives a log-free bound at $p=2$. That proof uses the potential
  $\lVert g\rVert_{p-1}$ and optional sampling between dyadic times; its drift inequality (GPZ Prop. 3.1) is stated only for
  $1<p<2$, but it holds at $p=2$ by a three-line argument (Appendix A). The resulting constant is $\sum_{v\in I}\deg v$, which grows
  with $\lvert\partial E\rvert$. What is new in T1 is therefore the Green weighting $\mathcal G(v,v)$, which makes the bound
  $\lvert B\rvert$-free and graph-dependent.
- **F3 (T1 corollaries the constructor missed; optional, both one line).**
  (a) $\mathcal G(v,v)\le1+d_I(v)$ if $k_v\ge1$ and $\mathcal G(v,v)\le n\,d_I(v)$ if $k_v=0$ (the two cases of Step 4). Hence
  $\mathrm{Tr}\,\mathcal G\le n+2n\lvert E_I\rvert\le2n^2D$ and
  $\mathbb E\tau_2(\epsilon)\le4n^3D\lceil\log_2\frac1\epsilon\rceil=4F_*(n,2,D)^{-1}\lceil\log_2\frac1\epsilon\rceil$. Since
  $n^3D\le\lvert V\rvert^3D_G$, this removes the logarithm from GPZ Thm 1.3(b) at $p=2$, which is the bound GPZ Rem. 5.6 asks about.
  T1 as written removes it only from the coarser Thm 1.2(b) ($\lvert V\rvert^4$). The refined bound is sharp in $(n,D)$ at fixed
  $\epsilon$ by the lower bound in GPZ Thm 1.3, whose instances have a single pinned vertex (GPZ Thm 4.2).
  (b) $R_{\rm eff}(v\leftrightarrow B)\le\mathrm{dist}(v,B)\le\mathrm{Diam}(G)$ gives $\mathrm{Tr}\,\mathcal G\le2\lvert E\rvert\mathrm{Diam}(G)$, hence
  $\mathbb E\tau_2(\epsilon)\le4\lvert I\rvert\,\lvert E\rvert\,\mathrm{Diam}(G)\lceil\log_2\frac1\epsilon\rceil$. This is the log-free form of the bound
  $8\lvert I\rvert\lvert E\rvert\mathrm{Diam}(G)\log(\lvert V\rvert/\epsilon)$ displayed in GPZ Question 6.2, and the exact Dirichlet
  analogue of EPP Thm 2.1(b).
- **F4 (Prop L).** The range $\{\epsilon\le\frac14:\log\frac1{2\epsilon}\le n^2/1510\}$ is nonempty iff $n^2\ge1510\log2=1046.6$, i.e.
  $n\ge33$. Replace "Let $n\ge2$" by "Let $n\ge33$", or say that the statement is vacuous for $n\le32$. The hypothesis $\epsilon\le\frac14$
  is never used (the proof works verbatim for every $\epsilon<\frac12$ in the range).
- **F5 (T3).** The parenthetical "(finite, e.g. by T2 after an affine change of variables)" covers only $p\ge2$. For $1<p<2$ cite
  GPZ Thm 1.2(a); finiteness is not needed for the inequality in any case.
- **F6 (cosmetic).** $\psi$ denotes the boundary data in the proof of T2 and the sine mode in Prop L ($\varphi$ elsewhere).

## 1. Conventions (checked)

- $G$ is finite, simple and connected, with $V=I\sqcup B$ and $I,B\ne\varnothing$. The constructor deletes edges inside $B$. ANP §1.3
  assumes there are none; GPZ allow them. Such edges enter neither an update (only interior vertices update, and their neighbourhoods
  are unchanged) nor $\tau$, and they add a constant to $\mathcal E_p$, so deleting them is harmless.
- **Boundary fixed; interior updated uniformly at random.** ANP §1.3: "$v_t$ is chosen uniformly from $V$ [ANP's interior] … opinions
  at boundary vertices are never updated". GPZ eq. (1): "$v_t\in I$ uniformly, independently at random". Constructor §1 has
  $(v_t)$ i.i.d. uniform on $I$; `code_A` and my code draw from the interior only. ✓
- **$\tau_p(\epsilon)=\min\{t\ge0:\lVert f_t-h\rVert_\infty\le\epsilon\}$**, with the sup over $V$ (equal to the sup over $I$, since
  $f_t=h$ on $B$). This is ANP's $\tau^*_p$ and GPZ's $\tau_p$. ✓
- $n=\lvert I\rvert$ (ANP's normalization). GPZ write $n=\lvert V\rvert$; below this is $N$. $D=\max\{1,2\lvert E_I\rvert/n\}\in[1,n]$
  is the interior average degree; GPZ's $D_G=2\lvert E\rvert/\lvert V\rvert$. The data are $f_0\in[0,1]^V$ in both papers. ✓
- **Range of $\epsilon$.** ANP's conjecture "for every $\epsilon>0$" is literally false near $\epsilon=1$: with zero data and
  $f_0=\mathbb 1_I$, $\tau(\epsilon)\ge1$ for all $\epsilon<1$, while $\log\frac1\epsilon\to0$. NOTE's reading $\epsilon\in(0,\frac12]$ is the
  correct one and matches GPZ. T1 and C1 are stated for $\epsilon\in(0,1)$; that is fine because $\lceil\log_2\frac1\epsilon\rceil=1$ on
  $[\frac12,1)$.
- **Facts (P1)–(P5), (H), (M), (S), (SM), (Env), (CC).** Re-derived. (Env) in fact gives $\tau\le\max(\tau^+,\tau^-)$, which is stronger
  than the stated $\tau^++\tau^-$.

## 2. Proof audit

### 2.1 T1 ($p=2$)
- **Step 1.** By (P5) the update is linear, so $e_t=f_t-h$ follows the zero-data dynamics. From $\lvert e_0\rvert\le1$, (M) applied
  to $\pm G$ together with linearity gives $-G_t\le e_t\le G_t$. ✓
- **Step 2.** Homogeneity, (M) and (SM) give $\mathbb ET(2^{-k})\le\mathbb ET(2^{-k+1})+\mathbb ET(\frac12)$, and induction gives
  $\mathbb ET(\epsilon)\le K\,\mathbb ET(\frac12)$. ✓
- **Step 3.** $P$ restricted to $I$ has spectral radius $<1$ (connectivity and $B\ne\varnothing$), so $\mathcal G=(\mathrm{Id}-P)^{-1}$ and
  $g=\mathcal G Lg$ on $I$. Also $\mathcal G(x,v)=\mathbb P_x(\tau_v<\tau_B)\mathcal G(v,v)\le\mathcal G(v,v)$, which gives (2.1). The
  drift is $\frac1n\sum_v\mathcal G(v,v)LG_t(v)\ge\frac1n\max G_t>\frac1{2n}$ before $T(\frac12)$. $N_t$ is a supermartingale, so
  $\mathbb E[t\wedge T]\le2n(M_0-\mathbb EM_{t\wedge T})\le2n\,\mathrm{Tr}\,\mathcal G$, and monotone convergence finishes. ✓
- **Step 4.** $\mathcal G(v,v)=1/\mathbb P_v(\tau_B<\tau_v^+)=\deg(v)R_{\rm eff}(v\leftrightarrow B)$ (numerically confirmed to
  $3\cdot10^{-9}$ on every test graph). Rayleigh monotonicity gives $R\le1/k_v$, respectively $R\le\ell\le n$, so
  $\mathrm{Tr}\,\mathcal G\le n^2(n-1)<n^3$. Finally $t_B\le\mathrm{Tr}\,\mathcal G\le nt_B$. ✓
- **Sharpness of $n^4$ at fixed $\epsilon$.** The converse in GPZ Prop. 1.6 (zero data, $f_0=\mathbb 1_I$, every $\epsilon\in(0,1)$) is
  $\mathbb E\tau_2(\epsilon)\ge\max\{(1-\epsilon)t_B\lvert I\rvert/2,\ \lvert I\rvert H_{\lvert I\rvert}\}$. On the lollipop with a single boundary
  vertex at the far end of the path, $t_B\ge c\,m^2L$ (at $m=L=16$: $t_B=4384$ against $m^2L=4096$). ✓ The joint form
  $n^4\log\frac1\epsilon$ at $p=2$ is not proved; the constructor's §8 item 4 correctly lists it as open.
- **Comparison with GPZ Prop. 1.6.** The two bounds are incomparable, as claimed. On the star whose centre is the boundary, T1 gives
  $2n^2$ per scale while the truth is $nH_n$ (measured $1585$ against $256H_{256}=1568$). On the lollipop $\mathrm{Tr}\,\mathcal G\approx t_B$,
  so T1 beats $4t_Bn\log(N/\epsilon)$ by the logarithm.

### 2.2 Corollary 1
- (P4): when $\deg v\le2$, $m_v$ is the neighbour average for every $p$, so the dynamics and $h$ coincide with those at $p=2$.
- The components of $G[I]$ are paths; a cycle component would have no boundary neighbour, contradicting connectivity.
- Per path component, $\mathrm{Tr}\,\mathcal G=m^2$ with one boundary end and $m(m+2)/3$ with two (both re-summed), so
  $\mathrm{Tr}\,\mathcal G\le n^2$. ✓
- The midrange of at most two values is also their average, so C1 holds for ANP's $p=\infty$ dynamics with boundary as well. On this
  class it improves ANP Thm 1.7(b), $1+2n^3\log\frac{ne}\epsilon$, to $2n^3\lceil\log_2\frac1\epsilon\rceil$.

### 2.3 Proposition L
Every step was checked:
- (i) The dynamics is linear for every $p$ (and for $p=\infty$). $h\equiv0$, $G_t$ is concave on $\{0,\dots,n+1\}$, and $M_t$ is
  nonincreasing.
- (ii) $L\psi=\mu\psi$ with $\mu=1-\cos\frac\pi{n+1}\le\frac{\pi^2}{2(n+1)^2}$, and $\mu/n\le\frac14$ (equality at $n=2$).
- (iii) $\mathbb E[Y_{t+1}\mid\mathcal F_t]=(1-\frac\mu n)Y_t$ (summation by parts with $P$ symmetric on $I$ and zero boundary).
- (iv) Concavity gives $G\ge Mm_x/(n+1)$, and nonincreasing slopes give $LG(v)\le M/m_v$. Also
  $\frac{2m_x}{n+1}\le\psi(x)\le\frac{\pi m_x}{n+1}$, $\sum_xm_x^2\ge n^3/12$ (both parities), $Y\ge nM/24$ and $Y\le SM$.
- (v) The conditional variance is at most $\frac1n\max_v(\psi LG)\sum_v\psi LG\le\frac{24\pi\mu}{n^2(n+1)}Y^2$. With
  $(1-\frac\mu n)^{-2}\le\frac{16}9<2$ this gives $\mathbb EZ_t^2\le S^2(1+\eta)^t$.
- (vi) $\eta t_\epsilon\le\frac{48\pi}{1510}\frac n{n+1}<0.0999$. Chebyshev gives $4(e^{0.1}-1)=0.4207<0.43$. On $\{Z_{t_\epsilon}>S/2\}$,
  $M_{t_\epsilon}\ge Y_{t_\epsilon}/S>\epsilon$, and since $M$ is nonincreasing, $\tau>t_\epsilon$. Hence $\mathbb E\tau\ge0.57\,t_\epsilon$.
- (vii) $-\log(1-x)\le\frac43x$ on $[0,\frac14]$ (convexity, and $-\log\frac34=0.2877\le\frac13$). Also $\frac3{2\pi^2}=0.152\ge\frac17$ and
  $0.57/7=0.0814\ge\frac1{13}$. ✓

**Relation to prior instances.** Up to $f\mapsto1-f$ and identifying the two endpoints, the instance is exactly the converse example
of ANP Thm 1.7: the segment with boundary values 1 and interior 0, where ANP prove $\tau^*(\frac12)\ge cn^3$ for every update sequence.
GPZ Thm 4.2 transfers ANP's cycle example by pinning a minimum vertex, again at $\epsilon=\frac12$. Prop L adds the factor
$\log\frac1{2\epsilon}$.

**Scope of "sharpness".** On this family, C1 and Prop L together give $\mathbb E\tau_p(\epsilon)\asymp n^3\log\frac1\epsilon$ for
$\frac12e^{-n^2/1510}\le\epsilon\le\frac14$. Hence $\sup_{G,f_0}\mathbb E\tau_p(\epsilon)\ge\frac{n^3}{13}\log\frac1{2\epsilon}-1$ in that range.
For $p\ge3$ ($\beta_p=3$) this shows that the conjectured form $C_pn^{\beta_p}\log\frac1\epsilon$ cannot be improved in either factor, as
claimed. The conjectured upper bound itself is still open; T2 gives it up to $\log n$. For $2\le p<3$ the family is not extremal
($n^3\ll n^{\beta_p}$); the constructor says so.

**The range is an artifact of the crude variance bound.** Numerically $\mathrm{Var}\,Z_{t_\epsilon}/S^2\approx5\cdot10^{-5}$–$1.5\cdot10^{-4}$
against the bound $e^{\eta t_\epsilon}-1\approx0.10$, and the inequality holds at every tested $\epsilon$ down to $10^{-6}$, far outside the
range (§4.2). Removing the range would need a restart argument; that is not required.

### 2.4 Theorem 2
- **Lemma 3.1 (warm-up).** For interior edges, $\mathsf D(a,b)=\lvert a\rvert^p+(p-1)\lvert b\rvert^p-pU(b)a\le2p$ on $[-1,1]^2$. For the
  boundary edges at $v$, convexity gives $\mathsf B_v\le((\Psi^v)'(x)-(\Psi^v)'(y))(x-y)$. The first-order conditions at the last
  update of $v$ (fixed boundary values, no change of $f(v)$ afterwards) bound this by $2p\,d_I(v)$. Total
  $2p\lvert E_I\rvert+2pA=6p\lvert E_I\rvert$. ✓ This lemma is the genuinely new ingredient: it is exactly where $\lvert B\rvert$ disappears.
- **Lemma 3.2.** A shortest path to $B$ has length $\ell\le n$. Split $\deg=k_v+d_I$: the $k_v$ part is exactly the boundary-edge energy.
  This gives $1+An^{p-1}\le2n^pD$. ✓
- **Lemma 3.3, compared line by line with the GPZ Lemma 3.8 source.** GPZ use ranks in $V$ with $\phi(i)=(N+1-i)/N$ and bound $F$ via
  $2\lvert E\rvert=ND_G$. The interior-rank version works:
  - $\gamma_{ij}\ge0$ on every $\partial_S$ edge, including edges to $B$ and to $I\setminus S$, and $\gamma=0$ on edges missing $S$, so
    (R) holds.
  - At most $n$ edges of $E_S$ have a given rank gap, and $\lvert E_I\rvert D^{-s}\le\frac12nD^{1-s}$; also $(1-s)(1-\alpha)=1-2\alpha$.
  - For $\alpha\ge\frac12$, Chebyshev's sum inequality (via (d)) and Hölder (via $\alpha/(1-\alpha)\ge1$) give $m(S)\le(1+4n)w$, the same
    $1/(5n^2)$ as GPZ.
  - GPZ Prop. 3.9 really has $\lambda_D\ge\Phi_B/\lvert I\rvert$: its proof orders only interior vertices (checked in the source). ✓
- **Prop. 3.4.** Steps (i)–(iii) follow from (U), (Br) and the Bregman form. In Case 1, (c) is $p$-superharmonicity, (d) holds by the
  ordering, and $a^\alpha=\lvert\nabla f\rvert^{p-2}$. In Case 2, the rate ratio is $(n/D)^{(p-2)/(p-1)}\ge1$ for $p<3$, using
  $D\le n$ (true because $2\lvert E_I\rvert/n\le n-1$), and the claim holds trivially for $p\ge3$. ✓
- **Theorem 2.** Markov's inequality with $A_0=3pn^{p+1}/(c\epsilon^p)$ (uses $D\le n$), then
  $\sum_t\min(1,A_0e^{-ct})\le(\log A_0+1)/c+2$. All constants depend on $p$ only, so the bound is uniform in $\lvert B\rvert$. ✓
- **Content.** In GPZ Thm 1.3(b), $\lvert V\rvert$ enters in four places: the initial energy $\mathcal E_p(f_0)\le\lvert E\rvert$ (replaced by
  Lemma 3.1), path lengths in the Poincaré inequality, ranks in the spectral gap, and $1/\lvert I\rvert$ versus $1/\lvert V\rvert$. The last
  three replacements are routine.

### 2.5 Theorem 4
- The reduction to the zero-data process from $\mathbb 1_I$ (oddness of $U$, (M)) is valid.
- **Lemma 5.1.** Boundary edges contribute exactly $G(v)^p$ to $Q$. Hölder on $E_I$ gives $(3p)^{2/p}+2^{1-2/p}\le3p+2$, and
  $P\le\min\{2n^pD\mathcal E,\ A+\mathcal E\}$. $r$ is nondecreasing.
- **Lemma 5.2.** The potential $\Psi$ is concave, its left derivative is $\ge1/r(x)$, and $\Psi\ge-a/r(a)$, so optional stopping
  applies. ✓
- **Crossover computation.** The crossover is $x_c=\lambda^{1/\gamma}A'$, and the integral bound is
  $\lambda^{-1}(\gamma^{-1}+\log_+(x_c/a))$. In Case 1, $\lambda_I^{p/2}A_1/a\le C_pD^{1-p\theta_p/2}\epsilon^{-p}\le C_pD\epsilon^{-p}$: the
  powers of $n$ cancel. In Case 2 the ratio is $\le\frac{1+3p}2\epsilon^{-p}$. Also $n\kappa^{-1}\le CF_*^{-1}$ and
  $a/r(a)\le\frac n{c_p}(\lambda_I^{-1}+\kappa^{-1})$. ✓
- As stated, the gain over T2 is only for $D\ll n$; for dense interiors $\log D\asymp\log n$.

### 2.6 Theorem 3 and ML
- $h+\delta\mathbb 1_I$ is superharmonic, and the restart via (M) and (SM) is valid. ✓
- $S^\pm(\delta)\ge nH_n$, because every interior vertex must be updated, so T3 is lossy on star-like graphs. This is harmless for
  the conjecture.
- ML is correctly tagged [open].

## 3. Literature

### 3.1 What GPZ v2 proves and what it declines
**Proves:**
- Thm 1.2: $\mathbb E\tau_p(\epsilon)\le C_pN^{\beta_p}\epsilon^{-(2-p)/(p-1)}$ for $1<p<2$ and $C_pN^{\beta_p}\log(N/\epsilon)$ for $p\ge2$,
  with $N=\lvert V\rvert$ and $\epsilon\in(0,\frac12]$. Lower bounds: jointly in $N$ and $\epsilon$ for $p<2$; at $\epsilon=\frac12$ only for
  $p\ge2$, valid for every update sequence.
- Thm 1.3: the same with $F_*(N,p,D_G)$.
- Cor 1.4: constant data, **only $1<p<2$**, via dyadic affine rescaling.
- Prop 1.6 ($p=2$): $4t_B\lvert I\rvert\log(N/\epsilon)$, with converse $\max\{(1-\epsilon)t_B\lvert I\rvert/2,\lvert I\rvert H_{\lvert I\rvert}\}$.
- Thm 4.2: ANP's fixed-threshold examples transferred by pinning a minimum vertex.
- §4.2: lower bounds in $\epsilon$ only for $p<2$ (the four-vertex example and the joint construction).
- §5 ($p=2$): $\frac1\gamma\le t_B<\frac{\log(4\lvert I\rvert)}\gamma$. The Green kernel is used only for this comparison; there is no trace
  bound and no potential argument.

**Declines or leaves open:**
- "We do not claim an $\lvert I\rvert$-only bound when the boundary can be arbitrarily larger than the interior" (§1.1).
- "For $p\ge2$ and fixed $\epsilon$, they match up to the logarithmic factor."
- Rem. 5.6: "This example does not settle whether the logarithmic factor in the coarser worst-case bound of Theorem 1.3(b) can be
  removed."
- **Question 6.1:** approximate monotonicity in $p$ of $T_p(G,B,\epsilon)=\sup_{f_0}\mathbb E\tau_p(\epsilon)$. None of the six claims
  addresses it, except that C1 makes $T_p(G,B,\epsilon)$ exactly independent of $p$ when every interior degree is $\le2$, which is
  consistent with the question.
- **Question 6.2:** graph-dependent bounds. It derives $8\lvert I\rvert\lvert E\rvert\mathrm{Diam}(G)\log(N/\epsilon)$ at $p=2$ from
  Prop 1.6 and asks about $p>2$. T1 gives the log-free $p=2$ form (F3(b)); $p>2$ remains open.

**Relevant to F2:** GPZ's §1 background quotes EPP Thm 2.1(b) (no boundary, log-free). GPZ's proof of Thm 1.3(a) for $p<2$ uses
$M_t=\lVert g_t\rVert_{p-1}$, the drift $\ge c\,N^{-2}\lVert g_t\rVert_\infty^{1/(p-1)}$ (Prop 3.1), and optional sampling between
$T_{k-1}$ and $T_k$. This is the T1 template.

### 3.2 ANP
- Thm 1.7 ($p=\infty$ with boundary): $\mathbb E\lVert f_t-h\rVert_1\le ne^{-t/(2n^3)}$ and $\mathbb E\tau^*\le1+2n^3\log\frac{ne}\epsilon$; converse
  $\tau^*(\frac12)\ge cn^3$ on the segment.
- Thm 1.9 (no boundary): $C_pF^{-1}\log(n/\epsilon)$, with a converse at $\epsilon=\frac12$.
- Thm 5.1: the cycle, fixed threshold.
- Question 6.2 states the conjecture.
- The TeX source (not the compiled paper) contains a commented-out, unproved remark that for $p=\infty$ consensus on the cycle and
  barbell "it takes order of $n^3\log\frac1\epsilon$", with an authors' note to remove the $\epsilon$-dependence. It is not a published
  result, and it concerns consensus without boundary.
- None of the six claims is in ANP.

### 3.3 Gan (arXiv:2609.03856)
Gan treats only boundary-free consensus: graph dependence (boxes, trees, expanders), a diameter lower bound at $p=\infty$, and
$T_p(G,\epsilon)\le C_p\log(en/\epsilon)T_2(G,\epsilon)$ for $p\ge2$. Gan refers to GPZ for the Dirichlet version. None of the six claims is
in Gan.

### 3.4 EPP and other $p=2$ literature
- **EPP** (no boundary). Thm 1.2(i): $\mathbb E\tau_\epsilon\le4\Delta n^2\lceil\log_2\frac1\epsilon\rceil$ in continuous time. Thm 2.1(b) is the
  diameter form. The proof is a Nash-type decay plus dyadic restarts. The lower bounds (§5) are at a fixed threshold, from first
  moments of an eigenvector.
- **Randomized Gauss–Seidel** (Leventhal–Lewis 2010; Griebel–Oswald 2012; Avron–Druinsky–Gupta, arXiv:1304.6475) gives
  $\mathbb E\lVert x_m-x^*\rVert_A^2\le(1-\lambda_{\min}/n)^m\lVert x_0-x^*\rVert_A^2$. Converted to a sup-norm hitting time, this costs
  $\log(n/\epsilon)$.
- **Stubborn-agent and leader consensus** (e.g. arXiv:1812.08881 and references) bounds exponential rates by hitting times, which
  gives $t_B\log(n/\epsilon)$-type times. The "stubborn agents" voter-model papers study a different (discrete) dynamics.
- **Method for Prop L:** Wilson's eigenfunction second-moment method (D. B. Wilson, Ann. Appl. Probab. 2004; Levin–Peres,
  *Markov Chains and Mixing Times*, 2nd ed., Thm 13.28). The averaging-process literature uses it for mixing lower bounds without
  boundary (e.g. Quattropani–Sau, arXiv:2106.09552).

### 3.5 Per-claim novelty
1. **T1 — NEW, incremental.** It is not stated in GPZ, ANP, Gan or EPP, nor in the randomized Gauss–Seidel or stubborn-agent work
   found. GPZ explicitly leave the logarithm question open (Rem. 5.6). The mechanism is known: a potential whose drift is
   $\ge c\max g$, plus dyadic optional stopping, appears in EPP (no boundary) and in GPZ's proof of Thm 1.3(a). At $p=2$ that
   scheme already removes the log, with a $\lvert\partial E\rvert$-dependent constant (Appendix A). The new content is the Green
   weighting ($\lvert B\rvert$-free, trace form) and F3.
2. **Cor 1 — NEW, minor.** It is immediate from T1, and it improves ANP Thm 1.7(b) on this class.
3. **Prop L — NEW in this literature.** Every $p\ge2$ lower bound in ANP (Thm 1.7 converse, Thm 5.1, Thm 1.9 converse), GPZ
   (Thm 1.2/1.3 converses, Thm 4.2, and Prop 1.6, whose converse even decreases in $1/\epsilon$), EPP and Gan is at a fixed threshold.
   The technique is standard (Wilson's method).
4. **T2 — NEW as a statement**, since GPZ explicitly decline it. The proof is GPZ §3 with the warm-up Lemma 3.1 (new) and routine
   interior replacements.
5. **T4 — NEW.** GPZ Cor 1.4 covers only $1<p<2$, and ANP Thm 1.9 (no boundary) and Gan keep $\log(n/\epsilon)$. The Nash-type branch is
   in the spirit of EPP's $p=2$ argument.
6. **T3 — KNOWN technique.** It is the dyadic restart of EPP Thm 2.1(b) and GPZ Thm 1.3(a) and Cor 1.4, with comparison to
   $h+\delta\mathbb 1_I$ in place of rescaling. ML is open and appears nowhere in the literature.

## 4. Simulations (evidence only)

The kernel (Appendix B) runs the monotone process from a superharmonic $f_0\ge h$ and tracks $\max_I(f_t-h)$ exactly. Lazy arg-max
recomputation is valid because $f_t-h$ is pointwise nonincreasing. $\mathcal G$, $t_B$ and $R_{\rm eff}$ come from dense inverses.
For $p\ne2$, $m_v$ is computed by safeguarded Newton iteration with bisection; for degree $\le2$ it is the exact average. $h$ comes
from Gauss–Seidel; instances where $2000$ further sweeps moved $h$ by more than $10^{-9}$ were discarded.

### 4.1 T1 ($p=2$, zero data, $f_0=\mathbb 1_I$; $T(\epsilon)$ dominates $\tau_2(\epsilon)$ for every $f_0$ by Step 1)

| graph | $n$ | $\lvert B\rvert$ | $\mathrm{Tr}\,\mathcal G$ | $t_B$ | $nt_B/n^4$ | $\mathbb ET(\frac12)$ | GPZ lower $t_Bn/4$ | $\mathbb ET(\epsilon)/(2n\mathrm{Tr}\mathcal G\lceil\log_2\frac1\epsilon\rceil)$, $\epsilon=2^{-1},2^{-4},2^{-8},2^{-16}$ | runs |
|---|---|---|---|---|---|---|---|---|---|
| lollipop, 1 boundary vertex, $m=L=8$ | 16 | 1 | 597.2 | 592 | 0.145 | 6718 | 2370 | 0.352, 0.333, 0.330, 0.329 | 200 |
| same, $m=L=16$ | 32 | 1 | 4397 | 4384 | 0.134 | 9.83e4 | 3.51e4 | 0.349, 0.341, 0.339, 0.339 | 200 |
| same, $m=L=24$ | 48 | 1 | 1.447e4 | 1.445e4 | 0.131 | 4.84e5 | 1.73e5 | 0.348, 0.343, 0.342, 0.342 | 200 |
| same, $m=L=32$ | 64 | 1 | 3.389e4 | 3.386e4 | 0.129 | 1.51e6 | 5.42e5 | 0.348, 0.344, 0.343, 0.343 | 100 |
| `code_A` "lollipop" (2 boundary vertices), $m=L=8$ | 16 | 2 | 95.65 | 66.4 | 0.016 | 787 | 266 | 0.257, 0.237, 0.233, 0.231 | 200 |
| same, $m=L=32$ | 64 | 2 | 1408 | 1027 | 0.004 | 4.60e4 | 1.64e4 | 0.255, 0.252, 0.251, 0.251 | 200 |
| path, boundary at one end | 64 | 1 | 4096 | 4096 | 0.016 | 1.99e5 | 6.55e4 | 0.379, 0.305, 0.293, 0.287 | 200 |
| star, centre = boundary | 256 | 1 | 256 | 1 | 0 | 1585 | 64 | 0.012, 0.003, 0.002, 0.001 | 400 |
| $K_m$ + one boundary edge, $m=32$ | 32 | 1 | 1053 | 1024 | 0.031 | 2.28e4 | 8190 | 0.339, 0.337, 0.337, 0.337 | 200 |

What the table shows:
- The bound holds everywhere, and its constant is stable in $n$ and $\epsilon$ on the $n^4$ family: T1 is within a factor $\approx3$
  of the measured $\mathbb ET(\epsilon)$ at every tested $\epsilon$, and $\mathbb ET(\frac12)$ is $\approx2.8$ times GPZ's lower bound
  $t_Bn/4$.
- The `code_A` lollipop reproduces the constructor's $0.254/0.253/0.255$, but at $nt_B/n^4\le0.016$ (F1).
- The star shows T1's $n/\log n$ looseness ($\mathbb ET=nH_n$).
- $\mathrm{Tr}\,\mathcal G\le2n^2D$ (F3a) held on every graph (path $n=16$, 32 also run: ratios $0.29$–$0.38$).

### 4.2 Prop L and C1 (pinned cycle, $f_0=\mathbb 1_I$)
The fitted slope of $\mathbb E\tau$ in $\log\frac1\epsilon$ equals $n/\mu$ to 4 digits for $n=40,64,100,128$ (400/300/200/200 runs).
Across all 9 tested $\epsilon\in[10^{-6},\frac14]$:
- $\min\mathbb E\tau/\text{lower}=2.97,\ 2.91,\ 2.88,\ 2.87$;
- $\max\mathbb E\tau/\text{upper}=0.248$ (C1: $\frac23n^2(n+2)\lceil\log_2\frac1\epsilon\rceil$).

Selected rows ("in range" means $\epsilon\ge\frac12e^{-n^2/1510}$):

| $n$ | $\epsilon$ | in range | $\mathbb E\tau$ | lower $\frac{n^3}{13}\log\frac1{2\epsilon}-1$ | upper (C1) |
|---|---|---|---|---|---|
| 40 | 0.25 | yes ($\epsilon\ge0.173$) | 2.22e4 | 3.41e3 | 8.96e4 |
| 64 | 0.05 | yes ($\epsilon\ge0.033$) | 1.78e5 | 4.64e4 | 9.01e5 |
| 100 | 1e-3 | yes ($\epsilon\ge6.7\cdot10^{-4}$) | 1.48e6 | 4.78e5 | 6.80e6 |
| 128 | 1e-5 | yes ($\epsilon\ge9.7\cdot10^{-6}$) | 5.07e6 | 1.75e6 | 2.41e7 |
| 128 | 1e-6 | no | 6.07e6 | 2.12e6 | 2.84e7 |

Martingale checks at $t=t_\epsilon$ (smallest admissible $\epsilon$):
- $\mathbb EZ_t/S\in[0.9994,1.0002]$;
- $\mathrm{Var}Z_t/S^2=1.5\cdot10^{-4},\ 9.2\cdot10^{-5},\ 6.5\cdot10^{-5},\ 5.2\cdot10^{-5}$ against the bound $\approx0.10$;
- $\mathbb P(Z_t\le S/2)=0$ empirically.

(P4) was checked with a root finder: the $p$-mean of two values minus their average is $0$ for $p\in\{1.3,3,4,7\}$.

### 4.3 T2 ingredients and $\lvert B\rvert$-uniformity
- **Lemma 3.1.** 150 random instances per $p\in\{2,3,4\}$: $n\in[3,24]$; interior = spanning path + $G(n,q)$ with
  $q\in\{0,0.1,0.3,1\}$; $k\in\{1,5,50,500\}$ boundary vertices attached to a hub or to random vertices; data in $\{0,1\}$ or uniform;
  $f_0$ uniform, $0/1$, or $\mathrm{round}(1-h)$. The maximum of $\Phi(f_{T_1})/(6p\lvert E_I\rvert)$ was $0.015$, $0.006$, $0.002$.
- **Lemma 3.3.** 80 instances per $p\in\{2.5,3,4\}$ (paths, lollipops, random graphs; $f$ = state of the "+" process at a random
  time). The minimum of (true Dirichlet gap of the weights $\lvert\nabla f\rvert^{p-2}$)/$\lambda_I$ was $6.8$, $10.3$, $10.0$, using the
  explicit $\lambda_I=\big(n(1+2C_\alpha nD^{1-2\alpha})\big)^{-1}$ with $C_\alpha=(\frac1{1-s}+\frac12)^{1-\alpha}$ for $p<3$, and $1/(5n^2)$
  for $p\ge3$.
- **$\lvert B\rvert$-uniformity ($p=3$).** Lollipop $m=L=8$ ($n=16$), $b_0=0$ at the path end, plus $k$ extra boundary vertices with
  uniform data attached to random interior vertices; $\mathbb E\tau^+$ at $\epsilon=\frac14$:
  - $k=0$: 4574; $k=1$: 2395; $k=10$: 111; $k=100$: 54; $k=10^3$ and $k=10^4$: $53.8\approx nH_n=54.1$;
  - $\mathbb E\tau^-$ behaves the same way.

  The time never grows with $\lvert B\rvert$, whereas GPZ's bound grows like $\lvert V\rvert^3\log\lvert V\rvert$. This is consistent with T2,
  but it does not test T2's constant.

### 4.4 ML (independent replication of the constructor's §7)
Lollipop with data $0$ at the path end and $1$ on clique vertex 0, $\delta=2^{-k}$ for $k=0,\dots,8$, 100 runs.
$\max_kS^+(2^{-k})/S^+(1)$ was:
- $1.085$ ($p=2.5$, $n=16$), $1.083$ ($p=2.5$, $n=32$);
- $1.101$ ($p=3$, $n=16$), $1.105$ ($p=3$, $n=32$).

$S^+(1)/n^3=0.110,\ 0.077$ at $p=3$, matching the constructor's $0.111,\ 0.077$.

**Not shown by the numerics:** anything about the extremal graphs for $2<p<3$ (dense-clique constructions), ML in general, or the
constants $C_p$.

## Appendix A. The $p=2$ drift for the degree-weighted mass (supports F2)
Let $p=2$, $g\ge0$ superharmonic with $g\vert_B=0$, and $\lVert g\rVert_1:=\sum_{v\in I}\deg(v)g(v)$.

1. Updating $v$ lowers $\lVert g\rVert_1$ by $\deg(v)Lg(v)$, so the expected decrease is $\frac1n\sum_{v\in I}\deg(v)Lg(v)$.
2. By (2.1) and $\mathcal G(v,v)=\deg(v)R_{\rm eff}(v\leftrightarrow B)\le n\deg(v)$, we have $\max_Ig\le n\sum_v\deg(v)Lg(v)$.
3. So the expected decrease is $\ge\max_Ig/n^2$: GPZ Prop 3.1's inequality at $p=2$, with $\lvert I\rvert$ in place of $\lvert V\rvert$.

GPZ's optional-sampling argument (proof of Thm 1.3(a)) then gives
$\mathbb E[T_k-T_{k-1}]\le n^22^k\,\mathbb E\lVert g_{T_{k-1}}\rVert_1\le2n^2\sum_{v\in I}\deg v$, hence
$$\mathbb E\tau_2(\epsilon)\le2n^2(2\lvert E_I\rvert+\lvert\partial E\rvert)\lceil\log_2\tfrac1\epsilon\rceil\le2\lvert V\rvert^3D_G\lceil\log_2\tfrac1\epsilon\rceil.$$
This is log-free in GPZ's normalization, but it grows with $\lvert\partial E\rvert$. T1's weights $\mathcal G(v,v)\le1+d_I(v)$ at
boundary-adjacent vertices are exactly what removes $\lvert\partial E\rvert$.

## Appendix B. Simulation kernel (as run; numba, CSR adjacency, interior vertices $0,\dots,n-1$, boundary $n,\dots$)
```python
@nb.njit(cache=True)
def pmean(f, ip, ix, v, p):                   # argmin_y sum_{w~v} |y - f(w)|^p
    a, b = ip[v], ip[v + 1]
    d = b - a
    if p == 2.0 or d <= 2:                    # (P4): degree <= 2 gives the average for every p
        s = 0.0
        for k in range(a, b):
            s += f[ix[k]]
        return s / d
    lo, hi, s = 1e300, -1e300, 0.0
    for k in range(a, b):
        x = f[ix[k]]; s += x; lo = min(lo, x); hi = max(hi, x)
    if hi - lo < 1e-300:
        return lo
    y = s / d
    for it in range(200):                     # Newton on F(y) = sum_w U(y - f(w)), safeguarded by bisection
        F = 0.0; dF = 0.0
        for k in range(a, b):
            z = y - f[ix[k]]; az = abs(z)
            F += math.copysign(az ** (p - 1.0), z); dF += (p - 1.0) * az ** (p - 2.0)
        if F > 0: hi = y
        else: lo = y
        yn = y - F / dF if dF > 0 else 0.5 * (lo + hi)
        if not (lo < yn < hi): yn = 0.5 * (lo + hi)
        if abs(yn - y) <= 1e-15 * (1.0 + abs(y)) or hi - lo <= 1e-15:
            return yn
        y = yn
    return y

@nb.njit(cache=True)
def run_monotone(ip, ix, n, f0, h, p, eps, seed, tmax):   # f0 superharmonic, f0 >= h, eps decreasing
    np.random.seed(seed)
    f = f0.copy(); K = eps.shape[0]; out = np.full(K, -1, np.int64)
    am = 0; mx = -1e300
    for v in range(n):
        if f[v] - h[v] > mx: mx = f[v] - h[v]; am = v
    k = 0
    while k < K and mx <= eps[k]: out[k] = 0; k += 1
    t = 0
    while k < K and t < tmax:
        t += 1
        v = np.random.randint(n)
        f[v] = pmean(f, ip, ix, v, p)
        if v == am:                           # f - h is pointwise nonincreasing: only the arg-max can lower the max
            mx = -1e300
            for u in range(n):
                if f[u] - h[u] > mx: mx = f[u] - h[u]; am = u
            while k < K and mx <= eps[k]: out[k] = t; k += 1
    return out
# Green function: G = inv(Id - P restricted to I x I); Tr G = trace(G); t_B = max row sum of G;
# R_eff(v <-> B) = diagonal of the inverse Dirichlet Laplacian (unit conductances, B shorted).
```
