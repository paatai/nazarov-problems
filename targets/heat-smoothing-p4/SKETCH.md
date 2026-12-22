Curated by Paata Ivanisvili

# Sketch (target heat-smoothing-p4, problem N213, p > 2), constructor A

Started 22 December 2026, 04:20 PT. Main problem of this folder: (HS_4), i.e. E f^3 Nf >= c d E f^4 for f in T_d (no terms of degree < d), all n >= d.
Known: rate c d/log^2 d for all p >= 2 (preprint of December 2026, two logarithms from one lemma on signed measures); no rate above (2/p + o(1)) d in the
form with constant one. Earlier target heat-smoothing-p-above-2: equivalent forms, product moduli, Theorem C.

## Identities for p = 4 (checked by hand)
(a) For real a, b: (a^3 - b^3)(a - b) = (3/4)(a^2 - b^2)^2 + (1/4)(a - b)^4.
    Hence E f^3 Nf = (3/4) E F NF + sum_i E (d_i f)^4, F = f^2, d_i f = (f - f(x^(i)))/2 up to sign.
    Also E f^2 Gamma(f) <= E f^3 Nf <= 3 E f^2 Gamma(f), Gamma(f) = sum_i (d_i f)^2.
(b) Gauss space: E f^3 Lf = 3 E f^2 |grad f|^2 = (3/4) E |grad (f^2)|^2. So (HS_4) in Gauss space says: the Dirichlet energy of f^2 is >= c d E f^4.
(c) Norming form, equivalent to (HS_4): for g of degree <= k, u = sgn(g)|g|^{1/2} has L^4 distance >= c ||u||_4 from T_{Ck}
    (dual: some Q of degree <= Ck with ||Q||_{4/3} <= 1 has E Qu >= c||u||_4).
(d) Proportional levels d = n - k for p = 4 are equivalent to E g^3 Ng <= (1-c) n E g^4 for deg g <= k; this follows from
    sum_i E (d_i g)^4 <= (1-c) n E g^4 for deg g <= eps n (not proved). The odd-power trick of the sheet (p = 6, 10, ...) fails at p = 4.

## Plan and kill tests
1. Computation (decides the direction): inf of R(f) = E f^3 Lf / (d E f^4) over tails in Gauss space of dimension m = 1, 2, 3 (exact quadrature) and over
   symmetric functions on the cube (Krawtchouk). Kill test for "true": R stays above a fixed constant as d grows and does not drop when m grows.
   Kill test for "false": a family with R decreasing in d, or lower in dimension 2 than in dimension 1 by a growing factor.
2. Counterexample mechanisms: sign changes placed outside the L^4 bulk; multi-scale moduli; f^2 close to a low-degree polynomial.
3. Proof mechanisms: dips of f^2 at the zero set (Gauss), sign flips (cube), level-set decomposition of |g| in (c).
