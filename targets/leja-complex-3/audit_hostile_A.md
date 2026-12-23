Curated by Paata Ivanisvili

# Hostile audit of `constructor_A.md` (target `leja-complex-3`, problem N162)

Audited file: `targets/leja-complex-3/constructor_A.md`, md5 0d591730c0c7c94a93d67f59f37d445b (checked at the start and at the end). Tuesday 22 December 2026, 01:00-01:15 PT.
I have not read `blind_statements_A.md` or any other `blind_*` file of the target. I was the auditor and the recorder of `leja-complex-2`; its Lemmas 2, 3 and Theorem C are the input here and were checked twice there. My script and its output are in `code_audit_A/` (evidence only).
Notation of the audited file: K satisfies (H), c = cap K, l0 = log(1/tau), M_n = log(||w_n||_K/c^n), a_n = (1/n) sum_{k<n} log||L_{k,n}||_K.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Theorem D (1)-(4): averages of log||L_{k,n}||_K over k and n | **VALID** |
| Theorem E (1)-(3): log|w_n| off K, power sums, potentials of measures lambda with |lambda| <= B mu | **VALID** |
| Proposition F (1), (2): polynomial norms are necessary; criterion by |w_n'(x_k)| | **VALID** |
| Does D improve the sheet? | It gives **no new bound for Lambda_n**, for no K and no n. New is information on most of the L_{k,n}. It is a short consequence of result (b) on the sheet |
| Novelty | D: new as a statement, as far as I can tell. E.1, E.2: new only as a rate; they follow in one line from (b) and a published inequality of Siciak |
| Status of N162 | stays **partial**; the main question (polynomial growth for general uniformly perfect K) stays open |

No gap was found. The fixes concern credit and wording only.

## 2. Required fixes

- **F1 (credit for Step 1).** The product formula is not only "classical": [Po, (12)] (arXiv:2607.01836, proof of Theorem 1.1) reads prod_{k<n} |L_{k,n}(x_n)| = d_n^{n-1} / prod_{1<=k<n} d_k^2 with d_k = |w_k(x_k)|/c^k. Since d_k >= tau and d_n <= e^{M_n}, this is Theorem D.1 with the value at x_n in place of the norm; Lemma 1 changes the value into the norm at the cost of a factor C n^{1/b}, because |L_{k,n}(x_n)| >= tau ||w_n||_K/(diam(K) |w_n'(x_k)|).
  Pouchol uses the formula for a lower bound of Lambda_n. Say this in Section 9 and on the sheet.
- **F2 (Theorem E.1, E.2).** Give the short proof: h = n g_K + log||w_n||_K - log|w_n| is harmonic and >= 0 on Omega u {infinity} (Bernstein-Walsh), h(infinity) = M_n, so 0 <= h <= H(z) M_n by Harnack's inequality. This is [Si, (2.12)] word for word, for Q_n = w_n. With Theorem C of leja-complex-2 it is E.1, with a better constant than 2 H M_n. Lemma 2 (balayage) and E.3 are correct but not needed for E.1 and E.2.
  Credit also [P, Corollary 2.5]: for Leja points the power sums were known with the error O((n log n)^{1/2}).
- **F3 (what D says).** Every text on Theorem D must say that it does not bound max_k ||L_{k,n}||_K and gives no new bound for Lambda_n. "Most" has to be stated exactly (all but eps N^2 pairs, exponent C/eps).
- **F4 (recommended, not required).** Replace D.1 by the two-sided statement (R1) of Section 4. It is sharper, contains F.1, and shows that nothing is lost in the averaging over k.

## 3. Line-by-line check

**Preliminaries.** (P1), (P2), (P4) are standard (the theorem numbers in Ransford's book were not checked). (P3): (H) gives g_K(z) -> 0 at every point of the boundary of Omega, so all these points are regular and U^mu = log c on all of K, also at points of K that are not on the boundary of Omega. (LC-2), (LC-3), (LC-C) are quoted correctly; their constants depend only on A, b, tau, c, diam K.

**Lemma 1.** q = w_n/(z-x_k) is a polynomial; on |zeta-x_k| = r = n^{-1/b} <= 1 one has dist(zeta,K) <= r, so (H) applies and n g_K(zeta) <= A. Correct, also for n = 1.

**Theorem D.** Step 1: the double sum counts every pair twice, and prod_{i<j}|x_j-x_i| = |w_j(x_j)|; the exact constant is 2(1-1/n) l0 <= 2 l0. Step 2: (4.2) correct; M_j >= 0 by (P2). Step 3: a_1 = 0, and (LC-3) with m = N+1 is applied to an infinite sequence, so x_N exists. Step 4: n a_n <= N a_n and Markov's inequality.
Step 5: log n > (p-1) log 2 >= (p/2) log 2 for p >= 2; the dyadic sums give 2 + eps 2^p/2 <= 2 + eps N; correct. Remarks 1 and 2 are correct.

**Theorem E.** Part 3: U^nu is finite, upper semicontinuous, and lower semicontinuous as B U^mu - U^{B mu-nu}; int V_n d mu = 0 because U^mu = log c at every node; |V| = 2V^+ - V. Correct. Lemma 2: (i) covers points of K off the boundary of Omega, (ii), (iii) the boundary points; the logarithmic poles cancel, the value at infinity is finite, and U^{omega_z} is continuous by Harnack's inequality. It is the standard formula for balayage onto the boundary of an unbounded domain.
Part 1 and the uniformity in z in F: correct. Part 2: the coefficient is -(p_m-n q_m)/(2 m R^m); correct.

**Proposition F.** w_n = T_n - (interpolant of T_n); the Fekete argument uses |F_n(z)| <= diam(K) |F_n'(y_i)| for every i and (LC-2) with q = n. Part 2 uses Lemma 1 and a point zeta with |w_n(zeta)| = ||w_n||_K. Correct for all n >= 1, respectively n >= 2.

## 4. The questions put to the audit

**(a) Does the summation over n hide a lossy step?** No. The following statement makes this precise. It is mine; it needs a second reader before it goes on the sheet.

> **(R1)** Under (H) there is C = C(A, b, tau, c, diam K) with |a_n - M_n| <= C log n for all n >= 2. In other words, (prod_{k<n} ||L_{k,n}||_K)^{1/n} equals ||w_n||_K/c^n up to a factor between n^{-C} and n^{C}.

*Proof.* Let zeta in K with |w_n(zeta)| = ||w_n||_K. Then ||w_n||_K/(diam(K) |w_n'(x_k)|) <= |L_{k,n}(zeta)| <= ||L_{k,n}||_K <= e^A n^{1/b} ||w_n||_K/|w_n'(x_k)| (Lemma 1). By Step 1 and j log c + M_j - l0 <= log|w_j(x_j)| <= j log c + M_j for j >= 1,
(1/n) sum_{k<n} log|w_n'(x_k)| = (n-1) log c + (2/n) sum_{j<n} M_j - theta, 0 <= theta <= 2 l0. Hence a_n = M_n + log c - (2/n) sum_{j<n} M_j + rho_n with -log diam K <= rho_n <= A + (1/b) log n + 2 l0. Finally 0 <= (2/n) sum_{j<n} M_j <= 2 L_n = O(log n) by (P2) and (LC-3). QED

Consequences. (i) D.1 is Theorem C of leja-complex-2 in another form: a_n = O(log n) for all n if and only if ||w_n||_K <= c^n n^{O(1)}. (ii) D.2 is the average of M_n plus O(log N). (iii) M_n <= a_n + C log n <= log Lambda_n + C log n, which is F.1 without Chebyshev and Fekete polynomials. (iv) The only losses are the factor n^{1/b} of Lemma 1 and Markov's inequality.
From an average alone one cannot get a better tail than "at most (C/t) N^2 pairs with ||L_{k,n}||_K > N^t". The passage from the average to the maximum over k is exactly what is missing for Lambda_n.

**(b) The Green function near K.** It is used once, in Lemma 1, at distance n^{-1/b} <= 1, where (H) is assumed. No estimate is used at smaller distances, and none at points of K itself except g_K = 0.

**(c) Infinitely many components.** The number of components of K plays no role: (P3), (P4), Harnack's inequality and Lemma 2 need only that Omega u {infinity} is a domain all of whose boundary points are regular. Bounded components of C \ K and nodes in the interior of K are allowed in D, E and F. Numerics on three Cantor sets and on intervals accumulating at a point: Section 6.

**(d) Improvement over the sheet.** For a single L_{k,n} the sheet has exp(C n^{1/2} log n), and this is still the best bound for general K. Theorem D adds: for every n all but eps n of the k satisfy ||L_{k,n}||_K <= exp((C/eps) log^2 n); for all but eps N^2 of the pairs k < n <= N the bound is N^{C/eps}. For sets with polynomial Lambda_n (line, circle, disc) it adds nothing.

## 5. Literature

- Opened for this audit: [Po], Section 2 with (9)-(13); [Si] J. Siciak, Colloq. Math. 16 (1967), 49-59, Section 2 with Theorem 1, Lemma 2 and (2.12) (it treats Fekete points and general monic polynomials with zeros off Omega; no statement on Leja points); L. Bialas-Ciez, M. Kosek, M. Stawiska, arXiv:1709.06630v3, Theorems 3.11-3.19 (one fundamental polynomial per n, the one with the smallest |w_n'(x_k)|; the inequality
  min_k |w_n'(x_k)|^n <= prod_k |w_n'(x_k)| = V^2 is used there for arrays; no averages of norms, no rate for w_n); A. Irigoyen, arXiv:1411.5527 (disc, tau = 1: all ||L_{k,n}|| <= pi e^{3 pi}, and for n = 2^p-1 all but a negligible number are asymptotically bounded by 1; this is the model for a statement on "most k"); [P], Theorem 2.2, Corollaries 2.3 and 2.5.
- M. Goetz, J. Comput. Anal. Appl. 3 (2001), 223-241: abstract only. According to S. Steinerberger (arXiv:2006.10708, Section 2.6) it gives for Leja points a discrepancy of order N^{-1/2} log N. This does not contain E.1 or E.2.
- arXiv API: 6 queries on Leja points (math.CA 11 hits, math.CV 15, math.NA 36, the others 0); 6 web searches. No bound for averages of ||L_{k,n}||_K, no statement for most pairs (k,n), no polylogarithmic rate for Leja polynomials off a general K.

**Novelty verdict.** D: new as far as I can tell; its weight is that of a corollary. E.1, E.2: new as a rate, immediate from (b) and [Si, (2.12)]. F: part 1 is on the sheet already, part 2 is elementary.

## 6. Numerics (evidence only, one process)

- Constructor's scripts rerun: all numbers of Section 7, items 5 and 6, are reproduced (-1.69, -1.69, -0.92; a_300 between 0.06 and 2.15; ratio at most 0.124; |sum x_j| at most 2.93), and `stair.py` gives the constants quoted in `NOTE.md`.
- `check_DEF.py` (output `out_check_DEF.txt`), n <= 20 and every fifth n up to 300, 8 sets on grids of about 3300 to 20100 points (intervals accumulating at a point, ternary Cantor set, planar Cantor sets of ratio 1/3 and 1/5, square, interval, disc with inner nodes, cross), tau = 1, 0.5, 0.2, 0.1 with adversarial choices, 48 runs: the two-sided form of (4.2) holds in all runs; (a_n - M_n)/log n lies in [-2.5, 1.1] for the four sets with known capacity.
  Largest share of pairs with ||L_{k,n}|| > N^{1.5}: 0.055 (disc, tau = 0.1, nodes as near to the centre as allowed); it is 0 in all other runs. In the same run (sum_{n<=N} a_n)/(N log N) = 0.66, while the largest norm is N^{2.6}. (On the disc Lambda_n is polynomial; the run only illustrates that average and maximum differ.)
- Siciak's form of E.1 on the disc with nodes inside: h/(H M_n) in [0, 0.81] at |z| = 1.05, 1.5, 3; power sums for m = 1, 2, 3 stay below 5.

## 7. `NOTE.md`

Not part of the claims, but parts of it may be quoted. I re-derived (2.1) (the criterion in terms of the counting functions D_{n,k}), (2.2), (2.3) and (2.5)(ii): correct. The heuristic items and the numerics of its Section 5 were not checked. The line on smooth outer boundaries depends on another audit.

## 8. Accepted wording for the sheet

One new item after (b). No item for E; two sentences in the proof section are enough. If (R1) does not get a second reader, replace the display by "the geometric mean of ||L_{k,n}||_K over k < n is at most n^C ||w_n||_K/c^n".

```latex
\item\label{it:most} \textbf{Most fundamental polynomials.} \emph{For $K$ as in (\ref{it:rate}) let $L_{k,n}(z)=\prod_{j<n,\,j\ne k}(z-x_j)/(x_k-x_j)$. There is $C$, depending only on the
quantities named in (\ref{it:rate}), such that for all $n\ge2$}
\[
n^{-C}\,\frac{\|w_n\|_K}{c^n}\le\Bigl(\prod_{k<n}\|L_{k,n}\|_K\Bigr)^{1/n}\le n^{C}\,\frac{\|w_n\|_K}{c^n},
\]
\emph{and such that, for all $N\ge2$ and $\varepsilon\in(0,1)$, all but at most $\varepsilon N^2$ of the pairs $(k,n)$ with $k<n\le N$ satisfy $\|L_{k,n}\|_K\le N^{C/\varepsilon}$.} By
(\ref{it:rate}) the geometric mean is at most $\exp(C'\log^2n)$ for every $n$. These statements do not bound the largest of the norms $\|L_{k,n}\|_K$; they give no new bound for $\Lambda_n$.
```

Proof on the sheet (complete):

```latex
\textbf{Proof of (\ref{it:most}).} The value of $L_{k,n}$ at a point where $|w_n|=\|w_n\|_K$, and the last step of the proof of (\ref{it:rate}), give
\[
\frac{\|w_n\|_K}{\operatorname{diam}(K)\,|w_n'(x_k)|}\le\|L_{k,n}\|_K\le\frac{Cn^{1/b}\,\|w_n\|_K}{|w_n'(x_k)|}\qquad(k<n).
\]
Moreover $\prod_{k<n}|w_n'(x_k)|=\prod_{1\le j<n}|w_j(x_j)|^2$, and $\tau\|w_j\|_K\le|w_j(x_j)|\le\|w_j\|_K$. So $a_n=\frac1n\sum_{k<n}\log\|L_{k,n}\|_K$ satisfies
$a_n=\beta_n-\frac2n\sum_{j<n}\beta_j+O(\log n)$. By the averaged inequality for the $\beta_i$ with $a=0$ we have $0\le\frac1n\sum_{j<n}\beta_j\le C\log n$. Hence $a_n=\beta_n+O(\log n)$, which is
the first claim, and $\sum_{n\le N}na_n\le CN^2\log N$. As $\|L_{k,n}\|_K\ge|L_{k,n}(x_k)|=1$, all terms are non-negative, and at most $\varepsilon N^2$ pairs have
$\log\|L_{k,n}\|_K>\frac C\varepsilon\log N$. The product formula, for the values $|L_{k,n}(x_n)|$, is in \cite[(12)]{Po}, where it serves for a lower bound of $\Lambda_n$; for Leja sequences of the disc started
on the circle all $\|L_{k,n}\|_K$ are bounded \cite{Ir}.

\textbf{Off $K$.} The function $n(g+\log c)+\beta_n-\log|w_n|$ is harmonic and non-negative in the unbounded component $\Omega$ of $\C\setminus K$, and its value at $\infty$ is $\beta_n$. So
Harnack's inequality (Siciak \cite[(2.12)]{Si}) and (\ref{it:rate}) give $\log|w_n|=n(g+\log c)+O(\log^2n)$ uniformly on compact subsets of $\Omega$, and therefore
$\sum_{j<n}x_j^m=n\int t^m\,d\mu(t)+O(\log^2n)$ for every fixed $m\ge1$; with the error $O(\sqrt n\,\log n)$ this is due to Pritsker \cite{Pr}.
```

Head line, one clause after (b): "for these sets, polynomial bounds for most of the fundamental Lagrange polynomials, which give no new bound for Lambda_n".
"Still open", first sentences: "Polynomial growth of Lambda_n for general uniformly perfect K in C. For K as in (b) it is equivalent to |w_n'(x_k)| >= n^{-C} ||w_n||_K for all n >= 2 and k < n, and it implies ||w_n||_K <= c^n n^C. For general K neither is known, nor is a bound Lambda_n <= exp(C log^C n)."
Not accepted: "Theorem D" and "Theorem E" as headings of equal rank with (a) and (b); any wording that suggests progress on Lambda_n for general K; "polynomially bounded for most n" without the exceptional k.

## 9. Notes for the recorder

- Bibliography: add Siciak 1967. The sentence on ||w_n||_K/c^n and Chebyshev polynomials in the credit paragraph for (a) and (b) can be shortened, because (R1) contains it.
- Index entry: one clause in `our_status`; `short_title`, progress (partial) and literature status do not change.
- Errata F1, F2 to `constructor_A.md`; F3, F4 on the sheet only.
- I tested the text above in a copy of the sheet: it compiles without overfull lines, 8 pages.
