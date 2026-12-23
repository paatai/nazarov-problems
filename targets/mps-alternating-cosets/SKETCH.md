Curated by Paata Ivanisvili

# SKETCH — N138, chains of runs in different cosets (constructor A, wave 3)

Main problem: N138. Notation: I = [-1/2,1/2], e(x) = exp(2 pi i x), u^(y) = int_I u(t) e(yt) dt, r(lambda) = rank in Lambda,
J_k = {lambda : 2^k <= r(lambda) < 2^(k+1)}, W(a) = sum |a_lambda|/r(lambda). x = distance variable at the end points t = +-1/2.

## Idea A (counterexample side: exact null vectors). Fails for chains, and it says why the inequality should be true.
Near t = +-1/2 the function f = P + e(t/2)Q looks like g_0 - sgn(x) g_1 with spec g_0, spec g_1 in the even / odd blocks. At one junction there
is an exact null pair b = |xi - xi_0|^(-1/2 + integer) (this is Ingham's example). But on a whole chain with frequencies in (0, infinity) there is
none: g_0 = sgn(x) g_1 means that g_0 + g_1, which is analytic in the upper half-plane, vanishes for x < 0. So one-sidedness kills all null
vectors, at every growth rate. Truncation of the one-junction null pair costs an L^1 norm of the size of the largest coefficient.
Periodic junction patterns do not help either: for a periodic pattern (period << rank) the inequality is
max |A_lambda| <= 2 sum_j |f^_j|, which is Ingham's L^1 inequality of 1950.

## Idea B (proof for chains). SURVIVES.
The earlier attempts needed functions Psi biorthogonal to a run, with (1) l^2 -> L^2 bounds for ARBITRARY data b and (2) frequencies only in the free
lattice points of the run. Both restrictions are unnecessary.
(1) The dual function of McGehee-Pigno-Smith only needs FLAT data |b_lambda| <= 1/r(lambda), and its error terms are flat again. For flat data the
    admissible exponents alpha of the generating function S ~ |y - xi_j|^alpha at a junction are -1/2 < alpha < 1 (S must be in l^2, b/S must be
    summable). This window has length 3/2 > 1, and alpha is free modulo 1 (one more or one fewer zero in the gap). So NO jump is critical;
    for jump 1/2 take alpha = +1/2 (not -1/2) at every junction.
(2) The spectrum is one-sided: all frequencies below lambda_1 are free. The accumulated exponents of the junctions are compensated by
    zeros on the negative half-axis at the same scale; and one can create any decay above the block k by removing zeros near -2^k.
So: E_k(y) = S_k(y) sum_(lambda in J_k) b_lambda / (S_k'(lambda)(y - lambda)), T_k^ = E_k, |T_k| <= C, ||T_k||_2 <= C 2^(-k/2), fast decay above J_k,
E_k = b on J_k and 0 on the rest of Lambda. Then F = sum_k T_k G_k with the usual damping factors, errors C eps / r(lambda).
