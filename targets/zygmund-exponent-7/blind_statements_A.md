Curated by Paata Ivanisvili

# N133, the exponent in the quantitative Zygmund theorem: Setting and Claims (for a blind reconstruction)

## Setting
e(x) = e^{2 pi i x}; T = R/Z with Lebesgue measure mu, mu(T) = 1; ||f|| is the norm of L^2(T); |A| is the Lebesgue measure of a set A on the line. For Lambda in Z let R(Lambda) = sup_{r != 0} #{(k,l) in Lambda x Lambda : k - l = r}.
For a measurable set E in T with mu(E) > 0 let C(E,Lambda) be the best constant in ||f||^2 <= C(E,Lambda) int_E |f|^2 dmu for all f in L^2(T) with spec f in Lambda.
beta* is the infimum of the numbers beta > 0 such that for every R there is B = B(R,beta) with C(E,Lambda) <= exp{B/mu(E)^beta} for all Lambda with R(Lambda) <= R and all measurable E in T with mu(E) > 0.
For an interval W on the line and a > 0, aW is the interval with the same centre and the length a|W|.

*Quoted theorems that may be used.*
**(N1)** (F. Nazarov 1993, Theorem 1.5) For p(x) = sum_{j=1}^n c_j e(lambda_j x) with real lambda_j, an interval I and a measurable G in I with |G| > 0: sup_I |p| <= (316|I|/|G|)^{n-1} sup_G |p|.
**(N2)** (F. Nazarov 1993, uncertainty principle) There is an absolute constant A with int_R |g|^2 <= A e^{A|S||Sigma|} ( int_{R \ S} |g|^2 + int_{R \ Sigma} |hat g|^2 ) for all g in L^2(R) and all measurable S, Sigma in R of finite measure.
**(N3)** (lower bound, F. Nazarov 1993, after S. Mandelbrojt) beta* >= 1.

## Claims
**Theorem A.** There is an absolute constant C such that for all R >= 1, all Lambda in Z with R(Lambda) <= R and all measurable E in T with mu(E) > 0
 log C(E,Lambda) <= C (R/mu(E)) log^{20}(2eR/mu(E)).
Consequently beta* = 1.

**Theorem B.** There is an absolute constant C such that the following holds. Let n >= 1, p(x) = sum_{j=1}^n c_j e(lambda_j x) with complex c_j and arbitrary real lambda_j, W a bounded interval, 0 < rho <= 1/100, and H in 5W measurable with |H| <= rho|5W|. Then
 sup_W |p| <= exp{ C (n rho + 1) log^{17}(en) } sup_{5W \ H} |p|.
Moreover, there is an absolute constant c > 0 such that for all n >= 3 and rho in (0,1/100] there are p and H as above with sup_W |p| >= (1/2) e^{c n rho} sup_{5W \ H} |p|.

**Theorem C.** Let F(n,rho) >= 0 (n = 1,2,..., 0 < rho <= 1/100) be nondecreasing in each variable and have the following property: if p, n, W, rho, H are as in Theorem B and |p| <= 1 on 5W \ H, then (1/|W|) int_W |p|^2 <= e^{2F(n,rho)}.
Then for all R >= 1, all Lambda in Z with R(Lambda) <= R and all measurable E in T with mu(E) > 0, with n = R/mu(E) and an absolute constant C,
 log C(E,Lambda) <= C log^3(2en) sup{ (F([32n],3 rho) + log(2en))/rho : 2^{-16}/n <= rho <= 1/500 }.

**Corollary D.** (i) For all R >= 1 and 0 < s < 1 there is a number A(R,s) with int_T log^s(1 + 1/|f|) dmu <= A(R,s) for all f in L^2(T) with ||f|| = 1 and R(spec f) <= R; and mu{|f| <= e^{-t}} <= C R log^{20}(2eR t^2)/t for t >= 1.
(ii) There is no s > 1 for which such a number A(R,s) exists for every R.

*Remark.* The powers 17 and 20 of the logarithm are not claimed to be optimal; a reconstruction with other (absolute) powers is a confirmation.
