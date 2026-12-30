Curated by Paata Ivanisvili

# Hostile audit of Theorems M6 and M7 of n129_M_audit_version.md (N129)

Target: n129_M_audit_version.md, md5 ce7fa7ebe5322b20965c41ab28557a65 (checked at the start and at the end). Started 2026-12-30 06:59 PT, verdict 2026-12-30 07:35 PT.
Read: Sections 1 (M6, M7), 6 (Lemma 6.1), 9B, 9C, the programs that belong to them, and the sheet N129. No other report on the same target was read.

## Verdict: no fatal gap. M6 and M7 are correct; one number in the proof of Lemma 9B.3 is wrong and has to be corrected (complete fix below).

| claim | verdict | remark |
|---|---|---|
| Lemma 9B.1 (zeros moved to the circle) | VALID | inside, outside, at 0, at infinity, coinciding, on the circle: all covered |
| Lemma 9B.2 (exact distribution) | VALID | also for coinciding points |
| Lemma 9B.3 (function a) | VALID WITH FIXES | statement true; the chain "... < 0.0351 < log pi - 1.11" in the proof is FALSE (0.03503 > 0.03473). Fix F1 |
| Theorem 9B.4 (one step) | VALID | the measure has a density with values in [0,N], not only a restriction; handled correctly |
| Theorem M6(a), constant 4, D\|I\| >= 2.8 | VALID | does not use the false number |
| Theorem M6(a), constant 4e^{-0.11}, D\|I\| >= pi | VALID WITH FIXES | needs F1; true with margin 2.5e-5: the exact constant is 2e^{2G/pi} = 3.583246 (D\|I\| = pi, E = I), and 4e^{-0.11} = 3.583337 |
| Theorem M6(b) | VALID WITH FIXES | needs F1 (or 0.109 in place of 0.11) and M7; order of constants consistent |
| Theorem M6(c), circle, constant 2 | VALID | does not use the false number; case E = T known (credit C1) |
| Lemma 6.1 | VALID | must be stated with S and c of the list (cosmetic, F2) |
| Theorem M7 | VALID | cosmetic: w is not defined in 9C (F2) |

Before publication the credits C1-C3 below have to be added (Akhtari-Vaaler, Pritsker, Friedland are not mentioned in the text).

## 1. Issues and complete fixes

**F1 (to be fixed, not fatal). Lemma 9B.3, third clause.** The text: "r(pi/4) <= pi^2/288 + pi^4/128000 < 0.0351 < log pi - 1.11". In fact pi^2/288 + pi^4/128000 = 0.0350304... and log pi - 1.11 = 0.0347298...,
so the last inequality is false and the printed estimate gives only a(y) <= log(pi/y) - 0.1096. The clause itself is true. *Replace the sentence by:*

> Let G = 0.915965... be Catalan's constant. From int_0^{pi/4} log(2 sin t)dt = -G/2 we get a(pi/4) = log 2 + 2G/pi. Since log(pi/y) - a(y) = log pi - 1 - r(y) and r is increasing, for 0 < y <= pi/4
> log(pi/y) - a(y) >= log 4 - a(pi/4) = log 2 - 2G/pi > 0.69314 - 0.58313 = 0.11001 > 0.11.

(Ball arithmetic: log 2 - 2G/pi = 0.11002537249830... .) *Alternatives:* keep the method and use log(t/sin t) <= t^2/6 + t^4/180 + t^6/2500 on (0,1] (all coefficients zeta(2k)/(k pi^{2k}) are positive and those with
k >= 3 have the sum < 1/2500); then r(pi/4) <= y^2/18 + y^4/900 + y^6/17500 at y = pi/4, which is < 0.03471 < 0.03472 < log pi - 1.11. Or replace 0.11 by 0.109 everywhere: 4e^{-0.109} < 3.59 < 3.6, and in (b) 0.084 becomes
0.083, the sum is <= (n-1)log(4/delta) - 0.068n + 0.083 <= (n-1)log(4/delta) - n/20 for n >= 5.
Used where: only for "4e^{-0.11}" in (a) and for (b). Theorem 9B.4, (a) with the constant 4 and (c) use a(y) <= log(pi/y) and a(y) <= 1.028 - log y, which are proved correctly.

**F2 (cosmetic). Lemma 6.1 and Section 9C.** M7 applies Lemma 6.1 with S = spread and c = midpoint of *Lambda*, but the lemma is stated with S and c of *q* (a q in H_Lambda can have a smaller spread and another midpoint). The proof uses only
|mu_j - c| <= S/2 and nu <= n. *Write in Lemma 6.1:* "Let Lambda be a list of n real numbers with spread S and midpoint c, q in H_Lambda, p = e^{-icz}q; then ... <= C_1(S+n) rho log(e/rho)/w." *Add in 9C after the definition of p:*
"Put w = C_1(S+n) rho log(e/rho)/(eta delta)." (w is used there without a definition.)

**F3 (cosmetic).** The head of the file says that M6 is independent of everything else. This is true for (a) and (c). Part (b) uses M7, Lemma 6.1 and Turan's lemma for intervals. For the last one the classical constant 4e is enough
(then log|p| <= log M + 2S + 6nu for |z| <= 4 and only C_1 changes), so (b) and M7 need no other result of the project. "(T4)" is never defined in the file. `trig_check.py` tests an older version of M6, `lattice_check.py` calls the theorem M8.

## 2. Credits that are missing in the text

**C1.** Case |E| = |I| = one period of (c): S. Akhtari and J. D. Vaaler, Int. J. Number Theory 15 (2019) (arXiv:1810.12413), Theorem 1.1: |a_k| <= binom(n-1,k-1) M(p) for n monomials, by the same induction (first or last exponent, M(P') <= deg P * M(P)).
Summation over k gives sup|p| <= 2^{n-1}M(p). The one step inequality for E = T is de Bruijn-Springer (1947) and Mahler (Proc. Roy. Soc. A 264 (1961), 145-154, Theorem 3).
**C2.** Lemma 9B.1 for mu = arc length: I. E. Pritsker, *Inequalities for integral norms of polynomials via multipliers*, Springer Optim. Appl. 117 (2017), 83-103, proof of Corollary 1: subharmonic in each zero in |z| < 1 and in |z| > 1, maximum principle. The same argument.
**C3.** The scheme (differentiate after dividing by the first or the last exponential) is Nazarov's (1993, proof of Theorem 1.4, with the weak bound mu{|g'/g| > y} <= 8n/(pi y)). The form with the geometric mean over the original set E, for all
frequencies and with an unspecified absolute constant, is Friedland, arXiv:2606.24823, Theorem 1.2 (the sheet N129 cites it, the text does not).

## 3. Line by line

| step | what I checked | result |
|---|---|---|
| 9B.1, variable | subharmonicity is used in the ZERO z = w_1 for fixed w on T (not in w); A(w)+w/(w-z) is holomorphic in z for z != w, also at z = infinity (value A(w)) | correct |
| 9B.1, majorant | log 2 + log^+\|A\| + log^+(1/\|w-z\|); A has simple poles, so log^+\|A\| is integrable; the last term gives a continuous function of z because the density is bounded | correct; bounded density is really used here |
| 9B.1, u = -infinity | for fixed z the function A(w)+w/(w-z) of w is never identically 0 (its value at w = infinity is M, or M-1 if z = infinity), so u > -infinity except M = 1, z = infinity, where u = -infinity is harmless | correct |
| 9B.1, boundary | limsup u(z) <= u(zeta) by the generalised lemma of Fatou (majorants converge in L^1(mu)); then the maximum principle in the disc and in the exterior with infinity | correct |
| 9B.1, iteration | loss eps/M per point; points already on T stay; coinciding points allowed (multiplicities) | correct |
| 9B.1, trap | the distribution function of \|sum w/(w-w_j)\| is NOT largest for zeros on T (M = 1, \|w_1\|^2 = 1-s^2: \|{\|w-w_1\|<s}\|/2pi = arcsin(s)/pi > (2/pi)arcsin(s/2)). The text uses the lemma only for int log over a fixed set | used correctly |
| 9B.2 | w/(w-z) = (1-(z+w)/(z-w))/2; sum = -MB/(1-B); Re Psi > 0, Psi(0) = 1, B(0) = 0, B = 1 at zeta_j; int B^k = 0; coinciding zeta_j lower only deg B | correct |
| 9B.3 | series of log(t/sin t); r increasing; r(pi/2) = log pi - 1; r(0.7) = 0.027495 < 0.028; 1.028 - log 0.7 = 1.384675 < log 4 = 1.386294 | correct except the number of F1 |
| 9B.4, q_1, q_n | a_1 != 0 gives P(0) != 0, so no zero at 0 and 1/w_j is finite; q_n/p = -iD sum v/(v-1/w_j), v = 1/w: same form for the reflected set | correct |
| 9B.4, density | half open I of length <= Nl meets a class mod l in <= N points, so 0 <= h <= N; bathtub principle: int L h <= N int_0^{\|E\|/N} L*, and \|E\|/N <= l | correct |
| 9B.4, L* | \|{\|sin(t/2)\| < sin f}\| = 4f of 2pi, so L*(s) = log(1/sin(pi s/(2l))); N(2l/pi) y a(y) = \|E\|a(y) for y = pi\|E\|/(2Nl) <= pi/2 | correct |
| 9B.4, choice of e | q_1 - q_n = iSp is an identity, so the choice works at every real b, also outside I; it may depend on b because the mean estimate holds for both e | correct: sup over R |
| M6, D\|I\| >= pi | l <= 2\|I\|; N l <= 2\|I\| in both cases; y >= y_1 = pi\|E\|/(4\|I\|) <= pi/4; a decreasing | correct; worst case l = 2\|I\| or \|I\| slightly larger than l |
| M6, 2.8 <= D\|I\| < pi | N = 1, y = D\|E\|/4 >= 0.7\|E\|/\|I\|, argument in (0,0.7] | correct |
| M6, D\|I\| = 2pi | N = 1, y = pi\|E\|/(2\|I\|), a(y) <= log(2\|I\|/\|E\|) | correct |
| M6, induction | q_e has exactly n-1 terms (factors i(lambda_j-lambda_e) != 0), same D, E, N; zeros of p and q_e are finitely many in I and log\|p\| is integrable; vanishing coefficients: K > 1; n = 1: \|p\| constant on R | correct |
| M6(c), equality | (1+e^{iDx})^{n-1}: sup = 2^{n-1}, geometric mean over a period = 1 | correct |
| 6.1, growth | 1+\|x+ys\| <= (1+\|x\|+\|y\|)(1+\|s\|); (1/pi)int log(1+\|s\|)/(1+s^2) = (log 2)/2+2G/pi = 0.9297 < 1; 2S + (nu-1)(1.387+1.896+0.93) <= 2S+5nu for \|z\| <= 4; the Poisson majorant is allowed because p e^{+-iSz/2} is polynomially bounded | correct |
| 6.1, zeros | Jensen in \|z-x_1\| < 3: Z <= (2S+5nu)/log(3/2) <= 5S+13nu; \|z-w_j\| >= 1/2 on \|z-x_1\| = 5/2; h >= 0 and h(x_1) <= C(S+nu); Harnack in radius 5/4 < 2, and \|z-x_1\| <= 1+rho <= 5/4 | correct |
| 6.1, integral | 2[(1+rho)log(1+rho)-rho log rho] <= 4rho log(e/rho); Chebyshev | correct |
| M7, E' | \|{...}\| <= eta delta by 6.1 with w = C_1(S+n)rho log(e/rho)/(eta delta); E' is measurable, depends on q; the hypothesis is used once, for F = E' and g = e^{icz}p_m in H_{Lambda_1} (one operator d/dx-i nu lowers one multiplicity) | correct: this is why "all F" is needed |
| M7, derivatives | p_j(a) = sum_i e_{j-i}(-i nu)p^{(i)}(a), \|e_{j-i}\| <= binom(j,i)(S/2)^{j-i}, i! <= j^i, Cauchy | correct |
| M7, return | iterated integrals over a simplex of length \|b-a\| <= 1: factor 1/j!; j^j/j! <= e^j; (e(S/(2j)+1/rho))^j increases in j; m terms + G <= (m+1)G | correct |
| M6(b), G | (a) for F with \|F\| >= (1-eta)delta gives G = (4e^{-0.11}/((1-eta)delta))^{n_1-1}; -log(39/40) = 0.02532 < 0.026; G >= 1 | correct |
| M6(b), sum | (n-1)log(4/delta) - m log(4/delta) - 0.084(n-m-1) + n/100 <= (n-1)log(4/delta) - 0.069n + 0.084 | correct, n >= 5 |

**Order of the constants in M6(b):** s_0, delta_0; eta = 1/40; rho (from s_0, delta_0, C_1); kappa_* (from s_0, rho); n_0 (for log(m+1) and 0.084). No circle: rho does not depend on m or n, kappa_* not on n. The case m = 0 is (a), n >= 2.

## 4. The points that decide the validity (own derivation)

*One step.* Let sigma be the arc length on T divided by 2pi, 0 <= h <= N, int h dsigma = s, H(z_1..z_M) = int log|sum_j w/(w-z_j)| h dsigma. For fixed z_2..z_M the integrand is log|holomorphic in z_1| off T, so H is subharmonic in z_1 in the disc and
in the exterior; by the maximum principle sup H is the sup over T^M. On T^M put F = (2/M)sum_j w/(w-z_j) - 1 = -Psi. F is purely imaginary on T, F(0) = -1, and Re F < 0 in the disc, so F = -(1+B)/(1-B), B(0) = 0, and |1+F| = 2/|1-B|
is distributed as 1/|sin(t/2)|, t uniform (Loewner's lemma). The bathtub principle gives H <= s log(M/2) + s a(pi s/(2N)). Equality for M = 1 (or all z_j equal), h = N on an arc centred at z_1. This is Theorem 9B.4.
*Induction.* S|p(b)| = |q_1(b)-q_n(b)| at each real b; each step costs (S_step/2)e^{a} in the mean and gains 2/S_step at b; the spreads cancel, so gaps and spread play no role. Nothing else enters.
*Consequence:* the inequality holds for every D > 0 with K = exp a(pi|E|/(2Nl)); for D|I| <= 2pi this is K <= exp(a(D|I|/4))|I|/|E|, and it is an equality for (1-e^{iD(x-t)})^{n-1}, E an interval with centre t. So M6(a) is sharp per step.

## 5. Tests with own programs (all integrals of log|p| exact, by the dilogarithm; E = finite unions of intervals)

| test | size | result |
|---|---|---|
| Lemmas 9B.1+9B.2: mean of log\|(2/M)sum w/(w-w_j)\| over superlevel sets minus a(pi s/2) | 10,000 configurations, M <= 10; zeros inside, outside, at 0, on T, all equal, clusters, reflected pairs; 7 values of s from 0.002 to 1 (and 9,000 more without "all equal") | max excess 3e-16 |
| the same, local maximisation over all zeros in C, densities with 1 to 3 layers | 6 runs of 4 minutes, M <= 5 | max excess 2e-16; equality only for the whole circle |
| M6 and Theorem 9B.4: maximise (log max_R\|p\| - mean_E log\|p\|)/(n-1) over the coefficients, E = sublevel set of \|p\| in I (all neighbourhoods of the maxima of \|p\| removed) | n <= 8, exponents with gaps up to degree 3n, D\|I\| = 2.8, 2.85, 3, pi, 3.3, 5, 2pi, 6.5, 9; \|E\|/\|I\| = 0.01 to 1; 8 runs of 5 minutes | never above a(pi\|E\|/(2Nl)); equality for (1-e^{iD(x-t)})^{n-1}. At D\|I\| = 2.8: 0.0296 below log 4 for small E, 0.0021 below for E = I |
| coefficient form (Section 6) | 12,000 sums, n <= 7, D\|I\| from 1 to 9 | max excess 1e-15 |
| Lemma 6.1: value of C_1 needed | 6,000 sums (S = 0 given by zeros; S in [5,120]) | < 0.8 |
| `lattice_check.py` of the author (random E, L^2 kernel) | 3,000 | -0.44; one step -0.012 |

Warning for later tests: a quadrature on a fixed grid gives false counterexamples (the optimiser puts a zero of p on a grid point), and numerical critical points of (z-z_1)^M are useless. Both happened to me and disappeared with exact integrals.

## 6. What the proof gives beyond the claim, and where it stops

**Coefficients (no extra work).** Let K = exp a(pi|E|/(2Nl)) (D > 0 arbitrary; K >= 2). Then for k = 1..n
  |a_k| <= binom(n-1,k-1) (K/2)^{n-1} exp((1/|E|) int_E log|p|),   hence   sup_R|p| <= sum_k|a_k| <= K^{n-1} exp((1/|E|) int_E log|p|).
Proof: induction on n. The coefficients of the k-th term in q_1 and q_n are i(lambda_k-lambda_1)a_k, i(lambda_k-lambda_n)a_k; by induction and Theorem 9B.4 (lambda_k-lambda_1)|a_k| <= binom(n-2,k-2)(K/2)^{n-2}(SK/2)GM, (lambda_n-lambda_k)|a_k| <= binom(n-2,k-1)(K/2)^{n-2}(SK/2)GM;
add them and divide by S. (Vanishing coefficients: K/2 >= 1 and the binomial coefficients increase.) So M6 is true with the sum of the |a_k| on the left, as in Nazarov's Theorem 1.4; for E = T this is exactly the theorem of Akhtari and Vaaler.
On the circle it also gives Lawton's inequality with an absolute constant: |{|P| <= v}|/2pi <= 2(v/h)^{1/(k-1)} (h = largest coefficient, k terms), and <= v^{1/(k-1)} for monic P. (Dobrowolski 2017 has a factor of order k; an absolute constant already follows from Nazarov 1993.)

**Limits.** With geometric means the constant 4 is FALSE for D|I| < 2.7937 (sup over R, E = I) and also with sup_I on the left for D|I| < 2.6297 (E a short interval at an end of I, all zeros in its middle; 2e sin(u)/u > 4 for u = D|I|/2).
So question (iv) of Section 11 (steps < 2.8/|I|) cannot be answered by this method; one has to use sup_E.

## 7. Does this answer the question of the sheet?

No, only for a class of lists. The source asks for the constant A in sup_I|p| <= (A|I|/|E|)^{n-1} sup_E|p| for all real frequencies and measurable E. M6(a) gives A = 4 without any loss for every subset of a progression with step >= 2.8/|I| (so all
gaps are >= 2.8/|I|, the density is <= |I|/2.8), M6(b) the same with a gain if o(n) other frequencies are added and the spread is O(n/|I|), M6(c) A = 2 if |I| is the period. This settles lists with continuous limit distributions
that no earlier theorem of the file covers. Still open: progressions with a smaller step and gaps, several progressions, general lists in the middle range. By Section 6 the present method cannot go below 2.79/|I|.
M7 is a correct tool, not an answer: it needs the inequality for all subsets F of almost full measure in E, and bounded normalised spread to be useful.

## 8. Novelty (short search, 30 December 2026)

For E = one period (c) is known (C1). For E different from the period I found neither the constant 2 on the circle nor the constant 4 for steps >= 2.8/|I| in print. What the literature has: Nazarov 1993, Theorem 1.4: sum|c_k| <= (16e/(pi mu(E)))^{n-1} sup_E|p|
(quoted with 14 by Fontes-Merz, J. Approx. Theory 140 (2006), 27-30, by Jaming, J. Approx. Theory 149 (2007), and still in arXiv:2607.17505 of July 2026 as the known result); Nazarov 2000: ||p||_{L^q(T)} <= e^{A(n-1)mu(T\E)}||p||_{L^q(E)}, mu(E) >= 1/3, 0 <= q <= 2;
Tikhonov-Yuditskii (arXiv:1809.09726), Theorem 1.2: sharp sup norm inequality T_N(sec(s/4)) for CONSECUTIVE exponents (asymptotic constant 4/pi < 2; it says nothing about gaps in terms of the number of terms); Friedland-Yomdin (Studia Math. 218 (2013), 27-39, arXiv:1107.0039): E measured by the metric span,
absolute constant not specified; Egidi-Veselic (arXiv:1609.07020): 316, polynomial coefficients; Lebeau-Moyano (arXiv:1901.03513): Nazarov only quoted, no constant for sums; Friedland (arXiv:2606.24823): geometric mean, all frequencies, constant not specified.
New in M6, as far as I can see: the exact cost of one step over an arbitrary set E (Lemma 9B.1 for a measure mu that is not the arc length, combined with the exact distribution of Lemma 9B.2) and the resulting constants.
Inside the project: a(pi delta/2) is the function beta(delta) of the proofs of (g) and (b) on the sheet, where the same one step estimate appears with an error term o(1) and for large S|J|/m. M6 is its exact form, without error term, for progressions.

## 9. Not checked

Theorems W and M1 to M5 (not used by M6 and M7); the exact interval theorem quoted in Lemma 6.1 (not needed, F3). Nazarov 1993 was read only through the summary of C. Marx and quotations, Nazarov 2000 and de Bruijn-Springer only through abstract and quotations; Akhtari-Vaaler,
Mahler 1961, Pritsker and Friedland were read in full text at the places used.

## Appendix: core of the test programs (Python; Li2(z) = scipy.special.spence(1-z))

    # exact mean of log|P(e^{iDx})| over a union of intervals `arcs`; c = coefficients of P, highest first
    def meanlog(c, arcs, D):
        z = np.roots(c); al = np.array([q[0] for q in arcs])*D; be = np.array([q[1] for q in arcs])*D; tot = (be-al).sum()
        out = np.abs(z) > 1; s = np.log(abs(c[0])) + np.log(np.abs(z[out])).sum(); v = np.where(out, 1/np.conj(z), z)
        A = Li2(v[:,None]*np.exp(-1j*al)[None,:]); B = Li2(v[:,None]*np.exp(-1j*be)[None,:])
        return s + (B-A).imag.sum()/tot
    a = lambda y: np.log(2) + Li2(np.exp(2j*y)).imag/(2*y)      # the function a of Lemma 9B.3
    # maximise ( log max_R|p| - meanlog )/(n-1) - a(pi|E|/(2Nl)) over the coefficients (Nelder-Mead), E = sublevel set of |p| on a grid of I, turned into intervals

## Log
- 2026-12-30 06:59 PT skeleton saved.
- 07:02 PT first complete reading of 9B, 9C and Lemma 6.1 finished. Found so far: one false numerical inequality in the proof of Lemma 9B.3
  (the text says r(pi/4) <= pi^2/288 + pi^4/128000 < 0.0351 < log pi - 1.11; but log pi - 1.11 = 0.034730 and pi^2/288+pi^4/128000 = 0.035030).
  The statement of the lemma is nevertheless true, with a margin of 2.5e-5: a(pi/4) = log 2 + 2G/pi (G Catalan's constant), log 4 - a(pi/4) = log 2 - 2G/pi = 0.1100253...
  Fix = use the exact value (will be written out). No logical gap found yet; the tests and the second reading come next.
- 07:10 PT Tests of Lemmas 9B.1+9B.2 with exact integrals (dilogarithm, no quadrature): mean of log|(2/M) sum w/(w-w_j)| over E minus a(pi s/2), s = |E|/(2 pi).
  About 19,000 configurations (M <= 10; zeros inside, outside, at 0, on T, all coinciding, clusters, reflected pairs), E = superlevel set of the integrand for 7 values of s: largest excess 3e-16.
  Local maximisation over all zeros in C for fixed E and densities with up to N = 3 layers: excess <= 2e-16; equality only for y = pi/2 (whole circle, zeros in the closed disc; this is Mahler's M(P') <= deg P * M(P)).
  (First runs seemed to give a positive excess for M coinciding zeros; this was an artefact of numerical root finding for a (M-1)-fold critical point.)
- 07:20 PT Search for a counterexample to M6 (n <= 8, gap patterns with degree up to 3n, D|I| in {2.8, 2.85, 3, pi, 3.3, 5, 2pi, 6.5, 9}, |E|/|I| in {0.01,...,1}; E = sublevel set of |p| in I, a union of intervals;
  all integrals exact by the dilogarithm; maximisation over the coefficients, 8 runs of 5 minutes): the largest value of
  (log max_R|p| - mean_E log|p|)/(n-1) - a(pi|E|/(2Nl)) is 0.0000000 (never positive). Equality for (1-e^{iD(x-t)})^{n-1}, t in E, consecutive frequencies. Lists with gaps stay 0.05 to 0.6 below, except for
  D|I| = 2 pi and lists in a coarser progression (0,g): equality again. (A first search with a grid quadrature gave false "violations": the optimiser puts a zero of p on a grid point.)
  So the constant exp(a(D|E|/4)) per step is the exact constant for geometric means when D|I| <= 2 pi, and the bound with the geometric mean becomes FALSE for D|I| < 2.794 (E = I): 2.8 is almost the limit of the statement (a), not only of the proof.
- 07:21 PT Ball arithmetic (200 bits) for Lemma 9B.3 and the numbers in the proof of M6: log 4 - a(pi/4) = log 2 - 2G/pi = 0.1100253724983... > 0.11 TRUE; r(0.7) = 0.0274951... < 0.028 TRUE;
  1.028 - log 0.7 - log 4 = -0.001619... < 0 TRUE; -log(39/40) = 0.025317... < 0.026 TRUE; a(pi/2) = log 2 TRUE;
  the chain in the text "pi^2/288 + pi^4/128000 < 0.0351 < log pi - 1.11" FALSE (0.0350305 > 0.0347299).
  a(y_0) = log 4 at y_0 = 0.6984275..., i.e. D|I| = 2.7937100...
- 07:26 PT Lemma 6.1: second reading, every constant recomputed (V, Z <= 5S+13nu, Harnack, 4 rho log(e/rho)): correct. Numerical value of C_1 needed in 6000 random tests (polynomials given by zeros; sums with S in [5,120], n <= 8): below 0.8.
  Theorem M7: second reading complete, correct; two cosmetic points (w is not defined in 9C; c and S must be those of Lambda, not of q).
  Literature search starts.
- 07:27 PT Literature, first finds. (i) S. Akhtari, J. D. Vaaler, Lower bounds for Mahler measure that depend on the number of monomials, Int. J. Number Theory 15 (2019), arXiv:1810.12413, Theorem 1.1:
  |c_k| <= binom(N,k) M(P) for P with N+1 monomials. This contains the case |E| = |I| = one period of M6(c) (sum over k: sup|p| <= sum|c_k| <= 2^{n-1} M(p)). Must be cited.
  (ii) Dobrowolski, A note on Lawton's theorem, Canad. Math. Bull. 60 (2017), 484-489: |{|P| <= v}| <= C_k (v/h)^{1/(k-1)}, C_k = (k-1)(12 sqrt2/pi)^{(k-2)/(k-1)}, k = number of terms, h = height: the same kind of inequality as (c) in the number theory literature.
  (iii) Nazarov 2000 (abstract): ||p||_{L^q(T)} <= e^{A(n-1) mu(T\E)} ||p||_{L^q(E)} for mu(E) >= 1/3, 0 <= q <= 2: geometric means (q = 0) for large E, without the constant.
- 07:28 PT Literature, second part. (iv) O. Friedland, arXiv:2606.24823, Theorem 1.2: sup_I|p| <= e^{|I| max|Re lambda|}(C|I|/|E|)^{m-1} G_E(p), G_E = geometric mean over E, all frequencies, C absolute (not specified); induction in the
  geometric-mean form on the original set E, with (D-a)p, (D-b)p, |a-b| = diameter: the same scheme as the proof of M6. (v) Nazarov 1993, Theorem 1.4: the scheme "differentiate z^{-r_1}p or z^{-r_k}p" with the weak type bound mu{|g'/g|>y} <= 8n/(pi y) (constant 16e/pi).
  (vi) E = T: de Bruijn-Springer 1947, Mahler 1961 (M(P') <= deg P M(P)); I. E. Pritsker, Inequalities for integral norms of polynomials via multipliers, gives a proof of it by EXACTLY the argument of Lemma 9B.1 (subharmonic in each zero in |z|<1 and in |z|>1, maximum principle). To be cited.
- 07:37 PT final text assembled; own programs were in /tmp only, no other file of the shared folder was written.
- 07:38 PT proofreading: two slips in my own table corrected (reason for u > -infinity; 1+|x+ys|), appendix added. FINAL.
