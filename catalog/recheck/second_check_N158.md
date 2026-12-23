Curated by Paata Ivanisvili

# Second check: N158 (Sogge's local smoothing conjecture, Euclidean wave equation, all dimensions)

**Verdict: SOLVED (unrefereed manuscript, complete proof checked).** Theorem 1.1 of the manuscript *Local smoothing for the Euclidean wave equation* (25 October 2026) is exactly the conjecture of the sheet, in every dimension $\ge2$ and in the full range of exponents. I read the complete proof (Sections 1–8, Appendices A, C, D) line by line, re-derived every identity and estimate, and tested the algebra numerically. I found no gap. A self-contained version of the proof, with some simplifications, is in `second_check_N158_proof.md`; a fresh reader who saw only that file tried to break it and rated it VALID (Section 7).
Checked on Monday, December 21, 2026, 21:15–23:50 PT. Sources in /tmp only.

## 1. Citation and provenance

* *Local smoothing for the Euclidean wave equation*, 59 pp., dated 25 October 2026, public repository of its corporate author (the link contains the name of a company and is not given here). The PDF is byte-identical at the four public revisions I opened (SHA-256 `9ca156c5…8636ff`). TeX source used. Not refereed. Automated generation disclosed by the authors, together with a formal proof in a proof assistant. An earlier manuscript of the same source (24 September 2026) treats $n=p=3$ by another method; I did not use it.
* Exposition: X. Wang, arXiv:2611.30274 (v1 23 November, v2 24 November 2026), with a complete proof and the same exponents. I read v2; it agrees with the manuscript in all steps and raises no objection. Automated assistance disclosed by the author.
* Dirichlet problem: X.-N. Ma, J. Zhu, arXiv:2611.03214 (2 November 2026), an independent proof of a more general theorem; Corollary 1.2 there contains the case needed. I read the statement and the introduction, not the whole proof.
* Planar case: X. Lai, S. Liu, arXiv:2611.30520 (23 November 2026), Theorem 1.1: the critical estimate for $n=2$, $p=4$ with $[\log(2+N)]^{1/2}$, also for operator-valued waves. Same scheme with a linear equation on a disk, as in Appendix D of the manuscript. I read the introduction and the section on the current, and compared the statements of the energy section. The exponent agrees with $2/p_c=\frac12$.

## 2. Match with the question of the sheet

Theorem 1.1 (verbatim): "For $n\ge2$, $2\le p<\infty$ and $\varepsilon>0$, $\|U(T)f\|_{L^p(\mathbb R^n\times I)}\le C_{n,p,\varepsilon}\|J^{s_+(p)+\varepsilon}f\|_{L^p(\mathbb R^n)}$. At $p=2$ one can take $\varepsilon=0$." Here $U(T)=e^{-iT|D|}$, $I=[1,2]$, $J=(1-\Delta)^{1/2}$, $s_+(p)=\max\{0,\frac{n-1}2-\frac np\}$.

* *Exponent.* For $q>\frac{2d}{d-1}$ the sheet asks for all $\alpha>\alpha(q)=d(\frac12-\frac1q)-\frac12$. With $n=d$, $p=q$ this is $\frac{d-1}2-\frac dq$. So: the same number, all $\alpha>\alpha(q)$, all $q>\frac{2d}{d-1}$, all $d\ge2$.
* *Sign and interval.* $e^{it\sqrt{-\Delta}}f=\overline{U(t)\bar f}$. The restatement has $I=[1,2]$, the source "a compact interval"; the general case follows by scaling (end of Section 10 of the proof file).
* *Class of functions.* A priori estimate for Schwartz functions, then density in $L^q_\alpha$. Constants depend only on $d,q,\alpha$ (and $I$).
* *Not answered.* The endpoint $\alpha=\alpha(q)$ for $q>\frac{2d}{d-1}$, known only for $d\ge4$, $q>2+\frac4{d-3}$ (Heo–Nazarov–Seeger). For $2<q\le\frac{2d}{d-1}$ the estimate without loss is false (Proposition 8.2). Variable coefficients are not concerned.

## 3. The idea of the proof

1. *Current.* For a wave with frequencies $\sim1/h$ in one cap attach a complex variable to each of the $n+1$ space-time coordinates. A column $\chi$, a sum over the frequencies with Gaussian weights $e^{-\kappa y|W-v|^2/2}$ in the direction $v$, gives a quaternionic Hermitian field $A=\chi\chi^*\ge0$ whose real columns are divergence free in all $3(n+1)$ real variables. The square is taken after the summation.
2. *Potential.* On the fibre over $z=(T,\tau)\in\mathbb R^3$ solve $\det H(\lambda|\Phi|^2+u)=\lambda\mu$, $u|_\partial=0$, $\mu=A_{TT}$, with the quaternionic Hessian $H$. The rank-one background uses up one of the $n$ factors of the determinant. So $-u\gtrsim h^2\mu^{1/(n-1)}$ and $\int(-u)\mu\approx h^2\int\mu^{n/(n-1)}$; as $\mu\sim|\text{wave}|^2$, this is the power $p_c=\frac{2n}{n-1}$.
3. *Superharmonicity.* $\mathcal F=\int(-u)\mu+\lambda^{-1}\int u\int_0^1\det H_f(\lambda|\Phi|^2+tu)\,dt$ satisfies $\Delta_{\mathbb R^3}\mathcal F\le$ flux through the wall of the fibre. The determinant of the full Hessian, which has no sign, cancels; the cofactor has no flux through the moving wall because of a common null vector. The flux is exponentially small.
4. *Two logarithms.* $\mathcal F(T,\tau)\approx h^2\|U(T)f\|_{p_c}^{p_c}$ for $|\tau|\sim h$, and superharmonicity in $\mathbb R^3$ gives $\int_1^2\mathcal F(T,\cdot)\,dT\lesssim(\log\frac1h)^2\,\mathcal F(0,\cdot)$ on such circles.
5. Finite sum over caps; torus $\to\mathbb R^n$ by kernel decay; interpolation with $L^2$ and $L^\infty$; summation over dyadic annuli, where $\varepsilon$ pays for the logarithms.

## 4. Table of the proof (numbers of the manuscript)

| Item | Verdict | What was checked |
|---|---|---|
| (2.1)–(2.4) null coordinates, symbol, Gaussian | VALID | phase $\kappa(X_-+v\cdot x'-\frac12\lvert v\rvert^2X_+)$, $\lvert\xi\rvert=\kappa(1+\frac12\lvert v\rvert^2)/\sqrt2$ and the square identity recomputed |
| Lemma 2.1 (source current) | VALID | $D_{\ell a}$ kills $\mathsf X-iq$; $\mathrm{div}\,\mathcal Z_\ell=2iw_\ell^T\mathscr PG=0$; $\nabla_{\mathcal Z}\overline{\mathcal Z}$ is purely imaginary because the $C^\mu$ are symmetric |
| (2.7), (2.8) push-forward | VALID | the extra term $B:D^2\Theta$ is $0$ by the Cauchy–Riemann equations, since the two state blocks of $B$ agree and the mixed block is $0$; Jacobian $4\lvert R\rvert^{2d+2}$ |
| Prop. 2.2 (wave current) | VALID | independent direct proof (Lemma 2 of the proof file); numerical test for $n=2,3,4$ with random 4-mode waves: column divergence $<10^{-11}$, against order $1$ for a wrong power of $y$ |
| (2.15) time component | VALID | $A^0_{TT}=\lvert S_0u\rvert^2+\lvert S_1u\rvert^2$ by orthogonality of two planes; tested numerically |
| Lemma 3.1 (Hessian calculus) | VALID | all formulas recomputed, among them $H(\lvert F\rvert^2)=4J^*J$ and the covariance in four slots |
| Lemma 3.2 (Moore determinant) | VALID | rank-one update, Schur formula for a complement of any sign, cofactor of singular $A\ge0$; short proofs in the proof file |
| Lemma 3.3 (cofactor is divergence free) | VALID | symbol argument re-proved; tested on random quartic polynomials for $m=2,3$ |
| (3.13), (3.14) Green, boundary compression | VALID | sign and measure recomputed; the cross terms vanish on $\nu^\perp$ |
| Lemma 4.1 (fibre geometry) | VALID | chart (4.2), Jacobian $\lvert\sqrt2aY^d/(1+\frac12W\cdot W)\rvert^2$, null vector $=\partial_\tau(\tau,P,Z)$ at fixed $(W,Q)$ |
| (4.5)–(4.8) regularized current, density ceiling, equation | VALID | the hypotheses of Theorem A.1 hold: $H_f(r)>0$, $\det H_f(B_0)=0<\lambda\mu$ (here $n\ge2$ is used). The powers $h^{50n}$, $h^{-30n}$ are not needed: any small $\epsilon$ and large $\lambda$ work, and no constant depends on them |
| Prop. 4.2 (energy balance) | VALID | re-derived. The key claim $\Delta_zE=\lambda^{-1}\int\det H(B_0+u)$ on the *moving* fibre was tested for $n=2$ with an arbitrary $u=r\phi$ depending on all variables: $-4.2384635$ against $-4.2384661$; the vanishing of the cofactor flux pointwise for $n=3$ |
| Lemma 4.3 ($\frac{n-1}{n+1}X_0\le\mathcal F\le\frac n{n+1}X_0$) | VALID | recomputed |
| Prop. 5.1 (fibre estimates) | VALID | every inequality re-derived. The rate $c_0$ of the decay at the wall does not depend on the aperture $\gamma$; the loss in the recovery is $e^{C\gamma^2s/h}$; order of choice $\gamma$, $K$, $h_0$. Powers: $h^2s^{2d}(hs)^{-n}=(s/h)^{n-2}$ |
| Lemma 6.1, Remark 6.2 | VALID | recomputed; the example of the remark is correct, so two logarithms are optimal for scalar supersolutions |
| Prop. 6.3 | VALID | the moment of $V$ is bounded because $b/h=2K$ |
| Proof of Theorem 1.2 (Section 7) | VALID | kernel decay for $\lvert X\rvert\ge3$, periodization with period 100, bounded overlap |
| (7.3), proof of Theorem 1.1, Cor. 7.1 | VALID | $L^\infty$ bound $h^{-d/2}$ by caps of aperture $\sqrt h$; exponents $\frac d2-\frac np$ and $\min\{d(1-\frac2p),\frac2p\}$ recomputed |
| Theorem A.1 (Dirichlet problem) | VALID | see Section 5 |
| Prop. 8.1, 8.2, Appendix C (lower bounds) | VALID | recomputed; disjointness and the compression $\lvert B_X\rvert\lesssim1/k$ also tested numerically for $k\le18$ |
| Appendix D ($n=2$, linear equation on a disk) | VALID | $A:H-\mathcal D_B(H)=\beta\lvert b_{01}+\alpha_{01}/\beta\rvert^2+\det(\alpha)/\beta\ge0$ recomputed; energy tested numerically (Section 6) |
| Section 9 (Kakeya) | Lemmas 9.2, 9.4 and the maximal estimate VALID | used only for the comparison of logarithms |
| Sections 10–12, Appendices B, E | not checked | applications and extensions, not used for N158 |

## 5. The auxiliary nonlinear equation

Statement used (Theorem A.1; Theorem 3 of the proof file): $\Omega=(\mathbb R^m/\Lambda)\times V$, $V\subset\mathbb R^{2m}$ smooth and bounded with a defining function $r$, $H(r)>0$ on the closure; $H(B_0)\ge0$, $g>\det H(B_0)$. Then there is a unique $u\in C^\infty(\overline\Omega)$ with $\det H(B_0+u)=g$, $H(B_0+u)>0$, $u|_{\partial\Omega}=0$, and $u$ depends smoothly on parameters.

* *A priori bounds* (all recomputed). $C^0$ and boundary gradient from $br\le u\le b'r$; interior gradient and one-sided second derivatives by the maximum principle, since $Lr\ge c\,\mathrm{tr}\,Q^{-1}$; tangential second derivatives from $u=\rho r$; mixed ones with an infinitesimal quaternionic rigid motion $\mathcal X$ such that $\mathcal Xr$ vanishes to second order along the boundary (this needs the fourth real slot, obtained by adding periodic variables); the normal one from the determinant and the lower bound of $Q$ on $\nu^\perp$.
* *Quoted theorems.* Gilbarg–Trudinger, Theorems 17.14 (interior) and 17.26′ (boundary, Krylov). I compared the hypotheses with the text of the book: ellipticity and concavity of $F$ *on the range of $D^2u$*, and $u\in C^3(\overline\Omega)\cap C^4(\Omega)$. Here $F(S)=\log\det\mathcal H(S)$ is concave on the convex cone $\{\mathcal H(S)>0\}$ and uniformly elliptic on the range by the $C^2$ bound, and the solutions on the continuity path are smooth. Theorem 17.26′ is stated for domains in $\mathbb R^N$, while it is applied on a flat quotient. This is harmless because its proof is local near the boundary; the proof file uses instead a concave, uniformly elliptic extension of $F$ and the local statement of Silvestre–Sirakov (Comm. PDE 39 (2014), Theorem 1.2; also 1.4(b)).
* *Constants.* No quantitative PDE bound enters the main estimate; all quantitative information comes from the comparison principle.
* *Second source.* Ma–Zhu, Corollary 1.2, with the subsolution $B_0+br$.

## 6. Attempts to refute the theorem

* *Knapp example* (one cap of aperture $\sqrt h$): both sides are comparable.
* *Focusing wave.* $\|U(T)f\|_{p_c}^{p_c}\approx|T-T_0|^{-1}\|f\|_{p_c}^{p_c}$, so the constant in Theorem 1.2 is $\gtrsim(\log N)^{1/p_c}$. Superposing many focusing waves with random signs does not give more. The energy of this wave behaves like $1/|z-z_0|$, which is harmonic in $\mathbb R^3$: this is why $p_c$ and the base $\mathbb R^{1+2}$ fit.
* *Besicovitch/Kakeya sets.* Take the planar construction (compression $\approx1/\log N$) in each of the $d=n-1$ transverse coordinates. Wave packets that are disjoint at time $0$ move into a set of measure $\lesssim(\log N)^{-d}$; with random signs and Hölder, $\|U(T)f\|_{L^p}\gtrsim(\log N)^{d(1/2-1/p)}\|f\|_p$ for $2<p\le p_c$. This is half of the exponent $d(1-\frac2p)$ of the upper bound (10.1) of the proof file. At $p_c$: lower exponent $\frac1{p_c}$, upper exponent $\frac2{p_c}$ (for $n=2$: $\frac14$ and $\frac12$). No contradiction.
* *Consequences.* A wave estimate with power $A$ of the logarithm gives power $A$ for spherical extension and $2A$ for the Kakeya maximal function on $L^n$. Here $2A=\frac{2(n-1)}n$; the known lower bound is $\frac{n-1}n$ (test function $|x|^{-1}$). Consistent; for $n=2$ the sharp power is $\frac12$, and this method gives $1$.
* *Where the hypotheses enter.* The current needs the holomorphic extension of the wave and a positive definite quadratic form in the Gaussian. So the argument does not apply to variable coefficients, where the estimate is false for some metrics near $p_c$ if $n\ge3$, nor to cones with principal curvatures of both signs.
* *Numerical test of the energy.* $n=2$, $\lambda\to\infty$, spectral solution of the disk equation for sums of up to three interfering waves, $s/h$ from $1.5$ to $45$: $\Delta_{\mathbb R^3}\mathcal F\le$ wall flux at all times and radii, with equality for a single wave, whose energy is $c_1+c_2\log s$. One apparent violation ($4\cdot10^{-5}$) disappeared under refinement of the grid. The reader of the proof file repeated this with 90 interacting frequencies, and with the nonlinear equation at finite $\lambda$ for two waves: no violation.

## 7. Fixes, simplifications, audit of the proof file

No fix is necessary for the correctness of the manuscript. Changes made in the proof file: (a) the conservation law is verified directly in half a page, without the auxiliary first order system; (b) $\epsilon,\lambda$ are chosen by compactness, without the normalization $\|f\|_2=1$ and without counting frequencies; (c) the comparison lemma uses one mean value inequality instead of a chain of balls; (d) concave extension of $F$ and local boundary estimate; (e) general compact time intervals.
*Audit.* A fresh reader, who was given only the proof file and no other source, recomputed all formulas with own code and tried counterexamples. Result: VALID, no error and no gap; 14 remarks on wording and notation, all incorporated.

## 8. Reception up to December 21, 2026

* Not refereed; no erratum, withdrawal or objection found (arXiv, web, public trackers).
* *Formal proof.* I read the formal statement of Theorem 1.1: elementary definitions (Fourier integrals of Schwartz functions, Lebesgue measure), and it coincides with the conjecture. The import closure (2261 files besides the standard library) contains no unproved statement and no added axiom (text search). Two outside groups report a complete rebuild (27 and 29 October 2026), accepted by two different kernels; K. Jin (13 November 2026) reports a formal proof of Theorem 1.2 with the exponent $2/p_c$. I started a rebuild; 386 of the 2261 files compiled without error before I stopped it because of the load of the machine. I draw no conclusion from that, and the verdict above does not use the formal proof.
* *Work that uses or extends the method:* Ma–Zhu, Wang, Lai–Liu (Section 1); F. Temur, arXiv:2611.07085 (square functions); M. Lewko (November 2026, formal proofs: sharp power $\frac{n-1}n$ of the logarithm for the Kakeya maximal function, sharp power $\frac1p$ for the endpoint extension estimate). R. Zhang and L. Guth commented publicly on the method (November and December 2026), without a verdict on correctness.
* arXiv:2612.07316 and 2612.20726 (December 2026) use the conjecture as a hypothesis; He–Sikora, arXiv:2612.14230, state the sharp power $\frac1{p_c}$ in Theorem 1.2 as a conjecture.

## 9. Comparison with the first check (read after Sections 1–8 were written)

* `G.md` and `sweep2_F.md` (20 and 21 December 2026): verdict CLAIMED, "stays UNCLEAR", by policy, because there was no refereed proof and no named independent check. They agree that Theorem 1.1 matches the conjecture exactly. They did not examine the proof. No mathematical disagreement. They list further works that use the claim; none contains an objection.
* `second_check_N157_annulus_A.md`, Section 6 (21 December 2026): the checker of N157 needed Theorem 1.2 and independently re-derived Sections 2–6, 7.1 and Appendix A of the same manuscript, with own numerical tests: "No error found". Same powers, same reason for the vanishing of the cofactor flux. We agree on every item.
* *Differences.* Only here: the rest of Section 7 (interpolation and summation, i.e. the step from Theorem 1.2 to Theorem 1.1), Section 8, Appendices C, D, the comparison of the quoted theorems with the text of the book, and the self-contained proof.
* So two people of the project have checked the proof of Theorem 1.2 independently of each other, and the match and the short passage to Theorem 1.1 are confirmed here. In my opinion the rule for "solved in the literature" is satisfied.

## 10. Proposed text for the sheet

> **Literature status: SOLVED (2026, all dimensions; unrefereed manuscript, proof checked twice in this project).** The manuscript [LS26] proves $\|e^{it\sqrt{-\Delta}}f\|_{L^q(\mathbb R^d\times[1,2])}\le C\|f\|_{L^q_\alpha}$ for all $d\ge2$, $q>\frac{2d}{d-1}$, $\alpha>\alpha(q)$. The main step is an estimate on one frequency annulus $|\xi|\sim N$ at $q=\frac{2d}{d-1}$ with constant $C(\log N)^{2/q}$, obtained from a positive divergence-free tensor built from the wave, a quaternionic Monge–Ampère equation on fibres, and the superharmonicity in $\mathbb R^3$ of the resulting energy. Exposition: [Wa2]; independent proof of the Dirichlet theorem: [MZ]; $d=2$, operator-valued: [LL]. Automated generation disclosed by the authors. *Open:* the endpoint $\alpha=\alpha(q)$ for $q>\frac{2d}{d-1}$ outside the range $d\ge4$, $q>2+\frac4{d-3}$ of [HNS], and the sharp power of $\log N$ at $q=\frac{2d}{d-1}$, which lies between $1/q$ and $2/q$.

Bibliography entries:
[LS26] *Local smoothing for the Euclidean wave equation*, manuscript, 59 pp., 25 October 2026.
[Wa2] X. Wang, expository account of the 2026 proof of the local smoothing conjecture, arXiv:2611.30274 (2026).
[MZ] X.-N. Ma, J. Zhu, *The Dirichlet problem for quaternionic Monge–Ampère equations on flat quaternionic quotients*, arXiv:2611.03214 (2026).
[LL] X. Lai, S. Liu, *Two-dimensional local smoothing in noncommutative spaces and its applications*, arXiv:2611.30520 (2026).

The paragraphs "Claimed full solution", "Why UNCLEAR" and "Most recent confirmation of openness" of the sheet should then be removed.

## 11. Open doubts

* No referee report exists. I have no mathematical doubt about any step of the proof of Theorem 1.1.
* The boundary $C^{2,\alpha}$ estimate for concave uniformly elliptic equations is quoted (standard), not proved.
* Sections 10–12 and Appendices B, E of the manuscript (Bochner–Riesz, square function, Schrödinger, angular regularity, other cones) were not checked. If another sheet relies on them, they need their own check.
