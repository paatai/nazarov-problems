STATUS (2026-12-08 06:05 UTC, hostile auditor): DRAFT 2 — line-by-line checks and independent numerics done; literature
check in progress. No fatal error found; every [proved] claim is VALID or VALID WITH (minor, fully specified) FIXES.

# Hostile audit (with literature check) — zygmund-exponent (N133 / P005-Q4)

Curated by Paata Ivanisvili

Audited versions: `constructor_A.md` (status line 2026-12-08 03:26 UTC), `constructor_B.md` (status line 2026-12-08 04:52 UTC),
`NOTE.md` v2 (ledger rows A1–A8, N1, CB1–CB9, NB1). Source N93 = `data/pdf/arch_paper.tex` (Nazarov's archived English draft;
line numbers "l."; there is no `data/src/P005/`). The main question ($\beta^*<2$ for general $E$) is not claimed by either
constructor; it is correctly tagged [open] everywhere (NOTE rows A6, A8, CB8; constructor_A ledger A6–A8; constructor_B §3.7).
Independent code: `code_audit/` (three single-threaded scripts with outputs, all < 20 kB).

## 1. Verdict table

| Claim (ledger id) | Verdict | Fixes (all minor) |
|---|---|---|
| **Theorem B** = (N93-P), constant $A''=5.3\cdot10^6$ (CB1) | **VALID** | none needed for correctness; F1, F2 (wording of the N93 remarks) |
| Lemma B1 (concentration of $\hat f$, incl. Step 0 measurable choice) | VALID | — |
| Lemma B2 (essential spectrum, $K_1(n)\le(333n(n+1))^n$) | VALID | — |
| Lemma B3 (N93 Lemma 3.2 re-proved) | VALID | — |
| Lemma B4 (one-interval approximation, no maximal function) | VALID | — |
| Lemma B5 ($L^\infty$/$L^2$ Turán for quasi-polynomials, limit $h\to0$) | VALID | — |
| "Repair" of N93 l. 3138–3140 (CB1r) | VALID as a repair, **overstated as a defect** | F1: N93's conclusion is true as printed (Bernstein–Walsh for an arc); only its derivation from Thm 1.4's constant fails |
| N93 typo list (CB1r) | VALID WITH FIXES | F2: "l. 3401" is l. 3403; add l. 4003 ($\lvert\sigma_{n+1}\rvert$ should be $\lvert\sigma_{n+1}\rvert^2$), copied into NOTE §3.1 item 2 |
| **Lemma B0** (shift step re-proved) | **VALID** | F11 (cosmetic: $R\ge1$) |
| **Theorem A** (one-step bound in $\tau_E$), now unconditional (CB2, A3) | **VALID** | — |
| Cor. A1 (arcs) | VALID | (known in stronger form: Mandelbrojt, see §5) |
| Cor. A2 (arcs of length $\ge\ell$) | VALID | — |
| Cor. A3 ($K$ arcs) | VALID | — |
| Cor. A4 (span $N$, every $E$; bathtub) | VALID | — |
| Cor. A5 (structure of near-extremizers) | VALID | — |
| **Lemma B6** (lattice admissibility, one $\kappa$ for all levels) | **VALID** | F10 (cosmetic: only $Q\ge9$ is used) |
| Lemma B7 (propagation algebra) | VALID | — |
| **Lemma B8** (jump lemma (a), (b)) | **VALID** | — |
| **Lemma B10** (root reflection, step multiplication, loss $(2K)^d$) | **VALID** | — |
| **Theorem B9** (periodic Swiss cheese, $\log C=O(\frac R\mu\log\frac R\mu)$ for $L\le n$, uniform in $Q$) (CB4, CB6) | **VALID** | F6 (state all hypotheses (S) in the ledger) |
| Remark B9a, divisibility bullet | VALID WITH FIXES | F5: the general-$K$ variant is not uniform in $Q$ |
| Remark B9a, small-$M$ bullet | VALID WITH FIXES (sketch) | F4: Lemma B6's hypothesis $d_1<\mu/2$ fails for $M\le5$; replace by $d_2<\mu/2$ for levels $j\ge2$, tag [sketch] |
| Progression form, any $E$ (CB9) | VALID WITH FIXES | F3: measurable choice in $t$ (one sentence) |
| CB5 ((ML4), (ML5) "open as statements") | — | F8: the statements are not written anywhere; state or drop |
| A1 budget / explicit $\exp\{B'R^2\mu^{-2}\log(BR/\mu)\}$ | VALID (bookkeeping of N93) | F13 (cosmetic: $P=16$ needs $BR/\mu\ge4$) |
| Lemma 2.1 (Erdős–Turán Sidon), Lemma 2.2 (vanishing to order $k-1$) | VALID | — |
| **Prop. 2.3** ($C(J_p,S_p)\ge\frac{3\pi}2e^{2p}$; $D_1(m)\ge e^{c_1/m}$) (A2) | **VALID** | — |
| **Lemma 2.4** (one infinite Sidon set) | **VALID** | — |
| **Prop. 4.1** ($\ge\lceil p/2\rceil$ eigenvalues $\le\mu p4^{1-p}$) (A4) | **VALID** | — |
| Lemma 5.1 ($\tau_{E_{\rm SC}}\le d_L/(n+1)$) (A5) | VALID | — |
| §5.1 Chebyshev sharpness of $M^{n-1}$ | VALID (classical) | — |
| A5 last part "all known bounds give $e^{\Theta(n^2\log)}$ on $E_{\rm SC}$" [heuristic] | **SUPERSEDED** by Theorem B9 | F7 |
| **Prop. 6.1** ((ML1) ⇒ $\beta^*=1$; (ML2) ⇒ $\beta^*\le1+\alpha$) (A6) | **VALID** | F12 (cosmetic: $\mu_R\le\frac14$ for $P=2^{3+\alpha}$) |
| "Equivalent local form of (ML1)" | VALID (formal) | — |
| §3.6 wrapped Bernstein–Walsh formula $g_A(-1)=\log\cot\frac\alpha4$ | VALID (re-derived, and checked by LP) | — |
| NOTE §5 "lattice shifts ⇒ again $e^{\Theta(n^2\log n)}$" (false route) | **INVALID as stated** (refuted by Theorem B9) | F7 |
| Open items (ML1), (ML2), (ML3 random dust), $\beta^*<2$ | correctly tagged [open] | F7 (row A7 must exclude the periodic case) |

No fatal error. The two substantive mathematical results of this round — Theorem B (hence Theorem A and Corollaries A1–A5
unconditional) and Theorem B9 — survive the audit.

## 2. Detailed checks

### 2.1 The N93 statements used (quoted and verified against the source)
- **N93 Theorem 1.4** (l. 1114–1126): verbatim as in constructor_B §0, including both constants $\frac{16e}\pi$ and $14$; $\mu$ is
  normalized Lebesgue measure on $\mathbb T$ (N93 l. 516–521: $\mu(\mathbb T)=1$, and $|I|=2\pi\mu(I)$ for an arc, l. 523–525).
  The proof (l. 1129–1230) uses Lemma 1.2 (l. 869–880) with this normalization. Correctly applied in Lemma B1 Step 1 with
  $n'\le n+1$ nonzero terms (exponent $n'-1\le n$, base $\ge1$).
- **N93 Theorem 1.5** (l. 1237–1251): verbatim; the remark that $I$ may be any interval (linear substitution) is at l. 1247–1251.
  Lemma B5(a) uses only a translation. Correct.
- **N93 Lemma 2.1** (l. 1703–1713), second inequality: verbatim. The proof's counting step $\sum_{\varepsilon t<k<2\varepsilon t}k\le4\varepsilon^2t^2$
  (l. 1755) holds for all $\varepsilon t>0$ (no integers if $\varepsilon t\le\frac12$; $k=1$ only if $\varepsilon t\in(\frac12,1)$; $<(a+1)2a\le4a^2$
  for $a\ge1$); checked numerically (`check_n93_lemmas.py` (1)). Applications in Lemma B1 Step 2 ($\int_{\tau/2}^\tau\sum_{k\ge1}\chi_G(k/t)dt\le\tau^2\mu(G)\le\frac\tau4$)
  and Lemma B2 ($\le\tau^2\mu(\tilde G)\le8\delta n^2\tau$) re-derived with $\varepsilon=\tau/2$, $t=\varepsilon v$.
- **(N93-P)** = N93 l. 3854–3876 (periodic Corollary 3.5, case $M\tau>1$, $M'=1/\tau$, $\gamma'=\mu_{\rm per}(\mathbb R\setminus E)$, "Inequality ($**$)
  takes the form $\int_0^1|f|^2\le(A''n^2M'/\gamma')^{2n}(\tilde\kappa^2+\kappa^2)$"). Theorem B is exactly this with $G=\mathbb T\setminus\tilde E$. Confirmed.
- **Shift step** (l. 4024–4073) and bad subspace (l. 3911–4011): Lemma B0 reproduces them correctly. N93 l. 4003 contains a typo:
  "$|\sigma_{n+1}|\le\frac1{n+1}R\mu(1-\mu)\le\frac{\mu^2}4$" should read $|\sigma_{n+1}|^2\le\dots<\frac{\mu^2}4$; Lemma B0(i) has it right,
  NOTE §3.1 item 2 copies the typo (fix F2).

### 2.2 The l. 3138–3140 "repair" (CB1r)
N93 (l. 3112–3140): $U=\{|q_t|<(\delta/4e)^n\}$ consists of $\le n$ arcs, each "of length $\le2\pi\delta$" (normalized measure $\le\delta$), "in
accordance with the Turan lemma". Constructor B is right that Theorem 1.4 as stated only gives $\mu(F)\le\frac{16e}\pi\cdot\frac\delta{4e}=\frac{4\delta}\pi$.
But N93's conclusion is **true**: $F$ is an arc, so by Bernstein–Walsh with the Green function of the complement of an arc of
half-angle $\alpha=\pi\mu(F)$, maximal on $\mathbb T$ at the opposite point with value $\log\cot\frac\alpha4$ (re-derived below in §2.6),
$1\le\sup_{\mathbb T}|q|\le\cot(\frac{\pi\mu(F)}4)^n(\frac\delta{4e})^n$, i.e. $\mu(F)\le\frac4\pi\arctan\frac\delta{4e}<\frac\delta{\pi e}$. Numerically the largest arc
found was $0.061\delta$ (bound $0.117\delta$), over 1200 random/adversarial unit polynomials, $n\le8$ (`check_n93_lemmas.py` (2)).
So N93's Lemma 3.1 holds with its printed constant $(4e/\delta)^{2n}$, and constructor B's alternative (threshold $\eta^n$,
$\eta=\pi\delta/(16e)$, constant $(16e/(\pi\delta))^{2n}$) is also correct. Verdict: valid repair, but the text should say the
justification (not the statement) is incomplete (F1).
The arc count ($\le n$ components via the $\le2n$ zeros of the real trigonometric polynomial $h=|q|^2-\eta^{2n}$, shared endpoints being
double zeros, $h\not\equiv0$ because $\sup|q|\ge1>\eta^n$) is correct and is a cleaner argument than N93's rational-function count.

### 2.3 Theorem B, line by line
- *Lemma B1.* Step 0: continuity of $t\mapsto\|\sum_ka_k(s)f(\cdot+kt)\|$, Lindelöf, least-index selection: $b$ Borel with countably many
  values; (1.2) by Tonelli and (1.1). Step 1: $\mu(F)\le\frac{16e\eta}\pi=\delta$; pull-back length $\le\delta/t$. Step 2: pigeonhole,
  $|\xi_{j''}-\xi_{j'}-k/t|<\delta/t<2\delta/\tau$, $k\ge1$, $k/t\in G$, $\mu(G)\le\frac{2\delta n(n+1)}\tau=\frac1{4\tau}$; bad $t$ have measure $\le\tau/4$,
  so (1.3) $\sum_j\rho^2(\xi_j)\ge\frac1\tau\cdot\frac\tau4\cdot\eta^{2n}$. Step 3: the covering lemma (induction via $s=\inf S$) is correct. Checked.
- *Lemma B2.* $t_0\in(\tau/2,\tau)$ with $\sum_{k\ne0}\chi_{\tilde G}(k/t_0)=0$ exists (bad set $\le\frac n{2(n+1)}\tau<\frac\tau2$, evenness by symmetry).
  Root projection $|z-\zeta_j|\le\frac2{1+r}|z-z_j|$ (derivative $-2(1-r)^2/(\cdot)^2$ re-computed), $|\alpha|\prod(1+|z_j|)\ge1$, so $|P|\le2^d|q|$.
  Lower bound $|\sin\pi t_0(\lambda-\lambda_j)|\ge2t_0\operatorname{dist}(\lambda,\Pi_j)\ge\delta\theta_\tau(\lambda-\lambda_j)$ on $\bigcup I_k$ (points of $\Pi_j$
  within $\delta/\tau$ of $I_k$ lie in $\tilde S$, which meets $\Pi_j$ at most at $\lambda_j$). Constant
  $K_1^2=\delta^{-2n}(4(n+1)(16e/\pi)^{2n}+1)$, $\sqrt{4n+5}\le3^n$, $384e/\pi=332.3$. Checked.
- *Lemma B3.* $R_\lambda$, commutation of the factors, $\sup|R_\lambda h|\le\int_J|h|$. Checked.
- *Lemma B4.* Partition $E_0,\dots,E_n$; $|m-\lambda_j|\le\frac3\tau\theta_\tau(m-\lambda_j)$ for $\lambda_j\in\tilde W_k$ and $\theta_\tau=1$ otherwise;
  $\|g_k\|\le(6\pi/\tau)^nK$ (uses only $6\pi/\tau\ge1$); $D_k\mid D$. Checked.
- *Lemma B5.* Difference quotients: $|e_{\nu,r,h}(x)-x^re^{2\pi i\nu x}|\le2\pi rh$ on $[0,1]$; $u_h$ has $\le n$ distinct frequencies for small $h$;
  sup over $[0,1]$ and over $e$ pass to the uniform limit. (b): Chebyshev ($|e'|\ge|e|/2$) then (a). Checked.
- *Assembly and constant.* $\|f\|\le(632/\gamma)^{n-1/2}(\tilde\kappa+2\varepsilon_1)$, square, $\kappa_1\downarrow\kappa$. $632\cdot6\cdot8\cdot16=485376$;
  $8(n+1)^2(4n+5)/632\le4^n$ ($0.46$ at $n=1$, ratio of consecutive terms $\le3.25$); $1941504e=5.2775\cdot10^6\le5.3\cdot10^6$. Checked.
Nothing in Theorem B uses $f\in L^2_\Lambda$; it is a statement about $EP^n_{\rm per}$ only, as in N93.

### 2.4 Lemma B0, Theorem A, Corollaries A1–A5
Lemma B0: $\|Q_F\|_{HS}^2=\sum_{r\ne0}N_\Lambda(r)|\hat\chi_F(r)|^2\le R(\mu(F)-\mu(F)^2)$; $(n(F)+1)\sigma_{n(F)+1}^2\le\|Q_F\|_{HS}^2$ gives $|\sigma_{n(F)+1}|<\mu(F)/2$;
$n(E_t)\le[4R/\mu(E_t)]\le n$; kernel vector of a map $\mathbb C^{n+1}\to\mathbb C^{\le n}$; $E_t+kt\subset E$; Cauchy–Schwarz. Correct (needs $n\ge1$, i.e.
$R\ge1$, true when $|\Lambda|\ge2$; F11). Theorem A = Lemma B0 + Theorem B with $G=E$; $(C_{\tau_E})$ holds and $\tau_E>0$ (continuity of
translation in $L^1$). A1: $E_t\supset[a,a+\mu-nt)$. A2: $E\setminus E_t\subset\bigcup_i(b_i-nt,b_i]$, at most $\mu/\ell$ arcs. A3: $\mu(E\setminus E')<\mu/2$,
$\frac{2A''n'^3}{\ell\mu'}\le\frac{32768A''R^3K}{\mu^5}$, $1+\frac{4(n'+1)}{\mu'}\le\frac{137R}{\mu^2}$. A4: $P=|f|^2$ real of degree $\le N$; $s\mapsto\mu\{P\le s\}$
continuous; bathtub; $\{P<s\}$ has $\le N$ components (same zero count as Lemma B1). A5: each bound is $\le\frac12\mu^{-\beta}+O(\frac R\mu\log\frac R\mu)$
($\frac14\mu^{-\beta}$ for (iii)). All arithmetic re-done; correct.

### 2.5 Swiss cheese: Lemmas B6, B7, B8, B10 and Theorem B9
- *Lemma B6.* For $x\in E\setminus E_t$: exit ($\le nt$), finer levels invisible ($d_i\mid t$ for $i>j$), coarser levels force $x\in V_i=\bigcup_b[b-nt,b)$
  (hole left ends $b$ are multiples of $d_{i+1}$, hence of $d_{j+1}$, so $V_i$ is a union of cells); on a cell the levels $\le j$ are
  constant and $\mu(E\cap\text{cell})\in\{0,(1-\rho)^{L-j}d_{j+1}\}$; $i=j$: $\le\frac{nt}{(1-\rho)d_j}\mu\le\frac{9}{32}\mu$; $i<j$: $\le\frac e4Q^{-(j-i)}\mu$
  (uses $j-i+1\le L$ and $(1-\rho)^{-L}\le e$); total $<0.4913\mu$. Correct for centred and left-aligned holes. Exact grid computation
  (mesh $d_{L+1}$) with $(n,\rho,Q,L,M)=(8,\frac{116}{1044},1044,2,8)$ and four smaller configurations, all lattice steps: minimum
  $\mu(E_t)/\mu=0.69$ (claim $>\frac12$) (`check_swiss.py` (3)).
- *Lemma B8.* (a): $q(S^s)$ annihilates $\mathrm{EXP}_n$ even if some $z_\nu^s$ coincide (each factor $(w-z_\nu^s)^{m_\nu}$ is present); solving for
  the largest coefficient gives $\le n'\le n$ terms with ratios $\le1$. (b): re-derived; exhaustive check over $n\le12$, $Q\le120$, all
  admissible $\rho Q$, $s$, four block positions: $4.27\cdot10^7$ cases, no violation (`check_swiss.py` (1)).
- *Lemma B10.* $|w-w_i|=|w_i||w-1/\bar w_i|$ on $|w|=1$ (re-computed); Parseval keeps $\tilde q$ a unit vector; $|c|\ge2^{-d}$; $\Phi(w^K)=q_1(w)r(w)$ with
  $\|r\|_{\ell^1}\le K^d$; unitary shifts. Numerically $\sup_{|w|=1}|\Phi(w^K)|/|q(w)|\le0.71(2K)^d$ over 4500 random/adversarial $q$ (roots far
  outside, near the circle, at 0, $K$-fold coincidences) (`check_swiss.py` (2)).
- *Theorem B9.* Filling goes from the coarsest level to the finest: $A_j\setminus A_{j-1}\subset\Gamma_j$ (definition of $A_{j-1}$ and $C_j\subset C_{j-1}$);
  nodes $x+iT$, $T=\rho d_j\in d_{j+1}\mathbb Z$: digit $j$ leaves $\mathcal G$ by B8(b) with $s=\rho Q\le\frac{(1-\rho)Q}n$ (iff $\rho\le\frac1{n+1}$), finer digits
  unchanged (same $u$), coarser digits may change by a carry/borrow but are irrelevant for membership in $A_{j-1}$, and
  $x+iT\in C_{j-1}$ since $|iT|<d_j$. The one-$\kappa$ point: Lemma B0(ii) is applied to the original $E$ at the single lattice step $t_0=T/4$
  (Lemma B6), so $\kappa^2=\frac{4(n+1)}\mu S_0$ at every level; Lemma B10 ($K=4$) gives $\|G\|\le8^n\kappa$; integration gives
  $S_j\le(1+n(n+1))S_{j-1}+(n+1)64^n\kappa^2$; Lemma B7; $C_L\subset A_L$; Corollary A1 for $C_L$, $\mu(C_L)>(M-4)d_1\ge\frac\mu2$. All constants re-done
  ($\frac{64^n}n\cdot\frac{4(n+1)}\mu\le\frac{8\cdot64^n}\mu$). The inclusions were verified exactly on grids for centred and left-aligned holes,
  $L=2,3$ (`check_swiss.py` (4)), and the chain inequality with the actual best near-annihilator of random $f$ held with ratio $\le0.08$
  and $\|G\|\le0.5\cdot8^d\kappa$ (`check_swiss.py` (5)).
  *Consistency of the hypotheses.* $n=[8R/\mu(E_{\rm SC})]$ depends on $\rho$; Lemma 5.1's hard regime needs $\rho\ge\frac1{n+1}$, Theorem B9 needs
  $\rho\le\frac1{n+1}$; they meet at $\rho=\frac1{n+1}$, which is attainable (choose $Md_1$ with $8R/(Md_1(\frac n{n+1})^L)\in[n,n+1)$). On that
  family $\tau_E\le d_L/(n+1)$, so Theorem B9 genuinely improves Theorem A ($n^2\log Q$) to $O(n\log n)$ uniformly in $Q$.
  Note: with $M=8$ the arc $C_L$ can be shorter than $\mu(E)$ (grid example: $\mu(C_L)/\mu=0.84$); the "gain of order $\mu$" sentence
  correctly assumes $M\ge16$, $L=n$.
- *Remark B9a.* Divisibility bullet: with $\rho\le\frac1{2(n+1)}$ the interval $[\rho Q,\frac{(1-\rho)Q}n]$ has length $\ge\frac Q{2n}\ge4$, contains $s=4s'$,
  $t_0=s'h\le\frac{d_j}{4n}$: correct. But the "any $K\mid\rho Q$, $K\ge4n\rho$" variant has loss $(2K)^{2n}$ with $K$ possibly $\asymp\rho Q$, so it
  is not uniform in $Q$ (F5). Small-$M$ bullet: a sketch; Lemma B6 is invoked "for the whole $E$ as before", but its hypothesis
  $d_1<\mu/2$ fails when $M(1-\rho)^L\le2$ (e.g. $M\le5$); for levels $j\ge2$ the exit term is $\le d_2/4$, so $d_2<\mu/2$ suffices (F4).
- *Progression form (CB9).* The count is right with $n$ (not $2n$) because only the $d_t\le n$ offsets $k-k_1$ occur. Measurability in $t$
  is asserted, not shown; it follows from Step 0 of Lemma B1 (countably many values of $b(t)$ on Borel sets, so the reflected
  roots, $B(t)$, $k_1(t)$, $d_t$ are piecewise constant) with $\kappa_1\downarrow\kappa$ (F3).

### 2.6 Constructor A
- Lemma 2.1 (Erdős–Turán): the $\mathbb F_p$ root-multiset argument and the gap bound are correct. Lemma 2.2: Taylor with integral
  remainder; correct. Prop. 2.3: $S_p\subset[0,2p^2-p-1]\subset[a-H,a+H]$; $\frac{p^2}{p-1}\le\frac32p$ for $p\ge3$; $3\pi ep|x|\le e^{-1}$ on $J_p$;
  $\int_{J_p}|f|^2\le\frac2{3\pi}e^{-2p}$. (ii) Bertrand for real $x\ge1$. Correct. Lemma 2.4: blocks increasing; difference ranges $[p_l+1,2p_l^2)$,
  $(4p_l^2,7p_l^2)$, $[p_{l+1}+1,\dots)$ disjoint since $p_{l+1}>10p_l^2$; uniqueness in both types. Correct ($p_1\ge3$ to be fixed explicitly).
- Prop. 4.1: Taylor to order $m=\lfloor p/2\rfloor$, $m\ge p/3$, $6\pi ep|x|\le\frac14$ on $J$, $16^{-m}\le4^{1-p}$, min–max; the extension to
  $\Lambda\supset S_p+N$ by $e_NV$. Correct. The consequence "$\dim V_E\ge\lceil p/2\rceil$ for any subspace outside which ($*$) holds" follows
  (a smaller $V_E$ would meet $V$).
- Lemma 5.1: the $n+1$ points form a coset of the subgroup of order $n+1$ of $\mathbb R/d_j\mathbb Z$, so they meet every half-open interval
  of length $\ge d_j/(n+1)$; $k_0\ge1$ since $x\in E$; exit case. Correct (exact grid: $\mu(E_t)=0$ at $t=d_L/(n+1)$, `check_constructorA.py` (4)).
- Prop. 6.1: (a) geometric sum; (b) the hypothesis gives $C(E,\Lambda)\le W(\mu)D_R(\mu+d(\mu))$ for each $f$-dependent $E_1$, and N93's
  difference lemma (l. 4190–4211, re-read) with $P=2^{3+\alpha}$ (valid once $AR/\mu\ge4$). Correct.
- §1 bookkeeping: $16\int_\mu^13840R^2x^{-3}\log\frac{BR}xdx\le30720\frac{R^2}{\mu^2}\log\frac{BR}\mu$ and $\log\frac2{\mu_*}=\log\frac{8R+2}{4R}$. Correct.
- §5.2/§8 item 6: the conclusion "lattice-restricted shifts again give $e^{\Theta(n^2\log n)}$" was a statement about that route with a
  fresh $\kappa$ per level; Theorem B9 shows the route works with one $\kappa$ (F7).

## 3. Independent numerics (evidence only)
(Being written; outputs in `code_audit/*_output.txt`.)

## 4. Literature
(In progress.)

## 5. Required fixes
(Being written; F1–F13 as referenced above.)
