Curated by Paata Ivanisvili

# N054, blind file 1c, LEVEL 2: statements of the key lemmas (no proofs)

To be opened only after you have written down what you can prove without it. Every statement of Part B has to be proved in your report, or named as a gap. Part A contains statements that other readers (parts 1a, 1b) reconstruct; you may use them as black boxes. You may change the lemmas. Your question (U) is the right one: it is enough to prove it when (phi,psi) is the item constructed in [T2].

## Part A (black boxes)

**A1 (windows; holds for every embedding Z in C of every flat surface with a half-turn).** For a.e. x_0 in M and EVERY s_0 in R let R_r(s,t) = phi_{s_0+rs}psi_{rt}x_0, z_0 = Z(phi_{s_0}x_0), Q_N = (-N,N)^2. There are numbers b_r not 0, b_r -> 0, b_{eta r}/b_r -> eta uniformly for 1/2 <= eta <= 1, such that for every N, as r -> 0:
 (i) z^r := (Z o R_r-z_0)/b_r -> s+it in measure on Q_N;
 (ii) there are U_r in Q_{2N} with |U_r /\ B(0,N)| -> 0 on which R_r is injective and preserves the measure up to the factor r^2, with int int_{U_r}|d_s z^r-1|^2 ds dt -> 0, and z^r(U_r) covers B(0,N) up to area o(1).
The same holds at psi_{t_0}x_0 for every t_0. Moreover Z_phi is not 0 a.e., Z is injective modulo iota, also at the points phi_{s_0}x_0 of typical orbits: if phi_{s_0}x_0 and phi_{s_0'}x_0' have the same image under Z, x_0, x_0' typical, then these points are equal or exchanged by iota.

**A2 (the item of [T2] and its approximation).** nu = g H^1|_E, direction theta outside of a countable set. There are elementary solutions nu_n without atoms with ||nu_n-nu|| <= 2^{-n}, F_n = Cc nu_n -> F a.e. An F_n-line is a maximal curve dz/ds = 1/F_n outside of the arcs of nu_n. V = {x in E : Re g(x) > 0} x {above, below} with the flux dv = pi|Re g|dH^1. For v in V: Z_n(s,v), 0 < s < L_n(v), the F_n-line that starts at v; for a subsequence Z_n -> Z a.e., L_n -> L in measure; Z(.,v) is absolutely continuous on [0,L(v)], Z_s = 1/F(Z), it starts at v and ends at a point T(v) of {Re g < 0} x {above, below}. The curves Z(.,v) cover {F not 0} up to a null set, simply, with |F|^2dA = ds dv. phi follows them in the sheet 1 forwards and in the sheet -1 backwards and changes the sheet and the side of E at their ends.

**A3 (cuts).** There are W_j in W^{1,2}(C) with compact support, 0 <= W_j <= 1, W_j -> 1 a.e., int_{W_j>0}|F|^2dA < oo, int|grad W_j||F|dA+|nu|({W_j <= 9/10}) -> 0, and for ||nu_n-nu|| -> 0 functions W_{j,n} <= W_j of the same kind with int_{W_{j,n}>0}|F_n-F|^2dA -> 0 (n -> oo).

**A4 (good lines and neighbours).** For a.e. v in V, k >= k(v), r < r(v,k), n >= n(v,k,r): all v' at flux distance < r from v but a set of measure C 2^{-k/2}r are "good" (their F_n-lines start and end in the same small boxes as that of v, on the same side of E), so two good F_n-lines v_1 < v_2 bound, together with two short arcs near their end points, a domain D that contains most of the F_n-lines between them.

## Part B (to be proved)

**B1 = (U).** Let phi', psi' be flows on M = {F not 0} x {1,-1} such that (M,phi',psi',iota) is a flat surface with a half-turn and Z(z,+-1) = z is an embedding of it with Z_{phi'} = 1/q, Z_{psi'} = i/q, q(z,+-1) = +-F(z). Then phi' = phi and psi' = psi a.e. (Nothing is assumed about the changes of the sheet along the orbits of phi'.)

*Steps of one proof.*
 (a) For a.e. x the orbit a -> Z(phi'_a x) meets E only finitely often in bounded times.
 (b) The number of the crossings of phi'_a x, 0 < a <= 1, with an F_n-line, integrated over x in M and over the lines (with respect to the flux dv_n) that stay in {W_{j,n} > 0}, is at most 2 int_{W_{j,n}>0}|F_n-F||F|dA -> 0. [Im int F_n dz is constant on the F_n-lines.]
 (c) An orbit of phi' stays on one line Z(.,v) until it comes to an end point of this line. [Otherwise many orbits of phi' leave the thin domain D of A4 although they hardly cross its two long sides.]
 (d) On this line it does not turn back: phi'_a x = phi_a x until the end of the line.
 (e) At the end point it goes over to the line on the other side of E in the other sheet, as phi does.

**B2.** Uniqueness of the item (Claim 1) and Claim 2 from B1 and from the injectivity of Z in A1.
