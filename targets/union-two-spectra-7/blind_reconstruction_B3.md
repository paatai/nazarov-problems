Curated by Paata Ivanisvili

# N132 (6B3): blind reconstruction, level 1

Input: `blind_inputs/n132_6B3_blind_statements.md` (md5 63b54ee2276eaf8e1f4ef0a99f99d6f2). Used, as allowed: my own reports `n132_B2new_blind_reconstruction.md` (md5 8ae78cd808cd15e83012764e468253d5) and `n132_6B_blind_reconstruction.md`. Not opened: the constructor's texts, the audit version, all audits.
Started 30 December 2026, 05:05 (Pacific time).

## 0. Verdicts
All five claims in the file are proved as stated. Level 1; the statements file itself contains hints, of which I used two (the compression to B with values in ℂ^N, and the third moment of its off-diagonal part). Completed and re-read 30 December 2026, 05:13 (Pacific time).

| claim | verdict | section | main idea |
|---|---|---|---|
| Theorem 8 | PROVED, complete proof written out | 3 | Proposition 12 for each pair of sets, then (K2) and (K1) |
| Proposition 12 | PROVED, with the explicit bound (2.8) | 2 | Σ|w|²≤1/N+κ, κ³≤trace W³+R²/N; in trace W³ the terms with small correlation are ≤δ∫|g|⁶, the others are ≤δ^{−3}∫(Φ−∫Φ)³, which tends to 0 because Φ is bounded in L^{q/2}, q/2>3 |
| Theorem 7 | PROVED, complete proof written out | 4 | proof of Proposition 6 of [B2]; proper triangles contribute at most HR/N |
| Corollary 11 | PROVED, complete proof written out | 5 | counting |
| Lemma 13 | PROVED (not needed for Theorem 8) | 6 | expansion in Laguerre polynomials |

## 1. Notation and tools
**1.1 Facts (K1), (K2).** Exact statements: (T1), (T2) in Section 1.2 of `n132_B2new_blind_reconstruction.md` (the reduction lemma for hereditary families; the density proposition with η_0=η_0(J,m) not depending on L). I checked both proofs there.

**1.2 The vectors v_λ.** Let γ_1,…,γ_N∈L²_Λ be orthonormal, v_λ=(γ̂_l(λ))_{l≤N}∈ℂ^N for λ∈Λ, ⟨x,y⟩=Σx_lȳ_l, ρ(λ,λ')=(1/N)⟨v_λ,v_{λ'}⟩, ρ_λ=ρ(λ,λ). As the vectors (γ̂_l(λ))_λ, l≤N, are orthonormal in ℓ²(Λ), Nρ is the matrix of an orthogonal projection of rank N, and as in (1.1) of that report

 (1.1) Σ_λ|ρ(λ,λ')|²=ρ_{λ'}/N, ρ_λ≤1/N, Σ_λρ_λ=1, |ρ(λ,λ')|²≤ρ_λρ_{λ'}, Σ_{λ,λ'}|ρ(λ,λ')|²=1/N.

Moreover, for A⊂Λ the N×N matrix Σ_{a∈A}v_av_a* is the Gram matrix of the functions P_Aγ_l (P_A the projection onto L²_A), so 0≤Σ_{a∈A}v_av_a*≤1.

**1.3 The sets S_τ.** Let A,B⊂Λ be finite and disjoint, A,B∈𝒵_R, A_k={a∈A: a−k∈B}, ρ(A_k)=Σ_{a∈A_k}ρ_a, w(k)=Σ_{a−b=k}ρ(a,b) (a∈A, b∈B), S_τ={k: ρ(A_k)≥τ}. By Section 2.1 of `n132_B2new_blind_reconstruction.md` (only B∈𝒵_R is used there)

 (1.2) #S_τ<⌈2/τ⌉ if N≥R⌈2/τ⌉².

Two counting facts: for a≠a' in A there are at most R integers k with a,a'∈A_k (B∈𝒵_R); for b≠b' in B there are at most R integers k with b+k,b'+k∈A (A∈𝒵_R).

**1.4 Proposition D (from pairs to unions).** *Let J,R∈ℕ and let 𝓛 be a hereditary family such that every Λ∈𝓛 is a disjoint union Λ^{(1)}∪…∪Λ^{(J)} of sets from 𝒵_R with the following property: for every η>0 there are L_1(η),N_1(η)∈ℕ, depending only on η and 𝓛, such that for finite Λ∈𝓛, orthonormal γ_1,…,γ_N∈L²_Λ, N≥N_1(η), and all i<j there is S^{ij}⊂ℤ with #S^{ij}≤L_1(η) and Σ_{k∉S^{ij}}|w_{ij}(k)|²≤η, where w_{ij}(k)=Σ{ρ(a,b): a∈Λ^{(i)}, b∈Λ^{(j)}, a−b=k}. Then 𝓛 is uniform.*

*Proof.* Let m∈(0,1); η_0=η_0(J,m) from (K2); η=(η_0/(4J²))²; L=J²L_1(η); N≥max{N_0(J,R,m,L),N_1(η),16JR/η_0²}. Let Λ∈𝓛 be finite, μ(E)≥m, ϱ̄=(1/N)Σ|γ_l|², S=∪_{i<j}(S^{ij}∪(−S^{ij}))∖{0}, so #S≤L. As in Section 3.2 of that report ϱ̄^(r)=Σ_iw_{ii}(r)+Σ_{i<j}(w_{ij}(r)+conj w_{ij}(−r)), the first sum has ℓ²(ℤ∖{0})-norm ≤(JR/N)^{1/2}≤η_0/4, and the second one has ℓ²(ℤ∖(S∪{0}))-norm ≤J(J−1)η^{1/2}≤η_0/4. So Σ_{r∉S∪{0}}|ϱ̄^(r)|²≤η_0²/4<η_0², and (K2) gives ∫_Eϱ̄>η_0. Hence (K1) applies with N(m)=N, ε(m)=η_0. ∎

## 2. Proposition 12
Let A,B,γ_l,ρ,w,S_τ be as in the statement; so A,B∈𝒵_R are finite and disjoint, A is a Λ(q)-set with constant C, q>6, A≠∅. Then C≥1 (take f=e_a). If q=∞, replace q by 8. Let 0<τ≤1, K=ℤ∖S_τ and x=Σ_{k∈K}|w(k)|². I prove the explicit bound (2.8), which contains the proposition. The restriction to finite Λ is not needed.

**2.1 The block matrix W.** Let 𝓗=ℓ²(B;ℂ^N). For b,b'∈B let

 D(b)=(1/N)Σ_{k∈K; b+k∈A}v_{b+k}v_{b+k}*, W(b,b)=0, W(b,b')=(1/N)Σ_{k∈K; b+k,b'+k∈A}v_{b+k}v_{b'+k}* (b≠b').

(This is the part k∈K of the compression of the matrix function (1/N)α(ξ)α(ξ)*, α=Σ_{a∈A}v_ae_a, to 𝓗; D is its diagonal.) Let X:ℓ²(K)→𝓗, (Xc)_b=Σ_{k∈K; b+k∈A}c_kv_{b+k}. Only finitely many k contribute, and

 (1/N)XX*=D+W ≥ 0, 0≤D(b)≤(1/N)Σ_{a∈A}v_av_a*≤1/N, so W≥−D≥−1/N.

Let v=(v_b)_{b∈B}∈𝓗; ‖v‖²=NΣ_{b∈B}ρ_b≤N. We have (X*v)_k=Σ_b⟨v_b,v_{b+k}⟩=N·conj w(k) for k∈K. Hence

 x=N^{−2}‖X*v‖²=N^{−1}⟨(D+W)v,v⟩ ≤ N^{−1}·(1/N)‖v‖²+N^{−1}κ‖v‖² ≤ 1/N+κ,

 (2.1) x ≤ 1/N+κ, κ:=the largest eigenvalue of W; κ≥0, because trace W=0.

**2.2 Second moment.** For b≠b' the sum W(b,b') has at most R terms, and ‖v_av_{a'}*‖_{HS}²=|v_a|²|v_{a'}|²=N²ρ_aρ_{a'}. So

 (2.2) trace W²=Σ_{b≠b'}‖W(b,b')‖_{HS}² ≤ RΣ_{k∈K}Σ_{b≠b'; b+k,b'+k∈A}ρ_{b+k}ρ_{b'+k} ≤ RΣ_{a≠a'}ρ_aρ_{a'}#{k: a,a'∈A_k} ≤ R².

The negative eigenvalues of W are ≥−1/N, so

 (2.3) κ³ ≤ trace W³+(1/N)trace W² ≤ trace W³+R²/N.

**2.3 Third moment.** Since W(b,b)=0 and v_q*v_p=⟨v_p,v_q⟩=Nρ(p,q),

 (2.4) trace W³=Σ trace(W(b_1,b_2)W(b_2,b_3)W(b_3,b_1))=Σρ(p_2,q_1)ρ(p_3,q_2)ρ(p_1,q_3),

the sum over all (b_1,b_2,b_3,k_1,k_2,k_3) with pairwise different b_i∈B, k_i∈K and

 p_i:=b_i+k_i∈A, q_i:=b_{i+1}+k_i∈A (i mod 3).

We use: p_{i+1}−q_i=k_{i+1}−k_i, p_i−q_i=b_i−b_{i+1}≠0, and p_1+p_2+p_3=q_1+q_2+q_3.

(2.5) *A given six-tuple (p_1,p_2,p_3,q_1,q_2,q_3) comes from at most R systems (b_i,k_i):* (b_1,b_2)∈B² has the difference p_1−q_1≠0, so there are at most R pairs (b_1,b_2); then b_3=b_2−(p_2−q_2) and k_i=p_i−b_i.

*Type 0: k_1=k_2=k_3=k.* Then p_{i+1}=q_i, and the terms are ρ_{b_1+k}ρ_{b_2+k}ρ_{b_3+k}≥0. Their sum is at most Σ_{k∈K}ρ(A_k)Σ_{a≠a'; a,a'∈A_k}ρ_aρ_{a'} ≤ τR, since ρ(A_k)<τ for k∉S_τ and by 1.3.

*Type 1: exactly two of the k_i are equal.* By cyclic symmetry let k_1=k_2=k≠k_3=k' (factor 3). The modulus of the term is ρ_{b_2+k}|ρ(b_3+k',b_3+k)||ρ(b_1+k,b_1+k')|. The sum over b_2 is ≤ρ(A_k)≤1. With 2|st|≤|s|²+|t|² and the symmetry b_1↔b_3 the sum of the rest is at most

 Σ_{(b_1,b_3,k,k')}|ρ(b_1+k,b_1+k')|², b_1≠b_3, k≠k', b_1+k,b_1+k',b_3+k,b_3+k'∈A.

For given a=b_1+k, a'=b_1+k' (a≠a') there are at most R pairs (b_3+k,b_3+k')∈A² with the same difference a−a', and then at most R pairs (b_1,b_3)∈B² with the difference a−(b_3+k)≠0; k,k' are then determined. So this sum is ≤R²Σ_{a,a'}|ρ(a,a')|²≤R²/N. All terms of type 1 together contribute at most 3R²/N.

*Type 2: k_1,k_2,k_3 are pairwise different.* Then p_{i+1}≠q_i for all i. Let T be the sum of the moduli of these terms. By (2.5)

 (2.6) T ≤ RΣ*|ρ(p_2,q_1)||ρ(p_3,q_2)||ρ(p_1,q_3)|,

where Σ* is the sum over all (p_1,p_2,p_3,q_1,q_2,q_3)∈A⁶ with p_1+p_2+p_3=q_1+q_2+q_3 and p_{i+1}≠q_i (i=1,2,3). So far

 (2.7) κ³ ≤ τR+4R²/N+T.

**2.4 The terms of type 2 (here q>6 is used).** For a∈A with ρ_a>0 let v̂_a=v_a/|v_a|; for a,a'∈A let r(a,a')=|⟨v̂_a,v̂_{a'}⟩|∈[0,1], and r(a,a')=0 if ρ_aρ_{a'}=0. Then |ρ(a,a')|=(ρ_aρ_{a'})^{1/2}r(a,a').

*Two auxiliary functions.* Let g=Σ_{a∈A}ρ_a^{1/2}e_a. Then ‖g‖²≤1 and

 (a) Σ_{p_1+p_2+p_3=q_1+q_2+q_3}Π_i(ρ_{p_i}ρ_{q_i})^{1/2}=∫|g|⁶dμ ≤ C⁶, as ‖g‖_6≤‖g‖_q≤C.

Let ω_a=v̂_a⊗conj(v̂_a), a unit vector in the Hilbert space ℂ^N⊗ℂ^N, and f(ξ)=Σ_{a∈A,ρ_a>0}ρ_a^{1/2}ω_ae_a(ξ), Φ=|f|². As ⟨ω_a,ω_{a'}⟩=|⟨v̂_a,v̂_{a'}⟩|²=r(a,a')²,

 Φ=Σ_{a,a'∈A}(ρ_aρ_{a'})^{1/2}r(a,a')²e_{a−a'}, so all Fourier coefficients of Φ are ≥0. Let G=Φ−∫Φ, h(d)=Ĝ(d)≥0.

(b) *‖G‖²≤R/N:* for d≠0 the sum h(d) has at most R terms, so h(d)²≤RΣ_{a−a'=d}ρ_aρ_{a'}r(a,a')⁴≤RΣ_{a−a'=d}|ρ(a,a')|²; sum over d and use (1.1).

(c) *‖G‖_{q/2}≤2C²:* let f_j be the coordinates of f in an orthonormal basis. They are trigonometric polynomials with spectrum in A, so ‖Φ‖_{q/2}≤Σ_j‖|f_j|²‖_{q/2}=Σ_j‖f_j‖_q²≤C²Σ_j‖f_j‖²=C²Σ_{a∈A}ρ_a≤C², and ∫Φ≤1≤C².

As q/2>3, Hölder's inequality gives ‖G‖_3≤‖G‖^{1−θ}‖G‖_{q/2}^{θ} with θ=q/(3(q−4))∈(0,1). So

 ε_N:=(R/N)^{3(1−θ)/2}(2C²)^{3θ} ≥ ‖G‖_3³ ≥ ∫G³=Σ_{d_1+d_2+d_3=0; d_i≠0}h(d_1)h(d_2)h(d_3), and ε_N→0 for N→∞.

*Splitting by the correlations.* Let 0<δ≤1 and consider a term of Σ* in (2.6) with r_1=r(p_2,q_1), r_2=r(p_3,q_2), r_3=r(p_1,q_3). If some r_i<δ, the term is ≤δΠ_i(ρ_{p_i}ρ_{q_i})^{1/2}, and by (a) these terms have a sum ≤δC⁶. If all r_i≥δ, then r_i≤r_i²/δ, and the term is ≤δ^{−3}Π_i(ρ_{p_i}ρ_{q_i})^{1/2}r_1²r_2²r_3². The differences d_1=p_2−q_1, d_2=p_3−q_2, d_3=p_1−q_3 are ≠0 and have the sum 0; since all h(d)≥0, these terms have a sum ≤δ^{−3}∫G³≤δ^{−3}ε_N. Therefore T≤R(δC⁶+δ^{−3}ε_N) for every δ∈(0,1].

**2.5 Conclusion.** With (2.1), (2.7): for all N≥1, 0<τ≤1, 0<δ≤1

 (2.8) Σ_{k∉S_τ}|w(k)|² ≤ 1/N+(τR+4R²/N+R(δC⁶+δ^{−3}ε_N))^{1/3}.

Let η>0; we may assume η≤1. Choose first τ=min{1,η³/(64R)} and δ=min{1,η³/(64RC⁶)}, and then N_1=N_1(η,R,q,C) such that 1/N≤η/4, 4R²/N≤η³/64 and Rδ^{−3}ε_N≤η³/64 for N≥N_1. Then the bracket is ≤η³/16, and the right side of (2.8) is ≤η/4+η/2<η. ∎

## 3. Theorem 8
Let J,R∈ℕ, q>6, C<∞, and let 𝓛 be the family of all unions Λ^{(1)}∪…∪Λ^{(J)}, where Λ^{(1)},…,Λ^{(J−1)}∈𝒵_R are Λ(q)-sets with constant C and Λ^{(J)}∈𝒵_R (∅ is allowed).

*Hereditary, disjoint.* A subset of a set in 𝒵_R is in 𝒵_R, and a subset of a Λ(q)-set with constant C is a Λ(q)-set with constant C. So 𝓛 is hereditary, and replacing Λ^{(j)} by Λ^{(j)}∖∪_{i<j}Λ^{(i)} we may assume that the sets are pairwise disjoint.

*The hypothesis of Proposition D.* Let η>0, and let τ=τ(η) and N_1=N_1(η,R,q,C) be the numbers of Proposition 12 (Section 2.5). Put L_1(η)=⌈2/τ⌉ and N_1(η)=max{N_1,R⌈2/τ⌉²}. Let Λ∈𝓛 be finite, γ_1,…,γ_N∈L²_Λ orthonormal, N≥N_1(η), and i<j. Then i≤J−1, so A:=Λ^{(i)}∈𝒵_R is a Λ(q)-set with constant C, B:=Λ^{(j)}∈𝒵_R, and A∩B=∅. (If A or B is empty, then w_{ij}=0.) Let S^{ij}=S_τ for this pair. By (1.2) #S^{ij}≤L_1(η), and by Proposition 12 Σ_{k∉S^{ij}}|w_{ij}(k)|²≤η.

So Proposition D applies, and 𝓛 is uniform: for every m∈(0,1] sup{C(E,Λ): Λ∈𝓛, μ(E)≥m}<∞, with a bound that depends only on m,J,R,q,C. ∎

*Remark.* The last set Λ^{(J)} is never used as the set A; it only has to be in 𝒵_R. If two sets were arbitrary in 𝒵_R, the pair of these two sets would have no Λ(q)-set, and Proposition 12 would not apply.

## 4. Theorem 7
Below [B2] is `n132_B2new_blind_reconstruction.md`, Section 2. A B_2-set is the same as a set in 𝒵_1. So for b∼b' the pair (a,a')∈A² with b−b'=a−a' is unique, and the a_ij are well defined. Whether a triangle is proper does not depend on the order of its points: a cyclic shift permutes the elements of the two sets, a reflection exchanges the two sets.

**Proposition 4.1.** *Let A,B⊂Λ be finite and disjoint, A a B_2-set, B∈𝒵_R, and let every pair of points of B lie in at most H proper triangles. Then for all N≥1, 0<τ≤1 (γ_l, w, S_τ as in 1.3)*

 Σ_{k∉S_τ}|w(k)|² ≤ (R(τ+(H+2)/N))^{1/3}+1/N.

*Proof.* We use the proof of Proposition 6 in [B2]. The parts 2.2–2.4 there use only A∈𝒵_1 and B∈𝒵_R. They give Σ_{k∈K}|w(k)|²≤1/N+y, and if y>0, y³≤κ³≤trace Z³+R/N, where Z is the Hermitian matrix with Z(b,b)=0 and Z(b,b')=Y(b,k)·conj Y(b',k) for the only k∈K with b+k,b'+k∈A (0 if there is none), and

 |Y(b,k)|²≤ρ_{b+k}, |Y(b,k)|²≤1/N, trace Z²≤R.

trace Z³ is the sum of ΠY(b_i,k_i)conj Y(b_{i+1},k_i) over all systems with different b_1,b_2,b_3, k_i∈K, p_i=b_i+k_i∈A, q_i=b_{i+1}+k_i∈A. Here b_i−b_{i+1}=p_i−q_i, so b_1∼b_2∼b_3∼b_1 is a triangle with {a_12,a_23,a_31}={p_1,p_2,p_3} and {a_21,a_32,a_13}={q_1,q_2,q_3}.

*Non-proper triangles.* Then p_i=q_j for some i,j. Since Σp_i=Σq_i, the two other p's and the two other q's have equal sums, and A is a B_2-set; so {p_1,p_2,p_3}={q_1,q_2,q_3} as multisets. This is exactly the situation of 2.5 in [B2] (the only place where B_3 was used). The estimates of the two cases there use only A∈𝒵_1, B∈𝒵_R, k_i∉S_τ, and give together at most R(τ+1/N).

*Proper triangles.* |Z(b,b')|≤1/N for all b,b'. The sum of the moduli over all ordered triples that form a proper triangle is at most

 (1/N)Σ|Z(b_1,b_2)||Z(b_2,b_3)| ≤ (1/2N)Σ(|Z(b_1,b_2)|²+|Z(b_2,b_3)|²) ≤ (1/N)·H·trace Z² ≤ HR/N,

because for given (b_1,b_2) there are at most H points b_3, and for given (b_2,b_3) at most H points b_1.

So trace Z³≤R(τ+(H+1)/N) and y³≤R(τ+(H+2)/N). ∎

**Proof of Theorem 7.** Let 𝓛 be the family in question. *It is hereditary:* let Λ_1'⊂Λ_1, Λ_2'⊂Λ_2. Then Λ_1' is a B_2-set and Λ_2'∈𝒵_R. If b∼b' for (Λ_1',Λ_2'), then b∼b' for (Λ_1,Λ_2) with the same a,a' (uniqueness in Λ_1). So proper triangles for (Λ_1',Λ_2') are proper triangles for (Λ_1,Λ_2), and the bound H remains true. In particular we may replace Λ_2 by Λ_2∖Λ_1 and assume that the sets are disjoint. *Proposition D applies with J=2* (Λ_1∈𝒵_1⊂𝒵_R): for η∈(0,1] take τ=min{1,η³/(16R)}, L_1(η)=⌈2/τ⌉, N_1(η)≥R⌈2/τ⌉² so large that R(H+2)/N≤η³/16 and 1/N≤η/2 for N≥N_1(η), and S^{12}=S_τ. By (1.2) #S_τ≤L_1(η), and by Proposition 4.1 Σ_{k∉S_τ}|w(k)|²≤(η³/8)^{1/3}+η/2=η. So 𝓛 is uniform; the bound depends only on m,R,H. ∎

## 5. Corollary 11
Let Λ_1 be a B_2-set as in Theorem 7 and suppose that for every ordered pair a≠a' in Λ_1 there are at most H relations

 (5.1) a+x+y=a'+z+w, x,y,z,w∈Λ_1, {a,x,y}∩{a',z,w}=∅,

where relations that differ only by the order of x,y or of z,w count once. (If they are counted as ordered quadruples (x,y,z,w), the proof gives H instead of 4H.) *Then for every set Λ_2 every pair in Λ_2 lies in at most 4H proper triangles.*

*Proof.* Let b_1≠b_2 in Λ_2. If b_1≁b_2, no triangle contains both. Otherwise b_1−b_2=a_12−a_21 with a unique pair a:=a_12, a':=a_21, a≠a'. Let b_3 be the third point of a proper triangle, b_2−b_3=a_23−a_32, b_3−b_1=a_31−a_13. Adding the three equations we get a_12+a_23+a_31=a_21+a_32+a_13. So (x,y,z,w)=(a_23,a_31,a_32,a_13) satisfies (5.1); the condition of disjointness is the definition of a proper triangle. The point b_3=b_2−x+z is determined by (x,y,z,w). Every relation (5.1) gives at most 4 ordered quadruples (x,y,z,w). So there are at most 4H points b_3. ∎

Hence, by Theorem 7 with 4H: for fixed R,H the family of all Λ_1∪Λ_2, Λ_1 a B_2-set with the property (5.1), Λ_2∈𝒵_R arbitrary, is uniform. The condition is one on Λ_1 only. For a B_3-set Λ_1 there is no relation (5.1) at all, because {a,x,y}={a',z,w} would follow.

## 6. Lemma 13
Let (ζ,ζ') be a circular complex Gaussian vector, E|ζ|²=E|ζ'|²=1, c=Eζ·conj ζ', r=|c|∈[0,1], u=|ζ|², u'=|ζ'|², P_t(r)=ℙ(u≥t,u'≥t), t≥0. *Claim:*

 (6.1) P_t(r)=e^{−2t}+r²t²e^{−2t}+Σ_{n≥2}r^{2n}φ_n(t)², φ_n(t) real, with e^{−2t}+t²e^{−2t}+Σ_{n≥2}φ_n(t)²=e^{−t}.

*(6.1) implies the lemma.* All terms are ≥0, so P_t(r) is nondecreasing in r and P_t(r)≥e^{−2t}. For n≥1 r^{2n}≤r², so P_t(r)≤e^{−2t}+r²(e^{−t}−e^{−2t})≤e^{−2t}+r²e^{−t}. And e^{2t}P_t(δ)≥1+δ²t²→∞ for t→∞, δ∈(0,1).

*Proof of (6.1).*

(a) *Laplace transform.* For λ,λ'≥0, D=diag(λ,λ'), Σ the covariance matrix of (ζ,ζ'): λu+λ'u'=|D^{1/2}(ζ,ζ')|². The vector D^{1/2}(ζ,ζ') is circular Gaussian with covariance D^{1/2}ΣD^{1/2}; in an eigenbasis its coordinates are independent, and |·|² of a circular Gaussian variable of variance σ has the Laplace transform 1/(1+σ) at 1. So

 E e^{−λu−λ'u'}=1/det(1+D^{1/2}ΣD^{1/2})=1/((1+λ)(1+λ')−r²λλ').

(b) *Laguerre polynomials.* Let H=L²([0,∞),e^{−u}du), and let L_0=1, L_1(u)=1−u, L_2,… be the Laguerre polynomials, an orthonormal basis of H. For 0≤s<1 G_s(u):=(1−s)^{−1}e^{−su/(1−s)}=Σ_ns^nL_n(u), and the series converges in H. Each of u,u' has the density e^{−u}, so by Cauchy–Schwarz (φ,ψ)↦Eφ(u)ψ(u') is a bounded bilinear form on H. With λ=s/(1−s), λ'=s'/(1−s') in (a), where 1+λ=1/(1−s) and 1+λ'=1/(1−s'),

 Σ_{n,m}s^ns'^mE L_n(u)L_m(u')=E G_s(u)G_{s'}(u')=1/(1−r²ss')=Σ_nr^{2n}s^ns'^n for 0≤s,s'<1.

Comparing coefficients, E L_n(u)L_m(u')=r^{2n} if n=m, and 0 if n≠m. So for real φ∈H with φ_n=∫_0^∞φL_ne^{−u}du

 Eφ(u)φ(u')=Σ_{n≥0}r^{2n}φ_n².

(c) Take φ=1_{[t,∞)}. The left side is P_t(r). φ_0=∫_t^∞e^{−u}du=e^{−t}, φ_1=∫_t^∞(1−u)e^{−u}du=e^{−t}−(t+1)e^{−t}=−te^{−t}, and Σφ_n²=‖φ‖_H²=e^{−t}. This is (6.1). ∎

## 7. Constants, uniformity, remarks
**7.1 Order of the constants.**

| result | order of choice |
|---|---|
| Proposition 12 | η,R,q,C → τ=min{1,η³/(64R)}, δ=min{1,η³/(64RC⁶)} → N_1 (from 1/N, 4R²/N, Rδ^{−3}ε_N) |
| Proposition D | J,m → η_0 (K2) → η=(η_0/(4J²))² → L_1(η), L=J²L_1(η) → N ≥ N_0(J,R,m,L), N_1(η), 16JR/η_0² → ε(m)=η_0 → (K1) |
| Theorem 8 | J,R,q,C,m → η → τ → L_1=⌈2/τ⌉, N_1(η) → Proposition D |
| Theorem 7 | R,H,m → η → τ=min{1,η³/(16R)} → L_1=⌈2/τ⌉, N_1(η) → Proposition D |

It is essential that η_0 does not depend on L: τ, and with it the size of the exceptional sets S_τ, is chosen after η_0.

**7.2 Uniformity in the spectra.** In (2.8) A and B enter only through R, C, q; the numbers #A, #B do not occur. The sets S_τ depend on the spectra and the γ_l, but #S_τ<⌈2/τ⌉. Infinite spectra are covered by (K1).

**7.3 Where the hypotheses are used.** A∈𝒵_R: (2.2), type 1, ‖G‖²≤R/N. B∈𝒵_R: (1.2), (2.2), type 0, type 1, (2.5). Λ(6) for A: the terms with a small correlation. **q>6 is used at one place only:** ‖G‖_3→0. For q=6 one knows only ‖G‖→0 and ‖G‖_3≤2C², so this proof does not give the case q=6 (I do not claim that it is false).

**7.4 Lemma 13 is not needed for Theorem 8.** The hints in the statements file suggest a function F built from thresholded Gaussian vectors. I use instead the function Φ=|Σρ_a^{1/2}(v̂_a⊗conj v̂_a)e_a|². It also is ≥0 with Fourier coefficients ≥0, its weights are r² instead of P_t(r), and the terms with r<δ are estimated by δ∫|g|⁶. So Lemma 13 is proved in Section 6 as a separate statement, but nothing else depends on it.

**7.5 Consequences (mine).** For h≥4 a B_h-set is a B_4-set, hence a Λ(8)-set with the constant (4!)^{1/8}: expand α⁴ as in (F3) of `n132_6B_blind_reconstruction.md`. So Theorem 8 contains all unions of J−1 B_4-sets and one set from 𝒵_R. For B_3-sets, which are only known to be Λ(6)-sets in this way, use Theorem 7 (J=2, no proper triangles) or Theorem 5 in Section 3 of `n132_B2new_blind_reconstruction.md`.

**7.6 Scope.** The task names Corollaries 10 and 11. The statements file contains Corollary 11, but no Corollary 10; this report says nothing about it.

**7.7 Checks.** Degenerate cases: A or B empty; K without contributing k; ρ_a=0 (then r=0); q=∞; J=1 in Proposition D (no mixed terms); H=0. Numerical tests on small random examples, not part of the proofs: (2.1), (2.2), W≥−1/N, the identity (2.4) (129 174 terms of type 2), the bounds for the types 0, 1, 2; the bounds for proper and non-proper triangles (10 835 proper triangles, H computed exactly); (6.1) against a simulation. All agree.
