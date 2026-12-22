Curated by Paata Ivanisvili

# Reflectionless measures for the s-Riesz transform: a remark on gaps in the support (N055, N051, N052)

Constructor A, third part. Tuesday 22 December 2026, 05:35 PT. Supplement to `constructor_A.md` and `constructor_A2.md`; the notation (nice, reflectionless, K_s) is that of `blind_statements_A.md`, Section 1.

**Status: the proposition is PROVED (short, self-contained); the discussion after it is heuristic.**

**Proposition A3.1.** Let 1<=s<d (s may be an integer), let μ be Λ-nice and reflectionless for the s-Riesz transform, x_0 in R^d and 0<2T<=ρ. If μ({T<=|x-x_0|<ρ})=0, then

    μ(B(x_0,T)) <= C(d,s) Λ T^{s+1}/ρ.

*Proof.* Let x_0=0, ν=μ|_{B(0,T)}, m=ν(R^d); suppose m>0 and put c=m^{-1}∫y dν(y). Let η in Lip_0, η=1 on B(0,T), η=0 off B(0,3T/2), and f_i(y)=(y_i-c_i)η(y). As μ has no mass in {T<=|y|<ρ}, ∫f_idμ=∫(y_i-c_i)dν=0. Let ψ in Lip_0 be 1 in a neighbourhood of supp η, with support in B(0,ρ). In the definition of <R(f_iμ),1>_μ the integrals only see ν on B(0,ρ), where ψ=1 on supp ν, and μ on {|x|>=ρ}, where ψ=0. So the i-th component of <R(f_iμ),1>_μ=0 is

    0 = ½∬K_{s,i}(x-y)(y_i-x_i)dν(x)dν(y) + ∫_{|x|>=ρ}∫K_{s,i}(x-y)(y_i-c_i)dν(y)dμ(x),

where K_{s,i} is the i-th component of K_s. Sum over i. As Σ_iK_{s,i}(x-y)(y_i-x_i)=-|x-y|^{1-s}, the first sum is -½∬|x-y|^{1-s}dνdν; it is finite, since ∫|x-y|^{1-s}dν(y)<=CΛT for a Λ-nice ν with diameter at most 2T (s>=1). In the second sum ∫(y-c)dν(y)=0, so K_s(x-y) may be replaced by K_s(x-y)-K_s(x-c); as |y|,|c|<=T<=ρ/2<=|x|/2, this is at most C|y-c||x|^{-s-1}. Therefore

    ½∬|x-y|^{1-s}dν(x)dν(y) <= C∫|y-c|^2dν(y) ∫_{|x|>=ρ}|x|^{-s-1}dμ(x) <= CΛmT^2/ρ,

because ∫_{|x|>=ρ}|x|^{-s-1}dμ<=CΛ/ρ. Since s>=1 and |x-y|<=2T on supp ν×supp ν, the left side is at least ½m^2(2T)^{1-s}. Hence m<=CΛT^{s+1}/ρ. QED

*What it says.* If μ != 0 and m(T)=μ(B(x_0,T))>0, then supp μ meets {T<=|x-x_0|<=C(d,s)ΛT^{s+1}/m(T)}: a cluster of mass m and size T can be isolated only up to a distance of order T^{s+1}/m. For s-AD regular measures this is the trivial statement that gaps have bounded ratio.

*Discussion [heuristic].* The proposition explains the exponent 2k/(3s+3-2k) of [constructor_A.md, Theorem 2(a)]. Let k-1<s<k. A flat k-dimensional disc of size T, with density of order T^{-k/3} and profile (T^2-|y|^2)^{(s+1-k)/2}, is in equilibrium with an external confining field that is linear in y (the classical equilibrium measure of a Riesz kernel in a quadratic field); its mass is of order T^{2k/3}, the size at which Theorem A2.2 is critical. With the longest gap allowed by the proposition, ρ~T^{s+1-2k/3}, one gets μ(B(0,ρ))~T^{2k/3}=ρ^{2k/(3s+3-2k)}. So a better exponent for all large R in N055 has to exclude isolated equilibrium clusters of this kind, that is, it has to use more than the balance of one cluster with a far field. The same picture suggests where possible counterexamples to N052(a) for s>4/3 would have to be looked for: hierarchies of such discs. For s<4/3 they are excluded by Theorem 1. [No claim.]
