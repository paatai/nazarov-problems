Curated by Paata Ivanisvili

# Blind reconstruction F2 of the statements F1-F5 (N183, every shock profile for hard spheres)

Second blind reader. Statements: `blind_statements_F.md`, md5 155e0d97f6aedf95437cec119e8be710. The sheet N183, the paper and the other files of the target were not opened, now or before. Level 1 so far.

## Approach (fixed in writing 16:45 PT, 22 December 2026, before any hint)
Units a = P = j = 1. Then rho >= (int xi f)^2/int xi^2 f = 1 and m_2 = int |v|^2 f <= C_2, m_1 <= (C_2 rho)^{1/2}. Natural variable: d tau = rho dx.
1. F1, step 1: weights phi_R(v) = Psi_R(|v|^2), Psi_R convex, = r^{s/2} for r <= R, linear for r > R. g_R = phi_R - A_R|v|^2 is O(|v|^2) at 0 and constant at infinity, so all terms are in L^1_loc and
   J_R = int xi phi_R f = A_R E + int xi g_R f satisfies J_R' = (1/2) int int f f_* |v-v_*| avg[phi_R'+phi_R*'-phi_R-phi_R*]; J_R is bounded a priori (constant flux E). Povzner uniformly in R gives J_R' <= -c rho int |v| phi_R f + C rho, so
   J_R is bounded uniformly in R, and int_I rho m_{s+1} dx <= C for every interval I with int_I rho dx = 1.
2. F1, step 2 (every x): f(x,v) = int_{-inf}^x exp(-int_z^x nu/xi) Q^+(z,v) dz/xi for xi > 0; the slab {|xi| <= delta|v|} carries only O(delta) of the gain term, which removes the singularity of 1/xi.
3. F2: the same with sums of moments (Bobylev, Gamba, Panferov) or with exponential weights. 4. F3 from F1 and the fluxes. 5. F4: bound of Q^+ in L^infinity-type norms along the v_perp planes; 6. F5: entropy identity.
