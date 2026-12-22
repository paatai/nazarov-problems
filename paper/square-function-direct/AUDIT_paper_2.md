Curated by Paata Ivanisvili

# Paper audit 2: `paper/square-function-direct` (problem N058)

Paper: *From a square function to singular integrals: a direct proof for measures of dimension at most one*, draft 1, 14 pages.
Audited `main.tex`: md5 c1622ab8d073ffb257bb3296e0a6b90c (the same at the start, 05:20 PT, and at the end). Tuesday 22 December 2026. The report of audit 1 was not opened.

## 1. Verdict

**ACCEPT WITH FIXES.** FATAL: 0. MAJOR: 0. MINOR: 8.

Every step of every proof was derived again by hand. All statements are correct as printed, all proofs are complete, all constants are uniform in the truncation. The fixes concern the title, precision about the source, credits, and three wordings; no theorem, estimate or constant changes.

Files in `code_audit2/`: `fixes.diff` (all 8 fixes; `patch -p1` in the paper folder; the result compiles without warnings and overfull lines, 15 pages), `optional.diff` (a stronger form of Theorem 1.2, to be applied after `fixes.diff`; it needs a second check), three scripts with outputs (evidence only).

## 2. Issues

The exact old and new texts are in `fixes.diff`; every old text occurs exactly once in the file (the title twice, in `\title` and in `pdftitle`).

| No. | Place | Issue | Fix |
|---|---|---|---|
| m1 | title, pdftitle | "measures of dimension at most one". The hypothesis is 0 < s <= 1 for the homogeneity of the kernel. The measures only have growth of order s, so their dimension is at least s and can be larger than 1 (area on a square, s = 1). In the abstract s is the dimension of the kernel. | "a direct proof for **kernels** of dimension at most one" |
| m2 | abstract | "the proof takes one page" does not count 2.1–2.4, which are needed; "all singular integrals with odd one-dimensional kernels" needs smoothness (class K(1,M)). | "the proof is short"; "with **smooth** odd one-dimensional kernels" |
| m3 | 1.1, before the list | The equivalence of (i)–(iv) is a theorem for the smooth non-increasing phi of [JNT18] only. For the general phi of the paper (iii) => (i) is proved here, but (ii) => (iii) is not. The parenthesis "In their paper phi is smooth ..." leaves this open. | put the condition on phi into the sentence; add "(Our results hold for all phi as above.)" |
| m4 | 1.1, after the list | (iv) for integer s contains the growth condition. In [JNT18] it is in Theorem 1.2 and Theorem D, but not in (iv) of Theorem 1.3. It is needed: for an unbounded density on a line the Jones energy is 0. The deviation from the source should be said, like the one for psi. | one sentence |
| m5 | 1.2, after Theorem 1.1 | The paper reads (ii) with psi smooth on (0,oo), the source has [0,oo). A reader will ask whether the question of the source is answered as it is written there. It is: psi = 1 is admitted, and for s <= 1 this single kernel gives (i), by Theorem 1.2 for s = 1 and by the end of Section 3 with Lemma 2.2 and the T1 theorem for s < 1. | two sentences |
| m6 | 1.4, bibliography | Missing credits (all checked in the sources, see Section 6): (a) for Ahlfors–David regular measures the theorem of David and Semmes is the origin of the question, and there Theorem 1.2 is known **for every d** (Mattila–Melnikov–Verdera 1996 with David and David–Semmes; [JNT18, p. 3]). So "for d >= 3 we have found no reference" and "its statement for d >= 3" need the words "general measures". (b) d = 2, s = 1: a second proof through the Jones energy, for kernels with two derivatives, follows from [AT15, Theorem 1.4] and [GS19]. (c) For d-1 <= s < d the Riesz transform alone implies (i), through the energies: Jaye–Nazarov–Reguera–Tolsa 2020 (s > d-1), Dąbrowski–Tolsa 2026, Corollary 1.4 (s = d-1). (d) Chousionis–Garnett–Le–Tolsa 2016: the square function of differences of densities for integers s and regular measures. | new paragraph "Ahlfors–David regular measures", three sentences, four references; "he mentions" becomes "Tolsa mentions" |
| m7 | 2.3 (c) | [Tol01, Theorem 1.3] requires the BMO condition also for the adjoint operator. | add: it is -T_{K,delta}1, because K is odd |
| m8 | 1.5, first paragraph | "one may replace the integrand by its symmetrization": by one third of it (Lemma 2.1). | "by one third of its symmetrization, the sum over the three points" |

**Optional (not part of the fixes).** Theorem 1.2 holds with the norm bound CN, N the norm of the singular integral with the kernel x/|x|^2. Proof: Lemma 2.2 gives growth CN; (1.3) for nu = 1_Q mu gives (b) with CN^2, because int_Q |T_{K,delta}(1_Q mu)|^2 dmu <= N^2 mu(Q) for the Riesz kernel; the proof of (c), including the division of mu by N, uses nothing else. (`optional.diff`)

## 3. The proofs, statement by statement

| Statement | Result of the check |
|---|---|
| (2.1), Lemma 2.1, (2.2) | Correct. The triples with p, q > delta >= r: p <= 2q, so (pq)^{-s} <= 2^s p^{-2s}; integration over z gives Lambda delta^s, over y gives Lambda delta^{-s}. |
| Lemma 2.2 (0 < s < d, both operators) | Correct, complete. (x-y).(x-y_0) >= (3/4)abs(x-y_0)^2; (2.3); D_1 >= (1/2)(A/4)^s D >= 2D; product of the factors 1-4^{-k}/2 positive; B_k in B(a, 5 rho_k/2). The case N = 0 is included. |
| 2.3 (a), (b), (c), Theorem 1.2 from (1.3) | Correct. **Reduction to finite measures (new in the paper):** correct; norms on the measures 1_{Q_0}mu are at most the norm on mu, and the constants of the T1 theorem do not depend on Q_0. BMO condition: both cases delta <= l(Q)/2 and delta > l(Q)/2 verified. [Tol05, Theorem 4, (a) <=> (c)] is exactly testing on cubes. m7. |
| (2.4), Lemma 2.3 | Correct. m(tau) = int v^{s-i tau} phi(v)dv; the ranges c_phi t <= rho, rho/c_phi <= t <= rho, t > rho; the constant depends on eps, b, not on rho. |
| Lemmas 3.1–3.3, proof for s < 1, remark at the end of Section 3 | Correct. Lemma 3.1: -lambda a^s + lambda b^s + c^s cos(gamma) >= c^s(cos(gamma) - (2^s-1)lambda). Lemma 3.2: angle at w has cosine >= 23/24, 1-h <= 0.042; lambda is chosen before eps. Degenerate triangles are included. |
| (4.1)–(4.3) | Correct (also numerically, 10^{-15}). |
| Lemma 4.1 | Correct: closed form, expansion, beta_n = -(cosh^{1-n})''/(n(n-1)), G'' = G - 1/cosh, product formula and lower bound for Theta_n. |
| Lemma 4.2 | Correct, uniform in lambda: cosh t - lambda cos(theta) >= min(1, cosh t - cos(theta)). |
| Proposition 4.3 | Correct. Majorant for lambda -> 1: for fixed x at most C Lambda nu(R^d)/delta. **Lower bound (simplified in the paper):** T and T_i give c_n and d c_{n+1}; an interval of length 2 contains one even and one odd n; weight tau^2 n^{-5/2} n^{-(d-1)/2} ~ abs(tau)^{-d-2}. (4.7): terms of B on U_delta are at most C/delta^2. |
| (5.1), (5.2), Lemma 5.1 | Correct. 2-2N_1 <= -d-2; intervals of radius 1/3 are disjoint since log 2 > 2/3; N_0 = N_1+2 gives a convergent sum. |
| Lemma 5.2 | Correct: 2N_0-N_2 = -3. |
| **Lemma 5.3, decomposition in (b) (rewritten in the paper)** | **Proof complete and correct.** The coefficient of varrho(2^i v) in the sum is -alpha_i + alpha_i^+ - alpha_{i+1}^+/2 = 0 for i >= -4, and for i = -5 it is -alpha_{-4}^+/2 = 0; both integrals of Gamma_i vanish; norms bounded, because i >= -4. (5.3): both ranges of i. |
| Lemmas 5.4, 5.5 | Correct. Case 1: factor m_j m_k/(m_i m_{i+1}) <= 6. Case 2: (5.1). For m >= 2 only pairs with t_{i+1} >= 16 delta occur. |
| (6.1), **Proposition 6.1 (new proof in the paper)** | **Proof complete and correct**, line by line in Section 4. |
| Proposition 6.2 | Correct. Step 1: exchange of x and z, ((y-z).(z-x))/(rq) = (p gamma - q)/r. Step 2: t_j/4 < p < 4t_j, varsigma <= 8*2^{-m} <= 1/2, three derivatives fall on P_n at most (n^6); for all other p the functions Psi, e, o vanish. e and o do not depend on n. Step 3 needs N_3 = N_2+2. Step 4: both integrals of Gamma - eta varrho vanish. Step 5: (1+m)^2 2^{-m}. |
| (7.1), Proposition 7.1 | Correct. C^k norms of Gamma_m <= C(k) eps^2 (1+abs(m))^2, because h'(0) = 0; negative m by symmetry; C_2 does not depend on eps and delta; C_delta is finite, so the absorption is allowed. |
| Proposition 7.2, proof of Theorem 1.3 for s = 1 | Correct. M = N_3+2A; D_n^{3/2} n^{3-2A} with A = d+1 is n^{-d/2-2} up to a constant. |

## 4. Statements that had been checked at most once before

1. **Proposition 6.1.** H is odd, supported in [-8,8], zero on [-1/8,1/8] (int_0^oo eta = 0). N(u,v) = d_u[varrho(u)H(u-v)]: int N du = 0 (compact support in u), int N dv = d_u[varrho(u) int H] = 0 (H odd), N(-u,-v) = N(u,v). For a triangle with the fixed sides q, r at z and gamma = cos of the angle at z: cos(theta) = (q - r gamma)/p. D(1) = N(q,r) (for q = r both sides are 0), D(-1) = N(q,-r). D is C^2 with bounded second derivative: dp/dgamma = -qr/p, and D = 0 for p <= 1/8. So (6.3). N_e has vanishing integrals in both variables on (0,oo), by the symmetry of N. In the integral: I_1 has base point x and is a product of two averages of degree one; I_2 has base point z and Lemma 5.3 applies with u = q/t in [1/2,2], v = r/t in [0,10]; I_3 is bounded by the curvature with 1-gamma^2 = p^2 kappa^2/4, and the sum over the scales 12t_j >= L is geometric. All bounds hold for eta_j that depend on j. **Correct.**
2. **Lemma 5.3 (b)**: see Section 3. **Correct.**
3. **Lemma 2.2** for the Riesz kernel and for s > 1; **reduction to finite measures** in 2.3; **lower bound** in Proposition 4.3 with the weights (1+abs(tau))^{-d-2}; the remark at the end of Section 3: **correct.**

The paper claims nothing beyond the sheet N058, apart from these auxiliary statements.

## 5. Points of special attention

**Uniformity in the truncations.** delta enters only through: Lemma 2.1 (error O(Lambda^2 nu), no delta); Lemma 2.3 with rho = delta or 32 delta and fixed b; the ranges t_i >= 16 delta (Lemmas 5.1, 5.5) and t_j >= 64 delta (5.3, 6.1, 6.2), where all sums over scales with one short side are sums of delta/t_j; (7.1), a shell delta < p < 128 delta. No constant depends on delta or on nu(R^d). The only qualitative use of delta > 0 is the finiteness of C_delta before the absorption and the majorant in 4.3. T_{K,delta} on the left of (1.3) and the Riesz transform on the right have the same delta.

**Symmetrization, 0 < s <= 1.** Lemma 2.1 holds for all s > 0. It is applied to K(x-y)K(x-z), to the Riesz form and to F_eps; in all three cases abs(F) <= (pq)^{-s}. For s = 1 it is not used for B, whose bound is weaker (logarithm); there (4.7) is proved separately, correctly. The condition s <= 1 is used in Lemma 3.3 (factor a^{1-s}), s < 1 in Lemma 3.2.

**The question of the source.** [JNT18, Section 1.4, p. 6 of the arXiv version]: quotation exact. The four conditions agree with Theorem 1.3 there, with the deviations of m3–m5. For s < 1 the reservation in 1.3 (the density of the Wolff energy stands between the two forms) is stated openly in the abstract and in 1.3; with it the claim "We give such proofs for 0 < s <= 1" is fair. For s = 1 there is no reservation of this kind.

**What earlier papers prove.** David–Semmes (1991): equivalence for Ahlfors–David regular measures, through geometry. Mattila–Preiss (1995): the kernels of (ii), principal values and rectifiability. Mattila–Melnikov–Verdera (1996): Theorem 1.2 for regular measures. Tolsa (2004): Theorem 1.2 for d = 2. Mayboroda–Volberg (2009): square function finite almost everywhere, with positive finite upper density, implies integer s and rectifiability; no L^2 implication. Chousionis–Garnett–Le–Tolsa (2016): densities, regular measures. Jaye–Nazarov–Tolsa (2018): the theorem and the question. None of them contains (iii) => (ii) or (ii) => (i) for general measures without a geometric or energy condition. The novelty claims are correct with the restriction in m6.

## 6. Sources opened

arXiv versions of [JNT18] (Sections 1.1–1.6, Lemma 2.4), [AT15] (Theorem 1.4), [MPV05] (Section 2.1: Prat's inequality with 2-2^s for the sum over three permutations; change of signs for 1 < s < n), [JN19] (Appendix A), [GS19] (Theorem 1), [CPT16], [MV09a], [MV09b] (Theorems 1.1), [Tol01] (Section 1: growth exponent 0 < n <= d real, Theorem 1.3), [Tol17] (Theorem 1.3); the texts of [Tol04] (pp. 445–447) and [Tol05] (Theorem 4). For m6: arXiv:1401.3382 (Theorem 1.1), 1602.02821 (Theorem 1.1), 2402.08615 (Corollary 1.4). All numbers and statements quoted in the paper from these works are right. Bibliographic data of all works except [DS91] and [SW71], and of the 4 new ones, compared with a public database: no error found. Not opened: [Dav91], [DS91], [MP95], [Mel95], [MeV95], [NTV97], [NTV03], [Pra04], [SW71], [Far99], the original of Mattila–Melnikov–Verdera (quoted from [JNT18] and [Tol04]).
Searches on 22 December 2026 (arXiv and web) for a later answer: none found. A June 2026 preprint on the "usual square function" (arXiv:2606.24461) concerns another square function.

## 7. Numerical checks (evidence only)

- `checks_forms.py`: symmetrizations (d = 2, 3, 5), Lemma 3.1, Lemma 3.2 for two values of eps, closed form and expansion of B, (4.4), (4.5), and the identity (4.6) with lambda = 0.6 for seven atoms in R^3 (ten digits).
- `checks_scales.py`: the vanishing integrals, D(1), D(-1) and (6.3) (constant 2.5 in the example); the decomposition in Lemma 5.3 (b); Step 1 of Proposition 6.2 for 60 atoms in R^3, n = 1, 3, 5 (12 digits); Step 2 for m = 4,...,8 and n <= 9 (the constant is stable in m); norms of Gamma_m; phi.
- `line_test.py`: Proposition 6.1 on a line with oscillations on up to 12 scales: the sum of the integrals stays proportional to the sum of int abs(U_j)^2 (ratio 3.3 to 3.9), while the sum with absolute values inside grows faster.

## 8. House rules

Author line, pdfauthor, acknowledgment sentence: as required, once each. No other names, addresses, products. No internal terms. LaTeX: no warnings.

## 9. For the coordinator: sheet N058

The credits of m6 (a), (b), (c) are partly missing on the sheet too (Mattila–Melnikov–Verdera for regular measures and every d; Dąbrowski–Tolsa for s = d-1). No statement of the sheet is wrong.
