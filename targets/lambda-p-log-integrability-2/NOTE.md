Curated by Paata Ivanisvili

# N127 (wave 2): obstruction report

Constructor, wave 2. Started 22:24 PT, Monday 21 December 2026; this note 00:45 PT, Tuesday 22 December 2026.
**Status: OBSTRUCTION.** No new theorem on N127 is claimed. Main problem of this run was N127; it is blocked at the
three points below, and the backup N130 was attempted afterwards (`targets/one-sided-distribution/`).

Notation as on the sheet: for F in Z, lambda_p(F) is the best constant in ||f||_p <= lambda ||f||_2 (spec f in F),
K_q(F) = sup{ int_T log^{(q-2)/2}(1+1/|f|) dmu : ||f||_2 = 1, spec f in F }, C(E,F) the best constant in
||f||_2^2 <= C(E,F) int_E |f|^2. By the verified finite form (sheet, item (1)) each implication
"(b)_p => (c)_q for all Lambda" is equivalent to sup{K_q(F) : F finite, lambda_p(F) <= C} < infinity for every C.

## O1. Direction (i), positive: it contains Nazarov's union question (N132)

**Statement [proved, elementary].** Let 2 < q < p.
(a) If p <= 4 and (b)_p => (c)_q holds for all Lambda in Z, then there is a function F_R with
C(E, Lambda_1 cup Lambda_2) <= F_R(mu(E)) for all Lambda_1, Lambda_2 with R(Lambda_i) <= R and all E, mu(E) > 0.
This is the strong form (S) of Nazarov's question [N93, Section 3.4], open (sheet N132; the smallest open case there
is R = 1). (The link for p = 4 is recorded in substance on the sheets N127 and N132; the statement for all p <= 4 and
part (b) are the same short argument.)
(b) For every p > 2, (b)_p => (c)_q for all Lambda gives a bound C(E, D_1 cup D_2) <= F(mu(E)) for all pairs of
dissociate (quasi-independent) sets D_1, D_2, with F independent of the pair.

*Proof.* (a) For R(Gamma) <= R, ||g||_4^4 <= (1+R)||g||_2^4 (`paper/zygmund-union`, Lemma L4), so
lambda_4(Lambda_1 cup Lambda_2) <= sqrt2 (1+R)^{1/4} =: C_R and lambda_p <= lambda_4 <= C_R for p <= 4. By the finite
form, K_q(Lambda_1 cup Lambda_2) <= K := Phi_{p,q}(C_R) for all such unions. If ||f||_2 = 1 and
int_E |f|^2 = eta, then |f|^2 <= 2 eta/mu(E) on a subset of E of measure >= mu(E)/2 (Chebyshev), hence
K >= (mu(E)/2) log^{(q-2)/2}(1 + (mu(E)/(2 eta))^{1/2}), which bounds 1/eta in terms of K and mu(E).
(b) A quasi-independent set is a Sidon set with an absolute Sidon constant, so lambda_p(D_i) <= C_0 sqrt(p)
(Rudin's inequality for Sidon sets); for disjoint sets lambda_p(A cup B) <= lambda_p(A) + lambda_p(B) (triangle
inequality and orthogonality). Then argue as in (a). []

So any proof of (i), for any single pair (p,q), would settle a case of N132 that two passes of this project could not
settle. The mechanism of the only known general method (Nazarov's expansion scheme, Prop. N in
`paper/zygmund-union/main.tex`) needs a counting hypothesis (N2): few eigenvalues of the compression of chi_E to
L^2_Lambda below 1/K(mu(E)). For Lambda(p)-sets the Hilbert-Schmidt count fails: for Lambda = {N_j} cup {N_j + 1}
(N_j lacunary; a Sidon set) and E an arc of length 2 delta around 0, the functions (1 - e^{ix}) e^{i N_j x} are
orthogonal and satisfy int_E |f|^2 <= C delta^3 ||f||^2; (N2) with polynomial N, K is equivalent to the goal.

## O2. Direction (i), negative: no mechanism

All mechanisms that produce functions which are very small on sets of non-negligible measure force lambda_p to grow
with the smallness exponent u (|f| <= e^{-u} on a set of measure delta):

| mechanism | smallness u, measure delta | lambda_p |
|---|---|---|
| one zero of order m at a point, spectrum of m+1 points in an interval of length N | u ~ m, delta ~ m/N | m <= C N^{2/p} (Rudin), so the contribution to K_q is O(N^{q/p-1}) |
| (1-z)^N on an arc | u ~ N, delta = 1/3 | ~ N^{1/2-1/p} |
| Riesz product, Hilbert cube of dimension k | u ~ k, delta -> 1 | c_p^k, c_p = (norm of 1+z in L^p) / sqrt 2 > 1 |
| products of k factors | exponents add | constants multiply |
| lacunary unions of blocks P_j | small only where the sum of the squares of all blocks is small | ~ the largest block constant |
| linear codes of rate rho > 0.70 in {0,1}^r with Hamming distance >= c(rho) r, c(rho) > 0 (Gilbert-Varshamov) | normalized code kernel tiny on most of T^r, see below | exponential in r, by the Hoelder bound below |

Single zeros: by Taylor's formula |f| <= e^{-m} on an arc of measure ~ m/N, and m <= C N^{2/p} by Rudin's bound, so the
contribution to K_q is O(N^{q/p-1}) -> 0 for q < p. This only shows that the epsilon of the conjecture is needed (sheet,
item (7)). Many zeros on a dilated progression are the case of progressions.
Arcs: for a set F of m integers in [0,N] with gaps >= N/(C_1 m), the Gram matrix of chi_I on F equals mu(I) Id + E with
norm of E at most C_2 m log m / N (row sums of 1/|a-b|), so int_I |f|^2 >= mu(I)/2 for ||f||_2 = 1, spec f in F, as soon
as mu(I) >= 2 C_2 m log m / N.
Hoelder: if |f| <= eta on a set of measure 1 - delta, then ||f||_p >= (1-eta^2)^{1/2} delta^{1/p-1/2}; so for lambda_p <= C the
small set has measure at most 1 - c(C,p).
Codes [proved]: for a linear code C over F_2, lifted to {0,1}^r in Z^r, Poisson summation over C^perp gives
f_C := |C|^{-1/2} sum_{m in C} z^m = |C|^{1/2} 2^{-r} sum_{w in C^perp} prod_j (1 + (-1)^{w_j} z_j), and E|1+z| = 4/pi, so
E|f_C| <= |C|^{1/2} 2^{-r} |C^perp| (4/pi)^r = 2^{r(log_2(4/pi) - rho/2)}, which tends to 0 exponentially for
rho > 2 log_2(4/pi) = 0.697. So separation alone does not give a small-ball estimate; by (6b) such codes have
lambda_4 exponentially large. (Identity and bound checked for a random [18,13] code, `code_A/code_kernel.py`.)
In the model T^r (sets of integers with very fast growing digit bases), the verified small-ball estimate (sheet, (6b))
excludes every Hamming-separated candidate with bounded lambda_4. A counterexample must use p < 4, non-separated sets,
or an unbounded digit range.
[numerical, evidence only] For random F in {0,1}^r with |F| = 2^{r/2}, r <= 16 (non-separated: pairs at distance 1
occur), the smallest geometric mean exp E log|f| found numerically comes from a pair at distance 1 or a 2-dimensional
subcube inside F, i.e. from bounded structure; no collective smallness was seen (`code_A/mahler_min.py`,
`code_A/mahler_min_out.txt`).

## O3. Direction (ii) for q <= 4: the missing lemma (ML) of the sheet

For q <= 4, lambda_q <= lambda_4, so the sets must have unbounded lambda_4, and the proof of (6b) (Parseval for
V_J - 1 = T_J(|f|^2 - 1), T_J = average over the coordinates in J) is unavailable. What a proof of (ML) must control:
by positivity of T_J, V_J >= T_J min(|f|^2, M), and

  E_J E_z |T_J W - E W|^2 <= M e^{-kappa k} + || P_low (|f|^2 - M)_+ ||_2^2,   W = min(|f|^2, M),

where P_low projects onto frequencies h != 0 with |supp h| < kappa r (the separated spectrum of |f|^2 - 1 has no such
h). The last term is the obstruction: truncation creates low-degree Fourier mass, coming from near-additive quadruples
m_1 + m_2 - m_3 - m_4 of small support. Hypercontractive bounds for the degree-s part lose a factor exponential in s
[heuristic], which is useless for s ~ r/k. The general substitute (decay of the heat semigroup on L^t tail spaces,
1 < t < 2) fails already on the discrete cube: Heilman-Ivanisvili (2026), recorded on N213. Separated codes of rate
> 0.70 do not satisfy the small-ball estimate (O2), so sets with large lambda_q and small balls would have to be sparse
(Bourgain type), for which no small-ball estimate is known.

## A remark that is proved (context only)

**Remark (uniformity of Mikheev's theorem in the spectrum) [proved, elementary; probably folklore].** Let p > 2,
C >= 1 and mu(E) > 0. Then sup{C(E,F) : F finite, lambda_p(F) <= C} < infinity.
*Proof.* Otherwise take finite F_j with lambda_p(F_j) <= C and C(E,F_j) -> infinity, and translate them (no dilation):
Lambda = union of (m_j + F_j) with F_j in [-D_j, D_j], D_j <= m_j/4 and m_{j+1} >= 4(m_j + D_j). Each block lies in
[m_j/2, 2 m_j], so by the Littlewood-Paley inequality and Minkowski's inequality in L^{p/2},
||f||_p <= C_p (sum_j ||f_j||_p^2)^{1/2} <= C_p C ||f||_2: Lambda is a Lambda(p)-set. Translation does not change |f|,
so C(E,Lambda) >= C(E,F_j) for all j, i.e. C(E,Lambda) = infinity, contradicting Mikheev's theorem (as quoted in
[N93, Section 3.4]). [] (Dilations must be avoided here: they equidistribute E.)
The open question is the uniformity in E, which is what (c)_q measures.

## What would unblock

(1) a counting lemma (N2) for unions of two B_2-sets (this is N132); (2) a mechanism of smallness on sets of moderate
measure whose cost in lambda_p does not grow with u; (3) control of || P_low (|f|^2 - M)_+ ||_2 for sparse separated
sets with bounded lambda_{q_0}, q_0 < 4.

References: [N93] F. L. Nazarov, St. Petersburg Math. J. 5 (1994), 663-717. Sheets N127, N132, N213 and
`paper/zygmund-union/main.tex` for the statements quoted above.
