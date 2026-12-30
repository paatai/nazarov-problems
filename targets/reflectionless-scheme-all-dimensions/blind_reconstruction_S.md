Curated by Paata Ivanisvili

# Blind reconstruction N051: flat balls in reflectionless measures (Claim 1) and the bilateral weak geometric lemma (Claim 2)

Started: 29 December 2026, 20:44 PT. Level 1. Input: only `blind_inputs/n051_blind_statements.md` (md5 7e51a2a6bd9b346c8231037b73dcc874), `briefs/CHECK_BRIEF.md`, `briefs/OWN_VM_RULES.md`. No other file on this target was opened.

## Status table

| claim | verdict | level | where |
|---|---|---|---|
| Claim 1 | PROVED (from facts (1), (2), (3)) | 1 | Section 1 |
| Claim 2 | PROVED (from facts (1)–(4), the allowed cell decomposition and the David–Semmes theorem) | 1 | Sections 2–5 |

Not requested, added because of the weight of Claim 2: independent proofs of the quoted facts (2), (3), (4) in the Appendix. Section 6 and the final statement say how the facts are used and what else is needed.

## 0. Conventions

ν_{a,r}(A)=r^{−n}ν(a+rA). Weak convergence means ∫f dν_j→∫f dν for f∈C_c(ℝ^d). For closed sets E_j,E⊂ℝ^d we write **E_j⇝E** if every limit point of a sequence x_j∈E_j lies in E, and every x∈E is the limit of a sequence x_j∈E_j. By fact (1), supp μ_j⇝supp μ for the subsequence there. For a measure ν, b_ν is formed with supp ν; b_ν depends only on supp ν. For an n-plane P, a ball B(x,r) and E=supp ν put S_E(P;x,r)=sup_{y∈E∩B(x,r)}dist(y,P)+sup_{p∈P∩B(x,r)}dist(p,E) (sup∅=0), so r b_ν(x,r)=inf_PS_E(P;x,r).

**Lemma 1.** (b1) If x,z∈supp ν and B(z,s)⊂B(x,r), then s b_ν(z,s)≤r b_ν(x,r). (b2) b_{ν_{a,r}}(x,s)=b_ν(a+rx,rs).
(b3) Let E_j=supp ν_j⇝E=supp ν, z_j∈E_j, z_j→z, 0<s<s'. Then z∈E and
 (i) s·limsup_jb_{ν_j}(z_j,s)≤s'·b_ν(z,s');
 (ii) if liminf_jb_{ν_j}(z_j,s')<1, then s·b_ν(z,s)≤s'·liminf_jb_{ν_j}(z_j,s').
*Proof.* (b1) Both suprema in S_E(P;·) increase with the ball. (b2) is clear.
(b3) First, dist(·,E_j)→dist(·,E) locally uniformly: fix p. If q∈E is nearest to p and q_j∈E_j, q_j→q, then limsup dist(p,E_j)≤|p−q|. If q_j∈E_j is nearest to p, then along a subsequence realising liminf dist(p,E_j) the points q_j (bounded) converge to some q∈E, so liminf dist(p,E_j)≥dist(p,E). The functions are 1-Lipschitz, so the convergence is locally uniform.
(i) Fix an n-plane P. Limit points of points y_j∈E_j∩B(z_j,s) lie in E∩{|y−z|≤s}⊂E∩B(z,s'), so limsup_jsup_{E_j∩B(z_j,s)}dist(·,P)≤sup_{E∩B(z,s')}dist(·,P). For large j, P∩B(z_j,s)⊂P∩B(z,s'), and dist(p,E_j)≤dist(p,E)+o(1) uniformly there. So limsup_jS_{E_j}(P;z_j,s)≤S_E(P;z,s'). Take the infimum over P.
(ii) Pass to a subsequence with b_{ν_j}(z_j,s')→β:=liminf<1 and choose P_j with S_{E_j}(P_j;z_j,s')≤s'b_{ν_j}(z_j,s')+1/j. For large j this is <s', so P_j meets B(z_j,s') (otherwise dist(z_j,P_j)≥s'). Hence after passing to a subsequence P_j→P (an n-plane), locally in the Hausdorff sense. Let y∈E∩B(z,s), p∈P∩B(z,s). There are y_j∈E_j, y_j→y and p_j∈P_j, p_j→p, and for large j both lie in B(z_j,s'). So dist(y,P)+dist(p,E)=lim(dist(y_j,P_j)+dist(p_j,E_j))≤liminf S_{E_j}(P_j;z_j,s')≤s'β. (If P∩B(z,s)=∅, use only y.) So S_E(P;z,s)≤s'β. ∎

## 1. Claim 1 — PROVED (level 1), from facts (1), (2), (3)

Suppose that for some ε>0 there is no λ. For each j≥5, λ=1/j fails; by the invariance in (1) and (b2) we may normalise x=0, r=1. So there are μ_j∈𝓡, 0∈supp μ_j, with
(1.1) b_{μ_j}(z,s)≥ε for all z∈supp μ_j∩B(0,½), s∈[1/j,¼].
By (1), along a subsequence μ_j→μ∈𝓡, 0∈supp μ. Let z∈supp μ∩B(0,½), 0<s'<s≤¼, and z_j∈supp μ_j with z_j→z. By (1.1) and (b3)(i), εs'≤s b_μ(z,s). Let s'↑s:
(1.2) b_μ(z,s)≥ε for all z∈supp μ∩B(0,½), 0<s≤¼.

For an integer m, n≤m≤d, let **H(m)** be the statement: there are ν∈𝓡 and a linear subspace X, dim X=m, with 0∈supp ν⊂X and b_ν(y,s)≥ε for all y∈supp ν and all s>0.

*Permanence.* Let ν∈𝓡, a∈supp ν, t_j→0 and let ν_{a,t_j}→ν' as in (1) (subsequence). Suppose b_ν(y,s)≥ε for all y∈supp ν∩B(a,ϱ₁), 0<s≤s₁, for some ϱ₁,s₁>0. Then b_{ν'}(y,s)≥ε for all y∈supp ν', s>0. Indeed, for y_j∈supp ν_{a,t_j}, y_j→y and s'<s we have b_{ν_{a,t_j}}(y_j,s')=b_ν(a+t_jy_j,t_js')≥ε for large j; now use (b3)(i) and s'↑s.

*H(d) holds:* apply this to μ, a=0, with (1.2); X=ℝ^d.

*H(m)⇒H(m−1) if n<m≤d.* Let ν,X be as in H(m).
(α) supp ν≠X. Otherwise, for 0<ρ<1, choose ≥c ρ^{−m} points y_i∈X∩B(0,1) with mutual distances ≥2ρ. The disjoint balls B(y_i,ρ)⊂B(0,2) have ν-mass ≥c₀ρ^n each, so c c₀ρ^{n−m}≤C₀2^n, which fails for small ρ.
(β) Take p∈X∖supp ν and z∈supp ν nearest to p; ϱ=|p−z|>0, e=(p−z)/ϱ∈X, B(p,ϱ)∩supp ν=∅. By fact (2), ∫_{B(z,ϱ)}|(y−z)·e||y−z|^{−n−1}dν(y)<∞.
(γ) Let t_j→0 and ν_{z,t_j}→ν'∈𝓡, 0∈supp ν' (fact (1), subsequence). For M<∞ and t_jM≤ϱ, scaling gives
∫_{B(0,M)}|y·e||y|^{−n−1}dν_{z,t_j}(y)=∫_{B(z,Mt_j)}|(y−z)·e||y−z|^{−n−1}dν(y)→0
(absolute continuity of the integral; ν({z})=0). So ∫f(y)|y·e||y|^{−n−1}dν'(y)=0 for all 0≤f∈C_c(ℝ^d∖{0}), hence supp ν'⊂e^⊥. As z∈X, supp ν_{z,t_j}⊂X and supp ν'⊂X. So supp ν'⊂X':=X∩e^⊥, and dim X'=m−1 because 0≠e∈X. By permanence b_{ν'}≥ε at all points and scales. This is H(m−1).

*Conclusion.* We arrive at H(n): ν∈𝓡, supp ν⊂X, dim X=n. By fact (3), ν=cℋ^n|_L with an n-plane L; so supp ν=L and b_ν(0,1)=0 (take P=L), which contradicts b_ν(0,1)≥ε. ∎

## 2. Claim 2: almost reflectionless balls and their limits

In Sections 2–4 "AD" means n-AD-regular with the given constants c₀,C₀; C denotes constants depending only on d,n,c₀,C₀.

**Elementary facts.** Let μ be AD, E=supp μ. Then
(2.1) μ(B(x,r))≤C₂r^n for all x∈ℝ^d, r>0, C₂=C₂(d,n,C₀).
(For x∈E, r<D_E this is the hypothesis. If D_E<∞, E is covered by C(d) balls of radius D_E/2 centred on E, so μ(E)≤C D_E^n. If x∉E and B(x,r) meets E in x', use B(x,r)⊂B(x',2r).) Summing over dyadic shells,
(2.2) ∫_{|x−y|<t}|x−y|^{1−n}dμ(y)≤Ct, ∫_{|x−y|≥t}|x−y|^{−n−1}dμ(y)≤C/t.
Moreover |K(u+h)−K(u)|≤C|h||u|^{−n−1} for |h|≤|u|/2.

**Definition.** 𝓛_μ(x,r)={φ: φ=0 off B(x,r), Lip φ≤1/r, ∫φdμ=0} and α_μ(x,r)=sup{r^{−n}|⟨φ⟩_μ|: φ∈𝓛_μ(x,r)}. Note |φ|≤1 for φ∈𝓛_μ(x,r).
(α1) If B(x,r)⊂B(x',r') then α_μ(x,r)≤(r'/r)^{n+1}α_μ(x',r'), because (r/r')φ∈𝓛_μ(x',r') for φ∈𝓛_μ(x,r).
(α2) α_{μ_{a,r}}(x,ρ)=α_μ(a+rx,rρ), because K(u/r)=r^nK(u) gives ⟨φ⟩_{μ_{a,r}}=r^{−n}⟨φ((·−a)/r)⟩_μ.

**Lemma 2 (limits lie in 𝓡).** Let μ_j be AD, 0∈E_j=supp μ_j, D_{E_j}>j and α_{μ_j}(0,j)≤j^{−n−2}. Then along a subsequence μ_j→μ weakly, μ∈𝓡, 0∈supp μ and E_j⇝supp μ.
*Proof.* By (2.1) a subsequence converges weakly to a Radon measure μ; let E=supp μ.
*Supports.* If x is a limit point of x_j∈E_j and t>0, then along that subsequence μ({|y−x|≤2t})≥limsup μ_j({|y−x|≤2t})≥limsup μ_j(B(x_j,t))≥c₀t^n; so x∈E. If x∈E and t>0, then liminf μ_j(B(x,t))≥μ(B(x,t))>0, so E_j meets B(x,t) for large j. Hence E_j⇝E; in particular 0∈E and μ≠0.
*Regularity.* Let x∈E, x_j∈E_j, x_j→x, r>0, 0<t<r/2. As D_{E_j}→∞, μ(B(x,r))≤liminf μ_j(B(x,r))≤liminf μ_j(B(x_j,r+t))≤C₀(r+t)^n and μ(B(x,r))≥μ({|y−x|≤r−t})≥limsup μ_j({|y−x|≤r−t})≥limsup μ_j(B(x_j,r−2t))≥c₀(r−2t)^n. Let t→0: c₀r^n≤μ(B(x,r))≤C₀r^n for all r>0.
*Reflectionless.* Let φ be Lipschitz, φ=0 off B(0,ϱ), ∫φdμ=0. Take a Lipschitz ψ≥0, ψ=0 off B(0,ϱ), ∫ψdμ>0, and φ_j=φ−a_jψ with a_j=∫φdμ_j/∫ψdμ_j→0. Then ∫φ_jdμ_j=0, |φ_j|≤M, Lip φ_j≤M with M independent of j. For j≥ϱ, (jM)^{−1}φ_j∈𝓛_{μ_j}(0,j), so
|⟨φ_j⟩_{μ_j}|≤jM·j^n·j^{−n−2}=M/j→0.
It remains to show ⟨φ_j⟩_{μ_j}→⟨φ⟩_μ. Use the definition with B=B(0,ϱ'), ϱ'≥2ϱ, μ(∂B)=0. *Outer term:* for |x|≥ϱ', |∫K(x−y)φ_jdμ_j(y)|=|∫(K(x−y)−K(x))φ_jdμ_j(y)|≤CMϱ^{n+1}|x|^{−n−1}; so by (2.2) it is ≤CMϱ^{n+1}/ϱ', uniformly in j, and the same for (φ,μ). *Inner term:* let χ_t be continuous, χ_t(u)=0 for |u|≤t/2, =1 for |u|≥t, 0≤χ_t≤1. By (2.2) the part of the integral with the factor 1−χ_t(x−y) is ≤½M∬_{B×B,|x−y|<t}|x−y|^{1−n}≤CMtϱ'^n, uniformly in j and for μ. The integrand χ_t(x−y)K(x−y)(φ_j(y)−φ_j(x)) is bounded and continuous and converges uniformly on B×B to the one with φ; μ_j⊗μ_j→μ⊗μ weakly and (μ⊗μ)(∂(B×B))=0; so these integrals converge. Let j→∞, then t→0, then ϱ'→∞. So ⟨φ⟩_μ=lim⟨φ_j⟩_{μ_j}=0, and μ∈𝓡. ∎

*Remark.* Fact (1) is the special case μ_j∈𝓡 (all α_{μ_j}=0). For Claim 2 the version for almost reflectionless μ_j is needed; it is not literally contained in fact (1), therefore the proof is given.

## 3. Bad cells form a Carleson family

**Cells** (David, Christ). Let μ be AD, E=supp μ. There are δ∈(0,½], c₁∈(0,1), C₁≥1, depending only on d,n,c₀,C₀, and for each integer k with δ^k<D_E/δ (for all k∈ℤ if D_E=∞) a partition 𝒟_k of E into Borel sets ("cells of generation k") such that: (i) if Q∈𝒟_k, Q'∈𝒟_l, l≥k, then Q'⊂Q or Q∩Q'=∅; (ii) diam Q≤C₁δ^k; (iii) there is x_Q∈Q with E∩B(x_Q,c₁δ^k)⊂Q. Put ℓ(Q)=δ^k. (If D_E<∞, the first generation, D_E≤δ^k<D_E/δ, is {E}.) Equal sets of different generations count as different cells. Q^{(i)} is the ancestor of Q that is i generations older. By (2.1), (iii)
(3.1) C^{−1}ℓ(Q)^n≤μ(Q)≤Cℓ(Q)^n.

**Lemma 3.** Let μ be AD, ‖R_{μ,t}‖_{L²(μ)→L²(μ)}≤C_R for all t>0, and let A≥1, 0<τ≤1. Call a cell Q *bad* if Aℓ(Q)≥D_E or α_μ(x_Q,Aℓ(Q))>τ. Then Σ_{Q⊂Q₀, Q bad}μ(Q)≤C_bad μ(Q₀) for every cell Q₀, where C_bad depends only on A,τ,C_R,d,n,c₀,C₀.
*Proof.* C(A) denotes constants depending on A,d,n,c₀,C₀. The cells of one generation contained in Q₀ have total mass μ(Q₀). The cells with Aℓ(Q)≥D_E belong to at most 2+log A/log(1/δ) generations; they and the first m₀ generations below Q₀ (m₀ is chosen below) contribute at most (3+m₀+log A/log(1/δ))μ(Q₀). Let 𝓠 be the set of all other bad cells Q⊂Q₀. For Q∈𝓠 choose φ_Q∈𝓛_μ(x_Q,Aℓ(Q)) with |⟨φ_Q⟩_μ|>τ(Aℓ(Q))^n.

Let F=B(x_{Q₀},ϱ₀), ϱ₀=4(A+C₁)ℓ(Q₀). As φ_Q=0 off B(x_{Q₀},ϱ₀/4), we may use B=F in the definition: ⟨φ_Q⟩_μ=I_Q+II_Q.
*Outer term II_Q.* If x∉F and φ_Q(y)≠0, then |x−x_Q|≥3ϱ₀/4 and |y−x_Q|≤Aℓ(Q)≤ϱ₀/4≤|x−x_Q|/2. As ∫φ_Qdμ=0 and |φ_Q|≤1, (2.1), (2.2) give |II_Q|≤C(Aℓ(Q))^{n+1}∫_{|x−x_Q|≥3ϱ₀/4}|x−x_Q|^{−n−1}dμ(x)≤C₃(Aℓ(Q))^nℓ(Q)/ℓ(Q₀).
*Inner term I_Q.* The functions R_{μ,t}1_F are bounded in L²(μ) by C_Rμ(F)^{1/2}. Let t_i→0, R_{μ,t_i}1_F→g weakly in L²(μ); ‖g‖²≤C_R²μ(F)≤C(A)C_R²ℓ(Q₀)^n. For Lipschitz φ with φ=0 off F, oddness of K gives
∫φR_{μ,t}1_Fdμ=½∬_{F×F,|x−y|>t}K(x−y)(φ(x)−φ(y))dμ(y)dμ(x).
The integrand is dominated by Lip(φ)|x−y|^{1−n}, integrable on F×F by (2.2). Let t=t_i→0: ∫φg dμ=−½∬_{F×F}K(x−y)(φ(y)−φ(x))dμdμ. So I_Q=−∫φ_Qg dμ.

Choose m₀ with C₃δ^{m₀}≤τ/2. For Q∈𝓠, ℓ(Q)≤δ^{m₀}ℓ(Q₀), so |∫φ_Qg dμ|≥(τ/2)(Aℓ(Q))^n. With ψ_Q=ℓ(Q)^{−n/2}φ_Q and (3.1): μ(Q)≤Cτ^{−2}|∫ψ_Qg dμ|². It remains to prove
(3.2) Σ_{Q∈𝓠}|∫ψ_Qg dμ|²≤C(A)‖g‖²;
then Σ_{Q∈𝓠}μ(Q)≤C(A)τ^{−2}C_R²ℓ(Q₀)^n≤C(A)τ^{−2}C_R²μ(Q₀), and the lemma follows.
*Proof of (3.2).* By duality it is enough that the Gram matrix G(Q,Q')=∫ψ_Qψ_{Q'}dμ is bounded on ℓ² (finite subfamilies suffice). Let ℓ(Q')≤ℓ(Q). G(Q,Q')=0 unless B(x_Q,Aℓ(Q)) meets B(x_{Q'},Aℓ(Q')). As ∫ψ_{Q'}dμ=0,
|G(Q,Q')|=|∫(ψ_Q−ψ_Q(x_{Q'}))ψ_{Q'}dμ|≤ℓ(Q)^{−n/2}(Aℓ(Q))^{−1}·Aℓ(Q')·ℓ(Q')^{−n/2}·C₂(Aℓ(Q'))^n=C(A)(ℓ(Q')/ℓ(Q))^{1+n/2}.
For fixed Q the number of cells Q'∈𝒟_l with G(Q,Q')≠0 is ≤C(A)max(1,(ℓ(Q)/δ^l)^n) by (3.1), (2.1). Hence Σ_{Q'}|G(Q,Q')|ℓ(Q')^{n/2}≤C(A)ℓ(Q)^{n/2}Σ_lδ^{|l−k|}≤C(A)ℓ(Q)^{n/2} for Q∈𝒟_k: for smaller Q' the factors are (ℓ/ℓ')^n(ℓ'/ℓ)^{1+n/2}(ℓ'/ℓ)^{n/2}=ℓ'/ℓ, for larger Q' they are (ℓ/ℓ')^{1+n/2}(ℓ'/ℓ)^{n/2}=ℓ/ℓ'. Schur's test with the weights ℓ(Q)^{n/2} proves (3.2). ∎

## 4. Two compactness lemmas and the persistence of flatness

Again "AD" means n-AD-regular with constants c₀,C₀; μ is AD, E=supp μ. By (α2), (b2) and the invariance of AD all statements below are invariant under μ↦μ_{a,r}.

**Lemma 4 (flat balls exist; uses Claim 1).** For every ε'>0 there are λ₁∈(0,¼), A₁≥1, τ₁>0, depending only on ε',d,n,c₀,C₀: if x∈E, r>0, A₁r<D_E and α_μ(x,A₁r)≤τ₁, then there are z∈E∩B(x,r/2) and s∈[λ₁r,r/4] with b_μ(z,s)<ε'.
*Proof.* Let λ be the number of Claim 1 for ε'/2 and λ₁=λ/2. If no A₁,τ₁ exist, take A₁=j, τ₁=j^{−n−2}: after normalisation (x=0, r=1) there are AD measures μ_j, 0∈E_j, D_{E_j}>j, α_{μ_j}(0,j)≤j^{−n−2}, with b_{μ_j}(z,s)≥ε' for all z∈E_j∩B(0,½), s∈[λ/2,¼]. By Lemma 2, μ_j→μ∈𝓡 (subsequence), 0∈supp μ, E_j⇝supp μ. Claim 1 gives z∈supp μ∩B(0,½), s∈[λ,¼] with b_μ(z,s)<ε'/2. Let z_j∈E_j, z_j→z. By (b3)(i), limsup b_{μ_j}(z_j,s/2)≤2b_μ(z,s)<ε', and s/2∈[λ/2,¼]. Contradiction. ∎

**Lemma 5 (uses fact (4)).** Let η₀=min{¼, ε_B/(4C₀^{1/2})}. For every η∈(0,η₀] there are A₂≥2, τ₂>0, depending only on η,d,n,c₀,C₀: if y∈E, σ>0, A₂σ<D_E, α_μ(y,A₂σ)≤τ₂ and b_μ(y,ρ)≤η₀ for all ρ∈[σ,A₂σ], then b_μ(y,σ)<η.
*Proof.* Otherwise take A₂=j≥2, τ₂=j^{−n−2}; after normalisation (y=0, σ=1) there are AD measures μ_j, 0∈E_j, D_{E_j}>j, α_{μ_j}(0,j)≤j^{−n−2}, b_{μ_j}(0,ρ)≤η₀ for 1≤ρ≤j, and b_{μ_j}(0,1)≥η. By Lemma 2, μ_j→μ∈𝓡 (subsequence), 0∈supp μ, E_j⇝supp μ. Let R≥1. By (b3)(ii) with s=R, s'=2R (η₀<1), b_μ(0,R)≤2liminf b_{μ_j}(0,2R)≤2η₀. So there is an n-plane P with dist(y,P)≤3η₀R for all y∈supp μ∩B(0,R), and
(R^{−n−2}∫_{B(0,R)}dist(y,P)²dμ(y))^{1/2}≤3η₀C₀^{1/2}<ε_B.
This holds for every R≥1. By fact (4) with x₀=0, μ is flat, so b_μ(0,2)=0. By (b3)(i), limsup b_{μ_j}(0,1)≤2b_μ(0,2)=0, which contradicts b_{μ_j}(0,1)≥η. ∎

**Lemma 6 (persistence).** Let 0<η≤η₀/2 and let A₂,τ₂ be the numbers of Lemma 5 for η. Let z∈E, s>0, b_μ(z,s)≤η/(4A₂), y∈E∩B(z,s/2), 0<r≤s/2, and suppose
(4.1) A₂σ<D_E and α_μ(y,A₂σ)≤τ₂ for all σ∈[r,s/(4A₂)].
Then b_μ(y,ρ)≤η for all ρ∈[r,s/2].
*Proof.* For s/(4A₂)≤ρ≤s/2 we have B(y,ρ)⊂B(z,s), so by (b1) b_μ(y,ρ)≤(s/ρ)b_μ(z,s)≤η. Let ρ_* be the infimum of all ρ₁∈[r,s/2] such that b_μ(y,ρ)≤η for all ρ∈[ρ₁,s/2]. By (b1), b_μ(y,ρ_*)≤lim_{ρ↓ρ_*}(ρ/ρ_*)b_μ(y,ρ)≤η (if ρ_*<s/2; for ρ_*=s/2 we know it already). Suppose ρ_*>r. Then ρ_*≤s/(4A₂). Let σ∈[max(r,ρ_*/2),ρ_*), and let ρ∈[σ,A₂σ]. If ρ≥ρ_*, then ρ≤A₂ρ_*≤s/4 and b_μ(y,ρ)≤η≤η₀. If ρ<ρ_*, then by (b1) b_μ(y,ρ)≤(ρ_*/ρ)b_μ(y,ρ_*)≤2η≤η₀. By (4.1) Lemma 5 applies and gives b_μ(y,σ)<η. So b_μ(y,·)≤η on [max(r,ρ_*/2),s/2], which contradicts the definition of ρ_*. Hence ρ_*=r. ∎

## 5. Claim 2 — PROVED (level 1), from Claim 1 and fact (4)

Let μ be AD with ‖R_{μ,t}‖_{L²(μ)→L²(μ)}≤C_R for all t>0, E=supp μ, and let ε∈(0,1) (a smaller ε gives a larger set).

**Constants, in this order.** η=½min(ε,η₀) (so η<ε, η≤η₀/2) → A₂,τ₂ from Lemma 5 for η → ε'=η/(4A₂) → λ₁,A₁,τ₁ from Lemma 4 for ε' → N₀∈ℕ with C₁δ^{N₀}≤λ₁c₁/4 → A=max(A₁,A₂+C₁) → τ=min{1, τ₁(A₁c₁/A)^{n+1}, τ₂(A₂δ/A)^{n+1}} → C_bad from Lemma 3 for A,τ. Only C_bad depends on C_R. "Bad" cells are defined in Lemma 3 with these A,τ.

**Definition.** A cell Q is *non-flat* if there are x∈Q and r∈[δℓ(Q),ℓ(Q)], r<D_E, with b_μ(x,r)>ε.

**Step 1 (a flat descendant).** Let T be a cell that is not bad. Then A₁c₁ℓ(T)≤Aℓ(T)<D_E, and by (α1) α_μ(x_T,A₁c₁ℓ(T))≤(A/(A₁c₁))^{n+1}τ≤τ₁. Lemma 4 for x=x_T, r=c₁ℓ(T) gives z_T∈E∩B(x_T,c₁ℓ(T)/2) and s_T∈[λ₁c₁ℓ(T),c₁ℓ(T)/4] with b_μ(z_T,s_T)<η/(4A₂). By (iii) z_T∈T. Let F(T) be the cell with z_T∈F(T) that is N₀ generations younger than T. Then F(T)⊂T, ℓ(F(T))=δ^{N₀}ℓ(T)≤s_T/4, diam F(T)≤C₁δ^{N₀}ℓ(T)≤s_T/4, so F(T)⊂B(z_T,s_T/2). By (3.1), μ(F(T))≥κμ(T) with κ=κ(N₀,d,n,c₀,C₀)∈(0,1).

**Step 2.** *Let Q be a non-flat cell, i≥N₀, T=Q^{(i)}, and suppose that Q^{(0)}=Q, Q^{(1)},…,Q^{(i)}=T are not bad. Then Q⊄F(T), i.e. Q^{(i−N₀)}≠F(T).*
Suppose Q⊂F(T). Let x∈Q, r∈[δℓ(Q),ℓ(Q)], b_μ(x,r)>ε. Then x∈E∩B(z_T,s_T/2) and r≤ℓ(Q)≤ℓ(F(T))≤s_T/2. We check (4.1) for y=x, s=s_T. Let σ∈[r,s_T/(4A₂)]. Since δℓ(Q)≤σ<ℓ(T), there is l∈{0,…,i} with δℓ(Q^{(l)})≤σ≤ℓ(Q^{(l)}); write Q'=Q^{(l)}, which is not bad and contains x. So A₂σ≤Aℓ(Q')<D_E, B(x,A₂σ)⊂B(x_{Q'},(A₂+C₁)ℓ(Q'))⊂B(x_{Q'},Aℓ(Q')), and by (α1) α_μ(x,A₂σ)≤(Aℓ(Q')/(A₂σ))^{n+1}α_μ(x_{Q'},Aℓ(Q'))≤(A/(A₂δ))^{n+1}τ≤τ₂. Lemma 6 gives b_μ(x,r)≤η<ε, a contradiction.

**Step 3 (geometric decay below a starting cell).** Let S be any cell of generation k_S, and for m≥1 let 𝒲_m(S) be the set of cells Q⊂S of generation k_S+m such that Q^{(0)},…,Q^{(m−1)} are not bad and Q^{(i−N₀)}≠F(Q^{(i)}) for all i with N₀≤i≤m−1. Let w_m=Σ_{Q∈𝒲_m(S)}μ(Q)≤μ(S). If m≥N₀+1 and Q∈𝒲_m(S), then T:=Q^{(N₀)}∈𝒲_{m−N₀}(S) (its conditions are among those for Q), T is not bad, and Q≠F(T) (condition i=N₀). Q and F(T) are cells of the same generation, so Q⊂T∖F(T). Hence
w_m≤Σ_{T∈𝒲_{m−N₀}(S)}μ(T∖F(T))≤(1−κ)w_{m−N₀}, and Σ_{m≥1}w_m≤(N₀/κ)μ(S).

**Step 4 (packing of non-flat cells).** Fix a cell Q₀, and let 𝓢 consist of Q₀ and of all bad cells Q⊂Q₀. Let Q⊂Q₀ be non-flat, Q∉𝓢, let S∈𝓢 be the smallest cell of 𝓢 containing Q (the one of the youngest generation), S=Q^{(m)}, m≥1. Then Q^{(0)},…,Q^{(m−1)} are not in 𝓢, hence not bad, and by Step 2 Q∈𝒲_m(S). So by Step 3 and Lemma 3
(5.1) Σ_{Q⊂Q₀, Q non-flat}μ(Q)≤Σ_{S∈𝓢}(1+N₀/κ)μ(S)≤(1+N₀/κ)(1+C_bad)μ(Q₀).

**Step 5 (Carleson set).** Let X∈E, 0<R<D_E, and let k be the largest integer with δ^k≥R; then δ^k<R/δ<D_E/δ, so 𝒟_k exists. The cells Q₀∈𝒟_k that meet B(X,R) are at most C in number, with μ(Q₀)≤CR^n (by (3.1), (2.1)). If x∈E∩B(X,R), 0<r<R and b_μ(x,r)>ε, let Q₀∈𝒟_k contain x, and let Q⊂Q₀ be the cell containing x with δℓ(Q)<r≤ℓ(Q); Q is non-flat. Hence, by (5.1),
∫_{E∩B(X,R)}∫_0^R1{b_μ(x,r)>ε}(dr/r)dμ(x)≤log(1/δ)Σ_{Q₀}Σ_{Q⊂Q₀ non-flat}μ(Q)≤C'R^n,
with C'=C'(ε,d,n,c₀,C₀,C_R). So {(x,r): b_μ(x,r)>ε} is a Carleson set for every ε>0 (bilateral weak geometric lemma), and by the theorem of David and Semmes μ is uniformly n-rectifiable. ∎

*Measurability.* The function (P,x,r)→S_E(P;x,r) is lower semicontinuous (open balls), and in the infimum over P only planes with dist(x,P)≤3r matter (a plane through x gives S_E≤2r, and S_E(P;x,r)≥dist(x,P)), a compact family. So b_μ is lower semicontinuous on E×(0,D_E), and {b_μ>ε} is relatively open.

## 6. Which facts were used, and what else is needed

| fact | where | used exactly as stated? |
|---|---|---|
| (1) compactness of 𝓡, supports, invariance | Claim 1 (Section 1) | yes, as stated |
| (2) touching ball | Claim 1, step (β) | yes, as stated (z∈supp ν nearest to p∈X∖supp ν) |
| (3) supp in an n-plane ⇒ flat | Claim 1, last step | yes, as stated |
| (4) flatness at infinity ⇒ flat | Lemma 5 only | yes, but only a weaker form is used: the hypothesis holds there for **all** R≥1 (x₀=0, inf_P(…)^{1/2}≤3η₀C₀^{1/2}<ε_B), not only along a sequence R→∞ |
| Claim 1 | Lemma 4 | as stated |

*What is needed besides (1)–(4):*
1. Lemma 2: limits of AD-regular measures that are only **almost** reflectionless belong to 𝓡. Fact (1) speaks only about μ_j∈𝓡 and does not cover this. Lemma 2 is proved in Section 2.
2. Lemma 3: the balls that are not almost reflectionless form a Carleson family. This is the only place where the boundedness of R_μ is used. It is proved in Section 3 (almost orthogonality; no T(1) theorem).
3. The allowed tools: cells (existence and properties (i)–(iii)) and, for the last sentence of Claim 2 only, the theorem of David and Semmes (bilateral weak geometric lemma ⇒ uniform rectifiability).
No theorem that contains Claim 2 was used.

**Structure of the argument.** Below a flat ball the measure stays flat as long as the balls are almost reflectionless: at the first scale where flatness is lost, a blow-up would be a measure of 𝓡 that is flat at all larger scales, hence flat by (4). Flat balls exist inside every almost reflectionless ball at a comparable scale (Claim 1). So below a given cell the non-flat cells not preceded by a bad cell have geometrically decaying mass, and the bad cells are packed. **The whole depth lies in fact (4)** (an ε-regularity theorem); Claim 1 and facts (2), (3) are soft.

**Consequence, to be noted.** For 1<n<d−1 Claim 2 is the statement known as the David–Semmes problem in higher codimension. My proof is complete *relative to* facts (1)–(4). Because of the weight of the conclusion I add, although it was not asked for, independent proofs of facts (2), (3), (4) (Appendix).

## Appendix (not requested): independent proofs of facts (2), (3) and (4)

Fact (1) is the case α_{μ_j}=0 of Lemma 2 (plus scaling). C depends only on d,n,c₀,C₀; k(u)=|u|^{−n−1}.

**A.1. Fact (2).** Let μ∈𝓡, 0∈supp μ. *Claim:* (A.0) |∫_{4t≤|x|<4T}K(x)dμ(x)|≤C for all 0<t<T.
For u∈{t,T} let χ_u(x)=min(1,(2−|x|/u)_+), I_u=∫χ_udμ≥c₀u^n. Then φ=χ_t/I_t−χ_T/I_T has ∫φdμ=0, so ⟨φ⟩_μ=0. Using B=B(0,M) in the definition (the outer term tends to 0 as M→∞) and undoing the symmetrisation, 0=lim_{M→∞}lim_{δ→0}(Ψ_t−Ψ_T), Ψ_u=I_u^{−1}∬_{|x|<M,|x−y|>δ}K(x−y)χ_u(y)dμ(y)dμ(x). The part |x|<4u of Ψ_u equals ½I_u^{−1}∬_{|x|,|y|<4u,|x−y|>δ}K(x−y)(χ_u(y)−χ_u(x))dμdμ, which is ≤CI_u^{−1}u^{−1}∬_{B(0,4u)²}|x−y|^{1−n}dμdμ≤C by (2.2). On 4u≤|x|<M, K(x−y)=K(x)+O(u|x|^{−n−1}) for |y|≤2u, so this part is ∫_{4u≤|x|<M}K dμ+O(1). Subtract: (A.0).
Now let z=0, |p|=ϱ, B(p,ϱ)∩supp μ=∅, e=p/ϱ. For y∈supp μ, |y−p|²≥ϱ² gives y·e≤|y|²/(2ϱ). So ∫_{|y|<ϱ}(y·e)_+k(y)dμ≤(2ϱ)^{−1}∫_{|y|<ϱ}|y|^{1−n}dμ≤C. By (A.0) with 4T=ϱ, |∫_{4t≤|y|<ϱ}(y·e)k(y)dμ|≤C. Hence ∫_{4t≤|y|<ϱ}(y·e)_−k(y)dμ≤C for all t; let t→0. ∎

**A.2. Fact (3).** Let μ∈𝓡, supp μ⊂L, L an n-plane. If supp μ≠L, take p∈L∖supp μ and a nearest point z∈supp μ; by (2) and the argument (γ) of Section 1 a blow-up at z lies in 𝓡 and is carried by an (n−1)-dimensional subspace, which is impossible (B(0,1) of that subspace is covered by Cρ^{1−n} balls of radius ρ, total mass ≤Cρ→0, but the mass of B(0,1) is ≥c₀). So supp μ=L≅ℝ^n and μ=w dx with C^{−1}≤w≤C. Let R=(R_1,…,R_n) be the (principal value) convolution with K on ℝ^n, a multiplier operator with symbols a_nξ_i/|ξ|, a_n≠0. Undoing the symmetrisation in the definition, ⟨φ⟩_μ=∫R(wφ)w dx=0 for all Lipschitz φ with compact support and ∫wφ=0 (R(wφ)=O(|x|^{−n−1}) at ∞). Approximating f/w in L² by such φ with supports in a fixed ball, ∫R(f)w dx=0 for all f∈L² with compact support and ∫f=0, and then for all f∈𝒮 with ∫f=0 (for g∈𝒮, ∫g=0, |Rg(x)|≤C_g(1+|x|)^{−n−1} with C_g a seminorm of g). Let θ∈𝒮, θ̂∈C_c^∞(ℝ^n∖{0}). Then f_i=R_iθ∈𝒮, ∫f_i=0 and ΣR_if_i=a_n²θ, so ∫θw=0. Hence ŵ is supported in {0}, w is a polynomial, and being bounded it is constant. ∎

**A.3. What is needed of (4).** Put β_μ(R)=inf_P(R^{−n−2}∫_{B(0,R)}dist(y,P)²dμ(y))^{1/2}.

**(4\*)** *There is ε*>0, depending only on d,n,c₀,C₀, such that μ∈𝓡, 0∈supp μ, β_μ(R)≤ε* for all R≥1 imply that μ is flat.*

With ε_B replaced by ε* in the definition of η₀, the proof of Lemma 5 uses only (4\*). The proof of (4\*) is by compactness and linearisation; it uses (1) and (3).

*Step 0 (comparison of planes).* There is a₀>0: if ν∈𝓡, 0∈supp ν, and P,P' are n-planes with ∫_{B(0,R)}(dist(·,P)²+dist(·,P')²)dν≤a²R^{n+2}, a≤a₀, then |dist(x,P)−dist(x,P')|≤Ca(R+|x|) for all x∈ℝ^d.
Proof. The λR-neighbourhood of an m-plane, m≤n−1, has ν-mass ≤CλR^n in B(0,R/2) (cover it by Cλ^{1−n} balls of radius 2λR); this is <c₀(R/2)^n for a suitable λ=λ(d,n,c₀,C₀). So one finds successively y_0,…,y_n∈supp ν∩B(0,R/2), y_i at distance ≥λR from the affine span of y_0,…,y_{i−1}. For θ=θ(λ,n) small, every simplex with vertices q_i∈B(y_i,θR) has n-volume ≥cR^n. As ν(B(y_i,θR))≥c₀(θR)^n, there are q_i∈supp ν∩B(y_i,θR) with dist(q_i,P)+dist(q_i,P')≤CaR. Let q_i' be the projection of q_i to P'. For a≤a₀ the q_i' span a simplex of volume ≥c'R^n in P'∩B(0,2R), so each x∈P' is Σt_iq_i' with Σt_i=1, |t_i|≤C(1+|x|/R). The vector from the nearest point of P to x is an affine function of x; so dist(x,P)≤Σ|t_i|dist(q_i',P)≤Ca(R+|x|) for x∈P'. For general x use its projection to P', whose norm is ≤2|x|+2R, and exchange P,P'. ∎

*Step 1 (set-up).* Suppose (4\*) fails: there are μ_j∈𝓡, not flat, 0∈supp μ_j, with s_j:=sup_{R≥1}β_{μ_j}(R)→0. s_j>0: if β_{μ_j}(R)=0 for all R≥1, then supp μ_j∩B(0,R) lies in an n-plane P_R, by Step 0 (a→0) P_R=P_1 for all R≥1, and μ_j is flat by (3). Choose R_j≥1 with β_{μ_j}(R_j)≥s_j/2 and put ν_j=(μ_j)_{0,R_j}∈𝓡. Then
(A.1) β_{ν_j}(1)≥s_j/2, β_{ν_j}(R)≤s_j for all R≥1.
Let P_j^i be n-planes with ∫_{B(0,2^i)}dist(·,P_j^i)²dν_j≤4s_j²2^{i(n+2)}, i≥0, and P_j=P_j^0. By Step 0 on B(0,2^i), |dist(x,P_j^i)−dist(x,P_j^{i+1})|≤Cs_j(2^i+|x|). Summing, dist(x,P_j)≤dist(x,P_j^i)+Cs_j(i+1)2^i for |x|≤2^i, hence for large j
(A.2) ∫_{B(0,R)}dist(x,P_j)²dν_j≤Cs_j²R^{n+2}(1+log R)² for all R≥1.
By (1), along a subsequence ν_j→ν∈𝓡, and P_j→L. By (A.2) supp ν⊂L, so by (3) ν=cℋ^n|_L, 0∈L, C^{−1}≤c≤C. Let V_j be the direction of P_j and choose rotations ϑ_j→I with ϑ_jV_j^⊥=L^⊥. Let h_j:ℝ^d→L^⊥≅ℝ^{d−n} be the affine map h_j(x)=s_j^{−1}ϑ_j(x−proj_{P_j}x). Then |h_j(x)|=s_j^{−1}dist(x,P_j) and h_j(x)−h_j(y)=s_j^{−1}ϑ_jproj_{V_j^⊥}(x−y). Applying s_j^{−1}ϑ_jproj_{V_j^⊥} to ⟨φ⟩_{ν_j}=0 we get, for Lipschitz φ with ∫φdν_j=0, φ=0 off B(0,ϱ'/2), B=B(0,ϱ'),
(A.3) ½∬_{B×B}(h_j(x)−h_j(y))(φ(y)−φ(x))k(x−y)dν_jdν_j+∫_{B^c}∫(h_j(x)−h_j(y))φ(y)k(x−y)dν_j(y)dν_j(x)=0.
So the equation is *linear* in h_j and its kernel k is positive.

*Step 2 (tail).* Let supp φ⊂B(0,2ϱ), ϱ≥1, |x|≥ϱ'≥4ϱ. As ∫φdν_j=0, the inner integral in the second term of (A.3) is h_j(x)∫φ(y)(k(x−y)−k(x))dν_j(y)−∫h_j(y)φ(y)k(x−y)dν_j(y). With (A.2) and Cauchy–Schwarz on dyadic shells, ∫_{|x|≥ϱ'}|h_j(x)||x|^{−n−2}dν_j≤C(1+log ϱ')/ϱ'. So the second term of (A.3) is at most
(A.4) C((1+log ϱ')/ϱ')(ϱ∫|φ|dν_j+∫|h_jφ|dν_j).

*Step 3 (energy bound).* For every R≥1: ∬_{B(0,R)²}|h_j(x)−h_j(y)|²k(x−y)dν_jdν_j≤C_R, independent of j.
Let χ be Lipschitz, χ=1 on B(0,R), χ=0 off B(0,2R), 0≤χ≤1, Lip χ≤1/R, m=∫χ²h_jdν_j/∫χ²dν_j, φ=χ²(h_j−m) (vector valued; Lipschitz, with a constant that may depend on j), ∫φdν_j=0. Use (A.3) for the components of φ and sum; ϱ=R, ϱ'=4R. By (A.2), |m|, ∫|φ|dν_j and ∫|h_jφ|dν_j are ≤C_R; so by (A.4)
½∬_{B×B}(h_j(x)−h_j(y))·(φ(x)−φ(y))k(x−y)dν_jdν_j≤C_R.
With a=h_j(x)−m, b=h_j(y)−m, p=χ(x), q=χ(y): (a−b)·(p²a−q²b)=|pa−qb|²−(p−q)²a·b≥|pa−qb|²−½(p−q)²(|a|²+|b|²). Therefore
½∬_{B×B}|pa−qb|²k(x−y)dν_jdν_j≤C_R+½∬_{B×B}(χ(x)−χ(y))²|h_j(x)−m|²k(x−y)dν_jdν_j≤C_R+CR^{−1}∫_B|h_j−m|²dν_j≤C_R,
where (χ(x)−χ(y))²≤|x−y|²/R² and (2.2) were used. On B(0,R)² p=q=1. ∎

*Step 4 (strong compactness).* Let ω be continuous, 0≤ω≤1, Lipschitz, ω=1 on B(0,1), ω=0 off B(0,2), and for t∈(0,1) H_j^t(x)=∫ω((x−y)/t)h_j(y)dν_j(y)/∫ω((x−y)/t)dν_j(y). On {x∈B(0,R): dist(x,supp ν_j)≤t/2} the denominator is ≥ct^n, and by (A.2) H_j^t is bounded by C_{R,t} and Lipschitz with constant C_{R,t}. This set contains supp ν_j∩B(0,R) and, for large j, L∩B(0,R) (supp ν_j⇝L). Extend H_j^t from it to ℝ^d with the same bounds; by Arzelà–Ascoli and a diagonal argument, H_j^t→H^t locally uniformly for t=1/l, l=2,3,…, along a subsequence. By Step 3,
∫_{B(0,R)}|h_j−H_j^t|²dν_j≤Ct^{−n}∬_{B(0,R+2)²,|x−y|<2t}|h_j(x)−h_j(y)|²dν_jdν_j≤C_Rt.
So ‖H^t−H^{t'}‖_{L²(ν|B(0,R))}=lim_j‖H_j^t−H_j^{t'}‖_{L²(ν_j|B(0,R))}≤C_R(t^{1/2}+t'^{1/2}), and H^t→h in L²_loc(ν). Thus for all R
(A.5) limsup_j‖h_j−H^t‖_{L²(ν_j|B(0,R))}≤C_Rt^{1/2}, ‖h−H^t‖_{L²(ν|B(0,R))}≤C_Rt^{1/2}, and by (A.2) ∫_{B(0,R)}|h|²dν≤CR^{n+2}(1+log R)², R≥1.

(The extension, hence H^t off L, may depend on R; on L∩B(0,R) the limit does not. Below R is fixed whenever (A.5) is used.)

*Step 5 (limit equation).* Identify L with ℝ^n. For φ∈C_c^∞(ℝ^n) let Λφ(x)=lim_{δ→0}∫_{|x−y|>δ}(φ(x)−φ(y))k(x−y)dy. *Claim:*
(A.6) ∫_{ℝ^n}h(x)Λφ(x)dx=0 for all φ∈C_c^∞(ℝ^n) with ∫φdx=0.
The integral converges absolutely: for ∫φ=0, |Λφ(x)|≤C_φ(1+|x|)^{−n−2}, and h has the growth in (A.5). Extend φ to a function in C_c^∞(ℝ^d), again called φ, take ψ∈C_c^∞(ℝ^d), ψ≥0, ∫ψdν>0, and φ_j=φ−a_jψ with a_j→0, ∫φ_jdν_j=0. Insert φ_j into (A.3), B=B(0,ϱ'), and let j→∞.
– The part of the first integral over |x−y|<t is at most (energy on B)^{1/2}(∬_{B×B,|x−y|<t}|φ_j(x)−φ_j(y)|²k(x−y)dν_jdν_j)^{1/2}≤C_{ϱ'}t^{1/2}, by Step 3 and (2.2), uniformly in j; the same bound holds for h,ν (the energy of h on B is finite by (A.5) and Fatou).
– In the remaining part (with a continuous cut-off χ_t(x−y)) the kernel Γ_j(x,y)=χ_t(x−y)k(x−y)(φ_j(y)−φ_j(x)) is bounded, continuous and converges uniformly on B×B. By (A.5) h_j may be replaced by a continuous function H^{t'} with an error C_{ϱ',t}t'^{1/2}; then weak convergence of ν_j⊗ν_j applies. So this part converges to the one for h,ν.
– By (A.4) the second integral in (A.3) is ≤C_φ(1+log ϱ')/ϱ' uniformly in j, and so is the one for h,ν.
Let j→∞, t→0. Up to an error O((1+log ϱ')/ϱ'), (A.3) holds with h,ν=c dx,φ. For these, undo the symmetrisation: for δ>0,
½∬_{B×B,|x−y|>δ}(h(x)−h(y))(φ(y)−φ(x))k(x−y)dxdy=−∫_Bh(x)∫_{B,|x−y|>δ}(φ(x)−φ(y))k(x−y)dy dx.
As δ→0 the inner integral converges uniformly on B to Λφ(x)−φ(x)∫_{B^c}k(x−y)dy, and |∫_Bhφ∫_{B^c}k(x−y)dydx|≤C_φ/ϱ'. Let ϱ'→∞: (A.6). ∎

*Step 6 (h is affine).* Λ is the Fourier multiplier b_n|ξ|, b_n>0. By approximation in 𝒮, (A.6) holds for all φ∈𝒮 with ∫φ=0 (for such φ, |Λφ(x)|≤C(φ)(1+|x|)^{−n−2} with a seminorm C(φ)). If θ∈𝒮 and θ̂∈C_c^∞(ℝ^n∖{0}), let φ̂=θ̂/(b_n|ξ|); then φ∈𝒮, ∫φ=0, Λφ=θ and ∫hθ=0. So ĥ is supported in {0} and h is a polynomial (each component). By ∫_{|x|<R}|h|²≤CR^{n+2}(1+log R)² its degree is ≤1: h(x)=α+𝖡x for x∈L.

*Step 7 (contradiction).* Let ĝ(x)=α+𝖡proj_Lx, x∈ℝ^d. By (A.5) with R=1, ‖h_j−ĝ‖_{L²(ν_j|B(0,1))}≤‖h_j−H^t‖_{L²(ν_j|B(0,1))}+‖H^t−ĝ‖_{L²(ν_j|B(0,1))}, and the last term tends to ‖H^t−h‖_{L²(ν|B(0,1))}≤Ct^{1/2}. Hence ∫_{B(0,1)}|h_j−ĝ|²dν_j→0. The map 𝒜_j=s_j(h_j−ĝ):ℝ^d→L^⊥ is affine with linear part ϑ_jproj_{V_j^⊥}−s_j𝖡proj_L→proj_{L^⊥}. So for large j it is onto, P_j'={𝒜_j=0} is an n-plane and dist(x,P_j')≤2|𝒜_j(x)|. Therefore β_{ν_j}(1)²≤4s_j²∫_{B(0,1)}|h_j−ĝ|²dν_j=o(s_j²), which contradicts β_{ν_j}(1)≥s_j/2 in (A.1). This proves (4\*). ∎

**A.4. The full fact (4).** It follows from (4\*), (1)–(3) and Lemmas 5, 6. Let η₁=min{¼, ε*/(4C₀^{1/2})}; by (4\*), Lemma 5 holds with η₁ in place of η₀. Let η=η₁/2, A₂=A₂(η), η'=η/(4A₂).
*Claim: there is ε'>0, depending only on d,n,c₀,C₀, such that ν∈𝓡, 0∈supp ν, β_ν(1)≤ε' imply b_ν(0,¼)≤η'.* Otherwise there are ν_j∈𝓡 with β_{ν_j}(1)→0, b_{ν_j}(0,¼)>η'. By (1), ν_j→ν∈𝓡 (subsequence), 0∈supp ν, and supp ν∩B(0,1)⊂L for an n-plane L (a limit of near-optimal planes), 0∈L. If there were p∈L∖supp ν with |p|<½, take z∈supp ν nearest to p. As 0∈supp ν, |z−p|≤|p|, so |z|<1 and z∈L; e=(p−z)/|p−z| is a direction of L. By (2) and the argument (γ) of Section 1, a blow-up of ν at z lies in 𝓡 and is carried by the (n−1)-dimensional space (L−z)∩e^⊥, which is impossible (see A.2). So L∩B(0,½)⊂supp ν, hence b_ν(0,½)=0, and by (b3)(i) limsup b_{ν_j}(0,¼)≤2b_ν(0,½)=0, a contradiction.
*Proof of (4) with ε_B=ε'.* Let μ∈𝓡, x₀∈supp μ and let the liminf in (4) be <ε'. Then there are R_j→∞ with b_μ(x₀,R_j/4)≤η/(4A₂) (apply the claim to μ_{x₀,R_j}). For μ∈𝓡 all α_μ vanish and D_E=∞, so (4.1) holds trivially and Lemma 6 (z=y=x₀, s=R_j/4) gives b_μ(x₀,ρ)≤η for all 0<ρ≤R_j/8. Let j→∞: b_μ(x₀,ρ)≤η for all ρ>0. Hence β(R)≤2ηC₀^{1/2}≤ε* for all R (centre x₀), and μ is flat by (4\*). ∎

**Conclusion of the appendix.** Facts (1)–(4) are confirmed independently of the paper from which they are quoted: (1) by Lemma 2, (2) in A.1, (3) in A.2, (4) in A.3 and A.4. There is no circle: (4\*) uses only (1) and (3); Lemmas 5 and 6 are used in A.4 with (4\*) as input. So the proofs of Claims 1 and 2 are self-contained up to the cell decomposition and the theorem of David and Semmes.

## Final statement (written 29 December 2026, 21:02 PT)

- **Claim 1: PROVED. Claim 2: PROVED** (both as formulated, level 1, no hints requested).
- Facts (1), (2), (3) are used exactly as stated, only in the proof of Claim 1. Fact (4) is used exactly as stated, only in Lemma 5; of its hypothesis only the weaker case "for all R≥1", called (4\*), occurs. The Appendix (not requested) confirms (2), (3), (4\*) and the full fact (4) by independent proofs.
- Needed in addition to (1)–(4), and proved in the report: the limit lemma for **almost** reflectionless measures (Lemma 2; fact (1) does not cover it) and the Carleson packing of the bad cells (Lemma 3; the only use of the boundedness of R_μ). Needed from the literature: dyadic cells, and for the last sentence of Claim 2 the theorem of David and Semmes. Nothing else.
- Points at which a hostile reader should look first: Lemma 5 together with (4) or (4\*) (energy bound in Step 3 of the Appendix, where the vertical part of the Riesz kernel is linear in the heights with a positive kernel; strong compactness in Step 4), Lemma 6 with Step 2 of Section 5, and Lemma 3.
- Not checked: the audited paper from which facts (1)–(4) are quoted, the literature on the problem, novelty and credit. No second reader has gone through this report.
