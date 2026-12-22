Curated by Paata Ivanisvili

# Idea (22 December, about 04:30 PT): composition with a sign field. Keeps d(K), may increase L(K) => possible counterexample to N141

Data: K = conv(+-W) in the unit ball of L^2(Omega) (finite probability space, target 1), W a finite set of functions such that for every b >= 0 some v_b in W has int b|v_b| >= c|b|_2  [(D) with constant c].
New space Omega+ = Omega' x Omega, Omega' = finite probability space, sign field sigma : W x Omega' -> {+-1} (our choice).
K+ = conv{ +- V_{beta,s} }, V_{beta,s}(w',w) = beta(w') sigma(s(w'),w') s(w')(w), beta >= 0, |beta|_2 = 1, s : Omega' -> W arbitrary.
- (D) for K+ holds with the SAME c: given b on Omega+, take beta(w') = |b(w',.)|_2, s(w') = v_{b(w',.)}.
- u = sum over w' fibres: u(w',.) = sum_{v in W} sigma(v,w') lambda_v(w') v(.), and the norm is EXACTLY  N(lambda) = | |lambda^+(w')|_1 |_{L^2} + | |lambda^-(w')|_1 |_{L^2}.
So L(K+) = inf N(lambda) over all lambda such that for every w' the function sum_v sigma(v,w') lambda_v(w') v has modulus >= 1 on Omega.
Trivially L(K+) >= L(K); equality iff the positive and negative masses P(w'), Q(w') (P+Q >= L(K)) can be kept in constant ratio. If optimal representations are forced to have unbalanced
masses for some w', L(K+) > L(K). Example: optimal solution u = (L/2) v1 + (L/2) v2 essentially unique, signs independent: L(K+) = 1.144 L(K).
Upper bound from Theorem 1: L <= C(c) (ln m)^{gamma/2}, so after k steps (m ~ 2^{hk}) the growth can be at most polynomial in k.
TO DO: lower bound for L after k steps -> infinity?  (would disprove N141)
Kill test: R can spread the representation over many functions so that P and Q concentrate (no gain).
