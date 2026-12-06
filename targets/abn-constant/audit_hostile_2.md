# Hostile audit 2 — target `abn-constant`: AB3′ (`constructor_A2.md`, Theorems 3 and 4) and the blind reconstructor's Theorems A and D

Role: hostile auditor (`targets/ROLES.md`). Date: 2026-12-06.

- No git write command was run. This is the only file written in the repository.
- Scratch scripts and their outputs are in `/tmp/abn_hostile2`, outside the repository:
  - `tfl.py`, `run_unions.py`, `run_unions2.py`, `intervals_mp.py`, `thm3_chain.py`, `ty_light.py`, `ty_refine.py`;
  - one `.out` file per script.
  - Appendix A condenses the core of these scripts.
- **Read in full:**
  - `ROLES.md`, `NOTE.md`, `AUDIT.md` and `constructor_A2.md`;
  - `blind_reconstruction.md` (Phase 1 and Phase 2) and `audit_hostile.md`;
  - the draft `data/pdf/arch_paper.tex`, §2.1–2.2 (lines 1690–2085).
- **External sources read in full:**
  - Tikhonov–Yuditskii, arXiv:1809.09726 v2 (LaTeX source `remez11.tex`; e-print sha256 `7fa4304126eac085…`);
  - A. Reznikov, *Sharp constants in the Paneyah–Logvinenko–Sereda theorem*, C. R. Math. Acad. Sci. Paris 348 (2010) 141–144 (full text; PDF sha256 `260f147585f14509…`).
- **Not read:** `blind_reconstruction_2.md`. It appeared in the folder during this audit and is not part of this assignment, so I left it unread to keep this audit independent.

**Notation** is as in `constructor_A2.md`:

- $T=|E||\Sigma|$, with $\hat f(\lambda)=\int f(x)e^{-2\pi i\lambda x}dx$.
- $\gamma=\|P_EP_{\hat\Sigma}\|$, which is $\cos\alpha$ in the draft (lines 1884–1891).
- $C$ and $C'$ are the best constants in the draft's $(*)$ and $(**)$ (lines 1866–1878).

---

## 0. Verdicts

| # | claim (file, place) | verdict |
|---|---|---|
| 1 | **Theorem 3** (`constructor_A2` §0, §4). $E$ or $\Sigma$ is a bounded interval, the other set has finite measure. Then $C'\le\delta^{-1}\cosh^2(\frac\pi2(1+\delta)T)$ for all $\delta>0$. Consequently $C'\le e\pi Te^{\pi T}$, $C\le 2e\pi Te^{\pi T}+\frac32$ and $C\le(\frac{2\pi}\eta+\frac32)e^{(\pi+\eta)T}$. | **VALID** |
| 2 | **Lemma 2** (§3.1–3.2): $\sup|\hat f|\le\cosh(\pi a|U|)$. Its sharpness, Remark 3.1, and **Corollary 2a** (sharp uniform Remez inequality for bounded entire functions of exponential type) | **VALID** |
| 3 | **Theorem 4** (Nazarov's random periodization plus TY Theorem 1.2) and **Corollary 4a** ($A_\eta\asymp\eta^{-4}$) (§5) | **VALID** |
| 4 | **Symmetric case** (time interval versus frequency interval) through $\gamma(E,\Sigma)=\gamma(\Sigma,-E)$ (§1.2 (F2), §4 Step 2, end of the Theorem 4 statement) | **VALID** |
| 5 | **Normalization conversions** (§6): circle↔line and Nazarov↔angular | **VALID** |
| 6 | **Citation of Tikhonov–Yuditskii** (§2, R1): statements, hypotheses and numbering; use within their hypotheses | **VALID** (exact) |
| 7 | **Sharpness of the exponent $\pi$** (§4 Step 4) | **VALID** |
| 8 | **Blind Theorem A** (`blind_reconstruction` §3): for intervals, $C'\le e^{\pi T}$ and $C\le2e^{\pi T}+\frac32$, for all $a,b>0$ | **VALID** |
| 9 | **Blind Lemma R and Theorem D** (§6): exponent $\frac{\pi^2}2(1+2\delta)$, and $C\le16.2\,e^{2\pi T}$ | **VALID** (superseded by item 1) |
| 10 | **Literature and novelty**, `constructor_A2` §10 (R11, R12) | **VALID WITH FIXES** (fix F1 in §6) |

No item is INVALID, and none of the proofs has a mathematical gap. Fixes F2 and F3 are cosmetic or for clarity only. Fix F1 corrects a factual error in the literature section: Reznikov 2010 already gives the sharp two-interval asymptotics, with exponent $\pi$. This lowers the novelty of AB1 (§5), but not that of AB3′.

---

## 1. Tikhonov–Yuditskii (TY): statements, and how they are used

Statements as verified in `remez11.tex`:

| | TY Theorem 1.1 (label `original`) | TY Theorem 1.2 (label `thmain`, "our main result") |
|---|---|---|
| objects | $Q\in\mathfrak N_n$: $\sum_{\lvert k\rvert\le n}c_ke^{ikx}$ with $c_k\in\mathbb C$ (lines 186–187), $n\in\mathbb N$ | an algebraic polynomial $P_n(\zeta)=\sum_{k\le n}A_k\zeta^k$ of degree $n$ in $\zeta=e^{iz}$ (Problem B; complex $A_k$) |
| set and measure | $\{x\in[0,2\pi):\lvert Q\rvert\le1\}$, with Lebesgue measure (total $2\pi$) | $E\subset\mathbb T$ measurable (Problem B), with arc length (total $2\pi$) |
| hypothesis | (1.1): $\lvert\{\lvert Q\rvert\le1\}\rvert\ge2\pi-s$, $0<s<2\pi$ | $\lvert P_n\rvert\le1$ on $E$, $\lvert E\rvert\ge2\pi-s$, $0<s<2\pi$ |
| conclusion | (1.4): $\lVert Q\rVert_{C[0,2\pi)}\le\mathfrak T_{2n}(\sec\frac s4)$ | (1.5): $\sup_{\mathbb T}\lvert P_n\rvert\le\mathfrak T_n(\sec\frac s4)$; equality case (1.6) |

The quotes in `constructor_A2` §2 match this source. A few further facts were checked in the source:

- **Theorem 1.1 is a corollary of Theorem 1.2.** TY deduce it on lines 293–306: $Q(x)e^{inx}=P_{2n}(e^{ix})$ has degree at most $2n$. A polynomial of lower degree is covered by the monotonicity of $k\mapsto\mathfrak T_k(x)$ for $x\ge1$ (Lemma 1(a)).
- **No entire functions in the statements.** Neither statement involves entire functions on $\mathbb R$ or exponential type. The entire functions inside TY's proof are comb-domain conformal maps (Problems C and D).
- **Measurable sets.** TY's proof treats closed $E$ (Problem C). The reduction from measurable $E$ is trivial: the closed set $\{|P|\le1\}$ contains $E$.
- **Consistency for small $s$.** $\mathfrak T_{2n}(\sec\frac s4)=1+\frac{n^2s^2}8+O(s^4)$, in agreement with the Nursultanov–Tikhonov asymptotics that TY quote (lines 233–236).
- **Degree 1 by hand** (Theorem 1.2 with $n=1$, for all polynomials). Write $P=A(1+\rho\zeta)$ with $\rho\ge0$.
  - $\{|P|\le1\}$ is the arc $\{\cos\theta\le\frac{|A|^{-2}-1-\rho^2}{2\rho}\}$, centred at $\theta=\pi$.
  - Its measure is $\ge2\pi-s$ if and only if $|A|^2\le(1+\rho^2+2\rho\cos\frac s2)^{-1}$.
  - Hence $\sup|P|^2\le\max_\rho\frac{(1+\rho)^2}{1+\rho^2+2\rho\cos(s/2)}=\frac2{1+\cos(s/2)}=\sec^2\frac s4$, attained at $\rho=1$.
  - This is $\mathfrak T_1(\sec\frac s4)^2$, as claimed.

**Use in Lemma 2 (route B).** TY 1.1 is applied only to a genuine trigonometric polynomial, never to $\hat f$ itself.

- $Q(\theta)=G(P\theta/2\pi)$, where $G$ is the $P$-periodization of $\Phi=\hat f\kappa_\varepsilon$.
- Its coefficients are $c_m=P^{-1}h(-m/P)$ with $h=f*\tau_\varepsilon$. They vanish for $|m|>N=\lfloor(a+\varepsilon)P\rfloor$, since $\operatorname{supp}h\subset[-a-\varepsilon,a+\varepsilon]$.
- The coefficient formula uses Fubini, valid because $\|\Phi\|_1<\infty$. The identification $G=\sum c_me^{2\pi im\lambda/P}$ uses uniqueness of Fourier coefficients for continuous functions.
- **Measure.** $\theta=2\pi\lambda/P$ gives $d\theta=\frac{2\pi}Pd\lambda$. So $|B|\le\frac{2\pi}P|U\cap[-\frac P2,\frac P2)|\le s=\frac{2\pi|U|}P$, and $0<s<2\pi$ because $0<|U|<P$.
- Parts of $U$ outside the window $[-P/2,P/2)$ play no role: only the window is mapped to the circle.

**Use in Theorem 4 (route A).** TY 1.2 is applied to $P(\zeta)=\sum_{j<n}\hat g_{m_0+j}\zeta^j$.

- $P$ has degree $d\le n-1$. Degree $0$ is trivial, and $d<n-1$ is handled by Lemma 1(a).
- The set is the image of $\mathcal Z'$ under $t\mapsto e^{2\pi it}$. It is measurable, since $\mathcal Z=\{g=0\}$ and $p$ is continuous. Its arc length is $2\pi|\mathcal Z'|\ge2\pi(1-\beta)$, so $s=2\pi\beta\in(0,2\pi)$.
- This use is legitimate only because $\mathcal M=\{m:m\varepsilon v\in\Sigma\}$ is a block of consecutive integers, which requires $\Sigma$ to be an interval. `constructor_A2` §5 says so.

The journal pagination (Constr. Approx. 52 (2020) 233–246) and the typeset journal version were not compared [not checked]. The constructor marks this the same way.

---

## 2. The reductions, re-derived

### 2.1 Two-projection (angle) formulas

Put $P=P_E$ and $Q=P_{\hat\Sigma}$ (orthogonal projections), and $\gamma=\|PQ\|=\|QP\|$.

- **$C'$.** $C'=\sup_{f\in\operatorname{ran}P,\|f\|=1}\frac{\|Qf\|^2}{1-\|Qf\|^2}=\frac{\gamma^2}{1-\gamma^2}$, because $t\mapsto t/(1-t)$ is increasing. This is the draft's $C'=\operatorname{ctg}^2\alpha$ (line 1884).
- **$C\le1/(1-\gamma)$.** For a unit $f$, put $x=Pf$, $y=Qf$ and $s=\|x\|^2+\|y\|^2$.
  - Then $s=\operatorname{Re}\langle f,x+y\rangle\le\|x+y\|$.
  - Also $\|x+y\|^2=s+2\operatorname{Re}\langle x,y\rangle\le s+2\gamma\|x\|\|y\|\le(1+\gamma)s$, so $s\le1+\gamma$.
  - Hence $D(f)=2-s\ge1-\gamma$.
  - Only this direction is needed for upper bounds. The draft states equality (line 1885).
- **$C$ in terms of $C'$.** $\frac1{1-\gamma}=(1+\gamma)(1+C')=1+C'+\sqrt{C'(1+C')}\le2C'+\frac32$, using $\gamma=\sqrt{C'/(1+C')}$ and $\sqrt{C'(C'+1)}\le C'+\frac12$. This is the draft's line 1966.
- **Numerics** (`thm3_chain.py`). I took 300 random pairs of complex subspaces of $\mathbb C^n$, $4\le n\le29$, and computed $C=1/\lambda_{\min}(2I-P-Q)$ and $C'$ (as a generalized eigenvalue) directly. Both formulas hold to a relative error of $3.7\times10^{-13}$, and $C\le2C'+\frac32$ held every time.

### 2.2 Theorem 3 (route B): the chain of constants

Take $E=[-a,a]$, $2a=|E|$, and $0\ne f\in L^2(E)$. Then $F=\hat f$ is entire of exponential type $\sigma=2\pi a=\pi|E|$.

1. Put $\tau=\int_{\mathbb R\setminus\Sigma}|F|^2$. Then $\tau>0$: otherwise $F$ vanishes on a set of infinite measure, hence has uncountably many real zeros, so $F\equiv0$.
2. Put $\lambda_*=\tau/(\delta|\Sigma|)$ and $A=\{\lambda\notin\Sigma:|F|^2>\lambda_*\}$. $A$ is measurable since $F$ is continuous, and $|A|\le\tau/\lambda_*=\delta|\Sigma|$.
3. Put $U=\Sigma\cup A$. Then $|U|\le(1+\delta)|\Sigma|$, and $|F|^2\le\lambda_*$ at every point off $U$.
4. Lemma 2 applied to $f/\sqrt{\lambda_*}$ gives $\sup|F|^2\le\lambda_*\cosh^2(\pi a|U|)\le\lambda_*\cosh^2(\frac\pi2(1+\delta)T)$.
5. Hence $\int_\Sigma|F|^2\le|\Sigma|\sup|F|^2\le\delta^{-1}\cosh^2(\frac\pi2(1+\delta)T)\,\tau$.
6. **Constants.**
   - $\delta=1/(\pi T)$ gives $\delta^{-1}e^{\pi T+1}=e\pi Te^{\pi T}$.
   - $\delta=\eta/\pi$ gives $C'\le\frac\pi\eta e^{(\pi+\eta)T}$ and $C\le\frac{2\pi}\eta e^{(\pi+\eta)T}+\frac32\le(\frac{2\pi}\eta+\frac32)e^{(\pi+\eta)T}$.
   - $C'<\infty$ forces $\gamma<1$, so 2.1 applies. Amrein–Berthier is not needed, as the file says.
7. **Trivial cases.** If $|E|=0$ or $|\Sigma|=0$, then $C'=0$ and $C\le1$.

Every inequality checks. Each of the inner steps 2–5 was also tested numerically on near-extremal functions (§4.5).

### 2.3 Theorem 4 (route A): the chain of constants

Every step was re-derived.

- **Fourier coefficients.** $\hat g_m=\sqrt{\varepsilon v}\,\hat f(m\varepsilon v)$, by Fubini, with $f\in L^1$.
- **Zero set.** $|\mathcal Z|\ge1-\varepsilon v|E|\ge1-(1+\delta)a$.
- **Frequency block.** $\mathcal M$ is a block of consecutive integers containing $0$, with $n\le\ell/(\varepsilon v)+1\le T/a+1$.
- **Averaging constant** $D_\delta=(1+\delta)(1+2\delta)/\delta$.
  - Substitute $u=m\varepsilon v$, then apply Tonelli.
  - $\#J(u)\le\frac{u\delta}{(1+\delta)\varepsilon}+1$, and $m^{-2}\le(\frac{(1+\delta)\varepsilon}u)^2$ on $J(u)$.
  - So the kernel is $\le\delta(1+\delta)+(1+\delta)^2\frac\varepsilon u\le(1+\delta)(1+2\delta)$ for $u\ge\varepsilon$, and $J(u)=\emptyset$ for $u<\varepsilon$.
  - The terms with $m\le-1$ give $\int_{-\infty}^0h$, so there is no factor $2$.
- **Choice of $v$.** By Markov, $X\le2D_\delta\tau$ with probability $\ge\frac12$. Also $\sum_m|\hat g_m|^2<\infty$ almost surely, by the second application of the averaging bound. So a good $v$ exists.
- **Large set where $p$ is small.** By Chebyshev with $K=1/(\delta a)$, $|\mathcal Z\setminus\mathcal Z'|\le X/(KX)=\delta a$. Hence $|\mathcal Z'|\ge1-\beta>0$.
- **TY 1.2 and the Chebyshev bound.** TY 1.2 gives $\sup|p|\le\mathfrak T_{n-1}(\sec\frac{\pi\beta}2)\sqrt{KX}$. Lemma 1(c) with $u=\frac{\pi\beta}2$ gives $\mathfrak T_{n-1}^2\le\exp(\pi(n-1)\beta\sec\frac{\pi\beta}2)$. Finally, $(n-1)\beta\le(1+2\delta)T$.
- **Conclusion.**
  - $\varepsilon|\hat f(0)|^2\le|\hat g_0|^2=|\int_0^1p|^2\le\sup|p|^2$.
  - $K/\varepsilon=|E|/(\delta a^2)$ and $|E|=T/\ell$.
  - Hence $|\hat f(y)|^2\le\Theta\tau/\ell$ for every $y\in\Sigma$, where $\Theta=\frac{2(1+\delta)(1+2\delta)}{\delta^2}\frac T{a^2}\exp\big(\pi(1+2\delta)\sec(\frac\pi2(1+2\delta)a)T\big)$.
  - Integrating over $\Sigma$ gives $C'\le\Theta$.
- **Corollary 4a.**
  - $\pi(1+\frac\eta{4\pi})(1+\frac\eta{8\pi})=\pi+\frac{3\eta}8+\frac{\eta^2}{32\pi}\le\pi+\frac\eta2$ for $\eta\le4\pi$.
  - $T\le\frac2{e\eta}e^{\eta T/2}$.
  - $a\asymp\sqrt\eta$, hence $A_\eta\asymp\eta^{-4}$.

This is the skeleton of the draft (Lemma 2.1, Proposition 2.2 and Theorem 2.2; lines 1703–2063), with the Turán lemma replaced by TY 1.2.

### 2.4 Normalizations

- **Type.** In Nazarov's normalization, $\operatorname{supp}f\subset[-a,a]$ gives $F$ type $\sigma=2\pi a=\pi|E|$. The constant of Corollary 2a is $\cosh(\sigma|U|/2)=\cosh(\frac\pi2|E||U|)$, whose square is $\le e^{\pi|E||U|}\le e^{\pi(1+\delta)T}$.
- **Route B (circle to line).** $\lambda=P\theta/2\pi$, the degree is $N\approx(a+\varepsilon)P$, and $s=2\pi|U|/P$. TY's exponent is $2N\cdot\frac s4\to\pi a|U|$.
- **Limit of TY's extremal.** I re-derived this independently.
  - $w_P(\lambda)=\sec\frac{\pi r}P\cos\frac{\pi\lambda}P-1=\frac{\pi^2}{2P^2}(r^2-\lambda^2)+O(P^{-4})$.
  - $2N\sqrt{2|w_P|}\to2\pi a\sqrt{|r^2-\lambda^2|}$.
  - So $\mathfrak T_{2N}(1+w_P)\to\cos(2\pi a\sqrt{\lambda^2-r^2})$, the extremal of Corollary 2a. There is no change of scale (`constructor_A2` §6.2).
- **Route A.** $t\mapsto e^{2\pi it}$ multiplies measure by $2\pi$, so $s=2\pi\beta$ and $\frac s4=\frac{\pi\beta}2$. The exponent of $\sup|p|^2$ is $2(n-1)\cdot\frac{\pi\beta}2\le\pi(1+2\delta)T$.
- **Angular normalization; independent check.** Reznikov uses the angular, unitary transform $\frac1{\sqrt{2\pi}}\int f(t)e^{i\xi t}dt$, with $E=[-R,R]$ and spectrum $[-\sigma,\sigma]$.
  - Here $|E|=2R$ and $|\Sigma|=\sigma/\pi$, so $\pi T=2R\sigma$. His leading factor $e^{2R\sigma}$ (Theorem 2.1(8)) is exactly $e^{\pi T}$.
  - His prefactor $\frac1{4\sqrt{\pi R\sigma}}$ equals $\frac1{2\pi\sqrt{2T}}$, matching the Fuchs asymptotics quoted in `NOTE.md` and in Remark 4.3.
  - My 40-digit computation gives $C'e^{-\pi T}\cdot2\pi\sqrt{2T}=1.0295,\,1.0243,\,1.0180,\,1.0143$ at $T=10,12,16,20$. This tends to 1, roughly like $1+0.29/T$.
  - So the normalization that produces "exponent $\pi$" agrees with a published sharp asymptotic in another normalization.

### 2.5 The symmetric case

Let $\mathcal F$ be the unitary Fourier transform and $Rf(x)=f(-x)$.

- $\mathcal F^2=R$, and $\mathcal F^{-1}M_{\mathbf 1_S}\mathcal F=P_{\hat S}$ by definition. Hence
$$\mathcal FP_E\mathcal F^{-1}=\mathcal F^{-1}(RP_ER)\mathcal F=\mathcal F^{-1}M_{\mathbf 1_{-E}}\mathcal F=P_{\widehat{-E}},\qquad\mathcal FP_{\hat\Sigma}\mathcal F^{-1}=M_{\mathbf 1_\Sigma}.$$
- So $\gamma(E,\Sigma)=\|P_{\widehat{-E}}M_{\mathbf 1_\Sigma}\|=\|M_{\mathbf 1_\Sigma}P_{\widehat{-E}}\|=\gamma(\Sigma,-E)$, and $T$ is unchanged.
- By 2.1, $C'(E,\Sigma)=C'(\Sigma,-E)$ and $C(E,\Sigma)=C(\Sigma,-E)$. Note that $C'$ is defined asymmetrically, so the symmetry has to pass through $\gamma$, as the file does.
- Theorem 3 Step 2 (frequency interval, reduced to a time interval) and the last sentence of Theorem 4 (time interval, reduced to a frequency interval) are therefore correct.
- **Numerics.** I computed $\gamma^2$ both directly (time set $E$, frequency set $\Sigma$) and dually (time set $\Sigma$, frequency set $-E$). The two agree to $\le1.2\times10^{-14}$ in all 71 configurations of §4.3–4.4. These cover both situations: $E$ a union with $\Sigma$ an interval, and $E$ an interval with $\Sigma$ a union.

---

## 3. Line-by-line notes (no errors found)

**Lemma 2.**

- Step 0: translation, modification of $U$ by a null set, and the case $|U|=0$ are all correct.
- Step 1.
  - $0\le\kappa_\varepsilon\le\min\{1,(\pi\varepsilon\lambda)^{-2}\}$.
  - $h$ is Lipschitz with constant $\|f\|_1/\varepsilon^2$, and $\operatorname{supp}h\subset[-a-\varepsilon,a+\varepsilon]$.
  - Pointwise Fourier inversion holds because $h,\hat h\in L^1$ and both sides are continuous.
- Step 2.
  - For $|\lambda|\le P/2$ and $j\ne0$, $|\lambda+jP|\ge|j|P/2$.
  - $\sum_{j\ne0}\frac4{\pi^2j^2}=\frac43$, so $\eta_P=\frac{4\|f\|_1}{3\varepsilon^2P^2}$.
  - $N\ge1$ because $P>1/a$.
- Step 3: the hypotheses of TY 1.1 hold (§1).
- Step 4: $2N\frac s4\le\pi(a+\varepsilon)|U|$, and $\mathfrak T_k(\sec u)\le\cosh(ku\sec u)$ because $\operatorname{arccosh}\sec u=\int_0^u\sec\le u\sec u$.
- Step 5: the limits are taken in the right order: first $P\to\infty$ with $\lambda_0$ fixed, then $\varepsilon\to0$.

**Remark 3.1 (sharpness).**

- Rudin's Theorem 19.3 applies: $\Psi$ is entire, $|\Psi(z)|\le4e^{\sigma r}e^{2\pi a|z|}$, and $\Psi\in L^2(\mathbb R)$.
- The substitution $h(x)=2\pi\phi(-2\pi x)\mathbf 1_{[-a,a]}(x)$ is correct, and $\Psi(0)=\cosh(2\pi(a-\varepsilon)r)$.
- Cosmetic: $|\frac{\sin w}w|\le e^{|\operatorname{Im}w|}$, so $|\kappa_\varepsilon(z)|\le e^{2\pi\varepsilon|\operatorname{Im}z|}$. The factor $4$ can be $1$ (fix F2).

**Corollary 2a.**

- In the proof, $F\kappa_\varepsilon=\hat h$ with $\operatorname{supp}h\subset[-a',a']$, where $a'=\frac{\sigma+\eta}{2\pi}+\varepsilon$, and $h\in L^2$ with compact support, hence in $L^1$. Then $\pi a'|U|\to\sigma|U|/2$.
- Equality case: $\cos(\sigma\sqrt{z^2-r^2})$ is entire of type $\sigma$. It is $\le1$ in modulus off $(-r,r)$, equals $1$ at $\pm r$, and equals $\cosh\sigma r$ at $0$.

**Theorem 3** is as in 2.2. **Theorem 4** is as in 2.3. In Theorem 4 Step 5, the case $X=0$ is handled correctly: $p=-q=0$ a.e. on $\mathcal Z$, and $|\mathcal Z|>0$.

**Blind Theorem A.**

- **$\operatorname{Re}r>|\operatorname{Im}z|$.** The case analysis is correct: $p\le y$ leads to a contradiction both when $x=0$ and when $x\ne0$.
- **Hardy spaces.** $Fe^{i\sigma z}=\int_0^{2a}f(a-s)e^{2\pi izs}ds\in H^2(\mathbb C_+)$, and the factor $|e^{-\sigma(r+iz)}|<1$ keeps $G\in H^2(\mathbb C_+)$; likewise in $\mathbb C_-$. The continuous boundary values coincide with the $H^2$ boundary values.
- **Cauchy integral.** On $\mathbb C_+$, the Cauchy integral of $g_+$ is $G$ and that of $g_-$ is $0$. On $\mathbb C_-$, they are $0$ and $-G$. So $\frac1{2\pi i}\int\frac{\phi}{t-z}=G$ off $\mathbb R$, and on $\Omega$ by analytic continuation, because $\phi=0$ on $(-b,b)$.
- **Hilbert transform.** $G(x)=\frac i2H\phi(x)$ with $H\phi=\frac1\pi\mathrm{p.v.}\int\frac{\phi(t)}{x-t}dt$, and $\|H\|=1$. Hence $\int_{-b}^b|G|^2\le\frac14\|\phi\|^2\le\int_{|t|>b}|F|^2$.
- **Conclusion.** $2\sigma b=4\pi ab=\pi T$. Monotonicity of $C'\mapsto1+C'+\sqrt{C'(C'+1)}$ gives $C\le2e^{\pi T}+\frac32$ for all $a,b>0$. For $T\ge4/\pi$, $2+\frac32e^{-4}=2.0275$.

**Blind Lemma R.**

- **Bathtub step.** $\int_{K\cap(x,\infty)}(t-x)^{-2}dt\ge1/L_+$; then AM–HM.
- **$V$ is superharmonic.**
  - $V=|y|+\gamma\omega_U$ is continuous on $\Omega$ and harmonic off $\mathbb R$.
  - At $x_0\in U$, the function $\phi$ is odd in $y$ with $\partial_y\phi(x_0)=1-\gamma g(x_0)<0$. The circle mean of $V-\gamma$ is $\frac{2b_1}\pi r+O(r^3)<0$.
  - So the local super-mean-value property holds.
- **Maximum principle.**
  - $u=\log|F|-\log m-\sigma V$ is bounded above, because $V\ge|y|$ and $|F|\le\|f\|_1e^{\sigma|y|}$.
  - $\limsup u\le0$ on $K$.
  - $\Omega=\mathbb C\setminus K$ is connected, because $U\ne\emptyset$. Its extended boundary $K\cup\{\infty\}$ is non-polar.
  - So the extended maximum principle (Ransford, Theorem 3.6.9) applies.

**Blind Theorem D.**

- Outer regularity gives an open $U$ with $|U|\le(1+2\delta)|\Sigma|$, and $\frac\pi2\sigma|U|\le\frac{\pi^2}2(1+2\delta)T$.
- With $\delta_*=\frac2\pi-\frac12$: $(1+2\delta_*)\frac{\pi^2}2=2\pi$, and $2/\delta_*+\frac32=16.139$.

---

## 4. Numerics (evidence only)

### 4.1 Method

- **Nyström discretization** of $P_EP_{\hat\Sigma}P_E$ on $L^2(E)$ (`tfl.py`).
  - Gauss–Legendre nodes on each component of the time set, and the matrix $\sqrt w\,K\,\sqrt w$.
  - Kernel $K(x,y)=k_\Sigma(x-y)$, with $k_\Sigma(u)=\sum_{[\alpha,\beta]\subset\Sigma}\frac{e^{2\pi i\beta u}-e^{2\pi i\alpha u}}{2\pi iu}$.
  - The top eigenvalue is $\gamma^2$. Then $C'=\gamma^2/(1-\gamma^2)$ and $C=1/(1-\gamma)$.
- **Checks.**
  - Convergence, for E1–E6 of §4.3: rerun with $1.6\times$ the nodes. The change in $\gamma^2$ is $\le1.1\times10^{-14}$.
  - Duality, for every configuration of §4.3–4.4: the dual computation (time set $\Sigma$, frequency set $-E$) agrees to $\le1.2\times10^{-14}$.
- **Intervals** were also computed with 40 digits (`intervals_mp.py`): even-mode reduction on $[0,1]$, 48 versus 96 nodes, relative change in $1-\lambda_0$ at most $3.4\times10^{-15}$.
- **Bounds used in the ratios.** In every table, a ratio $\le1$ means the inequality holds.
  - $B_3(T)=\min_{\delta>0}\delta^{-1}\cosh^2(\frac\pi2(1+\delta)T)$ is Theorem 3, optimized over $\delta$.
  - $B_4(T)$ is Theorem 4, optimized over $\delta\in(0,1]$ and $a$.
  - $B_D(T)=\min_{0<\delta\le1}\delta^{-1}e^{\frac{\pi^2}2(1+2\delta)T}$ is Theorem D.

### 4.2 Intervals, $E=[-a,a]$, $\Sigma=[-b,b]$, $T=4ab$ (40 digits)

| $T$ | $1-\lambda_0$ | $C'e^{-\pi T}$ (Thm A: $\le1$) | $C/(2e^{\pi T}+\frac32)$ | $C'/B_3$ | $C\cdot5\pi Te^{-\pi T}$ (AB1: $\ge1$) | $C\cdot18Te^{-\pi T}$ (Thm B: $\ge1$) |
|---|---|---|---|---|---|---|
| 0.01 | 0.99000027 | 0.0098 | 0.312 | 0.282 | – | – |
| 0.1 | 0.90027347 | 0.0809 | 0.345 | 0.255 | – | – |
| 0.5 | 0.53220894 | 0.1827 | 0.285 | 0.149 | – | – |
| 1 | 0.21663121 | 0.1563 | 0.182 | 0.0710 | – | – |
| $4/\pi$ | 0.11944008 | 0.1350 | 0.147 | 0.0490 | 5.94 | 6.81 |
| 2 | $1.8953722\times10^{-2}$ | 0.0967 | 0.0979 | 0.0226 | 6.16 | 7.06 |
| 4 | $5.7246646\times10^{-5}$ | 0.0609 | 0.0609 | $7.1\times10^{-3}$ | 7.66 | 8.77 |
| 8 | $2.9460809\times10^{-10}$ | 0.0413 | 0.0413 | $2.4\times10^{-3}$ | 10.4 | 11.9 |
| 12 | $1.274453\times10^{-15}$ | 0.0333 | 0.0333 | $1.3\times10^{-3}$ | 12.5 | 14.4 |
| 20 | $2.0207288\times10^{-26}$ | 0.0255 | 0.0255 | $6.0\times10^{-4}$ | 16.0 | 18.4 |

- Theorem A, the bound $C\le2e^{\pi T}+\frac32$ and Theorem 3 hold everywhere on this grid. AB1 and Theorem B also hold on the grid $T\in[4/\pi,20]$.
- The largest values of $C'e^{-\pi T}$ and $C'/B_3$ are $0.183$ (near $T=0.5$) and $0.285$ (as $T\to0$).
- Theorem B was not audited here; only its numerical check is reported.

### 4.3 $E$ a union of intervals with $|E|=1$, $\Sigma=[-T/2,T/2]$; $T\in\{0.25,0.5,1,2,3,4,6,8\}$

| $E$ (then centred) | $C'$ at $T=1$ | $T=2$ | $T=4$ | $T=8$ | max $C'/B_3$ | max $C/(2B_3+\frac32)$ | max $C'/B_4$ | max $C'/B_D$ |
|---|---|---|---|---|---|---|---|---|
| E1 $[0,1]$ (interval) | 3.616 | 51.76 | $1.747\times10^4$ | $3.394\times10^9$ | 0.212 | 0.434 | $4.8\times10^{-4}$ | 0.0141 |
| E2 $[0,.5]\cup[.6,1.1]$ | 2.658 | 4.715 | 112.4 | $1.504\times10^5$ | 0.211 | 0.433 | $4.8\times10^{-4}$ | 0.0140 |
| E3 $[0,.5]\cup[2,2.5]$ | 0.903 | 3.781 | 57.36 | $2.217\times10^4$ | 0.167 | 0.399 | $3.8\times10^{-4}$ | 0.0111 |
| E4 $\bigcup_{k=0}^3[k,k+.25]$ | 0.3333 | 0.905 | 3.797 | 58.00 | 0.160 | 0.394 | $3.7\times10^{-4}$ | 0.0107 |
| E5 10-tooth comb $\bigcup_{k=0}^9[.2k,.2k+.1]$ | 0.965 | 0.9999 | 1.0000 | 4.504 | 0.199 | 0.424 | $4.5\times10^{-4}$ | 0.0133 |
| E6 $[0,.9]\cup[5,5.1]$ | 2.782 | 29.91 | 5304 | $2.917\times10^8$ | 0.186 | 0.414 | $4.2\times10^{-4}$ | 0.0124 |
| E7 $[0,.3]\cup[.31,.62]\cup[.7,1.09]$ | 2.805 | 7.078 | 53.68 | $1.070\times10^4$ | 0.211 | 0.433 | $4.8\times10^{-4}$ | 0.0141 |

- Every ratio is $<1$, and every maximum is attained at the smallest $T$ tested. At $T=8$, $C'/B_3$ ranges from $2.4\times10^{-3}$ (interval) down to $3\times10^{-12}$ (comb).
- At each fixed $T$, the interval has the largest $C'$ of these sets. This agrees with the expectation that intervals are extremal, which would give the sharp form; that is not claimed anywhere.
- **Cross-check of the discretization against Reznikov's Theorem 2.3.** That theorem says a periodic sampling set of density $\rho$ has sampling constant exactly $1/\rho$ when the band limit $b$ is at most half the inverse period.
  - By Remark 4.1 of `constructor_A2`, $1+C'$ is the sampling constant of $\mathbb R\setminus E$.
  - $\mathbb R\setminus E$ contains the complement of the periodic extension of the comb. So $1+C'\le1/\rho$, nearly attained by functions concentrated inside the comb's hull.
  - For E5 (period $0.2$, $\rho=\frac12$, $b<2.5$), this predicts $C'\le1$, nearly attained. The computed values are $C'=0.99993,\,1.0000,\,1.0000$ at $T=2,3,4$ ($b=1,1.5,2$). At $T=6$ ($b=3$, beyond the threshold) the value jumps to $4.30$.
  - For E4 (period $1$, $\rho=\frac34$, $b\le\frac12$), it predicts $C'\le\frac13$. The computed value is $0.33333$ at $T=1$ ($b=\frac12$).

### 4.4 $E=[-\frac12,\frac12]$ with $\Sigma$ a union (the symmetric situation); $T\in\{0.5,1,2,4,6\}$

The three shapes of $\Sigma$:

- two halves with a gap of one third of the hull;
- two unequal pieces far apart;
- a 5-piece comb.

All ratios are $<1$: $\max C'/B_3=0.115$, $\max C/(2B_3+\frac32)=0.207$, $\max C'/B_4=9.4\times10^{-5}$ and $\max C'/B_D=4.3\times10^{-3}$. The direct and dual values of $\gamma^2$ agree to $\le7.2\times10^{-15}$.

### 4.5 The inner steps of Theorem 3 on near-extremal functions (`thm3_chain.py`)

**Setup.**

- $E=[-\frac12,\frac12]$; $f$ is the top eigenfunction of $P_EP_{\hat\Sigma}P_E$.
- $\Sigma$ is two halves, a 3-piece comb, or an interval, with $T\in\{1,2,4\}$ and $\delta\in\{0.1,0.5,2\}$: 27 cases.
- $F$ is evaluated through the eigen-equation $F(\lambda)=\mu^{-1}\int_\Sigma F(\xi)\operatorname{sinc}(\lambda-\xi)d\xi$.
- The window is chosen from the tail bound $|F(\lambda)|\le\frac{\mu^{-1}\int_\Sigma|F|}{\pi(|\lambda|-\max|\Sigma|)}$, so that $|F|^2<\lambda_*$ outside it.
- Plancherel check: $|\int_\Sigma|F|^2-\mu|\le1.3\times10^{-14}$.

**Results.** All three ratios are $\le1$:

- $\max|A|/(\delta|\Sigma|)=0.667$ (Chebyshev step);
- $\max\sup|F|^2/(\lambda_*\cosh^2(\pi a|U|))=0.370$ (the Lemma 2 step, with the actual exceptional set $U=\Sigma\cup A$);
- $\max\int_\Sigma|F|^2/(\delta^{-1}\cosh^2(\frac\pi2(1+\delta)T)\tau)=0.064$.

**Warning for future numerical checks.** My first attempt computed $F$ by direct quadrature on $E$ (120 nodes) for $|\lambda|$ up to 400. Aliasing in the tail then produced spurious "violations" of Chebyshev's inequality, with $|A|/(\delta|\Sigma|)$ up to $10^3$. Since Chebyshev's inequality cannot fail, that was a numerical artifact, and it disappears with the eigen-equation evaluation above. It says nothing about the proofs.

### 4.6 Adversarial tests of TY and of Lemma 2 (`ty_light.py`, `ty_refine.py`)

**Method.** Nelder–Mead maximization of (actual ratio)/(bound) over complex coefficients, on a grid of 4096 points. Half of the starts for TY 1.1 are perturbations of TY's extremal.

| test | $n$ (or $u$) | $s=0.5$ | $s=2$ | $s=4$ |
|---|---|---|---|---|
| TY 1.1, max $R/\mathfrak T_{2n}(\sec\frac s4)$ | 1 | 1.00001 | 1.00014 | 1.00057 |
| | 2 | 0.99980 | 0.99413 | 0.79042 |
| | 3 | 0.99899 | 0.95522 | 0.14048 |
| TY 1.2, max $R/\mathfrak T_n(\sec\frac s4)$ | 1 | 1.00000 | 1.00004 | 1.00024 |
| | 3 | 0.99988 | 0.99968 | 0.99545 |
| | 5 | 0.99487 | 0.90948 | 0.16723 |
| Lemma 2, $a=\frac12$, max $(\sup\lvert F\rvert/m)/\cosh(\pi au)$ | $u=0.5,\,1,\,2$ | 0.92905 | 0.81374 | 0.75747 |

How to read the table:

- **Values slightly above 1 are grid artifacts.** The sublevel measure is counted in cells of width $2\pi/4096$, and the optimizer exploits that.
  - TY's exact extremal for 1.2 with $n=1$, which attains equality in the continuum, itself reads $1.00004$ and $1.00024$ on this grid at $s=2$ and $4$.
  - For a degree-1 polynomial, the measure error is at most about 4 cells, which allows relative excesses up to about $5\times10^{-3}$.
- **Fine-grid re-measurement** (`ty_refine.py`). For the three cells above 1, I re-measured the optimizer's coarse-grid optima on a grid of $2^{20}$ points. They read $0.999968$, $0.999597$ and $0.999999$ (TY 1.1 with $n=1$, $s=2$ and $s=4$; TY 1.2 with $n=1$, $s=4$).
  - After further polishing on a $2^{18}$ grid, the values on the $2^{20}$ grid are $0.999994$, $0.999982$ and $1.000000$. The last is the equality case.
  - So no violation survives refinement.
- **Weak optimizer at higher degree.** Nelder–Mead fails to reach the extremal for higher degree and large $s$ (the entries $0.14$ and $0.17$). Those entries carry no information beyond "no violation found".
- **Lemma 2 family.** $f$ is a Legendre combination of degree $\le12$ on $[-\frac12,\frac12]$, and $m$ is chosen so that $|\{|F|>m\}\cap[-60,60]|=u$. Ignoring the tail beyond $60$ biases the ratio upward, so this is conservative.

---

## 5. Novelty and folklore

### 5.1 AB1 (two intervals; context only, not under audit here)

**The source** (A. Reznikov, C. R. Math. Acad. Sci. Paris 348 (2010) 141–144) [source-checked, full text].

- For $S=\mathbb R\setminus[-R,R]$ and $E_\sigma=\{f\in L^2:\operatorname{spec}f\subset[-\sigma,\sigma]\}$, Theorem 2.1 gives the sharp constant in $\int_{\mathbb R}|f|^2\le C(R,\sigma)\int_S|f|^2$:
  - (7): $C\sim1+\frac{2R\sigma}\pi$ as $R\sigma\to0$;
  - (8): $C(R,\sigma)=\frac{e^{2R\sigma}}{4\sqrt{\pi R\sigma}}\big(1+O(\frac1{R\sigma})\big)$ as $R\sigma\to\infty$.
- The proof is only sketched. It reduces to the top eigenvalue of the finite Fourier transform, i.e. to prolate spheroidal functions, with the asymptotics taken from Komarov–Ponomarev–Slavyanov (1976).

**Translation to this project.**

- $C(R,\sigma)=\frac1{1-\gamma^2}=1+C'$ for $E=[-R,R]$ and $\Sigma=[-\frac\sigma{2\pi},\frac\sigma{2\pi}]$, with $2R\sigma=\pi T$.
- Hence $C'\sim\frac{e^{\pi T}}{2\pi\sqrt{2T}}$ and $C=\frac1{1-\gamma}\sim\frac{e^{\pi T}}{\pi\sqrt{2T}}$, which is exactly the formula in `NOTE.md` (line 23).

**Consequences.**

- The failure of the conjectured $\frac\pi2$ for two intervals follows in two lines from a 2010 theorem in the uncertainty-principle literature. That theorem is itself classical prolate asymptotics (Slepian, Fuchs).
- Reznikov does not mention Nazarov's remark (draft, lines 2064–2078), and I did not find the remark refuted explicitly anywhere.
- AB1's added value is an explicit, non-asymptotic and self-contained lower bound. The blind Theorem A adds a clean non-asymptotic upper bound, $C'\le e^{\pi T}$.
- AB1's folklore risk, already rated high in `audit_hostile.md`, should now be read as "known in equivalent form; the counterexample itself is implicit in the literature".

### 5.2 AB3′ (Theorems 3 and 4)

**Not found** in:

- Reznikov 2010, which treats only an interval complement and periodic sets;
- Kulikov 2026 and Bonami–Jaming–Karoui, which treat two intervals only (as reported in `constructor_A2` §10.2; I re-checked only the Reznikov and Gorbachev items myself);
- Jaming 2007, which has no explicit constants.

**Opinion: new as far as anyone here has found. Folklore risk moderate to high.**

- **Against novelty.**
  - The proof combines three standard moves: a Chebyshev exceptional set, a sharp Remez inequality, and the two-projection formula.
  - The 2026 survey (arXiv:2609.32072, §6.4) applies TY to trigonometric polynomials in exactly this Chebyshev-then-Remez way. I confirmed that quotation in this audit.
  - Lemma 2 is a routine limit transition from TY: smoothing, periodization, Fourier coefficients. This is the kind of polynomial-to-entire-function transfer that is standard in the Ganzburg tradition.
  - An expert on Logvinenko–Sereda constants would very likely see the argument as soon as TY 2020 became available.
- **For novelty.**
  - The sharp exponent $\pi$ for "one interval plus an arbitrary set of finite measure" is not stated in any source searched.
  - Its sampling form (`constructor_A2` Remark 4.1) is a natural strengthening of Reznikov's interval theorem, at the level of the exponent, to complements of arbitrary sets of finite measure. Reznikov 2010 shows the exponent cannot be lowered.
- **Recommendation.** It is worth a proposition or short note credited as "a consequence of TY". It should not be presented as a deep new result.

### 5.3 Lemma 2 and Corollary 2a (the sharp uniform Remez constant $\cosh(\sigma|U|/2)$)

**Opinion: not found; folklore risk high.**

- The 2026 survey's statement, that the uniform Remez problem has been solved only for algebraic and trigonometric polynomials, is consistent with the result being unpublished.
- However, Corollary 2a is the line version of TY's theorem: the worst exceptional set is an interval, transferred to bounded functions of exponential type. The extremal $\cos(\sigma\sqrt{z^2-r^2})$ is classical.
- The same survey, §6.4 [source-checked], computes the limit of TY's constant as $n\to\infty$ with $ns$ fixed. It writes $R(s)=1+\frac{(ns)^2}8+\dots$ and, with $s=\frac1n$, obtains $\|T\|_\infty\le(\cosh\frac12+o(1))\,n\|T\|_1$.
  - In general that limit is $\cosh(ns/2)$.
  - Under the dictionary degree ↔ type and measure ↔ measure, this is exactly the constant $\cosh(\sigma|U|/2)$ of Corollary 2a.
  - So the constant is effectively in print for polynomials in the scaling limit. Only its statement for entire functions on $\mathbb R$ is missing.
- Ganzburg 2000/2001 remains unread (by the constructor and by me), and is the most likely place for a non-sharp version.

### 5.4 Blind Theorems A and D

**Theorem A.**

- It is equivalent to the non-asymptotic eigenvalue bound $\lambda_0(c)\le\frac{e^{2c}}{1+e^{2c}}$, with $c=\frac\pi2T$, i.e. $1-\lambda_0(c)\ge\frac1{1+e^{2c}}$.
- The truth is $1-\lambda_0(c)\sim4\sqrt{\pi c}\,e^{-2c}$, so the bound loses a factor of order $\sqrt c$.
- I did not search the prolate literature for this specific bound. Its novelty is not assessed, and it is minor in any case.

**Theorem D** is superseded. It makes no novelty claim beyond being citation-free.

---

## 6. Fixes (all minor and fully specified)

**F1 (required; literature, `constructor_A2` §10).**

- **§10.2, Reznikov entry.** Replace it by: "Reznikov, C. R. Math. Acad. Sci. Paris 348 (2010) 141–144 [source-checked]. Theorem 2.1(8): for $S=\mathbb R\setminus[-R,R]$ and spectrum in $[-\sigma,\sigma]$, the sharp sampling constant is $\frac{e^{2R\sigma}}{4\sqrt{\pi R\sigma}}(1+O(\frac1{R\sigma}))$. This equals $1+C'$ for two intervals and is $\sim e^{\pi T}/(2\pi\sqrt{2T})$. So the two-interval exponent $\pi$ is published. Theorem 2.3 gives exact constants for periodic sets. Arbitrary sets of finite measure are not treated."
- **Delete the wrong prediction.** Delete the sentence predicting that "such constants are far from $\pi$ in this regime".
- **§10.1, papers tracking the exponent.** In the bullet "The only papers found that track the exponent treat two intervals: Kulikov 2026 and Bonami–Jaming–Karoui", add "and Reznikov 2010 (sharp asymptotics, exponent $\pi$)".
- **§10.3, query log.** The entries for Reznikov 2010 ("abstract only") should be updated to "full text read in `audit_hostile_2.md`".
- **Remark 4.3.** "[conditional on Fuchs 1964 as quoted …]" can be replaced by "Reznikov 2010, Theorem 2.1(8) [source-checked in `audit_hostile_2.md`]".

**F2 (optional, cosmetic; Remark 3.1(i)).** "$|\kappa_\varepsilon(z)|\le4e^{2\pi\varepsilon|z|}$" can be sharpened to "$|\kappa_\varepsilon(z)|\le e^{2\pi\varepsilon|\operatorname{Im}z|}$". Nothing depends on the constant.

**F3 (optional, clarity; §2, "Hypotheses, as they are used here").** Add two facts:

- TY deduce Theorem 1.1 from Theorem 1.2 by applying it to $e^{inx}Q(x)$, which has degree $\le2n$ (arXiv v2, after Problem B).
- TY's proof treats closed sets. The reduction from measurable sets is to the closed sublevel set $\{|P|\le1\}\supset E$.

---

## 7. Recommended ledger updates (for the coordinator; I did not edit `AUDIT.md` or `NOTE.md`)

1. **AB3′.**
   - Change it to: "**audited VALID** (`audit_hostile_2.md`). Two independent proofs: `constructor_A2` Theorem 3 (TY Theorem 1.1, Lemma 2, Chebyshev, and the angle formula) and Theorem 4 (Nazarov's random periodization with TY Theorem 1.2)."
   - "Constants: $C'\le e\pi Te^{\pi T}$, $C\le2e\pi Te^{\pi T}+\frac32$, $A_\eta=\frac{2\pi}\eta+\frac32$, whenever $E$ or $\Sigma$ is an interval. The exponent $\pi$ is sharp."
   - Per ROLES.md, a blind reconstruction of AB3′ is still required before it counts as established.
2. **Lemma 2 and Corollary 2a.** Mark them "audited VALID; novelty unverified, folklore risk high".
3. **Blind Theorem A.** Mark it "audited VALID". The AB1 upper bound can be quoted as $C\le2e^{\pi T}+\frac32$ for all pairs of intervals.
4. **Blind Theorem D.** Mark it "audited VALID; superseded by Theorem 3".
5. **AB2 (novelty of AB1).** Add Reznikov 2010, Theorem 2.1(8), as a published statement equivalent to the two-interval asymptotics (§5.1).

---

## Appendix A. Condensed scripts (full versions in `/tmp/abn_hostile2`)

```python
import numpy as np
from numpy.polynomial.legendre import leggauss

def nodes(iv, n_of_len):                       # Gauss-Legendre on each component
    xs, ws = [], []
    for al, be in iv:
        g, w = leggauss(n_of_len(be - al))
        xs.append(0.5*(be-al)*g + 0.5*(be+al)); ws.append(0.5*(be-al)*w)
    return np.concatenate(xs), np.concatenate(ws)

def kernel(u, freq_iv):                        # k_Sigma(u) = int_Sigma e^{2 pi i lam u} dlam
    K = np.zeros(u.shape, complex); sm = np.abs(u) < 1e-13; us = np.where(sm, 1.0, u)
    for al, be in freq_iv:
        K += np.where(sm, be-al, (np.exp(2j*np.pi*be*us) - np.exp(2j*np.pi*al*us))/(2j*np.pi*us))
    return K

def gamma2(time_iv, freq_iv, scale=1.0):       # top eigenvalue of P_E P_Sigma^ P_E
    fmax = max(max(abs(a), abs(b)) for a, b in freq_iv); flen = sum(b-a for a, b in freq_iv)
    x, w = nodes(time_iv, lambda L: int(scale*(np.pi*fmax*L + 2*np.pi*flen*L + 40)))
    A = np.sqrt(w)[:, None]*kernel(x[:, None]-x[None, :], freq_iv)*np.sqrt(w)[None, :]
    return np.linalg.eigvalsh(0.5*(A + A.conj().T))[-1]

neg = lambda iv: sorted((-b, -a) for a, b in iv)
# direct vs dual:  gamma2(E, S)  ==  gamma2(S, neg(E))   (symmetric case, Sec. 2.5)
# C' = g/(1-g),  C = 1/(1-sqrt(g));  Theorem 3 bound  B3(T) = min_d cosh(pi/2 (1+d) T)^2 / d

# Theorem 3 inner steps: F on all of R via the eigen-equation (no aliasing)
#   F(lam) = mu^{-1} * sum_k om_k F(xi_k) sinc(lam - xi_k),  (xi_k, om_k) Gauss-Legendre on Sigma
# Intervals at 40 digits: mpmath, even-mode Nystrom of sin(c(x-y))/(pi(x-y)) on [0,1], c = pi T/2
```
