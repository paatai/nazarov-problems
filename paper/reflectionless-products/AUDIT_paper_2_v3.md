# Paper audit 2: version 3 of `paper/reflectionless-products/` (problem N060)

- **Auditor.** Paper auditor 2. This audit was independent: no other auditor's report was read.
- **Object.**
  - `main.tex`, md5 `cdec107cf6cf0f859322115b261256b8`, source commit `b1c0ab58`. `main.tex` is unchanged at HEAD.
  - `main.pdf`, md5 `f1a18bd486d4239f704fd26c9d1c4c86` (working tree), 42 pp.
  - Version 2 (30 pp.) is FINAL.
- **Scope of this audit (the new part).**
  - The title and abstract.
  - The third-version passages: §1.5 (Theorems N, P, Q, S and the comments after them), §1.6 (last paragraph), §1.7 and §1.8.
  - The links back into §8: Lemma 8.11(c), Remark 8.12(b) and Remark 10.5(a).
  - §9 (concentric spheres) and §10 (self-similar measures on a half-line).
  - The new text in §11: Problem `prob:nonproduct` and the paragraph after Conjecture `conj:growth`.
  - §11.3 items (k)–(n), the seven new scripts in `code/`, and the new references.
- **Method.** I read the new part on its own first and derived the key steps before reading each proof. Only then did I compare it with the pipeline documents (comparison section below).
- **Numbering.** Lemma and section numbers are those of the compiled PDF (from `main.aux`).

## Verdict: **PASS WITH FIXES**

The mathematics of the new part is correct. I found no gap in Theorems N, P, Q or S, and Remark 9.6 is complete; it does not need to be labelled as a sketch.

Four fixes are required, and none of them changes a theorem:

- R1, a notational gap: $\omega_0$ is not defined, but is used for $d=2$.
- R2 and R3, the same overclaim in the abstract and in the Scope paragraph: they present the growth question as settled for all self-similar measures, but Theorem S needs (H1) when $\kappa\ge\beta$, and §11 itself says this case is open.
- R4, an inaccurate description of a numerical grid in §11.3(m).

All four old strings below occur exactly once in `main.tex`. With the four replacements applied to a scratch copy, the paper builds cleanly (`/tmp/a2v3_fixbuild`): 42 pp., no warnings, no undefined references.

## Required fixes

### R1. §9, first paragraph (line 1112): $\omega_0$ is used but not defined

The notation sentence defines $\omega_{n-1}$ only for $n\ge2$. The proof of Lemma 9.1 (lines 1140, 1142 and 1154) uses $\omega_{d-2}$, the constant in the image of $\sigma$ under $y\mapsto y_1$. For $d=2$ this is $\omega_0$, which is not defined.

Old (unique):
```
$\omega_{n-1}=\cH^{n-1}(S^{n-1})$ for $n\ge2$,
```
New:
```
$\omega_{n-1}=\cH^{n-1}(S^{n-1})$ for $n\ge1$ (so that $\omega_0=2$),
```
$\cH^0$ is the counting measure, and $S^0=\{\pm1\}$. With $\omega_0=2$, my independent $d=2$ computations reproduce the paper's values: Lemma 9.2 is reproduced to $6\cdot10^{-18}$, and $\kappa^*(2)$ for $s=1.5$ to 13 digits (checks (2) and (8) below).

### R2. Abstract (line 53), last sentence: overclaim on self-similar measures

As worded, the open question excludes all self-similar measures, so it suggests that the self-similar case is resolved. It is not:

- Theorem S assumes (H1) when $\kappa\ge\beta$.
- §11 says, correctly (line 1562), that Conjecture `conj:growth` and the stronger question "remain open … for self-similar measures of exponent $\kappa\ge\beta$ that violate (H1)".
- Even under (H1), the paper proves only the lower bound and the equality case. It does not determine which exponents in $(1+\frac\beta2,1+\beta)$ occur (Remark 8.12(b)).

Old (unique):
```
which growth rates at infinity are possible for reflectionless product measures supported in a half-space that are not self-similar, and whether
```
New:
```
which growth rates at infinity are possible for reflectionless product measures supported in a half-space, and whether
```

### R3. §1.7 Scope (line 320): the same overclaim

"settles the self-similar case under (H1)" overstates what Theorem S proves. Theorem S gives $\kappa\ge1+\frac\beta2$ and the equality case, but the realized exponents are not determined. "and not self-similar" also drops the self-similar measures that violate (H1), which line 1562 lists as open. The new text states exactly what the last sentence of Theorem S proves.

Old (unique):
```
that are not single atoms and not self-similar (Theorem~\ref{thm:K} excludes growth $O(R^a)$ with $a<\beta$, Theorem~\ref{thm:S} settles the self-similar case under \eqref{eq:H1}, and
```
New:
```
that are not single atoms (Theorem~\ref{thm:K} excludes growth $O(R^a)$ with $a<\beta$, Theorem~\ref{thm:S} gives the lower bound $cR^{1+\beta/2}$ for self-similar measures, under \eqref{eq:H1} if the exponent of self-similarity is at least $\beta$, and
```
If suggestion S1 below is adopted, the self-similar (H1) case is in fact settled. The words "and not self-similar" would still have to go, because of the self-similar measures without (H1).

### R4. §11.3 item (m) (line 1628): the grid is on the closed strip

`code/check_halfline_symbol.py`, line 71, uses `kgrid = [b + (1 + b/2 - b)*i/60 for i in range(0, 61)]`. This grid contains both edges, $\Re z=\beta$ and $\Re z=1+\frac\beta2$, and the reported minimum (normalised value $8.7\cdot10^{-11}$) lies on the right edge, at $z=1.15+10^{-6}\mathrm i$ for $\beta=0.3$. The text says "the strip $\beta<\Re z<1+\frac\beta2$". Lemma 10.2(d) proves positivity on that open strip, and on the right edge by its explicit formula, but the description of the numerics should match the grid that was computed.

Old (unique):
```
grid of the strip $\beta<\Re z<1+\frac\beta2$
```
New:
```
grid of the closed strip $\beta\le\Re z\le1+\frac\beta2$
```

## Optional suggestions (not required)

**S1. The exponents of Theorem L(ii) fill $(1+\frac\beta2,1+\beta)$.** This is my own argument; it was not checked by the three passes, and it needs its own check if adopted.

*Claim.* For every $\kappa_0\in(1+\frac\beta2,1+\beta)$ there is $\lambda>1$ such that $\nu_{\lambda,\kappa_0}$ is $k$-reflectionless. Moreover, as $\lambda\to1$ the smallest zero of $D_\lambda$ in $(\beta,1+\beta)$ tends to $1+\frac\beta2$, and as $\lambda\to\infty$ every zero tends to $1+\beta$.

*Sketch.*

1. **The limit $\lambda\to1$.** Let $\alpha=\kappa_0-\beta\in(0,1)$. By Remark 10.5(a), $D_\lambda(\kappa_0)=(\lambda^\alpha-1)\sum_m\mathcal G_e(m\Lambda)$.
   - $\mathcal G_e$ is continuous (Lemma 10.3).
   - It is locally of bounded variation; near $0$, $\mathcal G_e(u)=1+O(|u|^{1-\beta})$.
   - It satisfies $|\mathcal G_e(u)|\le Ce^{-\min(\alpha,1-\alpha)|u|}$.

   Hence the Riemann sums give $\Lambda\sum_m\mathcal G_e(m\Lambda)\to\int\mathcal G_e=\mathcal B(\kappa_0)<0$ (Lemma 10.2(b)), so $D_\lambda(\kappa_0)<0$ for $\lambda$ close to $1$.
2. **The limit $\lambda\to\infty$.** In the series of Lemma 8.11(c):
   - the first term is at least $\lambda^{\kappa-\beta}$;
   - the first series is at most $C\lambda^{-\beta}$ for $\kappa\ge\beta$ and $\lambda\ge2$;
   - by the mean value bound in that proof, the second series is at most $C\lambda^{\kappa-\beta}\lambda^{\kappa_1-1-\beta}$ for $\kappa\le\kappa_1<1+\beta$.

   Hence $D_\lambda>0$ on $(\beta,\kappa_1]$ for $\lambda\ge\lambda_0(\kappa_1)$.
3. **Continuity in $\lambda$.** The same bounds are locally uniform in $\lambda\in(1,\infty)$, so $\lambda\mapsto D_\lambda(\kappa_0)$ is continuous by the Weierstrass test.
4. **Conclusion.** The intermediate value theorem gives $\lambda^*$ with $D_{\lambda^*}(\kappa_0)=0$, and the proof of Theorem L(ii) applies. Step 1 at $\kappa_0=1+\frac\beta2+\varepsilon$, together with $D_\lambda>0$ on $(\beta,1+\frac\beta2]$ (Remark 10.5(a)), gives the limit of the smallest zero.

*Consequences.*

- With Theorems S and I, the exponents of the $\lambda$-self-similar (for some $\lambda$) $k$-reflectionless measures that satisfy (H1) are exactly $[1+\frac\beta2,1+\beta)$.
- The hyperplane configurations of Theorem L realize every growth exponent in $(d+\frac\beta2,d+\beta)$.
- If adopted, several passages could be updated: the last sentence of Remark 8.12(b); the last sentence of §11.1 (line 1562: "its limit $1+\frac\beta2$ as $\lambda\to1$ [is] known only numerically"), which would then hold for the smallest zero by proof; the comment after Theorem Q; and Scope.

*Numerical support* (`audit2_halfline_independent.py`, check (6)): for each pair, $D_\lambda(\kappa_0)<0$ at $\lambda\in\{1.01,1.1\}$, and $D_\lambda(\kappa_0)>0$ for $\lambda\in[10^2,10^{12}]$, with one sign change on the grid.

| $\beta$ | $\kappa_0$ | $\lambda^*$ |
|---|---|---|
| 0.5 | 1.3 | 3.68376411459 |
| 0.5 | 1.4 | 52.6254021695 |
| 0.3 | 1.2 | 9.0296720404 |
| 0.3 | 1.25 | 183.385783482 |

At each $\lambda^*$, bisection of $D_{\lambda^*}$ on $(1+\frac\beta2,1+\beta)$ returns $\kappa_0$.

**S2. "mild energy condition" (abstract) versus "a genuine restriction" (§1.5, line 306).** The two descriptions of (H1) pull in opposite directions. I suggest "under an energy condition" in the abstract.

**S3. The letter $h$.** It is used for three things:

- the Beta difference $h(z)$ of Lemma 8.5 (`lem:screening`), recalled in §10 (line 1416);
- the function $h(u)$ in Lemma 9.9 and in the proof of Theorem P;
- the constant $h_\beta$ of Lemma 10.2.

Since §1.6 identifies $\mathcal B$ with the §8 Beta difference "up to sign", renaming the function $h(u)$ of §9 (for instance to $q$) would avoid confusion.

**S4. Item (m): the exception at $\lambda=1.01$ has a simple explanation.** The sign-change grid of the script starts at $1+\frac\beta2+10^{-4}$ (`check_halfline_symbol.py`, line 98). For $\lambda=1.01$ the smallest zero lies at $1+\frac\beta2+7.3\cdot10^{-6}$ ($\beta=0.3$) and at $1+\frac\beta2+3.8\cdot10^{-5}$ ($\beta=0.5$); for $\beta=0.8$ it lies at $1+\frac\beta2+3.0\cdot10^{-4}$. My check (5) gives $D(1+\frac\beta2+10^{-4})=-1.25\cdot10^{-3}$, $-5.2\cdot10^{-4}$ and $+1.1\cdot10^{-3}$ for these three values of $\beta$. So the zero lies below the first grid point. Saying so would turn "no sign change is detected" into positive evidence.

## Checks by focus item

### 1. Theorem N (concentric spheres)

- **Reduction to one equation.**
  - By rotation invariance and the scaling $\mu(\lambda A)=\lambda^{d-1+\kappa}\mu(A)$, the limit field on $S_i$ is $|x|^{\kappa-\beta}\Sigma_\lambda(\kappa)\hat x$ (Lemma 9.4(b)). I derived this before reading the proof.
  - For $\kappa>\kappa_H$, Proposition 9.5(a) writes the JNRT pairing as $-\Sigma_\lambda(\kappa)\int f|x|^{\kappa-\beta}\hat x\,d\mu$. So $\Sigma_\lambda(\kappa)=0$ implies that $\mu$ is reflectionless.
  - Conversely, Proposition 9.5(b) uses the explicit test function $x_1\chi(|x|)$, which gives $-\frac{\omega_{d-1}}d\Sigma_\lambda(\kappa)e_1$, for all $\kappa>\kappa_D$.
  - The proof goes through the pairing and Lemma `lem:local`(a), not through the pointwise criterion of the product-measure part. That is the right route, because $\mu_{\lambda,\kappa}$ is not a product measure.
- **Domination (writer's own write-up).** On $S_i$ the bound is $C(1+|i|)(1+\lambda^{i(\kappa-\beta)})$, and $\mu(S_i)=\omega_{d-1}\lambda^{i(d-1+\kappa)}$. The sum over $\lambda^i<R_f$ converges if and only if $d-1+\kappa>0$ and $d-1+2\kappa-\beta=2(\kappa-\kappa_H)>0$. I checked this identity, so the bound is correct and sharp at $\kappa_H$. The bound on $F^U_\varepsilon$ in Lemma 9.4(b) is also correct.
- **Strict monotonicity.**
  - Termwise, $\partial_\kappa\Sigma_\lambda=\Lambda\sum_j j\lambda^{j(\kappa-\beta)}\phi(\lambda^{-j})$, and every term with $j\ne0$ is negative, because $\phi<0$ on $(0,1)$ and $\phi>0$ on $(1,\infty)$ (Lemma 9.1, by subharmonicity).
  - Termwise differentiation is justified by local uniform convergence of the differentiated series, which follows from the bounds of Lemma 9.1(c),(d). These carry the fix m1, $|\phi^{(m)}|\le C_mu^{-s-m}$.
  - At $1+\beta$: $\phi(u)\le-c_0u$ gives $\Sigma_\lambda\to-\infty$.
- **Sign at $\kappa_H$.**
  - $\kappa_H-\beta=-\frac s2$, so $\Sigma_\lambda(\kappa_H)=\phi(1)+\sum_{j\ge1}\lambda^{-js/2}\phi^\sharp(\lambda^j)$, with $\phi^\sharp(\rho)=\rho^s\phi(\rho)+\phi(\rho^{-1})$.
  - The Kelvin identity $|\rho e_1-y|=\rho|\rho^{-1}e_1-y|$ on the unit sphere gives $\phi^\sharp(\rho)=(1+\rho^{-1})\int(1-y_1)|\rho^{-1}e_1-y|^{-s-1}d\sigma>0$ (Lemma 9.2).
  - I re-derived this and checked it numerically for $d=2,3,4$ (check (2)): relative error $\le6\cdot10^{-18}$ for $d=2$ and $\le10^{-25}$ for $d=3,4$; the left side is positive on all samples.
  - $\phi(1)=g(1)/2>0$ for $d=3$, to 15 digits (check (1)).
- **Theorem N(i).** Local finiteness ($\kappa>1-d$), diffuseness ($\kappa>\kappa_D$), restricted growth ($\kappa<1+\beta$) and $\mu(B(0,R))\asymp R^{d-1+\kappa}$ are all correct (Lemma 9.3).
- **Not a rigid image of a product (Theorem N(iii)).** A rigid image of $m_{d-1}\otimes\nu$ is invariant under the translations along a $(d-1)$-dimensional subspace. $\mu_{\lambda,\kappa}$ is invariant under no nonzero translation, because its support is a union of spheres centred at $0$. Correct.
- **Remark 9.6 (adversarial audit only): CONFIRMED.**
  - Lemma 9.4(a) states monotonicity on all of $(1-d,1+\beta)$, so $\Sigma_\lambda(\kappa)\ge\Sigma_\lambda(\kappa_H)>0$ for $\kappa_D<\kappa\le\kappa_H$.
  - Proposition 9.5(b) is stated for $\kappa>\kappa_D$.
  - For $\kappa\le\kappa_D$ the measure is not diffuse (Lemma 9.3(b)).
  - The argument is complete, and the remark's closing sentence, that 9.5(a) needs $\kappa>\kappa_H$, is accurate. No "sketch" label is needed.

### 2. Theorem P ($\kappa^*>1$; range $(1,1+\beta)$)

- **Mellin closed form (Lemma 9.7).**
  - I re-derived it from the Riesz composition formula: the potential of $\sigma$ is the Riesz potential of a radial measure, and its Mellin transform factors into the Gamma quotients.
  - Numerically (check (3)), the closed form agrees with direct quadrature of $\int u^{\beta-\kappa-1}\phi(u)\,du$, using the elementary closed form of $\phi$ for $d=3$, to $\le7\cdot10^{-18}$. This holds at 8 real and complex values of $\kappa$ for each $s\in\{2.3,2.5,2.9\}$; most points agree to $10^{-30}$.
  - $\mathcal M(1)=0$ (the factor $1/\Gamma(0)$). $\mathcal M>0$ at $\kappa=0.5$, and $\mathcal M<0$ at $1+\frac\beta2$.
- **Phase (Lemma 9.8).** The digamma series (DLMF 5.7.6), applied to the Gamma quotient, gives $\arg\mathcal M(1+\mathrm i\xi)\in(-\frac\pi2,0)$ for $\xi>0$. I checked the monotonicity argument. Numerically (check (4)), the phase lies in this range on 141 points with $\xi\in[10^{-3},10^4]$, for $d\in\{2,3,4,5,10\}$ and $\beta\in\{0.01,0.3,0.7,0.99\}$.
- **Poisson summation / Fejér (Lemma 9.9).**
  - Poisson summation applied to $x\mapsto e^{x(\kappa-\beta)}\phi(e^{-x})$ gives $\Sigma_\lambda(1)=\frac2\Lambda\sum_{n\ge1}\Re\mathcal M(1+\mathrm i\xi_n)$.
  - Fejér's theorem is applied to the even part $h_e$, which is continuous. The Cesàro means converge, and since the terms are positive the series converges, without assuming absolute summability.
  - This is the reconstruction's route (`blind_reconstruction_C.md`), and the paper's justification is correct.
  - Numerically (check (6)), direct summation and the Fourier side agree to $\le10^{-16}$ for $\lambda\in\{1.5,2,10\}$, and the first 200 Fourier terms are positive.
- **Continuity.** $\Sigma$ is jointly continuous and strictly decreasing in $\kappa$, so $\kappa^*$ is continuous.
- **Limits (writer's Riemann-sum write-up).** $\Lambda\Sigma_\lambda(\kappa)\to\mathcal M(\kappa)$ locally uniformly as $\lambda\to1$. Since $\mathcal M(\kappa_1)<0$ for $\kappa_1\in(1,1+\beta)$, $\kappa^*\to1$. As $\lambda\to\infty$, $\Sigma_\lambda(\kappa_1)\to\phi(1)>0$, so $\kappa^*\to1+\beta$. Onto $(1,1+\beta)$ by the intermediate value theorem, and the growth exponents fill $(d,d+\beta)=(d,s+1)$. Correct.
- **Numerics (check (7)).**
  - $\kappa^*(1.005)-1=2.2\cdot10^{-4}$ and $1+\beta-\kappa^*(10^6)=0.0153$ (with $d=3$, $s=2.5$).
  - $\Lambda\Sigma_\lambda(1.1)=-1.25857$ at $\lambda=1.001$, against $\mathcal M(1.1)=-1.25878$.
- **Item (l) values (check (5)).** My own Illinois root finding on the closed form, with the series summed directly, reproduces all six 15-digit values of $\kappa^*(\lambda)$ ($d=3$, $s=2.5$) printed by `code/check_spheres_exponents.py`, with $|\Sigma(\kappa^*)|\le5\cdot10^{-24}$. For $d=2$, $s=1.5$, angular quadrature gives $\kappa^*(2)=1.1288323985177$, against the constructor's $1.12883239851778$ (check (8)).

### 3. Theorems Q and S (C5/C6)

- **Symbol (Lemma 10.2).**
  - $\mathcal B(z)=B(z,1-\beta)-B(\beta-z,1-\beta)=-h_\beta\Gamma(z)\Gamma(\beta-z)\sin(\pi(z-\frac\beta2))$, with $h_\beta=\frac2\pi\Gamma(1-\beta)\cos\frac{\pi\beta}2$.
  - I re-derived the product form with the reflection formula. Numerically (check (1)), the defining integral, the Beta form and both product forms agree to $\le3.4\cdot10^{-30}$ for $\beta\in\{0.3,0.5,0.8,0.95\}$.
  - The residue at $\beta$ is $1$, and $\mathcal B(1+\frac\beta2)=0$.
- **Strip positivity (writer's minimum-principle write-up).**
  - $\Re\mathcal B$ is harmonic in the strip.
  - Left edge: $\Re\mathcal B$ is $+\infty$ at the pole and positive elsewhere.
  - Right edge: it is positive by the explicit formula of Lemma 10.2(d), which I checked to $\le2\cdot10^{-27}$.
  - At infinity, $\mathcal B(x+\mathrm iy)=-\mathrm i\pi h_\beta y^{\beta-1}(1+o(1))$, so $\Re\mathcal B=O(y^{\beta-2})\to0$. The minimum principle therefore needs the logarithmic barrier, which the proof uses correctly.
  - Numerically (check (2)): $\Re\mathcal B>0$ at 4000 random interior points and 200 points on each edge, for each $\beta$. At $y=10^5$, $\Im\mathcal B/(-\pi h_\beta y^{\beta-1})=1.0$, and $\Re\mathcal B/y^{\beta-2}$ stays bounded.
- **Kernel (Lemma 10.3).** $\mathcal G(u)=e^{-\alpha u}[1+k(e^u-1)]$ is integrable for $0<\alpha<1$, and $\hat{\mathcal G}(\xi)=\mathcal B(\kappa+\mathrm i\xi)$. Numerically (check (3)) this holds to $\le1.6\cdot10^{-30}$, and the formula for $\mathcal G_e$ holds to $\le4\cdot10^{-21}$. $\mathcal G_e$ is continuous: the $u^{-\beta}$ singularities of $\mathcal G(\pm u)$ cancel.
- **Energy identity and absolute convergence.**
  - (H1) is what makes \eqref{eq:Eabs} finite, and with it Fubini's theorem and the periodisation $\mathcal G_e^{\rm per}$. I checked all three ranges of $\tau$ in the proof.
  - Fejér plus monotone convergence ($a_n\ge0$) gives $\sum a_n|\hat\varrho_0(n)|^2=0$. No separate absolute-convergence argument is needed; in any case $a_n=O(|n|^{\beta-2})$ is summable.
- **The cases $\kappa<\beta$ and $\kappa=\beta$.** $\kappa<\beta$ follows from Theorem K, without (H1). For $\kappa=\beta$, $\mathcal G$ is not integrable at $+\infty$, and the proof instead uses the drift $b_\nu>0$ of Lemma 10.1(c), which is correct.
- **Equality case.** At $\kappa=1+\frac\beta2$, $a_0=0$ and $a_n>0$ for $n\ne0$. Hence $\varrho_0$ is uniform, and $\nu=c\,t_+^{\beta/2}dt$. Correct. The converse is Theorem I.
- **Class covered.** The definition requires $\kappa>0$ and $\operatorname{supp}\nu\subset[0,\infty)$. This is correct and matches Lemma 10.1, whose proof uses $\nu(\{0\})=\lambda^\kappa\nu(\{0\})$, which forces $\nu(\{0\})=0$.
  - The equivalence of (H1) with a finite off-diagonal $\beta$-energy for $\kappa>\frac\beta2$ (Lemma 10.1(b)) is correct.
  - The list of covered and uncovered cases after Theorem S is correct; I checked the uncovered densities $|t-t_0|^{-\gamma}$, $1-\frac\beta2\le\gamma<1$, of Remark 10.5(c).
  - Theorem Q follows correctly.
- **Theorem S mechanism (check (7)).** The direct quadrature of $V_\nu$ for densities $t^{\kappa-1}(1+a\cos(\xi_1\log t))$ agrees with the two-mode prediction to $\le2\cdot10^{-12}$.
- **Lemma 8.11 and the zeros of $D$ (checks (4)–(5)).**
  - $D$ by direct series agrees with $(\lambda^\alpha-1)\sum_m\mathcal G_e(m\Lambda)$ to $\le6\cdot10^{-27}$ relative.
  - The zero for $\beta=0.5$, $\lambda=2$ is $1.2709464773742811772$; the paper gives $1.27094647737$.
  - The offsets of the smallest zero from $1+\frac\beta2$ match item (k).

### 4. The writer's own write-ups and Remark 9.6

The domination bound of Proposition 9.5(a), the minimum principle of Lemma 10.2 and the Riemann sums of Theorem P are all correct (details in items 1–3). Remark 9.6 is confirmed (item 1).

### 5. Numerics

- **Reruns of the paper's scripts.** I copied the seven new scripts to `code_audit2_v3/rerun/` and ran them with `nice -n 10` and single-threaded BLAS. All exited with code 0.

  | Script | Time | Result |
  |---|---|---|
  | `check_spheres_exponents` | 24 s | outputs byte-identical to `code/*_output.txt` |
  | `check_spheres_direct` | 5.5 s | identical |
  | `check_halfline_poisson` | 7.5 s | identical |
  | `check_selfsimilar_energy` | 17 s | identical |
  | `check_spheres_poisson` | 2 min 40 s | identical |
  | `check_halfline_symbol` | 20 s | identical except for the two numpy warnings: the committed file captured stderr, my rerun sent it to a separate file. Item (m) discloses these warnings. |
  | `halfline_poisson_tools` | 27 s | no committed output; its self-test is consistent with items (k) and (m) |

- **Independent checks.** I wrote `audit2_spheres_independent.py` and `audit2_halfline_independent.py` with my own formulas and quadratures, at 30 digits; the angular quadrature for $d=2$ runs at 20 digits. All their numbers are quoted above, and every check passes.
- **Honest precision.** Every numerical statement in the new part is labelled as numerical, and the quoted precisions in (k)–(n) and in Remark 8.12 are honest; I reproduced them. The only inaccuracy is the grid description in (m) (R4).
- **What is proved and what is numerical.**
  - The monotonicity of $\kappa^*$ (Remark 9.10(b)) is correctly stated as numerical only.
  - The uniqueness and monotonicity of the zero of $D$ (Remark 8.12(b)) are correctly stated as not proved.

### 6. Citations

- **Landkof `[La]`.** The composition formula for M. Riesz kernels is in Chapter I, §1 ("M. Riesz kernels"), which I confirmed from the table of contents. The DOI resolves. The citation at line 1287 is adequate.
- **DLMF 5.7.6.** The digamma series, cited at lines 317 and 1294; checked online.
- **DLMF 5.11.9.** $|\Gamma(x+\mathrm iy)|\sim\sqrt{2\pi}|y|^{x-1/2}e^{-\pi|y|/2}$ as $|y|\to\infty$, uniformly for bounded real $x$; cited at line 1420 and checked online. It is used correctly for the decay of $\mathcal M$ and for the asymptotics of $\mathcal B$.
- **Unchanged from version 2.** The entries JNRT, JN II (Proposition 10.2, Lemma 10.1 on p. 25, Remark 10.3), Bucur–Valdinoci (§2.4), Abatangelo–Valdinoci ((2.15), Difference 2.8) and Fall (Theorem 1.1), and their uses in the text, are unchanged and correct.

### 7. Scope

- **Correct.**
  - §1.5: "under the hypothesis (H1) when the exponent of self-similarity is at least $\beta$".
  - The statements of Theorems N, P, Q and S.
  - The abstract sentences on spheres ("fill the interval $(d,s+1)$") and on growth ("under a mild energy condition…"; see S2).
  - The answer to Problem `prob:nonproduct`.
  - The paragraph after Conjecture `conj:growth` (line 1562), which correctly says the conjecture is open for non-self-similar measures and for self-similar measures without (H1).
- **Incorrect.** The two overclaims fixed by R2 and R3. Apart from these, nothing claims more for Conjecture `conj:growth` than the self-similar (H1) class.
- **Verification paragraph (§1.8).** It says "three passes" and describes the third pass accurately:
  - both checks confirmed Theorems N, P, Q and S;
  - the reconstruction's arguments are used for the monotonicity of $\Sigma_\lambda$, for Fejér and for the energy identity;
  - the adversarial audit's minor fixes are applied: m1 (derivative bounds), m2 ($h_\beta$), m3 ((H1) qualifier and the list of covered cases), m5 (honest precisions) and m6 (credits);
  - Remark 9.6 (from m4) is "suggested and checked by the adversarial audit only".

### 8. Formalities

- The author line is exactly "Curated by Paata Ivanisvili", both in `\author` (line 46) and in `pdfauthor` (line 5). `pdfinfo` reports the same Author.
- The acknowledgment is exactly "This work was done with Grok Bot and Cursor agents." (line 1633).
- There are no other company or product names.
- The title gained "and concentric spheres", which is appropriate.
- Clean build in `/tmp/a2v3_build` (three `pdflatex` runs): 42 pp. The log has no overfull or underfull boxes, no undefined or multiply-defined labels and no warnings; the only match for "warning" is the description of the `infwarerr` package. The build with R1–R4 applied is also clean (`/tmp/a2v3_fixbuild`).

## Comparison with the pipeline documents

These were read only after my own pass.

- **`targets/reflectionless-products/AUDIT.md`** (third pass; verdict VERIFIED C1/C2, C3, C5, C6). This agrees with my findings. My required fixes concern passages the third pass did not audit (the abstract, Scope, the notation sentence and the description of (m)).
- **`constructor_C.md`.** Its numerical values agree with mine: $\kappa^*$ for $d=3$ to 15 digits, $d=2$ to 13 digits, and the zero $1.27094647737$.
- **`audit_hostile_C.md`.** Fixes m1–m6 are applied as §1.8 says; I checked m1 in Lemma 9.1(c), m2 in $h_\beta$ and m3 after Theorem S. R2 and R3 are remnants of m3's concern ("overstates the class") in two places that m3 did not mention.
- **`blind_reconstruction_C.md`.** Its arguments, including Poisson summation on the even part, are the ones the paper uses, and they are correctly credited.
- **`paper/reflectionless-products/STATUS.md`.** Its flagged items 1–8 are all resolved by the checks above. The Landkof section is exact, and the class covered by Theorem S is stated precisely after the theorem.

## Files in `paper/reflectionless-products/code_audit2_v3/`

- `audit2_spheres_independent.py` and `audit2_spheres_independent_output.txt`: checks (1)–(8) for §9 (33 s).
- `audit2_halfline_independent.py` and `audit2_halfline_independent_output.txt`: checks (1)–(7) for §8–§10, including the S1 evidence in (6) (3 min 29 s).
- `rerun/`: copies of the seven new scripts in `code/`, with their outputs (`*_output.txt`, `stdout_*.txt`, `stderr_*.txt`), timings (`time_*.txt`) and `rerun_log.txt`.

Both independent scripts are evidence only; no claim in this report rests on numerics alone.

## Confirmation round (version 3, revision 1)

- **Object.** Commit `2cfab2e8`. `main.tex` md5 `38e02480a8f836736aee69e4205e9193` and `main.pdf` md5 `ef982c08fb0c937740525d6f2c2234aa` (working tree), 42 pp.; both hashes verified.
- **What changed.** `git diff b1c0ab58 2cfab2e8 -- main.tex` changes six lines: 53, 317, 320, 1112, 1628 and 1629. I checked each change word by word.

### Verdict: **PASS**

### 1. My required fixes R1–R4

All four are applied verbatim: each new text occurs exactly once in `main.tex`, and each old text no longer occurs.

- **R1** (line 1112): $\omega_{n-1}$ is defined for $n\ge1$, "so that $\omega_0=2$".
- **R2** (abstract, line 53): "supported in a half-space, and whether".
- **R3** (Scope, line 320): "that are not single atoms (Theorem~\ref{thm:K} … Theorem~\ref{thm:S} gives the lower bound $cR^{1+\beta/2}$ for self-similar measures, under \eqref{eq:H1} if the exponent of self-similarity is at least $\beta$, and". The spacing before "(Theorem" is correct.
- **R4** (§11.3(m), line 1628): "grid of the closed strip $\beta\le\Re z\le1+\frac\beta2$".

### 2. Audit 1's merged changes: no new error

- **Abstract: "local integrability condition".** It replaces "mild energy condition". This is the paper's own name for (H1) (line 107: "We shall often use the local integrability condition (H1)"). It also resolves my optional S2.
- **Abstract: the growth conjecture.** "as conjectured in" is replaced by "which settles, for these measures, the growth conjecture of the second version of this paper and the stronger bound asked there". I checked this against the final version 2 source (`cbdcf906`, the last version 2 commit that touches `main.tex`):
  - it contains Conjecture `conj:growth`: if $\nu([0,R])=o(R^{1+\beta/2})$, then $\nu$ is a single atom;
  - it contains "A stronger question is whether every such $\nu$ that is not a single atom satisfies $\nu([0,R])\ge cR^{1+\beta/2}$".

  Theorem S proves both for the class stated in the abstract.
- **$\omega_0$.** Audit 1's fix has the same text as R1.
- **§1.6 (line 317).** The text now reads "the Poisson summation argument for $\Sigma_\lambda(1)>0$ (which we justify by Fejér's theorem)", credited to the blind reconstruction. This agrees with §1.8 and with `blind_reconstruction_C.md`. The earlier sentence of the same paragraph, which describes the paper's own proof by Fejér's theorem, is unchanged and consistent with it.
- **§11.3(m), the range of $\Im z$.** The text now reads "$\Im z\in[-10^5,-10^{-6}]$, which also covers $\Im z\in[10^{-6},10^5]$ since $\mathcal B(\bar z)=\overline{\mathcal B(z)}$". This is correct:
  - `code/check_halfline_symbol.py` evaluates `H_closed(b, mpc(k, -xi))` with $\xi\in[10^{-6},10^5]$ (lines 72 and 77);
  - `H_closed` equals $\mathcal B$ by the reflection formula;
  - $\mathcal B$ is real on the real axis, so the symmetry holds.
- **§11.3(n).** The text now says the quantity is "computed from the same two Fourier modes rather than by quadrature". This is correct. `code/check_selfsimilar_energy.py` (lines 78–82) computes $Q=(\lambda^{\kappa-\beta}-1)\bigl(\varepsilon\mathcal B(\kappa)+\frac{a^2\varepsilon}2\Re\mathcal B(\kappa+2\pi\mathrm i/\varepsilon)\bigr)$ in closed form. For the two-mode density this equals $(\lambda^\alpha-1)\sum_na_n|\hat\varrho_0(n)|^2$.

### 3. Scope statements

The abstract, §1.5, §1.7 and the paragraph after Conjecture `conj:growth` (line 1562) now agree with Theorems N, P, Q and S:

- "mild" no longer occurs;
- "not self-similar" occurs only in the accurate list of open cases at line 1562;
- the Scope paragraph claims only the lower bound $cR^{1+\beta/2}$, under (H1) if $\kappa\ge\beta$.

Line 306 ("mentioned after Problem `prob:growth` in the second version") is accurate: in version 2 that remark follows Problem `prob:growth` and Conjecture `conj:growth`.

### 4. Build and formalities

- **Build.** I rebuilt in `/tmp/a2v3r1_build` from `git show 2cfab2e8:…/main.tex`, which has the same md5, with three `pdflatex` runs. The result is 42 pp., with no errors, no warnings, no overfull or underfull boxes, and no undefined or multiply-defined references. The text extracted with `pdftotext` is identical to that of the working-tree `main.pdf`.
- **Author line.** "Curated by Paata Ivanisvili" appears in `\author` (line 46) and in `pdfauthor` (line 5). It renders on the title page and in the running heads, and `pdfinfo` reports the same Author.
- **Acknowledgment.** "This work was done with Grok Bot and Cursor agents." appears exactly once (line 1633).
- **Company names.** There are no others.

### Remaining fixes

None. The optional suggestions S1, S3 and S4 of the first round remain optional.
