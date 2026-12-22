# 8. Theorem 5 (affine minorant)

**8.1. Lemma (cones).** Let μ in 𝓡 be n-homogeneous about 0 in Σ, with ∫φ(|y|)y dμ=0 for φ in C_c^∞(0,∞), and u its potential with u(0)=0. Then u(λx)=λu(x) for λ>0, and u=0 on Σ.
*Proof.* μ_{0,λ}=μ, so Lemma 3.3(b) gives u(λx)/λ=u(x). Let y in Reg, y != 0. For λ near 1, λy in Σ is close to y, so u(λy)=u(y) by 3.4(ii). Hence u(y)=0. Reg is dense in Σ (Lemma 7.6) and u is continuous. ∎

**8.2. The remainder at conical ends.** For μ in 𝓡, x in Σ and y in Σ\{x} let h_x(y)=∫log(|z-x|/|y-x|)e_x(y,z)dμ(z). By (7.1), (3.1) and |log(q/p)|<=C|y-z|/p for |log(p/q)|<=1 the integral converges absolutely, |h_x(y)|<=C|y-x|^{-n}, and h_x is continuous on Σ\{x}. Put

η_x(t)=∫_{e^t<=|y-x|<e^{t+1}}h_x(y)dμ(y), |η_x(t)|<=C.

*Lemma.* (a) If μ is as in 8.1, then ∫_{1<=|y|<e}h_0(y)dμ(y)=0. (b) Let x in Σ. If all blow-ups and blow-downs of μ at x are as in 8.1, then η_x(t)->0 as t->±∞, and there are cut-offs F_j=F_{a_j,b_j,T_j} with a_j->-∞, b_j->∞, T_j->∞ and I_x(F_j(log|.-x|))->0.
*Proof.* (a) In polar coordinates dμ=r^{n-1}dr dσ(ω), σ a finite measure on S^{d-1} without atoms (n>=2), ∫ω dσ=0. By homogeneity h_0(λy)=λ^{-n}h_0(y), so the integral is ∫h_0(ω)dσ(ω). Fix ω in supp σ. For ω' != ω let g(q)=|ω-qω'|^{1-n}. By Euler's relation (n-1)ω.(ω-qω')|ω-qω'|^{-n-1}=(n-1)g+q g'(q), so
q^{n-1}e_0(ω,qω')=nq^{n-1}g+q^ng'-1=(d/dq)(q^ng-q). Integrate by parts:
∫_0^R log q (d/dq)(q^ng-q)dq=log R·(R^ng(R)-R)-∫_0^R(q^{n-1}g-1)dq, and R^ng(R)-R=(n-1)ω.ω'+O(1/R).
Integrate over ω' with respect to σ (all integrals converge absolutely; ∫ω'dσ=0) and let R->∞:
h_0(ω)=-lim_{R->∞}∫_{|z|<R}(|ω-z|^{1-n}-|z|^{1-n})dμ(z).
By (3.3), and since ∫_{|z|<R}c dμ=0 by the centering, the limit is -(n-1)(u(ω)+A.ω), u(0)=0. As u=0 on Σ, h_0(ω)=(n-1)A.ω for ω in supp σ, and ∫h_0dσ=(n-1)A.∫ωdσ=0.
(b) If t_j->±∞, pass to a subsequence with μ_{x,e^{t_j}}->μ_∞. The kernel log(q/p)e_x(y,z) is continuous off the diagonal, its integrals over |y-z|<θ and over q<θ, q>1/θ are small uniformly for small θ, and {|y|=1},{|y|=e} are μ_∞-null; so η_x(t_j)->∫_{1<=|y|<e}h_0dμ_∞=0 by (a). This proves η_x(t)->0.
On the ramp [b,b+T] of F=F_{a,b,T}, F(log q)-F(log p)=-(log(q/p))/T as long as both arguments are in [b,b+T]. The pairs for which this is violated contribute <=(C/T)∫e^{-|τ|}(1+|τ|)^2dτ<=C/T to I_x(f) (near the diagonal use the factor |y-z|/p). So
I_x(f)=-(2/T)∫_{b<=log p<=b+T}F(log p)h_xdμ+(2/T)∫_{a-T<=log p<=a}F(log p)h_xdμ+O(1/T),
and, F being Lipschitz with constant 1/T, |I_x(f)|<=C(sup_{t>=b}|η_x(t)|+sup_{t<=a}|η_x(t)|)+C/T. Choose T_j->∞, then b_j->∞ and a_j->-∞. ∎

**8.3. Proposition (constant potential).** If (n,d) is good, μ in 𝓡 and u is constant on Σ, then μ is flat.
*Proof.* Let x in Σ. By (7.4) and (7.5) Q_x(fμ)=I_x(f)<=C for all cut-offs. By Lemma 7.5 the blow-ups and blow-downs at x are homogeneous and centred, and their potentials are constant on their supports; so 8.2(b) applies and Q_x(F_j(log|.-x|)μ)=I_x(F_j(log|.-x|))->0 with F_j=1 on [a_j,b_j]↑R. By (7.6) V^ψ_rμ(x)=0 for all r>0 and all admissible ψ. Since x in Σ was arbitrary, μ is flat by (7.3). ∎

**8.4. Proof of Theorem 5.** Let u(y)>=u(x)+ℓ.(y-x) on Σ. By Lemmas 7.4, 7.5 every blow-down μ_∞ of μ at x is homogeneous about 0 and centred. By Lemma 8.1 its potential vanishes on its support, so it is flat by 8.3. By [BR, Theorem 2] μ is flat.
(i) is 8.3. (ii) A measure μ in 𝓡 that is n-homogeneous about a point 0 in Σ is centred: by [BR 1.2] |∫_{1<=|y|<R}K(-y)dμ|=log R |∫ωdσ|<=C_1. So 8.1 and 8.3 apply.
(iii) Suppose there are non-flat μ_j in 𝓡(d,n,c_j,C_j) with C_j/c_j->1. The notion "reflectionless" is invariant under multiplication by constants, so we may take c_j=1, C_j<=2. By [BR, Theorem 2] and scaling we may assume 0 in Σ_j, E_j(0,1)>=ε/2, ε=ε(d,n,1,2). A subsequence converges to μ in 𝓡(d,n,1,2) with μ(B(x,r))=r^n for all x in Σ, r>0 (weak convergence and the bounds for μ_j), and μ is not flat by (2.2) of [BR].
*Claim: u is affine on Σ.* Let 0,x in Σ. For R>2|x| the measures of B(0,R) and B(x,R) agree and their symmetric difference is contained in {R-|x|<=|z|<=R+|x|}, of measure <=CR^{n-1}|x|; on it Φ(x-z)=Φ(Re_1)+O(|x|R^{-n}). So ∫_{B(0,R)}Φ(x-z)dμ(z)=∫_{B(x,R)}Φ(x-z)dμ(z)+O(|x|^2/R)=∫_{B(0,R)}Φ(-z)dμ(z)+O(|x|^2/R), because the integral of a radial function over B(x,R) depends only on the function r->μ(B(x,r)). Insert this into (3.3):
u(x)-u(0)=-x.(∫_{B(0,R)}c dμ+A)+O(|x|^2/R). Letting R->∞ (for R in a sequence along which the bounded vectors ∫_{B(0,R)}c dμ converge, see [BR 1.2]) we get u(x)-u(0)=x.ℓ with ℓ independent of x. This proves the claim. By Theorem 5 μ is flat, a contradiction. ∎
