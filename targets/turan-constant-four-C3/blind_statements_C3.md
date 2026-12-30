Curated by Paata Ivanisvili

# N129, constructor C, third text: statements for a blind reconstruction

Setting. Lambda is a list of n = m+1 real numbers (repetitions allowed), H_Lambda the span of x^k e^{i lambda x}, 0 <= k < multiplicity of lambda. avg_E is the mean over E, |.| Lebesgue measure.

**Claim 1 (absolute constant).** For every n >= 1, every p in H_Lambda, every bounded interval I and every measurable E in I with |E| > 0:
  sup_I|p| <= (9|I|/|E|)^{n-1} exp( avg_E log|p| ).
*Tools that may be used:* (1) Nazarov's lemma sup_I|p| <= (316|I|/|E|)^{n-1}sup_E|p|; (2) at most m+Sr/(2 pi) zeros in a closed vertical strip of width r (S = max Lambda - min Lambda); (3) factorisation of entire functions of exponential type that are bounded on R, inner-outer factorisation in a half plane.
*Hint (one may ignore it):* let V_m be the supremum of log|p(b)| - avg_E log|p| - m log(|J|/|E|) over all p of order m, all intervals J, end points b of J, sets E in J; show V_m <= V_{m-1}+log 9 by removing one extreme frequency from a near-optimal p. At a near-optimal quadruple one can arrange that b is not in the closure of E and that
(d/dx)log|p|(b) = -m/|J| (b the left end point).

**Claim 2.** Lambda with m+1 >= 2 elements, all gaps between neighbours <= 0.65. If q in H_Lambda has m zeros t_1..t_m in [0,1] and b in [0,1], then |q(x)| >= |q(b)| prod_k|x-t_k| for x in [0,1].

**Claim 3.** Let V be a k-dimensional space of polynomials in Z (k >= 2) with Wronskian c prod_{s=1}^{D}(Z-T_s), a != b complex, a not in {T_s}, rho > 0, L = 2 sum_s 1/max(|a-T_s|,|b-T_s|) + (k-1)/|b-a|. Then for f in V
  |f(b)| <= max_{|Z-a|<=rho}|f| * sum_{l=0}^{k-1} |b-a|^{k-1}L^{k-1-l}/((k-1-l)!rho^l) * prod_s max(1,|b-T_s|/|a-T_s|).
*Tool:* the determinant inequality |det(f_i(x_j))| <= |c||Delta(x)|/(0!1!...(k-1)!) prod_s max_l|x_l-T_s| for complex points x_1..x_k and a basis f_1..f_k.

**Claim 4 (negative).** For p(x) = (e^{2 pi i x}-1)^m, w the arcsine law of [0,1]: (1/m)(log|p(1/2)| - int log|p|dw) > log 4 + 0.11.
