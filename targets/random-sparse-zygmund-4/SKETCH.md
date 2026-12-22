Curated by Paata Ivanisvili

# N233, fourth pass: sketch of the attempts (constructor A)

Started 04:35 PT, Tuesday 22 December 2026; this file was first written at 05:40 PT and is updated as the work goes on. Main and only problem: **N233** (uniform Zygmund inequality for random sparse spectra, adaptive sets).

Read: the sheet N233; `targets/random-sparse-zygmund/` (constructors A and B, both audits, both blind reconstructions, NOTE, AUDIT); the paper `paper/random-sparse-zygmund` (version 2.1); `targets/random-sparse-zygmund-3/NOTE.md` and `SKETCH.md`; the sheet N127 and its item (6b); Nazarov's expansion scheme as written in `paper/zygmund-union` (Proposition prop:N). The small-ball lemma for dense random spectra (N127, another constructor) is not touched here.

Notation as in the third pass: T = R/Z, mu = Lebesgue measure, e_r(x) = e^{2 pi i r x}; A = A_n uniform N-subset of [n], N = floor(n^p), delta = N/n = n^{p-1}, 1/2 < p < 1; T_E = (chi_E^(a'-a))_{a,a' in A}; lambda(E) = lambda_min(T_E); m = mu(E). Q is the question of the sheet. By the bathtub principle Q is the statement: for every unit f in L^2_A, the m-fraction of T where |f| is smallest carries energy >= F(m) (uniform anti-concentration of |f(x)|, x uniform).

## 1. Direction (b): an adaptive counterexample

Every mechanism that makes a function with spectrum in a set S small on a set of fixed measure m at a level eta -> 0 needs, by the Turán–Nazarov lemma, at least log(1/eta)/log(C/m) frequencies that are *coupled*: smallness on a common set forces a common additive structure. I went through the mechanisms once more, with the existence threshold "s points with d free integer parameters occur in A_n iff s(1-p) < d":

| mechanism | points / parameters | in A_n | smallness on measure m |
|---|---|---|---|
| progression, binomial weights | l / 2 | iff l(1-p) < 2 | m^{2l-1} (sheet (ii)) |
| products u(x)g(x), spec u = S, s = #S | s|G| / (s-1+|G|) | G unbounded iff s(1-p) < 1 | level of u only, bounded by Turán in s |
| Riesz products, cube of dim k with t translates | 2^k t / (k+t) | iff 2^k(1-p) < 1 (t unbounded) or < k+1 | 2^{-k/2} on half the circle |
| GAP of rank r, side lengths L_i | prod L_i / r+1 | iff prod L_i (1-p) < r+1 | m^{L_1-1} at best (one long side) |
| unions of periodized arcs along d_1..d_k | needs a cube in the d_i | as above | measure grows like k, level does not improve |
| fuzzy progressions a+jd+e_j, |e_j|<=w | always for w >> 1/delta | yes | only on |x| <~ 1/w, or on the Bohr set of the e_j, whose measure decays |
| local Vandermonde: zero of order N-1 at a point | none | yes | eta super-exponentially small, but only on an interval of length ~ delta -> 0 |
| sublevel sets of random-phase polynomials | none | yes | m^2/2 (constructor B, Prop. 6.1) |

Local dimension count. On an interval of length l the restriction of L^2_A has dimension about nl (frequency bins of width 1/l; for l < delta each bin is occupied), so making f small on a set of measure m costs about mn complex conditions, while there are N = n^p << mn unknowns. Dependent conditions on different intervals require exactly the shared structures of the table. **Status of (b): no mechanism; I agree with both earlier passes that the expected answer is positive.**

## 2. Direction (a): new routes tried in this pass

**(a1) Entropy of the adaptive sets versus concentration for one set.** By the bathtub principle the extremal sets are sublevel sets {|f|^2 <= t}, f in L^2_A. On the grid (1/(Kn))Z these are sign patterns of Kn real quadratic forms in 2N real variables, so by Warren's theorem there are at most (CKn/N)^{2N+1} of them for each A: entropy O(N log n), not O(n). For a *fixed* set E whose Fourier coefficients satisfy |chi_E^(r)| <= tau for 0 < |r| <= n, decoupling and Talagrand's inequality for convex Lipschitz functions of the selectors give P(lambda(E) <= m/2) <= C exp(-c m^2/(N tau^2)) once the mean is small; for pseudorandom sets (tau ~ n^{-1/2+kappa}) this is exp(-c m^2 n^{1-p-2kappa}). The two exponents balance exactly at p = 1/2: for p < 1/2 a union bound over (sets defined through A) x (A) would work for pseudorandom sets, for p > 1/2 it loses by a factor exp(n^p log n / n^{1-p}). Sets with *medium* Fourier coefficients (between n^{-(1-p)/2} and a constant) are worse: their failure probability is only polynomial (a row of the remainder can contain k medium entries with probability ~ n^{-c k}), and their medium spectrum is neither low-rank (Chang) nor flat. **Fails**; it shows that a proof must avoid union bounds over sets even in the restricted entropy O(N log n).

**(a2) Weak limits and the 0-1 law.** If bad pairs (E_k, f_k) existed for a subsequence n_k with probability >= 0.01, independent samples A_{n_k} and the Borel–Cantelli lemma give infinitely many bad k almost surely. If a limit set E* could be defined in a tail-measurable way, the Kolmogorov 0-1 law would make it deterministic, and the theorem for fixed sets (sheet, (vii), with summable failure probabilities along n_k) would give a contradiction. Two obstructions: (i) the problem is invariant under translations x -> x+t, so every tail-measurable, translation-equivariant choice of E* is trivial (null or full); (ii) weak convergence of chi_{E_k} and of |f_k|^2 does not give int chi_{E_k}|f_k|^2 -> int phi h (fine-scale oscillation in anti-phase is exactly what an adaptive set does). **Fails**: the bad sets live at fine scales that weak limits do not see.

**(a3) Product structure (the argument of N127 (6b)).** The dimension-free small-ball estimate on T^r uses (i) a product group, (ii) a bounded alphabet, (iii) Hamming separation of the spectrum, (iv) a bounded Lambda(4) constant. Through the Chinese remainder theorem Z_Q = prod Z_{q_j} (Q = prod q_j > n) the values of f on the grid (1/Q)Z are a function on a product group. But (i) the grid is discrete, and a polynomial of degree < q can vanish at q-1 of the q-th roots of unity, so the one-variable negative-moment bound fails; (ii) Q > n forces q_j ~ log n; (iii) Hamming separation fails for p > 1/2 (some differences are divisible by almost all q_j) and needs the removal of about n^{2p-1+kappa} elements; (iv) A_n is not Lambda(4) for p > 1/2 (||D_A||_4^4 ~ N^4/n). **Fails** for several independent reasons.

**(a4) Spreading smallness in x at fine scales.** On an interval of length l, f is a polynomial of degree d = max(C nl, log_2(sqrt N / eta)) up to an error eta; the Remez inequality gives sup_J |f| <= 3 eta (4/rho)^d when |f| <= eta on a rho-fraction of J. Because d ~ log(1/eta), the factor (4/rho)^d is a negative power of eta, and nothing is left. Local information cannot propagate smallness (doubling index). **Fails**; the problem is global.

**(a5) Moments of the compression.** For fixed E, tr(Q_E^{2k}) (closed walks on A weighted by chi_E^) is small in expectation for k > p/(1-p) after the clusters are removed; this is another proof of the fixed-set theorem. For adaptive E the 2k-linear form with kernel W_A(r_1,...,r_2k) = #{a : partial sums in A} has no useful norm bound: pointwise bounds on W_A (even W_A <= R_3 for p < 2/3, from bounded triples) control only sum prod |chi_E^(r_i)|, which is ~ n for pseudorandom sets. tr(X^4) <= ||X||^2 ||X||_HS^2 is no better than the Hilbert–Schmidt count. **Fails.**

**(a6) Local decoupling.** On every interval I of length n^{p-1+eps}, the restriction of f is, up to o(1) in energy and uniformly in I, an orthogonal sum of cluster functions with at most s terms each (Schur test with cluster separation n^{1-p-eps/2}). This is a clean local statement, but on E cap I the cross terms between clusters involve chi_{E cap I}^ at large frequencies, and the local problem on I has the same form as the global one. **Fails** as a reduction.

**(a7) Nazarov's expansion scheme with the Hilbert–Schmidt count.** The scheme (paper zygmund-union, Prop. prop:N) gives C(E) <= K_* W^{ceil(4n/m)} with bad dimension n ~ 8R(A)/m and log W ~ 2n log(n^5/m^2). With R(A) <= 2N^2/n w.h.p. and (N1) from Bourgain's theorem this gives, for every measurable E at once, C(E,A_n) <= exp(C m^{-3} n^{4p-2} log n). This improves the trivial (Turán) bound exp(C(m) n^p) exactly when p < 2/3, and tends to a polynomial-type bound as p -> 1/2. It is the only bound for general adaptive sets that I can prove. It does not answer Q.

## 3. Decision

(to be completed)
