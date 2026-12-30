Curated by Paata Ivanisvili

# N055: integers s >= 6 in all dimensions (constructor R, sixth report)

30 December 2026. [R3], [R4], [R4b], [R5] = `constructor_R3.md`, ..., in this folder; [G2] = `targets/riesz-growth-all-radii/constructor_G2.md`; [V] = the paper `reflectionless-all-dimensions` (Theorem on the first variation of the Riesz energy, part (a)); [H4] = `targets/riesz-growth-large-s/constructor_H4.md` (in preparation).

**Status: complete, except that one input for regime F, the statement (NG) in Section 4, is quoted from [H4].** The count in Section 5 uses an observation of constructor H (`targets/riesz-growth-codim-one/NOTE_H_to_S3.md`): the thickness of the cluster over the (s+1)-plane is t^2/T with t of the first level.

## 1. Claim

**Theorem R6 (given (NG)).** Let s >= 6 be an integer and d >= s+2. Let mu != 0 be nice and reflectionless for the s-Riesz transform in R^d. Then lim_{R -> infinity}R^{-g}mu(B(0,R)) = infinity for every
g < s/2+3/(s^2-7).
So the answer to Question 10.4 is YES for all integers s >= 6 in every dimension. (For s = 2, 4, 5: [G2], [H2], [R3].) No condition on (s,d).

*Setting.* k = s+1. theta <= 1, 0 in E = supp mu; T runs through a sequence with M = mu(B(0,T)) <= C_*T^g, g < s/2+3/(s^2-7); note g < (s+3)/2. a, t, q, F, **A** as in [R4]. eps_0, eps_*, eps_1, eps, del are small numbers, chosen one after the other; eps' stands for numbers that tend to 0 with them. P_R := p_{64R} is the potential of the charges at distance < 64R; as in [R5]
en_R(rho) = rho^{1-s}int_{B(0,rho)}P_Rdmu, u(rho) = rho^{1-s}mu(B(0,rho)), g(R) = sup{|q+F(x)| : x in E cap B(0,2R)}, H_R = R sum_{R<=2^i<=T/4}theta(0,2^i)+R g(R).

## 2. Tools

**Lemma 2.1 (scales below R; field |x|^{-4}x).** For 1 <= R <= T/2^{12}: c_mu <= CR^{s-5}{en_R(4R)+H_R^2}, c_mu > 0 independent of T, R.
Proof. Let chi be the usual cut-off (1 on B(0,1), 0 off B(0,2)), nu = chi(./R)mu, X(x) = |x|^{-4}x. [V], part (a) (kappa = 4 < s-1) gives, first for nu cut off in a ball B(0,h) and then for h -> 0,
c int int(|x||x'|)^{-2}|x-x'|^{1-s}dnu dnu <= int int K(x-x').(X(x)-X(x'))dnu dnu.
(The errors of the inner cut-off are those of [R2, Section 3, (iii)-(v)] with |X| = |x|^{-3}: <= C(h^{s-3}+h^{s-3}log(R/h)) -> 0, since theta <= 1 and s > 3.) Call the left integral S_4. By the local equation in B(0,4R), as in [R4, 4.1] and [R4b, Section 2], the right side is
<= C(H_R/R)int_{B(0,2R)}|x|^{-3}dmu+CR^{-4}int_{B(0,2R)}P_Rdmu.
For dyadic rho, rho^{s-5}u(rho)^2 = rho^{-4}rho^{1-s}mu(B(0,rho))^2 <= Crho^{-4}int int_{B(0,rho)^2}|x-x'|^{1-s}, and sum_rho rho^{-4}1[|x|,|x'| < rho] <= C max(|x|,|x'|)^{-4} <= C(|x||x'|)^{-2}. So sum_{rho<=R}rho^{s-5}u(rho)^2 <= CS_4, and
int_{B(0,2R)}|x|^{-3}dmu <= C sum_{rho<=2R}rho^{s-4}u(rho) <= CR^{(s-3)/2}S_4^{1/2}+CR^{s-4}u(2R), u(2R) <= CH_R.
Hence S_4 <= C{R^{s-5}H_R^2+R^{-4}int_{B(0,2R)}P_Rdmu} <= CR^{s-5}{H_R^2+en_R(4R)}, and S_4 >= int int_{B(0,1)^2}|x-x'|^{1-s} >= 2^{1-s}mu(B(0,1))^2. QED

**Lemma 2.2 (the top scale).** Let eps > 0 be small, T^{1/(s+2)} <= R <= T/2^{12}, let q' be a vector, G >= 0, and suppose |q+F(x)-q'| <= G for x in E cap B(0,8R). Put P = MR^{1-s}+R G. Then for large T: |q'|R <= T^{C eps}P, H_R <= T^{C eps}P, en_R(4R) <= T^{C eps}P^2, C = C(s).
Proof. Let lam = T^{-eps}R, del << eps. For y in E cap B(0,8R) all masses mu(B(y,2^i)), 2^i <= T/4, are <= M, so
H_lam(y)+sum_{lam<=2^i<=2^7R}u(y,2^i) <= T^{C eps}MR^{1-s}+CT^{-eps}R(|q'|+G).
Let T^{-eps/4}R <= rho <= 2R and f = f_{0,4rho} from [R4, Section 5] with a large exponent Lam. [R5, Theorem 1] (the exceptional set is negligible as in [R4, 5.2], since lam/rho <= T^{-3eps/4}; P >= cT^{1-s}) and P_R = p_{64lam}+O(sum_{lam<=2^i<=2^7R}u(.,2^i)) give
(2.1) int_{B(0,2rho)}P_Rdmu <= {T^{C eps}P+T^{-eps/2}R|q'|}mu(B(0,4rho)).
*q'.* Let i >= 0 be the first index with mu(B(0,4^{i+1}T^{-eps/4}R)) <= T^{eps/16}mu(B(0,4^iT^{-eps/4}R)), rho = 4^iT^{-eps/4}R; i <= C(eps), rho <= R/8. Test [G, (5.4)] with f'q'/|q'|, f' = 1 on B(0,rho), 0 off B(0,2rho):
|q'|mu(B(0,rho)) <= C{rho^{-1}int_{B(0,2rho)}P_Rdmu+(Mrho^{-s}+G)mu(B(0,2rho))} <= CT^{eps/16}{T^{eps/4}R^{-1}(T^{C eps}P+T^{-eps/2}R|q'|)+T^{s eps/4}MR^{-s}+G}mu(B(0,rho)).
The coefficient of |q'| on the right is <= CT^{-3eps/16} < 1/2; so |q'|R <= T^{C eps}P. Then H_R <= CMR^{1-s}+R(|q'|+G) <= T^{C eps}P, and (2.1) with rho = 2R: en_R(4R) <= CR^{1-s}MT^{C eps}P <= T^{C eps}P^2. QED

**Lemma 2.3 (from R down to rho_0, flat measures).** Let k = s+1, 0 < rho_0 <= R/8, R <= T/2^{12}, and |x_N| <= b_0max(|x|,rho_0) for x in E cap B(0,2R), N the complement of a k-dimensional subspace. Then en_{rho}(4rho)+H_rho^2 <= C_del(R/rho)^{2del}log^2T{en_R(4R)+H_R^2} for rho_0 <= rho <= R.
Proof. For rho <= R/4 [R5, Lemma 2] (y = 0) gives en_R(4rho) <= C_del(R/rho)^{2del}{...}, and P_rho <= P_R. As u(r)^2 <= Cen_R(r), rho sum_{rho<=2^i<=R}theta(0,2^i) = sum(rho/2^i)u(2^i) is bounded by the square root of the right side; rho sum_{2^i>=R}theta(0,2^i)+rho g(rho) <= H_R. For rho > R/4 the claim is trivial. QED

## 3. The case t >= T^{1-eps_0} is impossible

Let R = T^{1-eps_0}/8 <= t. Lemma 2.2 with q' = q, G = CaR: here R G <= CaR^2 <= Cat^{s+1}R^{1-s} = CMR^{1-s}, so P <= CMR^{1-s}. By 2.1, c_mu <= T^{eps'}R^{s-5}(MR^{1-s})^2, so M >= T^{-eps'}R^{(s+3)/2} >= T^{(1-eps_0)(s+3)/2-eps'} > C_*T^g for small eps_0, eps. (a > 0: if a = 0, the same with T^{1/2} in place of T^{1-eps_0} and fixed M = mu(R^d) gives a contradiction.) So t < T^{1-eps_0}, and [R4, Theorem B] applies: |x_{N_1}-b_1| <= CT^{eps_1-1}max(|x|,t_+)^2 for x in E, |x| <= T^{1-eps_1}, t_+ = T^{eps_1}t, dim L_1 <= s+1; as 0 in E, the same holds for |x_{N_1}|. Put rho_0 = T^{4eps_1}t^2/T. For large T
(3.1) |x_{N_1}| <= b_0max(|x|,rho_0) for x in E, |x| <= T^{1-2eps_1}.
If dim L_1 < s+1, enlarge L_1 here to dimension s+1. So Lemma 2.3 may be used for rho_0 <= rho <= R <= T^{1-2eps_1}/8.

## 4. The two regimes

Let t_3 be defined by t_3^{s+2} = MT/a = t^{s+1}T. As t < T^{1-eps_0}, t <= t_3 <= T^{1-eps_0/(s+2)}. Put P_3 = at_3^3/T; then Mt_3^{1-s} = P_3.
**Proposition 4.1.** In both regimes, for large T,
(4.1) c_mu <= T^{eps'}P_3^2max(rho_0,1)^{s-5}.
*Regime D* (dim L_1 = s+1, lam T < T^{eps_*}t_2). By [R3, 6.2, 6.3] (these computations use no positivity) |q+F(x)-q_{L_1}| <= Cf_e(8t_3) <= CT^{eps_*}at_3^2/T for x in E, |x| <= 8t_3. Lemma 2.2 with R = t_3, q' = q_{L_1}, G = CT^{eps_*}at_3^2/T: P <= CT^{eps_*}P_3, so en_{t_3}(4t_3)+H_{t_3}^2 <= T^{eps'}P_3^2. If rho_0 >= 1, Lemma 2.3 gives the same for en_{rho_0}(4rho_0)+H_{rho_0}^2 (rho_0 <= t_3/8), and 2.1 with R = rho_0 gives (4.1). If rho_0 < 1, use 2.3 and 2.1 with R = 1.
*Regime F* (lam T >= T^{eps_*}t_2, including the case dim L_1 <= s, where lam = 1, t_2 = t). Put varpi = lam a, so M = varpi t_2^{s+1}, and h_2 = t_2^2/(lam T) <= T^{-eps_*}t_2. By [R4b, Theorem C] (respectively (3.1) if dim L_1 <= s) E cap B(0,t_2) lies within T^{eps'}h_2 of a plane of dimension <= s. *Input from [H4]:*
(NG) for every eps_4 > 0 and all large T there is R_2 in [T^{eps_4/2}h_2,T^{eps_4}h_2] (one may take any R_2 in this interval) with en_{R_2}(4R_2)+H_{R_2}^2 <= T^{eps_4}(varpi t_2R_2)^2:
"on the flat scales [T^{eps}h_2,t_2] the density theta(0,.) and the energy grow inwards at most with the rate 0+".
So en_{R_2}(4R_2)+H_{R_2}^2 <= T^{eps'}P_2^2 with P_2 = varpi t_2h_2 = at_2^3/T. As before (2.3 from R_2 down to max(rho_0,1), if this is smaller than R_2/8; note rho_0 <= T^{eps'}h_2 because t^2 <= t_2^2/lam) and 2.1 give c_mu <= T^{eps'}P_2^2max(rho_0,1)^{s-5}. Finally t_3^{s+2} = MT/a = lam T t_2^{s+1} >= t_2^{s+2}, so t_2 <= t_3 and P_2 <= P_3. QED

*Remark.* (NG) is more than needed: the rate 3/(s+2) in place of 0+ would suffice, because P_3/P_2 = (lam T/t_2)^{3/(s+2)} = (t_2/h_2)^{3/(s+2)}.

## 5. The count

Write a = T^{-1-kap}, t = T^{tau}; a <= C/T, so kap >= -o(1); t_3 = T^{tau_3}, tau_3 = ((s+1)tau+1)/(s+2), M = at^{s+1} = T^{(s+1)tau-1-kap}. If rho_0 >= 1, (4.1) says
3tau_3-2-kap+((s-5)/2)(2tau-1) >= -eps'.
Multiply by s+2: (s^2-7)tau >= (s^2+s-8)/2+(s+2)kap-eps', because 3(s+1)+(s-5)(s+2) = s^2-7 and 2(s+2)-3+(s-5)(s+2)/2 = (s^2+s-8)/2. Hence
log_TM = (s+1)tau-1-kap >= (s+1)(s^2+s-8)/(2(s^2-7))-1+kap(3s+9)/(s^2-7)-eps' >= s/2+3/(s^2-7)-eps',
since (s+1)(s^2+s-8)-2(s^2-7) = s^3-7s+6 = s(s^2-7)+6. If rho_0 < 1, (4.1) says at_3^3 >= T^{1-eps'}, and M = at_3^{s+2}/T = (at_3^3)^{(s+2)/3}a^{-(s-1)/3}T^{-1} >= T^{2(s-1)/3-eps'}, which is larger. For small eps' both contradict M <= C_*T^g, g < s/2+3/(s^2-7). This proves Theorem R6 (given (NG)). QED

## 6. Remarks

1. Where the dimension and positivity enter: nowhere, except through the k-planes. The thinness is [R4], [R4b]; the scales between t^2/T and t_3 are flat in dimension s+1 and give the rate 1 by [R5, Lemma 2]; the last scales [1,t^2/T] use the form with |x|^{-4}x, which is positive in all dimensions by [V].
2. For non-integer s > 5 the same scheme gives: if on the flat scales [T^{eps}t^2/T,t] the density at 0 grows inwards at most with the rate A_1, then c_mu <= T^{eps'}{a t(t/h)^{A_1}h}^2h^{s-5}, h = t^2/T, and M >= T^{s/2+} as soon as A_1 < 3/s; for A_1 = 0 the exponent is s/2+3/(2(s-2)).
3. For 3 < s < 5 the exponent 4 in 2.1 is replaced by s-1 (one-centre form of [R2], positive in all d for s <= 5).
