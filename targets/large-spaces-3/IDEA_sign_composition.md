Curated by Paata Ivanisvili

# Idea (22 December 2026): composition with a sign field. Keeps (D), can increase L(K), but iteration stays bounded (killed)

Data: K = conv(+-W) in the unit ball of L^2(Omega) (finite probability space, target 1), W a finite set such that for every b >= 0 some v_b in W has int b|v_b| >= c|b|_2.
New space Omega+ = Omega' x Omega, sign field sigma : W x Omega' -> {+-1} (our choice),
K+ = conv{ +- V_{beta,s} }, V_{beta,s}(w',w) = beta(w') sigma(s(w'),w') s(w')(w), beta >= 0, |beta|_2 = 1, s : Omega' -> W arbitrary.
Facts (checked by hand):
1. (D) holds for K+ with the SAME constant c (take beta(w') = |b(w',.)|_2, s(w') = v_{b(w',.)}).
2. If u(w',.) = sum_v sigma(v,w') lambda_v(w') v, the norm of u in K+ is the infimum over lambda of | |lambda^+(w')|_1 |_{L^2} + | |lambda^-(w')|_1 |_{L^2}.
3. L(K) <= L(K+) <= sqrt2 L(K); strict increase is possible. Example: Omega = 3 points of mass 1/3, v1 = sqrt(3/2)(1,1,0), v2 = sqrt(3/2)(0,1,1): c = 1/2, L(K) = 1.633,
   two values of the relative sign of v1, v2: L(K+) = 1.868. So L is not determined by d, and L can be increased at fixed d.
4. KILL: let L_unc(W) = inf{ sum |mu_v| : |sum_v eps_v mu_v v(w)| >= 1 for all w and all signs eps }. With the constant selections s = v and the coefficients mu_v one fixed unconditional solution of W solves
   every iterate, so L(K_k) <= L_unc(W) for all k. Iteration from a fixed W cannot give L -> oo.
5. What would be needed: W_n with (D) constant c fixed and L_unc(W_n) -> oo, and a proof that the iterates approach it. For "flat" functions only this is easy (types p_tau in {0,1}^q with zero sets of density 1-c:
   L_unc >= 2^{(1-c)q}, and L >= (1-c)q for signed types), but functions for targets on small sets must be added to keep (D), and with them the problem is solvable again with a bounded constant
   (partition into S_tau = A_tau minus the earlier A's). Any example must make the functions for small sets spill over at every density between exp(-Lambda^C) and c^2.
