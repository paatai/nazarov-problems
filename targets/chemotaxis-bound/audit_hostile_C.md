# Hostile audit C — chemotaxis-bound, third pass (constructor_C.md v1)

Audited file: `constructor_C.md` (463 lines, md5 d5397bae4bb213d687cf858089aa6801), code `code_C/`.
Reference: `paper/chemotaxis-bound/main.tex` (version 2), `AUDIT.md`. Auditor code and outputs: `code_hostile_C/`.
Not read: `blind_reconstruction_C.md`, `code_blind_C/` (`blind_statements_C.md` appeared once in a grep hit, statement R5; not
otherwise read). Intended for appending to `AUDIT.md` by the coordinator.

**Overall verdict: VALID WITH FIXES.** No fatal, serious or moderate error. Thirteen minor fixes, all fully specified below
(rounding slips, citation numbers, wording, an incomplete dependency list, one label that can be upgraded). Every constant of
Sections 1–6 was recomputed in ball arithmetic. The headline result, Theorem 5.1
($\gamma\ge100\Rightarrow\sup_{t\ge1}\|P_t\|^{\rm rad}_{1\to\infty}\le\max\{320,10.7+9.7\gamma^{1/4}\}$, exact order $\gamma^{1/4}$
with Cor. cor:B), survives line-by-line checking. Its dependencies are either proved in `constructor_C.md` (and checked here) or
were checked by at least two earlier passes. The failure of conj:L(ii) as stated (Section 6.4) is confirmed by an independent
solver, and it can be **proved** by exact scaling (finding m12). The constructor labelled it [numerical + heuristic].

## 1. Method

1. Read `constructor_C.md` line by line against `main.tex` (lem:radial, eq:inward, eq:firstpassage, lem:resistance, lem:oneball,
   rem:kernel, thm:F, thm:G proof incl. Prop C, lem:H, lem:W, prop:Freduction, lem:transit, conj:L, rem:conditional).
2. Ball arithmetic (python-flint `arb`, 200 bits) for every numerical constant: `hc_constants.py` → `hc_constants_out.txt`.
   This includes a direct check $c_j<c_0$ for $1\le j\le20000$, and a rigorous upper bound for $\varepsilon(\gamma)$ on
   $[100,10^4]$ (subdivision plus monotone pieces).
3. Reran all constructor scripts (`rerun_*.txt`): `iii_constants.py`, `check_F2.py`, `check_F2b.py`, `check_ii.py`,
   `check_Fprime.py` (1 thread each, `nice -n 10`, at most 2 jobs).
4. Independent solver for the return part (Section 6.4): `hc_return_part.py`, `hc_return_large_a.py`, `hc_return_larger_a.py`
   (outputs `*_out.txt`). This is a different method from `code_B/code_C`, described in §4.
5. Literature: OpenAlex `filter=cites:W4302571180` (KNRY, JEMS 2023; 17 citing works), web searches on Bessel hitting-time
   density estimates and on squared Bessel density bounds.

## 2. Per-claim verdicts

| id | claim (constructor_C.md) | verdict |
|---|---|---|
| C-mix | Lemma 1.1, Poisson–Gamma mixture for $p_1$ | VALID WITH FIXES (m1, m3: citation nits; classical, see novelty) |
| C-F2a | Prop 1.2, $p_1\le(2\sqrt{2\pi\mu})^{-1}$ for all $x,y,\mu>0$, sharp | VALID |
| C-F2b | Lemma 1.3, Prop 1.4, $p_1\le(2\sqrt e)^{-1}y^{-1/2}$ | VALID |
| C-num-F2 | numerics; correction of paper line 1001 ("$\le0.1962$") | VALID WITH FIXES (m9, m10) |
| C-flux | Lemma 2.1 (Laplace-transform flux bound) | VALID WITH FIXES (m2, m3: citation and justification nits) |
| C-F | Theorem 2.2 = conj:F, $C_F\le0.655$ | VALID WITH FIXES (m4: 1.527 → 1.5271) |
| C-G | Lemma 3.2 (Girsanov at any level $a\ge r_1$) | VALID |
| C-Mbar | Lemma 3.3, lag $16\gamma^{-2}$, $\bar M\le0.0915\gamma^2$ | VALID |
| C-tail | Lemma 3.4 (pathwise comparison tail) | VALID |
| C-iii | Prop 3.1 = conj:L(iii) strong form, $\varepsilon\le51.4$ | VALID WITH FIXES (m5: wording "superexponentially") |
| C-F′ | Theorem 4.1, $D_u(x,x)\le8/x^2+4/(x\sqrt u)$ for every $x,u,\gamma>0$ | VALID |
| C-off | Cor 4.2 | VALID |
| C-B | Lemma 4.3 | VALID |
| C-bath | Lemma 4.4 (bathtub) | VALID |
| C-A | Lemma 4.5, $A\le7.76\gamma^{1/2}$ | VALID |
| C-main | Theorem 5.1 | VALID WITH FIXES (m6 wording of (β); m7 dependency list of Remark 5.2(a)) |
| C-ii′ | 6.1 | VALID |
| C-ret | 6.2 | VALID |
| C-ii | Theorem 6.3 (conj:L(ii) on $[a_2,1]$) | VALID WITH FIXES (m8: rounding slips, the stated constant 98 stands; m13) |
| C-ii-false | 6.4, conj:L(ii) fails as stated | VALID; label can be upgraded to [proved] (m12); wording fix m11 |
| C-ii*-far | Prop 6.5 | VALID |
| C-ii*-gap | (M) open | correctly labelled [open] |

## 3. Detailed checks

### 3.1 Section 1 (Bessel bounds)
- DLMF citations and hypotheses. 10.25.2 ($I_\mu$ series, all $\mu$) is correct. 5.6.1 holds for real $x>0$, which is used
  correctly: $\Gamma(\beta+1)>\sqrt{2\pi\beta}\,\beta^\beta e^{-\beta}$ and
  $\log\Gamma(m)\ge(m-\frac12)\log m-m+\frac12\log2\pi$. 8.7.1 is the $\gamma^*$ series, but $P(a,z)=z^a\gamma^*(a,z)$ is
  DLMF **8.2.7**, not 8.7.1 (m1).
- Lemma 1.1 is the noncentral chi-square mixture of the BESQ$^{2+2\mu}$ density, combined with the $h$-transform identity
  $p_t(x,y)=(x/y)^\mu q^{(2+2\mu)}_t(x,y)=q^{(2+2\mu)}_t(y,x)$. Checked symbolically term by term.
- Prop 1.2. $c_j<c_0=(2e)^{-1/2}=0.42888194$ for all $j$: the analytic bound for $m\ge3$ gives $e^{-0.870327}=0.418814<c_0$,
  $c_1=0.40991628$, and a direct ball-arithmetic check covers $j\le20000$ (max $=c_1$). Sharpness: the constructor's numerics
  give $\sqrt\mu\sup p_1\to(2\sqrt{2\pi})^{-1}=0.19947114$, reproduced in `rerun_check_F2b.txt`.
- Prop 1.4. $C_2'=c_0/\sqrt2=(2\sqrt e)^{-1}=0.30326533$ (exact identity, difference 0 in arb).
- Remark on negative dimension (l.79–84). The martingale property needs domination of $\sup_{s\le t}Y^\mu_{s\wedge T_0}$, not only
  of $Y_t^\mu$. This follows from Doob's $L^\mu$ inequality for the nonnegative martingale $Y^{(0)}$ (m3).
- Correction of the paper's line 1001. Confirmed: the true value is $\sup\sqrt y\,p_1=(8\pi)^{-1/2}=0.199471$, approached as
  $x\to\infty$ (mpmath: 0.198255 at $x=10^3$, $\mu=12.5$). The paper's "0.1962" is wrong and harmless.

### 3.2 Section 2 (conj:F)
- Lemma 2.1(a). $w=z^\mu K_\mu$ solves $z^2w''+(1-2\mu)zw'-z^2w=0$ (DLMF 10.13 with $\lambda=i$, $K_\mu$ a combination of
  $H^{(1)}_\mu(iz)$), and $(z^\mu K_\mu)'=-z^\mu K_{\mu-1}$ (DLMF 10.29.4 with $\mathscr Z_\nu=e^{\nu\pi i}K_\nu$, $k=1$). Both
  verified. The local martingale is bounded by $\phi(\frac12)$, so optional stopping is legitimate; $T<\infty$ a.s.
- (b) Integration of $(2y\psi')'-2\mu\psi'=\lambda\psi$ over $(\frac12,\infty)$ is correct, with boundary terms
  $y\psi'\to0$, $\psi(\infty)=0$.
- (c) Comparison [RY IX.3.7] applies: the diffusion coefficient $2\sqrt{|u|}$ satisfies the Yamada–Watanabe condition and the
  drifts are constants $2-2\mu<0$. On $\{T^{(0)}>h\}$, $A_h\ge2h$ and $W>\frac12$ on $[0,2h]$; the reflection principle gives
  $\le(y-\frac12)/\sqrt{\pi h}$. Correct.
- (d) Domination by $(\pi h)^{-1/2}e^{-\lambda h}\in L^1$ gives convergence of the Laplace transforms along the vague limit.
  Uniqueness of the Laplace transform applies (no atom at 0). Correct.
- Theorem 2.2. Steps 1–3 re-derived. Step 2 factor $2(2^{-1/2}+\pi^{-1/2}\gamma^{-1/2})=1.5270515$ at $\gamma=100$. The text's
  "1.527" is a slight under-round (m4); the product $1.5270515\,C_2=0.304603\le0.305$ is still fine.
  $C_F(100)=0.6549248\le0.655$ is confirmed, with limit $e^{-1/2}=0.606531$. The paper's prop:Freduction formula with its rounded
  2.16 would give 0.65505; the constructor's exact formula avoids this.

### 3.3 Section 3 (conj:L(iii))
- Lemma 3.2. Girsanov / ground-state transform with $V=b^2/4+b'/2\ge-(\gamma/2+1)$; holds at every level $a\ge r_1$.
  **Uniformity in the start**: the bound uses $-b\le\gamma/4$ on $[r_1,\infty)$ and $|H'(w)|\le\gamma(w-r_1)$ on $[r_1,1]$, so
  $\sup_{x>a}$ is legitimate. Checked.
- Lemma 3.3 (lag $\ell=16\gamma^{-2}$): $\max_ww e^{w/2-w^2/8}=4.4078013$ at $w=1+\sqrt5$, $e^{(\gamma+2)\ell}=e^{0.1632}$,
  $\bar M(100)=0.0914901\gamma^2\le0.0915\gamma^2$.
- Lemma 3.4 (tail by pathwise comparison with drifted Brownian motion, using $b\le-v_*$ on $[a,R_*]$). Checked:
  $v_*(100)=7.12132$, $R_*=3.37$, $\gamma/4-1-v_*=16.879$.
- Prop 3.1. $\varepsilon(100)=51.310046$, $\varepsilon(200)=6.439991$, $\varepsilon(400)=0.0147461$,
  $\varepsilon(1000)=3.7175\cdot10^{-12}$. Rigorous bound $\sup_{[100,10^4]}\varepsilon\le51.36137\le51.4$; the monotonicity
  claims used beyond $10^4$ were checked (derivatives $-0.22872<0$, $0.20732$, $0.025993$). $\varepsilon$ decays like
  $\gamma^2e^{-c\gamma}$, i.e. exponentially in $\gamma$; "superexponentially" (l.20) is wrong (m5).

### 3.4 Section 4 (on-diagonal bound, bathtub)
- Theorem 4.1 for every $x>0$. lem:oneball needs only (D1)–(D2) and a ball $B$ with compact closure in $(0,\infty)$. On
  $B\subset(0,x]$, monotonicity of $H$ gives $m\ge(\cdot)e^{H(x)}$ and $1/m\le(\cdot)e^{-H(x)}$, so the factors $e^{\pm H(x)}$
  cancel exactly as $e^{\pm H(0)}$ do in thm:F. $H$ is nonincreasing on all of $(0,\infty)$ (flat, then
  $H'=\frac\gamma4(1/r-2r)\le0$ on $[r_1,1]$, then $-\gamma/(4r)$). **All hypotheses of lem:oneball / thm:F hold for every $x>0$,
  with $H(0)$ replaced by $H(x)$.** Constants $8$ and $4$ re-derived.
- Cor 4.2 is Cauchy–Schwarz plus the semigroup property (rem:kernel(c)). Lemma 4.3 uses the a.e. form of eq:firstpassage plus
  continuity; checked (strong Markov at $\tau_a$, Tonelli, then (D1)).
- Lemma 4.4 (bathtub): $\sup\{\int_0^{1/2}s^{-1/2}f:\ \int f\le1,\ 0\le f\le A\}$ equals $2\sqrt A$ if $A\ge2$ and
  $\sqrt2A\le2\sqrt A$ if $A<2$, so $2\sqrt A$ is an upper bound for every $A>0$; plus $\sqrt2$ from $\{\tau<t-\frac12\}$.
  Correct.
- Lemma 4.5. The three cases, $\tau_a=\tau_1+\sigma$ by strong Markov at $\tau_1$ (independence correct), and scaling
  $c^{-1}Y_{ct}$ for BESQ$^{2-2\mu}$ (RY XI.1.6 is stated for $\delta\ge0$; for $\delta<0$ the same scaling follows from the SDE
  and pathwise uniqueness — nit, m3). $A(100)/\gamma^{1/2}=7.7507\le7.76$; $A(200)=3.018\gamma^{1/2}$,
  $A(400)=2.524\gamma^{1/2}$, $A(1000)=2.487\gamma^{1/2}$ (all $\le7.76\gamma^{1/2}$). $4C_F(100)=2.6197$.

### 3.5 Section 5 (Theorem 5.1)
Case analysis (α)–(ζ) re-derived. Constants (ball arithmetic):

| item | value | text |
|---|---|---|
| $2\sqrt{7.76}$ | 5.571355 | 5.572 |
| (γ) $64+8\sqrt2$ | 75.31371 | 75.4 |
| (δ) $16+4\sqrt2\cdot\sqrt2$, $4\sqrt2\cdot5.572$ | 24, 31.51999 | 24, 31.6 |
| (ε) $e^{1/4}(64+8\sqrt2)$ | 96.70472 | 96.8 |
| (ζ) cross term $384\sqrt2$ vs $2\cdot40\cdot8.5$ | 543.0580 ≤ 680 | 543.1 ≤ 680 |
| (ζ) $e^{1/4}(40+8.5\sqrt2)$, $e^{1/4}\,8.5\cdot5.572$ | 66.79605, 60.81401 | 66.9, 60.9 |
| $640\pi/2\pi$, $66.9/2\pi$, $60.9/2\pi$ | 320, 10.64747, 9.69254 | 320, 10.7, 9.7 |
| $H(0)-H(a_1)\le\gamma(\gamma^{-1/2})^2/2$ | 0.5 | ½ |
| asymptotic constant $e^{1/4}\,8.5\cdot2\sqrt{4e^{-1/2}}/2\pi$ | 5.41127 | 5.5 |

- (α) Prop C ($\delta=r_1/2$, giving $640\pi$) was checked by the first-pass hostile audit, the first-pass blind reconstruction and
  blind reconstruction B, so it is not a single-pass item.
- (β) After the swap the new target is $r_0$, which may be $<r_1/2$. Then (α) applies. The text "So let $r_0\ge r\ge r_1/2$"
  skips this (m6).
- (ζ) The coefficient comparison after squaring ($1024\le1600$, $543.06\le680$, $64\le72.25$) is correct.
- **Dependency claim (Remark 5.2(a)).** Verified that the proof uses none of lem:H(b),(c), lem:E, the bound of lem:W, prop:A,
  prop:Aa, thm:Kprime, thm:layer, lem:transit, conj:L(ii). The two hostile-only sources it draws on are re-derived:
  - Step 2 of lem:H is re-derived as Lemma 3.2.
  - The identification $\tau_1=T_{1/2}$ is a one-line Itô computation: $Y=R^2/2$ gives $dY=2\sqrt Y\,d\beta+(2-\gamma/4)\,dt$,
    re-checked here.

  The list of used items is incomplete (m7). It omits rem:kernel(c) (used in Cor 4.2), and Cor cor:B(a), which is used for the
  "exact order" sentence (and is double-checked). The paper's credits say the **a.e. form of eq:firstpassage** was not seen in
  that form by either earlier check. It is elementary and was checked in this audit (strong Markov at $\tau_a$ for Borel sets
  $A\subset(0,a)$, then Tonelli). So the claim "rests on no hostile-only item" holds in substance.
- Crossover: $10.7+9.7\gamma^{1/4}=320$ at $\gamma\approx1.03\cdot10^6$, so for $\gamma\ge10^8$ the second term is the maximum,
  as the exact-order sentence needs.

### 3.6 Section 6
- 6.1, 6.2 checked. Continuity on $(a',\infty)$ of $q_u(a,\cdot)$ and of $q^{(a')}_u(a,\cdot)$ is standard for 1-d diffusions.
- Theorem 6.3: steps (0)–(5) re-derived (Lemma 3.4 at level $a'$ with $v'=\kappa e'-\sqrt2$; $X\ge1$; the case split
  $x\le1$ / $x>1$ in the lag bound). Several intermediate constants are under-rounded (m8):

  | quantity | true value | text |
  |---|---|---|
  | $e^{0.255}\cdot8/(2\sqrt\pi)$ | 2.912260 | 2.912 |
  | first-term coefficient | 0.018306 | 0.0183 |
  | exponent coefficient (a lower bound) | 0.148424 | 0.1485 |
  | $8\sqrt2\sqrt{23.3}$ | 54.61135 | 54.6 |
  | $\sqrt{2.47}\,e^{-0.19508}$ | 1.293079 | 1.293 |
  | $8+54.611\cdot1.29308$ | 78.61682 | 78.6 |

  Downstream checks still pass: $0.714\sup_xxe^{-0.148424\cdot0.37343x}=4.7374\le4.75$, $8\cdot2.91226=23.298\le23.3$, and
  $97.1123\le97.2$. The final constant 98 stands, since $97.2+78.62\,u^{-1/2}\le98(1+u^{-1/2})$.
- Prop 6.5: $16\sqrt{0.655}=12.9491$, $\frac14\log(2-r_1)=0.064221$, $100^{1/4}e^{-1.6}=0.638453$, $8+12.95\cdot0.64=16.288$.
  Checked.
- 6.4: see §4 and m11, m12.

## 4. Independent numerical test of the failure of conj:L(ii) (Section 6.4)

**Method** (`hc_return_part.py`; independent of `code_B/rim_kernel.py`):
- A finite-volume birth–death chain on a piecewise-uniform grid with nodes forced at $r_1,1,a',a$. Cell masses
  $w_i=\int re^{H-H(0)}$ and conductances $c=1/\int dr/(re^{H-H(0)})$ use 12-point Gauss–Legendre.
- The chain is evolved by **uniformization** with a two-layer state space recording whether $a'$ has been visited. Then
  $D^{\rm tr}_u=e^{H(a)-H(0)}\,P(X_u=a,\text{not visited})/w_a$ and $D^{\rm ret}_u$ is the same with "visited".
- All arithmetic is convex combinations of nonnegative numbers. So $D^{\rm ret}$ is obtained with small *relative* error down to
  $10^{-25}$, with no subtraction $D-D^{\rm tr}$ (the constructor's method cannot resolve values below $10^{-14}$).
- $S(a)=\sup_uD^{\rm ret}_u/(1+u^{-1/2})$ over a log grid in $u$.
- Grid check: halving $h$ changes $S$ by 0.08% ($a=2$) and 0.04% ($a=4$).

**γ = 100, compared with the constructor's table.** Agreement to the two printed decimals for $a\in[1.25,4]$:

| $a$ | 1.0* | 1.25 | 1.5 | 2 | 3 | 4 | 6 | 8 |
|---|---|---|---|---|---|---|---|---|
| $S(a)$ | 5.02e-2 | 5.75e-4 | 7.73e-5 | 7.03e-6 | 4.25e-7 | 8.58e-8 | 1.33e-8 | 4.38e-9 |
| $-\log S/\Delta_a$ (C) | 0.780 (0.80) | 0.793 (0.79) | 0.678 (0.68) | 0.561 (0.56) | 0.469 (0.47) | 0.423 (0.42) | 0.373 | 0.345 |
| $-\log S/\delta_a$ (C) | 1.058 (1.09) | 1.224 (1.22) | 1.234 (1.23) | 1.216 (1.22) | 1.219 (1.22) | 1.227 (1.23) | 1.247 | 1.265 |
| $a^2S(a)$ | | | | 2.81e-5 | 3.82e-6 | 1.37e-6 | 4.78e-7 | 2.81e-7 |

\*At $a=1$ the supremum sits at the right end of the $u$-grid (the equilibrium value is approached slowly), so this column depends
on the $u$-range. The constructor's grid stops at $u\le10$ (giving 1.09); ours goes to $u\le20$ (giving 1.06). Minor (m11).

**Large $a$ (γ = 100)** (`hc_return_large_a_out.txt`, `hc_return_larger_a_out.txt`):

| $a$ | 8 | 12 | 16 | 24 | 32 | 48 | 64 | 96 | 128 |
|---|---|---|---|---|---|---|---|---|---|
| $a^2S(a)$ | 2.81e-7 | 1.63e-7 | 1.24e-7 | 9.51e-8 | 8.32e-8 | 7.29e-8 | 7.05e-8 | 6.61e-8 | 6.41e-8 |
| $-\log S/\Delta_a$ | 0.345 | 0.312 | 0.293 | 0.270 | 0.257 | 0.240 | 0.230 | 0.218 | 0.210 |
| $-\log S/\delta_a$ | 1.27 | 1.30 | 1.32 | 1.36 | 1.38 | 1.43 | 1.45 | 1.50 | 1.53 |

- The location of the maximum scales exactly: $u^*/a^2=0.0276$ for all $a\in[8,48]$.
- $a^2S(a)$ levels off: successive ratios 0.76, 0.87, 0.88, 0.94, 0.97. This is consistent with $S(a)\sim L_\gamma a^{-2}$,
  $L_\gamma\approx6\cdot10^{-8}$; the remaining drift comes from $a'/a=\frac12+r_1/(2a)$.
- conj:L(ii) would force $S(a)\le Ce^{-c\Delta_a}\asymp a^{-c\gamma/4}$, i.e. $a^2S(a)\to0$ like $a^{2-25c}$. With the constant
  0.16 proved on $[a_2,1]$ this would be $a^{-2}$; the data show no such decay.
- $-\log S/\delta_a$ is not constant beyond the constructor's range $a\le4$. It grows like $2\log a/\delta_a$, since
  $\delta_a<\frac\gamma4\log2=17.33$ (m11).

**γ = 200, 400** (resolved here for the first time; the constructor's γ = 400 entries $\sim10^{-15}$ were round-off, as the
constructor itself flagged):

| γ | $a$ | 1.0 | 1.5 | 2 | 3 | 4 |
|---|---|---|---|---|---|---|
| 200 | $S$ | 1.57e-3 | 3.81e-8 | 4.31e-10 | 2.88e-12 | 1.75e-13 |
| 200 | $-\log S/\delta_a$ | 1.142 | 1.113 | 1.105 | 1.104 | 1.108 |
| 400 | $S$ | 5.39e-6 | 8.83e-15 | 1.31e-18 | 1.09e-22 | 5.63e-25 |
| 400 | $-\log S/\delta_a$ | 1.073 | 1.054 | 1.055 | 1.050 | 1.053 |

So the "constant ≈ 1.22" depends on γ (≈1.22, 1.10, 1.05 for γ = 100, 200, 400). The data are consistent with the corrected
form (ii*) $D^{\rm ret}\le Ce^{-c\delta_a}(1+u^{-1/2})$. Sanity: all computed values satisfy the proved bounds. For example,
Theorem 6.3 at $a=1$, γ = 100 gives $S=0.050\le98e^{-\delta_1/4}=48.3$, and Prop 6.5 at $a=4$ gives
$8.6\cdot10^{-8}\le16.3e^{-\delta_4/4}=0.59$.

## 5. Findings (all minor; exact fixes)

- **m1** (l.44) Replace "The second identity is DLMF 8.7.1" by "DLMF 8.7.1 and 8.2.7 ($\gamma^*(a,z)=z^{-a}P(a,z)$)".
- **m2** (l.100, clarity) Write "DLMF 10.29.4 (with $\mathscr Z_\nu=e^{\nu\pi i}K_\nu$, $k=1$)". Quote the §10.13 equation used
  ($z^2w''+(1-2\nu)zw'+\lambda^2z^2w=0$, $w=z^\nu\mathscr C_\nu(\lambda z)$) and note that $K_\mu(z)$ is a constant multiple of
  $H^{(1)}_\mu(iz)$ (DLMF 10.27.8). Both citations as given are correct; this only makes the hypotheses visible.
- **m3** (l.81) Replace "dominated by $(Y^{(0)})^\mu$" by "dominated by $\sup_{s\le t}(Y^{(0)}_s)^\mu$, which is integrable by
  Doob's $L^\mu$ inequality ($\mu>1$)". At l.152 add "(RY XI.1.6 is stated for $\delta\ge0$; for $\delta<0$ the scaling follows
  from the SDE and pathwise uniqueness)". At l.114 add "(on an enlarged space if $A_\infty<\infty$)" after Dambis–Dubins–Schwarz.
- **m4** (l.140) $1.527\to1.5271$.
- **m5** (l.20) "decreases superexponentially" → "decreases exponentially in $\gamma$ (like $\gamma^2e^{-c\gamma}$)".
- **m6** (l.301) After "which is a case with start $\ge$ target" add "(if the new target $r_0<r_1/2$, use (α))".
- **m7** (l.322–326) Add to "From the paper": rem:kernel(c) (eq:offdiag) and Cor cor:B(a) (for the exact-order statement).
  Add: "the a.e. form of eq:firstpassage was not checked in this form by the earlier passes (paper credits); it was checked by
  hostile audit C".
- **m8** (l.369, 375, 382, 386–388, 393) $2.912\to2.913$, $0.0183\to0.0184$, $0.1485\to0.1484$, $54.6\to54.62$,
  $1.293\to1.2931$, $78.6\to78.62$ (three places). No conclusion changes: $4.7374\le4.75$, and 98 stands.
- **m9** (`code_C/check_F2.py` part (b) / `check_F2_out.txt`) The large-μ rows (μ = 1250: 0.1755; μ = 12500: 0.000000) are
  underflow artifacts, superseded by `check_F2b.py`, which the text cites. Delete part (b) or annotate it.
- **m10** (l.73–76, C-num-F2) Say "$\sup\sqrt y\,p_1=(8\pi)^{-1/2}=0.199471$, approached as $x\to\infty$" instead of
  "$\ge0.19947$" (both true; the former is the precise statement).
- **m11** (l.410–412, l.461) Replace "while with respect to $\delta_a$ it is constant ($\approx1.22$)" by "with respect to $\delta_a$
  it is ≈1.22 on $1.25\le a\le4$ at γ = 100 (≈1.10 at γ = 200, ≈1.05 at γ = 400). It increases slowly for larger $a$ (1.53 at
  $a=128$), since $\delta_a$ is bounded while $-\log S\sim2\log a$; the $a=1$ entry depends on the $u$-range". Replace "(For
  γ = 400 … not resolved)" by a pointer to the flag-chain values above, or keep it and add them.
- **m12** (l.395, l.461) Upgrade C-ii-false from [numerical + heuristic] to **[proved]** with the following argument (checked
  here).
  - For $r\ge1$ the SDE is $dR=\sqrt2\,d\beta+(1-\gamma/4)R^{-1}dt$, invariant under $\tilde R_v=R_{a^2v}/a$.
  - For $a\ge4$, paths from $a$ that reach $a/2$ visit $a'$, because $a'/a=\frac12+r_1/(2a)>\frac12$. Paths that stay above
    $a/4\ge1$ see only this SDE.
  - With $D_u(a,a)=p^{\rm Leb}_u(a,a)/a$ this gives
    $D^{\rm ret}_{a^2v}\ge a^{-2}\big[\hat p^{(1/4)}_v(1,1)-\hat p^{(1/2)}_v(1,1)\big]=:a^{-2}\beta_\gamma(v)$, where
    $\hat p^{(\ell)}$ is the Lebesgue density of the scaled process killed at $\ell$.
  - $\beta_\gamma(v)>0$ (strong Markov at $T_{1/2}$ and positivity of killed densities). Fixing $v_0=1$:
    $S(a)\ge\beta_\gamma(1)\,a^{-2}/(1+\frac14)$ for all $a\ge4$.
  - conj:L(ii) would give $S(a)\le Ce^{-c\gamma(1-\log2)/8}a^{-c\gamma/4}$. For any absolute $c>0$, take
    $\gamma\ge\max\{100,9/c\}$ and let $a\to\infty$: contradiction. ∎
- **m13** (presentation) In Theorem 6.3, note that it proves conj:L(ii) in its original form on $[a_2,1]$, with $c=0.16$,
  $C=98$.

## 6. Reruns of constructor scripts
- `iii_constants.py`, `check_F2.py`, `check_F2b.py`, `check_Fprime.py` reproduce `code_C/*_out.txt` exactly (diff: 0 lines).
- `check_ii.py`: γ = 100 is identical. At γ = 400, $a=2,3$ give 1.4430e-15 vs 1.4157e-15 and 1.1826e-16 vs 1.0553e-16. These
  are double-precision floor noise (the true values are $1.3\cdot10^{-18}$ and $1.1\cdot10^{-22}$, §4), already flagged by the
  constructor.
- `check_F2.py`: part (b) shows the underflow artifacts of m9.

## 7. Literature and novelty
| result | label |
|---|---|
| Lemma 1.1 (mixture) | KNOWN: noncentral chi-square / Poisson–Gamma representation of BESQ densities (Revuz–Yor Ch. XI; Johnson–Kotz–Balakrishnan, *Continuous Univariate Distributions* II, Ch. 29), plus the $h$-transform duality BESQ$^{2-2\mu}$ ↔ BESQ$^{2+2\mu}$ (Revuz–Yor XI; Göing-Jaeschke–Yor 2003) |
| Props 1.2, 1.4 (F2a, F2b) | elementary consequences of Lemma 1.1; explicit sharp forms NEW AS FAR AS WE CAN TELL (folklore-level) |
| Lemma 2.1 (method) | KNOWN technique: Laplace transform $\mathbb E_ye^{-\lambda T}=\phi(y)/\phi(\frac12)$ with $\phi=y^{\mu/2}K_\mu(\sqrt{2\lambda y})$ (Kent 1978/80; Borodin–Salminen, Handbook) |
| Theorem 2.2 (conj:F, density $\le C_F\gamma^{1/2}/s$ uniformly in the index) | NEW AS FAR AS WE CAN TELL. Byczkowski–Małecki–Ryznar (Potential Anal. 2013, arXiv:1009.3513) give sharp two-sided estimates with index-dependent constants; Uchiyama (arXiv:1208.6071) gives exact asymptotics for fixed index; neither gives the explicit $\mu\to\infty$ uniformity |
| Prop 3.1, Theorem 4.1, Lemmas 4.3–4.5 | standard tools (Girsanov ground-state bound, one-dimensional resistance/Nash estimate, bathtub); statements problem-specific, NEW |
| Theorem 5.1 ($\gamma^{1/4}$ radial bound, exact order with Cor cor:B) | NEW AS FAR AS WE CAN TELL. None of the 17 works citing KNRY (OpenAlex W4302571180) treats the radial $L^1\to L^\infty$ question of KNRY Remark 6.3. KNRY Theorem 3.1 gives $O(\gamma)$ in $d=2$ |
| 6.4 (failure of conj:L(ii)) | NEW (concerns the project's own conjecture) |

Searches done: OpenAlex citing-works filter on KNRY plus abstracts of the closest three (anomalous diffusion 2026, flux-limited
chemotaxis 2026, one-dimensional chemotactic enhancement 2024); web search on Bessel hitting-time density estimates.

## 8. Verdict
**VALID WITH FIXES** (m1–m13, all minor and fully specified). Theorem 5.1, conj:F (Theorem 2.2), conj:L(iii) (Prop 3.1), conj:L(ii)
on $[a_2,1]$ (Theorem 6.3) and Prop 6.5 are correct as stated, after the rounding corrections. The failure of conj:L(ii) as
stated is correct and can be labelled [proved] (m12). Gap (M) remains open, as labelled.
