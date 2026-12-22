Curated by Paata Ivanisvili

# Statements for a blind reconstruction, target energy-chain-2 (problem N235)

## Setting
Let f : [0, ∞) → [0, 1] be measurable. Consider the infinite system

  u_0' = f(t) − u_0 u_1,  u_j' = u_{j−1}² − u_j u_{j+1} (j ≥ 1),  0 ≤ u_j(0) ≤ 1 for all j ≥ 0.

A *solution* is a family of locally absolutely continuous functions u_j : [0, ∞) → ℝ (j ≥ 0) that satisfies the equations for almost every t
and is bounded on finite time intervals: sup{ |u_j(t)| : j ≥ 0, 0 ≤ t ≤ T } < ∞ for every T < ∞.

*Facts that may be used without proof* (they are in the first pass on this problem, verified): there is exactly one solution; u_j(t) ≥ 0 for all
j and t; u_0(t) ≤ 3/√2 for all t ≥ 0. No bound on u_j(t) that is uniform in j and t may be assumed.

## Theorem 1
There is an absolute constant C such that for every measurable f : [0, ∞) → [0, 1] and all initial data u_j(0) ∈ [0, 1],

  sup_{j ≥ 0, t ≥ 0} u_j(t) ≤ C.

(The value of C is not specified. Only its existence, independently of f and of the initial data, is claimed.)

## Corollary 2
Let M > 0, let f : [0, ∞) → [0, M²] be measurable and let 0 ≤ u_j(0) ≤ M for all j ≥ 0. Then the solution of the same system satisfies
sup_{j ≥ 0, t ≥ 0} u_j(t) ≤ C M with the constant C of Theorem 1.

## Proposition 3 (the same system on a ring)
Let N ≥ 2, let indices be taken modulo N, and let u : [0, ∞) → [0, ∞)^N solve u_k' = u_{k−1}² − u_k u_{k+1} for k ∈ ℤ/N. Then u_k(t) → c for
every k as t → ∞, where c = ( (1/N) Σ_k u_k(0)² )^{1/2}. In particular every periodic, quasi-periodic or recurrent nonnegative solution on a ring
is constant.
