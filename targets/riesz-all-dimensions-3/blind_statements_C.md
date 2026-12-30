Curated by Paata Ivanisvili

# Statements for a blind reconstruction (setting and claims only; no hints)

**Setting.** d≥2, 1<s<d real, K(z)=z|z|^{-s-1} on R^d∖{0}. Measures are positive Radon measures on R^d. B(x,r) is the closed ball.
A measure ν is *admissible* if ∬_{B×B}|x-y|^{1-s}dν(x)dν(y)<∞ for every ball B and ∫(1+|x|)^{-s-1}dν(x)<∞. For a Lipschitz vector field X: R^d→R^d with support in B(0,R) and A=B(0,2R) put
 𝓑_ν(X)=½∬_{A×A}K(x-y)·(X(x)-X(y))dν(x)dν(y)+∫X(x)·∫_{R^d∖A}[K(x-y)-K(-y)]dν(y)dν(x).
If ∫X dν=0, this number does not depend on R. ν is *reflectionless* if it is admissible and 𝓑_ν(X)=0 for every compactly supported Lipschitz field X with ∫X dν=0. ν is *Λ-nice* if ν(B(x,r))≤Λr^s for all x∈R^d, r>0.

**Theorem 1.** Let p∈R^d, κ>0, X_p(x)=(x-p)|x-p|^{-κ}. For a finite measure μ on R^d with compact support, p∉supp μ and ∬|x-y|^{1-s}dμdμ<∞ let
 Q_p(μ)=∬K(x-y)·(X_p(x)-X_p(y))dμ(x)dμ(y), 𝓔_p(μ)=∬(|x-p||y-p|)^{-κ/2}|x-y|^{1-s}dμ(x)dμ(y).
(i) If 0<κ<min(4,s-1), there is η>0, depending only on s and κ, with Q_p(μ)≥η𝓔_p(μ) for all such μ. If s>5 and κ=4, this holds with η=1-4/(s-1).
(ii) If s≥7 and κ=(s+1)/2, then Q_p(μ)≥η𝓔_p(μ) for all such (positive) μ with η=½-1/(s-1)-0.305>0. In particular the constant does not depend on d.
(A computer-assisted verification of an inequality between explicit elementary functions of two real variables is allowed.)

**Theorem 2.** Let ν be reflectionless and ∫∫_0^∞(ν(B(x,r))/r^s)²(dr/r)dν(x)<∞. If s>3, then ν=0. If 1<s≤3 and ν is Λ-nice for some Λ, then ν=0. (For s≤3 the three-point identity for ∫|R^sμ|²dμ and its positivity for s≤3 in every dimension, sheet of problem N041, may be used.)

**Theorem 3.** Let s>2, and let ν≠0 be Λ-nice and reflectionless. Put g_s=(s+1)/2 for s≥7 and g_s=min{4, s+½-(s+¼)^{1/2}} for 2<s<7. Then g_s>s/2, and limsup_{R→∞}R^{-g}ν(B(0,R))=∞ for every g<g_s.

**Theorem 4.** Let η: [0,∞)→[0,1] be continuous, non-increasing, η=1 on [0,1], η=0 on [2,∞), θ_ν(x,r)=r^{-s}∫η(|y-x|/r)dν(y), R_εμ(x)=∫_{|x-y|>ε}K(x-y)dμ(y). Suppose that there is no constant C such that
 ∫∫_0^∞(μ(B(x,r))/r^s)²(dr/r)dμ(x)≤C(liminf_{ε→0}∫|R_εμ|²dμ+Λ²μ(R^d)) for all Λ>0 and all finite measures μ with μ(B(x,r))≤Λr^s for all x, r.
Then there is a Borel probability measure P on the space of Radon measures on R^d (vague topology) such that P-almost surely ν is reflectionless, θ_ν(0,1)=1 and 0∈supp ν, and such that with S_ρν(A)=ν(ρA)/(ρ^sθ_ν(0,ρ)) and τ_yν(A)=ν(y+A)/θ_ν(y,1)
 (I1) E_P[G(S_ρν)θ_ν(0,ρ)²]=E_P[G(ν)] for every ρ>0 and every Borel function G≥0;
 (I2) E_P∫G(ν,y)dν(y)=E_P∫G(τ_yν,-y)θ_ν(y,1)dν(y) for every Borel function G≥0 of (ν,y);
 (I3) if s>3, then ∫∫_0^∞(ν(B(x,r))/r^s)²(dr/r)dν(x)=∞ P-almost surely.
