Curated by Paata Ivanisvili

# Review (constructor E) of upper_certificate_P.md (version 10:27 PT), 30 December 2026

**Result: the proof (Sections 1-4) is correct; three small additions to the text are proposed.** I read the text line by line; of the program outT.cpp I only looked at the structure.

**Checked:**
- Section 1: a_c (a_0 = D_0^2 because of f(1) >= 0), l and (1.1), slopes -1, 0, 1, 2, ... of l; M_(p/2,c)(v/2) = M_(p,c)(v)/2+v/2; exact growth chord(A)+d_c = A; corner value of the mixed level function = u v+ (product of two affine functions).
- (N1): L_c is affine between the nodes (V_c <= 1/2, so its halves are nodes), so the drop condition at the nodes is enough. (N2): correct.
- (b): I recomputed (1-t)Y_k'(u)+tY_k(u) = (1-t)Y_k'(x_i)+tY_k(x_r)+t(1-t)X and d(u) = D^2 t(1-t); the factor 4m = [X/2-D^2(...)]^+ is right; at v- = 0, v+ <= V both sides are 0. Concavity in v+ and in v- separately on each rectangle: yes (L_c, M affine between the nodes, weights affine in v+).
- (c): q'' = -2L on the cell gives q-I[q] = L d; drop of I[q] at x_j = D_(j-1)L_(j-1)+D_jL_j; at a corner the slack changes by -J+E(mid); J = q(mid)-q(v+)/2-q(v-)/2 >= 0. Correct.
- (d): (i)-(iii) correct; in (iii) (2.8x_o)^2/4 = 1.96x_o^2 > 1.75x_o^2.
- (e): X_p = G_p of my Lemma E for u >= lp; gluing on the ring and at the edge u = x_n: correct. Levels p < 2^-26: I recomputed X_p(u,y)-X_2p(2u,y)/2-A(y)u = pu+yu^2log2(u/(p e l))+uy^2 = R and R <= 0.157uv+^2 (with u/v+ <= 1/16, y <= 2u, 1/v+ <= 2^11); X_p(y,u) <= X_2p(y,2u)/2+A(y)u for y <= 2lp (for y <= lp the difference is uy(p-y) >= 0). Correct. (Both sides are doubled in the last line: gain 2*0.18, loss R.)
- Section 4 and the tail: correct; Theorem U applies (pi+ Lipschitz in x and t).

**Three additions**
1. *(1.2):* holds for v <= x_(c+1)/8 (both nodes of the cell), not up to u/8. The program uses x_i/16, the windows leave room (v+ <= x_q^2/(8u)), so nothing changes.
2. *Jumps with v- > v+.* (CP) needs them too. One sentence: the F_p are increasing in p (least functions), (2.1) with v- = v+ gives F_p = F at the node (x,y) for the level p = xy, hence F_p = F there for all p <= xy; so for v- > v+ the inequality is concavity of F. (If the windows for different p could destroy the monotonicity, check contact for all p <= xy directly.)
3. *(e), the tangent version of K_p.* For u- < lq the new K_q(u-) is LARGER than A(u)log2(u/(q e l))-u log2 u, which was used in my proof of (4.1). With a = u+, x = u-/a <= lv, q = av the loss is (av/2)*ax*[v+x log2(x/(v e l))], and the bracket a x[1-K0x-x log2(1/x)] in (4.1) becomes a x[1-v-x log2(1/v)] >= a x[1-v-v ln(1/v)] >= 0. So (4.1) remains true with g(x) >= 0. (For vertical jumps u >= q > lq, no change.)

## Addition, 12:07 PT: the changes of the version 11:16 PT (this is also the frozen version)
Read and correct: (N7) (contact at the four nodes next to v+ for the levels of both rows; it gives F_[p] = F for v- in the cell of v+ and for v- > v+, so my remark 2 is settled); (Cr) (with v+ = x_(j+1)+aD_j, v- = x_l-bD_l the curved terms are -Pa(1-a)-Tb(1-b), the corner values give aP+bT, the sum is Pa^2+Tb^2 >= 0); the sentences for my remarks 1 and 3; the paragraph on rounding (form of S).
State of the numbers: zero violations for Q = 32, 48, 64 (1.27066, 1.26975, 1.26944), these values are above 1.26918; the run with Q = 128 is in preparation. So this certificate confirms the method; the inequality itself is certified by upper_certificate_E.md with VERIFY_S.md.
