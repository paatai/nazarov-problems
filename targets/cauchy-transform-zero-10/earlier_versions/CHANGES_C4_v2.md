Curated by Paata Ivanisvili

All changes after n054_C4_audit_hostile.md. Everything that is not listed is identical.

# constructor_C4_point_charges.md -> constructor_C4_v2.md

**1. First lines** (status)
*Old:* *Status: written by one constructor, checked by nobody else yet; tested numerically (code/test_point_charges.py).
*New:* *Status: version 2. Version 1 (constructor_C4_point_charges.md, md5 337037921e0294d7529595b49df0ad58) has a hostile audit (VALID; one remark changed) and a blind reconstruction of level 1; tested numerically (code/test_point_charges.py, code/test_C4_constants.py).

**2. Section 5, Remark (4)** (Fix 1)
*Old:* There is no such theorem for them: if all m_j > 0 and the sum of m_j m_l|x_j|/|x_j-x_l| is finite, then (0.1) gives 0 = sum_j m_j x_j sum_{l not j}m_l/(x_j-x_l) = (1/2)sum_{j not l}m_j m_l > 0.
*New:* For them this text decides nothing. If all m_j > 0 and the sum of m_j m_l|x_j|/|x_j-x_l| is finite, then (0.1) gives 0 = sum_j m_j x_j sum_{l not j}m_l/(x_j-x_l) = (1/2)sum_{j not l}m_j m_l, so there is only one charge. Without this summability there are infinite sets of positive charges in equilibrium, for example x_j = tanh(ju), m_j = 1/cosh(ju), j in Z, u > 0 [1/(x_j-x_l) = cosh(ju)cosh(lu)/sinh((j-l)u); found by the auditor]. Whether the sets of positions of positive charges in equilibrium form a Borel set is not decided here.

# constructor_C1_addendum.md -> constructor_C1_addendum_v2.md

**1. First lines** (status)
*Old:* *Status: written after the version of 3:54 PM PT was frozen; checked by nobody else yet.*
*New:* *Status: version 2 (version 1: md5 9753884d1cb8b215686c96f7c1484e4b), with the fixes of a hostile audit (Theorem C3: VALID WITH FIXES).*

**2. Theorem C3, statement** (Fix 2)
*Old:* So BAL is a complete analytic set.*

*New:* So BAL is a complete analytic set.*
Here an embedding Z' is called balanced if there is nu' in SOL with Cc nu'(Z'(x)) = eps(x)/Z'_phi(x) for a.e. x in M and Cc nu' = 0 a.e. off Z'(M). If M is connected, this is the definition of C1, since then (N_e) holds for every embedding ([2], 5.1), and [2], Theorem 5(a), gives exactly one such measure.


**3. (b), elementary measures** (Fix 2)
*Old:* They form a standard Borel space, and
*New:* They form a standard Borel space (coded by the arcs as C^1 embeddings of [0,1], the atoms and the polynomials), and

**4. (b), bracket** (Fix 2)
*Old:* [For subsequences, which may depend on theta: [2], 3.1 and 3.2, and [1], Lemma 7. If the whole sequence did not converge for uncountably many theta, we choose for these theta subsequences that stay away from the flows of the surface of e^{i theta}nu; but for all of these theta but countably many a further subsequence converges to flows of an item of e^{i theta}nu, and these are unique by [2], 3.5, a contradiction.]
*New:* [[1], 3.13, first part, and [2], 3.3; the proof of 3.7 in [1] allows any choice of the subsequences.]

**5. (c), bracket** (Fix 2)
*Old:* [By [2], Theorem 5(a), the measure of (M_nu,iota,eps,Z') is the only one with this property; the embedding is balanced iff it is in SOL.]
*New:* [This is the definition of a balanced embedding.]

**6. Section 2** (Fix 3)
*Old:* The construction of C1 cannot be copied: it uses
*New:* I do not know how to copy the construction of C1: it uses

**7. Section 2** (Fix 3)
*Old:* one has (Cc nu)^2 = sum_j m_j^2/(z-x_j)^2, without simple poles.
*New:* one has (Cc nu)^2 = sum_j m_j^2/(z-x_j)^2, without simple poles (if the double sum diverges, simple poles can occur at limit points of the atoms: for x_j = tanh(ju), m_j = 1/cosh(ju), M = sum m_j one has (Cc nu)^2 = sum_j m_j^2/(z-x_j)^2+(M^2-sum_j m_j^2)/(z^2-1)).

**8. Section 2, last lines** (Fix 1)
*Old:* no such theorem; with the summability just named only a single charge is in equilibrium (C4, Remark (4)).
*New:* not decided in C4 (C4, Remark (4)).

**9. Section 3, title** (Fix 4 (a))
*Old:* **What is known on solutions with atoms.**
*New:* **What is known on complex solutions with atoms.**

**10. Section 3** (Fix 4 (b))
*Old:* The same is true for point charges alone. For finitely many points it is linear algebra whether they can carry charges, all different from zero, in equilibrium. For infinitely many points no Borel condition on the positions decides it, not even on a line.
*New:* For point charges alone there is a similar result on the positions: for finitely many points it is linear algebra whether they can carry charges, all different from zero, in equilibrium; for infinitely many points and real or complex charges of finite total variation this is again a complete analytic question, even for bounded sets of isolated points on a line.

**11. Section 3** (Fix 4 (c))
*Old:* with one end, near which the sign has no jumps, a balanced embedding always exists;
*New:* with one end a balanced embedding always exists: send the end point to infinity;

**12. Section 3, last sentence** (Fix 4 (d))
*Old:* *Not covered by this paragraph:* the same question for positive measures and folded combs with atoms.
*New:* *Not covered by this paragraph:* positive measures; for them it is not known which folded combs with atoms have a balanced embedding, and nothing is proved here on the sets of positions of positive charges. [This paragraph is replaced by SHEET_paragraph.tex.]

**13. Section 3, label** (Fix 4 (e))
*Old:* With atoms a complete list up to one equation at every atom, and a proof that
*New:* With atoms a complete list up to one equation at every atom and, for complex measures, a proof that
