Curated by Paata Ivanisvili

# Statements for a blind reconstruction, part 2 (problem N210, saturated case in the plane)

## Setting
Sites of Z^2 are open with probability p, closed with probability q = 1-p, independently. A path is a finite sequence of distinct sites with successive sites at
Euclidean distance 1; it is open if all its sites are open. N_n is the number of open paths with n sites that start at 0.

## Statement D
There is an absolute constant q_0 > 0 with the following property. For every q in (0, q_0] there are delta > 0 and n_0 such that for all n >= n_0
        P( 1 <= N_n <= 2^{delta n} ) <= e^{-delta n}.

## Statement D' (consequence, using a verified reduction)
Let (w_x) be i.i.d. on Z^2 with finitely many values and P(w_0 = largest value) >= 1-q_0. Let N_n^max be the number of paths s with n sites and s_1 = 0 that maximise the sum of w over s.
Then there is delta > 0 with P( N_n^max <= 2^{delta n} ) <= e^{-delta n} for all large n.
(Verified reduction: for laws whose largest value has probability >= 0.99 this statement is equivalent to Statement D for p = P(w_0 = largest value).)

## Statement F (deterministic)
Let s be a path in Z^2, and let every site be open or closed, all sites of s open. A *bump* of s is a step (u,v) of s with a unit vector e orthogonal to v-u such that u+e and v+e are open and not in s. A
*free turn* is a site y = s_i with s_{i-1}, s_{i+1} not on a line with y, such that y* = s_{i-1}+s_{i+1}-s_i is open and not in s. Let o be an open site that is not in s, has no closed neighbour and has a neighbour in s. Assume that
s has no bump whose unit square {u,v,u+e,v+e} contains o and no free turn with y* = o, and that no site at distance <= 2 from o is the first or last site of s. Then all four neighbours of o are in s.

## Statement G (longest traces)
For a square Q of side K let m(Q) be the maximum of |s cap Q| over all paths s in Z^2 whose first and last sites are outside Q and whose sites in Q are open. Let K_0 be an integer and for such a path let X_Q(s) be the number of K_0 x K_0 squares B in Q such that there is a path t != s
with |t| = |s|, t_i = s_i whenever s_i is not in the interior of B, and t_i in the interior of B and open whenever s_i is in the interior of B. Let m^h(Q) = max(|s cap Q| - hX_Q(s)) over the same paths. Then for every q in (0, q_0] there are K_0 and h > 0 with
        lim_{K -> infinity} E m^h(Q)/K^2 < lim_{K -> infinity} E m(Q)/K^2.
