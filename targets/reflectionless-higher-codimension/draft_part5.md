# 7. Good pairs: the quadratic form at a point of the support

In Sections 7–9 (n,d) is a good pair, n>=2. [RSF] is the file `targets/riesz-square-function/constructor_A.md` (audited in this project; not refereed). This is the only place where "good" is used.

**7.1. The form.** For x in R^d and distinct y,z different from x let p=|y-x|, q=|z-x|,

e_x(y,z)=p^{-n-1}[|y-z|^{1-n}-q^{1-n}]+(n-1)K(y-x).K(y-z), B_x(y,z)=e_x(y,z)+e_x(z,y).

(This is the kernel B_x of [RSF, Theorem 2] with s=n; e_x is the kernel A of [RSF, 4.4].) By [RSF, 4.4 and (5.2)]

(7.1) |e_x(y,z)|<=C(pq)^{-n}min(p/q,q/p) if |log(p/q)|>=1; |e_x(y,z)|<=Cp^{-n}|y-z|^{-n} if |log(p/q)|<=1; |B_x(y,z)|<=Cp^{-n-1}|y-z|^{1-n} if |log(p/q)|<=1.

For a finite measure ν with growth ν(B(y,r))<=Λr^n and x at positive distance from supp ν put Q_x(ν)=∬B_x(y,z)dν(y)dν(z) (absolutely convergent). *Imported:* since (n,d) is good, by [RSF, Theorem 2', (5.4), (5.5)]

(7.2) Q_x(ν)>=0, and ∫_0^∞|V^ψ_rν(x)|^2dr/r<=C(ψ)Q_x(ν) for every admissible ψ, V^ψ_rν(x)=r^{-n}∫ψ((y-x)/r)dν(y).

"Admissible" means ψ(w)=φ(|w|)Y(w/|w|), φ in C_c^∞(0,∞), Y a spherical harmonic of degree l, and for l != 1 ∫_0^∞φ(t)t^{n-1}dt=0 (for l=0 and equality in (G) also ∫φt^{n-1}log t dt=0). Also imported is [RSF, Lemma 6.1] with its first step:

(7.3) if V^ψ_rν(x)=0 for all admissible ψ and all r>0, then ν is n-homogeneous about x: ν(x+λA)=λ^nν(x+A) for λ>0, A ⊂ R^d\{0} Borel, and ∫φ(|y-x|)(y-x)dν(y)=0 for φ in C_c^∞(0,∞); if this holds for every x in supp ν != ∅ and ν in 𝓡, then ν is flat.

**7.2. Lemma (exact identity).** Let μ in 𝓡, x in Σ, f: R^d->[0,1] Lipschitz with compact support in R^d\{x}. Then

(7.4) Q_x(fμ)=-2(n-1)∫f(y)^2|y-x|^{-n-1}(u(y)-u(x))dμ(y)+I_x(f), I_x(f)=2∬f(y)(f(z)-f(y))e_x(y,z)dμ(z)dμ(y),

the last integral being absolutely convergent.
*Proof.* Absolute convergence: near the diagonal |f(z)-f(y)|<=C|y-z| and (7.1), (3.1); for z far away or near x use the first bound in (7.1). Since B_x is absolutely integrable, Q_x(fμ)=lim_{η->0}2∬_{|y-z|>η}f(y)f(z)e_x(y,z)dμdμ. Write f(z)=f(y)+(f(z)-f(y)). So Q_x(fμ)=2J+I_x(f), J=lim_{η->0}∬_{|y-z|>η}f(y)^2e_x(y,z)dμ(z)dμ(y).
Let V(y)=f(y)^2K(y-x), a Lipschitz field with compact support, and E a large ball. By antisymmetry ∬_{E×E,|y-z|>η}V(y).K(y-z)dμdμ=(1/2)∬_{E×E,|y-z|>η}(V(y)-V(z)).K(y-z)dμdμ, which converges as η->0. By (3.2) for the components of V its limit is
∫V(y).{A+∫_Ec dμ-∫_{E^c}[K(y-z)-c(z)]dμ(z)}dμ(y). Insert this into J. With V(y)=f^2p^{-n-1}(y-x) and K(y-x).K(y-z)=p^{-n-1}(y-x).K(y-z) the terms with K(y-z), z in E^c, cancel, and
J=∫f(y)^2p^{-n-1}{∫[|y-z|^{1-n}-|x-z|^{1-n}+(n-1)(y-x).c(z)]dμ(z)+(n-1)A.(y-x)}dμ(y).
By (3.3) and Φ=-|.|^{1-n}/(n-1) the bracket is -(n-1)(u(y)-u(x)). ∎

**7.3. Cut-offs.** For a<b, T>=1 let F=F_{a,b,T}: R->[0,1] be 1 on [a,b], 0 outside [a-T,b+T], linear in between, and f(y)=F(log|y-x|). Then

(7.5) |I_x(f)|<=C, C independent of a,b,T.

*Proof.* If |log(p/q)|<=1, |f(z)-f(y)|<=C G(log p)|y-z|/p with G(t)=sup_{|t'-t|<=1}|F'(t')|; so this part is <=C∫G(log p)p^{-n-1}∫_{|z-y|<=Cp}|y-z|^{1-n}dμ(z)dμ(y)<=C∫G(log p)p^{-n}dμ(y)<=C. If |log(p/q)|>=1, use (7.1), |F(t+τ)-F(t)|<=min(1,|τ|/T), and the fact that this difference vanishes unless one of the two ramps meets the interval between t and t+τ, that is, except for a set of t of measure <=2(T+|τ|). As μ({e^t<=|y-x|<e^{t+1}})<=Ce^{nt}, this part is <=C∫_{|τ|>=1/2}e^{-|τ|}((|τ|+1)/T)(T+|τ|+1)dτ<=C, because T>=1. ∎

If ψ is supported in {α<=|w|<=β}, then V^ψ_r(fμ)(x)=V^ψ_rμ(x) for e^a/α<=r<=e^b/β. So by (7.2)

(7.6) ∫_{e^a/α}^{e^b/β}|V^ψ_rμ(x)|^2dr/r<=C(ψ)Q_x(F_{a,b,T}(log|.-x|)μ).

**7.4. Lemma (affine minorant).** Let x in Σ, ℓ in R^d, and u(y)>=u(x)+ℓ.(y-x) for all y in Σ. Then Q_x(fμ)<=C(1+|ℓ|) for all cut-offs of 7.3.
*Proof.* By (7.4), (7.5): Q_x(fμ)<=2(n-1)ℓ.∫f^2K(x-y)dμ(y)+C, and by [BR 1.2] and Fubini (F^2 is a superposition of indicator functions with total variation 2) the integral is bounded by 2C_1. ∎

**7.5. Lemma (conical limits).** If x in Σ and sup_{a<b}Q_x(F_{a,b,1}(log|.-x|)μ)<∞, then every blow-up and every blow-down of μ at x is n-homogeneous about 0 and satisfies ∫φ(|y|)y dμ_∞=0 for φ in C_c^∞(0,∞).
*Proof.* By (7.6) ∫_0^∞|V^ψ_rμ(x)|^2dr/r<∞ for every admissible ψ. For μ_{x,r_j}->μ_∞, V^ψ_rμ_{x,r_j}(0)=V^ψ_{rr_j}μ(x)->V^ψ_rμ_∞(0) for every r>0, and ∫_{1/N}^N|V^ψ_rμ_{x,r_j}(0)|^2dr/r->0. So V^ψ_rμ_∞(0)=0 for all r (continuity in r). Use (7.3). ∎

**7.6. Lemma (porosity).** For every η>0 there is λ=λ(η,d,n,c_0,C_0)>0 such that for μ in 𝓡, x in Σ, r>0 there are z in Σ∩B(x,r/2) and s in [λr,r/4] with E(z,s)<=η. Hence S(μ) is porous in Σ, μ(S)=0, H^n(S)=0 and Reg is dense in Σ.
*Proof.* Let x=0, r=1 and χ(x)=(1-|x|)^+. Let f_x=F_{a,0,1}(log|.-x|), a<0. Integrate (7.4) against χ(x)dμ(x). The function f_x(y)^2|y-x|^{-n-1} is symmetric in x,y, so the first term equals (n-1)∬(χ(y)-χ(x))f_x(y)^2|y-x|^{-n-1}(u(y)-u(x))dμdμ, which is <=C∬_{|x|<=4,|y-x|<=e}|y-x|^{1-n}dμdμ<=C. With (7.5): ∫χQ_x(f_xμ)dμ<=C, uniformly in a. By (7.6), for every admissible ψ

(7.7) ∫_{B(0,1/2)}∫_0^{c(ψ)}|V^ψ_rμ(x)|^2(dr/r)dμ(x)<=C(ψ).

Suppose that the lemma fails for some η. Then there are μ_j in 𝓡, 0 in Σ_j, λ_j->0 with E_j(z,s)>η for z in Σ_j∩B(0,1/2), λ_j<=s<=1/4. Let ψ_1,ψ_2,... be the countable family of [RSF, 6.2]. By (7.7) and the pigeonhole principle there are N_j->∞ and r_j with λ_j<=r_j/N_j, N_jr_j->0, such that Σ_{i<=N_j}∫_{B(0,1/2)}∫_{r_j/N_j}^{N_jr_j}|V^{ψ_i}_rμ_j|^2(dr/r)dμ_j<=1/N_j^{n+1} (choose N_j growing slowly: the number of disjoint windows [r/N_j,N_jr] in [λ_j,1] tends to ∞).
By a covering argument there is z_j in Σ_j∩B(0,1/4) such that the same integral over B(z_j,N_jr_j) is <=C N_j^{-n-1}(N_jr_j)^n=CN_j^{-1}r_j^n. Rescale: ν_j=(μ_j)_{z_j,r_j}->ν along a subsequence. For fixed i and R, ∫_{B(0,R)}∫_{1/R}^R|V^{ψ_i}_rν_j|^2(dr/r)dν_j->0, and V^{ψ_i}_rν_j->V^{ψ_i}_rν locally uniformly in (r,y).
So V^{ψ_i}_rν(y)=0 for all y in supp ν, r>0 and i, hence for all admissible ψ, and ν is flat by (7.3). But E_{ν_j}(0,1)=E_j(z_j,r_j)>η, which contradicts (2.2) of [BR].
The consequences: apply the first part with η=ε_2 and Lemma 3.4: each ball B(x,r), x in Σ, contains a ball B(z,δ_0s) with z in Σ, s>=λr that does not meet S. Lebesgue's density theorem for the doubling measure μ gives μ(S)=0. ∎
