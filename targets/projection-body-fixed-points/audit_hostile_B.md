# Hostile audit B (second pass) — target `projection-body-fixed-points` (N108)

Curated by Paata Ivanisvili

**Status:** final, 2026-12-10.

## 0. Header

- Date: 2026-12-10 (UTC). Role: hostile auditor, second verification pass, of `constructor_B.md` and `code_B/`.
- No git writes of any kind were made. The only files created are this report and the folder `code_hostile_B/`. No other file was edited.
- Not read (by instruction): `blind_reconstruction_B.md` and `code_blind_B/`. Both appeared in the target folder during the audit; neither was opened.
- Reruns of `code_B/` were made from copies in a temporary directory outside the workspace, with `nice -n 10` and at most 2 threads.
- Files read (md5). All were re-checked at the end of the audit and are unchanged.

| file | md5 |
|---|---|
| `NOTE.md` | 7030ddaad33aea4c48afe6b67c45facb |
| `AUDIT.md` | b93cdb0c5932b37d206bb476925fe349 |
| `constructor_A.md` (§§0–4) | 646f15fc0b459a4514bd182646370220 |
| `constructor_B.md` | d1357f5d60a9ce5dc3b9218be7fd2abf |
| `code_B/README.md` | 4111268c10712b54ce4a4c4c842c1ddc |
| `code_B/scalar_eq.py` | 911e76f217fac503e9c07addd53f92ff |
| `code_B/newton_search.py` | 648b532ccb43de9eac1e67faf5bd8146 |
| `code_B/signed_solution.py` | e0d35ee531f1b28e3a5838f61ba07605 |
| `code_B/second_signed.py` | 371aecb853147c3bf9c248571edd150d |
| `code_B/jets_check.py` | bb452eb53a1460528b7aa735790847b9 |
| `code_B/positive_search.py` | e0ee2cb6ef3a90909dac73c829dd4f58 |
| `code_B/jensen_pair.py` | ff71040ad89e5c961a541f1cf8b3c47d |
| `code_B/lemma_m_check.py` | 0b22f3b737efe766dbf96b0e2527c59e |
| `code_B/lemma_m_algebra.py` | 073bf7419c6e03512454b04cbfee703b |
| `code_B/saddle_check.py` | 366a60888a09279e92bb9955f275063f |
| `paper/projection-body-fixed-points/main.tex` | 5551037452e18bcca0cd0db5039bd6e1 |

- Files written in `code_hostile_B/` (md5):

| file | md5 | purpose |
|---|---|---|
| `scalar_eq_independent.py` | abf4c6b2b8ef04f6fb1f3cad82d841fe | Theorem 3.2, Proposition 3.1, Proposition 3.3(a), spectrum, checked against direct geometry |
| `scalar_eq_independent.json` | daf7de7babbab3b065ecc98ecd5868d8 | output |
| `signed_solutions_independent.py` | 42e29cc30835640c37eee177f7ccf43e | independent solver for (E); re-derives $S_1,S_2,S_3$ |
| `signed_solutions_independent.json` | bc03c1438b406053e6fd8d2b4f03921c | output |
| `positive_search_independent.py` | 0b3c2cb5aa66fd2b274783708a124003 | independent search for positive solutions |
| `positive_search_independent.json` | 4fac5d54b1e4fa459b94609de8039dd8 | output |
| `bernstein_rho.py` | 1d273029b2ca9161a38188b730b57905 | Chebyshev decay rates of $S_1,S_2,S_3$ |
| `bernstein_rho.json` | a93d01f194db9071e54b1902f4f3e604 | output |
| `saddle_exact.py` | cd85d9f40ffd227e35403aa64d271250 | exact second-variation coefficients (§8) |
| `saddle_exact.json` | e50b5487f67c73963da37c196770d23b | output |
| `jensen_pair_check.py` | 6c8d2a5b6239c2f80b2a8d5aa9f18ce8 | tests the §7.4 example off its grid, and the pole conditions |
| `jensen_pair_check.json` | c2c02e2de1b0a43d6c1f7405eb3f9405 | output |
| `jensen_pair_bump.py` | 23843d7e8c90124d1480043ae511ddfa | a feasible replacement example for §7.4 |
| `jensen_pair_bump.json` | e8c5a0aca0506beca5c97ccd05ce278f | output |
| `lemma_m_independent.py` | 620e0e537eee2f43f09e87186cab649c | independent check of Theorem 9.1 ([col_3]) and Proposition 9.3 ([np_3]) by direct projection areas |
| `lemma_m_independent.json` | c252e740dc9c60e9467b41fa4a54ab8a | output |

Run each script from inside `code_hostile_B/` with `nice -n 10` and at most 2 threads. `saddle_exact.py`, `jensen_pair_check.py` and the last part of `bernstein_rho.py` read files in `code_B/` but never write there.

---

## 1. Overall verdict

**No fatal error. No serious error.**

- Every statement of `constructor_B.md` labelled [proved] was re-derived line by line and is correct. Some need a minor repair: a missing hypothesis, a missing line of proof, or a wording error.
- One numerical claim has an invalid certificate (**moderate**, H1). In §7.4 the example "satisfying both inequalities to $10^{-13}$" satisfies them only on its 161-point grid. Its conclusion, that the two pointwise inequalities of Theorem 2.3 do not force constancy, is nevertheless **true**. We supply a verified smooth example.
- Several reported numbers are wrong in the last digits or in the stated accuracy (minor).
- Some novelty labels must be split or changed to KNOWN IN SUBSTANCE, and some citations corrected (minor).
- The two main new results survive hostile checking and independent numerics:
  - the exclusion of [col_n] for all $n\ge2$ (Theorem 9.1);
  - the scalar fixed-point equation (E)/(E′), with its regularity, monotone and polynomial consequences (Theorems 3.2, 4.1, 5.1, 6.1).

**Overall: VALID WITH FIXES (no fatal error).**

---

## 2. Claim-by-claim verdicts

Severity of each finding in parentheses. The findings and their exact fixes are in §3.

| # | Claim (section of `constructor_B.md`) | Verdict | Findings |
|---|---|---|---|
| 1a | Prop. 1.1 (reduction to $\Pi K=cK$ via $T^{1/2}$) and Lemma S $\Leftrightarrow$ S$_0$ | VALID | none |
| 1b | Lemma 2.1 (curvature tensor $\nabla^2h+hI=2M_g$) | VALID | label agreed (KNOWN IN SUBSTANCE) |
| 1c | Cor. 2.2 (★★), including the converse | VALID WITH FIXES | H5 (minor) |
| 2 | Thm 2.3 (Jensen inequality, equality case, general $c$) | VALID | none |
| 3 | Rem. 2.4 (constants; use of Mielke-Sulz) | VALID WITH FIXES | H6 (minor) |
| 4a | Prop. 3.1 (eigenvalues $\pi U$, $\pi W$) | VALID | H12 (minor, label) |
| 4b | Thm 3.2 (scalar equation (E)) | VALID | none |
| 4c | Prop. 3.3 (a)–(d) | VALID WITH FIXES | H7 (minor), H12 (minor, label), H16 (minor) |
| 5 | Thm 4.1 (regularity for $\psi\in L^p$, $p>2$) and its parenthetical ($L^p$ solutions satisfy (E′)) | VALID | H8 (minor, one line to add) |
| 6a | Cor. 4.2 (near-ball Lemma S for $L^p$-bounded curvature) | VALID | H10 (minor) |
| 6b | Rem. 4.3 | VALID WITH FIXES | H10 (minor, tag) |
| 7a | Thm 5.1 (monotone running mean $\Rightarrow$ ball) | VALID | none |
| 7b | Cor. 5.2 (monotone curvature in the polar angle) | VALID WITH FIXES | H8 (minor) |
| 7c | Rem. 5.3 | VALID | none |
| 8a | Thm 6.1 (polynomial $\Rightarrow$ ball) | VALID | none |
| 8b | Prop. 6.2 (jets) | VALID WITH FIXES | H9 (minor) |
| 8c | Cor. 6.3, Rem. 6.4 | VALID | none |
| 9a | §7.1 spectrum $2P_{2k}(0)$ | VALID | none |
| 9b | §7.2 searches (no positive nonconstant solution) | VALID WITH FIXES | H3 (minor) |
| 9c | §7.3 sign-changing solutions $S_1,S_2,S_3$ | VALID WITH FIXES | H3 (minor) |
| 9d | §7.4 Jensen pair | conclusion VALID; certificate INVALID | H1 (**moderate**) |
| 9e | §8 variational route (saddle at the ball) | VALID WITH FIXES | H2 (minor) |
| 10 | §8 contraction, analytic continuation, Lyapunov/LaSalle | VALID WITH FIXES | H14 (minor) |
| 11a | Thm 9.1 ([col_n] impossible, $n\ge2$) | VALID | none (independently confirmed, §4.3) |
| 11b | Cor. 9.2 | VALID | none |
| 11c | §9 numerical check | VALID WITH FIXES | H4 (minor) |
| 12 | Prop. 9.3 ([np_n] necessary conditions) | VALID | none (independently confirmed, §4.3) |
| 13 | Novelty labels (§10) and literature statements | VALID WITH FIXES | H11, H12, H13 (minor) |
| 14 | Lemma S\*, its sufficiency, alternative lemmas (§11) | VALID WITH FIXES | H15 (minor) |
| 15 | Summary items 1–10 | VALID WITH FIXES | H16 (minor) |

---

## 3. Findings and exact fixes

### H1 (moderate) — §7.4: the numerical certificate is invalid; the conclusion is true

**Where.** §7.4; `code_B/jensen_pair.py`, `jensen_pair.json`. The claim is used in §8 ("Jensen pair [failed]") and §11 ("the two pointwise inequalities of Theorem 2.3 alone are insufficient (§7.4)").

**What is wrong.** Write $\ell=\log\psi$ and $\mathcal T f(t)=\mathbb E\,f((1-t)X)$, where $X$ has the arcsine law on $[0,1]$. This is $\frac1{2\pi}\mathcal R$ on zonal functions. The constraints are (i) $\ell\ge2\mathcal T\ell$ and (ii) $e^{\ell/2}\le\mathcal Te^{\ell}$. The optimizer imposed them only at 161 grid points, and the stored example violates both between grid points (`jensen_pair_check.json`, accurate quadrature on 20001 points):

- (i): minimum $-3.67\cdot10^{-3}$ at $t\approx0.753$;
- (ii): minimum $-6.6\cdot10^{-4}$ at $t\approx0.9998$.

It also violates conditions that every $C^2$ solution of (i)+(ii) must satisfy. Expanding (i) and (ii) at $t=1$ (using $\mathbb EX=\frac12$, $\mathbb EX^2=\frac38$) gives
$$\ell(1)=2\ell(0),\qquad \ell'(1)=-\ell'(0),\qquad \tfrac34\ell''(0)\le\ell''(1)\le\tfrac34\ell''(0)+\tfrac14\ell'(0)^2 .$$
The example has $\ell'(1)+\ell'(0)=-10.35$ and $\ell''(1)-\frac34\ell''(0)=-2153$. Its box constraint $|\ell|\le4$ also fails off the grid (oscillation $8.026$). The sentence "satisfying both to $10^{-13}$" is therefore false.

**The conclusion is true.** `code_hostile_B/jensen_pair_bump.py` builds a $C^\infty$ nonconstant $\ell$ satisfying (i) and (ii) everywhere:

- Left part: a tall narrow smooth step at $t=0$, namely $L(t)=-B+(H+B)\beta(t/w)$ with $H=10$, $B=5$, $w=10^{-3}$.
- On $t=1-\sigma\in[\frac12,1]$: $\ell(1-\sigma)=2[(1-\varepsilon)m(\sigma)+\varepsilon M(\sigma)]$ with $\varepsilon=0.1$, where $m=\mathbb E L(\sigma X)$ and $M=\log\mathbb E e^{L(\sigma X)}$ involve only $[0,\frac12]$. This value lies inside the admissible band $[2m,2M]$, so (i) and (ii) hold there by construction.
- Near $t=\frac12$ the two parts are blended inside the band.
- On $[0,\frac12]$, constraint (i) holds with margin $\ge4.13$ and (ii) with relative margin $\ge4.7\cdot10^3$, on 46000 points with graded composite Gauss–Legendre quadrature.
- Oscillation $26.86$; $\ell(0)=9.99998$ and $\ell(1)=19.99995=2\ell(0)$.
- The only negative residuals are $-5.9\cdot10^{-10}$ near $t=1$, where the band width tends to $0$. They are interpolation error.

**Why examples must be far from constants.** Linearizing (ii) at $\ell\equiv0$ gives $\ell\le2\mathcal T\ell+O(\|\ell\|_\infty^2)$. With (i), $0\le(I-2\mathcal T)\ell=O(\|\ell\|_\infty^2)$. The operator $I-2\mathcal T$ has eigenvalues $1-2P_{2k}(0)$, all of modulus $\ge\frac14$. So a small solution must have $\|\ell\|_{L^2}\ll\|\ell\|_\infty$; in other words, any solution is either large or spiky. Both the constructor's grid example and ours are of this kind.

**Exact fix.** Replace the body of §7.4 by:

> **7.4 The two pointwise inequalities of Theorem 2.3 alone are insufficient** [numerical]. With $\ell=\log\psi$ and $\mathcal T=\frac1{2\pi}\mathcal R$, every $C^2$ zonal $\ell$ with $\ell\ge2\mathcal T\ell$ and $e^{\ell/2}\le\mathcal Te^{\ell}$ satisfies $\ell(1)=2\ell(0)$, $\ell'(1)=-\ell'(0)$ and $\frac34\ell''(0)\le\ell''(1)\le\frac34\ell''(0)+\frac14\ell'(0)^2$. Near $\ell\equiv0$ the two inequalities force $(I-2\mathcal T)\ell=O(\|\ell\|_\infty^2)$, so nonconstant examples must be far from constants or spiky. Such examples exist: a smooth profile with a narrow step of height 15 at the equator, continued on $[\frac12,1]$ inside the admissible band, satisfies both inequalities everywhere (margins $\ge4.1$ on $[0,\frac12]$; oscillation $26.9$; `code_hostile_B/jensen_pair_bump.py`).

Delete the optimizer sentence of §7.4 (the one ending "to $10^{-13}$") and the reference to `jensen_pair.json`, or keep that file only as a record of a grid-only computation. The sentence in §11 stays correct with the new example.

### H2 (minor) — §8 saddle: numbers and stated accuracy

**What is wrong.** "Second differences match the predicted coefficients $-0.15000$, $+0.0017363$, $-0.0029293$ to $10^{-6}$ relative."

- Exactly (`saddle_exact.py`, symbolic with the exact multipliers $\lambda_2=\frac\pi2$, $\lambda_4=-\frac\pi{12}$, $\lambda_6=\frac\pi{32}$), the coefficients are $-\frac3{20}$, $\frac1{576}=0.00173611$ and $-\frac3{1024}=-0.00292969$. The text's 2nd and 3rd values are wrong in the 5th significant digit.
- The cause is the multipliers computed by Gauss–Legendre across the kink of $|t|$; their relative errors are $1.0\cdot10^{-5}$, $4.6\cdot10^{-5}$ and $1.0\cdot10^{-4}$.
- The agreement of the constructor's numeric and predicted values is $7\cdot10^{-6}$, $1.8\cdot10^{-4}$ and $5.3\cdot10^{-5}$, not $10^{-6}$.
- With exact multipliers, the second differences converge to the exact values, for example $-0.150000023$, $0.00173611117$, $-0.00292968749$.

The saddle conclusion is correct.

**Exact fix.** Replace the bullet by: "… second differences converge to the exact coefficients $-\frac3{20}$, $\frac1{576}$, $-\frac3{1024}$ ($k=2,4,6$); with multipliers computed by quadrature, the agreement is $10^{-4}$ relative."

### H3 (minor) — §7.2 and §7.3: misreported digits and one unreproduced decay rate

Independent solver (`signed_solutions_independent.py`): Chebyshev points of the second kind, barycentric interpolation, and the substitution $x=\sin^2\varphi$ with Gauss–Legendre. Each solution was resolved at $M=80,120,160$; differences are $\le6\cdot10^{-14}$, except $3\cdot10^{-9}$ for $S_3$ between 80 and 120.

| | $\psi(0)$ | $\psi(1)$ | sign changes of $\psi$ | min | $\int_0^1\psi$ | $\rho$ (same rule as constructor) |
|---|---|---|---|---|---|---|
| $S_1$ | 5.070034787052 | 25.705252741914 | 0.1294, 0.7934 | −0.82312881 at 0.520 | **0.84104628** | 1.685 |
| $S_2$ | −1.525098717492 | 2.325926098095 | 0.4468 | −1.90404582 at 0.184 | **0.62822424** | **2.26** |
| $S_3$ | **−10.988483295** | **120.746765126** | 0.0239, 0.4202, 0.9608 | $\psi(0)$ | 0.75554679 | 1.38 |

**What is wrong.**

- **$S_1$, $\int\psi$.** The text's $0.84106504$ is a trapezoid value. Its error is $\approx\frac{h^2}{12}(\psi'(1)-\psi'(0))=1.9\cdot10^{-5}$ with $h=1/2000$.
- **$S_1$, $\psi(0)$ and $\psi(1)$.** The text's values are correct to the stated resolution ($5\cdot10^{-10}$ and $5\cdot10^{-9}$).
- **$S_2$, $\int\psi$.** The text's $0.62822421$ has the same trapezoid error in the 8th digit.
- **$S_3$.** The text's $-10.98846$ and $120.7465$ come from the under-resolved $n=48$ run. The correct values are $-10.98848$ and $120.7468$. "Stable in $n$" is not supported at $n=48$.
- **$S_2$, Bernstein $\rho\approx2.46$.** Not reproduced:
  - the constructor's own fitting rule (least squares on $\log|c_k|$, $k>5$, $|c_k|>10^{-13}$) gives $2.262$ on our solution and also on the constructor's stored coefficients (`second_signed.json`);
  - windowed rates are $2.27$ for $k\in[5,14]$ and $2.39$ for $k\in[15,24]$.
- **$S_1$, $\rho=1.685$.** Reproduced exactly by the same rule.
- **What still holds.** All three $\rho$ are finite, so the qualitative claim of §8 (finite Bernstein radius) holds.
- **§7.2 table.** "19 nonconstant (one spurious)" means 17 starts reaching $S_1$ and 2 reaching one spurious solution. That spurious solution changes by 86 in $\psi(0)$ between $n$ and $2n$, yet its record in `newton_search_n40.json` has `"persists_at_2n": true`. The flag is misleading.
- **"Their principal radii $2\pi U,2\pi W$ change sign".** This is imprecise. $U$ changes sign for all three solutions, but $W$ never does: $W>0$ for $S_1$, and $W<0$ throughout for $S_2,S_3$. Non-convexity holds either way.
- **Trivial accuracy claims.**
  - "(a) holds to $10^{-10}$": the rerun gives $4.6\cdot10^{-10}$.
  - "total masses agree to all printed digits": they agree to $4\cdot10^{-7}$ relative.

**Exact fix.**

- Replace $\int\psi$ by $0.84104628$ ($S_1$) and $0.62822424$ ($S_2$).
- Fill in the $S_3$ row: $\psi(0)=-10.988483$, $\psi(1)=120.746765$, sign changes near $0.024$, $0.420$, $0.961$, minimum at $t=0$, $\int\psi=0.755547$, $\rho\approx1.4$.
- Replace "$\rho\approx2.46$" by "$\rho\approx2.3$ (fit-dependent, $2.26$–$2.39$)".
- In §7.2, say "19 nonconstant: 17 converge to $S_1$, 2 to one spurious solution that changes by 86 in $\psi(0)$ under $n\to2n$".
- Replace "Their principal radii $2\pi U,2\pi W$ change sign" by "Their meridional radius $2\pi U$ changes sign; for $S_2,S_3$ also $2\pi W<0$ throughout".

### H4 (minor) — §9 numerical check: reporting

**What is wrong.**

- The quoted discrepancies ($5.3\cdot10^{-4}$, $1.3\cdot10^{-4}$, $3.3\cdot10^{-5}$) are for the first test body only. The rerun reproduces them exactly at $6.4\cdot10^5$ nodes. The second body gives $8.3\cdot10^{-4}$, $2.1\cdot10^{-4}$, $5.2\cdot10^{-5}$.
- The check covers only $n=2$ with a round $Z$ and discs.
- It does not exercise the $|\cos\phi_m|$ factor or the use of $H_2$ (rather than $\eta_2$) in $X$, which are the delicate points of the bookkeeping.

**Exact fix.** Report both bodies. Add: "An independent check with non-round summands and $n=3$ (ellipsoid $Z$, ellipses $C,D,D_3$ in three planes, three segments) computes every planar area directly as a projection area. It confirms the [col_3] identity to $10^{-9}$ and the [np_3] identity to $4\cdot10^{-11}$, and it detects the removal of the $|\cos\phi_3|$ factor (errors $10^{-2}$–$0.7$) and the replacement of $H_2$ by $\eta_2$ (errors $2.7$–$5.3$) (`code_hostile_B/lemma_m_independent.py`)."

### H5 (minor) — Cor. 2.2: regularity in the converse; attribution

**What is wrong.**

- **Regularity.** A continuous positive curvature function does not make $h_K$ of class $C^2$; Monge–Ampère regularity needs more than continuity of the right side. So the converse direction of (★★) uses $\nabla^2h_K$ without justification. The forward direction is fine, since $h_K=\mathcal C(f/2\pi)\in C^2$ by Lemma 2.1.
- **Attribution.** The determinant form "$f_{\Pi K}$ is a constant times $\det M_{f_K}$" is Weil's: W. Weil, *Kontinuierliche Linearkombination von Strecken*, Math. Z. **148** (1976), 71–84, as recalled in Saroglou–Zvavitch, §2, through the operator $\mathcal Q$.

**Exact fix.** In the converse, read (★★) with $h_K\in C^2(S^2)$, or in the sense of distributions on $S^2$; the kernel of $\nabla^2+I$ on even distributions is $\{0\}$. Add "(the determinant formula is due to Weil 1976)" and keep the label KNOWN IN SUBSTANCE.

### H6 (minor) — Rem. 2.4: wording, and an available extension

**What is wrong.**

- "Mean width equals surface area" is false as worded. The identity is $\int_{S^2}h_K\,d\sigma=S(K)$, whereas the mean width is $\frac1{2\pi}\int h_K\,d\sigma$.
- The constants are correct. Minkowski's inequality $(\int h)^2\ge4\pi S$ follows from $W_2^2\ge W_1W_3$. The affine isoperimetric step uses $\Omega^4\le3^4\omega_3^2|K|^2$. Equality holds for the ball in both.

**Exact fix.** Replace "i.e. mean width equals surface area" by "i.e. $\int_{S^2}h_K\,d\sigma=S(K)$". Optionally add: "By the three-dimensional theorem of Chen, Feng, Li, Xi and Xu (preprint, August 2026; unrefereed), $|K|\le|B|$, and hence $\langle f^{3/4}\rangle\le1$, holds for every solution of $\Pi K=\pi K$ in $\mathbb R^3$, not only for bodies of revolution." This follows from $P(K)=\pi^3/|K|\ge3\pi^2/4$.

### H7 (minor) — Prop. 3.3(d): the test functions do not see the equator

**What is wrong.** The test functions $|v_3|\mathbf 1_{|v_3|\ge\cos\theta}$ vanish on the equator. They determine a zonal measure only up to its mass on $\{v_3=0\}$.

**Exact fix.** Replace "which determine a zonal measure" by "which determine a zonal measure charging no equator (the case relevant here, by strict convexity)".

### H8 (minor) — Cor. 5.2, and the parenthetical after Thm 4.1: (E′) for non-continuous densities

**What is wrong.**

- Thm 5.1 is stated for densities $\psi\in L^1(t^{-1/2}dt)$, but Prop. 3.3 derives (E′) only for continuous $\psi$.
- Cor. 5.2's proof ("Proposition 1.1 and Theorem 5.1") skips the passage from $\Pi K=2\pi^2K$ to (E′) for such densities.
- The parenthetical after Thm 4.1 does this by approximation for $L^p$, $p>1$, which is correct but stated only there.

**Exact fix.** State once, before Thm 4.1:

> *If $K=Z(\psi(v_3^2)\sigma)$ with $\psi\in L^1(t^{-1/2}dt)$, then $h_K\in C^1$ and $\nabla h_K(u)=\int\operatorname{sign}\langle u,v\rangle\,v\,\psi(v_3^2)\,d\sigma(v)$ for every $u$. This is dominated convergence, since great circles are $\sigma$-null. By Fubini, $r_K(\theta)=2\pi\sqrt s\,W(s)$. With the shadow identity $\int_{\rm cap}v_3\,dS_K=\pi r_K(\theta)^2$, valid for every convex body of revolution, $\Pi K=2\pi^2K$ implies (E′).*

Cite this in Thm 4.1, Thm 5.1 and Cor. 5.2. For the parenthetical, add that $\psi\in L^p(dt)$ with $p>2$ gives $g\in L^{p_1}(S^2)$ for $1<p_1<p/2$, so the approximation argument applies.

### H9 (minor) — Prop. 6.2: "triangular bijection"

**What is wrong.**

- The recursion $a'_j=(j+1)\sum_{k+l=j}b_kb_la_ka_l$ is correct. Here $b_k=C_k/4^k$ (Catalan numbers), and the three listed identities follow from it.
- The diagonal coefficient $2(j+1)b_j\psi(0)$ holds only for $j\ge1$. At order $0$ the map is $a_0\mapsto a_0^2$, which is not injective on $\mathbb R$.

**Exact fix.** Replace by "If $\psi(0)\ne0$, then for each $J\ge1$ the map $(a_1,\dots,a_J)\mapsto(a'_1,\dots,a'_J)$, with $a_0$ fixed, is a triangular bijection with diagonal $2(j+1)b_j\psi(0)$; at order $0$, $\psi(1)=\psi(0)^2$."

### H10 (minor) — Cor. 4.2 and Rem. 4.3: labels

**Findings.**

- Ivaki's theorem is quoted correctly: in a $C^2$-neighbourhood of the ball, the only solutions of $\Pi^2K=cK$ are origin-centred ellipsoids.
- The four-step proof of Cor. 4.2 is correct: compactness from Thm 4.1, $C^2$ convergence, Ivaki, then ellipsoids of revolution solving $\Pi K=2\pi^2K$ are balls.
- The Banach–Mazur version sketched after it is complete up to two sentences: normalization by $GL$ within the class of bodies of revolution, and continuity of $\Pi$ in the Hausdorff metric.
- Rem. 4.3(i) is labelled "[proved, sketch]", a self-contradictory tag.
- The paraphrase of Saroglou–Zvavitch ("closeness to the ball does not control the curvature function") is accurate (their remark after Theorem 1.3).

**Exact fix.** Change Rem. 4.3(i) to "[sketch]". Optionally add the two sentences and relabel the Banach–Mazur version [proved] (coordinator decision).

### H11 (minor) — citations

**Ivaki.** "Ivaki 2017/2018" must become **Ivaki, *A local uniqueness theorem for minimizers of Petty's conjectured projection inequality*, Mathematika 64 (2018), 1–19**. Ivaki's 2017 paper (*The second mixed projection problem and the projection centroid conjectures*, J. Funct. Anal. 272 (2017), 5144–5161) concerns the mixed operators $\Pi_i$ with $1<i<n-1$, a range that is empty in $\mathbb R^3$. It is not about $\Pi$.

**Petty vs Schneider.** In §10, "Petty 1971 (Euler–Lagrange equation $\Pi^2K=cK$ of $P$)" and "monotonicity of $P$: Petty, Schneider" must be corrected:

- Petty 1971 states the conjecture.
- The class-reduction inequality $P(\Pi K)\le P(K)$, with equality iff $\Pi^2K$ is homothetic to $K$, is Schneider's (Results Math. 11 (1987); Schneider's book, 2nd ed., pp. 570–571). The paper itself already attributes it this way.

**Exact fix.** Make these replacements in §6 (line "Ivaki (2017/2018…)"), §10 table rows "Linearization" and "Lyapunov/LaSalle", and the literature list.

### H12 (minor) — novelty labels to split

**What is wrong.**

- The §10 row "Scalar equation (E)/(E′), shadow = flux form (Thm 3.2, Prop. 3.3) — NEW AFAWCT" bundles known and new items.
- Mielke-Sulz (arXiv:2609.13517) parametrize a zonoid of revolution by its generating function and compute its principal radii $\alpha_g$ and $\alpha_g+t\alpha_g'$, the same pair as Prop. 3.1/3.3(a).
- Their representation (16), in the proof of their Lemma 3.4, is the Riemann–Liouville form of Prop. 3.3(c).

**Exact fix.** Split the row:

- (E)/(E′) as the fixed-point equation of $\Pi$ for bodies of revolution: NEW AS FAR AS WE CAN TELL.
- Prop. 3.1 and 3.3(a), the radii $U=W+2sW'$: KNOWN IN SUBSTANCE (Mielke-Sulz).
- Prop. 3.3(c), the Riemann–Liouville form: KNOWN IN SUBSTANCE (Mielke-Sulz (16)). The measure form is a sketch.
- Prop. 3.3(b) and (d): NEW AS FAR AS WE CAN TELL (elementary).

### H13 (minor) — the September 2026 preprint and the three-dimensional theorem

**What we found.**

- The "web page dated September 2026" exists. It distributes a preprint PDF titled *Petty's projection-volume conjecture in dimensions at least four*, dated 24 September 2026, in a public online repository. Its title page names an organization rather than individual authors.
- Its Theorem 1.1 claims, for every $n\ge4$ and every convex body $K\subset\mathbb R^n$, that $|\Pi K|/|K|^{n-1}\ge\kappa_{n-1}^n\kappa_n^{2-n}$, with equality iff $K$ is an ellipsoid.
- It cites Chen–Feng–Li–Xi–Xu for $n=3$, and Mielke-Sulz for bodies of revolution in every dimension $n\ge3$.
- It is not refereed. Third-party pages report a machine-checked formalization of its argument; we did not verify the preprint or that report.
- It contains no classification of fixed points of $\Pi$ or $\Pi^2$.
- Separately, the three-dimensional theorem exists as S. Chen, Y. Feng, Y. Li, D. Xi, L. Xu, *Petty's conjectured projection inequality in dimension three*, preprint dated 7 August 2026 (archive identifier MathSciDoc 2608.23001). It proves $|\Pi K|/|K|^2\ge3\pi^2/4$ in $\mathbb R^3$, with equality exactly for ellipsoids. The paper (`main.tex`, §1) cites it only through Gardner's update ("we have not seen this paper").

**Exact fix.**

- The constructor's sentence is accurate. Add the title and the date (24 September 2026) and the words "not refereed".
- Cite the Chen et al. preprint directly.
- Keep the remark that neither result classifies solutions of (FP)/(P2): the cube and the cylinder solve (FP) with $P=8>3\pi^2/4$.

### H14 (minor) — §8 dynamics: one missing lemma

**What is wrong.** "Lemma S for (P2) holds iff every orbit of $N$ converges to the ball or to the cylinder" needs the following. If the $\omega$-limit set of an orbit of a continuous self-map of a compact metric space is finite and consists of fixed points, it is a single point.

**Exact fix.** Add: "(A finite $\omega$-limit set of a continuous map on a compact metric space is a single periodic orbit; here it consists of fixed points, hence is one point.)" LaSalle's principle for $P$ is correctly applied: $P$ is continuous in the Hausdorff metric, the normalized class is compact, and the equality case of Schneider's inequality identifies the invariant set.

### H15 (minor) — §11 alternative lemma: the range of $\alpha_0$

**What is wrong.** "$\langle f^{\alpha_0}\rangle\ge1$ for some $\alpha_0<3/4$" is trivially true for $\alpha_0=0$ and gives nothing for $\alpha_0<0$. Rem. 2.4 correctly has $\alpha_0\in(0,\frac34)$.

**Exact fix.** Replace by "$\langle f^{\alpha_0}\rangle\ge1$ for some $\alpha_0\in(0,\frac34)$". The proof is convexity of $F(\alpha)=\log\langle f^\alpha\rangle$ with $F(0)=0\ge F(\frac34)$, which then forces equality in the affine isoperimetric inequality.

### H16 (minor) — Summary statements

**What is wrong.**

- Item 2's geometric form ("shadow = $2\pi\times$ generating flux") holds for the rescaled body $\hat K=K/2\pi$ with $\Pi\hat K=\pi\hat K$ and generating measure $\hat\mu=\psi\sigma/2\pi$. For $K$ itself the factor is $2\pi^2$.
- Item 2 should also state its class: zonoids of revolution with a generating density.
- Item 4 should say "absolutely continuous generating measure with density $\psi\in L^1(t^{-1/2}dt)$".

**Exact fix.** Add these qualifiers.

---

## 4. Numerics

### 4.1 Reruns of `code_B/` (copies in a temporary directory; `nice -n 10`; 2 threads)

| script (arguments) | result | reproduced |
|---|---|---|
| `scalar_eq.py` | ball residual $1.1\cdot10^{-16}$; ellipsoid closed forms $\le5.1\cdot10^{-12}$; identities $\le4.6\cdot10^{-10}$; comparison with constructor A's code: max relative cell error $1.3\cdot10^{-3}$, median $10^{-4}$, cumulative $\le3.6\cdot10^{-5}$ | JSON identical |
| `newton_search.py 40 200` | 136 ball, 20 zero, 25 not converged, 19 nonconstant (17 at $S_1$, 2 at one spurious solution); eigenvalues $2,-1,\frac34,-\frac58,\frac{35}{64},\dots$ to $10^{-12}$ | JSON identical |
| `signed_solution.py` | $S_1$ values as in the text; deflation finds $S_2,S_3$ and spurious solutions | JSON identical |
| `second_signed.py` | $S_2$ values as in the text | JSON identical |
| `jets_check.py` | jet identities: $S_1$ $3\cdot10^{-10}$ (first order), $1.4\cdot10^{-11}$ relative (second order); $S_2$ $7\cdot10^{-13}$, $2\cdot10^{-9}$ | JSON identical |
| `positive_search.py 40 400` | 388 ball, 0 positive nonconstant, 2 stalled at residual 0.445, 10 invalid starts | JSON identical |
| `jensen_pair.py` | grid constraints $\ge-3.2\cdot10^{-13}$ on its 161 points | JSON identical (but see H1) |
| `lemma_m_algebra.py` | both symbolic identities reduce to 0 | JSON identical |
| `saddle_check.py` | as stored | JSON identical (but see H2) |
| `lemma_m_check.py` (NTH $=4\cdot10^4$, $1.6\cdot10^5$, $6.4\cdot10^5$) | maxima $3.33\cdot10^{-5}$ and $5.18\cdot10^{-5}$ at $6.4\cdot10^5$ nodes, identical to the stored values; linear decrease in the node count | yes |

### 4.2 Independent checks of the scalar theory

- **`scalar_eq_independent.py`.** Two non-constant test densities, $\psi_1=1+0.6t-0.5t^2+0.3\sin5t$ and $\psi_2=\frac12e^{\cos3t}$, with $K=Z(\psi(v_3^2)\sigma)$ built from direct quadrature of $h_K$.
  - T1: the generating density of $\Pi K$, obtained from projection areas $|K|u^\perp|$, equals $2\pi^2(UW)(1-t)$ to relative $1.1\cdot10^{-8}$ and $2.3\cdot10^{-8}$. This confirms Thm 3.2 without using Lemma 2.1.
  - T2: $r_K=2\pi\sqrt sW$ to $5\cdot10^{-8}$ relative.
  - T3: principal radii $2\pi W$ and $2\pi U$ to $10^{-7}$ relative.
  - T4: $U=W+2sW'$ and $(sW^2)'=UW$ to $6\cdot10^{-9}$ and $1.8\cdot10^{-8}$.
  - T5: ellipsoid constants to $10^{-7}$.
  - T6: the linearization at the ball has eigenvalues $2,-1,\frac34,-\frac58,\frac{35}{64}$ to $10^{-6}$ (finite differences).
- **`signed_solutions_independent.py`.** 150 random starts at $M=80$: 38 ball, 73 zero, 8 failed, 31 nonconstant. The 31 nonconstant runs reach exactly three distinct solutions, $S_1$, $S_2$, $S_3$ (table in H3). All three satisfy $\psi(1)=\psi(0)^2$ to $3\cdot10^{-12}$, $\psi'(1)=-\psi(0)\psi'(0)$ to $4\cdot10^{-9}$, and the second-order jet identity to $4\cdot10^{-8}$ relative to its largest term. $U$ changes sign (2, 1 and 3 times). $W$ has no sign change: it is positive for $S_1$ and negative throughout for $S_2,S_3$, since $W(0)=\psi(0)<0$. So none of the bodies is convex, as stated (wording: H3).
- **`positive_search_independent.py`.** Levenberg–Marquardt in $\log\psi$ at $M=60$, 300 starts: 294 reach the ball; 0 positive nonconstant solutions; 6 stall with residual $\ge0.49$ and $\min\psi\approx10^{-9}$, i.e. drifting to the boundary of positivity. This agrees with the constructor's search.
- **`bernstein_rho.py`.** See H3.
- **`saddle_exact.py`.** See H2. The exact second variation of $\log F$ along the degree-$k$ zonal harmonic is $\frac{3\lambda_k}{16\pi^3}\big[\lambda_k\big(1-\frac{k(k+1)}2\big)-\pi\big]\frac{4\pi}{2k+1}$, giving $-\frac3{20}$, $\frac1{576}$, $-\frac3{1024}$.
- **`jensen_pair_check.py` and `jensen_pair_bump.py`.** See H1.

### 4.3 Independent check of Lemma M (`lemma_m_independent.py`)

**Method.** No generating measures are used. Every planar area is computed directly as the area of $K|u^\perp$:

- a circumscribed polygon is built from sampled support values, with the edge normals of the projection inserted so that flat edges are exact;
- Richardson extrapolation in the number of directions;
- mixed areas by polarization.

**[col_3]** (Thm 9.1). $K=Z+C+D+D_3+s_1I_1+s_2I_2+s_3I_{p_3}$, with $Z$ an ellipsoid, $C,D,D_3$ ellipses in three planes through $e_1$, and three segments, with generic random parameters (3 seeds).

- The identity $|K|u^\perp|=4H_2h_D(J_2u)+h_{A_2}(u)+X|u_3|$ on $E_2$, with $X=|A'|+4s_1H_2+|\cos\phi_3||D_3|$, holds to $\le9.7\cdot10^{-10}$ (values $\approx10$–$50$). The area formula $|\kappa J_2D+X[-e_3,e_3]|=\kappa^2|D|+4X\kappa\delta_3$ holds to $4.2\cdot10^{-11}$.
- Sensitivity: dropping $|\cos\phi_3|$ gives errors $1.0\cdot10^{-2}$, $0.29$, $0.68$; using $\eta_2$ instead of $H_2$ gives $5.3$, $4.0$, $2.7$.

**[np_3]** (Prop. 9.3). $K=Z+C+D+D'+s_1I_1+s_2I_2+s_qI_3$. The identity with $X_3$ and $X_1$ holds to $\le4.2\cdot10^{-11}$, and the area formula to $2.3\cdot10^{-12}$.

**Final algebraic identities** of Thm 9.1 and Prop. 9.3. 2000 random parameter sets give relative residuals $3.8\cdot10^{-14}$ and $8.9\cdot10^{-15}$, independently of the symbolic script.

**Sanity checks.** Ball, ellipsoid, disc plus segment, and two segments: errors $\le2.4\cdot10^{-14}$.

### 4.4 What the numerics do and do not show

- They confirm Thm 3.2 and Thm 9.1/Prop. 9.3 independently.
- They confirm the existence of exactly three sign-changing solutions in the searched region.
- They confirm the absence of positive nonconstant solutions in about 1050 searches (constructor about 600; ours 450).
- They are evidence only for Lemma S. They say nothing about non-smooth or singular generating measures.

---

## 5. Proof audit notes (what was re-derived)

- **Prop. 1.1.**
  - $\Pi(T^{1/2}K)=(\det T)^{1/2}T^{-1/2}\Pi K$.
  - For a body of revolution, the normal form $\mathrm{diag}(aU,b)$ acts as $\mathrm{diag}(a,a,b)$.
  - Ellipsoids, strict convexity and rotational symmetry about $e_3$ are preserved.
- **Lemma 2.1.**
  - Differentiation of the 1-homogeneous extension; the band and coarea limit gives $D^2H=2|x|^{-1}M_g$.
  - The trace gives $(\Delta+2)\mathcal Cg=2\mathcal Rg$.
- **Thm 2.3.**
  - $d\nu_i=\frac1\pi\langle v,e_i'\rangle^2ds$ are probability measures on $u^\perp$, since $\int_{u^\perp}\langle v,e\rangle^2ds=\pi$.
  - Jensen for each $\nu_i$, then summation.
  - $\int\mathcal R\varphi=2\pi\int\varphi$.
  - Equality case: $f$ is constant on every great circle, hence constant.
  - Scaling: $f_{\lambda K}=\lambda^2f_K$ with $\lambda=\pi/c$ gives $8\pi\log(c/\pi)$.
- **Rem. 2.4.** All constants re-derived (H6).
- **Prop. 3.1 and Thm 3.2.**
  - Normal-plane parametrization with $v_3^2=s\sin^2\varphi$.
  - Uniqueness of even generating measures.
  - The normalization $S_K=4\pi^2g\sigma$ for $\Pi K=2\pi^2K$.
- **Prop. 3.3.**
  - (a): $U=2(sW)'-W$ and $sW^2\to0$.
  - (b): integration by parts.
  - (c): substitution.
  - (d): Archimedes ($\int_{v_3\ge\cos\theta}v_3\psi(v_3^2)d\sigma=\pi\int_{1-s}^1\psi$), Codazzi, and the shadow area $\pi r^2$ of each cap.
- **Thm 4.1.**
  - Step 0: Hölder with $p'<2$, then $U,W\le\sup_{[0,1/2]}\psi$ on $[0,\frac12]$, since $\int u=\int w=1$.
  - Step 1: Hardy–Littlewood $I^\beta:C^\gamma\to C^{\gamma+\beta}$ for non-integer exponents, after cutting off near $0$.
  - Step 2: $w$ and $(xw)'=\frac1\pi(1-2x)/\sqrt{x(1-x)}$ are integrable.
  - Step 3: the bootstrap gains $\frac12$ per cycle.
  - Positivity and $C^\infty_+$ follow as written. The parenthetical is correct (H8).
- **Cor. 4.2.** Compactness from the uniform $C^k$ bounds of Thm 4.1, Ivaki 2018, then the ellipsoid-of-revolution case ($\Pi E=cE$ forces $E$ to be a ball).
- **Thm 5.1.**
  - Identity (5.1): $A_e-m=\frac{1-\tau}\tau\big(W(1)^2-W(1-\tau)^2\big)$.
  - $W=\mathcal AA_e$ inherits monotonicity.
  - Both monotone cases force $A_e\equiv m$, then $m=1$.
  - Geometric form: $A_e(\tau)=(r(\frac\pi2)^2-r(\theta)^2)/\cos^2\theta$.
- **Thm 6.1.** Degrees $2n+1$ and $n+1$ in (E′) force $n=0$, then $\kappa=1$.
- **Prop. 6.2.**
  - $b_k=\frac2\pi B(k+\frac12,\frac32)=C_k/4^k$.
  - Recursion $a'_j=(j+1)\sum b_kb_la_ka_l$.
  - Orders 0, 1 and 2 match the three stated identities.
- **§8.**
  - Critical points of $F$: $\delta|Z|=2\langle\nu,h_{\Pi Z}\rangle$ and $\delta\langle\mathcal C\mu,\mu\rangle=2\langle\nu,h_Z\rangle$.
  - Saddle coefficients (exact; H2).
  - Hilbert-metric Lipschitz constant 2 and the neutral eigenvalue $-1$.
  - LaSalle (H14).
- **Thm 9.1.**
  - Normalization; structure of $\Pi K$ (atoms at the poles of rich lines on $E_1$; line parts $G_1,G_2,G_k$; diffuse part $\supseteq\Pi Z$).
  - The only rich line of $\Pi K$ through $e_2$ is $E_1$.
  - Matching of line parts on $E_2$; the mixed-body formula $h_{2\Pi(D,Y)}(u)=4h_D(J_2u)h_Y(e_2)$.
  - $\kappa_2>4H_2$, since $h_{(\Pi Z)|E_2}>0$.
  - The projection $\Pi K|E_2=\kappa_2J_2D+X[-e_3,e_3]$ and every term of $X$ (in particular $a_m|\cos\phi_m|-4s_1h_{D_m}(e_2)=|\cos\phi_m||D_m|$).
  - Area formula $\kappa_2^2|D|+4X\kappa_2\delta_3$.
  - Final identity with $|A'|\ge|C|>0$.
  - The case $n=2$ (no $D_m$, no $p_k$) is covered.
- **Cor. 9.2.** Constructor A's Corollary 3.6 together with (FP) $\Rightarrow$ (P2).
- **Prop. 9.3.**
  - $a_2=|D|+4s_1\delta_3+4s_q\delta_1+4s_1s_q$.
  - Area formula with two segments, $+4X_1\kappa\delta_1+4X_1X_3$.
  - Final identity and the chain $|D|<16s_1s_qH_2/\kappa_2<4s_1s_q$.
  - Affine invariance of the area inequality.
- **§11.**
  - $\int_0^1\log\psi\,t^{-1/2}dt=\frac1{2\pi}\int_{S^2}\log g\,d\sigma$, by Archimedes and then $t=z^2$.
  - $\hat K=K/2\pi$ has $\Pi\hat K=\pi\hat K$ and curvature function $g$, so S\* is the reverse of Thm 2.3.
  - Sufficiency via Thm 4.1 and Prop. 1.1 for $L^p$ densities, $p>2$.
  - The running-mean alternative is Thm 5.1. The $\alpha_0$ alternative holds on $(0,\frac34)$ (H15).

---

## 6. Novelty

### 6.1 Sources consulted

- Milman–Shabelman–Yehudayoff, Invent. Math. 241 (2025) (intersection-body fixed points; §9.2 on (P2); Appendix A regularity for $I^2K=cK$).
- Mielke-Sulz, arXiv:2609.13517 (Petty's conjecture for bodies of revolution, including the radii $\alpha_g$, $\alpha_g+t\alpha_g'$ and representation (16)).
- Saroglou–Zvavitch, J. Funct. Anal. 272 (2017).
- Ivaki, Mathematika 64 (2018), and Ivaki, J. Funct. Anal. 272 (2017).
- Petty 1971; Weil, Arch. Math. 22 (1971) (polytopes), and Weil, Math. Z. 148 (1976) (curvature function of $\Pi K$, via Saroglou–Zvavitch §2).
- Goodey–Weil (cosine and Funk transform identities).
- Schneider's book, 2nd ed. (pp. 570–571), and Schneider 1987.
- Saroglou, Adv. Appl. Math. 67 (2015).
- Ortega-Moreno–Schuster, Adv. Math. 392 (2021), and a recent article on fixed points of Minkowski valuations (which surveys Ivaki's two papers).
- Chen–Feng–Li–Xi–Xu (preprint, 7 August 2026).
- The 24 September 2026 preprint for $n\ge4$ (H13).
- A web essay (2026) on the revolution case of Petty's conjecture.
- General searches for projection bodies of bodies of revolution and for $\Pi K=cK$.

None of these contains (E)/(E′) as a fixed-point equation, the regularity, monotone, polynomial or jet theorems, the Jensen inequality of Thm 2.3, or the exclusion of [col_n].

### 6.2 Recommended labels

| result | constructor's label | recommended label | reason |
|---|---|---|---|
| Prop. 1.1 (reduction) | KNOWN, elementary | KNOWN | $GL$-covariance of $\Pi$ |
| Lemma 2.1 (curvature tensor) | KNOWN in substance | KNOWN IN SUBSTANCE | Goodey–Weil trace identity; Weil 1976 |
| Cor. 2.2 (★★) | KNOWN in substance | KNOWN IN SUBSTANCE | Weil 1976 determinant formula (H5) |
| Thm 2.3 (Jensen inequality) | NEW AFAWCT | NEW AS FAR AS WE CAN TELL | not found; short consequence of Lemma 2.1 |
| Rem. 2.4 | combination of KNOWN | KNOWN (combination) | Minkowski; affine isoperimetric; Mielke-Sulz (or Chen et al.) |
| Prop. 3.1, Prop. 3.3(a) | bundled as NEW | KNOWN IN SUBSTANCE | Mielke-Sulz radii (H12) |
| Thm 3.2, (E)/(E′) as fixed-point equation | NEW AFAWCT | NEW AS FAR AS WE CAN TELL | ingredients known; equation not found |
| Prop. 3.3(b), (d) | bundled as NEW | NEW AS FAR AS WE CAN TELL | elementary |
| Prop. 3.3(c) | bundled as NEW | KNOWN IN SUBSTANCE | Mielke-Sulz (16) |
| Thm 4.1 | NEW AFAWCT | NEW AS FAR AS WE CAN TELL | technique analogous to Milman–Shabelman–Yehudayoff Appendix A |
| Cor. 4.2 | NEW AFAWCT | NEW AS FAR AS WE CAN TELL | uses Ivaki 2018 |
| Thm 5.1, Cor. 5.2 | NEW AFAWCT | NEW AS FAR AS WE CAN TELL | |
| Thm 6.1, Prop. 6.2, Cor. 6.3 | NEW AFAWCT | NEW AS FAR AS WE CAN TELL | |
| §7.1 linearization | KNOWN in substance | KNOWN IN SUBSTANCE | linearization of Weil's $\mathcal Q$ (Saroglou–Zvavitch); Funk eigenvalues classical |
| $S_1,S_2,S_3$ | NEW AFAWCT | NEW AS FAR AS WE CAN TELL [numerical] | |
| §7.4 (with the new example) | — | NEW AS FAR AS WE CAN TELL [numerical] | |
| Variational saddle (§8) | — | NEW AS FAR AS WE CAN TELL (negative result) | |
| Lyapunov/LaSalle (§8) | KNOWN in substance | KNOWN IN SUBSTANCE | Schneider's class reduction, used by Saroglou–Zvavitch (H11) |
| Thm 9.1, Cor. 9.2 | NEW AFAWCT | NEW AS FAR AS WE CAN TELL | extends constructor A's Thm 3.5 |
| Prop. 9.3 | NEW AFAWCT | NEW AS FAR AS WE CAN TELL | |

### 6.3 Petty's conjecture: state of the art, as relevant to the paper

- **Bodies of revolution:** Mielke-Sulz (arXiv, September 2026).
- **Three dimensions:** Chen–Feng–Li–Xi–Xu (preprint, August 2026).
- **Dimensions $n\ge4$:** the 24 September 2026 preprint (H13).

All three are unrefereed as far as we can tell. If all are correct, Petty's conjecture holds for all $n\ge3$. The classification of solutions of (FP)/(P2) is still open, because solutions need not minimize $P$: the cube and the cylinder have $P=8$. None of these sources addresses fixed points beyond this remark.

---

## 7. Fixes the paper must apply if it incorporates constructor B's results

1. **Theorem A / Lemma M.** State Thm 9.1 as a theorem: no body of type $(\mathcal C_n)$, $n\ge2$, solves (P2). The open Lemma M (`main.tex`, line 549) then concerns $(\mathcal P_n)$, $n\ge3$, only. Add the necessary conditions of Prop. 9.3, and cite the independent numerical confirmation (§4.3).
2. **Lemma S partial results.** Include Thm 3.2 (with the H12 credit split), Thm 4.1 (with the H8 lemma), Cor. 4.2, Thm 5.1/Cor. 5.2, Thm 6.1, Prop. 6.2 (H9 wording) and Thm 2.3, each with the labels of §6.2.
3. **Citations.**
   - Weil 1976 for the curvature function of $\Pi K$ (H5).
   - Mielke-Sulz for the principal radii and the Riemann–Liouville form (H12).
   - Ivaki 2018 only (H11).
   - Schneider, not Petty, for class reduction (H11).
   - Chen–Feng–Li–Xi–Xu directly (H13). The $n\ge4$ preprint is optional, described neutrally as unrefereed (H13).
4. **Numerical statements.**
   - Corrected $S_1$–$S_3$ values and $\rho$ (H3).
   - Exact saddle coefficients (H2).
   - Both Lemma M test bodies plus the non-round $n=3$ check (H4).
   - The replacement Jensen-pair example and the pole conditions (H1).
5. **Small mathematical repairs.**
   - Cor. 2.2 converse (H5).
   - Rem. 2.4 wording (H6).
   - Prop. 3.3(d) equator (H7).
   - (E′) for $L^1$ densities (H8).
   - Prop. 6.2 wording (H9).
   - Rem. 4.3(i) tag (H10).
   - Finite $\omega$-limit lemma (H14).
   - $\alpha_0\in(0,\frac34)$ (H15).
   - Normalization statements (H16).
6. **Introduction.** In `main.tex` §1 ("we have not seen this paper"), replace the sentence by a direct citation of Chen et al., or keep it if the coordinator prefers not to cite unrefereed preprints.

---

## 8. Decisions for the coordinator

1. Whether to keep §7.4 in the paper at all. If kept, use the replacement example (H1) and label it [numerical].
2. Whether to relabel the Banach–Mazur version of Cor. 4.2 as [proved] after adding the two missing sentences (H10).
3. Whether to cite the unrefereed Chen et al. preprint and the $n\ge4$ preprint directly. This affects Rem. 2.4 (H6) and the introduction (H13).
4. Whether to restate Thm 5.1/Cor. 5.2 for $L^1(t^{-1/2})$ densities with the lemma of H8, or to restrict them to continuous densities.
5. Whether to include $S_3$, whose decay is slower ($\rho\approx1.4$), with the corrected values, or only $S_1$ and $S_2$.
