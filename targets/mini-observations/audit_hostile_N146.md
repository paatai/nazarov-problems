# Hostile audit (second pass) — N146: constructor B, `constructor_B_N146.md`

Role: hostile auditor (`targets/ROLES.md`). Fresh agent, 2026-12-08. No git write commands were run; the only files written are this
one and the scratch folder `code_hostile_N146/`.

**Version audited.** `targets/mini-observations/constructor_B_N146.md` at commit `d81ee89` (message "mini-observations (N146):
constructor B ..."), md5 `fef0241414e686463e7ad710a45f501e` — verified at the start of the audit (`md5sum` and `git log`).

**Inputs read.** `targets/ROLES.md`; the audited file (all 541 lines); `paper/mini-observations/main.tex`, section "Sublevel sets of
logarithmic potentials" (lines 243–412: Conventions, Proposition prop:sym, Theorem thm:bns, Corollary cor:log, Remarks, Scope and
novelty) and the abstract/introduction; `catalog/openness/E1_uncertainty.md`, block P026-Q1 (line 432); `problems.yaml`, entry N146;
`targets/SECOND_PASS_CANDIDATES.md` §1; `targets/mini-observations/NOTE.md`, `AUDIT.md`; `code_B_N146/` (both scripts and outputs).

**Source.** [BNS] A. Borichev, F. Nazarov, M. Sodin, *Lower bounds for quasianalytic functions, II. The Bernstein quasianalytic
functions*, Math. Scand. 95 (2004), 44–58, DOI 10.7146/math.scand.a-14448; arXiv:math/0301217. Downloaded to `/tmp` only: the
TeX sources of arXiv v1 and v2 (byte-identical, `diff` empty) and the journal PDF (15 pages, pp. 44–58, from the journal's open
archive).

---

## 1. Source check (every cited page and section)

| Constructor's citation | Found in the journal version | arXiv text | Verdict |
|---|---|---|---|
| Problem, [BNS, §6.2 "Potential theory approach"], Math. Scand. p. 57 | §6.2 is on p. 57; wording as quoted (journal: "A minute's reflection"; arXiv: "A minute reflection") | same | correct |
| "probably" yields an "asymptotic" lower bound $\lvert E\rvert^{c+\epsilon}$ via the comparison lemma and atomisation | p. 57 | same | correct |
| $\mathcal E_P(\delta)=\{x\in[-1,1]:\lvert P(x)\rvert\le e^{-\delta n}\lVert P\rVert_{[-1,1]}\}$, §3, p. 50 | p. 50 | same | correct |
| Spreading lemma, §2, p. 46 | statement p. 46 (hypotheses $\delta\ge\delta_0$, $0<c_0\le c<1$, $0<\varepsilon<\frac{1-c}{2-c}$, $\lvert E\rvert<\kappa(\delta_0,\varepsilon,c_0)$, $E\subset I$, $\lvert I\rvert\le\lvert E\rvert^{\frac1{2-c}+\varepsilon}$; conclusion $\lVert P\rVert_I\le e^{-c\delta n}$); proof pp. 47–50 | same statement | correct |
| "Claim" (one-step comparison), §3, p. 50 | p. 50; proof pp. 50–52 | same | correct |
| Comparison lemma, §3, p. 50 | p. 50: $\delta\ge\delta_0$, $0<t_0\le t<1$, $0<\gamma<1-t$, $\lvert\mathcal E_P(\delta)\rvert$ "$(\delta_0,\gamma,t_0)$-sufficiently small" $\Rightarrow\lvert\mathcal E_P(t\delta)\rvert\ge\lvert\mathcal E_P(\delta)\rvert^{t+\gamma}$ | same | correct |

**Degree independence (the "check-first" item).** Confirmed independently. In both versions the threshold $\kappa(\delta_0,\varepsilon,c_0)$
of the spreading lemma is produced only by the requirements (2.7)–(2.9) on the auxiliary $\lambda$ (and the derived condition
$\lvert I\rvert^{\frac{2-c}{1-c}}\log^2\frac{\delta^2}{e\lvert I\rvert}\le\frac{\delta^2}{4^{1/(1-c)}e}\lvert E\rvert^{1/(1-c)}$, p. 49), which involve
$\delta,c,\lvert I\rvert,\lvert E\rvert$ and not $n$; the integer $N\ge\kappa^{-1}$ and the iteration count $M$ in §3 depend only on the
parameters. The constructor's statement of this is accurate.

**Slips of the source.** The three slips the constructor lists are real and present in both versions: (i) "$\lVert R_k\rVert_{[-1,1]}\le(\lvert I\rvert/2)^{k+1}\dots$"
is true only on $I$ (only $\lVert R_k\rVert_I$, $\lVert R_k\rVert_E$ are needed); (ii) "$\lvert E\cap I\rvert\le\lvert I\rvert\le1/N$" should read $2/N$;
(iii) "$\lvert F\rvert\le\xi^{\dots}$" misses a factor $2$. Further harmless slips the constructor's proofs also avoid: (iv) in the
iteration the spreading lemma is used at the levels $c^j\delta\ge t\delta$, so its $\delta_0$ must be $t_0\delta_0$ (the constructor uses
$t\delta_0$, Lemma 3.5); (v) "Increasing slightly $\varepsilon$" needs $\lvert E\rvert$ small in terms of $N$ (the constructor keeps the factor
$N^{-1}$ and absorbs it in $\kappa_1=N^{-2M/\gamma}$); (vi) the reduction to $\delta\le1$ ("increase the degree"; journal: $n_1:=[\delta n]$)
loses a factor $e^{c}$ that only the power trick removes (the constructor's Lemma 3.3 treats all $\delta\ge\delta_0$ directly, so it
does not need this reduction). The journal version also adds "we assume without loss of generality that $\eta>1/4$" (p. 47); not
needed in the constructor's proof since $A\eta\ge2e>1$.

**Complex coefficients.** BNS do not say whether $\mathcal P_n$ is real or complex. The atomised polynomials $P_n=\prod(z-\zeta_{n,j})$ have
complex coefficients. The constructor proves Lemmas 3.1–3.5 for complex coefficients, so this point is covered (the classical
real Remez/Markov inequalities transfer to complex $p$ via $\operatorname{Re}(e^{i\theta}p)$ anyway).

## 2. Numerics: reruns

Both scripts of `code_B_N146/` were rerun unchanged (`nice -n 10`, one thread; mpmath 1.3.0, numpy 2.5.5):
- `theorem2_check.py`: output **byte-identical** to `theorem2_check_out.txt` (0.1 s).
- `endpoint_example.py`: output **byte-identical** to `endpoint_example_out.txt`.

The numbers quoted in §9 of the audited file match these outputs ($\le5\cdot10^{-61}$ agreement; maxima $-5.4\cdot10^{-7}$,
$-1.3\cdot10^{-7}$, $-2.6\cdot10^{-8}$; $R\cdot L^{2(1-c)}=0.7395$ vs $2/e=0.7358$ and $2.947$ vs $8/e=2.943$; $\lvert E\rvert\approx0.0707$,
$\lvert\{u\le-c\delta\}\rvert\approx0.0893$; $2.6\cdot10^{-15}$).

## 3. Independent numerics (scratch code in `code_hostile_N146/`, outputs `*_out.txt`)

All runs at `nice -n 10`, one thread. Evidence only.

**`thm3_independent.py` (Theorem 3).** It is built independently of the constructor's code: tanh-sinh quadrature in the raw
variable of the explicit density $\rho=\frac{1}{\pi x}\sqrt{\frac{x-m^2}{1-x}}\,dx$ on $K$ (split at the evaluation point), and the
normalising constant $C_m=\log\frac4{1-m^2}-mA$, which the auditor derived by hand from Fact E ($U^{\lambda_{K'}}(0)=\log\frac{m^{-2}-1}4+A$). The
constructor instead used a $\sin^2$ substitution and normalised at an interior point of $K$.
- (A) $\rho(K)=1-m$ to $3\cdot10^{-18}$ ($m=0.5,0.2,0.05$). $U^{\mu_m}+C_m$ agrees with the closed form $a-mb$ at 24 points (on
  $(0,m^2)$, at $m^2(1\pm10^{-3})$, and inside $K$) to $\le2.7\cdot10^{-18}$ (30-digit quadrature), and vanishes on $K$ to the same
  accuracy. This confirms Fact E, the balayage identity, and the value of $C_m$.
- (B) $\max u_m<0$ on 2079 points of $(0,m^2)$ ($m=0.5,0.1,0.003$; 80 digits; down to $m^2-x=10^{-20}m^2$). The auditor's
  local law near $m^2$, derived from $f(0)=f'(0)=f''(0)=0$ and $f'''(0)=\frac{1-m^2}{2m^2}$, is
  $u_m(x)\approx-\frac{2}{3m^2\sqrt{1-m^2}}(m^2-x)^{3/2}$; numerically $u_m/(m^2-x)^{3/2}\to-3.0792,-67.0025,-74074.4$, matching $-3.0792$, $-67.00$, $-74074$.
  (At $m^2-x\le10^{-40}m^2$ the closed form is below working precision. A first run that probed there gave $\pm10^{-60}$ noise,
  which is rounding, not a sign change.)
- (C) Inclusions (7.1) for 42 pairs $(m,t)$, $m\in[0.001,0.5]$, $t\in[0.001,10]$: no violation. Bound (a): the largest ratio of
  the left side to the right side over $m\in\{0.5,\dots,0.001\}$, $c\in\{0.1,0.5,0.9\}$, $\delta\in\{0.01,0.3,1,5\}$ is $0.124$. Bound (b),
  whenever its hypothesis holds: largest ratio $0.00115$. The constants $\frac{16}3e^{4c}$ and $1200$ are valid with room to spare.
- (D) Atomic discretisation (as in the proof of Theorem 1): $mn$ atoms at $0$ and $(1-m)n$ atoms at the mid-quantiles of
  $\rho/(1-m)$, using the closed-form distribution function $\rho([m^2,s])=\frac2\pi(\varphi-m\arctan(\tan\varphi/m))$,
  $s=m^2+(1-m^2)\sin^2\varphi$. Without renormalisation, the discrete potential plus $C_m$ equals $u_m$ on $(0,0.9m^2)$ to
  $1.6\cdot10^{-6}$ ($m=0.1$, $n=4000$) and $1.8\cdot10^{-7}$ ($m=0.05$, $n=20000$). Its maximum on $[0,1]$ lies on $K$ and exceeds $0$
  by $1.7\cdot10^{-4}$, resp. $3.5\cdot10^{-5}$. The level-point ratios printed afterwards (0.87–0.99) only reflect the geometric grid,
  whose consecutive points differ by a factor $1.16$.

**`lemma31_32_check.py` (constants of Lemmas 3.1, 3.2).** Worst ratio $\log(\text{actual})/\log(\text{bound})$: Remez extremal
$T_k(2/\lvert E\rvert-1)$ against $(2e/\lvert E\rvert)^k$: $0.962$ (it tends to $1$ from below as $\lvert E\rvert\to0$, since $T_k(2/s-1)\le(4/s)^k$ and $4<2e$); random complex polynomials and $E$ a union of
random intervals: $0.355$; V. Markov extremal $T_n^{(j)}(1)$ against $(2e^2n^2/j)^j$: $0.774$; random complex polynomials: $0.658$.
No violation, as expected from the proofs.

## 4. Line-by-line audit

### 4.1 §1 (openness re-check) and §2 (question and normalisation)

- §1: the auditor's own OpenAlex, arXiv and web searches (§6 below) reproduce the constructor's findings. **Correct.**
- §2, the quotation and its citation: correct (§1 above).
- The normalisation $\mu=(2\pi)^{-1}\Delta u$, $U^\mu=\int\log\lvert z-\zeta\rvert d\mu$, $u=U^\mu+C$, $\mu\ge0$ compactly supported, $\mu(\mathbb C)\le1$,
  agrees with the paper's Conventions (main.tex lines 265–282). A subharmonic function with compactly supported Riesz measure is
  $U^\mu+h$ with $h$ harmonic; the restriction $h\equiv C$ is the paper's reading, and the paper's Conventions example (also Theorem 2)
  shows that for general $h$ only the trivial bound survives. So the restriction is necessary for any non-trivial answer, and it is
  the version recorded in `problems.yaml`/`SECOND_PASS_CANDIDATES.md`. *Remark (no fix needed):* if "Riesz measure" were read as $\Delta u$
  (no $2\pi$), Theorem 1 still applies after replacing $(u,\delta,\delta_0)$ by $(2\pi u,2\pi\delta,2\pi\delta_0)$. The same rescaling
  handles any fixed mass bound.
- The transfer $Q(y)=P(\frac{1+y}2)$, $\lvert\mathcal E_Q(\delta)\rvert=2\lvert\{x\in[0,1]:\frac1n\log(\lvert P\rvert/\lVert P\rVert_{[0,1]})\le-\delta\}\rvert$, and
  $\frac1n\log\lvert P\rvert=U^{\mu_P}$ with $\mu_P$ of mass $\deg P/n\le1$: **correct.**
- Theorem 1's statement is exactly the target statement of `SECOND_PASS_CANDIDATES.md` §1 (same class of $u$, same quantifiers
  $\forall c\in(0,1),\varepsilon\in(0,1-c),\delta_0>0\ \exists s_0(c,\varepsilon,\delta_0)$, same hypotheses $\delta\ge\delta_0$, $0<\lvert E\rvert\le s_0$, same conclusion). The restriction
  $\varepsilon<1-c$ loses nothing: for $\varepsilon\ge1-c$ the bound follows from $E\subset\{u\le-c\delta\}$. (The route sketched there puts missing mass at a far
  point; the constructor instead allows total mass $<1$ in Lemma 3.5 directly, Remark 5.1(a). Both are fine.)

### 4.2 §3: Lemmas 3.1–3.5 (polynomial input)

**Lemma 3.1 (Remez-type, $A=2e$): VALID.** Checked: $F$ is continuous and nondecreasing; $x_i$ is well defined with
$F(x_i)=i\lvert E\rvert/k$, and $x_i>a$ because $F(a)=0$. $x_i\in E$ because $E$ meets every $(x_i-h,x_i]$ and is closed. $F(x_0)=0$. The spacing
$x_i-x_j\ge(i-j)\lvert E\rvert/k$ holds, so the nodes are distinct. $\prod_{j\ne i}\lvert x_i-x_j\rvert\ge i!(k-i)!(\lvert E\rvert/k)^k$ and
$\sum_i\frac1{i!(k-i)!}=\frac{2^k}{k!}$, $k^k/k!\le e^k$. Complex coefficients are allowed. Closedness of $E$ is needed and holds where the
lemma is used ($E=\mathcal E_{P,n}(\delta)\cap I$).

**Lemma 3.2 (Markov-type, $B=2e^2$): VALID.** Checked: the Joukowski identity $\lvert z-1\rvert+\lvert z+1\rvert=\rho+\rho^{-1}$; Bernstein–Walsh via the
maximum principle on $\widehat{\mathbb C}\setminus[-1,1]$ ($\Phi$ has no zeros there, $p/\Phi^n$ is bounded at $\infty$ for $\deg p\le n$); on
$\lvert z-x\rvert=r$, $\rho\le1+r+\sqrt{2r+r^2}\le e^{2r+\sqrt{2r}}$; Cauchy with $r=j^2/(2n^2)\le\frac12$ gives $(2e^2n^2/j)^j$. The remark's
formula $T_n^{(j)}(1)=\prod_{i<j}\frac{n^2-i^2}{2i+1}$ and $(2j-1)!!\ge(j/2)^j$ are correct (not used).

**Lemma 3.3 (spreading lemma, degree-free $\kappa$): VALID.** This is the crucial lemma for degree independence; every line was checked.
- $\beta=\frac1q-1\in(0,1-c)$ because $q>\frac1{2-c}$. (K1) and (K2) hold for all large $\ell$ (the left side of (K1) over the right
  tends to $\infty$; (K2) has slack $(1-c-\beta)\ell$ against $O(\log\ell)$). So $\ell_0$, hence $\kappa=e^{-\ell_0}$, depends only on
  $(c,q,\delta_0)$ (and the absolute $A,D$).
- $\eta\le\lvert I\rvert^{1-1/q}=e^{\beta\ell}$; $\lambda=(1-c)\delta/\log(A\eta)\ge\lambda_*(\ell)$ (uses $\delta\ge\delta_0$, $\beta<1$).
- The Taylor remainder is bounded only on $I$ (correct; the intermediate points lie in $I$). Lemma 3.2 with $j=k+1$ (its bound is
  also valid, trivially, when $k+1>n$) and $(k+1)!\ge((k+1)/e)^{k+1}$ give $\rho_k=(D\lvert I\rvert n^2/(k+1)^2)^{k+1}$, $D=e^3$.
- (3.1): $\lVert P_k\rVert_E\le e^{-\delta n}+\rho_k$ because $E\subset I$; $(A\eta)^k\ge1$. **Correct.**
- First factor $(A\eta)^k\le(A\eta)^{\lambda n}=e^{(1-c)\delta n}$. Second factor: $\rho_k=e^{-n\psi(s)}$ with $s=(k+1)/n>\lambda$. $\psi$ is
  nondecreasing on $[\lambda,\infty)$ by (K1). $\psi(\lambda)\ge\delta$ is equivalent to $(1-c)(\ell+2\log\lambda-\log D)\ge\log(A\eta)$, which follows from (K2) via
  $\log(A\eta)\le\log A+\beta\ell$ and $\log\lambda\ge-\log^+(1/\lambda_*)$. **Correct.**
- Large $\delta$ (not covered explicitly in the text, but fine): $\lambda$ may exceed $1$ and $k\ge n$; then $P_k=P$, $R_k=0$, and every
  bound above remains true. The proof therefore does **not** need BNS's reduction to $\delta\le1$.
- Power trick: the hypotheses on $(c,q,\delta,I,E)$ do not involve the degree, and $P^M\in\mathcal P_{nM}$ satisfies them with $nM$; so
  $\lVert P\rVert_I\le3^{1/M}e^{-c\delta n}\to e^{-c\delta n}$. **No constant depends on $n$ or $P$: confirmed.**
- Compared with BNS: BNS assume $\lvert E\rvert<\kappa$ and $\lvert I\rvert\le\lvert E\rvert^{q}$; the constructor assumes $\lvert I\rvert\le\kappa$ and $\lvert I\rvert\le\lvert E\rvert^q$. These are
  equivalent up to renaming $\kappa$ (since $\lvert E\rvert\le\lvert I\rvert$ and $\lvert I\rvert\le\lvert E\rvert^q$). Same conclusion. **This is what BNS prove.**

**Lemma 3.4 (one-step comparison, BNS's "Claim"): VALID.** $[-1,1]$ is never heavy ($\lvert E\rvert^q\le2^q<2$), so every member of
$\mathcal J$ has length $\le2/N\le\kappa$. This is why no smallness of $\lvert\mathcal E(\delta)\rvert$ is needed; it is a genuine (harmless)
strengthening of BNS's Claim, which assumes $\lvert\mathcal E_P(\delta)\rvert\le\kappa$. Items 1–5 were checked: disjoint interiors; the hypotheses of
Lemma 3.3 for $E\cap I$ (closed, $\lvert I\rvert\le\lvert E\cap I\rvert^q$); the parent bound $\lvert I\rvert>N^{-1}\lvert E\cap I\rvert^q$; coverage of a.e. point of $E$ by
density points that are not $N$-adic endpoints ($I_j(x)\subset[x-2N^{-j},x+2N^{-j}]$); and $(\sum a_i)^q\le\sum a_i^q$. The factor $N^{-1}$ is kept,
unlike BNS's "increasing slightly $\varepsilon$".

**Lemma 3.5 (comparison lemma, degree-free $\kappa_1$): VALID.** Checked: $a_M\le\log(1/t)/M$;
$(2-c_M)^{-M}=t(1-a_M^2)^{-M}\le t\exp(\log^2(1/t)/(M(1-a_M^2)))\to t$; the choice of $q\in(\frac1{2-c},1)$ with $q^M\le t+\gamma/2$; $N$ is
taken from Lemma 3.4 with $\delta_0$ replaced by $t\delta_0$, which is exactly what the iteration needs ($c^i\delta\ge t\delta\ge t\delta_0$ for $i\le M-1$).
The induction step is $N^{-1-iq}\ge N^{-(i+1)}$. Final step: $N^{-M}X^{t+\gamma/2}\ge X^{t+\gamma}$ iff $X\le N^{-2M/\gamma}=\kappa_1$. $\kappa_1$ depends only on
$(t,\gamma,\delta_0)$. BNS's lemma is stated uniformly in $t\in[t_0,1)$ (with $\gamma<1-t$); the fixed-$t$ version suffices here. **This
is BNS's comparison lemma with an explicit degree-free threshold.**

### 4.3 §4: Lemmas 4.1–4.5 (potential theory)

**Lemma 4.1: VALID.** (a) Reverse Fatou with the upper bound $\log(r+2R)$ ($\lvert z-\zeta\rvert\le r+\sqrt2R$). (b) $0\le\Phi_\rho-\Phi\le2\rho$ via
$\lvert x-\zeta\rvert\ge\lvert x-\operatorname{Re}\zeta\rvert$; Tonelli on the positive and negative parts ($\int_0^1\log^-\lvert x-\zeta\rvert dx\le2$). (c) usc on a compact set.

**Lemma 4.2 (max = ess sup): VALID.** (4.1) was checked in both cases: $\lvert x_0-\zeta\rvert\ge2h$ gives a loss of $\log2$; for $\lvert x_0-\zeta\rvert<2h$
the rearrangement bound gives $\int_J\log\lvert x-b\rvert\ge h(\log\frac h2-1)$, and $h>\lvert x_0-\zeta\rvert/2$. In the main argument, $\mu(\{x_0\})=0$
because $U^\mu(x_0)$ is finite; the split $\mu_1+\mu_2$ and the bound $\log(1-y)\ge-2y$ on $[0,\frac12]$ are correct; the conclusion
$\frac1h\int_Ju>-\eta$ holds.

**Lemma 4.3 (atomisation): VALID.** $k_n=\sum\lfloor n\mu(S_{n,i})\rfloor\le nm\le n$; the error is
$\le\lVert f\rVert_\infty p_n^2/n+m\,\omega_f(2\sqrt2R/p_n)\to0$ with $p_n^2\le4\sqrt n$. Atoms are placed at the centres in $S_0$.

**Lemma 4.4 (descent): VALID.** Standard; truncated kernel $k_L$, uniform continuity on a compact set, monotone convergence.

**Lemma 4.5 ($L^1$ convergence): VALID.** $\int g_n=\int\Phi\,d\mu_n-\int\Phi\,d\mu\to0$ ($\Phi$ continuous); $g_n^+\to0$ a.e. (descent);
domination $g_n^+\le\log(1+2R)+\lvert U^\mu\rvert\in L^1$; $\int\lvert g_n\rvert=2\int g_n^+-\int g_n$. *Cosmetic:* $g_n$ is defined off the null set
$\{U^\mu=-\infty\}\cup\{\text{atoms of }\mu_n\}$; this is stated.

### 4.4 §5: proof of Theorem 1, and Corollary 5.2

**Parameters.** $t=c+\varepsilon/3<1$, $\gamma=\varepsilon/3$, $t+\gamma=c+\frac23\varepsilon$; $\delta_1=(1-c)\delta_0/2$; $s_0=\min\{\kappa_1/6,2^{-3/\varepsilon}\}$. Consistent.

**Step 1 (reduction to $\max u=0$): VALID.** If $M\ge c\delta$, the sublevel set is all of $[0,1]$. Otherwise
$\delta^\star=\delta-M>(1-c)\delta\ge2\delta_1$, $\{v\le-\delta^\star\}=E$ exactly, and $\{v\le-c\delta^\star\}=\{u\le-c\delta-(1-c)M\}\subset\{u\le-c\delta\}$, so a lower bound
for the former gives the claim. After renaming, only $\delta\ge2\delta_1$ is known; this is why $\kappa_1$ is computed with $\delta_1$.
**Correct.**

**Step 2 ($M_n\to0$, convergence in measure): VALID.** Upper bound via descent along maximisers (in fact $\Lambda<\infty$ by
Lemma 4.1(a); harmless). Lower bound via Lemma 4.2 and convergence in measure.

**Step 3 (perturbation of $(c,\delta)$) and Step 4: VALID.** The direction of every inequality between sublevel sets of $u_n$
(through $w_n=u_n-M_n$) and of $u$ was checked. With $B_n=\{\lvert u_n-u\rvert>\eta\}$ and $\lvert w_n-u\rvert\le\theta$ off $B_n$:

| Use | Inclusion | Level shift for $u$ | Needed direction | Status |
|---|---|---|---|---|
| smallness hypothesis of Lemma 3.5 | $\{w_n\le-\delta'\}\subset\{u\le-\delta+2\theta\}\cup B_n$ | up by $2\theta\le\tau$ (larger set, measure $\le2s$ by the choice of $\tau$) | upper bound | correct |
| lower bound for $\lvert\mathcal E(\delta')\rvert$ | $E\setminus B_n\subset\{w_n\le-\delta+\theta\}=\{w_n\le-\delta'\}$ | $\delta'=\delta-\theta$ chosen so that $E$ fits | lower bound | correct |
| transfer of the conclusion | $\{w_n\le-t\delta'\}\subset\{u\le-t\delta'+\theta\}\cup B_n\subset\{u\le-c\delta\}\cup B_n$ | $t\delta'-\theta\ge t\delta-2\theta\ge c\delta$ (uses the gap $t>c$) | upper bound | correct |

So $2(\lvert\{u\le-c\delta\}\rvert+\beta_n)\ge\lvert\mathcal E_{Q_n,n}(t\delta')\rvert\ge\lvert\mathcal E_{Q_n,n}(\delta')\rvert^{t+\gamma}\ge(2(s-\beta_n))^{t+\gamma}$, with $\lvert\mathcal E_{Q_n,n}(\delta')\rvert\le6s\le\kappa_1$
and $\delta'\ge\delta_1$ (from $\tau\le\delta_1$ and $\delta\ge2\delta_1$). The limit $n\to\infty$ is taken with $s,\delta,\theta,t,\gamma$ fixed and only
$\beta_n\to0$; there is no limit interchange. Two delicate points are handled correctly. (i) Only right-continuity of
$\tau\mapsto\lvert\{u\le-\delta+\tau\}\rvert$ at $0$ is used; it always holds (continuity from above of a finite measure). (ii) No continuity of the distribution
function at the level $-c\delta$ is used; $u$ may be constant on a set of positive measure at that level, and the gap $t>c$ absorbs
it. $Q_n\in\mathcal P_n$ with $\deg Q_n=k_n\le n$ is exactly the setting of Lemma 3.5, which also covers total mass $<1$ (Remark 5.1(a)).
Complex zeros $\zeta_{n,j}$ give complex coefficients, which Lemmas 3.1–3.5 allow. *Cosmetic:* points where $u$ or $u_n$ equals
$-\infty$ (a null set) should be put into $B_n$, so that $\lvert u_n-u\rvert$ is defined off $B_n$; this changes nothing.

**Step 5: VALID.** $2^{t+\gamma-1}s^{-\varepsilon/3}\ge1$ for $s\le2^{-3/\varepsilon}$.

**Corollary 5.2: VALID.** Both cases $S\le s_0$ and $S>s_0$ were checked; $s_1=s_0^{1/(c+\varepsilon)}$.

**Remark 5.1(c)** is correctly labelled [heuristic]. The auditor's own rough count agrees with its order:
$M\asymp\log^2(1/t)/\gamma$, slack $1-c-\beta\asymp\gamma/M$, $\ell_0\asymp M/\gamma+\log(1/\delta_0)/\gamma$, $\log(1/\kappa_1)=(2M/\gamma)\log N\asymp\gamma^{-3}(\gamma^{-1}+\log\frac1{\delta_0})$. It
is not claimed, so no issue.

### 4.5 §6: Theorem 2

**VALID.** Checked: $p$ is nonconstant; $\lvert w\rvert\le\frac12$; $\lvert\log(1+w)-w\rvert\le\lvert w\rvert^2$ for $\lvert w\rvert\le\frac12$; $H^2/L\le c/8$;
$u=\frac1d\log(F/L)=\delta v$ on $[0,1]$ with $F/L\in[\frac12,\frac32]$; $\lvert v-g\rvert<c/4$, so $v<-c/4$, $v<-1$ on $[0,a]$, and $v>-c$ on $[2a,1]$; the measure
$\mu$ is a probability measure (zeros of $F$, which has degree $d$ and leading coefficient $a_d$). The consequence: $2a<\min\{s_0,2^{-1/(1-c-\varepsilon)}\}$
gives $\lvert\{u\le-c\delta\}\rvert\le2\lvert E\rvert<\lvert E\rvert^{c+\varepsilon}$. "No bound $\lvert E\rvert^p$, $p<1$, uniform in $\delta$" follows the same way. So $s_0$ must depend on $\delta_0$, and
the construction forces $\delta=1/(Ld)\to0$, consistent with Theorem 1. The rerun of `theorem2_check.py` reproduces the instance
$c=\frac12$, $a=0.05$.

### 4.6 §7: Fact E and Theorem 3

**Fact E: VALID** (classical). Both computations were checked: $\lvert y\rvert\ge1$ via $\lvert e^a-e^{i\theta}\rvert^2=2e^a(\cosh a-\cos\theta)$ and the mean
$I(r)=0$; $\lvert y\rvert<1$ via the product formula and $2\pi$-periodicity, with $I(1)=0$ from Euler's integral. The affine rescaling gives
$\log\frac{\alpha_2-\alpha_1}4$.

**Theorem 3: VALID.**
- (1) Positivity and mass: $d\tilde\nu/d\lambda_K=m/x$ on $K$ (recomputed); $m^2/x\le1$; mass $1$; support $\{0\}\cup K\subset[0,1]$. **Correct.**
  The continuous part has density $\frac1{\pi x}\sqrt{\frac{x-m^2}{1-x}}$.
- (2) The balayage identity $\log\lvert x-1/w\rvert=\log x+\log\lvert w-1/x\rvert-\log w$; $\int\log w\,d\lambda_{K'}=U^{\lambda_{K'}}(0)$; $\tau'(x)=\tau_{K'}(1/x)$ (recomputed);
  $C_m$; $u_m=a-mb$ on $(0,1]$, $u_m=0$ on $K$, $u_m(0)=-\infty$. **Correct.** (By Fact E, $C_m=\log\frac4{1-m^2}-mA$; numerically confirmed.)
- (3) $u_m<0$ on $(0,m^2)$: the formula $\tau'=\frac{\cosh A\cosh\alpha-1}{\cosh A-\cosh\alpha}$; $2S\Delta=\cosh A-\cosh\alpha$, $S^2+\Delta^2=\cosh A\cosh\alpha-1$;
  $b=\log(S/\Delta)$; $f(0)=0$, $f'(0)=m\coth\frac A2-1=0$ ($\tanh^2\frac A2=m^2$), $f''>0$ on $(0,A)$. **Correct.** In addition $f''(0)=0$, so
  $u_m\sim-\mathrm{const}\,(m^2-x)^{3/2}$, as confirmed numerically.
- (4) $m^2/x<\tau'<2m^2/(x(1-m^2))$ for $x<m^2$; $\log Y\le\operatorname{arccosh}Y\le\log2Y$; $e^A=\frac{1+m}{1-m}$, $A\le4m$; $\frac4{1-m^2}\le\frac{16}3$. **Correct.**
- (5) (7.1): both inclusions follow from (4) and $u_m=0$ on $K$. **Correct.**
- (6)(a), (b): correct. The constant is generous: $\frac{16}3e^{4c}4^{1-c}\le\frac{16}3e^4<292$; $\frac{64}3e^4=1164.8<1200$. The final
  assertion is correct for every $p<2(1-c)$ (also $p\le0$); $p=1-c$ is the log-corrected form. For fixed $\delta$, the hypothesis of (b)
  holds for small $m$, and $\lvert E_m\rvert\to0$.
- The remark "the choice $x_0=m^2$ is forced in this family" is correct, and it is the potential-theoretic form of the Saff–Varga
  sharpness of $\theta^2$ for incomplete polynomials (see §6 below).

### 4.7 §8–§10

§8 is correctly labelled [open]/[heuristic]. Spot checks: the Bernstein–Walsh majorant $u\le\mu(\mathbb C)g_{[0,1]}$ (standard, correct);
the endpoint circle mean $\int_0^\rho\log\frac\rho x\,d\omega_{[0,1]}\le\frac{4\sqrt\rho}{\pi\sqrt{1-\rho}}$ (correct: $\int_0^1y^{-1/2}\log\frac1y\,dy=4$). With $\rho=m^2$ the bound
$b(0)\le2m\log\frac1m+O(m)$ of (ii) is in fact rigorous (sub-mean-value property plus (i)); only the passage from $b(x_1)$ to the
sublevel ratio is heuristic. Theorem 3 attains it: $\lim_{x\to0}(u_m(x)-m\log x)=A+2m\log\frac1m-m\log\frac4{1-m^2}$. None of this is used in
any claimed proof. §9 matches the reruns. §10 agrees with the body. One wording point: §10 says "Theorem 1 answers the question as
posed". BNS's Problem asks only to "estimate from below", and Theorem 1 proves the asymptotic bound $\lvert E\rvert^{c+\epsilon}$ that BNS expected. See
fix F4.

## 5. Consistency with the published paper (`paper/mini-observations/main.tex`)

- **Corollary cor:log** gives, along the paper's family $u_m=m\log\lvert z\rvert+(1-m)\log\lvert z-2\rvert+\dots$ at $\delta=\delta_c$, a loss factor of at least
  order $(\log(1/\lvert E\rvert))^{1-c}$ ("at least of order"). Theorem 3 gives a larger loss, $(\log(1/\lvert E\rvert))^{2(1-c)}/(1200\delta^{2(1-c)})$, for every fixed $\delta$.
  **No contradiction**; Theorem 3 strengthens it.
- **Scope and novelty** (lines 403–412) says "As far as we know, the bound $\lvert E\rvert^{c+\epsilon}$ has not been proved, and we have not investigated whether
  a logarithmically corrected bound of the form $\kappa(c)\lvert E\rvert^c(\log(e/\lvert E\rvert))^{c-1}$ holds." The paper makes **no claim** that the log-corrected bound
  holds, so Theorem 3 contradicts nothing. The paragraph becomes outdated once Theorems 1 and 3 pass the blind reconstruction.
  The sentence "this bound is consistent with Corollary cor:log" remains true.
- **Abstract/Introduction** ("the expected bound $\lvert E\rvert^{c+\epsilon}$ is not affected"; "along our examples the loss is at least a power of $\log(1/\lvert E\rvert)$"):
  consistent with Theorems 1 and 3.
- **Remark rem:poly** states BNS's comparison lemma correctly (threshold depending on $(\delta_0,\gamma,t_0)$), matching Lemma 3.5.
- **Remark (Mechanism)** ends with "In Proposition prop:sym the second atom has equal mass and lies in $[0,1]$, which prevents this
  concentration." Taken literally this concerns only the equal-mass example. Theorem 3, whose whole Riesz measure lies in $[0,1]$,
  shows that mass in $[0,1]$ does not prevent concentration in general. Not a contradiction, but a future revision should avoid the
  suggestion.
- `SECOND_PASS_CANDIDATES.md` (payoff: "no better than $\lvert E\rvert^c(\log(1/\lvert E\rvert))^{c-1}$; the sharp log-corrected bound remains a stretch goal"):
  Theorem 3 shows that the stretch goal is false. Not a contradiction of a proved statement.

## 6. Novelty

**Searches done (2026-12-08, by the auditor, independently of the constructor's §1):**
- OpenAlex: `W1784963091` = BNS (DOI 10.7146/math.scand.a-14448), `filter=cites:W1784963091` gives **4** works (Yomdin 2011, Remez-type inequality for
  discrete sets; Pleśniak 2013, identity principles; Hedenmalm–Wennman 2018, $L^p$-Carleman classes; a 2022 review of zero sets).
  None concerns sublevel sets of potentials. Citing works of Part I (`W1902737501`, Nazarov–Sodin–Volberg): **34**, all titles read
  (observability/null-controllability of PDE, quasianalytic uniqueness and Remez inequalities, Denjoy–Carleman classes and
  o-minimality, nodal sets, uncertainty principles, sampling); none concerns the BNS potential problem.
- Semantic Scholar: BNS has 7 citation entries, which are the same 4 works plus duplicates and a faculty-publication list.
- arXiv API, 18 distinct queries (all on abstracts; results checked with an XML parser after a first regex parser mis-paired
  titles): `"logarithmic potential" AND sublevel` (0); `"logarithmic potentials" AND "level sets"` (1, Hamiltonian separability, unrelated);
  `"logarithmic potential" AND "level set" AND measure` (1, the same); `subharmonic AND "sublevel set"` (6, all on $m$-subharmonic/complex
  Hessian equations, unrelated); `subharmonic AND Remez` (0); `subharmonic AND "Remez-type"` (0); `"logarithmic potential" AND Remez` (0);
  `"spreading lemma"` (5: BNS itself plus four unrelated papers using "spread lemma" in combinatorics/kinetics/coding theory);
  `"comparison lemma" AND polynomials AND "level sets"` (0); `"Bernstein quasianalytic"` (0); `Borichev AND Nazarov AND Sodin` (0);
  `Nadirashvili AND "three circle"` (0); `"Riesz measure" AND "level set" AND interval` (0); `"incomplete polynomials" AND Remez` (0);
  `quasianalytic AND Remez AND "level sets"` (0); `"sublevel sets" AND polynomials AND Remez` (3: arXiv:2606.08183, arXiv:2208.04006,
  arXiv:2611.30960; the first, "Effective quasianalytic Remez inequalities on tame sets", abstract read: Remez inequalities and sublevel
  volume upper bounds for Denjoy–Carleman classes, unrelated); `potentials AND "Remez-type inequality"` (1, arXiv:2607.26904, fractal Remez
  inequality on the sphere, unrelated); `"Remez inequality" AND capacity` (1, arXiv:2411.11573, observability for heat equations, unrelated).
- Web (6 searches): BNS + "potential theory approach" + sublevel; "spreading lemma" + logarithmic potential + Remez; Remez-type
  inequalities for subharmonic functions/potentials; incomplete polynomials + $[\theta^2,1]$; recent (2024–2026) proofs of the
  $\lvert E\rvert^{c+\epsilon}$ bound; Cartan–Remez inequalities. Results: BNS itself; **Erdélyi–Li–Saff**, *Remez- and Nikolskii-type inequalities for
  logarithmic potentials*, SIAM J. Math. Anal. 25 (1994) 365–383 (a Remez-type inequality for logarithmic potentials: the supremum
  over an interval controlled by the supremum over a subset of prescribed measure; **not** a two-level comparison of sublevel sets);
  **A. Brudnyi**, *Local inequalities for plurisubharmonic functions*, Ann. of Math. 149 (1999) 511–533, and *Cartan–Remez type
  inequalities for analytic and plurisubharmonic functions*, C. R. Math. Rep. Acad. Sci. Canada (2016) (Remez/Cartan–Remez
  inequalities and covering numbers of sublevel sets; no BNS-type two-level comparison); Mhaskar–Saff 1985 and Kuijlaars, *The role
  of the endpoint in weighted polynomial approximation with varying weights* (incomplete polynomials; see Theorem 3).

**Verdicts.**
- **Theorem 1 ($\lvert E\rvert^{c+\varepsilon}$, $\delta\ge\delta_0$, $\lvert E\rvert\le s_0(c,\varepsilon,\delta_0)$): NEW AS FAR AS WE CAN TELL.** No proof was found anywhere. BNS
  conjectured it ("probably") and indicated exactly this route (comparison lemma plus atomisation). The proof is a careful
  execution of that route, with the needed degree-free threshold already implicit in BNS's statement. Erdélyi–Li–Saff (1994) and
  Brudnyi should be cited as related work.
- **Lemmas 3.3–3.5: KNOWN** (BNS 2004, §§2–3). The re-proofs add explicit degree-free constants, complex coefficients, and the
  correction of the slips; this is presentation, not a new result. Lemmas 3.1, 3.2 and 4.1–4.5: **KNOWN/standard.**
- **Corollary 5.2:** an immediate consequence of Theorem 1.
- **Theorem 2: NEW AS FAR AS WE CAN TELL, but elementary/folklore-level.** It is a rescaling of the paper's own harmonic-summand
  example via $u=\frac1d\log(1+p/L)$.
- **Fact E: KNOWN** (classical equilibrium potential of a segment).
- **Theorem 3:** the measure is **KNOWN**. $\mu_m=m\delta_0+(1-m)\mu_w$, where $\mu_w$ is the extremal measure of Lorentz's
  incomplete polynomials with $\theta=m$ (weight $x^{\theta/(1-\theta)}$ on $[0,1]$, support $[\theta^2,1]$, density
  $\frac1{(1-\theta)\pi x}\sqrt{\frac{x-\theta^2}{1-x}}$: Mhaskar–Saff, Constr. Approx. 1 (1985) 71–91, Example 1, eq. (3.4); the support
  $[\theta^2,1]$ is due to Kemperman–Lorentz 1979 and Saff–Varga, Trans. AMS 249 (1979) 163–186). Hence $u_m$ is the normalised
  limit potential of extremal incomplete polynomials, and "$u_m=0$ on $[m^2,1]$, $u_m<0$ on $[0,m^2)$" is the potential form of the
  Saff–Varga theorem. **Its use** (the sublevel-set asymptotics (7.1), the refutation of the log-corrected form, and the lower bound
  $2(1-c)$ for the loss exponent) is **NEW AS FAR AS WE CAN TELL**; the log-corrected form was raised only in this project's paper.
  The attribution must be added (fix F2). The constructor's proof is self-contained, so validity does not depend on it.

## 7. Issues found (all minor; none affects any proof)

- **F1 (cosmetic, §5 Step 3 and Lemma 4.5).** Define $B_n:=\{x\in[0,1]:u(x)=-\infty\}\cup\{u_n=-\infty\}\cup\{\lvert u_n-u\rvert>\eta\}$, so that $\lvert u_n-u\rvert$ is
  defined off $B_n$. The added set is null, so $\beta_n\to0$ still holds.
- **F2 (attribution, §7).** Add after Theorem 3: "$\lambda_K-m\tilde\nu=(1-m)\mu_w$, where $\mu_w$ is the extremal measure for
  incomplete polynomials with $\theta=m$ [Mhaskar–Saff 1985, Ex. 1; Saff–Varga 1979; Kemperman–Lorentz 1979], and $u_m$ is the
  corresponding normalised limit potential. The novelty is the sublevel-set analysis (7.1) and its consequences."
- **F3 (related work, §1/§6).** Cite Erdélyi–Li–Saff (SIAM J. Math. Anal. 25 (1994) 365–383) as a Remez-type inequality for
  logarithmic potentials, and Brudnyi (Ann. of Math. 149 (1999) 511–533) for Remez-type inequalities for plurisubharmonic functions,
  noting that neither contains a two-level comparison of the BNS type.
- **F4 (wording, §0/§10).** Replace "Theorem 1 answers the question as posed" by "Theorem 1 proves the asymptotic bound $\lvert E\rvert^{c+\epsilon}$
  anticipated by BNS, i.e. the question in the form recorded as open in `problems.yaml` N146; the precise order of the extremal
  sublevel measure (at least $\lvert E\rvert^{c+o(1)}$ by Theorem 1, at most $1200(\delta/\log(1/\lvert E\rvert))^{2(1-c)}\lvert E\rvert^c$ along a sequence by Theorem 3)
  remains open (Q8)".
- **F5 (source description, header).** "Both versions ... identical" should say: arXiv v1 and v2 have identical TeX sources; the
  journal version has the same statements but slightly different proof text (WLOG $\eta>1/4$ on p. 47; the explicit reduction
  $n_1=[\delta n]$ on p. 49; an extended acknowledgement). The page citations (46, 50, 57) are those of the journal version.
- **F6 (optional, Lemma 3.3).** Add one sentence noting that the proof covers $\lambda>1$ (i.e. $k\ge n$, where $P_k=P$ and $R_k=0$), so no
  reduction to $\delta\le1$ is needed.

No gap was found. In particular: no constant in §3 depends on the degree; the cited BNS statements are what BNS prove (Lemma 3.4 is
slightly stronger than BNS's Claim, and its proof is complete); every inequality between sublevel sets in §5 has the correct direction; and
the limit $n\to\infty$ involves only $\beta_n\to0$.

## 8. Verdicts

| Result | Verdict |
|---|---|
| §2 normalisation and transfer to BNS's $\mathcal E_P$ | **VALID** |
| Lemma 3.1 (Remez-type, $A=2e$) | **VALID** |
| Lemma 3.2 (Markov-type, $B=2e^2$) | **VALID** |
| Lemma 3.3 (spreading lemma, degree-free $\kappa(c,q,\delta_0)$) | **VALID** (optional F6) |
| Lemma 3.4 (one-step comparison, no smallness needed) | **VALID** |
| Lemma 3.5 (comparison lemma, degree-free $\kappa_1(t,\gamma,\delta_0)$) | **VALID** |
| Lemmas 4.1–4.5 | **VALID** (cosmetic F1) |
| **Theorem 1** | **VALID** (cosmetic F1; wording F4) |
| Corollary 5.2 | **VALID** |
| **Theorem 2** | **VALID** |
| Fact E | **VALID** |
| **Theorem 3** (with (7.1), (a), (b), and the failure of every $\kappa\lvert E\rvert^c(\log(e/\lvert E\rvert))^{-p}$, $p<2(1-c)$) | **VALID WITH FIXES** (F2: attribution of the measure; mathematics unchanged) |
| Numerics §9 | reproduced byte for byte; independently confirmed |

**Overall verdict: VALID WITH FIXES.** The fixes F1–F6 are minor and fully specified. F2–F5 concern attribution, related work and wording;
F1 and F6 are cosmetic.

**Recommendation.**
1. **Does Theorem 1 answer N146 as recorded?** Yes. `problems.yaml` N146 records "the exponent $c+\varepsilon$ version remains open", and
   `SECOND_PASS_CANDIDATES.md` §1 states it precisely; Theorem 1 proves exactly that statement, including the $\delta_0$-dependence, which
   Theorem 2 shows to be necessary. Per `ROLES.md`, it may be recorded as proved only after an independent blind reconstruction also
   rates it VALID. If that happens, N146 can move from "partial" to "the version recorded as open is proved", with the caveat that
   BNS's Problem ("estimate from below") has no sharp answer yet: Theorem 1 and Theorem 3 bracket the extremal value between
   $\lvert E\rvert^{c+o(1)}$ and $1200(\delta/\log(1/\lvert E\rvert))^{2(1-c)}\lvert E\rvert^c$.
2. Blind reconstruction: suggested level 1 for Theorem 1 (hypotheses and conclusion only). The natural level-2 aids, if needed, are
   the statements of Lemma 3.5 (degree-free comparison lemma) and Lemma 4.5.
3. Before any write-up: apply F2–F4; in a revision of the paper, update "Scope and novelty" (the $\lvert E\rvert^{c+\epsilon}$ bound and the failure of the
   log-corrected form) and soften the last sentence of Remark (Mechanism).
