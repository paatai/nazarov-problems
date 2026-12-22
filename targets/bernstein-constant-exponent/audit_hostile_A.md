Curated by Paata Ivanisvili

# Hostile audit A of `constructor_A.md` (N156, the Bernstein constant mu(p) as a function of p)

File audited: `targets/bernstein-constant-exponent/constructor_A.md`, md5 `40b9e58d77f8f4f4bf978a190d52d69c` (checked at the start and at the end, unchanged). Started 15:30 PT, finished 16:04 PT, Monday 21 December 2026.
Read besides the report: its `code_A/`, the N155 files `constructor_A.md`, `audit_hostile_A.md`, `AUDIT.md`, the statement brief `blind_statements_A.md` (no proofs) and the launch record in `AUDIT.md`. The blind reconstruction was not opened.
Scripts and outputs: `code_audit_A/`. Sheet text: `code_audit_A/n156_text.tex`.

## 1. Verdict

| Item | Verdict |
|---|---|
| Theorem 1: mu(p) = 1/2 - (p/4) log(e/(2p)) + O(p^2 log^2(1/p)), with (3.1) | **VALID** |
| Corollary 1: no function meromorphic at 0 equals mu on (0,eps) | **VALID WITH FIXES** (F2: wording only; a stronger and fairer statement is proved in Section 4) |
| Theorem 2: R is real-analytic and positive on (0,infinity), alternation points real-analytic | **VALID** (uses N155) |
| Corollary 2: behaviour at the even integers | **VALID WITH FIXES** (F1: attribution only; partly known, Ibragimov 1946) |
| Theorem 3: 3^p (R - lambda) -> 3/16, and the exact identity (5.3) | **VALID** (uses N155) |
| Facts (S1)-(S3) and Lemma A quoted from N155 | quoted correctly; (S1)-(S3) also confirmed numerically without the structure theorem |

No gap was found. Every inequality of Section 3, every step of 4.1-4.3 and of 5.1-5.6 was re-derived. All fixes concern attribution, wording, and digits in a table of numerical evidence.
The question of the sheet (a closed form of mu(p)) is **not** answered; the report says so. How strong the partial result is: Section 7.

## 2. Fixes

- **F1 (Corollary 2: attribution; Sections 1, 8, 11).** The report calls Corollary 2 new. I. I. Ibragimov, Izv. Akad. Nauk SSSR Ser. Mat. 10 (1946), no. 5, 429-460, Theorem IX-delta (p. 450, read on the page image), proves for even p that lim n^p (ln n)^{1-m} E_n[|x|^p ln^m |x|] = nu_1(p) exists,
  and (1 - 1/(p-1)) (m/2) Gamma(p) < nu_1(p) < (m/2) Gamma(p) for p > 2. For m = 1, nu_1(2k) is the number Gamma(2k)R(2k)/2 of Corollary 2. He obtains it by comparing his formula (52) with Bernstein's formula for |x|^s; the two differ by the factor pi/(2 sin(pi s/2)). With Bernstein's
  remark that L(p) = Gamma(p)R(p) is continuous (Dokl. 18 (1938), 379) this contains the relation mu(p)/|p-2k| -> nu_1(2k), although I did not find it stated. In Section 8 replace "T2, C2: NEW AS FAR AS WE CAN TELL (continuity and the Lipschitz property: Bernstein 1938)." by
  "T2: NEW AS FAR AS WE CAN TELL (continuity and the Lipschitz property: Bernstein 1938). C2: PARTLY KNOWN; the number Gamma(2k)R(2k)/2 is Ibragimov's constant nu_1(2k) (Izv. 10 (1946), Theorem IX-delta), and the relation with mu(p) is implicit there."
- **F2 (Corollary 1: wording; header item 1, Sections 3, 7, 11).** The corollary is correct, but the sentence "a closed form in p must contain a singularity of the type p log p" can mislead: it speaks only of formulas valid near p = 0, and "closed form" is not a defined notion. Replace it by: "So a formula for mu(p) that is valid near p = 0
  cannot be a rational expression in functions meromorphic at p = 0. Formulas containing log p or p^p are not excluded, nor are different formulas for larger p, and nothing is said about a single value such as mu(1)." Better: use the statement of Section 4 below, which removes the restriction to small p.
- **F3 (missing reference, Section 8).** A. J. Carpenter, R. S. Varga, Lecture Notes in Math. 1550 (1993), 192-222 (read: pp. 194, 196, 197 on the page images, the rest in extracted text) must be cited. Their beta(alpha) is mu(2 alpha). They give 40 digits for 13 values of alpha and 20 digits for alpha = 1/32, 1/16, 3/32, write that "the behavior of beta(alpha) for small
  positive alpha particularly interested us", that they "have been unable to find a closed form expression for beta(alpha) which exactly fits our computed data", and ask "what exactly is beta(alpha) for all alpha >= 0". There is no statement on the rate at alpha -> 0. So Theorem 1 answers a question of theirs in part.
- **F4 (numbers in Section 6, evidence only).** The values of mu(p) in the first table are correct to 7-11 digits only. Correct: mu(0.1) = 0.436156863659, mu(0.03) = 0.471867853081, mu(0.01) = 0.487822740518, mu(0.003) = 0.495428831811, mu(0.001) = 0.498198931739. The sentence "For p >= 9 there is no direct value of R of sufficient accuracy" is now obsolete: see Section 5, item 3.
- **F5 (comparison with the deposit of H. Wu, Section 8).** Add after "with 3/16 in place of 1": "More precisely, the inequality (4.6) with the density (4.7) of that text, evaluated by Laplace's method, gives R - lambda <= (1/4 + o(1)) 3^{-p}. The exact constant, and with it a lower bound of the order 3^{-p}, are not there."
- **F6 (Section 2.2, one omitted word).** For odd p the product p Gamma(-p) cos(pi p/2) has the form infinity times 0. After "gives p Gamma(-p) cos(pi p/2) = -kappa_p" insert "(for odd p by continuity in p)".
- **F7 (sheet text, Section 11).** Rewritten in `code_audit_A/n156_text.tex`: status line, addition to "Previous results", theorem, corollary in the stronger form with its limits, Ibragimov's constant, credits, corrected entry [Bern2]. `\newtheorem*{theorem*}{Theorem}` has to be added to the preamble, and the disclosure sentence at the marked place.
- *Optional.* (5.3) holds for every p > 0 that is not an even integer (finiteness of int tau h_0 only needs int_0^1 v(t)dt/t < infinity, and v(t) = O(t^{min(p/2,1)}) by Remark 9.4 of N155). So R(p) > lambda(p) for all these p, not only for p > 2. Numerically (5.3) holds to 9-12 digits at p = 0.2, 0.5, 1.

## 3. What was checked

**Setting (Section 2).** The bijection F -> G and R = 2 dist(F_p,B) are right: p Gamma(-p) cos(pi p/2) = -pi/(2 Gamma(p) sin(pi p/2)). Bernstein's kernel in (38) is cos x - 2 Phi_u(x), Phi_u(x) = Re[e^{ix}u/(u-ix)], and F_p is the mean of Phi_u with weight u^{p-1}e^{-u}/Gamma(p); so (38) is F_p up to a factor and a multiple of cos x, as claimed.
The contour rotation gives |F_p(x)| <= C/|x| and the Lipschitz bound in p, uniformly on Re x >= delta, |Im x| <= 1, also for complex p. *Lemma A:* the lower bound is 2J + log J - o(log J), the upper bound 2J + C; the surplus log J comes from the one extra pair of points, and h_k -> 0 is used only through sum h_k/k = o(log J). Correct.

**Theorem 1, lower bound.** omega'(+-a) = -(2/a) sin a (same sign on both sides), N = 1 + a/sin a + (1 - a cot a) = 2 + a tan(a/2). On the squares |F/omega| = O(|z|^{p-2}), so the integral is O(R^{p-1}) and p < 1 is needed and assumed. The contour passes through 0, where z^p/omega = O(|z|^{p-1}) is integrable; the two halves of iR give 2i sin(pi p/2) J. So Lambda(|x|^p) = -c_p J and (3.3) holds.
With a^2 = 2p: c_pJ >= 1 + p/2 - pl - (7/3)p^2 l; N e_0 <= 1 + p/2 - pl + 0.15 p^2; quotient (7/3 + 0.15)/2 = 1.242 < 5/4. The functional is applied to every F in E_1 with bounded difference, not only to even or real ones. Correct.

**Theorem 1, upper bound.** F has the values (pi k)^p - (-1)^k e_0 at pi k and e_0 at 0. F is in E_1: |z - pi k||z + pi k| >= |z| when both factors are >= 1, which gives the bound C(1+|z|)^2 off the strips, and the maximum principle fills the rectangles. (3.4): residues and the integral over iR re-derived. *Uniformity on the line:* for x >= 1, x r(x) <= 1/12 + 2/sqrt(e) < 1.3 and |B| <= 3.3 pl, so
|D| <= sqrt(e_0^2 + B^2) <= e_0 + 12 p^2l^2 for **all** x >= 1; no compactness is used. On (0,1], D > -e_0 needs only x^p >= x. In the critical case x^p > b: p log(1/x) <= 2pl, the maximum of p log x - x^2/4 is exactly -pl at x^2 = 2p, and it cancels the +pl; the remainders are 10 + 33.4 + 2 < 46; for x^2 > 40pl the quadratic term wins. Correct.

**Theorem 2.** *Lemma 4.1.* sgn kappa_p = sigma, so the sign of cos is right. Tightness at infinity from sin v <= x^p/(c_I sinh x), at 0 from sin v <= x^{p-1}/c_I, p >= 3/2; so no mass of nu escapes, and phi(0+) = 0 in the limit p -> 2k. Complex competitors are handled through real and imaginary parts. phi_p' > 1 and 0 <= x + pi - phi_p <= 2C_I/x are what the rest uses.
*Spaces.* h_p = G_p - d cos x = O(1/x), so it lies in PW; the unknowns are (h,d) in PW_e x C and the target is l^2 over j = 0,1,2,... *Psi is analytic into l^2:* D - D_0 is small on the discs of radius 2 rho uniformly in j (rho is uniform because the gaps are bounded below and D_0''' is bounded); (-1)^jD(x_j) - d and D'(x_j) are l^2-sequences because x_j - pi(j-1) = O(1/j) makes the coefficients of d - d_0
of order j^{-2} and j^{-1}; |c_j - D(x_j)| <= C|D'(x_j)|^2. This is the point where the behaviour of the alternation points at infinity enters, and it is correct. *T:* re-derived; T - V_0 is compact, V_0 is an isomorphism (coordinate 1 carries eps, the coordinates 0, 2, 3, ... carry the samples eta(pi k), k >= 0), so index 0. Kernel: g = eta + eps cos satisfies (-1)^j g(+-x_j) = -eps for all j >= 0,
j = 0 included (g(0) = eta(0) + eps = -eps), and Lemma A gives g = 0. Correct. *Identification of the branch:* x_1(p) > x_1/2 because D_0 > -d_0 on [0,x_1/2]; outside the discs |phi_0 - pi j| >= rho, so |D_0'| is bounded below; Rouche gives exactly one critical point per disc. Correct.
*Even integers:* nothing changes there, because R = 2 dist(F_p,B) is used for all p and F_p is analytic in p; the only extra work is Lemma 4.1(b),(c). Correct.

**Corollary 2.** kappa_p (p-2k) -> (-1)^k/Gamma(2k); the limit function is F_{2k} + ((-1)^k/Gamma(2k)) x^{2k} log|x| in E_1. Correct.

**Theorem 3.** *5.1.* e^psi = e^z A(z)/A(-z); arg A is the bounded harmonic function with boundary values v on (0,infinity) and 0 on (-infinity,0); total mass 1 from A(iy) ~ i/y; no mass at 0 because rho(0) = pi makes y|A(iy)| = exp(-(1/pi)int rho t/(t^2+y^2)) -> 0. (5.2) follows with (S2). *5.2.* Fubini with positive functions, finite for p > 1 by the crude bounds h <= m/x, h_0 <= m_0/x; (5.3) is exact. lambda >= 2p/(2p+1).
*5.3-5.4.* The densities are dominated by gamma_p up to constants, sin v <= C p^{1/2} e^{-cp} off W. *5.5.* The logarithmic singularity is integrated against P, whose density is bounded; Er >= 0 and Jensen give int e^{-2Er}dP -> 1. This is enough, since only the mean of e^{-2(u-x)} is needed. *5.6.* Numerator m m_0 (4p/3)^{-2} (1/4) 3^{-p-1} Gamma(p+1), denominator m m_0 (2p)^{-2} Gamma(p+1);
quotient (9/4)(1/4) 3^{-p-1} = (9/16) 3^{-p-1} = (3/16) 3^{-p}. The order "first p -> infinity, then delta -> 0" is right. Correct.

**(S1)-(S3)** agree with Theorem 1(a)-(e), Corollary 6 and its proof in the N155 file; the hypothesis there (p > 0 not an even integer) is respected, and the limit p -> 2k is done by hand in Lemma 4.1.

## 4. A stronger form of Corollary 1 (proved here; uses Theorems 1 and 2)

**Statement.** Let U be a connected open set in C that contains [0,infinity), and let a_0,...,a_m be meromorphic in U, not all identically 0. Then there is no open interval I in (0,infinity) with sum_j a_j(p) mu(p)^j = 0 for p in I.
*Proof.* Shrink I into some (2k,2k+2); there mu = (-1)^k M with M(p) = Gamma(p) sin(pi p/2) R(p)/pi. By Theorem 2, M is holomorphic in a neighbourhood of (0,infinity), so p -> sum_j a_j(p) ((-1)^k M(p))^j is meromorphic in a connected neighbourhood of (0,infinity); it vanishes on I, hence identically. On (0,2) we have M = mu, so Y = (-1)^k mu(p) is for 0 < p < eps a continuous root of a polynomial
with coefficients meromorphic at 0, not all zero. By Puiseux's theorem Y is a convergent series in powers of p^{1/q} near 0+. As mu -> 1/2, either mu = 1/2 near 0, or mu(p) - 1/2 ~ c p^r with c != 0 and r > 0 rational. But mu(p) - 1/2 ~ (1/4) p log p by Theorem 1. Contradiction. []

So on **no interval of exponents** is mu(p) an algebraic expression (roots allowed) with constant coefficients in p, Gamma(ap+b), zeta(ap+b), c^p, sin(cp). This is a fair statement about formulas, because the known answers to the analogous questions are of exactly this kind: 2^{2+p}|sin(pi p/2)| (Stahl, rational approximation), a^{p/2-1}(1+a)^2/(2|Gamma(-p/2)|) (two intervals),
the L^1 constant of Nikolskii and the L^2 constant of Raitsin (with (2p+1)^{-1/2}). Limits: log p, p^p, log Gamma(p) and p-dependent integrals are not excluded ((1/2)(2p/e)^{p/2} has the right two terms), and nothing follows for mu(1). This statement was not part of the brief of the blind reconstruction; a variant with the literal Corollary 1 is at the end of the sheet text.

## 5. Numerics (own code, 260-900 bits; evidence only; `code_audit_A/output.txt`)

Method (`bessel_remez.py`): approximants E cos x + sum_{n<=N} c_n j_{2n}(x) with spherical Bessel functions, determined by alternation; the error decreases like 14^{-N}. De la Vallee Poussin's principle (Lemma A) gives two-sided control: |F_p - G| at the first 80-130 alternation points differs from E by a relative amount below 1e-30 in all runs of items 1-3. No structure theorem is used.
1. *Carpenter-Varga:* mu(p) agrees with all digits of their table for p = 1/16, 1/8, 3/16 (20 digits) and p = 1/4, 1/2, ..., 7/4, 5/2, 3, 7/2, 9/2, 5, 11/2 (40 digits); mu(1) = 0.28016949902386913303643649123067200004. Also (1/4)R(2) = 0.22688442467435 is the constant kappa of approximation of x log x by polynomials, computed independently in an unrefereed 2026 deposit of B. Rubtsov (doi:10.5281/zenodo.24904155).
2. *Theorem 1:* (3.1) holds for p = 0.1, ..., 1e-20. (mu - e_0)/(pl)^2 = 0.082, 0.170, 0.199, 0.225, 0.238, 0.243 at p = 1e-1, 1e-2, 1e-3, 1e-6, 1e-12, 1e-20: the error term has the right order. x_1/sqrt(2p) -> 1. `trial_function.py`: the series for F agrees with (3.4) to 1e-14, Lambda(F) = 0, Lambda(|x|^p) = -c_pJ, and
   (3.3) <= mu <= sup|D|: 0.4360175 <= 0.4361569 <= 0.4380544 (p = 0.1), 0.498198930740 <= 0.498198931739 <= 0.498201512347 (p = 0.001).
3. *Theorem 3, direct values* (R to about 30 digits; lambda to 12 digits at p = 3, 16 at p = 5, more for larger p): 3^p(R - lambda) = 0.138035, 0.127459, 0.130035, 0.135926, 0.153036, 0.162149, 0.167819, 0.171479, 0.175801, 0.178261 for p = 3, 5, 7, 9, 15, 20, 25, 30, 40, 50. First-order form for p = 80, ..., 1280 (`large_p.py`): extrapolation in 1/p gives 0.1875000, and p(3/16 - .) -> 0.445.
4. *(S1)-(S3), (5.1)-(5.3)* (`test_identities.py`): psi is recovered from the computed G_p by cosh psi(x) = (F_p - G_p)(-ix)/d. For p = 0.2, 0.5, 1, 2.5, 3, 4.2, 7: v increases from 0 to pi, u > x, L sin v sinh u = x^p to 1e-14, the integral over dv for u - x to 1e-12 or better, (5.1), (5.2) to 1e-10 or better, and (5.3): Q = R/lambda - 1 to 9 digits or more.
5. *Theorem 2* (`test_T2.py`): Chebyshev interpolants of R on [1,3] and on [1.2,6.8] converge geometrically and reproduce the directly computed R(2), R(4), R(6) to 1e-18; the coefficients decrease like rho^{-j} j^{-2}, where rho belongs to a singularity at p = 0. So the nearest singularity is at p = 0, of type p log p, and there is none at the even integers.
   `linearization.py`: R'(p) from the linear system T of Claim 2 equals the difference quotient of R to 15 digits at p = 0.3, 1, 2, 5. `even_and_bound.py`: mu(p)/|p-2k| -> 0.4537688 (k = 1), 2.8287999 (k = 2).

## 6. Literature and novelty

| Item | Verdict |
|---|---|
| mu(0+) = 1/2 | KNOWN: Bernstein 1938, p. 190 (page image read; also quoted in arXiv:math/0604324) |
| Second term of Theorem 1; Corollary 1 and Section 4 | NEW AS FAR AS WE CAN TELL |
| Theorem 2 | NEW AS FAR AS WE CAN TELL. Known: mu continuous and Lipschitz (Bernstein 1938, p. 188); 2 dist locally Lipschitz, semiconvex, log-convex after a factor Gamma((p+1)/2) (Wu, unrefereed); the zeros of the error function increase with p (Lubinsky 2007, Theorem 5.1(b), Remark (c) after Theorem 1.3) |
| Corollary 2 | PARTLY KNOWN: Ibragimov 1946, see F1 |
| Theorem 3 | PARTLY KNOWN: 0 <= R - lambda <= 3^{-p} + (1-lambda)e^{2-2p}, p > 1 (Wu, unrefereed, Theorem 4.1). NEW AS FAR AS WE CAN TELL: the constant 3/16, the lower bound of the same order, and the exact identity (5.3) |

**The deposit of H. Wu** (doi:10.5281/zenodo.24280405, 16 November 2026, 17 pages; downloaded and read in full). *His:* the normalization d(a) = dist(F_a,B) (it goes back to Bernstein's (38)); Lipschitz continuity and the convexity of log d(a) + log Gamma((a+1)/2); residue measures, of which (3.3) of the report is a case; Theorem 4.1 (Hankel operator with kernel 2a(1+u+v)^{-a-1}, the inequality above, lambda increasing);
the expansion 2/R - 2 = 1/(2a) - 1/(32a^3) + 3/(64a^4) + O(a^{-5}); unimodality of 2/R - 2, computer-assisted. *Not there:* p -> 0 beyond monotonicity, analyticity or differentiability in p, asymptotics of R - lambda. The report describes this correctly and claims none of it. The proof of Theorem 3 (pairing with the eigenfunction) is different from his (finite mixtures and residue measures). I did not check his proofs.

**Other sources.** Full texts searched for statements on small exponents and on continuity, derivatives or analyticity in the exponent: Lubinsky 2007 (author's version) and 2017, Ganzburg-Lubinsky, Ganzburg 2021, Revers 2018 and 2021, Liu-Wang-Wu 2023, Colbrook-Drysdale 2026, Gorbachev 2026, NPVY (TeX source), arXiv:math/0608253 and math/0604324, Stahl (arXiv:math/9301217:
"The best we know is Bernstein's asymptotic formula"). Found only: the limit 1/2 (math/0604324; also Carpenter-Varga, (1.13)), the monotone zeros in Lubinsky 2007, and alpha -> infinity in Revers 2021. Bernstein's paper of 1914 was not accessible to me; according to Carpenter and Varga it treats |x|, and mentions |x|^alpha at the end without proof.
Searched: OpenAlex citation lists of Carpenter-Varga 1993 (7), Lubinsky 2007 (24), Revers 2018 and 2021, Ganzburg 2021, Liu-Wang-Wu 2023, Wu 2026; four title searches there; eight web searches. Two automatic search summaries made claims that their own sources do not contain: that mu is known to be analytic in p, and that mu(p) = (2/pi) 2^{-p/2-1} Gamma(p/2+1); the latter is a constant c(p) of the two-interval problem in arXiv:math/0608253.
S. N. Bernstein's complement to Ibragimov's paper (Izv. 10 (1946), no. 5, 461-462; read) treats singular points outside the interval and has no bearing on this. Not accessible: the printed version of Lubinsky 2007.

## 7. How strong is this partial progress?

Modest, and honest. The sheet asks for a closed form of mu(p), in particular of mu(1). Nothing here gives a formula or an explicit equation for a single p, and the methods do not come closer to one.
- Theorem 1 is elementary and self-contained. Its value is qualitative: a term p log p that nobody seems to have written down, although Carpenter and Varga had looked at small exponents.
- Theorem 2 is a natural regularity statement; once the alternation points are known to satisfy x_j - pi(j-1) -> 0 (N155), the implicit function theorem gives it. It is needed for Section 4.
- Theorem 3 sharpens an estimate from an unrefereed text. lambda(p) is itself not explicit, so this compares one unknown function with another; the identity (5.3) is the best part.
- The most relevant output for the question is the combination in Section 4: a formula of the type of all the known analogues (Stahl, NPVY, Nikolskii, Raitsin) does not exist for mu(p), on any interval of exponents. This is a real, but limited, negative answer.

"PARTIAL" is the right status; the literature status of the sheet stays STILL OPEN.

## 8. The sheet text

`code_audit_A/n156_text.tex` contains the status line, one item for "Previous results", the section "Our progress", the bibliography entries, and the variant with the literal Corollary 1. Tested in a copy of the current sheet under /tmp: with the one new line in the preamble it compiles (5 pages), no undefined references; the two overfull boxes left are in old items of the sheet (the 50-digit number and the certified enclosure).
