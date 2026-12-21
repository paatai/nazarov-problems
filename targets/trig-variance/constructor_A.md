# trig-variance (N094, trigonometric ensemble on $\mathbb T^m$) — Constructor A

**STATUS: PROVED** — for random trigonometric polynomials on $\mathbb T^m$, every $m\ge2$ and every $L\ge1$:
$\operatorname{Var}N(f_L)\le C_m\,L^m(1+\log L)^m$ for the NS16 ensemble (cube cutoff $|k|_\infty\le L$; Theorem 1), and
$\operatorname{Var}N(f_L)\le C_m\,L^{(3m-1)/2}$ for the ball cutoff $|k|\le L$ (Theorem 2). Both follow from
$\operatorname{Var}N(f_L)\le C_m\,L^m(1+L^m\|K_L\|_{L^1(\mathbb T^m)})$ (Theorem A). $C_m$ is finite but not effective (compactness in Lemma 8.6).
Novelty: NEW AS FAR AS WE CAN TELL (§3). NS16 Theorem 3 alone gives only $o(L^{2m})$ (Prop. 11.1). Monte Carlo ($m=2$, both cutoffs)
suggests the truth is $\asymp L^m$ (§12).

Timestamp: Mon Dec 21 02:04 AM PST 2026 (from `TZ=America/Los_Angeles date`); first save 12:39 AM PST.

Problem N094 (Nazarov–Sodin [NS16, §1.5.2]), trigonometric case. Curated by Paata Ivanisvili. Tags as in `targets/ROLES.md`:
[proved] (full proof written), [conditional on X], [numerical] (evidence only), [failed].

## 0. Claims ledger

| # | Claim | Status | Depends on |
|---|---|---|---|
| Thm A | $\operatorname{Var}N\le C_mL^m(1+L^m\lVert K_L\rVert_1)$, both cutoffs, all $L\ge1$ | [proved] | §§5–8, §10 |
| Thm 1 | cube (NS16): $\operatorname{Var}N\le C_mL^m(1+\log L)^m$ | [proved] | Thm A, Lemma 9.1 |
| Thm 2 | ball: $\operatorname{Var}N\le C_mL^{(3m-1)/2}$ | [proved] | Thm A, Lemma 9.2 |
| Rem 10.1 | any $\mathcal B_m$-invariant convex cutoff: $\operatorname{Var}N\le C_{\mathcal K}L^{3m/2}$ | [proved — same proof, not audited separately] | Thm A, Lemma 9.3 |
| Prop 11.1 | NS16 Thm 3 gives $\operatorname{Var}N=o(L^{2m})$, no rate (cube) | [proved, given NS16 Thm 3 and refined Bézout, cited] | §11 |
| F1–F5 | $A=\operatorname{diag}(1,\kappa_LI)$, $\kappa_*>0$; Hessian variances $\le1$; stationarity; Milnor bound; homogeneity | [proved] | §5, Lemma 8.2(a) |
| 6.1–6.3 | structure of $\Delta$; area formula (★) with Jacobian $\lvert\det H\rvert\kappa_L^{-m/2}$ | [proved — TRANSPLANTED] | F1, F3 |
| 6.4 | $H^{D-1}(\Delta_{sing})=0$ for $L\ge2$ | [proved — NEW proof] | Lemma 8.1, Cor. 6.3 |
| 6.5 | jump $\lvert J\rvert\le1$ (one Morse ball) | [proved — TRANSPLANTED from Kostlan Lemma 3.5′] | Lemma 6.1, Kostlan 3.5′.E, 3.5′.G |
| 6.6, 6.7 | BV structure; pivotal identity $\operatorname{Var}N=\int_0^1\Phi'$ | [proved — TRANSPLANTED verbatim] | 6.4, 6.5, F4 |
| 7.1–7.4 | two-point formula (constant 1); Hessian factor $\le c^H_m$; time integral $\le\kappa_L^{-m}C\tilde\sigma_2^{-(m-1)/2}$ | [proved — TRANSPLANTED, constants recomputed] | F1, F2 |
| 8.1 | full two-point rank $2m+2$ for $L\ge2$, $w\ne0$ | [proved — NEW] | (8.0) |
| 8.2 | $\mu_L\to\mu_\infty$; $C^2$ convergence of $k_L$ on compacts; $\tilde S_\infty>0$ | [proved — NEW] | — |
| 8.3 | $\tilde\sigma_2\ge\frac{\gamma_*}4\lvert w\rvert^2$ for $\lvert w\rvert\le\rho_0$, uniform in $L\ge2$ | [proved — NEW] | F2, 8.2 |
| 8.4 | $\lvert\partial^\alpha k_L(w)\rvert\le C_2/\lvert w\rvert_\infty$, $\lvert\alpha\rvert\le2$, uniform in $L$ | [proved — NEW] | — |
| 8.5 | $\tilde S\ge\frac34I$ for $\lvert w\rvert\ge R_0$ | [proved — NEW] | 8.4, F1 |
| 8.6 | $\tilde\sigma_1\ge c_3$ for $\rho_0\le\lvert w\rvert\le R_0$ (non-effective) | [proved — NEW] | 8.1, 8.2 |
| 8.7 | $\tilde\sigma_2\ge c_5\min(\lvert w\rvert,1)^2$; $\int_0^1(\det\Sigma_t)^{-1/2}\le C\max(1,\lvert w\rvert^{1-m})$ | [proved] | 8.3, 8.5, 8.6, 7.4 |
| 9.1 | cube: $\lVert K_L\rVert_1\le\big(2\pi(1+\log(2L+1))/(2L+1)\big)^m$ | [proved — elementary] | — |
| 9.2 | ball: $\lVert K_L\rVert_1\le C_mL^{-(m+1)/2}$ | [proved — Yudin's argument written out] | Bessel bound (cited) |
| 9.3 | any cutoff: $\lVert K_L\rVert_1\le(2\pi)^mD^{-1/2}$ | [proved] | — |
| Route | the route cannot give better than $L^{2m}\lVert K_L\rVert_1$ | [numerical] (heuristic, not proved) | §4, §12.2 |
| MC | $\operatorname{Var}N/L^2\in[0.13,0.16]$ (cube, $4\le L\le64$) and $\in[0.092,0.100]$ (ball, $4\le L\le64$), $m=2$: truth likely $\asymp L^m$ for both | [numerical] | §12.4, §12.5 |
| 2-pt | two-point lower bounds and decay constants stable in $L$ ($m=2$, both cutoffs) | [numerical] | §12.2 |

## 1. Readings

- `targets/ROLES.md` (constructor role), the N094 sheet, `targets/kostlan-variance/{constructor_A.md, AUDIT.md, audit_hostile_A.md §5}`,
  `targets/SIXTH_PASS_CANDIDATES.md` (notes, item 5).
- **The NS16 trigonometric example, quoted exactly** (arXiv:1507.02017v1 source, §2.1 "Trigonometric ensemble",
  `\label{subsect:trig-ensemble}`):

  > Here $\mathcal H_n$ is the subspace of $L^2(\mathbb T^m)$ that consists of real-valued trigonometric polynomials
  > $${\rm Re}\sum_{\nu\in\mathbb Z^m\colon|\nu|_\infty\le n}c_\nu e^{2\pi{\rm i}(\nu\cdot x)}$$
  > in $m$ variables of degree $\le n$ in each variable. A straightforward computation shows that the corresponding normalized
  > covariance kernel coincides with the product of $m$ Dirichlet's kernels:
  > $$K_n(x,y)=\prod_{j=1}^m\frac{\sin[\pi(2n+1)(x_j-y_j)]}{(2n+1)\sin[\pi(x_j-y_j)]}.$$
  > In this case, it is natural to choose the degree $n$ as the scaling parameter $L$. The scaled kernels
  > $K_{x,n}(u,v)=K_n(x+n^{-1}u,x+n^{-1}v)$ do not depend on the choice of the point $x\in\mathbb T^m$. They extend analytically
  > from $\mathbb R^m\times\mathbb R^m$ to $\mathbb C^m\times\mathbb C^m$ and the extensions converge uniformly on compact subsets of
  > $\mathbb C^m\times\mathbb C^m$ to $\prod_{j=1}^m\frac{\sin2\pi(u_j-v_j)}{2\pi(u_j-v_j)}$. This implies the convergence with all
  > derivatives on all compact subsets of $\mathbb R^m\times\mathbb R^m$. The limiting spectral measure $\rho$ is the normalized
  > Lebesgue measure on the cube $[-1,1]^m\subset\mathbb R^m$.

  So: torus $\mathbb T^m=\mathbb R^m/\mathbb Z^m$; **cube cutoff** $|\nu|_\infty\le n$; $L=n$; the Gaussian function is the one generated by
  $\mathcal H_n$ ($f=\sum\xi_ke_k$ over an orthonormal basis of $\mathcal H_n\subset L^2(\mathbb T^m)$), normalized by dividing by
  $\sqrt{K(x,x)}=\sqrt{(2n+1)^m}$; spectral measure (NS16 convention $k(x)=\int e^{2\pi i x\cdot\lambda}d\rho(\lambda)$) uniform on
  $[-1,1]^m$. **The NS16 ensemble is the cube cutoff.** The Euclidean-ball cutoff $|\nu|\le n$ is not in NS16; it is the second case of
  this task.
- NS16 Theorem 3 (`thm:manifold`) is convergence in mean, $\mathbb E^*|L^{-m}\int\phi\,dn_L-\int\phi\,dn_\infty|\to0$; NS16 remark after
  Theorem 2: the same with exponent $q(m)>1$ "without any essential change in the proof" (not proved there).

## 2. Plan

1. Literature (about 30 min): BMM24, BMM25 (periodic fields?), McAuley 2026, BMR20, NS20, arithmetic random waves
   (Rudnick–Wigman, Kurlberg–Wigman, Krishnapur–Kurlberg–Wigman), recent arXiv; Lebesgue constants of spherical partial sums (needed for
   the ball cutoff).
2. Transplant of the Kostlan proof to $\mathbb T^m$, rescaled torus $\mathbb T_L=\mathbb R^m/(L\mathbb Z^m)$:
   - one-point covariance $A=\operatorname{diag}(1,\kappa_LI_m)$ (hyperoctahedral symmetry), $\kappa_L\to\kappa_\infty>0$;
   - no antipodal pairing: on $\Delta_{reg}$ the singular zero is a single point, so $|J|\le1$;
   - full two-point non-degeneracy (rank $2m+2$ for $p\ne q$) for $L\ge2$ by a finite-difference/recurrence argument along coordinate
     axes; this makes the singular discriminant null directly;
   - quantitative $\sigma_2(\tilde S(u))\ge c\min(|u|,1)^2$ uniformly in $L$: near diagonal by Taylor expansion and the variance of the
     quadratic form $(\lambda\cdot\hat u)(\lambda\cdot\hat w)$ under $\mu_L$; middle range by compactness and the limit field; far range
     by an axis-summation (Abel) bound $|\partial^\alpha k_L(u)|\lesssim1/|u|$ for $|\alpha|\le2$, uniform in $L$, which is exactly the
     check "K small but derivatives not";
   - final integration: $\operatorname{Var}N\lesssim L^m(1+L^m\|K_L\|_{L^1(\mathbb T^m)})$.
3. Kernel $L^1$ norms: cube $(\log L/L)^m$ (elementary); ball $L^{-(m+1)/2}$ (Bessel-function proof of the spherical Lebesgue-constant
   bound); any cutoff $\le D^{-1/2}$ (Cauchy–Schwarz).
4. Numerics in `code_A/`: $\|K_L\|_1$, two-point eigenvalues, small Monte Carlo of $\operatorname{Var}N$ for $m=2$ (cube).

## 3. Literature findings (saved Mon Dec 21 12:53 AM PST 2026)

Search: arXiv API (full-text-free queries on titles/abstracts, author queries restricted to `cat:math.PR`), web search, the
reference lists of BMM25, McAuley 2026, NS20 and the Wigman survey. Sources read in /tmp only.

1. **Beliaev–McAuley–Muirhead, arXiv:2303.07823** ("A covariance formula for the number of excursion set components of Gaussian
   fields and applications"; BMM25). Assumption 1 (stationary $C^3$ field on $\mathbb R^d$) item 2 requires
   $\max_{|\alpha|\le2}\partial^\alpha K(x)\to0$ as $|x|\to\infty$. Theorem 4 (variance upper bound):
   $\operatorname{Var}N_\star(R)\le cR^d\int_{\Lambda_{2R}}\widetilde K$, for **one fixed** field and counts in boxes $\Lambda_R$.
   A trigonometric polynomial lifted to $\mathbb R^m$ is periodic, so item 2 fails; the torus count is not a box count; and $f_L$ is a
   sequence, not one field (the constant $c$ in Theorem 4 depends on the field). **Not covered.** Our theorem below is the torus
   analogue of Theorem 4, uniform along the sequence $f_L$, proved along the same route.
2. **Beliaev–McAuley–Muirhead, arXiv:2205.09085** (CLT for component counts): stationary fields on $\mathbb R^d$ with fast-decaying
   correlations. **Not covered** (periodic fields do not decay).
3. **McAuley, arXiv:2601.04002** ("Limit theorems for non-local functionals of smooth Gaussian fields via quasi-association"):
   stationary fields on $\mathbb R^d$ with $K(x)=O(|x|^{-\beta})$. **Not covered.** Its introduction recalls that exponential
   concentration of the component count is known only for Laplace eigenfunctions (NS09, and [pri20] for $\mathbb R^2$ and
   $\mathbb T^2$ on small balls).
4. **Beliaev–Muirhead–Rivera, Ann. Probab. 48 (2020), arXiv:1811.08169** (BMR20): covariance formula for topological events; the
   manifold application is Kostlan's ensemble. **No torus/trigonometric statement.**
5. **Nazarov–Sodin 2016** (arXiv:1507.02017, J. Math. Phys. Anal. Geom. 12 (2016)): Theorem 3 gives convergence in mean of
   $N(f_L)/L^m$; no rate. **Nazarov–Sodin 2020** (arXiv:2006.07730, "Fluctuations in the number of nodal domains"): a **lower** bound
   $\operatorname{Var}\ge n^{\text{positive power}}$ for random spherical harmonics and isometry-invariant ensembles on $\mathbb S^2$. Not the
   torus, and not an upper bound.
6. **Arithmetic random waves** (monochromatic, a different ensemble; not attacked). Rozenshein, arXiv:1604.00638 ("The Number of
   Nodal Components of Arithmetic Random Waves"): exponential concentration of $N_L/L^d$ around its median, mean and (conditionally)
   the limit $\nu$; no variance rate stated. Priya, arXiv:2012.10302: concentration on balls slightly above the wavelength scale.
   Kurlberg–Wigman arXiv:1406.7449 and 1707.00766: non-universality/variation of the Nazarov–Sodin constant (means only).
   Krishnapur–Kurlberg–Wigman arXiv:1111.2800, Rudnick–Wigman, Marinucci–Peccati–Rossi–Wigman arXiv:1508.00353: nodal **length**
   (a local functional), not component counts. Beliaev–Maffucci arXiv:1912.09470: coupling to the plane wave (local convergence).
7. **Random trigonometric polynomials in several variables**: Angst–Poly–Pham arXiv:1610.05360 and Coutin–Peralta arXiv:2611.33436
   (nodal length, universality and quantitative convergence); Gass arXiv:2005.06389, 2112.08247 (zeros of processes, $m=1$);
   Granville–Wigman arXiv:0809.1848 ($m=1$: $\operatorname{Var}\asymp L$ for the number of real zeros). Nothing on component counts for
   $m\ge2$.
8. Wigman's survey arXiv:2206.10020 ("On the nodal structures of random fields — a decade of results"): variance results surveyed are
   for nodal volume; no variance bound for component counts on $\mathbb T^m$.
9. Repository: no other target in `targets/` treats the torus (`plane-wave-variance` is N225).
10. **Spherical Lebesgue constants** (needed for the ball cutoff): $\|\sum_{|k|\le L}e^{ik\cdot x}\|_{L^1(\mathbb T^m)}\asymp L^{(m-1)/2}$ is
    classical (Il'in, Babenko, Yudin; see E. Liflyand's survey of Lebesgue constants of multiple Fourier series, Theorem 1.1, whose
    proof is Yudin's cube-smoothing trick). We give a self-contained proof of the upper bound in §9 (it uses only the Bessel bound
    $|J_\nu(r)|\le C_\nu r^{-1/2}$, $r\ge1$).

**Novelty verdict: NEW AS FAR AS WE CAN TELL.** No refereed paper or preprint found states any variance upper bound with a power
saving for the number of nodal components of random trigonometric polynomials on $\mathbb T^m$, $m\ge2$ (either cutoff), nor of any
periodic stationary ensemble along a sequence; no unrefereed machine-generated claim was found either.

---

## 4. Results (section saved Mon Dec 21 01:02 AM PST 2026; proofs in §§5–11)

Throughout, $m\ge2$, $L\ge1$ is an integer, and $f_L$ is the Gaussian trigonometric polynomial on $\mathbb T^m$ with frequency set
$\Lambda_L$ generated by its span (exact normalization in §5), with
- **cube cutoff** $\Lambda_L=\{k\in\mathbb Z^m:|k|_\infty\le L\}$ — this is the NS16 ensemble (§1), $K_L$ a product of Dirichlet kernels;
- **ball cutoff** $\Lambda_L=\{k\in\mathbb Z^m:|k|\le L\}$.

$N(f_L)$ is the number of connected components of $Z(f_L)$; $\mathbb EN(f_L)\asymp L^m$. $\|K_L\|_1:=\int_{[-\pi,\pi]^m}|K_L(x)|\,dx$ (torus
$\mathbb R^m/2\pi\mathbb Z^m$; see §5 for the dilation to NS16's $\mathbb R^m/\mathbb Z^m$).

**Theorem A (general form).** For each cutoff there is $C_m<\infty$ such that for all $L\ge1$
$$\operatorname{Var}N(f_L)\ \le\ C_m\,L^m\big(1+L^m\|K_L\|_1\big).$$
[proved — §10; uses §§5–8]

**Theorem 1 (NS16 trigonometric ensemble, cube cutoff).** $\operatorname{Var}N(f_L)\le C_m\,L^m(1+\log L)^m$ for all $L\ge1$.
[proved — Theorem A and Lemma 9.1]

**Theorem 2 (ball cutoff).** $\operatorname{Var}N(f_L)\le C_m\,L^{(3m-1)/2}$ for all $L\ge1$. [proved — Theorem A and Lemma 9.2]

Both are power savings over the trivial $L^{2m}$: Theorem 1 is volume order up to $(\log L)^m$; Theorem 2 saves $L^{(m+1)/2}$. Theorem A with the
Cauchy–Schwarz bound $\|K_L\|_1\le(2\pi)^mD^{-1/2}$ (Lemma 9.3) gives $L^{3m/2}$ for both cutoffs without any oscillatory analysis.

**Proposition 11.1 (what NS16 Theorem 3 gives).** For the NS16 ensemble (cube cutoff), $\operatorname{Var}N(f_L)=o(L^{2m})$, with no rate. (The
ball cutoff is not among NS16's examples; there Theorem 2 gives a rate directly.) [proved, given NS16 Theorem 3 (cited) and the refined Bézout
bound (cited)]

**Order of the bound produced by the route.** The route bounds $\operatorname{Var}N$ by $\iint|k_L|\,p_t$, and $p_t\asymp1$ at distances
$\ge R_0$, so it cannot give less than $L^m\int_{Q_L\setminus B_{R_0}}|k_L|\asymp L^{2m}\|K_L\|_1$. So Theorems 1 and 2 are exactly what the Kostlan
route gives. [numerical — heuristic argument with numerical support in §12; the lower bound on the route is not proved] Monte Carlo (§12, $m=2$) suggests the truth is volume
order $L^m$ for both cutoffs; for the cube the $(\log L)^m$ is then an artifact of $|J|\,|J|\,|K|$ (as in $m=1$, where this route would give $L\log L$ but
$\operatorname{Var}\asymp L$ is known [Granville–Wigman]). [numerical]

**What is transplanted from the Kostlan proof (`targets/kostlan-variance/constructor_A.md`) and what is new.**

| Piece here | Kostlan source | What changes |
|---|---|---|
| F1 ($A=\operatorname{diag}(1,\kappa_LI)$) | F1 ($A=I$) | NEW computation; hyperoctahedral symmetry of $\Lambda_L$; $\kappa_L\to\kappa_\infty\in\{\frac13,\frac1{m+2}\}$ |
| F2 (Hessian variances $\le1$) | F2 | NEW computation (spectral moments of $\mu_L$) |
| F3 (stationarity) | F3 (antipodal), F5 (rotations) | translations replace rotations; **no antipodal pairing** |
| F4 (Milnor) | F4 | Milnor in $\mathbb R^{2m}$ for the torus embedded as $\{c_j^2+s_j^2=1\}$ |
| Lemma 6.1, 6.2 (★), Cor. 6.3 | Lemma 3.1, 3.2, Cor. 3.3 | $\Delta_{reg}$: **one** singular point; Jacobian $\lvert\det H\rvert\kappa_L^{-m/2}$ |
| Lemma 6.4 (singular part null) | Lemma 3.4′ | simpler: full rank $2m+2$ off the diagonal (Lemma 8.1), no exceptional radii |
| Lemma 6.5 (jump) | Lemma 3.5′ | **one** Morse ball instead of two: $\lvert J\rvert\le1$; sign of $J\mathbf v$ unambiguous |
| Lemma 6.6, Theorem 6.7 (pivotal identity) | Lemma 3.6, §4 | verbatim, with $\lvert J\rvert\le1$ and $M_L$ |
| Lemma 7.1, Prop. 7.2 | Lemma 5.1, Prop. 5.2 | constant $\kappa_L^{-m}\cdot\det A=1$ (no $\frac14$) |
| Lemma 7.3 (Hessian factor) | Lemma 5.3′ | variance bound $1$ instead of $3$ |
| Lemma 7.4 (time integral) | Lemma 5.4′ | verbatim, applied to the normalized $\tilde S=A^{-1/2}SA^{-1/2}$ |
| §8 (two-point non-degeneracy) | §6 | **NEW**: near diagonal via the variance of $(\lambda\cdot w)(\lambda\cdot v)$ under $\mu_L$; middle range via the limit field and compactness; **far range via an axis-summation bound $\lvert\partial^\alpha k_L(w)\rvert\le C/\lvert w\rvert_\infty$, uniform in $L$** |
| §9 (kernel $L^1$ norms) | §7 (Gaussian decay) | **NEW**: Dirichlet kernels; spherical Lebesgue constants (Yudin's trick + Bessel decay) |
| §10 (final integration) | §7 | integration against $\lvert k_L\rvert$ on the flat torus |

---

## 5. Setting, notation, standing facts

**Conventions.** $\mathbb T^m:=\mathbb R^m/2\pi\mathbb Z^m$ and frequencies $e^{ik\cdot x}$. The dilation $x\mapsto x/2\pi$ carries this to NS16's
$\mathbb R^m/\mathbb Z^m$ and $e^{2\pi i\nu\cdot x}$, and does not change $N$.
- $\Lambda_L$ is the cube or the ball set of §4, $D:=\#\Lambda_L$. Both are invariant under the hyperoctahedral group $\mathcal B_m$ (permutations
  and sign changes of coordinates). Every line parallel to a coordinate axis meets $\Lambda_L$ in a symmetric integer interval
  $\{|k_j|\le a\}$ ($0\le a\le L$) or not at all. $D=(2L+1)^m$ for the cube; for the ball $(L/\sqrt m)^m\le D\le(2L+1)^m$ (the ball contains
  the cube $|k|_\infty\le L/\sqrt m$, which has $(2\lfloor L/\sqrt m\rfloor+1)^m\ge(L/\sqrt m)^m$ points). For $L\ge2$ both contain
  $0,\pm e_j,\pm2e_j,\pm e_i\pm e_j$. Fix a set $\Lambda_L^+$ of representatives of $(\Lambda_L\setminus\{0\})/\pm$.
- **The ensemble.** $f_L(x)=D^{-1/2}\big(\xi_0+\sum_{k\in\Lambda_L^+}\sqrt2(\xi_k\cos k\cdot x+\eta_k\sin k\cdot x)\big)$ with $\xi_0,\xi_k,\eta_k$ i.i.d.
  $N(0,1)$: the Gaussian function generated by the span (the functions $1,\sqrt2\cos k\cdot x,\sqrt2\sin k\cdot x$ are orthonormal for the
  normalized Lebesgue measure), divided by $\sqrt{D}$. Its covariance is $K_L(x-y)$ with
  $$K_L(x):=\frac1D\sum_{k\in\Lambda_L}e^{ik\cdot x};\qquad\text{cube: }K_L(x)=\prod_{j=1}^m\frac{\sin((2L+1)x_j/2)}{(2L+1)\sin(x_j/2)},$$
  which is NS16's kernel after the dilation. The equivalent form $\operatorname{Re}\sum_{k\in\Lambda_L}c_ke^{ik\cdot x}$, $c_k$ i.i.d. standard complex
  Gaussian (used in `code_A/`), has covariance $\sum_{k}\cos k\cdot(x-y)=DK_L(x-y)$: the same field up to a constant factor.
- $\mathbf M:=\mathbb R^m/2\pi L\mathbb Z^m$ with the flat metric, $\operatorname{Vol}(\mathbf M)=(2\pi L)^m$, fundamental domain $Q_L:=[-\pi L,\pi L]^m$. Every
  $w\in\mathbf M$ has a representative in $Q_L$, and for $w\in Q_L$ the distance from $w$ to $0$ in $\mathbf M$ is $|w|$ (since
  $|w_j+2\pi Ln_j|\ge|w_j|$ for $|w_j|\le\pi L$, $n_j\in\mathbb Z$).
- $Y(u):=D^{-1/2}\big(1,\sqrt2\cos(k\cdot u/L),\sqrt2\sin(k\cdot u/L)\big)_{k\in\Lambda_L^+}\in\mathbb R^D$ for $u\in\mathbf M$. Then
  $\langle Y(u),Y(v)\rangle=k_L(u-v)$, where
  $$k_L(w):=K_L(w/L)=\int e^{i\lambda\cdot w}\,d\mu_L(\lambda),\qquad \mu_L:=\frac1D\sum_{k\in\Lambda_L}\delta_{k/L}.$$
  $\mu_L$ is a $\mathcal B_m$-invariant probability measure supported in $[-1,1]^m$ (cube) or in $\bar B:=\{|\lambda|\le1\}$ (ball); in both cases
  $|\lambda_j|\le1$ and $|\lambda|\le\sqrt m$ on the support.
- $f_\xi:=\langle\xi,Y\rangle$ for $\xi\in\mathbb R^D$. The map $\xi\mapsto f_\xi$ is a linear isomorphism onto the span $\mathcal T_L$ of the $D$ functions
  $\cos(k\cdot u/L),\sin(k\cdot u/L)$ (they are orthogonal in $L^2(\mathbf M)$). With $X\sim N(0,I_D)$, $f_X(Lx)$ and $f_L(x)$ have the same law, so
  $N(f_L)\overset d=N(X)$, where for $\xi\notin\Delta$ (below) $N(\xi)$ is the number of components of $Z(f_\xi)\subset\mathbf M$.
- On $\mathbf M$ we use the global coordinate frame $\partial_1,\dots,\partial_m$. $H_\xi(p):=(\partial_i\partial_jf_\xi(p))_{ij}$ is the (flat) Hessian.
- $U_\xi(p):=(f_\xi(p),\partial_1f_\xi(p),\dots,\partial_mf_\xi(p))=M(p)\xi$, with $M(p)$ the $(m+1)\times D$ matrix with rows
  $Y(p),\partial_1Y(p),\dots,\partial_mY(p)$. $C_0(\xi):=\{p:U_\xi(p)=0\}$, $L_p:=\ker M(p)$.
- $\Delta:=\{\xi:C_0(\xi)\ne\emptyset\}$; $\Delta_{reg}:=\{\xi\in\Delta:C_0(\xi)=\{p\}$ is **a single point** and $\det H_\xi(p)\ne0\}$;
  $\Delta_{sing}:=\Delta\setminus\Delta_{reg}$.
- $X,\tilde X$ independent $N(0,I_D)$; $X^t:=tX+\sqrt{1-t^2}\,\tilde X$; $\gamma_t$ the density of $(X,X^t)$ on $\mathbb R^{2D}$ ($0\le t<1$);
  $\Phi(t):=\mathbb E[N(X)N(X^t)]$.
- $A:=\operatorname{Cov}U_X(p)$, $B(p,q):=\operatorname{Cov}(U_X(p),U_X(q))=M(p)M(q)^T$, $S:=A-B^TA^{-1}B=\operatorname{Cov}(U_X(q)\mid U_X(p))$, and the
  normalized versions $\tilde B:=A^{-1/2}BA^{-1/2}$, $\tilde S:=A^{-1/2}SA^{-1/2}=I-\tilde B^T\tilde B$, with eigenvalues
  $0\le\tilde\sigma_1\le\dots\le\tilde\sigma_{m+1}\le1$ ($\tilde S\ge0$ as $S$ is a conditional covariance; $\tilde S\le I$).

**Spectral calculus.** Write $F:=f_X$. Since $F(u)=\sum_jX_jY_j(u)$ is a finite sum of trigonometric functions, for multi-indices
$\beta,\gamma$
$$\mathbb E\big[\partial^\beta F(u)\,\partial^\gamma F(v)\big]=\partial_u^\beta\partial_v^\gamma\,k_L(u-v)=\int(i\lambda)^\beta\,\overline{(i\lambda)^\gamma}\,e^{i\lambda\cdot(u-v)}\,d\mu_L(\lambda).$$
Hence $\operatorname{Var}\big(\sum_\beta c_\beta\partial^\beta F(u)\big)=\int\big|\sum_\beta c_\beta(i\lambda)^\beta\big|^2d\mu_L$ for real $c_\beta$, and
$\mathbb E[\partial^\beta F(u)\partial^\gamma F(u)]=0$ when $|\beta|+|\gamma|$ is odd ($\mu_L$ is symmetric). With $w:=q-p$,
$$B(p,q)=\begin{pmatrix}k_L(w)&\nabla k_L(w)^T\\-\nabla k_L(w)&-\nabla^2k_L(w)\end{pmatrix}.\tag{5.1}$$
[proved — elementary]

**F1 (one-point covariance).** $A=\operatorname{diag}(1,\kappa_LI_m)$ with $\kappa_L:=\int\lambda_1^2d\mu_L=\frac1{mD}\sum_{k\in\Lambda_L}|k|^2/L^2$, and
$0<\kappa_*\le\kappa_L\le1$ for all $L\ge1$, where $\kappa_*:=\inf_{L\ge1}\kappa_L$. For the cube $\kappa_L=\frac{L+1}{3L}\in[\frac13,\frac23]$. In
particular $|Y(p)|=1$.
*Proof.* Put $w=0$ in (5.1): $k_L(0)=1$, $\nabla k_L(0)=0$ ($k_L$ is even), $-\partial_{ij}k_L(0)=\int\lambda_i\lambda_jd\mu_L$, which vanishes for $i\ne j$
(sign change of $\lambda_i$) and is independent of $i$ (permutations). $\kappa_L\le\sup_{\operatorname{supp}}\lambda_1^2\le1$, and $\kappa_L>0$ since
$\mu_L(\{\pm e_1/L\})>0$. By Lemma 8.2(a), $\kappa_L\to\kappa_\infty:=\int\lambda_1^2d\mu_\infty>0$, so $\kappa_*>0$. Cube:
$\kappa_L=\frac1{2L+1}\sum_{|s|\le L}\frac{s^2}{L^2}=\frac{L+1}{3L}$. $\square$ [proved]

**F2 (Hessian and third derivatives).** $\operatorname{Var}\partial_{ij}F(p)=\int\lambda_i^2\lambda_j^2d\mu_L\le1$ for all $i,j$, and for $a,b\in\mathbb R^m$,
$\operatorname{Var}\big(\sum_{i,j,l}a_ia_jb_l\partial_{ijl}F(u)\big)=\int(\lambda\cdot a)^4(\lambda\cdot b)^2d\mu_L\le m^3|a|^4|b|^2$. [proved — spectral calculus]

**F3 (stationarity).** By the spectral calculus, the joint law of $\big(U_X(p),H_X(p),U_{X^t}(q),H_{X^t}(q)\big)$ depends only on $q-p$ and $t$. No
antipodal or other pairing of critical points is used anywhere. [proved — elementary]

**F4 (a priori bound).** For $\xi\notin\Delta$, $N(\xi)\le M_L:=d(2d-1)^{2m-1}$ with $d:=\max(mL,2)$.
*Proof.* $\Theta(u):=(\cos(u_j/L),\sin(u_j/L))_{j\le m}$ is a diffeomorphism of $\mathbf M$ onto $V_0:=\{(c,s)\in\mathbb R^{2m}:c_j^2+s_j^2=1\ \forall j\}$. On
$V_0$, $e^{ik\cdot u/L}=\prod_j(c_j+i\operatorname{sgn}(k_j)s_j)^{|k_j|}$, whose real and imaginary parts are real polynomials of degree $\le|k|_1\le mL$.
So $f_\xi=P_\xi\circ\Theta$ with $\deg P_\xi\le mL$, and $\Theta(Z(f_\xi))=\{P_\xi=0\}\cap V_0$ is a real algebraic subset of $\mathbb R^{2m}$ defined by
$m+1$ polynomials of degree $\le d$. By Milnor [Mil64, Thm 2] the sum of its Betti numbers is at most $d(2d-1)^{2m-1}$; $b_0$ is one of them.
$\square$ [proved — classical] Only finiteness for each fixed $L$ is used (the sharper $N\lesssim L^m$ of §11 is not needed).

**F5 (homogeneity).** $N(\lambda\xi)=N(\xi)$ and $\lambda\Delta=\Delta$ for $\lambda\ne0$. [proved — trivial]

---

## 6. The discriminant, the jump, and the pivotal identity on the torus

**Lemma 6.1 (regular part) [TRANSPLANTED: Kostlan Lemma 3.1 / N096 Lemma 3.1].**
- (a) For every $L\ge1$, $\Delta$ is closed, $\lambda\Delta=\Delta$ for $\lambda\ne0$, and $\Delta$ is Lebesgue-null.
- (b) Let $\xi_0\in\Delta_{reg}$ with $C_0(\xi_0)=\{p_0\}$. There are an open $\mathcal U\ni\xi_0$ and a smooth $p:\mathcal U\to\mathbf M$ with $p(\xi_0)=p_0$ such
  that $p(\xi)$ is a non-degenerate critical point of $f_\xi$, $c(\xi):=f_\xi(p(\xi))$ satisfies $\nabla c(\xi)=Y(p(\xi))$ (a unit vector), and
  $\Delta\cap\mathcal U=\{c=0\}\cap\mathcal U\subset\Delta_{reg}$. Hence $\Delta_{reg}$ is relatively open in $\Delta$ and is a smooth hypersurface with unit normal
  $\mathbf v(\xi):=Y(p(\xi))$, and $\Delta_{sing}$ is closed. Shrinking $\mathcal U$, $\mathcal U=\Psi((-\varepsilon,\varepsilon)\times W)$ with $W$ a ball in
  $\mathbb R^{D-1}$ and $\Psi$ a diffeomorphism with $c(\Psi(\kappa,w))=\kappa$; then $\mathcal U_\pm:=\{\pm c>0\}\cap\mathcal U$ are connected.

*Proof.* (a) $W:=\{(p,\xi):M(p)\xi=0\}$ is closed, and $\Delta=\pi_2(W)$ is its projection along the compact factor, hence closed. By F1,
$M(p)M(p)^T=A$ is invertible, so $M(p)$ has rank $m+1$ for every $p$, and $W$ is a smooth vector bundle of rank $D-m-1$ over the $m$-manifold
$\mathbf M$: a $(D-1)$-manifold. Its smooth image $\Delta$ in $\mathbb R^D$ is Lebesgue-null. Homogeneity is F5.
(b) Apply the implicit function theorem to $G(p,\xi):=\nabla f_\xi(p)$ at $(p_0,\xi_0)$; $\partial_pG=H_{\xi_0}(p_0)$ is invertible. This gives neighbourhoods
$\mathcal V\ni p_0$, $\mathcal U_1\ni\xi_0$ and a smooth $p:\mathcal U_1\to\mathcal V$ such that $p(\xi)$ is the only critical point of $f_\xi$ in $\mathcal V$, non-degenerate
after shrinking. The chain rule gives $\nabla c(\xi)=Y(p(\xi))+(D_\xi p)^T\nabla f_\xi(p(\xi))=Y(p(\xi))$, of norm $1$ by F1. If there were
$\xi_i\to\xi_0$ and $q_i\in C_0(\xi_i)\setminus\mathcal V$, a limit point of $(q_i)$ would lie in $C_0(\xi_0)\setminus\mathcal V=\emptyset$. So on a neighbourhood
$\mathcal U\subset\mathcal U_1$ of $\xi_0$ we have $C_0(\xi)\subset\{p(\xi)\}$, with equality iff $c(\xi)=0$. Thus $\Delta\cap\mathcal U=\{c=0\}\cap\mathcal U$, and every such
$\xi$ has exactly one level-0 critical point, which is non-degenerate: $\xi\in\Delta_{reg}$. The straightening $\Psi$ exists because $\nabla c\ne0$.
$\square$ [proved]

(In Kostlan, $C_0(\xi)=\{\pm p\}$ on $\Delta_{reg}$ by antipodal symmetry. Here there is no symmetry, and generically the level-0 critical set is
one point.)

**Lemma 6.2 (area formula for $\Delta$) [TRANSPLANTED: Kostlan Lemma 3.2; Jacobian now $|\det H|\,\kappa_L^{-m/2}$].** For every Borel
$g:\mathbf M\times\mathbb R^D\to[0,\infty]$,
$$\int_{\mathbb R^D}\sum_{p\in C_0(\xi)}g(p,\xi)\,dH^{D-1}(\xi)=\int_{\mathbf M}\int_{L_p}g(p,\xi)\,\frac{|\det H_\xi(p)|}{\kappa_L^{m/2}}\,dH^{D-m-1}(\xi)\,dV(p).\tag{★}$$

*Proof.* On a chart domain $U\subset\mathbf M$ take a smooth orthonormal frame $(b_1,\dots,b_{D-m-1})$ of $L_p$ (Gram–Schmidt applied to the projections
of fixed vectors onto $L_p$), and put $F(p,z):=\sum_jz_jb_j(p)$ on $U\times\mathbb R^{D-m-1}$, a $(D-1)$-dimensional domain. Then $F(p,z)=\xi$ iff
$p\in C_0(\xi)$ and $z_j=\langle\xi,b_j(p)\rangle$, so $F^{-1}(\xi)\cong C_0(\xi)\cap U$. Jacobian at $(p,z)$, $\xi=F(p,z)$: for $v\in\mathbb R^m$ let
$w_v:=\partial_vF=\sum_jz_j\partial_vb_j(p)$. Differentiating $\langle b_j,Y\rangle\equiv0$ and $\langle b_j,\partial_iY\rangle\equiv0$ gives
$\langle w_v,Y(p)\rangle=-\langle\xi,\partial_vY(p)\rangle=-\partial_vf_\xi(p)=0$ and $\langle w_v,\partial_iY(p)\rangle=-\langle\xi,\partial_v\partial_iY(p)\rangle=-H_\xi(p)(v,e_i)$
(flat torus: no connection term). By F1, $(\partial_1Y/\sqrt{\kappa_L},\dots,\partial_mY/\sqrt{\kappa_L},Y,b_1,\dots,b_{D-m-1})$ is an orthonormal basis of
$\mathbb R^D$ at $p$. In it, and in $(e_1,\dots,e_m,\partial_{z_1},\dots)$,
$$DF=\begin{pmatrix}-H_\xi(p)/\sqrt{\kappa_L}&0\\0&0\\P&I_{D-m-1}\end{pmatrix},\qquad \det(DF^TDF)=\det\big(H_\xi(p)^2/\kappa_L\big)$$
(Schur complement), so $J_F=|\det H_\xi(p)|\,\kappa_L^{-m/2}$. Since $F(p,\cdot)$ is an isometry onto $L_p$, the area formula (Federer [Fed, 3.2.3,
3.2.5]) with $h(p,z)=g(p,F(p,z))$ gives (★) on $U$; sum over a countable Borel partition of $\mathbf M$ into chart pieces. $\square$ [proved]

**Corollary 6.3 [TRANSPLANTED: Kostlan Cor. 3.3].** (a) $H^{D-1}(\Delta\cap B_R)=R^{D-1}H^{D-1}(\Delta\cap B_1)<\infty$. (b)
$\Delta_{deg}:=\{\xi:\exists p\in C_0(\xi),\ \det H_\xi(p)=0\}$ is $H^{D-1}$-null.
*Proof.* (a) $\mathbf 1_\Delta\le\#C_0$; take $g=\mathbf 1_{B_R}(\xi)$ in (★) and use $|\det H_\xi(p)|\le C_L|\xi|^m$: the right side is at most
$\operatorname{Vol}(\mathbf M)\kappa_L^{-m/2}C_LR^m\,\omega_{D-m-1}R^{D-m-1}$. Scaling is F5. (b) Take $g=\mathbf 1\{\det H_\xi(p)=0\}$. $\square$ [proved]

**Lemma 6.4 (singular part is null) [NEW proof, simpler than Kostlan Lemma 3.4′].** For $L\ge2$, $H^{D-1}(\Delta_{sing})=0$.

*Proof.* If $\xi\in\Delta\setminus\Delta_{deg}$ and $\#C_0(\xi)=1$ then $\xi\in\Delta_{reg}$. Hence
$$\Delta_{sing}\subset\Delta_{deg}\cup\pi_3(W_2),\qquad W_2:=\{(p,q,\xi):(p,q)\in\Omega,\ M(p)\xi=0=M(q)\xi\},\qquad\Omega:=\{(p,q)\in\mathbf M^2:p\ne q\}.$$
By Lemma 8.1, for $(p,q)\in\Omega$ the $2(m+1)$ rows of $\binom{M(p)}{M(q)}$ are linearly independent (and so $D\ge2m+2$). So $W_2$ is the kernel bundle
of a constant-rank smooth family of matrices over the $2m$-manifold $\Omega$: a smooth vector bundle of rank $D-2m-2$, i.e. a $(D-2)$-manifold.
Its image under the smooth map $\pi_3$ has $\sigma$-finite $H^{D-2}$-measure, hence $H^{D-1}$-measure zero. Combine with Cor. 6.3(b).
$\square$ [proved]

(No exceptional set of distances appears, unlike Kostlan, because the two-point rank is full for every $p\ne q$.)

**Lemma 6.5 (constancy and jump) [TRANSPLANTED: Kostlan Lemma 3.5′, with one Morse ball instead of two].**
- (a) $N$ is locally constant on $\mathbb R^D\setminus\Delta$.
- (b) Let $L\ge1$, $\xi_0\in\Delta_{reg}$, and $\mathcal U,c,\mathcal U_\pm$ as in Lemma 6.1. Then $N\equiv N_\pm$ on $\mathcal U_\pm$, and $J(\xi_0):=N_+-N_-$ satisfies
  $|J(\xi_0)|\le1$, where $+$ is the side into which $\mathbf v=\nabla c$ points. ($p(\xi)$ is unique, so $J$ and $\mathbf v$ are well defined.)

*Proof.* (a) Verbatim Kostlan/N096: for a ball $B\subset\mathbb R^D\setminus\Delta$, $\{(x,\xi)\in\mathbf M\times B:f_\xi(x)=0\}$ is a smooth manifold (since
$\partial_\xi f_\xi(x)=Y(x)\ne0$), and its projection to $B$ is a proper submersion ($\nabla_xf_\xi\ne0$ on it). Ehresmann's theorem makes it a trivial
fibration over the contractible $B$.

(b) Constancy on the connected $\mathcal U_\pm\subset\mathbb R^D\setminus\Delta$ follows from (a). Let $\mathbf v_0:=Y(p_0)$, $k_0:=f_{\mathbf v_0}=k_L(\cdot-p_0)$ and
$f_\kappa:=f_{\xi_0+\kappa\mathbf v_0}=f_{\xi_0}+\kappa k_0$. Since $c(\xi_0+\kappa\mathbf v_0)=\kappa+o(\kappa)$, $N_\pm=N(f_{\pm\kappa})$ for small $\kappa>0$.
- *Step 1 (local model).* $k_0(p_0)=1$, so $k_0\ge\frac12$ near $p_0$, and there $Z(f_\kappa)=\{g=-\kappa\}$ with $g:=f_{\xi_0}/k_0$. Since $f_{\xi_0}$ and
  $\nabla f_{\xi_0}$ vanish at $p_0$, $g$ has a non-degenerate critical point at $p_0$ with $g(p_0)=0$ and $\operatorname{Hess}g(p_0)=H_{\xi_0}(p_0)$, of some
  index $k\in\{0,\dots,m\}$. Take a Morse chart $\phi$ ($\phi(p_0)=0$, $g\circ\phi^{-1}=Q:=-|y'|^2+|y''|^2$), a radius $\delta$ with $\bar B_\delta$ in the chart
  image, and $E:=\phi^{-1}(\bar B_\delta)$ with $k_0\ge\frac12$ on $E$. The model facts (M1)–(M3) of Kostlan Lemma 3.5′ Step 1 are statements about $Q$
  alone and hold verbatim: transversality of $\{Q=c\}$ to $S_\delta$, the product structure of the ports $\Sigma_c$ with continuation through $c=0$,
  and the topology of the inner part $I_c$.
- *Step 2 (outside).* $M':=\mathbf M\setminus\operatorname{int}E$ is a compact manifold with boundary $\partial E$. For $|\kappa|<\kappa_0$ (some
  $\kappa_0\in(0,\delta^2/2)$), $\nabla f_\kappa\ne0$ on $Z(f_\kappa)\cap M'$, since otherwise a limit point would lie in $C_0(\xi_0)\cap M'=\emptyset$; and
  $Z(f_\kappa)\pitchfork\partial E$ by (M1). Exactly as in Kostlan Step 2 (with the single boundary sphere $\partial E$ in place of $\partial E_+\sqcup\partial E_-$),
  Ehresmann with boundary (Kostlan Lemma 3.5′.E, a general statement) gives diffeomorphisms of pairs
  $\Theta_\kappa:(W_0,\partial W_0)\to(W_\kappa,\partial W_\kappa)$, $W_\kappa:=Z(f_\kappa)\cap M'$, carrying each port $\sigma$ to its model continuation
  $\sigma(\kappa)$. So the incidence data of the outside part is independent of $\kappa$.
- *Step 3 (count).* For $0<|\kappa|<\kappa_0$, $Z(f_\kappa)=W_\kappa\cup I_\kappa$ with $I_\kappa:=Z(f_\kappa)\cap E$, the model $I_{-\kappa}$. The gluing lemma
  (Kostlan Lemma 3.5′.G, a general statement) gives $N(f_\kappa)=b_0(\mathcal G_\kappa)$, where $\mathcal G_\kappa$ has a fixed $W$-side and, at the ball, the
  $I$-vertices and port incidences of the model with $c=-\kappa$.
- *Step 4 (one ball).* Kostlan Step 4, cases ($\alpha$)–($\delta$), shows that switching the inner part of **one** ball from $c<0$ to $c>0$ changes
  $b_0$ by at most $1$. Here there is only one ball, so $|N_+-N_-|=|b_0(\mathcal G_\kappa)-b_0(\mathcal G_{-\kappa})|\le1$. $\square$ [proved]

**Lemma 6.6 (BV structure) [TRANSPLANTED: Kostlan Lemma 3.6].** For $L\ge2$: $N\in BV_{loc}(\mathbb R^D)\cap L^\infty$,
$DN=J\mathbf v\,H^{D-1}\llcorner\Delta_{reg}$, and $|DN|(B_R)\le H^{D-1}(\Delta\cap B_R)\le C_LR^{D-1}$.
*Proof.* Verbatim Kostlan Lemma 3.6 / N096 Lemma 3.6: Gauss–Green on the boxes $\mathcal U_\pm$ of Lemma 6.1 plus Lemma 6.5(a), for test fields
supported off the closed set $\Delta_{sing}$; then removal of the compact $H^{D-1}$-null set $\Delta_{sing}\cap\bar B_R$ (Lemma 6.4) by cut-offs
$\varphi_\delta$ with $\int|\nabla\varphi_\delta|\le C_D\delta$, the error being at most $M_L\|\psi\|_\infty C_D\delta$ (F4); dominated convergence with
$|J|\le1$ and Cor. 6.3(a). Nothing there depends on the manifold. $\square$ [proved]

**Theorem 6.7 (pivotal identity; torus version) [TRANSPLANTED: Kostlan Theorem B / N096 §4].** Let $L\ge2$. Then $H^{D-1}(\Delta_{sing})=0$;
$N\in BV_{loc}\cap L^\infty$ with $DN=J\mathbf vH^{D-1}\llcorner\Delta_{reg}$, $\mathbf v(\xi)=Y(p(\xi))$, $|J|\le1$; $\Phi\in C([0,1])\cap C^1((0,1))$, and for
$0<t<1$
$$\Phi'(t)=\iint_{\Delta_{reg}\times\Delta_{reg}}J(\xi)J(\eta)\,k_L\big(p(\eta)-p(\xi)\big)\,\gamma_t(\xi,\eta)\,dH^{D-1}(\xi)\,dH^{D-1}(\eta),\qquad
\operatorname{Var}N=\int_0^1\Phi'(t)\,dt .$$
*Proof.* The first two items are Lemmas 6.4–6.6. The rest is Kostlan §4 (N096 §4) verbatim, which is a statement about a bounded $BV_{loc}$
function on $\mathbb R^D$: continuity of $\Phi$ ($\Delta$ is closed and Lebesgue-null, $N$ locally constant off $\Delta$, $|N|\le M_L$); the heat identity
$\partial_t\gamma_t=\sum_i\partial_{x_i}\partial_{y_i}\gamma_t$ with Gaussian bounds on compact $t$-intervals; two integrations by parts with
$DN=J\mathbf vH^{D-1}\llcorner\Delta_{reg}$ and $|DN|(B_R)\le C_LR^{D-1}$; and Mehler's formula for $\Phi'\ge0$ and $\int_0^1\Phi'=\operatorname{Var}N$.
Finally $\langle\mathbf v(\xi),\mathbf v(\eta)\rangle=\langle Y(p(\xi)),Y(p(\eta))\rangle=k_L(p(\xi)-p(\eta))=k_L(p(\eta)-p(\xi))$. The integrand is absolutely
integrable for $t<1$ since $|JJk_L|\le1$, $\gamma_t\le C_te^{-(|\xi|^2+|\eta|^2)/4}$ and Cor. 6.3(a). $\square$ [proved]

---

## 7. Two-point Kac–Rice bound

**Lemma 7.1 (Gaussian disintegration on a kernel) [TRANSPLANTED unchanged: Kostlan Lemma 5.1 / N096 Lemma 5.1].** Let $W\sim N(0,\Gamma)$ on
$\mathbb R^a$ with $\Gamma>0$ and density $\gamma_W$, $T:\mathbb R^a\to\mathbb R^b$ linear and onto, and $\varphi\ge0$ Borel. Then
$\int_{\ker T}\varphi\gamma_W\,dH^{a-b}=\sqrt{\det TT^*}\,p_{TW}(0)\,\mathbb E[\varphi(W)\mid TW=0]$ (Gaussian-regression version). [proved — N096]

**Proposition 7.2 (two-point formula) [TRANSPLANTED: Kostlan Prop. 5.2; constant recomputed].** Let $L\ge2$ and $0<t<1$. Then
$$\iint_{\Delta_{reg}^2}\big|k_L\big(p(\eta)-p(\xi)\big)\big|\,\gamma_t\,dH^{D-1}dH^{D-1}=\iint_{\mathbf M^2}|k_L(q-p)|\,p_t(p,q)\,dV(p)\,dV(q),$$
$$p_t(p,q):=(2\pi)^{-(m+1)}(\det\Sigma_t)^{-1/2}\,\mathbb E\big[|\det H_X(p)|\,|\det H_{X^t}(q)|\ \big|\ U_X(p)=0,\ U_{X^t}(q)=0\big],\qquad
\Sigma_t:=\begin{pmatrix}A&tB\\tB^T&A\end{pmatrix}.$$
*Proof.* On $\Delta_{reg}$, $C_0(\xi)=\{p(\xi)\}$, and $\Delta_{sing}$ is null (Lemma 6.4). Apply (★) in $\xi$ and then in $\eta$ (Tonelli), with factor
$\kappa_L^{-m/2}$ each time. Then apply Lemma 7.1 with $W=(X,X^t)$, $\Gamma=\begin{pmatrix}I&tI\\tI&I\end{pmatrix}>0$, $T=M(p)\oplus M(q)$ (onto by F1),
$\ker T=L_p\times L_q$, $TT^*=A\oplus A$, $\sqrt{\det TT^*}=\det A=\kappa_L^m$, and $TW=(U_X(p),U_{X^t}(q))$, whose covariance is $\Sigma_t$ because
$\operatorname{Cov}(X,X^t)=tI$; $p_{TW}(0)=(2\pi)^{-(m+1)}(\det\Sigma_t)^{-1/2}$. $\Sigma_t$ is invertible for $t<1$ (Lemma 7.4). The total constant is
$\kappa_L^{-m}\cdot\kappa_L^m=1$. $\square$ [proved]

**Lemma 7.3 (Hessian factor) [TRANSPLANTED: Kostlan Lemma 5.3′, variance bound $1$].** For all $p,q\in\mathbf M$ and $t\in(0,1)$ the conditional
expectation in $p_t$ is at most $c^H_m:=(m!)^2(2m-1)!!$.
*Proof.* Conditionally on $(U_X(p),U_{X^t}(q))=0$, $(H_X(p),H_{X^t}(q))$ is a centred Gaussian vector whose covariance is the unconditional one minus
a positive semidefinite matrix. So each entry has conditional variance $\le1$ (F2; $X^t\sim N(0,I_D)$). For an $m\times m$ matrix $H$ with centred
Gaussian entries of variance $\le1$, $\mathbb E(\det H)^2\le m!\sum_\pi\prod_i(\mathbb EH_{i\pi(i)}^{2m})^{1/m}\le(m!)^2(2m-1)!!$ (Cauchy–Schwarz over the $m!$
terms, Hölder over the $m$ factors). Cauchy–Schwarz for the product of the two determinants. $\square$ [proved]

**Lemma 7.4 (time integral) [TRANSPLANTED: Kostlan Lemma 5.4′, applied to $\tilde S$].** For all $p,q$ with $\tilde\sigma_2(p,q)>0$,
$$\det\Sigma_t=\kappa_L^{2m}\prod_{i=1}^{m+1}\big(1-t^2+t^2\tilde\sigma_i\big),\qquad \int_0^1(\det\Sigma_t)^{-1/2}dt\le\kappa_L^{-m}\,C^{(1)}_m\,\tilde\sigma_2^{-\frac{m-1}2},$$
with $C^{(1)}_m=\frac12(\frac43)^{(m+1)/2}+2^m\int_0^\infty(1+u^2)^{-m/2}du$ (finite for $m\ge2$).
*Proof.* $\Sigma_t=\operatorname{diag}(A^{1/2},A^{1/2})\begin{pmatrix}I&t\tilde B\\t\tilde B^T&I\end{pmatrix}\operatorname{diag}(A^{1/2},A^{1/2})$, so by the Schur complement
$\det\Sigma_t=(\det A)^2\det(I-t^2\tilde B^T\tilde B)=\kappa_L^{2m}\det\big((1-t^2)I+t^2\tilde S\big)$. The integral bound is Kostlan Lemma 5.4′, a statement
about a symmetric matrix $\tilde S=I-\tilde B^T\tilde B$ with spectrum in $[0,1]$: verbatim. $\square$ [proved]

---

## 8. Two-point non-degeneracy on the torus [NEW]

By F3 the spectrum of $\tilde S(p,q)$ depends only on $w:=q-p$; we write $\tilde S(w)$, $\tilde\sigma_i(w)$ and always take the representative
$w\in Q_L$, so that $|w|$ is the torus distance. Write $\Sigma_1(w):=\begin{pmatrix}A&B\\B^T&A\end{pmatrix}$, the Gram matrix of the rows of
$\binom{M(p)}{M(q)}$; by Lemma 7.4 at $t=1$, $\det\Sigma_1=\kappa_L^{2m}\det\tilde S$. By the spectral calculus (which uses only that $\mu$ is a
symmetric probability measure), for $z=(\alpha,a,\beta,b)\in\mathbb R^{1+m+1+m}$
$$z^T\Sigma_1(w)z=\int\big|\phi_z(\lambda)\big|^2d\mu(\lambda),\qquad \phi_z(\lambda):=\alpha+i\,a\cdot\lambda+(\beta+i\,b\cdot\lambda)\,e^{i\lambda\cdot w},\tag{8.0}$$
with $\mu=\mu_L$; the same formula with $\mu=\mu_\infty$ defines the limit objects $\Sigma_{1,\infty},A_\infty,B_\infty,\tilde S_\infty$.

**Lemma 8.1 (full two-point rank for every $L\ge2$).** Let $L\ge2$ (either cutoff) and $w\in\mathbf M\setminus\{0\}$. Then $\Sigma_1(w)>0$, i.e. the
$2m+2$ functionals $U_\xi(p),U_\xi(p+w)$ are linearly independent; equivalently $\tilde\sigma_1(w)>0$.

*Proof.* By (8.0) it suffices to show: if $\phi_z(k/L)=0$ for all $k\in\Lambda_L$, then $z=0$. Put $\theta:=w/L\in\mathbb R^m/2\pi\mathbb Z^m$, $\theta\ne0$, and
$a':=a/L$, $b':=b/L$. The hypothesis reads
$$g(k):=\alpha+i\,a'\cdot k+(\beta+i\,b'\cdot k)\,e^{ik\cdot\theta}=0\qquad(k\in\Lambda_L).$$
- *Step 1.* $k=0$: $\alpha+\beta=0$.
- *Step 2.* Pick $j$ with $\omega:=e^{i\theta_j}\ne1$ (it exists since $\theta\ne0$). For $s\in\{-1,0,1,2\}$, $se_j\in\Lambda_L$ ($L\ge2$), so
  $h(s):=\alpha+ia'_js+(\beta+ib'_js)\omega^s$ vanishes there. Defined on all of $\mathbb Z$, $h$ solves the order-4 linear recurrence with characteristic
  polynomial $(z-1)^2(z-\omega)^2$ (constant term $\omega^2\ne0$), so it is determined by four consecutive values and $h\equiv0$ on $\mathbb Z$. The functions
  $1,s,\omega^s,s\omega^s$ are linearly independent on $\mathbb Z$: if $c_1+c_2s=-(c_3+c_4s)\omega^s$ for all $s$ with $(c_3,c_4)\ne0$, then $\omega^s$ equals a
  rational function of $s$ for large $s$, so it converges to some $\ell$ with $|\ell|=1$, and $\omega=\omega^{s+1}/\omega^s\to1$, a contradiction; so $c_3=c_4=0$
  and then $c_1=c_2=0$. Hence $\alpha=\beta=0$ and $a'_j=b'_j=0$.
- *Step 3.* Step 2 applies to every $j$ with $e^{i\theta_j}\ne1$.
- *Step 4.* Let $e^{i\theta_{j'}}=1$. Then $g(e_{j'})=i(a'_{j'}+b'_{j'})=0$. With $j$ from Step 2 and $k=e_j+e_{j'}\in\Lambda_L$ ($L\ge2$):
  $g(k)=ia'_{j'}+ib'_{j'}\omega=ia'_{j'}(1-\omega)=0$, so $a'_{j'}=b'_{j'}=0$.

So $z=0$. $\square$ [proved]

(For the ball with $L=1$ the lemma fails: $\Lambda_1=\{0,\pm e_j\}$. This is why $L\ge2$ is assumed in §§6–8; $L=1$ is covered by F4.)

**Lemma 8.2 (limit measures).** Let $\mu_\infty$ be the normalized Lebesgue measure on $\mathcal K:=[-1,1]^m$ (cube) or $\mathcal K:=\bar B$ (ball), and
$k_\infty(w):=\int e^{i\lambda\cdot w}d\mu_\infty$.
- (a) $\int g\,d\mu_L\to\int g\,d\mu_\infty$ for every continuous $g$ on $[-1,1]^m$; in particular all moments converge and $\kappa_L\to\kappa_\infty$, which is
  $\frac13$ (cube) and $\frac1{m+2}$ (ball). For every $R<\infty$, $\sup_{|w|\le R}\max_{|\alpha|\le2}|\partial^\alpha k_L(w)-\partial^\alpha k_\infty(w)|\to0$, and hence
  $\sup_{|w|\le R}\|\tilde S_L(w)-\tilde S_\infty(w)\|\to0$.
- (b) $\tilde S_\infty(w)$ is positive definite for every $w\in\mathbb R^m\setminus\{0\}$.

*Proof.* (a) $\mathcal K$ is a compact Jordan-measurable set, so Riemann sums give $L^{-m}\sum_{k\in\mathbb Z^m\cap L\mathcal K}g(k/L)\to\int_{\mathcal K}g$; with $g=1$,
$L^{-m}D\to|\mathcal K|$; divide. The values of $\kappa_\infty$: $\frac12\int_{-1}^1\lambda^2d\lambda=\frac13$; $\frac1m\int_B|\lambda|^2d\lambda/|B|=\frac1{m+2}$. The family
$\{\lambda\mapsto(i\lambda)^\alpha e^{i\lambda\cdot w}:|w|\le R,|\alpha|\le2\}$ is bounded and equicontinuous on $[-1,1]^m$, hence precompact in $C([-1,1]^m)$, and weak
convergence is uniform on precompact families (if witnesses $g_L$ violated it along a subsequence, pass to $g_L\to g^*$ uniformly; then
$\int g_Ld(\mu_L-\mu_\infty)=\int g^*d(\mu_L-\mu_\infty)+O(\|g_L-g^*\|_\infty)\to0$). The entries of $\tilde S$ are polynomials in $\partial^\alpha k(w)$
($|\alpha|\le2$, all bounded by $1$) and $\kappa^{-1/2}$, $\kappa\in[\kappa_*,1]$, so they converge uniformly too.
(b) $\det\Sigma_{1,\infty}=\kappa_\infty^{2m}\det\tilde S_\infty$, so it suffices that $z^T\Sigma_{1,\infty}z>0$ for $z\ne0$. If $\int|\phi_z|^2d\mu_\infty=0$, then
$\phi_z=0$ on $\operatorname{supp}\mu_\infty=\mathcal K$ (continuity), which has interior; $\phi_z$ is real-analytic on $\mathbb R^m$, so $\phi_z\equiv0$. On the line
$\lambda=s\hat w$ ($\hat w:=w/|w|$): $\alpha+is\,a\cdot\hat w+(\beta+is\,b\cdot\hat w)e^{is|w|}=0$ for all $s\in\mathbb R$; since $1,s,e^{is|w|},se^{is|w|}$ are linearly
independent on $\mathbb R$ ($e^{is|w|}$ does not converge as $s\to\infty$), $\alpha=\beta=0$ and $a\cdot\hat w=b\cdot\hat w=0$. For $v\perp w$, on $\lambda=v+s\hat w$:
$i\,a\cdot v+i\,(b\cdot v)e^{is|w|}=0$ for all $s$, so $a\cdot v=b\cdot v=0$. Thus $z=0$. $\square$ [proved]

**Lemma 8.3 (near diagonal).** There are $\gamma_*>0$ and $\rho_0:=\min(1,\sqrt{\gamma_*}\,m^{-3/2})$, depending only on $m$ and the cutoff type, such
that for all $L\ge2$ and $0<|w|\le\rho_0$: $\tilde\sigma_2(w)\ge\frac{\gamma_*}4|w|^2$.

*Proof.* For unit vectors $\hat a,\hat b$ let $q_{\hat a,\hat b}(\lambda):=(\lambda\cdot\hat a)(\lambda\cdot\hat b)$, $\gamma_L:=\min_{\hat a,\hat b}\operatorname{Var}_{\mu_L}(q_{\hat a,\hat b})$ and
$\gamma_*:=\inf_{L\ge2}\gamma_L$.

*Claim: $\gamma_*>0$.* (i) For each $L\ge2$ the minimum is attained (continuity, compactness). If it were $0$, $q:=q_{\hat a,\hat b}$ would be constant on
$\operatorname{supp}\mu_L=\Lambda_L/L\ni0$, hence would vanish at $e_i/L$ and $(e_i+e_j)/L$ for all $i\ne j$ (these lie in $\Lambda_L/L$ as $L\ge2$). A quadratic form
vanishing at all $e_i$ and $e_i+e_j$ is zero ($Q(e_i)=Q_{ii}$, $Q(e_i+e_j)=Q_{ii}+Q_{jj}+2Q_{ij}$), but $q$ is a product of two non-zero linear forms, hence a
non-zero polynomial. So $\gamma_L>0$. (ii) $\operatorname{Var}_\mu(q_{\hat a,\hat b})=\int q^2d\mu-(\int q\,d\mu)^2$ is a polynomial in the moments of $\mu$ of orders $2$
and $4$, with coefficients bounded uniformly in $(\hat a,\hat b)$; by Lemma 8.2(a) it converges uniformly in $(\hat a,\hat b)$, so $\gamma_L\to\gamma_\infty:=\min\operatorname{Var}_{\mu_\infty}(q_{\hat a,\hat b})$.
$\gamma_\infty>0$, because $q$ is a non-constant polynomial, hence non-constant on the interior of $\mathcal K$, where $\mu_\infty$ has positive density. So
$\gamma_L\ge\gamma_\infty/2$ for $L>L_1$, and $\gamma_*\ge\min(\gamma_2,\dots,\gamma_{L_1},\gamma_\infty/2)>0$.

*Main estimate.* Take $p=0$ (F3), $0<|w|\le\rho_0$ and $z=(0,v)$, $v\ne0$. Then $z^TSz=\operatorname{Var}(v\cdot\nabla F(w)\mid U(0))$ with $F=f_X$. Let $\mathcal P$ be
the $L^2(\mathbb P)$-orthogonal projection onto the span of the entries of $U(0)$; for $Z$ in the Gaussian space,
$\operatorname{Var}(Z\mid U(0))^{1/2}=\|(I-\mathcal P)Z\|_2$. Taylor's formula along $s\mapsto sw$ gives $v\cdot\nabla F(w)=v\cdot\nabla F(0)+Q+R$ with
$Q:=w^T\nabla^2F(0)v$ and $R:=\int_0^1(1-s)\sum_{ijl}w_iw_jv_l\,\partial_{ijl}F(sw)\,ds$; by F2 and Minkowski's inequality, $\|R\|_2\le\frac12m^{3/2}|w|^2|v|$.
Since $v\cdot\nabla F(0)\in\operatorname{ran}\mathcal P$ and $I-\mathcal P$ is a contraction,
$$\sqrt{z^TSz}\ \ge\ \|(I-\mathcal P)Q\|_2-\|R\|_2 .$$
By the spectral calculus, $\operatorname{Cov}(Q,\partial_lF(0))=0$ (odd order), $\operatorname{Cov}(Q,F(0))=-\int q_{w,v}d\mu_L$ and $\operatorname{Var}Q=\int q_{w,v}^2d\mu_L$, where
$q_{w,v}(\lambda):=(\lambda\cdot w)(\lambda\cdot v)$; with $A=\operatorname{diag}(1,\kappa_LI)$ this gives
$$\|(I-\mathcal P)Q\|_2^2=\operatorname{Var}_{\mu_L}(q_{w,v})=|w|^2|v|^2\operatorname{Var}_{\mu_L}(q_{\hat w,\hat v})\ge\gamma_*|w|^2|v|^2 .$$
So $\sqrt{z^TSz}\ge\sqrt{\gamma_*}|w||v|-\frac12m^{3/2}|w|^2|v|\ge\frac12\sqrt{\gamma_*}|w||v|$ for $|w|\le\rho_0$. The subspace $V:=\{0\}\times\mathbb R^m$ has dimension $m$
and $A^{1/2}V=V$; by Courant–Fischer,
$$\tilde\sigma_2\ \ge\ \min_{y\in V\setminus0}\frac{y^T\tilde Sy}{|y|^2}=\min_{z\in V\setminus0}\frac{z^TSz}{z^TAz}\ \ge\ \min_{v\ne0}\frac{\gamma_*|w|^2|v|^2/4}{\kappa_L|v|^2}\ \ge\ \frac{\gamma_*}4|w|^2,$$
using $\kappa_L\le1$. $\square$ [proved]
[numerical] $\min_{0<|w|\le1}\tilde\sigma_2/|w|^2$ is $0.126$–$0.160$ (cube) and $0.069$–$0.154$ (ball) for $2\le L\le64$; $\tilde\sigma_1\asymp|w|^6$
near $0$ (log-slope $6.00$) (`code_A/two_point.py`). As in Kostlan, only $\tilde\sigma_2$ enters.

**Lemma 8.4 (derivative decay, uniform in $L$).** For all $L\ge1$, $w\in Q_L\setminus\{0\}$ and multi-indices $|\alpha|\le2$,
$$|\partial^\alpha k_L(w)|\ \le\ \frac{C_2}{|w|_\infty},\qquad C_2:=3\pi\cdot3^{m-1}m^{m/2}\quad(\text{for the cube }C_2=\tfrac{3\pi}2\text{ suffices}).$$
*Proof.* $\partial^\alpha k_L(w)=\frac1D\sum_{k\in\Lambda_L}(ik/L)^\alpha e^{ik\cdot w/L}$. By the $\mathcal B_m$-symmetry assume $|w_1|=|w|_\infty>0$, and write
$k=(k_1,k')$. For each $k'$ the fibre $\{k_1:(k_1,k')\in\Lambda_L\}$ is $\{-a,\dots,a\}$ with $a=a(k')\le L$, or empty, and
$$\partial^\alpha k_L(w)=\frac1D\sum_{k'}\Big(\prod_{j\ge2}(ik_j/L)^{\alpha_j}\Big)e^{ik'\cdot w'/L}\sum_{s=-a}^{a}c_s\,e^{is\theta},\qquad c_s:=(is/L)^{\alpha_1},\ \ \theta:=w_1/L\in[-\pi,\pi]\setminus\{0\}.$$
Summation by parts with $E_t:=\sum_{s=-a}^te^{is\theta}$ gives $\sum_sc_se^{is\theta}=c_aE_a-\sum_{s=-a}^{a-1}(c_{s+1}-c_s)E_s$, and
$|E_t|=|e^{i(t+1)\theta}-e^{-ia\theta}|/|e^{i\theta}-1|\le1/|\sin(\theta/2)|\le\pi/|\theta|$. Since $\alpha_1\le2$ and $|s|\le a\le L$, $|c_a|\le1$ and
$\sum|c_{s+1}-c_s|\le2$ ($|c_s|=(|s|/L)^{\alpha_1}$ is monotone on each side of $0$, and $c_s$ is real or purely imaginary). So the inner sum is at most
$3\pi L/|w_1|$. Also $|k_j/L|\le1$, and there are at most $(2L+1)^{m-1}$ values of $k'$. Hence $|\partial^\alpha k_L(w)|\le3\pi\,L(2L+1)^{m-1}/(D|w_1|)$. For the
cube $L(2L+1)^{m-1}/D=L/(2L+1)<\frac12$; for the ball $D\ge(L/\sqrt m)^m$ and $(2L+1)^{m-1}\le(3L)^{m-1}$. $\square$ [proved]
[numerical] $\max_{w\in Q_L}|w|_\infty\max_{|\alpha|\le2}|\partial^\alpha k_L(w)|$ is $1.58$–$1.88$ (cube) and $1.13$–$2.42$ (ball), $2\le L\le64$.

**Lemma 8.5 (far range).** Let $R_0:=2(m+1)\sqrt m\,C_2/\kappa_*$. For all $L\ge1$ and $w\in Q_L$ with $|w|\ge R_0$: $\|\tilde B(w)\|\le\frac12$, hence
$\tilde S(w)\ge\frac34I$ and $\tilde\sigma_1(w)\ge\frac34$.
*Proof.* By (5.1) and F1, the entries of $\tilde B=A^{-1/2}BA^{-1/2}$ are $k_L$, $\pm\kappa_L^{-1/2}\partial_jk_L$ and $-\kappa_L^{-1}\partial_{ij}k_L$ at $w$. By Lemma 8.4
and $|w|_\infty\ge|w|/\sqrt m$, each is at most $\kappa_*^{-1}C_2\sqrt m/|w|$ in absolute value. The operator norm is at most the Frobenius norm, at most
$(m+1)$ times the largest entry: $\|\tilde B\|\le(m+1)\sqrt m\,C_2/(\kappa_*|w|)\le\frac12$. Then $\tilde S=I-\tilde B^T\tilde B\ge(1-\|\tilde B\|^2)I$. $\square$ [proved]

**Lemma 8.6 (middle range).** There is $c_3>0$ such that for all $L\ge2$ and $w\in Q_L$ with $\rho_0\le|w|\le R_0$: $\tilde\sigma_1(w)\ge c_3$.
*Proof.* On the compact annulus $\mathcal A:=\{\rho_0\le|w|\le R_0\}$, $w\mapsto\tilde\sigma_1(\tilde S_\infty(w))$ is continuous and positive (Lemma 8.2(b)), so it is
$\ge2c_3'>0$. Eigenvalues are $1$-Lipschitz in the operator norm (Weyl), so by Lemma 8.2(a) there is $L_2$ with $\tilde\sigma_1(\tilde S_L(w))\ge c_3'$ for
$L\ge L_2$ and $w\in\mathcal A$. For each of the finitely many $2\le L<L_2$, the set $\{w\in Q_L:|w|\ge\rho_0\}$ is compact and consists of non-zero points
of $\mathbf M$, and $\tilde\sigma_1$ is continuous and positive on it (Lemma 8.1); call its minimum $c_{3,L}>0$. Take $c_3:=\min(c_3',c_{3,2},\dots,c_{3,L_2-1})$.
$\square$ [proved — not effective: $c_3$ comes from compactness]

**Corollary 8.7 (uniform two-point bound).** For all $L\ge2$ and $w\in Q_L\setminus\{0\}$,
$$\tilde\sigma_2(w)\ge c_5\min(|w|,1)^2,\qquad c_5:=\min\big(\tfrac{\gamma_*}4,c_3,\tfrac34\big),$$
and therefore (Lemma 7.4) $\int_0^1(\det\Sigma_t(w))^{-1/2}dt\le C_6'\max(1,|w|^{1-m})$ with $C_6':=\kappa_*^{-m}C^{(1)}_mc_5^{-(m-1)/2}$.
*Proof.* $|w|\le\rho_0$: Lemma 8.3 ($\rho_0\le1$). $\rho_0\le|w|\le R_0$: $\tilde\sigma_2\ge\tilde\sigma_1\ge c_3$ (Lemma 8.6). $|w|\ge R_0$: $\tilde\sigma_2\ge\frac34$
(Lemma 8.5). In the last two cases $\min(|w|,1)^2\le1$. $\square$ [proved]

**Remark 8.8 (the check "$K_L$ small but its derivatives not").** Along a coordinate axis the cube kernel is
$k_L(w_1e_1)=\frac{\sin((L+\frac12)w_1/L)}{(2L+1)\sin(w_1/2L)}\approx\frac{\sin w_1}{w_1}$, which vanishes at $w_1=\pi$ while $\partial_1k_L\approx-1/\pi$ there; the
correlations decay only like $1/|w|$ along axes. None of the bounds above uses smallness of $k_L$: in the middle range the two-point vector
is non-degenerate whatever the value of $k_L$ (Lemmas 8.1, 8.2(b), 8.6), and in the far range **all** of $k_L,\nabla k_L,\nabla^2k_L$ are
$O(1/|w|_\infty)$ uniformly in $L$ (Lemma 8.4). So the time-integrated two-point density satisfies $\int_0^1p_t\,dt\le C\max(1,|w|^{1-m})$
uniformly in $L$ and $w$ (Cor. 8.7 with Lemma 7.3); it is bounded in the middle and far ranges, and the only singularity is the integrable
diagonal one. [proved] [numerical] At the grid points of $Q_L$ with $|w|\ge1$ and $|k_L(w)|<0.02$: $\max|\nabla k_L|/\sqrt{\kappa_L}=0.54$ (cube) and
$0.39$ (ball), with $\min\tilde\sigma_1=0.13$ (cube) and $0.25$ (ball), stable for $16\le L\le64$; $\min_{|w|\ge1}\tilde\sigma_1\approx10^{-3}$ (cube),
$2\cdot10^{-4}$ (ball), attained near $|w|=1$ where $\tilde\sigma_1\asymp|w|^6$; $\min_{|w|\ge1}\tilde\sigma_2=0.15$ (cube), $0.18$ (ball).

---

## 9. Kernel $L^1$ norms [NEW for this problem; classical facts]

$\|K_L\|_1:=\int_{[-\pi,\pi]^m}|K_L(x)|\,dx$.

**Lemma 9.1 (cube cutoff).** For $L\ge1$, $\|K_L\|_1\le\Big(\dfrac{2\pi(1+\log(2L+1))}{2L+1}\Big)^m$; hence $L^m\|K_L\|_1\le\big(\pi(1+\log(2L+1))\big)^m\le(3\pi)^m(1+\log L)^m$.
*Proof.* $K_L(x)=\prod_jd_L(x_j)$ with $d_L(\theta):=\frac1{2L+1}\sum_{|s|\le L}e^{is\theta}$. $|d_L|\le1$, and for $0<|\theta|\le\pi$,
$|\sum_{|s|\le L}e^{is\theta}|\le1/|\sin(\theta/2)|\le\pi/|\theta|$. So
$\int_{-\pi}^\pi|d_L|\le\frac2{2L+1}\big(\int_0^{\pi/(2L+1)}(2L+1)\,d\theta+\int_{\pi/(2L+1)}^\pi\frac\pi\theta d\theta\big)=\frac{2\pi(1+\log(2L+1))}{2L+1}$; Fubini. Finally
$\frac{2L}{2L+1}<1$ and $1+\log(2L+1)\le1+\log3+\log L\le3(1+\log L)$. $\square$ [proved — elementary]
(The matching lower bound $\|K_L\|_1\ge c_m(\log L/L)^m$ follows from the classical Lebesgue constants $\frac1{2\pi}\int|D_L|=\frac4{\pi^2}\log L+O(1)$; not
needed. [conditional on the classical asymptotics, cited; not used in any proof])

**Lemma 9.2 (ball cutoff).** There is $C_m$ with $\|K_L\|_1\le C_mL^{-(m+1)/2}$ for all $L\ge1$.
*Proof.* For $L<\sqrt m$ use $\|K_L\|_1\le(2\pi)^m$. Let $L\ge\sqrt m$, $\mathcal D_L(x):=\sum_{|k|\le L}e^{ik\cdot x}=DK_L(x)$, and $\hat g(x):=\int g(u)e^{iu\cdot x}du$.
(Yudin's trick.) With $A_L:=\bigcup_{|k|\le L}(k+[-\frac12,\frac12)^m)$ (disjoint cubes),
$$\widehat{\chi_{A_L}}(x)=\mathcal D_L(x)\,\Pi(x),\qquad \Pi(x):=\prod_{j=1}^m\frac{\sin(x_j/2)}{x_j/2}\ \ge\ (2/\pi)^m\quad\text{on }[-\pi,\pi]^m .$$
So on $[-\pi,\pi]^m$, $|\mathcal D_L|\le(\pi/2)^m\big(|\widehat{\chi_{B_L}}|+|\widehat{\chi_{A_L}-\chi_{B_L}}|\big)$ with $B_L:=\{|u|\le L\}$.
- *Boundary layer.* If $u\in A_L\setminus B_L$ then $u\in k+[-\frac12,\frac12)^m$ with $|k|\le L$, so $|u|\le L+\frac{\sqrt m}2$; if $u\in B_L\setminus A_L$, the cube of the
  tiling containing $u$ has centre $k$ with $|k|>L$, so $|u|>L-\frac{\sqrt m}2$. Hence $|A_L\triangle B_L|\le|\mathbb S^{m-1}|\sqrt m\,(L+\frac{\sqrt m}2)^{m-1}\le C_mL^{m-1}$.
  By Cauchy–Schwarz on $[-\pi,\pi]^m$ and Plancherel ($\int_{\mathbb R^m}|\hat g|^2=(2\pi)^m\|g\|_2^2$),
  $\int_{[-\pi,\pi]^m}|\widehat{\chi_{A_L}-\chi_{B_L}}|\le(2\pi)^m|A_L\triangle B_L|^{1/2}\le C_mL^{(m-1)/2}$.
- *Ball.* $\widehat{\chi_{B_L}}(x)=L^m\widehat{\chi_{B_1}}(Lx)$ and $\widehat{\chi_{B_1}}(y)=(2\pi)^{m/2}|y|^{-m/2}J_{m/2}(|y|)$ [SW, Ch. IV §3], [Gra, App. B]. With
  $|J_\nu(r)|\le C_\nu r^{-1/2}$ for $r\ge1$ [Gra, App. B] and $|\widehat{\chi_{B_1}}|\le|B_1|$: $|\widehat{\chi_{B_1}}(y)|\le C_m\min(1,|y|^{-(m+1)/2})$. So
  $\int_{[-\pi,\pi]^m}|\widehat{\chi_{B_L}}|=\int_{[-\pi L,\pi L]^m}|\widehat{\chi_{B_1}}|\le C_m\big(1+\int_1^{\pi\sqrt mL}r^{-\frac{m+1}2}r^{m-1}dr\big)\le C_mL^{(m-1)/2}$ (as $m\ge2$).

Thus $\|\mathcal D_L\|_{L^1([-\pi,\pi]^m)}\le C_mL^{(m-1)/2}$, and $\|K_L\|_1=\|\mathcal D_L\|_1/D\le C_mL^{(m-1)/2}(\sqrt m/L)^m$. $\square$ [proved — classical
argument of Yudin [Y75], written out] (The matching lower bound $\|\mathcal D_L\|_1\ge c_mL^{(m-1)/2}$ is classical, Il'in/Babenko; see [Lif, Thm 1.1].
Not needed. [conditional on [Lif, Thm 1.1]; not used in any proof])

**Lemma 9.3 (any frequency set).** $\|K_L\|_1\le(2\pi)^mD^{-1/2}$.
*Proof.* Parseval: $\int_{[-\pi,\pi]^m}|DK_L|^2=(2\pi)^mD$, so $\|K_L\|_2=(2\pi)^{m/2}D^{-1/2}$; Cauchy–Schwarz. $\square$ [proved — trivial]

[numerical] (`code_A/kernel_l1.py`, `out/kernel_l1.txt`) Ball: $L^{3/2}\|K_L\|_1=23.3,24.2,24.6,24.9,25.1,25.4,25.6$ for $L=4,\dots,256$ ($m=2$);
$L^2\|K_L\|_1=111.2,109.6,108.9,108.9$ for $L=4,\dots,32$ ($m=3$). Cube ($m=2$): $L^2\|K_L\|_1=27.6,40.0,53.7,68.8,85.1,102.7,121.7,142.2,164.1$
for $L=2^2,\dots,2^{10}$, growing like $(\log L)^2$; the bound of Lemma 9.1 holds with room (e.g. $1.57\cdot10^{-4}$ vs $7.0\cdot10^{-4}$ at
$L=1024$).

---

## 10. Proofs of Theorem A and Theorems 1, 2

**Proof of Theorem A.** *Case $L=1$.* By F4, $N\le M_1$ almost surely, so $\operatorname{Var}N\le M_1^2$.

*Case $L\ge2$.* By Theorem 6.7 with $|J|\le1$, Prop. 7.2, Lemma 7.3 and Tonelli,
$$\operatorname{Var}N=\int_0^1\Phi'\le\int_0^1\!\!\iint_{\Delta_{reg}^2}|k_L(p(\eta)-p(\xi))|\gamma_t\,dt=\int_0^1\!\!\iint_{\mathbf M^2}|k_L(q-p)|\,p_t(p,q)\,dt
\le\frac{c^H_m}{(2\pi)^{m+1}}\iint_{\mathbf M^2}|k_L(q-p)|\,\mathcal J(q-p)\,dV(p)\,dV(q),$$
where $\mathcal J(w):=\int_0^1(\det\Sigma_t(w))^{-1/2}dt$ (F3). The map $(p,q)\mapsto(p,q-p)$ preserves $dV\otimes dV$ on $\mathbf M^2$, and $Q_L$ is a fundamental domain; by
Cor. 8.7 and $|k_L|\le1$,
$$\operatorname{Var}N\le\frac{c^H_mC_6'}{(2\pi)^{m+1}}(2\pi L)^m\int_{Q_L}|k_L(w)|\max(1,|w|^{1-m})\,dw
\le C\,L^m\Big(\int_{|w|\le1}|w|^{1-m}dw+\int_{Q_L}|k_L(w)|\,dw\Big)=C\,L^m\big(|\mathbb S^{m-1}|+L^m\|K_L\|_1\big),$$
using $k_L(Lx)=K_L(x)$. Take $C_m:=\max\big(M_1^2,\ C\max(|\mathbb S^{m-1}|,1)\big)$. $\square$ [proved]

**Proof of Theorem 1.** Theorem A and Lemma 9.1: $\operatorname{Var}N\le C_mL^m\big(1+(3\pi)^m(1+\log L)^m\big)\le C_m'L^m(1+\log L)^m$. $\square$ [proved]

**Proof of Theorem 2.** Theorem A and Lemma 9.2: $\operatorname{Var}N\le C_mL^m(1+C_m''L^{(m-1)/2})\le C_m'L^{(3m-1)/2}$. $\square$ [proved]

**Remark 10.1 (other frequency sets).** The proof uses only: $\mathcal B_m$-invariance of $\Lambda_L$; axis fibres that are symmetric integer intervals;
$\Lambda_L\subset[-L,L]^m$ and $D\ge c\,L^m$; $\{0,\pm e_j,\pm2e_j,\pm e_i\pm e_j\}\subset\Lambda_L$ for $L\ge L_0$; and Riemann-sum convergence of $\mu_L$ to a measure
whose support has interior. For $\Lambda_L=\mathbb Z^m\cap L\mathcal K$ with $\mathcal K$ a $\mathcal B_m$-invariant convex body, $[-a,a]^m\subset\mathcal K\subset[-1,1]^m$, all of these
hold, and Theorem A plus Lemma 9.3 gives $\operatorname{Var}N\le C_{\mathcal K}L^{3m/2}$. [proved — same proof; constants depend on $\mathcal K$; not audited separately]

---

## 11. What NS16 Theorem 3 gives

**Proposition 11.1.** For the NS16 ensemble (cube cutoff), $\operatorname{Var}N(f_L)=o(L^{2m})$; NS16 gives no rate.
[proved, given NS16 Theorem 3(i) and the refined Bézout bound, both cited]

*Proof.* (1) *A.s. bound $N\le C_mL^m$.* The map $(x,\xi)\mapsto\nabla f_\xi(x)$ is a submersion in $\xi$ (its $\xi$-derivative $\xi'\mapsto(\langle\partial_jY(x),\xi'\rangle)_j$ is
onto by F1), so by parametric transversality, for a.e. $\xi$, $f_\xi$ is a Morse function, and $\xi\notin\Delta$. For such $\xi$:
- each nodal domain (component of $\mathbf M\setminus Z(f_\xi)$) contains an interior extremum of $|f_\xi|$, a critical point; so the number $\mathcal V$ of nodal domains is at
  most $\#\operatorname{Crit}(f_\xi)$;
- Mayer–Vietoris for $\mathbf M=U\cup(\mathbf M\setminus Z)$, $U$ a tubular neighbourhood of $Z$: $H_1(\mathbf M)\to H_0(U\cap(\mathbf M\setminus Z))\to H_0(U)\oplus H_0(\mathbf M\setminus Z)\to H_0(\mathbf M)\to0$
  gives $2N-r=N+\mathcal V-1$ with $r\le b_1(\mathbf M)=m$, so $N\le\mathcal V+m-1$;
- the critical points are the real points of $V_0\cap\{P_1=\dots=P_m=0\}$ in $\mathbb R^{2m}$, where $\partial_jf_\xi=P_j\circ\Theta$ (F4) with $\deg P_j\le mL$. Each
  non-degenerate critical point $u_0$ gives a non-degenerate, hence isolated, solution $y_0=\Theta(u_0)$ in $\mathbb C^{2m}$ of the $2m$ equations $P_j=0$,
  $c_j^2+s_j^2=1$: the differentials $d(c_j^2+s_j^2)$ are independent and vanish on $T_{y_0}V_0$, while the $dP_j$ restricted to $T_{y_0}V_0=d\Theta(T_{u_0}\mathbf M)$
  are $d(\partial_jf_\xi)(u_0)\circ d\Theta^{-1}$, independent because $H_\xi(u_0)$ is invertible; so the real Jacobian matrix of the system at $y_0$ is
  invertible, and the holomorphic inverse function theorem applies. By the refined Bézout theorem [Ful, Example 8.4.6] there are at most
  $(mL)^m2^m$ isolated solutions.
So $N\le(2mL)^m+m-1$ a.s.
(2) NS16 Theorem 3(i) (`thm:manifold`) with $\phi\equiv1\in C_0(\mathbb T^m)$, for this ensemble (listed in NS16 §2.1 among the examples to which
Theorem 3 applies): $\mathbb E^*|N(f_L)/L^m-\bar n|\to0$ with $\bar n:=n_\infty(\mathbb T^m)$.
(3) $\operatorname{Var}(N/L^m)\le\mathbb E(N/L^m-\bar n)^2\le\big((2m)^m+m+\bar n\big)\,\mathbb E|N/L^m-\bar n|\to0$. $\square$

NS16's proof (Theorem 1 via ergodicity and a sandwich of local counts) gives no rate for the $L^1$ convergence, so no power saving. The
remark after NS16 Theorem 2 ($L^q$ convergence for some $q(m)>1$, "without any essential change in the proof") does not give a rate either. So
Theorem 1 is the first quantitative bound; for the ball cutoff Theorem 2 directly gives a rate. [proved — reading of NS16]

---

## 12. Numerics [numerical — evidence only; no step of any proof depends on it]

Code in `code_A/` (Python 3 with numpy and scipy; run under `nice -n 10`, at most 2 cores), $m=2$ unless stated:
- `kernel_l1.py` → `out/kernel_l1.txt`: $\|K_L\|_1$ by FFT quadrature (two grid sizes for the ball);
- `two_point.py` → `out/two_point.txt`: spectra of $\tilde S(w)$ on $Q_L$ (direct sums near $0$, FFT grid of step $\pi/4$ elsewhere);
- `nodal_count.py`, `test_count.py` → `out/test_count.txt`: component counting on the torus;
- `mc_var.py` → `out/mc_cube.jsonl`, `out/mc_ball.jsonl`: Monte Carlo of $\mathbb EN$ and $\operatorname{Var}N$.

**12.1 Kernel norms** (`out/kernel_l1.txt`).

| $L$ | 4 | 8 | 16 | 32 | 64 | 128 | 256 | 512 | 1024 |
|---|---|---|---|---|---|---|---|---|---|
| cube, $m=2$: $L^2\lVert K_L\rVert_1$ | 27.6 | 40.0 | 53.7 | 68.8 | 85.1 | 102.7 | 121.7 | 142.2 | 164.1 |
| cube, $m=3$: $L^3\lVert K_L\rVert_1/\log^3L$ | 54.3 | 28.1 | 18.5 | 13.7 | 10.9 | 9.1 | 7.9 | 7.0 | 6.3 |
| ball, $m=2$: $L^{3/2}\lVert K_L\rVert_1$ | 23.3 | 24.2 | 24.6 | 24.9 | 25.1 | 25.4 | 25.6 | | |
| ball, $m=3$: $L^2\lVert K_L\rVert_1$ | 111.2 | 109.6 | 108.9 | 108.9 | | | | | |

The cube norms grow like $\log^mL$ (the ratio to $\log^mL$ decreases slowly towards $(4/\pi)^m$, the classical Lebesgue-constant asymptotics);
the ball norms are $\asymp L^{-(m+1)/2}$, matching Lemma 9.2 and Liflyand's Theorem 1.1.

**12.2 Two-point quantities** (`out/two_point.txt`; normalized time integral $\mathcal J_0(w):=\int_0^1\prod_i(1-t^2+t^2\tilde\sigma_i)^{-1/2}dt$).

| cube, $L$ | 2 | 4 | 8 | 16 | 32 | 64 |
|---|---|---|---|---|---|---|
| $\kappa_L$ | 0.500 | 0.417 | 0.375 | 0.354 | 0.344 | 0.339 |
| $\min_{0<\lvert w\rvert\le1}\tilde\sigma_2/\lvert w\rvert^2$ | 0.160 | 0.148 | 0.138 | 0.131 | 0.128 | 0.126 |
| $\min_{\lvert w\rvert\ge2}\tilde\sigma_1$ | 0.053 | 0.044 | 0.036 | 0.031 | 0.029 | 0.028 |
| $\min_{\lvert w\rvert\ge5}\tilde\sigma_1$ | 0.64 | 0.80 | 0.83 | 0.83 | 0.83 | 0.83 |
| $\max\lvert w\rvert_\infty\lvert\partial^\alpha k_L\rvert$ (Lemma 8.4) | 1.88 | 1.75 | 1.66 | 1.62 | 1.59 | 1.58 |
| $\max_{\lvert w\rvert\ge40}\lVert\tilde B\rVert$ | — | — | — | 0.093 | 0.076 | 0.070 |
| $\max\mathcal J_0(w)\min(\lvert w\rvert,1)$ | 2.77 | 2.93 | 3.05 | 3.13 | 3.17 | 3.19 |
| $\int_{Q_L}\lvert k_L\rvert\mathcal J_0-\int_{Q_L}\lvert k_L\rvert$ | 10.3 | 12.6 | 14.2 | 15.2 | 15.7 | 16.0 |

| ball, $L$ | 2 | 4 | 8 | 16 | 32 | 64 |
|---|---|---|---|---|---|---|
| $\kappa_L$ | 0.269 | 0.245 | 0.245 | 0.248 | 0.249 | 0.250 |
| $\min_{0<\lvert w\rvert\le1}\tilde\sigma_2/\lvert w\rvert^2$ | 0.069 | 0.140 | 0.148 | 0.151 | 0.153 | 0.154 |
| $\min_{\lvert w\rvert\ge2}\tilde\sigma_1$ | 0.004 | 0.011 | 0.013 | 0.013 | 0.013 | 0.013 |
| $\min_{\lvert w\rvert\ge5}\tilde\sigma_1$ | 0.38 | 0.62 | 0.68 | 0.68 | 0.69 | 0.68 |
| $\max\lvert w\rvert_\infty\lvert\partial^\alpha k_L\rvert$ (Lemma 8.4) | 2.42 | 1.48 | 1.34 | 1.14 | 1.13 | 1.13 |
| $\max_{\lvert w\rvert\ge40}\lVert\tilde B\rVert$ | — | — | — | 0.042 | 0.031 | 0.027 |
| $\max\mathcal J_0(w)\min(\lvert w\rvert,1)$ | 3.76 | 3.63 | 3.62 | 3.61 | 3.59 | 3.59 |
| $\int_{Q_L}\lvert k_L\rvert\mathcal J_0-\int_{Q_L}\lvert k_L\rvert$ | 24.3 | 24.2 | 24.1 | 23.8 | 23.6 | 23.6 |

All lower bounds are stable in $L$, $\tilde\sigma_1\asymp\lvert w\rvert^6$ near $0$ (fitted exponent $6.00$ for every $L$), and the last rows show
$\int_{Q_L}|k_L|\mathcal J_0=\int_{Q_L}|k_L|+O(1)$: the diagonal contributes $O(1)$ and the rest is the kernel norm, as in the proof of Theorem A.
(Entries "—": $Q_L$ has no points with $|w|\ge40$.)

**12.3 Counting algorithm** (`code_A/nodal_count.py`). Values on a periodic $n\times n$ grid and at cell centres (by FFT with a half-cell phase
shift); marching squares, with each saddle cell resolved by the sign at its centre; components by `scipy.sparse.csgraph`. Tests
(`out/test_count.txt`): seven functions with known counts ($\cos x$; $\cos x+\frac12\cos y$; $\cos x+\cos y+1.5$; $\cos2x+\cos2y+1.5$;
$\cos3x\cos2y+0.3$, which has 12 ovals; $\sin(x+2y)$; $\cos x\cos y-0.2$) are counted correctly at $n=64,128,256$. On 20 random samples with $L=6$,
the counts at $n=32L$ and $n=64L$ differ by one in 2 samples (cube) and 1 sample (ball). So the Monte Carlo below (at $n=32L$) has a small
per-sample miscount rate (nearly touching components), which biases the variance slightly but not its growth order.

**12.4 Monte Carlo, cube cutoff (NS16 ensemble), $m=2$** (`out/mc_cube.jsonl`; 4000 independent fields per $L$, from 2000 complex samples
whose real and imaginary parts are independent copies; grid $n=32L$; seed 2026).

| $L$ | $\mathbb EN$ | $\operatorname{Var}N$ (± s.e.) | $\operatorname{Var}N/L^2$ | $\operatorname{Var}N/(L^2\log^2L)$ | $\mathbb EN/L^2$ |
|---|---|---|---|---|---|
| 4 | 4.24 | 2.55 ± 0.06 | 0.159 | 0.083 | 0.265 |
| 6 | 7.65 | 5.53 ± 0.12 | 0.154 | 0.048 | 0.212 |
| 8 | 12.31 | 9.68 ± 0.22 | 0.151 | 0.035 | 0.192 |
| 12 | 25.16 | 20.71 ± 0.44 | 0.144 | 0.023 | 0.175 |
| 16 | 43.10 | 34.09 ± 0.79 | 0.133 | 0.017 | 0.168 |
| 24 | 93.75 | 79.4 ± 1.8 | 0.138 | 0.014 | 0.163 |
| 32 | 163.97 | 140.1 ± 3.0 | 0.137 | 0.011 | 0.160 |
| 48 | 364.17 | 304.3 ± 6.8 | 0.132 | 0.009 | 0.158 |
| 64 | 643.07 | 541.8 ± 12.2 | 0.132 | 0.008 | 0.157 |

$\operatorname{Var}N/L^2$ stays in $[0.13,0.16]$ while $\log^2L$ grows by a factor $9$ over this range. So the data support
$\operatorname{Var}N\asymp L^m$ for the NS16 ensemble: Theorem 1 is probably off only by its $(\log L)^m$, which comes from the absolute values
in $|J||J||k_L|$. [numerical]

**12.5 Monte Carlo, ball cutoff, $m=2$** (`out/mc_ball.jsonl`; same set-up).

| $L$ | $\mathbb EN$ | $\operatorname{Var}N$ (± s.e.) | $\operatorname{Var}N/L^2$ | $\operatorname{Var}N/L^{5/2}$ | $\mathbb EN/L^2$ |
|---|---|---|---|---|---|
| 4 | 3.03 | 1.47 ± 0.03 | 0.092 | 0.046 | 0.190 |
| 6 | 5.36 | 3.50 ± 0.08 | 0.097 | 0.040 | 0.149 |
| 8 | 8.54 | 5.96 ± 0.14 | 0.093 | 0.033 | 0.134 |
| 12 | 17.49 | 13.51 ± 0.31 | 0.094 | 0.027 | 0.122 |
| 16 | 30.83 | 24.02 ± 0.53 | 0.094 | 0.024 | 0.120 |
| 24 | 67.81 | 57.5 ± 1.3 | 0.100 | 0.020 | 0.118 |
| 32 | 120.57 | 97.9 ± 2.2 | 0.096 | 0.017 | 0.118 |
| 48 | 268.88 | 214.6 ± 4.7 | 0.093 | 0.013 | 0.117 |
| 64 | 478.48 | 395.3 ± 8.8 | 0.097 | 0.012 | 0.117 |

$\operatorname{Var}N/L^2$ stays in $[0.092,0.100]$ while $\operatorname{Var}N/L^{(3m-1)/2}=\operatorname{Var}N/L^{5/2}$ falls by a factor $3.8$. So for the ball cutoff
too the truth is probably $\asymp L^m$, and the exponent $(3m-1)/2$ of Theorem 2 is an artifact of the route (absolute values on an oscillating
kernel whose $L^1$ norm is large). [numerical]

---

## 13. Credit line

The method is the route of Beliaev–McAuley–Muirhead [BMM25, Theorem 4]: a time-interpolation formula for the variance, the pivotal term
bounded by a two-point Kac–Rice density, and near-diagonal estimates ([BMM25, Lemmas 6–7, Proposition 2], arXiv numbering). On a compact
manifold their covariance formula is replaced by the finite-dimensional BV/heat-flow identity of N096 (`targets/nodal-variance/constructor_A.md`),
as transplanted to Kostlan's ensemble in `targets/kostlan-variance/constructor_A.md` ("Kostlan" above). Transplanted here, with the changes
listed in the table of §4: the structure of the discriminant, the jump analysis (one Morse ball instead of two), the pivotal identity, the
Gaussian disintegration, the Hessian factor and the time-integral lemma. New here: the torus set-up (F1–F4), the null singular
discriminant via full two-point rank (Lemmas 6.4, 8.1), the two-point non-degeneracy uniform in $L$ (Lemmas 8.2–8.6, Cor. 8.7), in particular the
uniform axis-summation decay of Lemma 8.4, which settles the case "$K_L$ small but its derivatives not", and the reduction to kernel $L^1$ norms
(Theorem A). Classical inputs: Lebesgue constants of the Dirichlet kernel, the spherical Lebesgue-constant bound of Yudin [Y75] (see [Lif,
Thm 1.1]) with Bessel decay [SW], [Gra], Milnor [Mil64], Federer's area formula [Fed], the Morse lemma [Mil63], Mehler's formula [Jan], and the refined
Bézout theorem [Ful] (for Prop. 11.1 only).

---

## 14. Changes for the N094 sheet (`problems/N094-variance-of-the-total-number-of-nodal-components/problem.tex`; proposal only, not applied)

1. Header "Our progress": add the trigonometric partial result with the label **claimed, audit pending** (keep the Kostlan label as it is).
2. "Previous results", second bullet: after "No variance bound is stated … for trigonometric ensembles on $\mathbb T^m$", add: "For the NS16
   trigonometric ensemble, [NS16, Theorem 3] with $\phi\equiv1$ and the almost-sure bound $N\le(2mL)^m+m-1$ (refined Bézout) give
   $\operatorname{Var}N(f_L)=o(L^{2m})$ with no rate; this consequence is not stated in NS16."
3. "Our progress", new item (3) inside the quote block: "*Trigonometric ensembles on $\mathbb T^m$, $m\ge2$.* For the NS16 ensemble (degree $\le L$ in
   each variable), $\operatorname{Var}N(f_L)\le C_mL^m(1+\log L)^m$ for every $L\ge1$. For the Euclidean-ball cutoff $|k|\le L$,
   $\operatorname{Var}N(f_L)\le C_mL^{(3m-1)/2}$. Both follow from $\operatorname{Var}N(f_L)\le C_mL^m(1+L^m\|K_L\|_{L^1(\mathbb T^m)})$, the torus
   form of the Kostlan argument." Add after it: "Since $\mathbb EN\asymp L^m$, the first bound is the upper half of the natural guess up to
   $(\log L)^m$."
4. "Proof in brief": add one bullet: "*On the torus* the regular part of the discriminant has one singular zero, so the jump is at most $1$;
   the two-point covariance of $(f_L,\nabla f_L)$ has full rank off the diagonal, uniformly in $L$ (near the diagonal by a fourth-moment
   computation, in the middle by the limit field, far away by a summation-by-parts bound $L^{-|\alpha|}|\partial^\alpha K_L(x)|\lesssim1/(L|x|_\infty)$,
   $|\alpha|\le2$); the far-range integral is $L^{2m}\|K_L\|_1$, which is $\asymp(\log L)^m$ times $L^m$ for the cube and $\asymp L^{(3m-1)/2}$ for the ball (spherical
   Lebesgue constants)."
5. "Novelty and credit": add "We found no variance bound for component counts of random trigonometric polynomials on $\mathbb T^m$,
   $m\ge2$, in the literature; [BMM25, Theorem 4] does not apply (its Assumption 1 requires decay of correlations, which fails for periodic
   fields, and it concerns one fixed field)."
6. "What remains": replace "The other ensembles (spherical harmonics, trigonometric polynomials)" by "Spherical harmonics; for trigonometric
   polynomials, removing $(\log L)^m$ (cube), closing $L^{(3m-1)/2}$ versus $L^m$ (ball), and lower bounds."
7. "Numerics": add "On $\mathbb T^2$ Monte Carlo gives $\operatorname{Var}N/L^2\approx0.13$–$0.16$ for the NS16 ensemble ($4\le L\le64$) and
   $\approx0.09$–$0.10$ for the ball cutoff ($4\le L\le64$)."
8. Bibliography: add [Lif] (and [Ful] if item 2 is adopted). Audit record line: add `targets/trig-variance/AUDIT.md` once it exists.
   The sheet's existing provenance sentence after "Numerics" stays as it is.

---

## 15. Where an auditor should attack

1. **Lemma 6.5 (jump $\le1$).** It transplants Kostlan Lemma 3.5′, Steps 1–4, to one Morse ball. Check:
   - that the one-point definition of $\Delta_{reg}$ is stable (Lemma 6.1(b)) and leaves an $H^{D-1}$-null $\Delta_{sing}$ (Lemma 6.4);
   - Step 2: Ehresmann with boundary and the labelling of ports with a single boundary sphere $\partial E$;
   - that Kostlan's Step 4 bound is per ball (cases ($\alpha$)–($\delta$), all indices $0,\dots,m$).
2. **Lemma 8.4 (decay uniform in $L$).** Check:
   - that every axis fibre of the ball set is a symmetric integer interval;
   - the summation-by-parts identity, and the total-variation bound $\sum|c_{s+1}-c_s|\le2$ for $\alpha_1\le2$;
   - the counting $(2L+1)^{m-1}$ of $k'$ and $D\ge(L/\sqrt m)^m$.
   This lemma is what makes the far range work when $k_L$ is small but its derivatives are not.
3. **Lemma 8.3 (near diagonal).** Check:
   - $\gamma_*>0$: that $e_i/L$ and $(e_i+e_j)/L$ lie in $\operatorname{supp}\mu_L$ for $L\ge2$, and the convergence $\gamma_L\to\gamma_\infty$;
   - the remainder bound $\|R\|_2\le\frac12m^{3/2}|w|^2|v|$ (F2 and Minkowski);
   - the regression identity $\|(I-\mathcal P)Q\|_2^2=\operatorname{Var}_{\mu_L}(q_{w,v})$;
   - the Courant–Fischer step (only $\tilde\sigma_2$ is bounded).
4. **Lemmas 8.2 and 8.6 (middle range).** Check uniform $C^2$ convergence of $k_L$ on compacts (both cutoffs), positivity of $\tilde S_\infty$ by
   analyticity, and the compactness argument. The constant $c_3$ is not effective; that is allowed (powers only), but the argument must be
   uniform in $L$.
5. **Lemmas 8.1 and 6.4.** Check:
   - the order-4 recurrence and the independence of $1,s,\omega^s,s\omega^s$;
   - Step 4 for coordinates with $e^{i\theta_{j'}}=1$;
   - that $W_2$ is a vector bundle of rank $D-2m-2$ over $\{p\ne q\}$, so its image is $H^{D-1}$-null.
6. **Normalization (Lemma 6.2, Prop. 7.2, Lemma 7.4).** Check the Jacobian $|\det H|\kappa_L^{-m/2}$, $\sqrt{\det TT^*}=\kappa_L^m$, and
   $\det\Sigma_t=\kappa_L^{2m}\det((1-t^2)I+t^2\tilde S)$. Errors here change constants only, unless a negative power of $L$ appears.
7. **Lemma 9.2 (ball kernel).** Check Yudin's identity $\widehat{\chi_{A_L}}=\mathcal D_L\Pi$, the boundary-layer volume, and the Bessel bound.
8. **Theorem 6.7 and Lemma 6.6.** Confirm that N096 §4 and Lemma 3.6 use nothing about the manifold beyond $|N|\le M_L$ and the structure of
   $\Delta$.
9. **Prop. 11.1.** Check the Mayer–Vietoris count, the isolatedness of non-degenerate critical points in $\mathbb C^{2m}$, and that NS16 Theorem 3
   applies to the cube ensemble with $\phi\equiv1$.

---

## 16. Progress log (Pacific time, from `TZ=America/Los_Angeles date`)

- Mon Dec 21 12:39 AM PST 2026 — initial save: readings and plan.
- Mon Dec 21 12:53 AM PST 2026 — literature check saved (§3): verdict NEW AS FAR AS WE CAN TELL.
- Mon Dec 21 01:02 AM PST 2026 — results (§4) saved.
- Mon Dec 21 01:08 AM PST 2026 — §§5–8 saved (setting, transplanted pivotal identity, two-point bound, two-point non-degeneracy).
- Mon Dec 21 01:13 AM PST 2026 — §§9–11 saved (kernel norms, proofs of Theorems A, 1, 2, what NS16 Theorem 3 gives); NS16 §1.5.2 and §2.1
  re-checked against the source.
- Mon Dec 21 01:16 AM PST 2026 — §§12–16 saved (numerics, credit, sheet changes, attack list, log); Liflyand Theorem 1.1 checked against the
  survey.
- Mon Dec 21 01:18 AM PST 2026 — STATUS line and claims ledger filled; tags normalized; publisher names removed from the references.
- Mon Dec 21 01:42 AM PST 2026 — Monte Carlo: cube $L=64$ added (§12.4); ball cutoff $L\le48$ added (§12.5). Self-review of §§6–11: no
  mathematical change.
- Mon Dec 21 02:04 AM PST 2026 — ball $L=64$ added (§12.5); all computations finished. Final save.

---

## 17. References

- [BMM24] D. Beliaev, M. McAuley, S. Muirhead, *A central limit theorem for the number of excursion set components of Gaussian fields*,
  Ann. Probab. 52 (2024), no. 3, 882–922; arXiv:2205.09085.
- [BMM25] D. Beliaev, M. McAuley, S. Muirhead, *A covariance formula for the number of excursion set components of Gaussian fields and
  applications*, Ann. Inst. Henri Poincaré Probab. Stat. 61 (2025), no. 1, 713–745; arXiv:2303.07823.
- [BMR20] D. Beliaev, S. Muirhead, A. Rivera, *A covariance formula for topological events of smooth Gaussian fields*, Ann. Probab. 48 (2020),
  no. 6, 2845–2893; arXiv:1811.08169.
- [Fed] H. Federer, *Geometric Measure Theory*, 1969, 3.2.3, 3.2.5.
- [Ful] W. Fulton, *Intersection Theory*, 2nd ed., 1998, Example 8.4.6.
- [GW08] A. Granville, I. Wigman, *The distribution of the zeros of random trigonometric polynomials*, Amer. J. Math. 133 (2011); arXiv:0809.1848.
- [Gra] L. Grafakos, *Classical Fourier Analysis*, 3rd ed., 2014, Appendix B (Bessel functions).
- [Jan] S. Janson, *Gaussian Hilbert Spaces*, 1997, Ch. 4 (Mehler's formula).
- [Lif] E. R. Liflyand, *Lebesgue constants of multiple Fourier series*, Online J. Anal. Comb. 1 (2006), #5, Theorem 1.1.
- [McA26] M. McAuley, *Limit theorems for non-local functionals of smooth Gaussian fields via quasi-association*, arXiv:2601.04002 (2026).
- [Mil63] J. Milnor, *Morse Theory*, Ann. of Math. Studies 51, 1963, Lemma 2.2.
- [Mil64] J. Milnor, *On the Betti numbers of real varieties*, Proc. Amer. Math. Soc. 15 (1964), 275–280, Thm 2.
- [NS16] F. Nazarov, M. Sodin, *Asymptotic laws for the spatial distribution and the number of connected components of zero sets of Gaussian
  random functions*, J. Math. Phys. Anal. Geom. 12 (2016), no. 3, 205–278; arXiv:1507.02017 (§1.5.2, §2.1, Theorem 3).
- [NS20] F. Nazarov, M. Sodin, *Fluctuations in the number of nodal domains*, J. Math. Phys. 61 (2020), 123302; arXiv:2006.07730.
- [SW] E. M. Stein, G. Weiss, *Introduction to Fourier Analysis on Euclidean Spaces*, 1971, Ch. IV §3.
- [Y75] V. A. Yudin, *Behavior of Lebesgue constants*, Mat. Zametki 17 (1975), 401–405; English transl. Math. Notes 17 (1975), 369–374.
- Other arXiv items of §3 are cited there by number.
- Kostlan: `targets/kostlan-variance/constructor_A.md`. N096: `targets/nodal-variance/constructor_A.md` and `targets/nodal-variance/AUDIT.md`
  (this repository).
