Curated by Paata Ivanisvili

# Paper audit 1 of paper/square-function-direct (draft 1)

- **Audited file:** `main.tex`, md5 c1622ab8d073ffb257bb3296e0a6b90c (14 pages). While this report was being finished, `main.tex` was replaced by a merged version (md5 9f276f10134c521d265dbf98b37691e7); it was read too, see Section 8. Final version of this report: 05:53 PT, 22 December 2026.
- **Verdict: ACCEPT WITH FIXES.** 0 FATAL, 0 MAJOR, 10 MINOR.
- Every proof was derived again line by line, also the parts that neither the hostile audit nor the blind reconstruction of the target covers. No gap and no error was found. The fixes concern the title, credits, wording and one trivial hypothesis.
- **Fixes:** `code_audit1/fixes.diff` (md5 6d47cabe84d2c476de4464674661484d, `patch -p1` in the paper folder; 13 replacements, exact old and new texts in `code_audit1/make_fixes.py`). Tested on a copy: applies, three runs of pdflatex without warnings, overfull boxes or undefined references, 14 pages.
- **Optional:** `code_audit1/optional_1.diff` (md5 f8cab74c054c0335c0169b5f6a6bca20), one remark with proof; it needs a second reader (Section 6).
- The report of the other auditor was not opened.

## 1. The question and the scope

Source: arXiv:1612.04754v1, Section 1.4, p. 6. The quotation is verbatim. Conditions (i)-(iv), the hypotheses on phi, "no atoms", the normalization of the beta numbers (mean value over B(x,r) with respect to the restricted measure) and the numbers of the theorems agree with the source. The change of (ii) to the open half-line is explained correctly. The paper answers the question for 0 < s <= 1 and says honestly that for s < 1 the density of the Wolff energy stands between the two forms.
The paper claims more than the sheet N058 at one point only: phi may be any bounded Borel function with bounded support and phi >= 1 on [0,1). This is proved: Lemma 2.2 uses only phi >= 1 on [0,1), Lemma 2.3 only boundedness, bounded support and m(0) > 0.

## 2. The proofs

| Statement | This proof covered by the checks of the target? | What was checked | Result |
|---|---|---|---|
| Lemma 2.1, (2.2) | yes | the triples with r <= delta; absolute convergence | correct |
| Lemma 2.2 (growth, 0 < s < d, S_mu or Riesz kernel) | new form | lower bound on G; (2.3); iteration: D_k >= 2^k D, product of the masses, limit point; N = 0 | complete, correct |
| 2.3 (Theorem 1.3 implies 1.1, 1.2) | new: reduction to finite measures, hypotheses of the T1 theorem | scaling by N; oscillation on Q of the part from outside 2Q for delta <= l(Q)/2 and delta > l(Q)/2; compared with arXiv:math/0006039, Theorem 1.3 (real exponent 0 < n <= d, truncated operators, BMO_rho with rho = 2) and with Theorem 4 (c) => (a) of the survey of 2005 | complete, correct; one hypothesis was not mentioned (M7) |
| Lemma 2.3 | yes | Fourier transform of J; ranges of t; constant depends on eps, b, not on rho | correct |
| Lemmas 3.1-3.3, Theorem 1.3 for s < 1, (1.3) for s < 1 | yes | signs, the case a <= lambda L uniformly in eps <= 1, then choice of eps | correct |
| (4.3), Lemma 4.1, Lemma 4.2 | yes | all identities by hand and numerically (errors below 1e-11) | correct |
| Proposition 4.3 | lower bound simplified | limit lambda -> 1 with majorant; T and T_i; one even and one odd n in [tau^2+1, tau^2+3]; exponent -d-2; (4.7) | complete, correct |
| Lemma 5.1 | yes | w_0, w_1 against N_1 >= d/2+2; the f_a do not depend on eta; N_0 = N_1+2 | correct |
| Lemma 5.2, 5.4, 5.5 | yes | convergence of the double series; normalization in Case 1; factor (1+m)^2 | correct |
| Lemma 5.3 (b), (5.4) | **no** (new decomposition) | alpha^+_i - alpha^+_{i+1}/2 = alpha_i, alpha^+_{-4} = 0, coefficient of rho(2^i v) including i = -5, both vanishing integrals, scales below 16 delta | complete, correct |
| Proposition 6.1 | **no** (new proof) | parity of H and N; both vanishing integrals; cos theta = (q - r gamma)/p; D(1), D(-1), also for q = r; bound of D'' near p = 1/8; smoothness of N_e, N_o up to r = 0 as Lemma 5.3 needs it; base points x of I_1 and z of I_2; sum of I_3 over the scales | complete, correct |
| Proposition 6.2 | Step 2 and m <= 3 changed | antisymmetry (numerically to 12 digits), Psi, e and o, the factors 2^{-2m} and 2^{-m}, N_3 = N_2+2, telescoping | complete, correct |
| Propositions 7.1, 7.2, end of the proof | yes | C^k norms of Gamma_m are O(eps^2 (1+|m|)^2); C_2 does not depend on eps; C_delta finite before the absorption; order N_1, N_0, N_2, N_3, A, M; exponents n^{6-4A}, D_n^{3/2} n^{3-2A} | correct |

**Constants and the truncation.** The number delta enters only through sums of delta/t_j over t_j >= 16 delta or 64 delta (Lemmas 5.3, 5.5, Proposition 6.1), through Lemma 2.1, (4.7) and (7.1). All of them are bounded by absolute multiples of Lambda^2 nu(R^d). C_delta and E_delta are used with the same delta on both sides. No constant hides delta, nu(R^d) or the diameter of the support.

## 3. Issues (all MINOR; exact texts in `make_fixes.py`)

| No. | Place | Issue | New text (essential part) |
|---|---|---|---|
| M1 | title, pdftitle | "measures of dimension at most one" is not correct: growth of order s bounds the dimension of mu from below. For s = 1 Lebesgue measure on a disc satisfies all hypotheses. The number s is the dimension of the kernels | "a direct proof for kernels of dimension at most one" (also in STATUS.md) |
| M2 | abstract | "all singular integrals with odd one-dimensional kernels": the smoothness is missing | "the boundedness of the one-dimensional Riesz transform alone implies (i)" |
| M3 | 1.2, end | for s = 1 the known proof through (iv) needs two derivatives, this one needs M(d); this should be said | "...; the proof of (iv)=>(i) in [GS19] needs only two derivatives of the kernel." |
| M4 | 1.3 | Theorem 1.4 of [AT15] is for measures with compact support and linear growth, and for the integral over all triples | hypotheses added |
| M5 | 1.4, novelty sentence, references | **credit:** for Ahlfors-David regular measures Theorem 1.2 was known in every dimension: Mattila, Melnikov and Verdera (Ann. of Math. 144 (1996), 127-136) with David and David-Semmes; see p. 3 of [JNT18], the introduction of [Tol04] and Theorem 11.2 of the survey arXiv:2112.00540 | two sentences and the reference [MMV96] added; "its statement for general measures if d >= 3" |
| M6 | 1.5 | the integral is one third of the integral of the symmetrization | "it is one third of the integral of the symmetrization over the three points" |
| M7 | 2.3 | the T1 theorem has a condition on the adjoint | "T_{K,delta}1 and T^*_{K,delta}1 = -T_{K,delta}1 belong to BMO" |
| M8 | Lemma 2.3 | for b = 1 the two conditions on the cut-off contradict each other at rho | "b > 1" (used with b = 2 and b = 4) |
| M9 | proof of Proposition 6.1 | the reason why I_1 is bounded by V_j^* twice | "because the restrictions of rho' and H to (0,infinity) are multiples of functions in H" |
| M10 | Section 8 | "we know of no proof ... for any s in (1,d)" depends on the running check of `constructor_A2.md` and `constructor_A3.md` of the target, which claims such proofs for many pairs (s,d) | neutral text: "In this paper we do not treat the implications (iii)=>(ii) and (ii)=>(i) for 1 < s < d", title "The case s > 1". After the check a reference can be added |

## 4. Sources

Opened and compared: [JNT18] (Theorems 1.1-1.3, Lemma 2.4, Sections 1.4, 1.5), [Tol01] (Theorem 1.3), [Tol05] (Theorem 4, author's version), [Tol04] (introduction; the argument of Verdera for homogeneous kernels), [AT15] (Theorem 1.4), [Tol17] (Theorem 1.3), [CPT16] (Theorem 1.1), [MV09a], [MV09b] (Theorem 1.1 of each), [MPV05] (Lemmas 2.1, 4.2: constant 2 - 2^s, sign changes for s > 1), [JN19] (Appendix A), [GS19] (Theorem 1), [CMT20] (introduction). All are quoted correctly, except for M4. [Dav91], [DS91] are quoted as in [JNT18] and [Tol04]. Not opened: [Far99] (that the symmetrization changes its sign for s > 1 is also stated in [MPV05], Section 2.1), [CMPT12], [Mel95], [MeV95], [MP95], [NTV97], [NTV03], [Pra04], [SW71]; no proof depends on them except through the T1 theorem, for which [Tol01] and [Tol05] were read, and the addition theorem, which is standard.
Bibliographic data: all 24 entries were compared with Crossref or zbMATH, also [NTV97], [MeV95], [Pra04], [DS91], for which STATUS.md had no record. All correct.
Eight arXiv queries (22 December 2026) for an earlier direct proof or for Theorem 1.2 in dimension d >= 3: nothing found.

## 5. Numerical checks (evidence only)

`check_identities.py`: Sym B = kappa^2, the closed form and the series of beta, the Fourier transforms (4.4), the bound (4.5), Prat's inequality. `check_section6.py`: vanishing integrals of N_e (1e-11), Proposition 6.1 on 2*10^6 triangles (the quotient by 1 - gamma^2 stays bounded, also near gamma = 1 and gamma = -1), Lemma 5.3 (b), Proposition 6.2, Steps 1 and 2, on 120 weighted points in R^3. In addition the sum in Proposition 6.1 was computed for ten measures on curves whose density and direction oscillate at 3, 6 and 9 scales; its quotient by E_delta is at most 0.2 and decreases with the number of scales.

## 6. Optional remark (not checked by a second reader)

`optional_1.diff`, after Lemma 5.1: in every dimension d >= 2 the boundedness of the one-dimensional Riesz transform implies
int_Q int_0^infty |int_Q t^{-1} eta(|x-y|/t) dmu(y)|^2 dt/t dmu(x) <= C(eta) N^2 mu(Q) for every eta in C_c^infty((1/8,8)) with integral 0. This follows at once from Lemma 5.1 and (4.2). For d = 2 it is one half of [Tol17, Theorem 1.3], with smooth averages instead of balls and without a corona decomposition. The diff was tested with and without `fixes.diff` (15 pages, no warnings).

## 7. House style

Author line, pdfauthor and the acknowledgment sentence are exact; "As far as we know" occurs once; no other names of tools or companies; every reference is cited, every reference label is defined.

## 8. The merged version (`main.tex` md5 9f276f10134c521d265dbf98b37691e7, 15 pages)

This version contains all 13 replacements of `fixes.diff` and further changes. It was compared with the audited file line by line, and every additional change was read:
- 1.1: the hypotheses on phi in the theorem of the source; the remark that the growth condition in (iv) is needed and stands in Theorem 1.2 of the source, not in its Theorem 1.3. Correct.
- 1.2: for s = 1 the kernel with psi = 1 is enough, so (ii) may be read with psi smooth on [0,infinity). Correct.
- 1.4: the theorem of David and Semmes for regular measures; a second proof of Theorem 1.2 for d = 2 through the Jones energy; the case d-1 <= s < d; the square function of densities for regular measures. Correct; arXiv:2402.08615v2 (Corollary 1.4), arXiv:1401.3382 and arXiv:1602.02821 (main results) were opened, the data of the three new references agree with Crossref.
- Abstract: "the proof is short". Correct.
Sections 2-7 differ from the audited version only by M7, M8 and M9. Three runs of pdflatex: no warnings, no overfull boxes. **Verdict for this version: ACCEPT.** `optional_1.diff` applies to it as well (15 pages, no warnings).
