# Paper audit 2: `paper/burgers-continuity/`

Auditor: paper auditor 2 (independent; no other paper audit was read). Date: 6 December 2026.

Audited: `main.tex` (653 lines), `main.pdf` (13 pages), `code/` (6 scripts, 6 outputs), `STATUS.md`.
Compared against: the KNS source `data/src/P046/main.tex` (arXiv:0804.3549), the published version
(Dyn. Partial Differ. Equ. 5 (2008), no. 3, 211–240), and the verification record
`targets/burgers-continuity/AUDIT.md`. All scratch work was done in `/tmp/aud2` with at most two cores.

## Summary

The paper answers the question in Remark 1 after Theorem 5.3 of Kiselev–Nazarov–Shterenberg (KNS).
For real \(u_0\in H^r(\mathbb T)\), \(0<r<\frac12\), the rough solution of KNS Theorem 5.3 lies in
\(C([0,\infty);H^r)\), and \(\sup_t[u(t)]_r^2\le K_r[u_0]_r^2\).

- **Mathematics.** I re-derived every statement and proof line by line and found no gap. The result is
  correct, and so is the corrected Oleinik argument (Lemma 3.5), including how \(\Lambda\) is handled at
  the maximum of \(u_x\). The sharper bound \(\mathcal R(u_0)+K_r\,\mathcal C(u_0)\) is correct, and the
  constants \(A_1,A_2,K_r\) are exact.
- **Reruns.** All six shipped scripts reproduce their shipped outputs. Five are byte-identical;
  `checks_2048.txt` differs only in two printed wall-clock timings.
- **Independent numerics.** I wrote my own solver (integrating-factor RK4, \(\nu=0\), so equation (B)
  itself) and my own \(\mathcal R/\mathcal C\) quadrature. With rough data, in every resolved computation:
  - \(\mathcal R(u(t))\) is non-increasing;
  - the compression part obeys Theorem 7.1;
  - the Oleinik bound and Lemma 4.4(i) / Corollary 6.2 hold;
  - \(\|u(t)-u_0\|_{H^r}\to0\) as \(t\downarrow0\).

  The only violations I saw are discretization artifacts at the Fourier cutoff; they disappear exactly
  on a twice-finer grid. A fully resolved inviscid example (\(u_0=7\sin2\pi x\)) gives
  \([u(t)]_r^2/[u_0]_r^2=1.067\) at \(r=0.49\). This confirms, for (B) itself, the paper's conclusion
  that the constant must exceed 1.
- **Section 10 does not overclaim.** The non-convergence in \(\nu\) near \(r=\frac12\) is stated plainly.
- **Citations.** The Remark 1 quotation is verbatim. Every cited KNS theorem, lemma, section and step
  checks out, and all 15 bibliography entries match the publisher metadata. One citation-precision
  problem remains: the paper uses the arXiv equation numbers of KNS without saying so, and the journal
  version numbers them one higher.
- **Novelty.** I searched the literature, including the 201 works indexed as citing KNS, and found no
  earlier answer to the question.
- **Compilation and writing rule.** The paper compiles cleanly, the metadata are correct, and the
  writing rule is respected.

Three small factual or wording corrections are required (Section 5 below).

## FINAL VERDICT: PASS WITH MINOR REVISIONS

---

## 1. Independent re-derivation of the mathematics

### 1.1 Section 2 (preliminaries)

- **Lemma 2.1.** I derived the formula independently by Parseval, Tonelli and the substitution
  \(s=kh\), using \(\int_{\mathbb R}4\sin^2(\pi s)|s|^{-1-2r}ds\). My closed form
  \(c_r=2\pi(2\pi)^{2r}/(\Gamma(1+2r)\sin\pi r)\) agrees with direct quadrature to \(5\cdot10^{-12}\)
  (relative) at \(r\in\{0.05,0.2,0.33,0.45,0.49\}\).
- **Lemma 2.2 (kernel formula).**
  - On \(e_k\): \(\frac1\pi\int(1-\cos2\pi ky)y^{-2}dy=2\pi|k|\).
  - The extension to \(C^2\) works through the Fejér means.
  - The \(\varepsilon\)-truncation estimate holds.
  - \(\Lambda f\ge0\) at a maximum.
- **Lemma 2.3 (positivity).** The convexity inequality \(\varphi(a)(a-b)\ge\Psi(a)-\Psi(b)\) plus
  translation invariance is correct.
- **Definition 2.4 and Lemma 2.5 (Galilean invariance).** Correct.
- **Lemma 2.6.** It applies KNS Theorem 3.1 to the mean-zero datum \(m-\psi\), passes from the weak
  formulation to \(C^1((0,\infty);C^\infty)\), and uses the Galilean shift \(U_\psi=-v(x-mt,t)+m\).
  Correct.

### 1.2 Section 3 (scalar structure)

- **Lemma 3.1** (\(L^2\) bound). Correct.
- **Lemma 3.2** (\(L^1\)-comparison). Every step checks out:
  - \(\Psi_\varepsilon=\int_0^s\sigma\varphi_\varepsilon'\), with \(0\le\Psi_\varepsilon\le\varepsilon/2\);
  - the integration by parts is legitimate because \(\Psi_\varepsilon(w)\) is Lipschitz;
  - the error is \(\le\frac\varepsilon2\|a_x\|_\infty(t_2-t_1)\).
- **Remark 3.3.** I recomputed every number:
  - \(a(0,0)=\frac32\), \(a(\frac12,0)=-\frac12\), \(w=1\) at both endpoints, so the flux term is \(2\);
  - \(\Lambda w(x,0)=\frac\pi5\sin2\pi x\), so \(\int_0^{1/2}\Lambda w=\frac15\);
  - \(I'(0^+)=\frac95\) and \(I(0)=\frac1{10\pi}\);
  - the boosted quantity is non-increasing.

  See also optional item O3.
- **(3.2) and Corollary 3.4.** The boost \(V(x,t)=u(x+h+\lambda(t_2-t),t)+\lambda\) gives exactly
  \(\Phi_{u(t_1)}(h+\lambda(t_2-t_1),\lambda)\). Correct.

### 1.3 The Oleinik bound (Lemma 3.5): verified

Write \(q=u_x\). By Definition 2.4, \(\partial_x\partial_tu\) is continuous, so by Schwarz's theorem
\(\partial_tq\) exists, equals \(\partial_x\partial_tu\), and is bounded on
\(\mathbb T\times[t_1,t_2]\). Hence \(m(t)=\max_xq\) is Lipschitz.

**The nonlocal term at the maximum.** Fix a point \(t\) where \(m\) is differentiable, and a maximizer
\(x_t\).

- The function \(s\mapsto m(s)-q(x_t,s)\) is \(\ge0\) and vanishes at \(s=t\). Both terms are
  differentiable at \(t\), so its derivative there is \(0\), giving \(m'(t)=q_t(x_t,t)\).
- Since \(x_t\) is an interior maximum on the circle, \(q_x(x_t,t)=0\).
- The function \(q(\cdot,t)\) is \(C^\infty\). So Lemma 2.2 applies to \(f=q(\cdot,t)\): at a maximum,
  the numerator \(f(x_t)-\frac12(f(x_t+y)+f(x_t-y))\) in (2.3) is \(\ge0\), and the integral converges
  absolutely. Hence \(\Lambda q(x_t,t)\ge0\).
- Differentiating (B) gives \(q_t=-uq_x-q^2-\Lambda q\). Therefore \(m'=-m^2-\Lambda q(x_t,t)\le-m^2\)
  almost everywhere.

**The corrected final step.** Fix \(t\) with \(m(t)>0\), and let \(s_0\) be the infimum of the \(s\) for
which \(m>0\) on \([s,t]\).

- On every compact subinterval of \((s_0,t]\), \(m\) is bounded below by a positive constant. So \(1/m\)
  is Lipschitz there, with \((1/m)'=-m'/m^2\ge1\) almost everywhere, which gives
  \(1/m(t)\ge1/m(s)+t-s\).
- Suppose \(s_0>t_1\). If \(m(s_0)\) were positive, continuity would contradict the infimum; if it were
  negative, it would contradict \(m>0\) on \((s_0,t]\). So \(m(s_0)=0\). Then \(1/m(s)\to+\infty\) as
  \(s\downarrow s_0\), while \(1/m(s)\le1/m(t)-(t-s)\) stays bounded. This contradiction gives
  \(s_0=t_1\).
- With \(s_0=t_1\), drop \(1/m(s)>0\) and let \(s\downarrow t_1\) to get \(m(t)\le1/(t-t_1)\).

The argument is complete. It uses only the maximum principle for \(\Lambda\) (Lemma 2.2), as the paper
says. The same holds with \(+\nu u_{xx}\) added, as claimed in Section 10.

The routes from Lemma 3.5 to Lemma 4.1(d), and then to Lemma 4.4(ii), are correct. The latter goes
through \(\Phi_{u^N(t)}(-h,h/t)=0\) and the continuity (3.2).

### 1.4 Section 4 (the solution of KNS Theorem 5.3)

- **Lemma 4.1(a)–(d) and its uniqueness clause.** Correct.
- **Proposition 4.2.**
  - (a) The Cauchy sequence is in the sup-in-time \(L^1\) norm; independence of the approximation
    follows from interlacing.
  - (b) The semigroup property follows from uniqueness in Lemma 4.1.
  - (c) Fatou's lemma.
  - (d) I checked the KNS proof in the source. The subsequence comes from Step II, with the compactness
    argument of the proof of KNS Theorem 2.5. Lemma 5.2 is in Step III. The real-analytic continuation
    for \(t>1\) is handled by comparison at \(t=1\).
  - (e) Fejér means preserve the mean.
  - (f) Restart from \(S(1)u_0\), using KNS display (97) in the arXiv numbering.
- **The convention after Proposition 4.2, Remark 4.3 (uniqueness among solutions that are smooth for
  \(t>0\) and attain \(u_0\) in \(L^1\)), and Lemma 4.4.** Correct.

### 1.5 Sections 5–7

- **Splitting.** The layer-cake identity (5.1) and the splitting (5.3),
  \([f]_r^2=\mathcal R+\mathcal C\), are correct. They use \(\|\tau_{-h}f-f\|_2=\|\tau_hf-f\|_2\).
- **Proposition 5.1.**
  - Levels \(\lambda\ge h/t\) vanish by Lemma 4.4(ii).
  - For \(\lambda<h/t\), the substitution \(k=h-\lambda t>0\) works, and \((k+\lambda t)^{-1-2r}\le k^{-1-2r}\).
  - Monotonicity follows from the semigroup property.

  Remark 5.2 correctly explains why the same computation fails for \(\mathcal C\).
- **Lemma 6.1 (subdivision).** The pointwise inequality
  \(\sum_j(e_j-\mu)_+\le(\sum_je_j-\mu)_+\), for \(e_j\ge0\) and \(\mu\ge0\), is correct, as is the
  bookkeeping of levels.
- **Corollary 6.2.** \(N=\lfloor1+\theta\lambda t/h\rfloor\) gives \((N-1)h\le\theta\lambda t<Nh\) and
  \(\lambda'\ge(1-\theta)\lambda\). The data-side step is \(Nh+\lambda't=h+\lambda t\). Correct.
- **Theorem 7.1.** I redid all three regions.
  - Region I: the bound \(\frac{h}{\theta\lambda t}\cdot\frac{g}{4(1-\theta)\lambda}\); the substitution
    \(k=h+\lambda t\); the constraint \(h\le\theta k/(1+\theta)\); and \(\lambda^{-2}\le(1+\theta)^2t^2k^{-2}\).
    Then \(\int_0^{\theta k/(1+\theta)}h^{-2r}dh\) gives exactly
    \(A_1=(1+\theta)^{1+2r}\theta^{-2r}(1-\theta)^{-1}(1-2r)^{-1}\). This is the only place where
    \(r<\frac12\) is used.
  - Region II: the \(\lambda\)-interval has length \(<k/((1+\theta)t)\); \(1/\lambda<(M+1)t/k\); and
    \(h>\theta k/(M+1)\). This gives exactly \(A_2=(M+1)^{2+2r}/((1+\theta)\theta^{1+2r})\).
  - Region III: \(h\ge\frac M{M+1}k\) gives the factor \((1+\frac1M)^{1+2r}\).
  - The bounds \(E_1,E_2\le\frac12\mathcal C(u_0)\) follow from (7.2) and (7.3).

### 1.6 Section 8: Theorem A, the constants, the sharper bound

- **Constants.** With \(\theta=\frac12\), \(M=1\) I get \(A_1=3^{1+2r}/(1-2r)\) and \(A_2=2^{4+4r}/3\).
  So \(K_r=2^{1+2r}+\frac{A_1+A_2}{2}=2^{1+2r}+\frac{3^{1+2r}}{2(1-2r)}+\frac{2^{3+4r}}{3}\), exactly
  (1.2).
  - My values agree with `code/constants.txt` to all printed digits: \(K_{0.1}=8.1518\),
    \(K_{0.3}=16.4073\), \(K_{0.45}=53.3361\), \(K_{0.49}=234.4301\).
  - \(K_r\le15+\frac9{2(1-2r)}\), and \(K_r\sim\frac9{2(1-2r)}\) as \(r\uparrow\frac12\).
  - \(K_r\ge1\).
- **Sharper bound (new): correct.** From \(\mathcal R(u(t))\le\mathcal R(u_0)\) and
  \(\mathcal C(u(t))\le K_r\mathcal C(u_0)\) we get \([u(t)]_r^2\le\mathcal R(u_0)+K_r\mathcal C(u_0)\)
  for (B). The paper states this correctly for (B) only, in comment (2) and Theorem 8.2(a). For the KNS
  sign, \(\mathcal R(-f)=\mathcal C(f)\) gives \([u(t)]_r^2\le\mathcal C(u_0)+K_r\mathcal R(u_0)\), with
  \(\mathcal R\) and \(\mathcal C\) as in (5.2). This is not stated (optional item O1).
- **Theorem 8.2(b).** The order of limits is right: \(t\to0\) for fixed \(M\), with dominated convergence
  via (7.2) and (7.3), then \(M\to\infty\). Remark 8.3 is correct, including that \(\mathcal C(u_0)=0\)
  only for constant data.
- **Theorem 8.2(c).** Lemma 8.1 (weak convergence plus limsup of norms) applies. The Fourier coefficients
  converge because of \(L^1\) convergence.
- **Theorem 8.2(d).** Restart from \(u(t_0)\in H^1\). Correct.
- **Proof of Theorem A.** It applies KNS Theorem 5.3 with \(p=2\), identifies the solution through
  Proposition 4.2(d), and uses \(u\mapsto-u\). Correct.
- **Optimality of the constant.** Optimizing \(\theta\) and \(M\) in Theorem 7.1 improves \(K_r\) by only
  5–9%: for example \(K_{0.45}\) drops from \(53.34\) to \(50.23\) (at \(\theta\approx0.43\),
  \(M\approx0.60\)), and \(K_{0.1}\) from \(8.15\) to \(7.67\). The statement "not optimized" is fair.

## 2. Numerics

### 2.1 Reruns of the shipped scripts (one core each)

I copied the scripts to `/tmp`; the commands are those documented in the script headers.

| Script | Result |
| --- | --- |
| `constants.py` | byte-identical |
| `counterexample_c.py` | byte-identical |
| `checks.py 2048 0.02` | identical except the two timing strings "(1.6s)"/"(1.7s)" |
| `checks2.py 8192 0.004 10 0.45` | byte-identical |
| `amplification.py 10 8192:0.004 16384:0.002` | byte-identical |
| `amplification.py 40 16384:0.008 32768:0.004` | byte-identical (20.7 min) |

Every number quoted in Section 10 matches these outputs. Specifically:

- the ratios 0.972 and 0.864;
- \(t\max u_x\le0.758\);
- \(\mathcal R\) decreasing;
- \(\mathcal C/\mathcal C_0=1.4841\);
- the Theorem 7.1 bound between \(14.30\) and \(51.18\) times \(\mathcal C_0\);
- the Remark 3.3 values \(1.797018\), \(0.0633\), \(0.0318\) and \(0.0281\);
- the spectral tails \(\le4.5\cdot10^{-11}\);
- all 24 entries of Table 1.

### 2.2 Independent solver and diagnostics (my own code)

- **Solver.** Fourier pseudo-spectral for \(u_t+(u^2/2)_x+\Lambda u=\nu u_{xx}\) with \(\nu=0\), that is,
  equation (B) itself. It uses 2/3 dealiasing, an integrating-factor (Lawson) RK4 step, and an adaptive
  advective CFL step. It agrees with the shipped ETDRK4 solver to about \(10^{-12}\) on smooth data.
- **Seminorm.** Computed on the Fourier side with my independently derived \(c_r\).
- **\(\mathcal R\) and \(\mathcal C\).** Computed from the tables \(F_\mp(h)=\|(f-\tau_{\pm h}f)_+\|_2^2\)
  by a product trapezoid rule that integrates the singular weight \(h^{-1-2r}\) exactly. The singular
  part is handled through \(G=F/h^2\), and the periodization through Hurwitz zeta. The check
  \(\mathcal R+\mathcal C=[f]_r^2\) holds to a relative error \(\le2\cdot10^{-4}\) for truncated
  discontinuous data at \(n=16384\), and \(\le1.2\cdot10^{-3}\) for the unbounded power data at
  \(r=0.24\).
- **Theorem 7.1 right-hand side.** Computed from \(g(k,\mu)\) at the exact levels of (7.3), for
  \(\theta=\frac12\) and \(M\in\{1,8\}\).

### 2.3 Rough data, \(\nu=0\), \(n=16384\)

Setup:

- All data are truncated at \(|k|<n/3\), so they are trigonometric polynomials and every inequality
  tested is a theorem for them.
- There are 21 sampling times, log-spaced in \([10^{-5},1]\).
- The tested \(r\) are \(0.1, 0.3, 0.45, 0.49\), except: power data \(0.05, 0.1, 0.2, 0.24\);
  `randr45` \(0.1, 0.3, 0.44\).

The data:

- `square`: \(2\,\mathrm{sgn}\sin2\pi x\).
- `saw`: \(4(\frac12-\{x\})\), a compressive ramp plus a rarefaction jump.
- `rsaw`: \(4(\{x\}-\frac12)\), a rarefaction ramp plus a compressive jump.
- `power`: \(|2\sin\pi x|^{-1/4}\), which is unbounded and lies in \(H^r\) iff \(r<\frac14\).
- `randk1` and `randr45`: random phases with \(|\hat u_0(k)|=k^{-1}\) and \(k^{-0.95}\). The second lies
  in \(H^r\) iff \(r<0.45\).

| data | max over t, r of \([u]^2/[u_0]^2\) | \(\mathcal R\) non-increasing | max \(\mathcal C\)/RHS(7.1), \(M=1\) | max \([u]^2/(\mathcal R_0+K_r\mathcal C_0)\) | max \(t\max u_x\) | worst ratio L.4.4(i) | worst ratio C.6.2 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| square | 0.9989 | yes | 0.435 | 0.218 | 0.695 | 0.9997 | 0.073 |
| square, \(n=4096\), 2× quadrature | 0.9992 | yes | 0.435 | 0.218 | 0.736 | 0.9998 | 0.074 |
| saw | 0.9983 | yes | 0.435 | 0.260 | 0.633 | 0.9996 | 0.017 |
| rsaw | 0.9987 | see 2.4 | 0.434 | 0.188 | 0.242 | 1.039 (see 2.4) | 0.075 |
| power | 0.9892 | yes | 0.461 | 0.245 | 0.891 | see 2.4 | 0.050 |
| randk1 | 0.9985 | yes | 0.435 | 0.223 | 0.493 | 0.9997 | 0.031 |
| randr45 | 0.9977 | yes | 0.434 | 0.223 | 0.502 | 0.9996 | 0.032 |

With \(M=8\) (and \(t\le0.02\)), \(\mathcal C/\mathrm{RHS}\le0.87\) in all runs. The largest ratios in
the table occur at the first sampling time, where the leading factors \((1+\frac1M)^{1+2r}\) dominate.

**A case where \(\mathcal C\) grows.** I tested Theorem 7.1 on \(u_0=7\sin2\pi x\) (\(\nu=0\),
\(n=16384\)). At \(t/t_s=1.31\), where the computation is resolved (Section 2.5):

| \(r\) | \(\mathcal C/\mathcal C_0\) | RHS(7.1)\(/\mathcal C_0\) (\(\theta=\frac12\), \(M=1\)) | \(\mathcal R/\mathcal R_0\) |
| --- | --- | --- | --- |
| 0.45 | 1.513 | 45.1 | 0.474 |
| 0.49 | 1.672 | 203.6 | 0.463 |

So the bound holds where the compression part genuinely increases, and it is far from sharp, as the
paper says.

**Continuity at \(t=0\).** The relative distance \(d(t)=\|u(t)-u_0\|_{H^r}/\|u_0\|_{H^r}\) decreases
monotonically as \(t\downarrow10^{-5}\) in every run.

- At \(t=10^{-5}\), \(d\) ranges from \(3.6\cdot10^{-3}\) (square, \(n=4096\), \(r=0.1\)) to \(0.14\)
  (`randr45`, \(r=0.44\)).
- For jump data the rate is consistent with the scaling prediction \(d\approx ct^{1/2-r}\). For the
  square wave at \(r=0.1\), \(d(10^{-2})/d(10^{-3})=2.56\), against \(10^{0.4}=2.51\).
- At a fixed small \(t\), \(d\) grows with the resolution. For the square wave at \(r=0.49\) and
  \(t=10^{-5}\), \(d=0.029\) at \(n=4096\) and \(0.094\) at \(n=16384\). This is expected: the truncated
  data converge in \(H^r\) to a discontinuous function, for which the approach to \(u_0\) is slow when
  \(r\) is close to \(\frac12\).

The numerics are consistent with continuity at \(t=0\) for each datum. They cannot, and the theorem does
not claim to, show a modulus uniform over bounded sets of \(H^r\).

### 2.4 Discretization artifacts at the cutoff (not a problem of the paper)

Two runs show small violations, at \(t\le3\cdot10^{-5}\), of inequalities that are theorems for these
smooth data:

- **`rsaw`.** \(\mathcal R\) increases by up to 0.35% (\(r=0.45\)) and 0.9% (\(r=0.49\)), and Lemma
  4.4(i) has ratio \(1.039\).
- **`power`.** One sample of Lemma 4.4(i) has a right-hand side \(<10^{-13}\) and a left-hand side
  \(>10^{-11}\).

Both data sets have \(O(1)\) energy at the dealiasing cutoff, where the Fourier–Galerkin system has no
comparison principle (Gibbs oscillations at the grid scale). To confirm this, I kept the data fixed
(truncated at \(|k|<1365\)) and doubled only the grid:

| data | \(n=4096\) | \(n=8192\) |
| --- | --- | --- |
| rsaw | Lemma 4.4(i) ratio 1.0367, largest absolute excess \(4.3\cdot10^{-5}\), \(\mathcal R\) rises by 0.3% | worst ratio 0.9997, excess exactly 0, \(\mathcal R\) strictly decreasing |
| power | largest excess \(4.6\cdot10^{-5}\) (\(3.96\cdot10^{-4}\) against \(3.50\cdot10^{-4}\)) | no violation |

These are artifacts of under-resolution, not counterexamples. The shipped experiments use moderately
smooth data and \(\nu>0\), so they do not meet this effect.

### 2.5 Growth of the seminorm for (B) itself (\(\nu=0\))

For \(u_0=A\sin2\pi x\), \(\nu=0\), I found no growth for \(A\le6\): the maximum over time is attained at
\(t=0\) for all \(r\le0.49\). The front steepens very fast with \(A\): \(\max|u_x|\) is about 18, 63,
272, 1300 and 6000 for \(A=2,\dots,6\). So \(\nu=0\) is resolvable only for moderate \(A\).

For \(A=7\) I compared \(n=16384\) with \(n=32768\). Each cell gives the \(n=32768\) value; where the two
grids differ, the \(n=16384\) value is in parentheses.

| \(t/t_s\) | spectral tail | \(t\max u_x\) | \(r=0.45\) | \(r=0.48\) | \(r=0.49\) |
| --- | --- | --- | --- | --- | --- |
| 1.21 | \(\le7\cdot10^{-17}\) | 0.502 | 0.955768 | 0.994326 | 1.008203 |
| 1.31 | \(1.1\cdot10^{-10}\) (\(6\cdot10^{-8}\)) | 0.517 (0.518) | 0.992980 | 1.047136 | 1.067024 |
| 1.41 | \(9.6\cdot10^{-7}\) (\(1.7\cdot10^{-5}\)) | 0.559 (0.880) | 1.023094 | 1.094574 | 1.121348 |
| 1.50 | \(8.6\cdot10^{-6}\) | 0.818 | 1.027857 | 1.111142 | 1.142689 |

Over all sampling times the two grids differ by at most \(6.1\cdot10^{-6}\) in these ratios. So
\([u(t)]_r>[u_0]_r\) for (B) itself, in a fully resolved computation (\(t/t_s\le1.31\): tail
about \(10^{-10}\) on the finer grid, Oleinik satisfied). The constant in (1.2) must therefore exceed 1 for the equation of
Theorem A, not only for its viscous regularization. This supports, more directly, the paper's statement
in comment (2) and Section 10.

### 2.6 Does Section 10 overclaim?

No.

- The section says that nothing in it is used in the proofs.
- It correctly notes that with \(\nu>0\) every tested inequality is still a theorem (the maximum
  principle and positivity hold for \(-\nu\partial_{xx}\)).
- It states that the values for \(r\) close to \(\frac12\) are not converged in \(\nu\), and that
  \(\nu=0\) is the equation (B).
- It draws only the qualitative conclusion that some constant larger than 1 is needed, and declines to
  infer the \(r\)-dependence.

Two refinements are optional (O5): the wording about \(r\le0.3\), and the remark that for \(A=10\) and
\(A=40\) the inviscid fronts are far steeper than the viscous ones.

## 3. Citations, quotation, attributions, novelty

### 3.1 Quotation

- **Remark 1.** The quoted remark is verbatim. I compared it with `data/src/P046/main.tex` (lines
  2059–2063, which follow `\end{theorem}` of `thmrough` = Theorem 5.3) and with the journal version,
  whose wording is identical.
- **Theorem 5.3.** The quoted theorem matches the arXiv source, including the tags (79), (95), (96),
  (97) and "\(F\) is defined in (85)".
- **Numbering problem (required item R2).** In the published version the numbers are (80), (96), (97),
  (98) and (86), and the remark is on p. 237. The paper says "p. 31 of the arXiv version" but nowhere
  says that its equation numbers are arXiv numbers. The bibliography lists the journal first. The paper
  also refers to "(96)" and "(97)" of KNS in comment (3) and in Proposition 4.2(d),(f).

### 3.2 Other references to KNS

All of these are correct in both versions:

- Theorems 1.1, 2.5, 3.1, 3.2 and 5.3; Lemmas 5.1 and 5.2;
- "Remark 1 after Theorem 1.2" (the classical sense for \(t>0\)); "Section 5, Remark 2" (uniqueness);
- "Step II" of the proof of Theorem 5.3; Section 6 (\(s=\frac32-2\alpha\), in particular \(H^{1/2}\));
- the mean-zero and real-data conventions.

The theorem and lemma numbering is the same in both versions.

### 3.3 Bibliography

All 15 entries were checked against the publisher metadata (journal, volume, issue, pages, year) and are
correct: AA10, AAO20, Ali07, BO13, BFW98, CC03, CC04, DDL09 (807–822), DGV03, KT05, KNS08, Kru70, MW09,
Ole57, Res95.

### 3.4 Attributions

- **Positivity** (Córdoba–Córdoba, Resnick, KNS Lemma 5.1) and **\(L^1\)-contraction** (Kružkov;
  Droniou–Gallouët–Vovelle; Alibaud): appropriate.
- **Non-uniqueness** of weak solutions for order \(<1\) (Alibaud–Andreianov), and **entropy solutions**
  (Alibaud): accurate.
- **Oleinik bound.** "Classical for inviscid Burgers [Ol]; the proof uses only the maximum principle" is
  fair. For fractional dissipation the same one-sided bound appears in the literature with the same
  maximum-principle proof:
  - Karch–Miao–Xu, SIAM J. Math. Anal. 39 (2008), 1536–1549: \(\|u_x(t)\|_\infty\le1/t\) for
    non-decreasing data, order in \((1,2)\), on \(\mathbb R\);
  - Phan–Stefanov, arXiv:2610.42125 (2026): \(u_x\le1/t\) for order in \((1,2)\) on \(\mathbb R\).

  Citing them is optional (O4). The paper does not claim the Oleinik bound as new.

### 3.5 Novelty

I searched the web and the list of 201 works indexed as citing KNS (arXiv:0804.3549), with targeted
keyword filters. Nothing I found answers Remark 1:

- critical-space results (Miao–Wu; Dong–Du–Li);
- \(L^2\)-data regularity on \(\mathbb R^N\) (Chan–Czubak 2010);
- entropy and kinetic theory (Alibaud; Alibaud–Andreianov–Ouédraogo);
- decay toward rarefaction waves (Karch–Miao–Xu; Phan–Stefanov);
- Lévy-conservation-law papers.

None of them treats \(H^r\)-continuity below the critical index. I found no earlier occurrence of the
\(\mathcal R/\mathcal C\) splitting combined with the Galilean comparison, or of the subdivision
inequality. The hedged novelty claim ("as far as we can tell") is appropriate.

### 3.6 Other factual statements

- **Abstract.** "The proof uses no energy estimate" is inaccurate. Lemma 3.1 is the \(L^2\) energy
  estimate, and it is used in Lemma 4.1(b), Proposition 4.2(a),(c) and Theorem 8.2(c). It could be
  avoided (\(L^1\)-contraction against the zero solution, and Proposition 4.2(f)), but as written it is
  used. Required item R1.
- **Section 9.2(3).** It says the question is of interest for \(0<r\le\frac32-2\alpha\). But KNS
  Section 6 (Theorem `subcriticalnew`: \(\alpha>\frac12\), \(s\ge\frac32-2\alpha\), solution in
  \(C([0,\infty),H^s)\)) already covers \(r=\frac32-2\alpha\). Required item R3.

## 4. Compilation, metadata, writing rule

- **Compilation.** I compiled in `/tmp/aud2/tex` with three `pdflatex` passes. There were no errors and
  no undefined-reference or overfull warnings, and the output has 13 pages. The text of the fresh PDF is
  identical to that of the shipped `main.pdf`.
- **Metadata** of the shipped PDF:
  - Title: "On a question of Kiselev, Nazarov and Shterenberg: continuity in H^r, 0<r<1/2, for the
    critical fractal Burgers equation";
  - Author: "Curated by Paata Ivanisvili";
  - Creator and Producer: empty.
- **Author line.** It reads exactly "Curated by Paata Ivanisvili" (via `\NoCaseChange`) on page 1 and in
  the running head. There is no affiliation, e-mail or address.
- **Writing rule.** I searched `main.tex`, the PDF text, `STATUS.md` and `code/` for company, lab and
  model names. The only hit is the single acknowledgment line prescribed by `targets/ROLES.md`, in its
  exact form, at line 603 of `main.tex` (end of the paper). "University of Chicago" occurs only in the
  Resnick thesis citation.
- **Hygiene.** All files in `code/` are under 5 KB.

## 5. Required changes

**R1 (abstract, line 39).** Replace "The proof uses no energy estimate." with:

> The proof uses no energy estimate in $H^r$.

Alternatively, delete the sentence. Lemma 3.1, an \(L^2\) energy estimate, is used in Lemma 4.1(b),
Proposition 4.2(a),(c) and Theorem 8.2(c).

**R2 (KNS numbering, lines 50 and 64).**

At line 50, replace "which is equation (79) of \cite{KNS}, and the main result of that section reads as
follows." with:

> which is equation (79) of the arXiv version of \cite{KNS}, and the main result of that section reads as follows. (Equation numbers of \cite{KNS} in this paper are those of the arXiv version; in the journal version each of them is larger by one, so that the equation is (80) and the displays below are (96)--(98) there, with $F$ defined in (86).)

At line 64, replace "(p.~31 of the arXiv version)" with:

> (p.~31 of the arXiv version, p.~237 of the journal version)

**R3 (Section 9.2(3), line 571).** Replace "continuity in $H^s$ for $s>\frac32-2\alpha$ follows from
\cite[Theorem~1.1]{KNS}, so the question is of interest for $\frac12<\alpha<\frac34$ and
$0<r\le\frac32-2\alpha$." with:

> continuity in $H^s$ for $s\ge\frac32-2\alpha$ follows from \cite[Theorem~1.1 and Section~6]{KNS}, so the question is of interest for $\frac12<\alpha<\frac34$ and $0<r<\frac32-2\alpha$.

## 6. Optional suggestions

**O1 (the KNS-sign sharper bound).** After comment (2), or after the proof of Theorem A, add:

> For the solution $u$ of \eqref{eq:kns} itself, since $\RR(-f)=\CC(f)$, this reads $[u(t)]_r^2\le\CC(u_0)+K_r\RR(u_0)$.

**O2 (Theorem A for data with non-zero mean).** In Theorem A, replace "let $u$ be the solution of
\eqref{eq:kns} given by Theorem~5.3 of \cite{KNS}" with:

> let $u$ be the solution of \eqref{eq:kns} with datum $u_0$ (for data of mean zero, the solution given by Theorem~5.3 of \cite{KNS}; in general, in the sense of the convention after Proposition~\ref{prop:S})

**O3 (Remark 3.3).** \(u_0\) has mean 1, while KNS Theorem 3.1 is stated for mean-zero data. Write:

> By Lemma~\ref{lem:smooth} and its proof (\cite[Theorem~3.1]{KNS} with $s=3$ and its uniqueness part, after the Galilean reduction to mean zero), $u,v\in C([0,\infty);H^3)$

**O4 (Oleinik bound for fractional dissipation).** Possibly add after Lemma 3.5:

> for fractional dissipation of order in $(1,2)$ on $\R$ see also [Karch–Miao–Xu, SIAM J. Math. Anal. 39 (2008), 1536–1549] (non-decreasing data) and [Phan–Stefanov, arXiv:2610.42125].

**O5 (Section 10).**

- Write "Halving $\nu$ changes the tabulated maxima by less than $0.02$ for $r\le0.3$". At fixed sampling
  times the change at \(A=40\), \(r=0.3\) reaches \(0.0216\). An extrapolation with the front-width
  scaling \(\nu^{1-2r}\) suggests that the \(A=40\), \(r=0.3\) value may still rise by a few hundredths
  as \(\nu\to0\).
- Possibly add: "For $\nu=0$ the fronts for $A\in\{10,40\}$ are much steeper than the viscous ones and
  are not resolved on these grids."
- Possibly report a resolved \(\nu=0\) example. With \(u_0=7\sin2\pi x\) the ratio is \(1.067\) at
  \(r=0.49\) (\(t=1.31t_s\), spectral tail about \(10^{-10}\)) and \(1.023\) at \(r=0.45\) (\(t=1.41t_s\)). This shows
  directly that a constant larger than 1 is needed for (B).

**O6 (constant).** Optimizing \(\theta\) and \(M\) in Theorem 7.1 lowers \(K_r\) by only 5–9%. The
verification record reports a different, smaller constant with leading term \(\frac{8}{3(1-2r)}\). It
could be mentioned if that argument is included.

**O7 (slow convergence near \(r=\frac12\)).** A sentence in Section 9 could note that for jump data the
convergence is slow when \(r\) is near \(\frac12\), since scaling suggests
\(\|u(t)-u_0\|_{H^r}\approx ct^{1/2-r}\). So continuity at \(t=0\) cannot hold with a modulus that is
uniform on bounded subsets of \(H^r\). This is consistent with the paper's "data-to-solution map"
paragraph.

## Re-review

This section re-reviews the revised `main.tex` (md5 `788ff474…`, 662 lines) and `main.pdf` (md5 `aa975bd7…`, 14 pages),
together with `REVISIONS.md` and `code/`. I did not read the other paper audit. The audited version is the one at commit
`7a6ea48` (md5 `3a6eda54…`). The diff against it has 20 changed lines, plus the new line 1 and the new bibliography entry
(lines 626–628). This is exactly the list in `REVISIONS.md`. No proof was changed.

### FINAL VERDICT (re-review): PASS

All three required changes are made correctly. I found no new errors in the changed passages. That includes the example
for every \(c\ne0\) in Remark 3.3, which I checked analytically and numerically, and the revised Section 10. The fresh
build is clean and the metadata are right. The changed scripts reproduce their outputs byte for byte. One rounding nit in
Section 10 is listed in R.6; it is optional.

### R.1 The three required changes

- **R1 (abstract), l. 40:** "The proof uses no energy estimate in \(H^r\)." Done.
- **R2 (numbering of [KNS]):**
  - l. 47 states that equation and page numbers refer to arXiv:0804.3549v1, and that (79), (85) and (95)–(97) are
    (80), (86) and (96)–(98) in the journal version.
  - l. 65 gives "p. 31 of arXiv:0804.3549v1; p. 237 of the journal version".
  - Checks:
    - The arXiv listing has a single version (v1).
    - In the journal text, the equation of Section 5 is (80) and \(F\) is defined in (86).
    - The three displays of Theorem 5.3 are (96)–(98), in the same order as (95)–(97) of the arXiv source:
      \(L^p\)-convergence, the \(L^\infty\) bound, the \(W^1_\infty\) bound.
    - Remark 1 is on p. 237, with the quoted wording.
    - Theorems 1.1, 2.5, 3.1, 3.2, 5.3, 6.1 and 6.2 and Lemmas 5.1 and 5.2 have the same numbers and content in both
      versions.
  - Done.
- **R3 (§9.2(3)), l. 576:** "continuity in \(H^s\) for \(s\ge\frac32-2\alpha\) follows from [KNS, Theorems 1.1 and 6.1], so
  the question is of interest for \(\frac12<\alpha<\frac34\) and \(0<r<\frac32-2\alpha\)." Done.
  - In the KNS source, theorems, lemmas and remarks share one counter, numbered within sections.
  - The first numbered environment of Section 6 is the theorem for \(\alpha>\frac12\), \(s\ge\frac32-2\alpha\), \(s\ge0\)
    (a global solution in \(C([0,\infty),H^s))\), so it is Theorem 6.1; the journal text confirms this.
  - Theorem 1.1 covers \(s>\frac32-2\alpha\).
  - The same check identifies Theorem 6.2 as the case \(\alpha=\frac12\), \(s\ge\frac12\). It is now cited at l. 47, 86 and
    569 instead of "Section 6".

### R.2 Remark 3.3: comparison with a constant \(c\ne0\)

The new text (l. 264–268) takes \(v_0=\operatorname{sgn}(c)\cos2\pi x\), \(u_0=c+v_0+\frac{|c|}{10}\sin2\pi x\),
\(w=u-v\) and \(I(t)=\int(w(t)-c)_+\).

*Analytic check.*
- \(w(\cdot,0)-c=\frac{|c|}{10}\sin2\pi x\) is positive exactly on \((0,\frac12)\).
- \(a(\cdot,0)=\frac c2+v_0+\frac{|c|}{20}\sin2\pi x\), so \(a(0,0)=\frac c2+\operatorname{sgn}c\) and
  \(a(\frac12,0)=\frac c2-\operatorname{sgn}c\). Also \(w(0,0)=w(\frac12,0)=c\).
- Since \(w_t=-(aw)_x-\Lambda w\), the flux term is
  \(-[aw]_0^{1/2}=-c(\frac c2-\operatorname{sgn}c)+c(\frac c2+\operatorname{sgn}c)=2|c|\).
- \(\int_0^{1/2}\Lambda w(x,0)\,dx=\frac{|c|}{10}\cdot2\pi\cdot\frac1\pi=\frac{|c|}5\). Hence \(I'(0^+)=\frac95|c|>0\).
- The regularity argument of the case \(c=1\) (trigonometric data, Galilean reduction to mean zero) applies unchanged.
- Consistency check: for \(c<0\) the example is the image of the example for \(|c|\) under \(u\mapsto-u(-x)\), which
  preserves (B). Under this map \(I\) becomes \(\int(w-c)_-\), and this equals \(\int(w-c)_+\) because \(\int(w-c)=0\)
  (means are preserved). So both signs give the same \(I(t)\).
- The sentence at l. 99 ("for every \(c\ne0\) it fails for some smooth solutions") is therefore proved.

*Numerical check.* I used my own IF-RK4 code with \(\nu=0\), \(n=1024\) and \(dt\le10^{-5}\).
- "Exact" is \(\int_0^{1/2}w_t(x,0)\,dx\), computed from the equation at \(t=0\) by Fourier integration.
- \(D(t)=(I(t)-I(0))/t\), and "extrap." is the Richardson value \(2D(10^{-4})-D(2\cdot10^{-4})\).
- \(J(t)=\int(u(x,t)-v(x-ct,t)-c)_+\,dx\) was sampled at 51 times in \([0,0.5]\).

| \(c\) | \(\frac95\lvert c\rvert\) | exact | \(D(10^{-4})\) | extrap. | largest increment of \(J\) | \(\max_tI(t)/I(0)\) |
|---|---|---|---|---|---|---|
| \(\pm3\) | 5.4 | 5.400000 | 5.396432 | 5.400031 | \(-2.5\cdot10^{-4}\) | 3.22 |
| \(\pm1\) | 1.8 | 1.800000 | 1.798809 | 1.800003 | \(-8.5\cdot10^{-5}\) | 3.86 |
| \(\pm0.25\) | 0.45 | 0.450000 | 0.449702 | 0.450001 | \(-2.1\cdot10^{-5}\) | 3.99 |
| \(\pm0.02\) | 0.036 | 0.036000 | 0.035976 | 0.036000 | \(-1.7\cdot10^{-6}\) | 4.00 |

- The values for \(c\) and \(-c\) agree to all printed digits, as the symmetry predicts.
- \(I\) increases for a while: its maximum, near \(t\approx0.1\), is 3 to 4 times \(I(0)\).
- The boosted quantity \(J\) decreases between every pair of consecutive sample times, as Lemmas 2.5 and 3.2 require.
- Spectral tails are below \(3\cdot10^{-16}\).

### R.3 Section 10 and Table 1

- l. 584 now says that nothing in Section 10 is used in the proofs and that the experiments are evidence only.
- l. 590 and the caption say that the values for \(r\ge0.4\) are not converged in \(\nu\) and should not be read as values
  for (B).
- The sampling times "\(t=0\) and \(t=kt_s/8\), \(1\le k\le48\)" are those of `amplification.py`
  (`ts*linspace(0.125, 6, 48)`).
- The quoted effect of halving \(\nu\) and doubling \(n\) agrees with Table 1:
  - at most 0.0195 for \(r\le0.3\);
  - at most 0.0635, 0.1178 and 0.1679 for \(r=0.4\), 0.45 and 0.48 (all for \(A=40\)). The text rounds 0.0635 down to
    "up to 0.06" (R.6).
- The added caveat for \(r\le0.3\) ("a further increase of a few hundredths as \(\nu\to0\)") is the one I asked for in O5.

*\(\nu=0\), \(A=10\) (l. 590).*
- The shipped `inviscid_A10.txt` (grids 8192 and 16384) gives, at \(t=1.15t_s\), the ratios 1.13028 (\(r=0.45\)) and
  1.18295 (\(r=0.48\)), with a grid difference of \(3.7\cdot10^{-12}\). From \(1.20t_s\) on, \(t\max u_x\) ranges from 1.41
  to 460, above the Oleinik bound 1.
- My own code on finer grids (16384 and 32768) gives the same ratios at \(1.15t_s\) to all printed digits. There the grid
  difference is \(7\cdot10^{-13}\) and the spectral tail on 32768 points is \(2\cdot10^{-15}\). So "still resolved at
  \(t=1.15t_s\)" and the two quoted values are right.
- At \(1.20t_s\) my 32768-point run satisfies the Oleinik bound (\(t\max u_x=0.68\), tail \(8\cdot10^{-6}\)), and the
  16384-point run does not (1.41). This confirms that the violation on the paper's grids comes from resolution, which is
  how l. 590 describes it.

*\(\nu=0\), \(A=7\).*
- `inviscid_A7.txt` and my independent run on the same grids agree to all printed digits at \(t=1.3t_s\):
  - tails \(1.97\cdot10^{-8}\) and \(1.2\cdot10^{-11}\), below the stated \(2\cdot10^{-8}\);
  - grid difference \(1.5\cdot10^{-12}\) in the shipped file and \(5.8\cdot10^{-13}\) in mine;
  - \(t\max u_x=0.516\);
  - ratios 1.04142 (\(r=0.48\)) and 1.06060 (\(r=0.49\)).
- This is consistent with my earlier value 1.067 at \(r=0.49\), \(t=1.31t_s\) (§2.5).
- Comment (2) of §1 ("including resolved computations without viscosity") is supported.
- The conclusion of §10 (a constant larger than 1 is needed, also for \(\nu=0\), "but not how the optimal constant depends
  on \(r\)") does not overclaim.

### R.4 Other changed passages

- **l. 1:** `\pdfsuppressptexinfo=-1`. The PDF has no `PTEX` keys (`pdfinfo` reports Custom Metadata "no").
- **l. 74** (Theorem A for data of non-zero mean, my O2): correct. The convention after Proposition 4.2 exists (l. 349).
- **l. 84 and l. 559** (sharper bound for (1.1), my O1): correct. \(\RR(-f)=\CC(f)\) and \(\CC(-f)=\RR(f)\) follow at once
  from the definitions (5.2), so the solution of (1.1) satisfies \([u(t)]_r^2\le\CC(u_0)+K_r\RR(u_0)\).
- **l. 86:**
  - [KNS, Theorem 6.2] for \(s=\frac12\) is correct.
  - The new reference [ChCz] matches Crossref: Ann. Inst. H. Poincaré Anal. Non Linéaire 27 (2010), no. 2, 471–501,
    doi:10.1016/j.anihpc.2009.11.008.
- **l. 99:** the softened sentence is now proved by Remark 3.3 (R.2).
- **l. 121 and l. 300** ([AA, Proposition 3.1]):
  - I checked arXiv:0907.3695v3, which is the cited paper.
  - Proposition 3.1 ("Oleĭnik's inequality") states \(\partial_xu(t)\le1/t\) in \(\mathcal D'(\mathbb R)\) for the entropy
    solution with \(u_0\in L^\infty(\mathbb R)\), for the dissipation with symbol \(|\xi|^\lambda\), \(\lambda\in(0,1)\).
  - The proof regularizes with \(-\varepsilon\partial_{xx}\) and applies a maximum argument with a barrier.
  - The paper's description ("bounded data", "\((-\partial_{xx})^{\lambda/2}\), \(0<\lambda<1\)", "viscous regularization")
    is accurate, and it does not claim the critical case.
  - The added pointer to [AAO] is appropriate.
- **l. 260** (my O3): the Galilean reduction is now mentioned. Correct.
- **l. 342** (Proposition 4.2(d), times \(t>1\)): correct. The quotation "it is sufficient to work with \(t\le1\)" is in
  Step II of the proof of KNS Theorem 5.3, in both versions. The continuation is unique by Lemma 3.2.
- **l. 569** (constant):
  - I minimized \((1+\frac1M)^{1+2r}+\frac{A_1+A_2}2\) over \(0<\theta<1\), \(M\ge\theta\), which is the range Theorem 7.1
    allows. I used a grid search followed by Nelder–Mead.
  - This reproduces `constants.txt` to all printed digits, minimizers included.
  - The ratio to \(K_r\) is 0.940, 0.936, 0.938, 0.945 and 0.942 at \(r=0.1\), 0.2, 0.3, 0.4 and 0.45 ("about
    \(0.94K_r\)"). At \(r=0.49999\) it is 0.8889, with \(\theta\to\frac13\).
  - The limit \(\frac89\) is right. The derivative of \((1+\theta)^2/(\theta(1-\theta))\) has the sign of \(3\theta-1\),
    the value is 8 at \(\theta=\frac13\) and 9 at \(\theta=\frac12\), and the other terms stay bounded while the region I
    term grows like \((1-2r)^{-1}\).
  - The sentence on KNS Theorem 6.2 is accurate.
- **l. 576 and l. 580** (my O7, applied in part): correct. Leaving out the heuristic rate \(t^{1/2-r}\) is reasonable,
  since it is not proved.
- **My O4 was not applied.** This is acceptable. [AA, Proposition 3.1] is the better reference, and my O4 itself noted
  that Karch–Miao–Xu treat non-decreasing data.

### R.5 Compilation, metadata, writing rule, reruns

- **Fresh build** in `/tmp`, three pdflatex passes:
  - no warnings, no overfull or underfull boxes, no undefined references;
  - 14 pages;
  - Title correct, Author "Curated by Paata Ivanisvili", empty Creator and Producer;
  - `pdftotext` output identical to that of the shipped `main.pdf`, with no "??". The two binaries differ only in 64
    bytes (dates and document ID).
- **Writing rule:** the only company names are in the acknowledgment line (l. 608), which is still the last line before
  the bibliography. `main.tex`, the PDF text, `REVISIONS.md`, `STATUS.md`, `code/` and this report are otherwise clean.
- **Reruns** of the changed scripts, in `/tmp`, one core each:
  - `inviscid.py` (default \(A=7\), and with arguments `10 8192 16384`) and `constants.py`;
  - all three outputs are byte-identical to the shipped `inviscid_A7.txt`, `inviscid_A10.txt` and `constants.txt`;
  - the other scripts are unchanged since the first audit (`git diff`), and their reruns are reported in §2.1.

### R.6 Optional nit (not required)

- **l. 590, "by up to 0.06, 0.12 and 0.17":** the largest change at \(r=0.4\) is 0.0635 (\(A=40\)). "About 0.06, 0.12 and
  0.17", or "up to 0.064, 0.118 and 0.168", would be exact.
