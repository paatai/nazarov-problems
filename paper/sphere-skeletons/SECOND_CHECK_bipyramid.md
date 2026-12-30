Curated by Paata Ivanisvili

# Second check of Proposition 7.1 (two poles and a regular polygon), version 3.1

29 December 2026, 15:36–16:12 PST (clock). Made by an automated reader who took no part in writing the text; the scripts are not in the repository. Read: `main.tex`, md5 0f62df062cdb96a5a53674f10e64c752.

**Verdict: VALID WITH FIXES.** Proposition 7.1, its proof, Theorems 1.7(d) and 1.9(e) and the sentence in the abstract are correct. The fixes concern one outdated sentence, one incomplete reference and credits.

## 1. Own proof (on file at 15:43, before the paper was opened)

Put z = e^{s+iφ}, N = n+2. The terms linear in s cancel, and 2U = log(cosh ns − cos nφ) − N log cosh s + const.

1. 2U_φ = n sin nφ/(cosh ns − cos nφ), so critical points lie on the rays R (cos nφ = 1, through the roots of unity) and T (cos nφ = −1). There U_sφ = 0, and U_φφ > 0 on R, U_φφ < 0 on T.
2. On R, 2U_s = n coth(ns/2) − N tanh s is odd and falls strictly from +∞ to −2 for s > 0: one zero b > 0, U_ss < 0. So (±b, R) are 2n nondegenerate saddles.
3. On T, 2U_s = (n q(s) − N) tanh s, q = tanh(ns/2)/tanh s. As x/sinh x decreases and n > 2, (log q)′ = n/sinh ns − 2/sinh 2s < 0; q falls from n/2 to 1. Now 1 < N/n < n/2 exactly if n²−2n−4 > 0, that is, n ≥ 4. Then there is one zero a > 0, with U_ss < 0, and U_ss(0) = (n²−2n−4)/4 > 0: 2n nondegenerate maxima (±a, T), n nondegenerate saddles (0, T). So M = 2n, S = 3n.
4. The rays and the circle s = 0 lie on mirror circles. The descending separatrices of (±b, R) run along R to the root of unity and to ∞ or 0; those of (0, T) run along s = 0, where U is monotone, to the two neighbouring roots. All end in A: no saddle connection, and G is the graph of the bipyramid.
5. The ascending separatrices of (0, T) run along T to (±a, T). Those of (b, R) enter the invariant regions between R, s = 0 and the neighbouring rays T; the limit is not (0, T), which is reached from below only along s = 0, so it is (a, T). The same holds for −b. So K is the graph of the prism.
6. n = 3: N/n = 5/3 > 3/2 = q(0+), so on T only s = 0 is critical, with U_ss = −1/4. So M = 3, S = 6.

## 2. Numerical test

All critical points on S² after a random rotation (Newton's method from 6000 grid points, symmetry not used), types from the Hessian:

| N | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|
| M (2N−4) | 3 (6) | 8 (8) | 10 (10) | 12 (12) | 14 (14) | 16 (16) | 18 (18) | 20 (20) |
| S | 6 | 12 | 15 | 18 | 21 | 24 | 27 | 30 |
| least \|eigenvalue\| | 0.25 | 1.00 | 0.53 | 0.23 | 0.085 | 0.027 | 0.0077 | 0.0020 |

Always M−S+N = 2. An exact count of the critical radii (Sturm's theorem) gives the same M and S. All separatrices were followed; for N = 6,…,12 the graphs are those of the bipyramid and the prism. (For N = 12, where the maxima are nearly degenerate, my first integrator failed; a stiff solver reached all end points for N = 5,…,12.)

## 3. Hostile reading

- **Section 7.3:** every line is correct, and the quoted Lemmas 2.1(a), 6.1(c), 6.2(i) and Theorem 1.4(b) give what is used.
- **Theorems 1.7(d), 1.9(e), abstract, Section 12 after the table, Question 13.3:** correct and consistent.
- **Sources (opened):** the cubic 49x³+165x²−205x+55 in [AMM10, VI.D] vanishes at x = tanh² a = 0.482906 (n = 5), so its ten points are the maxima above. The items quoted from [Aul11], [Rhi03], [LLM22], [GH26] and [McK22] say what is claimed. VI.B and VI.D are section numbers of the arXiv version (journal: 6.2, 6.4).
- **Missing credit:** [AMM10, Theorem 1] proves the bound 2N−4 for states with nonnegative coefficients, and [AMM10] also finds 2N−4 points for N = 4, 6, 12.
- **Elsewhere** ("2N-4", "Platonic", "equality", "attained", lists of N): one outdated sentence (fix 1), no contradiction.

## 4. Fixes

1. Section 1.1, last paragraph (necessary). Old: `which is attained for $N=3,4,6,12$` New: `which is attained for $N=3$, $N=4$ and every $N\ge6$`
2. Section 12, after the table (the proposition does not contain the upper bound). Old: `by Proposition~\ref{prop:bipyramid} the largest` New: `by Theorem~\ref{thm:crit}(c) and Proposition~\ref{prop:bipyramid} the largest`
3. Section 1.7 (credit, recommended), four places.
   - Old: `with a regular pentagon on the equator.` New: `with a regular pentagon on the equator; they also found $2N-4$ of them for the regular tetrahedron, octahedron and icosahedron (Sections~VI.A, VI.C and~VI.I there).`
   - Old: `Theorem~\ref{thm:crit}(d) for $N\ge6$ is therefore` New: `Theorem~\ref{thm:crit}(d) for $N=4$ and $N\ge6$ is therefore`
   - Old: `Aulbach conjectured~\cite` New: `For $N\ge4$, a symmetric state with nonnegative coefficients in the basis of the Dicke states has at most $2N-4$ closest product points, unless it is a Dicke state up to a rotation~\cite[Theorem~1]{AMM10}. Aulbach conjectured~\cite`
   - Old: `(for (e) see the remarks` New: `(for (b) and (e) see the remarks`
4. Section 7.3 (optional; Theorem 1.4(b) states the duality in the other direction). Old: `$K_A$ is its geometric dual, the` New: `$K_A$ is connected and $G_A$ is its geometric dual; so $K_A$ is the geometric dual of $G_A$, the`
