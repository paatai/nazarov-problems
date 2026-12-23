Curated by Paata Ivanisvili

# N233 (wave 2, third pass): random sparse spectra — sketch of the triage

Started 02:35 PT, Tuesday 22 December 2026. Folder `targets/random-sparse-zygmund-3/`. Main problem: **N233**. Backup: N234 (only if N233 is blocked; another constructor works on it).

What the previous constructor of this wave left: nothing. The registry lists him with the slug `random-spectra-singular-values`; that folder does not exist, and no file on N233 was written in this repository or in /tmp tonight. So this pass starts from the sheet, the paper (version 2.1), `targets/random-sparse-zygmund/` (constructors A and B, both audits, both blind reconstructions) and the sweeps (sweep2_E1, lead L6; sweep3_F: nothing new).

Notation (sheet and paper): T = R/Z, mu normalized Lebesgue measure, A = A_n uniform N-subset of {1,...,n}, N = floor(n^p), delta = N/n, 1/2 < p < 1; T_E = (chi_E^(a'-a))_{a,a' in A} = compression of multiplication by chi_E to L^2_A; C(E,A) = 1/lambda_min(T_E); m = mu(E). Question Q: is there F, independent of n, with C(E,A_n) <= 1/F(mu(E)) for all E, with probability >= 0.99?

Q is equivalent to a uniform small-ball bound: mu{|f| <= eta(m) ||f||_2} < m for all f in L^2_A (paper, Remark "small-ball form"); and (bathtub) to Q for sublevel sets of |f|^2, f in L^2_A. So the whole question is whether a function with spectrum in a random sparse set can be tiny on a set of fixed positive measure.

## Idea (a): Lambda(q) for large sets, then Nazarov's spreading with few bad directions

Plan of the task: Lambda(q) (Bourgain; q < 2/p) gives C(E,A) <= 2 for mu(E) close to 1; the spreading argument of N133 (sheet N133, Steps 1–4; `targets/hadamard-log-power/second_check_proposition_B.md`) goes down to small sets if every set E' has at most N(mu(E')) bad directions: a subspace V with dim V <= N(mu(E')) and T_{E'} >= mu(E')/2 on the orthogonal complement of V.

**Fails as stated, for every p > 1/2 and every m [proved, elementary].** Let N << d <= n/2 and E_d = {x : dx in J}, J = [-m/2, m/2]. T_{E_d} is block diagonal over the residue classes mod d. A class that contains exactly two elements a, a+d of A contributes the eigenvalue m - sin(pi m)/pi <= pi^2 m^3/6, with eigenvector (e_a - e_{a+d})/sqrt 2. With high probability there are about delta^2 n = n^{2p-1} such classes. So T_{E_d} has about n^{2p-1} -> infinity eigenvalues below pi^2 m^3/6 < m/2, and no bounded subspace V works. (Constructor A saw this in his numerics: the count of eigenvalues below m/10 follows the number N^2/n of adjacent pairs.)

**Repair attempt.** The spreading argument works with any threshold theta(nu) > 0 in place of nu/2: in Step 2 the bound ||g||^2 <= (4/|E|) int_{E'} |g|^2 becomes ||g||^2 <= theta^{-1} int_{E'}|g|^2, which multiplies the cost of each step by 1/theta. So Q follows from

(BS_theta) with probability >= 0.99, for every E' with mu(E') >= nu, T_{E'} has at most N(nu) eigenvalues below theta(nu),

with theta below all pattern values (pairs give m^3, triples m^5, ...). But Q implies (BS) with N = 0 (Proposition 10.2 of the paper; Prop. A0.3 of constructor A), so (BS_theta) is equivalent to Q. The repair does not reduce the problem.

**Flat functions (new, elementary given N187).** If the eigenspace W of T_{E'} below theta has dimension r, it has an orthonormal basis of vectors whose coefficients are at most C r^{-1/2} (flat orthonormal bases, Theorem C of the sheet N187). So (BS_theta) with N(nu) = C^2 tau^{-2} follows from Q restricted to tau-flat functions (all |c_a| <= tau ||c||_2). Hence Q is equivalent to Q for tau-flat functions, for any fixed tau. This does not help much: tau-flat functions still include all functions with 1/tau^2 terms, so every pattern obstruction survives.

**Status of (a): FAILS** (the bad-direction count at threshold mu/2 is false for p > 1/2; with smaller thresholds it is equivalent to Q).

## Idea (b): a negative answer from sets adapted to A

Mechanisms that make a function small on a set of positive measure, and what they cost in a random set (delta = n^{p-1}):

| mechanism | spectrum needed | in A_n w.h.p.? | smallness on measure m |
|---|---|---|---|
| progression of length l, (1 - e(dx))^{l-1} | l-term AP | iff l(1-p) < 2 | m^{2l-1} (sheet, item (ii)) |
| products u(x) g(x), u with s terms | translates S + G inside A | G unbounded iff s(1-p) < 1 | level of u times level of g; g has spectrum in a sparser random set |
| Riesz products / Hilbert cubes of dimension k | 2^k points, k+1 parameters | iff (k+1) > 2^k (1-p): bounded k | 2^{-ck} on a set of measure 1/2 |
| flat g, f = g - w e(a_0 x) on {g e(-a_0 x) close to w} | any | yes | pair level m^3 only |
| Rudin–Shapiro type complementary pairs | full intervals | no | no atom at 0 (|P_k|^2/2^{k+1} is asymptotically uniform on [0,1]; Saffari's conjecture, proved by B. Rodgers) |
| approximate progressions a + jd + e_j, |e_j| <= w | always present for w >> 1/delta | yes | only for |x| <~ 1/w, measure -> 0 |
| level sets of a flat polynomial with spectrum in A | any | yes | reduces to smallness of another function with spectrum in A |

Every construction either needs an exact additive structure of unbounded size (absent in a random set: a configuration with k points and d free parameters occurs only if k(1-p) < d) or reduces to the smallness of another function with spectrum in A. Atoms at 0 of the value distribution of |f| need unboundedly many "independent small factors". **Status of (b): FAILED (no mechanism).** I expect Q to be true.

## Idea (c): decoupling / restriction for random sets

Decoupling and Lambda(q) are upper bounds; Q is a lower bound on int_E |f|^2 for every E, equivalently an upper bound on int_G |f|^2 for every G of measure 1 - m. Lambda(q) gives int_G |f|^2 <= C_q^2 mu(G)^{1-2/q} ||f||^2, useless when mu(G) = 1 - m and C_q >= 1. Lambda(q) fails for q > 2/p (Dirichlet kernel of A). **Status: FAILED** as a direct route.

## Idea (d): net argument over coefficient vectors (probabilistic, the "smallest singular value" route of lead L6)

Union bound over a net of coefficient vectors c (size (C/eta)^{2N}) needs, for each fixed c, P_A(f_c is eta-small on a set of measure m) <= (eta/C)^{2N}. Entropy of A is N log n, so probabilities down to n^{-N} are possible, and the log n is the only room. For c supported on K coordinates the net has binom(N,K)(C/eta)^{2K} points, so one needs an inverse statement: the number of K-tuples of frequencies in [n]^K for which a K-term sum with given coefficients is eta-small on measure m is at most (c eta^2 K)^K n^{(1-p)K}. Moments: #Bad <= n^K E[mu{|f|<eta}^q]/m^q; if the values at q generic points behaved like independent Gaussians for q up to K log n / (2 log(1/eta)), this gives #Bad <= n^{K log(1/m)/(2 log(1/eta))}, which is enough when eta <= m^{C/(1-p)}. This is consistent with F(m) ~ m^{C/(1-p)} (progressions). But the n values of the phase vector (lambda x_1,...,lambda x_q), lambda <= n, cannot be equidistributed at scale eta in T^q once q > log n / log(1/eta) (and by Dirichlet's theorem almost all q-tuples then have short relations at scale 1/n). So the method saves only a bounded power of n, while n^{pK} is needed. **Status: FAILED; an inverse counting theorem is missing.**

## Decision (03:40 PT)

N233 is blocked. The exact point: after the adaptive cluster decomposition T_E = D_E + X_E (NOTE.md, Proposition 2.3), the cross term X_E, whose entries are all smaller than tau m, can be very negative for adaptive sets (sublevel sets of random polynomials: about -m + m^2/2), and no available tool shows that this happens only in directions where D_E is large. Every reformulation I found (bad-direction counts below pattern thresholds, flat vectors, nets over coefficient vectors, inverse counting of supports) is equivalent to the question or needs an inverse theorem for functions with spectrum in a random set that is not available. The moment method for the net route saves only a bounded power of n. Obstruction report: `NOTE.md`. As the task allows, I move to N234 (backup), in a separate folder.
