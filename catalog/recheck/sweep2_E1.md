Curated by Paata Ivanisvili

# Second literature sweep, batch E1 (N125, N127, N129, N130, N131, N132, N133, N134, N138, N161, N187, N233, N234)

Working time: 21 December 2026, 19:19 PT to the time given at the end of the file. Verdicts are proposals; everything other than NO CHANGE needs a second, independent check before a sheet is changed. Remarks marked **[own]** are derivations made during this sweep. They were not audited.

| Problem | Verdict | One line |
|---|---|---|
| N125 | SOLVED BY COROLLARY, **CONDITIONAL** (needs a second check) | Positive answer if Theorem 1.2 of Novak, arXiv:2203.10746 (2022, "Preliminary version") is correct. The step that is needed is only sketched there, so the problem should stay open for now. |
| N127 | NO CHANGE | Three older papers on "strict 2-associatedness" ask closely related questions; none answers this one. |
| N129 | NO CHANGE of the status; **older source found** | Halász (1983) asks explicitly whether Chebyshev polynomials give the best constant "up to exp(o(n))" for intervals, and proves |f(0)| ≤ 30n²e^{6n√a} max_{[a,a+1]}|f| for 0 < a ≤ 1. Missing from the sheet. A_∞ stays open. |
| N130 | NO CHANGE | Kulikov–Nazarov–Sodin (2023) still quote only the qualitative one-sided theorem. |
| N131 | PARTIAL – NEW RESULT | Abreu–Speckbacher, arXiv:2607.19192, Theorem 1.1: if one of the two sets is an interval, two intervals are exactly the worst case. Two general sets stay open. |
| N132 | NO CHANGE | No uniform bound for unions found; a finite-field obstruction to one natural strategy is recorded (lead L7). |
| N133 | NO CHANGE | |
| N134 | NO CHANGE in the literature; **short complete derivation** for the sheet's test case | The "first open case" of the missing lemma (lacunary head N − 2^j) follows from Jensen's inequality for the difference of two translates, with a factor n in place of Cⁿ. General heads stay open (lead L2). |
| N138 | NO CHANGE | T = 1 is still called open in 2024–2025. |
| N161 | PARTIAL – NEW RESULT BY COROLLARY | The extended fractal uncertainty principle (Jaye–Mitkovski, IMRN 2022) says: if the spectrum is φ-regular with Σφ(n)/n² < ∞, the support cannot have relatively dense gaps. This applies to the sheet's skeletons k_j = W(11/2)^j. |
| N187 | NO CHANGE in the literature; **new partial result proposed** (own proof, Appendix A, unchecked) | Olevskii's absorption lemma reduces the question to an average bound. With it I obtain a positive answer for all frequency sets of spread ≤ KN/|I|, in particular for two clusters of size n at distance ≍ n, the "smallest open test case" of the sheet. *Added 22 December 2026, 00:20 PT:* for a general inner product between C^{-1}‖·‖²_{L²(I)} and C‖·‖²_{L²(3I)} the question is answered positively for ALL frequency sets, and with a weight up to a factor (log log N)⁴; see `targets/flat-orthonormal-bases/constructor_A2.md`, `constructor_A3.md` (audit pending). |
| N233 | PARTIAL – NEW RESULT (minor) | Burstein–Iosevich–Krause, arXiv:2609.12566: Bourgain's selection theorem with failure probability N^{-A}. Upgrades the "fixed confidence level" items. The question stays open. |
| N234 | PARTIAL – **refereed result of 1983 missing from the sheet** | The case of an interval E, credited on the sheet to a 2026 preprint, is Theorem 1 of Halász (1983), with a better constant. He also conjectures the linear exponent for a gap in the middle. General E stays open. |

**Search tools.** arXiv API (95 queries, hit counts below), arXiv "past week" listings of 13 categories on 21 December (math.CA, CV, FA, PR, NT, AP, OA, CO, NA, SP, math-ph, cs.DS, cs.IT: 2606 distinct entries, 90 title hits, none relevant), about 45 web searches (5 links each), Crossref, MathOverflow and Mathematics Stack Exchange through their API (15 queries). zbMATH and one citation index were not available tonight (errors 502 and 429), and Russian servers mostly timed out. The arXiv API returned 0 for several phrases that do occur in titles, so a count 0 below is weak evidence.

---

## N125. Zeros of exponential sums in discs of radius δl

**Translations.** Random matrices: nonvanishing of the Harish-Chandra–Itzykson–Zuber (HCIZ) integral at small coupling, uniformly in the size. Combinatorics: convergence of the generating functions of monotone Hurwitz numbers. Approximation theory: existence of rational (Hermite–Padé type) interpolants of e^z with many free interpolation points. ODE: disconjugacy of constant-coefficient equations in a disc. Mathematical physics: zero-free disc of a one-link lattice gauge integral with external fields.

**Searches.** arXiv API: "Itzykson-Zuber" AND zeros (8); "Harish-Chandra" AND "zero-free" (0); "unitary matrix integrals" AND "zero-free" (0); "matrix integrals" AND "strong coupling" AND complex (2); "spherical integral" AND zeros (5); "rational interpolants" AND "exponential function" (2); "exponential polynomial" AND "number of zeros" (4); "exponential polynomials" AND zeros AND disk (2); disconjugate OR disconjugacy (20); "Gauss-Lucas" AND derivatives (10); "Dunkl" AND kernel AND zeros (1). Web: "stable non-vanishing" HCIZ; Voorhoeve–van der Poorten–Tijdeman local valency; zero-free discs of lattice gauge partition functions uniform in N (only volume-uniform statements for fixed small N, in unrefereed repository deposits). MathOverflow: "Harish-Chandra Itzykson Zuber zeros" (1, irrelevant).

**Papers opened.**
- J. Novak, *Topological Expansion of Oscillatory BGW and HCIZ Integrals at Strong Coupling*, arXiv:2203.10746v1 (21 March 2022; comment field "Preliminary version, comments welcome"; no journal version found). **Theorem 1.2:** "There exists ε ∈ (0, 2/27) such that I_N is nonvanishing on D_N(ε) for all N ∈ ℕ", where I_N(z;A,B) = ∫_{U(N)} exp(zN Tr AUBU^{-1}) dU and D_N(ε) = {|z| ≤ ε, |a_i| ≤ 1, |b_j| ≤ 1}. He calls the statement the "stable non-vanishing hypothesis".
- J. Novak, *On the Complex Asymptotics of the HCIZ and BGW Integrals*, arXiv:2006.04304v1 (8 June 2020), Conjecture 1.1: the same statement as a conjecture. Earlier: I. P. Goulden, M. Guay-Paquet, J. Novak, *Monotone Hurwitz numbers and the HCIZ integral*, Ann. Math. Blaise Pascal 21 (2014) 71–89, DOI 10.5802/ambp.336, arXiv:1107.1015.
- T. Claeys, F. Wielonsky, *On sequences of rational interpolants of the exponential function with unbounded interpolation points*, J. Approx. Theory 171 (2013) 1–32, DOI 10.1016/j.jat.2013.03.007, arXiv:1112.2887. Theorem 1.1: if p_n e^{−z/2}+q_n e^{z/2} (degrees ≤ n) vanishes at 2n+1 points with |z_j| ≤ c n^{1−α}, 0 < α ≤ 1, then for large n it equals a non-zero constant times Π(z−z_j)·(1+O(n^{−α})), locally uniformly. By translation invariance this says: *for two frequencies of multiplicity n+1 each, and n ≥ n_0(c,α), there are at most (order)−1 zeros in every disc of radius c n^{1−α}/2.* The authors *conjecture* the same for |z_j| ≤ cn with small c (after Remark 1.3). So the two-cluster case of the l = 1 question at the critical radius εn was rediscovered in approximation theory and left open there; the subcritical case is a theorem that the sheet does not mention.
- A. Guionnet, M. Maïda, *A Fourier view on the R-transform and related asymptotics of spherical integrals*, J. Funct. Anal. 222 (2005) 435–490, DOI 10.1016/j.jfa.2004.09.015, arXiv:math/0406121, Theorem 1.4: for one non-zero complex eigenvalue θ, |θ| ≤ r, and real spectrum of the other matrix (orthogonal group), (1/N) log I_N converges; in particular I_N ≠ 0 for large N. This is an asymptotic, real-frequency relative of the sheet's item (iii) (a zero of order n−1) and is not cited in the project. B. Collins, P. Śniady, *New scaling of Itzykson–Zuber integrals*, Ann. Inst. H. Poincaré Probab. Statist. 43 (2007) 139–146, DOI 10.1016/j.anihpb.2005.12.003, arXiv:math/0505664: rank o(N), but the convergence is for real parameters only.
- R. Tijdeman, *On the number of zeros of general exponential polynomials*, Indag. Math. 33 (1971) 1–7, DOI 10.1016/S1385-7258(71)80003-3 (already on the sheet), and W. K. Hayman, Pacific J. Math. 44 (1973) 117–137.

**Derivation (complete, given Theorem 1.2).** Let ε be as in Theorem 1.2.
1. By the project's Theorem E (Harish-Chandra formula), some p ∈ 𝓔_n, p ≠ 0, with distinct frequencies λ_k vanishes on a multiset x_1,…,x_n iff E exp(iΣ x_j d_j) = 0, d_j = (UΛU*)_{jj}. Translating the disc multiplies this expectation by exp(−i z_0 Tr Λ) ≠ 0, so we may take the centre z_0 = 0. If |x_j| ≤ r, then E exp(iΣ x_j d_j) = I_n(ir/n; diag(x)/r, diag(λ)).
2. So for r ≤ εn no p ∈ 𝓔_n has n zeros in a closed disc of radius r: N_p ≤ n−1. (If p has fewer than n frequencies, add frequencies.)
3. For r > εn use Tijdeman's bound N_p ≤ 3(n−1) + 4r ≤ (n−1) + (4+2/ε) r.
4. Hence N_p(D(z_0,r)) ≤ (n−1) + (4+2/ε) r for all n, p, z_0, r, and Problem 1 has a positive answer with every δ < ε/(2+4ε).

*Scale check.* The order εn is right: Σ_k e^{iω^k z} (n-th roots of unity) has n zeros at distance about n/e from 0, and the source's own remark (δ ≤ π/2) agrees with Novak's remark that zeros occur for |z| ≤ π.

**Why only conditional.** The proof of Theorem 1.2 is reduced (Theorem 4.8) to the bounds (ξ^d/d!)‖Φ^d_{N,k}‖ ≤ R_k N^{-2k} for all 1 ≤ d ≤ tN². Theorem 4.9 proves them for d ≤ N. For N < d ≤ tN² the text (§4.7) describes a "Plancherel mechanism", carries it out only for d = N+1 without external fields, and states the general case without proof. I tried to close it: termwise estimates lose a factor up to e^{CξN²}, while the diagrams with more than N columns have Plancherel weight only e^{−cN}; so the sketch does not obviously extend. In arXiv:2502.14056 (2025) the same author announces a paper on the kernel asymptotics as "in preparation" and does not cite the 2022 preprint for this statement. On the other side, two later papers quote the theorem as established (B. Collins, arXiv:2207.08418; B. Collins, C. McSwiggen, arXiv:2112.13908), and I found no objection to it.

**What is unconditional.** Beyond the sheet only the two-cluster statement of Claeys and Wielonsky (radius n^{1−α}, large n). The two regimes match: Novak's proved range d ≤ N corresponds to discs of radius ≲ √n, the sketched range to √n ≪ r ≤ εn.

**Verdict.** SOLVED BY COROLLARY, CONDITIONAL on arXiv:2203.10746, Theorem 1.2. *Proposal for the sheet:* record the equivalence with the stable non-vanishing hypothesis (only the direction above is needed), keep the status "partially solved", and ask an expert or a constructor to examine §4.7.

## N127. Λ(p)-sets versus uniform log-integrability

**Translations.** Harmonic analysis on groups: strict 2-associatedness, uniformizable Λ(2)-sets, sets of type V. Probability: small-ball estimates for random and lacunary trigonometric sums. Banach spaces: Λ(p)-spaces, uniform integrability of |f|² on the unit sphere. Control: observability with lacunary spectrum.

**Searches.** arXiv API: "strictly 2-associated" (0); "2-associated" AND Fourier (13, irrelevant); "Lambda(p)-sets" (2); "Lambda(p)" AND random (4); "Lambda(p)" AND sets AND "small ball" (0); "small ball" AND "trigonometric polynomials" (6); "log-integrability" AND Fourier (1); "Sidon sets" AND "positive measure" (0); "Zygmund" AND lacunary AND "positive measure" (0). Web: strict 2-associatedness, Miheev, Fournier, Hare. MathOverflow: "Lambda(p) sets positive measure" (8, none relevant), "lacunary Fourier series set of positive measure" (0).

**Papers opened.**
- K. E. Hare, *Strict-2-associatedness for thin sets*, Colloq. Math. 56 (1988) 367–381, DOI 10.4064/cm-56-2-367-381 (read in full). Λ is strictly 2-associated with S if ‖f‖_2 ≤ C(S,Λ)‖f 1_S‖_2 for all f with spectrum in Λ. The constants come from a trigonometric approximation of 1_S, so they depend on S and not only on |S|. A web summary that claimed the opposite was wrong. Open problem P 1361 there (is a set that is strictly 2-associated with all sets of positive measure a uniformizable Λ(2)-set?) is a neighbour of direction (ii).
- J. J. F. Fournier, *Uniformizable Λ(2) sets and uniform integrability*, Colloq. Math. 51 (1987) 119–129, DOI 10.4064/cm-51-1-119-129. In Hare's quotation Fournier shows: Λ(2) iff strictly 2-associated with all sets of sufficiently large measure. This partly anticipates the project's item (2) ("(c)_p implies Λ(2)"); the project mentions both papers in its target notes but the sheet does not.
- A. Sartori, Comm. Math. Phys. 402 (2023) 1513–1549 and Saucedo–Tikhonov, arXiv:2603.21950: as in the first sweep (the hypothesis on differences is still needed).
- F. Nazarov, A. Nishry, M. Sodin, arXiv:1301.0529: exp(C log⁶(2/μ(E))) for Rademacher series only.

**Verdict.** NO CHANGE.

## N129. Sharp constant in Turán's lemma

**Translations.** Approximation theory: Remez and Bernstein–Walsh inequalities for shift-invariant spaces. Signal processing: extrapolation of sparse Fourier sums, superoscillation. Number theory: Turán's power sums, transcendence (interpolation determinants). Numerical analysis: conditioning of nonharmonic Fourier matrices.

**Searches.** arXiv API: "exponential sums" AND Remez (0); "exponential polynomials" AND extrapolation (0); "Turan" AND "exponential sum" AND inequality (1); all:"Turan-Nazarov" (1); "sums of exponentials" AND inequality (11); "exponential sums" AND interval AND "sup norm" AND frequencies (0). MathOverflow: "Turan lemma exponential sums constant" (0), "estimates of exponential polynomials" (question 28098, one answer, only Nazarov's constant), "Remez inequality exponential sums" (0).

**Papers opened.**
- **G. Halász, *On the first and second main theorem in Turán's theory of power sums*, in: Studies in Pure Mathematics. To the Memory of Paul Turán (P. Erdős et al., eds.), Birkhäuser, 1983, 259–269, DOI 10.1007/978-3-0348-5438-2_24.** I could open the first two pages (publisher's preview). For f(x) = Σ_{j≤n}b_je^{λ_jx}, b_j ∈ ℂ, Re λ_j ≥ 0 (so real frequencies are included) he recalls Turán's |f(0)| ≤ (2e(a+1))ⁿ max_{a≤x≤a+1}|f| and writes: "For some of these applications it would be important to have the accurate constant factor up to exp(o(n)) in this and related results." *Theorem 1:* "|f(0)| ≤ 30n²e^{6n√a} max_{a≤x≤a+1}|f(x)| for Re λ_j ≥ 0, 0 < a ≤ 1. The dependence on a is sharp as the above Tchebycheff polynomials show. It would be interesting to see whether they also furnish the best possible constant in place of our 6." In the notation of the sheet: M_n(1+a) ≤ 30n²e^{6n√a}, where polynomials give e^{2n√a}. So the question of N129 (is the polynomial rate the true one?) was asked in print nine years before the source, for ratios near 1. The bound is better than Turán–Makai–de Bruijn for a < 0.05 and better than Zhang's ρ^{4n} ≈ e^{8n√a}. It does not decide A_∞. Section 19.4 of P. Turán, *On a New Method of Analysis and its Applications*, Wiley, 1984, quotes a related bound of Halász; the book was not available to me and should be checked for more (sections 38–57 were written by Halász and Pintz).
- G. Kós, *Two Turán type inequalities*, Acta Math. Hungar. 119 (2008) 219–226, DOI 10.1007/s10474-007-6176-5 (as quoted by Erdélyi): |f(0)| ≤ 2n‖f‖_{L²[0,1]} for Re λ_j ≥ 0; the constant a = 0 of the same circle of ideas.
- A. A. Balkema, R. Tijdeman, *Some estimates in the theory of exponential sums*, Acta Math. Acad. Sci. Hungar. 24 (1973) 115–133, DOI 10.1007/BF01894619. For discs: |E|_{γR} ≤ ((γⁿ−1)/(γ−1)) e^{RM(γ+1)} |E|_R (as quoted in Waldschmidt's lectures; the project already uses this paper elsewhere, in `paper/nodal-upper-tail-plane`, but not for N129). It is the disc analogue of the small-spread regime: as RM/n → 0 the growth rate per term is that of polynomials. It says nothing about intervals.
- T. Erdélyi, *Inequalities for exponential sums*, Sb. Math. 208 (2017) 433–464, DOI 10.1070/SM8670, arXiv:1602.02315: Theorem 8.1 (Bernstein inequality |f'(0)| ≤ (λ+2e(n+1))‖f‖_{[−1,1]} for f = Σ_{j≤n} a_je^{iλ_jt}, λ = max|λ_j|) and Remez-type inequalities for real exponents. No Remez constant for imaginary exponents.
- Zhang, arXiv:2607.10501 and Friedland, arXiv:2606.24823: as on the sheet.

**Verdict.** NO CHANGE of the status. *Proposal for the sheet:* add Halász 1983 (statement and the quotation above) to the previous results and correct the history of the question.

## N130. One-sided uncertainty principle for decay in distribution

**Translations.** Probability: characteristic functions with one-sided tail conditions. Complex analysis: Cartwright–Levinson–Beurling theorems, log-integrals, Khinchin–Ostrowski property. PDE: unique continuation for the Schrödinger equation from half-lines. Control: observability from half-lines.

**Searches.** arXiv API: "one-sided" AND "Fourier transform" AND decay AND "half-line" (0); "half-line" AND "uncertainty principle" (3); "Hardy uncertainty principle" AND "one-sided" (0); Cramér AND Hardy AND "half-line" (0); "unique continuation" AND "half-line" AND "free Schrodinger" (0). Web: one-sided spectral conditions with exceptional sets; notes on Morgan-type theorems. MathOverflow: "Morgan uncertainty one-sided" (0), "Amrein Berthier" (3: questions 425190, 379932, 32468, all two-sided).

**Papers opened.**
- A. Kulikov, F. Nazarov, M. Sodin, *Fourier uniqueness and non-uniqueness pairs*, arXiv:2306.14013, §1.1: quotes, for one-sided conditions, only Nazarov's theorem on finite measure of both half-supports. This is a recent statement by the author himself and supports the status "open".
- B. Malman, *Spectral clumping for functions decreasing rapidly on a half-line*, arXiv:2310.20188: if ∫_x^∞|f| = O(e^{−c√x}), the set {f̂ ≠ 0} coincides up to a null set with an open set on which log|f̂| is locally integrable. The hypothesis is a tail condition, not a condition on the distribution. By clumping, f̂ cannot be supported on a nowhere dense set, but nothing follows about majorants in distribution.

**Verdict.** NO CHANGE.

## N131. Sharp exponent in the Amrein–Berthier–Nazarov inequality

**Translations.** Signal processing: concentration of band-limited functions on measurable sets (Donoho–Stark). Time-frequency analysis: Faber–Krahn inequalities for localization operators. Spectral theory: smallest angle between two projections. Isoperimetry: rearrangement inequalities for sinc kernels.

**Searches.** arXiv API: "Donoho-Stark" (52); Donoho AND Stark AND uncertainty AND optimal (2); "time-frequency" AND "Faber-Krahn" (2); "annihilating pairs" (22); "uncertainty principle" AND "finite measure" AND sharp (1); rearrangement AND "uncertainty principle" AND Fourier (1); "time-limited" AND "band-limited" AND "measurable sets" (0). MathOverflow question 425190 ("Constant in Amrein–Berthier uncertainty principle", one answer, only Nazarov's bound).

**Paper found.** L. D. Abreu, M. Speckbacher, *Optimal concentration in the Paley-Wiener space*, arXiv:2607.19192v1 (21 July 2026; unrefereed; first line "Preliminar version"; AI assistance disclosed; both authors are established). **Theorem 1.1:** let Ω be a bounded interval, E measurable with |E| < ∞ and I an interval with |I| = |E|; then ‖P_Ω M_E‖ ≤ ‖P_Ω M_I‖ (Conjecture 1 of Donoho and Stark, 1989). Theorem 2.1 is the analogue for polynomials on the circle. I read the proof in full (Fejér–Riesz factorization, concavity, saturation of the zeros, negative second variation under translation of blocks, passage to the line) and found no gap; this was a reading, not a line audit. Used as established by D. Zelent, arXiv:2610.01299, and by Garrido–Persico–Zelent, arXiv:2609.02541.

**Match check.** C(E,Σ) = 1/(1−‖P_ΣP_E‖). So if one of the sets is an interval, C(E,Σ) ≤ C(I,J) with |I| = |E|, |J| = |Σ| (use f ↦ f̂ when E is the interval). This answers the sheet's question "are two intervals the worst case?" exactly in the one-interval case and improves the project's bound (2π/η+3/2)e^{(π+η)|E||Σ|} to the exact extremal value. The project's paper `abn-constant` already cites it (Remark rem:AS); the sheet and the first sweep do not.

**What remains open.** Two general sets, that is, the value of κ* itself.

**Verdict.** PARTIAL – NEW RESULT (preprint by established researchers).

## N132. Quantitative Zygmund theorem for a union of two Zygmund spectra

**Translations.** Strict 2-associatedness (see N127); additive combinatorics: sums and differences of two Sidon sets, bilinear exponential sums; operator theory: number of large singular values of compressions P_{Λ₂}1_E P_{Λ₁}; Logvinenko–Sereda theorems for lacunary spectra; control of systems with two interlaced lacunary branches.

**Searches.** arXiv API: "sparse spectrum" AND "trigonometric polynomials" (0); "trigonometric polynomials" AND spectrum AND "set of positive measure" (0); lacunary AND Remez (0); lacunary AND spectral AND observability (0); "Riesz products" AND "positive measure" (0); parallelepipeds AND Fourier AND spectrum (1). Web: unions of Sidon sets and uniqueness on small sets.

**Papers opened.** Hare 1988 and Fournier 1987 (N127): Miheev's theorem covers unions qualitatively, constants depend on S. M. Saucedo, S. Tikhonov, *A Logvinenko–Sereda theorem for lacunary spectra*, arXiv:2603.21950: uses Nazarov's theorem as a black box under a strong Zygmund condition; nothing on unions.

**Remark [own].** A finite-field model shows that the project's criterion (number of singular values of the cross compression above m−δ) cannot be proved by counting arguments that ignore torsion-freeness; see lead L7.

**Verdict.** NO CHANGE.

## N133. Optimal exponent in the quantitative Zygmund theorem

Vocabularies, searches and papers as in N127 and N132; in addition "Mandelbrojt" and "uniqueness" AND lacunary AND "positive measure" (0). Kovrijkine, arXiv:math/0212129, only summarises Nazarov's bound. No paper improves β* ≤ 2 or the lower bound 1.

**Verdict.** NO CHANGE.

## N134. Semi-one-sided uniqueness without the logarithm

**Translations.** Prediction theory of stationary processes: prediction of X_N from the future together with n extra past values, for a spectral density with two values. Representation of functions by trigonometric series: how many negative frequencies must be added to ℤ₊ (Menshov spectra). Complex analysis: Turán lemma for H²-functions with a sparse initial segment. Operator theory: sections of analytic Toeplitz operators.

**Searches.** arXiv API: "Hardy space" AND "small on a set" AND coefficient (0); "half-line" AND "uncertainty principle" (3); "Amrein-Berthier" AND "half-line" (0). Web: prediction with missing or added observations; H² functions with finitely many negative frequencies; one-sided decay notes (a lecture page of 2020 refers only to Nazarov's paper); Y. Tang's thesis on uncertainty principles (2024): nothing one-sided. Papers as in N130.

**Papers opened.**
- T. Nakazi, *Two problems in prediction theory*, Studia Math. 78 (1984) 7–14, DOI 10.4064/sm-78-1-7-14; M. Pourahmadi, A. Inoue, Y. Kasahara, *A prediction problem in L²(w)*, Proc. AMS 135 (2007) 1233–1239, DOI 10.1090/S0002-9939-06-08575-3; Y. Kasahara, M. Pourahmadi, A. Inoue, Statist. Probab. Lett. 79 (2009) 1637–1646, DOI 10.1016/j.spl.2009.04.005. With w = 1_F + ρ²1_{𝕋∖F}, the extremal |ĥ(N)| of the sheet's missing lemma is, up to a factor √2, ρ divided by the prediction error σ(w; S), S = {k > N} ∪ head. For a head that is a full block N−1,…,N−n Nakazi's formula is *exact*: σ^{−2} = Σ_{k≤n}|α_k|², α_k = Taylor coefficients of the outer function with |1/D|² = 1/w. So the block case of the sheet is classical in substance. Duality σ²(w;S)σ²(1/w;S^c) = 1 turns the general case into prediction with n missing values at arbitrary places. No bound for arbitrary places was found there.
- G. Kozma, A. Olevskii, *Perturbing PLA*, J. Anal. Math. 121 (2013) 279–298, DOI 10.1007/s11854-013-0036-8, arXiv:1202.5538. Theorem 2: if q(k+1)/q(k) → ∞, then ℤ₊ ∪ {−q(k)} is not a Menshov spectrum; suitable sequences with q(k+1)/q(k) → 1 are. This is a qualitative relative of the missing lemma with the same critical range (bounded ratios).

**Result of this sweep [own, complete proof].** The missing lemma (sheet, item (4)) asks for |ĥ(N)| ≤ Cⁿρ^ϑ when h ∈ H², ‖h‖ ≤ 1, ∫_F|h|² ≤ ρ², and at most n of the coefficients below N are non-zero. The sheet and the paper (Remark "the lacunary test case") name the head {N−2^j} as the first open case.

*Proposition.* Let h be as above, β = |𝕋∖F| < 1/2, and let the head be contained in {N−k_1,…,N−k_n}, k_1 < … < k_n. Assume the gcd condition (G): for every j < n, gcd(k_{j+1},…,k_n) does not divide k_j. (This holds if k_1 | k_2 | … | k_n, and whenever the 2-adic valuations of the k_j are strictly increasing.) Then |ĥ(N)| ≤ √2 (3nρ^{1−2β})^{1−β}.

*Proof.* Put f = z^{−N}h on 𝕋 = ℝ/ℤ, c_0 = ĥ(N), a_j = ĥ(N−k_j), so f(x) = c_0 + Σ_j a_j e(−k_jx) + Σ_{m≥1}c_m e(mx). Fix j < n, D = gcd(k_{j+1},…,k_n), k_j/D = p/q in lowest terms, q ≥ 2. The multiples of p/q modulo 1 are all multiples of 1/q, so there is t ∈ (1/D)ℤ with k_jt ≡ ⌊q/2⌋/q ∈ [1/3,1/2] mod 1, while k_it ∈ ℤ for i > j. In f_t(x) = f(x+t)−f(x) the constant term and the terms with i > j vanish. So g = e(k_jx)f_t ∈ H², g(0) = a_j(e(−k_jt)−1), |g(0)| ≥ √3|a_j|. Moreover ‖g‖ ≤ 2 and ‖g‖ ≤ 2ρ in L² of F∩(F−t), a set of measure ≥ 1−2β. Jensen's inequality log|g(0)| ≤ ∫log|g| gives |a_j| ≤ (2√2/√3)ρ^{1−2β}. For j = n the function e(k_nx)f ∈ H² gives |a_n| ≤ √2ρ^{1−β} directly. Now f − Σa_je(−k_jx) ∈ H² has value c_0 at 0, norm ≤ 1, and L²(F)-norm ≤ ρ+1.64nρ^{1−2β} ≤ 3nρ^{1−2β}. Jensen again. ∎

*Second statement.* If some integer m < 1/β divides none of the distances N−k (k in the head), then |ĥ(N)| ≤ √2ρ^{1−mβ}: average h over the shifts by multiples of 1/m (with the phases that fix z^N); this keeps only the frequencies ≡ N mod m. For {N−2^j} take m = 3.

*Use.* In the reduction (Lemma "Random periodization" of the paper) take ε = δ/(2a) instead of 1/(4a). Then |F| ≥ 1−δ at the price n ↦ O(n/δ). So |F| ≥ 3/4 is no loss for the application, and such heads are not an obstruction. A numerical check (Gram matrices, 1024 points, random F, n ≤ 8) agrees with the bound and shows no growth in n.

**Verdict.** NO CHANGE in the literature; the derivation above should be checked and passed to the constructors.

## N138. Littlewood-type L¹ inequality at the critical length

**Translations.** Hardy's inequality for nonharmonic series; control of vibrating strings at the critical time; Dirichlet polynomials (λ_j = log j); almost periodic functions.

**Searches.** arXiv API: "Ingham" AND "L^1" (1); "nonharmonic" AND Hardy AND inequality (0); "1-separated" AND exponential (7); "Littlewood conjecture" AND "L1" (0); "Hardy-Littlewood inequality" AND "non-harmonic" (0). MathOverflow: question 136717 only quotes Nazarov for intervals longer than 1; "exponential sums real frequencies L1 norm" (0).

**Papers opened.** P. Jaming, C. Saba, arXiv:2311.17714, §5, Question 2; P. Jaming, K. Kellay, C. Saba, Y. Wang, J. Fourier Anal. Appl. 31 (2025), DOI 10.1007/s00041-025-10156-9, arXiv:2409.07093 ("an open question"). Both already on the sheet.

**Verdict.** NO CHANGE.

## N161. Spectrum of uniform density zero

**Translations.** Quantum chaos: fractal uncertainty principle (porous and regular sets). Sampling theory: universal completeness of exponentials, uniqueness sets for unbounded supports of small measure. Harmonic analysis on groups: thin spectra and supports. Ergodic theory and number theory: Berend-type density of {β k_j}.

**Searches.** arXiv API: spectrum AND "finite measure" AND support AND "density zero" (1, the source); "completeness of exponentials" AND measure (8); "universal sampling" AND unbounded (1); "sparse spectrum" AND support (4); "indicator function" AND spectrum AND gap (1); "supported on a set of finite measure" (2); "exponentials" AND complete AND "unbounded sets" (1); "thin spectrum" AND Fourier (0). Web: fractal uncertainty principle for sets of finite measure; Aleksandrov, sparse spectrum.

**Papers opened.**
- B. Jaye, M. Mitkovski, *Quantitative Uniqueness Properties for L² Functions with Fast Decaying, or Sparsely Supported, Fourier Transform*, IMRN 2022, no. 16, 12148–12179, DOI 10.1093/imrn/rnab075, arXiv:1808.02149 (read in full). A set Q is φ-regular if for all N > 1, t ∈ ℝ and 1 ≤ ℓ ≤ N the set Q∩[t−N,t+N] is covered by φ(N/ℓ) intervals of length ℓ. **Theorem 1.8:** if Σφ(n)/n² < ∞, Q is φ-regular and E is a γ-dense collection of *intervals* (E = ∪J_n, J_n∩[n,n+1] ≠ ∅, |J_n| ≥ γ), then ‖f‖_2 ≤ C‖f‖_{L²(E)} for all f with supp f̂ ⊂ Q. Theorem 1.6 is the same for "W-sparse" Q, which may be denser. This extends J. Bourgain, S. Dyatlov, *Spectral gaps without the pressure condition*, Ann. of Math. 187 (2018) 825–867, arXiv:1612.09040.
- S. Bertolini, E. Florit-Simon, L. Liehr, M. A. Taylor, *Universal completeness of exponentials*, arXiv:2609.20805 (17 September 2026; AI assistance disclosed). Theorem 1.1: for α irrational and β rational, 0 < |β| < 1/2, the set {n+β{nα} : n ∈ ℤ} is a uniqueness set for L¹(S) for every S with |S| < 1.
- A. B. Aleksandrov, *On a uniqueness theorem for functions with a sparse spectrum*, Zap. Nauchn. Sem. POMI 247 (1997) 7–14; J. Math. Sci. 101 (2000) 3049–3052, DOI 10.1007/BF02673729 (abstract only): a spectrum Λ ⊂ ℤ that carries a non-zero positive singular measure, and yet every f ∈ L¹ with spectrum in Λ that vanishes on a set of positive measure is 0. This is close in spirit to item (1) of the sheet (singular measures on Riesz skeletons) and should be cited.
- K. E. Hare, *The support of a function with thin spectrum*, Colloq. Math. 67 (1994) 147–154, DOI 10.4064/cm-67-1-147-154: spectra without large parallelepipeds are strictly 2-associated with all open sets.

**Corollary (derivation).** Let F ≠ 0 vanish off S, |S| < ∞, with φ-regular spectrum, Σφ(n)/n² < ∞. *Then for all L, γ > 0 there is an interval of length L that contains no interval of length γ on which F = 0.* Proof: otherwise the zero set contains, after rescaling by L, a γ/L-dense collection of intervals, and Theorem 1.8 gives F = 0 (rescaling keeps φ-regularity up to constants). So S must be "locally dense" somewhere at every scale: the number of components per unit length is unbounded.
*It applies to the sheet's skeletons.* For A_j = A, k_j = Wθ^j, θ > 4A+1 (for instance θ = 11/2), the set Λ+[−W,W] is φ-regular with φ(n) = Cn^δ, δ = log(2A+1)/log θ < 1.
*Limits.* (a) The theorem needs intervals in the complement; the uniform version for measurable thick sets is false (normalized Riesz products Π_{j≤J}(1+cos 2πk_j x) are about 2^{−J}(3/2)^{−J/2} on most of the circle). (b) [own] A negative answer cannot come from a uniform L² inequality: strong annihilation can fail even when D*(Q) = 0 (sums of far-apart Gaussian combs with more and more teeth).
*From universal completeness:* if |S| < 1, the spectrum of an example meets every translate of every set {n+β{nα}}. This does not exclude the skeletons above.

**What remains open.** The question itself, also for the skeletons of item (4).

**Verdict.** PARTIAL – NEW RESULT BY COROLLARY.

## N187. Uniformly bounded orthonormal basis after a change of density

**Translations.** Several complex variables: Rudin's problem, Ryll–Wojtaszczyk polynomials. Orthogonal series: Olevskii's absorption. Sampling theory: Christoffel functions, leverage scores of Fourier-sparse signals. Combinatorial discrepancy: rotating a system of vectors so that all entries are small. Physics: Wannier bases.

**Searches.** arXiv API: "uniformly bounded orthonormal" (11); "orthonormal basis" AND "uniformly bounded" AND polynomials (2); "leverage score" AND Fourier (11); "bounded orthonormal" AND subspace AND "change of density" (0). Web: flat orthonormal bases of subspaces. MathOverflow 156854 (2014) and Mathematics Stack Exchange 5082593 (July 2025) ask for a "flat" orthonormal basis of an arbitrary subspace of ℓ₂ⁿ; both have no answer.

**Papers opened.**
- M. He, P. Wang, F. Zhang, Z. Zhu, *Uniformly bounded real spherical harmonic bases in dimensions three and higher*, arXiv:2611.41316 (30 November 2026). **Lemma 7.2** (absorption, after Olevskii): if an orthonormal basis satisfies (1/D)Σ‖f_j‖_∞² ≤ A², its span has an orthonormal basis with sup norms ≤ (1+2√2)A. **Lemma 7.1:** a random rotation gives Σ‖v_j‖_∞² ≤ C log(n)·sup_x K_R(x,x) for a subspace R. The same absorption lemma: F. Gonçalves, J. P. Ferreira, M. Radziwiłł, arXiv:2610.14160, Lemma 12, and J. Bourgain, arXiv:1506.05694, §3.
- F. Dai, J. Ran, arXiv:2612.12442 (8 December 2026) and P. Wang, F. Zhang, Z. Zhu, arXiv:2610.29946: spheres only. F. Dai, J. Ran, V. N. Temlyakov, arXiv:2611.10402: basis selection for spaces with bounded Christoffel function; sup norms are not bounded there.

**Consequences.** (a) The question of the sheet is *equivalent* to the average form: an admissible w and an L²(w)-orthonormal basis with (1/N)Σ‖u_j‖²_{L^∞(I)} ≤ C. (b) With the Borwein–Erdélyi bound and a Bernstein inequality, Lemma 7.1 gives sup norms ≤ C√log(N+spread) for *every* frequency set. (c) [own] The logarithm disappears for all frequency sets of spread ≤ KN/|I|: Theorem A and Corollary A in Appendix A. This contains the "smallest open test case" of the sheet (two clusters of size n at distance ≍ n). The proof is complete as written but was not checked by anybody else.

**Verdict.** NO CHANGE in the literature; a new partial result is proposed (Appendix A, lead L1). It should have priority for an audit. *Added 22 December 2026:* the follow-up work settles the form with a general inner product for all frequency sets (`targets/flat-orthonormal-bases/constructor_A2.md`, Theorem 5) and the form with a weight up to (log log N)⁴ (`constructor_A3.md`, Theorem 9); both await the audit.

## N233. Random sparse spectra

**Translations.** Probability: Λ(p)-property of random sets, generic chaining. Compressed sensing: restricted isometry on sublevel sets. Signal processing: concentration of random Fourier-sparse signals.

**Searches.** arXiv API: "Lambda(p)" AND random (4); random AND frequencies AND "trigonometric polynomials" AND "small ball" (1); "Fourier-sparse" AND interpolation (6).

**Paper found.** W. Burstein, A. Iosevich, B. Krause, *Bourgain's Λ(p) selection theorem: a greedy proof with polynomial failure bounds*, arXiv:2609.12566v1 (11 September 2026). **Theorem 1.1:** p > 2, φ_1,…,φ_N orthogonal, |φ_i| ≤ 1; a uniformly random S ⊂ [N] with |S| = ⌈N^{2/p}⌉ satisfies ‖Σ_S a_iφ_i‖_p ≤ C_p‖a‖_2 for all a with probability ≥ 1−1/N. **Corollary 1.2:** probability ≥ 1−N^{−A} with C_{p,A}.

**Match check.** The sheet's random set has ⌊n^p⌋ elements, and for q < 2/p it is contained in a random set of ⌈n^{2/q}⌉ elements (monotone coupling). So "A_n is a Λ(q)-set with constant independent of n" holds with probability 1−n^{−A}, not only at a fixed confidence level. Items (v) and (viii) of the sheet, which use Bourgain's theorem only through this property, should then hold with probability 1−O(n^{−A}) (to be checked in the proof of (viii), which also uses other events). The adaptive choice of E is not touched.

**Verdict.** PARTIAL – NEW RESULT (minor; preprint by established researchers). The question stays open.

## N234. Turán's lemma with exponent B(|E|)n

**Translations.** Signal processing: interpolation of Fourier-sparse signals from samples with outliers. Learning theory: condition numbers of Fourier-sparse functions on subsets of the interval. Approximation theory: Remez inequality with small exceptional sets.

**Searches.** arXiv API: "Fourier-sparse" OR "sparse Fourier" AND extrapolation (24); "Fourier sparse" AND outliers (1); "Fourier interpolation" AND sparse AND noise (2); "exponential sums" AND "small measure" (0).

**Paper found.** G. Halász (1983), Theorem 1 (full reference and quotation in the block N129): |f(0)| ≤ 30n²e^{6n√a} max_{a≤x≤a+1}|f(x)| for n-term sums with Re λ_j ≥ 0 and 0 < a ≤ 1.

**Match check.** Let E = (α,α+x) ⊂ I = [0,1], x < 1/3, |P(t_0)| = sup_I|P| with t_0 ∈ E. The longer component J of I∖E has length ≥ (1−x)/2 and distance ≤ x from t_0. After a shift, a reflection (allowed, since the exponents are purely imaginary) and a dilation, Theorem 1 with a ≤ 2x/(1−x) gives sup_I|P| ≤ 30n²exp(6n√(2x/(1−x))) sup_{I∖E}|P|. So for intervals E, and for sets E inside a short interval, the problem has a positive answer with B(x) = 6√(2x/(1−x)) ≈ 8.5√x and ε_n = O(log n). This is the part of the problem that the sheet credits to Zhang (2026, exponent 9√x); it was in the refereed literature 23 years before the web page of the source. Halász also treats the two-sided situation (p. 260): "to estimat[e] |f(0)| by values on both sides, e.g. by max_{a≤|x|≤a+1}|f(x)|. For small a nothing better than Theorem 1 is known whereas √a can probably be replaced by a in this case which, if true, would be sharp." On the circle, for integer frequencies, this is Nazarov's complete Turán lemma (2000). For real frequencies on an interval I found no proof (lead L8).

**Other papers opened.** X. Chen, A. De, *Reconstruction under outliers for Fourier-sparse functions*, arXiv:1907.04274 (random outliers of constant density; adversarial outliers of density O(1/k²)-type only); D. Cai, X. Chen, X. Shao, Y. Wang, arXiv:2608.06385 and arXiv:2609.02977 (energy bounds, no small adversarial sets); T. Erdélyi, Sb. Math. 208 (2017) (real exponents). None gives B(0+) = 0 for general E.

**What remains open.** General measurable E.

**Verdict.** PARTIAL – (old, refereed) RESULT missing from the sheet. The status "partially solved" does not change, but the credit and the date of the interval case do.

---

# Promising leads for the constructors

All of these were found during the sweep; none was checked by a second person.

**L1 (N187), highest priority.**
(a) *Audit Theorem A and Corollary A* (Appendix A): every frequency set with ξ_N−ξ_1 ≤ KN/|I| has a C(K)-good pair with w = 1_{3I}; C(K) = O(log^{5/2}(2+K)).
(b) *Corrected on 22 December 2026, 00:20 PT.* The first version of this lead was wrong. It asked for (γ): in L²(w) the projection of u ∈ H(Ξ∩J) onto the span of the smaller components has norm ≤ (1−c)‖u‖. This fails already for two clusters of equal size n at distance K·2n: in L²(3I) the cosine of the smallest angle is 0.20, 0.35, 0.63, 0.91, 0.999 for n = 4, 8, 16, 32, 64 and K = 4, because polynomials of degree n have local frequencies ~ n/√δ at distance δ from the end points. What is true is *interior recovery*: each component on an inner interval is controlled by the sum on the outer interval, uniformly in the sizes. The right places to cut Ξ come from an obstacle problem (largest subharmonic minorant of a|Im ζ| − Σ log|ζ−ξ|), and the direct sum of the L² inner products of the groups is an admissible inner product. This solves the form of the question with a general inner product: `targets/flat-orthonormal-bases/constructor_A2.md`. Open: the form with a weight without the factor (log log N)⁴ of `constructor_A3.md`; notes in `SKETCH_2.md`.
(c) *Warning: the order matters.* One cannot treat all components as almost orthogonal with an absolute K. Let Ξ consist of 0 and of the points 2^i with multiplicity 2^i/K, i ≤ M. The distance from 1 to the span of the other functions in L²(−1,1) tends to 0 as M/K² → ∞. (A dual function F of exponential type 1 with F(0) = 1 has zeros of order m_i = 2^i/K at 2^i, so |F| ≤ C‖F‖e^{−m_i} on an interval of length ≍ m_i there by Schwarz's lemma; each scale contributes ≍ m_i²/4^i = K^{−2} to ∫log⁻|F|dξ/(1+ξ²), and Harnack's inequality near 0 forces ‖F‖ → ∞.) For a component and the *smaller* components the corresponding sum converges and is O(K^{−2}log K); this concerns recovery in the interior only (see (b)). Related theory: divided differences for clusters of bounded size (S. Avdonin, S. Ivanov, arXiv:math/0103160; C. Baiocchi, V. Komornik, P. Loreti) and unbounded multiplicities in the Fock space (A. Borichev, A. Hartmann, K. Kellay, X. Massaneda, Adv. Math. 304 (2017) 1262–1295, arXiv:1508.03932).

**L2 (N134). The missing lemma for general heads.** Let β = |𝕋∖F| be small and L = log(1/ρ).
(a) *Proved in the block:* heads with the gcd condition.
(b) *Sketched:* if k_{j+1}/k_j ≥ CL² for all j, then |ĥ(N)| ≤ Cⁿρ^{1−C'β}; with ratios ≥ L^ε the same with C'/ε in place of C'. Remove a_n, a_{n−1}, … in turn. If |f| ≤ ρ^{1−b_j} after some steps, Jensen's inequality at points z with 1−|z| = 4L/k_j gives |a_j| ≤ ρ^{1−τ_j}, τ_j = minimum over all positions of the Poisson average of b_j. After subtraction and passage to the circle 1−|z| = (k_jk_{j−1})^{−1/2} one has b_{j−1} = P∗max(b_j,τ_j)+O(1/L). The excess mean(b_j)−min(b_j) starts at β, never increases, and drops whenever the truncation raises the mean; this gives Σ_j(τ_j−min b_j) ≤ C'β+O(n/L).
(c) *Next test case:* bounded ratios without divisibility, for instance the head N−⌊θ^j⌋ or a random lacunary head.
(d) A version of (b) for blocks of at most (log L)² dyadic scales, separated by factors ≥ L², would replace log ab by log log ab in Nazarov's theorem: such gaps can be created by removing O(n/log L) head terms with Nazarov's one-term step, at total cost e^{O(n)}, and inside a block the sheet's Euler-operator method costs e^{O(n log log L)}.

**L3 (N125). Stable non-vanishing.** Prove E exp(iΣx_jd_j) ≠ 0 for |x_j| ≤ εn, |λ_k| ≤ 1. Accessible parts: (a) radius c√n in place of 0.26, by a contraction argument for the Schwinger–Dyson equations in words of total length ≤ cn, the a-priori bound E e^{|V|} ≤ e^{C(r+r²)} and a continuity argument in the coupling; (b) if p has a zero of order ≥ n−2 at a, then at most n−1 zeros in D(a,εn): the quotient of two Hermite–Genocchi averages has logarithmic derivative i(λ_1−λ_n)(1+O(ε))/(n−1), hence is injective (Noshiro–Warschawski); the same for order ≥ n−k, k fixed; (c) decide whether §4.7 of arXiv:2203.10746 (range N < d ≤ tN²) can be completed.

**L4 (N131). A reduction to the circle.** κ* ≤ 2 inf_{0<α<1} a(α)/α, where a(α) = limsup_n (1/n) log sup{‖p‖_∞/‖p‖_{L^∞(𝕋∖F)} : |F| ≤ α, p a sum of n characters} (Nazarov's random periodization with |E| scaled to α). For consecutive frequencies a(α) = arccosh sec(πα/2) ~ πα/2. So the sharp small-set constant π/2 in Nazarov's complete Turán lemma, for arbitrary spectra, would give κ* = π; any explicit constant A there gives κ* ≤ 2A.

**L5 (N161).** Decide whether a function with φ-regular spectrum (Σφ(n)/n² < ∞) can vanish off a set of finite measure. By the corollary in the block only supports without relatively dense gaps matter; the answer cannot come from a uniform L² inequality.

**L6 (N233). Two leads.** (a) Rewrite items (v) and (viii) with probability 1−n^{−A} (Burstein–Iosevich–Krause, Corollary 1.2).
(b) *Reduction to a smallest singular value.* Let λ_1,…,λ_n be the random spectrum, n = N^p, x_1,…,x_{2n} independent uniform points of 𝕋, 𝒜 = (e(λ_jx_i))_{i≤2n, j≤n}. Statement **(SB)**: for every δ > 0 there are ε > 0 and events 𝒢_N, depending on the spectrum only, with P(𝒢_N) → 1 and P(𝒢_N, s_min(𝒜) ≤ ε√(2n)) ≤ δⁿ for large N. *(SB) implies a positive answer.* Proof: if ‖P‖_2 = 1 and |{|P| ≤ ε}| ≥ m/2, draw M = ⌈8n/m⌉ random points; with probability ≥ 1/2 at least 2n of them lie in {|P| ≤ ε}, and the corresponding 2n rows form a matrix with s_min ≤ ε√(2n). There are at most (5e/m)^{2n} choices of rows; take δ < (5e/m)^{−2}/2. The events 𝒢_N are necessary, because rare spectra with long progressions have large sublevel sets. This puts the question into the range of the small-ball and inverse Littlewood–Offord methods for random matrices.

**L7 (N132, obstruction).** In 𝔽_p³ let S = {(y,|y|²)}, A_b = {−(te_b,t²|e_b|²)}, A'_b = {(sf_b,s²|f_b|²)} with e_b ⊥ f_b. Then A'_b−A_b = S for ≍ p values of b, and the products of the corresponding characters give one unimodular function σ off a hyperplane. With independent extra characters the two unions have bounded R, sup_{r≠0}|1̂_E(r)| = O(log p/p) for E = {|arg σ| ≤ πm}, and yet the cross compression has ≍ p singular values near sin(πm)/π. The example does not lift to 𝕋. So a proof through the number of large singular values must use that ℤ is torsion-free.

**L8 (N234, N129; Halász 1983).** Prove |f(0)| ≤ n^{C}e^{Cna} max_{a≤|x|≤1}|f(x)| for n-term sums with real frequencies and small a (exponent linear in a instead of √a when the gap lies in the middle). Dual form: for any z_1,…,z_n on the circle find P(z) = 1+Σ_{aK≤|k|≤K}p_kz^k with P(z_j) = 0 and Σ|p_k| ≤ n^{C}e^{Cna}. This is the simplest non-trivial test for general sets E in N234.

---

# Appendix A. Flat orthonormal bases (own proof, unchecked)

**Theorem A.** Let a_y ∈ ℂ^N (y ∈ Y, Y finite), |a_y| ≤ 1, and Σ_y|⟨v,a_y⟩|² ≤ B|v|² for all v, B ≥ 1. Then ℂ^N has an orthonormal basis (v_j) with |⟨v_j,a_y⟩| ≤ C(B)N^{−1/2} for all j and y; C(B) = C log^{5/2}(8B).

**Lemma A1.** Let R be a Hilbert space of dimension r, ã_y ∈ R, |ã_y| ≤ 1, Σ_y|⟨v,ã_y⟩|² ≤ B'|v|², B' ≥ 1, ℒ = log(4B')+1. There is a probability measure on the unit vectors e of R with |⟨e,ã_y⟩|² ≤ Cℒ/r for all y, and E|⟨e,ã_y⟩|² ≥ c/(rℒ³) for all y ∈ Y_1 = {|ã_y| ≥ 1/2}.

*Proof.* Let T = 8+4 log(4B') and 𝒦 = {w ∈ R : |w|² ≤ 2C_1r, |⟨w,ã_y⟩|² ≤ T for all y}. By the minimax theorem (payoff Σ_y p_y|⟨w,ã_y⟩|², bilinear in the law of w and in p) it is enough to find for every probability vector p on Y_1 one w ∈ 𝒦 with Σp_y|⟨w,ã_y⟩|² ≥ c/ℒ³. (Afterwards add ±u, with a fixed u, |u|² = 8C_1r, |⟨u,ã_y⟩|² ≤ CT, and normalize; u exists by Step 3 below for one Gaussian vector on R.)

*Step 1 (levels).* Y^l = {y : 2^{−l−1} < p_y ≤ 2^{−l}}, n_l = #Y^l, ω_l = p(Y^l), A_l = Σ_{y∈Y^l}ã_yã_y*. Then 0 ≤ A_l ≤ B', n_l/4 ≤ tr A_l ≤ n_l, rank A_l ≤ n_l. Eigenvalues ≤ 1/16 contribute at most n_l/16 to the trace. So some dyadic β ∈ [1/16,B'] has a spectral projection E_l = 1_{(β/2,β]}(A_l), d_l = rank E_l, with βd_l ≥ n_l/(Cℒ); clearly βd_l ≤ 2n_l. Sort the levels by β and by l mod g, g = Cℒ, and keep one class 𝓛 with Σ_𝓛ω_l ≥ 1/(Cℒ²). Inside 𝓛 drop all l with d_l < C_3B'Σ_{i∈𝓛,i<l}d_i. For a dropped level ω_l ≤ 2^{−l}n_l ≤ 2^{−l}Cℒβd_l ≤ CC_3ℒB'Σ_{i<l}2^{−(l−i)}ω_i, and l−i ≥ g; so the dropped levels carry at most half of Σ_𝓛ω_l if g ≥ C log(ℒB'). Let l_1 < l_2 < … be the remaining levels, d_i, E_i their data, U_i = ran E_1+…+ran E_i. So dim U_{i−1} ≤ d_i/(C_3B').

*Step 2 (construction).* Find w_i ∈ U_i⊖U_{i−1} successively such that S_i = w_1+…+w_i satisfies |⟨S_i,ã_y⟩|² ≤ T for all y, |w_i|² ≤ C_1d_i, |E_iS_i|² ≥ c_0d_i. Given S = S_{i−1}, let Z = {y : |⟨S,ã_y⟩|² > T/4}. By the Bessel bound #Z ≤ 4B'|S|²/T ≤ 4B'C_1(d_1+…+d_{i−1})/T ≤ d_i/100. Let V' be the orthogonal complement of the projections of ã_y, y ∈ Z, in U_i⊖U_{i−1}, and let w_i be a standard complex Gaussian vector G in V'.

*Step 3 (probabilities).* dim V' ≤ d_i. (i) For y ∈ Z, ⟨G,ã_y⟩ = 0. For the other y let v_y = |P_{V'}ã_y|² ≤ 1; Σv_y ≤ B'd_i. By Šidák's lemma (or the Gaussian correlation inequality) P(|⟨G,ã_y⟩| ≤ √T/2 for all y ∉ Z) ≥ Π(1−e^{−T/(4v_y)}) ≥ exp(−1.2e^{−T/4}Σv_y) ≥ e^{−d_i}. (ii) tr(E_iP_{V'}) ≥ d_i−dim U_{i−1}−#Z ≥ 0.98d_i, so P_{V'}E_iP_{V'} has at least 0.96d_i eigenvalues ≥ 1/2, and by Anderson's inequality P(|E_i(S+G)|² < c_0d_i) ≤ P(|E_iG|² < c_0d_i) ≤ e^{−4d_i} for a small absolute c_0. (iii) P(|G|² > C_1d_i) ≤ e^{−4d_i}. Since e^{−d_i} > 2e^{−4d_i}, a good w_i exists.

*Step 4 (gain).* w = Σw_i ∈ 𝒦, as |w|² ≤ C_1Σd_i ≤ 2C_1r. For i' > i, w_{i'} ⊥ U_i ⊃ ran E_i, so E_iw = E_iS_i and Σ_{y∈Y^{l_i}}|⟨w,ã_y⟩|² = ⟨A_{l_i}w,w⟩ ≥ (β/2)|E_iw|² ≥ (β/2)c_0d_i ≥ c n_{l_i}/ℒ. Hence Σp_y|⟨w,ã_y⟩|² ≥ (c/ℒ)Σω_{l_i} ≥ c/ℒ³. ∎

**Proof of Theorem A.** Choose orthonormal vectors e_1, e_2, … successively. Let R_i = {e_1,…,e_i}^⊥, r_i = N−i, κ_i = max_y|P_{R_i}a_y|², and draw e_{i+1} by Lemma A1 for R_i, ã_y = κ_i^{−1/2}P_{R_i}a_y, B' = B/κ_i. So |⟨e_{i+1},a_y⟩|² ≤ Cκ_iℒ_i/r_i for all y, ℒ_i = log(8B/κ_i).
*Decay of κ.* Let r_0, κ_0, ℒ_0 be the values at some moment and run ⌊r_0/2⌋ steps. Put θ = c_5/ℒ_0³. If κ > (1−θ)κ_0 at the end, then some y has |P_{R_i}a_y|² > (1−θ)κ_0 during the whole phase; for this y each step removes in conditional mean at least cκ_0/(r_0ℒ_0³) and at most Cκ_0ℒ_0/r_0. By Freedman's inequality this has probability ≤ exp(−cr_0/ℒ_0⁴) for a fixed y, and only y with |P_{R}a_y|² ≥ κ_0/2 at the start matter; there are at most 2Br_0/κ_0 of them. So for r_0 ≥ Cℒ_0⁴(ℒ_0+log r_0) some choice gives κ ≤ (1−θ)κ_0 at the end. After s halvings ℒ_{s+1} ≥ ℒ_s+c/ℒ_s³.
*Average bound.* One halving contributes at most Cκ_sℒ_s to Σ_i max_y|⟨e_i,a_y⟩|². As κ_s = 8Be^{−ℒ_s} ≤ 1 and at most C(ℒ+1)³ indices s have ℒ_s ∈ [ℒ,ℒ+1], the sum is ≤ C log⁴(8B). When r_s < Cℒ_s⁴(ℒ_s+log r_s), complete the system by any orthonormal basis of the rest: its contribution is ≤ r_sκ_s ≤ Cℒ_s⁵·8Be^{−ℒ_s} ≤ C log⁵(8B).
*Absorption.* Apply Lemma 7.2 of arXiv:2611.41316 (Olevskii) to the functions y ↦ √N⟨v_j,a_y⟩; the matrix there is real orthogonal, so it also works for complex functions. ∎

**Corollary A.** Let I = [0,1], ξ_1 < … < ξ_N, Λ = ξ_N−ξ_1 ≤ KN, H = span{e^{iξ_jx}}. Then H has an orthonormal basis in L²(3I) with sup_I|u_j| ≤ C(K).
*Proof.* Let d(x) be the distance from x to the ends of 3I and φ_x ∈ H the evaluation functional. (1) The Borwein–Erdélyi inequality on [x−d,x+d] gives |φ_x|² ≤ 3N/(2d(x)). (2) Bernstein: |v'(x)| ≤ C(Λ+N/δ)sup_{[x−δ,x+δ]}|v| for v ∈ H (T. Erdélyi, Sb. Math. 208 (2017), Theorem 8.1, after a modulation). Applied to t ↦ ∫_J v(x+t)g(x)dx, which also belongs to H, it gives ‖v'‖_{L²(J)} ≤ C(Λ+N/δ)‖v‖_{L²(J+[−δ,δ])}. (3) Take a net Y in {d ≥ 1/N} with local spacing c/(Λ+N/d) and a_y = d(y)φ_y/√(2N)·c. Then |a_y| ≤ 1, and by (2) on the dyadic shells d ~ 2^{−j}: Σ_y|⟨v,a_y⟩|² ≤ (C/N)Σ_j4^{−j}(Λ+N2^j)‖v‖²_{L²(shell_j)} ≤ C(1+K)‖v‖². (4) If d|v| is maximal on 3I at x_0 with d(x_0) ≥ 1/N, then by (2) the nearest y ∈ Y has d(y)|v(y)| ≥ ½max d|v|; if d(x_0) < 1/N, then max d|v| ≤ 2‖v‖ by (1). (5) Theorem A gives |⟨u_j,a_y⟩| ≤ CN^{−1/2}, that is d(y)|u_j(y)| ≤ C on Y, and by (4) sup_I|u_j| ≤ C(K), because d ≥ 1 on I. ∎

---

*Link check (21 December, 20:10–21:00 PT):* all arXiv numbers and DOIs above were opened or resolved (HTTP 200, title and authors compared), except Zap. Nauchn. Sem. 247 (page opened, journal version checked through Crossref).
*End of work on the sweep:* 21:11 PT, 21 December 2026. Leads L1(a) and L2(a) are being written up as complete proofs in `targets/flat-orthonormal-bases/` and `targets/semi-one-sided-2/`; where the text there differs from this report, the text there is authoritative.
*Additions of 22 December 2026, 00:20 PT:* status of N187 and correction of lead L1(b).
