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

## Working notes, continued (16:55 PT): F1 and F2 complete in outline
(A) exact: for R >= 2C_2, G' <= -(R/32) rho a_{2R} + 2 C_2 a_{R/2}. With R = 2C_2 this contains (B). Losses in (D) are 2C_2 int a_{R/2} dx (no rho). Bootstrap Gamma(R) = sup|G(R,.)|: R^{1/2} -> R^{-1/2} -> R^{-3/2} -> ... -> C_N R^{-N}.
Every x: for |v| >= 2C_2^{1/2}, nu >= rho|v|/2. |v-v_*| avg_sigma[ |v'|^{s-1} h_t(xi'/|v'|) ] <= 2 E^{s/2} sum_k exp(-t 2^k/2), h_t(c) = c^{-1}exp(-t/2c); so y = int_{|v|>=K_0}|v|^s f satisfies y <= C + C K*y in the variable tau, K(t) = 1+log(1/t) on (0,1),
y in L^1_unif -> L^2_unif -> L^infinity. Fatou gives every x.
F2: phi_N = sum_{n<=N} (c|v|^2)^n/n!; phi_N(r)/r is increasing, phi_N(E^{1/2}) <= phi_N(v)+phi_N(v_*)+phi_N(v)phi_N(v_*). J_N' <= -rho I_N/12 + C c rho if sup S_N <= 1/8; hence int_{unit tau} I_N <= Cc, then sup S_N <= C_* c by the same kernel; continuity in c, uniform in N.

## Working notes (17:00 PT): F3, F4, F5
F3: if int |v-v_*| f_* = eps, |v| <= K_0, then |v_perp| <= eps, 1 = rho xi + O(eps), 1 = rho xi^2 + O(eps^{1/2}), E = rho xi|v|^2 + O(eps^{1/2}), so E = 1 + O(eps^{1/2}); but E - 1 = (4u-1)(1-u) > 0, u = u_-.
F4: kernel: |v-v_*| avg[xi'^{-1} exp(-ct/xi')] <= C(1+log(1/t)+E); so rho(x) <= int rho + C int (1+log 1/|x-z|)(rho^2+1) dz; L^2_loc gives L^infinity_loc. Dense regions cost entropy: for rho >= K, D >= c rho log rho
(fast particles carry the energy flux E >= 1; collisions fast-slow; X >= c rho, Y <= C, D >= (X-Y)log(X/Y)/4). For |x| large int_{rho>=K} rho log rho is small; at a nearly maximal point of dist*rho one gets rho <= 2 rho_1 nearby and rho_1 <= rho_1/2 + C.
F5: entropy flux gives int D <= Delta H. Uniform bound: log(1/t) must be improved: nu(x,v) >= rho w/2 for all v, w = mean relative speed, so the kernel is rho^2(1+log_+(1/(t rho))) up to log log.
