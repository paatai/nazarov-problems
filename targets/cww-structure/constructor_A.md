Curated by Paata Ivanisvili

# N034, constructor A: the Bellman function 𝔹 on (1,√3) is a suspension bridge between arcs

Version 2, 29 December 2026 (evening). Status words: PROVED / PROVED WITH CERTIFIED COMPUTATION / NUMERICAL / CONJECTURE.
"Certified" means ball arithmetic with rigorous error bounds (`code_A/`, section 10).

## 0. Results

Notation: M(a,b)=(a+b)/√(4+(b-a)²), φ(x)=e^{-x²/2}, Φ(x)=∫_x^∞φ, 𝔹 the function of the source, c=𝔹(√3)/Φ(√3), so 𝔹=cΦ on [√3,∞).
A *splitting* of x is a pair a<b with M(a,b)=x; it is *extremal* if 2𝔹(x)=𝔹(a)+𝔹(b). Let 𝔻 be the set of dyadic rationals s≥0;
for s∈𝔻∖ℤ let n be the least integer with 2ⁿs∈ℤ and s^±=s±2^{-n} (the two dyadic neighbours of s). Put
L(x)=log(-𝔹'(x)/φ(x)), and g(a,b)=(b²-a²)/2-log((1+bh)/(1-ah)), h=(b-a)/2.

**Theorem A (complete description).** There are compact intervals I_s=[q_s,r_s], s∈𝔻, with I_0={1} and I_s⊂(1,√3) for s>0, such that
1. q_s<r_s for s>0, and r_s<q_t for s<t; r_i→√3 as i→∞; the union of the I_s is dense in (1,√3). For i≥1 the contact point a_i of item 6 is an interior point of I_i.
2. If x∈I_{i+1}, i≥0 an integer, then x has exactly one extremal splitting (a,b); here a∈I_i (so a=1 for i=0) and b>√3.
   If x∈I_s, s∉ℤ, then x has exactly one extremal splitting (a,b); here a∈I_{s^-} and b∈I_{s^+}.
   If x∈(1,√3) is in no I_s, then x has no extremal splitting (in the Bellman inequality 2𝔹(x)≥𝔹(X(x,-τ))+𝔹(X(x,τ)), X(x,τ)=(x+τ)/√(1-τ²), equality holds only for τ=0).
3. Hence on I_{i+1}: 𝔹(x)=max{½(𝔹(a)+cΦ(b)): a∈I_i, b≥√3, M(a,b)=x}, and on I_s, s∉ℤ:
   𝔹(x)=max{½(𝔹(a)+𝔹(b)): a∈I_{s^-}, b∈I_{s^+}, M(a,b)=x}. The maximizing pair solves L(b)-L(a)=g(a,b), M(a,b)=x (L=log c on [√3,∞);
   for a=1 only M(1,b)=x). 𝔹 is real-analytic on every I_s and L'>0 there (𝔹''+x𝔹'<0).
   Iterating the splittings gives a finite tree: for x∈I_s, 𝔹(x)=p_s/2+c·Σ_jw_jΦ(b_j(x)) with finitely many b_j(x)>√3, dyadic weights w_j>0, Σ_jw_j=1-p_s, and p_s=2^{-i}(1-(s-i)/2) for i≤s≤i+1
   (p_s is the weight of the leaves at the point 1, where 𝔹=½). So the label s of an arc is a function of the weight of the leaf 1.
4. (Modulus.) For consecutive s<t among the points of [i,i+1] with denominator 2ⁿ let ℓ be the function that is affine in the variable Φ(x)
   and equal to 𝔹 at r_s and q_t. Then 0≤𝔹-ℓ≤C·16^{-n} on [r_s,q_t], q_t-r_s≤C·2^{-n}, and r_s-q_s≤C·8^{-n} if s has exact level n, C absolute. So the recursion of item 3, applied to the labels of [i,i+1] with
   denominator ≤2ⁿ, computes 𝔹 between I_i and I_{i+1} with error ≤C·16^{-n} (corollary in 9.6; the end points of the arcs are not needed for this).
5. 𝔹 is C¹ on (1,∞) and has a corner at 1 (𝔹'(1-)≥-1/2, 𝔹'(1+)<-0.74). L is continuous, non-decreasing and absolutely continuous on (1,√3);
   L'=0 almost everywhere outside the arcs. In every interval between two arcs the complement of the arcs has positive measure.
6. c=1/(2(Φ(1)-V_0)), where V_0=Σ_{j≥0}2^{j+1}ψ(a_j,b_j), ψ(a,b)=½(Φ(a)+Φ(b))-Φ(M(a,b)), and a_0=1, a_{j+1}=M(a_j,b_j) is the contact chain of
   section 3; c=1.286112477438938997772157301903210….

Status: PROVED WITH CERTIFIED COMPUTATION. The proof uses from the source only facts that are proved there without a computer
(section 1), and it does not use the working paper of Eriksson; item 6 is an independent proof of his value of c.

**First arcs.** Certified: [1.40548,1.40750]⊂I_1⊂[1.40050,1.40775], [1.6207,1.6333]⊂I_2⊂[1.6069,1.6338], [1.7021,1.7094]⊂I_3⊂[1.6970,1.7096].
On I_1: 𝔹(x)=¼+(c/2)Φ(b), b=((1+x²)-2x√(2-x²))/(x²-1). Numerical end points (about 10 digits) are in section 11.

The picture of the brief is correct, with these corrections: there is no corner in (1,√3); the lengths of the arcs of level n are O(8^{-n}), so
the arcs are dense but do not fill the interval; the part of I_1 used by the arcs with s>1 is a short piece near r_1, the part used by the arcs
with 0<s<1 is a short piece near q_1.

**Plan of the proof.** A candidate B̂≤𝔹 is built from the splittings of item 2 (sections 3-5); so only the inequality E(a,b)=2B̂(M(a,b))-B̂(a)-B̂(b)≥0 has to be proved.
(1) The four-point lemma 2.3 for the mean M says that four thresholds are combined best by pairing the two extreme ones and the two middle ones. It implies, by induction on the level and on all levels at once, the inequality H_s(a)+H_t(b)≤2H_{(s+t)/2}(M(a,b)) for the functions H_s
of the trees between two integer labels (5.3); so B_i=sup_sH_s satisfies E≥0 on an interval D_i that contains a part of I_i, a part of I_{i+1} and everything between them.
(2) The arcs of B_i are located with the help of the infinite trajectories x_j=M(α_j,x_{j-1}) that converge to an end point of an integer arc (6.2, 6.3).
(3) For pairs (a,b) that are not in one D_i, a minimum principle is used: at a negative minimum of E two critical equations (7.1), (7.2) hold, and certified inequalities in at most two variables exclude them (7.2). The scaling a=√3-Tθ makes the zones i→∞ converge to a polynomial limit problem, so finitely many certificates suffice.
(4) Pairs with a<1 are compared with 1/(1+x²) (section 8). (5) Section 9 derives the fine structure from the strict versions of these inequalities.

## 1. Setting and facts used

NVV = arXiv:2204.01336. For real a,b, M(a,b)=(a+b)/√(4+(b-a)²); M is symmetric, M(a,a)=a. Facts used (all proved in NVV without a computer):
- **(F1)** (NVV 2.3) 𝔹 satisfies 2𝔹(M(a,b))≥𝔹(a)+𝔹(b) for all a,b. If B≥0 is continuous, non-increasing, B=1 on (-∞,0] and
  2B(M(a,b))≥B(a)+B(b) for all a,b≥0 (with M(a,b)≥0), then 𝔹≤B.
- **(F2)** (NVV 2.5) K(x)=1/(1+x²) satisfies 2K(M(a,b))≥K(a)+K(b) for a,b≥0, and 𝔹≤K on [0,∞); 𝔹(1)=½.
- **(F3)** (NVV 2.6) 2Φ(M(a,b))≥Φ(a)+Φ(b) if M(a,b)≥√3. Also 𝔹=cΦ on [√3,∞) and 𝔹≤cΦ on ℝ, c=𝔹(√3)/Φ(√3).

The computer-assisted identity of NVV on [0,1] is not used.

**Conventions.** Everywhere h=(b-a)/2, μ=(a+b)/2, d=1+h², m=M(a,b)=μ/√d, U=1+bh=d+μh, V=1-ah=d-μh.
|x,y|:=Φ(x)-Φ(y) for x<y ("length" in the measure dν=φdx).
On [1,√3]² both partial derivatives of M are positive:
M_a=U/(2d^{3/2}), M_b=V/(2d^{3/2}) (μ|h|≤√3(√3-1)/2<1). Moreover M(a,b)≤μ if μ≥0.

For a function B on an interval which is concave as a function of Φ(x) (that is B∘Φ^{-1} concave) and strictly decreasing, B has one-sided derivatives;
L_B(x±)=log(-B'(x±)/φ(x)), L_B is non-decreasing (L_B(x-)≤L_B(x+)≤L_B(y-) for x<y).

**Weights.** For V>0, U>0 put
P(a,b)=log(2M_aφ(m)/φ(a)), R(a,b)=log(2M_bφ(m)/φ(b)), g=R-P. Then
P=log U-(3/2)log d+(a²-m²)/2, R=log V-(3/2)log d+(b²-m²)/2, P(a,b)=R(b,a), g(a,b)=log(V/U)+(b²-a²)/2. By differentiation
(1.1) R_a=-h²μ(3-μ²+3h²)/(2d²V), P_b=-h²μ(3-μ²+3h²)/(2d²U), R_b=-h²N/(2d²V), N=a³-3a+5(a²-1)h+4ah²+(2a²-4)h³+4ah⁴, P_a(a,b)=R_b(b,a).
For fixed a≥1, N is increasing in h>0: ∂_hN≥8h-6h²+16h³>0. So if R_b(a,b₀)<0, then R(a,·) is decreasing on [b₀,a+2/a) (where V>0).

**Gain.** ψ(a,b)=½(Φ(a)+Φ(b))-Φ(M(a,b)). Then
(1.2) ∂_aψ=½φ(a)(e^{P(a,b)}-1), ∂_bψ=½φ(b)(e^{R(a,b)}-1), ∂_a∂_bψ=-ω, ω(a,b)=φ(m)h²μ(3-μ²+3h²)/(4d^{7/2}).
Put w(a,b)=ω(a,b)/(φ(a)φ(b)) ("density"). Integrating (1.2) from the diagonal, for a<b:
(1.3) e^{R(a,b)}=1+2∫_a^b w(p,b)dν(p), e^{P(a,b)}=1-2∫_a^b w(a,q)dν(q), ψ(a,b)=∬_{a<p<q<b}w(p,q)dν(p)dν(q).

If B satisfies E(a,b):=2B(M(a,b))-B(a)-B(b)≥0 on an interval of [1,√3] and is non-increasing, then B is concave as a function of Φ there: the value t=Φ(M(a,b))
is ½(Φ(a)+Φ(b))-ψ with ψ≥0, B∘Φ^{-1} is non-decreasing, so it is midpoint concave and monotone, hence concave.

## 2. The four-point lemma

**Lemma 2.1 (density).** PROVED. On {1≤a<b≤√3} the density w is positive, strictly increasing in b and strictly decreasing in a; w≤w(1,√3)<0.147.
*Proof.* log w = 2log h+log μ+log(3-μ²+3h²)-(7/2)log d+μ²(1-1/(2d))+h². Hence
∂_h log w = 2/h+6h/(3-μ²+3h²)-7h/d+μ²h/d²+2h, ∂_μ log w = 1/μ-2μ/(3-μ²+3h²)+2μ-μ/d. Here h≤(√3-1)/2<0.3661.
(b) 2∂_b=∂_μ+∂_h. As √3-μ≥h, 3-μ²≥h(√3+μ)≥2μh, so 2μ/(3-μ²+3h²)≤1/h and ∂_μ+∂_h≥1/h+μ-5h>0.
(a) 2∂_a=∂_μ-∂_h≤1/μ+μ(2-1/d)-2/h+5h. With d≤1.134 the first two terms are ≤1/μ+1.12μ≤2.52, and 5h-2/h<-3.6. ∎

By (1.3): on 1≤a<b≤√3, R>0 increases in b and decreases in a; P<0 decreases in b and increases in a; ψ>0 increases in b, decreases in a, and
(2.1) ψ(a,b)≤½|a,b|²w(a,b)≤0.0216|a,b| (since |1,√3|<0.2934). Also ν-midpoints: |a,M(a,b)|=½|a,b|+ψ(a,b), |M(a,b),b|=½|a,b|-ψ(a,b).

**Lemma 2.2.** For 1≤y₁≤y₂≤q≤√3, N=M(y₁,y₂):
(A') e^{R(y₁,q)}-2e^{R(N,q)}+e^{R(y₂,q)} ≥ (1-e^{P(N,y₂)})e^{R(y₁,q)}, strict if y₁<y₂. — PROVED (by hand).
For 1≤p≤y₃≤y₄≤√3, N'=M(y₃,y₄):
(B') 2e^{P(p,N')}-e^{P(p,y₃)}-e^{P(p,y₄)} ≥ e^{R(y₃,N')}-1, strict if y₃<y₄. — PROVED WITH CERTIFIED COMPUTATION.
For 1≤y₁≤y₂≤y₃≤q≤√3:
(FI) R(y₁,q)-R(y₂,q) ≥ R(M(y₁,y₃),M(y₂,q))-P(M(y₁,q),M(y₂,y₃)), strict if y₁<y₂, y₁<q. — PROVED WITH CERTIFIED COMPUTATION.
(Numerically the two sides differ by factors at least 5.4, 4.9 and 3.0.)

*Proof of (A').* Let k(p,q)=μ(3-μ²+3h²)/(2d²V), so -R_a(p,q)=h²k(p,q).
(i) k decreases in p: 2∂_p log k=1/μ-(2μ+6h)/(3-μ²+3h²)+4h/d+(3h-μ)/V. Since μ≥1+h, 3-μ²+3h²≤2-2h+2h² and the second term is ≤-(1+4h); since μ≥1+h and
V≤1, (3h-μ)/V≤2h-1. The sum is ≤1-(1+4h)+4h+2h-1<0.
(ii) So, with x₁=N-y₁, x₂=y₂-N, f=q-y₂, R(y₁,q)-2R(N,q)+R(y₂,q)=∫_{y₁}^N h²k dp-∫_N^{y₂}h²k dp ≥ k(N,q)G/12, G=(f+x₁+x₂)³-2(f+x₂)³+f³.
Write h₀=(y₂-y₁)/2, μ₀=(y₁+y₂)/2, x₁=h₀-δ, x₂=h₀+δ, 0≤δ=μ₀(1-1/√(1+h₀²))≤μ₀h₀²/2. Then ∂_fG/3=2h₀²-4(f+h₀)δ-2δ²≥h₀²(2-2μ₀(q-μ₀)-μ₀²h₀²/2)>0, because
μ₀(√3-μ₀)≤¾ and μ₀h₀≤½. So G≥8h₀³-2x₂³. As δ/h₀≤μ₀h₀/2≤¼, G≥(8·(4/5)³-2)x₂³≥2.09x₂³.
(iii) -P_b(N,y)=h²k'(N,y) with k'=μ(3-μ²+3h²)/(2d²U). With κ=3-N² one has μ(3-μ²+3h²)=Nκ-3h(N²-1)+2h³ (first argument N). For k' this is ≤Nκ+2h³ and
d²U≥1+h, 2h²≤Nκ (because h≤(√3-N)/2), so k'≤½Nκ=:k₀. Hence |P(N,y₂)|≤k₀x₂³/12.
(iv) For k(N,q): d²V≤(1+h²)²(1-h)≤1 and 3h(N²-1)≤(3/2)(√3-N)(N²-1)≤½Nκ (the ratio (3/2)(N²-1)/(N(√3+N)) increases in N and is ½ at √3), so k(N,q)≥½k₀.
By (ii)-(iv), R(y₁,q)-2R(N,q)+R(y₂,q)≥1.045k₀x₂³/12≥1.045|P(N,y₂)|. By convexity of exp and R(N,q)≥0 the left side of (A') is at least this number, and the right side
is at most |P(N,y₂)|e^{R(1,√3)}≤1.0335|P(N,y₂)|. ∎

*Reduction of (B') to a certified inequality in two variables.* Let T=√3-p, q=p+2Tk, 0≤k≤½, and define s(T,k) by -P_bb-P_b²=T²k·s(T,k) at (p,q) (an explicit
rational function, regular at k=0), and k̂(T,k)=k(p,q)/T with k from the proof of (A'). *Certified* (`cert_fourpoint.py`): for every T∈(0,√3-1],
inf_{0≤k≤1/2} s(T,k) > (e^{0.026}/6)·sup_{0≤k≤1/2} k̂(T,k); moreover -P(1,√3)+(√3-1)³·sup(T k̂)/96<0.026.
Put G(q)=e^{P(p,q)}, decreasing in q; N'≤μ':=(y₃+y₄)/2, so the left side of (B') is ≥2G(μ')-G(y₃)-G(y₄)=∫_{y₃}^{y₄}min(q-y₃,y₄-q)(-G''(q))dq, and
-G''=e^P(-P_bb-P_b²)≥e^{P(p,y₄)}T²k(q)·inf s, k(q)=(q-p)/(2T). With ℓ=(y₄-y₃)/2 the integral of min(..)·k(q) is ℓ²k(μ')≥ℓ³/(2T). So the left side is
≥½e^{P(p,y₄)}Tℓ³inf s. On the other side R(y₃,N')=∫((N'-y)/2)²k(y,N')dy≤T sup k̂·ℓ³/12 (k decreases in its first argument, y≥p, N'-y₃≤ℓ), and e^R-1≤Re^R.
As R(y₃,N')-P(p,y₄)<0.026, (B') follows. ∎

*(FI) as a certified inequality.* For p∈[y₁,y₂] put ρ(p)=R_b(M(y₁,y₃),M(p,q))M_a(p,q)-P_b(M(y₁,q),M(p,y₃))M_a(p,y₃). For y₂=y₁ both sides of (FI) are 0
(P(b,a)=R(a,b)), and the derivative of (left-right) with respect to y₂ at y₂=p is -R_a(p,q)-ρ(p). So (FI) says ∫_{y₁}^{y₂}(-R_a(p,q)-ρ(p))dp≥0. With T=√3-y₁, H=(q-y₁)/T,
y₂=y₁+THr₂, y₃=y₁+THr₃, all terms are T³H² times functions that are regular for 0≤T≤√3-1, 0≤H≤1, 0≤r₂≤r₃≤1.
*Certified*: the average over p of the scaled integrand is positive on this closed box (adaptive subdivision, 1814 boxes). ∎

**Proposition 2.3 (four points).** PROVED WITH CERTIFIED COMPUTATION. Let 1≤y₁≤y₂≤y₃≤y₄≤√3 and M_{ij}=M(y_i,y_j). Then
M(M₁₄,M₂₃) ≥ max{M(M₁₂,M₃₄), M(M₁₃,M₂₄)}. The first inequality is strict if y₁<y₂<y₃=y₄, or y₁=y₂<y₃<y₄, or y₁<y₂ and y₃<y₄; the second is strict if y₁<y₂, y₃<y₄.
*Proof, second inequality.* Fix y₁,y₂,y₃ and let y₄=q vary from y₃, where both sides agree. In the measure ν,
dν(M(A,B))=½e^{P(A,B)}dν(A)+½e^{R(A,B)}dν(B) (any order of A,B). So the derivative of ν(M(M₁₄,M₂₃))-ν(M(M₁₃,M₂₄)) with respect to ν(q) is
¼[e^{R(y₁,q)+P(M(y₁,q),M₂₃)}-e^{R(y₂,q)+R(M₁₃,M(y₂,q))}], which is ≥0 by (FI).
*Proof, first inequality.* Put N=M₁₂, N'=M₃₄ and Δ=Φ(M(N,N'))-Φ(M(M₁₄,M₂₃)); we need Δ≥0. By the definition of ψ,
Δ=½(ψ(y₁,y₄)+ψ(y₂,y₃)-ψ(y₁,y₂)-ψ(y₃,y₄))+ψ(M₁₄,M₂₃)-ψ(N,N'). Write W(I×J)=∬_{I×J}w dνdν, and 12, 23, 34 for the three intervals between neighbours. By (1.3), cutting triangles,
Δ=[½W(12×23)-W([N,y₂]×23)]+[½W(23×34)-W(23×[y₃,N'])]+[½W(12×34)-W([N,y₂]×[y₃,N'])]-ψ(N,y₂)-ψ(y₃,N')+ψ(M₁₄,M₂₃).
Let α=|y₁,y₂|, β=|y₃,y₄|, γ=|y₂,y₃|.

*Case I: α≥β.* For q∈[y₂,y₄] let a(q)=½∫_{y₁}^{y₂}w(p,q)dν(p)-∫_N^{y₂}w(p,q)dν(p)=¼[e^{R(y₁,q)}-2e^{R(N,q)}+e^{R(y₂,q)}] and j(q)=∫_N^{y₂}w(p,q)dν(p). The first and the
third bracket together are ∫_{y₂}^{y₄}a dν+∫_{N'}^{y₄}j dν. The second bracket is ½∫_{y₂}^{y₃}[∫_{N'}^{y₄}-∫_{y₃}^{N'}]w(p,q)dν(q)dν(p)≥-ψ(y₃,y₄)∫_{y₂}^{y₃}w(p,N')dν(p), because w increases in q and
|y₃,N'|-|N',y₄|=2ψ(y₃,y₄).
Loss: N≤M₁₄ and y₂≤M₂₃. If M₁₄≥y₂, ψ(N,y₂)=∫_N^{y₂}½(1-e^{P(p,y₂)})dν(p)≤½(1-e^{P(N,y₂)})|N,M₁₄|. If M₁₄<y₂, ψ(M₁₄,M₂₃)≥ψ(M₁₄,y₂) and ψ(N,y₂)-ψ(M₁₄,y₂) has the same bound.
Since |N,M₁₄|=∫_{y₂}^{y₄}½e^{R(y₁,q)}dν(q), in both cases ψ(N,y₂)-ψ(M₁₄,M₂₃)≤∫_{y₂}^{y₄}¼(1-e^{P(N,y₂)})e^{R(y₁,q)}dν(q)≤∫_{y₂}^{y₄}a dν by (A').
It remains to see ∫_{N'}^{y₄}j dν≥ψ(y₃,N')+ψ(y₃,y₄)∫_{y₂}^{y₃}w(p,N')dν(p). By monotonicity of w the left side is ≥|N',y₄||N,y₂|w(y₂,N'), and the right side is
≤(½|y₃,N'|²+ψ(y₃,y₄)γ)w(y₂,N'). By (2.1), |N,y₂|≥0.478α≥0.478β, |N',y₄|≥0.478β, |y₃,N'|≤0.522β, ψ(y₃,y₄)≤0.0735β², γ<0.2934, and 0.2284>0.1363+0.0216.
*Case II: β≥α.* For p∈[y₁,y₃] let b(p)=½∫_{y₃}^{y₄}w(p,q)dν(q)-∫_{y₃}^{N'}w(p,q)dν(q)=¼[2e^{P(p,N')}-e^{P(p,y₃)}-e^{P(p,y₄)}], j'(p)=∫_{y₃}^{N'}w(p,q)dν(q). The second and the third bracket
are together ∫_{y₁}^{y₃}b dν+∫_{y₁}^{N}j' dν; the first bracket is ≥0 since w decreases in p and |y₁,N|≥|N,y₂|.
Loss: M₂₃≤y₃, M₁₄≤N', and as before ψ(y₃,N')-ψ(M₁₄,M₂₃)≤½(e^{R(y₃,N')}-1)|M₁₄,N'|, |M₁₄,N'|=∫_{y₁}^{y₃}½e^{P(p,y₄)}dν(p)≤½|y₁,y₃|; so the loss is ≤∫_{y₁}^{y₃}b dν by (B').
Finally ∫_{y₁}^Nj'dν≥|y₁,N||y₃,N'|w(N,y₃)≥¼αβ w(N,y₃)≥¼α²w(N,y₂)≥ψ(N,y₂), since ψ(N,y₂)≤½|N,y₂|²w(N,y₂)≤⅛α²w(N,y₂). ∎

In words: four thresholds with probability ¼ each are combined best by pairing the two extreme ones and the two middle ones.

## 3. The contact chain and the constant c_*

**Proposition 3.1.** PROVED WITH CERTIFIED COMPUTATION (`cert_chain.py`). There are a_0=1<a_1<a_2<…→√3 and b_j>√3 with a_{j+1}=M(a_j,b_j) and
(3.1) R(a_j,b_j)=g(a_{j+1},b_{j+1}), R_b(a_j,b_j)<0 for all j≥0. With T_j=√3-a_j, b_j=a_j+2T_jz_j:
T_0=√3-1, T_1=0.3245442906…, T_2=0.0986614812…, T_3=0.0225834520…, T_4=0.0046693344…, z_0=1.1227705739…, z_1=0.9116810632…, z_2=0.8289530321…, z_3=0.8059081814…,
and for j≥10: z_j∈[0.7994812,0.7994815], T_{j+1}/T_j∈[0.200517,0.200520].
*Proof.* In the variables (T,z) the functions R/T⁴, g/T⁴ and (√3-M)/T are analytic up to T=0. Take explicit small intervals Z_j (j<24) and Z_j=[0.799,0.8001] (j≥24). Given (z_j)∈ΠZ_j compute T_j
successively and let z'_j be the solution in Z_j of R(a_j,a_j+2T_jz'_j)=g(a_{j+1},b_{j+1}). The program verifies that for all values in the boxes the left side minus the right side is >0 at the left and
<0 at the right end of Z_j and that R_b<0 on Z_j. So z'=(z'_j) is well defined and in ΠZ_j; each z'_j depends continuously on finitely many coordinates. ΠZ_j is compact and convex in ℝ^ℕ, and the
Schauder-Tychonoff theorem gives a fixed point. T_{j+1}≤0.2011T_j for j≥24. ∎

Put Λ_j=g(a_j,b_j)/T_j⁴, V_j^*=Σ_{l≥0}2^{l+1}ψ(a_{j+l},b_{j+l}) (convergent, ψ(a_j,b_j)=O(T_j⁵)); so V_j^*=2ψ(a_j,b_j)+2V_{j+1}^*. Let c_*=1/(2(Φ(1)-V_0^*)).

**Lemma 3.2.** PROVED. c≥c_*. *Proof.* 𝔹(a_{j+1})≥½(𝔹(a_j)+cΦ(b_j)) and 𝔹(1)=½ give cΦ(a_n)≥𝔹(a_n)≥2^{-n}(½+cΣ_{j<n}2^jΦ(b_j)). Since 2Φ(a_{j+1})-Φ(b_j)=Φ(a_j)-2ψ(a_j,b_j),
this is ½≤c(Φ(1)-Σ_{j<n}2^{j+1}ψ(a_j,b_j)); let n→∞. ∎

## 4. The functions H_i near a_i (integer labels)

From now on c:=c_* (at the end c_*=c). *Zone i* (i=0,1,2,…): T=T_i; points are written b(z)=√3-T(1-2z); constants (z^-,z^L,z^ρ,z^c,ζ):
i=0: (1.03, 1.112, 1.0915, 0.93, 0.0045); i=1: (0.765, 0.893, 0.838, 0.71, 0.0022); i=2: (0.685, 0.815, 0.742, 0.635, 0.0012);
i=3: (0.665, 0.795, 0.712, 0.61, 0.001); i≥4: (0.662, 0.79, 0.706, 0.605, 0.001). They satisfy ½<z^c<z^-<z^ρ<z^L<z_i-ζ.
For a function H write L_H=log(-H'/φ), λ_H=log c-L_H, V_H=Φ-H/c; so V_H'=-φ(1-e^{-λ_H}).

*Data of zone i.* For i=0: J_0^R={1}, H_0(1)=½. For i≥1: an interval J_i^R=[a_i-ε_iT_i, a_i+ε_iT_i] and a C¹ function H_i on it (real-analytic) with λ_i=λ_{H_i},
(4.1) λ_i(a_i)=g(a_i,b_i)=Λ_iT_i⁴, H_i(a_i)=c(Φ(a_i)-V_i^*), K_iT_i³≤-λ_i'≤K_i^{up}T_i³, ε_i=0.47/K_i (rounded up), K_i>20 sup|g_a|/T_i³.
For i=0 (4.1) reads H_0(1)=c(Φ(1)-V_0^*), which is the definition of c_*.

**Proposition 4.1.** PROVED WITH CERTIFIED COMPUTATION [(Z0),(Z1),(Z1b),(Z2) of `cert_zones.py`]. Given the data of zone i:
(a) For b=b(z), ½≤z≤z_i+0.05, the equation λ_i(a)=g(a,b) has exactly one solution a=a(b) in J_i^R (a(b)=1 for i=0); a(b_i)=a_i.
(b) x(b)=M(a(b),b) is strictly increasing on [b(z^-),b(z_i+ζ)]; let J_{i+1} be its range and H_{i+1}(x(b))=½(H_i(a(b))+cΦ(b)). Then
(4.2) λ_{i+1}(x(b))=R(a(b),b), V_{H_{i+1}}(x(b))=½V_{H_i}(a(b))-ψ(a(b),b), and -λ_{i+1}'≥k_0T_i³ on J_{i+1}, with k_0=k_0(i): 13.5, 0.623, 0.306 for i=0,1,2 and 0.265 for i≥3.
(c) a_{i+1}=x(b_i), J_{i+1}⊃J_{i+1}^R:=[a_{i+1}-ε_{i+1}T_{i+1},a_{i+1}+ε_{i+1}T_{i+1}], and the restriction of H_{i+1} to J_{i+1}^R is data of zone i+1, with
K_1=634.6, K_2=138.6, K_3=140.4, K_4=152.1, …, K_i=156 for i≥10.
*Proof.* (a) F(a)=λ_i(a)-g(a,b) has derivative ≤-(K_i-sup|g_a|/T³)T³<0, F(a_i)=ΛT⁴-g(a_i,b), |F(a_i)|≤(K_i-sup|g_a|/T³)ε_iT⁴ (certified, (Z1b)). So a(b) exists, and |a(b)-a_i|≤|g(a_i,b_i)-g(a_i,b)|/((K_i-sup|g_a|/T³)T³).
(b) By (4.1), e^{L_i(a(b))}=ce^{-g(a(b),b)}; with φ(b)=2M_bφ(x)e^{-R}, φ(a)=2M_aφ(x)e^{-P}, P+g=R:
H_{i+1}'(x)x'(b)=-½(φ(a)e^{L_i(a)}a'+cφ(b))=-cφ(x)e^{-R}(M_aa'+M_b)=-cφ(x)e^{-R(a(b),b)}x'(b), which is the first formula (4.2); the second is the definition of ψ.
Here a'=-g_b/(-λ_i'+g_a)=-g_bt, 0<t≤1/((K_i-sup|g_a|/T³)T³), so with κ=-λ_{i+1}'
(4.3) κ=(-R_b+R_ag_bt)/(M_b-M_ag_bt) at (a(b),b).
The program evaluates (4.3) on small intervals of z, with a in the interval of (a) and all t in the stated range; denominators are positive.
(c) At b=b_i: λ_{i+1}(a_{i+1})=R(a_i,b_i)=g(a_{i+1},b_{i+1}) by (3.1), and V_{H_{i+1}}(a_{i+1})=½V_i^*-ψ(a_i,b_i)=V_{i+1}^*. The bounds for κ on z∈[z_i-ζ,z_i+ζ] and the inclusion of J_{i+1}^R are certified (Z2). ∎

Since ε_iK_i≥0.47>Λ_i, λ_i<0 at the right end of J_i^R, and λ_i≥(Λ_i+0.47)T_i⁴ at its left end.

**Lemma 4.2.** PROVED. H_i≤𝔹 on J_i^R and on J_i. *Proof.* H_0(1)=½=𝔹(1), c_*≤c, and 𝔹(x)≥½(𝔹(a)+𝔹(b))≥½(H_i(a)+c_*Φ(b)). ∎

In zone i put J_{i+1}^-=x(b(z^-)) (left end of J_{i+1}), J_{i+1}^{L}=[J_{i+1}^-,x(b(z^L))], ρ_{i+1}=x(b(z^ρ)). So J_{i+1}^-<ρ_{i+1}<right end of J_{i+1}^L<left end of J_{i+1}^R.

## 5. Trees between two integers

Fix a zone i, T=T_i. Labels are s∈𝔻∩[i,i+1]; S_n = those with 2ⁿs∈ℤ. In this section J_i:=J_i^R and J_{i+1}:=J_{i+1}^L, with H_i, H_{i+1} restricted to them. For s∉ℤ define by induction on the level
J_s=[M(J_{s^-}^-,J_{s^+}^-), M(J_{s^-}^+,J_{s^+}^+)] (J^± are the end points of J), and
(5.1) H_s(x)=max{½(H_{s^-}(a)+H_{s^+}(b)): a∈J_{s^-}, b∈J_{s^+}, M(a,b)=x}, x∈J_s.
All H_s are extended: H_s(x)=max H_s=H_s(J_s^-) for x<J_s^-, H_s(x)=-∞ for x>J_s^+. All H_s are ≤𝔹 on J_s. J_s^- and J_s^+ increase with s; max H_s decreases with s (it is affine in s).
Since M_a,M_b>0, H_s(x)=sup{½(H_{s^-}(a)+H_{s^+}(b)): M(a,b)≥x} for all x≤J_s^+.

**Lemma 5.1 (structure of H_s).** PROVED WITH CERTIFIED COMPUTATION [(Z3a)-(Z3g)]. There is k_*=k_*(i)>0 (9.7, 0.46, 0.23 for i=0,1,2 and ≥0.16 for i≥3) such that for every label s∈(i,i+1]:
(a) L_s:=log(-H_s'/φ) satisfies L_s(y)-L_s(x)≥k_*T³(y-x) for x<y in J_s. [H_s is C¹ and piecewise analytic, except possibly for one concave corner, where L_s jumps up.]
(b) For s∉ℤ the maximizer (a,b) in (5.1) is unique and a≤b. With ℓ=L_s(x): a=X_{s^-}(ℓ+P(a,b)), b=X_{s^+}(ℓ+R(a,b)), where X_t(ℓ') is the point of J_t at which L_t=ℓ' (the left/right end point of J_t if ℓ' is
below/above the range of L_t).
(c) (single crossing) L_s(x)>L_t(x) for i≤s<t≤i+1, x∈J_s∩J_t.
(d) (M-concavity) 2H_s(M(a,b))≥H_s(a)+H_s(b) for all a,b≤J_s^+ in [1,√3], for s=i too; strict if a≠b, max(a,b)>J_s^-.

*Proof.* Induction on the level. Let a∈J_{s^-}, b∈J_{s^+}, a≤b, M(a,b)=x, and move a, keeping x. The derivative of ½(H_{s^-}(a)+H_{s^+}(b)) in a is M_aφ(x)(e^{L_{s^+}(b)-R}-e^{L_{s^-}(a)-P}), so it has the sign of
n(a)=L_{s^+}(b)-L_{s^-}(a)-g(a,b). With κ_a,κ_b the derivatives of L_{s^-},L_{s^+}, dn/da=-(κ_a+g_a)-(M_a/M_b)(κ_b-g_b). By certified bounds (below), κ_b>g_b and κ_a>|g_a| if s^-≠i, if s^-=i≥1, then h≤0.13, M_b≥0.37, M_a≤0.62,
and the program checks 0.37(κ_a+g_a)>0.62|g_b| (κ_a≥K_iT³ is large), so again dn/da<0; if s^-=0, a=1 is fixed. So n is strictly decreasing along the curve. For a≥b, n(a)<0 by (c) and (d) for the parents. So the maximizer is unique, a≤b, and n=0 there unless a or b is an end point; this gives (b), with ℓ=L_{s^-}(a)-P if a is free
and ℓ=L_{s^+}(b)-R if b is free (envelope formula: H_s'(x)=½H_{s^+}'(b)/M_b if a is fixed, and so on).
*Curvature.* If both points are free, put dx=1, da=A, db=B: M_aA+M_bB=1, (κ_a+g_a)A=(κ_b-g_b)B, and
(5.2) κ_s=κ_bB-R_aA-R_bB=κ_aA-P_aA-P_bB=½[(κ_a-P_a-R_a)A+(κ_b-P_b-R_b)B].
If A,B≥0, then A+B≥1/max(M_a,M_b) and κ_s≥min(κ_a-P_a-R_a, κ_b-P_b-R_b)/(2max(M_a,M_b)). If s^-=i, then with t=(κ_b-g_b)/(κ_a+g_a) (|t| small),
κ_s=(κ_b-R_b-R_at)/(M_b+M_at). If a (resp. b) is an end point, κ_s=(κ_b-R_b)/M_b (resp. (κ_a-P_a)/M_a).

*Certified bounds.* In scaled coordinates θ=(√3-x)/T every J_s has a rational enclosure; J_i=[1-ε_i,1+ε_i], J_{i+1} from section 4, the others by M (monotone in both variables).
Level 1 (Z3a): the formula for s^-=i is evaluated for b in small pieces of J_{i+1} with the local value of κ_{i+1}(b) (for b an end point κ_s=(κ_a-P_a)/M_a is of size K_i). Levels 2,3,4 (Z3b): suprema of
|g_a|, g_b, P_a, R_b, |P_a+R_a|, |P_b+R_b|, M_a, M_b over the enclosures of neighbouring J's; the program checks κ>|g_a|, κ>g_b and computes the lower bounds given by the formulas above.
Levels n≥5: let ĥ=h/T. Certified on the whole range (Z3e)-(Z3g): |g_a|,|g_b|,2.2|P_a|,2.2|R_b|≤8T³ĥ², |P_a+R_a|,|P_b+R_b|≤4.5T³ĥ³, |R|,|P|≤2.6T⁴ĥ³.
Let σ_n be the supremum over ℓ and over neighbours s<t in S_n of (X_t(ℓ)-X_s(ℓ))/T; σ_4 is bounded by the enclosures. If a new label s of level n has parents s^±, then by (b) the optimal pair satisfies
2ĥ≤σ_{n-1}+5.2ĥ³/k, where k is a lower bound for all curvatures (divided by T³) of level <n (this is solved for ĥ by iteration from the a priori bound ĥ≤½·(largest distance of points in neighbouring J's of level 4)/T); x=M(a,b) and a≤X_{s^-}(ℓ)≤a+|P|/(kT³), b-R/(kT³)≤X_{s^+}(ℓ)≤b give σ_n≤σ_{n-1}/2+2.6ĥ³/(2k)+0.87Tĥ².
The formulas after (5.2) give the new lower bound (k-4.5ĥ³)/(1+2Tĥ) (for end point cases and for s^-=i one even gets ≥k, since 2.2P_a, 2.2R_b≤8ĥ²<k and K_i>100k). The program iterates these inequalities up to n=60, checks k>8ĥ² at every step
(and for the largest possible distance of points of neighbouring J's of level ≥4, which gives uniqueness), and the rest is a geometric tail. This proves (a), (b), and
(5.3) σ_n≤C2^{-n}, so h≤C2^{-n}T for all optimal pairs of level n.
(c) It is enough to compare s with its parents: neighbours in S_n are parent and child, the end points J_s^± are monotone in s, so x∈J_s∩J_t lies in all J_{t'}, s<t'<t. Let x∈J_s∩J_{s^+}, ℓ=L_s(x), (a,b) optimal. b=x is impossible: then a=b=x
and n(x)=L_{s^+}(x)-L_{s^-}(x)<0 by (c) for the parents, so one could improve by moving a to the left and b to the right (x>J_{s^-}^- and x<J_{s^+}^+, because J_{s^-}^-<J_{s^+}^-≤x≤J_{s^-}^+<J_{s^+}^+). If b>x: ℓ≥L_{s^+}(b)-R(a,b)≥L_{s^+}(x)+k_*T³(b-x)-R(a,b), b-x≥h, and k_*T³h>2.6T⁴ĥ³≥R (certified
(Z3c): k_*(1-2Tĥ)>2.6ĥ² for all ĥ that occur on levels ≥2; on level 1 J_i, J_{i+1/2}, J_{i+1} are pairwise disjoint). In the same way for s^-: ℓ≤L_{s^-}(a)+|P|<L_{s^-}(x), since x-a≥h(1-0.87Tĥ).
(d) For x<y in J_s: L_s(y)-L_s(x)≥k_*T³(y-x)≥g(x,y), because g≤5.2T⁴ĥ³ and 2ĥ is at most the length of J_s divided by T, which is at most that of J_i or J_{i+1} (certified (Z3d)). Now fix m=M(a,b) and let the pair (a',b') with M(a',b')=m move from
(m,m) to (a,b). The derivative of 2H_s(m)-H_s(a')-H_s(b') has the sign of L_s(b')-L_s(a')-g(a',b')≥0 (as in the computation of n; if a'<J_s^- then H_s is constant near a' and the derivative is ≥0 as well). ∎

**Lemma 5.2 (exchange).** PROVED. If s<t are labels and y≤y' with y∈J_t, y'∈J_s, then H_s(y)+H_t(y')≥H_t(y)+H_s(y'). *Proof.* J_t^-≤y≤y'≤J_s^+, so [y,y']⊂J_s∩J_t, and H_s(y)-H_s(y')=∫_y^{y'}φe^{L_s}≥∫_y^{y'}φe^{L_t}. ∎

**Proposition 5.3 (strong inequality).** PROVED (from 2.3 and 5.1). For all labels s,t∈[i,i+1] and all a∈[1,J_s^+], b∈[1,J_t^+]:
(5.4) H_s(a)+H_t(b) ≤ 2H_{(s+t)/2}(M(a,b)).
*Proof.* Induction on n, for s,t∈S_n. For s=t this is 5.1(d); for n=0 and {s,t}={i,i+1} it is (5.1) (with the extension). Let n≥1, s≠t, not both in S_{n-1}. Put σ=(s+t)/2.
If s,t are neighbours in S_n, then {s,t}={σ^-,σ^+} and (5.4) is (5.1). Otherwise:
*Case 1: s∈S_n∖S_{n-1}, t∈S_{n-1}, t≠s^±.* Say t>s^+ (t<s^- is symmetric). Take a₁∈J_{s^-}, a₂∈J_{s^+} with M(a₁,a₂)≥a, H_s(a)=½(H_{s^-}(a₁)+H_{s^+}(a₂)); replace b by max(b,J_t^-). Consider the four points a₁,a₂,b,b with the labels s^-,s^+,t,t. Let
y₁≤y₂≤y₃≤y₄ be these points in increasing order and give them the labels in increasing order: s^-,s^+,t,t. By 5.2 (sorting by exchanges; all points stay in the sets J of their labels) the sum of the four values H_{label}(point) does not decrease.
By induction for the pairs (s^-,t) and (s^+,t), H_{(s^-+t)/2}(M(y₁,y₄))≥½(H_{s^-}(y₁)+H_t(y₄)) and H_{(s^++t)/2}(M(y₂,y₃))≥½(H_{s^+}(y₂)+H_t(y₃)). The labels (s^±+t)/2 are the neighbours σ^± of σ, so by (5.1)
H_σ(M(M(y₁,y₄),M(y₂,y₃))) ≥ ¼(sum of the four values) ≥ ½(H_s(a)+H_t(b)). By Proposition 2.3, M(M(y₁,y₄),M(y₂,y₃))≥M(M(a₁,a₂),b)≥M(a,b), and H_σ is non-increasing. This is (5.4).
*Case 2: s,t∈S_n∖S_{n-1}, s<t.* Then s^-<s^+≤t^-<t^+ and σ∈S_n. Take a₁,a₂ for a and b₁∈J_{t^-}, b₂∈J_{t^+} for b, order the four points and give them the labels s^-,s^+,t^-,t^+ in this order. As before the sum does not decrease. The pairs (y₁,y₄) and (y₂,y₃)
have the labels (s^-,t^+) and (s^+,t^-), both with midpoint σ. By induction (or 5.1(d) if s^+=t^-) H_σ(M(y₁,y₄)) and H_σ(M(y₂,y₃)) are at least the averages, by 5.1(d) for σ, H_σ(M(M(y₁,y₄),M(y₂,y₃)))≥½(H_σ(M(y₁,y₄))+H_σ(M(y₂,y₃))), and Proposition 2.3 finishes the proof. ∎

**Corollary 5.4.** PROVED. Let D_i=[J_i^-,J_{i+1}^+] (D_i=[J_i^{R,-}, right end of J_{i+1}^L]) and B_i(x)=sup_{s∈𝔻∩[i,i+1]}H_s(x), x∈D_i. Then 2B_i(M(a,b))≥B_i(a)+B_i(b) for a,b∈D_i; B_i≤𝔹; B_i is non-increasing, concave as a function of Φ, continuous.
For fixed x the function s↦H_s(x) is concave on the dyadic rationals s with x≤J_s^+: on every grid 2^{-N}ℤ it is discretely concave.
*Proof.* Take the supremum over s,t in (5.4); section 1 (end) gives concavity. (5.4) with a=b=x is H_s(x)+H_t(x)≤2H_{(s+t)/2}(x). ∎

**Lemma 5.5 (strictness).** PROVED. Let s<t, σ=(s+t)/2, {s,t}≠{σ^-,σ^+}, a∈J_s, b∈J_t, M(a,b)∈J_σ. Then (5.4) is strict if the leaves in the proof satisfy: in Case 1, a₁<a₂ and b∉[a₁,a₂];
in Case 2, a₁<min(a₂,b₁) and max(a₂,b₁)<b₂. *Proof.* Then the inequality of 2.3 that is used is strict, and H_σ is strictly decreasing on [J_σ^-,J_σ^+]. ∎

## 6. Arcs in one zone and bounds for λ

Keep the zone i. For s∈𝔻∩[i,i+1] let I_s^{(i)}={x∈J_s: H_s(x)=B_i(x)}.

**Lemma 6.1.** PROVED. Every I_s^{(i)} is a non-empty compact interval; if s<t, x∈I_s^{(i)}, y∈I_t^{(i)}, then x≤y. I_i^{(i)} contains the left end point of J_i^R, and I_{i+1}^{(i)} contains the right end point of J_{i+1}^L.
*Proof.* Fix s and let A (resp. C) be the set of x∈J_s with H_t(x)>H_s(x) for some t<s (resp. t>s). By concavity in the label A∩C=∅. By 5.1(c), H_t-H_s is decreasing in x for t<s and increasing for t>s, so A is an initial and C a final piece of J_s.
A is relatively open: H_t is continuous on (-∞,J_t^+]; if x=J_t^+∈A, then by concavity in the label some t'∈(t,s) also satisfies H_{t'}(x)>H_s(x), and J_{t'}^+>x. C is relatively open since H_t, t>s, is continuous on J_s. J_s^+∉A, because J_t^+<J_s^+ for t<s; J_s^-∉C, because
H_t≤max H_t<max H_s=H_s(J_s^-) for t>s. If A∪C=J_s, then by connectedness one of them is J_s, which is impossible. So I_s^{(i)}=J_s∖(A∪C) is a non-empty compact interval; it contains J_s^- if there is no t<s and J_s^+ if there is no t>s.
If s<t, y∈I_t, x∈I_s and y<x, then y,x∈J_s∩J_t and H_s(y)-H_t(y)>H_s(x)-H_t(x)≥0, a contradiction. ∎

Write I_i^{(i)}=[J_i^{R,-},r_i] (r_0=1) and I_{i+1}^{(i)}=[q_{i+1},J_{i+1}^{L,+}].

**Lemma 6.2 (trajectories).** PROVED. (a) If x∈I_s^{(i)}, s∉{i,i+1}, and (a,b) is the maximizer in (5.1), then a∈I_{s^-}^{(i)}, b∈I_{s^+}^{(i)}, and 2B_i(x)=B_i(a)+B_i(b).
(b) There are points q∈I_{i+1}^{(i)}, α_j∈I_i^{(i)}, x_j∈I_{i+2^{-j}}^{(i)} (j≥1), x_0=q, with x_j=M(α_j,x_{j-1}); x_j↓r_i, and x_j-r_i≤2^{-j}(q-r_i).
(c) There are p∈I_i^{(i)}, β_j∈I_{i+1}^{(i)}, x_j∈I_{i+1-2^{-j}}^{(i)}, x_0=p, x_j=M(x_{j-1},β_j); x_j↑q_{i+1} geometrically.
(d) Let r be r_i in (b), q_{i+1} in (c), let B_i have at r the one-sided derivative (from the side of the x_j) with λ-value λ_r, l=1-e^{-λ_r}, and Ω(y)=V(y)-V(r)-l(Φ(y)-Φ(r)), V=Φ-B_i/c. Then
(6.1) Ω(q)+Σ_{j≥1}2^{j-1}Ω(α_j)=(1-l)Σ_{j≥1}2^jψ(α_j,x_{j-1}) in (b), Ω(p)+Σ_{j≥1}2^{j-1}Ω(β_j)=(1-l)Σ_{j≥1}2^jψ(x_{j-1},β_j) in (c).
*Proof.* (a) B_i(x)=½(H_{s^-}(a)+H_{s^+}(b))≤½(B_i(a)+B_i(b))≤B_i(x). (b) For every k start with a point of I_{i+2^{-k}} and apply (a) k times (the parents of i+2^{-j} are i and i+2^{-j+1}); this gives finite trajectories, and compactness gives an infinite one. Since α_j≤r_i,
x_j-r_i≤M(r_i,x_{j-1})-r_i≤½(x_{j-1}-r_i); x_j≥r_i by 6.1. (c) is the same; q_{i+1}-x_j≤q_{i+1}-M(x_{j-1},q_{i+1})≤0.6(q_{i+1}-x_{j-1}).
(d) V(x_j)=½(V(α_j)+V(x_{j-1}))-ψ(α_j,x_{j-1}) and Φ(x_j)=½(Φ(α_j)+Φ(x_{j-1}))-ψ(α_j,x_{j-1}), so Ω(x_{j-1})=2Ω(x_j)-Ω(α_j)+2(1-l)ψ(α_j,x_{j-1}). Iterate: Ω(q)=2^kΩ(x_k)+Σ_{j≤k}(…), and 2^kΩ(x_k)→0, because Ω(x_k)=o(|Φ(x_k)-Φ(r)|)
and |Φ(x_k)-Φ(r)|≤C2^{-k} (in (c): Φ(x_k)-Φ(q_{i+1})≤2^{-1}(Φ(x_{k-1})-Φ(q_{i+1})), since Φ(β_k)≤Φ(q_{i+1}) and ψ≥0). ∎

In the next statement λ-values are divided by T⁴ (T=T_i); λ_{B}(x±) belongs to the one-sided derivatives of B_i. For x∈J_{i+1} write λ_{i+1}(x), V_{i+1}(x)=V_{H_{i+1}}(x), l(x)=1-e^{-λ_{i+1}(x)}. Let
S(x)=Σ_{j≥1}2^jψ(m_{j-1},x), m_0=a_i, m_j=M(m_{j-1},x) (chain that approaches x from the left with all right partners equal to x), and for r∈J_i^R, q∈J_{i+1}^L,
S'(r,q)=Σ_{j≥1}2^jψ(r,m_{j-1}), m_0=q, m_j=M(r,m_{j-1}).

**Proposition 6.3.** PROVED WITH CERTIFIED COMPUTATION [(Z4)-(Z7)]. In zone i:
(a) λ_B(r_i+)≤Λ'_iT⁴ with Λ'_i≤0.1686, 0.1468, 0.1341, 0.1300 for i=0,1,2,3 and Λ'_i≤0.1297 for i≥4. For i≥1: a_i<r_i<J_i^{R,+}, B_i is differentiable at r_i and λ_i(r_i)≤Λ'_iT⁴.
(b) J_{i+1}^-<q_{i+1}<ρ_{i+1}<J_{i+1}^{L,+}; so λ_B(x±)≥λ_{i+1}(ρ_{i+1}) for x≤ρ_{i+1}. (λ_{i+1}(ρ_{i+1})/T⁴ is ≥0.146, 0.115, 0.090, 0.085 for i=0,1,2,3 and ≥0.082 for i≥4.)
(c) B_i is differentiable at all points of all I_s^{(i)} (for i=0: except at x=1), with L_{B_i}=L_s there. For s∉{i,i+1}, x∈I_s^{(i)} and its maximizer (a,b) (a>J_i^{R,-} if s^-=i≥1, b<J_{i+1}^{L,+} if s^+=i+1):
(6.2) L_{B_i}(a)=L_{B_i}(x)+P(a,b) (not for a=1), L_{B_i}(b)=L_{B_i}(x)+R(a,b).
*Proof.* (a) Let r=r_i, take the trajectory of 6.2(b), λ_r=λ_B(r+), l=1-e^{-λ_r}. By (6.1), l(Φ(r)-Φ(q))=V(r)-V(q)+(1-l)Σ2^jψ(α_j,x_{j-1})-Σ2^{j-1}Ω(α_j). Here α_j≤r, so x_j is to the left of the point m_j of the chain S'(r,q), and
ψ(α_j,x_{j-1})≤ψ(α_j,m_{j-1}). For i=0, α_j=1=r. For i≥1 and α_j=r-δT: ψ(α_j,m_{j-1})-ψ(r,m_{j-1})≤p_jδφ(√3)T⁵, where p_j bounds ½(φ(p)/φ(√3))|P(p,m_{j-1})|/T⁴ for p∈[α_j,r], while Ω(α_j)≥½·0.95K_iδ²φ(√3)T⁵ (V_i is convex
with modulus K_i); so the j-th gain is ≤2^jp_j²φ(√3)T⁵/(0.95K_i), and Σ2^jp_j²≤0.019 (Z5c), so the total gain is ≤0.02φ(√3)T⁵/K_i. The program verifies for all q∈J_{i+1}^L (all r∈J_i^R): V_i(r)-V_{i+1}(q)+S'(r,q)+0.02φ(√3)T⁵/K_i≤(1-e^{-Λ'_iT⁴})(Φ(r)-Φ(q)). [For i≥1 first with r arbitrary in J_i^R and with Λ_i-0.05 instead of Λ'_i.]
If i≥1: if r were the right end of J_i^R, then λ_B(r+)≤λ_B(r-)=λ_i(r)<0, V would be increasing to the right of r and V(q)≥V(r); but V_{i+1}(q)≤½max V_i<V_i(r) by (4.2) (on J_i^R, |V_i-V_i^*|≤ε_iT·φ·sup|λ_i|, less than 5% of V_i^*). So r<J_i^{R,+}, and since B_i≥H_i on both sides of r with equality at r and on the left,
λ_i(r)=λ_B(r-)≥λ_B(r+)≥λ_i(r). As λ_i(r)≤(Λ_i-0.05)T⁴<λ_i(a_i), r>a_i; so in the second run r∈[a_i,a_i+ε_iT], V_i(r)≤V_i^*.
(b) *Left end.* (Z6): W:=-V_i^*+V_{i+1}(x)+l(x)(Φ(a_i)-Φ(x))+(1-l(x))S(x)>0 at x=J_{i+1}^-. For large k let y_k>x be the point with m_k(y_k)=x for the chain m_0=a_i, m_j(y)=M(m_{j-1}(y),y); y_k-x=O(2^{-k}). H_s(x), s=i+1-2^{-k}, is at least the value v_k of this chain,
and the computation in the proof of 6.2(d) (with l=l(y_k)) shows 2^k(v_k-H_{i+1}(x))/c→W, because V_{i+1}(x)-V_{i+1}(y_k)-l(y_k)(Φ(x)-Φ(y_k))=O(4^{-k}). So H_s(x)>H_{i+1}(x) for some s<i+1, i.e. x∉I_{i+1}^{(i)}.
*q_{i+1}<ρ_{i+1}.* Let x=q_{i+1} and take the trajectory of 6.2(c). Its points x_j are ≤x and β_j≥x. First p>a_i if i≥1: B_i has at p a right derivative and E(·,β_1)≥0 has at p the value 0, so L_{B_i}(p+)≥L_{B_i}(x_1+)+P(p,β_1), i.e.
λ_i(p)≤λ_B(x_1+)+|P(p,β_1)|≤Λ'_iT⁴+sup|P|<Λ_iT⁴=λ_i(a_i) (Z5b). The λ-value of B_i at x from the left is λ_{i+1}(x) (if x is not the right end point of J_{i+1}^L then B_i≥H_{i+1} near x with equality at x and to the right of x; if it is, then λ_B(x-)≤λ_{i+1}(x) and all β_j=x, which is enough below).
By (6.1): V_i(p)-V_{i+1}(x)-l(x)(Φ(p)-Φ(x))≤Σ_j[2^jψ(x_{j-1},β_j)-2^{j-1}Ω(β_j)]. Here
· V_i(p)-l(x)Φ(p)≥V_i^*-l(x)Φ(a_i)-φ(√3)T⁵(Λ_i-λ_{i+1}(x)/T⁴)²w₁/(2K_i), w₁=φ(a_i)/φ(√3) (integrate λ_i, whose slope is ≥K_iT³; no such term for i=0);
· x_{j-1} is to the right of the point m_{j-1} of the chain S(x), so ψ(x_{j-1},β)≤ψ(m_{j-1},β);
· for β=x+δT, δ≥0: Ω(β)≥½k̄δ²φ(√3)T⁵, k̄=e^{-λ_{i+1}(ρ_{i+1})}·min κ over the part of J_{i+1}^L to the right of x (divided by T³), and ψ(m_{j-1},β)-ψ(m_{j-1},x)≤½δ sup φ(e^R-1)T.
So Ξ(x)≤0 at x=q_{i+1}, where Ξ(x)=V_i^*-V_{i+1}(x)-l(x)(Φ(a_i)-Φ(x))-S(x)-(second term)-Σ_j2^j sup_{δ≥0}[…]. The program certifies Ξ(x)>0 for all x∈[ρ_{i+1},J_{i+1}^{L,+}] (minimum ≥0.0013 in units φ(√3)T⁵). [For j≥8 the supremum is
≤2.1D⁶/k̄ with D=(x-m_{j-1})/T, because R≤2.6((D+δ)/2)³T⁴ and δ≤0.12; D halves in every step, so this tail is negligible.] As B_i=H_{i+1} on [q_{i+1},J_{i+1}^{L,+}], the second statement of (b) follows from monotonicity.
(c) Let s∉{i,i+1}, x∈I_s^{(i)}, (a,b) as in 6.2(a). E_i(a',b')=2B_i(M(a',b'))-B_i(a')-B_i(b') has its minimum 0 on D_i² at (a,b). Comparing one-sided derivatives,
(6.3) L_B(a-)≤L_B(x-)+P≤L_B(x+)+P≤L_B(a+), L_B(b-)≤L_B(x-)+R≤L_B(x+)+R≤L_B(b+), if a, b are interior points of D_i; at end points only the inequalities for the possible direction hold.
a=J_i^{R,-} (i≥1) would give λ_i(a)≤λ_B(x+)+|P|<Λ_iT⁴<λ_i(a) (Z5b). b=J_{i+1}^{L,+} would give λ_{i+1}(b)≥λ_B(x-)-R≥λ_{i+1}(ρ_{i+1})-sup_a R(a,b), which is false by (Z7). So a,b,x are interior. B_i is differentiable
at the points of I_i^{(i)} (interior ones; at r_i by (a)) and of I_{i+1}^{(i)} (at q_{i+1} as above), with L_B=L_i, L_{i+1}. If B_i is differentiable at a or at b, then by (6.3) it is differentiable at x. By induction on the level this proves (c); L_B(x)=L_s(x) since H_s≤B_i touches at x and n(x)=0 in 5.1(b). ∎

Consequently L_{B_i}(x)=L_{B_i}(b)-R(a,b), so with 5.1(a) all arcs are described by smooth strictly concave functions; the interval (r_i,q_{i+1}) contains I_s^{(i)}, i<s<i+1.
## 7. The global function and the minimum principle

By 6.3(b) and 4.1, B_i=H_{i+1} on [q_{i+1},J_{i+1}^{L,+}]∋ρ_{i+1} and B_{i+1}=H_{i+1} on [J_{i+1}^{R,-},r_{i+1}]. So the following function is well defined:
B̂=B_i on D_i, B̂=H_{i+1} on [ρ_{i+1},J_{i+1}^{R,-}] (i≥0), B̂=cΦ on [√3,∞) (c=c_*). Put I_{i+1}=[q_{i+1},r_{i+1}], I_0={1}, I_s=I_s^{(i)} for i<s<i+1. Then B̂=H_{i+1} on I_{i+1}, B̂=H_s on I_s.

**Lemma 7.1.** PROVED. B̂≤𝔹 on [1,√3); B̂ is continuous, strictly decreasing and concave as a function of Φ on [1,∞); λ:=λ_{B̂} is non-increasing, λ≥0, λ=0 on [√3,∞); V:=Φ-B̂/c≥0 is non-increasing in x and convex as a function of Φ. Moreover, in units T_i⁴,
λ≥λ_{i+1}(ρ_{i+1}) on [1,ρ_{i+1}] and λ≤Λ'_i on (r_i,∞).
*Proof.* B̂≤𝔹 is 4.2 and 5.4. Concavity is a local property and holds for B_i (5.4) and H_{i+1} (λ_{i+1} decreases, 4.1), whose intervals overlap. λ(a_i)=Λ_iT_i⁴→0 and monotonicity give λ≥0; V(a_i)=V_i^*→0. The last line is 6.3(a),(b). ∎

**Proposition 7.2.** PROVED WITH CERTIFIED COMPUTATION [(Z8)-(Z12)]. E(a,b):=2B̂(M(a,b))-B̂(a)-B̂(b)≥0 for all 1≤a≤b.
*Proof.* If b≥a+2/a then 1-ah≤0, M_b≤0 and ∂_bE≥-B̂'(b)>0; so E(a,b)≥E(a,a+2/a), and it is enough to take b≤a+2/a. There M(a,·) is increasing, so m=M(a,b)≥M(a,a)=a. If m≥√3 (in particular if a≥√3), then E≥0 by (F3), because B̂≤cΦ.
So suppose that E<0 somewhere on the compact set {1≤a≤√3, a≤b≤a+2/a}, and let (a,b) be a minimum point. Then a<b<a+2/a (at b=a+2/a the left derivative ∂_bE is >0) and a≤m<√3. Moving b alone, and moving a and b with M(a,b) fixed, we get from the one-sided derivatives:
(7.1) λ_a-λ_b=g(a,b) for some λ_a∈[λ(a+),λ(a-)], λ_b∈[λ(b+),λ(b-)], if a>1; (7.2) λ_m-λ_b=R(a,b) for some λ_m∈[λ(m+),λ(m-)], λ_b∈[λ(b+),λ(b-)].
[For (7.2): ∂_bE=φ(b)(e^{L(b)}-e^{L(m)+R}), L=log c-λ, is ≤0 from the left and ≥0 from the right. For (7.1): if da=1 and M is fixed, then dE=2M_aφ(m)(e^{L(a)-P}-e^{L(b)-R}).] The numbers λ_b in (7.1) and (7.2) may be different, but λ_b=0 if b≥√3.
Also (7.3) E/c=V(a)+V(b)-2V(m)-2ψ(a,b).
Let i be the index with a∈[J_i^{R,-},J_{i+1}^{R,-}) (J_0^{R,-}=1); T=T_i, λ-values in units T⁴, V-values in units φ(√3)T⁵.

*Case 1: a<ρ_{i+1}, b≤J_{i+1}^{L,+}.* Then a,b∈D_i and E≥0 by 5.4.
*Case 2: ρ_{i+1}≤a<J_{i+1}^{R,-}.* Near a, λ=λ_{i+1}. If b≤r_{i+1}, then λ_a-λ_b≥k_0T³(b-a) by 4.1, while g(a,b)≤5.2ĥ³T⁴ with ĥ=(b-a)/(2T); (Z12) checks k_0>2.6ĥ² for these pairs, so (7.1) fails. If b>r_{i+1}, then λ_b≤0.16T_{i+1}⁴ by 6.3(a) in zone i+1. Write a=√3-Tθ,
b=√3-Tθ(1-2z). For z≤1.02 (Z12) certifies λ_{i+1}(a)>θ⁴T⁴·sup g/(θT)⁴+0.16T_{i+1}⁴, so (7.1) fails. For z>1.02, R(a,b)<0 (certified at z=1.02 together with R_b<0; then use the monotonicity of N in section 1), b>√3, λ_b=0, and (7.2) fails since λ_m≥0.
*Case 3: a<ρ_{i+1}, J_{i+1}^{L,+}<b<√3.* Let λ̄_b=λ_{i+1}(J_{i+1}^{L,+}), or λ̄_b=Λ_{i+1}T_{i+1}⁴/T⁴ if b>a_{i+1}; λ_b≤λ̄_b. (Z11) covers the set of all such (a,b) by boxes on each of which one of the following is certified:
g(a,b)+λ̄_b<λ_{i+1}(ρ_{i+1}) and a>1 (then (7.1) contradicts λ_a≥λ(ρ_{i+1})); or m<ρ_{i+1} and R(a,b)+λ̄_b<λ_{i+1}(ρ_{i+1}) (then (7.2) contradicts λ_m≥λ(ρ_{i+1})); or m<ρ_{i+1} and V_low(a)-2V_up(m)-2ψ(a,b)>0 (then E>0 by (7.3)).
Here, by convexity and monotonicity of V:
· V_low(a)=V_i^*-Λ_i²φ(a_i)/(2K_iφ(√3))-(1-e^{-Λ'_iT⁴})/T⁴·(Φ(a_i)-Φ(max(a,a_i)))/(φ(√3)T) (no second term for i=0). Indeed V(a)≥V_i^*-(second term) on [J_i^{R,-},r_i], because -V_i'=φ(1-e^{-λ_i})≤φλ_i^+ and λ_i has slope ≤-K_iT³;
and for a>r_i, V(a)≥V(r_i)-(1-e^{-λ(r_i+)})(Φ(r_i)-Φ(a)) with λ(r_i+)≤Λ'_iT⁴ and r_i>a_i (i≥1), r_0=a_0=1.
· V_up(m): upper bound obtained from the values of V at a_i, on the curve x(b), b∈[b(z^-),b(z^L)], where V≤V_{H_{i+1}}, and at the three points p_{1/2}=M(a_i,x(y)), p_{3/4}=M(p_{1/2},x(y')), p_{1/4}=M(a_i,p_{1/2}) (b(z)=y,y' with fixed z), where V is at most the V-value of the corresponding chain
(because B̂=B_i there and 2B_i(M)≥B_i+B_i); between these points V is bounded by chords in the variable Φ, and by monotonicity.
*Case 4: r_i<a<ρ_{i+1}, b≥√3.* Now λ_b=0, so by (7.1), (7.2) and 7.1: g(a,b)=λ_a∈[λ_{i+1}(ρ_{i+1}),Λ'_i] and R(a,b)=λ_m≥0. (Z10) certifies E>0 for all such pairs: V_low(a)-2V_up(m)-2ψ(a,b)>0 on a covering by boxes of {(a,b): g∈[λ(ρ_{i+1}),Λ'_i], R≥0, m≤√3}, and R<0
beyond the box region (as in Case 2).
*Case 5: J_i^{R,-}≤a≤r_i, b≥√3.* Let b=b(z), z≥½. For i≥1, (7.1) reads λ_i(a)=g(a,b), i.e. a=a(b) if z≤z_i+0.05 (4.1(a)); for i=0, a=1=a(b).
- ½≤z≤z^c: (Z9) certifies E/c≥V_i(a(b))-2V_up(x(b))-2ψ(a(b),b)>0.
- z^c≤z≤z^-: m=x(b). Since V is convex in Φ with derivative 1-e^{-λ}, for x_0<m
1-e^{-λ(m-)}≤(V(x_0)-V(m))/(Φ(x_0)-Φ(m)) and V(m)≥V_{i+1}(ρ_{i+1})+(1-e^{-λ_{i+1}(ρ_{i+1})})(Φ(m)-Φ(ρ_{i+1})). With x_0∈{p_{3/4},p_{1/2},p_{1/4}} and the upper bounds for V(x_0), (Z8) certifies that 1-e^{-R(a(b),b)} is larger than the resulting bound. So R>λ(m-)≥λ_m, which contradicts (7.2).
- z≥z^- and x(b)≤J_{i+1}^{R,+}: E=2B̂(x(b))-H_i(a(b))-cΦ(b)=2(B̂-H_{i+1})(x(b))≥0, because B̂≥H_{i+1} on J_{i+1}^L (5.4), B̂=H_{i+1} on [ρ_{i+1},J_{i+1}^{R,-}] and B̂=B_{i+1}≥H_{i+1} on J_{i+1}^R.
- x(b)>J_{i+1}^{R,+}, z≤z_i+ζ: R(a(b),b)=λ_{i+1}(x(b))<λ_{i+1}(J_{i+1}^{R,+})<0, and (7.2) fails since λ_m≥0. For z_i+ζ≤z≤z_i+0.05, (Z8b) certifies R(a(b),b)<0; for z>z_i+0.05, (Z8b) certifies R(a,b)<0, R_b(a,b)<0 at z=z_i+0.05 for all a∈J_i^R, and R(a,·) decreases from there on.
In all cases we have a contradiction or E≥0. ∎

## 8. The left part of the line; 𝔹=B̂

**Theorem 8.1.** PROVED WITH CERTIFIED COMPUTATION. c=c_* and 𝔹=B̂ on [1,∞).
*Proof.* Let B*=1 on (-∞,0], B*=K on [0,1] (K(x)=1/(1+x²)), B*=B̂ on [1,∞). B* is continuous (B̂(1)=½), non-increasing, ≥0. We show
(8.1) 2B*(M(a,b))≥B*(a)+B*(b) for 0≤a≤b. Let m=M(a,b)≥0; note m²-1=(ab-1)/d.
(i) m≤1. B*≤K on [0,∞), because B̂≤𝔹≤K on [1,√3] and B̂=c_*Φ≤cΦ=𝔹≤K on [√3,∞) (3.2, 7.1, (F2)). So (8.1) follows from (F2).
(ii) a≥1: Proposition 7.2.
(iii) a<1<m. Then ab>1, m≤M(1,b)≤√2 (M_a>0; M(1,b) is largest at b=3), so m∈(1,√3). Let E(a,b)=2B̂(m)-K(a)-B̂(b).
*1<b≤3.5.* For a∈[1/b,1] the function E(·,b) is Lipschitz, with derivative -e^{L(m)}φ(m)(1+bh)/d^{3/2}+2a/(1+a²)² (almost everywhere). By 7.1 and 6.3(a) for i=0, e^{L(m)}≥e^{L(1+)}≥p_min:=c_*exp(-0.169(√3-1)⁴)=1.2251….
(G1), certified: p_minφ(m)(1+bh)/d^{3/2}>2a/(1+a²)² for 1≤b≤3.5, 1/b≤a≤1. So E(a,b)>E(1,b)≥0 by (ii).
*b≥3.5.* Then m≤M(1,3.5)<1.4056<a_1. Since B̂ is concave in Φ, it is above its chord on [1,a_1]: ½-B̂(m)≤p_c(Φ(1)-Φ(m)), p_c=(½-B̂(a_1))/(Φ(1)-Φ(a_1))=1.22885…, B̂(a_1)=c_*(Φ(a_1)-V_1^*)=0.256606…. So E(a,b)>0 follows from
(G2) 1/(1+a²)>[2p_c(Φ(1)-Φ(m))+c_*Φ(b)]/a² (1/b≤a≤1). It is certified for 3.5≤b≤20. For b≥20 put t=1/b, r=t/a∈(0,1]. Then (m²-1)/a²=4r(1-r)/(4t²+(1-at)²), Φ(1)-Φ(m)≤½φ(1)(m²-1), and p_cφ(1)<0.76 (certified), so the first term on the right
of (G2) is ≤0.76·4r(1-r)/0.95². If a≤0.4 this is ≤0.8422<0.862≤1/(1+a²); if a>0.4, then r≤1/8 and it is ≤0.369<½≤1/(1+a²). The last term is ≤c_*b²Φ(b)<10^{-80}. So (8.1) holds, with strict inequality in case (iii).
By (F1), 𝔹≤B*. On [√3,∞) this gives c≤c_*, so c=c_* by 3.2. On [1,√3], B̂≤𝔹≤B̂. ∎

From now on 𝔹=B̂, c=c_*. This proves item 6 of Theorem A (V_0=V_0^*).

## 9. Fine structure: proof of Theorem A

Let S_n^i be the points of [i,i+1] with denominator 2ⁿ; *neighbours of level n* are consecutive points s<t of some S_n^i, G=(r_s,q_t) is their *gap*, T=T_i. All statements of this section are PROVED (given sections 2-8). C denotes absolute constants (the certified bounds are uniform in i≥10, so all constants of sections 4-6 can be chosen uniformly).
L=log(-𝔹'/φ) is defined at the points of differentiability; by 6.3(c) and 4.1 these include all points of arcs except x=1, and L=L_s on I_s.

**9.1 (disjoint arcs).** If s<t, then r_s<q_t. By 6.1 and 6.3(b) (q_{i+1}<ρ_{i+1}<a_{i+1}<r_{i+1}) it is enough to exclude a common point x_0 of I_s^{(i)} and I_t^{(i)}. If s=i=0 then x_0=1, but J_t^->1. Otherwise L_s(x_0)=L(x_0)=L_t(x_0) by 6.3(c), which contradicts 5.1(c). ∎

**9.2 (sizes).** Let s<t be neighbours of level n with gap G and σ=(s+t)/2. Let x∈I_σ with maximizer (a,b), h=(b-a)/2=ĥT. By 6.2, a∈I_s, b∈I_t. Then
(9.1) |G|≤2h≤C2^{-n}T, L(q_t)-L(r_s)≤g(a,b)≤C8^{-n}T⁴ (L(1+) instead of L(r_0)), |I_σ|≤C8^{-n}T, and |I_σ|≤θ_n|G| for n≥1 with constants θ_n<1, θ_n≤C4^{-n};
(9.2) |G|≥c_i2^{-n} with some c_i>0 depending on i.
*Proof.* h≤C2^{-n}T is (5.3); L(b)-L(a)=g(a,b)≤5.2ĥ³T⁴ by (6.2) (≤ if a=1, L(1+)). L has slope ≥k_*T³ on every arc (5.1(a), 4.1), so (r_s-a)+|I_σ|+(b-q_t)≤g(a,b)/(k_*T³)≤θ(b-a) with θ=2.6ĥ²/k_*. If n≥1, then θ<1 by (Z3c). As b-a=|G|+(r_s-a)+(b-q_t),
|I_σ|≤θ|G|. Now let n≥2 and let t be the one of s,t which has exact level n (the other case is symmetric); so s=t^-. Take x=q_t with maximizer (a_1,b_1), a_1∈I_s, b_1∈I_{t^+}, h=(b_1-a_1)/2. As above r_s-a_1≤|P(a_1,b_1)|/(k_*T³)≤(2.6ĥ²/k_*)h, and
q_t-a_1=M(a_1,b_1)-a_1≥h(1-0.87Tĥ). So |G|≥h(1-0.87Tĥ-2.6ĥ²/k_*), where the bracket is positive (Z3c) and ≥1-C2^{-n}; and 2h≥|G'|, G'=(r_{t^-},q_{t^+}) the gap of level n-1. The gaps of level 1 are non-empty by 9.1. Multiply. ∎

**9.3 (non-degenerate arcs).** q_s<r_s for s>0. *Proof.* For integers this is q_{i+1}<ρ_{i+1}<a_{i+1}<r_{i+1}. Let σ∈(i,i+1) have exact level n and suppose I_σ={y}. The labels σ+2^{-n-j}, j≥1, have the parents σ and σ+2^{-n-j+1}; as in 6.2(b)
there are x_j∈I_{σ+2^{-n-j}}, j≥0, with x_{j+1}=M(y,x_j) (the partner lies in I_σ={y}), x_j↓y. 𝔹 is differentiable at y, so (6.1) holds with r=y, l=1-e^{-λ(y)}, starting from any x_m: Ω(x_m)=(1-l)Σ_{j≥1}2^jψ(y,x_{m+j-1}).
By (1.3), ψ(y,y+D)=φ(y)c_0D⁴(1+O(D)), c_0=y(3-y²)/192>0. With D_m=x_m-y, D_{m+1}/D_m→½, we get Ω(x_m)=(1-l)φ(y)c_0D_m⁴(Σ_{j≥1}2^j16^{1-j}+o(1))=(1-l)φ(y)c_0D_m⁴(16/7+o(1)).
In the same way there are points y-D'_m on the left with D'_{m+1}/D'_m→½ and Ω(y-D'_m)=(1-l)φ(y)c_0D'_m⁴(16/7+o(1)). By (7.3), E(a,b)≥0 says Ω(a)+Ω(b)≥2Ω(M(a,b))+2(1-l)ψ(a,b)≥2(1-l)ψ(a,b), because Ω≥0. Take a=y-D', b=y+D with small D'=D'_k, D=D_m
and ρ=min(D,D')/max(D,D')≥½-o(1). In the limit (16/7)(1+ρ⁴)≥2(1+ρ)⁴ for some ρ∈[½,1]. But the left side is ≤32/7<4.6 and the right side is ≥2·(3/2)⁴>10. ∎

**9.4 (extremal splittings).** Let x∈(1,√3), a<b, M(a,b)=x and 2𝔹(x)=𝔹(a)+𝔹(b). Then either x∈I_{i+1} for some integer i≥0, a∈I_i, b>√3 and (a,b)=(a(b),b), x(b)=x; or x∈I_σ, σ∉ℤ, and (a,b) is the maximizer in (5.1), a∈I_{σ^-}, b∈I_{σ^+}. Conversely all these pairs are extremal.
*Proof.* The converse is 4.1(b) (H_{i+1}=𝔹 on I_{i+1}; every x∈I_{i+1} is x(b) for exactly one b in the window, b>√3 as z^->½, and 2𝔹(x)=H_i(a(b))+𝔹(b)≤𝔹(a(b))+𝔹(b)≤2𝔹(x) shows a(b)∈I_i) and 6.2(a). Let (a,b) be extremal; it is a minimum point of E, E=0. a≤0 is impossible (x>1 needs ab>1, a>0). a<1 is impossible: since 𝔹≤K,
E(a,b)≥2𝔹(x)-K(a)-𝔹(b)>0 by (iii) in 8.1. As in 7.2, b<a+2/a and a≤x<√3 (for b≥a+2/a the left derivative ∂_bE is >0, so E would be negative somewhere). So (7.1), (7.2) hold and the case distinction of 7.2 applies. Cases 2, 3, 4 and the first two and the last subcase of Case 5
give a contradiction or E>0. In the third subcase of Case 5, E=2(𝔹-H_{i+1})(x)=0 with x∈J_{i+1}, so x∈I_{i+1} by the definition of the arcs, (a,b)=(a(b),b), a∈I_i.
There remains Case 1: a,b∈D_i, 𝔹=B_i on D_i.
*Step A: a and b lie in arcs.* Let a be in no arc. For every n, a lies in a gap G_n of level n. By 1.2 and 2.1, P_a(p,b)≥2c_1>0 for p near a, with c_1 independent of n. By (7.1),(7.2) and continuity of L (9.5 below, first line) L(a)=L(x)+P(a,b). For p∈G_n near a,
|L(p)-L(a)|≤C8^{-n}, and L(M(p,b))≥L(x), P(p,b)≥P(a,b)+c_1(p-a) if p>a, with reversed signs if p<a. As ∂_aE(p,b)=φ(p)(e^{L(p)}-e^{L(M(p,b))+P(p,b)}), we get for a±η∈G_n: E(a±η,b)≤C(8^{-n}η-c_2η²), c_2>0. One of the points a±|G_n|/4 is in G_n, and |G_n|≥c_i2^{-n} by (9.2);
for large n this gives E<0, a contradiction. The same argument works for b, since R_b>0.
*Step B.* So a∈I_s, b∈I_t with labels in [i,i+1], and s≤t. s=t is impossible by the strictness in 5.1(d). By (5.4), 𝔹(a)+𝔹(b)=H_s(a)+H_t(b)≤2H_σ(x)≤2𝔹(x), σ=(s+t)/2, so equality holds. If x<J_σ^-, then H_σ(x)=H_σ(J_σ^-)≤𝔹(J_σ^-)<𝔹(x), a contradiction; so x∈J_σ and x∈I_σ.
*Step C: s=σ^-, t=σ^+.* Otherwise (5.4) comes from Case 1 or 2 of the proof of 5.3, and by 6.2(a) the leaves lie in the arcs with the labels of the parents (a∈I_u, u∉ℤ, has leaves in I_{u^-}, I_{u^+}). By 9.1 arcs with different labels are disjoint and ordered as their labels. In Case 1 let u∈S_n∖S_{n-1}
be one of s,t and v the other one. Then v∉[u^-,u^+], so the leaves y_1<y_2 of the point with label u and the point with label v satisfy the first condition of 5.5. In Case 2, s^-<s^+≤t^-<t^+, so a₁<a₂, b₁<b₂, a₁<b₁, a₂<b₂: the second condition of 5.5. So (5.4) is strict, a contradiction.
Finally the maximizer in (5.1) is unique (5.1(b)). ∎
So by 9.1 every x∈(1,√3) has at most one extremal splitting, and it has one if and only if it lies in an arc.
*Finite trees.* Let x∈I_s. For s=0, 𝔹(1)=½. For s=i+1, 𝔹(x)=½𝔹(a)+½cΦ(b) with a∈I_i, b>√3; for s∉ℤ, 𝔹(x)=½𝔹(a)+½𝔹(b) with a∈I_{s^-}, b∈I_{s^+}, labels of lower level. By induction on i and on the level, 𝔹(x)=p_s/2+cΣw_jΦ(b_j), a finite sum with b_j>√3, where
p_0=1, p_{i+1}=½p_i, p_s=½(p_{s^-}+p_{s^+}); so p_i=2^{-i} and p is affine on the dyadic points of [i,i+1]. ∎

**9.5 (regularity of L).** 𝔹 is C¹ on (1,∞); L is absolutely continuous on (1,√3], and L'=0 almost everywhere outside the arcs. *Proof.* L is non-decreasing. It is continuous at the points of the arcs (6.3(c)); a point outside the arcs lies in gaps of every level n, over which L varies by at most C8^{-n} (9.1). At √3, L→log c.
So L is continuous on (1,∞), 𝔹 is C¹. For fixed n, the points of (r_i,q_{i+1}) that are in no arc lie in the 2ⁿ gaps of level n, and the total variation of L over these gaps is ≤2ⁿC8^{-n}T⁴→0. So the measure dL gives measure 0 to the complement of the arcs, and on every arc L is real-analytic (9.8). ∎
(L is a "devil's staircase" with the roles exchanged: it increases only on the arcs, which are dense, and the complement of the arcs has positive measure.)

**9.6 (density, measure, modulus).** The arcs are dense in (1,√3), because a point outside lies in gaps of length ≤C2^{-n}T with end points in arcs. *Positive measure:* every interval between two arcs contains a gap G of some level n≥1. By (9.1), removing the arcs of level m+1 from the remaining gaps of level m multiplies the total length
by at least 1-θ_m; so the complement of all arcs in G has measure ≥|G|Π_{m≥n}(1-θ_m)>0. *Modulus:* let G=[r_s,q_t] be the closure of a gap of level n in [i,i+1] and ℓ the function that is affine in Φ with ℓ=𝔹 at r_s, q_t. 𝔹 is concave in Φ with derivative e^L, so
0≤𝔹-ℓ≤(e^{L(q_t)}-e^{L(r_s)})(Φ(r_s)-Φ(q_t))≤C8^{-n}T_i⁴·2^{-n}T_i=C16^{-n}T_i⁵. ∎
*Corollary (algorithm, no end points of arcs needed).* Let B_i^{(n)} be the least majorant of the finitely many functions H_s, s∈S_n^i, on D_i that is concave as a function of Φ. Then B_i^{(n)}=𝔹 on all arcs of level ≤n in D_i, and 0≤𝔹-B_i^{(n)}≤C16^{-n}T_i⁵ on D_i.
Indeed H_s≤𝔹 and 𝔹 is concave in Φ, so B_i^{(n)}≤𝔹; H_s=𝔹 on I_s, so B_i^{(n)}≥ℓ on every gap of level n. ∎

**9.7 (corner at 1).** L(1+)=log c-λ(1+)≥log c-0.1686T_0⁴, so 𝔹'(1+)=-φ(1)e^{L(1+)}≤-0.74. For x<1, 𝔹(x)≤K(x) and 𝔹(1)=K(1), so all limits of (𝔹(1)-𝔹(x))/(1-x), x↑1, are ≥K'(1)=-½. ∎

**9.8 (analyticity).** For every arc, H_s is real-analytic in a neighbourhood of I_s, and L'>0, i.e. 𝔹''+x𝔹'<0 on I_s. *Proof.* Integers: by the implicit function theorem for λ_i(a)=g(a,b) (derivative ≠0, 4.1(a)) and x'(b)>0. For s∉ℤ: at x∈I_s the maximizer (a,b) consists of interior points of J_{s^±} which lie in I_{s^±} (6.3(c)), or a=1;
there H_{s^±} are analytic by induction, and (a,b) solves M(a,b)=x, n(a)=0 (for a=1: M(1,b)=x), where dn/da<0 along the curve (5.1). L'>0 is 5.1(a), and L'=𝔹''/𝔹'+x. ∎

**Proof of Theorem A.** Item 1: 9.1, 9.3, 9.6, r_i∈J_i^R (i≥1), a_i→√3, q_i<a_i<r_i (6.3). Item 2: 9.4. Item 3: 9.4 and E≥0; the equation is (7.1); 9.8. Item 4: 9.2, 9.6. Item 5: 9.5, 9.6, 9.7. Item 6: 8.1. ∎

## 10. The certified computations

All of them use ball arithmetic (`arb`), so rounding errors are included; parameter ranges are covered by finitely many boxes, and the limits T→0, h→0 are included by exact division by the powers of T and h (`zonelib.py`).

| label | statement | where | program |
|---|---|---|---|
| (B') | inf_k s(T,k)>(e^{0.026}/6)sup_k k̂(T,k) for 0≤T≤√3-1 (smallest quotient 1.073) | 2.2 | `cert_fourpoint.py` |
| (FI) | positivity of an average over p∈[y₁,y₂], four parameters, 1814 boxes | 2.2 | `cert_fourpoint.py` |
| chain | self-map property for the boxes Z_j, tail j≥18, values T_j, z_j, V_j^*, c_* | 3.1 | `cert_chain.py` |
| (Z0)-(Z2) | curvature of H_{i+1}, windows J_i^R, constants K_i, ε_i | 4.1 | `cert_zones.py` |
| (Z3a)-(Z3g) | curvature k_* on all levels, h≤C2^{-n}T, k_*(1-2Tĥ)>2.6ĥ² | 5.1, 9.2 | `cert_zones.py` |
| (Z4)-(Z7) | position of q_{i+1}, r_i; bound Λ'_i; end points of J_{i+1} are not used | 6.3 | `cert_zones.py` |
| (Z8)-(Z12) | minimum principle, pairs that are not in one D_i | 7.2 | `cert_zones.py` |
| (G1), (G2) | pairs with a<1<M(a,b); value of p_c | 8.1 | `cert_left.py` |

The zones i=0,…,9 are treated one by one with the certified T_i, and all zones i≥10 together, with the ball T∈[0,T_10] and with enclosures of z_i, V_i^*, Λ_i, T_{i+1}/T_i that are valid for all i≥10. All margins are positive (an undefined value in a minimum or maximum would stop the program). The smallest ones, for i→∞ in the natural units: (Z8) 0.00015 (λ≈0.1), (Z9) 0.0004 and (Z4) 0.0018 (V_i^*≈0.082), (Z12) 0.0003; in (B') the quotient is 1.073. (In (Z10), (Z11) the printed margin is only that of the worst box of an adaptive subdivision.)
*Independent re-check (floating point, other code, plain formulas; not part of the proof).* `recheck_zones.py` (i=0,1,2,3) and `recheck_limit.py` (i→∞) recompute the quantities in (Z1), (Z2), (Z4)-(Z12); the true margins are larger than the certified lower bounds, and the true Λ' is smaller than the certified upper bound:

| | i=0 | i=1 | i=2 | i=3 | i→∞ | certified, i≥10 |
|---|---|---|---|---|---|---|
| (Z4) min Ξ | 0.0080 | 0.0057 | 0.0061 | 0.0042 | 0.0048 | 0.0018 |
| (Z5) Λ' | 0.1640 | 0.1453 | 0.1324 | 0.1292 | 0.1274 | 0.1297 |
| (Z8) | 0.138 | 0.041 | 0.0119 | 0.0060 | 0.0038 | 0.00015 |
| (Z9) | 0.0116 | 0.0065 | 0.0024 | 0.0016 | 0.0014 | 0.0004 |
| (Z12) | 0.0108 | 0.0029 | 0.0010 | 0.0009 | 0.0005 | 0.0003 |

`recheck_trees.py` computes all functions H_s of level ≤5 from (5.1) in these zones: the smallest slope of L_s divided by T³ is 13.6, 0.63, 0.31, 0.25, 0.26 (certified k_*: 9.7, 0.46, 0.23, 0.16, 0.17), and single crossing and M-concavity hold in every tested case.

The proof has therefore the same character as the source's proof for [0,1]: a finite computation and an induction on levels. Beyond level 4 only a scalar recursion for the bounds (k, σ_n) is iterated, and the supersolution property inside one zone (5.3, 5.4) is an exact consequence of the four-point lemma, on all levels at once.

## 11. Numerical values (status: NUMERICAL)

End points of the arcs of level ≤2, `arc_table.py` with depth 5 (each unit interval of labels is refined to level 5, the remaining gaps are treated as bridges between two points). Depths 4 and 5 differ by less than 1.1·10^{-10}.

| s | q_s | r_s | length | log c-L(q_s) | log c-L(r_s) |
|---|---|---|---|---|---|
| 1/4 | 1.08506997426 | 1.08507227812 | 2.30e-6 | 0.0469948 | 0.0467944 |
| 1/2 | 1.17878769085 | 1.17884267298 | 5.50e-5 | 0.0467563 | 0.0445799 |
| 3/4 | 1.28388297954 | 1.28389878333 | 1.58e-5 | 0.0445295 | 0.0441742 |
| 1 | 1.40532648680 | 1.40763522415 | 2.31e-3 | 0.0441059 | 0.0016088 |
| 5/4 | 1.45540147320 | 1.45546209797 | 6.06e-5 | 0.0016053 | 0.0015831 |
| 3/2 | 1.50658147286 | 1.50763803839 | 1.06e-3 | 0.0015793 | 0.0013877 |
| 7/4 | 1.5611414593 | 1.5613662951 | 2.25e-4 | 0.0013841 | 0.0013620 |
| 2 | 1.6193998782 | 1.6335839908 | 1.42e-2 | 0.0013585 | 0.0000124 |
| 5/2 | 1.6676090405 | 1.6688019856 | 1.19e-3 | 1.2014e-5 | 9.790e-6 |
| 3 | 1.7005401176 | 1.7095122189 | 8.97e-3 | 9.577e-6 | 3.32e-8 |
| 7/2 | 1.7176271778 | 1.7180191832 | 3.92e-4 | 3.17e-8 | 2.51e-8 |

log c-L(1+)=0.0470240578, i.e. 𝔹'(1+)=-0.744234…. The arcs with i<s<i+1 cover only 0.02%, 0.7%, 2.3%, 3.2% of the interval (r_i,q_{i+1}) for i=0,1,2,3. The largest length of an arc of level n, multiplied by 8ⁿ/T_i, is nearly constant in n (0.10-0.12 for i=2, 0.13-0.16 for i=3), so the bound C8^{-n} has the right order.
Partners: for x∈I_{1/2} the point b runs only through [1.405558,1.405705]⊂I_1; for x∈I_{3/2} the point a runs only through [1.407618,1.407626]⊂I_1. In particular M(1,a_1)=1.179518… lies to the right of I_{1/2}, and (1,a_1) is not an extremal splitting.
For large i (computed for i=6), in the variable θ=(√3-x)/T_i: q_{i+1}: 0.3160, r_{i+1}: 0.2002 (a_{i+1}: 0.2006), λ(r_i)/T_i⁴≈0.1265, λ(q_{i+1})/T_i⁴≈0.0928, in agreement with the certified bounds (≤0.1297 and ≥0.082).
`table_values.py`: 𝔹(1.05)=0.4637180129740…, 𝔹(1.1)=0.42928851613…, 𝔹(1.2)=0.36589570304…, 𝔹(1.3)=0.30956232467…, 𝔹(1.4)=0.26007332320…, 𝔹(1.5)=0.21530631059…, 𝔹(1.6)=0.17664897054…, 𝔹(1.7)=0.14367038493…; these and 6 more values lie in the certified enclosures of `paper/cww-constant` (width 3·10^{-7}).
`check_defect.py`: for 96 points x in the four intervals between 1, I_1, I_2, I_3, I_4 the relative defect (2𝔹(x)-𝔹(a)-𝔹(b))/(2cψ(a,b)) was minimised over all pairs (a,b) with M(a,b)=x, 0≤a, b-a not very small (50 digits, candidate built to level 4, 1/(1+a²) used for a<1).
It is <10^{-9} (in fact between 0 and 10^{-12}) at the 30 points that lie in arcs, with the partners of item 2, and at the other 66 points the minimum is between 6·10^{-5} and 0.56. So the numerical picture agrees with Theorem A in every tested case.

## 12. Remarks: what is not claimed

- There is no closed formula for the end points q_s, r_s. They are determined by the functions H_s alone: I_s={x∈J_s: H_s(x)≥H_t(x) for all t}; equivalently by the infinite trajectories of 6.2 and the identity (6.1). The digits in section 11 are numerical; certified are only the enclosures in section 0.
- The constants C and c_i are not computed. The rates 2^{-n} (gaps), 8^{-n} (arcs), 16^{-n} (error of the bridge) are proved.
- The proof depends on the certified computations of section 10. By hand are proved: 2.1, (A'), 3.2, 4.2, 5.2-5.5 (given 2.3 and 5.1), 6.1, 6.2, 7.1, and section 9 (given the earlier sections).
- Relation to the brief: (P1) is q_i<a_i<r_i with item 3; (P2) is item 2 for every arc; (P3): the points with an extremal splitting are dense, but the points without one have positive measure, so "every x has one" is false; (P4) is the corollary in 9.6 (rate 16^{-n}).
- Corrections to the conjectural picture: no corners in (1,√3); the new arc between two arcs uses only small parts of them; the arcs do not fill the interval up to measure zero.
