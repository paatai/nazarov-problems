Curated by Paata Ivanisvili

# N162, constructor B, seventh report: blind reconstruction of Theorems 1 and 2

Started: Wednesday 30 December 2026, 10:20 AM PT. Input: only `blind_inputs/n162_B7_blind_statements.md` (md5 367f2ab8...).

## Verdict table

| Claim | Verdict | Level |
|---|---|---|
| Theorem 1 | PROVED (slightly stronger: log(2+log N) in place of log(2+L_N log N)) – Part A | 1 |
| Theorem 2 | PROVED – Part B (from Theorem 1) | 1 |

## What I knew before (disclosure)
On 29 December I wrote myself the blind reconstruction A of an earlier version of this target (statements with a Green function hypothesis nG(d) ≤ 1 and exponent 8 instead of the present form). From that work I remember my own proof of the bound exp(C l⁴), l = log(en/d): descent in the index with Brownian motion stopped at small discs about later nodes, block costs, first and second moment of the number of "records". I do not open that file or any other file in the forbidden folders now. The present statements are different: (i) no Green function hypothesis, only the separation δ_N; (ii) one factor log N is replaced by a double logarithm. For these two points I have no information beyond the statements file. As I wrote that earlier text myself, I know its content; so the descent (Lemma A1), the potential of a block (Lemma A2 in its old form with a Green function hypothesis) and the first/second moment estimates (Lemmas A3 with β=0, A4) are **not** new discoveries of this run. New in this run, found from the statements alone: the version of Lemma A2 without any bound off K (choice of the level e), the shifted moments β≥1, and Lemma A5 (number of pairs met by a path), which gives the double logarithm. No level 2 file was requested.

## Working notes (history only; the proofs are Parts A and B)
The notes marked "open" or "to do" were settled in Part A. The inequality in (N4) was only a possible route: it is neither proved nor used. The bound for n in the last note is Lemma A5.

### Step notes (saved 10:20 AM)
(N1) Without a Green function hypothesis there is no upper bound for |w_t| off K. It is enough to work at nodes: T := max over 0≤t≤N, 0≤j≤N of M_t − log|∏_{i<t,i≠j}(x_j−x_i)|. Upper bounds log|w_t(x_i)| ≤ M_t are free for i ≥ t (x_i∈K). For the target y=x_j with j<t they are needed only at levels t where M_t − log|w_t^{(j)}(y)| > 0; at the first level where this fails one stops, because y is good there. So the block bound Σ_{m∈I}g_E(x_m,y) ≤ C(T+L) survives.
(N2) What is new: number of dyadic classes of hitting probabilities log N → log(2+L log N). Needed: nodes with small g_E(x_m,y) must have a small total cost. (open)
### Step notes (saved 10:22 AM)
Notation: D_t(x)=M_t−log|w_t(x)| (own factor omitted at nodes), blocks I_b=[N−2^{b+1},N−2^b), γ_m(y)=g_{E_{m+1}}(x_m,y), q_m = probability that D_m is hit before E_{m+1}, S_{b,k}=Σ q_m(y) over m∈I_b with q_m∈(2^{−k−1},2^{−k}], Ψ_b(y)=Σ_{i∈I_b}g_{J_b}(x_i,y) (J_b = later nodes).
(N3) From first and second moment: λ·Σ_k S_{b,k}² ≤ C(Ψ_b(y)+λ·#classes). So the total cost is ≤ Cλ log²N + C(λ log²N·Σ_bΨ_b(y))^{1/2} (Cauchy–Schwarz over all pairs (b,k), at most C log²N of them).
(N4) Hence Theorem 1 follows from **Σ_bΨ_b(y) ≤ C(T+L)·log(2+L log N)** (trivial is T log N). One part of Σ_bΨ_b telescopes: Σ_b(c_b−U_{I_b}(y)) = D_N(y)−… ≤ T. The other part is Σ_b∫(D_{N_{b+1}}−D_{N_b})dω_b, ω_b = hitting law on J_b. This is the key sum. (open)
### Step notes (saved 10:27 AM): the idea that gives the double logarithm (found at level 1)
For Brownian motion from y let u(m)=P_y(D_m is hit before all D_j, j>m) ("m is a record"), b(m) = dyadic block of N−m, k(m)=⌊log₂1/u(m)⌋. Along a path the records have increasing index, so b decreases. The class k can go **down** along a path only by about Λ′+β, β = change of b, Λ′=log(2+T): if i<m are both records and u(i) ≤ 2^{−j}u(m), then Σ_i P(F_i∩F_m) ≤ (2/λ)Σ_i u(i)G(i,m) ≤ (2/λ)2^{−j}u(m)·a_m^{(β)}, a_m^{(β)}=Σ_{i in block b(m)+β}G(i,m), and Σ_m u(m)a_m^{(β)} is controlled by the first moment (≤ C T 2^β per block). So a path visits only n ≤ C log N·Λ′ pairs (b,k), not log²N. With Z_{b,k} = number of records in the pair (b,k):
 R = E Σ Z_{b,k} ≤ (E n)^{1/2}(E Σ Z_{b,k}²)^{1/2}, EΣZ² ≤ R + (C/λ)·T·log N,
hence R ≤ C log N Λ′ + C log N(Λ′T/λ)^{1/2}, T ≤ Cλ(1+R), so T ≤ Cλ log²N·Λ′ – exactly Theorem 1. To do: details, and the block bound without Green function hypothesis (N1).

## Part A. Theorem 1 (complete proof)

I prove the slightly stronger bound **T ≤ C(ℓ) L_N log²N · log(2+log N)** for the quantity T below (note log N ≤ 2L_N). C, c = absolute constants, C_ℓ depends only on ℓ.

### A.0 Conventions
N ≥ 2. K is infinite, so ‖w_t‖>0 and |w_t(x_t)|>0: the points x_0,…,x_N are different and δ:=δ_N>0. ρ:=δ/3, ε:=ρ²/N, λ:=log(2ρ/ε)=log(6N/δ), D_i := closed disc (x_i,ε). As δ ≤ 1: ε/ρ ≤ 1/6 and ε/δ ≤ 1/(9N). The N+1 discs of radius δ/2 about the x_i are disjoint and lie in a disc of radius 1+δ/2, so N ≤ 9/δ², log N ≤ 2L_N, 1 ≤ λ ≤ log(54/δ³) ≤ 3L_N, log(1/ε)=log(9N/δ²) ≤ 2λ.
D(x_i,2ρ) contains no other node and does not meet any other D_l.

For a finite union E of these discs: g_E(x,y) Green function of Ĉ∖E, ω_y^E harmonic measure, P_y Brownian motion from y, t(E) hitting time. Used:
(G1) g_E(x,y) = ∫log|x−t|dω_y^E(t) − log|x−y| + g_E(y,∞) (x≠y outside E).
(G2) E⊂E′, y∉E′, x∉E: g_E(x,y)−g_{E′}(x,y) = ∫_{∂E′∖E}g_E(x,t)dω_y^{E′}(t) ≥ 0.
(H) u ≥ 0 harmonic in D(x_i,2ρ), |t−x_i|≤ε ⇒ ½u(x_i) ≤ u(t) ≤ 2u(x_i). (Harnack constant (1+q)/(1−q), q=ε/(2ρ)≤1/12.)

**The number T.** For 0≤t≤N, 0≤j≤N let w_t^{(j)}(z)=∏_{i<t,i≠j}(z−x_i), D_t(j) := M_t − log|w_t^{(j)}(x_j)|, T := max_{t,j} D_t(j) < ∞. D_0(j)=0, so T ≥ 0. For j ≥ t: w_t^{(j)}=w_t and D_t(j) ≥ 0, because x_j∈K. D_t(t) ≤ ℓ for t ≥ 1. The claim of Theorem 1 is a bound for D_N(j), j<N.

Let T=D_ν(j), 1≤ν≤N, y:=x_j. If T ≤ ℓ we are done; so T>ℓ, T>0, j≠ν.
*Lower end e of the descent.* If j>ν put e:=0. If j<ν let e be the largest t∈[j+1,ν] with D_t(j) ≤ 0, and e:=j+1 if there is none. In all cases
(1) e ≤ ν−1 or (e=ν and then T ≤ ℓ, excluded); D_e(j) ≤ ℓ; D_t(j) ≥ 0, i.e. log|w_t^{(j)}(y)| ≤ M_t, for e<t≤ν.
(D_{j+1}(j)=M_{j+1}−log|w_j(x_j)| ≤ M_j−log|w_j(x_j)| ≤ ℓ since diam K≤1; for j=0 it is M_1 ≤ 0.)
Put E_m := ∪_{m≤i≤ν}D_i. For m>e (and m=e) the point y is not in E_m, since y=x_j with j<e or j>ν.

### A.1 Descent
For e ≤ m < ν put γ_m := g_{E_{m+1}}(x_m,y), u(m) := P_y(t(D_m) < t(E_{m+1})) = ω_y^{E_m}(∂D_m).
**Lemma A1.** (i) λu(m) ≤ γ_m ≤ 4λu(m). (ii) T ≤ 2ℓ+1+(1+ℓ)Σ_{m=e}^{ν−1}γ_m.
*Proof.* (i) By (G2) with E=E_{m+1}, E′=E_m, x=x_m: γ_m=∫_{∂D_m}g_{E_{m+1}}(x_m,t)dω_y^{E_m}(t). For |t−x_m|=ε the integrand is ≥ the Green function of D(x_m,2ρ), i.e. ≥ λ. It is ≤ g_{D_ν}(x_m,t), since D_ν⊂E_{m+1}. For the exterior of a disc with centre a, radius ε, the Green function is log(|ε²−(x−a)(t̄−ā)|/(ε|x−t|)); here |x_m−x_ν|≤1, |t−x_ν|≤1+ε, |x_m−t|=ε, so it is ≤ log(2/ε²)=log(162N²/δ⁴) ≤ log((6N/δ)⁴)=4λ.
(ii) For e≤m≤ν and m≤i≤ν let q_m(i):=ω_y^{E_m}(∂D_i); Σ_iq_m(i)=1 and q_{m−1}(i) ≤ q_m(i) for i≥m, so Σ_{i≥m}(q_m(i)−q_{m−1}(i))=q_{m−1}(m−1)=u(m−1). Put S_m := Σ_{i=m}^νq_m(i)log|w_m(x_i)| − log|w_m^{(j)}(y)|. Then S_ν=log|w_ν(x_ν)|−log|w_ν^{(j)}(y)| ≥ M_ν−ℓ−log|w_ν^{(j)}(y)|=T−ℓ, and S_e ≤ M_e−log|w_e^{(j)}(y)|=D_e(j) ≤ ℓ (x_i∈K). For e<m≤ν we have j≠m−1, w_m=w_{m−1}·(z−x_{m−1}), so
 S_m = Σ_{i≥m}q_m(i)log|w_{m−1}(x_i)| − log|w_{m−1}^{(j)}(y)| + c_m, c_m=Σ_{i≥m}q_m(i)log|x_i−x_{m−1}|−log|y−x_{m−1}|.
As log|w_{m−1}(x_i)| ≤ M_{m−1} ≤ log|w_{m−1}(x_{m−1})|+ℓ (for m=1 trivial), moving the masses q_m(i)−q_{m−1}(i) to x_{m−1} gives S_m ≤ S_{m−1}+ℓu(m−1)+c_m. On ∂D_i, |log|t−x_{m−1}|−log|x_i−x_{m−1}|| ≤ −log(1−ε/δ) ≤ 2ε/δ ≤ 1/N; so by (G1) c_m ≤ g_{E_m}(x_{m−1},y)−g_{E_m}(y,∞)+1/N ≤ γ_{m−1}+1/N. Also u(m−1) ≤ γ_{m−1}/λ ≤ γ_{m−1}. Sum over m=e+1,…,ν. ∎

### A.2 The potential of a block
**Lemma A2.** Let e+1≤N₀<N₁≤N₂<ν, I=[N₀,N₁), J=[N₂,ν), E_J=∪_{i∈J}D_i. Then Σ_{i∈I}g_{E_J}(x_i,y) ≤ (1+|I|/|J|)T₁, T₁:=2T+2λ+1.
*Proof.* Note j∉I∪J. Let U_I=Σ_{i∈I}log|·−x_i|, U_J likewise, c_I=M_{N₁}−M_{N₀}, c_J=M_ν−M_{N₂}, ω=ω_y^{E_J}. By (G1) the sum is ∫U_Idω−U_I(y)+|I|g_{E_J}(y,∞).
(a) Let t∈∂D_i, i∈J. Then |U_I(t)−U_I(x_i)| ≤ N·2ε/δ ≤ 1, and U_I(x_i)=log|w_{N₁}(x_i)|−log|w_{N₀}(x_i)| ≤ M_{N₁}−(M_{N₀}−T)=c_I+T, because i≥N₁, x_i∈K, D_{N₀}(i)≤T.
(b) U_I(y)=log|w_{N₁}^{(j)}(y)|−log|w_{N₀}^{(j)}(y)| ≥ (M_{N₁}−T)−M_{N₀}=c_I−T by (1), as N₀>e.
(c) The function |J|g_{E_J}(·,∞)−U_J is bounded and harmonic in Ĉ∖E_J, so |J|g_{E_J}(y,∞)=U_J(y)−∫U_Jdω. Here U_J(y) ≤ M_ν−(M_{N₂}−T)=c_J+T by (1). For t∈∂D_i, i∈J: U_J(t) ≥ log ε−1+log|w_ν^{(i)}(x_i)|−log|w_{N₂}(x_i)| ≥ −2λ−1+(M_ν−T)−M_{N₂}. So |J|g_{E_J}(y,∞) ≤ 2T+2λ+1=T₁.
Together: sum ≤ (c_I+T+1)−(c_I−T)+(|I|/|J|)T₁. ∎
(No upper bound for the polynomials off K is used; at y it is replaced by the choice of e.)

### A.3 First and second moment
Blocks: for 0≤b≤B−1, B:=⌊log₂N⌋+1, let I_b:={m∈[e+1,ν) : 2^b ≤ ν−m < 2^{b+1}}. So I_0 ⊂ {ν−1}, |I_b|≤2^b, the I_b cover [e+1,ν). If i<m, i∈I_{b′}, m∈I_b, then b′≥b. For i<m in [e+1,ν) put G(i,m):=g_{E_{m+1}}(x_i,x_m), and for m∈I_b, β≥0
 a_m^{(β)} := Σ_{i∈I_{b+β}, i<m} G(i,m).
**Lemma A3 (first moment).** For b≥1, β≥0: Σ_{m∈I_b}u(m)a_m^{(β)} ≤ 2^{β+3}T₁.
*Proof.* Let I_b≠∅, m⁺:=ν−2^b+1 and Ψ_m:=Σ_{i∈I_{b+β},i<m}g_{E_m}(x_i,y) for e+1≤m≤m⁺. E_{m⁺} contains the discs of J=[m⁺,ν), |J|=2^b−1≥2^{b−1}; by Lemma A2 (I_{b+β} is an interval [N₀,N₁) with e+1≤N₀, N₁≤m⁺) and monotonicity Ψ_{m⁺} ≤ (1+2^{b+β}/2^{b−1})T₁ ≤ 2^{β+2}T₁. Let m∈I_b, i<m. By (G2), (H) (g_{E_{m+1}}(x_i,·) is positive harmonic in D(x_m,2ρ))
 g_{E_{m+1}}(x_i,y)−g_{E_m}(x_i,y)=∫_{∂D_m}g_{E_{m+1}}(x_i,t)dω_y^{E_m}(t) ≥ ½u(m)G(i,m).
So Ψ_{m+1}−Ψ_m ≥ ½u(m)a_m^{(β)} (for β=0 the term i=m of Ψ_{m+1} is ≥0). Sum over m∈I_b; Ψ≥0. ∎

Let F_m be the event {t(D_m)<t(E_{m+1})} ("m is a record"), e+1≤m<ν; P_y(F_m)=u(m).
**Lemma A4 (two records).** P_y(F_i∩F_m) ≤ (2/λ)u(i)G(i,m) for e+1≤i<m<ν.
*Proof.* On F_i∩F_m: t(D_i)<t(E_{i+1})≤t(D_m)<t(E_{m+1}). By the strong Markov property at t(D_i) the probability is ≤ u(i)·max_{t∈∂D_i}P_t(t(D_m)<t(E_{m+1})). By the proof of Lemma A1(i) with t in place of y, λP_t(…) ≤ g_{E_{m+1}}(x_m,t), and this is ≤ 2g_{E_{m+1}}(x_m,x_i) by (H) in D(x_i,2ρ). ∎

### A.4 The number of pairs (block, class) met by a path
Let 𝓜:={m∈[e+1,ν−1) : u(m)>1/N}, k(m):=⌊log₂(1/u(m))⌋∈[0,log₂N], so 2^{−k−1}<u(m)≤2^{−k}. For b≥1, k≥0 let Z_{b,k} be the number of records m∈𝓜∩I_b with k(m)=k, and n:=#{(b,k) : Z_{b,k}≥1}. X:=T₁/λ, Λ₁:=log₂(2+64XB²), h_β:=⌈2β+Λ₁⌉.
**Lemma A5.** E n ≤ B(Λ₁+7).
*Proof.* Call a pair of records i<m in 𝓜, i∈I_{b+β}, m∈I_b, *bad* if k(i) ≥ k(m)+h_β. Then u(i) ≤ 2^{−k(i)} ≤ 2^{−h_β}2^{−k(m)} < 2^{1−h_β}u(m). By Lemmas A4, A3 the expected number of bad pairs is at most
 Σ_{β≥0}Σ_{b=1}^{B−1}(2/λ)2^{1−h_β}Σ_{m∈I_b}u(m)a_m^{(β)} ≤ (4/λ)Σ_βB·2^{−2β−Λ₁}2^{β+3}T₁ ≤ 64XB2^{−Λ₁} ≤ 1/B.
On a path without bad pairs let b_1>b_2>…>b_v be the blocks that contain records of 𝓜, K_a and κ_a the largest and smallest k(m) of these records in I_{b_a}. A record i∈I_{b_a} with k(i)=K_a and a record m∈I_{b_{a+1}} with k(m)=κ_{a+1} satisfy i<m, so κ_{a+1}>K_a−h_{b_a−b_{a+1}}. Hence
 n ≤ Σ_a(K_a−κ_a+1) ≤ v+K_v−κ_1+Σ_{a<v}h_{b_a−b_{a+1}} ≤ B+log₂N+2B+B(Λ₁+1) ≤ B(Λ₁+5).
On the other paths n ≤ B(log₂N+1) ≤ 2B²; their probability is ≤ 1/B. ∎

### A.5 End of the proof of Theorem 1
Let R′:=Σ_{m∈𝓜}u(m)=E ΣZ_{b,k} (sums over b≥1, k≥0).
*Second moment inside one pair.* If i<m belong to the same pair (b,k), then u(i)≤2^{−k}<2u(m). By Lemmas A4, A3 (β=0)
 E ΣZ_{b,k}² ≤ R′+2Σ_{b,k}Σ_{i<m in (b,k)}(2/λ)u(i)G(i,m) ≤ R′+(8/λ)Σ_{b=1}^{B−1}Σ_{m∈I_b}u(m)a_m^{(0)} ≤ R′+64XB.
*Cauchy–Schwarz.* On every path ΣZ_{b,k} ≤ n^{1/2}(ΣZ_{b,k}²)^{1/2}. Hence R′² ≤ E n·(R′+64XB), so with Λ₂:=Λ₁+7 and Lemma A5
 R′ ≤ E n+(64XB·E n)^{1/2} ≤ BΛ₂+8B(XΛ₂)^{1/2}.
*Sum of the costs.* The indices of [e,ν) outside 𝓜 are m=e, m=ν−1 and those with u(m)≤1/N; they contribute ≤3 to Σu(m). By Lemma A1
 T ≤ 2ℓ+1+4(1+ℓ)λ(3+R′).
As λ≥1, X=(2T+2λ+1)/λ ≤ C(1+ℓ)(1+R′) ≤ C(1+ℓ)(BΛ₂+B(XΛ₂)^{1/2}), and therefore (x≤a+bx^{1/2} ⇒ x≤2a+b²)
 X ≤ C(1+ℓ)²B²Λ₂, Λ₂=7+log₂(2+64XB²).
Put Y:=2+64XB². Then Y ≤ C_ℓB⁴(7+log₂Y), so log₂Y ≤ C_ℓ+4log₂B+log₂(7+log₂Y) ≤ C_ℓ+4log₂B+C+½log₂Y, i.e. Λ₂ ≤ C_ℓ(1+log B). As B ≤ 3 log N for N≥2, we get Λ₂ ≤ C_ℓ log(2+log N) and
 T ≤ λX/2 ≤ C_ℓ L_N log²N·log(2+log N).
For 0≤j<N we have w_N^{(j)}(x_j)=w_N′(x_j), so log(‖w_N‖_K/|w_N′(x_j)|)=D_N(j) ≤ T. Since L_N ≥ log 22 > 1, log(2+log N) ≤ log(2+L_N log N). **Theorem 1 is proved** (with the smaller factor log(2+log N)). ∎

Remark. The proof also bounds D_t(j) for all 0≤t≤N, 0≤j≤N, in particular |w_t(x_j)| for later nodes j≥t.

## Part B. Theorem 2
Let K be uniformly perfect: K∩{cr≤|z−a|≤r}≠∅ for a∈K, 0<r≤diam K; diam K≤1.
**(B1)** Let g be the Green function of the unbounded component Ω of ℂ∖K with pole at ∞, extended by 0. *There are A≥1, b∈(0,1] depending on K with g(z)≤A dist(z,K)^b for dist(z,K)≤1.* This is well known; a proof: by Pommerenke (Arch. Math. 32 (1979), 192–199) cap(K∩D̄(a,r)) ≥ c₁r for a∈K, r≤diam K. Hence planar Brownian motion started in D(a,r) hits K before leaving D(a,Mr) with probability ≥ c₂ (M, c₂ depending on c₁ only), for Mr ≤ diam K. Let z∈Ω, |z−a|=dist(z,K)=s, a∈K. Iterating over the radii M^is, the probability to reach ∂D(a,diam K) before K is ≤ Cs^b. As g≤C on D(a,2), g(z) ≤ Cs^b.
(Detail: if E⊂D̄(a,r), cap E≥c₁r, μ its equilibrium measure, D=D(a,Mr), M≥4, then ∫g_D(z,t)dμ(t) is ≥ log((M−1)/2)>0 for |z−a|≤r and ≤ log(2M/c₁) everywhere; so the hitting probability is at least the quotient. Brownian motion from z∈Ω stays in Ω before it hits K; for s≥diam K the bound (B1) is trivial with a larger A.)

**(B2) Separation.** Let n≥3, d:=½(An)^{−1/b} ≤ ½. By the Bernstein–Walsh inequality |q(z)| ≤ ‖q‖_Ke^{n g(z)} ≤ e‖q‖_K for deg q≤n, dist(z,K)≤2d. Let 0≤i<l≤n. If |x_i−x_l|≤d, then Cauchy's estimate gives |w_l′|≤(e/d)‖w_l‖_K on D(x_i,d), and w_l(x_i)=0; so τ‖w_l‖_K ≤ |w_l(x_l)| ≤ |x_i−x_l|(e/d)‖w_l‖_K. Hence δ_n ≥ τd/e and L_n ≤ log(22e/(τd)) ≤ C(K,τ) log n.

**(B3)** Theorem 1 with N=n: for 0≤k<n
 log(‖w_n‖_K/|w_n′(x_k)|) ≤ C log n·log²n·log(2+log n) ≤ C log³n·loglog n,
because log(2+log n)/loglog n is bounded for n≥3 (its value at n=3 is about 12). This is the first claim of Theorem 2.

**(B4) Lebesgue constants.** The statements file does not define Λ_n; I use the usual definition for the nodes x_0,…,x_{n−1}, Λ_n=max_{z∈K}Σ_{k<n}|w_n(z)|/(|z−x_k||w_n′(x_k)|). Let z∈K, k<n, q_k(z)=w_n(z)/(z−x_k). If |z−x_k|≥d, then |q_k(z)|≤‖w_n‖_K/d. If |z−x_k|<d, then by the maximum principle in D(x_k,d) and (B2) |q_k(z)| ≤ max_{|t−x_k|=d}|w_n(t)|/d ≤ e‖w_n‖_K/d. So
 Λ_n = max_{z∈K}Σ_{k<n}|q_k(z)|/|w_n′(x_k)| ≤ n(e/d)exp(C log³n loglog n) ≤ exp(C′ log³n loglog n),
since log(ne/d) ≤ C log n ≤ C log³n loglog n for n≥3. **Theorem 2 is proved.** ∎

## Quoted facts
Green functions, harmonic measure, strong Markov property; Harnack's inequality; Bernstein–Walsh inequality; Pommerenke's theorem (uniformly perfect ⇔ capacity density), only in (B1). Order of constants: absolute constants C; C_ℓ; for Theorem 2 first A, b (from K), then C(K,τ). N (or n) is arbitrary.

## Points that decide the validity (for a checker)
1. Lemma A2 without bounds off K: at later nodes the upper bound is |w_t(x_i)|≤‖w_t‖ (i≥t); at the target y=x_j the levels are restricted to t>e, where |w_t^{(j)}(y)|≤‖w_t‖ by the choice of e.
2. Lemma A3 bounds the *weighted* sums Σu(m)a_m^{(β)} only at the target y; no bound for a single a_m is needed. The shift β costs 2^β, which is paid by h_β=2β+Λ₁.
3. Lemma A5: records have increasing index, so blocks decrease along a path; the class can drop by less than h_β between two records. This gives n ≤ C B Λ₁ instead of B² and thus one factor log N less than the plain summation over blocks and classes.

## Checks made and not made
- After the draft was complete I re-read Parts A and B line by line (finished before 10:35 AM PT) and compared the setting with the statements file. I found no gap. One estimate in Lemma A1(i), log(2/ε²) ≤ 4λ, did not follow from the inequality quoted for it (a term log 2 was missing); it is true and is now written out. This was my own reading; there is no other reader yet.
- Numerical test (point charges instead of discs, τ-Leja sequences with 97 points, τ=1 and 0.3, on a square, on a small cluster with 4 isolated points, on two clouds with one isolated point): in Lemma A1(i) the ratio γ_m/(λu(m)) was between 1.3 and 3.3 (proved bounds 1 and 4); Lemmas A1(ii), A2, A3 held with a large margin (largest ratio left/right side 0.35 for A2, 0.03 for A3). Nine targets (ν,j) in all. The test is weak: the constants are far from sharp, and only one target with a non-trivial choice e>j+1 and several blocks occurred. Lemmas A4, A5 were not tested. The proofs do not use the test.
- The test shows that upper bounds at earlier nodes really fail (D_t(j) down to −406 for the set with isolated points), so this argument needs a restriction such as the choice of e in A.0.
- Not examined: sharpness, novelty, the constructor's text.

Finished: Wednesday 30 December 2026, 10:35 AM PT.
