# Constructor A, round 2 — target `abn-constant`: AB3′ (one set an interval, sharp exponent $\pi$)

Role: constructor, round 2 (`targets/ROLES.md`). Date: 2026-12-06.

- No git write command was run, and this is the only file written.
- The numerics were run in a scratch directory outside the repository. Condensed scripts are in Appendix A.
- Files read before writing:
  - `ROLES.md`, `NOTE.md`, `AUDIT.md`, `constructor_A.md`, `audit_hostile.md`, `blind_reconstruction.md` and `literature.md`;
  - Nazarov's draft `data/pdf/arch_paper.tex`, Chapter 2 §2.1–2.2 (lines 1690–2135);
  - the full arXiv source of Tikhonov–Yuditskii.

**Tags.**

- **[proved]**: complete proof in this file. It is not yet audited in the sense of ROLES.md.
- **[proved; input: X]**: complete proof whose only external input is the published theorem X, quoted with all its hypotheses in §2.
- **[conditional on X]**: proved here assuming the stated input X.
- **[numerical]**: evidence only, never proof.
- **[source-checked]**: a statement about the literature, verified by reading the source text.
- **[metadata only]**: verified only from bibliographic metadata, an abstract, a search snippet or a table of contents.
- **[not checked]**: could not be verified; the reason is given.

Notation: $T:=|E|\,|\Sigma|$, which is $L$ in `constructor_A.md` and $\mu(E)\mu(\Sigma)$ in `NOTE.md`. The Fourier transform is Nazarov's, $\hat f(\lambda)=\int f(x)e^{-2\pi i\lambda x}\,dx$.

---

## 0. Results at a glance

**Theorem 3 (AB3′)** [proved; input: Tikhonov–Yuditskii 2020, Theorem 1.1].

*Hypotheses.* $E,\Sigma\subset\mathbb R$ are measurable with $|E|,|\Sigma|<\infty$, and one of them is a bounded interval. The other set is arbitrary: it may be unbounded, with infinitely many components, or Cantor-like.

*Conclusion.* For every $\delta>0$,
$$C'(E,\Sigma)\ \le\ \frac{\cosh^2\!\big(\frac\pi2(1+\delta)T\big)}{\delta}\ \le\ \frac{e^{\pi(1+\delta)T}}{\delta}.$$
Consequently, for $T>0$ and every $\eta>0$:
$$C'(E,\Sigma)\le e\pi T\,e^{\pi T},\qquad C(E,\Sigma)\le 2e\pi T\,e^{\pi T}+\tfrac32,\qquad C(E,\Sigma)\le\Big(\frac{2\pi}{\eta}+\frac32\Big)e^{(\pi+\eta)T}.$$

So AB3′ holds with $A_\eta=\frac{2\pi}\eta+\frac32$. The exponent $\pi$ is sharp. For $E=\Sigma=[-a,a]$ with $T\ge4/\pi$, AB1 gives $C\ge e^{\pi T}/(5\pi T)$ (`constructor_A.md` Theorem 7.1(d), audited VALID).

In the language of `NOTE.md` [proved; input: TY]: the corrected conjecture $C\le A_\delta e^{(\pi+\delta)\mu(E)\mu(\Sigma)}$ (AB3) holds whenever one of the two sets is an interval. Nazarov's literal $\frac\pi2$ version is false already for two intervals, by AB1.

A second, independent proof (Theorem 4, §5) uses Nazarov's random periodization with Tikhonov–Yuditskii's Theorem 1.2 in place of his Turán lemma. It gives the same exponent $\pi+\eta$, with a worse $A_\eta$.

| id | claim | tag | where |
|---|---|---|---|
| R1 | Exact citation, statements and hypotheses of Tikhonov–Yuditskii (TY), Theorems 1.1 and 1.2 | [source-checked]; journal pagination [metadata only] | §2 |
| R2 | Chebyshev facts: $\mathfrak T_k(x)$ is nondecreasing in $k$ for $x\ge1$, and $\mathfrak T_k(\sec u)\le\cosh(ku\sec u)$ | [proved] | §1.3 |
| R3 | **Lemma 2.** If $f\in L^1$ vanishes off an interval of length $2a$ and $\lvert\hat f\rvert\le1$ off $U$, then $\sup\lvert\hat f\rvert\le\cosh(\pi a\lvert U\rvert)$. Sharp. | [proved; input: TY Thm 1.1]; sharpness [proved, uses Paley–Wiener] | §3 |
| R4 | **Corollary 2a.** Sharp uniform Remez inequality for bounded entire functions of exponential type $\sigma$: $\sup_{\mathbb R}\lvert F\rvert\le\cosh(\sigma\lvert U\rvert/2)\sup_{\mathbb R\setminus U}\lvert F\rvert$, with equality attained | [proved; input: TY Thm 1.1, Paley–Wiener] | §3.3 |
| R5 | **Theorem 3 (AB3′)**, as above | [proved; input: TY Thm 1.1] | §4 |
| R6 | **Theorem 4.** Second proof through Nazarov's reduction. This is the hostile audit's Proposition 12.2′, re-derived in full. | [proved; input: TY Thm 1.2] | §5 |
| R7 | Normalization conversions in both proofs; consistency with AB1 and with the extremal functions | [proved] | §6 |
| R8 | Blind reconstructor's Theorem A (intervals): $C'\le e^{\pi T}$, $C\le2e^{\pi T}+\frac32$ | re-checked: **CORRECT** | §8.1 |
| R9 | Blind reconstructor's Lemma R and Theorem D (exponent $\pi^2/2+\delta$) | re-checked: **CORRECT**; now superseded by R5 | §8.2 |
| R10 | Sanity checks of TY (1.4), Lemma 2, Theorem 3 and Theorem A | [numerical] | §9 |
| R11 | AB3′ is not stated in any source searched | **NEW AS FAR AS WE CAN TELL**; folklore risk **moderate** | §10 |
| R12 | Corollary 2a is not stated in any source searched. A 2026 survey says the uniform Remez problem is solved only for algebraic and trigonometric polynomials. | not found; folklore risk **high**; key sources [not checked] | §10 |

Still open; this file does not change these:

- The sharp form $O((1+T)e^{\pi T})$ when one set is an interval. It is [conditional on Abreu–Speckbacher 2026, Theorem 1.1], an unrefereed preprint (`constructor_A.md` §12.1).
- Exponent $\pi$ for two general sets, which is AB3 in general.

---

## 1. Notation and elementary facts

### 1.1 Conventions [source-checked against `constructor_A.md` §1 and the draft, lines 517–541 and 1856–1878]

- $\hat f(\lambda)=\int_{\mathbb R}f(x)e^{-2\pi i\lambda x}dx$. This is unitary on $L^2$ (Plancherel with constant 1).
- $P_Ef=\mathbf 1_Ef$ and $P_{\hat\Sigma}=\mathcal F^{-1}M_{\mathbf 1_\Sigma}\mathcal F$.
- $D(f)=\int_{\mathbb R\setminus E}|f|^2+\int_{\mathbb R\setminus\Sigma}|\hat f|^2$.
- $C(E,\Sigma)=\sup_{f\ne0}\|f\|^2/D(f)$.
- $C'(E,\Sigma)=\sup_{0\ne f\in L^2(E)}\int_\Sigma|\hat f|^2\big/\int_{\mathbb R\setminus\Sigma}|\hat f|^2$, with $0/0:=0$.
- $\gamma(E,\Sigma)=\|P_EP_{\hat\Sigma}\|$.
- "Interval" means a bounded interval of positive length. Endpoints are irrelevant, since none of these quantities sees null sets.
- In the angular normalization $\int fe^{-i\omega x}dx$ the frequency set is $\Sigma_\omega=2\pi\Sigma$. So $\pi T=\frac12|E|\,|\Sigma_\omega|$, and the sharp exponent reads $\frac12|E||\Sigma_\omega|$ there [proved: $|\Sigma_\omega|=2\pi|\Sigma|$].

### 1.2 Facts used from earlier files (each audited VALID)

**(F1)** [proved: `constructor_A.md` Proposition 2.1 and Corollary 2.2; audited VALID in `audit_hostile.md` §2.1 and in the blind reconstruction, P2.1]. If $|E|,|\Sigma|>0$, then
$$C=\frac1{1-\gamma},\qquad C'=\frac{\gamma^2}{1-\gamma^2}\qquad(\text{both }+\infty\text{ iff }\gamma=1),$$
and, if $\gamma<1$,
$$C=1+C'+\sqrt{C'(C'+1)}\le2C'+\tfrac32 .$$

For self-containedness, here are the two facts used below [proved], following the blind reconstruction §2.2.

- For a unit $f\in L^2(E)$ we have $\int_\Sigma|\hat f|^2=\|P_{\hat\Sigma}f\|^2$, and $\sup_f\|P_{\hat\Sigma}f\|=\|P_{\hat\Sigma}P_E\|=\gamma$. Since $t\mapsto t/(1-t)$ is increasing, $C'=\gamma^2/(1-\gamma^2)$.
- For a unit $f\in L^2(\mathbb R)$, put $x=P_Ef$, $y=P_{\hat\Sigma}f$ and $s=\|x\|^2+\|y\|^2$.
  - Then $s=\langle f,x+y\rangle\le\|x+y\|$.
  - Also $|\langle x,y\rangle|=|\langle x,P_EP_{\hat\Sigma}y\rangle|\le\gamma\|x\|\|y\|\le\gamma s/2$.
  - Hence $s^2\le\|x+y\|^2\le(1+\gamma)s$, and $D(f)=2-s\ge1-\gamma$.
  - So $C\le\frac1{1-\gamma}=(1+\gamma)(1+C')=1+C'+\sqrt{C'(1+C')}\le2C'+\frac32$.

**(F2)** [proved: `constructor_A.md` Lemma 3.1; audited VALID].

- $\gamma$, $C$ and $C'$ are invariant under translating $E$ and under translating $\Sigma$ (modulating $f$).
- $\gamma(E,\Sigma)=\gamma(\Sigma,-E)$. Hence, by (F1), $C'(E,\Sigma)=C'(\Sigma,-E)$ and $C(E,\Sigma)=C(\Sigma,-E)$.
- The identity for $C$ also follows directly from $g=\hat f$, $\hat g(x)=f(-x)$ (blind reconstruction §2.1(ii)).

**(F3) AB1** [proved: `constructor_A.md` Theorem 7.1(d); audited VALID]. For intervals with $T\ge4/\pi$,
$$C(E,\Sigma)\ge\frac{e^{\pi T}}{5\pi T},\qquad C'(E,\Sigma)\ge\frac{e^{\pi T}}{5\pi T}-1 .$$

### 1.3 Chebyshev polynomials

$\mathfrak T_k(x)=\frac12\big((x+\sqrt{x^2-1})^k+(x-\sqrt{x^2-1})^k\big)$, so $\mathfrak T_k(x)=\cosh(k\,\mathrm{arccosh}\,x)$ for $x\ge1$.

**Lemma 1** [proved].

- (a) For fixed $x\ge1$, $k\mapsto\mathfrak T_k(x)$ is nondecreasing on $\{0,1,2,\dots\}$.
- (b) For $0\le u<\pi/2$: $\mathrm{arccosh}(\sec u)=\log(\sec u+\tan u)=\int_0^u\sec t\,dt\le u\sec u$.
- (c) For $0\le u<\pi/2$ and $k\ge0$: $\mathfrak T_k(\sec u)\le\cosh(ku\sec u)\le e^{ku\sec u}$.
- (d) $\cosh$ is increasing on $[0,\infty)$, and $\cosh^2y\le e^{2y}$ for $y\ge0$.

*Proof.*

- (a) $\cosh$ is increasing on $[0,\infty)$, and $\mathrm{arccosh}\,x\ge0$.
- (b) $\mathrm{arccosh}\,y=\log(y+\sqrt{y^2-1})$ for $y\ge1$, and $\sqrt{\sec^2u-1}=\tan u$ on $[0,\pi/2)$. Next, $\frac d{du}\log(\sec u+\tan u)=\sec u$, and the value at $u=0$ is $0$. Finally, $\sec$ is increasing on $[0,\pi/2)$.
- (c) follows from (b) and (d).
- (d) $\cosh y\le e^y$. $\square$

---

## 2. The Tikhonov–Yuditskii theorem

**Citation.** S. Tikhonov and P. Yuditskii, *Sharp Remez inequality*, Constructive Approximation **52** (2020), no. 2, 233–246.

- DOI 10.1007/s00365-019-09473-2; published online 1 July 2019, in print October 2020.
- arXiv:1809.09726 [math.CA]: v1 25 Sep 2018, v2 20 Oct 2018, 12 pages; MSC 41A17, 41A44, 30C35, 41A50.

**What was verified, and how.**

- The theorem statements below are quoted from the arXiv v2 LaTeX source (`remez11.tex`, environments `original` and `thmain`) [source-checked].
- The numbering was checked against the compiled v2 PDF [source-checked]: Theorem 1.1 has hypothesis (1.1) and conclusion (1.4); Theorem 1.2 has (1.5) and (1.6).
- Journal, volume, issue, pages and dates come from the DOI registry record [metadata only].
- The publisher's landing page returned a script challenge, so the typeset journal version was not compared line by line [not checked]. A search-engine snippet of the published text shows the same numbering, Theorem 1.1 with (1.4) [metadata only].
- The citation index lists 21 citing works; the DOI registry counts 14 [metadata only].

**TY's notation.**

- $\mathfrak N_n=\{Q_n(x)=\sum_{|k|\le n}c_ke^{ikx}:\ c_k\in\mathbb C\}$ for $n\in\mathbb N$: complex trigonometric polynomials of degree at most $n$.
- $|B|$ is Lebesgue measure, and $\mathfrak T_n$ is the Chebyshev polynomial of §1.3.
- $\mathbb T$ is the unit circle, with arc-length measure of total mass $2\pi$.

**TY Theorem 1.1** (verbatim up to typography). *Let $Q\in\mathfrak N_n$ be such that*
$$\bigl|\{x\in[0,2\pi):|Q(x)|\le1\}\bigr|\ge2\pi-s\tag{1.1}$$
*holds for some $0<s<2\pi$. Then*
$$\|Q\|_{C[0,2\pi)}\le\mathfrak T_{2n}\Big(\sec\frac s4\Big).\tag{1.4}$$
*Moreover the equality holds if and only if $Q(x)=e^{ic_1}\mathfrak T_{2n}\big(\sec\frac s4\cos\frac{x-c_0}2\big)$, $c_0,c_1\in\mathbb R$.*

**TY Theorem 1.2** ("our main result", verbatim up to typography). *Let $P_n(\zeta)$ be an algebraic polynomial of degree $n$ bounded by one on a subset $E$ of the unit circle $\mathbb T$. If $|E|\ge2\pi-s$ for some $0<s<2\pi$, then*
$$\sup_{\zeta\in\mathbb T}|P_n(\zeta)|\le\mathfrak T_n\Big(\sec\frac s4\Big).\tag{1.5}$$
*Moreover, the equality holds if and only if $P_n(e^{iz})=e^{i(nz/2+c_1)}\mathfrak T_n\big(\sec\frac s4\cos\frac{z-c_0}2\big)$, $c_0,c_1\in\mathbb R$.* (1.6)

**Hypotheses, as they are used here.**

- Complex coefficients are allowed in both theorems.
- The sets are only required to be measurable. TY's Problem B reads "where $E\subset\mathbb T$ is a measurable set", and (1.1) is a measure condition on an arbitrary sublevel set. No openness, and no finiteness of the number of components, is assumed.
- $0<s<2\pi$, strictly.
- Theorem 1.1 is stated for $n\in\mathbb N$; degree $0$ is trivial.
- Theorem 1.2 is stated for exact degree $n$. For degree $d\le n$, the bound $\mathfrak T_d(\sec\frac s4)\le\mathfrak T_n(\sec\frac s4)$ follows from Lemma 1(a).

**Context** [source-checked, TY introduction].

- (1.4) "confirms a conjecture by Erdélyi" (J. Comput. Appl. Math. 47 (1993) 167–210), "also stated in" Ganzburg (Constr. Approx. 17 (2001) 275–306).
- Earlier bounds were $C(n,s)\le e^{4ns}$ for $s\le\pi/2$ (Erdélyi) and $e^{2ns}$ (Ganzburg).
- Erdélyi's arXiv:1809.07466, Theorem 2.3, is the input of `constructor_A.md` §12.2. It has $\sec(s/2)$ for complex polynomials and $s<\pi$, and $\sec(s/4)$ only for even polynomials.
- TY cite Nazarov's 1993 paper only for Remez constants on sets of large measure: $C(n,s)\le(A/(2\pi-s))^{2n}$ with $A=17$.
- They do not mention uncertainty principles, annihilating pairs, or Remez inequalities for entire functions on $\mathbb R$.

**Sanity check of the quoted statement** [numerical, §9 N1].

- The extremal $\mathfrak T_{2n}(\sec\frac s4\cos\frac x2)$ is a trigonometric polynomial of degree exactly $n$.
- It satisfies $|Q|\le1$ on a set of measure $2\pi-s$ and attains $\mathfrak T_{2n}(\sec\frac s4)$.
- 3000 random complex trigonometric polynomials obey (1.4).

---

## 3. A sharp Remez inequality for Fourier transforms of functions supported on an interval

### 3.1 Statement

**Lemma 2** [proved; input: TY Theorem 1.1].

*Hypotheses.*

- $a>0$, and $f\in L^1(\mathbb R)$ with $f=0$ a.e. outside an interval $I$ of length $|I|=2a$. Put $F:=\hat f$.
- $U\subset\mathbb R$ is measurable with $|U|<\infty$, and $|F(\lambda)|\le1$ for a.e. $\lambda\in\mathbb R\setminus U$.

*Conclusion.*
$$\sup_{\lambda\in\mathbb R}|F(\lambda)|\ \le\ \cosh(\pi a|U|)\ =\ \cosh\Big(\frac\pi2\,|I|\,|U|\Big).$$

### 3.2 Proof

*Step 0 (reductions).*

- Let $x_0$ be the centre of $I$, and put $f_0:=f(\cdot+x_0)$. Then $f_0$ vanishes a.e. off $[-a,a]$, and $\hat f_0(\lambda)=e^{2\pi i\lambda x_0}F(\lambda)$, so $|\hat f_0|=|F|$. Hence we may take $I=[-a,a]$.
- Replace $U$ by $U\cup N$ for a null set $N$. Then $|F|\le1$ at every point of $\mathbb R\setminus U$.
- If $|U|=0$, then $\mathbb R\setminus U$ is dense and $F$ is continuous, so $|F|\le1=\cosh0$.
- So assume $|U|>0$, and fix $\lambda_0\in\mathbb R$.

*Step 1 (smoothing).* Fix $\varepsilon>0$. Let $\chi_\varepsilon:=\varepsilon^{-1}\mathbf 1_{[-\varepsilon/2,\varepsilon/2]}$ and $\tau_\varepsilon:=\chi_\varepsilon*\chi_\varepsilon$, so that $\tau_\varepsilon(x)=\varepsilon^{-1}(1-|x|/\varepsilon)_+$. Then $\hat\chi_\varepsilon(\lambda)=\frac{\sin\pi\varepsilon\lambda}{\pi\varepsilon\lambda}$, and
$$\kappa_\varepsilon(\lambda):=\hat\tau_\varepsilon(\lambda)=\Big(\frac{\sin\pi\varepsilon\lambda}{\pi\varepsilon\lambda}\Big)^2,\qquad0\le\kappa_\varepsilon\le\min\{1,(\pi\varepsilon\lambda)^{-2}\},\qquad\kappa_\varepsilon(0)=1 .$$
Put $h:=f*\tau_\varepsilon$ and $\Phi:=\hat h=F\kappa_\varepsilon$ (convolution theorem in $L^1$). Then:

- (i) $h\in L^1$ by Young's inequality. Moreover $h$ is continuous: $|h(x)-h(x')|\le\|f\|_1\sup_y|\tau_\varepsilon(x-y)-\tau_\varepsilon(x'-y)|\le\|f\|_1|x-x'|/\varepsilon^2$.
- (ii) $h(x)=0$ for $|x|\ge a+\varepsilon$. Indeed, if $|y|\le a$ then $|x-y|\ge\varepsilon$, where $\tau_\varepsilon=0$.
- (iii) $|\Phi(\lambda)|\le\|f\|_1\min\{1,(\pi\varepsilon\lambda)^{-2}\}$, so $\Phi\in L^1$. Also $|\Phi|\le|F|\le1$ on $\mathbb R\setminus U$.
- (iv) Since $h\in L^1$ and $\hat h\in L^1$, Fourier inversion gives $h(x)=\int\Phi(\mu)e^{2\pi i\mu x}d\mu$ for a.e. $x$. Both sides are continuous in $x$, the right side by dominated convergence, so the identity holds for every $x$.

*Step 2 (periodization).* Let $P>\max\{2|\lambda_0|,\ |U|,\ 1/a\}$, and put $G(\lambda):=\sum_{j\in\mathbb Z}\Phi(\lambda+jP)$.

For $|\lambda|\le P/2$ and $j\ne0$ we have $|\lambda+jP|\ge|j|P/2$. So by (iii),
$$\sum_{j\ne0}|\Phi(\lambda+jP)|\le\sum_{j\ne0}\frac{4\|f\|_1}{\pi^2\varepsilon^2j^2P^2}=\frac{4\|f\|_1}{3\varepsilon^2P^2}=:\eta_P .$$
Hence the series converges absolutely and uniformly on $[-P/2,P/2]$. Therefore $G$ is continuous and $P$-periodic, and $|G(\lambda)-\Phi(\lambda)|\le\eta_P$ for $|\lambda|\le P/2$.

Since $\sum_j\int_{-P/2}^{P/2}|\Phi(\lambda+jP)|\,d\lambda=\|\Phi\|_1<\infty$, Fubini and (iv) give, for $m\in\mathbb Z$,
$$c_m:=\frac1P\int_{-P/2}^{P/2}G(\lambda)e^{-2\pi im\lambda/P}d\lambda=\frac1P\int_{\mathbb R}\Phi(\mu)e^{-2\pi im\mu/P}d\mu=\frac1P\,h\Big(-\frac mP\Big).$$

- Let $N:=\lfloor(a+\varepsilon)P\rfloor$, which is $\ge1$ since $P>1/a$. If $|m|>N$, then $|m|/P>a+\varepsilon$, so $c_m=0$ by (ii).
- The continuous periodic functions $G$ and $\sum_{|m|\le N}c_me^{2\pi im\lambda/P}$ have the same Fourier coefficients, so they coincide by the uniqueness theorem (Fejér).
- Hence
$$Q(\theta):=G\Big(\frac{P\theta}{2\pi}\Big)=\sum_{|m|\le N}c_me^{im\theta}\ \in\ \mathfrak N_N .$$

*Step 3 (Tikhonov–Yuditskii).* Let $B:=\{\theta\in[-\pi,\pi):P\theta/(2\pi)\in U\}$. Then
$$|B|=\frac{2\pi}P\Big|U\cap\Big[-\frac P2,\frac P2\Big)\Big|\le s:=\frac{2\pi|U|}P,$$
and $0<s<2\pi$ because $0<|U|<P$.

- For $\theta\in[-\pi,\pi)\setminus B$, the point $\lambda=P\theta/(2\pi)$ lies in $[-P/2,P/2)\setminus U$. So $|Q(\theta)|\le|\Phi(\lambda)|+\eta_P\le1+\eta_P$.
- $Q$ is $2\pi$-periodic, so $\big|\{\theta\in[0,2\pi):|Q(\theta)|\le1+\eta_P\}\big|\ge2\pi-s$.
- TY Theorem 1.1, applied to $Q/(1+\eta_P)\in\mathfrak N_N$, gives $\|Q\|_{C[0,2\pi)}\le(1+\eta_P)\,\mathfrak T_{2N}(\sec\frac s4)$.

*Step 4 (Chebyshev bound).* We have $s/4=\pi|U|/(2P)<\pi/2$, and $2N\cdot\frac s4\le(a+\varepsilon)P\cdot\frac{\pi|U|}P=\pi(a+\varepsilon)|U|$. So Lemma 1(c),(d) give
$$\|Q\|\le(1+\eta_P)\cosh\Big(\pi(a+\varepsilon)|U|\sec\frac{\pi|U|}{2P}\Big).$$

*Step 5 (conclusion).* We have $|\lambda_0|<P/2$ and $G(\lambda_0)=Q(2\pi\lambda_0/P)$. Hence
$$|F(\lambda_0)|\,\kappa_\varepsilon(\lambda_0)=|\Phi(\lambda_0)|\le|G(\lambda_0)|+\eta_P\le(1+\eta_P)\cosh\Big(\pi(a+\varepsilon)|U|\sec\frac{\pi|U|}{2P}\Big)+\eta_P .$$

- Let $P\to\infty$. Then $\eta_P\to0$ and $\sec\frac{\pi|U|}{2P}\to1$, so $|F(\lambda_0)|\kappa_\varepsilon(\lambda_0)\le\cosh(\pi(a+\varepsilon)|U|)$.
- Let $\varepsilon\to0$. Then $\kappa_\varepsilon(\lambda_0)\to1$. $\square$

### 3.3 Sharpness, and the form for entire functions

**Remark 3.1 (Lemma 2 is sharp)** [proved, using the Paley–Wiener theorem: Rudin, *Real and Complex Analysis*, 3rd ed., Theorem 19.3].

Rudin's statement: *if $\Psi$ is entire, $|\Psi(z)|\le Ce^{A|z|}$, and $\int_{\mathbb R}|\Psi|^2<\infty$, then $\Psi(z)=\int_{-A}^A\phi(t)e^{itz}dt$ for some $\phi\in L^2(-A,A)$.*

Let $r>0$ and $0<\varepsilon<a$, put $\sigma:=2\pi(a-\varepsilon)$, and let
$$\Psi(z):=\cos\big(\sigma\sqrt{z^2-r^2}\big)\,\kappa_\varepsilon(z),$$
where $\cos(\sigma\sqrt w)=\sum_k(-1)^k\sigma^{2k}w^k/(2k)!$ is entire in $w$.

- (i) $\Psi$ is entire. Its growth is controlled by $|\cos w|\le e^{|w|}$, $|\sqrt{z^2-r^2}|\le|z|+r$ and $|\kappa_\varepsilon(z)|\le4e^{2\pi\varepsilon|z|}$. Hence $|\Psi(z)|\le4e^{\sigma r}e^{2\pi a|z|}$.
- (ii) On $\mathbb R$, $|\Psi(x)|\le\cosh(\sigma r)\min\{1,(\pi\varepsilon x)^{-2}\}$, so $\Psi\in L^2(\mathbb R)$. For $|x|\ge r$ the square root is real, so $|\Psi(x)|\le1$.
- (iii) Paley–Wiener with $A=2\pi a$, together with the substitution $t=-2\pi x$, gives $\Psi=\hat h$ with $h(x):=2\pi\phi(-2\pi x)\mathbf 1_{[-a,a]}(x)$. This $h$ lies in $L^2\cap L^1$ and vanishes off $[-a,a]$.
- (iv) $\Psi(0)=\cos(i\sigma r)=\cosh(2\pi(a-\varepsilon)r)$. Lemma 2 with $U=(-r,r)$ allows $\cosh(2\pi ar)=\cosh(\pi a|U|)$.

Letting $\varepsilon\to0$: for every $a,r>0$ the supremum in Lemma 2 over admissible $f$, with $U=(-r,r)$, equals $\cosh(\pi a|U|)$. So the constant cannot be lowered, as a function of $(a,|U|)$. In particular there is no hidden factor-2 error in the conversion of §6.

**Corollary 2a (sharp uniform Remez inequality for exponential type)** [proved; input: TY Theorem 1.1 and Rudin Theorem 19.3].

*Hypotheses.*

- $\sigma\ge0$, and $F$ is entire of exponential type at most $\sigma$: for every $\eta>0$ there is $C_\eta$ with $|F(z)|\le C_\eta e^{(\sigma+\eta)|z|}$.
- $F$ is bounded on $\mathbb R$.
- $U\subset\mathbb R$ is measurable with $|U|<\infty$.

*Conclusion.*
$$\sup_{\mathbb R}|F|\ \le\ \cosh\Big(\frac{\sigma|U|}2\Big)\,\sup_{\mathbb R\setminus U}|F| .$$

*Equality case.* Equality holds for $F(z)=\cos(\sigma\sqrt{z^2-r^2})$ and $U=(-r,r)$. Thus $\cosh(\sigma u/2)$ is the exact Remez constant for the class of bounded entire functions of type $\le\sigma$ and exceptional sets of measure $u$.

*Proof.* Let $M:=\sup_{\mathbb R\setminus U}|F|$.

- If $M=0$, then $F$ vanishes on a set of positive measure, so $F\equiv0$.
- Otherwise replace $F$ by $F/M$, so that $|F|\le1$ off $U$.
- For $\varepsilon,\eta>0$, the function $F\kappa_\varepsilon$ is entire with $|F\kappa_\varepsilon(z)|\le4C_\eta e^{(\sigma+\eta+2\pi\varepsilon)|z|}$, and on $\mathbb R$ it is bounded by $\sup_{\mathbb R}|F|\cdot\min\{1,(\pi\varepsilon x)^{-2}\}\in L^2$.
- By Rudin's Theorem 19.3 and the substitution of Remark 3.1(iii), $F\kappa_\varepsilon=\hat h$ for some $h\in L^1$ vanishing off $[-a',a']$, where $a'=\frac{\sigma+\eta}{2\pi}+\varepsilon$.
- Since $|F\kappa_\varepsilon|\le|F|\le1$ off $U$, Lemma 2 gives $|F(\lambda)|\kappa_\varepsilon(\lambda)\le\cosh(\pi a'|U|)$.
- Let $\eta,\varepsilon\to0$.

For the equality case: $\cos(\sigma\sqrt{z^2-r^2})$ is entire, of type $\sigma$ and bounded on $\mathbb R$ by $\cosh\sigma r$. Its modulus is $\le1$ off $(-r,r)$, with equality at $\pm r$, and its value at $0$ is $\cosh(\sigma r)$. $\square$

**Remark 3.2 (comparison with the blind reconstructor's Lemma R)** [proved].

- In the blind reconstructor's notation ($\sigma=2\pi a$, $U$ open), Lemma R gives $\sup|F|\le m\,e^{(\pi/4)\sigma|U|}$.
- Lemma 2 gives $\sup|F|\le m\cosh(\sigma|U|/2)\le m\,e^{\sigma|U|/2}$, for every measurable $U$, and this is sharp. The ratio of exponents is $\pi/2$, which is exactly the loss that file attributes to its majorant $V$.
- Lemma 2 supplies precisely the estimate that their [not proved] remark after Theorem D needed: it yields exponent $\pi+\delta$ (§4).
- Lemma 2 is obtained here from TY, not from the symmetrization estimate $\sup h_U\le|U|/2$, which is still not claimed.

---

## 4. Theorem 3 (AB3′): proof

The statement is in §0. The proof follows the skeleton of the blind reconstructor's Theorem D: Chebyshev, then a Remez-type lemma, then §2.2(b). Their Lemma R is replaced by Lemma 2. Because Lemma 2 accepts measurable exceptional sets, no outer-regularity step is needed.

*Step 0 (trivial cases).*

- If $|E|=0$, then $L^2(E)=\{0\}$ and $C'=0$. If $|\Sigma|=0$, then $\int_\Sigma|\hat f|^2=0$ and $C'=0$.
- In both cases $D(f)\ge\|f\|^2$, so $C\le1$, and all the claimed bounds hold.
- So assume $|E|,|\Sigma|>0$, hence $T>0$.

*Step 1 ($E$ is an interval).*

1. By (F2), translate so that $E=[-a,a]$ with $a=|E|/2$.
2. Let $0\ne f\in L^2(E)$. Then $f\in L^1$ by Cauchy–Schwarz. Moreover $F:=\hat f$ is the restriction to $\mathbb R$ of the entire function $z\mapsto\int_{-a}^af(x)e^{-2\pi izx}dx$.
3. Put $\tau:=\int_{\mathbb R\setminus\Sigma}|F|^2$. Then $\tau>0$. Otherwise $F=0$ a.e. on $\mathbb R\setminus\Sigma$, a set of infinite measure. Then the zero set of $F$ is uncountable, so $F\equiv0$ and $f=0$ by Plancherel.
4. Fix $\delta>0$, and put $\lambda_*:=\tau/(\delta|\Sigma|)$ and $A:=\{\lambda\in\mathbb R\setminus\Sigma:\ |F(\lambda)|^2>\lambda_*\}$. $A$ is measurable since $F$ is continuous. By Chebyshev's inequality,
$$|A|\le\lambda_*^{-1}\int_A|F|^2\le\tau/\lambda_*=\delta|\Sigma| .$$
5. Let $U:=\Sigma\cup A$. Then $U$ is measurable, $|U|\le(1+\delta)|\Sigma|<\infty$, and $|F|^2\le\lambda_*$ on $\mathbb R\setminus U$.
6. Apply Lemma 2 to $f/\sqrt{\lambda_*}$, whose support interval has length $2a=|E|$. With Lemma 1(d),
$$\sup_{\mathbb R}|F|^2\le\lambda_*\cosh^2(\pi a|U|)\le\lambda_*\cosh^2\Big(\frac\pi2(1+\delta)|E||\Sigma|\Big).$$
7. Therefore
$$\int_\Sigma|F|^2\le|\Sigma|\sup_{\mathbb R}|F|^2\le|\Sigma|\lambda_*\cosh^2\Big(\frac\pi2(1+\delta)T\Big)=\frac{\cosh^2(\frac\pi2(1+\delta)T)}\delta\int_{\mathbb R\setminus\Sigma}|F|^2 .$$
Since $f$ was arbitrary, this is the first claim. The second inequality, $\cosh^2y\le e^{2y}$, is Lemma 1(d).

*Step 2 ($\Sigma$ is an interval and $E$ is arbitrary).*

- By (F2), $C'(E,\Sigma)=C'(\Sigma,-E)$.
- The pair $(\Sigma,-E)$ has the interval $\Sigma$ as time set and the arbitrary set $-E$ as frequency set, with $|\Sigma||-E|=T$. So Step 1 applies.
- Step 1 for $(\Sigma,-E)$ also gives $C'(\Sigma,-E)<\infty$, hence $\gamma<1$. The Amrein–Berthier theorem is not needed.

*Step 3 (constants).*

- Take $\delta=1/(\pi T)$. Then $\delta^{-1}e^{\pi(1+\delta)T}=\pi T\,e^{\pi T+1}=e\pi T\,e^{\pi T}$.
- Since $C'<\infty$, we have $\gamma<1$. By (F1), $C\le2C'+\frac32\le2e\pi Te^{\pi T}+\frac32$.
- Take $\delta=\eta/\pi$. Then $C'\le\frac\pi\eta e^{(\pi+\eta)T}$, and $C\le\frac{2\pi}\eta e^{(\pi+\eta)T}+\frac32\le(\frac{2\pi}\eta+\frac32)e^{(\pi+\eta)T}$.

*Step 4 (sharpness).*

- By (F3), $C(E,\Sigma)\,e^{-wT}\ge e^{(\pi-w)T}/(5\pi T)\to\infty$ along $E=\Sigma=[-a,a]$, $a\to\infty$, for every $w<\pi$.
- So no bound $C\le Ae^{wT}$ with $w<\pi$ holds, even for pairs of intervals. The same is true for $C'$. $\square$

**Remark 4.1 (equivalent sampling form)** [proved].

- Let $\Sigma$ be an interval and $|E|<\infty$. Then $1+C'(E,\Sigma)=1/(1-\gamma^2)$ is the best constant $K$ in
$$\|g\|_2^2\le K\int_{\mathbb R\setminus E}|g|^2\qquad\text{for all }g\in PW_\Sigma=\{g\in L^2:\hat g=0\text{ a.e. off }\Sigma\}.$$
This follows from Proposition 2.1(a) of `constructor_A.md` with $P=P_{\hat\Sigma}$, $Q=P_E$, since $\sup_{g\in PW_\Sigma,\|g\|=1}\|P_Eg\|=\gamma$.
- So Theorem 3 says: the complement of any set of finite measure is a sampling set for $PW_\Sigma$, with constant $\le1+e\pi|E||\Sigma|\,e^{\pi|E||\Sigma|}$, and the exponent $\pi$ cannot be lowered.
- In terms of the angle: $1-\gamma(E,\Sigma)^2\ge(1+e\pi Te^{\pi T})^{-1}$ whenever one set is an interval.

**Remark 4.2 (inputs)** [proved]. The proof uses only:

- TY Theorem 1.1;
- Plancherel, Fourier inversion and the uniqueness of Fourier coefficients;
- Chebyshev's inequality;
- the elementary two-projection facts (F1)–(F2).

It uses neither the Abreu–Speckbacher preprint nor Erdélyi's theorem.

**Remark 4.3 (polynomial factor; not needed for AB3′).**

- For two intervals, the truth is $C'\sim e^{\pi T}/(2\pi\sqrt{2T})$ [conditional on Fuchs 1964 as quoted in `constructor_A.md` Remark 7.3].
- The blind reconstructor's Theorem A gives $C'\le e^{\pi T}$ [re-checked, §8.1].
- Theorem 3 loses a factor of order $T^{3/2}$ against the truth. The loss comes from the Chebyshev step and from $\int_\Sigma\le|\Sigma|\sup$.

---

## 5. Second proof: Nazarov's random periodization plus TY Theorem 1.2 (Route A)

This is the hostile audit's Proposition 12.2′ (`audit_hostile.md` §3.4), written out completely. Each step was re-derived for this file. It shows how TY combines with Nazarov's own reduction: the draft's Lemma 2.1 (line 1703), Proposition 2.2 (line 1783), and the statement and proof of Theorem 2.2 (lines 1970–2063). His Turán lemma is replaced by TY Theorem 1.2. This replacement is possible only because, when $\Sigma$ is an interval, the sampled frequencies form a block of consecutive integers.

**Theorem 4** [proved; input: TY Theorem 1.2].

*Hypotheses.*

- $\Sigma$ is a bounded interval of length $\ell>0$, and $E$ is measurable with $0<|E|<\infty$. Put $T=\ell|E|$.
- $\delta\in(0,1]$ and $a>0$ satisfy $\beta:=(1+2\delta)a<1$.

*Conclusion.*
$$C'(E,\Sigma)\le\frac{2(1+\delta)(1+2\delta)}{\delta^2}\cdot\frac T{a^2}\cdot\exp\Big(\pi(1+2\delta)\sec\Big(\frac\pi2(1+2\delta)a\Big)\,T\Big).$$
The same bound holds when $E$ is the interval and $\Sigma$ is arbitrary with $0<|\Sigma|<\infty$, by (F2).

*Proof.*

*Step 0 (pointwise reduction).*

- Let $f\in L^2(E)$. Then $f\in L^1$ and $\hat f$ is continuous. Put $\tau:=\int_{\mathbb R\setminus\Sigma}|\hat f|^2$.
- If $\tau=0$, then $\hat f=0$ a.e. off the bounded interval $\Sigma$. So $f(x)=\int_\Sigma\hat f(\lambda)e^{2\pi i\lambda x}d\lambda$ a.e., and the right side extends to an entire function of $x$. That function vanishes a.e. on $\mathbb R\setminus E$, a set of infinite measure, so $f=0$. Assume $\tau>0$ from now on.
- Let $\Theta$ be the right-hand side of the claim. It suffices to show $|\hat f(y)|^2\le\Theta\,\tau/\ell$ for every $y\in\Sigma$, and then integrate over $\Sigma$.
- Replacing $f$ by $f(x)e^{2\pi ixy}$, which is still in $L^2(E)$, and $\Sigma$ by $\Sigma-y$ changes neither $\tau$ nor $|\hat f(y)|$. So assume $y=0\in\Sigma$.

*Step 1 (periodization).* Let $\varepsilon:=a/|E|$, let $v$ be uniform on $(1,1+\delta)$, and put
$$g(t):=(\varepsilon v)^{-1/2}\sum_{k\in\mathbb Z}f\Big(\frac{k+t}{\varepsilon v}\Big),\qquad t\in[0,1).$$

- $g\in L^1(0,1)$, with $\int_0^1|g|\le(\varepsilon v)^{1/2}\|f\|_1$.
- By Fubini, $\hat g_m=\sqrt{\varepsilon v}\,\hat f(m\varepsilon v)$.
- Up to a null set, $\{g\ne0\}$ lies in the image of $\varepsilon vE$ in $\mathbb R/\mathbb Z$. Hence $\mathcal Z:=\{t:g(t)=0\}$ satisfies $|\mathcal Z|\ge1-\varepsilon v|E|\ge1-(1+\delta)a$.

*Step 2 (frequency block).* $\mathcal M:=\{m:m\varepsilon v\in\Sigma\}=\mathbb Z\cap(\varepsilon v)^{-1}\Sigma$ is a block of $n$ consecutive integers containing $0$. Moreover $n\le\ell/(\varepsilon v)+1\le T/a+1$.

*Step 3 (lattice averaging).* For measurable $h\ge0$,
$$\mathbb E\sum_{m\ne0}\varepsilon v\,h(m\varepsilon v)\le D_\delta\int_{\mathbb R}h,\qquad D_\delta:=\frac{(1+\delta)(1+2\delta)}\delta .$$

*Proof of the averaging bound.*

- For $m\ge1$, substituting $u=m\varepsilon v$ gives $\int_1^{1+\delta}\varepsilon v\,h(m\varepsilon v)dv=\frac1{m^2\varepsilon}\int_{m\varepsilon}^{(1+\delta)m\varepsilon}u\,h(u)du$.
- By Tonelli, the sum over $m\ge1$ is $\int_0^\infty h(u)\,\frac u\varepsilon\sum_{m\in J(u)}m^{-2}\,du$, where $J(u)=\{m\ge1:\frac u{(1+\delta)\varepsilon}\le m\le\frac u\varepsilon\}$.
- $J(u)=\emptyset$ for $u<\varepsilon$. For $u\ge\varepsilon$, $\#J(u)\le\frac{u\delta}{(1+\delta)\varepsilon}+1$ and $m^{-2}\le(\frac{(1+\delta)\varepsilon}u)^2$ on $J(u)$. Hence $\frac u\varepsilon\sum_{J(u)}m^{-2}\le\delta(1+\delta)+(1+\delta)^2\frac\varepsilon u\le(1+\delta)(1+2\delta)$.
- Divide by $\delta$, the length of the range of $v$, and add the symmetric terms $m\le-1$.

*Applications.*

- With $h=|\hat f|^2\mathbf 1_{\mathbb R\setminus\Sigma}$: since $m\notin\mathcal M\iff m\varepsilon v\notin\Sigma$ and $0\in\mathcal M$, the quantity $X:=\sum_{m\notin\mathcal M}|\hat g_m|^2$ equals $\sum_{m\ne0}\varepsilon v\,h(m\varepsilon v)$. So $\mathbb EX\le D_\delta\tau$.
- With $h=|\hat f|^2$: $\mathbb E\sum_m|\hat g_m|^2\le(1+\delta)\varepsilon|\hat f(0)|^2+D_\delta\|f\|_2^2<\infty$.

*Step 4 (choice of $v$).*

- By Markov's inequality, $X\le2D_\delta\tau$ with probability at least $\frac12$, and $\sum_m|\hat g_m|^2<\infty$ almost surely. Fix such a $v$.
- Then $g\in L^2(0,1)$: an $L^1$ function with square-summable coefficients equals the $L^2$ sum of its Fourier series, by uniqueness of coefficients.
- Write $g=p+q$, with $p(t):=\sum_{m\in\mathcal M}\hat g_me^{2\pi imt}$ and $\|q\|_{L^2(0,1)}^2=X$.

*Step 5 (a large set where $p$ is small).*

- On $\mathcal Z$ we have $p=-q$, so $\int_{\mathcal Z}|p|^2\le X$.
- If $X=0$, the trigonometric polynomial $p$ vanishes on $\mathcal Z$, which has positive measure. So $p\equiv0$, and $\hat f(0)=\hat g_0/\sqrt{\varepsilon v}=0$.
- If $X>0$, put $K:=1/(\delta a)$ and $\mathcal Z':=\{t\in\mathcal Z:|p(t)|^2\le KX\}$. Chebyshev gives $|\mathcal Z\setminus\mathcal Z'|\le1/K=\delta a$. So $|\mathcal Z'|\ge1-(1+\delta)a-\delta a=1-\beta>0$.

*Step 6 (TY Theorem 1.2).*

- Write $\mathcal M=\{m_0,\dots,m_0+n-1\}$ and $P(\zeta):=\sum_{j=0}^{n-1}\hat g_{m_0+j}\zeta^j$. This is an algebraic polynomial of degree $d\le n-1$, with $|P(e^{2\pi it})|=|p(t)|$.
- On $\{e^{2\pi it}:t\in\mathcal Z'\}$, a set of arc length $2\pi|\mathcal Z'|\ge2\pi-s$ with $s:=2\pi\beta\in(0,2\pi)$, we have $|P|\le\sqrt{KX}$.
- TY Theorem 1.2 applied to $P/\sqrt{KX}$ (trivial if $d=0$), together with Lemma 1(a), gives
$$\sup_{[0,1)}|p|\le\mathfrak T_{n-1}\Big(\sec\frac{\pi\beta}2\Big)\sqrt{KX}.$$

*Step 7 (Chebyshev bound).*

- Lemma 1(c) with $u=\pi\beta/2<\pi/2$ gives $\mathfrak T_{n-1}(\sec\frac{\pi\beta}2)^2\le\exp\big(\pi(n-1)\beta\sec\frac{\pi\beta}2\big)$.
- Moreover $(n-1)\beta\le\frac Ta(1+2\delta)a=(1+2\delta)T$.

*Step 8 (conclusion).*

- Since $0\in\mathcal M$ and $v\ge1$,
$$\varepsilon|\hat f(0)|^2\le\varepsilon v|\hat f(0)|^2=|\hat g_0|^2=\Big|\int_0^1p\Big|^2\le\sup|p|^2\le\mathfrak T_{n-1}^2\,K\,2D_\delta\tau .$$
- Since $K/\varepsilon=|E|/(\delta a^2)$ and $|E|=T/\ell$, this gives $|\hat f(0)|^2\le\frac{2D_\delta}\delta\cdot\frac T{\ell a^2}\,\mathfrak T_{n-1}^2\,\tau\le\Theta\,\tau/\ell$. $\square$

**Corollary 4a** [proved]. Theorem 4 also gives AB3′, with exponent $\pi+\eta$, by the hostile audit's recipe.

- Take $\eta\le1$ and $\delta=\eta/(8\pi)$, and choose $a$ so small that $\sec(\frac\pi2(1+2\delta)a)\le1+\frac\eta{8\pi}$.
- Then $\pi(1+2\delta)\sec(\cdot)\le\pi+\frac{3\eta}8+\frac{\eta^2}{32\pi}\le\pi+\frac\eta2$.
- The factor $T\le\frac2{e\eta}e^{\eta T/2}$ is absorbed.
- The resulting $A_\eta$ is of order $\eta^{-4}$, because $a\asymp\sqrt\eta$. Theorem 3's $A_\eta=\frac{2\pi}\eta+\frac32$ is much better.

---

## 6. Normalization conversions [proved]

### 6.1 Route B (Lemma 2 from TY Theorem 1.1)

| quantity | circle (TY 1.1) | line (Lemma 2) |
|---|---|---|
| variable | $\theta\in[-\pi,\pi)$ | $\lambda=P\theta/(2\pi)\in[-P/2,P/2)$ |
| measure | $d\theta$ | $d\theta=\frac{2\pi}P\,d\lambda$ |
| frequencies | $e^{im\theta}$, $\lvert m\rvert\le N$ | $e^{2\pi im\lambda/P}$, coefficient $c_m=P^{-1}h(-m/P)$, nonzero only if $\lvert m\rvert/P\le a+\varepsilon$ |
| degree | $N$ | $\lfloor(a+\varepsilon)P\rfloor$ |
| exceptional measure | $s$ | $2\pi\lvert U\rvert/P$ |
| constant | $\mathfrak T_{2N}(\sec\frac s4)$ | $\le\cosh(2N\frac s4\sec\frac s4)\to\cosh(\pi a\lvert U\rvert)$ |

- The governing product is (degree)$\times\frac s2=(a+\varepsilon)P\cdot\pi|U|/P\to\pi a|U|$.
- Since $f$ is supported in $[-a,a]$, in Nazarov's normalization $F$ has exponential type $\sigma=2\pi a$, so Lemma 2 reads $\cosh(\sigma|U|/2)$.
- For AB3′, $\sup|F|^2\le\lambda_*\cosh^2(\pi a|U|)\le\lambda_*e^{2\pi a|U|}=\lambda_*e^{\pi|E||U|}$ with $|U|\le(1+\delta)|\Sigma|$. This gives the exponent $\pi(1+\delta)T$.

### 6.2 Independent check through the extremals [proved, elementary limit]

Take TY's extremal polynomial with $N=\lfloor aP\rfloor$ and $s=2\pi\cdot2r/P$ (so $|U|=2r$), and evaluate it at $\theta=2\pi\lambda/P$.

- Its argument is $1+w_P(\lambda)$, where $w_P(\lambda)=\sec\frac{\pi r}P\cos\frac{\pi\lambda}P-1=\frac{\pi^2}{2P^2}(r^2-\lambda^2)+O(P^{-4})$.
- If $w>0$, then $\mathfrak T_{2N}(1+w)=\cosh(2N\,\mathrm{arccosh}(1+w))$ with $\mathrm{arccosh}(1+w)=\sqrt{2w}\,(1+O(w))$. If $w<0$, then $\mathfrak T_{2N}(1+w)=\cos(2N\arccos(1+w))$ with $\arccos(1+w)=\sqrt{2|w|}\,(1+O(|w|))$.
- So $Q_P(2\pi\lambda/P)\to\cosh(2\pi a\sqrt{r^2-\lambda^2})=\cos(2\pi a\sqrt{\lambda^2-r^2})$, because $2N\sqrt{2|w_P|}\to2a\pi\sqrt{|r^2-\lambda^2|}$.
- The limit is exactly the extremal function of Remark 3.1 and Corollary 2a. Its value at $0$, $\cosh(2\pi ar)=\cosh(\pi a|U|)$, is the limit of $\mathfrak T_{2N}(\sec\frac s4)$.

So the circle-to-line dictionary maps TY's extremals onto the line extremals, with no change of scale.

### 6.3 Route A (Theorem 4 from TY Theorem 1.2)

- $t\in[0,1)\mapsto e^{2\pi it}$ multiplies measure by $2\pi$. So $|\mathcal Z'|\ge1-\beta$ becomes arc length $\ge2\pi-s$ with $s=2\pi\beta$, and $s/4=\pi\beta/2$.
- The degree is $d\le n-1\le T/a$, and (degree)$\times\frac s2\le\frac Ta\cdot\pi\beta=\pi(1+2\delta)T$. This is the exponent of $\sup|p|^2$, as stated.
- With Erdélyi's Theorem 2.3 instead, the trigonometric degree is $\lceil\frac{n-1}2\rceil$ and the constant is $\sec(s/2)$. That gives exponent $\approx2\pi T$, which is `constructor_A.md` Proposition 12.2. TY's $s/4$ halves the exponent exactly.

### 6.4 Consistency

- Both routes give exponent $\pi$, and AB1 (F3) gives exponent $\pi$ from below.
- An error in the favorable direction would contradict AB1 for Theorems 3 and 4, and Remark 3.1 for Lemma 2.
- An error in the unfavorable direction would show up as an exponent above $\pi$.

---

## 7. How the pieces combine

- **Angle formula (Route B, §4).**
  - Lemma 2 (TY) plus Chebyshev gives $C'$ when the time set is the interval.
  - $C'(E,\Sigma)=C'(\Sigma,-E)$ through $\gamma(E,\Sigma)=\gamma(\Sigma,-E)$ handles a frequency interval.
  - $C=1/(1-\gamma)=1+C'+\sqrt{C'(C'+1)}\le2C'+\frac32$.
  - Equivalently, $\|P_EP_{\hat\Sigma}\|^2\le1-(1+e\pi Te^{\pi T})^{-1}$ whenever $E$ or $\Sigma$ is an interval.
- **Nazarov's reduction (Route A, §5).**
  - Random periodization with $v\in(1,1+\delta)$.
  - The sampled frequencies $\{m:m\varepsilon v\in\Sigma\}$ form a consecutive block, so the periodized function's low-frequency part is an algebraic polynomial of degree $n-1\approx T/a$.
  - It is small, about $\sqrt{X}$, on a set of relative measure $1-\beta$ with $\beta\approx a$. TY Theorem 1.2 then costs $e^{\pi(n-1)\beta/2}\approx e^{\pi T/2}$ in sup norm.
- **Exponents now available when one set is an interval.**

| result | exponent | external input | tag |
|---|---|---|---|
| Nazarov 1993 (general sets) | $w\approx10.59$ | Turán lemma | published |
| `constructor_A.md` Proposition 12.2 | $2\pi+\eta$ | Erdélyi's Theorem 2.3 | audited VALID |
| blind reconstruction, Theorem D | $\pi^2/2+\delta$ | none | re-checked CORRECT (§8.2) |
| **this file, Theorems 3 and 4** | $\pi+\eta$, **sharp** | TY 2020 | [proved; input: TY] |
| `constructor_A.md` Proposition 12.1 | $\pi$ with $O(1+T)$ prefactor | Abreu–Speckbacher 2026 | [conditional] |

---

## 8. Re-check of the blind reconstructor's improvements

### 8.1 Theorem A (intervals): $C'\le e^{\pi T}$, $C\le2e^{\pi T}+\frac32$ — **CORRECT**

Each step was re-derived:

- **Claim $\operatorname{Re}r(z)>|\operatorname{Im}z|$**, where $r=\sqrt{b^2-z^2}$ is the principal branch on $\Omega=\mathbb C\setminus((-\infty,-b]\cup[b,\infty))$.
  - Write $z=x+iy$ with $y>0$, and $r=p+iq$ with $p>0$. Then $p^2-q^2=b^2-x^2+y^2$ and $pq=-xy$.
  - Suppose $p\le y$. If $x=0$, then $p^2=b^2+y^2>y^2$, a contradiction.
  - If $x\ne0$, then $|q|\ge|x|$, so $p^2-q^2\le y^2-x^2<b^2-x^2+y^2$, again a contradiction.
- **Hardy spaces.**
  - $F(z)e^{i\sigma z}=\int_0^{2a}f(a-s)e^{2\pi izs}ds\in H^2(\mathbb C_+)$.
  - $|e^{-\sigma(r+iz)}|=e^{-\sigma(p-y)}<1$. So $G=Fe^{-\sigma r}\in H^2(\mathbb C_+)$, and likewise $G\in H^2(\mathbb C_-)$.
- **Boundary values.** $g_+=g_-$ on $(-b,b)$, and $|g_\pm|=|F|$ for $|t|>b$, because the square root is imaginary there.
- **Cauchy integrals.**
  - By the $H^2$ Cauchy formula, fact (F2) of the blind reconstruction, $\frac1{2\pi i}\int\frac{g_+(t)}{t-z}dt$ equals $G(z)$ on $\mathbb C_+$ and $0$ on $\mathbb C_-$. The same integral with $g_-$ equals $0$ on $\mathbb C_+$ and $-G(z)$ on $\mathbb C_-$. Subtracting gives $\frac1{2\pi i}\int\frac{\phi(t)}{t-z}dt=G(z)$ off $\mathbb R$, with $\phi=g_+-g_-$.
  - By analytic continuation the identity holds on $\Omega$.
  - At $x\in(-b,b)$ it reads $G(x)=\frac i2H\phi(x)$, since $-\frac1{2i}=\frac i2$.
- **Estimate.** $\int_{-b}^b|G|^2\le\frac14\|\phi\|^2\le\int_{|t|>b}|F|^2$, using $|\phi|\le2|F|$.
- **Conclusion.** $|F(x)|\le e^{\sigma b}|G(x)|$ on $(-b,b)$ and $2\sigma b=4\pi ab=\pi T$. So $C'\le e^{\pi T}$.
- **Constants.** $C\le1+C'+\sqrt{C'(C'+1)}\le2e^{\pi T}+\frac32$. For $T\ge4/\pi$, $2+\frac32e^{-4}=2.0275<2.03$.
- **Numerics** [numerical, §9 N4]. $C'e^{-\pi T}\le0.183$ for $T\in[0.05,6]$, with the maximum near $T=0.5$; and $C\le2e^{\pi T}+\frac32$ throughout.

Consequence: the AB1 upper bound $39(1+\frac{\pi T}2)e^{\pi T}$ can be replaced by $2e^{\pi T}+\frac32$ for all intervals. Whether this constructor re-check counts as the hostile audit that ROLES.md requires is for the coordinator to decide.

### 8.2 Lemma R and Theorem D (exponent $\pi^2/2+\delta$) — **CORRECT**, now superseded

Each step was re-derived:

- **Bathtub step.**
  - For $x\in U$ (open), $\int_{K\cap(x,\infty)}(t-x)^{-2}dt\ge1/L_+$. The complement of $\{r>0:x+r\in K\}$ has measure $L_+$, and $r^{-2}$ is decreasing.
  - By AM–HM, $\frac1{L_+}+\frac1{L_-}\ge\frac4{|U|}$. Hence $\gamma g(x)>1$ for $\gamma>\pi|U|/4$.
- **Superharmonic majorant.**
  - $V=|y|+\gamma-\frac\gamma\pi\int_K\frac{|y|dt}{(x-t)^2+y^2}$ is harmonic off $\mathbb R$, and continuous on $\Omega=\mathbb C\setminus K$ because $U$ is open.
  - At $x_0\in U$: $V-\gamma=\operatorname{sgn}(y)\phi$, with $\phi$ harmonic and odd in $y$ and $\partial_y\phi(x_0)=1-\gamma g(x_0)<0$.
  - The circle mean of $V-\gamma$ is $\frac1\pi\int_0^\pi\phi=\sum_{n\text{ odd}}\frac{2b_n}{n\pi}r^n=\frac{2b_1}\pi r+O(r^3)<0$.
  - So the local super-mean-value property holds, and $V$ is superharmonic (Ransford, Definition 2.2.1).
- **Maximum principle.**
  - $u=\log|F|-\log m-\sigma V$ is subharmonic and bounded above, by $V\ge|y|$ and $|F|\le\|f\|_1e^{\sigma|y|}$.
  - $\limsup u\le0$ at every point of $K$, and $\partial_\infty\Omega=K\cup\{\infty\}$ is non-polar since $|K|=\infty$.
  - Ransford's Theorem 3.6.9 gives $u\le0$, i.e. $\sup|F|\le me^{\sigma\gamma}$. Let $\gamma\downarrow\pi|U|/4$.
- **Theorem D.**
  - Chebyshev gives $|A|\le\delta s$. Outer regularity gives an open $U\supset\Sigma\cup A$ with $|U|\le(1+2\delta)s$.
  - $\sup|F|^2\le\lambda e^{\frac\pi2\sigma|U|}$, and $\sigma s=\pi T$. So $C'\le\delta^{-1}e^{\frac{\pi^2}2(1+2\delta)T}$.
  - With $\delta_*=\frac2\pi-\frac12=0.13662$: $\frac{\pi^2}2(1+2\delta_*)=2\pi$ and $\frac2{\delta_*}+\frac32=16.139<16.2$.
  - With $\delta=\delta'/\pi^2$ the exponent is $\pi^2/2+\delta'$.

Status: correct and citation-free, but superseded by Theorem 3, where Lemma 2 replaces Lemma R. Theorem D remains the best one-interval exponent that does not use TY.

---

## 9. Numerical sanity checks [numerical]

The scripts are in Appendix A. They use numpy in double precision and Gauss–Legendre Nyström discretizations. These are evidence only, not proof.

**N1. TY Theorem 1.1** (grid of $2^{16}$ points). The extremal $\mathfrak T_{2n}(\sec\frac s4\cos\frac x2)$:

| $n$ | $s$ | measure of $\{\lvert Q\rvert\le1\}$ | $2\pi-s$ | $\max\lvert Q\rvert$ | $\mathfrak T_{2n}(\sec\frac s4)$ | FFT degree |
|---|---|---|---|---|---|---|
| 3 | 0.5 | 5.78320 | 5.78319 | 1.2963 | 1.2963 | 3 |
| 10 | 0.2 | 6.08310 | 6.08319 | 1.54357 | 1.54357 | 10 |
| 5 | 2.0 | 4.28316 | 4.28319 | 92.6902 | 92.6902 | 5 |
| 20 | 1.0 | 5.28313 | 5.28319 | 12242.6 | 12242.6 | 20 |

- 3000 random complex trigonometric polynomials were tested: degree 1–14, level equal to a random quantile of $|Q|$, and $s$ the measure where $|Q|$ exceeds the level. The maximum of $(\max|Q|/\text{level})/\mathfrak T_{2n}(\sec\frac s4)$ is $0.99942\le1$.
- With $\sec(s/8)$ in place of $\sec(s/4)$, the extremal for $n=10$, $s=0.5$ would exceed the bound by a factor $3.27$. So the test does discriminate the normalization.

**N2. Lemma 2.**

- Four families of $f$ on $[-a,a]$, with $a\in[0.2,2]$: Kaiser–Bessel windows, random Legendre combinations, Gaussian-modulated cosines, and prolate-like weights.
- $U=\{|F|>m\}$ for a random quantile $m$. $F$ was computed on 24001 points of $[-60/a,60/a]$. Cases where the far tail exceeded $m$ were discarded, leaving 44 of 400 trials.
- The maximum of $(\sup|F|/m)/\cosh(\pi a|U|)$ was $0.624\le1$; the family maxima were $0.237$, $0.624$, $0.208$ and $0.183$.
- The sharpness example $\Psi$ of Remark 3.1, compared against the Lemma 2 bound for support half-length $a+\varepsilon$, gives ratios: $0.969$ at $(a,r,\varepsilon)=(1,0.5,0.01)$, $0.910$ at $(1,1.5,0.01)$, and $0.9937$ at $(2,1,0.001)$.

**N3. Theorem 3.** $E=[-a,a]$ and $\Sigma$ a random union of 1–3 intervals, $T\le5$. $C'=\gamma^2/(1-\gamma^2)$ from a 160-node Nyström discretization of $P_EP_{\hat\Sigma}P_E$.

| $T$ | $C'(E,\Sigma)$ | $C'$(intervals, same $T$) | bound $e\pi Te^{\pi T}$ | $C'e^{-\pi T}$ |
|---|---|---|---|---|
| 0.358 | 0.5295 | 0.5295 | 9.44 | 0.172 |
| 0.591 | 1.170 | 1.170 | 32.3 | 0.183 |
| 1.004 | 0.949 | 3.658 | 201 | 0.040 |
| 1.684 | 5.216 | 21.82 | 2849 | 0.026 |
| 3.424 | 148.8 | 3142 | $1.37\times10^6$ | 0.0032 |
| 3.591 | 13.35 | 5159 | $2.43\times10^6$ | 0.0002 |

- All 12 configurations satisfy the bound, by factors between $17.8$ and $1.8\times10^5$.
- None exceeds the two-interval value with the same $T$, in line with the conditional Proposition 12.1.

**N4. Theorem A (intervals).**

| $T$ | 0.05 | 0.5 | 1 | 2 | 4 | 6 |
|---|---|---|---|---|---|---|
| $C'$ | 0.0526 | 0.879 | 3.616 | 51.76 | 17467 | $7.42\times10^6$ |
| $C'e^{-\pi T}$ | 0.045 | 0.183 | 0.156 | 0.097 | 0.061 | 0.048 |
| $C$ | 1.288 | 3.164 | 8.70 | 105.0 | 34936 | $1.48\times10^7$ |
| $2e^{\pi T}+\frac32$ | 3.84 | 11.1 | 47.8 | 1072 | $5.7\times10^5$ | $3.1\times10^8$ |

The same code reproduces `constructor_A.md` §10 at $c=\frac\pi2T=1,2,5$: $C=4.110,\ 16.23,\ 3087.9$ and $C'=1.340,\ 7.372,\ 1543.2$. It also reproduces the blind reconstruction's Table 1: $C'e^{-\pi T}=0.181,\ 0.135$ at $c=1,2$.

---

## 10. Literature and novelty

### 10.1 Verdicts

**AB3′ (Theorems 3 and 4): NEW AS FAR AS WE CAN TELL. Folklore risk: moderate.**

- The sharp exponent needs TY 2020. With Erdélyi's earlier Remez inequalities the same argument gives only $2\pi$.
- None of the 21 works citing TY in the citation index concerns annihilating pairs, Amrein–Berthier–Nazarov constants or Logvinenko–Sereda constants [metadata only, titles; full texts as listed in §10.2].
  - 17 records (some are translations or duplicates) are in approximation theory or potential theory: Bojanov–Naidenov and Kolmogorov-type inequalities, Remez-type inequalities, the pointwise Remez inequality, conformal mappings, integer-coefficient approximation, Gorbachev's Bernstein–Nikolskii paper, Nursultanov's monograph, discretization of the uniform norm, and harmonic nodal sets.
  - The other 4 are two quantum query-complexity preprints, one sum-check-protocol preprint and one physics paper. The single full-text match for "annihilating" is one of the quantum preprints.
- The only papers found that track the exponent treat two intervals: Kulikov 2026 and Bonami–Jaming–Karoui.
- Risk factor 1: the mechanism "Chebyshev's inequality creates an exceptional set of controlled measure, then a sharp Remez inequality" is standard in the Remez-to-Nikolskii literature.
  - Temlyakov–Tikhonov, *Remez-type and Nikol'skii-type inequalities: general relations and the hyperbolic cross polynomials*, Constr. Approx. 46 (2017) 593–615 [metadata only].
  - The 2026 survey arXiv:2609.32072, §6.4, applies TY exactly this way to trigonometric polynomials ("Choose $E=\{t:|T(t)|>\|T\|_1/s\}$. Then $|E|\le s$, and the sharp Remez inequality … implies …") [source-checked].
  - An expert could regard AB3′ as an exercise once TY is known.
- Risk factor 2: TY cite Nazarov's paper (for large-measure Remez constants), so the two works are close in the citation graph.

**Lemma 2 and Corollary 2a (sharp uniform Remez inequality for exponential type): not found. Folklore risk: high.**

- The 2026 survey (D. V. Gorbachev, *Sharp Bernstein–Nikolskii inequalities for polynomials and entire functions of exponential type*, arXiv:2609.32072, §6.4) says, verbatim [source-checked]: "The Remez problem in the uniform metric has been solved for algebraic polynomials and, only recently, for trigonometric polynomials (see [124]). In the L1 metric, the problem for trigonometric polynomials and entire functions of exponential type was solved in [98]. The author is not aware of solutions in other cases."
  - [124] is TY.
  - [98] is Malykhin–Ryutin, *Concentration of the L¹-norm of trigonometric polynomials and entire functions*, Sb. Math. 205 (2014) 1620–1649.
- However, Corollary 2a is one limit transition from TY, and limit relations between polynomial and entire-function inequalities are a standard programme.
- The most likely places for a non-sharp entire-function version are Ganzburg's *Polynomial inequalities on measurable sets and their applications* (Constr. Approx. 17 (2001) 275–306) and its Part II (J. Approx. Theory 106 (2000)). Their full texts could not be retrieved: one is closed access, and the other's open copy is behind a script challenge [not checked].

### 10.2 Sources examined

Full text unless marked otherwise.

- **Tikhonov–Yuditskii**, arXiv v2 source [source-checked]. Trigonometric and algebraic polynomials on $\mathbb T$ only. There is no uncertainty principle, and no Remez inequality on $\mathbb R$; the entire functions in the proof are internal to the comb-domain construction.
- **Kulikov**, arXiv:2603.07407 [source-checked].
  - "In this paper we will focus on the most basic and well-studied case where d = 1 and A, B are two intervals on the real line."
  - Remark 6.2: "twice worse than the estimate of Fuchs".
  - Nothing on one interval and an arbitrary set.
- **Jaming**, *Nazarov's uncertainty principles in higher dimension*, math/0612367 (J. Approx. Theory 2007) [source-checked]. Constants are not tracked: "we do not expect these constants to be any near to optimal (as they are already not optimal in dimension 1)".
- **Bonami–Jaming–Karoui**, arXiv:1804.01257 (J. Math. Phys. 62 (2021)) [source-checked]. Intervals only. §5.1 goes in the reverse direction: it uses prolate eigenvalue bounds to estimate polynomial Remez and Turán–Nazarov constants.
- **Ghobber–Jaming** [source-checked]. None gives an exponent for one interval and an arbitrary set.
  - arXiv:0903.2923: uncertainty principles in finite dimension.
  - arXiv:1009.1710: strong annihilating pairs for the Fourier–Bessel transform.
  - arXiv:1205.2268: Logvinenko–Sereda for Fourier–Bessel; "essentially optimal" refers to the form of the estimate, not to an exponent.
  - arXiv:1206.1195: integral operators.
- **Jaming–Saba**, arXiv:2311.17714 (survey, *From Ingham to Nazarov's inequality*) [source-checked]. No Remez, no TY, no one-interval constant.
- **Other sources checked in full** [source-checked]. Each concerns polynomials, exponential polynomials, harmonic functions or other spaces, and none concerns the uncertainty constant.
  - Friedland, arXiv:2606.24823: Turán–Nazarov via a disk-growth Remez principle.
  - Hartmann–Jaming–Kellay, arXiv:1707.07880: sampling constants in model spaces.
  - Eichinger–Yuditskii, arXiv:2007.01607: pointwise Remez.
  - Becker–Klein–Slote–Volberg–Zhang, arXiv:2310.07926: dimension-free discretization of the uniform norm of polynomials.
  - Wang, arXiv:2609.11444: uses "[TY, Theorem 1.1]" for nodal sets.
- **Gorbachev**, arXiv:2609.32072 [source-checked]: quoted in §10.1.
- **Nursultanov–Tikhonov**, *A sharp Remez inequality for trigonometric polynomials*, Constr. Approx. 38 (2013) 101–132 (open preprint version) [source-checked].
  - $C(n,\beta)=1+(n\beta)^2/8+O(\beta^4)$.
  - A two-variable Remez-type inequality for functions with bounded second derivatives (Theorem 5.4), for small $\beta$ only.
  - No $\cosh$ bound.
- **Lecture notes on the uncertainty principle**, arXiv:2604.24900 (2026) [source-checked]. They state Nazarov's $C(E,F)\le Ce^{C|E||F|}$ with an absolute constant $C$, and nothing sharper.
- **Nursultanov**, *Inequalities and Integral Operators in Function Spaces* (2025 monograph citing TY) [metadata only: table of contents]. Chapter 6, "Remez inequalities", concerns trigonometric polynomials.
- **Reznikov**, *Sharp constants in the Paneyah–Logvinenko–Sereda theorem*, C. R. Math. Acad. Sci. Paris (2010), DOI 10.1016/j.crma.2009.10.029 [metadata only: abstract]. The full text was not read [not checked]. Its regime should be checked, although the hostile audit's §4.2 analysis of Kovrijkine suggests such constants are far from $\pi$ in this regime.
- Already covered by `audit_hostile.md` §4.2 and not repeated: Kovrijkine 2001, Shubin–Vakilian–Wolff 1998, and Nazarov's own §4.2.

### 10.3 Query log

**Citation index (OpenAlex).**

| query | hits | relevant |
|---|---|---|
| `filter=cites:W2893812325` (works citing TY) | 21 | 0 |
| same, full-text "uncertainty" | 2 | 0 |
| same, full-text "annihilating" | 1 | 0 (a quantum preprint) |
| same, full-text "Nazarov" | 2 | 0 |
| same, full-text "exponential type" | 6 | 0 |
| search "Remez inequality uncertainty principle annihilating pair" | 16 | 0 |
| search "Nazarov uncertainty principle interval sharp constant Remez" | 36 | 0 |
| search "Remez inequality entire functions exponential type sharp" | 152 | 0 |
| search "Remez inequality entire functions exponential type" (first 25 read) | 322 | 0 |
| search "Remez-type inequalities entire functions" (first 25 read) | 623 | 0 |
| search "Remez inequality measurable sets entire functions sharp" (first 25 read) | 104 | 0 |
| search "Sharp constants in the Paneyah-Logvinenko-Sereda theorem" | 10 | 0 (Reznikov 2010, abstract only) |
| search "Logvinenko-Sereda theorem sharp constant Paley-Wiener complement finite measure" | 20 | 0 |

**A second citation index** (not named here, per the writing rule): 19 works citing TY, the same family.

**arXiv API.**

| query | hits | relevant |
|---|---|---|
| `abs:"Remez" AND abs:"uncertainty"` | 1 (2411.11573) | 0 |
| `abs:"Remez" AND abs:"annihilating"` | 2 | 0 |
| `abs:Remez AND "entire functions" AND "exponential type"` | 0 | – |
| `abs:Remez AND abs:"exponential type"` | 0 | – |
| `all:"sharp Remez" AND all:"entire"` | 0 | – |
| `abs:"annihilating pair" AND abs:interval` | 0 | – |
| `Amrein-Berthier` | 10 | 0 |
| `abs:"Logvinenko-Sereda" AND abs:sharp` | 1 (2207.01369, spherical) | 0 |
| `Paneyah / Panejah / Paneah` | 8 | 0 |
| `abs:"Paneah" AND abs:"Logvinenko"` | 3 | 0 by title (1912.05077, 1808.02149, 2509.25500) |
| `Remez AND "Paley-Wiener"` | 1 | 0 |
| `Nazarov AND Remez` | 4 | 0 |
| `"band-limited" AND Remez` | 1 (Bonami–Jaming–Karoui) | 0 |
| `au:Ghobber AND au:Jaming` | 4 | 0 |
| `au:Jaming AND abs:Nazarov` | 5 | 0 |
| `"uncertainty principle" AND "sharp constant" AND interval` | 0 | – |
| `ti:"sharp Remez inequality" AND ti:trigonometric` | 0 | – |
| `au:Nursultanov AND au:Tikhonov` | 5 | 0 |
| `au:Reznikov AND abs:Logvinenko` | 0 | – |
| `abs:sampling AND abs:"Paley-Wiener" AND abs:"finite measure" AND abs:complement` | 0 | – |

**Web search.**

- Five searches earlier in this run found no statement of AB3′ or of Lemma 2. Their topics: a sharp Remez inequality for entire functions with $\cosh$; the Nazarov/Amrein–Berthier constant when "one of the sets" is an interval; Ganzburg 2001; Remez for exponential type with $\cosh$; the 2025 "Remez-type inequalities" chapter, which covers Sobolev classes, trigonometric polynomials and splines only [metadata only].
- Three later searches failed with a provider error [not checked]: Ganzburg's entire-function Remez inequality, twice, and "Remez inequality entire functions exponential type cosh sharp".

### 10.4 Caveats

- Russian-language literature in the Ganzburg, Nursultanov and Malykhin–Ryutin tradition is the main blind spot. A limit-transition remark such as Corollary 2a could appear there without "uncertainty" or "Nazarov" in the abstract.
- The search for AB3′ itself is more robust. Any statement of it would have to mention Nazarov, Amrein–Berthier, annihilating pairs or Logvinenko–Sereda, and those keywords were searched.

---

## 11. Recommended ledger updates (for the coordinator)

1. **AB3′.**
   - Change "claimed, audit pending" to "[proved] in `constructor_A2.md`, two proofs: Theorem 3 (Lemma 2 plus the angle formula) and Theorem 4 (Nazarov's reduction plus TY Theorem 1.2, the hostile audit's Proposition 12.2′). The only external input is Tikhonov–Yuditskii, Constr. Approx. 52 (2020) 233–246, Theorem 1.1 or 1.2."
   - Explicit constants: $C'\le e\pi Te^{\pi T}$, $C\le2e\pi Te^{\pi T}+\frac32$, $A_\eta=\frac{2\pi}\eta+\frac32$.
   - Per ROLES.md it still needs a hostile audit and a blind reconstruction.
   - Hostile audit: focus on the limit interchanges in Lemma 2 (Steps 2–5) and on the hypotheses of TY Theorem 1.1.
   - Blind reconstruction: level 1, or level 2 with Lemma 2 stated.
2. **NOTE.md entry of 2026-12-06 00:12** (the hostile audit's fix G3). Replace it with: "exponent $\pi+\eta$ unconditionally, sharp, when one set is an interval; the $O((1+T)e^{\pi T})$ form is conditional on the unrefereed 2026 preprint."
3. **New side result.**
   - Lemma 2 and Corollary 2a: the sharp uniform Remez inequality for bounded entire functions of exponential type, with constant $\cosh(\sigma|U|/2)$, attained.
   - It needs an audit. Its novelty is unverified and the folklore risk is high (§10.1).
   - It is worth a remark in any write-up, because a 2026 survey lists this case as open-or-unknown.
4. **Blind reconstructor's Theorems A and D** were re-checked here as correct (§8).
   - If the coordinator accepts this as the hostile check, the AB1 upper bound can be quoted as $C\le2e^{\pi T}+\frac32$ for all intervals.
   - Theorem D is superseded by Theorem 3, but it remains the best citation-free one-interval exponent.
5. **Literature follow-up.** Obtain the full texts of Ganzburg 2000 and 2001 and of Reznikov 2010, and search the Malykhin–Ryutin and Nursultanov–Tikhonov line of work for a limit-transition Remez inequality on $\mathbb R$.

---

## Appendix A. Condensed scripts

These ran from a scratch directory and are not saved in the repository. Running time is under two minutes in total.

```python
import numpy as np
from numpy.polynomial.legendre import leggauss
cheb = lambda k, x: np.cosh(k*np.arccosh(x))

# N1: TY Theorem 1.1, random complex trigonometric polynomials
rng = np.random.default_rng(1); M = 4096; th = np.arange(M)*2*np.pi/M; worst = 0
for _ in range(3000):
    n = int(rng.integers(1, 15)); k = np.arange(-n, n+1)
    c = (rng.normal(size=2*n+1) + 1j*rng.normal(size=2*n+1))*rng.random(2*n+1)**3
    a = np.abs(np.exp(1j*np.outer(th, k)) @ c); q = np.quantile(a, rng.uniform(.5, .99))
    s = np.mean(a > q)*2*np.pi
    if 0 < s < 2*np.pi: worst = max(worst, (a.max()/q)/cheb(2*n, 1/np.cos(s/4)))
print(worst)                       # 0.99942 <= 1

# N2: Lemma 2, one family shown (Kaiser-Bessel windows); F computed by quadrature
def lemma2_ratio(a, fvals_on_gl_nodes, x, w, q):     # q uniform in (0.80, 0.995)
    Fh = lambda lam: np.abs((np.exp(-2j*np.pi*np.outer(lam, x))*(w*fvals_on_gl_nodes)).sum(1))
    lam = np.linspace(-60/a, 60/a, 24001); F = Fh(lam)
    m = np.quantile(F, q); U = np.sum(F > m)*(lam[1]-lam[0])
    if Fh(np.array([60, -60, 80, -80])/a).max() > m: return None   # tail check: discard
    return (F.max()/m)/np.cosh(np.pi*a*U)            # must be <= 1

# N3 and N4: C' = g2/(1-g2), g2 = top eigenvalue of P_E P_Sigma^ P_E, E = [-a,a]
def Cprime(a, intervals, nq=160):
    xg, wg = leggauss(nq); x = a*xg; w = a*wg; u = x[:, None] - x[None, :]
    K = np.zeros_like(u, dtype=complex)
    for al, be in intervals:
        with np.errstate(divide='ignore', invalid='ignore'):
            Ki = (np.exp(2j*np.pi*be*u) - np.exp(2j*np.pi*al*u))/(2j*np.pi*u)
        Ki[np.abs(u) < 1e-14] = be - al; K += Ki
    A = np.sqrt(w)[:, None]*K*np.sqrt(w)[None, :]
    g2 = np.linalg.eigvalsh((A + A.conj().T)/2).max(); return g2/(1 - g2)
# Theorem 3 check:  Cprime(a, union) <= e*pi*T*exp(pi*T),  T = 2a * total length
# Theorem A check:  Cprime(a, [(-b, b)]) <= exp(pi*T),  T = 4ab
```
