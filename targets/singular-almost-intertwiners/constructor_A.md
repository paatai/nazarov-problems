Curated by Paata Ivanisvili

# N013: operators that almost intertwine singular unitary operators; two counterexamples to a conjecture of Kapustin

Problem: N013 (Nazarov–Volberg 2002, §7, item 1). Role: constructor A, sixteenth pass. Started 14:35 PT, 21 December 2026; report complete 15:20 PT.

**Status: PROVED (constructor's claim; not yet audited).** The question of the source, "what can be said about Z if it almost intertwines two singular unitary operators?", has no fixed target. The natural precise form is in papers
that the sheet does not cite. Let U_1, U_2 be unitary operators with singular spectral measures, X bounded, K=XU_1−U_2X of finite rank. The substitutes for wave operators are the averages of U_2^nXU_1^{−n} for n → +∞ and n → −∞. Known: for rank K ≤ 1 the averages
converge (Kapustin); for rank K = 2 they may diverge (Kapustin 2012), but the *difference* of the two averages tends to zero (Bessonov 2012). **Conjecture** (Kapustin; stated in Bessonov–Kapustin, arXiv:1504.03820, "open for rank three and higher"): for every finite rank
the Cesàro means of U_2^nXU_1^{−n}−U_2^{−n}XU_1^n tend to zero in the weak operator topology.

*Proved here (Theorem 1):* the conjecture is false for every rank r ≥ 3. There are a singular continuous probability measure μ on the circle and a bounded X on L²(μ) such that XU−UX has rank 3, U = multiplication by z, and the Cesàro means of (( U^nXU^{−n}−U^{−n}XU^n)z,1)
do not converge to 0 (along a subsequence they converge to −64/(15π)). With the theorem of Bessonov: the statement holds exactly for rank ≤ 2. It also fails for trace class and Hilbert–Schmidt commutators.
*Theorem 2:* there is such an X with rank(XU−UX) ≤ 4 for which the averages of U^{−n}XU^n (future) converge weakly, while those of U^nXU^{−n} (past) do not converge. So even the assertion "if one of the two averaged wave operators exists, so does the other", which the authors single out as part of the conjecture, is false. The two proofs are
independent on the one-scale level; the second is the easier one (a Toeplitz matrix).

*Not claimed:* that this happens for every singular continuous U; that both averaged wave operators can exist and differ; one-sided existence in rank three. The rank-one structure theorem in Section 7 is known in substance; it is included, with a short proof, because the sheet asks for it.

## 1. Claim ledger

| # | Claim | Tag |
|---|---|---|
| C1 | Theorem 1: rank-three counterexample to the conjecture; hence failure for every finite rank ≥ 3, for S_1 and for S_2 | [proved] |
| C2 | Lemma 2: the one-scale pattern (bounded norm, vanishing row and column sums, non-zero near-diagonal mean) | [proved] |
| C3 | Corollary: finite-rank commutators are not spanned by those with the antisymmetry property (3) of arXiv:1504.03820 | [proved] |
| C4 | Remark 5.1: in the example the Cesàro means of the difference have no weak limit at all | [proved] |
| C5 | Proposition 7: rank one, arbitrary multiplicity: Z = exact intertwiner + block between disjoint Borel sets; averages converge | [proved]; known in substance |
| C6 | Rank K is exactly 3 (direct proof; also a consequence of Bessonov's theorem) | [proved] |
| C7 | Theorem 2: rank ≤ 4, future averages converge weakly to 0, past averages have the limit points −2π and 0 on the pair (z,1) | [proved] |
| C8 | Numerical checks (`code_A/`) of Lemmas 2 and 4, of Theorem 2, of ‖X‖, of rank K, of the formula for D_N | [numerical] |
| C9 | Symbolic check (`code_A/check_algebra.py`) of (3.1), (3.2), (3.3), L_1=L_2=0 and e_0=64/(15π) | [exact computation; the identities are also proved by hand] |

## 2. Statement

(·,·) is linear in the first variable; 𝗂 is the imaginary unit (i is always an index); C denotes constants that may change from line to line. U is the operator (Uf)(z)=zf(z) on L²(μ), μ a Borel probability measure on 𝕋.

**Theorem 1.** There are a probability measure μ on 𝕋, without atoms and singular with respect to Lebesgue measure, a bounded operator X on L²(μ), and integers N_i → ∞ such that rank(XU−UX)=3 and
 lim_i (1/N_i)Σ_{n=1}^{N_i}((U^nXU^{−n}−U^{−n}XU^n)z,1) = −64/(15π).
For every integer r ≥ 3 there are a singular unitary U' and a bounded X' with rank(X'U'−U'X')=r for which the Cesàro means of U'^nX'U'^{−n}−U'^{−n}X'U'^n do not tend to 0 in the weak operator topology.

The second sentence follows from the first: for r>3 take U'=U⊕V, X'=X⊕Y on L²(μ)⊕ℂ^{2(r−3)}, V diagonal with distinct unimodular entries v_1,v_2,…, Y=Σ_{i≤r−3}(·,e_{2i})e_{2i−1}; then YV−VY=Σ(v_{2i}−v_{2i−1})(·,e_{2i})e_{2i−1} has rank r−3, and the vectors z⊕0, 1⊕0 see only X.

**The idea.** If K has kernel k(ω',ω) in L²(μ), the difference of the averages up to N has kernel ≈ F_N·k, F_N the Fejér kernel, so its limit is the mean of k near the diagonal, multiplied by the large density of μ. The diagonal of k vanishes. In rank two k is antisymmetric up to multipliers,
and the near-diagonal mean is zero. In rank three, k=c(ω)−c(ω')+b(ω')(a(ω)−a(ω')) can have a non-zero mean, through the "energy" of (a,b). The boundedness of X forces the row and column sums of k(ω',ω)/(z−z') to vanish at each scale; Lemma 2 is an exact solution of these equations with non-zero energy.
Then one iterates over very sparse scales.

## 3. One scale

**Constants and functions.** ρ(s)=(4−s²)^{1/2}/(2π) on J=[−2,2] (a probability density, ρ ≤ 1/π, ρ=0 off J), G(s)=∫_{−2}^sρ, H=G^{−1}:[0,1]→J. For M ≥ 2 and 1 ≤ j ≤ M: s_j=H((j−½)/M), ε_j=(−1)^j, y_j=ε_js_j. Polynomials:
 a(y)=y²+y, b(y)=y²−y, c(y)=−½y⁴−y³+½y²+2y, k(p,q)=c(q)−c(p)+b(p)(a(q)−a(p)).
On [−2,2]: |a|,|b| ≤ 6, |c| ≤ 22; C_0:=max_{|p|,|q|≤2}|k| ≤ 116; k(p,p)=0. Expanding,
 k(p,q)=½(p−q)²−½(p²−q²)²+(p+q)(p²−q²)−2(p−q). (3.1)
For p=εs, q=ε'u with ε,ε'=±1: k=Φ_0(s,u)+εΦ_1(s,u)+ε'Φ_2(s,u)+εε'Φ_3(s,u),
 Φ_0=½(s²+u²)−½(s²−u²)², Φ_1=s(s²−u²−2), Φ_2=u(s²−u²+2), Φ_3=−su. (3.2)
T=T^{(M)} is the real M×M matrix T_{jl}=k(y_j,y_l)/(M(s_l−s_j)) (j≠l), T_{jj}=0; 𝟏=(1,…,1). For R>0 let K_R(v)=R(sin(Rv/2)/(Rv/2))², K_R(0)=R.

**Lemma 1 (Hilbert's inequality).** If λ_1<…<λ_M are real with gaps ≥ δ, the matrix (1/(λ_l−λ_j))_{j≠l} (zero diagonal) has norm ≤ 10/δ on ℓ². (Montgomery and Vaughan have π/δ.)
*Proof.* Let δ=1, J_l=[λ_l−¼,λ_l+¼], f=Σu_lχ_{J_l}, g=Σv_jχ_{J_j}; ‖f‖²=½‖u‖². For j≠l, t∈J_l, t'∈J_j: |t−t'| ≥ ½|λ_l−λ_j| and |(t−t')−(λ_l−λ_j)| ≤ ½, so |∫_{J_j}∫_{J_l}dt dt'/(t−t')−¼/(λ_l−λ_j)| ≤ ¼|λ_l−λ_j|^{−2}. For j=l the principal value integral is 0. Hence
¼|Σ_{j≠l}u_l\bar v_j/(λ_l−λ_j)| ≤ π‖f‖‖g‖+¼Σ_{j≠l}|u_l||v_j||j−l|^{−2} ≤ (π/2+π²/12)‖u‖‖v‖. ∎

**Lemma 2.** (a) C_T:=sup_M‖T^{(M)}‖<∞. (b) M^{−1/2}(‖T^{(M)}𝟏‖+‖T^{(M)⊤}𝟏‖) → 0 as M → ∞. (c) M^{−2}Σ_{j,l}K_R(s_l−s_j) ≤ 5 for 1 ≤ R ≤ M, and if R_M → ∞, R_M/M → 0, then M^{−2}Σ_{j,l}K_{R_M}(s_l−s_j)k(y_j,y_l) → e_0:=64/(15π).

*Proof of (a).* Since ρ ≤ 1/π, |s_l−s_j| ≥ π|l−j|/M. By Lemma 1 the matrix 𝓗=(1/(M(s_l−s_j)))_{j≠l} has norm ≤ 10/π. With D_a=diag(a(y_j)) etc., T=𝓗D_c−D_c𝓗+D_b(𝓗D_a−D_a𝓗). ∎

*Proof of (c).* K_R(v) ≤ min(R,4/(Rv²)). For fixed j, Σ_lK_R(s_l−s_j) ≤ R+2Σ_{n≥1}min(R,4M²/(π²Rn²)) ≤ R+2(M+8M/π²) ≤ 5M (split at n=M/R ≥ 1 and use Σ_{n>x}n^{−2} ≤ 2/x for x ≥ 1). This is the first claim. For the second, note ∫|K_R'| ≤ CR and ∫K_R=2π, so for a polynomial Φ the function
Ψ(u)=K_R(u−s_j)Φ(s_j,u) has sup|Ψ|+Var_J(Ψ) ≤ CR. Two consequences: |Σ_lε_lΨ(s_l)| ≤ CR (pair consecutive terms); |M^{−1}Σ_lΨ(s_l)−∫_JΨρ| ≤ CR/M (J is divided into M intervals of ρ-mass 1/M, each containing one s_l). By the first, the terms with Φ_2,Φ_3 (sum over l first) and Φ_1 (sum over j first)
contribute O(R/M). By the second, used twice, the term with Φ_0 is ∫∫K_R(u−s)Φ_0(s,u)ρ(s)ρ(u)dsdu+O(R/M), which tends to 2π∫Φ_0(s,s)ρ(s)²ds=2π∫s²ρ(s)²ds=(1/2π)∫_{−2}^2s²(4−s²)ds=(1/2π)(128/15)=e_0 (Φ_0ρρ is continuous with compact support, K_R/2π is an approximate identity). ∎

*Proof of (b).* For a polynomial g put, for |s|<2, Λ_g(s)=p.v.∫_Jg(u)ρ(u)/(u−s)du, and
 S_g(j)=M^{−1}Σ_{l≠j}g(s_l)/(s_l−s_j), A_g(j)=M^{−1}Σ_{l≠j}ε_lg(s_l)/(s_l−s_j).

*Step 1.* Let 0<δ<1, J_δ=[−2+δ,2−δ]. *There is C=C(g,δ) with |S_g(j)−Λ_g(s_j)|+|A_g(j)| ≤ CM^{−1/2} whenever s_j∈J_δ and M ≥ M(δ).* Let n_1=⌊M^{1/2}⌋, t_j=(j−½)/M, θ_j=H'(t_j)=1/ρ(s_j). H is smooth on (0,1), and t_j+τ, |τ| ≤ 2M^{−1/2}, stays in a compact subset of (0,1) depending on δ only.
So for 1 ≤ n ≤ n_1: s_{j±n}−s_j=±θ_jn/M+O(n²/M²), while |s_{j±n}−s_j| ≥ πn/M. Hence |1/(s_{j+n}−s_j)+1/(s_{j−n}−s_j)| ≤ C, and since |g(s_{j±n})−g(s_j)| ≤ C|s_{j±n}−s_j|, also |g(s_{j+n})/(s_{j+n}−s_j)+g(s_{j−n})/(s_{j−n}−s_j)| ≤ C. As ε_{j+n}=ε_{j−n}, the terms with |l−j| ≤ n_1 contribute at most
Cn_1/M ≤ CM^{−1/2} to S_g(j) and to A_g(j). On {u∈J:|u−s_j| ≥ πn_1/M} the function ψ(u)=g(u)/(u−s_j) has sup|ψ|+Var(ψ) ≤ C(log M+M/n_1) ≤ CM^{1/2} (on each side of s_j). Pairing consecutive terms, the terms with |l−j|>n_1 contribute O(M^{−1/2}) to A_g(j). For S_g: the cells Δ_l=H([(l−1)/M,l/M]), |l−j|>n_1, lie in that set, because
|(l−½±½)/M−t_j| ≥ (n_1+½)/M and H' ≥ π; so Σ_{|l−j|>n_1}|M^{−1}ψ(s_l)−∫_{Δ_l}ψρ| ≤ Var(ψ)/M=O(M^{−1/2}). The remaining part of Λ_g(s_j) is p.v.∫gρ/(u−s_j) over [H(t_j−(n_1+½)/M),H(t_j+(n_1+½)/M)]=[s_j−d_−,s_j+d_+], d_±=θ_j(n_1+½)/M+O(1/M); as gρ is C¹ near s_j, it equals
g(s_j)ρ(s_j)log(d_+/d_−)+O(d_++d_−)=O(M^{−1/2}).

*Step 2 (algebra).* The Hilbert transform of the semicircle density is Λ_1(s)=−s/2 (|s|<2), and Λ_{ug}(s)=∫gρ+sΛ_g(s). With ∫ρ=1, ∫uρ=∫u³ρ=0, ∫u²ρ=1:
 Λ_{u²}=s−½s³, Λ_{u⁴}=s+s³−½s⁵. (3.3)
Write c(y_l)=g_1(s_l)+ε_lg_2(s_l), g_1=−½u⁴+½u², g_2=2u−u³; a(y_l)=s_l²+ε_ls_l; b(y_l)=s_l²−ε_ls_l; a(y_l)b(y_l)=s_l⁴−s_l². By the definitions of T and k,
 (T𝟏)(j)=S_{g_1}+A_{g_2}−c(y_j)S_1+b(y_j)[S_{u²}+A_u−a(y_j)S_1],
 (T^⊤𝟏)(j)=S_{g_1}+A_{g_2}−c(y_j)S_1−a(y_j)[S_{u²}−A_u]+S_{u⁴−u²} (all at j).
(For the second: T_{lj}=−[c(y_j)−c(y_l)+b(y_l)a(y_j)−a(y_l)b(y_l)]/(M(s_l−s_j)).) By Step 1 these are, uniformly for s_j∈J_δ, within O(M^{−1/2}) of the values at s=s_j, ε=ε_j of
 L_1=Λ_{g_1}−cΛ_1+b(Λ_{u²}−aΛ_1), L_2=Λ_{g_1}−cΛ_1−aΛ_{u²}+Λ_{u⁴}−Λ_{u²},
with a=s²+εs, b=s²−εs, c=−½s⁴+½s²−ε(s³−2s). Both vanish identically: by (3.3)
 Λ_{g_1}=¼s⁵−¾s³, −cΛ_1=−¼s⁵+¼s³−ε(½s⁴−s²), b(Λ_{u²}−aΛ_1)=(s²−εs)(s+½εs²)=½s³+ε(½s⁴−s²), so L_1=0;
 −aΛ_{u²}=½s⁵−s³+ε(½s⁴−s²), Λ_{u⁴}−Λ_{u²}=−½s⁵+(3/2)s³, so L_2=0.

*Step 3 (the edges).* The number of j with s_j∉J_δ is at most Mδ^{3/2}+2. If s_j∉J_δ, then
|(T𝟏)(j)| ≤ |(T𝟏_B)(j)|+Σ_{l:s_l∈J_{2δ}}|T_{jl}|, B={l:s_l∉J_{2δ}}. Here ‖T𝟏_B‖² ≤ C_T²(M(2δ)^{3/2}+2), and since |s_l−s_j| ≥ δ for s_l∈J_{2δ} and the s_l are π/M-separated, Σ_{l:s_l∈J_{2δ}}|T_{jl}| ≤ (C_0/M)·2(1/δ+(M/π)log(4/δ)). With Steps 1 and 2,
limsup_M M^{−1}‖T𝟏‖² ≤ C(δ^{3/2}+δ^{3/2}log²(4/δ)); let δ → 0. The same argument applies to T^⊤. ∎

## 4. The construction

**Parameters.** By Lemma 2(b) choose integers M_i ≥ 2^{i+1} with
 ‖T^{(M_i)}𝟏‖+‖T^{(M_i)⊤}𝟏‖ ≤ 2^{−i}M_i^{1/2}, i ≥ 1, (4.0)
and so large that both a(y_j) and b(y_j), 1 ≤ j ≤ M_i, have oscillation ≥ 3 (for large M the points y_j come close to 2, 0 and −2, and a(2)=b(−2)=6, a(0)=b(0)=0).
Put m_0=1, m_i=1/(M_1⋯M_i). For λ_i>0 let
 κ_i=λ_i/m_{i−1}, N_i=⌈M_i^{1/2}/λ_i⌉, Λ_i=Σ_{i'>i}λ_{i'}, σ_i=Σ_{i'>i}κ_{i'}^{1/2}.
We choose λ_1=1/16 and then λ_2,λ_3,… so small that for all i ≥ 1
 4Λ_i ≤ λ_i/M_i, Λ_i ≤ 2^{−i}m_i, σ_i ≤ ¼; (4.1)
 σ_iM_i/λ_i ≤ 2^{−i}, Λ_iM_i²/λ_i² ≤ 2^{−i}; (4.2)
 N_iσ_i ≤ 2^{−i}, N_i²Λ_i ≤ 2^{−i}; (4.3)
 Σ_{i'<i}(M_{i'}/λ_{i'})² ≤ 2^{−i}N_i. (4.4)
This is possible: (4.1)–(4.3) at index i hold if Λ_i,σ_i ≤ τ_i for a certain τ_i>0 that depends on λ_1,…,λ_i and the M's only; so take λ_i with λ_i+κ_i^{1/2} ≤ 2^{−i}min_{i'<i}τ_{i'} and λ_i ≤ 2^{−i}/Σ_{i'<i}(M_{i'}/λ_{i'})² (then (4.4) holds, as N_i ≥ 1/λ_i). All κ_i ≤ 1, and Σκ_i^{1/2} ≤ ½.

**The measure.** Ω=Π_i{1,…,M_i} with the uniform product probability P; s^{(i)}_j, y^{(i)}_j are the points of Section 3 for M=M_i. Let x(ω)=Σ_iλ_is^{(i)}_{ω_i}∈[−¼,¼], z(ω)=e^{𝗂x(ω)}, μ the law of z. If ω≠ω' first differ at the place i, with ω_i=l, ω'_i=j, then
 t:=x(ω)−x(ω')=λ_i(s^{(i)}_l−s^{(i)}_j)+ϱ, |ϱ| ≤ 4Λ_i, |t| ≥ ½λ_i|s^{(i)}_l−s^{(i)}_j| ≥ λ_i/M_i, |t| ≤ ½, (4.5)
since |s_l−s_j| ≥ π/M_i and 4Λ_i ≤ λ_i/M_i. So x is injective, and L²(μ)=L²(Ω,P), U = multiplication by z(ω). Points have measure 0, as m_i → 0. The set x(Ω) is covered by 1/m_i intervals of length 4Λ_i ≤ 4·2^{−i}m_i, so μ is singular.

**The kernel.** With a_i(ω)=a(y^{(i)}_{ω_i}), b_i(ω)=b(y^{(i)}_{ω_i}), c_i(ω)=c(y^{(i)}_{ω_i}) let 𝐛_i^−=Σ_{i'<i}κ_{i'}^{1/2}b_{i'} and
 𝐚=Σ_iκ_i^{1/2}a_i, 𝐛=Σ_iκ_i^{1/2}b_i, 𝐜=Σ_i(κ_ic_i−κ_i^{1/2}𝐛_i^−a_i), 𝐤(ω',ω)=𝐜(ω)−𝐜(ω')+𝐛(ω')(𝐚(ω)−𝐚(ω')).
The series converge uniformly; |𝐚|,|𝐛|,|𝐛_i^−| ≤ 3.

(4.6) *If ω,ω' first differ at the place i, ω_i=l, ω'_i=j, then |𝐤(ω',ω)−κ_ik(y^{(i)}_j,y^{(i)}_l)| ≤ C_1σ_i, C_1=260.*
Indeed 𝐛_i^−(ω)=𝐛_i^−(ω'), so 𝐚(ω)−𝐚(ω')=κ_i^{1/2}(a_i(ω)−a_i(ω'))+r_1, 𝐛(ω')=𝐛_i^−+κ_i^{1/2}b_i(ω')+r_2, 𝐜(ω)−𝐜(ω')=κ_i(c_i(ω)−c_i(ω'))−κ_i^{1/2}𝐛_i^−(a_i(ω)−a_i(ω'))+r_3 with |r_1| ≤ 12σ_i, |r_2| ≤ 6σ_i, |r_3| ≤ 2(22+18)σ_i. In 𝐤 the terms with 𝐛_i^− cancel, and the
remainder is at most |r_3|+12|r_2|+3|r_1| ≤ 188σ_i. In particular |𝐤| ≤ C_0+C_1.

**The operator.** Let 𝒦(ω',ω)=𝐤(ω',ω)/(z(ω)−z(ω')) for ω≠ω', and X_n the integral operator on L²(Ω,P) with the bounded kernel 𝒦·χ{ω,ω' first differ at a place ≤ n}: (X_nf)(ω')=∫𝒦χf dP(ω).

**Lemma 3.** X_n converges strongly to a bounded operator X, and XU−UX=K, the integral operator with kernel 𝐤; rank K ≤ 3.
*Proof.* z(ω)−z(ω')=z(ω')(e^{𝗂t}−1), and 1/(e^{𝗂t}−1)=−𝗂/t+β(t) with |β(t)| ≤ 1 for 0<|t| ≤ 1. So X_n=\bar z(−𝗂Y_n+B_n), where Y_n, B_n have the kernels 𝐤/t and β𝐤, both cut off as above. B_n converges in the Hilbert–Schmidt norm (P⊗P{first difference >n}=m_n → 0). Let Y^{(i)}=Y_i−Y_{i−1} be the part "first difference at i". By (4.5), (4.6), there
 𝐤/t=κ_ik(y_j,y_l)/(λ_i(s_l−s_j))+e_i, |e_i| ≤ C_1σ_iM_i/λ_i+C_0κ_i·4Λ_i/(|t|λ_i|s_l−s_j|) ≤ C_1σ_iM_i/λ_i+4C_0Λ_iM_i²/λ_i² ≤ (C_1+4C_0)2^{−i}.
As κ_i/λ_i=1/m_{i−1} and M_i/m_{i−1}=1/m_i, the first term is T_{jl}/m_i, T=T^{(M_i)}. So Y^{(i)}=G_i+(an operator of Hilbert–Schmidt norm ≤ C2^{−i}), where
 (G_if)(ω')=Σ_lT_{ω'_i,l}·E[f | ω_1=ω'_1,…,ω_{i−1}=ω'_{i−1},ω_i=l].
Let E_i be the conditional expectation on functions of ω_1,…,ω_i, D_i=E_i−E_{i−1}. On functions of (ω_1,…,ω_i), viewed as functions of (ω_1,…,ω_{i−1}) with values in ℂ^{M_i}, G_i acts as T and E_{i−1} as Q=M_i^{−1}𝟏𝟏^⊤; G_i=E_iG_iE_i. By (4.0), ‖TQ‖=M_i^{−1/2}‖T𝟏‖ ≤ 2^{−i}, ‖QT‖=M_i^{−1/2}‖T^⊤𝟏‖ ≤ 2^{−i}. Hence
G_i=D_iG_iD_i+G_iE_{i−1}+E_{i−1}G_iD_i differs from D_iG_iD_i by at most 2·2^{−i} in norm. The D_i are mutually orthogonal projections and ‖D_iG_iD_i‖ ≤ C_T, so ΣD_iG_iD_i converges strongly, with norm ≤ C_T. Thus Y_n and X_n converge strongly. The kernel of X_nU−UX_n is 𝒦χ·(z(ω)−z(ω'))=𝐤χ, which converges to 𝐤 in L²(P⊗P). Finally
𝐤(ω',ω)=𝐜(ω)·1+1·(−𝐜−𝐛𝐚)(ω')+𝐛(ω')𝐚(ω). ∎

## 5. The averages; proof of Theorem 1

**The formula.** Let F_N(t)=Σ_{|m|<N}(1−|m|/N)e^{𝗂mt}=N^{−1}(sin(Nt/2)/sin(t/2))²; 0 ≤ F_N ≤ N, |F_N'| ≤ N². Put
 D_N=(1/N)[Σ_{n=0}^{N−1}U^{−n}XU^n−Σ_{n=1}^NU^nXU^{−n}].
*D_N is the integral operator with kernel \bar z(ω)F_N(x(ω)−x(ω'))𝐤(ω',ω).* For X_n in place of X (with 𝐤χ): U^{−m}X_nU^m has the kernel w^m𝒦χ, w=z(ω)/z(ω')=e^{𝗂t}, and 𝒦=𝐤/(z(ω')(w−1)). Now Σ_{m=0}^{N−1}w^m−Σ_{m=1}^Nw^{−m}=(w^N−1)(1−w^{−N})/(w−1)=−4sin²(Nt/2)/(w−1) and (w−1)²=−4w sin²(t/2), so
the kernel is N^{−1}(sin(Nt/2)/sin(t/2))²𝐤χ/(z(ω')w). Let n → ∞ (strong convergence on the left, L²(P⊗P) convergence of the kernels). Consequently
 (D_Nz,1)=E_N:=∫∫F_N(x(ω)−x(ω'))𝐤(ω',ω)dP(ω)dP(ω'). (5.1)
The Cesàro mean in the conjecture is C_N=(1/N)Σ_{n=1}^N(U^nXU^{−n}−U^{−n}XU^n)=−D_N+(1/N)(X−U^{−N}XU^N), so ‖C_N+D_N‖ ≤ 2‖X‖/N.

**Claim: E_{N_i} → e_0=64/(15π).** Let N=N_i, C=C_0+C_1, and split (5.1) according to the place i' of the first difference.
* i'>i. The set has measure m_i ≤ 1; there |𝐤| ≤ C_0κ_{i'}+C_1σ_{i'} ≤ Cσ_i (κ_{i'} ≤ κ_{i'}^{1/2} ≤ σ_i), F_N ≤ N. Contribution ≤ CN_iσ_i ≤ C2^{−i} by (4.3).
* i'<i. By (4.5) λ_{i'}/M_{i'} ≤ |t| ≤ ½, so F_N(t) ≤ π²/(Nt²) ≤ π²(M_{i'}/λ_{i'})²/N_i, and |𝐤| ≤ C. Contribution ≤ Cπ²2^{−i} by (4.4).
* i'=i. Replace 𝐤 by κ_ik(y_j,y_l) (error ≤ N_iC_1σ_i ≤ C_12^{−i}) and t by λ_i(s_l−s_j) (error ≤ C_0N_i²·4Λ_i ≤ 4C_02^{−i}). What remains is
 m_{i−1}M_i^{−2}Σ_{j,l}F_{N_i}(λ_i(s_l−s_j))κ_ik(y_j,y_l)=M_i^{−2}Σ_{j,l}λ_iF_{N_i}(λ_i(s_l−s_j))k(y_j,y_l)
 (m_{i−1}κ_i=λ_i; the diagonal terms vanish). With R=N_iλ_i and v=s_l−s_j: λ_iF_{N_i}(λ_iv)=K_R(v)·[(λ_iv/2)/sin(λ_iv/2)]²=K_R(v)(1+O(λ_i²)). Since M_i^{1/2} ≤ R ≤ M_i^{1/2}+1, Lemma 2(c) shows that this tends to e_0. ∎

So (C_{N_i}z,1) → −64/(15π)≠0.

**The rank is exactly 3.** By the formula at the end of the proof of Lemma 3 this means that {1,𝐚,𝐜} and {1,𝐛,𝐝}, 𝐝=𝐜+𝐛𝐚, are linearly independent in L²(P). (That rank K ≤ 2 is impossible also follows from Theorem 1 of Bessonov, arXiv:1106.5203.) Let α𝐜+β+γ𝐚=0 a.e., hence everywhere, since these functions are continuous on Ω. For ω,ω' with first difference at i,
𝐚(ω)−𝐚(ω')=κ_i^{1/2}(a_i(ω)−a_i(ω'))+O(σ_i) and 𝐜(ω)−𝐜(ω')=−κ_i^{1/2}𝐛_i^−(a_i(ω)−a_i(ω'))+O(κ_i+σ_i). By (4.2), σ_i ≤ 2^{−i}λ_i/M_i ≤ κ_i (as λ_i ≤ κ_i), and for given ω_1,…,ω_{i−1} one can choose ω_i,ω'_i with |a_i(ω)−a_i(ω')| ≥ 3. Dividing by κ_i^{1/2} we get
sup_ω|γ−α𝐛_i^−(ω)| → 0, so α𝐛=γ is constant. 𝐛 is not constant (its first term has oscillation ≥ 3κ_1^{1/2}=3/4, the rest is bounded by 6σ_1 ≤ 3λ_1/M_1 ≤ 3/64), and neither is 𝐚. So α=γ=0 and β=0. In the same way 𝐝(ω)−𝐝(ω')=κ_i^{1/2}𝐚_i^−(b_i(ω)−b_i(ω'))+O(κ_i+σ_i), 𝐚_i^−=Σ_{i'<i}κ_{i'}^{1/2}a_{i'}, and
α𝐝+β+γ𝐛=0 gives α𝐚=−γ, α=β=γ=0. This proves Theorem 1. ∎

**Corollary.** (i) The conjecture fails for commutators in S_1 and in S_2. (ii) The commutator K of Theorem 1 is not a finite sum of commutators K_ν=X_νU−UX_ν, X_ν bounded, with kernels satisfying γ_ν(ω)k_ν(ω',ω)=−γ_ν(ω')k_ν(ω,ω'), γ_ν≠0 a.e. (property (3) of arXiv:1504.03820): by part 1) of the theorem there, for such K_ν the
averaged differences tend to 0, and this property is additive and depends on the commutator only. This answers in the negative the question of arXiv:1504.03820 whether such commutators span all commutators of class S_2 (or S_1, or of finite rank). (iii) Abel means fail too: for bounded sequences Abel convergence to 0 implies Cesàro convergence to 0 (Hardy–Littlewood).

*Remark 5.1.* If one adds to (4.1)–(4.4) the requirement N'_i(λ_{i+1}+σ_i) ≤ 2^{−i}, N'_i=⌈2^iΣ_{i'≤i}(M_{i'}/λ_{i'})²⌉ (again a smallness condition on λ_{i+1},λ_{i+2},…), then E_{N'_i} → 0: the pairs with first difference ≤ i contribute ≤ Cπ²Σ_{i'≤i}(M_{i'}/λ_{i'})²/N'_i ≤ Cπ²2^{−i}, the others ≤ N'_i·Cσ_i ≤ C2^{−i}. So
the Cesàro means of (((U^nXU^{−n}−U^{−n}XU^n)z,1)) have the two limit points −64/(15π) and 0, and at least one of the two averaged wave operators does not exist.

*Remark 5.2 (where rank two fails to give this).* In rank two the kernel is, up to multipliers, c(ω)−c(ω'), whose mean over symmetric near-diagonal sets is 0. In (3.1) the mean comes from ½(p−q)²; the other terms are forced by the vanishing of the row and column sums.

## 6. A one-sided example (rank at most 4)

For bounded X put A_N^+=(1/N)Σ_{n=0}^{N−1}U^{−n}XU^n (future), A_N^−=(1/N)Σ_{n=1}^NU^nXU^{−n} (past).

**Theorem 2.** There are a singular continuous probability measure μ on 𝕋 and a bounded operator X on L²(μ) with rank(XU−UX) ≤ 4 such that A_N^+ → 0 in the weak operator topology, while (A_N^−z,1) has the limit points −2π and 0. So the averaged wave operator of the future exists and that of the past does not.

(With CXC, Cf=\bar f, in place of X the roles are interchanged, since CUC=U^{−1}. The averages of the difference do not tend to 0, so Theorem 2 refutes the conjecture independently of Lemma 2.)

**One scale.** For M ≥ 16 let θ=M^{−1/2}, ϑ=M^{−1/4}, c_n=e^{𝗂θn}−e^{𝗂ϑn}, T_{jl}=c_{l−j}/(l−j) for j≠l, T_{jj}=0 (1 ≤ j,l ≤ M), and
 b(φ)=Σ_{0<|n|<M}(1−|n|/M)n^{−1}c_ne^{𝗂nφ}=M^{−1}Σ_{j,l}T_{jl}e^{𝗂(l−j)φ}. (6.1)

**Lemma 4.** There is an absolute constant C_* such that: (a) ‖T‖ ≤ 2π. (b) M^{−1/2}(‖T𝟏‖+‖T^⊤𝟏‖) ≤ C_*M^{−1/4}. (c) Let 0<τ ≤ 1/M, N∈ℕ. Then
 (c1) N^{−1}Σ_{R=1}^N|b(Rτ)| ≤ C_*M^{−1/4} for every N;
 (c2) N^{−1}Σ_{R=0}^{N−1}|b(−Rτ)| ≤ C_*M^{−1/4} if Nτ ≤ θ/2 or Nτ ≥ 1;
 (c3) |N^{−1}Σ_{R=0}^{N−1}b(−Rτ)+2π𝗂| ≤ C_*M^{−1/4} if N=⌈ϑ/τ⌉.
*Proof.* Let s be 2π-periodic, s(x)=π−x on (0,2π), s(0)=0; then Σ_{n≠0}e^{𝗂nx}/n=𝗂s(x). (a) T is a compression of the Laurent matrix with symbol Σ_{n≠0}(c_n/n)e^{𝗂nφ}=𝗂[s(θ+φ)−s(ϑ+φ)].
(b) Σ_{n≠0}c_n/n=𝗂(ϑ−θ). For 0<x ≤ 1, |Σ_{n≥α}e^{𝗂xn}/n| ≤ Ch(xα), h(y)=1/y for y ≥ 1, h(y)=1+log(1/y) for y<1 (Abel summation for n ≥ 1/x, absolute values for n<1/x). In (T𝟏)(j)=Σ_{n≠0,1−j≤n≤M−j}c_n/n only terms with |n| ≥ α_j=min(j,M+1−j) are missing, so |(T𝟏)(j)| ≤ ϑ+Ch(θα_j), and
M^{−1}‖T𝟏‖² ≤ 2ϑ²+CM^{−1}Σ_{α≥1}h(θα)² ≤ 2ϑ²+C/(Mθ) ≤ CM^{−1/2}. (T^⊤𝟏)(j)=Σ_{n≠0,j−M≤n≤j−1}c_n/n is estimated in the same way.
(c) By (6.1), b(φ)=𝗂[s_M(θ+φ)−s_M(ϑ+φ)] with the Fejér means s_M of s. As s has slope −1 and one jump, at 0, per period, |s_M(x)−s(x)| ≤ C(M^{−1}log M+q(x)), q(x)=min(1,1/(M dist(x,2πℤ))). Let E=∪_{m∈ℤ}(2πm−ϑ,2πm−θ). Except at the end points of these intervals, s(θ+φ)−s(ϑ+φ)=(ϑ−θ)−2πχ_E(φ). So for all φ
 b(φ)=𝗂(ϑ−θ)−2π𝗂χ_E(φ)+r(φ), |r(φ)| ≤ C(M^{−1}log M+q(θ+φ)+q(ϑ+φ)). (6.2)
*Long averages.* Let Nτ ≥ 1 and let I be an arc of length δ. Among 0 ≤ R ≤ N at most (Nτ/2π+2)(δ/τ+1) of the points ±Rτ mod 2π lie in I (at most Nτ/2π+2 passages, at most δ/τ+1 points in each); that is a proportion ≤ C(δ+τ). So χ_E has mean ≤ C(ϑ+τ), and q(x±Rτ) has mean ≤ CΣ_{k:2^k≤4M}2^{−k}(2^k/M+τ) ≤ C(M^{−1}log M+τ). As τ ≤ 1/M, |b| has
mean ≤ CM^{−1/4}, for both signs. This is (c2) for Nτ ≥ 1 and (c1) for Nτ ≥ π. *(c1) for Nτ<π.* Then θ+Rτ, ϑ+Rτ∈[θ,π+1] and Rτ∉E, so by (6.2) |b(Rτ)| ≤ ϑ+C(M^{−1}log M+1/(Mθ)) for each R. *(c2) for Nτ ≤ θ/2.* Then θ−Rτ, ϑ−Rτ∈[θ/2,1], −Rτ∉E, and the same estimate holds.
*(c3).* For 0 ≤ R<N we have Rτ<ϑ, so −Rτ∈E if and only if Rτ>θ; the proportion of these R is 1−θ/ϑ+O(1/N), and θ/ϑ=M^{−1/4}, 1/N ≤ τ/ϑ ≤ M^{−3/4}. At most 2δ/τ+1 values of R satisfy |x−Rτ| ≤ δ, so q(θ−Rτ)+q(ϑ−Rτ) has mean ≤ (C/N)Σ_{k:2^k≤4M}2^{−k}(2^k/(Mτ)+1) ≤ C(log M)/(Mϑ). Now use (6.2). ∎

**The construction.** As in Section 4, with the following changes. M_i ≥ 2^{i+4} and C_*M_i^{−1/4} ≤ 2^{−i}; θ_i, ϑ_i, c^{(i)}_n, T^{(M_i)}, b_i are the objects above for M=M_i; s^{(i)}_j=(j−(M_i+1)/2)/M_i∈(−½,½), with gaps 1/M_i; τ_i=λ_i/M_i, N_i=⌈ϑ_i/τ_i⌉ ≤ N'_i:=⌈1/τ_i⌉. The numbers λ_1=1/16, λ_2,… satisfy (4.2) and
 8Λ_i ≤ τ_i, Λ_i ≤ 2^{−i}m_i, σ_i ≤ ¼, N'_iΛ_i ≤ 2^{−i}, N'_iτ_{i'} ≤ θ_{i'}/2 for i'>i, (6.3)
again smallness conditions on the later λ's only. (4.5) holds with |t| ≥ ½τ_i. Let f_i(ω)=e^{𝗂θ_iω_i}, g_i(ω)=e^{𝗂ϑ_iω_i}, 𝐟=Σ_iκ_i^{1/2}f_i, 𝐟_i^−=Σ_{i'<i}κ_{i'}^{1/2}f_{i'}, the same for 𝐠, and
 𝐩=−Σ_iκ_i^{1/2}(f_i\bar{𝐟_i^−}−g_i\bar{𝐠_i^−}), 𝐤(ω',ω)=𝐟(ω)\bar{𝐟(ω')}−𝐠(ω)\bar{𝐠(ω')}+𝐩(ω)+\bar{𝐩(ω')}.
K has rank ≤ 4. *If ω,ω' first differ at the place i, ω_i=l, ω'_i=j, then 𝐤(ω',ω)=κ_ic^{(i)}_{l−j}+O(σ_i).* Indeed, let 𝐩_i^− be the sum of the terms of 𝐩 with index <i; 𝐟_i^−, 𝐠_i^−, 𝐩_i^− agree at ω and ω'. Up to O(σ_i),
𝐟(ω)\bar{𝐟(ω')}=|𝐟_i^−|²+κ_i^{1/2}(f_i(ω)\bar{𝐟_i^−}+𝐟_i^−\bar{f_i(ω')})+κ_if_i(ω)\bar{f_i(ω')}, 𝐩(ω)=𝐩_i^−−κ_i^{1/2}(f_i(ω)\bar{𝐟_i^−}−g_i(ω)\bar{𝐠_i^−}). Adding up, the terms with κ_i^{1/2} cancel and there remains |𝐟_i^−|²−|𝐠_i^−|²+2Re 𝐩_i^−+κ_ic^{(i)}_{l−j}. Since |f_{i'}|=|g_{i'}|=1,
|𝐟_i^−|²−|𝐠_i^−|²=Σ_{i'<i}2κ_{i'}^{1/2}Re(f_{i'}\bar{𝐟_{i'}^−}−g_{i'}\bar{𝐠_{i'}^−})=−2Re 𝐩_i^−, which proves the claim. As κ_ic_{l−j}/(λ_i(s_l−s_j))=T_{jl}/m_i, Lemma 3 holds with the same proof (T is now complex; ‖QT‖=M_i^{−1/2}‖T^*𝟏‖ and T^*𝟏=\bar{T^⊤𝟏}). From that proof we keep:
 X=\bar z(−𝗂Y+B), Y=Σ_iG_i+E, B and E Hilbert–Schmidt, G_i acts as T^{(M_i)} on the i-th digit after averaging over the later digits. (6.4)

**The averages.** Let φ,ψ be functions of the first m digits. By (6.4), (U^{−n}XU^nzφ,ψ)=(\bar z(−𝗂Y+B)z^{n+1}φ,z^nψ)=Θ_{n+1}, Θ_R:=((−𝗂Y+B)z^Rφ,z^Rψ), for all n∈ℤ. So
 (A_N^+zφ,ψ)=N^{−1}Σ_{R=1}^NΘ_R, (A_N^−zφ,ψ)=N^{−1}Σ_{R=0}^{N−1}Θ_{−R}. (6.5)
Let m' ≥ m. The operator L=−𝗂(Σ_{i≤m'}G_i+E)+B is compact (G_i has finite rank), and μ has no atoms; so N^{−1}Σ_{|R|≤N}|(Lz^Rφ,z^Rψ)| → 0 by Wiener's theorem (for L=(·,u)v use the Cauchy–Schwarz inequality and the continuous measures φ\bar uμ, ψ\bar vμ; then approximate). For i>m', by independence of the digits,
 (G_iz^Rφ,z^Rψ)=(φ,ψ)|η_i(R)|²b_i(Rτ_i), η_i(R)=∫exp(𝗂RΣ_{i'>i}λ_{i'}s^{(i')}_{ω_{i'}})dP: (6.6)
averaging z^Rφ over the later digits gives the factor η_i(R), the inner product with z^Rψ gives \bar{η_i(R)}, the phases of the digits before i cancel, and the i-th digit contributes M_i^{−1}Σ_{j,l}T_{jl}e^{𝗂Rλ_i(l−j)/M_i}=b_i(Rτ_i). Hence Θ_R=(Lz^Rφ,z^Rψ)−𝗂(φ,ψ)Σ_{i>m'}|η_i(R)|²b_i(Rτ_i).

*Future.* By (c1) and the choice of M_i, N^{−1}Σ_{R=1}^NΣ_{i>m'}|b_i(Rτ_i)| ≤ Σ_{i>m'}2^{−i}=2^{−m'} for every N. So limsup_N|(A_N^+zφ,ψ)| ≤ 2^{−m'}|(φ,ψ)|; let m' → ∞. The functions zφ and ψ of this kind are dense and ‖A_N^+‖ ≤ ‖X‖, so A_N^+ → 0 weakly.

*Past.* Let φ=ψ=1, i>m', N=N_i. For i'>i, Nτ_{i'} ≤ θ_{i'}/2 by (6.3); for m'<i'<i, Nτ_{i'} ≥ ϑ_iτ_{i−1}/τ_i=ϑ_iM_iτ_{i−1}/λ_i ≥ 8M_i^{3/4} ≥ 1, as λ_i ≤ Λ_{i−1} ≤ τ_{i−1}/8. In both cases (c2) gives N^{−1}Σ_{R=0}^{N−1}|b_{i'}(−Rτ_{i'})| ≤ 2^{−i'}. For i'=i, |1−|η_i(R)|²| ≤ 2RΛ_i ≤ 2·2^{−i} for 0 ≤ R<N, and |b_i| ≤ 2π, so by (c3) the i-th term of
(A_N^−z,1) is −𝗂(−2π𝗂)+O(2^{−i})=−2π+O(2^{−i}). Together limsup_i|(A^−_{N_i}z,1)+2π| ≤ 2^{−m'} for every m', i.e. (A^−_{N_i}z,1) → −2π. For N=N'_i the same argument, now with Nτ_{i'} ≥ 1 for all i' ≤ i and Nτ_{i'} ≤ θ_{i'}/2 for i'>i, gives (A^−_{N'_i}z,1) → 0. This proves Theorem 2. ∎

## 7. Rank one (known in substance; short proof for arbitrary multiplicity)

**Proposition 7.** Let U_1,U_2 be unitary operators on separable Hilbert spaces H_1,H_2 with spectral measures E_1,E_2, at least one of them singular, and let Z:H_1→H_2 be bounded with ZU_1−U_2Z=(·,a)b. Then:
(i) the scalar measures μ_a=(E_1(·)a,a), ν_b=(E_2(·)b,b) are mutually singular, and μ_a(I)ν_b(I) ≤ ‖Z‖²|I|² for all arcs I;
(ii) let A be a Borel set with μ_a(𝕋∖A)=0=ν_b(A), T=E_2(𝕋∖A)ZE_1(A), Z_0=Z−T. Then Z_0U_1=U_2Z_0, TU_1−U_2T=(·,a)b;
(iii) (1/N)Σ_{n=M+1}^{M+N}U_2^{−n}ZU_1^n → Z_0 in the weak operator topology, uniformly in M∈ℤ. In particular the past and the future averaged wave operators exist and equal Z_0.
So with respect to H_ν=E_ν(A)H_ν⊕E_ν(𝕋∖A)H_ν the operator Z is block triangular, with exact intertwiners on the diagonal and in the corner a two-weight Cauchy transform: for f∈L²(μ_a), g∈L²(ν_b) with disjoint closed supports (Tf(U_1)a,g(U_2)b)=∫∫f(z)\bar{g(ξ)}(z−ξ)^{−1}dμ_a(z)dν_b(ξ).
*Proof.* (i) Let I have centre z_I. E_2(I)(ZU_1−U_2Z)E_1(I)=E_2(I)Z(U_1−z_I)E_1(I)−E_2(I)(U_2−z_I)ZE_1(I) has norm ≤ ‖Z‖|I|; the left side is (·,E_1(I)a)E_2(I)b, of norm (μ_a(I)ν_b(I))^{1/2}. The infimum σ=μ_a∧ν_b satisfies σ(I) ≤ (μ_a(I)ν_b(I))^{1/2} ≤ ‖Z‖|I|, so σ is absolutely continuous; it is also singular, so σ=0. (ii) E_2(𝕋∖A) and E_1(A) commute with U_2, U_1,
and E_1(A)a=a, E_2(𝕋∖A)b=b; so TU_1−U_2T=(·,a)b. (iii) For Z_0 the average is Z_0. Suppose |(A_kf,g)| ≥ η>0 for averages A_k=(1/N_k)Σ_{n=M_k+1}^{M_k+N_k}U_2^{−n}TU_1^n, N_k → ∞. A subsequence converges weakly to some Y with |(Yf,g)| ≥ η. As ‖U_2^{−1}A_kU_1−A_k‖ ≤ 2‖T‖/N_k, YU_1=U_2Y, so YE_1(A)=E_2(A)Y; and Y=E_2(𝕋∖A)YE_1(A), since all A_k have this property.
Hence Y=E_2(𝕋∖A)E_2(A)Y=0, a contradiction. The kernel formula follows from ((TU_1−U_2T)f(U_1)a,g(U_2)b)=∫f dμ_a∫\bar g dν_b, applied to z^mf and \bar ξ^ng and summed with the coefficients of an absolutely convergent double Fourier series Σc_{mn}z^mξ^n that equals (z−ξ)^{−1} near supp f×supp g. ∎

## 8. How this bears on N013, and what stays open

For K=ZU_1−U_2Z and singular U_1,U_2 the answer to "what can be said about Z?" by rank is now:

| rank K | averaged wave operators W_± | W_+ − W_− (averages) |
|---|---|---|
| 1 | exist, W_+=W_−; Z = exact intertwiner + two-weight Cauchy transform (Kapustin 2005; Prop. 7) | 0 |
| 2 | may fail to exist, for every U with a singular continuous part (Kapustin 2012) | tends to 0 (Bessonov 2012) |
| ≥ 3 | may fail to exist; for every r ≥ 4 there are examples of rank r in which one of them exists and the other does not (Theorem 2 and direct sums as in Section 2) | need not tend to 0 (Theorem 1) |

So the "singular" substitute for scattering theory exists exactly up to rank one, and the last trace of it, the asymptotic equality of past and future averages, exactly up to rank two.
*Open:* whether for *every* unitary operator with a singular continuous part there is a rank-three commutator as in Theorem 1 (the mechanism used here needs many children per generation of the Cantor-type support); whether both averaged wave operators can exist and be different; whether one-sided existence is possible in rank three; the version without averages for Rajchman measures; which pairs (a,b) in Prop. 7 occur (the two-weight problem, characterized by Lacey, Sawyer, Shen, Uriarte-Tuero, Lacey, Hytönen).

## 9. Literature

*Read (full text):* R. Bessonov, V. Kapustin, arXiv:1504.03820v1 (the conjecture, "the question is open for rank three and higher", property (3), the theorem). *Read (abstract, introduction, main statements):* V. V. Kapustin, St. Petersburg Math. J. 16 (2005), 691–702 (main theorem); Kapustin, Funct. Anal. Appl. 46 (2012) (introduction, main theorem);
R. Bessonov, arXiv:1106.5203 (Theorem 1); Kapustin, St. Petersburg Math. J. 24 (2013) (§ on averages). *Not accessible today:* Kapustin, J. Math. Sci. 172 (2011), 207–214, quoted in arXiv:1504.03820 as the source of the conjecture (Conjecture 1.2).
*Searched (14:40–15:20 PT):* web searches (English and Russian) on averaged wave operators on the singular spectrum, on the conjecture and on counterexamples; arXiv listing queries (averaged wave operators; wave operators + singular spectrum; singular unitary + commutator; authors Kapustin, Bessonov); OpenAlex lists of works citing Kapustin 2005, 2012, 2013 and Bessonov–Kapustin 2015 (the last has no citing work recorded; nothing after 2015 on the conjecture).

| Claim | Verdict |
|---|---|
| Theorems 1 and 2, Corollary, Lemmas 2 and 4 | NEW AS FAR AS WE CAN TELL |
| Proposition 7 | KNOWN in substance: Kapustin 2005 (multiplicity one: representation as multiplication plus Cauchy transform, mutual singularity), Kapustin 2010–2013 (averages); that the A_2 condition forces mutual singularity is classical (cf. Liaw–Treil 2009) |
| failure of averages in rank two; difference → 0 in rank ≤ 2 | KNOWN: Kapustin 2012, Bessonov 2012 |

The sheet's sentence "none was found that addresses it" has to be corrected in any case.

## 10. Steps an auditor should attack hardest

1. Lemma 2(b), Step 2: the identities L_1=L_2=0, in particular the sign conventions for T^⊤𝟏 and the use of the *input* variable l in T_{jl} (kernel k(y_j,y_l), output j). Step 3: the edges.
2. (4.6): the cancellation of the terms with 𝐛_i^−, which is the reason for the unusual definition of 𝐜.
3. Lemma 3: G_i acts as T on the i-th digit; strong convergence; the commutator of the limit.
4. The formula for the kernel of D_N, and that F_N ≥ 0 is not needed but F_N ≤ N, |F_N'| ≤ N² are.
5. The order of the choices: first all M_i, then the λ_i one after the other; N_i depends on λ_i, M_i only.
6. Theorem 2: (6.6), the uniformity in N of (c1) (this is where the one-sidedness enters: for R>0 the points θ+Rτ, ϑ+Rτ do not cross 0), and the cancellation of |𝐟_i^−|²−|𝐠_i^−|² with 2Re 𝐩_i^−. Theorem 2 shares Lemma 3 with Theorem 1 but not Lemma 2.

`code_A/check_algebra.py`: exact check of the algebra in Lemma 2. `code_A/check_pattern.py`: ‖T^{(M)}‖=3.22, 3.45, 3.476, 3.478, 3.478 for M=20, 60, 200, 600, 1800; M^{−1/2}‖T𝟏‖=0.30, 0.12, 0.041, 0.016, 0.006; near-diagonal mean 0.72, 0.98, 1.15, 1.24, 1.29 (limit 1.358). `code_A/check_multiscale.py`: two and three levels: ‖X‖=3.41 → 3.43 (M_i=40), 3.01 → 3.11 (M_i=12); K has exactly three
non-zero singular values; E_N has the same pulse at every level and is ≈0 at the gap scales; the kernel formula for D_N agrees with the definition; the Cesàro mean of the conjecture, summed directly from its definition for one level (M_1=40, N_1=64), is −0.914, against −E_{N_1}=−0.903 (the difference is allowed to be 2‖X‖/N_1=0.107). `code_A/check_second_example.py`: Lemma 4(c) for M=4096 (past mean −5.35𝗂 at N=⌈ϑ/τ⌉, against −2π𝗂(1−θ/ϑ)=−5.50𝗂; future means ≤ 0.11 up to Nτ=3), and two levels of Theorem 2 (M_i=60, 40): four non-zero singular values of K, past pulses −3.9 on both levels, future values between 0 and 0.75 (≈ ϑ−θ=0.5). The floating point scripts are evidence only.

## 11. Other targets considered (one line each)

N012: a precise version (viscosity solutions of the "interpreted" Bellman equation) is within reach but close to standard theory of the concave envelope. N021, N019: the first is covered by a recorded claim, the second has no agreed notion of bump. N026: exact equality of two constants, no mechanism. N027: a supersolution of sharp size exists
abstractly by the known Q log Q bound; an explicit one was not in reach. N016, N028: methodological. N010: research level. N029, N033, N034: what is left is about constants or exact values.

## 12. Proposed sheet text

Literature status: "PARTIALLY SOLVED". In "Previous results" replace the item "Why UNCLEAR" by:

```latex
\item \emph{Rank one.} Kapustin \cite{Ka05} proved that a bounded $X:L^2(\mu)\to L^2(\nu)$ whose commutator with multiplication by $z$ has rank one is the sum of a multiplication operator
and a Cauchy transform in the sense of angular boundary values; the averages of $U_2^{n}XU_1^{-n}$ converge weakly in this case (see \cite{Ka12}).
\item \emph{Rank two.} For every unitary operator with a nontrivial singular continuous part there are rank-two perturbations for which the averages do not converge \cite{Ka12}. For singular $U_1,U_2$ and
$\operatorname{rank}(XU_1-U_2X)\le2$ the Ces\`aro means of $U_2^nXU_1^{-n}-U_2^{-n}XU_1^n$ tend weakly to $0$ (Bessonov \cite{Be12}).
\item \emph{Conjecture} (Kapustin; \cite{BK15}, where it is called open for rank three and higher): the last statement holds for every finite rank.
```

"Our progress" (adjust the label after the audit):

```latex
\section{Our progress}
claimed, audit pending

\begin{quote}
\textbf{Answer.} The conjecture of Kapustin is false for every rank $r\ge3$. There are a singular continuous probability measure $\mu$ on $\mathbb T$ and a bounded operator $X$ on $L^2(\mu)$ such that, with $U$ the multiplication by $z$,
$\operatorname{rank}(XU-UX)=3$ and
\[
\frac1{N_i}\sum_{n=1}^{N_i}\bigl((U^nXU^{-n}-U^{-n}XU^n)z,1\bigr)\longrightarrow-\frac{64}{15\pi}\qquad\text{for some }N_i\to\infty .
\]
Hence, for $U_1,U_2$ singular and $K=XU_1-U_2X$ of finite rank, the averaged wave operators exist in general only for $\operatorname{rank}K\le1$, and their past and future averages agree asymptotically in general only for $\operatorname{rank}K\le2$.
The statement fails as well for $K\in\mathfrak S_1$ and $K\in\mathfrak S_2$.
Moreover, there is such an $X$ with $\operatorname{rank}(XU-UX)\le4$ for which $\frac1N\sum_{n=0}^{N-1}U^{-n}XU^n$ converges weakly (to $0$) while $\frac1N\sum_{n=1}^{N}U^nXU^{-n}$ does not converge: one of the two averaged wave
operators can exist without the other.
\end{quote}
Mechanism: the difference of the averages up to $N$ has the kernel $\bar zF_N(x-x')k$, where $F_N$ is the Fej\'er kernel and $k$ the kernel of $K$, which vanishes on the diagonal. In rank three
$k(\omega',\omega)=c(\omega)-c(\omega')+b(\omega')(a(\omega)-a(\omega'))$ can have a non-zero mean near the diagonal. On one scale put $M$ points $s_j$ on $[-2,2]$ according to the semicircle law, $y_j=(-1)^js_j$, and $a=y^2+y$, $b=y^2-y$,
$c=-\frac12y^4-y^3+\frac12y^2+2y$; then the matrices $k(y_j,y_l)/(M(s_l-s_j))$ are bounded, their normalized row and column sums tend to $0$, and the near-diagonal mean tends to $64/(15\pi)$. These patterns are placed on a very sparse sequence of scales of a Cantor-type measure; the operator is then a
sum of almost orthogonal pieces. The rank-four example uses instead the Toeplitz pattern $(e^{i\theta(l-j)}-e^{i\vartheta(l-j)})/(l-j)$ with $0<\theta\ll\vartheta\ll1$, whose frequencies have one sign. New as far as we can tell. \emph{Open:} whether every unitary operator with a singular continuous part admits such an $X$; whether both averaged wave operators can exist and differ.

% bibliography entries to add
\bibitem{Ka05} V.~V. Kapustin, \emph{Boundary values of Cauchy-type integrals}, Algebra i Analiz \textbf{16} (2004), no.~4, 114--131; English transl.\ St.\ Petersburg Math.\ J. \textbf{16} (2005), 691--702; DOI 10.1090/S1061-0022-05-00873-3.
\bibitem{Ka12} V.~V. Kapustin, \emph{Averaged wave operators on singular spectrum}, Funktsional.\ Anal.\ i Prilozhen.\ \textbf{46} (2012), no.~2, 24--36; English transl.\ Funct.\ Anal.\ Appl.\ \textbf{46} (2012), 100--109; DOI 10.1007/s10688-012-0016-2.
\bibitem{Be12} R.~V. Bessonov, \emph{The past and future wave operators on the singular spectrum}, J. Math.\ Sci.\ \textbf{182} (2012), no.~5, 587--594; DOI 10.1007/s10958-012-0763-x; arXiv:1106.5203.
\bibitem{BK15} R.~Bessonov and V.~Kapustin, \emph{Averaged wave operators and complex-symmetric operators}, Complex Anal.\ Oper.\ Theory \textbf{10} (2016), no.~6, 1213--1226; DOI 10.1007/s11785-015-0496-1; arXiv:1504.03820.
```
