Curated by Paata Ivanisvili

# Statements for a blind reader: text R10 (no nonzero reflectionless measure in R^3 for s near 7/5)

Please prove (B1), (B2), (B4) and check (B3) with your own program. Do not open the folder `targets/riesz-reflectionless-middle-range/` nor `n047_R10_audit_version/` nor any report on this text. The data file for (B3) is `blind_inputs/n047_R10_cert_s1400.txt`. Allowed fact: Theorem R below (another reader proves it).

## Setting
K(v) = v|v|^{-s-1}, v in R^3. 1 < s < 2, 2 < s' < 4-s, e >= 0, kappa = s'-s, n_0 = 1-kappa/2, N = s'+1, phi(v) = |v|^{1-s'}/(s'-1), e_1 = (1,0,0). H is a function of (|y-e_1|,|y|), positive and smooth on R^3 minus {0,e_1}, and
h_1(y) = n_0|y-e_1|^{-s-1}+H(y),  h_0(y) = |y|^{e-s-1}h_1(y/|y|^2).
For rho in C_c(R^3 minus {0,e_1}) let dm = |y|^{-e}rho(y)dy, u = phi*m,
Q[m] = int { -K(y-e_1).grad u(y) + h_1(y)u(y) - h_0(y)u(e_1) } dm(y).
Points p = (y,t), t > 0, x = (e_1,0), r = |p-x|, U(p) = int (|y-z|^2+t^2)^{(1-s')/2}dm(z)/(s'-1). Functions of (|y-e_1|,|y|) are extended to t > 0 as functions of (r,|p|). For a vector field X put div_a X = div X+(s'-3)X_t/t.

## (B1) An exact square
For e = 0 and H = 0: with a constant gamma = gamma(s') > 0,
gamma Q[m] = (s+1) int_{t>0} t^{s'-3} r^{-s-1}( d_rU - n_0(U-U(x))/r )^2 dy dt >= 0.

## (B2) A matrix inequality implies positivity
Let chi = (1+r^2)^{-1/2} and let F_a, F_b, F_c be finite sums of vector fields f(p-x) and f p, f = f(r,|p|) smooth for p != 0, x, with the growth (for some 0 < eta, 0 < eta_1 < kappa, eta_2 > 0, 0 <= j_0 < s'-1, 0 < m < s'-1, j_d = s+1-e-m in (0,s'-1), c_z = -2j_d-2+j_0 > -N)
at x: F_a = O(r^{-s-2+eta/2}), F_b = O(r^{-s-1-eta_1/2}), F_c = O(r^{-s-eta_1}), H = O(r^{-s-1}), H-H_0 = O(r^{-s}), H_0 = h_0-n_0|p|^e r^{-s-1};
at 0: F_a = O(|p|^{-j_0-1}), F_b = O(|p|^{-j_d-1}), F_c = O(|p|^{c_z+1}), H = O(|p|^{-j_0});
at infinity: F_a = O(|p|^{-m-1}), F_b = O(|p|^{-(N+m+eta_2)/2}), F_c = O(|p|^{-N-eta_2+1}), H = O(|p|^{-m});
derivatives correspondingly. For a function W and a number c consider the quadratic form in (grad W, W, c)
(s+1)r^{-s-1}(W_r-n_0W/r+c[chi_r+n_0(1-chi)/r])^2+H|grad W+c grad chi|^2+(W+c chi)grad H.(grad W+c grad chi)-c grad(h_0-n_0r^{-s-1}).(grad W+c grad chi)
+2W F_a.grad W+(div_aF_a)W^2+2c F_b.grad W+2(div_aF_b)Wc+(div_aF_c)c^2.
All vectors of coefficients lie in the plane of e_1 and p; so the form is M(p)[(W_1,W_2,W,c)]+H|grad_perp W|^2, where W_1, W_2 are the components of grad W along e_1 and along p-(p.e_1)e_1 (normalized), and M(p) is a symmetric 4x4 matrix depending on a = p.e_1, b = |p-a e_1| only.
Claim: if H > 0 and M(p) is positive definite for all (a,b), b >= 0, different from (0,0), (1,0), then there is gamma_0 > 0 with Q[m] >= gamma_0u(e_1)^2 for all m as above.

## (B3) The data
In `n047_R10_cert_s1400.txt` line 2 gives 1000 times s, s', e, m, i_0, j_0, eta, eta_1, eta_2 and the number of terms. Every further line: type (H, A, B, C for H, F_a, F_b, F_c), a digit q, 1000l, 1000j, 1000g, k, 10^9 co; it stands for the summand co f with f = r^l|p|^j((1+|p|^2)/2)^{g/2}(|p|^2-1)^k of H, respectively for the summand co f(p-x) (q = 1) or co f p (q = 0) of the vector field.
Claim: the growth conditions of (B2) hold, H > 0, and M(p) is positive definite for all (a,b), b >= 0, (a,b) != (0,0), (1,0). (Near x use W_r-n_0W/r as a variable in place of W_r; divide rows and columns by suitable powers of r, |p|, 1/|p|. A numerical check on a fine grid is already useful; the smallest eigenvalues of the scaled matrix are of the size 1e-4.)

## (B4) The theorem
A measure mu >= 0 on R^3 with mu(B(x,r)) <= r^s for all x, r is reflectionless if int R_s(f mu)dmu = 0 (in the usual symmetric sense) for all Lipschitz f with compact support and int f dmu = 0.
Claim: there is eps_0 > 0 such that for |s-7/5| < eps_0 the only reflectionless mu with this growth is 0.

## Allowed fact: Theorem R (d = 3)
Let 1 < s < sigma < 2, s < D < (2+2s)/3, A = 3D, b_0 = A-2 sigma. For distinct points x_1, x_2, x_3 != 0 with |x_1| <= |x_2| <= |x_3| = R and distances r_1 <= r_2 <= r_3 let MM be (for some eta > 0, s <= e_0 < sigma, theta > s, 0 <= tau < A-2s): R^{-b_0}(r_1r_2)^{-sigma}(r_1/r_2)^eta if |x_2| >= R/8 and |x_1| >= R/16; R^{-A}(R/|x_1|)^tau(R/|x_2-x_3|)^{e_0} if |x_2| >= R/8 and |x_1| < R/16; R^{-theta}|x_2|^{theta-A}q if |x_2| < R/8, with q = (|x_2|/|x_1-x_2|)^{e_0} if |x_1| >= |x_2|/8 and q = (|x_2|/|x_1|)^tau otherwise.
Suppose that b(x;y,z) = Sym_{y,z}(G_2+G_5), G_2 = Y(y,z).[K(y-x)-K(z-x)], G_5 = Phi(x,y;z) = -Phi(y,x;z), |G_2|, |G_5| <= C MM, b continuous in (y,z) for distinct points, and that there is a continuous h(x,y) > 0 with int int [b(x;y,z)-h(x,y)h(x,z)]rho(y)rho(z)dydz >= 0 for all x != 0 and all rho in C_c(R^3 minus {0,x}). Then the only reflectionless mu >= 0 with mu(B(x,r)) <= r^s is 0.
