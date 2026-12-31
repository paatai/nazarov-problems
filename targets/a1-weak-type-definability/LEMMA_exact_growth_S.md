Curated by Paata Ivanisvili

*Version 2 (30 December 2026, 14:17 PT): hypothesis (d4) added (hostile audit, issue I5). This lemma is NOT used in the final chain: both certificates check the function with exact growth directly.*

# Exact growth for the outer supersolution: a LOCAL lemma with node conditions (constructor S, for E and P, 30 December 2026)

**Idea in one line.** A(u) = u-u^2 is the infimum of its tangents T_m(u) = m^2+(1-2m)u = A(u)+(u-m)^2. If the inflated source is exactly the polygon gamma = min of the tangents at the cell midpoints m_i, then the inflated function has ALREADY the exact growth at every midpoint; the excess e(u) = gamma-A = (u-m_i)^2 lives in small separate intervals J_i around the nodes, it is removed there by a purely local change of F and of the level functions, and this costs nothing as soon as the level functions have been scaled down by two octaves.

**Setting.** Nodes u_i (decreasing), m_i in (u_{i+1},u_i) with u_i = (m_{i-1}+m_i)/2 (uniform grid: midpoints; gamma(u_i) = A(u_i)+D^2/4. Where the step changes from D to D/2 insert one cell of length 3D/4, or let m_i alternate). gamma(u) = A(u)+(u-m_i)^2 on [u_{i+1},u_i]. F = outer supersolution, bilinear on the cells, with level functions Gh (one global biconcave Gh >= F, Gh(u',0) >= p(1-u'), Gh(0,v) >= p(1-v), for every jump; D(u;v+,v-) := F(u,v)-F(u,v+)/2-Gh(u,v-)/2 >= 0, v = (v+ +v-)/2, p = uv+, also for real u). For a concave function drop = (slope before)-(slope after) >= 0.
For a node i let J = (m_i,m_{i-1}), e(u) = gamma-A on J, e_i = max_J e = (u_i-m_i)^2, k_i = 2(m_{i-1}-m_i) (= drop of gamma and of e at u_i), V = V_i a node height (it may be different for every i, because e = 0 at the ends of J), l1(v) = 0 for v >= V, = V-v on [V/2,V], = l1(2v)/2+v for v <= V/2 (so l1(V/2) = l1(V/4) = V/2; l1 is concave on [0,V]). For w in [V/4,2V] let **M_w(v) = (v/w)l1(w) for v <= w, = l1(v) for v >= w** (M_w = 0 if w >= V).
 **F~ = F-e(u)l1(v) for u in J_i, v <= V_i (and symmetric), F~ = F elsewhere.**

**Lemma X.** Suppose for the nodes i in question, u in J_i:
 (a) F(u,v/2) = F(u,v)/2+gamma(u)v/2 for v <= 2V;
 (b) drop_u F(u_i,v) >= k_i l1(v) for v <= V; (c) drop_v F(u',V/2) >= e_i for u' = u_{i-1},u_i,u_{i+1};
 (d) for every jump at u in J_i with **V/2 < v+ <= 2V** there is a node height w such that
  (d1) drop_u Gh(u_i,v) >= k_i M_w(v) for all v <= V;  (d2) drop_v Gh(u',w) >= 2e_i, and drop_v Gh(u',V/2) >= e_i if w < V/2 (u' = u_{i-1},u_i,u_{i+1});
  (d3) **D(u;v+,v-) >= e(u)[l1(v)-l1(v+)/2-M_w(v-)/2] for all v- >= 0;**
  (d4) [version 2, issue I5 of the audit] for V/2 < v+ <= V: w <= V, and if w < V, then drop_v at the height V of the function (Gh(u',.) below V, F(u',.) above V) is >= e_i for u' = u_{i-1}, u_i, u_{i+1}. (Automatic if Gh = F at the heights in [w,V] on the two cells at u_i: by (a), (c) the drop of F at V is the same as at V/2, hence >= e_i. So it holds if w is the contact vertex.) It is used for the scaled functions Gh_n at the height 2^-n V;
 (e) for v+ in 2^-n(V/2,V], n >= 1, the level function of F is on J_i the scaled one: Gh_n(u',v) = 2^-n Gh(u',2^n v)+n gamma(u')v for v <= 2^-n V, and Gh_n = F for 2^-n V <= v <= V;
 (f) for horizontal jumps z+- = (u+-,v), v <= V, u in J_i, q = u+v: either F(z)-F(z+)/2-Gh(z-)/2 >= e_i l1(v), or z- lies in the contact zone of Gh (Gh = F at the heights >= w on the cells next to u-, w <= v) and (d1), (d2) hold for Gh with this w at the node next to u-.
*Then F~ is an outer supersolution, and it has the exact growth F~(u,v/2) = F~(u,v)/2+A(u)v/2 for all real u in J_i, v <= V.*
*Proof.* Growth: l1(v/2) = l1(v)/2+v/2 for v <= V. F~ is concave in u by (b) (inside the cells -e'' < 0), in v by (c) and scaling (l1 has the drop 1 at V/2, V/4,...; at V the kink of -e l1 is concave).
 *Level function for a jump at u in J_i:* **G~(u',v) = Gh(u',v)-[e(u')-(u'-u)^2]^+ M_w(v) for u' in J_i, = Gh elsewhere.** On each half of J_i the bracket is (u'-m)^2-(u'-u)^2 = (u-m)(2u'-m-u), AFFINE in u'; at u_i it has the drop k_i; at the ends of J_i it is <= 0. So by (d1) both functions in G~ = min(Gh,Gh-[..]M_w) are concave in u', and G~ = Gh near the ends of J_i. In v: M_w has the drops l1(w)/w-l1'(w+) <= 2 at w and 1 at V/2; use (d2). G~ >= F~ since M_w <= l1; G~(u',0) = Gh(u',0). At u' = u the bracket is e(u), so F~(u,v)-F~(u,v+)/2-G~(u,v-)/2 = D-e(u)[l1(v)-l1(v+)/2-M_w(v-)/2] >= 0.
 *n >= 1:* put M^n(v) = 2^-n M_w(2^n v)+n v for v <= 2^-n V, = l1(v) above. (d1), (d2) for Gh_n, M^n follow from (d1), (d2), (b), (c) [drop_u of n gamma v is n k_i v; M^n has the drop 1 at 2^-n V], and the bracket in (d3) is multiplied by 2^-n exactly, because v-v+/2-v-/2 = 0. *Horizontal jumps:* in the first case use Gh; in the second case G~ with u- in place of u has G~(z-) = F~(z-), and the inequality is concavity of F~. QED

**What the program has to check, and why it is easy.**
1. (d1) is AUTOMATIC if the level functions for v+ <= 2V are obtained by scaling (at least) two octaves: then Gh(u',v)-2 gamma(u')v is concave in u', and M_w(v) <= 2v. So: take V_i two octaves below the last octave in which hulls are really computed. No extra room is needed at the points with horizontal excess.
2. (d3) for real u: with a = u_i-m, b = m-u_{i+1}, a+b = D, Br = l1(v)-l1(v+)/2-M_w(v-)/2: the old pair condition with g_i' = g_i-a^2Br, g_{i+1}' = g_{i+1}-b^2Br, m' = [cross/2-D^2Br]^+/4. At v- = 0: Br = v+/2 (v+ <= V), g_i = a^2v+/2, cross = D^2v+: everything balances exactly, no slack is needed. For contact jumps (v- >= w): Br = l1(v)-l1(v+)/2-l1(v-)/2, i.e. concavity of F~. For v- < w with Gh = vertical hull with vertex w: (d3) is E's exchange lemma for F~(u,.), no slack. So slack is needed only for v- < w where Gh exceeds the vertical hull, and there at most e(u)·(Br) <= (D^2/4)(v+/2+v-).
3. Choice of w: the contact vertex; if two vertices are almost tied near the cell, the larger one. (d2) asks for a true corner of size >= D^2/2 of Gh(u',.) at w for the three nodes. (c): V/2 should be a height where F(u',.) has a corner of size >= D^2/4 (V = 2^-j is natural).
4. Total price: the inflation e(u) acts only from the first octave down to V_i; its mean over a cell is D^2/12 per octave.
5. For t below the last treated node use S_out <= A(t)[log2(1/t)+2.17] (limit kappa -> 0 of Lemma 1 of constructor_S.md with M = 2L0+1/2; valid for general jumps).
