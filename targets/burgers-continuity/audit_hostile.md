# Hostile audit (with literature duty) — burgers-continuity (P046-Q4 / N171)

**Audited files.** All are as committed in `6be8063`:
- `constructor_A.md` (332 lines, sha256 `268c0969…`);
- `NOTE.md` §2 (sha256 `2c0f29cb…`);
- `code_A/{burgers,checks,checks2}.py`.

**Source.** Checked against KNS, `data/src/P046/main.tex` (arXiv:0804.3549 v1). TeX lines cited are from that file.

**Scratch.** Independent code and outputs are in `/tmp/audit_bc` (not in the repo). At most 2 cores were used.

## 0. Verdict

**Theorem A: VALID.** For every real $u_0\in H^r(\mathbb T)$ with $0<r<\frac12$, and with no $L^\infty$ assumption, the solution of KNS Theorem 5.3 satisfies:
- $u\in C([0,\infty);H^r)$;
- $\sup_{t>0}[u(t)]_r^2\le K_r[u_0]_r^2$, where $K_r=2^{1+2r}+\frac{3^{1+2r}}{2(1-2r)}+\frac{2^{3+4r}}3$.

The answer to KNS Remark 1 is therefore **YES**.

I attacked every step listed in the task and found no error, so no fix is *required*. §5 lists optional improvements and editorial notes.

**Novelty.**
- **NEW AS FAR AS WE CAN TELL:** Theorem A (the answer to KNS Remark 1), the rarefaction/compression split, Proposition 8, Theorem 11, and the subdivision bound Corollary 10.
- **KNOWN in substance:** Lemmas 1–5, Proposition 6(a)–(c) and Lemma 7. These are standard scalar tools: positivity, $L^q$ bounds, $L^1$ comparison, Galilean invariance, Oleinik. They are re-proved correctly from scratch.

## 1. Verdict table

| Item | Content | Verdict | Novelty |
|---|---|---|---|
| NOTE §2 | Interpretation: circle, real data, mean zero WLOG, sign change, Gagliardo form, solution class | VALID | — |
| KNS-A, KNS-B | Quoted inputs: Thm 3.1, the §5 construction, (97), typo at l. 1946 | VALID (checked against TeX) | — |
| (1.1) | $[f]_r^2=\int_{\mathbb R}\lVert\delta_hf\rVert_2^2\lvert h\rvert^{-1-2r}dh=c_r\sum\lvert k\rvert^{2r}\lvert\hat f(k)\rvert^2$ | VALID | standard |
| Kernel formula, P1, P2 | Singular-integral form of $\Lambda$ | VALID | standard |
| Lemma 1 | $\int\phi(w)\Lambda w\ge0$ | VALID | KNOWN |
| Lemma 1' | $L^q$ non-increasing | VALID | KNOWN (KNS Lemma 5.1) |
| Lemma 2 | $L^1$ comparison for smooth solutions | VALID | KNOWN |
| Lemma 3 | Galilean invariance | VALID | KNOWN (elementary) |
| Cor 4 | Galilean $L^1$ comparison (3.1) | VALID | elementary consequence of Lemmas 2–3 |
| Lemma 5 | Oleinik $u_x\le1/(t-t_1)$ | VALID | KNOWN (classical) |
| §4, (4.1) | Passage $t_1=\varepsilon\to0$ | VALID | — |
| Prop 6 (a)–(c) | $L^1$ semigroup, independence of the approximation, $L^q$ continuity | VALID | KNOWN in substance |
| Prop 6 (d) | Identification with the Thm 5.3 solution; independence of the subsequence and of $p$ | VALID | consistent with the catalogue note for P046-Q3 |
| Lemma 7 | (i) Galilean comparison, (ii) Oleinik, both for the rough solution | VALID | — |
| (5.1), (5.2) | Layer cake, $[f]_r^2=R+C$ | VALID | elementary |
| Prop 8 | $R(u(t))\le R(u_0)$ for all $t>0$ | VALID (any $r\in(0,1)$; indeed any non-increasing weight) | NEW AS FAR AS WE CAN TELL |
| Lemma 9 | Subdivision $N\Phi_f(h,\lambda)\le\Phi_f(Nh,\lambda-(N-1)\sigma)$ | VALID | elementary |
| Cor 10 | (7.1) | VALID | NEW AS FAR AS WE CAN TELL |
| (G1)–(G3) | Data functionals | VALID | elementary |
| Thm 11 | Compression bound, $A_1$, $A_2$ | VALID (constants re-derived; optional sharpening in §5) | NEW AS FAR AS WE CAN TELL |
| Thm A(a) | $K_r$ | VALID ($K_r$ verified symbolically) | NEW AS FAR AS WE CAN TELL |
| Thm A(b) | $\limsup_{t\to0}[u(t)]_r\le[u_0]_r$ | VALID | NEW AS FAR AS WE CAN TELL |
| Thm A(c), $t=0$ | $\lVert u(t)-u_0\rVert_{H^r}\to0$ | VALID | NEW AS FAR AS WE CAN TELL (answers KNS Remark 1) |
| Thm A(c), $t_0>0$ | Continuity at positive times | VALID (uses KNS (97) and Prop 6(b),(d)) | — |
| Remarks 10.1–10.3, 10.5, 10.6 | | VALID (10.2's sawtooth factor checked; 10.6 correctly disclaims data-to-solution continuity) | — |
| Remark 10.4 | Extensions | NOT AUDITED (labelled [sketch]; see §5) | — |
| §11 | Numerics | VALID (every quoted number reproduced) | — |

## 2. Is "the solution of Thm 5.3" well defined? (Prop 6, N170)

**What KNS state.** Theorem 5.3 (TeX l. 2036–2056) asserts that *a* solution exists. It is real analytic for $t>0$ and satisfies (95)–(97). Remark 2 (l. 2065) says uniqueness is open.

**What the construction actually is.** Step II (l. 1958–1962) takes a subsequence $u^{N_j}$ "cf. proof of Theorem 2.5". That proof (l. 526–530) gives convergence in $C([\epsilon,T];H^r)$ for every $r$. Here $u^N$ are the smooth solutions with data $u_0^N\to u_0$ in $L^p$. Lemma 5.2 (l. 1966 ff.) adds weak convergence at $t\to0$.

**Reading 1: the object produced by the construction.**
- Prop 6(a) shows that the *whole* sequence converges in $C_b([0,\infty);L^1)$. This holds for every $L^1$-convergent smooth approximation, and the limit does not depend on the approximation. The proof uses interlacing and the contraction (4.1).
- Any KNS subsequential limit therefore equals $S(t)u_0$ for each $t$, because distributional limits are unique.
- **So the answer to Q4 does not depend on which subsequence, which approximation, or which $p$ KNS use.**

**Reading 2: any solution with the properties listed in Thm 5.3.** Suppose $v$ is smooth in the sense of §3 on each $[t_1,t_2]\subset(0,T]$ and satisfies (95).
- Lemma 2 applied to $(v,U_{\psi_N})$ on $[\varepsilon,t]$ gives a bound at time $\varepsilon$.
- Letting $\varepsilon\to0$, using (95) and the continuity of $U_{\psi_N}$, yields $\|v(t)-u^N(t)\|_1\le\|u_0-\psi_N\|_1$.
- Hence $v=S(\cdot)u_0$.

So Reading 2 gives the same object, provided "real analytic for $t>0$" includes joint smoothness in $(x,t)$. KNS's construction delivers that, through the bounds on $u$ and $u_t$ (l. 503–522, 1954–1962).

**What N170 still leaves open.** It does not matter for Q4. What remains open there is uniqueness among weak solutions that are *not* known to be classical for $t>0$, for example in $C([0,T];L^p)$. Remark 1 concerns the solution of Theorem 5.3, and under either reading that solution is identified. **No gap.**

## 3. Line-by-line findings

**Kernel formula, P1, P2.**
- The symmetrized integrand is bounded by $\min(\frac12\|f''\|_\infty,2\|f\|_\infty y^{-2})$.
- $\frac1\pi\int(1-\cos2\pi ky)y^{-2}dy=2\pi|k|$.
- The Fejér-means argument needs $\|Tg\|_\infty\le C(\|g\|_\infty+\|g''\|_\infty)$, which holds.
- VALID.

**Lemma 1.**
- $(x,y)\mapsto(x+y,-y)$ is a measure-preserving bijection of $\mathbb T\times\{|y|>\varepsilon\}$.
- Symmetrization gives $\frac1{2\pi}\iint(\phi(w(x))-\phi(w(x+y)))(w(x)-w(x+y))y^{-2}\ge0$.
- Then let $\varepsilon\to0$ using uniform convergence of $\Lambda_\varepsilon w$.
- VALID.

**Lemma 1'.** For $1<q<2$, $\phi(s)=|s|^{q-2}s$ is continuous and non-decreasing. Also $\int\partial_x\Gamma(u)=0$. The case $q=1$ follows by letting $q\downarrow1$ (monotone/dominated convergence on $\mathbb T$). VALID.

**Lemma 2.**
- Differentiation under the integral is legitimate: $\eta_\varepsilon\in C^1$ with bounded derivative, and $w_t$ is continuous on a compact set.
- $x\mapsto\phi_\varepsilon(w)$ is Lipschitz, the chain rule gives $\phi_\varepsilon'(w)w_xw=\partial_x\Psi_\varepsilon(w)$, and $0\le\Psi_\varepsilon\le\varepsilon/2$.
- The last term is $\le0$ by Lemma 1, applied with $\phi_\varepsilon$ bounded and non-decreasing.
- $0\le s_+-\eta_\varepsilon\le\varepsilon/2$.
- VALID.

**Lemma 3, Cor 4.**
- Direct computation, using P2.
- At $t=t_2$ the boosted copy $v=u(x+h+\lambda t_2-\lambda t,t)+\lambda$ gives $\Phi_{u(t_2)}(h,\lambda)$. At $t=t_1$ it gives $\Phi_{u(t_1)}(h+\lambda(t_2-t_1),\lambda)$.
- The shock sanity check is correct.
- VALID.

**Lemma 5.**
- $m(t)=\max_xq$ is Lipschitz, being a supremum of uniformly Lipschitz functions.
- The left-difference bound gives $m'(t)\le q_t(x_t,t)=-m^2-\Lambda q(x_t,t)\le-m^2$. This uses $q_x(x_t,t)=0$, and P1 for $q\in C^2$ since $u\in C^3$.
- $m\ge0$ because $\int q=0$.
- $(1/m)'\ge1$ on $[t_1,t]$ gives $m(t)<1/(t-t_1)$.
- Exactly the classical maximum-principle proof. VALID.

**§4, (4.1).**
- Passing $t_1=\varepsilon\to0$ needs $U_\psi(\varepsilon)\to\psi$ in $L^1$. KNS Thm 3.1 gives $C([0,\infty);H^1)$ for smooth mean-zero data, and Lemma 3 handles a nonzero mean.
- For (3.1) the needed estimate is $|\Phi_{U(\varepsilon)}(h+\lambda(t-\varepsilon),\lambda)-\Phi_\psi(h+\lambda t,\lambda)|\le2\|U(\varepsilon)-\psi\|_1+\|\psi(\cdot+a_\varepsilon)-\psi(\cdot+a)\|_1\to0$.
- Oleinik needs no limit at all: $U_x\le1/(t-\varepsilon)$ for every $\varepsilon$.
- Uniqueness of $U_\psi$ follows from Lemma 2 in both directions.
- VALID.

**Prop 6.**
- (a) Contraction plus completeness of $C_b([0,\infty);L^1)$.
- (b) Semigroup property, via uniqueness of $U_\psi$ applied to the smooth datum $u^N(s)$.
- (c) Fatou along an a.e.-convergent subsequence. Interpolation $\|f\|_q\le\|f\|_1^\vartheta\|f\|_p^{1-\vartheta}$ with $\|u(t)-u(s)\|_p\le2\|u_0\|_p$. For $u_0\in H^r$, $p=\frac2{1-2r}>2$ (critical Sobolev embedding on $\mathbb T$), so $u\in C([0,\infty);L^2)$.
- (d) See §2.
- VALID.

**Lemma 7.**
- (i) Pass to the limit with $|\Phi_f-\Phi_g|\le2\|f-g\|_1$. It holds for all $h\in\mathbb R$, including the negative steps used in Prop 8.
- (ii) $\int(u^N(x+h,t)-u^N(x,t)-h/t)_+dx=0$ passes to the $L^1$ limit.
- VALID.

**(1.1), (5.1), (5.2).**
- $(a_+)^2=2\int_0^\infty(a-\lambda)_+d\lambda$ and Tonelli give (5.1).
- Integrating against $|h|^{-1-2r}$ over $\mathbb R$, the term $\Phi_f(-h,\cdot)$ at $h<0$ becomes $\Phi_f(|h|,\cdot)$. That gives $R+C=[f]_r^2$ with factor 4.
- The alternative forms $C=2\int_0^\infty\|(f-f(\cdot+h))_+\|_2^2h^{-1-2r}dh$ and $R=2\int_0^\infty\|(f(\cdot+h)-f)_+\|_2^2h^{-1-2r}dh$ are consistent.
- Because $h$ ranges over $\mathbb R$ rather than $\mathbb T$, the periodized weight is $\sum_m|h+m|^{-1-2r}$. Every integral in §§6–8 runs over $k\in(0,\infty)$ against $\Phi_{u_0}(k,\cdot)$, which is 1-periodic, so no normalization mismatch arises.
- Numerically, $c_r$ and $R+C$ match the Fourier side (§6).
- VALID.

**Prop 8.**
- For $\lambda\ge h/t$, Lemma 7(ii) gives $\Phi_{u(t)}(-h,\lambda)=0$.
- For $0\le\lambda<h/t$, Lemma 7(i) with step $-h$ applies.
- Tonelli on $\{h>\lambda t\}$, with $k=h-\lambda t$, and $(k+\lambda t)^{-1-2r}\le k^{-1-2r}$.
- VALID. The same proof works for any $r\in(0,1)$ and any non-increasing weight in place of $h^{-1-2r}$.

**Lemma 9.**
- Elementary inequality: $\sum(b_i-\mu)_+\le(\sum b_i-\mu)_+$ for $b_i,\mu\ge0$.
- Identity: $\sum b_i-\mu=f(x)-f(x+Nh)-(\lambda-(N-1)\sigma)$.
- Translation invariance of each term.
- The hypothesis is needed only a.e., and only at the fixed time $t$, with $\sigma=h/t$ coming from Lemma 7(ii).
- VALID.

**Cor 10.**
- $N=\lfloor1+\theta\lambda t/h\rfloor$ gives $N-1\le\theta\lambda t/h<N$, hence $\lambda'\ge(1-\theta)\lambda>0$.
- $Nh+\lambda't=h+\lambda t$ exactly.
- Monotonicity in the level.
- VALID.

**(G1)–(G3).**
- (G1): $a^2-4\mu(a-\mu)=(a-2\mu)^2$.
- (G2): dominated convergence, since $\delta_ku_0\in L^2$.
- (G3): evenness of $\|\delta_ku_0\|_2$ in $k$.
- VALID.

**Theorem 11.** I re-derived every change of variables.
- **Region I.**
  - With $k=h+\lambda t$ we have $d\lambda=dk/t$, and the region becomes $\{0<h\le\theta k/(1+\theta)\}$.
  - On it $\lambda t\ge k/(1+\theta)$.
  - The integrand is $\frac{h^{-2r}g}{\theta(1-\theta)(\lambda t)^2}\le\frac{(1+\theta)^2h^{-2r}g}{\theta(1-\theta)k^2}$.
  - The level satisfies $(1-\theta)\lambda\ge\frac{(1-\theta)k}{(1+\theta)t}$.
  - Integrating $h^{-2r}$ from $0$ to $\frac{\theta k}{1+\theta}$ gives exactly $A_1k^{-1-2r}$. This is the only place where $r<\frac12$ is used.
- **Region II.**
  - $dh=dk$, and for fixed $k$, $\lambda\in(\frac{k}{(M+1)t},\frac{k}{(1+\theta)t})$, an interval of length $<\frac{k}{(1+\theta)t}$.
  - On it $1/\lambda<(M+1)t/k$ and $h>\theta k/(M+1)$, with $g$ monotone.
  - Together these give $A_2$.
  - The region is empty if $M=\theta$, which is harmless.
- **Region III.** $h\ge\frac{M}{M+1}k$, so the factor is $(1+\frac1M)^{1+2r}$.
- **Check of the leading term.** For inviscid affine compression $u_0=-ax$, the error terms vanish exactly when $at\le\frac1{M+1}$. At small steps the true growth is $\|\delta_hu(t)\|_2^2=(1-at)^{-1}\|\delta_hu_0\|_2^2\le(1+\frac1M)$ times the data value. That is consistent with, and below, $(1+\frac1M)^{1+2r}$.
- **Symbolic check.** $\theta=\frac12$, $M=1$ gives $A_1=3^{1+2r}/(1-2r)$ and $A_2=2^{4+4r}/3$. The difference between $K_r$ and the claimed value simplifies to $0$ (sympy).
- **Numerical check of $K_r\le15+\frac9{2(1-2r)}$:**

| $r$ | $K_r$ | $15+\frac9{2(1-2r)}$ |
|---|---|---|
| 0.1 | 8.15 | 20.6 |
| 0.3 | 16.41 | 26.3 |
| 0.45 | 53.34 | 60 |
| 0.49 | 234.4 | 240 |

- VALID.

**Theorem A.**
- **(a)** Each error integral is $\le\frac12[u_0]_r^2$ by (G2)–(G3). Then use Prop 8.
- **(b)**
  - For each fixed $k$, both levels $\to\infty$ as $t\to0$.
  - Dominated convergence applies, with majorant $k^{-1-2r}\|\delta_ku_0\|_2^2\in L^1$, which uses $u_0\in H^r$.
  - Then let $M\to\infty$ *after* $t\to0$. The order of limits is correct: $A_2$ depends on $M$, but each error integral vanishes for fixed $M$.
- **(c), $t=0$.**
  - This is the Radon–Riesz argument in the Hilbert space $H^r$.
  - $L^2$ convergence gives convergence of each Fourier mode, including the conserved mean.
  - The tail split gives $\langle u(t_n),u_0\rangle\to\|u_0\|_{H^r}^2$. Together with $\limsup\|u(t_n)\|_{H^r}\le\|u_0\|_{H^r}$, this yields convergence.
  - The only continuity input is Prop 6(c). The bound (96) on $\|u\|_\infty$ is never used, as claimed.
- **(c), $t_0>0$.**
  - Prop 6(b),(d) show that KNS (97) applies to the datum $u(s)\in L^p$ on $J$, so $\sup_J\|u\|_{W^{1,\infty}}<\infty$.
  - Interpolation $\|f\|_{H^r}\le\|f\|_2^{1-r}\|f\|_{H^1}^r$ (Hölder on the Fourier side), plus $L^2$ continuity, finishes the argument.
- VALID.

**Remarks.**
- 10.2: for the sawtooth versus a sine of equal sup-norm, $\sum|k|^{2r}|\hat s(k)|^2=\frac{\zeta(2-2r)}{2\pi^2}$ versus $\frac18$, a ratio of $\frac4{\pi^2}\zeta(2-2r)$. Correct.
- 10.4(a)–(d): plausible but not audited, as labelled. For (a), Lemmas 1–3 and 5 only use translation invariance and P1 for a Lévy operator with a non-negative symmetric kernel. Existence of rough solutions for $\alpha>\frac12$ is the theorem of the KNS Appendix (§7, TeX l. 2307).

## 4. Attacks attempted (all failed)

1. **Supercritical blow-up of $[u(t)]_r$.** I took localized bumps of height $\delta^{r-1/2}$ at scale $\delta$. These have $O(1)$ energy and form shocks at time $\delta^{3/2-r}\ll\delta$, so the dynamics are inviscid at small scales.
   - The resulting N-wave/sawtooth has $[\cdot]_r^2\lesssim\frac{c}{1-2r}$ times the bump's energy. This is consistent with $K_r$, and Theorem 11 controls it uniformly.
   - Numerically, multi-scale bump trains give $\max_t[u]^2/[u_0]^2\le1.30$ (§6).
2. **Dependence on the subsequence, or uniqueness (N170).** Excluded; see §2.
3. **Passage $t_1\to0$ without uniform $C^1$ control.** Only $L^1$ continuity at $0$ of each smooth $U_\psi$ is needed, and KNS-A provides it. Oleinik needs no limit.
4. **Lemma 9 applied to a rough function.** It needs only $\delta_hf\le\sigma$ a.e. at one fixed time. Lemma 7(ii) gives exactly this.
5. **Normalization with $h\in\mathbb R$ versus $h\in\mathbb T$.** Consistent throughout. The quadrature reproduces the Fourier seminorm to $10^{-4}$.
6. **Hidden use of $L^\infty$.** None. Only Lemma 7(i),(ii) and $u\in C([0,\infty);L^2)$ enter §§5–9. KNS (97) enters only for $t_0>0$.
7. **Order of limits in (b).** Correct.
8. **Mean-zero convention.** Lemma 3 removes it. $H^r$ continuity is invariant under $u\mapsto u(\cdot-ct,t)+c$, by continuity of translations in $H^r$.
9. **Is $K_r$'s blow-up as $r\uparrow\frac12$ an artefact?** No; it is needed in order. Sine-to-sawtooth amplification grows like $\frac4{\pi^2}\sum_{k\lesssim A}k^{2r-2}$. The numerics (§6, E3) show this increase. This item is heuristic and numerical.

## 5. Fixes

No fix is required.

**Optional improvements** (these strengthen the result; validity does not depend on them):
1. **Better total bound.** Since $\mu>0$, $g(k,\mu)\le\|(u_0-u_0(\cdot+k))_+\|_2^2$. Each error integral in Thm 11 is therefore $\le\frac12C(u_0)$, not merely $\le\frac12[u_0]_r^2$. Theorem A(a) then improves to $[u(t)]_r^2\le R(u_0)+K_r\,C(u_0)$.
2. **Sharper Region II.** On Region II, $h=k-\lambda t>\frac{\theta k}{1+\theta}$, which beats $\frac{\theta k}{M+1}$. This gives $A_2'=\frac{(M+1)(1+\theta)^{2r}}{\theta^{1+2r}}$. For $\theta=\frac12$, $M=1$, that is $A_2'=4\cdot3^{2r}$ instead of $2^{4+4r}/3$.
3. **Wider identification.** Prop 6(d) and Remark 10.5 could state Reading 2 of §2 explicitly: any solution classical on $(0,T]$ satisfying (95) equals $S(\cdot)u_0$.

**Editorial notes.**
- **Prop 6(d) citation.** Cite l. 526–530 for the $C([\epsilon,T];H^r)$ convergence of the Thm 2.5 proof, which l. 1958–1962 invoke.
- **KNS l. 1904.** It reads "as $t\to\infty$" where $t\to0$ is meant. This is a source typo and is harmless. The l. 1946 typo is already handled correctly.

## 6. Independent numerics

All code is in `/tmp/audit_bc`.

**Solver.** Integrating-factor RK4 (Lawson), which differs from the constructor's ETDRK4. Pseudo-spectral, with 2/3 dealiasing, for $u_t+uu_x+\Lambda u=\nu u_{xx}$.

**Quadrature for $R$ and $C$.** Product integration with the exact $h^{-1-2r}$ singularity. Sub-grid Fourier shifts are used for small $h$, and Hurwitz-zeta periodization handles the tail.

**E0: quadrature.**
- $R+C$ against $c_r\sum|k|^{2r}|\hat f|^2$: relative error $\le1.6\times10^{-4}$. Tested at $n=1024$ and $4096$, $r\in\{0.1,0.3,0.45\}$, on smooth and rough data.
- $[\sin2\pi x]_{0.3}^2$: $13.09183$ against the exact $c_r/2=13.09176$, with $C=R$ as symmetry requires.

**E1: rough, multi-scale and shock-forming data.**
- Grid $n=8192$; times $10^{-4}$ to $0.3$.
- Runs: random-phase data with $r=0.1$ and $r=0.3$ ($\|u_0\|_\infty=10$); bump trains with heights $\propto\delta_j^{r-1/2}/j$ at $r=0.3$ (two seeds) and $r=0.45$ ($\|u_0\|_\infty=30$); $20\sin2\pi x$ at $r=0.45$.
- Results across all runs:

| Check | Result |
|---|---|
| $R/R_0$ | Monotone decreasing; $\le0.966$ at the first time |
| Theorem 11 right side / $C(u(t))$ | $\ge3.13$ for $(\theta,M)=(\frac12,1)$; $\ge1.47$ for $(0.3,4)$ |
| $\max C/C_0$ | 2.51 (sine), 1.73 (bumps, $r=0.45$), 1.29 (bumps, $r=0.3$); the error terms are needed |
| $\max[u]^2/[u_0]^2$ | 1.56, against $K_{0.45}=53.3$ |
| $t\max u_x$ | $\le0.82$ |
| (3.1), 860 $(h,\lambda)$ pairs per time | No violation; maximum ratio LHS/RHS 0.9993 |
| $\lVert u(t)-u_0\rVert_{H^r}^2/\lVert u_0\rVert_{H^r}^2$ | Decreases to 0 as $t\to0$ |

**E2: resolution study.**
- Fixed bump-train data at $r=0.3$, with $n=4096$, $8192$ and $16384$.
- All diagnostics agree to 4 digits across the three grids.
- $\|u(t)-u_0\|^2_{H^r}/\|u_0\|^2_{H^r}=8.2\times10^{-5}$, $7.3\times10^{-4}$, $7.5\times10^{-3}$ at $t=10^{-5}$, $3\times10^{-5}$, $10^{-4}$, which is $\propto t^2$.

**E3: amplification versus $r$.**
- Data $40\sin2\pi x$, $n=16384$, sampled at 61 times.
- $\max_t[u]^2/[u_0]^2$, against $K_r$:

| $r$ | Max amplification | $K_r$ |
|---|---|---|
| 0.1 | 1.00 | 8.2 |
| 0.3 | 1.31 | 16.4 |
| 0.4 | 1.75 | 29.6 |
| 0.45 | 2.14 | 53.3 |
| 0.48 | 2.48 | 121.6 |

- The amplification increases as $r\uparrow\frac12$, as §4 item 9 predicts.

**E4: PDE-free test of Theorem 11's integral manipulations.**
- I defined the extremal admissible function $\Phi_t:=\min\{\Phi_0(h+\lambda t,\lambda),\frac h{\theta\lambda t}\Phi_0(h+\lambda t,(1-\theta)\lambda)\}$, which attains both bounds of (7.1).
- I compared $4\iint\Phi_t h^{-1-2r}$, with the exact periodic tail included, to the right side of Theorem 11.
- Coverage: 5 data sets (sawtooth, reversed sawtooth, steep ramps, sine, rough), $r\in\{0.2,0.45\}$, $t\in\{10^{-3},10^{-2},10^{-1}\}$, and three pairs $(\theta,M)$.
- Worst ratio: $0.754<1$.

**Re-run of `code_A`.** `checks.py 2048 0.02` and `checks2.py 8192 0.004 10 0.45` reproduce every number in constructor §11:
- quadrature 187.43 against 187.54;
- $\max R/R_0=0.978$ and $t\max u_x\le0.74$ (`checks.py`);
- maximum ratio in (3.1) of 0.972, and 0.864 in Lemma 9;
- $t\max u_x\le0.758$ and $C/C_0$ up to 1.484 (`checks2.py`);
- Theorem 11 bound $14$–$51\times C_0$;
- $[u]^2/[u_0]^2\le1.0033$.

As the constructor notes, numerics test the inequalities on resolved solutions only. They are not evidence about the rough-data limit beyond consistency.

## 7. Literature and novelty

**Searches.**
- *A scholarly citation index:* all 201 works citing KNS were retrieved and titles screened; abstracts of the relevant ones were read.
- *arXiv API:* "fractal Burgers"; "entropy solutions" + "fractional Sobolev"; "fractional BV" + "conservation laws"; "conservation laws" + "Sobolev regularity" + entropy; "Burgers" + "fractional Sobolev" + "entropy"; "Oleinik" + "Besov"; "propagation of regularity" + "conservation law"; "dissipative Burgers" + Sobolev; "fractional Burgers" + "initial data" + "Sobolev"; "Burgers" + "Besov" + "entropy solution"; "scalar conservation" + "fractional Sobolev" + "initial data".
- *General web searches (about 15):* KNS Remark 1; $H^s$ continuity for rough data; Galilean $L^1$ comparison; rarefaction/compression splits of Gagliardo seminorms; $W^{s,p}$ ($p>1$) propagation for entropy solutions.

**Findings.**
- **No work answers KNS Remark 1.**
  - The 2010 survey by Kiselev ("Regularity and blow up for active scalars") lists only *uniqueness* for rough data as open (its Problem 2).
  - Later work on critical Burgers concerns critical spaces:
    - $H^{1/2}$: Dong–Du–Li, IUMJ 2009;
    - $\dot B^{1/p}_{p,1}$: Miao–Wu, JDE 2009;
    - critical Besov spaces: Iwabuchi;
    - $L^\infty$/$L^p$ data via De Giorgi methods: Chan–Czubak, AIHP 2010;
    - shocks and entropy solutions: Alibaud–Droniou–Vovelle, JHDE 2007; Alibaud, JEE 2007; Droniou–Gallouët–Vovelle, JEE 2003.
  - None treats $H^r$ with $r<\frac12$.
  - Recent preprints (2025–2026) on fractal or fractional Burgers address other questions: $L^2$ attractors, decay to rarefaction waves, stochastic forcing.
- **Inviscid literature (relevant to the method).**
  - Known results are *smoothing* effects from $L^\infty$ data: Lax–Oleinik BV; $BV^s$ and $W^{s,1/s}$ (Bourdarias–Gisclon–Junca, JHDE 2014; Castelli–Jabin–Junca 2018; Ghoshal–Guelmame–Jana–Junca, NoDEA 2020); $W^{s,1}$.
  - Besov regularity on the $L^1$-approximation scale: DeVore–Lucier.
  - Propagation of $W^{s,1}$ regularity follows trivially from $L^1$ contraction of translates. Combined with $L^\infty$, it bounds $H^r$ only for data in $W^{2r,1}\cap L^\infty$, a strictly smaller class (NOTE §5).
  - The closest methodological relative is the Nessyahu–Tadmor / Tadmor–Tang one-sided interpolation between $L^1$ and Lip$^+$. It is used for error estimates, not for norms of a single solution.
  - I found no $L^2$-based ($H^r$) propagation result for entropy solutions, and no level-set or Galilean-boost argument of the type in Cor 4, Prop 8 and Theorem 11.
  - A web-search summary attributed inviscid $H^s$ ($s<\frac12$) propagation to a set of lecture notes. I checked the notes: they contain no such statement. They discuss the failure of $L^2$ stability of differences, which Theorem A does not claim (Remark 10.6).
- **Verdicts.**
  - Theorem A, Prop 8, Cor 10 as used, Theorem 11: **NEW AS FAR AS WE CAN TELL.**
  - Lemmas 1–5, Prop 6(a)–(c), Lemma 7: **KNOWN** in substance. Positivity is of Córdoba–Córdoba type. $L^1$ contraction and comparison for fractal conservation laws: Droniou–Gallouët–Vovelle, Alibaud. Oleinik is classical. Uniqueness among solutions classical for $t>0$ is already noted in the catalogue for P046-Q3.

## 8. Ledger summary
- **C1, C2, C3, C4: VALID.** Corollary 4 / Lemma 7(i); Lemma 5 / Lemma 7(ii); Proposition 8; Lemma 9 / Corollary 10.
- **C5 (Theorem A): VALID.** No required fixes. Novelty: NEW AS FAR AS WE CAN TELL.
- **C6 (extensions): not audited** (sketch).
- **Open (not claimed):** the line $\mathbb R$, optimality of $K_r$ (§4 item 9 suggests the order $\frac1{1-2r}$ is necessary), and continuity of the data-to-solution map.
