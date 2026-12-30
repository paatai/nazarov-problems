Curated by Paata Ivanisvili

# N055, fifth report (H5), statement S2 (weighted energies do not concentrate): level 2, plan of the known proof in statements

No proofs here. Prove every step that you use; change constants and order as you like; if something is false, say so. Record the time when you open this file.

The known proof does not use a test field of degree 0. It is a proof by contradiction and compactness: the normalization by the local energy happens after a blow-up at a typical point, so near-level pairs never have to be treated.

Notation: S2 with the hypotheses (w0)-(w4); 𝒢_j(r) = int phi_j^2 U_r dnu_j for a sequence of counterexamples with T_j -> infinity and S_j = sup_{0<r<=1} r^{-zeta}𝒢_j(r) -> infinity, zeta small.

(1) *Extremal scale.* There is r_j in (0,1] with r_j^{-zeta}𝒢_j(r_j) >= S_j/2; with g_j = 𝒢_j(r_j): r_j -> 0, g_j >= r_j^zeta, r_j >= T_j^{-2C_0}, 𝒢_j(R r_j) <= 2 R^zeta g_j for 0 < R <= 2/r_j.

(2) *Typical points.* With u = U_{r_j}, dm_j = g_j^{-1} phi^2 u dnu_j is a probability measure. By Chebyshev and the covering inequality int_{B(y,rho)} nu(B(x,rho))^{-1} dnu(x) <= C_d there are points x_j with phi(x_j) > 0, 0 < u_j = u(x_j) < infinity such that, B_R = B(x_j,R r_j), Lambda = Lambda(d,zeta):
 (T1) U_{R r_j}(x_j) <= Lambda max(R^{2 zeta},R^{zeta/2}) u_j for dyadic R <= 2/r_j;
 (T2) int_{B_R} phi^2 U_{rho r_j} dnu <= Lambda R^{2 zeta}(rho/R)^{zeta/2} phi(x_j)^2 u_j nu(B_R) for dyadic R >= 1, rho <= 2R;
 (T3), (T4) the integrals over B_R of phi^2 N (N = the normal part of (w4)), of J (= the integral in (w3) at one point) and of phi^2|G| are at most (small number) R phi(x_j)^2 u_j nu(B_R), with small numbers T_j^{-c_0/4} and r_j^{-2 zeta} (the second one is harmless after scaling).

(3) *Blow-up.* nu~_j(F) = (u_j r_j^{s-1})^{-1} nu_j(x_j+r_j F), phi~_j(y) = phi_j(x_j+r_j y)/phi_j(x_j). Then the potential at 0 at the scale 1 is 1, at the scales R it is <= Lambda max(R^{2 zeta},R^{zeta/2}), nu~_j(B(0,R)) <= Lambda R^{s-1+2 zeta}, the local energies are <= Lambda^2 R^{s-1+4 zeta}(rho/R)^{zeta/2}, and the normal part, the oscillation of phi~_j and the field all tend to 0. A subsequence converges weakly to a measure lam on an n-plane parallel to L; phi~_j -> 1 in measure.

(4) *The limit has zero field:* (1/2) int int K(y-z).(X(y)-X(z)) dlam dlam = 0 for all Lipschitz fields X with compact support; lam is not 0; lam(B(0,R)) <= C R^{s-1+2 zeta} and int int_{B(0,R)^2,|y-z|<=rho}|y-z|^{1-s} dlam dlam <= C R^{s-1+4 zeta}(rho/R)^{zeta/2}.

(5) *Contradiction.* Proposition (n an integer, s-1 < n <= s+1). There is beta = beta(n,s) in (0,1/4] such that a measure lam on R^n with zero field (in the sense of (4)), with energies bounded as in (4) and with R^{1-beta} D(R) -> 0 along a sequence R -> infinity is 0; here D(R) = sum_{j>=0} 2^{-j}(2^j R)^{-s} lam(B(0,2^j R)). In fact for every p and 0 < r <= R: r^{-s} lam(B(p,r)) <= C D_p(R)(R/r)^{1-beta}. (This Proposition comes from the one-centre form with the weight |x-p'|^{1-s}(x-p'), p' slightly outside of R^n, and from the cubic form on R^n, n <= s+1.) If 2 zeta < beta, this contradicts (4).
