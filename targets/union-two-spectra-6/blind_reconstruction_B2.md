Curated by Paata Ivanisvili

# N132 (B2new): blind reconstruction, level 1

Input: `blind_inputs/n132_B2new_blind_statements.md` (md5 40db99a80808dcc82ec212a69eed9d33). Allowed tools in `paper/zygmund-union-transfer/main.tex`: the reduction lemma (Section "From many functions to one function") and the proposition "The density is not close to a polynomial with few frequencies", with their proofs. Nothing else about this problem is opened.
Started 30 December 2026, 02:48 (Pacific time).

## 0. Verdicts
Both claims are proved as stated, at level 1 (statements only). Completed and re-read 30 December 2026, 02:57 (Pacific time).

| claim | verdict | section | main idea |
|---|---|---|---|
| Theorem 5 | PROVED | 3 | if N orthonormal functions are small on E, the density ρ̄ has almost all its nonconstant Fourier mass on boundedly many frequencies (Proposition 6 for each pair of sets), which (T2) forbids; then (T1) |
| Proposition 6 | PROVED (with the better term 2/N instead of 2N^{−1/2}) | 2 | Σ|w(k)|²≤1/N+⟨Zu,u⟩ for a matrix Z on B×B with zero diagonal, trace Z²≤R; the B_3-property leaves only two types of hexagons in trace Z³≤R(τ+1/N) |

## 1. Notation and tools
**1.1 Notation.** ‖·‖ is the norm of L²(𝕋), L²_Λ={f∈L²: spec f⊂Λ}. A family 𝓛 of subsets of ℤ is *uniform* if there is a function c_𝓛:(0,1]→(0,1] with ∫_E|f|²dμ≥c_𝓛(μ(E))‖f‖² for all Λ∈𝓛, f∈L²_Λ and all E with μ(E)>0. The claim of Theorem 5 is that a certain family is uniform (F_{J,R}=1/c_𝓛).

*B_3-sets are in 𝒵_1.* Let A be a B_3-set and a−a'=c−c'≠0 with a,a',c,c'∈A. Then a+c'+c'=c+a'+c' and B_3 gives {a,c',c'}={c,a',c'} as multisets, so {a,c'}={c,a'}; as a≠a', we get a=c, a'=c'. Subsets of B_3-sets are B_3-sets, subsets of sets in 𝒵_R are in 𝒵_R, and 𝒵_1⊂𝒵_R.

**1.2 The two tools (quoted from the paper).**

(T1) *Reduction lemma.* Let 𝓛 be hereditary (closed under subsets). Suppose that for every m∈(0,1) there are N=N(m)∈ℕ and ε=ε(m)>0 with (1/N)Σ_{l≤N}∫_E|γ_l|²dμ>ε for all finite Λ∈𝓛, all E with μ(E)≥m and all orthonormal γ_1,…,γ_N∈L²_Λ. Then 𝓛 is uniform.

(T2) *Density proposition.* Let J∈ℕ, m∈(0,1), c=c_{𝒵_{J²}}(m/2), η_0=cm/128. For all R,L∈ℕ there is N_0=N_0(J,R,m,L) such that: if Λ is a finite union of J sets from 𝒵_R, γ_1,…,γ_N∈L²_Λ are orthonormal, N≥N_0, μ(E)≥m, and ρ̄=(1/N)Σ|γ_l|² satisfies ∫_Eρ̄≤η_0, then

 Σ_{r∉S∪{0}}|ρ̄^(r)|²≥η_0² for every S⊂ℤ∖{0} with #S≤L.

I read both proofs in the paper line by line and found them correct (for (T2) I recomputed the constants: 3c/32+c/128<c/4 and N_0=96q_0/c suffice). Important: η_0 depends only on J and m, not on L.

*c>0:* the family 𝒵_R is uniform for every R (Zygmund's theorem in uniform form). This also follows from (T1): for Λ∈𝒵_R the operator T=P_Λ(1_E−μ(E))P_Λ has Hilbert–Schmidt norm ≤√R, so (1/N)Σ_l∫_E|γ_l|²=μ(E)+(1/N)Σ_l⟨Tγ_l,γ_l⟩≥μ(E)−√(R/N), which is ≥m/2 for μ(E)≥m and N≥4R/m².

**1.3 The matrix ρ.** Let Λ be finite and γ_1,…,γ_N∈L²_Λ orthonormal, ρ(λ,λ')=(1/N)Σ_lγ̂_l(λ)·conj γ̂_l(λ'), ρ_λ=ρ(λ,λ)≥0. The matrix Nρ=(Σ_lγ̂_l(λ)conj γ̂_l(λ'))_{λ,λ'∈Λ} is the orthogonal projection of ℂ^Λ onto the span of the N orthonormal vectors γ̂_l. From (Nρ)²=Nρ=(Nρ)*, Nρ≤1 and trace Nρ=N we get

 (1.1) Σ_λ|ρ(λ,λ')|²=ρ_{λ'}/N; ρ_λ≤1/N; Σ_λρ_λ=1; |ρ(λ,λ')|²≤ρ_λρ_{λ'}.

(The last one is Cauchy–Schwarz.) In particular Σ_{λ,λ'}|ρ(λ,λ')|²=1/N.

## 2. Proposition 6
I prove the slightly stronger inequality (as 2/N≤2N^{−1/2}, it contains the claim)

 (2.1) Σ_{k∉S_τ}|w(k)|² ≤ (R(τ+2/N))^{1/3}+1/N, for all N≥1, 0<τ≤1.

*Notation.* A_k={a∈A: a−k∈B}, and ρ(A')=Σ_{a∈A'}ρ_a for A'⊂A. So S_τ={k: ρ(A_k)≥τ}, and w(k)=Σ_{b∈B, b+k∈A}ρ(b+k,b). Put K=ℤ∖S_τ. We use two counting facts:

 (2.2) for a≠a' in A there are at most R integers k with a,a'∈A_k (then (a−k,a'−k)∈B² has the difference a−a'≠0, and this pair determines k; B∈𝒵_R);

 (2.3) for b≠b' in B there is at most one integer k with b+k,b'+k∈A (these have the difference b−b'≠0; A∈𝒵_1 by 1.1).

**2.1 The number of elements of S_τ.** Let n=⌈2/τ⌉, N≥Rn², and suppose that S_τ has n different elements k_1,…,k_n. For i≠j the set A_{k_i}∩A_{k_j} has at most R elements a, because (a−k_i,a−k_j)∈B² has the difference k_j−k_i≠0. As ρ_a≤1/N,

 1 ≥ ρ(∪_iA_{k_i}) ≥ Σ_iρ(A_{k_i})−Σ_{i<j}ρ(A_{k_i}∩A_{k_j}) ≥ nτ−(n(n−1)/2)·R/N ≥ 2−1/2,

a contradiction. So #S_τ<⌈2/τ⌉.

**2.2 The diagonal is small.** Expanding the square,

 Σ_{k∈K}|w(k)|² = Σ_{k∈K}Σ_{b∈B,b+k∈A}|ρ(b+k,b)|² + y ≤ Σ_{a,b}|ρ(a,b)|²+y ≤ 1/N+y,

 y=Σ_{k∈K}Σ_{b≠b'; b+k,b'+k∈A}ρ(b+k,b)·conj ρ(b'+k,b').

y is real. We have to show y≤(R(τ+2/N))^{1/3}; so let y>0.

**2.3 The matrix Z.** Let B_+={b∈B: ρ_b>0}; if ρ_b=0, then ρ(a,b)=0 for all a, by (1.1). For b∈B_+, k∈K let

 Y(b,k)=ρ(b+k,b)/√ρ_b if b+k∈A, and Y(b,k)=0 otherwise.

By (1.1), for b+k∈A

 (2.4) |Y(b,k)|²≤ρ_{b+k}, and (2.5) Σ_{k∈K}|Y(b,k)|²≤(1/ρ_b)Σ_{a∈A}|ρ(a,b)|²≤1/N for every b∈B_+.

Only finitely many k give a column ≠0. Let Z be the Hermitian matrix on B_+×B_+ with Z(b,b)=0 and Z(b,b')=Σ_{k∈K}Y(b,k)·conj Y(b',k) for b≠b'; by (2.3) this sum has at most one term ≠0. So Z=YY*−Diag(YY*). With the vector u=(√ρ_b)_{b∈B_+}, |u|²≤1, we have y=⟨Zu,u⟩. Let κ be the largest eigenvalue of Z. Then 0<y≤κ|u|²≤κ.

**2.4 Second moment and negative eigenvalues.** Let κ_i be the eigenvalues of Z. By (2.5) Z≥−Diag(YY*)≥−1/N, so κ_i≥−1/N for all i. By (2.3), (2.4) and (2.2)

 (2.6) trace Z²=Σ_{b≠b'}Σ_{k∈K}|Y(b,k)|²|Y(b',k)|² ≤ Σ_kΣ_{a≠a'; a,a'∈A_k}ρ_aρ_{a'} ≤ RΣ_{a≠a'}ρ_aρ_{a'} ≤ R.

Hence

 (2.7) trace Z³ ≥ κ³−Σ_{κ_i<0}|κ_i|³ ≥ κ³−(1/N)trace Z² ≥ κ³−R/N.

**2.5 Third moment.** *Claim:* trace Z³≤R(τ+1/N).

As Z has zero diagonal, trace Z³ is the sum of Z(b_1,b_2)Z(b_2,b_3)Z(b_3,b_1) over all triples of **different** b_1,b_2,b_3∈B_+, i.e. the sum of

 Π_{i=1}^{3}Y(b_i,k_i)·conj Y(b_{i+1},k_i) (indices mod 3)

over all (b_1,b_2,b_3,k_1,k_2,k_3) with different b_i, k_i∈K, and

 p_i:=b_i+k_i∈A, q_i:=b_{i+1}+k_i∈A (i=1,2,3).

We have p_1+p_2+p_3=q_1+q_2+q_3 (both are Σb_i+Σk_i). **A is a B_3-set**, so there is a permutation π of {1,2,3} with q_i=p_{π(i)}. As b_i≠b_{i+1}, q_i≠p_i; so π has no fixed point and is one of the two 3-cycles. We estimate the sum of the moduli in both cases.

*Case 1: q_i=p_{i+1}.* Then b_{i+1}+k_i=b_{i+1}+k_{i+1}, so k_1=k_2=k_3=k. By (2.4) the sum is at most

 Σ_{k∈K}Σ_{b_1≠b_2}ρ_{b_1+k}ρ_{b_2+k}·Σ_{b_3}ρ_{b_3+k} ≤ Σ_{k∈K}ρ(A_k)Σ_{a≠a'; a,a'∈A_k}ρ_aρ_{a'} ≤ τR,

because ρ(A_k)<τ for k∈K, and by (2.2).

*Case 2: q_i=p_{i+2}.* Put a_1=p_1=q_2, a_2=p_2=q_3, a_3=p_3=q_1. The six factors are |Y(b_1,k_1)|, |Y(b_3,k_2)| with b+k=a_1; |Y(b_2,k_2)|, |Y(b_1,k_3)| with b+k=a_2; |Y(b_3,k_3)|, |Y(b_2,k_1)| with b+k=a_3. By (2.4) the product is at most ρ_{a_1}ρ_{a_2}|Y(b_2,a_3−b_2)||Y(b_3,a_3−b_3)|. Moreover a_2=b_2+k_2, a_1=b_3+k_2, so a_2−a_1=b_2−b_3≠0; for given a_1≠a_2 there are at most R pairs (b_2,b_3). The numbers a_1,a_2,b_2,b_3,a_3 determine everything: k_2=a_2−b_2, k_1=a_3−b_2, k_3=a_3−b_3, b_1=a_1−k_1. So, by Cauchy–Schwarz in a_3 and (2.5), the sum is at most

 Σ_{a_1≠a_2}ρ_{a_1}ρ_{a_2}Σ_{(b_2,b_3)}(Σ_{k∈K}|Y(b_2,k)|²)^{1/2}(Σ_{k∈K}|Y(b_3,k)|²)^{1/2} ≤ R/N.

The claim is proved.

**2.6 Conclusion.** From (2.7) and the claim y³≤κ³≤R(τ+1/N)+R/N=R(τ+2/N). With 2.2 this is (2.1). ∎

*Where the hypotheses enter.* B_3 is used only in 2.5; A∈𝒵_1 in (2.3); B∈𝒵_R in (2.2) and in Case 2; k∉S_τ in Case 1. If A is only in 𝒵_1, the hexagons with {p_i}≠{q_i} remain, and this proof gives only y≤√R from (2.6).

## 3. Theorem 5
Fix J,R∈ℕ. Let 𝓛=𝓛_{J,R} be the family of all Λ=Λ^{(1)}∪…∪Λ^{(J)} with B_3-sets Λ^{(1)},…,Λ^{(J−1)} and Λ^{(J)}∈𝒵_R (∅ is allowed). By 1.1 𝓛 is hereditary, and we may assume that the Λ^{(j)} are pairwise disjoint (replace Λ^{(j)} by Λ^{(j)}∖∪_{i<j}Λ^{(i)}). All Λ^{(j)} are in 𝒵_R. We verify the hypothesis of (T1) for every m∈(0,1).

**3.1 The constants, in this order.**

(1) m∈(0,1); c=c_{𝒵_{J²}}(m/2)>0 and η_0=cm/128 (they depend only on J,m);

(2) τ∈(0,1] so small that J²·((3Rτ)^{1/3}+τ)^{1/2} ≤ η_0/4;

(3) L=J²⌈2/τ⌉;

(4) N∈ℕ so large that N≥N_0(J,R,m,L) from (T2), N≥R⌈2/τ⌉², N≥1/τ and (JR/N)^{1/2}≤η_0/4;

(5) ε(m)=η_0, N(m)=N.

All of them depend only on J,R,m, not on Λ, E, γ_l.

**3.2 Claim.** *If Λ∈𝓛 is finite, μ(E)≥m and γ_1,…,γ_N∈L²_Λ are orthonormal, then ∫_Eρ̄dμ>η_0 for ρ̄=(1/N)Σ|γ_l|².*

*Proof.* Let ρ(λ,λ') be as in 1.3. For i,j and k∈ℤ let w_{ij}(k)=Σ{ρ(a,b): a∈Λ^{(i)}, b∈Λ^{(j)}, a−b=k}. Since the Λ^{(j)} are disjoint and ρ(λ',λ)=conj ρ(λ,λ'), for all r

 ρ̄^(r)=Σ_{λ−λ'=r}ρ(λ,λ')=Σ_iw_{ii}(r)+Σ_{i<j}(w_{ij}(r)+conj w_{ij}(−r)).

*Equal indices.* For r≠0 the sum w_{ii}(r) has at most R terms, so Σ_{r≠0}|w_{ii}(r)|²≤RΣ_{λ,λ'∈Λ^{(i)}}|ρ(λ,λ')|²=:Rs_i with Σ_is_i≤1/N by (1.1). Hence the ℓ²(ℤ∖{0})-norm of Σ_iw_{ii} is at most Σ_i(Rs_i)^{1/2}≤(JR/N)^{1/2}≤η_0/4.

*Different indices.* Let i<j. Then i≤J−1, so A=Λ^{(i)} is a B_3-set, B=Λ^{(j)}∈𝒵_R, and A∩B=∅. By Proposition 6 there is a set S^{ij}⊂ℤ with #S^{ij}<⌈2/τ⌉ and, since 2/N≤2τ and 1/N≤τ, by (2.1)

 Σ_{k∉S^{ij}}|w_{ij}(k)|² ≤ (R(τ+2/N))^{1/3}+1/N ≤ (3Rτ)^{1/3}+τ.

Let S=∪_{i<j}(S^{ij}∪(−S^{ij}))∖{0}. There are J(J−1)/2 pairs, so #S≤J(J−1)⌈2/τ⌉≤L. By the triangle inequality in ℓ²(ℤ∖(S∪{0}))

 (Σ_{r∉S∪{0}}|ρ̄^(r)|²)^{1/2} ≤ η_0/4+J(J−1)((3Rτ)^{1/3}+τ)^{1/2} ≤ η_0/2 < η_0.

If ∫_Eρ̄≤η_0, then (T2) with this S would give the lower bound η_0 for the left side. So ∫_Eρ̄>η_0. ∎

**3.3 End of the proof of Theorem 5.** By 3.2 the hypothesis of (T1) holds for 𝓛 with N(m) and ε(m)=η_0(m), for every m∈(0,1). So 𝓛_{J,R} is uniform, and C(E,Λ)≤F_{J,R}(μ(E)) with F_{J,R}=1/c_𝓛:(0,1]→[1,∞), for all Λ∈𝓛_{J,R} (finite or infinite) and all E with μ(E)>0. ∎

## 4. Order of the constants, uniformity, remarks
**4.1 Order of the constants.** (J,R) → m → c=c_{𝒵_{J²}}(m/2) → η_0=cm/128 → τ → L=J²⌈2/τ⌉ → N_0(J,R,m,L) → N(m) → ε(m)=η_0. The point that makes this order possible is that η_0 in (T2) does not depend on L: τ is chosen after η_0, and the size of the exceptional set S after τ. Then (T1) gives c_𝓛 by a compactness argument (not explicit).

**4.2 Uniformity.** The set S depends on Λ and on the γ_l, but its size does not; (T2) allows every S with #S≤L. In Proposition 6 the spectra enter only through B_3 for A and R for B; the finite size of Λ is used only to have finite matrices, and no bound contains #Λ. (This is the reason for removing the diagonal of YY*: trace (YY*)³ itself is not bounded independently of #B, but trace Z²≤R.) Theorem 5 for infinite Λ comes from (T1), where the approximation by finite subsets is made.

**4.3 Degenerate cases that I checked.** Points b with ρ_b=0; y≤0; S_τ=∅; J=1 (no mixed terms; S=∅); Λ^{(j)}=∅; two mixed pairs (i,j) with the same frequency r (triangle inequality); coinciding p_i in 2.5 (equality of multisets gives a permutation also then); τ=1.

**4.4 Check of the proof of (T2) in the paper.** I recomputed: symmetrization S→S∪(−S), |h|≤1+2L; the polynomial ψ depends only on c and L; ∫φρ̄≤3c/32+η_0; μ(E'')≥m/2 because 4η_0/t=m/2 for t=c/16; the components of Λ° have at most J points; (1/N)Σ‖γ_l^×‖²≤q_0/N, which is ρ_λ≤1/N; the contradiction 3q_0/N≥19c/128. No gap.

**4.5 Consequences for the first file.** Theorem 5 with J=2, R=1 contains Theorem 4 of `n132_6B_blind_statements.md` (a B_4-set is a B_3-set, a B_2-set is in 𝒵_1), and it gives more: the bound holds for all E with μ(E)≥m, for every m>0. So Theorem 4 has two independent proofs (the other one, through Proposition 2 and Lemma U, is in `n132_6B_blind_reconstruction.md`).

**4.6 Numerical test (not part of the proof).** For 400 random examples (A a B_3-set of 5–12 elements, B a union of parts of up to 6 translates of A, the projection Nρ improved by up to 40 steps of an ascent for Σ|w(k)|², seven values of τ) the following inequalities of Section 2 hold: Σ_{k∈K}|w|²≤y+1/N, κ≥y, κ_i≥−1/N, trace Z²≤R, trace Z³≤R(τ+1/N), and (2.1). The bound for #S_τ was not tested, because N≥R⌈2/τ⌉² does not occur for such small sets.
