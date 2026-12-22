Curated by Paata Ivanisvili

# Hostile audit A — factorization formula for fields that are correlated in time (N215)

Target `factorization-coloured-noise`. Audited files: `constructor_A.md` (md5 8544290422190f2e8ba70050a2686d4d) = [A], and `constructor_A2.md` (md5 344fc597c47ae6d9879806c65708d341) = [A2] (Section 7 of this report).
Audit on 22 December 2026, started 02:52 PT; first version 03:16 PT, final version 03:30 PT. No `blind_*` file was read before this version was final (03:24 PT). Section 11 was added afterwards. My programs: `code_audit_A/`.

## 1. Verdicts

| claim | verdict |
|---|---|
| (A) annealed kernel: exponential form (1.3), local limit theorem (1.4), (1.5) with drift m and matrix Sigma, symmetries | **VALID** |
| (B) L^2 limits of the tilted point-to-line functions, rate T^{-gamma/2} | **VALID** |
| (C) tilted factorization for all velocities near m, error T^{-theta_0} | **VALID** |
| (D) formula of the source for \|y-x-m(t-s)\| <= (t-s)^sigma, every sigma < 1, and for o(t-s) | **VALID** |
| (E) the annealed kernel is not Gaussian beyond (t-s)^{3/4} (Section 7.1) | **VALID**; one sentence is too narrow (fix F2) |
| (F) sufficient conditions for (F3) (Lemma 1) | **VALID** |
| [A2] Theorem M: (A)–(D) for class M; examples (a), (b) | **VALID** |

I found no gap. The fixes F1–F5 in Section 5 are minor and completely specified; none of them changes a statement of the theorem.
Novelty: **new as far as I can tell**, but the source authors expect such an extension and have said in print, without proof, that whiteness in time is a technical assumption (Section 8).

## 2. What was checked, step by step

Notation as in [A]. "ok" means: I redid the computation and agree.

**2.1 Setting.** For fixed (x,s), (y,t) the function Z^{y,t}_{x,s} is well defined. (r,B,random) -> xi(r,B_r) is jointly measurable; by Fubini and <|xi(0,0)|> < infinity the integral of xi(r,B_r) converges absolutely for almost every path, almost surely; the mean of the exponential is finite for small beta (class F: even and odd unit intervals; class G: Gaussian). The integral of xi(r,omega_r) over a time set is measurable for the completed sigma-field of (xi(r,omega_r))_r (limit in L^1 of randomly shifted Riemann sums). So two modifications of the field give the same Z almost surely, invariance of the finite-dimensional laws is enough, and continuity of xi is not needed. All statements are for fixed end points; nothing is claimed for all end points at once (fix F3).

**2.2 Scaling.** xi'(t,x) = xi(r_0t, r_0^{1/2}x), beta' = r_0 beta gives Z' = r_0^{d/2} Z at the scaled points: ok. (F3) passes to xi' with another C_0. For 1 <= T <= r_0 (before scaling) all claims are trivial, because constants may depend on r_0.

**2.3 Lemma 1.** The bound ||exp(beta int_S xi)||_P <= C_P^n: ok (independence of unit intervals of equal parity, Cauchy–Schwarz, Jensen). (a) ok. (b) Davydov's inequality with 1-2/P = q/q_0: ok. (c) ok; the covariance of the approximations vanishes, the errors are C^n l^{-q}. Example: fourth moment of a compensated Poisson integral = 3(int g^2)^2 + int g^4: ok; p > d is used for absolute convergence, p > 2+d/2 for q > 2.

**2.4 Lemma 2.** ok. Blocks j, k with |j-k| >= 2 have distance >= h >= 1 = r_0. This is the only place where the finite range in time is used.

**2.5 Lemma 3 (exact expansion).** Class F: the runs of S u S' are separated by a block without eta, so they are independent; the last block of a free region that is followed by an interval J carries only phi. This is the reason for the two types of free weights. Class G: every set of edges splits at the uncovered cuts. Both identities hold for arbitrary presence sets. I proved them again and tested them with my own programs, for random finite noise (class F, N <= 6), random covariance matrices (class G, N <= 6), including partial presence: largest relative error 3e-15.

**2.6 Renewal structure (3.6), (3.7).** ok, also tested.

**2.7 Lemma 4.** (a) class F: |D_I| <= 2(3C|beta|)^{|I|}; n <= |I|+1; the constants 8c_2 = 1/4 (class F), 8c_2 = c_0/4 (class G) are right. Class G: an irreducible set on n blocks has total length >= n-1, and at most four edges of given length start at a given block. (b) class F: if both paths stay in balls of radius rho/4 they are rho/2-separated by a slab; (F3) gives C^{|I|}rho^{-q}; interpolation with the exponent s = qbar/q keeps a small factor. So the small factor and the decay hold together, at the price qbar < q. Class G: the hypothesis bounds |omega_r - omega'_{r'}| from below for all r, r' of J, not only for r = r'; this is needed and true.

**2.8 Lemma 5.** ok. The complement of the event "both paths stay near their starting points" has probability <= C exp(-c rho^2/n), and n^{qbar/2} is absorbed by e^{-c_2 n}.

**2.9 Proposition 6.** (a) W(u,theta) is analytic for |u| < e^{7c_2}; Rouché on |u| = e^{2c_2}; residue at the simple zero u_*: Lambda = 1/u_*, a = V(u_*)/(u_*W'(u_*)), a° = 1/(u_*W'(u_*)): ok. tau depends on c_2 and d only and is fixed before beta. (b) one-letter words are removed first; every other word has an integrable transform (two factors in L^2); high frequencies: the majorant series at u_1 = Lambda^{-1}e^{c_4} converges; low frequencies: Taylor expansion with real part <= -|theta|^2/4: ok. The error g^{-(d+1)/2} is right.

**2.10 Lemma 7, proof of (A).** ok. The h-dependence is removed by continuity in h and the common multiples of gh and g'h'. (1.4): relative error O(T^{-1/2}). (1.5): I(m) = -lambda(0), grad I(m) = 0, second derivative Sigma^{-1}. Symmetries: ok; for time reversal one uses stationarity and the reversed path. The limit beta -> 0 is uniform in T because lambda and a are given by exact formulas in W and V, and W -> u exp(h theta.theta/2), V -> 1 uniformly on |u| <= R.

**2.11 Lemmas 8–10.** Lemma 8: density of z-z' at most Cg^{-d/2}, so the integral is at most C g^{-min(qbar,d)/2} = C g^{-1-gamma}: ok; for d = 3 and 2 < q <= 3 one gets gamma = (qbar-2)/2 > 0, for q > 3 gamma = 1/2. So q > 2 is exactly what is used. Lemma 9: the sum over chains converges because beta is small against constants that do not depend on beta. Lemma 10: exponential tilts of size l^{-1/2}: ok.

**2.12 Proposition 11 and (B).** ok. Check of the constant: after a left chain the free region has the end type, so the ratio tends to 1; before a right chain it has the inner type, so the ratio tends to a°/a for each replica. The limit does not depend on h.

**2.13 Proposition 12.** ok: ln(K_N(theta)Lambda(theta)^{-N}) is Lipschitz, N|theta|^2 <= 2, exponential moments of the two-replica measure from Proposition 11; N = |theta|^{-2/(1+gamma)} gives the exponent gamma/(1+gamma).

**2.14 Proposition 13.** (i), good families in (ii) and (iii): ok. The three second moments have the same limit G Ghat = sum f_j fhat_{j'} (a^{[j']}/a)^2: in <XY> one factor a°/a comes from the first replica (middle region) and the other from the second replica (last window). Families that are not good: ok up to a harmless power of N (fix F1). In (iii) every J_i meets a window; if it leaves the window, the second replica is present on an initial or a final part only, and Lemma 5 covers this.

**2.15 (C), (D).** L = N^{1/(1+gamma)}/32 gives (L^{-gamma}+L/N+N^{-1/2})^{1/2} <= C T^{-theta_0}: ok. (D): Cauchy–Schwarz and |theta(v)| <= 2|v-m|: ok; bounded T: ok.

**2.16 Section 7.1.** lambda(theta) = |theta|^2/2 + b Psi(theta) + O(b^2) with all derivatives (the bounds hold for complex b = beta^2). Psi(theta) = int_0^infinity E C(u,B_u+u theta) du by the Cameron–Martin formula: ok. The fourth derivative is positive; Legendre transform: kappa_4(v) = lambda_4(Sigma^{-1}v). T|v|^6 -> 0 for |z| << T^{5/6}: ok.

## 3. The points named in the task

1. *No Markov property.* None is used. In class F time decoupling is exact independence of non-neighbouring blocks (2.4); in class G it is the factor e^{-c_0|j-k|} on every edge together with "irreducible sets cover all cuts", which gives e^{-c n} for an interval of n blocks. No mixing inequality in time is used, so nothing is lost by decoupling.
2. *L^2 bounds with only q > 2, d = 3.* See 2.11. The two-replica sum is a convergent series; no martingale and no uniform integrability argument is needed, because everything is in L^2.
3. *Condition number of the tilt.* The tilts are bounded by tau/2 with tau = tau(c_2,d), and nabla^2 lambda = I + O(epsilon); all constants are uniform in |theta| <= tau/4.
4. *Limits beta -> 0 and T -> infinity.* See 2.10 and 2.16.
5. *Class G, infinite range in time.* The windows at the two ends interact only through c_{jk} with |j-k| >= N/2; the factor is 1+O(e^{-cN}).
6. *Definition of Z.* See 2.1.

## 4. Numerical tests

`check_identities_audit.py`: identities (3.5), (3.6) for the classes F and G; Lemma M3, the vanishing of the terms with |J| = 1 and the composition formula of [A2] for class M. Largest relative error 3.8e-14 (most are 3e-15).

`lattice_d3.cpp`: exact computation (no sampling) for a lattice analogue in d = 3. Lazy random walk on Z^3; the weight of the time k is f(U_{k,w_k})g(U_{k+1,w_k+e_1}) with i.i.d. three-valued U. So the noise has range one in time, consecutive weights are dependent, and there is neither reflection nor time-reversal symmetry (m = 0.0142 e_1 for the parameters used). The proof of [A] applies word for word to this model. The pair of replicas is a Markov chain with a local defect; its centre is treated by a Fourier transform.

* *The constant in Proposition 13.* Velocity 0 (which is not m, so theta = -0.0547): product of the limits of the two point-to-line second moments 1.98735. The limit of <X^2>_N has to be extrapolated from N <= 60 in powers of N^{-1/2}, and this is not sharp: the fits that use N >= 16 give values between 1.984 and 1.993 (the ones that change least with the range give 1.987), fits that include smaller N scatter between 1.92 and 2.06, and a three-point fit with N = 32, 64, 96 gives 2.000. So the test confirms the constant within about half a per cent. This is enough to exclude an additional factor from the dependence of the noise at the two cuts: two consecutive weights are correlated by a factor 1.12 in this model.
* *Statement (C).* <(X-Y)^2> with windows M = N/8, for N = 32, 64, 96: 0.271, 0.217, 0.187 (velocity 0); 0.371, 0.297, 0.255 (velocity e_1/4); 0.284, 0.231, 0.200 (velocity -e_1/4). Slow decay, as expected from the exponent gamma = 1/2 in d = 3.
* *The tilt is necessary.* The same with untilted windows at the velocities +-e_1/4: 0.456, 0.455, 0.465 and 0.375, 0.381, 0.397: no decay.

(The numbers are tests, not arguments. Outputs: `out_*.txt`.)

## 5. Required fixes (all minor)

* **F1** (Proposition 13, (ii) Case 2 and (iii) Case 2). The free region G_1 between J_1 and the right chain has to be integrated as well (this costs a constant), and the lengths g_0, g_1 are not determined by the rest, so the remaining sum is at most CN, not C. The conclusion is C N^{d+1}e^{-c_2N/2} in (ii) and C N^{d/2+2}e^{-c_2N/16} in (iii); nothing else changes.
* **F2** (Section 7.1). "No other Gaussian kernel" is argued for a fixed matrix. Add: the matrix and the constant may depend on T. If const_T g_{T Sigma_T}(z) = (1+o(1))<Z> uniformly for |z| <= T^sigma, sigma > 3/4, put z = rT^sigma e, 0 <= r <= 1: then r^2 e.(Sigma^{-1}-Sigma_T^{-1})e T^{2 sigma-1}/2 = r^4 kappa_4(e)T^{4 sigma-3}(1+o(1)) + o(1) for all r, which is impossible for r = 1/2 and r = 1 because T^{4 sigma-3} -> infinity.
* **F3** (Section 1.1). Say that Z, Z^infinity, Z_{-infinity} are defined almost surely for each fixed end point, and that positivity of the limits is not claimed.
* **F4** (Section 8). Add the references of Section 8 below; for (B) with theta = 0 the rate T^{-(d-2)/4} in L^2 is also known (Dunlap, Gu, Ryzhik, Zeitouni, Theorem 1.1: second moment of the difference <= C s^{-(d-2)/2}).
* **F5** (Section 7.2, sheet). Say explicitly that the heat kernel itself cannot be used, see S1.

## 6. Supplements (mine)

**S1. The formula with the heat kernel p, normalized by constants c_T, is false already at the diffusive scale.** Let xi be as in Section 7.1, beta != 0 small. Then e.nabla^2 Psi(0)e = -(2 pi)^{-d} int_0^infinity rho(u)u^2 int Rhat(k)(k.e)^2 e^{-u|k|^2/2} dk du < 0, so Sigma = I + beta^2 nabla^2 Psi(0) + O(beta^4) is not I. Suppose Z^{y,t}_{x,s} = c_T p_T(y-x)(Z^infinity_{x,s}Z^{y,t}_{-infinity}+delta) with <|delta|> -> 0 for y = x and for |y-x| = r T^{1/2}. By (D), <Z^infinity_{x,s}Z^{y,t}_{-infinity}> -> 1. So <Z^{y,t}_{x,s}>/(c_Tp_T(y-x)) -> 1 at both points, but by (1.5) the quotient of the two values tends to exp(-r^2 e.(Sigma^{-1}-I)e/2) != 1, a contradiction. So for coloured noise the annealed kernel (or its Gaussian approximation with the matrix Sigma) is necessary; the literal restatement on the sheet ("with p in place of q") has to be read in this way.

**S2. m is not 0 in general.** Let xi be as in Section 7.1 and xi_w(t,x) = xi(t,x-tw), w in R^d. This field is again in class G. By the Cameron–Martin formula lambda_w(theta) = theta.w-|w|^2/2+lambda(theta-w), so m_w = w-nabla lambda(w) = -beta^2 nabla Psi(w)+O(beta^4|w|), which is not 0 for small w != 0 and small beta != 0. For such a field the region |y-x| <= (t-s)^sigma of the source is not centred at the typical velocity; there (C) applies, with the tilt theta(v) and v near 0.

## 7. [A2]: class M

**Verdict: Theorem M and both examples VALID.** Step by step:

* *Supports and traces.* J_alpha has at most 2i+4 blocks and contains k-1, k, k+1. If the traces on [1,N] of two atoms are disjoint, the supports are disjoint: both are intervals that meet [1,N], so a common point outside [1,N] would force a common point 1 or N. ok. For N >= 2 every trace has at least two blocks, so nothing interacts inside a single block.
* *Lemma M1* is Finner's inequality; the proof given (Hölder slice by slice) is complete. The exponents p_i = C_*(i+1)^3 satisfy the condition with a factor 2 to spare, which is needed for two replicas.
* *Lemma M2.* If <e^{s|X|}> <= 2, then ||X||_p <= 4p/s. With s = beta_0e^{c_0i}/4 and p = 2p_i, 3p_i: norms <= C|beta|p_ie^{-c_0i}; the growth of p_i is absorbed by e^{-c_0i/2}; the condition 8p_i|beta| <= s holds for all i at once if beta is small. The difference of the normalized variables also contains the difference of the means; same bound. ok.
* *Convergence.* The product over i >= 0 converges in L^1 with the bounds of Lemmas M1, M2; the sums over finite sets of atoms converge absolutely. ok.
* *Lemma M3.* ok, proved again and tested exactly (Section 4). In a free region only atoms whose trace lies in the region are counted; this produces four types of free weights (true or inner end on each side).
* *Lemma M4.* (|tr|-1) summed over the atoms of an irreducible pair is >= n-1; |J_alpha|-1 <= 2i+4; e^{c_1(2i+4)}delta_i <= C|beta|e^{-c_0i/4} with c_1 = c_0/16: ok. Decay in space: the localized variables of the two replicas depend on the noise in disjoint half-spaces, the telescoping error is (|S|+|S'|)l^{-q} times the product of the delta_i; no interpolation is needed, so qbar = q is allowed.
* *(3.3), (4.1), (5.1).* ok. The residue gives a^{tt} = W^l(u_*)W^r(u_*)a^{ii} etc.; after a left chain the free region has an inner left end and a true right end (factor alpha_l per replica), before a right chain the mirror image (alpha_r). For the replica with the shorter window the condition on the traces is the same as for a true end. ok.
* *Lemma M6* and its use in (iii): a support that joins the two windows, or that reaches from a window beyond the middle block, has length >= 3N/8, so the error is e^{-c_1N/8} against tilts and normalizations of size e^{4c_2M}, c_2M <= c_1N/256: ok. The good families in <XY> give (alpha_l^{1_{j>=1}}alpha_r^{1_{j'>=1}})^2, one factor from each replica: the same constant as in <X^2> and <Y^2>.
* *Examples.* (a): exponential moments of Gaussian and compensated Poisson integrals: ok; q = p-d/2 (for Gaussian fields class G gives more). (b): geometric mean of the two bounds and Hölder: ok, every q < p-d/2.
* *Scope.* Class M contains Gaussian and Poisson moving averages with exponential decay in time, for example stationary solutions of linear equations with damping driven by such noise, and Lipschitz functions of them. It does not contain all fields of class F, nor all exponentially mixing fields.

No fix is required.

## 8. Literature and novelty

Searches of 22 December 2026, 03:05–03:25 PT: 40 queries of the arXiv interface (authors Hurth, Khanin, Navarro Lameda, Ioffe, Velenik; directed/random/Brownian polymers, stochastic and random heat equation, parabolic Anderson model, KPZ, weak disorder, coloured, time-correlated, space-time correlated noise, local limit theorems, Ornstein–Zernike; for polymers and heat equations complete lists of August–December 2026); 13 queries on a second preprint server; 5 general web searches; Crossref for the bibliographic data. Not available today: the citation indexes OpenAlex and Semantic Scholar (rate limits) and Zenodo (access refused). **No factorization formula and no local limit theorem for point-to-point functions was found for noise that is correlated in time**, in particular nothing from September–December 2026.

* T. Hurth, K. Khanin, B. Navarro Lameda, *On global solutions to the semidiscrete stochastic heat equation*, arXiv:2605.23222 (May 2026), third remark after Theorem 3: "The independence in x and the white behavior in t are purely technical conditions that simplify our proofs; they can be relaxed by considering weakly dependent potentials." No proof and no statement is given. This has to be quoted on the sheet.
* Y. Bakhtin, K. Khanin, *On global solutions of the random Hamilton–Jacobi equations and the KPZ problem*, Nonlinearity 31 (2018), R93–R121, Conjecture 1: fields "with exponential decay of space-time correlations". So exponential decay is a natural reading of "sufficiently fast".
* D. Ioffe, Y. Velenik, *Crossing random walks and stretched polymers at weak disorder*, Ann. Probab. 40 (2012), 714–742: undirected paths in an i.i.d. random potential, d >= 3 transversal dimensions; no independence between time slices; renewal structure for the annealed weights and L^2 convergence of the normalized point-to-hyperplane functions. The method of [A] (annealed renewal structure, two replicas) is close to it. Credit has to be given.
* S. Polzer, *Renewal approach for the energy–momentum relation of the Fröhlich polaron*, Lett. Math. Phys. 113 (2023); V. Betz, H. Spohn, Probab. Theory Related Fields 131 (2005), 459–478; C. Mukherjee, Ann. Appl. Probab. 32 (2022), 2028–2062: annealed path measures with an interaction that decays in time.
* H. Lacoin, Ann. Probab. 39 (2011), Theorem 1.2: checked in the source; the covariance is assumed non-negative and of exact order |x|^{-q}. The comment in [A] is right.

## 9. N215: what is answered

Printed text (HKNN, Section 1, remark 2): "We believe that a similar factorization formula can be proved in the fully continuous case. For this, one would need to assume that the correlations of the disorder field {xi(x,t)} are decaying sufficiently fast."

*Answered:* yes, for small beta and every sigma < 1, with a polynomial rate in L^1, for stationary fields of three classes: (F) finite range in time, arbitrary law with an exponential moment, decorrelation in space faster than |x|^{-2}; (G) Gaussian fields with exponential decay in time and decay faster than |x|^{-2} in space; (M) functionals of a space-time noise with exponential approximation in time and approximation of order q > 2 in space. Two corrections are necessary and not only technical: the heat kernel has to be replaced by the annealed kernel <Z> (S1), and the range is centred at m(t-s), with m = 0 under reflection or time-reversal symmetry (S2).

*Not answered:* all beta in the L^2 region, or in the weak-disorder phase, for fields correlated in time (the source has the explicit condition alpha_d lambda < 1 in the lattice case); non-Gaussian fields that satisfy only an abstract mixing condition in time; polynomial decay in time; positivity of the limits; optimal exponents.

*Referee's reading.* The remark is an existence statement: under *some* assumption of fast decay a formula similar to Theorem 2.3 of the source holds. The theorem proves this under explicit assumptions that contain the standard examples, and the phrase "sufficiently fast" excludes slow decay from the question. The source's own theorem and its two successors (arXiv:2605.09377, 2605.23222) are for small beta (the L^2 region), so "similar" does not ask for more. In this sense the printed question is answered. The items under "not answered" are extensions, and must be named on the sheet.

## 10. Accepted wording

For the sheet (head): "for small beta the factorization holds for stationary fields that are correlated in time: (F) ..., (G) ..., (M) ...; <Z^{y,t}_{x,s}> takes the place of p_{t-s}(y-x), and the range is |y-x-m(t-s)| <= (t-s)^sigma, every sigma < 1, with a drift m that vanishes if the law of the field is invariant under x -> -x or t -> -t. With the heat kernel itself the formula is false in general."

Not accepted: "for all fields with decaying correlations", "in the whole L^2 region" or "in weak disorder" (for fields correlated in time), "with the heat kernel", "for |y-x| <= (t-s)^sigma" without the condition m = 0 or the tilted limits, "almost surely".

Credit to be given: the question and the lattice result (Hurth, Khanin, Navarro Lameda, Nazarov); the assertion without proof in arXiv:2605.23222; Sinai and Vargas for the scheme; Gu–Ryzhik–Zeitouni and Dunlap–Gu–Ryzhik–Zeitouni for Gaussian noise of finite range in time (annealed measure, L^2 limit for theta = 0 with the same rate); Mukherjee, Betz–Spohn for the central limit theorem of the annealed measure; Ioffe–Velenik for the annealed renewal structure with two replicas (stretched polymers). "New as far as we can tell" is accepted for (C), (D) and for (1.4) in this setting.

## 11. Added after the comparison with the blind reconstruction (03:44 PT)

* *Verdicts.* The blind reconstruction (level 1) proves all claims independently and agrees with this audit.
* *A reference that I had missed* and that the blind report found: C. Boldrighini, R. A. Minlos, A. Pellegrinotti, *Directed polymers in Markov random media*, Markov Process. Related Fields 8 (2002), no. 1, 81–105: polymers on the lattice in discrete time, environment with a Markov dependence in time, d >= 3, small randomness, almost sure central limit theorem; the averaged model by a transfer matrix. I checked the bibliographic data and the abstract, not the text. It has to be cited. It does not change the novelty verdict: the abstract contains no point-to-point statement, and space and time are discrete.
* *Better exponents.* The final version of the blind report proves (C) with the exponent min{gamma,1}/2 and (D) with min{gamma,1} in place of theta_1 (for gamma = 1: every exponent < 1). I checked these proofs line by line (Lemma 4 with (4.4), (4.5), Proposition 6, Lemma 7 there): **VALID**. The two new points are: <(X-Y)^2> is expanded directly, so that the good families contribute the product of two differences and the error of the local limit theorem enters squared; and in the second moment of the difference of a tilted and an untilted function the term without interaction vanishes, so a tilt of size |theta| costs only |theta| (t+1)^{1/2} at an interaction at time t. The pointwise bound (3.2) for the tilted kernels, which both use, follows from the uniform bound by a further tilt: ok.
