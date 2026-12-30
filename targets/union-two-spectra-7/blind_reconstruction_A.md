Curated by Paata Ivanisvili

# N132 (A5v2, fourth addendum): blind reconstruction, level 1

Input: `blind_inputs/n132_A5v2_blind_statements.md` (md5 cec0939876fcf8f73803532a740cff4e). Also read, as allowed: `n132_A5_blind_reconstruction.md` (md5 67fa3f56022ffb1eb85aa1c016b48a3c). Not opened: the constructor's text and all audits.
Started 30 December 2026, 04:52 (Pacific time).

## 0. Verdicts
Both new claims are proved as stated, at level 1 (statements only). Completed 30 December 2026, 04:55 (Pacific time).

| claim | verdict | section | main idea |
|---|---|---|---|
| S13 (fourth addendum) | PROVED, complete proof written out | 4 | two points in different components of G have a difference r with M(r)≤T, so every r occurs at most 2R+2T times between different components; then S7 |
| S14 (fourth addendum) | PROVED, complete proof written out | 5 | the components of G lie in the sets A_c∪B_c, which are in 𝒵_{2R+2T'}; then S13 |
| S7, S2 (used here; already proved by the other reader) | PROVED again, by a different route | 3 | average over N orthonormal functions, then Lemma R (Section 2) |

## 1. Scope: which claims are new
The file contains S1–S14. Without the paragraphs S13, S14 it has the md5 12635f403ec440cb19b85d0d4ad78c7c, and without S12–S14 the md5 9d7aecc9a88526277df19c85dcc3b633. These are the two files that the other blind reader proved (S1–S11 and S12, all PROVED at level 1). So S1–S12 are literally the same statements as there, and **the new statements in the file are exactly S13 and S14**.

The names "Theorem 15, Corollaries 16, 17" do not occur in the statements file. If they are three different statements, the third one is not in the file, and this report says nothing about it.

The proofs below are complete and do not use the other report: S13 and S14 follow from the cluster statement S7 and from S2, and I prove both again by a different route (averages over N orthonormal functions instead of subspaces of bounded codimension; no inequality of Turan and Nazarov is used).

Notation as in the statements file. f^(k) is the k-th Fourier coefficient; for C⊂Λ and f∈L²_Λ the *part of f on C* is Σ_{λ∈C}f^(λ)e_λ. P_Λ is the orthogonal projection onto L²_Λ.

## 2. The reduction lemma
**Lemma R.** *Let 𝓛 be a non-empty family of subsets of ℤ. Suppose that for every m∈(0,1) there are N(m)∈ℕ and ε(m)>0 such that*

 (2.1) (1/N)Σ_{l=1}^{N}∫_E|γ_l|²dμ ≥ ε(m), N=N(m),

*for all Λ∈𝓛, all E with μ(E)≥m and all orthonormal γ_1,…,γ_N∈L²_Λ. Then 𝓛 is uniform, and c_𝓛(m) is bounded from below by a positive number that depends only on m and the functions N(·), ε(·).*

*Proof.* (The argument is the one of Lemma 3.1 in `paper/zygmund-union-transfer/main.tex`; I wrote it out in `n132_6B_blind_reconstruction.md`, Section 1.3, and repeat it.) c_𝓛(1)=1. For m∈(0,1) let 𝔓(m,d) be the statement: for every ε'>0 there are Λ∈𝓛, E with μ(E)≥m and a subspace V⊂L²_Λ, dim V=d, with ∫_E|v|²≤ε'‖v‖² for all v∈V. 𝔓(m,0) is true; 𝔓(m,d) implies 𝔓(m,d') for d'<d and 𝔓(m',d) for m'<m. 𝔓(m,N(m)) is false: an orthonormal basis of V would contradict (2.1) if ε'<ε(m). So d(m)=max{d: 𝔓(m,d)}≤N(m)−1, and d is nonincreasing. If d(m)=0, then 𝔓(m,1) is false, which says c_𝓛(m)>0. We show d=0 on (0,1).

*Step 1: d(m)=0 for m close to 1.* Otherwise d≥1 on (0,1), and by 𝔓(1−1/n,1) there are for n≥2: Λ_n∈𝓛, f_n∈L²_{Λ_n}, ‖f_n‖=1, and E_n with σ_n=μ(F_n)≤1/n, F_n=𝕋∖E_n, ∫_{E_n}|f_n|²≤1/n. Let N=N(½) and ψ_n(s)=∫_{F_n−s}|f_n|²dμ. By Fubini ∫ψ_n=σ_n, so ψ_n≤σ_n^{1/2} outside a set of measure ≤σ_n^{1/2}. Let t_1,…,t_N be independent and uniformly distributed; then t_i−t_j (i≠j) is uniformly distributed. So if N²σ_n^{1/2}<1, we can fix t_1,…,t_N with ψ_n(t_i−t_j)≤σ_n^{1/2} for all i≠j. Let f_{n,j}=f_n(·+t_j)∈L²_{Λ_n}; then ∫_{E_n−t_j}|f_{n,j}|²≤1/n. For i≠j we split 𝕋=(E_n−t_i)∪(F_n−t_i):

 |⟨f_{n,i},f_{n,j}⟩| ≤ n^{−1/2}+(∫_{F_n−t_i}|f_n(x+t_j)|²dμ(x))^{1/2}=n^{−1/2}+ψ_n(t_i−t_j)^{1/2} → 0.

So the Gram matrix 𝔊_n=(⟨f_{n,j},f_{n,i}⟩)_{i,j} tends to the unit matrix, and for large n the functions γ_l=Σ_j(𝔊_n^{−1/2})_{jl}f_{n,j} are orthonormal elements of L²_{Λ_n} with coefficients of modulus ≤2. The set E*=∩_j(E_n−t_j) has measure ≥1−N/n≥½ for large n, and ∫_{E*}|γ_l|²≤4N²/n→0. This contradicts (2.1) for m=½.

*Step 2: gain of measure.* Suppose d is not 0 on (0,1), and let b=sup{m: d(m)≥1}. By Step 1 0<b<1, and d=0 on (b,1). As d is nonincreasing with values in ℕ∪{0}, there are a∈(0,b) and d_0≥1 with d=d_0 on (a,b). Put c=(a+b)/2, δ=min{(b−a)/4,(b−b²)/2}>0. Choose m_n∈(a,b), m_n→b, and by 𝔓(m_n,d_0) sets Λ_n∈𝓛, E_n with μ(E_n)≥m_n and V_n⊂L²_{Λ_n}, dim V_n=d_0, ∫_{E_n}|v|²≤‖v‖²/n on V_n. Then μ(E_n)→b; otherwise μ(E_n)≥b+κ for some κ∈(0,1−b) and infinitely many n, and 𝔓(b+κ,d_0) would hold, against d=0 on (b,1).

The function t↦μ(E_n∩(E_n−t)) is continuous, equals μ(E_n) at 0, and has mean μ(E_n)²<μ(E_n)−δ for large n. So there is t_n such that E_n'=E_n∩(E_n−t_n) has the measure μ(E_n)−δ, which is >c for large n. Let V_n'={v(·+t_n): v∈V_n}⊂L²_{Λ_n}; then ∫_{E_n−t_n}|w|²≤‖w‖²/n on V_n'.

*κ_n:=max{dist(w,V_n): w∈V_n', ‖w‖=1}→0.* If not, there are κ>0 and infinitely many n with w_n∈V_n', ‖w_n‖=1, dist(w_n,V_n)≥κ. For u=v+zw_n (v∈V_n, z∈ℂ): |z|κ≤‖u‖, ‖v‖≤(1+1/κ)‖u‖, so

 (∫_{E_n'}|u|²)^{1/2} ≤ n^{−1/2}(‖v‖+|z|) ≤ n^{−1/2}(1+2/κ)‖u‖ on V_n⊕ℂw_n.

This space has dimension d_0+1 and μ(E_n')>c, so 𝔓(c,d_0+1) holds, against d(c)=d_0.

Let κ_n<1 and let Π be the orthogonal projection onto V_n. On V_n' we have ‖Πw‖≥(1−κ_n)‖w‖, so Π: V_n'→V_n is injective, hence bijective. For v∈V_n, ‖v‖=1, take w∈V_n' with Πw=v. Then ‖w‖≤1/(1−κ_n), ‖v−w‖≤κ_n/(1−κ_n), and

 (∫_{E_n−t_n}|v|²)^{1/2} ≤ (κ_n+n^{−1/2})/(1−κ_n) → 0 uniformly in v.

So the unit vectors of V_n are uniformly small on E_n∪(E_n−t_n), whose measure is 2μ(E_n)−μ(E_n')=μ(E_n)+δ>b+δ/2 for large n. Hence 𝔓(b+δ/2,d_0) holds with b<b+δ/2<1, against d=0 on (b,1). So d=0 on (0,1).

*Dependence.* Let 𝓛* be the family of all Λ⊂ℤ that satisfy (2.1) for all m∈(0,1) with the given functions N(·), ε(·). It is determined by N(·), ε(·), it contains 𝓛, and it is uniform by what was proved. So c_𝓛(m)≥c_{𝓛*}(m)>0. ∎

## 3. Unions of clusters (S7, S2) with my own proof
**Proposition 3.1 (= S7, with the constants needed below).** *Let 𝓜 be uniform, K∈ℕ, and let 𝓒(𝓜,K) be the family of all Λ⊂ℤ that are disjoint unions of (finitely or infinitely many) sets C_α such that every C_α lies in a translate of a member of 𝓜 and every r≠0 has at most K representations r=λ−λ' with λ,λ' in two different sets C_α. Then 𝓒(𝓜,K) is uniform. More exactly, (2.1) holds with ε(m)=c_𝓜(m)/2 and N(m)=⌈4K/c_𝓜(m)²⌉.*

*Proof.* We may assume that 𝓜 contains a set ≠∅ (otherwise 𝓒(𝓜,K) contains at most the set ∅). Let Λ=⊔_αC_α∈𝓒(𝓜,K), m∈(0,1), μ(E)≥m, c=c_𝓜(m)≤1, t(r)=(1_E)^(r). The operator P_Λ1_EP_Λ on L²_Λ has in the basis (e_λ)_{λ∈Λ} the matrix t(λ−λ'). Let T be the operator whose matrix has the entries t(λ−λ') if λ,λ' lie in two different sets C_α, and 0 otherwise. As every r≠0 occurs at most K times,

 (3.1) ‖T‖_{HS}² ≤ KΣ_{r≠0}|t(r)|² ≤ Kμ(E) ≤ K.

So T is bounded, and D=P_Λ1_EP_Λ−T is bounded and block diagonal; its block on C_α is the matrix of P_{C_α}1_EP_{C_α}. For f∈L²_Λ let f_α be the part of f on C_α. Then f=Σ_αf_α in L², and (first for finitely many α, then by continuity)

 (3.2) ∫_E|f|²dμ = ⟨Df,f⟩+⟨Tf,f⟩ = Σ_α∫_E|f_α|²dμ+⟨Tf,f⟩.

Let C_α⊂n_α+Γ_α with Γ_α∈𝓜. Then e_{−n_α}f_α∈L²_{Γ_α}, and ∫_E|f_α|²=∫_E|e_{−n_α}f_α|²≥c‖f_α‖². So Σ_α∫_E|f_α|²≥c‖f‖². For orthonormal γ_1,…,γ_N∈L²_Λ we get, by Cauchy–Schwarz and Σ_l|⟨Tγ_l,γ_l⟩|²≤‖T‖_{HS}²≤K,

 (1/N)Σ_l∫_E|γ_l|²dμ ≥ c−(1/N)Σ_l|⟨Tγ_l,γ_l⟩| ≥ c−(K/N)^{1/2} ≥ c/2 if N≥4K/c².

This is (2.1) with N(m), ε(m) as stated. Lemma R gives the assertion. ∎

**Corollary 3.2 (= S2).** *𝒵_R is uniform for every R∈ℕ.* The family {{0}} is uniform, with c(m)=m, because ∫_E|a|²=μ(E)|a|² for constants a. For Λ∈𝒵_R take the sets C_λ={λ}=λ+{0}: every r≠0 has at most R representations. So 𝒵_R⊂𝓒({{0}},R), and a non-empty subfamily of a uniform family is uniform. ∎

## 4. S13
**Theorem 4.1 (= S13).** *Let Λ_1,Λ_2⊂ℤ be disjoint, R(Λ_j)≤R, M(k)=#{(a,b)∈Λ_1×Λ_2: a−b=k}, T∈ℕ, and let G be the graph on Λ_1∪Λ_2 whose edges are the pairs {a,b}, (a,b)∈Λ_1×Λ_2, with M(a−b)>T. If the vertex set of every connected component of G lies in a translate of a member of the uniform family 𝓜, then Λ_1∪Λ_2∈𝓒(𝓜,2R+2T). Hence C(E,Λ_1∪Λ_2)≤Φ(μ(E)) for μ(E)>0, with Φ=1/c_{𝓒(𝓜,2R+2T)}, which depends only on R,T,𝓜.*

*Proof.* Let C_α be the vertex sets of the connected components of G (an isolated vertex is a component). They are disjoint and their union is Λ:=Λ_1∪Λ_2. Let r≠0. We count the pairs (λ,λ')∈Λ² with λ−λ'=r and λ,λ' in **different** components.

(1) λ,λ'∈Λ_1: at most R pairs, as R(Λ_1)≤R.

(2) λ,λ'∈Λ_2: at most R pairs, as R(Λ_2)≤R.

(3) λ∈Λ_1, λ'∈Λ_2. If there is no such pair, the number is 0. If there is one, then {λ,λ'} is not an edge of G, because the two ends of an edge lie in the same component; so M(r)=M(λ−λ')≤T. By the definition of M(r) there are at most M(r)≤T pairs in Λ_1×Λ_2 with the difference r at all.

(4) λ∈Λ_2, λ'∈Λ_1. Then λ'−λ=−r, and (3) for −r gives at most T pairs.

So every r≠0 has at most K:=2R+2T representations r=λ−λ' with λ,λ' in two different sets C_α. By assumption each C_α lies in a translate of a member of 𝓜. So Λ∈𝓒(𝓜,K), and this family is uniform by Proposition 3.1. For f∈L²_Λ and μ(E)>0 we get ∫_E|f|²dμ≥c_{𝓒(𝓜,K)}(μ(E))‖f‖², which is the assertion. The number c_{𝓒(𝓜,K)}(m) depends only on m, c_𝓜 and K: by Proposition 3.1 the functions N(·), ε(·) in Lemma R depend only on c_𝓜 and K. ∎

Λ_1 and Λ_2 may be infinite, and the components may be infinite and infinitely many.

## 5. S14
**Theorem 5.1 (= S14).** *Let Λ_1=⊔_{c∈I}A_c and Λ_2=⊔_{c∈I}B_c be disjoint, R(Λ_j)≤R, and suppose (i) M(a−b)≤T for a∈A_c, b∈B_{c'}, c≠c'; (ii) for every c every k has at most T' representations k=a−b with a∈A_c, b∈B_c. Then C(E,Λ_1∪Λ_2)≤Φ(μ(E)) for μ(E)>0, where Φ depends only on R,T,T'.*

*Proof.* Let C_c=A_c∪B_c (c∈I). These sets are disjoint and their union is Λ_1∪Λ_2.

*Each C_c is in 𝒵_{R''} with R''=2R+2T'.* Let r≠0. The pairs (λ,λ')∈C_c² with λ−λ'=r lie in A_c² (at most R), in B_c² (at most R), in A_c×B_c (at most T' by (ii)), or in B_c×A_c (then λ'−λ=−r with λ'∈A_c, λ∈B_c, at most T' by (ii)).

*The components of G.* Let G be the graph of S13 for Λ_1,Λ_2,T. By (i) an edge {a,b} (M(a−b)>T) with a∈A_c has b∈B_c. So no edge joins two different sets C_c, and every connected component of G lies in one set C_c, i.e. in a member of 𝒵_{R''}. This family is uniform by Corollary 3.2.

Theorem 4.1 with 𝓜=𝒵_{R''} gives Λ_1∪Λ_2∈𝓒(𝒵_{2R+2T'},2R+2T) and the assertion with Φ=1/c_{𝓒(𝒵_{2R+2T'},2R+2T)}. ∎

## 6. Constants, uniformity, remarks
**6.1 Order of the constants.**

| claim | order of choice |
|---|---|
| S13 | R,T,𝓜 → K=2R+2T → for every m∈(0,1): c=c_𝓜(m), N(m)=⌈4K/c²⌉, ε(m)=c/2 → Lemma R → Φ |
| S14 | R,T,T' → R''=2R+2T' → c_{𝒵_{R''}} (Corollary 3.2: N=⌈4R''/m²⌉, ε=m/2, Lemma R) → S13 with 𝓜=𝒵_{R''}, K=2R+2T → Φ |

**6.2 Uniformity in the spectra.** The sets Λ_1, Λ_2 enter only through K and through "each component lies in a translate of a member of 𝓜". The number and the size of the components, the numbers n_α and the members Γ_α do not enter. Φ is not explicit (Lemma R is a compactness argument).

**6.3 Where the hypotheses enter.** R(Λ_j)≤R: cases (1), (2) of 4.1. The definition of G by M(a−b)>T: case (3). Uniformity of 𝓜: the lower bound for Σ_α∫_E|f_α|². In S14, (i) keeps the components inside the sets C_c, and (ii) gives C_c∈𝒵_{2R+2T'}. Disjointness of Λ_1 and Λ_2 is used only to have a partition into the sets C_α.

**6.4 What the new claims contain.** S13 is a special case of S7 (K=2R+2T), and S14 is a special case of S13. So the analytic content is S7; the rest is counting.

**6.5 Additions (mine; the proofs are the same).**

(a) *J sets.* Let Λ=⊔_{j≤J}Λ^{(j)}, R(Λ^{(j)})≤R, M_{ij}(k)=#{(λ,λ')∈Λ^{(i)}×Λ^{(j)}: λ−λ'=k}, and join λ∈Λ^{(i)}, λ'∈Λ^{(j)}, i≠j, if M_{ij}(λ−λ')>T (this is symmetric, since M_{ij}(k)=M_{ji}(−k)). If every component lies in a translate of a member of 𝓜, then Λ∈𝓒(𝓜,JR+J(J−1)T).

(b) *Components with at most n points.* A set with n points is in 𝒵_n. So S13 with 𝓜=𝒵_n gives a bound that depends only on R,T,n.

(c) *Form for bad sequences (as S6).* Let Λ_1^{(n)},Λ_2^{(n)} be disjoint, R(Λ_j^{(n)})≤R, μ(E_n)≥m>0 and C(E_n,Λ_1^{(n)}∪Λ_2^{(n)})→∞. Then for every T the numbers sup{R(C): C a component of the graph G_T^{(n)}} tend to ∞. Otherwise they are ≤R' for infinitely many n, and S13 with 𝓜=𝒵_{R'} bounds C(E_n,·) for these n.

**6.6 Checks.** Degenerate cases: G without edges (all components are points: this is S3 with 𝒦_T=∅), G connected (then the hypothesis says that Λ_1∪Λ_2 itself lies in a translate of a member of 𝓜), Λ_1=∅ or Λ_2=∅, infinitely many infinite components (boundedness of D in Section 3), A_c=∅ or B_c=∅. A small program tested the two counting steps on 11 964 random examples: at most 2R+2T representations in different components (the value 2R+2T occurs), and R(C)≤2R+2T' for the components C. This is not part of the proof.
