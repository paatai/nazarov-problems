Curated by Paata Ivanisvili

# Hostile audit A: a direct proof that the square function bounds all singular integrals, 0 < s <= 1 (N058)

Audited file: `constructor_A.md`, md5 fb9292ea41215b405debbfa1c20e5274 (with `MAIN_READY.txt`, `blind_statements_A.md`). Source of the question: B. Jaye, F. Nazarov, X. Tolsa, Adv. Math. 339 (2018), 60–112, arXiv:1612.04754, [JNT18].
Work: 22 December 2026, 01:40–02:30 PT. No `blind_reconstruction_*` file was opened. Every inequality was derived again by hand; scripts and their output are in `code_audit_A/`.

## 0. Verdicts

**Overall: VALID WITH FIXES.** The mathematics is correct as it stands; no estimate, constant or hypothesis has to be changed. The fixes (Section 6) concern the description of the result: what "without going through (iv)" means for s < 1, what was known before, one unsupported remark on the literature, references.

| Claim | Verdict |
|---|---|
| Theorem 1 (a) growth | **VALID** |
| Theorem 1 (b), Theorem 2, for 0 < s < 1 | **VALID** |
| Theorem 1 (b), Theorem 2, for s = 1 | **VALID** |
| Theorem 3 (s = 1: the Riesz transform bounds all odd kernels) | **VALID** |
| Theorem 1 (c), second part of Theorem 3 (use of the T1 theorem) | **VALID**; better reference needed (F6) |
| "The question is answered for 0 < s <= 1" | **VALID WITH FIXES** F1, F2, F4. For s = 1 a fair answer; for s < 1 correct, but the middle term is the density of the Wolff energy, and the sheet must say so |

The source poses the question for all s in (0,d) and d >= 2. So the status can only be **partial**.

## 1. Growth (Section 2)

- Half-open cubes. If Q_2 is not contained in Q', then in some coordinate the indices of Q_1 and Q_2 differ by at least 2, so the projections have distance >= l/m. Cubes that share a boundary point with Q_1 lie in Q'. Correct.
- For t in (sqrt(d) l, 2 sqrt(d) l) only phi >= 1 on [0,1) is used. N^2 mu(Q_1) >= c l^{-2s} mu(Q_1)^2 mu(Q_2) gives N^2 >= c kappa m^{-2d} A(Q)^2. So the bound is linear in N, as it must be by homogeneity (S_mu scales like mu).
- Iteration: A(Q_{k+1}) >= (3/4) 4 A(Q_k), kappa_k^{-1/2} = 2^{k+1}, product of (1-4^{-i-1}) >= 2/3. The cubes shrink to a point x_0, and mu({x_0}) is the limit of the measures of closed balls (mu is locally finite). Correct. The argument works for every s > 0.

## 2. Symmetrization and truncations ((1.2), Section 3)

- **(1.2).** On {p,q > delta} the integrand is bounded and nu is finite: absolute convergence. The set U_delta is symmetric. The part r <= delta: for p > 2 delta use q >= p/2, for p <= 2 delta the trivial bound; both give C Lambda^2 nu(R^d). Correct for all forms with |F| <= (pq)^{-s}.
- **Do the truncations match?** Yes. For s < 1 the form of Lemma 3.1 is taken with phi = indicator of (delta,infty), that is, on the same set {p,q > delta} as |T_{K,delta} nu|^2. For s = 1 a smooth cut-off is used, which changes R_delta nu and T_{K,delta} nu by at most C Lambda pointwise.
- **Lemma 3.1.** int J(w) e^{i tau w} dw = sigma^(tau) m(tau), m(tau) = int_0^infty v^{s-i tau} phi(v) dv. J is in L^1 and L^infty. For t < delta/c_phi J = 0; for t between delta/c_phi and delta |J| <= C Lambda; for t > delta J = -R_t nu + O(Lambda (delta/t)^{s+1}). Correct. The nonnegativity holds because the double integral is int eps^{-1} g_1(tau/eps)|sigma^|^2.
- **Is the lower bound true for every admissible profile?** Yes. m is continuous (phi is bounded with bounded support, s > 0) and m(0) >= 1/(s+1) > 0. So |m| >= m(0)/2 on an interval |tau| <= eps_0(s,phi). Zeros of m at larger frequencies do not matter, because only |tau| <= eps_0 is used. No smoothness or monotonicity of phi is needed.

## 3. The case 0 < s < 1 (Section 4)

- **Lemma 4.1** (Prat): checked in all cases, also for degenerate triangles. The constant is right (at the midpoint configuration the sum is 2^s(2-2^s)L^{-2s}).
- **Lemma 4.2.** Two terms at the short side: alpha^{-s} |G(w-u)-G(w-v)| <= C(alpha/L)^{1-s}L^{-2s}, because the segment stays at distance >= L/2 from 0 and |grad G| <= C|X|^{-s-1}. Third term >= L^{-2s}/2 (cos gamma >= sqrt(15)/4 for alpha <= L/4). For alpha > kappa L continuity in eps. Order of constants: kappa(s), then eps(s,phi). Correct. Numerically the minimum over all triangles is positive for small eps and becomes negative for s = 0.99, eps = 1; so the smallness of eps is really used.
- **Lemma 4.3.** For every odd K with |K| <= |x|^{-s}, |grad K| <= |x|^{-s-1}: oddness gives K(u-v)[K(u-w)-K(v-w)] + K(w-u)K(w-v). Bounded by C L^{-2s} also near degenerate triangles; s <= 1 is used in alpha^{1-s} <= L^{1-s}. Correct.
- So |Sym[K(x-y)K(x-z)]| <= C Sym F_eps for all triples, and Theorem 2 follows by integration.

## 4. The case s = 1 (Sections 5–11)

**Section 5.** (5.0)–(5.3) verified by hand and numerically. The logarithms cancel in pairs, each scalar product occurs twice. (5.4) correct, also for lambda c. In Proposition 5.1 the passage lambda -> 1 is correct (monotone on the right, dominated on the left; the diagonal is a null set because growth excludes atoms). The lower bound: T_n, T_n^i give |A_n|^2 >= m_n|A_0|^2, |A_n|^2 >= d m_{n+1}|A_1|^2; summation over n between tau^2 and 4 tau^2 gives |tau|^{-d}, which is the true order. (5.6): the terms of B are bounded on U_delta; the part r <= delta is C Lambda^2 nu(R^d).

**Section 6.** Lemma 6.1: f_E^(xi) = A_0(xi)E^(-xi); N_1 >= d/2+1 is exactly what the weight (1+|tau|)^{-d} needs; the cancellation int E = 0 is needed for degree 0 only. The condition t_i >= 16 delta matches the support (1/16,16). Lemmas 6.2, 6.3: the summation by parts in 6.3(b) keeps both cancellations and the supports; the decay (1+q)^{-2-b} of G_i is enough for the second step. I checked the cases i < 0 and i >= 0 separately.

**Section 7.** Lemma 7.1: sin of the angle between lines is the norm of the difference of the projections, hence a metric; in case 1 the factor is n_j n_k/(n_i n_{i+1}) <= 6; in case 2 the variation of the density pays. No doubling condition is hidden. Lemma 7.2: sin^2 theta = r^2c^2/4.

**Section 8 (the key step).** Lemma 8.2: the three symbols are W(xi_2,xi_3)Theta, W(xi_3,xi_1)Theta, W(xi_1,xi_2)Theta with W summing to 1 on the plane xi_1+xi_2+xi_3 = 0; Theta is even with Theta(0) = 0, so the singularity of G^ at 0 has degree 2 and G decays like |w|^{-4}; W(0,b) = 0 gives the vanishing integrals. Lemma 8.3: comparison with the collinear triple p, q, p+q, on which the difference is 0 by (iii); all three contributions are O(sin^2 of the largest angle), also when one side is very short. So triples close to a line are paid by the Menger curvature. Proposition 8.1 correct; triples with a side <= delta give sum over t_j >= 64 delta of delta/t_j.

**Section 9.** Step 1 uses the whole family of spherical harmonics of degree n, so that the symmetrized kernel depends on angles only through P_n. Step 2: linear interpolation in cos theta between 1 and -1; the two coefficients e, o do not depend on n because P_n(1) = 1, P_n(-1) = -1, and the error is C n^6 2^{-m} sin^2 theta/t_j. Steps 3–5 correct; the loss m^2 is absorbed by 2^{-m}. The linear term int U_j n_j is the only one that is not quadratic, and it is exactly the quantity of Proposition 8.1.

**Section 10.** |I_2| <= C_2 eps^2 (C_delta + Lambda^2 nu(R^d)) with C_2 independent of eps; C_delta is finite (<= 4 delta^{-2} nu(R^d)^3), so it can be absorbed. Correct.

**Section 11.** Derivatives up to order N_4 in the radius and 2A on the sphere; A depends on d only. Order of the parameters: N_1, N_0, N_2, N_3, N_4, A, M; no circle. So M = M(d). Correct.

## 5. The T1 theorem, condition (i), the random sign argument

- **T1.** mu is not doubling, and the theorem used does not need it. Exactly the form quoted in Section 12 (growth r^n in R^d, testing with int_Q|T_delta 1_Q|^2 dmu <= A mu(Q) for T and T*, no doubling) is stated in X. Tolsa, *Painlevé's problem, analytic capacity and curvature of measures*, European Congress of Mathematics (Stockholm 2004), 459–476, Theorem 4, (a) <=> (c). There it is attributed to Nazarov, Treil and Volberg "although not exactly in the form stated above". (In Tolsa 2004, Remark 4.2, the condition of the 1997 paper is quoted as int_{2Q}|T 1_Q|^2 dmu <= C mu(Q); so the 1997 paper alone is not the right reference.) The step can also be checked directly: by (b) for the cube 2Q and by growth, T_delta 1 satisfies int_Q|T_delta 1 - c_Q|^2 dmu <= C mu(2Q) uniformly in delta, and <T_delta 1_Q, 1_Q> = 0 by antisymmetry; these are the hypotheses of the T(1) theorem of Tolsa, Adv. Math. 164 (2001), 57–116 (arXiv:math/0006039, Theorem 1.3; every real exponent 0 < n <= d). So the step is correct, also for non-integer s.
- **Condition (i)** of the source is: for every odd K in C^infty(R^d minus 0) with |D^alpha K| <= C_alpha|x|^{-s-|alpha|} the operators with |x-y| >= eps are bounded uniformly in eps. This is (c), up to the trivial change from > to >=.
- **Condition (ii)** in the source is written with psi in C^infty([0,infty)). This must be read as C^infty((0,infty)): the kernels of the random sign argument behave like |x|^{s+1} at 0, and for compactly supported mu and psi smooth at 0 the kernel differs from psi(0)x/|x|^{s+1} by O(|x|^{1-s}), so for such mu the literal condition (ii) would only say that the s-Riesz transform is bounded. With the correct reading (ii) => (iii) is right: the norms are uniformly bounded for bounded sets of psi by the Banach–Steinhaus theorem, and the average over the signs gives the square function.
- The audited proofs do not depend on this point: (iii) => (i) is direct, and (ii) => (i) uses only psi = 1.

## 6. Required fixes (wording, credits, references)

- **F1 (s < 1, "without going through (iv)").** The triple integral of L^{-2s} is comparable to the Wolff energy: the integral of max(p,q)^{-2s} over all triples equals 2s times int int_0^infty (nu(B(x,r))/r^s)^2 dr/r dnu, and max(p,q) <= L <= 2max(p,q). So for 0 < s < 1 the proof compares both sides with the density of the Wolff energy; it is at the same time a one-page proof of (iii) => (iv) and (iv) => (i). Section 13 says this; the proposed sheet text does not. The sentence "The energies (iv) ... are not used" must be restricted to s = 1 or completed in this sense.
- **F2 ((ii) => (i) before this work).** That the s-Riesz transform alone implies (i) was known for 0 < s < 1 (Mateu–Prat–Verdera 2005, through the Wolff energy) and for s = 1, d = 2 (Tolsa 2004, through a corona decomposition for measures with finite curvature, not through the Jones energy). The sheet must say this. New for (ii) => (i) is the analytic proof for s = 1.
- **F3 (d >= 3).** The remark "for d >= 3 it follows from known results through the Jones energy" has no source: the comparison of the curvature with the Jones energy (Azzam–Tolsa 2015, Theorem 1.4) and Tolsa's theorem of 2004 are stated for the plane. Write: "for d >= 3 we found no reference".
- **F4 (class (ii)).** Say on the sheet that psi is smooth on (0,infty); see Section 5.
- **F5 (credit).** That the averages of degree 0 with cancellation are controlled by the Cauchy transform is known in the plane: X. Tolsa, Mem. Amer. Math. Soc. 245 (2017), no. 1158, Theorem 1.3 (with sharp balls, by a corona decomposition).
- **F6 (T1 theorem).** Add the two references of Section 5: Tolsa, European Congress of Mathematics 2004, Theorem 4 (exact form, testing on cubes; DOI 10.4171/009-1/28), and Tolsa, Adv. Math. 164 (2001) (proof for every real growth exponent). The second one is used in the same way and for the same class of kernels by Girela-Sarrión (J. Anal. Math. 137 (2019); arXiv:1505.07264, Section 5).
- **F7 (sheet, small).** In the arXiv version the question is in Section 1.4 ("Singular integrals and square functions"), not 1.3. The source truncates at |x-y| >= eps; the difference to |x-y| > delta is trivial.

## 7. Is it an answer, and is it new?

**The question** is posed in Section 1.4 of the arXiv version, after Theorem 1.3, for all s in (0,d): "Proving that (iii) implies (ii) or (ii) implies (i) without going through (iv) appears to be non-trivial."
For s = 1 the chain is (iii) => R^1 bounded => (i); the only intermediate quantity is the symmetrized form of int|R^1 nu|^2. No beta numbers, no approximating curves, no stopping times. This is a fair answer. For s < 1 see F1. For s > 1 nothing is claimed; correct.

**Literature.** Searched: arXiv (square functions, odd kernels, Cauchy transform, Menger curvature, Wolff energy, 2017–2026; papers of Jaye, Tolsa, Girela-Sarrión, Dąbrowski, Villa, Chousionis, Prat), Crossref, Zenodo, web, and the 8 works listed as citing [JNT18] in Semantic Scholar (the newest is arXiv:2612.21895 of 14 December 2026; in the texts available on arXiv I looked at every place where [JNT18] is cited). None contains a direct proof or mentions progress on the question. Compared in detail:
- Tolsa, Publ. Mat. 48 (2004): corona decomposition. J. Verdera's simple argument mentioned there covers homogeneous kernels only (their symmetrization vanishes on collinear triples).
- Mateu–Prat–Verdera 2005 and Prat 2004: Lemma 4.1 and the Wolff energy for s < 1. Chousionis–Prat–Tolsa (IMRN 2016, arXiv:1410.5272): scalar density square function and Riesz transform for s < 1, through the Wolff energy.
- Chunaev–Mateu–Tolsa (Math. Z. 2020), Chousionis–Mateu–Prat–Tolsa: symmetrization for special homogeneous kernels.
- Girela-Sarrión 2019, Azzam–Tolsa 2015, [JNT18]: energies, corona decompositions, compactness.

**Novelty verdict.** The equivalences are known. New as far as I can tell: the direct proof of (iii) => (i) for 0 < s <= 1; the proof of Theorem 3 without a corona decomposition, for general odd kernels; the positive form B with vertex sum c^2 and its expansion for all d; the null form of Section 8. Theorem 3 as a statement is Tolsa's for d = 2; for d >= 3 I found no reference.

## 8. Numerical checks (`code_audit_A/`, one process)

1. `check_s_less_1.py`: minimum of Sym F_eps over 8*10^5 triangles, also with sides 10^{-9}, for s = 0.05,...,0.99 and eps = 0,...,1; bounded symmetrization for random odd kernels.
2. `check_form_s1.py`: (5.0)–(5.3); the expansion (5.5) for random measures in R^2, R^3 (agreement to 10 digits, all terms >= 0); the weights stay above w_0, w_1 for d = 2, 3, 4 and tau from 0.01 to 100.
3. `check_null_form.py`: G computed by FFT for three functions eta: symmetry, vanishing integrals, identity (iii), decay; Lemma 8.3 for 10^5 triangles, also very thin and with one very short side.
4. `check_prop91.py`: Step 1 as an identity on random point sets; Step 2 with a constant <= 3.1 for m = 4,...,13 and n = 1,...,15; the sums over j for six measures (segments with oscillating densities, Cantor sets, a graph) decay like 2^{-m} and stay bounded.
5. `check_prop81.py`: on the line, for functions with J = 2, 4, 8, 16 active scales, the sum of Proposition 8.1 stays near 0.1, while the same sum with the absolute value inside the integral grows (0.20, 0.24, 0.32, 0.40). So the cancellation that the null form uses is real and necessary.

## 9. Accepted wording for the sheet

> Status line: verified (...) — partial: for 0 < s <= 1 there are direct proofs of (iii) => (i), hence of (iii) => (ii), and of (ii) => (i). Open for 1 < s < d.
>
> **Theorem.** Let d >= 2, 0 < s <= 1, let mu be a non-atomic locally finite measure on R^d, and let S_mu be bounded on L^2(mu) with norm N. Then mu(B(x,r)) <= C N r^s, and for every odd K with |D^alpha K(x)| <= |x|^{-s-|alpha|}, |alpha| <= M(d), every cube Q and every delta > 0, int_Q |int_{Q, |x-y|>delta} K(x-y) dmu(y)|^2 dmu(x) <= C N^2 mu(Q), where C depends on d, s, phi. By the T1 theorem for non-doubling measures all these singular integrals are bounded on L^2(mu).
>
> **Theorem (s = 1).** If mu is non-atomic and the one-dimensional Riesz transform is bounded on L^2(mu), then all singular integrals with such kernels are bounded on L^2(mu). For d = 2 this is Tolsa's theorem of 2004; the proof here uses no corona decomposition.
>
> *In which sense the proofs are direct.* For s = 1 they use Plancherel's theorem in log|x-y| and symmetrization over triples; the Jones energy, approximation by lines and corona decompositions do not occur. For s < 1 the symmetrized kernels are compared pointwise with L^{-2s}, L the longest side of the triangle. The triple integral of this function is comparable to the Wolff energy; so for s < 1 the argument also gives a short proof of (iii) => (iv) => (i). That the s-Riesz transform alone implies (i) was known for s < 1 (Mateu–Prat–Verdera) and for s = 1, d = 2 (Tolsa).
>
> *Open:* 1 < s < d.

## 10. Remark of the auditor (optional, not part of the audited claims)

In the plane the weight in (5.5) is w_0 = min(1,tau^2)(1+|tau|)^{-2}, and the Mellin multiplier of nu(B(x,r))/r - nu(B(x,2r))/(2r) is at most C w_0^{1/2}. So Section 5 alone gives, for finite nu with linear growth in the plane,
int int_0^infty |nu(B(x,r))/r - nu(B(x,2r))/(2r)|^2 dr/r dnu(x) <= C(c^2(nu) + Lambda^2 nu(C)).
This is one direction of Tolsa's Theorem 1.3 (Memoirs, 2017), without a corona decomposition.
