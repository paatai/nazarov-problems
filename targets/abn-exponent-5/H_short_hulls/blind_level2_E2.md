Curated by Paata Ivanisvili

# Statements to be proved without reading LEVELS_ONLY_E.md
Definitions: u_T, M_T = 2max u_T, w_T(K) = 2max_K u_T, H_T = |hull T|; a window J of T is the hull of consecutive components, ω(J) the largest level of the components outside J (0 for J = hull T), Γ(J), μ(J) the total length of the gaps, the measure of T outside J. Allowed: Lemma 13 of near_intervals.md ((S1), (S3)); Theorem 1, Lemma 2 of FEW_COMPONENTS_E.md (levels are decreasing and jointly convex in the gaps; joining components does not lower levels).
1. If |S| = |T| = 1, M_S ≤ M, H_S ≤ H and 2A(S,T) > 1, then M_T > 1/H and ω(J) > (M/H)(Γ(J)−η+μ(J)) for all windows J, η = H_T−1/M > 0. ("T is failing".)
2. Let T be failing, G = Γ(J)−η > 0. Then (M/H)G/2 < V_2(m;G/4) for some m ≤ μ(J), where V_2(m;c) is the level of the right one of two intervals of lengths 1−m, m with gap c.
3. Let Φ be a nondecreasing step function on [0,μ̄] that satisfies the closure conditions (Q0), (Q1), (Q2) (explicit inequalities for unions of at most three intervals; they may be read in Section 4). Then Γ(J)−η ≤ Φ(μ(J)) for every failing T with ANY number of components and every window J with μ(J) ≤ μ̄. (Induction on the number of components outside J.)
4. Let a be a component of maximal level of a failing T, R(m), L(m) the total lengths of the gaps on the right, left of a with more than m of the mass of T beyond them. Then R(m_1)+L(m_2) ≥ 1/M−1−Φ(m_1+m_2), and 1/H is less than the level of the middle block of a union [y_2|L(m_2)|1−y_1−y_2|R(m_1)|y_1] for some y_1 ≥ m_1, y_2 ≥ m_2.
5. (Computer) For the listed pairs (M,H) there is a table Φ with (Q0)–(Q2), and the conditions in 4 have no solution. Hence: |S| = 1, M_S ≤ M, H_S ≤ H imply A(S,T) ≤ ½|T| for all finite unions T.
