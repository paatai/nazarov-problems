Curated by Paata Ivanisvili

# Blind reconstruction B: which functions have a Bernoulli factory with a bounded α-moment (N186)

Statements: `blind_statements_A.md`, md5 67b6acae508250371b07793505cf94e4. Started 22 December 2026, 07:14 PT. Level 1 (statements only) so far; the hints file was not opened.

STATUS: IN PROGRESS. Route found for both main implications; the proofs are not written out yet, so there is no verdict yet.

Files read: `RULES_BLIND2.md`, `blind_statements_A.md`, `paper/factory-moments/main.tex` (allowed older paper: Sections 1, 2, 8). Nothing else in the target folder was opened.

## Plan (working notes, to be replaced by proofs)

Necessity.
(N1) 1 ⇒ 2: T = mixture of slowed copies of N, P_p(T>n) ≈ Σ_j 2^{−γj} P_p(N>n2^{−j}), α<γ<(q+1)/2, plus a rule that lives at the end points. Regularity in space: Hölder with likelihood ratios. b_n ≤ C·P(T>n): Taylor polynomial of P_p(N≤n, Y=1), telescoping over levels, Cauchy estimate for polynomials with nonnegative Bernstein coefficients.
(N2) 2 ⇒ 3: fix (m,y), τ=P_y(T>m); r(n) = largest radius (unit n^{−1/2}, metric ϑ) in which P_p(T>n) ≥ c_0 τ. Group the scales by the size of P_y(T>n)/τ ∈ [2^i,2^{i+1}). In one group the number of scales with r(n) ≈ ν is at most e^{Cν²}: otherwise the average of the likelihood ratios dP_{p_n}/dP_y over these scales is ≥ 1/2 with probability ≥ 3/4 (second moment method), against P_{p_n}(T>n) < c_0 τ. And r(n)² ≥ c(i+log(1/c_0)).
(N3) The constant c is irrelevant: slow T down by a factor K.

Sufficiency 3 ⇒ 1. Decompose f by SIZE, f = Σ_i u_i, |u_i| ≤ C2^{−i}, u_i smooth at the local scale at which f is approximable within 2^{−i−1}. Barrier for u_i below that scale: C2^{−i} times the indicator of the union, over the sources (m,y) with b_m(f;y) ≥ c2^{−i}, of the discs of radius c·s_{m,y}(n) n^{−1/2}. The sum over i is geometric, therefore bounded by the supremum W_n.
