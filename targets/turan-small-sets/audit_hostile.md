# Hostile audit (with literature duty) — turan-small-sets (W001-Q6, N234)

Author: Curated by Paata Ivanisvili.

Auditor role: hostile auditor + literature. Version audited: `constructor_A.md` v3 (file dated 2026-12-07 01:38) and the
ledger `NOTE.md` §7 (same date). Results of `paper/turan-constant/` (Theorem A, A′, Lemmas `poly`, `langer`, `far`, eq. `logder`,
§`sec:A` eqs. (4.2)–(4.6)) are used as established; their hypotheses were checked wherever they are invoked.
Audit numerics: `code_audit/` (`constants.py`, `extremal.py`, `t2_lower.py` and their `*_out.txt`; total 44 KB).

## 0. Summary
- **No claim is INVALID and none is INCOMPLETE.** Every [proved] claim was checked line by line, every constant was recomputed in
  30-digit arithmetic (`code_audit/constants_out.txt`: 32 checks, all pass, plus the $c_4$ issue below), and the condensed
  proof of P10 was reconstructed in full (§2.16).
- **Fixes (all minor, fully specified in §4).**
  - F1: C1 consequences (ii), (iii) and the first bullet of `NOTE.md` §7 are misstated; they need $\min\{\frac18,(c/7.2)^3\}$.
  - F2: Lemma CC must discard a finite set.
  - F3: Theorem M must take $\omega_g$ to be the lowest *active* frequency of a group.
  - F4: in P9, the constant $c_4=5C_2M_0^2$ is not justified when $M_0<0.924$, and (Mar) omits a shift term $\Lambda_0$.
  - F5: P9's "valid for $s_0\lesssim\log(1/x)$" and its Remark (a) overstate the range of cluster sizes.
  - F6: P10 must define $\gamma_0,x_{10},B_{10}$ and needs $\gamma_0>\Lambda_0$.
  - F7: P8′ needs the inherited hypothesis $\sigma\le16\pi L_0$.
  - F9: citation and writing-rule fixes. F11: one symbol, $C_Z$, names two different constants. F8 (optional) removes the factor $x$
    in E(b).
- **Cited results checked against the sources.**
  - Erdélyi's inequality (N), used in E and in P9 Remark (a), is exactly Theorem 2.3 of arXiv:1602.02315v1, which is Theorem 2.1.3
    of the published version (Sb. Math. 208 (2017) 433–464). The hypotheses match: real frequencies, complex coefficients, the
    full interval $[0,1]$, unnormalized $L^2$. The constant $\frac{\pi k}2$ matches; it comes from S. Denisov, Proc. AMS 144
    (2016) 1029–1039.
  - The Borwein–Erdélyi Nikolskii inequality for shift-invariant spaces (Proc. AMS 134 (2006)) holds only on interior intervals
    $[a+\delta,b-\delta]$, so it would *not* suffice for E; the constructor cites the right theorem.
  - Thm 1.1 of the unrefereed 2026 preprint arXiv:2607.10501v2 is as quoted (P4/P5). It is stated with $\lesssim$; the explicit
    constant $C_Z=2\sqrt2$ comes from its proof (§3.3).
  - Nazarov's OTAA 2000 theorem is as quoted (P3), and the normalization of $L^2(E)$ does not matter there.
- **Numerics (§2.20).** In every test the inequalities hold with large margins.
  - C1: the worst ratios found are at most 11% of the C1 exponent and at most 1.0022 times the polynomial Remez value
    $T_{n-1}(\frac{1+x}{1-x})$.
  - T2: Chebyshev approximants attain the lower bound (ratio/$T$ = 1.00000 for $n\le64$).
  - P9 lattice clusters: $\frac1{n-1}\log$ ratio $\le0.07$.
  - The Montgomery–Vaughan step (P10), the period-Parseval algebra (P9) and Erdélyi's (N) hold in all tests.
- **Novelty and openness.** T1/C1, T2, PV, CC, P6, P7, S, RF, M and P8–P10 are new as far as we can tell. E, P3 and L0 are routine
  consequences of known results, but none was found stated. P4 restates the cited preprint's Thm 1.1. No work was found that
  answers Q6, so **Q6 is still open as far as we can tell** (searches in §3, run 2026-12-07).

## 1. FINAL VERDICT per claim
| claim | verdict | novelty | fixes |
|---|---|---|---|
| T1 (local window) | **VALID** | NEW AS FAR AS WE CAN TELL (refines Nazarov 1993, Case 1) | — |
| C1 (7.2; 6.32, 1.17, 7.12) | **VALID WITH FIXES** (consequences (ii), (iii)) | NEW AS FAR AS WE CAN TELL | F1 |
| T2 (both bounds) | **VALID** | NEW AS FAR AS WE CAN TELL (lower bound classical) | — |
| P3 | **VALID** (conditional on Nazarov, OTAA 113 (2000)) | routine corollary, not found stated | — |
| P4 | **VALID** (conditional on arXiv:2607.10501v2, Thm 1.1, unrefereed) | rephrasing of that Thm 1.1 | F9 |
| P5 | **VALID** (same condition) | NEW AS FAR AS WE CAN TELL | F9 |
| Lemma PV | **VALID** | NEW AS FAR AS WE CAN TELL | — |
| Lemma CC | **VALID WITH FIXES** | NEW AS FAR AS WE CAN TELL | F2 |
| P6 | **VALID** | NEW AS FAR AS WE CAN TELL | — |
| P7 (+ remark (b)) | **VALID** | NEW AS FAR AS WE CAN TELL | — |
| Lemma S | **VALID** | NEW AS FAR AS WE CAN TELL | — |
| Lemma W | **VALID** | standard (weak type (1,1)) | F11 (notation) |
| Lemma RF | **VALID** | NEW AS FAR AS WE CAN TELL | F11 (notation) |
| Theorem M | **VALID WITH FIXES** | NEW AS FAR AS WE CAN TELL | F3 |
| P8, instances (a), (c) | **VALID** ((c): the multiplier bound is standard and correctly stated) | NEW AS FAR AS WE CAN TELL | F9 (tag) |
| P8′ | **VALID WITH FIXES** | NEW AS FAR AS WE CAN TELL | F7 |
| P8 instance (b) | **VALID** for the limit objects, as tagged | — | — |
| P9 | **VALID WITH FIXES** | NEW AS FAR AS WE CAN TELL | F4, F5 |
| P10 | **VALID WITH FIXES** (condensed but checkable; reconstructed in §2.16) | NEW AS FAR AS WE CAN TELL | F4(b), F6 |
| E (sup ⇔ $L^2$) | **VALID** ((N) verified against the source) | elementary given (N); not found stated | F8 (optional), F9 |
| Remark L0 | **VALID** | folklore-level | — |

## 2. Detailed checks

### 2.1 Tools
- (R) Remez. The statement $\sup_K|q|\le T_N(\frac{1+\varepsilon}{1-\varepsilon})\sup_F|q|$ for $|F|\ge(1-\varepsilon)|K|$ is the classical inequality
  $\|p\|_{[-1,1]}\le T_n(\frac{2+s}{2-s})$ when $|\{|p|\le1\}|\ge2-s$, with $s=2\varepsilon$. It is quoted in this form in Borwein–Erdélyi,
  Math. Ann. 316 (2000) 39–60, §1. The book numbering "GTM 161, Thm 5.1.1" was not checked (the book was not available to
  the auditor).
  - The complex-coefficient reduction ($q=\mathrm{Re}(\xi Q)$ at a maximum point $t_0$) is correct.
  - So are $y+\sqrt{y^2-1}=\rho_\varepsilon$ at $y=\frac{1+\varepsilon}{1-\varepsilon}$ and $L(\varepsilon)\le\frac{2\sqrt\varepsilon}{1-\varepsilon}$
    (numerically, $\max L(\varepsilon)(1-\varepsilon)/(2\sqrt\varepsilon)=0.9993$).
- (La), (Fa), Lemma `far` ($\Sigma_W\le\frac{n-1}{W^2}+\frac{2\Lambda}{\pi W}$, any $W>0$), eq. `logder`
  ($|R'/R|\le|z|\Sigma_W/(1-W'/W)$ for $|\mathrm{Re}z|\le W'<W$, with $|\mathrm{Re}z_j|^{-2}$ since $|z_j|\ge|\mathrm{Re}z_j|$): these are as in
  the turan-constant paper. Each use below has $\lambda_1=0$ and the stated $W$, $L$.
- (NT) Nazarov's Turán lemma, with $A_N$ absolute. (Ing) Ingham: only the absoluteness of $C_I$ is used. With the standard form
  $\int_{-T}^T|f|^2\ge\frac2\pi(T-\frac{\pi^2}{T\gamma^2})\sum|a|^2$ at $T=2\pi/\gamma$ one gets $C_I=4\pi/3$.
- (Kol) Weak type (1,1) for $H\mu$, $\mu\ge0$. Boole–Loomis gives $C_H=2/\pi$ in this normalization; only absoluteness is used.

### 2.2 Theorem T1 — VALID
- Reductions (frequency shift; fewer active terms; $m=1$) are correct, since the right side increases in $n$.
- Window $K\ni t_*$, $|K|=h\le1$, $K\subset I$: $\sup_I|P|=\sup_K|P|$ and $\sup_{I\setminus E}\ge\sup_{K\setminus E}$.
- $G=Ce^{\beta z}R$ is zero-free on $K'$, because its zeros have $|\mathrm{Re}z|>W=h/(2\theta)\ge h>h/2$.
- The splitting $\log\frac{\sup|p|}{\sup_{K'\setminus E'}|p|}\le\log\frac{\sup|Q|}{\sup_{K'\setminus E'}|Q|}+\mathrm{osc}_{K'}\log|G|$ is correct.
- (R) applies with $\varepsilon\le x/h<1$; $N\le n-1+\Lambda W/\pi$ follows from (La)(a) on the strip of half-width $W$.
- $\mathrm{osc}\log|G|\le|\mathrm{Re}\beta|h+\mathrm{osc}\log|R|$, and (Fa) with $L=h$ gives the displayed bound.
- For $\theta\le\frac12$: $\frac{\theta^2}{1-\theta}\le\theta$ and $\frac\theta{1-\theta}\le1$.
- Constants: $3\sqrt\pi+1=6.31736<6.32$ and $\frac3{2\sqrt\pi}+\frac1\pi=1.16459<1.17$.
- Quantifiers ("for every $h\in(x,1]$, $\theta\in(0,\frac12]$") are as used.

### 2.3 Corollary C1 — VALID WITH FIXES (F1)
- With $h=x/u^2$ and $\theta=0.26u$: $x<h\le1$, $\theta\le0.13$, $L(u^2)=\log\frac{1+u}{1-u}\le\frac83u$ for $u\le\frac12$ (the max of $L(u^2)/u$ is $2.197$),
  and $\Lambda h\le(n-1)u$ since $y\le u^3$.
- Bracket: $\frac83(1+\frac1{0.52\pi})+6.32\cdot0.26+1.17=7.11223<7.12<7.2$.
- Consequence (i) is correct: since $y\le Kx$, $u\le\frac12$ holds whenever $x\le\frac14$ and $Kx\le\frac18$.
- Consequence (ii) is **wrong as stated** for fixed $x$. The loss exponent is $7.2(n-1)\max\{\sqrt x,o(1)\}$, which is not $o(n)$.
  The correct statement is: loss $\le7.2\sqrt x\,(n-1)+o(n)$ uniformly over families with $\Lambda(P)|E|=o(n)$.
- Consequence (iii) is **wrong as stated** when $c>3.6$, because C1 is silent when $\Lambda x/(n-1)>\frac18$. The correct bound is
  $\Lambda(P)|E|\ge\min\{\frac18,(c/7.2)^3\}(n-1)$ (for $|E|<\min\{\frac14,(c/7.2)^2\}$).
- The same error is in `NOTE.md` §7, lines 100–101, first half ("Every counterexample needs $\Lambda(P)|E|\ge(c/7.2)^3(n-1)$"). The
  second half, the window version, is correct: rescaling a window $K\ni t_*$ with $\Lambda|K|\le n-1$ to unit length gives spread
  $\le n-1$, so C1 applies with $u=x_K^{1/3}$ and gives the stated density.

### 2.4 Theorem T2 — VALID
- Upper bound: T1 with $h=1$ and $\theta=\sqrt\kappa\le\frac12$ (since $\kappa\le\frac14$). Then $\frac{\Lambda}{2\pi\theta}\le\frac{\sqrt\kappa(n-1)}{2\pi}$ and
  $1.17\Lambda\le1.17\kappa(n-1)$, using that $L$ is increasing.
- Lower bound: Lemma `poly` gives $Q(u_\epsilon)\in\mathcal E_n$ with frequencies $k\epsilon$ and spread $\le(n-1)\epsilon\le\kappa(n-1)$.
  Uniform convergence on $I$ gives ratios $\to T_{n-1}(\frac{1+x}{1-x})\ge\frac12\rho_x^{n-1}$, with $E=(1-x,1]$ of measure $x$.
- The limit statement follows since $\mathcal M_n$ is monotone in $\kappa$.
- Numerically, ratio/$T_{n-1}=1.00000$ for $n=8,\dots,64$ and $\epsilon=10^{-3}/n^2$ (`t2_lower_out.txt`). For $\epsilon$ not $\ll n^{-2}$
  the approximant is far from $Q$ (`extremal_out.txt`, Part A), which is why the limit $\epsilon\to0$ is needed.

### 2.5 Proposition P3 — VALID (conditional)
- Cited theorem: $\|p\|_{L^q(\mathbb T)}\le e^{A(n-1)\mu(\mathbb T\setminus E)}\|p\|_{L^q(E)}$ for $\mu(E)\ge\frac13$ and $q\in[0,2]$.
  - It agrees with two independent restatements of Nazarov's OTAA 2000 theorem:
    - arXiv:1701.03407, Theorem 10, p. 17: $q=2$, $n+1$ integer frequencies, $\int_{\mathbb T}|p|^2dm\le e^{An\,m(\mathbb T\setminus E)}\int_E|p|^2dm$ with $m$
      normalized and $\int_E$ not divided by $m(E)$;
    - arXiv:1602.00098, §5: $0<p\le2$, $\|P\|_{L^p(E)}\ge e^{-B(n-1)\lambda(\mathbb T\setminus E)}\|P\|_{L^p(\mathbb T)}$.
  - The normalization of $L^2(E)$ differs between sources by a factor $\mu(E)^{1/2}\in[3^{-1/2},1]$. P3's last step
    $\|p\|_{L^2(E)}\le\sup_E|p|$ holds for both normalizations.
- Proof: $\tau=2\pi/\omega\le1$, $J_0=\lfloor1/\tau\rfloor$, $J_0\tau\ge\frac12$ (both cases checked). Every point outside $E'$ has a
  translate in $I\setminus E$, and $P$ is $\tau$-periodic.
- $|E'|\le x/J_0$ gives $\mu(\mathbb T\setminus E_{\mathbb T})\le2x\le\frac23$, so $\mu(E_{\mathbb T})\ge\frac13$.
- $\sup|p|\le\sum|c_k|\le\sqrt n\|p\|_{L^2(\mathbb T)}$ by normalized Parseval. Correct.

### 2.6 Propositions P4, P5 — VALID (conditional on an unrefereed 2026 preprint)
- Cited statement, checked against arXiv:2607.10501v2: Theorem 1.1 gives $|g(X)|\lesssim k\,e^{4k\,\mathrm{arcosh}X}\|g\|_{L^2[-1,1]}$ for $X\ge1$, any
  $k$-term sum with arbitrary real frequencies, unnormalized $L^2$.
  - Its proof (§3.3, from Propositions 3.7 and 3.10) gives the explicit constants $2\sqrt2$ for $1\le X\le2$ and $1$ (with $e^{3k\,\mathrm{arcosh}X}$) for $X\ge2$.
  - So $C_Z=2\sqrt2$ works for every $X\ge1$, as used.
- (Z): an affine map of $J$ onto $[-1,1]$ sends $t$ at distance $d$ to $X=1+2d/|J|$. Frequencies are rescaled, which is allowed.
  $\|g\|_{L^2[-1,1]}\le\sqrt2\sup$. And $\mathrm{arcosh}(1+\delta)\le\sqrt{2\delta}$.
- P4(i): $1+2d/|J|\le\frac{1+\delta}{1-\delta}$ and $\mathrm{arcosh}\frac{1+\delta}{1-\delta}=L(\delta)$. The sup over the closed $J$ equals the sup over
  $[0,1-\delta)\subset I\setminus E$ by continuity.
- P4(ii): the longer side has length $\ge\frac{1-\delta}2$, so $2d/|J|\le\frac{4\delta}{1-\delta}$, and $4\sqrt{8\delta/(1-\delta)}=8\sqrt{2\delta/(1-\delta)}$.
- P5:
  - $d_1\le x$ and $d_{i+1}\le(1+\frac1\eta)d_i+x$; the induction $d_i\le x(2+\frac1\eta)^{i-1}$ is correct.
  - The covering of $[t_*,1]$ gives $\frac12\le x((3/\eta)^m+1)$ (using $2+\frac1\eta\le\frac3\eta$), which equals $\frac14+x<\frac12$: a
    contradiction.
  - The case where $[t_*,1]$ contains no component is impossible since $|E|<\frac12$. Good $G_i$: $\mathrm{arcosh}(1+2\eta)\le2\sqrt\eta$
    (numerically, $\max\mathrm{arcosh}(1+2\eta)/(2\sqrt\eta)=0.99996$).
- P4(i) is the cited theorem rephrased. The preprint itself stresses the exponent $O(k\sqrt\delta)$ at $X=1+\delta$, its §1.2.2.

### 2.7 Lemma PV — VALID
- Reduction to $\lambda_1=0$: $V(n',\sigma')+\lambda_1\le V(n',\sigma)$ because $\sigma'+\lambda_1\le\sigma$ and $3+\frac2\pi\ge1$.
- Step 1 (argument principle): on $[a,b]\times[h,Y]$ the top side contributes $o(1)$ (the frequency-0 term dominates as
  $\mathrm{Im}z\to+\infty$), and the vertical sides contribute $\le\pi(n'-1)$ each by (La)(b). On $[a,b]\times[-Y,h]$ the bottom side
  contributes $\sigma(b-a)+o(1)$. This gives $-2\pi(n'-1)\le\Delta_H\le\sigma(b-a)+2\pi(n'-1)$.
- Along $H$: $\mathrm{Im}(\beta z)$ increases by $(b-a)\mathrm{Im}\beta$; each linear factor turns by $<\pi$; and
  $|\Delta\arg R|\le\frac{\Sigma_1}{1/2-\epsilon}\int(|t|+h)$ by `logder` with $W=1$ and $W'=\frac12+\epsilon$.
- Dividing by $b-a>1$ gives $|\mathrm{Im}\beta|\le\sigma+2\pi(n'-1)+\pi N+\Sigma_1/2$, using that $\beta$ is independent of $\epsilon$.
- Step 2: the monotonicity of $\arg(t-z_j)$ is correct, and $\sum_i|\Delta_i\arg R|\le\Sigma_1/2$.
- Total $(4\pi+1)(n'-1)+(3+\frac2\pi)\sigma$, recomputed.

### 2.8 Lemma CC — VALID WITH FIXES (F2)
- Counting: endpoints of components interior to $I$ are zeros of $g_+g_-$.
  - $g_\pm\in\mathcal E_{2n_An_B}$ and $g_\pm\not\equiv0$: the frequencies of $A\bar B$ lie in $(-\infty,0)$ and those of its conjugate in
    $(0,\infty)$, and the extreme frequency comes from a unique pair.
  - The spread is $\le2(\Omega+\sigma_B)$. (La)(a) on the strip $|\mathrm{Re}z-\frac12|\le\frac12$ gives $\le2n_An_B-1+(\Omega+\sigma_B)/\pi$ zeros per
    sign, so $r\le4n_An_B-1+2(\Omega+\sigma_B)/\pi$.
- Argument: on a component the branch of $\arg F$ stays in one interval of length $2\eta'$. Also $\tilde B=e^{i\sigma_Bt}\overline{B_0}$ has
  frequencies in $[0,\sigma_B]$, $|\tilde B|=|B|$, and $-\Delta\arg B_0\le\Delta\arg\tilde B$. PV is applied to $A$ and $\tilde B$.
- Gap: the proof uses $Y\subset\Sigma$, but points with $A=B=0$ satisfy $|A+B|\le\eta|B|$ and lie in $Y\setminus\Sigma$. They are finitely
  many (zeros of $A\not\equiv0$ on $I$), so $|Y|\le|\Sigma|$ still holds. If $B\ne0$, then $|A+B|\le\eta|B|<|B|$ forces $A\ne0$.

### 2.9 Proposition P6 — VALID
- Recomputed: $\eta'=\arcsin\frac1{16}=0.0625408$; $0.9-\frac{4\eta'}\pi=0.82037\ge0.8203$; $V(n-1,\sigma)+0.1251(4n-5)\le14.067n+3.637\sigma$;
  $\Omega\le17.152n+4.434\sigma$. This contradicts $\Omega=\sigma+d>17.2n+4.44\sigma$.
- $\sup_I|p|\le33\frac{\sup_I|q|}{\sup_S|q|}m_S$.
- (ii): $u_q\le u$ needs $n-1\ge2$, i.e. $n\ge3$ (assumed). In the near case $\Lambda(p)\le17.2n+4.44\sigma\le(25.8+4.44\kappa)(n-1)$.

### 2.10 Proposition P7, remark (b), Lemma S — VALID
- Level set: $|G|\ge g$, else C1 (with $u(g)\le v\le\frac12$) gives $\sup|B|\le\frac12\sup|B|$.
- Far case:
  - $\frac{4\eta'}\pi\le\frac{\sqrt x}{4\pi}\le\frac{\sqrt x}6$, $2\eta'(4n_An_B-1)\le\sqrt x\le1$, and the $\sigma_B$ coefficient is
    $3+\frac2\pi+\frac16=3.8033\le3.81$.
  - Then $\frac65\cdot(13.57,3.64,3.81)=(16.284,4.368,4.572)\le(16.3,4.4,4.6)$, and $16.284(n-2)+1.2\le16.3n$.
  - $\frac1\eta\le\frac{\pi(n^2+4)}{\sqrt x}$; the final chain was rechecked.
- Near case: $\Lambda x/(n-1)\le2(16.3+9\kappa)\sqrt x+2\kappa x$.
- Remark (b): $\log(8\pi(n^2+4))\le2\log n+5$ for $n\ge2$. Both $v(x')\le v(x)+v(x_n)$ and $\epsilon_n=15.4v(x_n)n+2\log n+5=o(n)$ check.
- Lemma S is the far case verbatim with general $r_A,r_B$; no polynomial-like assumption is used.

### 2.11 Lemma W — VALID
- $\|\mathrm{Im}(Q'/Q)\|_{L^1}=\pi N$.
- $\mathrm{Re}(Q'/Q)=\pi H\mu$ with $\mu=\sum P_{|b_j|}(\cdot-a_j)$ (conjugate Poisson kernel; $P_0=\delta$), $\|\mu\|=N$.
- $|w|\ge K$ implies $\max(|\mathrm{Re}w|,|\mathrm{Im}w|)\ge K/2$.
- $\Phi=|Q'|^2-K^2|Q|^2$ has exact degree $2N$ and negative leading coefficient, so $\{\Phi\ge0\}$ is a union of $\le N$ compact
  intervals.
- The constant $2\pi(1+C_H)$ is called $C_Z$ in the text, the same symbol as the preprint's constant in §5 (F11).

### 2.12 Lemma RF — VALID
- (a): $|\beta_g|+|R_g'/R_g|\le(\frac{3\sqrt\pi}2+3\pi+\frac32)(n_g-1)+(\frac3{2\sqrt\pi}+2+\frac3\pi)\sigma_g=13.5835(n_g-1)+3.8012\sigma_g$, recomputed.
  It uses $|\mathrm{Re}\beta|$ from (Fa) ($\theta=\frac12$, $L=1$), $|\mathrm{Im}\beta|$ from PV Step 1 with $N\le n-1+\sigma/\pi$ and
  $\Sigma_1\le n-1+2\sigma/\pi$, and $|R'/R|\le2|z|\Sigma_1\le\Sigma_1$ on $I$.
- (b): $K'\ge\epsilon_0/(2T_w)\iff\gamma\ge8\pi K_0/\epsilon_0$. Lemma W gives $|Z_g|\le2C_ZT_wN_g/\epsilon_0$ with at most $N_g+1$
  components, so the $t$-set meeting $Z_g$ has measure $\le|Z_g|+(N_g+1)T_w$. Adding the end piece $T_w$ and $2x$ gives exactly $x''$.
- (c): zeros of $Q_g$ in $C_t$ would lie in $Z_g$. $|(\log h_g)'|\le\epsilon_0/T_w$ and $e^{\epsilon_0}-1\le2\epsilon_0$ ($\epsilon_0\le\frac12$).
- (d): $|F_t|\ge T_w/2$. (Ing) is on an interval of length exactly $4\pi/\gamma$ and gaps $\ge\gamma$. (NT) holds with $|J|/|F_t|\le2$.
  Then $\Sigma_t\le\frac{\Gamma_k}2m_S+\Gamma_k\epsilon_0\Sigma_t$, so $\Sigma_t\le\Gamma_km_S$.

### 2.13 Theorem M — VALID WITH FIXES (F3)
- Induction and uniformity: all constants ($x_m$, $C_m=m\Gamma_mC_{m-1}$, $B_m$) depend only on $(m,\kappa)$. Running maxima and minima
  make the hypothesis cover $\le m-1$ clusters. Groups are sums of clusters of the same type.
- Pigeonhole: there are $m-1$ gaps and $m$ ranges $J_j$, so some $J_{j_0}$ is empty.
- Case 1: $\Lambda\le(m-1)D_0M^{m-1}+\kappa n$, and $M^{m-1}x/\delta=x^{1/2-(m-1)/(4m)}\le x^{1/4}$. Also $\max\{\sqrt x,y^{1/3}\}\le(\cdots)^{1/3}$ since
  $\sqrt x\le x^{1/6}$.
- Case 2, RF hypotheses: $K_0\le17.41n+3.81(m-1)\gamma/M$. Then $8\pi K_0/\epsilon_0\le\gamma$ when $M\ge192(m-1)/\epsilon_0$ (since $8\pi\cdot3.81=95.76\le96$)
  and $x^{-1/2}\ge876/\epsilon_0$ (since $8\pi\cdot17.41=437.6\le438$). And $\gamma\ge4\pi$ holds.
- Measure bookkeeping: with $\gamma\ge n/\sqrt x$, $\sum_g\sigma_g\le(m-1)\gamma/M+\kappa n$ and $k\le m$, one gets
  $x''\le2x+(\frac{4\pi(1+C_H)}{\epsilon_0}+1)[4\pi(1+\frac1\pi)\sqrt x+4(m-1)x^{1/(4m)}]+4\pi(m+1)\sqrt x\le\xi_m(x)$ with the stated $c_m$.
- Ambiguity (F3): Lemma RF needs $h_g=e^{-i\omega_gt}q_g$ to have lowest *active* frequency $0$, but the proof only says "with $\omega_g$
  its lowest frequency".
  - If this means the left end $\omega_c$ of the group's first band, the hypothesis fails when that cluster has no active frequency at
    $\omega_c$; the clusters are only assumed to have frequencies in $[0,\kappa(n_c-1)]$. Clusters inside a group may also overlap and
    cancel, possibly to $q_g\equiv0$.
  - The repair is to take the lowest active frequency of $q_g$ and drop groups that vanish identically. Gaps between consecutive
    groups stay $\ge\gamma$, because every frequency of a later group exceeds every frequency of an earlier one by $\ge\gamma$, and $\sigma_g$
    only decreases.

### 2.14 Proposition P8, Corollary P8′, instances — P8 VALID; P8′ VALID WITH FIXES (F7)
- P8:
  - (1) $|\Phi(\theta_*,s)|\ge M'/2$ on $J_*$, with $|J_*|\ge\frac1{2L}$.
  - (2) The count gives $|J_*|>2T+x/\eta$, so a good full period exists; on it some $t_1$ has $Dt_1\equiv\theta_*$ and $|P(t_1)|\ge\frac12\sup_I|P|$.
  - (3) After rescaling the spread is $\le2\pi(m-1)+2\pi\sigma/D\le K(n-1)$ (this uses $\sigma\le D$ and $n\ge2$), the relative exceptional
    measure is $\le\eta$, and C1 applies.
- P8′: for $D\ge16\pi L_0$, $\eta=\sqrt x$ gives $\frac{4\pi}D+\sqrt x<\frac1{2L_0}$. Then $(K\sqrt x)^{1/3}\ge x^{1/4}$ since $K>1$, and
  $B\le3.6\iff u\le\frac12$.
  - For $D<16\pi L_0$ the spread is $\le(m-1)D+\sigma$.
  - Both branches need $\sigma\le16\pi L_0$, which P8′ does not state (F7). It holds in instances (a)–(c), where $\sigma\le1$.
- Instance (a): $L=\eta_0/\sin(\eta_0/2)\le1/\sin\frac12=2.0858$. The coalesced limit has $L=2$ exactly. The limit passage is
  legitimate: the constants are fixed, and sup over $I$ and over $I\setminus E$ converge uniformly.
- Instance (b): Markov's inequality with constant $2(r-1)^2$ on a unit interval holds for complex polynomials (by the real-part trick).
  It is correctly tagged as a statement about limit objects.
- Instance (c):
  - $h_j=a_j+b_je^{ij\tau s}$ with $\sigma\le(m-1)\tau\le1$, and $\Phi=A(e^{i\theta})+B(e^{i(\theta+\tau s)})$.
  - The identity is $i\tau zB'=T_\mu(\Delta_\tau B)$, with $\mu(v)=\frac{iv}{e^{iv}-1}$ analytic on $[0,1]$ ($\mu(0)=1$). The text omits the factor $i$, which
    does not matter since only moduli are used. Also $\|\Delta_\tau B\|_\infty\le2M'$.
  - Multiplier bound: for $\psi\in C_c^\infty$ with $\psi=\mu$ on $[0,1]$, Poisson summation gives
    $\sum_j\psi(j\tau)e^{ij\theta}=\frac1\tau\sum_k\hat\psi(\frac{2\pi k-\theta}\tau)$, so
    $\|K_\tau\|_{L^1(d\theta/2\pi)}\le\frac1{2\pi}\cdot\frac1\tau\int_{\mathbb R}|\hat\psi(\theta/\tau)|d\theta=\frac1{2\pi}\|\hat\psi\|_{L^1}$, uniformly in $\tau$.
  - This bound is standard and correctly stated. So $L\le\max\{1,\frac1\pi\|\hat\psi\|_1\}$, and (c) is VALID with no "modulo".

### 2.15 Proposition P9 — VALID WITH FIXES (F4, F5)
- (Nik): if $|F|>\frac12$ then (NT) gives $\sup|f|<(2A_N)^{s_0-1}\lambda\sup|f|=\sup|f|$, which is absurd. So $N=\sqrt2(2A_N)^{s_0-1}$.
- (Mar):
  - $f=gQ$, $|g'Q|\le K_0|f|$, and Markov $\sup|Q'|\le2N_0^2\sup|Q|$ (complex coefficients, unit interval). Also
    $|g(t)/g(t_1)|\le e^{K_0}$, so $|gQ'|\le2N_0^2e^{K_0}|f(t_1)|$.
  - **Gap (F4(b))**: the factorization of Lemma RF(a) needs lowest active frequency $0$, but $h_j$ may start at $\lambda_1\in(0,\Lambda_0]$.
    Absorbing $e^{i\lambda_1t}$ into $g$ gives $|g'/g|\le K_0+\Lambda_0$, so $M_0$ must be $K_0+\Lambda_0+2N_0^2e^{K_0}$.
- Period Parseval:
  - $\int_W|F|^2=T\|h(a)\|^2$ exactly (full period). The diagonal of $\|\Delta\|^2$ is $\le T^3\|\beta\|^2/3$.
  - Off-diagonal, by parts: the boundary term at $a$ vanishes since $\delta(a)=0$. The boundary term at $a+T$ is the Hilbert form with
    $u_j=\delta_j(a+T)e^{ijD(a+T)}$, bounded by $\frac\pi DT^2\|\beta\|^2$. The "equal values" remark is not needed. The integral term is
    $\le\frac\pi DT^2\|\beta\|^2$.
  - Hilbert's inequality $|\sum_{j\ne j'}u_j\bar v_{j'}/(j-j')|\le\pi\|u\|\|v\|$ is used correctly. So $\|\Delta\|^2\le\frac43T^3\|\beta\|^2$, and
    $2\sqrt{4/3}=2.3094\le2.31$, $\frac43\le1.34$.
  - $|T\|h(a)\|^2-\int_W\|h\|^2|\le T^2\sup\|h\|\|\beta\|$, which is in fact better than the stated $2T^2$.
- **Constant $c_4$ (F4(a))**:
  - The chain gives $|\int_W|P|^2-\int_W\|h\|^2|\le T^2C_2H(4.31M_0+1.34TM_0^2)\le T^2C_2H(4.31M_0+0.335M_0^2)$ for $T\le\frac14$.
  - This is $\le5C_2M_0^2T^2H$ only if $M_0\ge4.31/4.665=0.9239$.
  - $M_0$ can be small: for $s_0=1$, $M_0\approx3.81\Lambda_0$ (after F4(b), $\approx4.81\Lambda_0$).
  - Fix: $c_4:=5C_2\max\{M_0,M_0^2\}$. With this, $D_0$ changes and nothing else does.
- Good periods: $|I\setminus G|\le\sqrt x+T$ and $\#\text{good}\le1/T$. Also $\int_G|P|^2\ge H(1-C_2(\sqrt x+T)-c_4T)\ge\frac H2$ under
  $T\le1/(4(1+C_2+c_4))$ and $\sqrt x\le1/(4C_2)$.
- C1 on good periods: the rescaled spread is $\le2\pi(\kappa(n-1)+1)$, using $\Lambda_0\le D$. Then $u=(2\pi(\kappa+1)\sqrt x)^{1/3}$, which
  dominates $x^{1/4}$.
- The final Cauchy–Schwarz step and the small-$D$ branch (spread $\le(\kappa D_0+\Lambda_0)(n-1)$) are correct.
- **Range (F5)**:
  - P9 is proved for fixed $(s_0,\Lambda_0,\kappa)$, with $C_2=2(2A_N)^{2(s_0-1)}$, $M_0=e^{O(s_0+\Lambda_0)}$ and $D_0=e^{O(s_0+\Lambda_0)}$.
  - So $x_9$ must satisfy $\sqrt{x_9}\le1/(4C_2)$ and $(\kappa D_0+\Lambda_0)x_9\le\frac18$, i.e. $x_9=e^{-O(s_0+\Lambda_0)}$. Moreover
    $\epsilon_n=\frac12\log n+(s_0-1)\log(2A_N)+O(1)$ depends on the class.
  - Hence "valid for $s_0\lesssim\log(1/x)$" (summary table, P9 row; `NOTE.md` §7, lines 117–118) must be read as a uniformity remark.
    It is not Q6 for a class whose $s_0$ grows as $x\to0$, because $\epsilon_n$ may not depend on $E$.
  - In Remark (a), the clause "sizes up to $\approx x^{-1/4}$ are allowed" contradicts the caveat in the same sentence ("$D_0$ still grows
    like $e^{O(s_0+\Lambda_0)}$ through (Mar)"). With (N), $C_2=(\pi s_0/2)^2$, but the small-$D$ branch still needs $D_0x\to0$, so sizes up to
    $x^{-1/4}$ are **not** allowed. The range stays $s_0+\Lambda_0\lesssim\log(1/x)$.
- Numerics: the two period-Parseval inequalities hold on 200 random and near-cancelling instances, with worst ratios $0.41$ and
  $0.52$ (Part E).

### 2.16 Proposition P10 — VALID WITH FIXES (F4(b), F6); reconstruction
The condensed proof was reconstructed step by step:
- Mean value. For gaps $\ge\gamma$, $\int_0^T|\sum a_ge^{i\omega_gt}|^2=T\|a\|^2+\sum_{g\ne g'}a_g\bar a_{g'}\frac{e^{i(\omega_g-\omega_{g'})T}-1}{i(\omega_g-\omega_{g'})}$.
  Each of the two resulting Hilbert forms is $\le\frac{3\pi}{2\gamma}\|a\|^2$ by the Montgomery–Vaughan generalized Hilbert inequality
  (J. London Math. Soc. (2) 8 (1974) 73–82, Thm 1, which is scale-invariant). Hence $|\int_0^T-T\|a\|^2|\le\frac{3\pi}\gamma\|a\|^2$, and
  at $T=15\pi/\gamma$, $0.8T\|a\|^2\le\int_W|F|^2\le1.2T\|a\|^2$. This needs only Thm 1, not the normalization of the corollary.
- Bilinear bound. $iK$ with $K_{gg'}=1/(\omega_g-\omega_{g'})$ is Hermitian, so its norm is $\sup|\langle iKa,a\rangle|/\|a\|^2\le\frac{3\pi}{2\gamma}$. The
  claimed $\frac{6\pi}\gamma$ is valid but weak.
- Off-diagonal of $\|\Delta\|^2$: the boundary term at $a+T$ is a *quadratic* form, $\le\frac{3\pi}{2\gamma}T^2\|\beta\|^2$, and the integral term
  is $\le\frac{6\pi}\gamma T^2\|\beta\|^2$. The total $\frac{7.5\pi}\gamma T^2\|\beta\|^2=\frac12T^3\|\beta\|^2$ is exactly the stated value. Then
  $\|\Delta\|^2\le(\frac13+\frac12)T^3\|\beta\|^2\le0.84T^3\|\beta\|^2$.
- $\int_W|P|^2\ge0.8T\|h(a)\|^2-2\sqrt{1.2\cdot0.84}\,T^2\|h(a)\|\|\beta\|$ and $0.8T\|h(a)\|^2\ge0.8\int_W\|h\|^2-1.6T^2\sup\|h\|\|\beta\|$. Since
  $2.008+1.6\le3.61$ and $\|\beta\|\le M_0\sqrt{C_2H}$, this gives the stated $3.61T^2M_0C_2H$. Also $0.8\cdot\frac34-0.2=0.4$.
- Window spread $(\kappa'(k-1)\gamma+\Lambda_0)T\le15\pi(\kappa'+1)(n-1)$ needs $\gamma\ge\Lambda_0$ and $k\le n$. The latter needs disjoint bands,
  i.e. $\gamma>\Lambda_0$ strictly, and $h_g\not\equiv0$. With $\gamma=\Lambda_0$ two groups can cancel exactly
  ($e^{i\omega t}e^{i\Lambda_0t}-e^{i(\omega+\Lambda_0)t}=0$).
- Missing definitions (F6): $\gamma_0$, $x_{10}$ and $B_{10}$ are not written. The proof needs
  $\gamma_0:=\max\{2\Lambda_0,60\pi,120\pi C_2,271\pi M_0C_2\}$, from $T\le\frac14$, $C_2T\le\frac18$ and $3.61TM_0C_2\le0.2$.
  It also needs $\sqrt x\le1/(8C_2)$ and $B_{10}(x)=7.2\max\{(15\pi(\kappa'+1)\sqrt x)^{1/3},((\kappa'\gamma_0+\Lambda_0)x)^{1/3}\}\le3.6$.
  F4(b) applies to (Mar) here as well.
- Numerics (Part D1): Gram eigenvalues lie in $[0.912,1.083]\subset[0.8,1.2]$ and $\|K\|\le3.00\le\frac{3\pi}2$. This was tested for
  $k\in\{5,20,60\}$, 30 gap patterns each (the lattice, and random gaps $\ge\gamma$).

### 2.17 Proposition E — VALID; cited inequality (N) verified
- Source check of (N):
  - Erdélyi, arXiv:1602.02315v1, Theorem 2.3: $\|f\|_{[0,1]}\le\frac{\pi n}2\|f\|_{L^2[0,1]}$ for
    $f\in\mathcal T_n=\{\sum_{j\le n}a_je^{i\lambda_jt}:a_j\in\mathbb C,\ \lambda_1<\dots<\lambda_n\}$, the sup taken over the whole closed interval.
  - Published as T. Erdélyi, *Inequalities for exponential sums*, Sb. Math. 208 (2017), no. 3, 433–464 (Mat. Sb. 208:3, 132–164),
    Theorem 2.1.3 there. This was checked in the author's version dated November 8, 2016, whose proof applies Theorem 2.1.1 in the
    same way.
  - Proof: (1.5), $|f(0)|\le\frac{\pi n}2\|f\|_{L^2[0,1]}$ for $\mathrm{Re}\lambda\ge0$, which contains $\mathcal T_n$. This is Denisov's constant
    (S. Denisov, Proc. AMS 144 (2016) 1029–1039), extended by Erdélyi via Kós's method and Lachance–Saff–Varga.
  - The proof applies the endpoint inequality (Theorem 2.1 there, with the constant $\frac\pi2$ of (1.5) in place of $(\gamma+\varepsilon_n)^{1/2}$) on $[0,y]$
    and on $[y,1]$ (using $f(-t)\in\mathcal T_n$), and adds the two. I re-derived this step. The proof's "$y\in[-1,1]$" is a typo for $y\in[0,1]$.
  - Fewer than $k$ active terms only improve the bound.
- The shift-invariant-space inequality (Borwein–Erdélyi, Proc. AMS 134 (2006) 3243–3246; Thm 14.7 of 1602.02315) bounds only
  $\|f\|_{[a+\delta,b-\delta]}$. It cannot replace (N), because $\sup_I|P|$ may be attained at an endpoint.
- (a): $\sup_I|P|\le\frac{\pi n}2\|P\|_{L^2(I)}\le\frac{\pi n}2e^{\varphi n+\eta_n}\|P\|_{L^2(I\setminus F)}\le\dots\sup_{I\setminus F}|P|$, since $|I\setminus F|\le1$.
- (b): Chebyshev gives $|G|\le\mu/\lambda=x$, $0<|E|\le2x<x_0$ and $\sup_{I\setminus E}|P|^2\le\lambda\sup_I|P|^2$, so
  $\mu\ge xe^{-2B^*(2x)n-2\epsilon_n}$. Correct; see F8 for removing $x$.
- Numerics: for $k\le7$, $\max_t\sup_f|f(t)|/\|f\|_2\le k$ (it approaches $k$, the Legendre value, in the polynomial-like case), and it
  never exceeds $\frac{\pi k}2$ (Part D2).

### 2.18 Remark L0 — VALID
- Layer cake: $|F_s|\le\min\{1,Ae^{-s/(n-1)}\}$, so $\int_Iu\le(n-1)(1+\log A)$, with $1+\log316=6.7557<6.76$. The second inequality is correct.
- The example $(1+e^{i\omega t})^{n-1}$, $\omega\in2\pi\mathbb Z$, is correct (Q6 loss $\approx(n-1)\pi^2x^2/8$ for $\omega=2\pi$).

### 2.19 Consistency of `NOTE.md` §7 with `constructor_A.md`
- Lines 100–101: F1.
- Lines 112–115: P8 omits $\sigma\le16\pi L_0$ (F7), and "$L_0=2$" (line 114) is exact only for the limit object (approximants: $\le2.09$).
  Line 115 still says "modulo a standard multiplier bound" (F9).
- Lines 116–119: F5.
- Lines 62, 72 and 123 name the author of the unrefereed 2026 preprint (F9).
- The rest matches.

### 2.20 Audit numerics (`code_audit/`, evidence only)
- `constants.py`: all 32 constant checks pass (table in `constants_out.txt`). The P9 $c_4$ threshold is $M_0\ge0.92390$.
- `extremal.py`:
  - Part A: Chebyshev approximants. The T2 and C1 upper bounds hold with large margin, e.g. at $n=32$, $x=0.04$:
    $\frac1{n-1}\log R=0.31$ versus $1.06$ (T2) and $1.44$ (C1).
  - Part B: alternating SOCP worst-case search (superlevel-set $E$, then max of $\mathrm{Re}P(t_*)$ subject to $|P|\le1$ off $E$), for $n\in\{6,10\}$,
    spread $K(n-1)$ with $K\in\{1,4,16\}$, $x\in\{0.005,0.02\}$, equispaced and random frequencies.
    - Over the cases where C1 applies ($u\le\frac12$; the four cases with $7.2u=4.92$ are excluded), the largest value of
      $\log R/(7.2u(n-1))$ is $0.105$.
    - The largest $R/T_{n-1}(\frac{1+x}{1-x})$ is $1.0022$ ($n=6$, $K=16$, $x=0.005$). This agrees with the constructor's observation that
      ratios exceed $T$ only slightly, through outliers.
  - Part C: P9-type lattice clusters ($s_0=2$, $m\in\{3,5\}$, $D\in\{40,200\}$, $x\in\{0.005,0.02\}$). $\frac1{n-1}\log R\le0.069$ and is
    always $<L(x)$. These values of $x$ are outside P9's range ($u\le\frac12$ needs $x\lesssim2\cdot10^{-4}$ here), so this is only a sanity
    check of the conclusion.
  - Parts D1, D2, E: see §§2.15–2.17.
- `t2_lower.py`: the T2 lower bound is attained (ratio/$T=1.00000$ for $n\le64$).

## 3. Literature

### 3.1 Searches (all run 2026-12-07; for OpenAlex and arXiv the counts are total hits, and the titles of the top hits were read)
OpenAlex (counts, identifiers and the two reference lists in item 2 were re-queried at the end of the audit, with identical results):
1. `works/W2115704532` (Nazarov, *Complete version of Turán's lemma …*, OTAA 113 (2000) 239–246): `cited_by_count` 21.
   `filter=cites:W2115704532` returns 20 works, all read by title. None treats the interval case with small exceptional sets. The
   2026 ones are arXiv:2608.22037 (eigenfunction non-localization on polygons), arXiv:2606.24823 (a modular proof of the measurable
   Turán–Nazarov inequality) and arXiv:2608.17197 (natural boundaries).
2. Nazarov's 1993 paper (Algebra i Analiz 5:4 (1993) 3–66; St. Petersburg Math. J. 5 (1994) 663–717) is **not indexed** as a work, so
   no `cites:` query is possible.
   - `title.search`: "exponential polynomials uncertainty" → 1 (unrelated); "Local estimates of exponential polynomials" → 0;
     "Local estimates for exponential polynomials" → 0; "estimates exponential polynomials applications inequalities uncertainty" → 0.
   - The reference lists of W2021639831 (Jaming, J. Approx. Theory 149 (2007), 13 indexed references) and W7165789510 (the 2026
     preprint arXiv:2606.24823, 11 indexed references) do not contain it.
   - Proxy for citing works: `fulltext.search:"Local estimates for exponential polynomials"` → 196 (newest 60 read). Intersected with
     title/abstract "Remez" → 16 and with "Turan" → 14 (all read).
3. `filter=cites:W2091906515` (Borwein–Erdélyi, *Pointwise Remez- and Nikolskii-type inequalities for exponential sums*, Math. Ann. 316
   (2000)) → 14, all read. They include Erdélyi Sb. Math. 2017, arXiv:2607.10501 and arXiv:2608.06385 (sparse Fourier learning).
4. `title_and_abstract.search`: "Remez inequality exponential sums" → 3; "Turán lemma exponential sums" → 4; "Nikolskii inequality
   exponential sums" → 7. The last includes Erdélyi's *Markov–Nikolskii type inequalities for exponential sums on finite intervals*
   (2006), which is for real exponents. `title.search` "Turán lemma" → 11. Author "Kós" with title "Turán" → 1 (G. Kós, *Two Turán
   type inequalities*, Acta Math. Hungar. 119 (2008) 219–226).

arXiv API (abstract field, newest first):
`abs:Turan AND abs:lemma AND abs:exponential` → 1 (1910.13715); `abs:Remez AND abs:"exponential sums"` → 0;
`abs:Remez AND abs:"exponential polynomials"` → 3 (2610.31876, 2606.24823, 1312.6050); `all:Nazarov AND abs:Turan` → 1 (1312.6050);
`abs:"Turan-Nazarov"` → 1; `abs:Nikolskii AND abs:"exponential sums"` → 0; `abs:Turan AND abs:"exponential sums"` → 2 (1910.13715, 1008.4535);
`abs:Muntz AND abs:Remez` → 0; `abs:Müntz AND abs:Remez` → 1 (math/9501225); `abs:"Fourier-sparse" AND abs:extrapolation` → 1 (2607.10501);
`abs:Turan AND abs:"small measure"` → 0; `abs:Turán AND abs:exponential` → 30 (25 read; relevant: 2606.24823, 2406.19925);
`abs:"Remez-type" AND abs:exponential` → 3; `abs:Nikolskii AND abs:exponential` → 14 (none on exponential sums with real frequencies);
`au:Erdelyi_T AND abs:exponential` → 0; `abs:Remez AND abs:"measurable sets" AND abs:exponential` → 2.
Abstracts read in full: 2606.24823, 2607.17505, 2610.31876, 2603.21453, 2608.22037, 2607.26904.

General web search, 4 queries (the relevant hits are listed):
- "Turán lemma exponential polynomial small exceptional set measure close to whole interval B(|E|)n Nazarov question": lecture notes
  and slides on Nazarov's lemma, restatements only;
- "Remez inequality for exponential sums with arbitrary real frequencies sets of small measure …": Borwein–Erdélyi 2000; Erdélyi
  1602.02315; an encyclopedia entry; Friedland–Yomdin, Studia Math. 218 (2013);
- "complete version of Turán's lemma interval exponential sums real frequencies L2 small set": only restatements of the circle theorem;
- "Nazarov 'Variant of Turan's lemma' unsolved problems …": Friedland–Yomdin; Erdélyi's survey; Erdélyi's Sbornik preprint.

A second citation index was rate-limited and returned no data. The catalog searches of 2026-12-06
(`catalog/openness/W001_unsolved_page.md`, Q6 block) were not repeated.

Sources read in full or in the relevant part:
- Erdélyi arXiv:1602.02315v1: §1, Theorems 2.1–2.4 with proofs, Theorems 14.4–14.7.
- Erdélyi, Sbornik author version (Nov. 2016): Theorem 2.1.3.
- arXiv:2607.10501v2: Theorem 1.1 and §1.2.2.
- Borwein–Erdélyi, Math. Ann. 316 (2000): §1–2.

### 3.2 What is known (closest results)
- **Nazarov 1993**: $\sup_I|P|\le(A|I|/|E|)^{n-1}\sup_E|P|$ with $A$ absolute, i.e. $B(x)=\log A+O(x)$.
  - Its Case 1 ($\Lambda\lesssim n$) uses the same Langer/Hadamard/Remez machinery as T1 on the whole interval. T1 adds the local window
    and keeps the Remez rate $L(x/h)$.
  - No statement with $B(0+)=0$ was found in the paper's restatements or in works citing it.
- **Nazarov, OTAA 113 (2000)**: the complete Turán lemma on $\mathbb T$ (integer frequencies), $e^{A(n-1)\mu(\mathbb T\setminus E)}$. This is the
  input of P3.
- **Borwein–Erdélyi, Math. Ann. 316 (2000), Thm 2.1**: $\sup|f(0)|=e^{\Theta(ns)}$ for $s\in(0,\frac12]$, over $f=a_0+\sum a_je^{\lambda_jt}$ with
  $|\{|f|\le1\}\cap[-1,1]|\ge2-s$. Erdélyi's survey (arXiv:1602.02315, Thm 14.5) states it as $e^{\Theta(\min\{ns,(ns)^2\})}$.
  - This is for **real** exponents and coefficients, pointwise at an interior point.
  - It does not cover purely imaginary exponents with complex coefficients, nor the sup over the closed interval, so it overlaps none
    of T1/C1/T2.
- **Erdélyi, Sb. Math. 2017, Thm 2.1.3** with Denisov's constant: the Nikolskii inequality (N). E is an elementary consequence.
- **The unrefereed 2026 preprint arXiv:2607.10501v2, Thm 1.1**: near-endpoint extrapolation with exponent $O(k\sqrt\delta)$. P4(i) is
  its rephrasing. The preprint notes (its §1.2.2) that Nazarov's lemma loses $e^{O(k)}$ near the endpoint; it does not treat
  measurable exceptional sets.
- **An unrefereed 2026 preprint, arXiv:2606.24823**: a modular proof of the measurable Turán–Nazarov inequality with the sharp
  exponent $m-1$. It states that "No sharpness is claimed for the absolute constant in the algebraic base", so there is no $B(0+)=0$.
- **Other recent work**: fractal Turán–Nazarov (arXiv:2607.17505, integer frequencies, Hausdorff content), observability papers
  (2610.31876, 2607.26904) and Friedland–Yomdin (metric span). None concerns sets of small measure with $B(0+)=0$.

### 3.3 Verdict on novelty, and openness of Q6
- T1/C1: NEW AS FAR AS WE CAN TELL (method: Nazarov's Case 1 plus a local window).
- T2: NEW AS FAR AS WE CAN TELL. The lower bound (Chebyshev limits) is classical, the upper bound new; its interval-$E$ analogue is the
  project's own Theorem A′ (turan-constant paper).
- Theorem M, P8, P9, P10 and the tools PV, CC, RF: NEW AS FAR AS WE CAN TELL. No Turán/Remez-type result for clustered spectra with
  small exceptional sets was found.
- E: KNOWN INGREDIENTS (Erdélyi Sb. Math. 2017, Thm 2.1.3 plus Chebyshev). The equivalence itself was not found stated; its $L^2$ form
  on an interval is exactly remark (i) of Nazarov's 1995 preprint of the OTAA paper, which is still unproved.
- P3: a routine corollary of Nazarov OTAA 2000, not found stated. P4: a rephrasing of the preprint's Thm 1.1. P5: new as far as we can
  tell. L0: folklore-level.
- **Q6 is still open as far as we can tell.** No work found proves or disproves the existence of $B(0+)=0$ for arbitrary real
  frequencies. Nazarov's 1995 remark (i) ("I have no idea how to get the good estimate for arbitrary exponential polynomials and sets
  E close to the whole interval I") remains the latest explicit statement.

## 4. Required fixes (fully specified)
- **F1 (C1; `NOTE.md` §7 lines 100–101).**
  - In `constructor_A.md` §2 (consequences of C1), item (ii), replace "which is $o(n)$ uniformly over all $P$ with
    $\Lambda(P)|E|=o(n)$" by "which is $\le7.2\sqrt x\,(n-1)+o(n)$ uniformly over families with $\Lambda(P)|E|=o(n)$".
  - In consequence (iii), and in the first half of `NOTE.md` lines 100–101, replace "$\Lambda(P)|E|\ge(c/7.2)^3(n-1)$" by
    "$\Lambda(P)|E|\ge\min\{\frac18,(c/7.2)^3\}(n-1)$ (for $|E|<\min\{\frac14,(c/7.2)^2\}$)". The reason is that C1 says nothing when
    $\Lambda x/(n-1)>\frac18$, and $(c/7.2)^3>\frac18$ once $c>3.6$.
- **F2 (Lemma CC).** After "On $Y$, $B\ne0$", insert: "except on the finite set $\{A=B=0\}\cap I$, which we discard. If $B\ne0$ then
  $|A+B|\le\eta|B|<|B|$ forces $A\ne0$. Hence $|Y|\le|\Sigma|$."
- **F3 (Theorem M, Case 2).** Replace "with $\omega_g$ its lowest frequency" by: "discard groups with $q_g\equiv0$, and let $\omega_g$ be the
  lowest *active* frequency of $q_g$, so that $h_g=e^{-i\omega_gt}q_g$ has lowest active frequency $0$ as Lemma RF requires." The
  inequalities $\omega_{g+1}-\omega_g\ge\gamma$ and the bound on $\sigma_g$ hold unchanged.
- **F4 (P9; also P10).**
  - (a) Replace $c_4:=5C_2M_0^2$ by $c_4:=5C_2\max\{M_0,M_0^2\}$. The proof yields $T^2C_2H(4.31M_0+0.335M_0^2)$, and $5M_0^2$ dominates this
    only for $M_0\ge0.924$. $D_0$ changes accordingly.
  - (b) In (Mar), set $M_0:=K_0+\Lambda_0+2N_0^2e^{K_0}$ and add: "if the lowest active frequency $\lambda_1$ of $f$ is positive, apply the
    factorization to $e^{-i\lambda_1t}f$ and put $e^{i\lambda_1t}$ into $g$, so $|g'/g|\le K_0+\Lambda_0$ while $|g(t)/g(t_1)|\le e^{K_0}$."
  - (c) Optional: delete "which takes equal values at $a$ and $a+T$". The boundary term at $a$ vanishes because $\delta(a)=0$, and the
    one at $a+T$ is bounded by Hilbert's inequality directly.
- **F5 (P9 range; summary table row P9; `NOTE.md` §7 lines 116–119; P9 Remark (a)).**
  - Replace "valid for $s_0\lesssim\log(1/x)$" by: "for fixed $s_0,\Lambda_0,\kappa$. Here $C_2,M_0,D_0=e^{O(s_0+\Lambda_0)}$ and
    $x_9=e^{-O(s_0+\Lambda_0)}$, and $\epsilon_n=\frac12\log n+(s_0-1)\log(2A_N)+O(1)$ depends on the class. So this is not Q6 for classes
    whose cluster size grows as $|E|\to0$."
  - In Remark (a), delete "and sizes up to $\approx x^{-1/4}$ are allowed", and add: "the small-$D$ branch needs $(\kappa D_0+\Lambda_0)x$
    small with $D_0=e^{O(s_0+\Lambda_0)}$ (through (Mar)), so the admissible range remains $s_0+\Lambda_0\lesssim\log(1/x)$. (N) only
    improves $C_2$ to $(\pi s_0/2)^2$ and the prefactor."
- **F6 (P10).** Add the definitions $T=15\pi/\gamma$ and $\gamma_0:=\max\{2\Lambda_0,60\pi,120\pi C_2,271\pi M_0C_2\}$. Add the hypotheses $\sqrt x\le1/(8C_2)$
  and $B_{10}(x):=7.2\max\{(15\pi(\kappa'+1)\sqrt x)^{1/3},((\kappa'\gamma_0+\Lambda_0)x)^{1/3}\}\le3.6$. Also state:
  - "drop $h_g\equiv0$; since $\gamma\ge\gamma_0>\Lambda_0$ the bands are disjoint, so $k\le n$";
  - "MV mean value in the form $|\int_0^T|\sum a_ge^{i\omega_gt}|^2-T\|a\|^2|\le\frac{3\pi}\gamma\|a\|^2$, from MV Thm 1";
  - "the bilinear Hilbert bound $\frac{3\pi}{2\gamma}\|u\|\|v\|$ ($iK$ Hermitian) may replace $\frac{6\pi}\gamma$".
  Apply F4(b).
- **F7 (P8′; `NOTE.md` lines 112–115).** Add the hypothesis $\sigma\le16\pi L_0$, which holds in instances (a)–(c) since $\sigma\le1$. It is
  needed for $\sigma\le D$ in the branch $D\ge16\pi L_0$ (P8 step (3)) and for the spread bound in the branch $D<16\pi L_0$. In `NOTE.md`
  line 114 write "$L_0=2.1$": the approximants used in the proof have $L\le2.086$, and $L=2$ holds only for the limit object.
- **F8 (optional, E(b)).** The factor $x$ can be removed. For $n$ so large that $2e^{-\sqrt n}<x_0$, apply (b) to $F'\supset F$ with
  $|F'|=x':=\max\{x,e^{-\sqrt n}\}$. Since $x'\ge e^{-\sqrt n}$ and $B^*$ is nondecreasing, this gives
  $\int_{I\setminus F}|P|^2\ge e^{-2B^*(2x)n-\eta_n'}\int_I|P|^2$ with $\eta_n'=2\epsilon_n+\sqrt n+2nB^*(2e^{-\sqrt n})=o(n)$.
- **F9 (citations, tags, writing rule).**
  - In `constructor_A.md` lines 415–416, cite (N) as "T. Erdélyi, Sb. Math. 208 (2017) 433–464, Thm 2.1.3 (= arXiv:1602.02315v1,
    Thm 2.3); constant $\frac\pi2$ from S. Denisov, Proc. AMS 144 (2016) 1029–1039". Delete "as quoted in … Lemma 2.2; to be checked
    against the source by the auditor".
  - Delete "modulo a standard multiplier bound" in `constructor_A.md` line 25 (P8 row) and in `NOTE.md` line 115. In
    `constructor_A.md` line 354, replace "[proved, modulo this standard multiplier bound]" by "[proved]" and add the two-line
    Poisson-summation proof of §2.14 above.
  - Writing rule (the audit brief: refer to unrefereed preprints neutrally). Refer to arXiv:2607.10501v2 as "an unrefereed 2026 preprint
    (arXiv:2607.10501v2, Thm 1.1)" and drop the author's name. This affects `constructor_A.md` lines 18–19 (§0 rows P4/P5), 128–129
    (§5 heading and cited result), 415 (§6.1) and 449 (§6.3, failed route F4), and `NOTE.md` lines 62, 72 and 123.
  - (R): keep "numbering to be checked", or cite the form quoted in Borwein–Erdélyi, Math. Ann. 316 (2000), §1.
- **F11 (notation).** `constructor_A.md` uses $C_Z$ for two different constants: the preprint's constant in (Z) (§5, $C_Z=2\sqrt2$) and
  $2\pi(1+C_H)$ in Lemma W and Lemma RF(b) (§5ter). Rename the latter $C_W$.
