STATUS (2026-12-08 05:32 UTC, hostile auditor): FINAL. No fatal error. Every [proved] claim is VALID or VALID WITH FIXES; the
14 fixes (§5) are wording, bookkeeping and consistency fixes, none affecting a proved statement as defined. Theorem B (= N93's
(N93-P), $A''=5.3\cdot10^6$), Theorem A with Corollaries A1–A5 (now unconditional) and Theorem B9 (periodic Swiss cheese) are VALID.
Literature: Theorem B and Lemma B0 are N93's; Corollary A1 and $\beta^*_{\rm arc}=1$ are known in stronger form (Mandelbrojt–Belov–
Mikheev); Corollaries A3–A4 ($\log K$, $\log N$) and Theorem B9 appear new; "Sidon" must read "$B_2$" (F9).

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
| "Repair" of N93 l. 3138–3140 (CB1r) | VALID (completes a justification; N93's claim itself is true) | F1: say that N93's conclusion holds as printed (Bernstein–Walsh for an arc); only its derivation from Thm 1.4's constant is incomplete |
| N93 typo list (CB1r) | VALID WITH FIXES | F2: "l. 3401" is l. 3403; add l. 4003 ($\lvert\sigma_{n+1}\rvert$ should be $\lvert\sigma_{n+1}\rvert^2$), copied into NOTE §3.1 item 2 |
| **Lemma B0** (shift step re-proved) | **VALID** | F11 (cosmetic: $R\ge1$) |
| **Theorem A** (one-step bound in $\tau_E$), now unconditional (CB2, A3) | **VALID** | — |
| Cor. A1 (arcs) | VALID | (known in stronger form: Mandelbrojt–Belov–Mikheev theorem, see §4) |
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
| Lemma 2.1 (Erdős–Turán; "Sidon" = additive Sidon, i.e. $B_2$, $R=1$), Lemma 2.2 (vanishing to order $k-1$) | VALID | F9 (wording) |
| **Prop. 2.3** ($C(J_p,S_p)\ge\frac{3\pi}2e^{2p}$; $D_1(m)\ge e^{c_1/m}$) (A2) | **VALID** | F9 (wording) |
| **Lemma 2.4** (one infinite "Sidon" set, $R=1$) | **VALID WITH FIXES** | F14 (the recursion allows $p_1=2$; require $p_1$ odd); F9 |
| **Prop. 4.1** ($\ge\lceil p/2\rceil$ eigenvalues $\le\mu p4^{1-p}$) (A4) | **VALID** | F9 (wording) |
| Headline "$\beta^*\ge1$ already for Sidon spectra on arcs" and "dimension obstruction for Sidon spectra" (constructor_A ledger A2, A4; NOTE row A2, §5; AUDIT.md) | **VALID WITH FIXES** | F9: true for $B_2$ (additive Sidon) sets, which is what is proved; false if "Sidon" is read in the harmonic-analysis sense |
| Lemma 5.1 ($\tau_{E_{\rm SC}}\le d_L/(n+1)$) (A5) | VALID | — |
| §5.1 Chebyshev sharpness of $M^{n-1}$ | VALID (classical) | — |
| A5 last part "all known bounds give $e^{\Theta(n^2\log)}$ on $E_{\rm SC}$" [heuristic] | **SUPERSEDED** by Theorem B9 | F7 |
| **Prop. 6.1** ((ML1) ⇒ $\beta^*=1$; (ML2) ⇒ $\beta^*\le1+\alpha$) (A6) | **VALID** | F12 (cosmetic: $\mu_R\le\frac14$ for $P=2^{3+\alpha}$) |
| "Equivalent local form of (ML1)" | VALID (formal) | — |
| §3.6 wrapped Bernstein–Walsh formula $g_A(-1)=\log\cot\frac\alpha4$ | VALID (re-derived, and checked by LP) | — |
| NOTE §5 "lattice shifts ⇒ again $e^{\Theta(n^2\log n)}$" (false route) | **INVALID as stated** (refuted by Theorem B9) | F7 |
| Open items (ML1), (ML2), (ML3 random dust), $\beta^*<2$ | correctly tagged [open] | F7 (row A7 must exclude the periodic case) |

No fatal error. The two substantive mathematical results of this round — Theorem B (hence Theorem A and Corollaries A1–A5
unconditional) and Theorem B9 — survive the audit. The fixes that matter most for a reader are F9 (the word "Sidon" is used in
the additive sense; read in the usual harmonic-analysis sense, the headline "$\beta^*\ge1$ already for Sidon spectra on arcs" is
false), F7 (NOTE still carries statements refuted or superseded in this round) and F1 (N93's l. 3138–3140 claim is true; only
its justification is incomplete).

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
half-angle $\alpha=\pi\mu(F)$, maximal on $\mathbb T$ at the opposite point with value $\log\cot\frac\alpha4$ (derivation at the end of this subsection),
$1\le\sup_{\mathbb T}|q|\le\cot(\frac{\pi\mu(F)}4)^n(\frac\delta{4e})^n$, i.e. $\mu(F)\le\frac4\pi\arctan\frac\delta{4e}<\frac\delta{\pi e}$. Numerically the largest arc
found was $0.061\delta$ (bound $0.117\delta$), over 1200 random/adversarial unit polynomials, $n\le8$ (`check_n93_lemmas.py` (2)).
So N93's Lemma 3.1 holds with its printed constant $(4e/\delta)^{2n}$, and constructor B's alternative (threshold $\eta^n$,
$\eta=\pi\delta/(16e)$, constant $(16e/(\pi\delta))^{2n}$) is also correct. Verdict: valid repair, but the text should say the
justification (not the statement) is incomplete (F1).
The arc count ($\le n$ components via the $\le2n$ zeros of the real trigonometric polynomial $h=|q|^2-\eta^{2n}$, shared endpoints being
double zeros, $h\not\equiv0$ because $\sup|q|\ge1>\eta^n$) is correct and is a cleaner argument than N93's rational-function count.

*Derivation of the arc constant.* Let $A=\{e^{i\theta}:|\theta|\le\alpha\}$. The Cayley map $s=-i\frac{z-1}{z+1}$ sends $\mathbb T$ to $\mathbb R$ ($s=\tan\frac\theta2$),
$A$ to $[-t,t]$ with $t=\tan\frac\alpha2$, $z=-1$ to $\infty$ and $z=\infty$ to $s=-i$. With $J(s)=\frac st+\sqrt{\frac{s^2}{t^2}-1}$ mapping
$\hat{\mathbb C}\setminus[-t,t]$ onto $\{|w|>1\}$, the Green function of $\hat{\mathbb C}\setminus A$ with pole at $\infty$ is
$g_A(z)=\log\bigl|\frac{1-\overline{J(-i)}J(s)}{J(s)-J(-i)}\bigr|$, and $J(-i)=-iK$ with $K=\frac{1+\sec(\alpha/2)}{\tan(\alpha/2)}=\cot\frac\alpha4>1$. For real $|s|>t$,
$u=J(s)^2\ge1$ and $e^{2g_A}=\frac{1+K^2u}{u+K^2}$, increasing in $u$ because $K^4>1$. Hence $\max_{\mathbb T}g_A=g_A(-1)=\log\cot\frac\alpha4$, and
Bernstein–Walsh gives $\sup_{\mathbb T}|q|\le\cot^n(\frac\alpha4)\sup_A|q|$ for $\deg q\le n$. (Consistent with the sharp constant for trigonometric
polynomials of degree $m$ bounded on an arc of half-angle $\alpha$, $\frac12(\tan^{2m}\frac\alpha4+\cot^{2m}\frac\alpha4)$ (Erdélyi; see Nursultanov–Tikhonov,
Constr. Approx. 2013, (1.3)), and with the LP of §3.)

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
  $(4p_l^2,7p_l^2)$, $[p_{l+1}+1,\dots)$ disjoint since $p_{l+1}>10p_l^2$; uniqueness in both types. Correct, except that the recursion
  allows $p_1=2$ ($X_1=0$, $p_0$ undefined), where Lemma 2.1 (odd primes) does not apply (F14).
- *Terminology (F9).* Constructor A's "Sidon" means $N_\Lambda(r)\le1$ for $r\ne0$ (Lemma 2.1; NOTE l. 72): additive Sidon sets ($B_2$ sets).
  In harmonic analysis a Sidon set is one with $\sum|\hat f(\lambda)|\le B\|f\|_\infty$; such a set has at most $C\log N$ elements in any
  interval of length $N$ (Rudin 1960; Kahane's 1964 survey, §III.1). For it, Mandelbrojt's theorem (§4) with any $\sigma\in(0,\frac12)$
  gives $C(\gamma,\Lambda)\le\exp\{C_\sigma\mu(\gamma)^{-\sigma/(1-\sigma)}\}$ on every arc $\gamma$, so arcs give exponent $0^+$, not 1. The
  infinite set $\Lambda_\infty$ of Lemma 2.4 (with $p_l$ elements in windows of length $2p_l^2$) is a $B_2$ set and not a Sidon set in the
  harmonic-analysis sense. The mathematics of constructor_A §§2 and 4 is right; the wording "Sidon spectra" in the headlines is not.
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
All scripts are single-threaded, seeded, and their outputs are saved next to them (`code_audit/*_output.txt`). Numbers support the
line-by-line checks of §2; they prove nothing.

| Script, part | What is tested | Result |
|---|---|---|
| `check_n93_lemmas.py` (1) | N93 Lemma 2.1 counting step $\sum_{a<k<2a}k\le4a^2$, all $a>0$ on a fine grid | max of LHS $-4a^2$ is $-4\cdot10^{-6}$: holds |
| `check_n93_lemmas.py` (2) | N93 l. 3138–3140: arcs of $\{\lvert q\rvert<(\delta/4e)^n\}$ for unit-coefficient $q$ of degree $\le n\le8$; random, clustered, spread roots, $(z-1)^n$, roots on a short arc; $\log\lvert q\rvert$ evaluated from the roots, grid $2^{18}$ | largest arc $0.061\delta$ (Bernstein–Walsh bound $0.117\delta$; N93 claims $\delta$; Theorem 1.4 alone gives $1.27\delta$); at most $n$ arcs |
| `check_n93_lemmas.py` (3) | Green function of an arc of half-angle $\alpha$ at the opposite point: LP for $\max\lvert P(-1)\rvert$ over $\deg P\le d$, $\lvert P\rvert\le1$ on the arc (16-gon relaxation) | $(\text{LP}/\cot^d\frac\alpha4)^{1/d}=0.84$–$0.95$, increasing with $d$, consistent with extremal value $\approx\frac12\cot^d\frac\alpha4$; one LP failed (ill-conditioned, $\alpha=0.5$, $d=12$; reported as `nan`) |
| `check_swiss.py` (1) | Lemma B8(b), exhaustive: $n\le12$, $Q\le120$, all admissible $\rho Q$ and steps $s$, four block positions | $42\,666\,832$ cases, 0 violations |
| `check_swiss.py` (2) | Lemma B10: $\sup_{\lvert w\rvert=1}\lvert\Phi(w^K)\rvert/\lvert q(w)\rvert$ vs $(2K)^d$; 4500 random and adversarial $q$, $K=2,4,7$ | worst ratio $0.707$ of the bound |
| `check_swiss.py` (3) | Lemma B6, exact on the grid of mesh $d_{L+1}$: $\min\mu(E_t)/\mu$ over all lattice steps, 10 configurations up to $(n,\rho,L)=(8,\frac{116}{1044},2)$, centred and left-aligned holes | minimum $0.690$ (claim $>\frac12$) |
| `check_swiss.py` (4) | Theorem B9 inclusions $A_j\setminus A_{j-1}\subset\Gamma_j$, $\Gamma_j+iT\subset A_{j-1}$, $C_L\subset A_L$, exact | all hold ($L=2,3$, both hole types); $\mu(C_L)/\mu$ between $0.84$ and $1.06$ |
| `check_swiss.py` (5) | Theorem B9 chain $S_j\le(1+n(n+1))S_{j-1}+(n+1)64^n\kappa^2$ with the actual best near-annihilator of random $f\in L^2_\Lambda$, on a doubled torus | ratio $\le0.080$; $\lVert G\rVert\le0.50\cdot8^d\kappa$ |
| `check_constructorA.py` (1) | Lemma 2.4, first two blocks (130 elements) | $R=1$ |
| `check_constructorA.py` (2), (3) | Prop. 2.3 (Rayleigh quotient of the Lemma 2.2 function) and Prop. 4.1 ($\dim V$, max Rayleigh quotient on $V$), $p=3,\dots,13$, 40+3p digits | all bounds hold; margins from a factor $60$ ($p=3$) to $10^8$ ($p=13$) |
| `check_constructorA.py` (4) | Lemma 5.1, exact grid, 4 configurations | $\mu(E_t)=0$ at $t=d_L/(n+1)$ |

The constructors' own scripts were re-run in `/tmp`: `code_B/jump_check.py` reproduces its saved output exactly; `code_A/check_A.py`
runs to completion with the values quoted in constructor_A §7; `code_B/remez_gap.py` reproduces its saved rows, and `code_B/remez_ep.py`
reproduces every row printed before a 150 s timeout (the remaining rows were not re-run). These two LP scripts support [heuristic]
remarks only.

## 4. Literature
Searches of 2026-12-08 plus the project's earlier ones (openness catalogue `catalog/openness/E1_uncertainty.md`, Dec 6; the
zygmund-union hostile audit, Dec 7, which traced the citations of N93 through zbMATH). "AFAWCT" = as far as we can tell.

### 4.1 Sources read and what they contain
1. **N93** (`data/pdf/arch_paper.tex`). Theorem 3.6 ($\beta^*\le2$). §4.3 (l. 5320–5362), "a well-known theorem of Mandelbrojt": for
   $0<\sigma<1$ the following are equivalent: (a) among every $N$ successive integers there are at most $\mathrm{const}\cdot N^\sigma$ elements
   of $\Lambda$; (b) $\int_\gamma|f|^2\le\mathrm{const}\,|\gamma|^{1-\sigma}\|f\|^2$ for every arc $\gamma$; (c) $\|f\|^2\le\exp\{\mathrm{const}\,|\gamma|^{-\sigma/(1-\sigma)}\}\int_\gamma|f|^2$
   for every arc $\gamma$. Sharpness of Theorem 3.6 up to $1-\varepsilon$ via random spectra with $P(n\in\Lambda)=n^{-1/2-\varepsilon}$
   (l. 3786–3791, 5352–5362). References given there: S. Mandelbrojt, *Quasianalytic classes of functions* (Russian edition, 1937;
   cf. his monograph *Séries de Fourier et classes quasi-analytiques de fonctions*, 1935); A. S. Belov, Mat. Sb. 99 (1976) 433–467;
   I. M. Mikheev, *On series with gaps*.
2. **N95** (archived `logp.tex`, copy at `/tmp/zu_audit/logp.tex`). l. 49–52: "the power $2+\varepsilon$ … cannot be replaced by $1-\varepsilon$
   without additional assumptions on $\Lambda$ even if we restrict ourselves to arcs". Theorem 2: exponent $4/p+\varepsilon$ when $D\Lambda\in\Lambda(p)$.
   Hadamard gaps: $\exp\{B\log^{10}\frac2{\mu(E)}\}$, and the power 10 "cannot be replaced by any number less than 2 even for arcs"
   (l. 192–193). l. 212–215 uses "the Mandelbrojt–Belov–Miheev theorem" for lower bounds on arcs.
3. **Belov 1976** (abstract, Math. USSR-Sb. 28 (1976) 389–419): a new method of proof of Mandelbrojt's theorem (p. 84 of the Russian
   edition) and of generalizations, "very precise theorems for lacunary series". So exponent 1 on arcs for spectra with
   $O(\sqrt N)$ elements per window is classical.
4. **J.-P. Kahane**, thesis *Pseudo-périodicité et séries de Fourier lacunaires*, Ann. Sci. ENS 79 (1962) 93–150: Ch. V treats
   Mandelbrojt's problem through "associated domains"; Ch. VI treats compacts of measure zero and very lacunary sequences.
   Kahane, *Lacunary Taylor and Fourier series*, Bull. AMS 70 (1964) 199–213: Mandelbrojt's problems; §III.1, Sidon sets (harmonic-
   analysis sense) contain $O(\log N)$ elements in any interval of length $N$ (see F9).
5. **Later quantitative work on Zygmund spectra.** A. Sartori, Comm. Math. Phys. 402 (2023) (arXiv:2101.06985), Theorem 4.3 /
   Appendix A: Nazarov's $4/p+\varepsilon$ for $D\Lambda\in\Lambda(p)$ only. O. Kovrijkine, PhD thesis (Caltech 2000; Lemma 5: consecutive shifts;
   Theorem 4: polynomial coefficients) and arXiv:math/0212129 (J. Math. Anal. Appl. 2004; relatively dense sets on $\mathbb R$, lacunary
   unions of intervals). M. Saucedo, S. Tikhonov, arXiv:2603.21950 (J. Geom. Anal. 2026): Logvinenko–Sereda for strong
   Zygmund-lacunary spectra in $\mathbb R_+$ and thick sets. None tracks the exponent of $\mu(E)$, none treats arcs, $K$ arcs,
   bounded span, or multi-scale sets on $\mathbb T$.
6. **Related techniques, no overlap.** F. Nazarov, A. Nishry, M. Sodin, Algebra i Analiz 25 (2013) (arXiv:1301.0529): Rademacher
   Fourier series, $\exp\{C\log^6\frac2\mu\}$, small shifts and a spreading lemma from N93. A. Borichev, F. Nazarov, M. Sodin,
   Math. Scand. 95 (2004) (arXiv:math/0301217) and F. Nazarov, M. Sodin, A. Volberg (arXiv:math/0208233): Remez-type bounds for
   quasianalytic (Bernstein, Denjoy–Carleman) classes; "lacunary" there refers to degrees of polynomial approximation.
   Ph. Jaming, J. Approx. Theory 149 (2007) (Nazarov's Amrein–Berthier principle in $\mathbb R^d$); N. Fontes-Merz, J. Approx. Theory
   140 (2006) (multidimensional Turán lemma); O. Friedland, Y. Yomdin, Studia Math. 218 (2013) (Turán–Nazarov on discrete sets);
   F. Nazarov, *Complete version of Turán's lemma …* (2000) ($e^{A(n-1)\mu(\mathbb T\setminus E)}$ for $\mu(E)\ge\frac13$).
7. **Remez constants** (Erdélyi 1992; Ganzburg, J. Approx. Theory 2012: $C_n(\lambda)=\frac12(8/\lambda)^{2n}(1+o(1))$ for trigonometric
   polynomials of degree $n$; Nursultanov–Tikhonov 2013; Tikhonov–Yuditskii, Constr. Approx. 2020). Consistent with the
   Bernstein–Walsh arc constant $\frac12\cot^d\frac\alpha4$ used in §2.2. No lacunary results.
8. **Concentration operators.** Landau–Widom (J. Math. Anal. Appl. 77 (1980)) and Slepian's discrete prolate spheroidal sequences
   (1978): for frequencies in a window of length $W$ and an arc of measure $\mu$, all but $W\mu+O(\log W\log\frac1\varepsilon)$ eigenvalues are
   $<\varepsilon$. With Poincaré's separation theorem this passes to any $p$-element subset of the window.
9. **Multi-scale sets.** Kahane–Weiss–Weiss (Ark. Mat. 1963) and Kahane 1962 Ch. VI: Cantor-type sets of measure zero for Hadamard
   series (different problem). The fractal uncertainty principle (Bourgain–Dyatlov) concerns porous sets at all scales and
   band-limited functions (different problem). No Swiss-cheese estimate for Zygmund spectra was found.
10. Our searches found no work of P. Ivanisvili on the quantitative Zygmund theorem or on Turán-type lemmas for lacunary spectra
    (they returned only unrelated works); the project's own related target (rademacher-exponent) concerns the NNS setting.

Web queries (8 Dec 2026): "Mandelbrojt theorem lacunary spectrum … arc estimate"; "Zygmund lacunary spectrum quantitative estimate
union of intervals Turán Nazarov exponent"; "Sidon set trigonometric polynomial small on an interval lower bound Remez … Erdős–Turán";
"Belov Quasianalyticity of the sum of a lacunary series"; "Ivanisvili Remez inequality Turán lemma uncertainty principle lacunary";
"arXiv 2603.21950 Logvinenko–Sereda lacunary"; "lacunary Fourier series … multiscale Cantor-type set … holes at many scales";
"Borichev Nazarov Sodin lacunary … spreading lemma Turán"; "Sidon set … vanishing to high order … Turán lemma sharpness";
"Swiss cheese set uncertainty principle"; "Remez type inequality … lacunary (Zygmund, B2 Sidon) spectrum on union of K arcs".
Automatically generated search summaries were disregarded where they asserted things not in the sources.

### 4.2 Novelty per claim
| Claim | Status (AFAWCT) | Basis |
|---|---|---|
| Theorem B = (N93-P) | **KNOWN** (statement) | N93 l. 3862–3866, with an unspecified absolute $A''$. New: the complete one-interval proof with $A''=5.3\cdot10^6$. |
| N93 l. 3138–3140 | statement true | Bernstein–Walsh for an arc (§2.2); only N93's justification is incomplete. |
| Lemma B0 | **KNOWN** | N93 l. 3911–4073. |
| Theorem A (one step, bound in $\tau_E$) | **PARTLY KNOWN** | Immediate from N93's ingredients (shift step + case $M\tau>1$); not stated in N93, N95, Sartori or Kovrijkine. |
| Cor. A1 (arcs) | **KNOWN in stronger form** | Every $\Lambda\in\mathcal Z_R$ has at most $1+\sqrt{2RN}$ elements among $N$ consecutive integers ($m(m-1)\le2R(N-1)$), i.e. (a) with $\sigma=\frac12$; Mandelbrojt (c) gives $C(\gamma,\Lambda)\le\exp\{B(R)/\mu(\gamma)\}$, no logarithm. N93 does not track $B(R)$. A1 adds explicit constants only. |
| $\beta^*_{\rm arc}=1$ | **KNOWN** | Mandelbrojt both directions; N93 §4.3; N95 l. 49–52. |
| Cor. A2, A3 (arcs of length $\ge\ell$; $K$ arcs, $\log K$) | **NEW** | The classical route (Mandelbrojt on one arc) gives only $\exp\{B(R)/\ell\}$, resp. $\exp\{B(R)K/\mu\}$. |
| Cor. A4 (span $N$, every $E$, $\log N$) | **NEW** | Previous routes give $\exp\{O(\sqrt{RN}\log\frac1\mu)\}$ (Turán–Nazarov with $\le1+\sqrt{2RN}$ terms) or $\exp\{B(R)N/\mu\}$ (bathtub + Mandelbrojt). |
| Cor. A5 | NEW as stated | Routine consequence of A3, A4, Theorem A. |
| Prop. 2.3, Lemma 2.4 (lower bound on arcs, $R=1$) | **PARTLY KNOWN** | $\beta^*\ge1$ is N93 §4.3. Mandelbrojt's theorem, (c)$\Rightarrow$(a), applied to Erdős–Turán blocks already gives $\beta\ge1$ on arcs for one $B_2$ spectrum. New as stated: the explicit bound $e^{c/\mu}$ with exponent exactly 1 (not $1-\varepsilon$) and explicit $c$, by an elementary proof. For Sidon sets in the harmonic-analysis sense no such bound holds (F9). |
| Prop. 4.1 (bad-subspace dimension $\gtrsim1/\mu$) | **PARTLY KNOWN** | Phenomenon known (item 8 above). New as stated: the elementary version with exponentially small eigenvalues, and the conclusion that N93's bound $\dim\le[4R(1-\mu)/\mu]$ is sharp up to constants. |
| Lemma 5.1 | NEW as stated | Elementary. |
| Prop. 6.1, local form of (ML1) | NEW as stated | Formal (N93's difference lemma). |
| Lemmas B6, B7, B8, B10; Theorem B9; Remark B9a; CB9 | **NEW** | No multi-scale estimate for Zygmund spectra found (item 9). The root reflection in B10 is a classical device. |
| Main question $\beta^*<2$; (ML1), (ML2), (ML3) for random holes | **OPEN** | No improvement of $\beta^*\le2$ for the whole class found; N95 and Sartori cover only $D\Lambda\in\Lambda(p)$. |

## 5. Required fixes
None is needed for the correctness of a [proved] statement as the constructors define their terms. F7 and F9 matter most
for readers.

- **F1 (constructor_B §1 Remark (1); ledger CB1r; NOTE row CB1/CB1r).** After "Theorem 1.4 as stated gives only normalized length
  $\le4\delta/\pi$", add: "N93's conclusion is nevertheless true: each component $F$ is an arc, and Bernstein–Walsh for an arc of
  half-angle $\alpha=\pi\mu(F)$ gives $1\le\sup_{\mathbb T}|q|\le\cot^n(\frac{\pi\mu(F)}4)(\frac\delta{4e})^n$, so $\mu(F)\le\frac4\pi\arctan\frac\delta{4e}<\delta$. Only the
  justification at l. 3138–3140 is incomplete; both thresholds work." In the ledger, write "justification completed" instead of
  "repair".
- **F2 (typo list; NOTE §3.1 item 2).** In constructor_B Remark (1) and NOTE row CB1r, "l. 3401" should be "l. 3403". Add N93 l. 4003:
  "$|\sigma_{n+1}|\le\frac1{n+1}R\mu(1-\mu)\le\frac{\mu^2}4$" should read "$|\sigma_{n+1}|^2\le\frac1{n+1}R\mu(1-\mu)<\frac{\mu^2}4$". Correct the copy of this
  inequality in NOTE §3.1 item 2 the same way.
- **F3 (CB9, progression form).** Add: "The choices depend measurably on $t$: by Step 0 of Lemma B1, $b(t)$ takes countably many
  values on Borel sets, so the reflected roots, $B(t)$, $k_1(t)$ and $d_t$ are Borel and piecewise constant; run the argument with
  $\kappa_1>\kappa$ and let $\kappa_1\downarrow\kappa$."
- **F4 (Remark B9a, small $M$).** Lemma B6 assumes $d_1<\mu/2$, which fails when $M(1-\rho)^L\le2$ (e.g. $M\le5$). The bullet runs only the
  levels $j\ge2$, where the exit term is $\le nt\le d_j/4\le d_2/4$. Replace "Lemma B6 is used for the whole $E$ as before" by: "Lemma B6 is
  used at the levels $j\ge2$ only, with hypothesis $d_2<\mu/2$ in place of $d_1<\mu/2$; this holds automatically, since
  $\mu/d_2=MQ(1-\rho)^L\ge Q/e>2$ by $(1-\rho)^{-L}\le e$ and $Q\ge16n^2$." The same sentence must drop $d_1<\frac\mu2$ from (S) for this
  bullet. Tag the bullet [sketch] until written out.
- **F5 (Remark B9a, divisibility).** Keep the $\rho\le\frac1{2(n+1)}$ variant (uniform in $Q$). For the variant "any $K\mid\rho Q$ with
  $K\ge4n\rho$", state the loss $(2K)^{2n}$ and that it is uniform in $Q$ only if $K$ is bounded independently of $Q$; otherwise delete it.
- **F6 (ledger CB4/CB6, NOTE rows).** State the hypotheses of Theorem B9 in the ledger, not just "periodic Swiss cheese": the set
  of §3.1 (digits base $Q$, $L$ levels, hole block of $\rho Q$ residues, centred or left-aligned), the standing assumptions (S)
  ($n=[8R/\mu]$, $\rho\le\frac19$, $(1-\rho)^{-L}\le e$, $d_1<\frac\mu2$, $Q\ge16n^2$), and $\rho\le\frac1{n+1}$, $4\mid\rho Q$, $M\ge8$; plus $L\le n$ for the
  $O(\frac R\mu\log\frac R\mu)$ form. "Uniform in $Q$" refers to this family only.
- **F7 (consistency of NOTE and constructor_A with this round).** (i) NOTE §5, l. 182–183, bullet "Shifts restricted to the lattices
  $d_{j+1}\mathbb Z$ … so again $e^{\Theta(n^2\log n)}$": false for the periodic Swiss cheese; delete it or replace it by a pointer to
  Theorem B9. Same for constructor_A §8 item 6 (l. 318–322). (ii) NOTE l. 159 ((E2)), l. 166 (span-$N$ paragraph) and rows A3–A3d
  (l. 199–203): remove "[conditional on (N93-P)]"; row CB2/CB3 already says the condition is discharged. (iii) NOTE (E3) (l. 161–163),
  row A5 (l. 205, last part), constructor_A l. 31, l. 229 and ledger A5 (l. 341): "all known bounds give $e^{\Theta(n^2\log)}$ on $E_{\rm SC}$"
  is superseded for periodic holes by Theorem B9; say "for random holes" or "before Theorem B9". (iv) Row A7 (l. 207) and constructor_A's
  (ML3) "[open]" (l. 257–260): restrict to random (or other non-periodic) holes; the periodic case under (S) with $L\le n$ is proved
  (Theorem B9, row CB6).
- **F8 (ledger CB5).** (ML4) and (ML5) are called "open as statements" but are stated nowhere. State them or drop the row.
- **F9 ("Sidon"; constructor_A l. 14–15, 26, 71, 73, 95, 334, 340; NOTE l. 72, 140, 165, 176, 198; AUDIT.md l. 5; blind_statements Z4).**
  Replace "Sidon" by "$B_2$ (Sidon in the additive sense, $R(\Lambda)=1$)" in each headline, and add one sentence: "For Sidon sets in the
  harmonic-analysis sense ($\sum|\hat f|\le B\|f\|_\infty$), which have $O(\log N)$ elements in any interval of length $N$, Mandelbrojt's
  theorem gives $C(\gamma,\Lambda)\le\exp\{C_\varepsilon\mu(\gamma)^{-\varepsilon}\}$ on arcs; the lower bounds here use $B_2$ sets with $\asymp\sqrt N$ elements per
  window." (AUDIT.md and blind_statements.md are outside this auditor's write permission; the fix is for their owners.)
- **F10 (Lemma B6, cosmetic).** (S) assumes $Q\ge16n^2$, but the proof of Lemma B6 uses only $Q\ge9$: the exit term is $<\frac18\mu$, the
  level-$j$ term $\le\frac9{32}\mu$, and the coarser levels add $\le\frac e4\sum_{k\ge1}Q^{-k}\mu=\frac{e}{4(Q-1)}\mu\le0.085\mu$, total $<0.4913\mu$. Say so in the
  statement.
- **F11 (Lemma B0, cosmetic).** Add "$R\ge1$ (true whenever $|\Lambda|\ge2$)", which gives $n\ge1$; for $|\Lambda|\le1$ the bound is trivial.
- **F12 (Prop. 6.1(b)).** Condition 3) of N93's difference lemma with $P=2^{3+\alpha}$ needs $\log\frac{AR}\mu\le2\log\frac{AR}{2\mu}$, i.e. $\frac{AR}\mu\ge4$.
  Add "$\mu_R\le\frac14$" (enough since $A,R\ge1$).
- **F13 (constructor_A §1 bookkeeping, cosmetic).** The same condition with $P=16$ needs $\frac{BR}\mu\ge4$; add it (or $\mu\le\frac14$).
- **F14 (Lemma 2.4).** Start the recursion with "$p_1$ an odd prime" (or $p_l>\max(2X_l+1,p_{l-1},2)$), since Lemma 2.1 needs odd $p$
  and the recursion as written allows $p_1=2$.
