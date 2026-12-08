STATUS (2026-12-08 06:48 UTC): hostile audit COMPLETE for constructor A, pass 1 (final save). No fatal error found.
- Verdicts: every audited claim is VALID or VALID WITH FIXES; there are 9 minor, fully specified fixes (§6).
  - Fix 2: (L\*) is false as stated for n = 0; it must be stated for n ≥ 1.
  - The other eight fixes are typos, monotonicity remarks or wording.
- Auditor's remark (§3.4): Theorem A, and with it Corollaries A.1 and A.2, also follows from a classical half-plane Jensen
  argument, with every constant C > π² ≈ 9.87 instead of 48 log 2 ≈ 33.3.
- Literature (§5): no earlier statement was found of Theorem A, Corollary A.1, the constant 64 of Corollary B.1, Theorems C and D,
  or Corollaries D.1 and D.2. Theorem A is of low novelty (see §3.4).

# Hostile audit (with literature check) — target semi-one-sided (P005-Q5, N134)

Author: Curated by Paata Ivanisvili.

**Audited version.** `constructor_A.md` (STATUS line of 2026-12-08 05:58 UTC, pass 1) with `code_A/` as of 06:03 UTC.

**Source.** The author's English draft of Nazarov's paper, `data/pdf/arch_paper.tex` (5506 lines). It has the same line numbers
as the copy `/tmp/p005/paper.tex` used by the constructor; below it is called "the source".

**Scope.** Q5 itself is not claimed, and is not audited.

**Auditor's code.** `code_audit/`: single-threaded scripts (mpmath and numpy) with their outputs; total size < 60 kB.

## 1. Verdict table

| Claim | Verdict | Fixes (numbers refer to §6) |
|---|---|---|
| Lemma 1.1 (random periodization) | VALID | — |
| Lemma 1.2 (geometric means) | VALID | — |
| Lemma 1.3 (Poisson bound at radius 1/2) | VALID | — |
| Lemma 1.4 (pointwise bounds ⇒ uniqueness) | VALID | used with $e^{Cab\log ab}$ and $e^{\omega_k}$ in place of $e^{Cab}$ (fix 9) |
| Proposition 2.1 (Gaussian threshold, C > π) | VALID | — |
| Proposition 2.2 (no uniform inequality) | VALID | — |
| Proposition 2.3 (Lemma 2.5 sharp for n = 1) | VALID | — |
| Proposition 3.0 | VALID WITH FIXES | fix 3 (valid for every δ ≥ δ_E + τ(Λ)) |
| **Theorem A** (C > 48 log 2) | VALID | — ; remark: true with every C > π² (§3.4) |
| Corollary A.1 | VALID | — (also with C > π²) |
| Corollary A.2 | VALID | — (also with C > κπ²) |
| Lemma 4.0 (Nazarov's step) | VALID WITH FIXES | fix 1 (typo in the identity for log μ_N) |
| Lemma 4.1 (block form of Lemma 2.5) | VALID | — |
| Proposition 4.2 | VALID WITH FIXES | fix 3 |
| Theorem B | VALID | — (uses fix 3, as its proof already says) |
| **Corollary B.1** (64 + ε) | VALID | fix 9 |
| Lemma 5.1 | VALID | — |
| Proposition 5.2 | VALID WITH FIXES | fix 3 |
| Theorem C | VALID | — |
| **Lemma 6.1** | VALID | — |
| **Proposition 6.2** (bookkeeping) | VALID | — |
| **Theorem D** | VALID WITH FIXES | fix 3 |
| **Corollary D.1** (log log, C₀ > 1600) | VALID WITH FIXES | fix 6 (q ≤ K log₂(ab) + 1; 97.6 uses 48.8, not 49); fix 9 |
| **Corollary D.2** (log-free for boundedly many scales) | VALID | fix 7 (the far measure is ≤ b, not b + \|λ\|; harmless) |
| Proposition 6.3 ((L\*) ⇔ (L\*_A); (L\*) ⇒ Q5) | VALID WITH FIXES | fix 2 ((L\*) is false for n = 0; state it for n ≥ 1; the case s = 0 in (c) is Proposition 3.0) |
| (L\*\*_{G,A}) ⇒ Q5 | VALID WITH FIXES | fix 8 (apply (L\*\*) with the actual number n′ ≤ n of head terms) |
| "Lemma 2.5 with an extra 1/n! is false" | VALID WITH FIXES | fix 4 (the limit must include C^{N−1}) |
| §8 numerics (evidence only) | REPRODUCED | fix 5 (wording "after n = 3" → "after n = 2"); caveat in §3.9: (L\*_A) needs A > π |

## 2. Source statements used (quoted from the source)

- **Lemma 2.1 (lattice averaging), lines 1703–1713.** "Let $\varphi:\mathbb R\to\mathbb R_+$ be a positive summable function,
  and let $\varepsilon>0$ be fixed. Then $\int_1^2\sum_{k\in\mathbb Z\setminus\{0\}}\varphi(k\varepsilon v)\,dv\le\frac1\varepsilon\int_{\mathbb R}\varphi(t)\,dt$ …".
  The proof (line 1732) uses "$\sum_{\frac t{2\varepsilon}<k<\frac t\varepsilon}\frac1k\le1$ for $t>0$".
- **Random periodization, lines 1765–1778.** $g(t)=\frac1{\sqrt{\varepsilon v}}\sum_{k\in\mathbb Z}f\bigl(\frac{k+t}{\varepsilon v}\bigr)$,
  with $v$ uniform on $(1,2)$, and "$\hat g_m=\sqrt{\varepsilon v}\hat f(m\varepsilon v)$".
- **Proposition 2.2, lines 1783–1799.**
  - "(A) $\mu\{t\in(0,1):g(t)\ne0\}\le2\varepsilon\mu(E)$".
  - "(B) $\mathbb E\|g\|^2_{L^2(0,1)}\le2\varepsilon|\hat f(0)|^2+2\|f\|^2_{L^2(\mathbb R)}\le2(\varepsilon\mu(E)+1)\|f\|^2$".
  - "(C) $\mathbb E(\operatorname{card}\mathfrak M-1)\le\frac{\mu(\Sigma)}\varepsilon$". Here $0\in\Sigma$ and $\mathfrak M=\{s:s\varepsilon v\in\Sigma\}$.
  - "(D) $\mathbb E\sum_{m\in\mathbb Z\setminus\mathfrak M}|\hat g_m|^2\le2\int_{\mathbb R\setminus\Sigma}|\hat f|^2$".
- **Theorem 2.4, lines 2351–2365.** "If $\Phi$ majorizes the distribution of $|f|$ on the whole real line $\mathbb R$ and $\Psi$
  majorizes the distribution of $|\hat f|$ on the left semiaxis $\mathbb R_-$, then the condition
  $\varliminf_{a,b\to+\infty}e^{97ab\log ab}(\int_a^{+\infty}\Phi^2+\int_b^{+\infty}\Psi^2)=0$ implies $f\equiv0$. The constant 97 in
  the exponent can be replaced by $1+\varepsilon$, but this is of no value because even the logarithmic factor might have been
  superfluous." No proof of the $1+\varepsilon$ claim is given.
- **Lemma 2.5, lines 2388–2396.** "Let $f(z)=c_0z^{m_0}+c_1z^{m_1}+\dots+c_nz^{m_n}+\dots\in H^2(\mathbb D)$ ($0\le m_0<m_1<\dots$),
  $\|f\|_{H^2(\mathbb D)}\le1$. … If $G(f)\le G\le1$, then $|c_n|\le e^n(1+\log\frac1G)^nG$."
- **Step of the proof of Lemma 2.5, lines 2505–2511.** "$G(\Phi_rf)\le\min(1,2(1+\log\frac1G)G)=:G'$ …
  $\frac2e|c_n|\le e^{n-1}(1+\log\frac1{G'})^{n-1}G'$".
- **Corollary, lines 2515–2520.** "If $G\le\frac1e$, then $|c_n|\le(2e)^n(\log\frac1G)^nG\le\dots\le(4en)^n\sqrt G$." It is also
  valid for $G\ge\frac1e$.
- **Final remark, lines 2528–2545.** For $\|f\|_{H^2}\le1$, $\int_F|f|^2\le\rho^2<1$ and $\mu(F)=\nu\ge\frac12$:
  "$G(f)\le e^{1/2}(\frac1\nu)^{\nu/2}\rho^\nu\le e\rho^\nu\le e\rho^{1/2}$, which gives $|c_n|\le(4en)^ne\rho^{1/4}$."
- **Proof of Theorem 2.4, lines 2551–2669.**
  - The good events are card 𝔐₁ ≤ 12ab, Σ_{𝔐₂}|ĝ_m|² ≤ 12(Φ_a² + Ψ_b²), ‖g‖ ≤ 3 and μ(F) ≥ ½.
  - The bound is "$|\hat f_E(0)|\le20\sqrt a(144ab)^{12ab}(\Phi_a^2+\Psi_b^2)^{1/8}$".
  - For $\lambda>0$ the source uses $\Psi_{(\lambda)}$ and $b+\lambda$ (lines 2641–2661).
  - Two harmless typos in the source: line 2626 has $\rho^2=\frac34(\cdots)$ where $\frac43(\cdots)$ is meant (since
    $\frac19\cdot12=\frac43$; the final constant stays below 20), and line 2625 refers to "Lemma 2.4" where Lemma 2.5 is meant.
    The constructor does not use either.
- **§2.5, lines 2934–2945.** Annihilation by $\prod_j(\cdot-\lambda_j)$ ("every exponential polynomial … satisfies
  $\hat p(\cdot)\prod_{j=1}^n(\cdot-\lambda_j)=0$"). This is the closest operator idea in the source to Lemma 5.1 (see §5).

The constructor's quotations and line numbers in §§1, 4 and 6 (lines 2412–2504 for the step, and 2528–2545 for the final remark)
agree with the source.

## 3. Detailed checks

Notation as in `constructor_A.md`: $\delta_E=\int_{E^c}|f|^2$, $\tau(\Lambda)=\int_{-\infty}^{-\Lambda}|\hat f|^2$, $\omega=\varepsilon v$,
$\varepsilon=1/(4a)$.

### 3.1 Lemmas 1.1–1.4

**Lemma 1.1.**
- (a) and (b) are the source's formula for $\hat g_m$ and its (A), with $f_E$ in place of $f$ ($\omega a\le2\varepsilon a=\frac12$).
- Weight bound.
  - The unweighted sum: $\sum_{x/2<m<x}1/m\le1$ is the source's line 1732.
  - The weighted sum: $x\sum_{x/2<m<x}m^{-2}\le2$ follows in one line from it, because $x/m<2$. The constructor's longer proof is
    also correct.
  - Numerically (`constants_check.py`): the maxima are 1.000000 and 1.999352.
- The substitution $\xi=m\varepsilon v$ is correct: the weight at $\xi$ is $x\sum_{x/2\le m\le x}m^{-2}$ with $x=\xi/\varepsilon$.
  This gives (d). It is the source's (D) with the exact factor $\omega\le2\varepsilon$.
- (c): $\mathbb E\omega=\frac32\varepsilon$ and $|\hat f_E(0)|^2\le\|f_E\|_1^2\le a$. So the $m=0$ term is $\le\frac38$ and
  $\mathbb E\|g\|^2\le2.375$. This is slightly sharper than the source's (B), which gives 2.5.
- (e) is the first inequality of Lemma 2.1.
- Measurability and the use of $L^1(\mathbb T)$ convergence are fine.

**Lemma 1.2.** Jensen's inequality on $F$ and on $F^c$ gives $\int\log|h|^2\le\nu\log\rho^2+H(\nu)$, with $H(\nu)\le\log2$ and
$\nu\log\rho^2\le\log\rho$ (because $\nu\ge\frac12$). The truncated version uses $\max(|h|^2,\beta^2)\le|h|^2+\rho^2$; the
concavity step is correct, since the weighted average of $1+\frac1\nu$ and $1+\frac1{1-\nu}$ is 3.

**Lemma 1.3.**
- The Poisson kernel at $|w|\le\frac12$ lies in $[\frac13,3]$, and $\int\phi_1^-=\int\phi_1^+-\int\phi_1$.
- $\log x\le x^2/(2e)$; the numerical maximum of the difference is $-5\cdot10^{-10}$, attained at $x=e^{1/2}$.
- Then subharmonicity and Cauchy's estimate.
- $e^{4/(3e)}=1.63314$.

**Lemma 1.4.** $\hat f_{E_k}\to\hat f$ in $L^2$, so a subsequence converges a.e. Pointwise convergence to 0 then gives
$\hat f=0$ a.e. The quantifiers are right: for each fixed $\lambda$ the $o(1)$ may depend on $\lambda$. Corollaries B.1 and D.1 use
the lemma with $e^{Ca_kb_k\log(a_kb_k)}$ or $e^{\omega_k}$ in place of $e^{Ca_kb_k}$. The proof is the same (fix 9).

### 3.2 Propositions 2.1–2.3

**Proposition 2.1.**
- For $f=e^{-\pi x^2}$: $f^*(t)=e^{-\pi t^2/4}$ (checked numerically at one level). The decreasing rearrangement of $\hat f$ on
  $\mathbb R_-$ is $e^{-\pi t^2}$.
- The Mills-ratio bounds are correct.
- With $a=2b$: $e^{\pi ab}(\alpha_f+\beta_f)\le\frac1{2\pi b}+\frac1{4\pi b}$. Numerically 0.2231 ≤ 0.2387 at b = 1, and
  0.0298 ≤ 0.0298 at b = 8.
- $C=\pi$ is also excluded.
- The Remark is correct:
  - the two-sided threshold is π/2;
  - for the classes $\alpha\lesssim e^{-2Aa^2}$, $\beta\lesssim e^{-2Bb^2}$, Q5 with constant $C$ gives uniqueness when $AB>C^2/4$;
  - the Gaussian has $AB=\pi^2/4$.
- Theorem A has the same Gaussian lower bound π: with $a=2\Lambda$, $\Phi_a^2\approx e^{-\pi a^2/2}$ and
  $\tau(\Lambda)\approx e^{-2\pi\Lambda^2}=e^{-\pi a\Lambda}$.

**Proposition 2.2.** The outer function in $H^2(\mathbb C_+)$ with modulus $1$ on $[-a/2,a/2]$ and $\eta/(1+x^2)$ elsewhere has
these properties:
- $\hat f$ is supported in $[0,\infty)$ with the convention $\hat f(\xi)=\int fe^{-2\pi i\xi x}$, so $\beta_f\equiv0$;
- $\alpha_f(a)\le\eta^2\pi/2$;
- $\|f\|^2\ge a$.

So the ratio is unbounded. VALID.

**Proposition 2.3.**
- The data: $K=\frac12\log(2-e^{-2L})$, $\|h\|=1$, $h(0)=G(h)=e^{(K-L)/2}$.
- $h'(0)=2h(0)\int\bar\zeta\log|h|$ with $\int_A\bar\zeta\,dm=\frac1\pi$. So $|h'(0)|=\frac4\pi G(\log\frac1G+K)$.
- $L\mapsto G$ is a bijection onto $(0,1)$, since $K'(L)<1$.
- `constants_check.py` reproduces $|h'(0)|$ from the outer-function formula to 8 digits at $L=0.5$, 3 and 10.
- The smallness form ($|\hat h(1)|\asymp\rho^{1/2}\log\frac1\rho$) is right.
- The independent extremal computation gives $K_{\{1\}}(\rho)/(\rho^{1/2}\log\frac1\rho)\to2\sqrt2/\pi$. This is exactly the
  example's constant, so the example is asymptotically extremal, as §8 says.

### 3.3 Proposition 3.0, Theorem A, Corollaries A.1 and A.2

**Proposition 3.0.**
- Lattice points: for $m\le-L-1$, $|m|\omega\ge|m|/(4a)>\Lambda$. This holds because $L=\lfloor4a\Lambda\rfloor$ and
  $|m|\ge L+1>4a\Lambda$.
- By Lemma 1.1(d) and (1.0), $\mathbb E\sum_{m<-L}|\hat g(m)|^2\le4\delta$.
- The two Markov events fail with probabilities at most 2.375/9.6 < 0.248 and ¼, so they hold together with probability ≥ ½.
- On $F=\{g=0\}$, $p=-\sum_{m<-L}\hat g(m)e_m$. So $\rho^2=16\delta/9.6\le1$ for $\delta\le\frac12$.
- Then Lemmas 1.2 and 1.3(ii), and $\omega^{-1/2}\le2\sqrt a$.
- The constant is $2\sqrt{9.6}\cdot1.6331\cdot2^{1/6}(5/3)^{1/12}=11.85<12$.
- The proof uses δ only through upper bounds, so it holds for every $\delta\in[\delta_E+\tau(\Lambda),\frac12]$. Theorem A uses
  exactly this, with $\delta_k=\Phi_{a_k}^2+\tau(\Lambda_k)$ (fix 3).

**Theorem A.**
- Modulation, $\lambda>0$:
  - the tail of $f^{(\lambda)}$ beyond $\Lambda_k+\lambda$ is $\int_{-\infty}^{-\Lambda_k-\lambda}|\hat f(\xi+\lambda)|^2=\tau(\Lambda_k)$;
  - $\delta_E$ is unchanged;
  - the cost is $2^{4a\lambda}$.
- Modulation, $\lambda<0$: the tail beyond $\Lambda_k$ is $\tau(\Lambda_k+|\lambda|)\le\tau(\Lambda_k)$.
- Lemma 1.4 applies with $b_k=\Lambda_k$, $c=4\log2$, $c'=4\log 2$ and $\vartheta=\frac1{12}$, since $C/12>4\log2$.
- VALID. Remark (1) of the constructor (infimum 32 for this method) is a parameter computation and plausible; it is superseded by
  §3.4.

**Corollary A.1.** $\tau(b)=\int_{-\infty}^{-b}|\hat f|^2\le\int_b^\infty\Psi^2$, because $|\hat f(-s)|\le\Psi(s)$ for a.e. $s>0$.
VALID. It is a sub-case of the hypotheses of Theorem 2.4: a decreasing pointwise majorant majorizes the distribution.

**Corollary A.2.** Take $\Lambda=\kappa b$ ($\kappa>0$). Then
$e^{C'\kappa ab}(\Phi_a^2+\tau(\kappa b))\le\max(1,K)\,e^{C'\kappa ab}(\Phi_a^2+\beta_f(b))$. Theorem A with $C'>48\log2$ gives
every $C=C'\kappa>48\kappa\log2$. VALID.

### 3.4 Auditor's remark: a classical proof of Theorem A with every C > π²

This is not a defect of constructor A. It bears on novelty and on the constant. Level: [proved-sketch] by the auditor, with every
step checked below. It should be blind-checked before it is used.

**Claim.** Theorem A, and hence Corollary A.1, holds for every $C>\pi^2$; Corollary A.2 holds for every $C>\kappa\pi^2$. No
periodization is needed.

**Proof.**
1. *Setting.* Let $\|f\|=1$ and $f\ne0$. Along the given sequence, $\delta_k:=\Phi_{a_k}^2+\tau(\Lambda_k)\le e^{-Ca_k\Lambda_k}$.
   Take $E_k$ with $|E_k|\le a_k$ and $\delta_{E_k}\le\Phi_{a_k}^2$. Put $F_k=e^{2\pi i\Lambda_kx}f$, so that
   $\hat F_k(\xi)=\hat f(\xi-\Lambda_k)$. Split $F_k=F_{k,+}+F_{k,-}$, where $\hat F_{k,+}=\hat F_k\mathbf 1_{(0,\infty)}$. Then:
   - $\|F_{k,-}\|^2=\tau(\Lambda_k)$;
   - $F_{k,+}\in H^2(\mathbb C_+)$ and $\|F_{k,+}\|\le1$;
   - $\int_{E_k^c}|F_{k,+}|^2\le2\delta_k$.
2. *Jensen.* Let $z=x_0+iy$, $P_z$ the Poisson kernel and $W=\int_{E^c}P_z$. From $\log|F_+(z)|^2\le\int P_z\log|F_+|^2$, Jensen
   on $E^c$ and on $E$ (normalized), and $P_z\le\frac1{\pi y}$:
   $$\log|F_+(z)|^2\le W\log(2\delta)+\log\tfrac1{\pi y}+H(W).$$
   The bathtub principle gives $\int_EP_z\le\frac2\pi\arctan\frac a{2y}$, so $W\ge w(y):=\frac2\pi\arctan\frac{2y}a$. Since
   $2\delta\le1$, for every $x_0$:
   $$|F_+(x_0+iy)|^2\le\frac2{\pi y}(2\delta)^{w(y)}.$$
   `code_audit/halfplane_check.py` tests this on Gaussians in 9 settings of $(a,\Lambda)$ with $y\in\{0.05,\dots,2\}$ and four
   values of $x_0$. The largest value of $\log(\text{LHS}/\text{RHS})$ is $-1.97$.
3. *Pairing with a test function.* Fix $\psi_0\in\mathcal S$ with $\hat\psi_0\in C_c^\infty(I)$, $I$ a bounded interval, and
   $\langle f,\psi_0\rangle\ne0$. Put $c(y):=\int\hat f(\eta)\overline{\hat\psi_0(\eta)}e^{-2\pi\eta y}d\eta$. By Parseval, once
   $\Lambda_k>\sup|I|$:
   $$\int F_{k,+}(x+iy)\overline{\psi_0(x)e^{2\pi i\Lambda_kx}}dx=e^{-2\pi\Lambda_ky}c(y).$$
   Hence $|c(y)|\le\|\psi_0\|_1e^{2\pi\Lambda_ky}\sqrt{2/(\pi y)}\,(2\delta_k)^{w(y)/2}$.
4. *Superexponential smallness of c on long intervals.* Put $y=ta_k$. Then
   $$\log|c(ta_k)|\le O(1)+\bigl[2\pi t-\tfrac C\pi\arctan(2t)\bigr]a_k\Lambda_k.$$
   If $C>\pi^2$, the bracket is $\le-\gamma t$ for $t\in(0,t_0]$, for some $t_0>0$ and $\gamma>0$: its derivative at 0 is
   $2\pi-2C/\pi<0$. So $\log|c(y)|\le-\frac\gamma2t_0a_k\Lambda_k+O(1)$ on the real segment $[\frac{t_0}2a_k,t_0a_k]$.
5. *Contradiction.* $c$ is entire of exponential type and $c(0)=\langle f,\psi_0\rangle\ne0$. Cartan's lemma (minimum-modulus form;
   B. Ya. Levin, *Distribution of zeros of entire functions*, Ch. I §7) gives, for $|y|\le R=t_0a_k$ outside discs whose radii sum
   to $\le R/8$, $\log|c(y)|\ge-H\log M_c(2eR)-O(1)=-O(R)$, with $H$ absolute. The discs meet the real line in a set of total
   length $\le R/4$, so they cannot cover the segment, which has length $R/2$. So some $y$ in the segment has
   $\log|c(y)|\ge-O(a_k)$. This contradicts step 4, since $\Lambda_k\to\infty$.

**Consequences.**
- The Gaussian lower bound for Theorem A is π (§3.2), so π² is within a factor π of optimal. The constructor's 48 log 2, and the
  infimum 32 of its Remark (1), are both improved.
- The argument needs only $\tau(\Lambda)$, so it cannot reach Q5: there the large set Σ may lie arbitrarily far out. It does not
  help Theorems B–D either; it handles only the near window. This matches the constructor's case split.
- The sub-case τ ≡ 0 (f̂ = 0 on a half-line beyond some −Λ₀) is the classical log-integral theorem for $e^{2\pi i\Lambda_0x}f\in H^2(\mathbb C_+)$.
  There any rate $\Phi_a^2\le e^{-\omega_aa}$ with $\omega_a\to\infty$ along a sequence suffices.

### 3.5 Lemma 4.0, Lemma 4.1, Proposition 4.2, Theorem B, Corollary B.1

**Lemma 4.0.**
- (i) The modulus of the kernel $\frac{(1-r^2)\zeta}{(\zeta-rz)^2}$ is the Poisson kernel at $rz$. It annihilates
  $\bar\zeta^j$, $j\ge0$, so $\Phi_r\phi=2\Phi_r[\phi_1]$ and $\|\Phi_r\phi\|_1\le2\|\phi_1\|_1$.
- (ii) $\mu_k=k(1-r^2)r^{k-1}$. **Typo (fix 1):** the displayed identity is the expansion of $\log(\mu_N/2)$, not of $\log\mu_N$.
  - With $t=\frac2{N+1}$: $\mu_N=2(1-\frac t2)(1-t)^{1/t-1}$.
  - So the correct statement is $\log(\mu_N/2)=\log(1-\frac t2)+(\frac1t-1)\log(1-t)=-1+\sum_{j\ge2}t^j(\frac1{j(j+1)}-\frac1{j2^j})\ge-1$,
    i.e. $\mu_N\ge2/e$.
  - Numerically, at $t=0.3$ the two sides differ by exactly log 2.
  - $\mu_N$ decreases to $2/e$. With exact arithmetic over $N\le3000$ and $N=10^4,\dots,10^8$, $\min(\mu_N-2/e)=1.2\cdot10^{-17}>0$.
  - The conclusion $\mu_N\ge2/e$ is correct, and it is the source's $\frac2e$ (line 2508).
- (iii) The choice of β, made by continuity and monotonicity, is correct. Then:
  - $\Phi_rh=(\Phi_ru+(\Phi_r\phi)u_r)e^{\phi_r}$;
  - $G(\psi)\le\|\psi\|_1$ and $\|\Phi_ru\|_\infty\le1$;
  - $\|\phi_1\|_1=2\int\phi_1^+-\int\phi_1\le\frac1e+\log\frac1G$;
  - $1+\frac2e+2\log\frac1G<2(1+\log\frac1G)$.
  This is the source's bound (line 2505).

**Lemma 4.1.**
- Base case: dividing by $z^{k_1}$ is exact.
- The step $\Phi_r$ with $N=K+L$ kills the constant term (μ₀ = 0) and multiplies the target by $\mu_{K+L}\ge2/e$.
- The induction uses $G\le G'$, hence $1+\log\frac1{G'}\le1+\log\frac1G$. The product $2^{s-1}(1+\log\frac1G)^{s-1}\cdot2(1+\log\frac1G)G$
  is correct.
- The final step is Lemma 1.3(ii) applied to the block, which costs only $2^L$. VALID.

**Proposition 4.2.**
- Three events, each failing with probability ≤ ¼:
  - $\|g\|^2\le9.6$ (Markov with 2.4);
  - $\sum_{M_{\rm sm}}|\hat g|^2\le16\delta$ (mean ≤ 4δ);
  - $s\le16a|\Sigma_{\rm far}|$ (mean ≤ $4a|\Sigma_{\rm far}|$ by Lemma 1.1(e)).
- $\int_F|h|^2\le\frac53\delta$ and $G_\delta=\sqrt2(5/3)^{1/4}\delta^{1/4}=1.607\,\delta^{1/4}\le1$, which needs δ ≤ 0.145.
- Head positions $D+m\le D-L-1$; the block starts at $D-L$ and $\hat B(L)=\hat g(0)/\sqrt{9.6}$.
- $\log\frac1{G_\delta}\le\frac14\log\frac1\delta$.
- The bracket is ≥ 1, so raising it to the power $16a|\Sigma_{\rm far}|$ is monotone.
- The constant is 11.89 < 12. VALID with fix 3.

**Theorem B.**
- $\delta'_k=\delta_k+e^{-2Ca_kb_k}$, which uses fix 3. Then $\log\frac1{\delta'}\le2Cab$.
- The exponent is $4\kappa ab\log2+16\eta\frac{ab}{\log ab}(\log\frac e2+\frac13\log(2+Cab))=(4\kappa\log2+\frac{16}3\eta+o(1))ab$.
- Modulation ($\lambda>0$, window $\Lambda+\lambda$): the far part is $\Sigma_{\rm far}-\lambda$, of the same measure, and the
  smallness integral is unchanged.
- Modulation ($\lambda<0$): the far part is contained in $\Sigma_{\rm far}+|\lambda|$, and the smallness integral decreases.
- Lemma 1.4 with $\vartheta=\frac1{12}$ gives $C>48\kappa\log2+64\eta$. VALID.

**Corollary B.1.**
- Setting: $\Lambda=0$ and $\Sigma_{\rm far}=\Sigma$ with $|\Sigma|\le b$.
- The loss is $\frac{16}3ab\log ab\,(1+o(1))$ and the gain is $\frac C{12}ab\log ab$, so $C>64$.
- For $\lambda>0$ use the window $\lambda$ (cost $2^{4a\lambda}$), or put $[-\lambda,0)$ into the far part. The extra cost is
  $O(a\lambda\log ab)=o(ab\log ab)$, absorbed in the $o(1)$ of Lemma 1.4 in its $ab\log ab$ form (fix 9).
- VALID: an explicit improvement of the source's proved 97. Compare the source's events (12ab, 12(Φ² + Ψ²), ‖g‖ ≤ 3) and its
  exponent $12ab\log(144ab)$ against the gain $\frac{97}8ab\log ab$.

### 3.6 Lemma 5.1, Proposition 5.2, Theorem C

**Lemma 5.1.** Each step was checked.
- *Step 1.* $|\phi_1|\le\log^+|h|+\lambda$ on all three ranges of $|h|$. $\int(\log^+|h|)^k\le\sup_{x\ge1}(\log x)^kx^{-2}=(\frac k{2e})^k$,
  with the maximum at $\log x=k/2$. Then Minkowski.
- *Step 2.*
  - $\theta=\frac d{dt}$ under $z=e^t$. The Cauchy estimate on $|t|<\log\frac1r$ gives $j!(1-r)^{-j}$.
  - The kernel of $\theta\phi$ is $\frac{2w\zeta}{(\zeta-w)^2}$, with $L^1$ norm $\frac{2\varrho}{1-\varrho^2}$; then Young's inequality.
  - Cauchy's integral for the $(j-1)$-st derivative of $\theta\phi$ on $|t|=R=\frac12\log\frac1r$, with $|rze^t|\le r^{1/2}$ and
    Minkowski, gives $(j-1)!2^j(1-r)^{-j}\|\phi_1\|_q$.
- *Step 3.*
  - Faà di Bruno: $e^{-\phi}\theta^l e^\phi=Y_l(\theta\phi,\dots)$.
  - Hölder with $k$ factors in $L^k$.
  - $\sum_{|\pi|=k}\prod_B(|B|-1)!=c(l,k)$ (permutations with $k$ cycles), and $(\lambda+\gamma k)^k\le(\lambda+\gamma l)^k$.
  - The rising factorial $x^{(l)}\le(x+l)^l$.
  - $\frac{i!}{l!}\le i^{i-l}$, and $X\ge2d\ge2i$ gives the geometric factor 2.
  - Expanding $p$ with $e_m(k)\ge0$ gives (5.3).
- *Step 4.*
  - $p(\theta)$ kills the head and multiplies the target by $p(N)$. $V=e^{\phi_r}\tilde\Psi$ with $\tilde\Psi$ analytic and
    $|\tilde\Psi|=|\Psi|$ on $\mathbb T$.
  - (i): $|V(0)|\le G(V)=G(e^\phi)G(\tilde\Psi)\le G(e^\phi)\|\Psi\|_1$.
  - (ii): Lemma 1.3(i) with $\int\phi_1^+\le\frac1{2e}$, the $H^1$ Poisson bound 3 at radius ½, and Cauchy.
- *Step 5.*
  - $N\ge d$: the $k_j$ are distinct integers in $[0,N)$; if $\eta N<1$ then $k_d\le N-1$.
  - $r^{-N}\le e^d$.
  - $\prod(k_j+2XN/d)/(\eta N)^d\le((1+2X/d)/\eta)^d$, with $1+2X/d=5.7358+4\lambda/d$.
- *Absorption.*
  - $\max_\lambda(d\log\frac{4\lambda}d-\vartheta\lambda)=d\log\frac4{e\vartheta}$.
  - $5.74\le\frac4{e\vartheta}$ for $\vartheta\le\frac14$.
  - Constants: $4\sqrt3=6.93<7$ and $11.77\cdot2=23.5<23.6$.

The lemma uses nothing about $F$ beyond $|F|\ge\frac12$; the head positions are arbitrary in $[0,(1-\eta)N]$. Numerically, the exact
extremal constant is below both forms of the bound in 15 cases (§4). VALID.

**Proposition 5.2.**
- If $M_{\rm far}\ne\emptyset$, then $D=\max_{M_{\rm far}}|m|\le T/\omega$ and $|m|\ge\eta T/\omega\ge\eta D$. So the head
  positions are $\le(1-\eta)D$, the target is at $N=D$, and $k_d<N-L$.
- The case $M_{\rm far}=\emptyset$ reduces to Proposition 3.0, whose bound is smaller.
- $\rho^{1/12}=(\frac53\delta)^{1/24}$, and the constant is 149.4 < 150. VALID with fix 3.

**Theorem C.**
- Modulation, $\lambda>0$: $\eta T+\lambda\ge\eta(T+\lambda)$, so the far part stays in one η-scale.
- Modulation, $\lambda<0$, with the window $\Lambda+2|\lambda|/\eta$:
  - if $\eta T<2|\lambda|$, every shifted far point lies inside the window;
  - otherwise the far points lie in $[-T,-\frac\eta2T]$;
  - the smallness integral does not increase.
- Proposition 5.2 with $\eta/2$, and Lemma 1.4 with $\vartheta=\frac1{24}$, give
  $C>24(4\kappa\log2+16\log\frac{192}\eta)=96\kappa\log2+384\log\frac{192}\eta$. VALID.

### 3.7 Lemma 6.1, Proposition 6.2, Theorem D, Corollaries D.1 and D.2 (checked carefully)

**Lemma 6.1.**
- Steps 2–5 of Lemma 5.1 use the bound $\|\phi_1\|_k\le\lambda+\gamma k$ only. With a general γ, $X=2(\lambda+(\gamma+1)d)$ and
  $R_d=2(e(1+4\lambda/d+4(\gamma+1))/\eta)^d$.
- $\hat V(N-K)=\hat h(N)$, because the coefficient of $z^N$ in $(p(\theta)h)_r$ is $\mathfrak m\hat h(N)$.
- $u'=\tilde\Psi/O$ is in $H^\infty$ with $|u'|\le1$: it is in the Smirnov class with bounded boundary values. $V=e^{\phi'}u'$.
- Concavity: $\frac{d^2}{dx^2}(\log(e^k+x))^k$ has the sign of $k-1-\log(e^k+x)<0$ (checked on a grid). Hence
  $\|\log^+|\tilde\Psi|\|_k\le\log(e^k+R_d)\le k+\log(1+R_d)$.
- $P_r*$ does not increase $L^k$ norms, keeps the mean, and $(P_r*\phi_1)^+\le P_r*\phi_1^+$.
- $\int\log^+|\tilde\Psi|\le\log(1+\|\tilde\Psi\|_1)$. VALID.

**Proposition 6.2.** The bookkeeping was redone line by line.
- *Stage structure.*
  - At stage $i$ the current function is $e^{\phi^{(i)}}u^{(i)}$ with $\|\phi^{(i)}_1\|_k\le\lambda_i+\gamma_ik$, where
    $\gamma_i=\frac1{2e}+i-1$.
  - $p_i(\theta)$ and the dilation multiply the coefficients outside $J_i$ by non-zero factors and keep the order.
  - The shift $z^{-K}$ is common to all later groups and to the block, so the relative positions are preserved.
  - In stage coordinates the hypothesis of Lemma 6.1 is $N-k_j\ge\eta D_i$, and $D_i\ge d_i$.
- $1+4(\gamma_i+1)=1+\frac2e+4i\le2+4i$, which gives the stated $R_i$.
- $\log(1+R_i)\le c_i+\vartheta_i\lambda_i$:
  - $1+R_i\le3Q^{d_i}$ with $Q=e(2+4i+4\lambda_i/d_i)/\eta$;
  - $\log(1+x)\le\vartheta x+\log\frac1\vartheta$ is applied to $x=\frac{4\lambda_i}{(2+4i)d_i}$, and $\frac4{2+4i}<1$;
  - numerically, the largest value of $\log(1+R_i)-(c_i+\vartheta_i\lambda_i)$ over a grid is −1.80.
- The recursion $\lambda_{i+1}\le(1+\vartheta_i)\lambda_i+c_i$ gives $\lambda_i\le(1+\frac1{100q})^q(\lambda_1+S)\le e^{0.01}(\lambda_1+S)$.
- $S\le q\log3+n\log\frac{100eq(2+4q)}\eta\le n\log\frac{1800eq^2}\eta$, using $2+4q\le6q$ and $q\le n$.
- $3\sum\log(1+R_i)\le3S+0.0303(\lambda_1+S)\le3.05S+0.031\lambda_1$.
- The final bound:
  - $|\hat B(L)|\le2^Le^{4/(3e)}(\sqrt3\rho^{1/2})^{1/3}\prod(1+R_i)^3$;
  - the exponent 3 is $\frac83+\frac13$, and it is correct because both $\int(\phi_1')^+$ and $\int\phi_1'$ grow by at most
    $\log(1+R_i)$;
  - $\rho^{1/6-0.031}\le\rho^{1/8}$, $1.634\cdot3^{1/6}=1.961<2$ and $1800e=4893<4900$.
- VALID. The self-check of 05:50 is confirmed, and no slip was found.

**Theorem D.**
- Grouping is by the scale of $|m|\omega$. Inside a group, $|m_j|>\eta\max_{J_i}|m|=\eta D_i$, since $N-k_j=|m_j|$.
- The farthest scale has the lowest positions, so the groups are successive from below.
- Scales of measure zero receive no lattice point almost surely (Lemma 1.1(e) applied to a null set; countably many scales).
- $n=s\le16a|\Sigma_{\rm far}|$ and $\rho^{1/8}=(\frac53\delta)^{1/16}$.
- The constant is $2\sqrt{9.6}\cdot2\cdot(5/3)^{1/16}=12.80<13$, and $3.05\cdot16=48.8<49$.
- If $M_{\rm far}=\emptyset$, Proposition 3.0 applies.
- The hypothesis Λ > 0 is needed for the scale grid and is present. VALID with fix 3.

**Corollary D.1.**
- Λ = b and η = ½.
- The far part lies in $[-b(ab)^K,-b)$, so $q\le\lceil K\log_2(ab)\rceil\le K\log_2(ab)+1$. The text's +2 is harmless, and is also
  what one gets after a modulation by a fixed λ. The double-logarithmic loss does not depend on the additive constant.
- The loss is $4ab\log2+48.8\,ab\log(9800q^2)=(97.6+o(1))ab\log\log ab$. The constructor's 97.6 uses 48.8; with the rounded
  exponent 49 it is 98 (fix 6).
- The gain is $\frac{C_0}{16}ab\log\log ab$. So $C_0>1561.6$ (or $C_0>1568$ with 49) suffices, and $C_0>1600$ is safe.
- Modulation by a fixed λ, keeping the window b:
  - the far part is $(\Sigma\mp|\lambda|)\cap(-\infty,-b)$, of measure ≤ b, inside $[-b(ab)^K-|\lambda|,-b)$;
  - the smallness integral does not increase, because $\xi<-b$ gives $\xi\pm|\lambda|<0$ for large b;
  - so the modulation costs even less than the text allows for.
- Lemma 1.4 in the $e^{\omega_k}$ form (fix 9). VALID WITH FIXES (wording only).

**Corollary D.2.**
- *Scale shift for λ > 0* (window $\Lambda'=\Lambda+\lambda$):
  - upper bound: $|y|<\eta^{-i}\Lambda+\lambda\le\eta^{-i}\Lambda'$;
  - lower bound for $i\ge2$: $\eta^{1-i}\Lambda+\lambda\ge\eta^{2-i}\Lambda'$, which follows from $(1-\eta)\Lambda\ge\eta\lambda$;
  - for $i=1$ only scale 1 is possible.
- *Scale shift for λ < 0* (window Λ):
  - $|y|\ge\eta^{1-i}\Lambda-|\lambda|\ge\eta^{2-i}\Lambda$, which follows from $(1-\eta)\Lambda\ge|\lambda|$;
  - for $i=1$, $|y|\ge\Lambda$.
- So $q\le2q_0$ and $4900(2q_0)^2=19600q_0^2$.
- The far measure is ≤ $b_k$: for λ > 0, $[-\lambda,0)$ lies in the window. The text's $b_k+|\lambda|$ is a harmless overestimate
  (fix 7).
- The lower bound $\Lambda_k\ge b_k$ is used only to make $\Lambda_k\to\infty$.
- Lemma 1.4 with $c=4\kappa\log2+49\log(19600q_0^2/\eta)$ and $\vartheta=\frac1{16}$ gives $C>64\kappa\log2+784\log(19600q_0^2/\eta)$.
  VALID.
- The claim that D.2 contains Theorem C up to constants is correct: an interval $[-T,-\eta T]$ meets at most two grid scales.

### 3.8 Proposition 6.3, (L\*), (L\*\*_{G,A}), and the 1/n! claim

**(L\*) at n = 0 is false as stated (fix 2).** $\mathcal S_0$ contains $h\equiv1$ with $N=0$. With $F$ the half circle,
$\rho^2=\frac12$ and $|c_0|=1>\rho^\vartheta$ for every $\vartheta>0$. Numerically $K_\emptyset(1/\sqrt2)=1>0.9576=\rho^{1/8}$.

Fix: state (L\*) for $n\ge1$ (or with $C^{n+1}$). Then:
- (a) holds as written; in the converse, $n'\ge n\ge1$ and $e^\epsilon\le e^{2\epsilon n}$.
- (b) holds for $n\ge1$.
- In (c) the case $s=0$ (no far lattice points) is covered by Proposition 3.0 with Λ = 0.

Nothing downstream changes: (c) only needs (L\*) for $n=s\ge1$.

**Proposition 6.3, other checks.**
- (a): $C^n\rho^\vartheta\le e^{n\log C-2n\log C}$. In the converse, $n'=\lfloor\lambda/A\rfloor$ gives $e^{-\epsilon n'}\le e^\epsilon\rho^{\epsilon/A}$.
- (b): the final remark of Lemma 2.5 (quoted in §2) is applied to the $n'$-th coefficient, $n'\le n$; $(4en')^{n'}$ is monotone in $n'$.
- (c): the same three good events with Λ = 0. The head is $\{D+m\}$ and $n=s\le16ab$. Lemma 1.4 with $c=16\log C$ and exponent
  $\vartheta/2$ gives $C_{Q5}>32\log C/\vartheta$; via (a) this is $>64A$.
- Modulation adds at most |λ| to b. VALID WITH FIXES (fix 2).

**(L\*\*_{G,A}) ⇒ Q5 (fix 8, wording).**
- The chain $(1+\lambda)^nG/n!\le e^{n(2+\log\mu-\mu)}$ for $\mu\ge1$ is correct.
- To get (L\*_{2A+1}) for $h\in\mathcal S_n$, (L\*\*) must be applied with the actual number $n'\le n$ of head terms (Lemma
  2.5's indexing). Since $\lambda\ge An\ge An'$, the bound is $\le e^{-\lambda/2}\le e^{-An/2}$ once $A$ is large in terms of $C$.
- For $n'=0$ the bound is Jensen's inequality, $|c|\le G$.
- The text's one-liner skips this, but the implication holds.

**The 1/n! counterexample (fix 4).**
- $h=N^{-1/2}\sum_{k<N}z^k=N^{-1/2}\frac{1-z^N}{1-z}$, with $G(1-z^N)=G(1-z)=1$. So $\log G=-\frac12\log N$; this is checked
  numerically for N = 5, 17 and 64.
- The coefficient $c_{N-1}$ (the $(N-1)$-st, counting from $c_0$) equals $G$.
- The refutation needs $(C(1+\frac12\log N))^{N-1}/(N-1)!\to0$ for **every fixed** C. The text omits $C^{N-1}$; with it the limit
  is still 0. With C = 3 the ratio is 36 at N = 5 and $3\cdot10^{-27}$ at N = 64.
- VALID WITH FIXES. The same correction applies to ledger claim 16a in `NOTE.md`.
- The window remark is correct: the example has $\log\frac1G=\frac12\log N$, far below An.

### 3.9 §8 numerics (evidence only)

- The independent primal–dual code `code_audit/primal_dual_check.py` agrees with the constructor's half-circle table to 6 digits.
  - Primal: the explicit extremal $W^*=X/O_t$ is feasible.
  - Dual: the $t$-bound.
  - Examples: dense n = 3, A = 8 gives 1.756846; lacunary n = 5, A = 8 gives 2.726929; one-scale n = 4, A = 8 gives 3.901437.
  - The primal lower bounds and the dual upper bounds agree to all printed digits, which confirms the S-lemma claim of §8.
- The arctan recurrence for $O_t$ agrees with an FFT computation of the outer function (relative difference $2.5\cdot10^{-7}$).
- **Wording (fix 5).** At A = 4 the lacunary values on the half circle are 1.243, 1.095, 1.115, 1.158, 1.199 for n = 1, …, 5. So
  they increase after n = 2, not after n = 3.
- **Caveat on reading the numbers: (L\*_A) needs A > π.** Dense heads on the half circle reduce to the explicit formula
  $K_n^2=\min_t(1+t\rho^2)\sum_{j\le n}|[z^j]O_t^{-1}|^2$. A saddle-point analysis gives
  $-\frac1n\log K_n(e^{-An})\to\epsilon_\infty(A)$, where:
  - $\epsilon_\infty(A)=0$ for $A\le\pi$;
  - $\epsilon_\infty(A)=-e(2A/\pi)$ for $A>\pi$, with $e(b)=b\arctan z_++\log\frac1{z_+}-\frac{\pi b}4$ and $z_+=\frac{b-\sqrt{b^2-4}}2$.
- `code_audit/dense_asymptotics.py` (600 digits, n up to 160) confirms this:

  | A | n = 5 | 9 | 20 | 40 | 80 | 160 | predicted limit |
  |---|---|---|---|---|---|---|---|
  | 2 | 0.1037 | 0.0644 | 0.0301 | 0.0153 | 0.0078 | 0.0039 | 0 |
  | 3 | 0.1695 | 0.1063 | 0.0528 | 0.0271 | 0.0134 | 0.0068 | 0 |
  | 4 | 0.3657 | 0.2880 | 0.2175 | 0.1802 | 0.1576 | 0.1442 | 0.1265 |
  | 8 | 1.6563 | 1.5674 | 1.4870 | 1.4448 | 1.4194 | 1.4046 | 1.3855 |

  For A ≤ π, $K_n$ does not decay exponentially: for A = 2, $-\log K_n$ stays between 0.52 and 0.63 for n = 5, …, 160. So
  (L\*_A) is false for $A\le\pi$ already for dense heads. This is the saddle-point prediction, confirmed numerically at A = 2 and 3.
- None of this contradicts the constructor. Dense heads are covered by Lemma 1.3 in (L\*) form ($C=4$, $\vartheta=\frac16$),
  which gives (L\*_A) with $A=12\log4\approx16.6$ via Proposition 6.3(a). But the decreasing dense column at A = 4 converges to about 0.13, not to a comfortable margin.
  A search for violations at A = 4 with porous F and larger n could succeed without saying anything about (L\*) itself, which only
  needs some A. Reading 1 of §8 ("no computed case violates (L\*_A) with A = 4") should carry this caveat.

## 4. Independent numerics (evidence only)

All scripts are in `code_audit/`; each has an `out_*.txt` file next to it.

| Script | What it checks | Result |
|---|---|---|
| `constants_check.py` | every numerical constant in §§1–6: weight sums, $e^{4/(3e)}$, prefactors 12, 150, 13, μ_N ≥ 2/e exactly, 5.74, 11.8, 23.6, the absorption steps, the Proposition 6.2 bookkeeping (3.05, 0.031, 4900), 97.6 and 1561.6, concavity in Lemma 6.1, Propositions 2.1 and 2.3, the flat polynomial, (L\*) at n = 0 | all OK; one typo (fix 1); (L\*) false at n = 0 (fix 2) |
| `primal_dual_check.py` | exact head-problem constant on the half circle by two independent bounds (primal feasible $W^*$, dual $t$-bound) for dense, lacunary and one-scale heads, n ≤ 5, A ∈ {2, 4, 8}; and P = {1} | primal = dual to 6 digits; matches §8; P = {1} ratio → $2\sqrt2/\pi$ |
| `lemma_bounds_check.py` | exact $K$ against Lemma 5.1(i) (both forms), Lemma 4.1 (smallness form), Proposition 6.2 (lacunary, groups of size 1) and Lemma 1.3 (dense), at λ = 10–800 | every bound holds; margins are $10^{-0.8}$ to $10^{-170}$ |
| `halfplane_check.py` | the half-plane inequality of §3.4 on Gaussians | max log(LHS/RHS) = −1.97 |
| `dense_asymptotics.py` | dense heads for n ≤ 160 | limit 0 for A ≤ π; 0.1265 at A = 4 |

These are spot checks. They cannot verify a uniform statement, and the proofs do not depend on them.

## 5. Literature

**Searches done (2026-12-08).**
- Web searches:
  - one-sided / semi-axis uncertainty with distribution or rearrangement hypotheses;
  - "Jaming survey uncertainty principles Nazarov";
  - "Malman one-sided";
  - "uncertainty principle decreasing rearrangement";
  - "Kulikov Ramos Oliveira one-sided";
  - "Fernández-Bertolin Gröchenig Jaming".
- OpenAlex: full-text search "Nazarov local estimates exponential polynomials uncertainty" (458 hits, top ones scanned) and a
  title search. The 1993 paper itself is not indexed there, so no citing-works list was available.
- arXiv metadata for 2310.20188 and 2506.06911.
- Havin's 2001 survey, read in full text and searched for semi-axis results.
- The project's openness block for P005-Q5 (`catalog/openness/E1_uncertainty.md`, 2026-12-06), which lists further arXiv and
  OpenAlex searches with no hit.

**What exists.**
1. *The source* (Nazarov, St. Petersburg Math. J. 5 (1994), Russian original 1993).
   - Theorem 2.4: $e^{97ab\log ab}$; "1+ε" is asserted without proof.
   - Theorem 2.2 / Corollary 2.3: two-sided, log-free.
   - Lemma 2.5 and its Corollary.
2. *Pointwise one-sided theory.*
   - Morgan 1934, part (B): both $f$ and $\hat f$ small as $x\to-\infty$, sharp constant $b_2(p)$. By the source (lines 2158–2165),
     it does not matter whether the decrease of f is one- or two-sided.
   - Dzhrbashyan's "unilaterally sufficient" pairs, with pointwise or integral estimates on a ray, as described in V. P. Havin,
     *On the uncertainty principle in harmonic analysis*, in: Twentieth Century Harmonic Analysis — A Celebration, NATO Sci.
     Ser. II 33 (2001), §2.2.
   - A. Bonami and B. Demange, survey, Collect. Math. (2006).
   - B. Demange, Mém. SMF 119 (2009): one-sided Hardy/Beurling theorems for tempered distributions.

   All of these use pointwise or weighted hypotheses on $f$, which give analytic continuation. A distribution majorant on $f$ does
   not (constructor §7, failed route; agreed).
3. *Half-line spectra.* The log-integral (Szegő–Krein) theorem settles the case f̂ = 0 on a half-line. Its quantitative form, the
   Jensen inequality in the half-plane, gives Theorem A with C > π² (§3.4).
4. *Two-sided or rearrangement-type results.* None of these has a one-sided distribution hypothesis.
   - Jaming, *Nazarov's uncertainty principles in higher dimension*, J. Approx. Theory 149 (2007).
   - Jaming, *On the Fourier transform of the symmetric decreasing rearrangements*, Ann. Inst. Fourier 61 (2011). It relates
     rearrangements to a higher-dimensional Nazarov principle, two-sided.
   - Jaming, *Uncertainty principles for orthonormal bases*, Sém. EDP 2006, exposé XV.
   - Bonami–Demange–Jaming, Rev. Mat. Iberoam. 19 (2003): Hermite functions, two-sided Beurling–Hörmander-type.
   - Hedenmalm, J. Anal. Math. 118 (2012): Beurling's theorem, two-sided.
   - Kulikov–Nazarov–Sodin: Fourier uniqueness pairs of discrete sets.
   - Gonçalves–Oliveira e Silva and coauthors: sign uncertainty, an uncertainty principle for roots.
   - Kulikov–Oliveira–Ramos, Rev. Mat. Iberoam. 40 (2024): Gaussian decay, two-sided.
   - Fernández-Bertolin–Gröchenig–Jaming, J. Math. Anal. Appl. 469 (2019): Heisenberg uniqueness pairs and PDE uniqueness.
5. *One-sided, other conclusions.* B. Malman, arXiv:2310.20188: one-sided decay of $\int_x^\infty|f|$ forces spectral clumping.
   B. Malman, arXiv:2506.06911: a critical majorant for the Khinchin–Ostrowski property. The latter concerns uniqueness from
   smallness of analytic polynomials on sets $E\subset\mathbb T$ under growth majorants. It is a qualitative cousin of the head
   problem (L\*); it does not give (L\*).
6. *Operator mechanism.*
   - Annihilating polynomials in a differential operator are classical in Turán-type arguments.
   - The source uses $\prod_j(\cdot-\lambda_j)$ in §2.5 (lines 2934–2945).
   - An unrefereed 2026 preprint on a disk-growth Remez principle and the measurable Turán–Nazarov inequality prunes exponents with
     first-order operators.
   - None of these works in $H^2(\mathbb D)$ with smallness on a set, with conjugation by $e^\phi$ and the Bell/Stirling bookkeeping
     of Lemma 5.1.

**Per-claim assessment.**

| Claim | Assessment |
|---|---|
| Theorem A, Corollaries A.1, A.2 | NEW AS STATED as far as we can tell (no statement found). Low novelty: the pointwise analogues are classical, and a classical half-plane argument gives a better constant (§3.4). |
| Corollary B.1 (64 + ε) | NEW explicit constant (modest): below the proved 97, above the source's unproved 1 + ε. |
| Lemma 4.1, Theorem B | NEW AS STATED; an easy variant of the source's proof of Lemma 2.5. |
| Lemma 5.1, Proposition 5.2, Theorem C | NEW AS FAR AS WE CAN TELL; the mechanism has classical ancestry (item 6). |
| Lemma 6.1, Proposition 6.2, Theorem D, Corollaries D.1 (log log), D.2 | NEW AS FAR AS WE CAN TELL. No log-log or bounded-scales result for the semi-one-sided problem was found. |
| Proposition 2.1 | Standard Gaussian computation (known-type). |
| Propositions 2.2, 2.3 | Elementary examples (outer functions); folklore-level; not found stated. |
| Proposition 6.3, the 1/n! counterexample | Elementary reductions or examples; not found stated. |
| Q5 | Still open (not claimed). |

## 6. Required fixes (all minor)

1. **Lemma 4.0(ii).** Replace the displayed identity by
   $\log(\mu_N/2)=\log(1-\frac t2)+(\frac1t-1)\log(1-t)=-1+\sum_{j\ge2}t^j(\frac1{j(j+1)}-\frac1{j2^j})\ge-1$, where $t=\frac2{N+1}$.
   Then $\mu_N\ge2/e$.
2. **(L\*) and Proposition 6.3.** State (L\*) for $n\ge1$, or with $C^{n+1}$. As written it fails for $n=0$ ($h\equiv1$, $N=0$).
   In Proposition 6.3(c) treat $s=0$ by Proposition 3.0 with Λ = 0. Proposition 6.3(a) and (b) then hold as written for $n\ge1$.
3. **Propositions 3.0, 4.2, 5.2 and Theorem D.** State them for every δ with (defining quantity) ≤ δ ≤ 1/2 (1/20 in Proposition 4.2).
   The proofs use δ only as an upper bound, and Theorems A and B and Corollary B.1 apply them with a larger δ.
4. **The 1/n! claim** (`constructor_A.md` §6.2 and ledger claim 16a). Write $(C(1+\frac12\log N))^{N-1}/(N-1)!\to0$ for every fixed C.
5. **§8 text.** "the lacunary values increase after n = 3" should read "after n = 2". Add the caveat of §3.9: (L\*_A) can hold
   only for A > π, and the dense rate at A = 4 tends to about 0.13.
6. **Corollary D.1.** Write $q\le K\log_2(ab)+1$ (or + 2 after modulation). Say that 97.6 uses the exponent 48.8; with 49 it is
   98, and the threshold is $C_0>1568$. The stated $C_0>1600$ is unaffected.
7. **Corollary D.2.** The far measure after modulation is ≤ $b_k$; the stated $b_k+|\lambda|$ is a harmless overestimate.
8. **(L\*\*_{G,A}) ⇒ (L\*_{2A+1}).** Apply (L\*\*) with the actual number $n'\le n$ of head terms and use $\lambda\ge An\ge An'$.
   The bound is then $\le e^{-\lambda/2}\le e^{-An/2}$ for A large; the case $n'=0$ is Jensen's inequality.
9. **Lemma 1.4.** Add one sentence: the same proof applies with $e^{Ca_kb_k}$ replaced by $e^{\omega_k}$, for any
   $\omega_k\gg a_kb_k$. This covers $\omega_k=Ca_kb_k\log(a_kb_k)$ in Corollary B.1 and $\omega_k=C_0a_kb_k\log\log(a_kb_k)$ in
   Corollary D.1, with the modulation cost $O(a_k|\lambda|\log(a_kb_k))=o(\omega_k)$.

**Recommended, not required.**
- Record in `NOTE.md` the auditor's half-plane proof of Theorem A with C > π² (§3.4), tagged [proved-sketch, auditor], for a blind
  check.
- If it holds up, Theorem A should be presented as a quantitative log-integral theorem, and §§4–6 as the genuinely new part.
