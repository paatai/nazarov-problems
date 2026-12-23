Curated by Paata Ivanisvili

# N203 — statements for a blind reconstruction, part 2 (constructor A2, trace-reconstruction-order)

Version of 22 December 2026. Definitions, hypotheses and conclusions only. (Part 1: `blind_statements_A.md`, frozen.)
All logarithms are natural; Bin(N, 1/2) is the binomial law (Bin(0,1/2) = 0); q in (0,1) is a deletion probability, p = 1 - q.

## Theorem O1 (two-point statistics of a rigid motif under a binomial shift)

Let L >= 1, sigma in {-1,0,1}^L with sigma != 0, extended by 0 outside {0, ..., L-1}, and chi = |sigma|. Let Y ~ Bin(N, 1/2).
For integers h, D put

    g_1(h) = E sigma(h - Y),     g_2(h, D) = E[ sigma(h-Y) chi(h+D-Y) + chi(h-Y) sigma(h+D-Y) ].

Then there are an absolute constant c_* > 0 and N_0(L) such that for all N >= N_0(L)

    max( max_{h in Z} |g_1(h)|,  max_{h in Z, D >= 1} |g_2(h, D)| ) >= c_*/N.

Moreover, if Sum_z sigma_z z^i = 0 for i = 0, ..., s-1, where 1 <= s <= L-1, then max_h |g_1(h)| <= C_{L,s} N^{-(s+1)/2} with
C_{L,s} depending only on L and s.

## Lemma O2 (cost of hiding a shift)

For every word w in {0,1}^m (m >= 1) and every integer k >= 1, the laws Tr(w^k), Tr(w^{k+1}) of the traces of w^k and w^{k+1}
under deletion probability q satisfy

    1 - TV(Tr(w^k), Tr(w^{k+1})) <= 4(2k+1) q/(mp).

## Model M (composition with independent shifts)

Depth b >= 1. For each level j = 1, ..., b: a nonzero sigma^(j) in {-1,0,1}^{L_j} (extended by 0; chi^(j) = |sigma^(j)|), an
integer window size w_j >= 1 and an integer N_j >= 1. The root has level b; every vertex of level j >= 1 has w_j children,
with labels 0, ..., w_j - 1, which are vertices of level j-1; vertices of level 0 are leaves. Every vertex I of level j >= 1 has
the shift Y_I = Y'_I - floor(N_j/2) + floor(w_j/2) with Y'_I ~ Bin(N_j, 1/2); all Y'_I are independent. The root has type
tau in {+1,-1}; the child with label h of a vertex I of level j and type t_I has type
1 - chi^(j)(h - Y_I) + sigma^(j)(h - Y_I) t_I (which is +1 or -1). A leaf v of type t_v has n_v = (1 - t_v)/2. For a finite
set S of leaves,

    c(S) = E[ Prod_{v in S} n_v | tau = +1 ] - E[ Prod_{v in S} n_v | tau = -1 ].

## Proposition O3

In model M let c_* be as in Theorem O1, beta_0 = 1/2 and beta_j = (c_*/(2N_j)) beta_{j-1}^2 (j = 1, ..., b). Suppose that for
every j: N_j >= N_0(L_j), w_j >= 4 sqrt(N_j) + 2L_j + 8, and |E sigma^(j)(h - Y)| <= beta_{j-1} c_*/(4N_j) for all integers h,
where Y ~ Bin(N_j, 1/2). Then there is a set S of 2^b leaves with |c(S)| >= 2 beta_b.

## Corollary O4

Assume the hypotheses of Proposition O3. Let (Z_v) be independent random variables indexed by the leaves, defined on a
probability space with law Q, with E Z_v = 0 and E Z_v^2 = eps_0 <= 1, and put
G_tau = Sum_S P(all v in S have n_v = 1 | tau) Prod_{v in S} Z_v (finite sums over sets S of leaves). Then

    || G_{+1} - G_{-1} ||^2_{L^2(Q)} >= 4 beta_b^2 eps_0^{2^b}.

If moreover S_0 < S_1 < ... < S_b are numbers with w_j <= S_j/S_{j-1}, N_j <= w_j^2, S_j >= S_{j-1}^2 for all j, and
eps_0 = S_0^{-d} with d >= 0, then || G_{+1} - G_{-1} ||^2_{L^2(Q)} >= S_b^{-d-2(b+1)} (c_*/4)^{2^{b+1}}.

## Model M' (shared offsets)

As model M, except for the shifts. The root R has Y_R = Y'_R - floor(N_b/2) + floor(w_b/2), Y'_R ~ Bin(N_b, 1/2). Every vertex
P of level j+1 >= 2 has an offset V_P ~ Bin(M_j, 1/2) (M_j >= 0 an integer), and every child u of P (of level j) has the shift
Y_u = V_P + H_u - floor(M_j/2) - floor(N_j/2) + floor(w_j/2) with H_u ~ Bin(N_j, 1/2). All Y'_R, V_P, H_u are independent.
Types, n_v and c(S) as in model M.

## Proposition O3'

In model M' assume that for every level j: sigma^(j) satisfies Sum_z sigma^(j)_z z^i = 0 for i = 0, ..., s_j - 1 with
2 <= s_j <= L_j - 1; N_j >= N_1(L_j) for a suitable N_1(L) depending only on L; and w_j >= 8 sqrt(M_j + N_j) + 2L_j + 8. Let
eta_j = C_{L_j,s_j} N_j^{-(s_j+1)/2} (constants of Theorem O1), lambda_j = c_4 (M_j + N_j)^{-1/2} N_j^{-3/2} with a suitable
absolute constant c_4 > 0, k_0 = 1/4 and k_j = (1/4) k_{j-1}^2 lambda_j. Suppose

    4 eta_j^2 <= (1/4) k_{j-1}^2 lambda_j for 1 <= j <= b-1,   and   2 eta_b <= k_{b-1} c_*/(2N_b).

Then there is a set S of 2^b leaves with |c(S)| >= k_{b-1} c_*/N_b.

## Corollary O4'

Assume the hypotheses of Proposition O3', and let G_tau, eps_0 be as in Corollary O4. If S_0 < ... < S_b are numbers with
M_j + N_j <= w_j^2, w_j <= S_j/S_{j-1}, N_b <= S_b, S_j >= S_{j-1}^2, and eps_0 = S_0^{-d}, then

    || G_{+1} - G_{-1} ||^2_{L^2(Q)} >= S_b^{-d-2(b+2)} exp(-C 2^b)

with an absolute constant C.
