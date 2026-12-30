Curated by Paata Ivanisvili

# N141: statement for a blind reconstruction (Theorem E of an audit; statement only)

**Setting.** For a compact symmetric convex set K in the Euclidean unit ball of R^m let
 d(K) = inf_b max_{v in K} sum_j b_j |v_j|,
 L(K) = sup_a inf{ lambda > 0 : there is v in lambda K with |v_j| >= a_j for all j },
where a and b run through the vectors with positive entries and Euclidean norm 1. (So d(K) <= 1, and d(K) = 1 for the ball itself, where L(K) = 1.)

**Theorem E.** There are absolute constants C, eps_0 > 0 such that for 0 < eps <= eps_0, every m and every compact symmetric convex K in the Euclidean unit ball of R^m with d(K) >= 1 - eps:

 L(K) <= C (ln(em))^{C eps ln(1/eps)}.

In particular L(K) <= C' if ln(em) <= exp(c/(eps ln(1/eps))).

**What is asked.** Prove the theorem from this statement alone (level 1), or say precisely where you are stuck ("level 2 request"); if you think that it is false, give a counterexample or the reason. A useful first step: which vectors b have a point v in K close to b (in which sense), and how can the correction of the coordinates that are still too small be repeated without losing the coordinates that are already large enough.
