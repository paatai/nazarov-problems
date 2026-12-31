Curated by Paata Ivanisvili

# Statements for a blind reader: text R12 (no nonzero reflectionless measure in R^3 for all s in (1,1.45])

Self-contained. Please prove (D1), check (D2) with your own program, prove (D3). Do not open the folder `targets/riesz-reflectionless-middle-range/`; the data files are `EX/blind_inputs/n047_R1213_data/certE_1400_1430.txt` and `certE_1430_1450.txt`. Allowed facts: Theorem R (text in `EX/blind_inputs/n047_R11_blind_statements.md`, last section) and the known cases 1 < s <= 7/5.

## Setting
K(v) = v|v|^{-s-1}, v in R^3. 1 < s < 2, 2 < s' < 4-s, e > 0, kappa = s'-s, n_0 = 1-kappa/2, N = s'+1, nu = s+1, phi(v) = |v|^{1-s'}/(s'-1), e_1 = (1,0,0). H is a function of (|y-e_1|,|y|), positive and smooth on R^3 minus {0,e_1}, and
h_1(y) = n_0|y-e_1|^{-nu}+H(y),  h_0(y) = |y|^{e-nu}h_1(y/|y|^2).
For rho in C_c(R^3 minus {0,e_1}) let dm = |y|^{-e}rho(y)dy, u = phi*m,
Q[m] = int { -K(y-e_1).grad u(y) + h_1(y)u(y) - h_0(y)u(e_1) } dm(y).
Points p = (y,t), t > 0, x = (e_1,0), P = p-x, r = |P|, P^ = P/r. Functions of (|y-e_1|,|y|) are extended to t > 0 as functions of (r,|p|). For a vector field X put div_a X = div X+(s'-3)X_t/t. chi = (1+r^2)^{-1/2}, k = chi_r+n_0(1-chi)/r, q = h_0-n_0r^{-nu}.
Let F_a, F_b be finite sums of vector fields f P and f p with functions f = f(r,|p|), smooth for p != 0, x. Put
A = H Id+nu r^{-nu}P^P^^T,
a = -nu n_0r^{-nu-1}P^+(1/2)grad H+F_a,   alpha = nu n_0^2r^{-nu-2}+div_aF_a,
b = nu r^{-nu}k P^+H grad chi+(1/2)chi grad H-(1/2)grad q+F_b,   beta = -nu n_0r^{-nu-1}k+(1/2)grad H.grad chi+div_aF_b,
g = nu r^{-nu}k^2+H|grad chi|^2+chi grad H.grad chi-grad q.grad chi,
G = alpha-A^{-1}a.a,  lam = g-A^{-1}b.b-(beta-A^{-1}a.b)^2/G.
G and lam are functions of a_1 = p.e_1 and b_1 = |p-a_1e_1| only.

## (D1) An integral criterion for positivity
Growth: for some numbers 0 <= j_0 < s'-1, 0 < m < s'-1, 0 < j_d < s'-1, delta > 0, e+j_0 < s+1:
at x: H = O(r^{-nu}), H-H_0 = O(r^{-s}) (H_0 = h_0-n_0|p|^er^{-nu}), F_a = O(r^{-s-2+delta}), F_b = O(r^{-s-1-kappa/2+delta});
at 0: H = O(|p|^{-j_0}), F_a = O(|p|^{-j_0-1}), F_b = O(|p|^{-j_d-1}), h_0 = O(|p|^{-j_d});
at infinity: H = O(|p|^{-m}), F_a = O(|p|^{-m-1}), F_b = O(|p|^{-(N+m)/2-delta}); derivatives correspondingly.
Claim: if H > 0 and G > 0 for all (a_1,b_1), b_1 >= 0, different from (0,0), (1,0), if int int |lam| b_1^{s'-1}da_1db_1 < infinity and E := int int_{b_1>0} lam b_1^{s'-1}da_1db_1 > 0, then there is gamma_0 > 0 with Q[m] >= gamma_0u(e_1)^2 for all m as above.

## (D2) The data
Each file describes H, F_a, F_b for all s in an interval J. Line 2: 10^4 s_m, 10^4 s', 10^4 e. Line 3: 10^6 s_m, 10^6 h_m, number of terms. J = [s_m-h_m,s_m+h_m]. Every further line: type (H, A, B for H, F_a, F_b), digit c, 10^4 l, 10^4 j, 10^4 g, k, c0, c1. It stands for
10^{-9}(c0+c1 (s-s_m)/h_m) (r|p|/G_0)^{-(s-s_m)} r^l|p|^jG_0^{g/2}(|p|^2-1)^k,  G_0 = (1+|p|^2)/2,
as a summand of H, respectively times P (c = 1) or times p (c = 0) as a summand of the vector field.
File certE_1400_1430: J = [1.40,1.43], s' = 2.56, e = 0.17 (m = 1.52, j_0 = s-0.86, j_d = s-0.69). File certE_1430_1450: J = [1.4295,1.4505], s' = 2.545, e = 0.18 (m = 1.521, j_0 = s-0.87, j_d = s-0.701).
Claim: for every s in J the growth conditions of (D1) hold, H > 0, G > 0, and E(s) > 0. (Numerical values of E at s_m-h_m, s_m, s_m+h_m: 0.00869, 0.00793, 0.00715 for the first file, 0.00331, 0.00274, 0.00218 for the second.)

## (D3) The theorem
Claim: there is eps_0 > 0 such that for all s with 1 < s < 1.45+eps_0 the only reflectionless mu >= 0 on R^3 with mu(B(x,r)) <= r^s for all x, r is 0. (Definition of "reflectionless" as in `EX/blind_inputs/n047_R11_blind_statements.md`.)
