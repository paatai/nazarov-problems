Curated by Paata Ivanisvili

# Blind reconstruction F2 of the statements F1-F5 (N183, every shock profile for hard spheres)

Second blind reader. Statements: `blind_statements_F.md`, md5 155e0d97f6aedf95437cec119e8be710. The sheet N183, the paper and the other files of the target were not opened, now or before. Level 1 so far.

## Approach (fixed in writing 16:43 PT, 22 December 2026, before any hint)
Units a = P = j = 1. Then rho >= (int xi f)^2/int xi^2 f = 1 and m_2 = int |v|^2 f <= C_2, m_1 <= (C_2 rho)^{1/2}. Natural variable: d tau = rho dx.
1. F1, step 1: weights phi_R(v) = Psi_R(|v|^2), Psi_R convex, = r^{s/2} for r <= R, linear for r > R. g_R = phi_R - A_R|v|^2 is O(|v|^2) at 0 and constant at infinity, so all terms are in L^1_loc and
   J_R = int xi phi_R f = A_R E + int xi g_R f satisfies J_R' = (1/2) int int f f_* |v-v_*| avg[phi_R'+phi_R*'-phi_R-phi_R*]; J_R is bounded a priori (constant flux E). Povzner uniformly in R gives J_R' <= -c rho int |v| phi_R f + C rho, so
   J_R is bounded uniformly in R, and int_I rho m_{s+1} dx <= C for every interval I with int_I rho dx = 1.
2. F1, step 2 (every x): f(x,v) = int_{-inf}^x exp(-int_z^x nu/xi) Q^+(z,v) dz/xi for xi > 0; the slab {|xi| <= delta|v|} carries only O(delta) of the gain term, which removes the singularity of 1/xi.
3. F2: the same with sums of moments (Bobylev, Gamba, Panferov) or with exponential weights. 4. F3 from F1 and the fluxes. 5. F4: bound of Q^+ in L^infinity-type norms along the v_perp planes; 6. F5: entropy identity.

## Working notes on F1 (16:55 PT; step 1 of the approach is replaced by this)
G(R,x) = int xi (|v|^2-R)_+ f dv = E - int xi min(|v|^2,R) f dv, bounded by E + C_2 R^{1/2}; a_R(x) = int_{|v|^2>R} |v| f dv. As x -> -inf (+inf) in the sense of (H4): G(R,x) -> G_-(R) (G_+(R)), exponentially small in R.
(A) d/dx G(R,x) <= -c R rho a_{2R} + C rho a_{R/2} (R >= R_0(C_2)); convex function of |v|^2, all terms in L^1_loc because min(|v|^2,R) = O(|v|^2) at 0 and constant at infinity.
(B) psi = min(|v|^2,delta^2): d/dx int xi psi f >= c rho a_{C_0 delta^2} - C (no factor rho in the error); so int_J rho a_r dx <= C(1+|J|) for r >= r_0.
(C) From (A), (B) by iteration: int_J rho a_R dx <= C sup|G(R/2,.)|/R + C_N R^{-N}(1+|J|) for every interval J, every N.
(D) G(R,x) <= C_N R^{-N}: averages over I_n = [x_0-T_n,x_0], T_n = R_n^2, R_n = 4^n R: avg_{I_n} G(R_n,.) >= G(R,x_0) - losses, and avg_{I_n}|G(R_n,.)-G(R,.)| <= o(1)+C_N R^{1-N}; but avg_{I_n} G(R,.) -> G_-(R). In the same way from the right for -G.
Hence int_y^{y+1} rho int_{|v|>=1} |v|^s f dv dx <= C_s with C_s depending only on s and C_2.
