# 6. Theorem 3 (criterion of Alt–Caffarelli–Friedman type) and Theorem 4 (codimension two)

**6.1. The monotonicity formula.** Let N>=3 and let w_1,w_2>=0 be continuous and subharmonic on R^N, w_1w_2=0, w_1(p)=w_2(p)=0. Then
J(p,r)=r^{-4}Π_{i=1,2}∫_{B(p,r)}|∇w_i|^2|y-p|^{2-N}dy is finite and non-decreasing in r>0 ([ACF84, Lemma 5.1]; [PSU12, Theorem 2.4]). If J(p,.) is constant and positive on (0,∞), there are a unit vector e and a_1,a_2>0 with w_1=a_1((y-p).e)^+, w_2=a_2((y-p).e)^- ([PSU12, Theorem 2.9]; [CS05, Chapter 12]).

**6.2. Proof of Theorem 3.** Let F be the (n+1)-plane of the theorem, F≅R^N, N=n+1>=3, v=u+q with an affine function q, O a component of {X in F: v(X)>0}, and h as in the theorem. Put w_1=v 1_O. It is continuous on F (v=0 on the boundary of O in F), non-negative and Lipschitz. It is subharmonic, because v is subharmonic on O by Theorem 1 and w_1>=0 vanishes off O. Let w_2=h. The sets O and {h>0} are open, non-empty and disjoint, and F is connected.
So there is p in F outside of both, w_1(p)=w_2(p)=0. J(p,r) is non-decreasing, positive for large r (w_1 and w_2 are not constant), and bounded because w_1,w_2 are Lipschitz. Let J_∞=lim_{r->∞}J(p,r) in (0,∞).

*Blow-down.* Let z in Σ, R_j->∞ with μ_{z,R_j}->μ_∞, and let u_∞ be the potential of μ_∞ with u_∞(0)=0, q_0 the linear part of q. By Lemma 3.3 v_j(Y)=v(z+R_jY)/R_j -> v_∞:=u_∞+q_0 locally uniformly on R^d. Write (F-z)/R_j=e_j+E, E the linear space parallel to F, e_j->0. The functions w_{i,j}(Y)=w_i(z+R_j(e_j+Y))/R_j, Y in E, are equi-Lipschitz, and w_{i,j}(p_j)=0 for p_j=(p-z)/R_j-e_j->0.
Pass to a subsequence: w_{i,j}->w_{i,∞} locally uniformly on E. The limits are Lipschitz, >=0, subharmonic, and w_{1,∞}w_{2,∞}=0.
*The gradients converge in L^2_loc(E):* for χ in C_c^∞(E), ∫χ|∇w|^2=∫((1/2)w^2Δχ)-∫χwd(Δw) for w=w_{i,j}; the measures Δw_{i,j}>=0 converge weakly to Δw_{i,∞} and w_{i,j} converges uniformly on supp χ; so ∫χ|∇w_{i,j}|^2->∫χ|∇w_{i,∞}|^2, and together with the weak convergence this is strong convergence. Since |∇w_{i,j}| is bounded, the part near p_j of the integrals in J is uniformly small. Hence the functional J of (w_{1,∞},w_{2,∞}) at 0 is lim_jJ(p,R_jr)=J_∞ for every r>0.
By the case of equality w_{1,∞}=a_1(Y.e)^+ with a_1>0, |e|=1, e in E.

*Conclusion.* Let H={Y in E: Y.e>0}. If Y in H, then w_{1,j}(Y)>0 for large j, so w_{1,j}(Y)=v_j(e_j+Y)->v_∞(Y). So v_∞=a_1Y.e on H, and Δ_Eu_∞=0 on H. By (4.2) for μ_∞ and the plane E, for H^{n+1}-a.e. X in H ∫_{R^d\E}|(X-y)_{E^⊥}|^2|X-y|^{-n-3}dμ_∞(y)=0. So supp μ_∞ ⊂ E, and μ_∞ is flat by [CF]. By [BR, Theorem 2] μ is flat.

*The special cases.* (i) If {v>0}∩F is not connected, let O be one component and h=v 1_{O'}, O' another one. (ii) Let v<=c on a half-space H_1={X in F: (X-X_1).ν>0}. The set {v>c}∩F is not empty: otherwise the blow-down above gives v_∞<=0 on E and v_∞(0)=0, so v_∞=0 on E by the maximum principle, and (4.2) gives μ_∞(E)=0 and supp μ_∞ ⊂ E, a contradiction. Let O be a component of {v-c>0}∩F; it does not meet H_1. Take h=((X-X_1).ν)^+. ∎

**6.3. Proof of Theorem 4.** Let d=n+2, or more generally suppose that all measures in 𝓡(d-1,n,c_0,C_0) are flat. For d=n+2 this is [CF].

*Claim.* Let ν in 𝓡, 0 in supp ν, |e|=1, and suppose (a) y.e<=|y|^2/(2ρ_0) on supp ν∩B(0,ρ_0) for some ρ_0>0, or (b) y.e<=0 on supp ν. Then in case (a) ν has a flat blow-up at 0, and in case (b) ν is flat.
*Proof.* By [BR 1.3] ∫_{B(0,ρ_0)}|y.e||y|^{-n-1}dν(y)<=C_2; in case (b) for every ρ_0, so the integral over R^d is finite. In case (a) let r_j->0, in case (b) r_j->∞, with ν_{0,r_j}->ν_∞. For every N, ∫_{1/N<|y|<N}|y.e||y|^{-n-1}dν_{0,r_j}=∫_{r_j/N<|y|<Nr_j}|y.e||y|^{-n-1}dν->0. So supp ν_∞ ⊂ e^⊥≅R^{d-1}, and ν_∞ in 𝓡(d-1,n,c_0,C_0) is flat. In case (b) ν is flat by [BR, Theorem 2]. ∎(Claim)

(i) If B(p,ρ) does not meet Σ and |z-p|=ρ, z in Σ, put e=(p-z)/ρ. For y in Σ: |y-p|>=ρ gives (y-z).e<=|y-z|^2/(2ρ). By case (a) for ν=μ_{z,1} there are flat blow-ups at z, so E(z,s_j)->0 for some s_j->0 and z in Reg.
(ii) Let y.e<=ω(|y|)|y| on Σ with ω(t)->0 as t->∞. Fix z in Σ and a blow-down μ_∞ of μ at z. Then y.e<=0 on supp μ_∞ and 0 in supp μ_∞. By case (b) μ_∞ is flat, hence μ is flat. ∎
