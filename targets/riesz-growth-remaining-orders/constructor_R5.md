Curated by Paata Ivanisvili

# N055: small scales are controlled by the density, all s, all d (constructor R, fifth report)

30 December 2026. [R4] = `constructor_R4.md`, [R4b] = `constructor_R4b.md`. Notation of [R4]; u(y,rho) = rho^{1-s}mu(B(y,rho)).

**Status: Section 1 complete, checked only by the author. The rest is in progress.**

## 1. Energy on scales below lam

For lam > 0 let p_lam(x) = int_{|x-x'|<lam}|x-x'|^{1-s}dmu(x'), and for y in E
H_lam(y) = sum_{lam<=2^i<=T/4}(lam/2^i)u(y,2^i)+lam g(y,lam), g(y,lam) = sup{|q+F(x)| : x in E cap B(y,2lam)}.
(The sum is comparable with lam sum_{lam<=2^i<=T/4}theta(y,2^i).)

**Theorem 1.** There is C_0 = C_0(s) such that for every del in (0,del_0], all large T (depending on mu, del), T^{-1} <= lam <= T/2^{20} and every bounded Borel function f >= 0 with compact support in B(0,T/2^{8}) the following holds. Let Y be the set of all y in E with f(y) > 0 and f(y)/2 <= f(x) <= 2f(y) for all x in E cap B(y,2^{9}lam). Then
int f p_{64lam}dmu <= T^{C_0del}int f H_lam dmu+2int_{E minus Y}f p_{64lam}dmu.
(In the applications f is a high power of a function that varies at a scale >= T^{eps}lam, and the last term is negligible as in [R4, 5.2].)
Proof. *(a) Typical centres for truncated potentials.* Put P = p_{64lam}, W'(y,rho) = int_{B(y,rho)}P dmu, en'(y,rho) = rho^{1-s}W'(y,rho). We repeat [R4, Section 4] for R <= lam with P in place of p. In the proof of [R4, 4.1] the potential p enters (1) through R^{-gam}W(y,2R) (pairs with |x-x'| < 8R <= 64lam: here P may be used), (2) through M(y,rho) <= W'(y,4rho) (rho <= 2lam), and (3) in the comparison p <= p_nu+CU(y,R) on B(y,R/2); now P <= p_nu+CU'(y,R) with U'(y,R) = sum_{R<=2^i<=128lam}u(y,2^i). The field of the charges outside B(y,4R) on E cap B(y,2R) is, by [R4b, Section 2], bounded by g(y,R)+C sum_{2^i>=R}theta(y,2^i), and
R g(y,R)+CR sum_{2^i>=R}2^{-i}u(y,2^i) <= C{U'(y,R)+H_lam(y)} for R <= lam.
So (4.1) holds for en' with V(y,R) replaced by V'(y,R) = en'(y,4R)+U'(y,R)^2+H_lam(y)^2. The proof of [R4, 4.2] applies with R_* = lam, rho_min = T^{-4s}, the measure f P dmu (the sum over the scales rho_j <= lam of int f G_jdmu is <= C_tau int f P dmu, since the G_j involve only u(x,2^i) with 2^i <= 16lam), and with the set Y of the theorem. As U'(y,lam) <= CH_lam(y), we get a set G in Y with int_{Y minus G}f P dmu <= (1/4)int f P dmu and
(1.1) P(y) <= Lam_*{en'(y,64lam)^{1/2}+H_lam(y)} for y in G, Lam_* := T^{C(s)del} (powers of log T are absorbed for large T; also rho_min <= H_lam(y), because H_lam(y) >= c lam T^{-1}u(y,T/4) >= c_mu lam T^{-s}).
*(b) The term en'.* For kap in (0,1), en'^{1/2} <= kap en'/u+u/kap with u = u(y,128lam). For x in B(y,64lam), u(y,128lam) >= (128lam)^{1-s}mu(B(x,64lam)). By Fubini
int_Yf(y)en'(y,64lam)/u(y,128lam)dmu(y) = int P(x)int_{Y cap B(x,64lam)}f(y)(64lam)^{1-s}/u(y,128lam)dmu(y)dmu(x) <= C int f P dmu,
since f(y) <= 2f(x) for y in Y, |x-y| < 64lam. So int_Yf en'(.,64lam)^{1/2}dmu <= Ckap int f P dmu+kap^{-1}int f u(.,128lam)dmu, and u(.,128lam) <= CH_lam.
*(c)* By (a), int f P dmu <= (4/3)(int_Gf P dmu+int_{E minus Y}f P dmu), and int_Gf P dmu <= Lam_*{Ckap int f P dmu+Ckap^{-1}int f H_lam dmu}. Take kap = c/Lam_* with small c: int f P dmu <= CLam_*^2int f H_lam dmu+2int_{E minus Y}f P dmu (int f P dmu is finite). QED

**Remarks.** 1. No thinness, no positivity condition and no restriction on d. The loss T^{C_0del} comes from the exponent gam = s-1-2del of the field and from the boundedly many exceptional scales.
2. Theorem A of [R4] is a special case: p = p_{64lam}+O(sum_{2^i>=lam}u(.,2^i)), and for lam >= t one has u(y,2^i) <= M2^{i(1-s)}.
3. Weights that are comparable at scale lam are for example: functions of the distance to a fixed point that vary at a scale >= Clam; sums over scales rho >= lam of rho^{c}u(.,rho) (since u(x,rho) <= Cu(y,2rho) for |x-y| <= rho; use smooth cut-offs in the definition of u); products of such functions.

**Lemma 2 (flat measures, truncated potentials).** Let y in E, |y| <= T/2^{10}, 0 < rho_0 <= R/8, R <= T/2^{12}, N the orthogonal complement of a k-dimensional subspace (k = floor(s)+1), and suppose |(x-y)_N| <= b_0max(|x-y|,rho_0) for all x in E cap B(y,2R) (b_0 = b_0(d,s,del) from [R4, 3.2]). With P = p_{64R}, en'(y,rho) = rho^{1-s}int_{B(y,rho)}P dmu:
en'(y,rho) <= C_del(R/rho)^{2del}{en'(y,4R)+H_R(y)^2} for rho_0 <= rho <= R.
Proof. This is the flat case of [R4, 4.1] with P in place of p, as explained in part (a) of the proof of Theorem 1 (lam = R; U'(y,R) <= CH_R(y)). The hypothesis is weaker than in [R4, 3.2, 4.1], where |(x-y)_N| <= b_0rho_0 was assumed; but in the proof of [R4, 3.2] the bound of the heights is used only in the form |x_N| <= del_1om(x), del_1 >= b_0 (in (i): positions move by at most 2del_1om; in (iii): |x_L-x'_L| >= |x-x'|-2del_1om_*), and om(x) >= max(|x|,rho_0). QED
