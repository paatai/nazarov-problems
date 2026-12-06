# Referee report (Paper Auditor 2) on `paper/lp-boundary/main.tex`

*Asynchronous ℓ^p-relaxation with boundary values: logarithm-free bounds in the linear regime and a joint lower bound*, by Paata Ivanisvili (21 pp.). The line numbers below refer to `main.tex` as committed (835 lines; identical to the working copy).

## Verdict: PASS WITH MINOR REVISIONS

I found no mathematical error. I checked every proof line by line against outlines I wrote from the statements alone. This covers Theorems A–D, Corollary 5.2, all of Section 7 and Corollary 7.13, and I recomputed every numerical constant. All quotations from ANP and GPZ are verbatim and correctly located. The bibliography is correct, the writing rules are respected, and the paper compiles cleanly. My own simulations, run with an independent simulator, agree with every bound and reproduce Tables 1–3 and the numbers in §7.6 within sampling error.

The required revisions concern the precision of three statements and one credit attribution. A fourth item is housekeeping in the source.

**R1. "Fixed threshold" statements (lines 104 and 138).**
- Line 104, last sentence: "All lower bounds of~\cite{GPZ,ANP} for $p\ge2$ are at a fixed error threshold." This is imprecise. The converse in [GPZ, Proposition 1.6], quoted earlier on the same line, $\E\tau_2(\epsilon)\ge\max\{\frac12(1-\epsilon)t_B|I|,|I|H_{|I|}\}$, holds for *every* $\epsilon\in(0,1)$; what is true is that it does not grow as $\epsilon\to0$. Suggested replacement: "For $p\ge2$, none of the lower bounds in~\cite{GPZ,ANP} grows as $\epsilon\to0$: they are stated at a fixed threshold or, like the converse in~\cite[Proposition~1.6]{GPZ}, are bounded in $\epsilon$."
- Line 138, last sentence: "The previously known lower bounds for $p\ge2$ hold at a fixed threshold." This is too broad. For example, Elboim–Peres–Peretz (the claim in their subsection "A lower bound for the consensus time with i.i.d. initial opinions") prove $\E\tau_\epsilon\ge c\,\epsilon^{-4}\log^2n$ for $n^{-1/9}\le\epsilon<\frac12$ for $p=2$ consensus on the cycle with i.i.d. Gaussian initial opinions. That is an $\epsilon$-dependent lower bound with $p=2$, although for random, unbounded data and without boundary. Suggested replacement: "For worst-case data, the previously known lower bounds for $p\ge2$~\cite{ANP,GPZ} do not grow as $\epsilon\to0$."

**R2. Credit for the $p=2$ consequences of Section 7 (lines 106 and 437).** [GPZ, Section 1.4] converts [EPP, Theorem 2.1(b)] into the display
$\E[\tau_2^{\rm cons}(\epsilon)]\le8N|E|\Diam(G)\lceil\log_2(1/\epsilon)\rceil\le4N^3D\lceil\log_2(1/\epsilon)\rceil$ (consensus without boundary, $N=|V|$, $D$ the average degree). Line 106 quotes only the first inequality. Corollary 7.13 (lines 681–689), announced at line 437, gives exactly the boundary-value analogues: $4|V|^3D_G\LK$, $4n^3D\LK$ and $4n|E|\Diam(G)\LK$. Please (a) complete the quotation at line 106 with "$\le4N^3D_G\LK$", and (b) add after the sentence at line 437, or after Corollary 7.13: "For consensus without boundary, the corresponding bounds $8N|E|\Diam(G)\LK\le4N^3D_G\LK$ are displayed in~\cite[Section~1.4]{GPZ}, as a consequence of~\cite[Theorem~2.1(b)]{EPP}." The novelty claim at line 437 (removing the logarithm in [GPZ, Theorem 1.3(b)] and in the bound of [GPZ, Question 6.2] *with* boundary) stays correct.

**R3. Abstract, line 48.** "In a separate section we use the energy method … to show that $\E\tau_p(\epsilon)\le C_pn^{\beta_p}\log\frac{2n}\epsilon$ … and that $\E\tau_2(\epsilon)\le4n^3D\LK$". The second bound is not proved by the energy method. It is Theorem A combined with the Green-function estimate of Lemma 3.1(c), as in the proof of Corollary 7.13 (line 692). Suggested: "… to show that $\E\tau_p(\epsilon)\le C_pn^{\beta_p}\log\frac{2n}\epsilon$ for $p\ge2$, uniformly in the boundary; from the $p=2$ bound we also deduce $\E\tau_2(\epsilon)\le4n^3D\LK$, where …".

**R4. Housekeeping before posting (lines 47, 49, 165, 167, 420, 700).** Delete the six scaffolding comment lines `% --- begin/end of … Section 7 … ---` and keep the text between them. They do not affect the PDF, but the source is distributed together with the code (line 704).

**Optional suggestions.**
- O1 (line 160). "(as noted in~\cite[p.~1]{GPZ})": GPZ, p. 1, say the dynamics "are linear whenever every interior vertex has degree at most 2". The statement that they "coincide for all $p$" is the paper's own (correct) consequence, via Lemma 2.1(d). Possible wording: "because at a vertex of degree at most $2$ the update is the average for every $p$ (Lemma~\ref{lem:pmean}(d); cf.~\cite[p.~1]{GPZ})".
- O2 (lines 160 and 281). "which we reprove" / "we reprove the converse": consider "whose short proof we include for completeness". The proof of Proposition 3.3 follows the GPZ argument.
- O3 (lines 508–514, with the counter set at line 511; used at line 578). The hypotheses of Lemma 7.6 are labelled (c) and (d), with no (a) or (b), via `\setcounter{enumi}{2}`. Either say "(labelled as in~\cite[Lemma~3.8]{GPZ})" or relabel them (i), (ii) and update line 578.
- O4 (line 826). [Iva] is listed as "preprint in preparation (2026)". The companion paper exists in this project with final status; update the entry when it is posted.
- O5 (line 769, caption of Table 3). "For the trees the maximum is attained at $k=0$" holds for the instances simulated, but not for every random leaf assignment. In my runs (§4.4), 5 of 6 random depth-3 instances, and every depth-4 and depth-5 instance tested, had the maximum at $k=0$. One depth-3 instance had $\max_kS^+(2^{-k})/S^+(1)=1.032\pm0.006$ at $k=2$ for $p=4$. Suggest "For the tree instances simulated, …". The headline bound of 1.108 (line 755) and the 11% statement at line 418 are unaffected.
- O6 (outside the paper). `paper/lp-boundary/STATUS.md` still lists Section 7 as pending.

---

## 1. Scope and method

- I read `targets/ROLES.md` first. I did not open `AUDIT_paper_1.md` (it appeared during the audit), ran no git write commands, and wrote only this file. Scratch work is in `/tmp/audit2/`. Third-party sources are in `/tmp`: GPZ arXiv:2512.05424v2 (TeX + compiled PDF), the EPP source, and a copy of ANP taken from `data/src/P142/`.
- Order of work: I wrote the outlines in §2 from the statements alone, then checked the paper's proofs against them (§3). I then ran my own simulations (§4) and verified quotations, credit and bibliography (§5), and finally the writing rules and compilation (§6).
- Simulator (`/tmp/audit2/sim/lpsim.c`, written from scratch): C with xoshiro256** and splitmix seeding. The $p$-mean is computed by safeguarded Newton–bisection to relative accuracy $10^{-15}$. A per-threshold counter of vertices with $|f-h|>\epsilon_k$ records $\tau(\epsilon_k)$ for several thresholds in one run. The single-scale mode starts from $h+2^{-k}$ and stops at $\max(f-h)\le2^{-k-1}$. Other tools: $p$-harmonic extensions by Gauss–Seidel to $10^{-14}$; $\Tr(\cG)$ and $t_B$ by dense linear algebra; exact $\E\tau_2$ on tiny graphs by propagating the law of the profile with rational arithmetic.

## 2. Independent proof outlines (written from the statements)

### 2.1 Theorem A

*Upper bound.*
1. **Reduction.** At $p=2$, $e_t=f_t-h$ follows the zero-data linear dynamics, and so does $-e_t$. Since $f_0,h\in[0,1]$, we have $\pm e_0\le\1_I$, and the monotone coupling gives $|e_t|\le G_t$, where $G$ is the zero-data process started from $\1_I$. So $\tau_2(\epsilon)\le T(\epsilon):=\min\{t:\max_IG_t\le\epsilon\}$.
2. **Max bound.** $G_t$ is superharmonic, so $LG_t:=(\mathrm{Id}-P)G_t\ge0$ and $G_t=\cG LG_t$. Since $\cG(x,v)=\Prob_x(\tau_v<\tau_B)\cG(v,v)\le\cG(v,v)$, we get $\max_IG_t\le\sum_v\cG(v,v)LG_t(v)$.
3. **Potential.** Let $M_t=\sum_v\cG(v,v)G_t(v)$. An update at $v$ lowers $M$ by exactly $\cG(v,v)LG_t(v)$, so the expected drop is at least $\frac1n\max_IG_t\ge\frac1{2n}$ before $T(\frac12)$. Optional stopping gives $\E T(\frac12)\le2n\Tr\cG$.
4. **Dyadic restart.** At $\sigma=T(2^{-k})$ we have $G_\sigma\le2^{-k}\1_I$. Linearity, monotonicity and the strong Markov property bound $T(2^{-k-1})-\sigma$ by an independent copy of $T(\frac12)$. Hence $\E T(2^{-K})\le K\cdot2n\Tr\cG$.
5. **Trace bound.** $\cG(v,v)=\deg(v)R_{\rm eff}(v\leftrightarrow B)$. If $k_v\ge1$, then $R_{\rm eff}\le1/k_v$, so $\cG(v,v)\le1+d_I(v)\le n$. Otherwise $R_{\rm eff}\le\dist(v,B)\le n$ and $\deg(v)=d_I(v)\le n-1$. So $\Tr\cG\le n^3$, with no dependence on $|B|$.

*Lower bound.* Take $\phi=0$ and $f_0=\1_I$. Then $\E G_t=\widehat Q^t\1_I$ for the lazy killed chain $\widehat Q=(1-\frac1n)\mathrm{Id}+\frac1nP$, so $\E G_t(x)=\Prob_x(\sigma>t)$ with $\E_x\sigma=n\E_x\tau_B\le nt_B$. At a maximizer $x^*$, the Markov property gives $\Prob_{x^*}(\sigma>t)\ge1-t/(nt_B)$. Then $\Prob(\tau>t)\ge(\E G_t(x^*)-\epsilon)/(1-\epsilon)$, and summing over $t$ gives $\E\tau\ge\frac{1-\epsilon}2nt_B$. Finally, take a clique of about $n/2$ vertices joined by a path of about $n/2$ vertices to one boundary vertex. Its $t_B$ is computed exactly with the cut-edge identity $\E_x\tau_y=2e(K)+1$, giving $t_B\ge n^3/8$.

### 2.2 Theorem C

Every interior degree is 2, so for every $p\in(1,\infty]$ the update is the average, and $h=0$. Hence $\tau_p=\tau_2$ pathwise, and the upper bound follows from Theorem B once $\Tr\cG=n(n+2)/3$ is computed by gambler's ruin.

For the lower bound I would use Wilson's method on $Y_t=\langle\psi,G_t\rangle$, with $\psi(x)=\sin\frac{\pi x}{n+1}$ and $L\psi=\mu\psi$, $\mu=1-\cos\frac\pi{n+1}\approx\frac{\pi^2}{2n^2}$:
- $Z_t=(1-\mu/n)^{-t}Y_t$ is a martingale.
- $Y_t\le S M_t$ with $S=\sum\psi$, so $M_t\ge Y_t/S$.
- The increments are $\psi(v)LG_t(v)$. Concavity of the superharmonic $G_t$ gives $LG_t(v)\le M_t/m_v$, and $\psi(v)\lesssim m_v/n$. With $Y_t\gtrsim nM_t$, this gives $\E[(\Delta Z)^2\mid\cF_t]\le\eta Z_t^2$ with $\eta\asymp\mu/n^3$.
- Take $t\approx\frac n\mu\log\frac1{2\epsilon}$. Then $(1-\mu/n)^t\approx2\epsilon$ and $\eta t\asymp\log(1/\epsilon)/n^2$, which is small exactly when $\log\frac1\epsilon\lesssim n^2$; this explains the range of $\epsilon$.
- Chebyshev gives $Z_t>S/2$ with probability bounded below, and then $M_t>\epsilon$. Hence $\E\tau\gtrsim\frac n\mu\log\frac1{2\epsilon}\asymp n^3\log\frac1\epsilon$.

### 2.3 Section 7, interior-only bound (Theorem 7.8)

1. **Envelopes.** It suffices to treat $\tau^+$ for the process $f^+$ started from $1$ on $I$, which is superharmonic, nonincreasing and $\ge h$; $\tau^-$ follows by $\phi\mapsto1-\phi$.
2. **Warm-up.** After the cover time $T_1$ ($\E T_1=nH_n$), the excess energy $\Phi=\cE_p(f)-\cE_p(h)$ is $O(p|E_I|)$. Interior edges contribute $O(1)$ each. Boundary edges at $v$ are controlled through the $p$-mean equation at $v$ by $O(p\,d_I(v))$, never by $k_v$.
3. **Contraction.** $\E\Phi(f^\sharp)\le(1-\kappa_pF_*)\Phi(f)$ with $F_*=n^{-3}D^{-\theta_p}$. The ingredients:
   - Bregman-type bounds give $\Phi\asymp\sum_e(\nabla g)^2(|\nabla f|^{p-2}+|\nabla g|^{p-2})$.
   - The expected one-step decrease is $\asymp\frac1n\sum_v[R(v)^2\sum_w|\nabla_{vw}f|^{p-2}+\deg(v)R(v)^p]$.
   - The identity $\sum_vg\Delta_pf=\sum_e\nabla g(U(\nabla f)-U(\nabla h))$ links the two expressions.
   - For the weighted-quadratic part, a Dirichlet spectral gap with weights $|\nabla f|^{p-2}$, ordered by $f$ and using superharmonicity as a flow condition, needs $\lambda\gtrsim n^{-2}D^{-\theta_p}$.
   - For the $p$-th power part, Hölder plus an interior Poincaré inequality $\sum_v\deg(v)|g|^p\le2n^pD\,\cE_p(g)$ suffice; boundary edges enter only through $\sum k_v|g(v)|^p\le\cE_p(g)$.
4. **Conclusion.** If $\max_I(f-h)>\epsilon$, then $\Phi\ge c\epsilon^pn^{1-p}$. Markov's inequality plus summation give $\E(\tau^+-T_1)_+\lesssim F_*^{-1}\log\frac{n}{\epsilon}$; the polynomial prefactor in the Markov step is the source of the $\log n$.

## 3. Line-by-line check against the outlines

**Preliminaries (lines 170–215).** Lemma 2.1(a)–(d), Lemma 2.2 (the variational existence argument; truncation gives $\min\phi\le h\le\max\phi$), and Lemma 2.3(a)–(f) are correct. Part (c) uses that $m_v$ does not depend on $f(v)$, plus monotonicity. Part (d)'s identity $\tau^-(\epsilon;\phi)=\tau^+(\epsilon;1-\phi)$ follows from Lemma 2.1(c) with $a=-1$, $b=1$.

**Theorem A, upper bound (lines 216–279).** This matches my outline step by step.
- Lemma 3.1(b) proves $\cG(v,v)=\deg(v)(L_I^{-1})_{vv}=\deg(v)\rho(v)$ by Cauchy–Schwarz in the $L_I$ inner product. This avoids network language and is equivalent to the effective-resistance formula.
- Lemma 3.1(c): $\cG(v,v)\le1+d_I(v)$ if $k_v\ge1$, and $\cG(v,v)\le d_I(v)\dist(v,B)$ otherwise; correct. (d) $\Tr\cG\le n^3$ and $t_B\le\Tr\cG\le nt_B$; correct.
- Lemma 3.2 is correct.
- Step 2: $N_t=M_{t\wedge T}+\frac{t\wedge T}{2n}$ is a nonnegative supermartingale; monotone convergence gives $\E T\le2n\Tr\cG$.
- Step 3: the restart uses linearity, the coupling, and Lemma 2.3(e).

**Theorem A, lower bound, and Remarks 3.6–3.7 (lines 281–324).** This is identical to my outline.
- Proposition 3.3: $T=\E[\sigma\wedge t]+\E[\1_{\sigma>t}a(Y_t)]\le t+T\Prob(\sigma>t)$; then $\Prob(\tau>t)\ge1-t/((1-\epsilon)T)$, and the sum is at least the integral because the summand is nonincreasing.
- Lemma 3.4 (counting $\sum_K\deg(z)u(z)$) is correct.
- Lemma 3.5's formula $t_B=(m-1)+(L+1)(m(m-1)+L+1)$ agrees with my linear-algebra values for all lollipops in §4.2 (9, 16, 29, 88, 592, 4384, 4929, 33856).
- With $m=\lceil n/2\rceil$ and $L=\lfloor n/2\rfloor$, $t_B\ge n^3/8$. "Factor 64" (line 316) is correct: $2n^4$ versus $n^4/32$.
- Remark 3.6: the spider has $\cG(u_i,u_i)=2i$ ($i<k$) and $\cG(u_k,u_k)=k$, so $\Tr\cG=jk^2$, $t_B=k^2$, and the ratio is $j/2$; correct, and confirmed numerically (§4.2).
- Remark 3.7 is correct: the degree-weighted potential gives $2n^2(2|E_I|+|\partial E|)\LK$.

**Theorem B and Remark 4.2 (lines 326–344).** Lemma 4.1's block traces are $m^2$ (one end) and $\frac{m(m+2)}2$ or $\frac{(m+1)^2}2$ (both ends), all at most $m^2$; correct. The coincidence of the dynamics for every $p$, including $p=\infty$, and the uniqueness of the infinity-harmonic extension [ANP, Fact 1.6] are correct. In Remark 4.2, $K_4$ with $n=2$ gives $2n^3\LK=16\LK$; correct. The segment remark at line 344 matches [ANP, Theorem 1.7]: the segment with interior $\{1,\dots,n-1\}$ there has length $n+1$ in their notation for our $n$.

**Theorem C and Corollary 5.2 (lines 346–400).** This is identical to my outline. Lemma 5.1 (concavity; $Lg(v)\le g(v)/m_v$) is correct. Every constant was recomputed:

| step | claim | check |
|---|---|---|
| $\sum_xm_x^2\ge n^3/12$ | odd case: $8k^3+24k^2+28k+12\ge8k^3+12k^2+6k+1$ | ✓ |
| $Y_t\ge nM_t/24$ | uses $4n^2\ge(n+1)^2$ | ✓ |
| second moment | $\le\frac{24\pi\mu}{n^2(n+1)}Y_t^2$ | ✓ |
| $(1-\mu/n)^{-2}\le16/9<2$ | $\mu/n\le1/4$ for $n\ge2$ | ✓ |
| $\eta t_\epsilon\le48\pi\Lambda/(n(n+1))<48\pi/1510$ | $=0.09987<0.1$ | ✓ |
| Chebyshev | $4(e^{0.1}-1)=0.4207<0.43$ | ✓ |
| $-\log(1-x)\le\frac43x$ on $[0,\frac14]$ | $4\log\frac43=1.1507<\frac43$ | ✓ |
| $\frac{3n(n+1)^2}{2\pi^2}\ge\frac{n^3}7$ | $3/(2\pi^2)=0.1520>1/7$ | ✓ |
| $0.57/7\ge1/13$ | $0.0814>0.0769$ | ✓ |
| range nonempty iff $n\ge33$ | $n^2\ge1510\log2=1046.7$ | ✓ |
| $\Tr\cG=n(n+2)/3$ | $\cG(i,i)=2i(n+1-i)/(n+1)$ | ✓ |

Corollary 5.2(a) and (b), including the constant $\frac1{26}$, are correct.

**Theorem D and Remark 6.2 (lines 402–418).** The restart via $\sigma_k$ is correct, and so is the constant: $K\le2\log_2\frac1\epsilon$ gives $\frac4{\log2}C_p$. Remark 6.2(a)–(c) is correct.

**Section 7 (lines 420–700).** The architecture is that of my outline.
- Lemma 7.1 (compactness on the unit circle; limits $p-1$ and $p(p-1)/2$; $p=2$ constants $\frac12$) is correct.
- Lemma 7.2(a)–(c) is correct.
- Lemma 7.3: $\mathcal D(a,b)=|a|^p+(p-1)|b|^p-pU(b)a\le2p$ on interior edges. The boundary contribution at $v$ is at most $(\Psi_v'(x)-\Psi_v'(y))(x-y)\le2p\,d_I(v)$ via the $p$-mean equations at the last update of $v$. The total $6p|E_I|$ is correct and does not depend on $|B|$.
- Lemma 7.4 and Lemma 7.5 (the threshold-set bottleneck argument with Cauchy–Schwarz) are correct.
- Lemma 7.6:
  - Claim (R) is correct: the coefficients $\gamma_{ij}$ are $(\rho(j)-\rho(i))/n$, $1+\varphi(i)$, $1-\varphi(j)$ or $0$.
  - Case $\alpha<\frac12$: Hölder with $s=\alpha/(1-\alpha)$; $F\le(\frac1{1-s}+\frac12)nD^{1-s}$; $(1-s)(1-\alpha)=1-2\alpha$; $m(S)\le3C_\alpha nD^{1-2\alpha}w(S)$; correct.
  - Case $\alpha\ge\frac12$: Chebyshev's sum inequality gives $m(S)\le5n\,w(S)$; correct.
  - Observation (no change needed): $c_\alpha\to0$ as $p\uparrow3$, so $C_p$ is not uniform near $p=3$. This is consistent with "constants depend only on $p$".
- Proposition 7.7:
  - Steps (i)–(iii) are correct.
  - Case $X_1$: ordering by $f$, condition (c) is $\Delta_pf\ge0$ and (d) is monotonicity; $2\alpha-1=-\theta_p$ for $p<3$; correct.
  - Case $X_2$: the exponent $-\frac{2p-1}{p-1}$, $-\frac1{p-1}$ is correct, and the comparison with $n^3D^{\theta_p}$ holds in both ranges of $p$.
- Theorem 7.8: the decomposition over $\{T_1+s=t\}$, the Markov step ($A_0=3pn^{p+1}/(c_2\epsilon^p)$, using $D\le n$) and the summation $\le(\log A_0+2)/a$ are all correct.
- Lemmas 7.9–7.11 and Theorem 7.12:
  - $(3p)^{2/p}+2^{1-2/p}\le3p+2$ and $P\le\cE+A\le A_2$ hold.
  - The drift lemma is correct, and the integral lemma is exact.
  - In $J_1$ and $J_2$: $\lambda_I^{p/2}A_1/a\le C_pD\epsilon^{-p}$, $\kappa^{p-1}A_2/a\le\frac{3p+1}2\epsilon^{-p}$, and $n/\kappa\le2^{1/(p-1)}F_*^{-1}$; all correct.
- Corollary 7.13: $\cG(v,v)\le1+n\,d_I(v)$ gives $\Tr\cG\le n(1+2|E_I|)\le2n^2D$, and $\Tr\cG\le2|E|\max\dist(v,B)$. The bound $n^3D\le N^3D_G$ holds in both cases. The sharpness remark matches [GPZ, Theorems 1.3 and 4.2].

## 4. Simulation evidence (independent code; numerical evidence only)

### 4.1 Validation of the simulator

Exact $\E\tau_2(2^{-k})$ from rational law propagation, against Monte Carlo (400,000 runs):

| graph | $\epsilon$ | exact | MC |
|---|---|---|---|
| path, both ends in $B$, $n=2$ | $2^{-1..-4}$ | 3, 5, 7, 9 | 3.0014±0.0022, 4.9991±0.0032, 7.0013±0.0039, 9.0040±0.0045 |
| path, one end in $B$, $n=2$ | $2^{-1..-4}$ | 4, 8, 12, 16 | 4.0001±0.0032, 7.9947±0.0045, 12.0087±0.0055, 16.0071±0.0063 |
| star, centre in $B$, $n=3$ | $2^{-1..-3}$ | 5.5 $=3H_3$ (all $\epsilon$) | 5.4985±0.0041, 5.5015±0.0041, 5.5059±0.0041 |
| path, both ends in $B$, $n=3$ | $2^{-1},2^{-2}$ | 7.5, 14.95898 | 7.4989±0.0057, 14.9560±0.0078 |
| $\Lambda_{2,1}$ (the $n=3$ graph of Thm A) | $2^{-1}$ | 21 | 21.0037±0.0097 |

A coupon-collector check (star, $n=64$, 20 seeds × $10^5$ runs) gave mean z-score $-0.15\pm0.22$. A 40-seed overdispersion test gave z-score variance 0.88. The generator shows no bias.

### 4.2 Theorem A ($p=2$, $\phi=0$, $f_0=\1_I$; lollipops with 20000 runs for $n\le5$, then 4000, 1000, 400, 400 and 100 runs for $n=8,16,32,33,64$)

The lollipops are exactly the graphs of the lower-bound proof ($m=\lceil n/2\rceil$, $L=\lfloor n/2\rfloor$). "Upper ratio" is $\max_{k\in\{1,2,4,8\}}\E\tau(2^{-k})/(2n\Tr\cG\,k)$, which must be ≤ 1. "Lower ratio" is $\min_k\E\tau/((1-\epsilon)n^4/16)$, which must be ≥ 1:

| graph | $n$ | $\Tr\cG$ | $t_B$ | $\E\tau(\frac12)$ | upper ratio | lower ratio |
|---|---|---|---|---|---|---|
| $\Lambda_{2,1}$ | 3 | 9.00 | 9 | 20.98±0.04 | 0.388 | 8.29 |
| $\Lambda_{2,2}$ | 4 | 16.00 | 16 | 48.28±0.07 | 0.377 | 6.04 |
| $\Lambda_{3,2}$ | 5 | 29.67 | 29 | 108.92±0.10 | 0.367 | 5.58 |
| $\Lambda_{4,4}$ | 8 | 89.50 | 88 | 517.81±0.55 | 0.362 | 4.05 |
| $\Lambda_{8,8}$ | 16 | 597.25 | 592 | 6725.8±4.0 | 0.352 | 3.28 |
| $\Lambda_{16,16}$ | 32 | 4397.13 | 4384 | 98279.5±26.1 | 0.349 | 3.00 |
| $\Lambda_{17,16}$ | 33 | 4943.12 | 4929 | 113793±26 | 0.349 | 3.07 |
| $\Lambda_{32,32}$ | 64 | 33885.06 | 33856 | 1509143±194 | 0.348 | 2.88 |

The lower bound of Proposition 3.3, $(1-\epsilon)nt_B/2$, holds with margin at least 2.79. The lollipop bound $(1-\epsilon)n^4/16$ is respected with a margin decreasing slowly towards about 2.9; the true constant is $\E\tau_2(\frac12)/n^4\approx0.090$ at $n=64$, against $1/32$.

Other graphs:
- **Paths with boundary at both ends**, $n=16,32,64$ (2000, 800, 200 runs): worst-case upper ratio 0.287, 0.285, 0.284 (at $\epsilon=\frac12$) and 0.22 at $2^{-8}$.
- **Star with boundary centre**: $\E\tau=nH_n$ for all $\epsilon$; for $n=64$, $303.45\pm0.10$ over $6\cdot10^5$ runs, against 303.61.
- **Spiders**, $n=32$ (2000 runs): neither Theorem A nor the bound (2) of GPZ dominates, as Remark 3.6 says. At $\epsilon=2^{-4}$, $j=2$ gives 131072 (Thm A) vs 205426 (GPZ), while $j=16$ gives 16384 vs 3210.
- **Uniformity in $|B|$** (2000 runs each): a path with $n=16$, with up to 1000 extra boundary neighbours per vertex ($|B|=16002$). $\Tr\cG$ falls from 96 to 16, and $\E\tau(2^{-8})$ falls from 3030 to 54, always below the bound.

### 4.3 Theorem C (pinned cycle; $n=33,40,64,128$ with 4000, 3000, 1000, 300 runs)

| $n$ | $\epsilon$ | $\E\tau$ | LB $=\frac{n^3}{13}\log\frac1{2\epsilon}-1$ | E/LB | UB | E/UB |
|---|---|---|---|---|---|---|
| 33 | 1/4 | 12597.1±2.7 | 1915.1 | 6.58 | 50820 | 0.248 |
| 33 | $\frac12e^{-33^2/1510}=0.2431$ (range end) | 12812.7±2.7 | 1992.7 | 6.43 | 76230 | 0.168 |
| 40 | 1/4 | 22201.6±4.2 | 3411.4 | 6.51 | 89600 | 0.248 |
| 40 | 0.1733 (range end) | 27195.1±4.6 | 5215.5 | 5.21 | 134400 | 0.202 |
| 64 | 1/4 | 89200.9±15.0 | 13976.3 | 6.38 | 360448 | 0.247 |
| 64 | 0.03318 (range end) | 199873.8±21.1 | 54698.0 | 3.65 | 901120 | 0.222 |
| 128 | $2^{-10}$ | 3096200±145 | 1006362 | 3.08 | 14199467 | 0.218 |
| 128 | $9.70\cdot10^{-6}$ (range end) | 5086936±183 | 1750368 | 2.91 | 24139093 | 0.211 |

- Both bounds hold at every admissible $(n,\epsilon)$ tested. They also hold outside the range; for example, $n=33$, $\epsilon=2^{-14}$ gives E/LB = 3.09.
- The slope $(\E\tau(2^{-14})-\E\tau(2^{-10}))/(4\log2)$ is 54808 vs $n/\mu=54805$ ($n=64$) and 431662 vs 431659 ($n=128$). The asymptotic constant is $2/\pi^2$, versus $\frac1{13}$ in the theorem.
- **$p$-independence:** with the degree-2 averaging shortcut disabled, so that the Newton $p$-mean is actually used, the runs for $p=2.5,3,4$ at $n=33$ gave values identical to $p=2$ with the same seed: 12598.88, 12817.01, 34034.49 at $\epsilon=\frac14$, 0.2431, $2^{-6}$. Separately, a bisection solver for $\sum U(y-a_i)=0$ with no shortcut gives two-point $p$-means equal to the average up to relative error $10^{-13}$ (10,000 random pairs, $p\in\{1.3,2.5,3,4,7\}$).

### 4.4 Reproduction of the paper's numerics

**Table 1** (my estimate vs the paper; $z$ is the difference over the combined standard error):

| row | paper | mine | z |
|---|---|---|---|
| $\Lambda_{8,8}$ | 6719.6±6.5 | 6725.8±4.0 | +0.8 |
| $\Lambda_{16,16}$ | 98244±25 | 98279.5±26.1 | +1.0 |
| $\Lambda_{32,32}$ | 1509172±99 | 1509143±194 | −0.1 |
| two-terminal $m=8$ | 775.8±2.2 | 779.5±2.2 | +1.2 |
| two-terminal $m=16$ | 5858.5±6.6 | 5864.3±6.3 | +0.6 |
| two-terminal $m=32$ | 45952±18 | 45946±19 | −0.2 |
| path, one end, $n=16$ | 3092.9±4.8 | 3102.2±0.4 (40,000 runs) | +1.9 |
| path, one end, $n=32$ | 24807±13 | 24821.9±12.8 | +0.8 |
| path, one end, $n=64$ | 198566±38 | 198593.5±38.3 | +0.5 |
| $K_m$+edge, $m=16$ | 2879.4±2.9 | 2878.7±3.0 | −0.2 |
| $K_m$+edge, $m=32$ | 22820±8 | 22823.8±7.7 | +0.3 |
| $K_m$+edge, $m=64$ | 181958±22 | 181986.5±21.4 | +0.9 |

The $\Tr\cG$ and $t_B$ columns agree to the printed digits. The ratio columns agree within sampling error, with differences of at most 0.003. The stated ranges at line 706 (0.23–0.38 and 0.69–0.76) are confirmed.

**Table 2:**
- $n=64$: 89231±11 (pooled) vs 89255±24; 165219±19 vs 165196±29; 545047±24 vs 545086±51.
- $n=128$: 702647±53 vs 702657±62; 2497832±139 vs 2498010±115; 4293078±120 vs 4293195±153.
- $n=256$: 5577898±360 vs 5577737±192; 19827949±704 vs 19828259±344; 34078404±867 vs 34077800±422.

All $|z|\le1$. The LB and UB columns were recomputed and are identical, including the "--" for $n=64$, $\epsilon=2^{-14}$. Across the 21 comparisons with Tables 1–2 listed here, $\chi^2/\mathrm{dof}\approx0.6$.

**Table 3** (1000 runs per scale):
- Two-terminal graph, $n=16$: 1.072±0.003, 1.091±0.004, 1.104±0.004 for $p=2.5,3,4$, against 1.066, 1.094, 1.108.
- Broom, $n=16$, $p=4$: 1.047±0.006 against 1.040.
- Trees: see O5. A $p=2$ control gives ratio 1 within sampling error, as Remark 6.2(a) requires.

**§7.6 ($p=3$):**
- $\Lambda_{8,8}$ with $k=0$: $\E\tau^+(\frac14)=4573\pm5$ (paper 4569).
- Independent random instances with $k=100$ and $10^4$: $\tau^\pm\approx54$–56 (paper 52–56; $nH_n=54.1$).
- $K_m$ plus one boundary edge: $\E\tau_3(\frac12)/m^2=1.92\pm0.02$, $1.67\pm0.01$, $1.48\pm0.01$, $1.34\pm0.004$ (paper 1.90, 1.70, 1.49, 1.33).

**Accompanying outputs.** Every number in Tables 1–3 and §7.6 appears, after rounding, in `code/out_*.txt`, and `code/run_all.sh` lists the commands. The claim at line 704 is true.

## 5. Quotations, novelty and credit, bibliography

**ANP** (`data/src/P142/main.tex`, compiled; page numbers from the PDF):
- The block quote at lines 73–84 is verbatim, modulo TeX formatting. It is in Section 6, p. 41, with eq. (133), "Question 6.2", "subsection 1.6" and "dynamics (1)".
- Also verified: the $K_4$ paragraph after Question 6.2 (lines 86 and 341); no edges inside $B$ (§1.2; line 57); Fact 1.6 (lines 65 and 337); Theorem 1.2 and $\beta_p$ (line 71); Theorem 1.7, with $1+2n^3\log\frac{ne}\epsilon$ and $\tau_\infty(\frac12)\ge cn^3$ on a segment (lines 106, 129 and 344).

**GPZ** (arXiv:2512.05424v2 source and PDF). The following are verbatim and correctly numbered:
- Theorem 1.2 (lines 94–98).
- "For $p\ge2$ and fixed $\epsilon$, they match up to the logarithmic factor in the upper bound." (line 98; p. 2).
- The long quotation at line 98 ("Our notation $n=|V|$ … larger than the interior."; p. 2, page confirmed).
- Theorem 1.3 and Corollary 1.4 (line 100).
- Proposition 1.6, upper bound and converse (lines 100–104).
- The Remark 5.6 quotation (line 104; p. 47).
- The Question 6.2 derivation $8|I||E|\Diam(G)\log(n/\epsilon)$ and the question text (line 104).

Further references, all correct: Fact 1.1, §1.4, §2.2, Proposition 3.2, Claims 3.4–3.5, Lemma 3.8, Proposition 3.9, Theorem 4.2 (single boundary vertex), Proposition 4.4, Theorem 1.2(a) (line 788), and the p. 1 "linear when every interior vertex has degree at most 2" (line 160; see O1).

**Credit statements:**
- Line 160 is accurate. The dyadic structure is credited to [EPP, Theorem 2.1(b)], which is $8\,\mathrm{diam}\,|E|\lceil\log_2(1/\epsilon)\rceil$ in continuous time with total rate $n$, proved by a dyadic restart. Dyadic stopping times appear in the proof of [GPZ, Theorem 1.3(a)], and the rescaled restart in the proof of [GPZ, Corollary 1.4].
- GPZ state no logarithm-free bound with boundary values. Their potential is $\|f-h\|_{p-1}$, which is degree-weighted at $p=2$, as Remark 3.7 says.
- The only gap is the truncated §1.4 display (R2).
- Theorem C's "joint" novelty is genuine. No $\epsilon$-growing worst-case lower bound for $p\ge2$ appears in ANP or GPZ; see R1 for the wording.

**Bibliography (lines 795–834):**
- ANP: arXiv:2508.19411 (2025); title matches.
- DeGroot: J. Amer. Statist. Assoc. 69 (1974), no. 345, 118–121.
- EPP: Random Structures Algorithms 65 (2024), no. 4, 857–895.
- Gan: arXiv:2609.03856 (2026); title matches.
- GPZ: arXiv:2512.05424 (2025), version 2 (2026), consistent with "version 2 of November 2026" at line 94.
- Wilson: Ann. Appl. Probab. 14 (2004), no. 1, 274–325.
- Iva: see O4.
- Every entry is cited in the text.

## 6. Writing rules and compilation

- Sole author: `\author{Paata Ivanisvili}` (line 39) and `pdfauthor={Paata Ivanisvili}` (line 8).
- A case-insensitive search of `main.tex`, `STATUS.md`, `code/*.py`, `code/*.sh` and `code/out_*.txt` for tool, product and organization names and e-mail domains finds exactly one hit: the acknowledgment line (line 793). This is the only place the tools are mentioned.
- No third-party sources are stored in the paper directory, and the output files are a few kB each.
- I compiled a copy in `/tmp/audit2/compile` with three `pdflatex` passes: 21 pages, no warnings (no undefined references or citations, no overfull boxes), PDF metadata author Paata Ivanisvili. The extracted text is identical to that of the repository `main.pdf`.

## Re-review of the revision

### Final verdict: PASS

All four required revisions are applied correctly, and none of the other changed passages introduces an error. The two phrasing notes below (lines 163 and 432) are optional.

**Scope.** I read `REVISIONS.md` and confirmed its checksums: after the revision, `main.tex` is 470bfbdf84dfccf34cecf124b65e0665 and `main.pdf` is 1de3b325889a3697807cfada61e2babf; the stated pre-revision checksums are those of the version I audited (commit cab0adb). A word-level diff of the audited `main.tex` (835 lines) against the revised one (829 lines) has 13 hunks, and every hunk is listed in `REVISIONS.md`. No statement, proof, constant or number changed, and the numbering of results is unchanged (for example Lemma 7.6, Theorems 7.8 and 7.12, Corollary 7.13, Problem 9.2). As instructed, I did not read `AUDIT_paper_1.md`; I checked the passages changed in response to it on their own merits. Line numbers in this section refer to the revised `main.tex`.

**My required revisions.**
- R1 (lines 102 and 136): resolved. Line 102 now says that for $p\ge2$ the worst-case lower bounds of [ANP, GPZ] "do not grow as $\epsilon\to0$: they are stated at a fixed threshold or, like the converse in~\cite[Proposition~1.6]{GPZ}, are bounded in $\epsilon$", and line 136 restricts the claim to worst-case data. I rechecked both against the sources. In the theorem statements of ANP, every lower bound for $p\ge2$ is at threshold $\frac12$, for example the converses $\tau_p(\frac12)\ge\tilde c_pN^{\beta_p}$ and $\tau_p(\frac12)\ge\tilde c_p/F(N,p,D)$, and $\tau^*(\frac12)\ge cn^3$ on the segment. In GPZ, the lower bounds that grow as $\epsilon\to0$ (the $K_4$ proposition and the joint lower bound with exponent $(2-p)/(p-1)$) are for $1<p<2$ only; the lower bounds for $p\ge2$ are at threshold $\frac12$, and the converse of Proposition 1.6 is bounded in $\epsilon$. The words "worst-case data" correctly exclude the random-data consensus bound of EPP.
- R2 (lines 104 and 432): resolved. Line 104 now quotes the whole display of [GPZ, Section 1.4], $8N|E|\Diam(G)\LK\le4N^3D_G\LK$ (GPZ's $n$ and $D$ are $N$ and $D_G$ here). The introduction of Section 7 (line 432) now presents the bounds of Corollary 7.13 as "the analogues, with boundary values, of the bounds $8N|E|\Diam(G)\LK\le4N^3D_G\LK$ for consensus without boundary, which are displayed in~\cite[Section~1.4]{GPZ} as a consequence of~\cite[Theorem~2.1(b)]{EPP}". This matches GPZ §1.4. In the same paragraph $|V|$ became $N$, which agrees with the definition $N=|V|$ in §1.1 and with Corollary 7.13.
- R3 (abstract, line 47): resolved. The sentence now reads "…uniformly in the boundary; there we also deduce from the $p=2$ bound and a trace estimate for $\cG$ that $\E\tau_2(\epsilon)\le4n^3D\LK$". "The $p=2$ bound" can only mean $\E\tau_2(\epsilon)\le2n\Tr(\cG)\LK$, stated earlier in the abstract, and the trace estimate is $\Tr(\cG)\le n(1+2|E_I|)\le2n^2D$ from the proof of Corollary 7.13.
- R4: resolved. The six comment lines are gone (`grep -n '^%' main.tex` finds nothing). Each stood on its own line, so the output is unchanged. Section 7 now starts at line 416.

**Other changed passages.**
- Line 63 (convergence to $h$): correct. The paper now cites [GPZ, Fact 1.1] for $1<p<\infty$ and [ANP, (10)] for $p=\infty$, notes that these facts and [ANP, Fact 1.6] are stated for connected graphs, and applies them to each component. The citations are right: GPZ Fact 1.1 assumes $p\in(1,\infty)$ and a finite connected graph, and ANP display (10) and Fact 1.6 (both on p. 4) assume a finite connected graph $G=(V\cup B,E)$. The reduction to components is correct. By the standing assumption every component of $G[I]$ has a vertex adjacent to $B$, so every component of $G$ that meets $I$ contains a boundary vertex. The update vertices that fall in such a component form an i.i.d. uniform sequence on its interior vertices, which is infinite almost surely and drives the dynamics there.
- Line 158 (my O1): correct. Lemma 2.1(d) covers every $p$ and the midrange rule of the $p=\infty$ dynamics, and GPZ, p. 1, is now cited only for comparison.
- Line 163 (organization): Section 7 "records consequences of Theorem A at $p=2$ in terms of interior parameters". This fits the main bound $4n^3D\LK$, but the other two bounds of Corollary 7.13 are stated with $|E|$, $\dist(v,B)$, $N$, $D_G$ and $\Diam(G)$. Optional: drop "in terms of interior parameters".
- Line 432 (introduction of Section 7): correct. "Theorem A combined with the trace bound $\Tr(\cG)\le n(1+2|E_I|)\le2n^2D$, which follows from Lemma 3.1(c), gives $\E\tau_2(\epsilon)\le4n^3D\LK$", and $4N^3D_G\LK$ follows from it since $n^3D\le N^3D_G$. The third bound, $4n|E|\Diam(G)\LK$, uses the other trace bound in the proof of Corollary 7.13, $\Tr(\cG)\le2|E|\max_v\dist(v,B)$, which the sentence does not name. Because the sentence cites Corollary 7.13, this is a matter of phrasing only. Optional: "Theorem A combined with the trace bounds in the proof of Corollary 7.13 gives …". The conclusion of the paragraph is correct, since $4n|E|\Diam(G)\le8|I|\,|E|\Diam(G)$.
- Line 504 (my O3): correct. GPZ Lemma 3.8 has conditions (a)–(c) and the extra condition (d). The paper's (c) (the flow condition at interior vertices) and (d) (monotonicity of the weights, used for $\alpha\ge\frac12$) are GPZ's (c) and (d). GPZ's (a) and (b) are built into the paper's formulation (weights only on edges, $x|_B=0$).
- Line 694 (§7.6): correct. The bound of Theorem 7.12 on $K_m$ with one boundary edge has order $m^3\log m$ ($n=m$, $D=m-1$, $\theta_3=0$). To test the new claim "the times are of order $m^2$", I re-ran this example with my simulator at $p=3$ and $f_0=\1_I$. I got $\E\tau_3(\frac12)/m^2=1.909,\ 1.695,\ 1.485,\ 1.333,\ 1.226,\ 1.151$ (standard errors at most $0.006$) for $m=8,16,32,64,128,256$. The first four reproduce the paper's values. The ratio decreases by $0.214$, $0.210$, $0.152$, $0.107$ and $0.075$. These decrements shrink by a factor of about $0.7$ per doubling, which extrapolates to a positive limit near $1$, so "of order $m^2$" fits the evidence.
- Line 763 (my O5, caption of Table 3): resolved.
- Line 815 (bibliography entry [5]): correct. The added title of version 2, "Sharp polynomial convergence rates for $\ell^p$-relaxation on graphs with boundary", matches the `\title` of the version 2 source.

**My optional items.** O1, O3 and O5 are applied, as checked above. O6 is also applied: `STATUS.md` now describes Section 7, both audits and the revision. O2 and O4 were not applied, and `REVISIONS.md` gives reasons. Both items were optional and the current text is accurate, so nothing more is needed.

**Compilation and writing rules.**
- I compiled a copy of the revised `main.tex` in `/tmp/audit2/rev/compile` with three `pdflatex` passes. The result has 21 pages, no warnings, no undefined or multiply defined references, no overfull or underfull boxes, no "??" in the text, and PDF metadata author Paata Ivanisvili. The extracted text is identical to that of the repository `main.pdf`. Apart from line-breaking noise, a word diff of the old and new PDF texts shows only the passages listed above.
- A case-insensitive search for tool, product and organization names and e-mail domains in `main.tex`, `STATUS.md`, `REVISIONS.md` and `code/` finds only the acknowledgment line (now line 787), which is still the last line before the bibliography. The author fields (lines 8 and 39) are unchanged, and `code/` has not changed since the audited version.
