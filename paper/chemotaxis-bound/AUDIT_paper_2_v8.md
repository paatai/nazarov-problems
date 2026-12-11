# Paper audit 2 — version 8 of `paper/chemotaxis-bound/` (problem N178)

"On $\gamma$-uniform $L^\infty$ bounds for a Fokker--Planck flow arising in chemotaxis-enhanced reactions"

## Header

**Role.** Paper auditor 2, independent of paper auditor 1. I did not open the other auditor's report (`AUDIT_paper_1_v8.md`) or
folder. I ran no git write command. The only file I wrote in the repository is this report.

**Audited files.** For the first four, the working tree equals commit a84ec174 (checked with a read-only `git diff`).

| File | md5 |
|---|---|
| `paper/chemotaxis-bound/main.tex` (2710 lines) | 23e9d03f452332772c7dbf341477b45b |
| `paper/chemotaxis-bound/main.pdf` (72 pages) | 50c62dc3bd8d0cc4f55079122f4fe912 |
| `paper/chemotaxis-bound/STATUS.md` (section "Version 8") | d0ecfab4df1ca52acb14117039e43167 |
| `paper/chemotaxis-bound/code/README.txt` | df660e5d1f6e583a56fb9671eea7d818 |
| `code/gap_regime/`, `code/gap_regime_indep/`, `code/gap_regime_blind/` (15 files) | see check 6 |

**Compared with.**
- Version 7 (FINAL): commit 6f66e268, `main.tex` md5 13ce2e312f5f0d09ec60ff0bbe5cda6a, extracted read-only to `/tmp`.
- The verified record in `targets/chemotaxis-bound/`:
  - `AUDIT.md` (53673ec0b8f09f39b45b9355453dd23d), "Coordinator's verdict, eighth pass";
  - `constructor_H.md` (86fc5155748f8f6eca68c77b840b3939);
  - `audit_hostile_H.md` (5619114dc1a97a38e8b2f1f48923855c);
  - `blind_statements_H.md` (f20385896d4321c51c1470f7f6ea53d6);
  - `blind_reconstruction_H.md` (75aef4dda579d50e9508d19dc5658d02);
  - the eighth-pass scripts in `code_H/`, `code_hostile_H/` and `code_blind_H/`.
- The source: `data/src/P126/main.tex` (7b14e2c4b9a742e1d88a6a545486e276).
- `targets/ROLES.md` (75d172d33b685f923181b853a76e43d5).

**Scripts.** None were written, and `code_audit2_v8/` was not created. Check 6 ran the stored scripts, unchanged, from a fresh copy
in `/tmp/audit2_v8_repro_1796947746/`, with one thread. Check 7 rebuilt the paper in `/tmp/audit2_v8_build_1796947629/`.

## Verdict

**Verdict: PASS WITH FIXES**

- The proof of Theorem T is correct and complete at referee level. Its constants are absolute and uniform in $\gamma\ge100$.
- The assembly in Theorem 10.21 and the proof of Theorem R are correct. The proof of Corollary S is correct apart from one unstated
  condition on $N_0(B)$.
- The radial answer is stated accurately in the abstract, the introduction and Sections 10–12.
- The markers match the eighth-pass verdict.
- The formalities are in order, and the build is clean.

Three minor fixes are required: an attribution in §1.11, a quantifier in the proof of Corollary S, and the "missing statement" in
§12.3, which is false as written.

## Required fixes

### Fix 1 — §1.11, line 467: which bound of Lemma 10.4 the eighth-pass audit checked

old:
```latex
and the second bound of Lemma~\ref{lem:early} was checked again by the audit of the eighth pass.
```
new:
```latex
and the first bound of Lemma~\ref{lem:early} was checked again by the audit of the eighth pass.
```

Reason.
- The eighth-pass audit (`audit_hostile_H.md`, lines 71–79) re-derives only the first bound,
  $\mathbb P(\tau_1^y\le s)\ge e^{-|y|^2/(4s)}$, and marks it "Correct". Of the second bound it says only: "The second bound
  (Paley–Zygmund) is the paper's."
- Its check of Corollary R uses the factor $\frac18$ from the second bound without re-deriving it.
- The write-up also re-derived only the first bound ("Lemma B1 (first bound)", `constructor_H.md`, line 628).
- Line 465 of the paper already says, correctly, that the blind reconstruction proved the first bound.

After the fix, the record reads as follows. The first bound was checked by both audits and proved by the blind reconstruction.
The second bound was checked by the seventh-pass audit only. This agrees with the markers: Lemma 10.4 keeps its †, and
Corollary 10.25, the only result that uses the second bound (line 2483), is marked †. Discrepancy 16 in the version-8 section
of `STATUS.md` repeats the wrong attribution and should be aligned; it is not part of the paper.

### Fix 2 — proof of Corollary S, line 2438: the lower bound needs $N_0(B)\ge B$

old:
```latex
for $N\ge N_0(B)$; so Theorem~\ref{thm:gapupper} gives
```
new:
```latex
for $N\ge N_0(B)$, where we take $N_0(B)\ge B$; so Theorem~\ref{thm:gapupper} gives
```

Reason.
- The displayed lower bound $e^N/(1152(N+2\log B))$ is Theorem R's bound $L^2/(1152Q_*)$ only when
  $Q_*=\max\{B,N+2\log B\}$ equals $m$, that is, when $N\ge B-2\log B$. The proof says "$Q_*=m$ for $N\ge B$".
- But the proof then chooses $N_0(B)$ only from the two upper-bound conditions, $\Lambda_*\ge1$ and $e^N\ge B\Lambda_*$. These
  already hold for $N$ of order $\log B$.
- For $\log B\lesssim N<B-2\log B$, Theorem R gives only $e^N/(1152B)$, which is smaller than the displayed bound.

The statement claims both bounds for all $N\ge N_0(B)$, so $N_0(B)$ must also be at least $B$. The write-up's Corollary 4.3(a)
has the same omission, and neither eighth-pass check flagged it.

### Fix 3 — §12.3, line 2590: the missing statement lacks the time factor

old:
```latex
along which $\int\!\int\rho_1\rho_2$ over the reaction phase is at most $C\theta\gamma^{-1}\log\gamma$ times the trapped mass.
```
new:
```latex
along which $\int\!\int\rho_1\rho_2$ over the reaction phase is at most $C\theta\gamma^{-1}\log\gamma$ times the time integral of the trapped mass over that phase.
```

Reason. As written, the statement is false in the regime it is about.
- Over the reaction phase $[t_0,\tau_C]$ of Corollary 10.25, (S5) gives
  $\epsilon\int\!\int\rho_1\rho_2=D(\tau_C)-D(t_0)=\pi\theta/2-D(t_0)$.
- Whenever this phase consumes a fixed fraction of the half mass, for example when $D(t_0)\le\pi\theta/4$, we get
  $\int\!\int\rho_1\rho_2\ge\pi\theta/(4\epsilon)$. The case $D(t_0)\le\pi\theta/4$ holds when $\epsilon M_0L^2/\gamma$ is small,
  because $D(t_0)\le\epsilon\theta M_0t_0$.
- The trapped mass is at most $M_0$. So the stated bound would force $\epsilon M_0\ge(\pi/(4C))\,\gamma/\log\gamma$, which
  contradicts $\epsilon M_0\le1$ once $\gamma$ is large.

The intended statement, like Theorem T(a), carries the length of the time interval. With the fix it gives
$\tau_C-t_0\ge(\frac\pi2-D(t_0)/\theta)\,\gamma/(C\epsilon M_0\log\gamma)$. That is the penalty of order $\gamma/\log\gamma$ that
the preceding clause describes. The write-up (`constructor_H.md`, lines 670–671) has the same slip.

## Optional suggestions

- **O1. §1.10, line 448.** The sentence lists "a static bound for the Gibbs measure of the current potential" among the tools by
  which Theorems R and T and Corollary S are proved. No proof uses Proposition 10.19. Possible replacement:
  - old: `a bound for the second moment, identities for the virial and for the depth of the potential well, and a static bound for the Gibbs measure of the current potential`
  - new: `a bound for the second moment and identities for the virial and for the depth of the potential well, and it proves a static bound for the Gibbs measure of the current potential`
- **O2. Remark 10.12(b), line 2166.** The summary of the seventh-pass conditional argument drops the conditions under which
  version 7 stated it ("whenever $\gamma\ge\gamma_0$, $a_T\ge1$ and $L^2\ge32a_T^2$"). Possible replacement:
  - old: `derived an upper bound $\tau_C\le L^2/(4a_T)+\frac32$, where $a_T$ is`
  - new: `derived an upper bound $\tau_C\le L^2/(4a_T)+\frac32$ for $\gamma\ge\gamma_0$, $a_T\ge1$ and $L^2\ge32a_T^2$, where $a_T$ is`
- **O3. §12.3, line 2592.** The last sentence ("The order of $\tau_C$ for $L^2<\gamma$ … is not pursued here.") overlaps the open
  question for $L^2<1152Q_*$ in the paragraph above, since $L^2<\gamma$ implies $L^2<1152Q_*$. Possible replacement:
  `The order of $\tau_C$ for $L^2<\gamma$ is part of the question for $L^2<1152Q_*$ above.`
- **O4. Line 2486, after Corollary 10.25.** The paper now compares Corollary 10.25 with the 2026 study of flux-limited chemotaxis
  in substance: its method, and the claim that neither result implies the other. The study is still described without a
  citation, as in versions 6 and 7. A bibliography entry would help the reader. The eighth-pass audit identifies the study as
  An, Kiselev and Yao, J. Math. Biol. 92 (2026), no. 4, article 57. The paper's description of the method matches that audit
  (`audit_hostile_H.md`, item 4 of its literature section).
- **O5. `STATUS.md`, discrepancy 16.** Align it with Fix 1.

## Checks performed

### 1. Integrity and scope of the changes

- **md5s.** All md5s are as in the header. The record files have the md5s listed in `STATUS.md`.
- **Size of the diff.** From version 7 to version 8, `main.tex` has 395 insertions and 22 deletions.
- **Where the changes are.** The hunks, at new line numbers, are:
  - 21: the example environment;
  - 50: the abstract;
  - 339–434: §1.8, with Theorems R and T, Corollary S and the text after them;
  - 448–467: §§1.10–1.11;
  - 1884: the opening of Section 10;
  - 2146: the marker of Proposition 10.11;
  - 2157–2489: from §10.6 on, that is, Remark 10.12 and §§10.7–10.10;
  - 2500 and 2544: Section 11;
  - 2584–2592 and 2601–2608: §§12.3 and 12.5;
  - 2663–2665: the entry [Fr].

  Nothing outside the declared new material changed.
- **Quotations of [KNRY].** The quotations are verbatim against `data/src/P126/main.tex`: the belief after Theorem 1.1
  (lines 510–521, with TeX comments dropped and labels resolved), the heuristic of Section 2.2 (lines 854–860), and Section 9 on
  non-radial data and the risky regime (lines 3195–3214).

### 2. Theorem T (§§10.7–10.8), read as a self-contained argument

**(a) Lemma 10.13.**
- (i): The gradient formula is [KNRY, (4.2)]. The Hessian has eigenvalues $\chi A/r^2-\chi\rho_2\in[-\gamma,\gamma/2]$ and
  $-\chi A/r^2\in[-\gamma/2,0]$, so $\nabla\Phi$ is $\gamma$-Lipschitz.
- (ii): The bathtub bound follows from $D(u)\le\pi\theta/2$ for $u\le\tau_C$.
- (iii): $|\partial_u\nabla\Phi|=\chi|\partial_uA|/r\le\chi\epsilon\theta K_1\min\{r/2,2/r\}\le\gamma\epsilon K_1$.
- (iv): $U$ is $C^2$ at the origin because $A/r^2\to\rho_2(0)/2$. Also $\Delta U=\partial_r^2U+r^{-1}\partial_rU=\chi\rho_2$ and
  $U\le\gamma|x|^2/4$, hence $U\le\gamma/16$ on $B_{1/2}$. Finally $\partial_uU=\chi\int_0^{|x|}\partial_uA\,ds/s\le0$, because
  $\partial_u\rho_2=-\epsilon\rho_1\rho_2\le0$.

**(b) The linear flow.** The drift is bounded, Lipschitz in $x$ uniformly in $u$, and Lipschitz in $u$ on $[0,T']$.
- So there is a pathwise unique strong solution ([RY, Ch. IX, §2]).
- The space–time process is strong Markov.
- Gronwall's inequality makes $x\mapsto X^{x,t}$ continuous, which is what the measurability in Lemma 10.14 needs.

**(c) Lemma 10.14 (Feynman–Kac representation).**
- *Backward equation.* Its coefficients are bounded and Hölder continuous in the parabolic sense: $\nabla\Phi$ is Lipschitz in $x$
  and $u$, and $\rho_2$ is Hölder in $x$ and Lipschitz in $u$. This is the setting of [Fr, Ch. 1], whose fundamental solution
  satisfies Gaussian bounds together with $\nabla\Gamma$, $D^2\Gamma$ and $\partial_t\Gamma$. With $f\in C_c^\infty$ this gives the
  Gaussian decay of $\psi$, $\nabla\psi$, $D^2\psi$ and $\partial_u\psi$ on $[t,T-\delta]$.
- *Feynman–Kac formula.* On $[s,T-\delta]$ the martingale has a bounded integrand. The limit $\delta\to0$ follows by bounded
  convergence and the continuity of $\psi$ up to $T$.
- *Duality.* The right side of (1) lies in $L^\infty_{\rm loc}(L^2)$, since $\rho_1\in H^2$, $\nabla\Phi$ is bounded and
  $\Delta\Phi=-\chi\rho_2$. So $\rho_1\in W^{1,\infty}_{\rm loc}(L^2)$; this is the regularity of $\partial_t\rho_1$ in $L^2$ that the
  eighth audit checked. By the Gaussian bounds, $\psi\in C^1([t,T-\delta];L^2)$.
  - The integrations by parts are legitimate: $\rho_1,\psi\in H^2$ and $\rho_1\nabla\Phi\in H^1$.
  - The limit $\delta\to0$ uses the $L^1$-continuity of $\rho_1$ and the bounded pointwise convergence of $\psi$.
- *Extension to bounded Borel $f$.* This follows from the uniqueness of finite measures.
- *(39).* This follows from (S5).

The blind reconstruction's alternative proof (its Lemma A: the weak form, mollification and cutoffs) also holds.

**(d) What $M(\frac12,t)$ is, and how particles are followed.**
- $M(\frac12,t)=\int_{B_{1/2}}\rho_1(\cdot,t)$.
- Each starting point $x\in B_{1/2}$ is followed from time $t$ by $X^{x,t}$, in the actual time-dependent potential.
- (39) keeps only these starts.
- All bounds hold for each $x\in B_{1/2}$ separately, so nothing about the profile of $\rho_1(\cdot,t)$ is needed.

**(e) Lemma 10.15.**
- *Radial equation.* $Y=|X|^2$ satisfies $dY=(4-2\chi A)\,du+2\sqrt2\sqrt Y\,d\beta$.
- *Comparison process.* $b_2$ is bounded and $\gamma$-Lipschitz, and $|\sigma(y)-\sigma(y')|^2\le8|y-y'|$. Pathwise uniqueness holds
  ([RY, IX §3]), and the flat-top flow provides a weak solution. So the theorem of Yamada and Watanabe gives a strong solution
  driven by the same $\beta$.
- *Comparison.* The bathtub bound gives $b_1\le b_2$ on $[t,T]$; this is the only use of $T\le\tau_C$. The local time vanishes;
  Tanaka's formula and Gronwall's inequality then give $Y\le Z$. The martingale part has mean zero, because
  $|X_u|\le|x|+\gamma(u-t)+\sqrt2|W_u-W_t|$.
- *Averaging.* Monotone coupling, followed by averaging against $e^H$ with the invariance from Step 2 of Lemma 10.5, gives
  $\mathbb EY_u\le\int|y|^2e^H/\int_{|y|\ge1/2}e^H$.
- *Numbers.* $\pi_H(B_{1/2})\le\frac12$, and $\int_{|y|\ge1}|y|^2\,d\pi_H\le4(2/e)^{\gamma/8}/(\gamma/4-4)=0.00411$ at
  $\gamma=100$, decreasing in $\gamma$. Hence the bound $2.01$.

**(f) Lemma 10.16 (virial and well-depth identities).**
- *(40).* Itô's formula for $U\in C^{2,1}$, with generator $\partial_u+\Delta+\nabla\Phi\cdot\nabla$ and $\nabla U=-\nabla\Phi$,
  gives $dU=(\partial_uU+\chi\rho_2-|\nabla\Phi|^2)\,du-\sqrt2\,\nabla\Phi\cdot dW$.
- *Integrability.* The stochastic integrals have mean zero: $|\nabla\Phi|\le\gamma$, and $|X|$ has Gaussian tails.
- *(b).* Uses the signs $U(X_T,T)\ge0$, $-\partial_uU\ge0$ and $U(x,t)\le\gamma|x|^2/4$.
- *(a).* Follows from $d|X|^2=(4-2\chi A)\,du+{}$martingale.
- *(c).* The Cauchy–Schwarz inequality on $\Omega\times[t,T]$, with $\chi A=R|\nabla\Phi|$.
- *Stopping.* None is needed here: the end times are deterministic and the integrands are bounded. Stopping enters only in
  Theorem T(b).

**(g) Theorem T(a).**
- $\alpha\ge2w-1.005$, and $\mathbb E\int R^2\le2.01w$.
- $(2w-1.005)^2/(2.01w)\ge(4-4.02/25)w/2.01=1.910w$ for $w\ge25$.
- Subtracting $\gamma|x|^2/4\le\gamma/16\le w/4$ gives $1.66w$, which is (41).
- By concavity, $1.66\ge\frac32$, and $\frac32(1-e^{-1})=0.948\ge0.94$.
- All times used are at most $t+w\le\tau_C$.

**(h) Lemma 10.17.**
- On $\overline{B_{2\delta}}$, $U\le\gamma(2\delta)^2/4=0.04$, and $2\delta\le0.1$ for $\gamma\ge16$.
- The set $\{|x|\le\frac12,\ U\le0.04\}$ is closed in space–time, so $\sigma$ is a stopping time.
- $R\le\bar R$ on $[t,S]$, because the derivative of $R-\bar R$ is negative wherever $R>\bar R$. Until it hits $\delta$, $\bar R$
  is the radius of $x+\sqrt2W'$.
- Occupation time:
  - lower bound $\mathbb EO\ge\delta^2E_1(0.27)$, with $E_1(0.27)=0.98493$;
  - upper bound $\sup_z\mathbb E_zO\le\delta^2(1+\log(h/\delta^2))$, by the strong Markov property;
  - $h/\delta^2=25\gamma/3$.

**(i) Theorem T(b) and the bound (T).**
- $w'=\frac23$ gives $(2w'-1.005)^2/(2.01w')=0.08045\ge0.08044$, hence $G\ge0.04044$.
- The space–time strong Markov property with the $\mathcal F_\sigma$-measurable parameter $(X_\sigma,\sigma)$ applies on
  $\{\sigma\le t+\frac13\}$, where $\sigma+w'\le t+1\le\tau_C$ and $|X_\sigma|\le\frac12$.
- $0.04044\cdot0.984=0.03979\ge0.0397\ge0.0396$.
- For (T):
  - $0.0396(1-e^{-1})=0.02503\ge0.0249$;
  - $1+\log(25\gamma)\le\gamma^{1/2}$ for $\gamma\ge100$ ($8.82\le10$ at $\gamma=100$, and the gap grows);
  - $\min\{1,1/(\epsilon\theta)\}\ge\min\{1,c\}\gamma^{-2}$ under $\chi\gamma/\epsilon\ge c$.

  This gives $(\kappa,C)=(0.0249,\frac32)$ and $(0.0249\min\{1,c\},\frac72)$.

**(j) Remark 10.18.**
- (a): $0.995^2/2.01=0.4925$, then $0.24$, and $0.24(1-e^{-1})=0.152\ge0.15$.
- (c): It is conditional, as fix F1 of the eighth-pass audit requires ("if there is one"; "whether such times exist … is not
  known"). Its arithmetic is right: $\kappa\epsilon\theta\le2\gamma^C$, and $1.66\gamma/c$.
- (d): See check 5.

**(k) Uniformity.**
- The constants of Theorem T are absolute for $\gamma\ge100$; those of Proposition 10.11 and Theorem 10.21 are absolute for
  $\gamma\ge1000$.
- None depends on $\epsilon$, $\theta$, $\chi$, $L$, $M_0$, $\eta$ or $\rho_1(\cdot,0)$.
- The time $\tau_C$ enters only through the bathtub bound, as Remark 10.18(b) says.

### 3. Theorem 10.21, Theorem R, Corollary S and the rest of §§10.9–10.10

**Proposition 10.11.**
- The proof uses Lemma 10.3 at the time $t\le\tau_C$, with the loss $D(t)\le\pi\theta/2\le2\pi\theta$.
- It uses the strong Markov property at $\tau_1^y$, and Lemma 10.5 with $u=t-\tau_1^y\ge\frac12$.
- It uses the first bound of Lemma 10.4 with $s=t-\frac12$ and $|y|\le L$.

The blind reconstruction's Lemma H proves the statement with $\pi\theta/2$ from the same verified ingredients, and its Lemma G
gives the first bound of Lemma 10.4 from the Gamma law [GJY]. Both eighth-pass checks found the statement valid. So removing the †
is justified.

**Theorem 10.21.**
- $\lambda\ge\Lambda_*/2$, $\lambda\le\Lambda_*$, and $\lambda+\log\lambda\le\Lambda_2$.
- Proposition 10.11 at $s$, with $c_3C_5=14\ge4\pi$, gives $M(\frac12,s)\ge c_3M_0e^{-\lambda}/2$.
- Theorem T(a) on $[s,s+w]\subset[0,\tau_C)$, with $\frac32(1-e^{-1})\frac12=0.474$.
- The two cases:
  - if $z=\epsilon\theta w\ge1$: $6.6\theta$;
  - if $z<1$: $\lambda e^\lambda\le e^{\Lambda_2}$ gives $0.1185\cdot14\,\theta=1.659\theta$, stated in the paper as
    $1.65\theta$.

  Both exceed $\pi\theta/2=1.571\theta$, which contradicts $s+w<\tau_C$.
- The second assertion follows because $w=L^2/(4\lambda)$ when $L^2\ge\gamma\lambda$.
- Neither (1.6) nor $\chi\gamma/\epsilon\ge c$ is used.

**Theorem R.**
- $B_2(c)\ge1000$.
- *Lower bound.* The minimum in $\Lambda_A$ is at most $\log2+m$, so $\Lambda_A\le8Q_*+6\le9Q_*$, and $128\cdot9=1152$.
- *Upper bound.* Case 1 uses Corollary Q(a). Case 2a uses Theorem 10.21 with $\Lambda_*\ge m-\gamma/2\ge m/2\ge1$. Case 2b uses
  Theorem P with $a>m/2$. That bound uses the inequality $a\ge\log(\epsilon M_0)-2\log\gamma-C_1$ from the proof of Corollary Q(a),
  which was checked in the seventh pass, and the monotonicity of $y/2-\log y$ on $[2,\infty)$.
- The three cases cover all parameters, and each gives at most $4L^2/Q_*+2$.

**Corollary S.**
- *Hypotheses.*
  - (1.6) holds with $B$: $M_0\epsilon/\gamma=B$, $\gamma=B$, and $M_0/\theta=B^2e^N\ge B$.
  - $\chi\gamma/\epsilon=B^2e^N\ge1=c$.
  - $L=e^{N/2}\ge8$ for $N\ge5$.
  - $\rho_1(\cdot,0)$ is smooth, radial and supported in the annulus, so it lies in $L^1\cap H^2$; $\eta$ is as in (S).
  - $B\ge B_2(1)\ge1000$.
- *Values.* $m=N+2\log B$ and $\Lambda_*=N+\log(B/C_5)$.
- *Bounds.* The upper bound and the limit $\tau_CB/e^N\to0$ (using $\log(\epsilon M_0)=2\log B\le B$) hold. The lower bound needs
  Fix 2.
- *Gap regime.* The family lies in the gap regime: $L^2=1/(\epsilon\theta)=e^N$, while $\max\{\epsilon M_0,e^\gamma\}=e^B$ is fixed.

**The general statement after Corollary S (†).** Here $4L^2/Q_*+2\le6L^2/Q_*$, and $Q_*\ge\min\{\log L^2,\log(1/(\epsilon\theta))\}$
by the identity for $m$.

**Proposition 10.19.**
- Steps (1)–(3) are radial integrations by parts; the boundary terms vanish because $e^\phi\le(2/e)^{\gamma/8}r^{-\gamma/4}$.
- Step (4) is Chebyshev's integral inequality for the nonincreasing density $e^{\phi-h}$.
- The constant is $4/1.0042=3.983$.

**Example 10.20.**
- The eaten mass is at most $\pi\theta/2-\pi\theta q/4$, and $e^{-U}\le\gamma^{-1}$ off $B_{r_1}$.
- (i): $3q\theta$, and $24/3.98=6.03\le6.1$.
- (ii): $\pi_\Phi(B_{1/2})\ge0.9/1.2$, stationarity of $e^\Phi$, and Tonelli's theorem.
- The ramp is marked ‡.

**Proposition 10.22.**
- $0.0396(1-e^{-1})\ge0.02503$.
- $0.02503\cdot510/2=6.38$ and $0.02503\cdot510/8=1.596$, both above $\pi/2$.

**Lemma 10.23.**
- $|x-y|\ge L/4$ for $L\ge8$.
- $D(t)\le\epsilon\theta M_0E_1(L^2/(64t))$, and the value at $t=L^2/(64\lambda)$ is $\theta/\lambda$.

**Remark 10.24.**
- In (a), (1.6) holds, $m=KB+N=Q_*$, and the ratio $(KB+N)/(256KB)$ is right.
- In (b), the constant $384$ is right.

**Corollary 10.25.**
- $c_3M_0/8-\pi\theta/2\ge c_3M_0/16$ if and only if $M_0/\theta\ge8\pi/c_3$, and $q_0\le\frac12$ if and only if
  $M_0/\theta\ge C_6\gamma$.
- $0.632\cdot27=17.06\ge16\pi/3=16.76$.
- The second bound of Lemma 10.4 applies because $t_0-\frac12=4L^2/\gamma\ge4|y|^2/\gamma$.
- The paragraph after the corollary is restricted to $\epsilon M_0\le1$ by its first sentence, so "the upper half of the
  heuristic" (wording O3 of the audit) is accurate.

### 4. Consistency

**The radial answer.** The abstract, §1.8 and §12.3 state it accurately:
- the source's formula $\tau_C\asymp L^2/\max\{\gamma,\log(\epsilon M_0)\}$ holds, up to an additive constant, when $L^2$ or
  $1/(\epsilon\theta)$ is at most polynomial in $\max\{\epsilon M_0,e^\gamma\}$ (Corollary Q);
- it fails in the gap regime (Corollary S, and the † general statement shows that $\tau_CQ/L^2\to0$ throughout that regime);
- the exact order is $L^2/\max\{\gamma,\log\min\{\epsilon M_0L^2,M_0/\theta\}\}$ (Theorem R);
- the bound $L^2/\gamma+\log\gamma$ is not sharp up to any factor depending only on $\gamma$.

**The mechanism.** The abstract describes it as Theorem T(a) and (41) give it.

**Introduction and Section 10.**
- §§1.4, 1.8 and 1.10 agree with the theorems; for §1.10 see O1.
- In §1.11, the credits, the novelty claims and the description of the eighth pass agree with the record, except Fix 1.
  The audit's fixes F1–F4 and its options O1–O3 are reported and adopted, and the literature search is described accurately.
- Remark 10.12(b)–(d) and the opening of §10.6 agree with the new results; for (b) see O2.

**Sections 11 and 12.**
- Section 11, item (i), is checked in check 6.
- §12.3 is checked except for Fix 3. In it, Problem 12.4 is now the factor $1/(1+\log(25\gamma))$, and the remaining open
  questions are the case $L^2<1152Q_*$ and the power of $\gamma$ in the risky regime.
- §12.5 states the three obstructions to non-radial data. It quotes [KNRY, Section 9] verbatim and does not repeat the
  write-up's phrase "slow transport stage".
- The delay (§12.4) and $T>2$ (§12.1) remain open, as before.

**Markers in §§10.7–10.10.** They match the eighth-pass verdict.
- Marked †: Lemma 10.17, Remark 10.18(a) and (c), Example 10.20, Proposition 10.22, the general statement after Corollary S,
  Lemma 10.23, Remark 10.24 and Corollary 10.25.
- Marked ‡: the continuous ramp in Example 10.20.
- Unmarked: Lemmas 10.13–10.16, Theorem T, Proposition 10.19, Theorem 10.21, Theorem R, Corollary S and Proposition 10.11.

**The marker paragraph in §1.11.** It is accurate except Fix 1. The claims "the proof of Theorem 10.21 uses no statement
marked †" and "the proof of Theorem T(b) uses only Lemma 10.17" are correct. Proposition 10.11 rests on the first bound of
Lemma 10.4, which is covered by the statement on Proposition 10.11 there.

### 5. The record and the attributions

**Remark 10.18(d)** agrees with `blind_reconstruction_H.md`:
- R1 with constant 1 for $\gamma\ge200$;
- R2 with $2.07/(\gamma(1+\log2\gamma))$ for $\gamma\ge10^4$, and $0.74$ for $\gamma\ge1000$;
- (B.2) in conditional form at a stopping time;
- Lemma C(b): $(T-t)\gamma/(\gamma-16)+1/(16(\gamma-16))$;
- $w'\in[w/2,w]$;
- Lemma F with $\delta=\gamma^{-1/2}$, giving $1.588/(1+\log2\gamma)$;
- Lemma E(b): $0.6158$;
- the bound $\frac12+4(8\pi/(3\gamma))^{1/2}+32(2/e)^{\gamma/8}/(\gamma-16)$, which is $1.666$ at $\gamma=100$ (recomputed) and
  decreasing, for $0<|x|\le\frac12$;
- $(\kappa,C)=(1,2)$ and $(\min\{1,c\},4)$ (its §4.3).

**Remark 10.26** agrees with the same file:
- $\Lambda=m-\log(8\gamma/c_3)$ for every $\Lambda>0$;
- Lemma H with $\pi\theta/2$;
- one window of length $L^2/(2\Lambda)+\gamma/4$, starting at $L^2/(2\Lambda)+\frac12$;
- $\frac1{1735}$ and $(8/c_3)(L^2/Q_*+1)$, with $B\ge\max\{B_1(c),1000,m_0\}$ and its three cases;
- the family of R6.

**Other attributions.**
- The note after Lemma 10.14 matches the blind's Lemma A.
- The remark after Proposition 10.19 matches the blind's third identity and $4(1-16/\gamma)$.
- The access description in §1.11 matches the blind's §7: an isolated copy of seven files, no repository access, no
  eighth-pass material, no † statement used, and a one-line repository status in its initial context.
- "The first assertion of Theorem 10.21": the blind proved only that assertion, so the paper's restriction is correct. The
  second assertion and the explicit constants are covered by "checked by the audit only".

### 6. Code and numerics

**Copies.** The 15 files below are byte-identical (`cmp`) to the originals in `targets/chemotaxis-bound/code_H/`,
`code_hostile_H/` and `code_blind_H/`:

| File | md5 |
|---|---|
| `gap_regime/check_T.py` | 31483b83cadcc80fe38060bfbfbc31ef |
| `gap_regime/out_C.txt` | 3828e52499584e8d656e88ee20c12856 |
| `gap_regime/out_D.txt` | 32046b68bbfdb98ced0c484a34089a15 |
| `gap_regime_indep/coupled_check.py` | 2cdb59436b3c2a80459dd622650f199a |
| `gap_regime_indep/mc_dt_check.py` | b614b7fad5f7c77873d9c80f299e5f27 |
| `gap_regime_indep/mc_identities.py` | a61117a0f8fb3f42ba62e35f833fcecb |
| `gap_regime_indep/out_coupled_a.txt` | 6243653b3d06666fc45a2c78a45ae6bb |
| `gap_regime_indep/out_coupled_b.txt` | f7e8be27be0a62cc6f08dc06e5d1e85b |
| `gap_regime_indep/out_mc_01.txt` | 95b11baec42d1e60dc5babab00d325b3 |
| `gap_regime_indep/out_mc_23.txt` | 0b265ca028f5aa29bd31d15cca8f0c76 |
| `gap_regime_indep/out_mc_dt.txt` | e5a4793db5c1157a8fb3ea7752d0f1b8 |
| `gap_regime_blind/coupled_pde.out` | 5967e1e657ef105ff87749a461959b50 |
| `gap_regime_blind/coupled_pde.py` | 5fba1f2f593454dae4b121cfbed347df |
| `gap_regime_blind/static_R5.out` | 10cdeb90ca09a44cbaf04359f385aabb |
| `gap_regime_blind/static_R5.py` | ec4d8d720014e4e92311888444be0d7d |

**Short reproduction.** I used the README commands, with one thread and a fresh copy in `/tmp`.
- Reproduced byte for byte:
  - `out_C.txt` (2.2 s);
  - `out_D.txt` (2.7 s);
  - `static_R5.out` (1.9 s);
  - `out_coupled_a.txt` (8.8 s);
  - `out_coupled_b.txt` (15.1 s);
  - `out_mc_dt.txt` (82.5 s).
- `coupled_pde.out` (5.8 s) has identical numbers. Only its three wall-clock stamps differ (1.4 s → 1.5 s twice, 2.6 s → 2.7 s),
  as the README says.
- The two Monte Carlo runs of about 4 minutes each (`out_mc_01.txt`, `out_mc_23.txt`) were not rerun, under the owner directive.
  Their quoted values were checked against the stored files.

**Numbers in Section 11, item (i), and §12.3.** All match the stored outputs:
- ratios for Theorem T(a): at least 23.2 (case B, $\gamma=100$) and 43.8 (case D, $\gamma=400$); case A has no admissible window;
- ratio for Theorem T(b): minimum $9.26\cdot10^3$, quoted as "at least $9.2\cdot10^3$";
- mass balance between $1.8\cdot10^{-14}$ and $1.3\cdot10^{-12}$;
- cases E and F: $M_0=1.2$, $\tau_C$ not reached by $T=80$;
- blind scheme: minima 52.657, 53.684, 96.421 for $w=\gamma/4$ and 56.445, 56.467, 114.911 for $w=1$, against
  $0.0396/(1+\log25\gamma)=0.0042$, 0.0042 and 0.0036 (recomputed);
- Monte Carlo: largest deviations 0.45% (Lemma 10.16(a)) and 2.06% of the right side (mean of (40)); the residuals fall as
  $dt$ is halved (7.545, 4.155, 2.436 and 1.584, 1.097, 0.892);
- Monte Carlo: $\max_u\mathbb E|X_u|^2=0.3740$, and $\mathbb EJ/(\theta w/\gamma)$ between 20.008 and 45.712;
- unit windows: minima 23.2, 43 and 78.8, against 0.0045, 0.0039 and 0.0034 (recomputed);
- thinned cores: 20.08, 36.87, 50.62, 62.45 and 73.41;
- blind search: 19.977, 36.630 and 43.707.

**Descriptions of the two coupled schemes.** They match the scripts:
- the audit's scheme has a Gaussian radial mass density at $r=L-1$ with standard deviation 0.3, and $\eta$ with a smooth cutoff
  on $[1,1.2]$;
- the blind's scheme has a density proportional to $\sin^2(2\pi|x|/L)$ on $\{L/2<|x|<L\}$, exponential updates of $\rho_2$, and
  $\chi=\gamma$.

**README.** The version-8 entries in `code/README.txt` (directory notes, commands and times, and the number-to-file map) are
accurate.

### 7. Formalities and build

**Author line.** `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` (line 44) and `pdfauthor={Curated by Paata Ivanisvili}`
(line 6) are as required. `pdfinfo` reports the Author field "Curated by Paata Ivanisvili".

**Acknowledgment.** The acknowledgment sentence required by the owner directive in `ROLES.md` appears exactly once in `main.tex`
(line 2635, in the unnumbered Acknowledgments subsection) and exactly once in the text of the PDF.

**Names, e-mails and affiliations.**
- A search of `main.tex`, the PDF text, the version-8 section of `STATUS.md` and `code/README.txt` found no other company,
  laboratory or product name, and no e-mail address, URL or affiliation.
- The bibliography names publishers or series only as in version 7: the series Mathematical Surveys and Monographs of the
  American Mathematical Society, the NIST handbook and one publisher of [Li].
- The README names open-source numerical libraries, which are not company products.

**Bibliography.**
- It has 23 entries. The only new one, [Fr] (A. Friedman, *Partial Differential Equations of Parabolic Type*, 1964), is accurate.
- The citations of [Fr, Ch. 1], [RY, Ch. III §3, Ch. IX §§1–3], [DLMF, 6.2.1 and §6.6] and [GJY] fit their uses.
- Every \cite resolves.

**Clean rebuild.** I copied `main.tex` into a fresh `/tmp` directory and ran four `pdflatex` passes. The result:
- 0 errors;
- 0 warnings (the only match of "warning" in the log is a package banner);
- no undefined references or citations, and no "??" in the PDF text;
- no overfull or underfull boxes;
- 72 pages.

The PDF text is identical to that of the stored `main.pdf` (`pdftotext` md5 63adbfd5a2477f90dd06f8e9f456b22d for both). The PDF
md5 differs only through the embedded creation date and ID.

### 8. Access

- I read `targets/ROLES.md`, the audited files, version 7 (through a read-only `git show`), the record files listed in the
  header, the three eighth-pass code folders in `targets/`, and the source TeX.
- I did not open the other auditor's report or folder. The folder appears as an untracked directory in `git status`; it was
  neither listed nor read.
- No git write command was run. No file in the repository other than this report was created or changed.

## Confirmation of revision 1

**Files.** These are the files of commit c0a8f882; the working tree equals that commit for them. The pre-revision files are
those of commit a84ec174, audited above. No scripts were written.

| File | md5 |
|---|---|
| `paper/chemotaxis-bound/main.tex` (2713 lines) | 239b323f232df24a9c1f9731da34ee0a |
| `paper/chemotaxis-bound/main.pdf` (72 pages) | bbc564f5be6d03b4d01cdab1f5c12837 |
| `paper/chemotaxis-bound/STATUS.md` (section "Version 8, revision 1") | e0914d0894a1d464e02f9b7784fc473d |

**Verdict: PASS**

### (a) My required fixes

- **Fix 1 (line 467)** is applied, in a fuller wording. The sentence now says that the eighth-pass audit checked the first bound
  of Lemma 10.4 again and referred to the argument of the paper for the second, which is what `audit_hostile_H.md` records
  (lines 71–79). The added parts are accurate as well:
  - "Lemma 10.4 by the audit of the seventh pass" holds for both bounds: `audit_hostile_G.md` checks both (lines 78–89) and
    marks Lemma B1 VALID.
  - "which no blind reconstruction proved" holds for the second bound as stated. The seventh-pass verdict in `AUDIT.md` lists
    Lemma B1 as single-pass "as stated (the blind proved R3 through its own versions)", and line 463 of the paper says the same.
    The seventh-pass blind's own version (its bound (G2), in Step 1 of its R3) gives a probability of at least 3/4 at
    $s=4L^2/\gamma$ for $\gamma\ge64$ and $L/2\le|y|\le L$. That is the case Corollary 10.25 uses, and line 463 covers it, so no
    change is needed.
- **Fix 2 (line 2438)** is applied verbatim.
- **Fix 3 (line 2590)** is applied with "this phase" in place of "that phase", which is equivalent.

### (b) The twelve replacements

A full line diff of `main.tex` between a84ec174 and c0a8f882 shows changes on lines 448, 451, 467, 2166, 2438, 2486, 2544, 2590
and 2592 and one inserted bibliography entry, and nothing else. None of the changes introduces an error or an overclaim.

- **(1) §1.11, line 467.** See (a).
- **(2) Remark 10.12(b), line 2166: † before "Granting (T)".** Correct. In version 7 the whole of item (b), "A conditional
  statement", was marked †. The derivation of the seventh-pass write-up was checked by the seventh-pass audit only (the blind
  statements of that pass were R1–R4), and the pre-revision text had dropped the marker. My first report missed this.
- **(3) Remark 10.12(b), line 2166: the conditions $\gamma\ge\gamma_0$, $a_T\ge1$ and $L^2\ge32a_T^2$.** As in version 7
  (its line 2120).
- **(4) §12.3, line 2590.** Fix 3.
- **(5) §11, item (i), line 2544.** The datum agrees with `code/gap_regime_indep/coupled_check.py`:
  - the cells cover $(0,12)$ (`R=12.0`);
  - the flux matrix has interior faces only, so the boundary at $r=12$ is no-flux;
  - `n = M0 * g / (g.sum() * h)` renormalizes the restricted Gaussian (standard deviation 0.3, centred at $L-1$) to mass $M_0$;
  - $L=16$ occurs only in case C, whose centre $15$ lies outside the disk;
  - with $s=(15-r)/0.3$, the radii $12$ and $11.8$ are $s=10$ and $s=10.67$. By the Gaussian tail estimate, the mass below
    $r=11.8$ is about $e^{-(10.67^2-10^2)/2}\cdot10/10.67\approx0.1\%$ of the total, so the figure $99.9\%$ is right;
  - the ratios and the other numbers of item (i) are unchanged.
- **(6) Proof of Corollary S, line 2438.** Fix 2.
- **(7) §1.10, line 448.** O1 verbatim; the sentence is grammatical.
- **(8) §12.3, line 2592.** O3 verbatim. "Above" refers to the question in the preceding paragraph, and
  $L^2<\gamma\le Q_*$ implies $L^2<1152Q_*$.
- **(9)–(12) [AKY].** It is cited at its three mentions (line 451 twice, line 2486), and its entry is inserted before [BCK].
  - Every field of the entry is correct: the authors Jing An, Alexander Kiselev and Yao Yao, the title, the journal, volume 92,
    issue 4, article 57, the year 2026, and the preprint number 2508.13704. I checked them against the preprint's listing and the
    DOI record (DOI 10.1007/s00285-026-02383-5). They also agree with `audit_hostile_F.md` (line 256) and
    `audit_hostile_H.md` (line 351).
  - The text around the three citations is unchanged.

**The rest of revision 1.**
- The three force-added output files are byte-identical to the originals:
  - `code/gap_regime_blind/coupled_pde.out` (5967e1e657ef105ff87749a461959b50) and `code/gap_regime_blind/static_R5.out`
    (10cdeb90ca09a44cbaf04359f385aabb) match `targets/chemotaxis-bound/code_blind_H/`;
  - `code/log_factor_blind/check_R5_R6.out` (4335fa2156cee72f649d54c376480881) matches `targets/chemotaxis-bound/code_blind_F/`.
- `STATUS.md` lists the twelve replacements as found, and its lines 112 and 216 (discrepancy 16) now agree with Fix 1, as my
  O5 asked.

### (c) Build

I copied `main.tex` into the fresh directory `/tmp/audit2_v8_rev1_1796949997/` and ran four `pdflatex` passes, each with exit
code 0. The result:
- 0 errors;
- 0 warnings (the only match of "warning" in the log is a package banner);
- no undefined references or citations, and no "??" in the PDF text;
- no overfull or underfull boxes;
- 72 pages, with the Author field "Curated by Paata Ivanisvili".

The PDF text is identical to that of the stored `main.pdf` (`pdftotext` md5 cb3c9fb105f02f544813e5e7ab44cca9 for both). The
acknowledgment sentence still appears exactly once in `main.tex` (line 2635) and once in the PDF text. No other company or
product name, e-mail address, URL or affiliation appears.

**Access.** I did not open the other auditor's report or folder; every diff was restricted to the paper's own files. No git
write command was run, and the only change to the repository is this appended section.
