Curated by Paata Ivanisvili

# Remarks from another line of work on FD-Q3 (NOT AUDITED)

Source: the log of a second constructor (folder `targets/fdq3-counterexample` of the exchange, entries of 30 December 2026, 9:25 PT and 10:16 PT). These statements are not part of the audited text `constructor_A.md`. They are not on the sheets and not in the paper. No auditor and no blind reader has seen them.

Notation: K is a compact convex symmetric subset of the unit ball B_2^m, h = h_K, d(K) >= c. For a vector sigma of signs sigma^j is sigma with the j-th sign changed.

## 1. An exact counterexample to the "edgewise" statement (E_4)

`constructor_A.md`, Section 5, mentions a statement (E_n) that was suggested by numerical experiments: for all rates lambda_j^sigma > 0 there are probabilities kappa_s on {-1,1}^n such that for every edge {s,s^j}, with the total rates A_j(s), B_j(s) of the j-th coordinate over sigma_j = s_j and over sigma_j = -s_j,

  A_j(s) - B_j(s) = A_j(s^j) - B_j(s^j) >= B_j(s) + B_j(s^j).

**For n = 4 this is false.** Take lambda_j(sigma) = 1 for j in Bad(sigma) and 0 otherwise, with the table in `code/check_E4.py`. The table also contains numbers m_j(s) with nu_j(s) = m_j(s) + m_j(s^j) >= 0. Put

  Phi(s,sigma) = sum over j in Bad(sigma) of [ m_j(s) - nu_j(s)/4 ] if sigma_j = s_j, and of [ -m_j(s) - nu_j(s)/4 ] if sigma_j = -s_j.

If probabilities kappa_s with the property existed, then the sum of kappa_s(sigma)Phi(s,sigma) over all s and sigma would be the sum over all edges of nu (g - T/4) >= 0, because g = A - B is the same at both ends of an edge, and the total rate T of the edge is 2g + 2(B_j(s) + B_j(s^j)) <= 4g. On the other hand this sum is at most the sum over s of max_sigma Phi(s,sigma), and this number is negative; the program computes it with integers. By continuity the same holds for strictly positive rates in which 0 is replaced by a small number.

The integrator ran the program (output in `code/check_E4_output.txt`) and followed the argument above. *Consequence for `constructor_A.md`:* the numerical evidence for (E_n) stated there is misleading, and the conditional statement "(E_n) for all n implies (T)" is empty. The weaker form (S_n), in which only one global ratio is asked for, is not refuted. Nothing on the sheets or in the paper used (E_n).

## 2. "Theorem FC": flat certificates are impossible

If no v in Lambda K has |v_j| >= m^{-1/2} for all j, separation gives for every sign vector sigma a vector p(sigma) >= 0 with sum_j p_j(sigma) = 1 and h(x^sigma) < 1/(Lambda m^{1/2}), x^sigma = (sigma_j p_j(sigma))_j. Consider the Markov chain on the sign vectors that changes the j-th sign with probability p_j(sigma).

**Claim (not audited).** Let pi be a stationary law of this chain and 0 < theta <= 1. If E_pi sum_j min(p_j, 1/(theta m)) >= theta, then E_pi h(x^sigma) >= kappa m^{-1/2} with kappa = c_1^2 theta^7/(768 C_1^2), where c_1 and C_1 depend only on c.

So for every stationary law all but a small part of the sign changes happens where p(sigma) is concentrated on o(m) coordinates. The proof uses as input a statement on maps u: {-1,1}^A -> K with u(S)_j = delta S_j (j in A, |A| >= c_1|B|, for every set B of indices), which is a step in the log of the target `duality-coefficient-problem-7`, and a Gibbs potential. The integrator has **not** checked the proof or this input. The source says itself that the claim does not bound L(K) when the active coordinates move.
