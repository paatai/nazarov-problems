# Hostile audit — target `abn-constant`: AB1 and the unconditional part of AB3

Role: hostile auditor (`targets/ROLES.md`). Date: 2026-12-06.

What was audited:

- `constructor_A.md` (sha256 prefix `9244f931f7b00b59`), `literature.md` (`edc418ad1db8c533`) and `NOTE.md` (`b8081a25b93e033d`), at repository HEAD `8d89eb6`, plus the code in `code/`.
- Nazarov's paper: the draft `data/pdf/arch_paper.tex` and the published journal text, a scan of Algebra i Analiz 5:4 (1993), pp. 3–66.

All new computations quoted here come from independent scripts (mpmath, 45–70 significant digits) that share no code with `code/`. I did not read `blind_reconstruction.md`.

## Verdicts

**AB1: VALID.**

*Claim.* Let $E=[-a,a]$, $\Sigma=[-b,b]$ and $L=|E||\Sigma|\ge4/\pi$. Then
$$\frac{e^{\pi L}}{5\pi L}\le C(E,\Sigma)\le39\Bigl(1+\frac{\pi L}2\Bigr)e^{\pi L}.$$
Hence Nazarov's inequality $C\le A_\delta e^{(\frac\pi2+\delta)\mu(E)\mu(\Sigma)}$ fails for every $\delta<\frac\pi2$, and the same holds for $C'$.

*Audit result.*

- I re-derived every step (§2) and found no mathematical error. Every numerical constant re-checks.
- Independent numerics agree with the constructor's to all printed digits, and confirm both bounds on a grid $1\le c\le50$ (§5).
- The refuted inequality is in the published text, worded as in the draft (§1).
- Three editorial items (E1–E3, §2.7) do not affect correctness.

**AB3, unconditional part: VALID WITH FIXES.**

*Claim* (constructor §12.2, Proposition 12.2). If one of $E,\Sigma$ is a bounded interval and the other has finite positive measure, then $C,C'\le A_\eta e^{(2\pi+\eta)L}$ for every $\eta>0$.

*Audit result.* The proof is correct as written, under its stated hypotheses (§3.1–3.3). The fixes concern the claims around it.

- The statement that exponent $\pi+\eta$ is "conditional on Erdélyi's open problem (1.2)" is wrong. (1.2) is a theorem: S. Tikhonov, P. Yuditskii, *Sharp Remez inequality*, Constr. Approx. 52 (2020) 233–246.
- With that theorem, the same proof gives, unconditionally,
$$C(E,\Sigma),\ C'(E,\Sigma)\le A_\eta e^{(\pi+\eta)L}\quad\text{for every }\eta>0\text{ whenever one set is an interval.}$$
- This is the sharp exponent, since intervals attain $\pi$ by AB1. So the corrected conjecture holds, in its $A_\delta$ form, whenever one set is an interval.
- Fixes G1–G5 (§3.4) are minor and fully specified.

**Novelty and folklore opinion.**

- **AB1.**
  - No written refutation was found.
  - However, it is a two-line consequence of Nazarov's own angle formulas (published text, pp. 25–26) and Fuchs's 1964 asymptotics. On those same pages Nazarov cites Slepian and Pollak.
  - Kulikov, arXiv:2603.07407, Remark 6.2, states the key fact. He writes that the Gaussian-type construction gives $e^{-\frac\pi2c}$, "twice worse than the estimate of Fuchs which gives $e^{-\pi c}$". His $c$ equals $|I||J|$, and he thanks Nazarov for help with the time–frequency localization operator.
  - **Folklore risk: high.** Present AB1 as an observation with explicit constants, not as a main theorem.
- **AB3.**
  - No explicit exponent below Nazarov's $w\approx10.59$ for one-interval pairs was found. I checked Kovrijkine, Jaming 2007, Shubin–Vakilian–Wolff, Bonami–Jaming–Karoui, Kulikov, and Nazarov's own §4.2 (§4).
  - Verdict: **NEW AS FAR AS WE CAN TELL**, both for $2\pi$ and for the upgraded $\pi$.
  - **Folklore risk for $2\pi$: moderate to high.** The Remez input is already in Erdélyi's 1992 paper, so the argument was within reach in 1993.
  - **Folklore risk for $\pi$: moderate.** It needs the 2020 sharp Remez inequality, and none of the 21 works citing that paper touches annihilating pairs.

---

## 1. Source check: Nazarov's normalization, definitions and exact statement

**Normalization** (draft lines 517–541).

- $\hat f(\lambda)=\int f(x)e^{-2\pi i\lambda x}dx$, and $\mu$ is Lebesgue measure.
- Plancherel holds with constant 1, so $P_{\hat\Sigma}=\mathcal F^{-1}M_{\mathbf 1_\Sigma}\mathcal F$ is an orthogonal projection.

**Definitions** (draft lines 1856–1968; published pp. 25–26).

- $C$ is the best constant in $\|f\|^2\le C(\int_{\mathbb R\setminus E}|f|^2+\int_{\mathbb R\setminus\Sigma}|\hat f|^2)$.
- $C'$ is the best constant in $\int_\Sigma|\hat f|^2\le C'\int_{\mathbb R\setminus\Sigma}|\hat f|^2$ for $f\in L^2(E)$.
- Let $\alpha$ be the angle between $L^2(E)$ and $\{f:\operatorname{supp}\hat f\subset\Sigma\}$. Nazarov computes
$$C'=\cot^2\alpha,\qquad C=\frac1{2\sin^2(\alpha/2)}=\frac1{1-\cos\alpha},\qquad C=C'+1+\sqrt{C'(C'+1)}\le2C'+\tfrac32 .$$
- These are the constructor's Proposition 2.1(b)–(d) with $\gamma=\cos\alpha$. I re-derived them (§2.1).

**The statement.**

- Draft, lines 2064–2078: "…very far from the conjectured inequality $C\le A_\delta e^{(\frac\pi2+\delta)\mu(E)\mu(\Sigma)}$ (the latter cannot be essentially improved, which can be shown by the example $f=e^{-\pi x^2}$, $E=\Sigma=[-a,a]$, $a\to+\infty$)."
- Published text, p. 28. I read the page image, because the scan's text layer garbles the formula:

> …$w=\inf_{\alpha\in(0,1)}\bigl(\frac2\alpha\log\frac{16e}\pi\frac1{1-\alpha}\bigr)<10.6$, что, однако, все еще далеко от гипотетического неравенства $C\le A_\delta e^{(\frac\pi2+\delta)\mu(E)\mu(\Sigma)}$ (неулучшаемость последнего следует из примера $f=e^{-\pi x^2}$, $E=\Sigma=[-a,a]$, $a\to+\infty$).

- In English: "…which, however, is still far from the hypothetical inequality …; that the latter cannot be improved follows from the example …".
- The inequality and the Gaussian justification are the same in both versions. So AB1 refutes the version of record, not only the draft.

**What exactly is refuted.**

- Nazarov's parenthesis is a lower-bound statement: the Gaussian gives $C\ge e^{(\frac\pi2-o(1))L}$, so $\frac\pi2$ cannot be lowered. That part is true.
- AB1 refutes the upper bound. The true exponent is $\pi$, and the Gaussian is not extremal.

**Value of $w$ re-computed.** $\min_\alpha\frac2\alpha\log\frac{16e}{\pi(1-\alpha)}\approx10.589$ at $\alpha\approx0.811$, as in constructor §12.6.

---

## 2. AB1, line by line

### 2.1 Two projections (constructor §2, Proposition 2.1 and Corollary 2.2): correct

**My own derivation of the upper bound.** For unit $f$, write $D(f):=\|(I-P)f\|^2+\|(I-Q)f\|^2=2-s$ with $s=\langle(P+Q)f,f\rangle\le\|P+Q\|=1+\|PQ\|$. Hence $C\le1/(1-\gamma)$.

**The constructor's route.** It avoids the identity $\|P+Q\|=1+\|PQ\|$ by elementary estimates: $s\le\|x+y\|$ and $\|x+y\|^2\le(1+\gamma)s$. I checked each line, including $|\langle x,y\rangle|=|\langle x,PQy\rangle|\le\gamma\|x\|\|y\|$.

**Remaining parts.**

- Lower bound: $f=x+Qx/\|Qx\|$ gives $D(f)\le(1-t)\|f\|^2$ with $t=\|Qx\|$. Checked.
- Parts (c)–(f) checked. This includes the converse in (e): equality forces $\|PQ(y/\|y\|)\|=\gamma$.

**Corollary 2.2.**

- The kernel of $P_{\hat\Sigma}P_E$ is $K_\Sigma(x-y)\mathbf 1_E(y)$ with $\|K_\Sigma\|_2^2=|\Sigma|$, so $\|P_{\hat\Sigma}P_E\|_{HS}^2=|E||\Sigma|$.
- The operator is therefore compact and $\gamma$ is attained. Correct.
- I re-ran `code/two_projection_check.py`: on 200 random pairs of finite-dimensional projections, the maximal relative discrepancy from the closed forms is $4.8\times10^{-14}$.

### 2.2 Scaling (Lemma 3.1, Proposition 3.2): correct

**Reduction to the sinc operator.**

- $\|P_EP_{\hat\Sigma}\|^2=\|P_EP_{\hat\Sigma}P_E\|$, which is the operator with kernel $\frac{\sin2\pi b(x-y)}{\pi(x-y)}$ on $L^2(-a,a)$.
- The unitary $f\mapsto\sqrt a\,f(a\,\cdot)$ turns it into the sinc operator $Q_c$ on $L^2(-1,1)$ with $c=2\pi ab=\frac\pi2|E||\Sigma|$.

**Invariances.** Translations and modulations preserve $\gamma$. Also $\gamma(E,\Sigma)=\gamma(\Sigma,-E)$, via $\mathcal FP_E\mathcal F^{-1}=P_{\widehat{-E}}$. Both checked.

**Independent check.**

- I discretized directly in Nazarov's normalization: kernel $\frac{\sin2\pi b(x-y)}{\pi(x-y)}$ on $[-a,a]$, 80 Gauss–Legendre nodes, 60 digits.
- This reproduces $1-\lambda_0(2\pi ab)$ to 12 digits for $(a,b)=(0.5,2),(2,0.25),(1.5,1.5),(3,0.8)$ (table 2).

**No factor-2 slip.** In Nazarov's normalization the Gaussian gives exponent $\frac\pi2$ and the prolate gives exponent $\pi$; both appear in table 2.

### 2.3 Kaiser–Bessel trial function (§4, Proposition 5.1): correct

**Lemma 4.1**, $W_c(\xi)=2\sinh\sqrt{c^2-\xi^2}/\sqrt{c^2-\xi^2}$.

- The sphere-integral proof is correct: $\int_{S^2}e^{x\cdot\zeta}d\sigma=4\pi S(\zeta\cdot\zeta)$ on $\mathbb R^3$, hence on $\mathbb C^3$; then take $\zeta=(c,0,-i\xi)$.
- Numerically, the Rayleigh quotient by direct double quadrature of $\iint w_c(s)w_c(u)\frac{\sin c(s-u)}{\pi(s-u)}\,ds\,du$ equals the closed form $\mathrm{In}/(\mathrm{In}+\mathrm{Out})$ to 12 digits (table 3).

**Corollary 4.2 and Lemma 3.3.** The substitutions $w=\sqrt{c^2-\xi^2}$ and $v=\sqrt{\xi^2-c^2}$ are correct. So are $\int|G|^2=2\pi\|g\|^2$ and $\langle Q_cg,g\rangle=\frac1{2\pi}\int_{-c}^c|G|^2$.

**Proposition 5.1.** Every inequality checked:

- $\mathrm{Out}\le8(\log c+\frac32)/c$, from the three ranges $[0,1]$, $[1,c]$, $[c,\infty)$.
- $\mathrm{In}\ge\sqrt\pi(1-e^{-c})^2\operatorname{erf}(\sqrt c)\,e^{2c}c^{-3/2}$, using restriction to $[c/2,c]$, $c^2-w^2\le2c(c-w)$ and the substitution $s=u^2/2$.
- Dividing the two bounds gives the constructor's bound
$$1-\lambda_0(c)\le B(c):=\frac8{\sqrt\pi}\cdot\frac{(\log c+\frac32)\sqrt c\,e^{-2c}}{(1-e^{-c})^2\operatorname{erf}\sqrt c}.$$
- Case $c\ge2$, with $h(c):=(\log c+\frac32)/\sqrt c$. The four checks:
  - $(1-e^{-2})^2\operatorname{erf}\sqrt2=0.71363$;
  - $h(2)=1.55079$;
  - $h'(c)=c^{-3/2}(\frac14-\frac12\log c)<0$ for $c>e^{1/2}$;
  - $\frac8{\sqrt\pi}\cdot\frac{1.56}{0.71}=9.917$.

**Size of the Kaiser–Bessel defect** (my derivation).

- $\mathrm{In}\sim\sqrt\pi\,c^{-3/2}e^{2c}$ and $\mathrm{Out}\sim\frac4c(\log4c+\gamma_{E})$, where $\gamma_E$ is Euler's constant.
- Hence $1-\mathrm{RQ}\sim\frac4{\sqrt\pi}(\log4c+\gamma_E)\sqrt c\,e^{-2c}$, within 1.1% of the exact value at $c=30$.
- Against Fuchs's $1-\lambda_0\sim4\sqrt{\pi c}\,e^{-2c}$, the window loses only a factor $(\log4c+\gamma_E)/\pi$. This agrees with constructor Remark 5.2.

**Tightness.**

- $B(c)$ nearly reaches $10ce^{-2c}$ at $c=2$ ($0.3593$ vs $0.3663$), while the true defect there is $0.1194$.
- On the whole grid, $1-\lambda_0\le0.33\cdot10ce^{-2c}$ (table 4).

### 2.4 Harmonic-measure upper bound (Lemma 6.1, Proposition 6.2): correct

**Lemma 6.1.** No gap. The steps checked:

- *Conformal map.* $\varphi(w)=r\sin w$ maps the strip $|\operatorname{Re}w|<\frac\pi2$ conformally onto the two-slit plane. Injectivity, image and surjectivity checked.
- *Majorant.* $H=r\cos\sigma\cosh\eta$ is a positive harmonic majorant of $|\operatorname{Im}\varphi|$ that vanishes on $\partial S$, with $H(\sigma_0)=\sqrt{r^2-x^2}$.
- *Poisson kernel.* At real points the transported kernel pushes forward to $\rho_r(x,t)=\frac{\sqrt{r^2-x^2}}{\pi|t-x|\sqrt{t^2-r^2}}$, with total mass 1. I recomputed this from $\frac{q}{\pi((u-p)^2+q^2)}$ with $u=\mp e^{-\eta}$ and $p+iq=-\sin\sigma_0+i\cos\sigma_0$.
- *Phragmén–Lindelöf.* It uses the continuous bounded truncation $b_N=\max(\log|F|,-N)$ and the barrier $\epsilon\operatorname{Re}\cos(w/2)\ge\epsilon\cosh(\eta/2)/\sqrt2$. The barrier beats the a priori bound $u\le\log M_0+N$, so the quantifiers are in the right order.
- *Conclusion.* Jensen with $e^{2b_N}\le|F|^2+e^{-2N}$, then $N\to\infty$.

**Numerical test of the lemma** (table 3b).

- For $F=W_c$, the ratio of right side to left side lies in $[3.7,133]$.
- For $F(z)=\cos\sqrt{z^2-r^2}$, which has modulus at most 1 on $|t|\ge r$ and $F(x)=\cosh\sqrt{r^2-x^2}$, the ratio is $1.964$–$2.0006$.
- So the lemma is sharp up to a factor of about 2, and exactly sharp in the exponent.

**Proposition 6.2.** Each step checked, giving exactly $M(c)$:

- averaging over $r\in[c+\frac12,c+1]$ with weight $2\,dr$ (Tonelli);
- $\bar\rho\le\frac{4(c+1)}{\pi\sqrt{c+1/2}}$, via $|t-x|\ge T$, $t^2-r^2\ge(|t|-r)(2c+1)$ and $\sqrt a-\sqrt b\le\sqrt{a-b}$;
- $\int_{-c}^ce^{2\sqrt{R^2-x^2}}\le e^{2R}\sqrt{\pi R}$.

For $c\ge1$, the step $\frac{4e^2}{\sqrt\pi}\sqrt{\frac{c+1}{c+1/2}}\le16.675\times1.1547=19.26$ also checks.

### 2.5 Final inequalities (Theorem 7.1, Corollary 7.2): correct

- **(b).** Follows from $1-\gamma=\frac{1-\lambda_0}{1+\gamma}$.
- **(c).** $C\le2(1+M)$, and $2\le0.48(c+1)e^{2c}$ for $c\ge1$. So $C\le39(c+1)e^{2c}=39(1+\frac{\pi L}2)e^{\pi L}$, and $C'\le M\le20(1+\frac{\pi L}2)e^{\pi L}$.
- **(d).** $C\ge\frac1{1-\lambda_0}\ge\frac{e^{2c}}{10c}=\frac{e^{\pi L}}{5\pi L}$ for $c\ge2$, i.e. for $L\ge4/\pi$. Also $C'=\frac1{1-\lambda_0}-1$. Corollary 7.2 follows.
- **Concrete instance.** For $E=\Sigma=[-1.5,1.5]$, $C=1.4747\times10^{11}$ against $e^{(\pi/2+0.1)\cdot9}=3.39\times10^6$. This re-computes exactly (table 2).
- **§8 refuting function.** Re-checked: $t^2=\mathrm{In}/(\mathrm{In}+\mathrm{Out})$ and $\|f\|^2/D(f)\ge1/(1-t)$.

### 2.6 Hidden-assumption checks

- **Quantifiers.** The refutation needs one family of admissible pairs with $C/e^{(\frac\pi2+\delta)L}\to\infty$. The family $E=\Sigma=[-a,a]$, $a\to\infty$ works for every $\delta<\frac\pi2$ and every $A$. Nazarov's inequality is asserted for all sets of finite measure, and intervals qualify.
- **"Same for $C'$".** $C'\ge\frac{e^{\pi L}}{5\pi L}-1$. In any case $C'<C\le2C'+\frac32$, so the two exponents coincide.
- **Remark 7.3** quotes Fuchs only secondhand, but nothing in AB1 uses it. My numerics confirm the Fuchs asymptotics independently. The ratio of $1-\lambda_0$ to $4\sqrt{\pi c}\,e^{-2c}$ is 0.954 at $c=10$, 0.985 at $c=30$ and 0.989 at $c=40$ (table 1).

### 2.7 Editorial items (non-blocking)

- **E1.** `NOTE.md` §1 quotes only the draft. Add the version of record: Algebra i Analiz 5:4 (1993), p. 28. I verified that it states the same inequality.
- **E2.** Say explicitly that Nazarov's parenthetical claim (the exponent cannot be lowered below $\frac\pi2$) is true, and that only the upper bound fails. Without this the write-up overclaims.
- **E3.** Corollary 7.2 calls it "Nazarov's $\pi/2$ conjecture". The draft says "conjectured inequality" and the published text "гипотетическое неравенство" ("hypothetical inequality"). Quote the wording rather than paraphrase.

---

## 3. AB3 (unconditional part), line by line

### 3.1 Precise statement audited

Constructor Proposition 12.2:

- **Hypotheses.** $E$ is measurable with $0<|E|<\infty$, $\Sigma$ is a bounded interval, and $L=|E||\Sigma|$. Fix $\delta\in(0,1]$ and $a>0$ with $\beta=(1+2\delta)a<\frac12$.
- **Bound.**
$$C'(E,\Sigma)\le\frac{2(1+\delta)(1+2\delta)}{\delta^2}\cdot\frac{L}{a^2}\cdot\exp\Bigl(2\pi(1+2\delta)(L+a)\sec\bigl(\pi(1+2\delta)a\bigr)\Bigr).$$
- **Other case.** The same holds if $E$ is the bounded interval and $\Sigma$ is arbitrary of finite positive measure.
- **Consequence.** $C,C'\le A_\eta e^{(2\pi+\eta)L}$ for every $\eta>0$.

**Which set is the interval: either one.**

- The case "$\Sigma$ an interval" is proved directly.
- The case "$E$ an interval" reduces to it through $\gamma(E,\Sigma)=\gamma(\Sigma,-E)$ (Lemma 3.1), because $C'$ depends only on $\gamma$. Correct.

**Restrictions.**

- The interval must be bounded and of positive length.
- The other set must have finite positive measure. This is used for $f\in L^1$, for $\mu(\varepsilon vE)\le(1+\delta)a$, and for $\varepsilon=a/\mu(E)$.
- $\beta<\frac12$ is used only to get Erdélyi's condition $s=2\pi\beta<\pi$.
- Nothing else is assumed about the non-interval set; it may be unbounded or have infinitely many components.

### 3.2 The cited inequality (Erdélyi): quoted exactly right

**Reference.** T. Erdélyi, *The sharp Remez-type inequality for even trigonometric polynomials on the period*, in *Topics in Classical and Modern Analysis* (Applied and Numerical Harmonic Analysis), 2019, pp. 135–145, DOI 10.1007/978-3-030-12277-5_9; arXiv:1809.07466. I read the full text; `literature.md` tags it only "[abstract/snippet]".

**Theorem 2.3.**

- *Statement.* $\max_K|R|\le T_{2n}(\sec(s/2))$ for every trigonometric polynomial $R$ with complex coefficients and degree $\le n$ such that $m(\{t\in K:|R(t)|\le1\})\ge2\pi-s$, with $s\in(0,\pi)$.
- *Notation.* $K=\mathbb R\bmod2\pi$, $m$ is Lebesgue measure and $T_{2n}$ is the Chebyshev polynomial.
- *Comparison.* This matches constructor §12.2 exactly.

**Its proof.**

- Symmetrize: $Q(t)=\frac12(R(t)+R(-t))$ lies in the class with parameter $2s$. Apply the even case at the point $0$, then shift.
- The even case at $0$ is inequality (1.1): $|Q(0)|\le T_{2n}(\sec(s/4))$ for $s\in(0,2\pi)$.
- Erdélyi's text is inconsistent about where (1.1) comes from.
  - His introduction credits the complex case to his 1992 paper.
  - His Lemmas 3.1–3.2 credit only the real case to that paper, and prove the complex extension in 2019.
- The proof has two harmless misprints:
  - "then $R\in\mathcal T_n^c(2s)$", where $Q$ is meant;
  - "for every even $R$" in (4.8), where every $R$ is meant.

### 3.3 Proof re-derivation: correct

Constructor lines 429–456, re-derived step by step:

1. **Periodization.** For $g(t)=(\varepsilon v)^{-1/2}\sum_kf((k+t)/(\varepsilon v))$ we have $\hat g_m=\sqrt{\varepsilon v}\,\hat f(m\varepsilon v)$. Also $\mu\{g\ne0\}\le\mu(\varepsilon vE)\le(1+\delta)a$.
2. **Frequency set.** $\mathcal M=\{m:m\varepsilon v\in\Sigma\}$ is a block of consecutive integers containing $0$, with $n\le\ell/(\varepsilon v)+1\le L/a+1$.
3. **Lattice averaging** with $v$ uniform on $(1,1+\delta)$.
   - $\int_1^{1+\delta}\varepsilon v\,h(m\varepsilon v)\,dv=\frac1{m^2\varepsilon}\int_{m\varepsilon}^{(1+\delta)m\varepsilon}u\,h(u)\,du$.
   - For $u\ge\varepsilon$, $\frac u\varepsilon\sum m^{-2}\le\delta(1+\delta)+(1+\delta)^2\frac\varepsilon u\le(1+\delta)(1+2\delta)$.
   - The density $1/\delta$ then gives $D_\delta=\frac{(1+\delta)(1+2\delta)}\delta$.
   - With $h=|\hat f|^2\mathbf 1_{\mathbb R\setminus\Sigma}$: $X=\sum_{m\notin\mathcal M}|\hat g_m|^2=\sum_{m\ne0}\varepsilon v\,h(m\varepsilon v)$, since the terms with $m\in\mathcal M$ vanish. So $\mathbb EX\le D_\delta\tau$.
4. **Choice of $v$.** By Markov, $X\le2D_\delta\tau$ with probability at least $\frac12$. Also $\sum|\hat g_m|^2<\infty$ almost surely, and an $L^1$ function with $\ell^2$ coefficients is in $L^2$.
5. **Large set where $p$ is small.**
   - $\int_F|p|^2=\int_F|q|^2\le X$.
   - Chebyshev with $K=1/(\delta a)$ gives $\mu(F')\ge1-\beta$.
   - If $X=0$ then $p\equiv0$, because $\mu(F)\ge1-(1+\delta)a>0$.
6. **Remez step.** $R(\theta)=e^{-ik\theta}\sum_{j<n}\hat g_{m_0+j}e^{ij\theta}$ has frequencies $-k,\dots,n-1-k$, hence degree $\le N=\lceil\frac{n-1}2\rceil$, and $|R(2\pi t)|=|p(t)|$. Apply Erdélyi with $s=2\pi\beta$.
7. **Chebyshev estimate.** $T_{2N}(x)\le(x+\sqrt{x^2-1})^{2N}$, $\log(\sec\theta+\tan\theta)=\int_0^\theta\sec\le\theta\sec\theta$, $2N\le n$, and $n\beta\le(1+2\delta)(L+a)$.
8. **Conclusion.**
   - $\varepsilon|\hat f(0)|^2\le|\hat g_0|^2=|\hat p_0|^2\le\sup|p|^2$ and $K/\varepsilon=\mu(E)/(\delta a^2)$.
   - Integrate over $y\in\Sigma$ after modulating.
   - Finally $C\le2C'+\frac32$.

The constant $\Theta$ re-checks. No gap.

### 3.4 Major issue: the "conditional" exponent $\pi$ is in fact unconditional

**The constructor's claim** (claim table row B2; §12.2, lines 421 and 427). Exponent $\pi+\eta$ is "conditional on Erdélyi's (1.2)", where (1.2) reads $\max_K|R|\le T_{2n}(\sec(s/4))$ for all complex $R$ of degree $\le n$ and $s\in(0,2\pi)$. This statement is out of date.

**The theorem that settles it.** S. Tikhonov, P. Yuditskii, *Sharp Remez inequality*, Constr. Approx. 52 (2020) 233–246, DOI 10.1007/s00365-019-09473-2; arXiv:1809.09726, posted five days after Erdélyi's preprint.

- *Statement.* Let $P_n$ be an algebraic polynomial of degree $n$ with $|P_n(\zeta)|\le1$ for $\zeta\in E\subset\mathbb T$, where $|E|\ge2\pi-s$. Then
$$\sup_{\mathbb T}|P_n|\le\mathfrak T_n\bigl(\sec\tfrac s4\bigr),\qquad\mathfrak T_n=\text{Chebyshev polynomial of degree }n.$$
- *Equality case.* $P_n(e^{iz})=e^{i(nz/2+c_1)}\mathfrak T_n(\sec\frac s4\cos\frac{z-c_0}2)$.
- *Relation to Erdélyi.* The authors state that it confirms Erdélyi's conjecture. A trigonometric polynomial of degree $\le n$ is $e^{-in\theta}$ times an algebraic polynomial of degree $\le2n$, so this is exactly (1.2).

**Corrected steps 6–7.**

- **6′.**
  - $P(z):=\sum_{j=0}^{n-1}\hat g_{m_0+j}z^j$ is an algebraic polynomial of degree $d\le n-1$ with $|P(e^{2\pi it})|=|p(t)|$.
  - $|P|\le\sqrt{KX}$ on the image of $F'$, a subset of the circle of arc-length measure $\ge2\pi-s$, where $s:=2\pi\beta$.
  - If $0<\beta<1$ then $s\in(0,2\pi)$, and Tikhonov–Yuditskii give $\sup|p|\le\mathfrak T_d(\sec\frac{\pi\beta}2)\sqrt{KX}\le\mathfrak T_{n-1}(\sec\frac{\pi\beta}2)\sqrt{KX}$. The last step holds because Chebyshev values at points $\ge1$ increase with the degree.
- **7′.**
  - With $\theta=\frac{\pi\beta}2$: $\mathfrak T_{n-1}(\sec\theta)^2\le(\sec\theta+\tan\theta)^{2(n-1)}\le e^{2(n-1)\theta\sec\theta}$.
  - Moreover $(n-1)\beta\le\frac La(1+2\delta)a=(1+2\delta)L$.
- **Unchanged.** Everything else stays as written. Step 5 needs $\mu(F)\ge1-(1+\delta)a>0$, which holds when $\beta<1$.

**Proposition 12.2′** [proved in this audit; the only external input is Tikhonov–Yuditskii]. Keep the hypotheses of Proposition 12.2 but replace $\beta<\frac12$ by $\beta=(1+2\delta)a<1$. Then
$$C'(E,\Sigma)\le\frac{2(1+\delta)(1+2\delta)}{\delta^2}\cdot\frac{L}{a^2}\cdot\exp\Bigl(\pi(1+2\delta)\sec\bigl(\tfrac\pi2(1+2\delta)a\bigr)\,L\Bigr).$$
Hence, for every $\eta>0$, $C(E,\Sigma),C'(E,\Sigma)\le A_\eta e^{(\pi+\eta)L}$ whenever one of the two sets is a bounded interval and the other has finite positive measure.

**An explicit $A_\eta$.** Take $\eta\le1$, $\delta=\eta/(8\pi)$, and $a$ so small that $\sec(\frac\pi2(1+2\delta)a)\le1+\frac\eta{8\pi}$. Then the exponent is at most $\pi+\frac\eta2$, and the factor $L$ is absorbed by $L\le\frac2{e\eta}e^{\eta L/2}$.

**Consequences.**

- The exponent $\pi$ cannot be lowered, by AB1.
- So the corrected conjecture $C\le A_\delta e^{(\pi+\delta)\mu(E)\mu(\Sigma)}$ holds unconditionally whenever one set is an interval.
- The sharper form $O((1+L)e^{\pi L})$ of Proposition 12.1 still depends on the unrefereed 2026 preprint.

**Sanity check (numerical, table 5).**

- For two-piece $E$ and interval $\Sigma$ with $L$ between 3.6 and 5.7, at 45 digits, $1-\gamma^2$ exceeds the defect of the interval of the same length by factors 16–616.
- The growth rates $-\frac1L\log(1-\gamma^2)$ lie between $1.10$ and $1.68$, below $\pi$.
- This is consistent with Proposition 12.2′ and with the constructor's double-precision §12.5.

**Fixes required** (all minor):

- **G1.** Constructor §12.2 and claim-table row B2: delete "conditional on Erdélyi's (1.2)". Add Proposition 12.2′ with the citation above; the $2\pi$ statement may stay as it is.
- **G2.** Constructor §12.4, "What is known about Lemma T": for consecutive frequencies, Lemma T holds with $\kappa=\pi/2$ for all complex polynomials (Tikhonov–Yuditskii), not only for even ones. Arcs show that $\kappa=\pi/2$ is optimal.
- **G3.** Constructor §12.6, last sentence, and the `NOTE.md` ledger entry of 2026-12-06 00:12. Current text: "exponent 2π unconditionally …; sharp π conditional on an unrefereed 2026 preprint". Replace with: "exponent $\pi+\eta$ unconditionally (sharp); the $O((1+L)e^{\pi L})$ form conditional on the preprint".
- **G4.** `literature.md` V6.
  - Retag Erdélyi as [read] and add Tikhonov–Yuditskii.
  - Record that Erdélyi's 1992 paper already contains the real-coefficient case of Theorem 2.3. The paper is T. Erdélyi, *Remez-type inequalities on the size of generalized polynomials*, J. London Math. Soc. 45 (1992) 255–264.
  - The source for this is Erdélyi's 2019 remark. His text there says "Theorem 2.2", evidently a misprint, because the remark concerns $R$ and $s\in(0,\pi)$.
  - Whether the 1992 paper also covers complex coefficients is unclear (§3.2).
  - The real case suffices for AB3's exponent $2\pi$, by applying it to $|p|^2$ (G5).
  - This bears on folklore risk (§4.2).
- **G5** (optional).
  - Relax $\beta<\frac12$ to $\beta<1$ when Tikhonov–Yuditskii is used.
  - Note the alternative of applying a Remez inequality to $|p|^2$, a real trigonometric polynomial of degree $n-1$. This gives the same exponents, with $n-1$ in place of $n$. It needs only the real-coefficient case of Erdélyi's Theorem 2.3, and it avoids the half-integer degree bookkeeping of step 6.

---

## 4. Novelty and folklore

### 4.1 AB1

**Sources read.**

- Nazarov's paper, draft and published version.
- Jaming 2007 (J. Approx. Theory) and his 2007 talk slides on the same topic.
- Bonami–Jaming–Karoui 2021, Kulikov 2026, and Beauchard–Jaming–Pravda-Starov (arXiv:1804.04895).
- Web searches for the inequality and for the Amrein–Berthier constant.

**Findings.**

- No source says that Nazarov's $\frac\pi2$ inequality is false.
- Some later texts still present the Gaussian as the extremal example: Jaming's 2007 slides ("Optimal Theorem?" with $f=e^{-\pi|x|^2}$ and $S,\Sigma$ balls), and a 2022 answer on a public mathematics Q&A forum ("one can check the sharpness … by choosing $f$ Gaussian").
- Beauchard–Jaming–Pravda-Starov call Nazarov's $\kappa e^{\kappa|S||\Sigma|}$ "sharp up to numerical constant", which is true but says nothing about the constant in the exponent.
- All ingredients are classical, and they sit side by side in Nazarov's own text:
  - the angle formulas (published pp. 25–26);
  - the Slepian–Pollak framework, which he cites on the same page for the "square with a cut-off corner";
  - Fuchs 1964, which gives $1-\lambda_0\approx e^{-2c}$ with $c=\frac\pi2L$.
- Kulikov's Remark 6.2 makes the "twice worse" comparison explicit.

**Opinion.** Folklore risk is high. AB1 is a correct and useful correction of the record, best published as a remark or short note. The explicit constants $5\pi L$ and $39(1+\frac{\pi L}2)$ and the computer-free proof are a modest technical addition. `literature.md` already says "close to folklore"; I would put it more strongly.

### 4.2 AB3

I looked for an explicit exponent below $w\approx10.59$ when one set is an interval.

- **Kovrijkine**, Proc. AMS 129 (2001) 3037–3047.
  - His Logvinenko–Sereda bound is $\|f\|_{L^p(F)}\ge(\gamma/300)^{33ab+2/p}\|f\|_p$. He also gives an optimized form $(\gamma/C)^{(\frac{1+e}2+\epsilon)ab+A(\epsilon)}$ with $C$ unspecified.
  - His $b$ is the length of the frequency interval in angular frequency, as his example $(\sin2\pi x/x)^{[b/4\pi]}$ shows. So $b=2\pi|\Sigma|$.
  - $F=\mathbb R\setminus E$ is $(1-|E|/a,\,a)$-thick. The optimized form then gives at best exponent $(1+e)\cdot2\pi\cdot\inf_\gamma\frac{\log(1/\gamma)}{1-\gamma}\cdot L\ge(1+e)2\pi L\approx23.4L$ for $C'+1$.
  - The explicit form gives about $3.7\times10^3L$. Both are worse than Nazarov.
- **Nazarov's own §4.2** (draft lines 4893–5032).
  - For $\Sigma$ an interval he proves the Logvinenko–Sereda bound $e^{2\pi p|\Sigma|D^2/d}$.
  - With his choice $D=2\mu(E)$, $d=\mu(E)$ this is exponent $16\pi L$ for $p=2$. Worse.
  - So the author did consider the one-interval case, and did not obtain anything better than $w$.
- **Jaming 2007** (J. Approx. Theory): constants are not tracked. He writes "we do not expect these constants to be any near to optimal … so we will not pursue this".
- **Shubin–Vakilian–Wolff 1998**: non-explicit constants.
- **Bonami–Jaming–Karoui 2021, Kulikov 2026**: both sets intervals only.
- **Works citing Tikhonov–Yuditskii**: a citation-index query returns 21 works. None concerns annihilating pairs or the Amrein–Berthier–Nazarov inequality.

**Opinion.**

- **NEW AS FAR AS WE CAN TELL**, both for $2\pi$ and for the upgraded $\pi$.
- **Folklore risk for $2\pi$: moderate to high.** Replacing the Turán lemma by a Remez inequality when the lattice frequencies are consecutive is natural, and the needed inequality is in Erdélyi's 1992 paper (in its real-coefficient form, applied to $|p|^2$).
- **Folklore risk for $\pi$: moderate.** It needs the 2020 sharp Remez inequality, and it settles the one-interval case of the corrected conjecture with the sharp exponent. This is the result worth writing up.

---

## 5. Independent numerics

The scripts were written from scratch and are not imported from `code/`. Three independent methods were used for $\lambda_0$:

- the prolate differential equation in the normalized Legendre basis (even modes, tridiagonal; $\lambda_0=\frac c{2\pi}\mu_0^2$ with $\mu_0=\int\psi_0/\psi_0(0)$);
- full-interval Gauss–Legendre Nyström without parity reduction;
- Nyström directly in Nazarov's normalization.

**Table 1.** $1-\lambda_0(c)$, prolate ODE with 70 even modes (90 for $c>25$). The 50-mode values agree to all digits shown for $c\le30$.

| $c$ | $1-\lambda_0(c)$ | Nyström (no parity reduction) | ratio to $4\sqrt{\pi c}\,e^{-2c}$ |
|---|---|---|---|
| 0.5 | 0.690310434290728774 | | 0.374 |
| 1 | 0.427418219362104878 | | 0.445 |
| 2 | 0.119440077682690697 | identical ($N=40$) | 0.650 |
| 5 | $6.47594773338056796\times10^{-4}$ | | 0.900 |
| 10 | $4.40880806316229947\times10^{-8}$ | identical ($N=60$) | 0.954 |
| $9\pi/2$ | $1.3561809360320126\times10^{-11}$ | identical ($N=70$) | 0.968 |
| 20 | $1.31688446136018229\times10^{-16}$ | | 0.978 |
| 30 | $3.35006964572640624\times10^{-25}$ | identical ($N=90$) | 0.985 |
| 40 | $8.00348229896797\times10^{-34}$ | | 0.989 |

These agree with `code/ab1_numerics_output.txt` to every digit printed there.

**Table 2.** Nazarov's normalization, $E=[-a,a]$, $\Sigma=[-b,b]$, 80 nodes.

| $(a,b)$ | $L$ | $1-\gamma^2$ (direct) | $C$ | $C'$ | $\frac{e^{\pi L}}{5\pi L}$ | $39(1+\frac{\pi L}2)e^{\pi L}$ | $\frac1L\log C$ | Gaussian $\frac1L\log C_G$ |
|---|---|---|---|---|---|---|---|---|
| (2, 0.25) | 2 | 0.0189537222481 | 105.018 | 51.760 | 17.05 | $8.65\times10^4$ | 2.327 | 1.857 |
| (0.5, 2) | 4 | $5.72466458953\times10^{-5}$ | 34936.0 | 17467.3 | 4563.8 | $8.15\times10^7$ | 2.615 | 1.787 |
| (1.5, 1.5) | 9 | $1.35618093603\times10^{-11}$ | $1.474729\times10^{11}$ | $7.37365\times10^{10}$ | $1.35\times10^{10}$ | $1.12\times10^{15}$ | 2.857 | 1.708 |
| (3, 0.8) | 9.6 | $2.13124024451\times10^{-12}$ | $9.384207\times10^{11}$ | $4.69210\times10^{11}$ | $8.31\times10^{10}$ | $7.86\times10^{15}$ | 2.872 | 1.703 |

Notes on table 2:

- The direct value of $1-\gamma^2$ equals $1-\lambda_0(2\pi ab)$ to all 12 digits shown.
- $\frac1L\log C$ increases towards $\pi$: 3.02 at $L=25.5$ and 3.04 at $L=31.8$ (table 4). The Gaussian value $\frac1L\log C_G$ decreases towards $\frac\pi2$.

**Table 3.** Kaiser–Bessel defect $1-\mathrm{RQ}$: double Gauss–Legendre quadrature ($N=60$ and $90$ agree) against the closed form.

| $c$ | $1-\mathrm{RQ}$ (direct = closed form) | $B(c)$ | $10ce^{-2c}$ |
|---|---|---|---|
| 1 | 0.427645439728 | 2.72 | 1.35 |
| 2 | 0.121006666733 | 0.359 | 0.366 |
| 3 | 0.0254981951002 | 0.0566 | 0.0744 |
| 5 | $7.58841255596\times10^{-4}$ | $1.45\times10^{-3}$ | $2.27\times10^{-3}$ |
| 10 | $6.06604189364\times10^{-8}$ | $1.12\times10^{-7}$ | $2.06\times10^{-7}$ |
| 20 | $2.09212180441\times10^{-16}$ | $3.86\times10^{-16}$ | $8.50\times10^{-16}$ |
| 30 | $5.74493675373\times10^{-25}$ | $1.06\times10^{-24}$ | $2.63\times10^{-24}$ |

**Table 3b.** Lemma 6.1, ratio of right side to left side.

- For $W_c$: 5.77 ($c=5$, $r=5.5$, $x=0$); 3.67 ($x=4.9$); 8.72 ($c=10$, $r=10.5$, $x=3$); 133 ($c=10$, $r=11$, $x=9.9$); 9.01 ($c=3$, $r=3.2$).
- For $\cos\sqrt{z^2-r^2}$: 1.964 ($r=2$), 2.0003 ($r=5$, $x=0$), 1.9997 ($r=5$, $x=3$), 2.0006 ($r=20$, $x=0$), 2.0002 ($r=20$, $x=19$).

**Table 4.** Grid check of Theorem 7.1 and Propositions 5.1 and 6.2: $c\in[1,10]$ in steps of $\frac12$, then $c=11,\dots,50$; 60 digits.

Every quantity below must be less than 1.

| quantity | range | maximum over the grid | attained at |
|---|---|---|---|
| $C\big/\bigl[39(1+\frac{\pi L}2)e^{\pi L}\bigr]$ | $c\ge1$ | 0.00713 | $c=1$ |
| $C'\big/\bigl[20(1+\frac{\pi L}2)e^{\pi L}\bigr]$ | $c\ge1$ | 0.00453 | $c=1$ |
| $\frac{e^{-2c}}{20(c+1)}\big/(1-\lambda_0)$ (Proposition 6.2) | $c\ge1$ | 0.00792 | $c=1$ |
| $(1-\lambda_0)\big/(10ce^{-2c})$ (Proposition 5.1) | $c\ge2$ | 0.329 | $c=2.5$ |
| $\frac{e^{\pi L}}{5\pi L}\big/C$ (Theorem 7.1(d)) | $c\ge2$ | 0.168 | $c=2$ |

Further results from the grid run:

- The largest final Legendre coefficient over the grid is $4.7\times10^{-76}$, so the expansions have converged.
- At $c=50$ ($L=31.83$): $1-\lambda_0=1.84851342065\times10^{-42}$, $C=1.0819505\times10^{42}$ and $\frac1L\log C=3.0407$.
- At $c=40$: $\frac1L\log C=3.0199$.

**Table 5.** One interval against a union (AB3 sanity check), $\Sigma=[-b,b]$, 36 nodes per piece, 45 digits.

| $E$ | $b$ | $L$ | $1-\gamma^2(E,\Sigma)$ | $1-\lambda_0$ (interval of length $\lvert E\rvert$) | ratio | $-\frac1L\log(1-\gamma^2)$ |
|---|---|---|---|---|---|---|
| $[-1,-0.025]\cup[0.025,1]$ | 1 | 3.9 | 0.002589927 | $7.72024\times10^{-5}$ | 33.5 | 1.527 |
| $[-1,-0.1]\cup[0.1,1]$ | 1 | 3.6 | 0.011643667 | $1.88763\times10^{-4}$ | 61.7 | 1.237 |
| $[-1,0.4]\cup[0.7,1.2]$ | 1 | 3.8 | 0.0017068379 | $1.04063\times10^{-4}$ | 16.4 | 1.677 |
| $[-1.5,-0.5]\cup[0.5,1.5]$ | 1 | 4.0 | 0.01215191 | $5.72466\times10^{-5}$ | 212 | 1.103 |
| $[-1,-0.05]\cup[0.05,1]$ | 1.5 | 5.7 | $2.0702\times10^{-4}$ | $3.36235\times10^{-7}$ | 616 | 1.488 |

Numerics are evidence, not proof. They confirm every explicit inequality of AB1 on the grid, the scaling $c=\frac\pi2L$, and the Kaiser–Bessel and harmonic-measure computations. Table 5 only illustrates Proposition 12.2′; it does not test it at large $L$.
