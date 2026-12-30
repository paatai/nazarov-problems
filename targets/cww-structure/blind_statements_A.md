Curated by Paata Ivanisvili

# N034, constructor A: statements only (no proofs)

## Setting

M(a,b)=(a+b)/√(4+(b-a)²), φ(x)=e^{-x²/2}, Φ(x)=∫_x^∞φ. 𝔹 is the least function B≥0 on ℝ that is continuous, non-increasing, equal to 1 on (-∞,0] and satisfies 2B(M(a,b))≥B(a)+B(b) for all a,b.
Known facts that may be used (arXiv:2204.01336, proved there without a computer): 𝔹(x)≤1/(1+x²) for x≥0; K(x)=1/(1+x²) satisfies 2K(M(a,b))≥K(a)+K(b) for a,b≥0; 𝔹(1)=½; 𝔹=cΦ on [√3,∞) for a constant c, and 𝔹≤cΦ on ℝ;
2Φ(M(a,b))≥Φ(a)+Φ(b) if M(a,b)≥√3.

A *splitting* of x is a pair a<b with M(a,b)=x; it is *extremal* if 2𝔹(x)=𝔹(a)+𝔹(b). 𝔻 = dyadic rationals s≥0. For s∈𝔻∖ℤ let n be the least integer with 2ⁿs∈ℤ, s^±=s±2^{-n}.
L(x)=log(-𝔹'(x)/φ(x)); h=(b-a)/2; g(a,b)=(b²-a²)/2-log((1+bh)/(1-ah)); ψ(a,b)=½(Φ(a)+Φ(b))-Φ(M(a,b)).

## Main claim (status: proved with certified computation)

**Theorem A.** There are compact intervals I_s=[q_s,r_s], s∈𝔻, with I_0={1} and I_s⊂(1,√3) for s>0, such that:
1. q_s<r_s for s>0; r_s<q_t for s<t; r_i→√3 as i→∞ (i integer); the union of the I_s is dense in (1,√3).
2. If x∈I_{i+1}, i≥0 an integer, then x has exactly one extremal splitting (a,b), and a∈I_i, b>√3. If x∈I_s, s∉ℤ, then x has exactly one extremal splitting (a,b), and a∈I_{s^-}, b∈I_{s^+}. If x∈(1,√3) is in no I_s, then x has no extremal splitting.
3. On I_{i+1}, 𝔹(x)=max{½(𝔹(a)+cΦ(b)): a∈I_i, b≥√3, M(a,b)=x}; on I_s, s∉ℤ, 𝔹(x)=max{½(𝔹(a)+𝔹(b)): a∈I_{s^-}, b∈I_{s^+}, M(a,b)=x}. The maximizing pair satisfies L(b)-L(a)=g(a,b) if a>1 (L=log c on [√3,∞)). 𝔹 is real-analytic on every I_s, and 𝔹''+x𝔹'<0 there. For x∈I_s, 𝔹(x)=p_s/2+cΣ_jw_jΦ(b_j(x)), a finite sum with b_j(x)>√3, dyadic w_j>0, Σw_j=1-p_s, p_s=2^{-i}(1-(s-i)/2) for i≤s≤i+1.
4. For consecutive s<t among the points of [i,i+1] with denominator 2ⁿ let ℓ be affine in the variable Φ(x) and equal to 𝔹 at r_s and q_t. Then 0≤𝔹-ℓ≤C·16^{-n} on [r_s,q_t] and q_t-r_s≤C·2^{-n}, with an absolute constant C. The arcs of level n have length ≤C·8^{-n}.
5. 𝔹 is C¹ on (1,∞) and has a corner at 1: the lower left derivative is ≥-½, and 𝔹'(1+)<-0.74. L is continuous, non-decreasing, absolutely continuous on (1,√3), and L'=0 almost everywhere outside the arcs. In every interval between two arcs the complement of the arcs has positive measure.
6. There are a_0=1, a_{j+1}=M(a_j,b_j), b_j>√3, with R(a_j,b_j)=g(a_{j+1},b_{j+1}) for all j (R is defined below), and c=1/(2(Φ(1)-V_0)), V_0=Σ_{j≥0}2^{j+1}ψ(a_j,b_j); c=1.28611247743893899777…; a_i∈I_i.

Certified position of the first arcs: [1.40548,1.40750]⊂I_1⊂[1.40050,1.40775], [1.6207,1.6333]⊂I_2⊂[1.6069,1.6338], [1.7021,1.7094]⊂I_3⊂[1.6970,1.7096].

## Intermediate claims

Notation: μ=(a+b)/2, d=1+h², m=M(a,b), U=1+bh, V=1-ah; for 1≤a,b≤√3, U,V>0;
P=log U-(3/2)log d+(a²-m²)/2=log(2M_aφ(m)/φ(a)), R=log V-(3/2)log d+(b²-m²)/2=log(2M_bφ(m)/φ(b)), g=R-P.

**A1 (density; proved).** ψ(a,b)=∬_{a<p<q<b}w(p,q)φ(p)φ(q)dpdq with w=φ(m)h²μ(3-μ²+3h²)/(4d^{7/2}φ(a)φ(b)); on 1≤a<b≤√3, w>0 is strictly increasing in b and strictly decreasing in a.

**A2 (four points; proved with certified computation).** For 1≤y₁≤y₂≤y₃≤y₄≤√3 and M_{ij}=M(y_i,y_j): M(M₁₄,M₂₃)≥max{M(M₁₂,M₃₄), M(M₁₃,M₂₄)}.
It follows from A1 and three inequalities for R, P:
(A') e^{R(y₁,q)}-2e^{R(N,q)}+e^{R(y₂,q)}≥(1-e^{P(N,y₂)})e^{R(y₁,q)} for y₁≤y₂≤q, N=M(y₁,y₂) [by hand];
(B') 2e^{P(p,N')}-e^{P(p,y₃)}-e^{P(p,y₄)}≥e^{R(y₃,N')}-1 for p≤y₃≤y₄, N'=M(y₃,y₄) [certified];
(FI) R(y₁,q)-R(y₂,q)≥R(M(y₁,y₃),M(y₂,q))-P(M(y₁,q),M(y₂,y₃)) for y₁≤y₂≤y₃≤q [certified].

**A3 (contact chain; certified).** The chain of item 6 exists; with T_j=√3-a_j, b_j=a_j+2T_jz_j: T_1=0.3245442906…, T_2=0.0986614812…, T_3=0.0225834520…, T_4=0.0046693344…, z_0=1.1227705739…, z_1=0.9116810632…, z_2=0.8289530321…, z_3=0.8059081814…,
and z_j∈[0.7994812,0.7994815], T_{j+1}/T_j∈[0.200517,0.200520] for j≥10. Moreover c≥c_*:=1/(2(Φ(1)-V_0)) (proved).

**A4 (integer labels).** For a function H put L_H=log(-H'/φ), λ_H=log c_*-L_H. Let H_0(1)=½. For i≥0 there are intervals J_i^R∋a_i and J_{i+1}, and functions H_i on J_i^R, such that λ_{H_i}(a)=g(a,b) has a unique solution a=a(b)∈J_i^R for b in a neighbourhood of b_i that contains √3+0 (a(b)=1 if i=0),
x(b)=M(a(b),b) is increasing near b_i, H_{i+1}(x(b))=½(H_i(a(b))+c_*Φ(b)), and λ_{H_{i+1}}(x(b))=R(a(b),b), which is strictly decreasing in x (its slope is ≤-0.265(√3-a_i)³ and near a_{i+1} about -140…-160 times (√3-a_{i+1})³ for i≥1, -635T_1³ for i=0). H_i≤𝔹.

**A5 (trees).** Fix i, labels s∈𝔻∩[i,i+1]. Put J_s=[M(J_{s^-}^-,J_{s^+}^-),M(J_{s^-}^+,J_{s^+}^+)] and H_s(x)=max{½(H_{s^-}(a)+H_{s^+}(b)): a∈J_{s^-}, b∈J_{s^+}, M(a,b)=x} for s∉ℤ; H_s=max H_s to the left of J_s and -∞ to the right. Then
(a) L_{H_s} is strictly increasing with slope ≥k_*(√3-a_i)³, k_*=k_*(i)≥0.16; the maximizer is unique; half distances of maximizing pairs of level n are ≤C2^{-n}(√3-a_i);
(b) (single crossing) L_{H_s}>L_{H_t} on J_s∩J_t for s<t;
(c) (strong inequality) H_s(a)+H_t(b)≤2H_{(s+t)/2}(M(a,b)) for all labels s,t and all a≤J_s^+, b≤J_t^+ in [1,√3].
Consequently B_i=sup_sH_s satisfies 2B_i(M(a,b))≥B_i(a)+B_i(b) on D_i=[left end of J_i^R, right end of J_{i+1}^L], and s↦H_s(x) is discretely concave.

**A6 (arcs in one zone).** I_s={x∈J_s: H_s(x)=B_i(x)} is a non-empty compact interval, ordered as s; if x∈I_s, s∉ℤ, then the maximizing pair has a∈I_{s^-}, b∈I_{s^+}.
With T=√3-a_i and λ=log c-L: λ(r_i+)≤0.1686T⁴ (i=0), 0.1468T⁴ (i=1), 0.1341T⁴ (i=2), 0.13T⁴ (i≥3); a_i<r_i for i≥1; q_{i+1}<a_{i+1}; B_i is differentiable at all points of the arcs except at x=1.

**A7 (global function).** The function B̂ which is B_i on D_i, H_{i+1} between D_i and D_{i+1}, and c_*Φ on [√3,∞) is well defined, concave as a function of Φ, and 2B̂(M(a,b))≥B̂(a)+B̂(b) for all 1≤a≤b. [Minimum principle: at a negative minimum of the difference E one has λ(a)-λ(b)=g(a,b) and λ(m)-λ(b)=R(a,b).]
Extended by 1/(1+x²) on [0,1] and by 1 on (-∞,0], it satisfies the inequality for all a,b≥0. Hence 𝔹=B̂ on [1,∞) and c=c_*.

**A8 (fine structure).** Items 1, 2, 4, 5 of Theorem A; in particular:
(a) an arc of level n+1 inside a gap G=(r_s,q_t) of level n≥1 has length ≤θ_n|G| with θ_n<1 and θ_n≤C4^{-n}; |G|≥c_i2^{-n};
(b) no arc I_s, s>0, is a single point: otherwise there would be points y-D', y+D near it with (16/7)(D⁴+D'⁴)≥2(D+D')⁴(1+o(1)) and ½-o(1)≤D/D'≤2+o(1);
(c) (algorithm) let B_i^{(n)} be the least majorant, concave in Φ, of the functions H_s, s∈[i,i+1]∩2^{-n}ℤ, on D_i; then 0≤𝔹-B_i^{(n)}≤C16^{-n}(√3-a_i)⁵.
