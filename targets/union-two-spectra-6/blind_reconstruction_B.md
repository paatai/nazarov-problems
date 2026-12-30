Curated by Paata Ivanisvili

# N132 (6B): blind reconstruction, level 1

Input: `blind_inputs/n132_6B_blind_statements.md` (md5 ca41f44a0329bf51cc3ab12dbc9b296c), and in `paper/zygmund-union-transfer/main.tex` only Lemma 3.1, Lemma 3.2 and the remark after it. Nothing else about this problem was opened.
Started 30 December 2026, 02:35 (Pacific time).

## 0. Verdicts
All five claims are proved as stated, at level 1 (statements only). Completed and re-read 30 December 2026, 02:49 (Pacific time).

| claim | verdict | section | main idea |
|---|---|---|---|
| Theorem 4 | PROVED | 3 | α²≈β² in L² forces almost all sums b+b' (b,b'∈Λ_2) into Λ_1+Λ_1; five points of Λ_2 with all ten sums in Λ_1+Λ_1 are impossible if Λ_1 is a B_4-set |
| Theorem 1 | PROVED | 2 | the average of ∫_E over N orthonormal functions is ≥ μ(E)−1/2+c(R)²/4−√(R/N); then the localized reduction lemma |
| Theorem 3 (with the special case) | PROVED | 4 | averaged product F=(1/N)Σα_lβ̄_l is ≈−1/2 on E, spectrum in {M(k)>T}; descent through the groups ℤ/q_i, then Jensen |
| Lemma U | PROVED | 5 | the functions vanishing on E form a finite-dimensional space, because Σ|c(k)|≤1/2 for the weak limit of α_lβ̄_l; then small translations |
| Proposition 2 | PROVED | 6 | large coefficients live on a limit group 𝕂; α²=β² there; Lemma U |

What I use without proof: the known fact (b), standard Fourier analysis (Jensen's inequality for H², duality of compact groups). The reduction lemma is proved in the form that is needed (Lemma R). Small numerical tests (five-point lemma by brute force, the inequalities (E1), (2.2), (4.1), (4.2) on a cyclic group with the worst orthonormal systems) agree with the text; they are not part of the proofs.

Logical order of the proofs: Lemma R (Section 1) → Theorem 1 → (with Proposition 2) Theorem 4; Lemma R → Theorem 3; Lemma U → Proposition 2. No circle.

## 1. Notation, two estimates, and the reduction lemma
**1.1 Notation.** ‖·‖ and ⟨f,g⟩=∫f ḡ dμ are norm and inner product of L²(𝕋), f̂(k)=⟨f,e_k⟩, spec f={k: f̂(k)≠0}, P_Λ is the orthogonal projection of L² onto L²_Λ. For disjoint Λ_1,Λ_2 we write P_j=P_{Λ_j}. A *class of pairs* 𝒞 is a nonempty set of ordered pairs (Λ_1,Λ_2) of **disjoint** sets Λ_1,Λ_2∈𝒵_R, with one R for the whole class. For 0<m≤1 put

 𝐂(𝒞,m)=sup{C(E,Λ_1∪Λ_2): (Λ_1,Λ_2)∈𝒞, μ(E)≥m}.

Disjointness is no restriction: Λ_1∪Λ_2=Λ_1∪(Λ_2∖Λ_1), and subsets of 𝒵_R-sets (of B_h-sets) are 𝒵_R-sets (B_h-sets).

**1.2 Two estimates.** Let Λ∈𝒵_R.

(E1) *Let γ_1,…,γ_N∈L² be orthonormal, h_l=P_Λγ_l, A=(1/N)Σ_l|h_l|², p=∫A dμ. Then ‖A−p‖≤√(R/N).*

(E2) *‖h‖_4⁴≤(1+R)‖h‖⁴ for h∈L²_Λ.*

Proof. For bounded φ let T_φ=P_Λ(φ−∫φ)P_Λ. Then ∫φ|h_l|²−∫φ·‖h_l‖²=⟨T_φγ_l,γ_l⟩. By Cauchy–Schwarz and the known fact (b)

 |∫φ(A−p)|=(1/N)|Σ_l⟨T_φγ_l,γ_l⟩| ≤ N^{−1/2}(Σ_l|⟨T_φγ_l,γ_l⟩|²)^{1/2} ≤ N^{−1/2}‖T_φ‖_{HS} ≤ √(R/N)‖φ‖.

Let D=|A−p|∈L¹ and D_n=min(D,n). With φ=D_n·sign(A−p) we get ‖D_n‖²≤∫D D_n≤√(R/N)‖D_n‖, so ‖D_n‖≤√(R/N), and n→∞ gives (E1). For N=1 and ‖h‖=1 (take γ_1=h) (E1) says ‖|h|²−1‖²≤R. As ∫(|h|²−1)=0, ‖h‖_4⁴=1+‖|h|²−1‖²≤1+R. ∎

Both estimates depend on Λ only through R. They hold with the same proof on every compact abelian group 𝕂 instead of 𝕋: in the basis of the characters λ∈Λ the matrix of T_φ has the entries φ̂(λ−λ') for λ≠λ' and 0 for λ=λ', so ‖T_φ‖_{HS}²≤RΣ_{k≠0}|φ̂(k)|²≤R‖φ‖².

**1.3 Lemma R (reduction lemma for large measures).** *Let 𝓛 be a nonempty family of subsets of ℤ and 0≤m_1<1. Suppose that for every m∈(m_1,1) there are N(m)∈ℕ and ε(m)>0 such that*

 (1.1) (1/N)Σ_{l=1}^{N}∫_E|γ_l|²dμ ≥ ε(m), N=N(m),

*for all Λ∈𝓛, all E with μ(E)≥m and all orthonormal γ_1,…,γ_N∈L²_Λ. Then sup{C(E,Λ): Λ∈𝓛, μ(E)≥m}<∞ for every m∈(m_1,1).*

(This is the "localized" form of Lemma 3.1 of the paper. The version of Lemma 3.1 in my checkout has no part (b) and assumes (1.1) for all m∈(0,1); so I write out the proof, which is the same translation argument and uses only measures >m_1. The family need not be closed under subsets here, because (1.1) is assumed for infinite Λ too.)

*Proof.* Let m∈(m_1,1). We say that 𝔓(m,d) holds if for every ε'>0 there are Λ∈𝓛, E with μ(E)≥m and a subspace V⊂L²_Λ with dim V=d and ∫_E|v|²≤ε'‖v‖² for all v∈V. 𝔓(m,0) holds; 𝔓(m,d) implies 𝔓(m,d') for d'<d, and 𝔓(m',d) for m'<m. If 𝔓(m,d) holds with d=N(m), an orthonormal basis of V contradicts (1.1) as soon as ε'<ε(m). So d(m)=max{d: 𝔓(m,d)}≤N(m)−1, and d is nonincreasing on (m_1,1). If d(m)=0, then 𝔓(m,1) fails, i.e. there is ε'>0 with ∫_E|f|²>ε'‖f‖² for all Λ∈𝓛, μ(E)≥m, 0≠f∈L²_Λ; this is the claim. We show d=0 on (m_1,1).

*Step 1: d(m)=0 for m close to 1.* Otherwise d≥1 on (m_1,1), because d is nonincreasing, and for every large n there are (use 𝔓(1−1/n,1) with ε'=1/n): Λ_n∈𝓛, f_n∈L²_{Λ_n}, ‖f_n‖=1, and E_n with σ_n:=μ(𝕋∖E_n)≤1/n, ∫_{E_n}|f_n|²≤1/n. Put F_n=𝕋∖E_n, m_*=(1+m_1)/2, N=N(m_*), ψ_n(s)=∫_{F_n−s}|f_n|²dμ. By Fubini ∫ψ_n=σ_n, so ψ_n≤σ_n^{1/2} outside a set of measure ≤σ_n^{1/2}. For independent uniformly distributed t_1,…,t_N each t_i−t_j (i≠j) is uniformly distributed; so if N²σ_n^{1/2}<1, there are t_1,…,t_N with ψ_n(t_i−t_j)≤σ_n^{1/2} for all i≠j. Let f_{n,j}=f_n(·+t_j)∈L²_{Λ_n}. Then ∫_{E_n−t_j}|f_{n,j}|²≤1/n. Splitting 𝕋=(E_n−t_i)∪(F_n−t_i) we get for i≠j

 |⟨f_{n,i},f_{n,j}⟩| ≤ n^{−1/2}+(∫_{F_n−t_i}|f_n(x+t_j)|²dx)^{1/2} = n^{−1/2}+ψ_n(t_i−t_j)^{1/2} → 0.

So the Gram matrix 𝔊_n=(⟨f_{n,j},f_{n,i}⟩)_{i,j} tends to the unit matrix, and for large n the functions γ_l=Σ_j(𝔊_n^{−1/2})_{jl}f_{n,j} are orthonormal in L²_{Λ_n} with coefficients of modulus ≤2. The set E*=∩_j(E_n−t_j) has measure ≥1−N/n≥m_* for large n, and ∫_{E*}|γ_l|²≤4N²/n→0. This contradicts (1.1) for m=m_*.

*Step 2: gain of measure.* Suppose d is not 0 on (m_1,1) and let b=sup{m∈(m_1,1): d(m)≥1}. By Step 1 m_1<b<1, and d=0 on (b,1). As d is nonincreasing, integer valued, and finite at each point, there are a∈(m_1,b) and d_0≥1 with d=d_0 on (a,b). Put c=(a+b)/2 and δ=min{(b−a)/4,(b−b²)/2}>0. Choose m_n∈(a,b), m_n→b, and, by 𝔓(m_n,d_0), Λ_n∈𝓛, E_n with μ(E_n)≥m_n and V_n⊂L²_{Λ_n}, dim V_n=d_0, ∫_{E_n}|v|²≤‖v‖²/n on V_n. Then μ(E_n)→b: otherwise μ(E_n)≥b+κ for a κ∈(0,1−b) and infinitely many n, so 𝔓(b+κ,d_0) holds, against d=0 on (b,1).

The function t↦μ(E_n∩(E_n−t)) is continuous, equals μ(E_n) at t=0 and has mean μ(E_n)²; for large n μ(E_n)²<μ(E_n)−δ. So there is t_n with μ(E_n')=μ(E_n)−δ for E_n'=E_n∩(E_n−t_n), and μ(E_n')>c for large n. Let V_n'={v(·+t_n): v∈V_n}⊂L²_{Λ_n}; then ∫_{E_n−t_n}|w|²≤‖w‖²/n on V_n'.

Let κ_n=max{dist(w,V_n): w∈V_n', ‖w‖=1}. *Claim: κ_n→0.* If not, there are κ>0 and infinitely many n with w_n∈V_n', ‖w_n‖=1, dist(w_n,V_n)≥κ. For u=v+zw_n (v∈V_n, z∈ℂ) we have |z|κ≤‖u‖ and ‖v‖≤(1+1/κ)‖u‖, so

 (∫_{E_n'}|u|²)^{1/2} ≤ n^{−1/2}(‖v‖+|z|) ≤ n^{−1/2}(1+2/κ)‖u‖.

Since dim(V_n⊕ℂw_n)=d_0+1 and μ(E_n')>c, 𝔓(c,d_0+1) holds, i.e. d(c)≥d_0+1, but c∈(a,b). Contradiction.

Let κ_n<1. The orthogonal projection Π onto V_n satisfies ‖Πw‖≥(1−κ_n)‖w‖ on V_n'; so Π: V_n'→V_n is injective, hence bijective (equal dimensions). For v∈V_n, ‖v‖=1, choose w∈V_n' with Πw=v. Then ‖w‖≤1/(1−κ_n), ‖v−w‖≤κ_n/(1−κ_n), and

 (∫_{E_n−t_n}|v|²)^{1/2} ≤ (κ_n+n^{−1/2})/(1−κ_n) → 0, uniformly in v.

So the unit vectors of V_n are uniformly small on E_n∪(E_n−t_n), a set of measure 2μ(E_n)−μ(E_n')=μ(E_n)+δ, which is >b+δ/2 for large n. Hence 𝔓(b+δ/2,d_0) holds with b<b+δ/2<1, against d=0 on (b,1). ∎

*Uniformity.* The bound depends only on m, m_1 and the functions N(·), ε(·): if these are fixed, the family 𝓛* of all Λ⊂ℤ that satisfy (1.1) for all m∈(m_1,1) contains 𝓛, is determined by N(·), ε(·), and Lemma R applies to 𝓛*. No other property of the spectra enters.

## 2. Theorem 1
I prove it for every class of pairs, because Theorem 4 needs it for a smaller class. For a class of pairs 𝒞⊂𝒵_R×𝒵_R let

 c(𝒞)=inf‖α−wβ‖ over (Λ_1,Λ_2)∈𝒞, α∈L²_{Λ_1}, β∈L²_{Λ_2}, ‖α‖=‖β‖=1, w:𝕋→{1,−1} measurable

(c(𝒞)=√2 if there are no such α,β). Since ‖α−wβ‖²+‖α+wβ‖²=4 and w may be replaced by −w, always c(𝒞)≤√2.

**Theorem 1'.** *Equivalent are: (i) 𝐂(𝒞,1/2)<∞; (ii) 𝐂(𝒞,m_0)<∞ for some m_0<1/2; (iii) c(𝒞)>0. If c=c(𝒞)>0, then 𝐂(𝒞,m)<∞ for every m>1/2−c²/4, with a bound that depends only on m, c and R.*

Theorem 1 is the case where 𝒞 consists of all disjoint pairs in 𝒵_R (by 1.1 the suprema in (i), (ii) do not change if one restricts to disjoint pairs).

*Proof.* (ii)⇒(i) is trivial.

*(i)⇒(iii).* Let c(𝒞)=0 and ε>0. Choose α,β,w with ‖α−wβ‖≤ε. One of the sets E_±={w=±1} has measure ≥1/2. If it is E_+, let f=α−β, and if it is E_−, let f=α+β. In both cases f=α−wβ on this set E, so ∫_E|f|²≤ε², while ‖f‖²=2 because Λ_1∩Λ_2=∅. Hence C(E,Λ_1∪Λ_2)≥2/ε². As ε is arbitrary, (i) fails.

*(iii)⇒(ii).* Let c=c(𝒞)>0, (Λ_1,Λ_2)∈𝒞, γ_1,…,γ_N∈L²_{Λ_1∪Λ_2} orthonormal, α_l=P_1γ_l, β_l=P_2γ_l, so γ_l=α_l+β_l and ‖α_l‖²+‖β_l‖²=1. Let E be measurable and w=1−2·1_E, i.e. w=−1 on E and w=1 off E. Then 1_E=(1−w)/2, ∫w=1−2μ(E), ‖w‖=1 and

 (2.1) ∫_E|γ_l|²=½(1−∫w|α_l|²−∫w|β_l|²−2Re∫wα_l β̄_l).

*Diagonal part.* By (E1) for Λ_1 and for Λ_2 and ‖w‖=1,

 (1/N)Σ_l(∫w|α_l|²+∫w|β_l|²) ≤ (1−2μ(E))·(1/N)Σ_l(‖α_l‖²+‖β_l‖²)+2√(R/N) = 1−2μ(E)+2√(R/N).

*Mixed part.* Let a=‖α_l‖, b=‖β_l‖. If a,b>0, then c²≤‖α_l/a−wβ_l/b‖²=2−2Re∫wα_lβ̄_l/(ab). With c²≤2 and 2ab≤a²+b²=1 this gives

 2Re∫wα_lβ̄_l ≤ (2−c²)ab ≤ 1−c²/2,

and this is also true if ab=0. Inserting both estimates in (2.1) we get

 (2.2) (1/N)Σ_l∫_E|γ_l|² ≥ μ(E)−(1/2−c²/4)−√(R/N).

Put m_1=1/2−c²/4∈[0,1/2). For m∈(m_1,1) let N(m) be the smallest integer N≥4R/(m−m_1)² and ε(m)=(m−m_1)/2. By (2.2) the hypothesis (1.1) holds for the family 𝓛={Λ_1∪Λ_2: (Λ_1,Λ_2)∈𝒞}, and N(m), ε(m) depend only on m,c,R. Lemma R gives 𝐂(𝒞,m)<∞ for all m∈(m_1,1); any m_0∈(m_1,1/2), for example m_0=1/2−c²/8, proves (ii). ∎

## 3. Theorem 4
Let 𝒞_{4,2} be the class of all pairs (Λ_1,Λ_2) of disjoint sets with Λ_1 a B_4-set and Λ_2 a B_2-set. *Multiset* always means a finite multiset; ⊎ is the sum of multisets (multiplicities are added).

**3.1 Facts.**

(F1) *B_4⇒B_3⇒B_2, and Λ is a B_2-set iff Λ∈𝒵_1.* If M,M'⊂Λ are multisets of size h with equal sums and Λ is a B_{h+1}-set, then for x∈Λ the multisets M⊎{x}, M'⊎{x} have size h+1 and equal sums, so they are equal and M=M'. If a−b=c−d≠0, then a+d=c+b, so {a,d}={c,b} and, as a≠b, a=c, b=d. Conversely, a+d=c+b with {a,d}≠{c,b} gives a≠c and two different representations a−c=b−d of a nonzero integer. So 𝒞_{4,2} is a class of pairs with R=1.

(F2) *Let Λ be a B_2-set, α∈L²_Λ, ‖α‖=1. Then (α²)^(k)=Σ_{λ+λ'=k}α̂(λ)α̂(λ') equals 2α̂(λ)α̂(λ') if k=λ+λ' with λ≠λ' in Λ, equals α̂(λ)² if k=2λ, and is 0 if k∉Λ+Λ. Hence ‖α²‖²=2−Σ_λ|α̂(λ)|⁴.* Indeed Σ_λ|α̂(λ)|⁴+4Σ_{\{λ,λ'\},λ≠λ'}|α̂(λ)|²|α̂(λ')|²=Σ|α̂|⁴+2(1−Σ|α̂|⁴).

(F3) *If Λ is a B_3-set and α∈L²_Λ, ‖α‖=1, then ∫|α|⁶≤6.* For finite spectrum α³=Σ_M c_M(Π_{λ∈M}α̂(λ))e_{ΣM} over the multisets M⊂Λ of size 3, with multinomial coefficients c_M≤6; the frequencies ΣM are different, so ‖α³‖²=Σ_M c_M²Π|α̂|² ≤6Σ_M c_MΠ|α̂|²=6(Σ|α̂|²)³=6. In general use partial sums and Fatou's lemma.

**3.2 Five-point lemma.** *Let (Λ_1,Λ_2)∈𝒞_{4,2}. There are no five different b_1,…,b_5∈Λ_2 with b_i+b_j∈Λ_1+Λ_1 for all i≠j.*

*Proof.* Suppose there are. Let e_{ij}=e_{ji} be the multiset {a,a'}⊂Λ_1 with a+a'=b_i+b_j (unique, Λ_1 is B_2; a=a' is allowed). As Λ_2 is a B_2-set, the sums b_i+b_j are different for different index pairs, so the e_{ij} are different.

(1) *For different i,j,k,l: e_{ij}⊎e_{kl}=e_{ik}⊎e_{jl}=e_{il}⊎e_{jk}.* All three have size 4 and the sum b_i+b_j+b_k+b_l; use B_4.

(2) *For different i,j,k: e_{ij} and e_{ik} have a common element.* Take a fourth index l and U=e_{ij}⊎e_{kl}=e_{ik}⊎e_{jl}. If e_{ij}, e_{ik} had no common element, then U⊇e_{ij}⊎e_{ik}, which has size 4, so U=e_{ij}⊎e_{ik} and e_{kl}=e_{ik}, a contradiction.

(3) *There is p∈Λ_1 contained in e_{12},e_{13},e_{14},e_{15}.* These are four different multisets of size 2 which meet pairwise. If one of them is {p,p}, all the others contain p. If not, let e_{12}={p,x}, e_{13}={p,y}; p,x,y are different. If p∉e_{14}, then e_{14}={x,y}. Then e_{15} cannot meet all three without being one of them: if p∈e_{15}, it meets {x,y}, so it is {p,x} or {p,y}; if p∉e_{15}, it is {x,y}. So p∈e_{14}, and in the same way p∈e_{15}.

(4) So e_{1j}={p,x_j} for j=2,…,5 with different x_j. Cancel one p in (1) for the indices 1,2,3,4: {x_2}⊎e_{34}={x_3}⊎e_{24}={x_4}⊎e_{23}. This multiset has size 3 and contains the three different elements x_2,x_3,x_4, so it is {x_2,x_3,x_4} and e_{23}={x_2,x_3}. Hence

 2b_1=(b_1+b_2)+(b_1+b_3)−(b_2+b_3)=(p+x_2)+(p+x_3)−(x_2+x_3)=2p,

b_1=p∈Λ_1∩Λ_2=∅, a contradiction. ∎

(Four points are not enough: b_1=(p+q+r−s)/2 and its permutations.)

**3.3 Lemma (many bad pairs).** *Let (Λ_1,Λ_2)∈𝒞_{4,2}, α∈L²_{Λ_1}, β∈L²_{Λ_2}, ‖α‖=‖β‖=1 and η=max_λ|β̂(λ)|. Then ‖α²−β²‖²≥1/5−2η².*

*Proof.* Call an ordered pair (b,b')∈Λ_2² *bad* if b≠b' and b+b'∉Λ_1+Λ_1. Let ν=Σ_b|β̂(b)|²δ_b, a probability measure on Λ_2, and ρ=(ν⊗ν)(bad pairs). Choose b_1,…,b_5 independently with law ν. For i<j we have P(b_i=b_j)=Σ_b|β̂(b)|⁴≤η² and P((b_i,b_j) bad)=ρ. If 10(η²+ρ)<1, then with positive probability all b_i are different and no pair (b_i,b_j), i<j, is bad. This contradicts Lemma 3.2. So ρ≥1/10−η². For k∉Λ_1+Λ_1 we have (α²)^(k)=0 by (F2), and the sums b+b' of different unordered pairs are different. So by (F2) for β

 ‖α²−β²‖² ≥ Σ_{k∉Λ_1+Λ_1}|(β²)^(k)|² ≥ Σ_{\{b,b'\} bad}4|β̂(b)|²|β̂(b')|² = 2ρ ≥ 1/5−2η². ∎

**3.4 Proof of Theorem 4.** *Claim: c(𝒞_{4,2})>0.* Suppose c(𝒞_{4,2})=0. Then there are (Λ_1^{(n)},Λ_2^{(n)})∈𝒞_{4,2}, unit α_n∈L²_{Λ_1^{(n)}}, β_n∈L²_{Λ_2^{(n)}} and w_n:𝕋→{1,−1} with τ_n=‖α_n−w_nβ_n‖→0. By (F1) all these sets are in 𝒵_1, so Proposition 2 gives η_n:=max_λ max(|α̂_n(λ)|,|β̂_n(λ)|)→0. Let u_n=α_n², v_n=β_n². As w_n²=1,

 u_n−v_n=(α_n−w_nβ_n)(α_n+w_nβ_n), so ‖u_n−v_n‖_1≤2τ_n.

By (F2) 2−η_n²≤‖u_n‖²≤2 and ‖v_n‖²≤2 (note Σ|α̂_n|⁴≤η_n²). By (F1), (F3) ∫|u_n|³=∫|α_n|⁶≤6, hence ∫_{|u_n|>K}|u_n|²≤6/K for K>0, and

 |⟨u_n,u_n−v_n⟩| ≤ K‖u_n−v_n‖_1+(∫_{|u_n|>K}|u_n|²)^{1/2}‖u_n−v_n‖ ≤ 2Kτ_n+(6/K)^{1/2}·2√2.

Therefore, for every K>0,

 (3.1) ‖u_n−v_n‖²=‖v_n‖²−‖u_n‖²+2Re⟨u_n,u_n−v_n⟩ ≤ η_n²+4Kτ_n+8√3·K^{−1/2}.

Let n→∞ and then K→∞: ‖α_n²−β_n²‖→0. By Lemma 3.3 ‖α_n²−β_n²‖²≥1/5−2η_n²→1/5. Contradiction; the claim is proved.

Now c=c(𝒞_{4,2})>0 is an absolute number, because the class 𝒞_{4,2} is. By Theorem 1' (R=1) m_0:=1/2−c²/8<1/2 and C_0:=𝐂(𝒞_{4,2},m_0)<∞ are absolute constants. If Λ_1 is any B_4-set and Λ_2 any B_2-set, then (Λ_1,Λ_2∖Λ_1)∈𝒞_{4,2} has the same union, so C(E,Λ_1∪Λ_2)≤C_0 whenever μ(E)≥m_0. ∎

*What is used of B_4:* Lemma 3.2 (sums of four elements of Λ_1) and the sixth moment (3.1). Of Λ_2 only B_2 is used. The constants come from an argument by contradiction only through Proposition 2 (functions with a large coefficient) and Lemma R: if η:=max(|α̂|,|β̂|)≤1/10, then (3.1) and 3.3 give 0.17≤4Kτ+8√3K^{−1/2}, and K=26 600 gives the explicit bound τ=‖α−wβ‖≥7·10^{−7}.

## 4. Theorem 3
*Idea.* If N orthonormal functions γ_l=α_l+β_l are small on E, then F=(1/N)Σα_lβ̄_l is close to −1/2 on E, and up to an L²-error √(T/N) its spectrum lies in {k: M(k)>T}. The conditions (A), (B) say that a function 1+2F_2 with such a spectrum cannot be small on a set of measure >θ.

**4.1 Lemma (averages).** *Let Λ_1,Λ_2∈𝒵_R be disjoint, T∈ℕ, K={k: M(k)>T} (M(k)=∞ is allowed), γ_1,…,γ_N∈L²_{Λ_1∪Λ_2} orthonormal, E measurable, D=(1/N)Σ_l∫_E|γ_l|². There is G_0∈L²(𝕋) with*

 (4.1) Ĝ_0(0)=1, Ĝ_0(k)=0 for k∉K∪{0}; ‖G_0‖≤2+2√(R/N);

 (4.2) ∫_E|G_0|dμ ≤ √(2D)+2√(R/N)+2√(T/N).

*Proof.* Let α_l=P_1γ_l, β_l=P_2γ_l, A=(1/N)Σ|α_l|², B=(1/N)Σ|β_l|², F=(1/N)Σα_lβ̄_l, g=(1/N)Σ|γ_l|². We have ∫(A+B)=1, and (E1) for Λ_1 and Λ_2 gives ‖A+B−1‖≤2√(R/N). By Cauchy–Schwarz |F|≤√(AB)≤(A+B)/2, so F∈L² and 2‖F‖≤1+2√(R/N).

*Fourier coefficients of F.* For a∈Λ_1, b∈Λ_2 let u_a=(α̂_l(a))_l, v_b=(β̂_l(b))_l∈ℂ^N. By Parseval F̂(k)=(1/N)Σ_{a−b=k}⟨u_a,v_b⟩ (absolutely convergent), so F̂(0)=0, since Λ_1∩Λ_2=∅. If M(k)≤T, then |F̂(k)|²≤(T/N²)Σ_{a−b=k}|⟨u_a,v_b⟩|². For x∈ℂ^N the function Σ_lx_lγ_l has norm |x|, so Σ_{b∈Λ_2}|Σ_lx_lβ̂_l(b)|²≤|x|². With x_l=conj(α̂_l(a)) this is Σ_b|⟨u_a,v_b⟩|²≤|u_a|². Hence

 Σ_{k∉K}|F̂(k)|² ≤ (T/N²)Σ_{a}Σ_{b}|⟨u_a,v_b⟩|² ≤ (T/N²)Σ_a|u_a|² = (T/N²)Σ_l‖α_l‖² ≤ T/N.

Let F_2=Σ_{k∈K}F̂(k)e_k and G_0=1+2F_2. Then ‖F−F_2‖≤√(T/N), ‖F_2‖≤‖F‖, and 0∉K because M(0)=0. This proves (4.1).

*Smallness on E.* (1/N)Σα_lγ̄_l=A+F and (1/N)Σγ_lβ̄_l=F+B. By Cauchy–Schwarz |A+F|≤(Ag)^{1/2}, |B+F|≤(Bg)^{1/2}, so |A+B+2F|≤(A^{1/2}+B^{1/2})g^{1/2}≤(2(A+B)g)^{1/2} and

 ∫_E|A+B+2F| ≤ (2∫(A+B))^{1/2}(∫_Eg)^{1/2} = √(2D).

Since G_0=(A+B+2F)−(A+B−1)−2(F−F_2), (4.2) follows. ∎

**4.2 Lemma (finite cyclic groups).** *For q≥2, S⊂{1,…,q−1} we have Z(q,S)≤q−1, and there is η(q,S)∈(0,1] such that for all c∈ℂ^S at most Z(q,S) of the numbers j∈{0,…,q−1} satisfy |1+Σ_{r∈S}c_re^{2πijr/q}|<η(q,S).*

*Proof.* The mean of 1+Σ_{r∈S}c_re^{2πijr/q} over j is 1, so not all values are 0 and Z:=Z(q,S)≤q−1. For J⊂{0,…,q−1} with |J|=Z+1 the set {(1+Σ_rc_re^{2πijr/q})_{j∈J}: c∈ℂ^S} is an affine subspace of ℂ^J, hence closed, and does not contain 0 by the definition of Z. So its distance from 0 in the maximum norm is some η_J>0. Take η(q,S)=min(1,min_Jη_J). If Z+1 numbers j satisfied the inequality, this would contradict the choice of η_J for the set J of these j. ∎

**4.3 Lemma (descent).** *Let K⊂ℤ∖{0} satisfy: (A) if k∈K, Q_{i−1}|k, Q_i∤k (1≤i≤ℓ), then k/Q_{i−1} mod q_i∈S_i; (B) all k∈K with Q_ℓ|k have the same sign. Let G_0∈L² have Ĝ_0(0)=1, Ĝ_0(k)=0 for k∉K∪{0}, ‖G_0‖≤L. Let 0<δ<1 and δ_0=δ·Π_{i=1}^ℓη(q_i,S_i). Then*

 μ({|G_0|>δ_0}) ≥ (1−θ)(1−L/log(1/δ)).

*Proof.* For 0≤i≤ℓ let G_i(x)=(1/Q_i)Σ_{j=0}^{Q_i−1}G_0(x+j/Q_i). So Ĝ_i(k)=Ĝ_0(k) if Q_i|k and Ĝ_i(k)=0 otherwise; ‖G_i‖≤L, Ĝ_i(0)=1.

*From i to i−1.* Let 1≤i≤ℓ, q=q_i, and for r=0,…,q−1 let H_r be the part of G_{i−1} with the frequencies k=Q_{i−1}k', k'≡r mod q. Since e_k(j/Q_i)=e^{2πijk'/q}, we have G_{i−1}(x+j/Q_i)=Σ_re^{2πijr/q}H_r(x) for almost all x and all j. Here H_0=G_i, and H_r=0 for r∉S_i∪{0} by (A). So for almost all x

 G_{i−1}(x+j/Q_i)=G_i(x)+Σ_{r∈S_i}e^{2πijr/q_i}H_r(x), j=0,…,q_i−1.

Let δ_i>0 and |G_i(x)|>δ_i. Divide by G_i(x). By Lemma 4.2 at most Z(q_i,S_i) of the j satisfy |G_{i−1}(x+j/Q_i)|≤δ_{i−1}:=η(q_i,S_i)δ_i (for these j the quotient has modulus <η(q_i,S_i)). By translation invariance of μ

 μ(|G_{i−1}|>δ_{i−1})=∫(1/q_i)#{j: |G_{i−1}(x+j/Q_i)|>δ_{i−1}}dμ(x) ≥ (1−Z(q_i,S_i)/q_i)·μ(|G_i|>δ_i).

Start with δ_ℓ=δ and multiply for i=ℓ,…,1: μ(|G_0|>δ_0)≥(1−θ)μ(|G_ℓ|>δ).

*The last step.* By (B) G_ℓ or its complex conjugate has all its frequencies in {0,1,2,…}; so it is the boundary function of an H²-function on the disc with the value 1 at the origin. Jensen's inequality and log⁺t≤t give

 0 ≤ ∫log|G_ℓ|dμ ≤ −μ(|G_ℓ|≤δ)·log(1/δ)+‖G_ℓ‖_1,

so μ(|G_ℓ|≤δ)≤L/log(1/δ). ∎

**4.4 Proof of Theorem 3.** By Lemma 4.2 all Z(q_i,S_i)≤q_i−1, so 0≤θ<1. Let θ<m<1 (for m=1 the bound is 1). Choose in this order

 κ=(m−θ)/2, δ=e^{−4/κ}, δ_0=δΠ_iη(q_i,S_i), N=N(m)=the smallest integer N≥R with 2√(R/N)+2√(T/N)≤δ_0κ/2, ε(m)=δ_0²κ²/8.

These numbers depend only on m,R,T and (q_i,S_i)_{i≤ℓ}. Let (Λ_1,Λ_2)∈𝒞, μ(E)≥m, γ_1,…,γ_N∈L²_{Λ_1∪Λ_2} orthonormal, and take G_0, D from Lemma 4.1. The set K={k: M(k)>T} has the properties (A), (B) of Lemma 4.3 by the definition of 𝒞, 0∉K, and ‖G_0‖≤4=:L, as N≥R. Lemma 4.3 gives

 μ(|G_0|≤δ_0) ≤ 1−(1−θ)(1−κ) ≤ θ+κ, so μ(E∩{|G_0|>δ_0}) ≥ m−θ−κ=κ.

With (4.2): δ_0κ≤∫_E|G_0|≤√(2D)+δ_0κ/2, hence D≥δ_0²κ²/8=ε(m). So (1.1) holds for the family {Λ_1∪Λ_2: (Λ_1,Λ_2)∈𝒞} and all m∈(θ,1), and Lemma R with m_1=θ gives the theorem. ∎

(The sign in (B) may depend on the pair; the constants do not. For ℓ=0: θ=0.)

**4.5 The special case.** *For a prime q: Z(q,S)≤|S|.* This is Chebotarev's theorem on the minors of the matrix (ζ^{jr}), ζ=e^{2πi/q}; short proof (in the way of Frenkel): 

(a) *If 0≠g∈𝔽_q[X] has degree <q and exactly s nonzero coefficients, then (X−1)^s∤g.* Induction on s; s=1 is clear. Let s>1. Dividing by a power of X we may assume g(0)≠0. If (X−1)^s|g, then (X−1)^{s−1}|g', and g' has exactly s−1 nonzero coefficients (the exponents 0<r<q are ≠0 in 𝔽_q), a contradiction.

(b) Let S'=S∪{0}, s=|S'|, |J|=s, and suppose (ζ^{jr})_{j∈J,r∈S'} is singular. Then there are c_r∈ℤ[ζ], not all 0, with Σ_{r∈S'}c_rζ^{jr}=0 for j∈J. With π=1−ζ we have ℤ[ζ]/(π)=𝔽_q and ∩_n(π^n)=0; dividing by a power of π we may assume that not all c_r are in (π). P=Σc_rX^r is divisible by Π_{j∈J}(X−ζ^j) in ℤ[ζ][X]; modulo π it becomes a nonzero polynomial of degree <q with at most s nonzero coefficients that is divisible by (X−1)^s. This contradicts (a).

So (ζ^{jr})_{j∈J,r∈S'} is invertible for |J|=|S|+1, and 1+Σ_{r∈S}c_rζ^{jr} cannot vanish on J.

Now let q be prime, no k with M(k)>T divisible by q, and all these k in s residue classes mod q. Let S⊂{1,…,q−1} be the set of these classes, ℓ=1, q_1=q. Then (A) holds and (B) is empty, θ=Z(q,S)/q≤s/q. There are finitely many S; the maximum of the bounds of Theorem 3 over these S is a uniform bound for all E with μ(E)≥m, for every fixed m>s/q. ∎

## 5. Lemma U
In this section 𝕂, G, Λ_1, Λ_2, R are as in Lemma U, Λ=Λ_1∪Λ_2, μ is the Haar measure of 𝕂, e_k (k∈G) are the characters. G is countable (𝕂 is metrizable) and torsion-free (𝕂 is connected). For k≠0 the image of e_k is a connected nontrivial subgroup of the circle, so e_k maps 𝕂 onto the circle and μ to the arc length measure; hence

 (5.1) μ({x: e_k(x)=ζ})=0 for k≠0 and |ζ|=1.

For μ(E)>0 let V_E be the closed space of all f∈L²_Λ(𝕂) with f=0 a.e. on E.

**5.1 Proposition.** *dim V_E<∞ for every E with μ(E)>0.*

*Proof.* Suppose dim V_E=∞. Let γ_1,γ_2,… be orthonormal in V_E, α_l=P_1γ_l, β_l=P_2γ_l. Then γ_l→0 weakly, so α_l→0, β_l→0 weakly; in particular α̂_l(λ)→0, β̂_l(λ)→0 for every λ.

*(1) Squares.* For bounded φ the operator T_φ=P_1(φ−∫φ)P_1 is Hilbert–Schmidt (1.2), hence compact, so ∫φ|α_l|²−∫φ·‖α_l‖²=⟨T_φγ_l,γ_l⟩→0; the same holds for β_l. For φ=1_E: as β_l=−α_l on E, we get μ(E)(‖α_l‖²−‖β_l‖²)→0. Since ‖α_l‖²+‖β_l‖²=1, both tend to 1/2, and

 (5.2) ∫φ|α_l|²dμ→½∫φ dμ for all bounded φ.

*(2) Mixed products.* Let c_l(k)=∫α_lβ̄_l ē_k dμ=Σ_{a∈A_k}α̂_l(a)·conj β̂_l(a−k), where A_k={a∈Λ_1: a−k∈Λ_2}. These numbers are bounded and G is countable; pass to a subsequence with c_l(k)→c(k) for all k∈G. We have c(0)=0, because A_0=∅. *Claim:*

 (5.3) Σ_{k∈G}|c(k)| ≤ 1/2.

Let H⊂G be finite and B_k=A_k−k={b∈Λ_2: b+k∈Λ_1}. For k≠k' the set A_k∩A_{k'} has at most R elements: for a in it a−k,a−k'∈Λ_2 have the difference k'−k≠0, and this pair determines a. In the same way |B_k∩B_{k'}|≤R (b+k, b+k'∈Λ_1). So the set D of all points that lie in two of the A_k (k∈H) or in two of the B_k (k∈H) is finite. By Cauchy–Schwarz

 Σ_{k∈H}|c_l(k)| ≤ (Σ_{k∈H}Σ_{a∈A_k}|α̂_l(a)|²)^{1/2}(Σ_{k∈H}Σ_{b∈B_k}|β̂_l(b)|²)^{1/2}
 ≤ (‖α_l‖²+|H|Σ_{a∈D}|α̂_l(a)|²)^{1/2}(‖β_l‖²+|H|Σ_{b∈D}|β̂_l(b)|²)^{1/2} → 1/2.

So Σ_{k∈H}|c(k)|≤1/2 for all finite H, which is (5.3).

*(3) Contradiction.* Let F=Σ_kc(k)e_k, a continuous function. By (E2) ‖α_lβ̄_l‖≤‖α_l‖_4‖β_l‖_4≤(1+R)^{1/2}, and the Fourier coefficients of α_lβ̄_l converge to those of F; so α_lβ̄_l→F weakly in L²(𝕂). On E we have α_lβ̄_l=−|α_l|². With (5.2) for φ=ψ1_E, ψ bounded, we get ∫_EψF=−½∫_Eψ. So F=−1/2 a.e. on E. For almost every x∈E

 1/2=Σ_kRe(−c(k)e_k(x)) ≤ Σ_k|c(k)| ≤ 1/2,

hence −c(k)e_k(x)=|c(k)| for every k. As c(0)=0 and Σ|c(k)|=1/2, there is k≠0 with c(k)≠0, and e_k is constant a.e. on E. This contradicts (5.1). ∎

**5.2 Trigonometric polynomials.** *If g=Σ_{λ∈Λ'}c_λe_λ with a finite set Λ'⊂G is not 0, then μ(g=0)=0.* The group generated by Λ' is finitely generated and torsion-free, so it has a basis k_1,…,k_d. The map x↦(e_{k_1}(x),…,e_{k_d}(x)) sends μ to the Haar measure of the d-dimensional torus (all nontrivial characters have integral 0), and g is a nonzero Laurent polynomial of these d variables. The zero set of a nonzero Laurent polynomial has measure 0 on the torus: this is clear for d=1, and for d>1 one writes it as Σ_nP_n(z_1,…,z_{d−1})z_d^n, uses induction for one P_n≠0 and Fubini's theorem. (For d=0 g is a nonzero constant.)

**5.3 Proof of Lemma U.** Let f∈L²_Λ(𝕂), f=0 on E, μ(E)>0, and suppose f≠0. By 5.2 spec f is infinite. Let f_t(x)=f(x+t), t∈𝕂. Then f_t∈L²_Λ(𝕂) and f_t=0 on E−t.

*(a) For every nonempty open U⊂𝕂 the functions f_t, t∈U, span a space W_U of infinite dimension.* Let λ_1,…,λ_n∈spec f be different. We have f̂_t(λ_i)=e_{λ_i}(t)f̂(λ_i). If the vectors (e_{λ_i}(t)f̂(λ_i))_{i≤n}, t∈U, did not span ℂ^n, there would be (c_i)≠0 with Σ_ic_if̂(λ_i)e_{λ_i}(t)=0 for all t∈U; this is a nonzero trigonometric polynomial that vanishes on a set of positive measure, against 5.2. So the linear map W_U→ℂ^n, g↦(ĝ(λ_i))_i, is onto, and dim W_U≥n. Here n is arbitrary.

*(b)* The function t↦μ(E∖(E−t)) is continuous and vanishes at t=0. So U_i={t: μ(E∖(E−t))<2^{−i−1}μ(E)} (i=1,2,…) is open and contains 0. By (a) we can choose one after another t_i∈U_i such that f_{t_i} is not in the span of f_{t_1},…,f_{t_{i−1}}. Let E*=∩_{i≥1}(E∩(E−t_i)). Then

 μ(E*) ≥ μ(E)−Σ_i2^{−i−1}μ(E)=μ(E)/2>0,

and all f_{t_i} vanish on E*. So V_{E*} contains infinitely many linearly independent functions, against Proposition 5.1. Hence f=0. ∎

*Where the hypotheses enter:* connectedness in (5.1) and 5.2; the bound R in the compactness of T_φ, in (E2) and in |A_k∩A_{k'}|≤R; disjointness in c(0)=0.

## 6. Proposition 2
It is enough to show: every subsequence has a further subsequence along which max|α̂_n|→0 and max|β̂_n|→0. We pass to subsequences without changing the notation.

**6.1 Large coefficients.** For each n number the frequencies of α_n: λ_{n,1},λ_{n,2},… (different elements of Λ_1^{(n)}, finitely or infinitely many) with |α̂_n(λ_{n,1})|≥|α̂_n(λ_{n,2})|≥…>0. Let a_{n,i}=α̂_n(λ_{n,i}), and a_{n,i}=0 if there is no λ_{n,i}. In the same way we define κ_{n,i}∈Λ_2^{(n)} and b_{n,i}=β̂_n(κ_{n,i}). As ‖α_n‖=‖β_n‖=1,

 (6.1) |a_{n,i}|≤i^{−1/2}, |b_{n,i}|≤i^{−1/2}.

Pass to a subsequence with a_{n,i}→a_i, b_{n,i}→b_i for all i. Then Σ|a_i|²≤1, Σ|b_i|²≤1. Let I={i: a_i≠0}, I'={i: b_i≠0}. For i∈I (i∈I') the frequency λ_{n,i} (κ_{n,i}) exists for all large n. Since |a_1|=lim max|α̂_n| and |b_1|=lim max|β̂_n|, and |a_i|, |b_i| do not increase with i, we have to show **I=I'=∅**. Suppose not.

**6.2 The limit group.** Let H be the free abelian group with the basis {x_i: i∈I}∪{y_i: i∈I'}. For v=Σm_ix_i+Σm'_iy_i∈H let v(n)=Σm_iλ_{n,i}+Σm'_iκ_{n,i}∈ℤ (defined for large n). H is countable; by a diagonal argument we pass to a subsequence such that for each v∈H

 (6.2) either v(n)=0 for all large n, or v(n)≠0 for all large n.

Let H_0 be the subgroup of all v with v(n)=0 for all large n, and G=H/H_0; [v] is the class of v. G is countable, and torsion-free: if m≥1 and mv∈H_0, then m·v(n)=0, so v(n)=0 for all large n. So the dual group 𝕂 of the discrete group G is compact, metrizable and connected (a compact abelian group is connected iff its dual is torsion-free; Rudin, *Fourier Analysis on Groups*, 2.2.6 and 2.5.6). Let

 Λ_1={[x_i]: i∈I}, Λ_2={[y_i]: i∈I'}⊂G.

*The [x_i] are different, the [y_i] are different, and Λ_1∩Λ_2=∅*, because λ_{n,i}≠λ_{n,j}, κ_{n,i}≠κ_{n,j} for i≠j and λ_{n,i}≠κ_{n,j} always. *Each r≠0 of G has at most one representation as a difference in Λ_1:* let [x_i]−[x_j]=[x_{i'}]−[x_{j'}]=r≠0. Then i≠j and λ_{n,i}−λ_{n,j}=λ_{n,i'}−λ_{n,j'}≠0 for large n; as Λ_1^{(n)}∈𝒵_1, i=i' and j=j'. The same holds for Λ_2. So Λ_1,Λ_2 satisfy the hypotheses of Lemma U with R=1. Let

 α=Σ_{i∈I}a_i[x_i]∈L²_{Λ_1}(𝕂), β=Σ_{i∈I'}b_i[y_i]∈L²_{Λ_2}(𝕂)

(the elements of G are the characters of 𝕂).

**6.3 The squares converge.** *Let v∈H, g=[v], k_n=v(n). Then (α_n²)^(k_n)→(α²)^(g) and (β_n²)^(k_n)→(β²)^(g).*

*Proof.* It suffices to treat α. By (F2) of Section 3, (α_n²)^(k)=Σ_{λ+λ'=k}α̂_n(λ)α̂_n(λ') has at most one unordered pair {λ,λ'}; the same is true for (α²)^(g)=Σ_{[x_i]+[x_j]=g}a_ia_j, because (F1), (F2) hold in G for sets with R=1 (if [x_i]+[x_j]=[x_{i'}]+[x_{j'}], then λ_{n,i}+λ_{n,j}=λ_{n,i'}+λ_{n,j'} for large n, so {i,j}={i',j'}).

*Case 1: g=[x_i]+[x_j] with i,j∈I.* Then λ_{n,i}+λ_{n,j}=k_n for large n. So (α_n²)^(k_n)=εa_{n,i}a_{n,j}→εa_ia_j=(α²)^(g) with ε=2 if i≠j, ε=1 if i=j.

*Case 2: there are no such i,j.* Then (α²)^(g)=0. Suppose |(α_n²)^(k_n)|≥ε_0>0 for infinitely many n. For these n there are indices i,j (depending on n) with λ_{n,i}+λ_{n,j}=k_n and 2|a_{n,i}||a_{n,j}|≥ε_0, so |a_{n,i}|,|a_{n,j}|≥ε_0/2, and by (6.1) i,j≤4/ε_0². So one pair (i,j) occurs for infinitely many n. For it |a_i|,|a_j|≥ε_0/2, thus i,j∈I, and the element x_i+x_j−v of H has the value 0 for infinitely many n. By (6.2) it is in H_0, i.e. g=[x_i]+[x_j], which is Case 1. Contradiction. ∎

**6.4 End of the proof.** Since w_n²=1, α_n²−β_n²=(α_n−w_nβ_n)(α_n+w_nβ_n), so

 sup_k|(α_n²)^(k)−(β_n²)^(k)| ≤ ‖α_n²−β_n²‖_1 ≤ 2‖α_n−w_nβ_n‖→0.

With 6.3 (α²)^(g)=(β²)^(g) for all g∈G. As α²,β²∈L¹(𝕂), this gives α²=β² a.e., i.e. (α−β)(α+β)=0 a.e. on 𝕂. So one of the functions α−β, α+β vanishes on a set of positive measure. Both have their spectrum in Λ_1∪Λ_2, so by Lemma U one of them is 0: α=β or α=−β. The spectra of α and β are disjoint, hence α=β=0. But α has the Fourier coefficients a_i≠0 (i∈I) and β has b_i≠0 (i∈I'), and I∪I'≠∅. Contradiction. So I=I'=∅, i.e. max|α̂_n|→0 and max|β̂_n|→0 along the subsequence, which proves Proposition 2. ∎

*Remark.* R=1 is essential for 6.3: there a sum k comes from only one pair {λ,λ'}. For R≥2 a sum can have many representations (sets that contain many pairs λ,k−λ), and then many small coefficients could contribute to the limit; so this proof does not extend to R≥2 as it stands. The values ±1 of w_n enter only through w_n²=1.

## 7. Order of the constants, uniformity, remarks
**7.1 Order of the constants.**

| result | order of choice | depends on |
|---|---|---|
| Lemma R | N(·), ε(·) given on (m_1,1) → 𝐂(m), m>m_1 (by contradiction, not explicit) | m, m_1, N(·), ε(·) |
| Theorem 1' | R, c=c(𝒞) → m_1=1/2−c²/4 → m → N(m)=⌈4R/(m−m_1)²⌉, ε(m)=(m−m_1)/2 → Lemma R | m, c, R |
| Theorem 4 | class 𝒞_{4,2} fixed → c=c(𝒞_{4,2})>0 (by contradiction, Prop. 2) → m_0=1/2−c²/8 → C_0=𝐂(𝒞_{4,2},m_0) | nothing |
| Theorem 3 | R,T,(q_i,S_i) → Z(q_i,S_i), η(q_i,S_i), θ → m → κ → δ → δ_0 → N(m) → ε(m) → Lemma R | m,R,T,(q_i,S_i) |

**7.2 Uniformity in the spectra.** The spectra enter Lemma R only through (1.1). In Theorem 1' they enter only through R (estimate (E1)) and c(𝒞). In Theorem 3 they enter only through R, T and the properties (A), (B) of {k: M(k)>T}. In Theorem 4 they enter through R=1, the numbers in 3.3, 3.4 (absolute) and Proposition 2, which is a statement about arbitrary sequences of spectra. In (3.1) the limit n→∞ is taken along a sequence of pairs that may change with n; nothing is assumed about convergence of the spectra. Lemma U is qualitative (one fixed pair in one fixed group) and is used only for the limit objects in Section 6.

**7.3 The set E and w.** All statements are for arbitrary measurable E and w. In Theorem 1' and Theorem 3 only μ(E)≥m is used.

**7.4 A second proof of Theorem 4.** After this report was finished I proved Theorem 5 of `n132_B2new_blind_statements.md` (report `n132_B2new_blind_reconstruction.md`). Its case J=2, R=1 contains Theorem 4, with a bound for all E of positive measure and with a B_3-set instead of the B_4-set. That proof does not use Theorem 1, Proposition 2 or Lemma U.

**7.5 Degenerate cases that I checked.** Λ_1 or Λ_2 empty or finite (then (1.1) is empty for large N, and Lemma R still applies); α_l=0 or β_l=0 in (2.1); a=a' in the multisets e_{ij}; coinciding points in 3.3 (probability ≤10η²); ℓ=0, S_i=∅ (Z=0, η=1) and K=∅ (G_0=1) in Theorem 3; M(k)=∞; 𝕂 trivial in Lemma U; m=1.
