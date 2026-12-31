Curated by Paata Ivanisvili

# N131, finite unions of intervals, small defects: level 2 (statements of key lemmas, no proofs)

Notation as in the level 1 file. T_e = T+[-e,e]. K, K' = long components, normalized to length 1. These statements may be used as a plan; everything that you use has to be proved, or marked "quoted (level 2)".

**For Statement II (all distances, any number of shells).**
S1 (*lemma on sequences*). Let c_1 >= c_2 >= ... >= 0, only finitely many different from 0, M_k >= 0, P >= 1 an integer, N(w) = #{k : c_k > w}, and suppose c_k <= w+M_k(P+N(w)) for all k and all w >= 0. Then c_{2P} <= 8 sum M_k. [So the total mass enters once, not once per shell.]
S2 (*selection*). Go through the components of T (or of S far from J) in the order of decreasing contents and select those that have at least a fixed distance from all components selected before; c_k = the contents of the selected components. For a selected component of S at a distance >= s from J: c_k <= w+C m_k(P+N(w)) with m_k = the mass of S near this component, and |T'| for the rest T' of T of contents > w is bounded by C(P+N(w)); the sets near different selected components are disjoint.
S3 (*more than Statement II*). J may be any finite union of intervals, B = max{1, |J+[-3s,3s]|/8}, |S \ J| <= c eta s min{eta,s}/B; and also: the components of T with contents > eta/2 lie in at most C B max{1/eta,1/s} intervals of length C(1+1/s).

**For Statement III.**
S4 (*bounded hulls*). For every X >= 2 there are eta_0, r > 0, depending only on X: if S is contained in K+[-X,X], T in K'+[-X,X], |S \ K|, |T \ K'| <= eta_0, and (H_{#S+#T}) holds, then A(S,T) <= |S||T|/2-.001(f+f'), f = |{x in S : dist(x,K) > r/2}|, f' in the same way for T. [Plan: remove the light components of both sets once; the heavy ones lie in a bounded number of clusters; cut the function in frequency at the clusters; compare the gain of the two reflections (of S and of T): a cluster of mass m at the distance p from K costs at most m(a(p)+b(p))/2 < m with a <= .84 for p <= 3/2 and a+b <= 1.985 for p >= 3/2.]
S5 (*pieces near K*). If all components other than K, K' lie at distances <= r (absolute, small) from K, K' and have small mass, then A(S,T) <= |S||T|/2-.001(d(S)+d(T)) under (H).
S6 (*number n of unit intervals in the place of the hull*). S4 holds with "S and T are each covered by n intervals of length 1, anywhere" and eta_0 = eta_0(n). Reason: |T_e| <= n(1+2e) replaces |T_e| <= |T|+2e#T.
S7 (*number of heavy far components*). |S| = |T| = 1, both defects <= d_0, 2A(S,T) > 1, (H); c = the largest content of a far component of both sets, g = the measure of all far components. Then g <= 13c, and for every kappa in (0,1): if g <= g(kappa), the far components with contents > kappa c lie in at most C/kappa^2 unit intervals. [From S1, S2 for both sets together.] So S6 can be used with an absolute n after the removal of the light components.
S8 (*from the main part back to the defect*). Let |S|, |T| <= 1, hulls <= h, 0 <= c <= 1/2, 2A(S,T) > 1-c, J the hull of some consecutive components of S, e = |J \ S|, |S \ J| <= mu < 1/(12h^2). Then (1-c)/(2m(T)) <= 1+e+(12h^2 mu)^{2/3}.
S9 (*end of the proof*). Fill the small gaps near the maximum point ("windows" J_S, J_T; by (Position of the mass) the added measure e_S, e_T is <= D^3, D = max of the defects), apply S4 to S6 to the filled sets: 1 < (1+e_S)(1+e_T)-.0018(d(S^#)+d(T^#)); so the defects of the filled sets are <= C D^3; then S8 gives D <= C D^{3/2}, a contradiction for small D.
