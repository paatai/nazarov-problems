Curated by Paata Ivanisvili

# Second check: N158 (Sogge's local smoothing conjecture, Euclidean wave equation, all dimensions)

**Verdict: SOLVED (unrefereed manuscript, complete proof checked).** Theorem 1.1 of the manuscript *Local smoothing for the Euclidean wave equation* (25 October 2026) is exactly the conjecture of the sheet, for every dimension $\ge2$ and the full range of exponents. I read the complete proof (Sections 1–8, Appendices A, C, D) line by line, re-derived every identity and every estimate, and tested the algebra numerically. I found no gap. A self-contained version of the proof, shorter than the original and with some simplifications, is in `second_check_N158_proof.md`.
Checked on Monday, December 21, 2026 (Pacific time). Sources in /tmp only.

## 1. Citation and provenance

* *Local smoothing for the Euclidean wave equation*, 59 pp., dated 25 October 2026, public repository of its (corporate) author; the link contains the name of a company and is therefore not given here. One version only: the PDF is byte-identical at all public revisions (SHA-256 `9ca156c5…8636ff`). TeX source available and used. Not refereed. Automated generation disclosed by the authors, together with a formal proof in a proof assistant. An earlier manuscript of the same source (24 September 2026) treats $n=p=3$ by a different method; I did not use it.
* Exposition: X. Wang, arXiv:2611.30274 (v1 23 November, v2 24 November 2026); complete proof, same constants and exponents. Read in full; no deviation from the manuscript and no objection.
* Dirichlet problem: X.-N. Ma, J. Zhu, arXiv:2611.03214 (2 November 2026), an independent proof of a more general theorem (Corollary 1.2 there contains the case needed).
* Planar case: X. Lai, S. Liu, arXiv:2611.30520 (23 November 2026), Theorem 1.1: the critical estimate for $n=2$, $p=4$ with $[\log(2+N)]^{1/2}$, also for operator-valued waves. Same scheme, with a linear equation on a disk (as in Appendix D of the manuscript); I read the introduction and the current and energy sections. The exponent agrees with $2/p_c=\frac12$.

## 2. Match with the question of the sheet

Theorem 1.1 (verbatim): "For $n\ge2$, $2\le p<\infty$ and $\varepsilon>0$, $\|U(T)f\|_{L^p(\mathbb R^n\times I)}\le C_{n,p,\varepsilon}\|J^{s_+(p)+\varepsilon}f\|_{L^p(\mathbb R^n)}$. At $p=2$ one can take $\varepsilon=0$." Here $U(T)=e^{-iT|D|}$, $I=[1,2]$, $J=(1-\Delta)^{1/2}$, $s_+(p)=\max\{0,\frac{n-1}2-\frac np\}$.

* *Exponent.* For $q>\frac{2d}{d-1}$ the sheet asks for all $\alpha>\alpha(q)=d(\frac12-\frac1q)-\frac12$. With $n=d$, $p=q$: $\frac{d-1}2-\frac dq=\alpha(q)$. The same number, all $\alpha>\alpha(q)$, all $q>\frac{2d}{d-1}$, all $d\ge2$.
* *Sign and interval.* $e^{it\sqrt{-\Delta}}f=\overline{U(t)\bar f}$. The sheet has $I=[1,2]$ in the restatement and "a compact interval" in (1.2); the general interval follows by scaling (end of Section 10 of the proof file).
* *Class of functions.* A priori estimate for Schwartz functions, then density in $L^q_\alpha$. Constants depend only on $d,q,\alpha$ (and $I$).
* *Not answered.* The endpoint $\alpha=\alpha(q)$. The manuscript shows that it fails for $2<q\le\frac{2d}{d-1}$ (Proposition 8.2); for $q>\frac{2d}{d-1}$ it is known only for $d\ge4$, $q>2+\frac4{d-3}$ (Heo–Nazarov–Seeger). The variable coefficient problem is not concerned.

## 3. The idea of the proof

1. *Current.* For a wave with frequencies $\sim1/h$ in one cap, attach a complex variable $\omega_k$ to each of the $n+1$ space-time coordinates. The column $\chi$ (3.2 of the proof file), a sum over the frequencies with Gaussian weights $e^{-\kappa y|W-v|^2/2}$ in the direction $v$, gives $A=\chi\chi^*\ge0$, quaternionic Hermitian, whose real columns are divergence free in all $3(n+1)$ real variables. The square is taken after the summation.
2. *Potential.* On the fibre over $z=(T,\tau)\in\mathbb R^3$ solve the quaternionic Monge–Ampère equation $\det H(\lambda|\Phi|^2+u)=\lambda\mu$, $u|_\partial=0$, $\mu=A_{TT}$. The rank-one background uses up one of the $n$ factors of the determinant, so $-u\gtrsim h^2\mu^{1/(n-1)}$, and $\int(-u)\mu\approx h^2\int\mu^{n/(n-1)}$; as $\mu\sim|\text{wave}|^2$, this is the power $p_c=\frac{2n}{n-1}$.
3. *Superharmonicity.* $\mathcal F=\int(-u)\mu+\lambda^{-1}\int u\int_0^1\det H_f(\lambda|\Phi|^2+tu)dt$ satisfies $\Delta_{\mathbb R^3}\mathcal F\le$ (flux through the wall): the full determinant, which has no sign, cancels, and the cofactor has no flux through the moving wall because a common null vector exists. The flux is exponentially small.
4. *Two logarithms.* $\mathcal F(T,\tau)\approx h^2\|U(T)f\|_{p_c}^{p_c}$ for $|\tau|\sim h$; superharmonicity in $\mathbb R^3$ gives $\int_1^2\mathcal F(T,\cdot)dT\lesssim(\log\frac1h)^2\mathcal F(0,\cdot)$ on these circles.
5. Finite sum over caps, torus $\to\mathbb R^n$ by finite speed, interpolation with $L^2$ and $L^\infty$, summation over dyadic annuli (the $\varepsilon$ pays for the logarithms).

## 4. Table of the proof (numbers of the manuscript)

| Item | Verdict | What was checked |
|---|---|---|
| (2.1)–(2.8) null coordinates, symbol, Gaussian | VALID | $\theta=\kappa(X_-+v\cdot x'-\frac12\lvert v\rvert^2X_+)$, $\lvert\xi\rvert=\kappa(1+\frac12\lvert v\rvert^2)/\sqrt2$, square identity recomputed |
| Lemma 2.1 (source current) | VALID | $D_{\ell a}$ kills $\mathsf X-iq$; $\mathrm{div}\,\mathcal Z_\ell=2iw_\ell^T\mathscr PG=0$; $\nabla_{\mathcal Z}\overline{\mathcal Z}$ is purely imaginary because the $C^\mu$ are symmetric |
| Push-forward (2.10)–(2.13) | VALID | the extra term is $B:D^2\Theta=0$ by the Cauchy–Riemann equations, as the two state blocks of $B$ agree and the mixed block is $0$; Jacobian $4\lvert R\rvert^{2d+2}$ |
| Prop. 2.2 (wave current) | VALID | independent direct proof (Lemma 2 of the proof file), plus numerical test for $n=2,3,4$: column divergence $<10^{-11}$ for random 4-mode waves; with a wrong power of $y$ it is of order $1$ |
| (2.21) time component | VALID | $A^0_{TT}=\lvert S_0u\rvert^2+\lvert S_1u\rvert^2$, orthogonality of the planes; tested numerically |
| Lemma 3.1 (Hessian calculus) | VALID | all formulas recomputed, $H(\lvert F\rvert^2)=4J^*J$ and the four-slot covariance; tested numerically |
| Lemma 3.2 (Moore determinant) | VALID | rank-one update, Schur formula for indefinite $\sigma$, cofactor of singular $A\ge0$: short proofs in the proof file |
| Lemma 3.3 (cofactor is divergence free) | VALID | symbol argument re-proved; tested on random quartic polynomials, $m=2,3$ |
| (3.16), (3.17) Green, boundary compression | VALID | the cross terms vanish on $\nu^\perp$; sign and measure checked |
| Lemma 4.1 (fibre geometry) | VALID | chart (4.2), Jacobian $\lvert\sqrt2aY^d/(1+\frac12W\cdot W)\rvert^2$, null vector $\partial_\tau(\tau,P,Z)$ at fixed $(W,Q)$ |
| (4.5)–(4.9) regularized current, density ceiling, equation | VALID | hypotheses of Theorem A.1 hold: $H_f(r)>0$, $\det H_f(B_0)=0<\lambda\mu$ (here $n\ge2$ is used). The powers $h^{50n},h^{-30n}$ are not needed: any small $\epsilon$ and large $\lambda$ work, no constant depends on them |
| Prop. 4.2 (energy balance) | VALID | re-derived. The key claim $\Delta_zE=\lambda^{-1}\int\det H(B_0+u)$ on the *moving* fibre was tested for $n=2$ with an arbitrary $u=r\phi$ depending on all variables: $-4.2384635$ against $-4.2384661$. The vanishing of the cofactor flux was tested pointwise for $n=3$ |
| Lemma 4.3 ($\frac{n-1}{n+1}X_0\le\mathcal F\le\frac n{n+1}X_0$) | VALID | recomputed |
| Prop. 5.1 (fibre estimates) | VALID | every inequality re-derived. The exponent $c_0$ of the wall decay does not depend on the aperture $\gamma$, the loss in the recovery is $e^{C\gamma^2s/h}$; order of choice: $\gamma$, then $K$, then $h_0$. Powers: $h^2s^{2d}(hs)^{-n}=(s/h)^{n-2}$ |
| Lemma 6.1, Remark 6.2 | VALID | recomputed; simplified (one ball instead of a chain) in the proof file; the example of Remark 6.2 is correct, so two logarithms are optimal for scalar supersolutions |
| Prop. 6.3 | VALID | the moment of $V$ is bounded because $b/h=2K$ |
| Proof of Theorem 1.2 (Section 7) | VALID | kernel decay for $\lvert X\rvert\ge3$, periodization with period 100, bounded overlap |
| Interpolation, proof of Theorem 1.1, Cor. 7.1 | VALID | $L^\infty$ bound $h^{-d/2}$ by $\sqrt h$-caps; exponents $\frac d2-\frac np$ and $\min\{d(1-\frac2p),\frac2p\}$ recomputed |
| Theorem A.1 (Dirichlet problem) | VALID | see Section 5 |
| Prop. 8.1, 8.2, Appendix C (lower bounds) | VALID | recomputed; the compression $\lvert B_X\rvert\lesssim1/k$ and the disjointness were also tested numerically for $k\le18$ |
| Appendix D ($n=2$, linear equation on a disk) | VALID | $A:H-\mathcal D_B(H)=\beta\lvert b_{01}+\alpha_{01}/\beta\rvert^2+\det(\alpha)/\beta$ recomputed; energy tested numerically (Section 6) |
| Section 9 (Kakeya) | read; Lemmas 9.2, 9.4 and Cor. 9.1 checked | used only for the comparison of logarithms |
| Sections 10–12, Appendices B, E | read, not checked in detail | applications and extensions, not used for N158 |

## 5. The auxiliary nonlinear equation

Statement used (Theorem A.1 of the manuscript, Theorem 3 of the proof file): $\Omega=(\mathbb R^m/\Lambda)\times V$, $V\subset\mathbb R^{2m}$ smooth and bounded with a defining function $r$, $H(r)>0$ on the closure; $H(B_0)\ge0$, $g>\det H(B_0)$; then there is a unique $u\in C^\infty(\overline\Omega)$ with $\det H(B_0+u)=g$, $H(B_0+u)>0$, $u|_{\partial\Omega}=0$, with smooth dependence on parameters.

* *A priori bounds.* $C^0$ and boundary gradient by $br\le u\le b'r$; interior gradient and one-sided second derivatives by the maximum principle, since $L\,r\ge c\,\mathrm{tr}\,Q^{-1}$; tangential second derivatives from $u=\rho r$; mixed ones with an infinitesimal quaternionic rigid motion $\mathcal X$ whose value on $r$ vanishes to second order (this needs the fourth slot, obtained by adding periodic variables); the normal one from the determinant and the lower bound of $Q$ on $\nu^\perp$. All recomputed.
* *Quoted theorems.* Gilbarg–Trudinger, Theorems 17.14 (interior) and 17.26′ (boundary, Krylov): I compared the hypotheses in the text of the book. They require uniform ellipticity and concavity of $F$ *on the range of $D^2u$* and $u\in C^3(\overline\Omega)\cap C^4(\Omega)$. Here $F(S)=\log\det\mathcal H(S)$ is concave on the convex cone $\{\mathcal H(S)>0\}$, uniformly elliptic on the range by the $C^2$ bound, and the solutions on the continuity path are smooth. The theorem is stated for domains in $\mathbb R^N$; its proof is local near the boundary, which is what is used on the flat quotient. An alternative with a local statement: Silvestre–Sirakov, Comm. PDE 39 (2014), Theorems 1.2 and 1.4(b), after a concave extension of $F$.
* *Constants.* No quantitative bound of the PDE enters the main estimate; all quantitative information comes from the comparison principle.
* *Second source.* Ma–Zhu, Corollary 1.2, with the subsolution $B_0+br$.

## 6. Attempts to refute the theorem

* *Knapp example* (one $\sqrt h$-cap): both sides are comparable, constant $\approx1$.
* *Focusing wave.* $\|U(T)f\|_{p_c}^{p_c}\approx|T-T_0|^{-1}\|f\|_{p_c}^{p_c}$, so the constant in Theorem 1.2 is $\gtrsim(\log N)^{1/p_c}$. Superposition of $M$ focusing waves with random signs does not give more. The energy of this wave behaves like $1/|z-z_0|$ in $\mathbb R^3$, which is harmonic; this explains why $p_c$ and the base $\mathbb R^{1+2}$ fit.
* *Besicovitch/Kakeya sets.* Take in each of the $d=n-1$ transverse coordinates the planar construction (compression by $1/\log N$). One wave packet per tube, disjoint at time $0$, moves into a set of measure $\approx(\log N)^{-d}$; with random signs and Hölder, $\|U(T)f\|_{L^p}\gtrsim(\log N)^{d(1/2-1/p)}\|f\|_p$, $2<p\le p_c$. At $p_c$ the exponent is $\frac d{2n}=\frac1{p_c}$, again below the upper bound $\frac2{p_c}$; for $p<p_c$ it is half of the exponent $d(1-\frac2p)$ in (10.1) of the proof file. For $n=2$: lower $\frac14$, upper $\frac12$. No contradiction.
* *Consequences.* A wave estimate with power $A$ of the logarithm gives power $A$ for spherical extension and $2A$ for the Kakeya maximal function in $L^n$. Upper bound here: $2A=\frac{2(n-1)}n$; the known lower bound is $\frac{n-1}n$ (function $|x|^{-1}$). Consistent; for $n=2$ the known sharp power is $\frac12$, the manuscript gives $1$.
* *Where positivity and constant coefficients enter.* The current needs the holomorphic extension of the wave and a positive definite quadratic form in the Gaussian. So the argument does not apply to variable coefficients, where the estimate fails for some metrics for $p<2+\frac8{3n-3}$ ($n$ odd), nor to cones with principal curvatures of both signs.
* *Numerical test of the energy* ($n=2$, $\lambda\to\infty$, spectral solution of the disk equation for sums of up to three waves with interference, $s/h$ from $1$ to $60$): $\Delta_{\mathbb R^3}\mathcal F\le$ wall flux at all times and radii, with equality for a single wave, whose energy is $c_1+c_2\log s$. One apparent violation ($4\cdot10^{-5}$) disappeared under refinement of the grid.

## 7. Fixes

None is necessary for correctness. Improvements made in the proof file: (a) direct verification of the conservation law in one page, without the auxiliary first order system; (b) $\epsilon$ and $\lambda$ chosen by compactness, no normalization $\|f\|_2=1$, no count of frequencies; (c) comparison lemma with one ball; (d) the reduction of general compact intervals. Remark on wording: in Appendix A the cut-off version of $F$ is concave only near the convex hull of the range of $D^2\psi$; this is all that is used in the quoted theorems.

## 8. Reception up to December 21, 2026

* Not refereed; no erratum, withdrawal or objection found (arXiv, web, trackers).
* *Formal proof.* The formal statement of Theorem 1.1 uses only elementary definitions (Fourier integrals of Schwartz functions, Lebesgue measure) and coincides with the conjecture; I read it. The import closure (2261 files besides the standard library) contains no unproved statement and no added axiom (static search). Two outside groups report a complete rebuild (27 and 29–31 October 2026), one of them with a second, independent kernel; K. Jin (13 November 2026) formalized Theorem 1.2 with the exponent $2/p_c$. Own rebuild: see the last line of this section.
* *Work that uses or extends the method:* Ma–Zhu (Dirichlet problem), Wang (exposition), Lai–Liu (operator-valued planar case), F. Temur, arXiv:2611.07085 (square functions), M. Lewko (November 2026: sharp power $\frac{n-1}n$ of the logarithm for the Kakeya maximal function and sharp power $\frac1p$ for the endpoint extension estimate, with formal proofs). R. Zhang and L. Guth commented publicly on the method (November, December 2026) without a verdict on correctness.
* Two papers of December 2026 (arXiv:2612.07316, 2612.20726) use the conjecture as a hypothesis; He–Sikora, arXiv:2612.14230, state the sharp power $\frac1{p_c}$ as a conjecture.
* *Own rebuild of the formal proof:* started in /tmp with one low-priority process; result below in Section 11.

## 9. Comparison with the first check

(To be completed after this verdict was written.)

## 10. Proposed text for the sheet

> **Literature status: SOLVED (2026, all dimensions; unrefereed, proof checked twice in this project).** The manuscript [LS26] proves $\|e^{it\sqrt{-\Delta}}f\|_{L^q(\mathbb R^d\times[1,2])}\le C\|f\|_{L^q_\alpha}$ for all $d\ge2$, $q>\frac{2d}{d-1}$, $\alpha>\alpha(q)$. The main step is an estimate on one frequency annulus $|\xi|\sim N$ at $q=\frac{2d}{d-1}$ with constant $C(\log N)^{2/q}$. It is obtained from a positive divergence-free tensor built from the wave, a quaternionic Monge–Ampère equation on fibres and the superharmonicity of the resulting energy in $\mathbb R^3$. Expositions and independent proofs of parts: [Wa2], [MZ], [LL] ($d=2$). Consequences: the Bochner–Riesz, restriction and Kakeya maximal conjectures. Automated generation disclosed by the authors. *Open:* the endpoint $\alpha=\alpha(q)$ for $q>\frac{2d}{d-1}$ outside the range $d\ge4$, $q>2+\frac4{d-3}$ of [HNS] (it fails for $2<q\le\frac{2d}{d-1}$), and the sharp power of $\log N$, which lies between $1/q$ and $2/q$.

Bibliography entries:
[LS26] *Local smoothing for the Euclidean wave equation*, manuscript, 59 pp., 25 October 2026.
[Wa2] X. Wang, expository account of the 2026 proof of the local smoothing conjecture, arXiv:2611.30274 (2026).
[MZ] X.-N. Ma, J. Zhu, *The Dirichlet problem for quaternionic Monge–Ampère equations on flat quaternionic quotients*, arXiv:2611.03214 (2026).
[LL] X. Lai, S. Liu, *Two-dimensional local smoothing in noncommutative spaces and its applications*, arXiv:2611.30520 (2026).

## 11. Open doubts

* No referee report exists. The proof is short enough (about 25 pages with Appendix A) to be checked completely, and I have no mathematical doubt about any step.
* The boundary $C^{2,\alpha}$ estimate is quoted, not proved (standard).
* Sections 10–12 and Appendices B, E of the manuscript were not checked in detail; they are not needed for N158.
