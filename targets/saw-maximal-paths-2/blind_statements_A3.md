Curated by Paata Ivanisvili

# Statements for a blind reconstruction, part 3 (problem N210, saturated case in the plane, every p above the critical value)

## Setting
Sites of Z^2 are open with probability p, closed with probability q = 1-p, independently; p_c = p_c^site(Z^2). A path is a finite sequence of distinct sites with successive sites at Euclidean distance 1; it is open if all its sites are open. N_n is the number of open paths with n sites that start at 0.

## Statement E
Let p_c < p < 1. There are delta > 0 and n_0 such that for all n >= n_0
        P( 1 <= N_n <= 2^{delta n} ) <= e^{-delta n}.

## Statement E' (consequence, using a verified reduction and part 1)
Let (w_x) be i.i.d. on Z^2 with finitely many values and P(w_0 = largest value) != p_c. Let N_n^max be the number of paths s with n sites and s_1 = 0 that maximise the sum of w over s. Then there is delta > 0 with P( N_n^max <= 2^{delta n} ) <= e^{-delta n} for all large n.
(Known: Statement E' for P(max) < p_c, part 1. Verified reduction: if the largest value percolates, Statement E' for the law of w_0 is equivalent to Statement E for p = P(w_0 = largest value).)

## Statement J (curves with few open sites)
A *curve* is an arc or a Jordan curve in the plane that meets the edges of the lattice only in lattice sites; T(gamma) is the number of open sites on gamma. Let p_c < p < 1 and 0 < theta < 1/100. With probability tending to 1 as K -> infinity the following holds for a box Q of side K. Let S be the concentric square of side (1-4 theta)K or (1-10 theta)K. There is a closed curve J in Q,
within distance theta K of the boundary of S and around the centre of Q, such that for every arc gamma with its end points on J and all other points in one component of the complement of J, and with at most 5 open sites besides the end points, one of the two open arcs into which the end points divide J has at most as many open sites as gamma has besides its end points.

## Statement K (linking, deterministic)
Let J be a closed curve with the property in Statement J (for arcs in its interior), and let U_0,...,U_k, k >= 1, be disjoint open paths without sites in the interior of J, such that both ends of U_1,...,U_{k-1}, the last site of U_0 and the first site of U_k lie on J, and these 2k sites are different. Then there are k disjoint open paths, whose sites except their end points are in the interior of J, which
together with U_0,...,U_k form one path from the first site of U_0 to the last site of U_k. Each site v of these k paths can be joined to J by an arc with at most 2 open sites (v included).

## Statement L (comparison with the longest trace)
For a square Q of side K let m(Q) be the maximum of |s cap Q| over all paths s in Z^2 whose first and last sites are outside Q and whose sites in Q are open. Let p_c < p < 1, 0 < theta < 1/100. With probability tending to 1 as K -> infinity: for every such path s that visits a site of Q at distance > 3 theta K from the complement of Q there is another such path s'' with the same first and last site, with the same
sites and steps outside Q and the same steps between Q and its complement, and with |s'' cap Q| >= m(Q) - 25 theta K^2.

## Statement G' (longest traces)
Statement G of `blind_statements_A2.md` holds for every q = 1-p with p_c < p < 1.
