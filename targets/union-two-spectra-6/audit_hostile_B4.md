Curated by Paata Ivanisvili

# Hostile audit of n132_B4_audit_version.md (N132, constructor B, fourth file)
Started Wednesday 30 December 2026, 08:17 AM PT. Audited file: md5 2c1d9b95379d818983a8271d04746dc7 (checked). Scope: Sections 6, 5, 4. Section 3 is not audited. Other reports on this target were not read.

## 0. Verdicts
| claim | verdict |
|---|---|
| Theorem 16' (mass) | **VALID** |
| Theorem 16 (adding Λ(q)-sets, q>6, or sets with few proper relations to a uniform family) | **VALID** |
| Corollary 17 (fractional form) | **VALID**; for Λ(q)-sets it is equivalent to Theorem D, so the advertisement in Section 0 has to be changed (issue 1) |
| Corollary 18 | **VALID** |
| Theorem 15 (c(R)>0 ⟺ κ(R)>0) | **VALID** |
| Proposition 14 (random dense 𝔽_p³ model, all E at once) | **VALID** |
| Example (2) after Corollary 18 | **VALID WITH FIXES**: false as written for the results of Theorems B and C (issue 2, with a counterexample and the new text) |

No fatal error. Answers to the points that were to be attacked first:
- *Uniformity over 𝓜 and 𝒢:* 𝓜 enters only through J and c_𝓜(m), 𝒢 only through τ(·), N(·) of (F), that is through R,q,C,H (2.1, 3.1).
- *Order of N, ε, η, τ:* listed in 2.1 and 3.1; no circle. The thresholds go down along the selection (τ_{i+1}≤τ(κ²τ_i²)), so the error is a fixed small part of the mass σ of the final set S.
- *Finite → infinite spectra:* only through (K1), whose proof I read line by line.
- *Closedness under subsets:* holds after replacing 𝓜 by all subsets of its members, which does not change c_𝓜 (3.1).
- *Turán–Nazarov:* at most J+1 frequencies, constant B(J,m), independent of the k_j; own short proof in 2.2.
- *Theorem 15:* κ=0 ⟹ c=0 keeps α, β and their disjoint finite spectra, and w is defined by α, β. In c=0 ⟹ κ=0 the spectra come from the Reduction (finite, disjoint), and w=1−2·1_E is used only in step (1), to get ∫(2g)²≈1; the final α, β are new functions with the same spectra (4).
- *Proposition 14:* the union bound is over r∈𝔽_p³ only; the statement for all E is deterministic (5).

## 1. Sources and quotations
Read completely: paper/zygmund-union-lambda-q (Sections 1–7), paper/zygmund-union-transfer (Sections 1–3.1), paper/zygmund-union-few-scales Section 2 (Lemma 2.2, Remark 2.3), paper/zygmund-union-three-sums (Theorem 1.2, Lemma 4.1), constructor_B.md, _B2.md, _B3.md, the sheet (Theorems A–E, (xviii), (xix), (xxiv)–(xxviii)).
| quoted as | where it is | what I checked | result |
|---|---|---|---|
| (K1) = Lemma 2.1 of the eighth paper | lem:red there; complete proof in the sixth paper, Lemma 2.1 (without any condition on R) | hypotheses: hereditary, nonempty, all E with μ(E)≥m, all finite Λ; proof read line by line (Gram matrix of random translates; gain of measure) | correct, correctly quoted |
| (F) = Proposition 3.1 + Lemma 3.2 of the eighth paper | prop:few, lem:Theta | A,B⊂Λ disjoint, Λ may be larger than A∪B; A,B∈𝒵_R; A has (i) or (ii); own derivation of all steps, see 2.2 | correct, correctly quoted |
| (F) also = Proposition 12 | constructor_B3.md, Section 4 | only the case (i); case (ii) is Lemma 3.2(b) of the eighth paper | cosmetic: "Proposition 12 above" is not in this file |
| Theorem 1, Lemma 0, Reduction | constructor_B.md, Section 3; = Theorem 1.2 of the seventh paper, Remark 2.3 of the fourth | both directions, the levels m'<m | correct |
| Corollary 6.1 of the eighth paper | cor:classes | hypotheses R,T,T' and disjointness; own derivation | correct, correctly quoted |

## 2. Theorem 16' (mass)
### 2.1 Line by line
| step | what I checked | result |
|---|---|---|
| decomposition Λ=Γ⊔M^{(1)}⊔…⊔M^{(J)} | subsets of sets from 𝒵_R; every S⊂Γ is in 𝒢 (relations of S are relations of Γ; Λ(q)-constant and R are inherited) | ok |
| (6.1) | ∫_E\|G_S\| ≤ ((1/N)Σ∫_E\|P_Sγ_l\|²)^{1/2}(∫_Eϱ)^{1/2}, first factor ≤ ρ(S)^{1/2} (extend to 𝕋) | ok |
| choice of S | S_{i+1}⊂S_i, so S−k_j⊂M^{(j)} stays true for all earlier j; at i=J no j is left, so τ_{J+1} is not needed; ρ(S)≥τ_i>0, S≠∅, so k_j≠0 | ok |
| (1) λ∈Γ | Γ∈𝒵_R (also in case (ii): B_2=𝒵_1⊂𝒵_R); Σ_λ\|ρ(a,λ)\|²=ρ_a/N because Nρ is a projection | ok |
| (2) j∈I, k≠k_j | a−k and a−k_j are two points of M^{(j)} with the difference k_j−k≠0, so #V≤R; Cauchy–Schwarz as in (1) | ok |
| (3) j∉I | (F) for the disjoint sets S∈𝒢, M^{(j)}∈𝒵_R with η=κ²τ_i²; stopping rule: s_k<τ_{i+1}≤τ(η) for ALL k, so the whole cross part has norm ≤κτ_i≤κσ. The error is proportional to σ; this is the point of the choice τ_{i+1}≤τ(κ²τ_i²) | ok |
| û(0)=σ | needs k_j≠0 and no term with k=0 from M^{(j)} (Γ∩M^{(j)}=∅); equal k_j=k_{j'} do no harm | ok |
| end | BJκσ=σ/4; ∫_E\|e\|≤‖e‖_2 | ok |

**Order of the constants** (no circle): J,m → B=B(J,m)≥1/m → κ=1/(4JB) → τ_0=p_0 → τ_1=min{τ_0,τ(κ²τ_0²)} → … → τ_J → N_1≥max_{i<J}N(κ²τ_i²), N_1 and ε_1 with (4B/3)(ε_1^{1/2}+(J+1)(R/N_1)^{1/2})<τ_J^{1/2}. τ(·), N(·) depend only on η,R,q,C,H. Nothing depends on Λ, Γ, E, the k_j or the number of points. So the constants are uniform over 𝒢 and over all Λ.

### 2.2 The two inputs that decide the validity, derived again
**(T), own proof (no citation needed).** Claim: μ(E)≥m, u has at most n frequencies ⟹ |û(0)|≤B_n(m)∫_E|u|, with B_1(m)=1/m, B_n(m)=(4/m)B_{n−1}(m²/2). Let μ(E)=m, û(0)≠0 and let k≠0 be another frequency. As ∫μ(E∩(E−t))dt=m², the set Q of all t with μ(E∩(E−t))≥m²/2 has measure ≥m/2. The set ‖kt‖<m/8 (distance to ℤ) has measure m/4. So there is t∈Q with ‖kt‖≥m/8, hence |1−e(kt)|≥4‖kt‖≥m/2. The function v(x)=u(x+t)−e(kt)u(x) has at most n−1 frequencies, v̂(0)=(1−e(kt))û(0), and ∫_{E∩(E−t)}|v|≤2∫_E|u|. Induction. ∎ So B depends only on J and m, not on the size of the k_j. (The quotation of Nazarov's lemma with a Chebyshev step is correct, too.)

**(F).** Derived again from Proposition 3.1 and Lemma 3.2: (1/N)XX*=D+W, 0≤D≤1/N, so x:=Σ_{s_k<τ}|w(k)|²≤1/N+κ_max(W); trW²≤R²; trW³≤3R²τ+R²Θ^{1/2}; the six points of a triangle with different k_i satisfy p_{i+1}−q_i=k_{i+1}−k_i≠0 and Σp_i=Σq_i, and determine the triangle up to R choices. Φ=Σ|U_j|² with Σ‖U_j‖²=ρ(A)≤1, so ‖Φ‖_{q/2}≤C² and ‖Φ−∫Φ‖_2≤(R/N)^{1/2}; interpolation gives Θ≤(R/N)^{(q−6)/(q−4)}(2C²)^{q/(q−4)}. In case (ii) Θ≤2N^{−3/2}+4HN^{−2}. All of this is used with A=S, B=M^{(j)} inside a larger Λ; the only place where Λ enters is Σ_{a∈A}v_av_a*≤I, which is true for every A⊂Λ. So τ(η),N(η) are as claimed.

**Consistency test.** On 𝕋×ℤ/2 the statement is false (Γ×{0}, Γ×{1}, Γ lacunary, γ=h(x)(1−(−1)^y), μ(E)=1/2). There all steps are true except (T): u=σ(1−χ) with χ of order 2. So the proof uses the connectedness of 𝕋 exactly where it has to.

**Verdict: VALID.**

## 3. Theorem 16, Corollaries 17, 18
### 3.1 Theorem 16
| step | what I checked | result |
|---|---|---|
| "𝓜 closed under subsets" | the hereditary hull 𝓜' of 𝓜 has the same constant c_𝓜(m), because L²_{M'}⊂L²_M; its members are unions of ≤J sets from 𝒵_R | ok |
| "M∩Γ=∅" | M∪Γ=(M∖Γ)⊔Γ, M∖Γ∈𝓜' | ok |
| 𝓛 hereditary, as (K1) needs | X⊂M∪Γ gives X=(X∩M)⊔(X∩Γ), X∩M∈𝓜', X∩Γ∈𝒢; members are unions of ≤J+1 sets from 𝒵_R | ok |
| finite → infinite spectra | only (K1): finite members of 𝓛, truncation f_n→f in L²; no other limit is used | ok |
| lower bound | c(1−p)≤(1/N)Σ∫_E\|P_Mγ_l\|²≤2∫_Eϱ+2p; with p<c/8, ∫_Eϱ≤c/4: c(1−p)<3c/4, but c(1−p)>7c/8 (c≤1) | ok |
| order of the constants | J,m,𝓜 → c=c_𝓜(m) → p_0=c/8 → ε_1,N_1 of Theorem 16' for (J+1,m,p_0) → N=N_1, ε=min{ε_1,c/4}. 𝓜 enters only through c_𝓜(m) and J | ok |
| induction over n | after one step the family is uniform and consists of unions of J+1 sets from 𝒵_R; 𝒢 may change from step to step | ok |

(K1) asks for one N and one ε for every m∈(0,1), all finite members and all E with μ(E)≥m; this is what is proved. If dim L²_Λ<N, nothing has to be shown. **Verdict: VALID.** The bound depends on 𝓜 only through J and the function c_𝓜.

### 3.2 Corollary 17
The proof is correct (hereditary; disjoint after Λ_2→Λ_2∖Λ_1; case p<c/8 by the computation of Theorem 16; case p≥c/8: P=ρ/p gives Γ with ρ(Γ)≥θc/8=p_0, against Theorem 16' with J=2). **Verdict: VALID.**
**But for the class (i) it is not more than Theorem D (own observation).** Suppose that for every probability P on a finite V⊂Λ_1 there is a Λ(q)-set Γ⊂V with constant C and P(Γ)≥θ. *Then Λ_1 itself is a Λ(q)-set with constant Cθ^{−1/2}.* Proof: by the minimax theorem there is a random Γ⊂V of this kind with ℙ(a∈Γ)≥θ for all a∈V; after an independent random removal of points (subsets are allowed) ℙ(a∈Γ)=θ for all a. So f=θ^{−1}𝔼P_Γf for spec f⊂V, and ‖f‖_q≤θ^{−1}C·𝔼‖P_Γf‖≤θ^{−1}C(𝔼‖P_Γf‖²)^{1/2}=Cθ^{−1/2}‖f‖. ∎ As Λ_1∈𝒵_R, Λ_1 has the property (i) of Theorem D with the constant Cθ^{−1/2}. So the sentence in Section 0, "it is enough that every weight on Λ_1 has a Λ(q)-subset with a fixed share", gives no new pairs. Only for the class (ii) (B_3-sets and sets with ≤H proper relations; these are Λ(6)-sets with constant (6+4H)^{1/6}) can the corollary contain more; the text gives no example, and I have none.

### 3.3 Corollary 18
Correct: if {X_n: n∈𝒩}, 𝒩 infinite, were uniform, Theorem 16 (J=2, ν steps) would bound C(E_n,·) for n∈𝒩; the removed parts intersected with the union are again in 𝒢. The second sentence is Theorem 16' for every p_0>0, uniformly in the subsets. "Infinite set of the remainders" should read "infinite set of indices n" (remainders may coincide). **Verdict: VALID.**

### 3.4 Examples and remarks of Section 6
(1) The pairs of (xix) (fourth paper, Theorem 8.1) have Λ_1 to the right of Λ_2 and R=1, so they form a uniform family by (xvi)(b); correct. For two random sets the probability is ≥1−2η. (2) needs a restriction, see issue 2 in Section 6. Remark (2) (only Γ∈𝒵_R and (F) for all subsets of Γ are used) is correct.

## 4. Theorem 15
| step | what I checked | result |
|---|---|---|
| definitions | in c(R) (Theorem 1) the spectra may be infinite, in κ(R) they are finite. Both infima do not change: truncation converges in L² and, by ‖f‖_4≤(1+R)^{1/4}‖f‖, in L⁴, so α_n²→α² in L² | ok (add one sentence, issue 4) |
| κ=0 ⟹ c=0, c²≤κ | with the chosen w: \|α−wβ\|=min(\|α−β\|,\|α+β\|), so \|α−wβ\|²≤\|α²−β²\|; the same α,β, the same disjoint finite spectra; ‖·‖_1≤‖·‖_2 on 𝕋 | ok |
| c=0 ⟹ families | contrapositive of (ii)⟹(i)⟹(iii) of Theorem 1; so sup C(E,·) over μ(E)≥1/2 is infinite, and Remark 2.3 of the fourth paper (hereditary family, level m'=1/2−η<1/2, every N and ε) gives finite Λ_1, Λ_2, disjoint after Λ_2→Λ_2∖Λ_1, with μ(E)=1/2−η exactly | ok |
| (1) | ∫F_1F_2=∫(F_1−½)(F_2−½)+¼=¼+o(1); ∫2g·w=2m+o(1); ‖2g−w‖²≤2−2(1−2η)+o(1)=4η+o(1); ∫(2g)²−1=∫(2g−w)(2g+w) (w²=1, g complex: allowed) | ok |
| (2) | the monomials ξ_i², ξ_iξ_j (i<j) are orthonormal; (4/N²)·2Σ\|c_ij\|²=8(F_1²+F_2²−2Re g²), because (1/N²)Σ a_ia_j·conj(b_ib_j)=g²; ∫F_j²=¼+o(1) | ok |
| (3) | ξ_iξ̄_j (i≠j) orthonormal; ⟨a_i,a_j⟩=⟨a_i,γ_j⟩ because a_i∈L²_{Λ_1}; Bessel; Chebyshev for ‖α‖², ‖β‖² and Markov with the factor 3 have a common good choice of ξ | ok |
| normalisation, η→0 | ‖α²‖_2=‖α‖_4²≤(1+R)^{1/2}+o(1) with fixed R; first N→∞, ε→0, then η→0 | ok |

**Verdict: VALID.** The step that decides: the L²-smallness of α²−β² cannot be read off from ‖α−wβ‖→0 (α is only in L⁴, so the direct estimate gives L¹ only). The proof gets it from the average over N functions: the peaks of |α|² disappear because F_j→½ in L². I see no gap there.
**Quantitative form (own).** The proof gives: if κ(R)>0, then there is a bound for all μ(E)≥m_0, m_0>½−min{1/100, κ(R)⁴/2304}.
**Addition for R=1 (own; makes "purely combinatorial" literally true).** If Λ_1,Λ_2 are B_2-sets, one can take α̂,β̂≥0 in the definition of κ(1). Indeed every n has at most one representation n=a+a' ({a,a'} unordered, a=a' allowed), so the coefficients of (Σ|α̂(a)|e_a)² are the moduli of those of α², the same for β, and ||x|−|y||≤|x−y|. So κ(1)=inf over weights p_a^{1/2}, q_b^{1/2}, without phases. For R≥2 this argument does not work.
**Remarks of Section 5.** (1) correct; for the difference part one needs in addition the diagonal terms i=j, which give 4∫(F_1−F_2)²=o(1). (2) ‖α²‖_2²=2−1/n, and the inner product is 2S+O(1/n): correct. "Exact equality is the problem of Selfridge and Straus" is correct for the sums a+a' with a≠a' (with the sums 2a exact equality α²=β² is impossible for disjoint spectra, because (α−β)(α+β)=0). (4) is evidence only; see 4.1.

### 4.1 Remark (4): the table must not be extrapolated (own observation, with proof)
The numbers in the table are lower bounds, and they are not optimal: with the constructor's program and shorter intervals I get 23/28=0.821 (n=8: A={0,2,10,25,36,37,54,57}, B={1,11,24,26,35,38,55,56}), 35/45=0.778 (n=10: {3,4,13,18,34,40,42,83,90,94}, {0,7,10,21,37,39,45,86,87,91}), 50/66=0.758 (n=12). So "roughly 1/2+2.5/n" is not a law. Moreover S does not tend to 1/2:
**Fact.** (a) In 𝔽_p³×ℤ (p>3 prime, no elements of order 2) there are disjoint B_2-sets with n=2p elements and S→3/4. (b) In ℤ there are disjoint B_2-sets with n→∞ and S→31/54>0.574.
*Proof.* Let c≠0 in 𝔽_p, P={(x,x²,x³)}, Q={(y,y²+c,y³+3cy)}, A=P×{0}∪Q×{1}, B=Q×{0}∪P×{1}. P, Q are B_2-sets (sum and sum of squares). P∩Q=∅. P−P and Q−Q have only 0 in common: x−x'=y−y'=d≠0 and the second coordinate give x+x'=y+y', so x=y, x'=y', and the third coordinate gives 3cd=0. Hence P−Q has p² different elements, and A, B are disjoint B_2-sets. All p² sums of one point of P and one of Q (last coordinate 1) are common. P*P and Q*Q (sums of two different elements): the first two coordinates give x+x'=y+y', xx'=yy'−c, and then the third one agrees; this means (x−x')²=(y−y')²+4c, which has a solution for about half of all d=x−x'. So S=(p²+2·(½+o(1))·p²/2)/(2p²+O(p))→3/4. (b) Read 𝔽_p³×ℤ in ℤ with digits in {0,…,p−1} and the base 2p. B_2 and disjointness remain, the cross sums remain common; a common sum of P*P and Q*Q survives if the three digit sums agree as integers, which happens with the frequency (2/3)³ (equidistribution, Weil). So S→½(1+½·8/27)=31/54. ∎ Checked by computer (all properties): n=202: 0.7512 in 𝔽_101³×ℤ and 0.5776 in ℤ.
This is no counterexample to the smaller goal (S→1 would be needed). It shows that an attack on κ(1)>0 cannot aim at S≤1/2+o(1). The recursion is general: if P−P and Q−Q have only 0 in common, then S(P∪(Q+x),Q∪(P+x))→½(1+S(P,Q)), and S(P,Q)≤½+o(1) for such pairs, so one step gives at most 3/4.

## 5. Proposition 14
| step | what I checked | result |
|---|---|---|
| (1) | V_c−V_c, U_c−U_c: x=±(s−s'), y=±… give c and then s,s'; V_c−U_c: s+t, c(s−t), p odd | ok; own program for p=3,5,7,11,13: all counts are 1 |
| (2) ≤6 representations | determinants c−c', c'−c, ±(c+c'); for c'=−c: s²+(x−s)²=z/c, at most 2 | ok; the program finds ≤2 for c'≠−c and ≤4 for c'=−c |
| edge probability | {c,c'} is an edge iff h_c−h_{c'}∈(r−D_{cc'})∪(D_{c'c}−r), at most 8p² of p³ values | ok |
| forests | rank ≤f−1 gives ≤C(f,2) edges; along a forest the h_c−h_{c'} are independent and uniform (order the edges from the leaves); ≤N^{2f} forests with f edges; #edges≥f²>C(f,2) forces one | ok |
| union bound | over the p³ values of r only (r=0 included), p^{−δf}≤p^{−4}; so ≥1−1/p. N does not enter otherwise | ok |
| **all E at once** | the random event is a statement on h_1,…,h_N only (numbers of representations); then the DETERMINISTIC Corollary 6.1 is applied, and it holds for all measurable E. No union bound over E is made or needed | ok |
| (3) transfer to ℤ | digits of u−v lie in (−p,p), base 2p: ι(u)−ι(v) determines the digits, so the difference in 𝔽_p³ | ok |
| disjointness | every point is kept in one class; Λ_2 without Λ_1; pairs of kept points in different classes are pairs of points of C_c×C_{c'} | ok |
| (4) Corollary 6.1 with R=T+1, T, T'=1 | hypotheses: Λ_j∈𝒵_R disjoint unions of the classes; ≤T representations a−b in different classes; ≤T' in the same class, for each class separately | ok; F_δ depends on T(δ) only |

Corollary 6.1 itself (derived again): the density splits into the classes and the rest; classes lie in 𝒵_{2R+2T'}, their part has an integral ≥c(m) over E, and the rest has norm ≤((2R+2T)/N)^{1/2}. **Verdict: VALID.** p_0(δ): p^δ≥8 is enough. The statement is what it says: a model is excluded as a counterexample; it says nothing on other placements or on N=p^{1/2−o(1)}.

## 6. Issues (fatal / to be fixed / cosmetic) with the text of each fix
**Fatal: none.**

**Issue 1 (to be fixed; the statement is true but advertised wrongly).** Section 0, item 1, last sentence, and Corollary 17: for the class (i) the fractional hypothesis is equivalent to property (i) of Theorem D (proof in 3.2). *Replace the sentence in Section 0 by:* "Fractional form (Corollary 17): it is enough that every finite weight on Λ_1 has a subset from 𝒢 with a fixed share. For Λ(q)-sets with a common constant C this gives nothing new: such a Λ_1 is itself a Λ(q)-set with constant Cθ^{−1/2}." *Add after Corollary 17 the proof in 3.2 as a remark.* What stays new is Theorem 16 (arbitrary uniform 𝓜) and the mass statement 16'.

**Issue 2 (to be fixed; the remark is false as written).** Example (2): "… and the results again in Theorem 16". Theorem 16 needs members that are unions of a bounded number of sets from one 𝒵_R. For Theorems A and E this is so by hypothesis, for Theorems B and C it is not. Example for C: let X be the points and α the circles of a Möbius plane of order q (q²+1 points, q(q²+1) circles with q+1 points, two circles have ≤2 common points, two points lie on q+1 circles), g(X) a B_2-set, s_α=4^{n(α)}T with different n(α) and T>4max|g|, Λ=∪_α{s_α+g(x): x∈α}. Clusters: translates of subsets of g(X)∈𝒵_1; every r≠0 has ≤2 representations by different clusters. So Theorem C applies (𝓜=𝒵_1, K=2). If Λ were a union of J sets from 𝒵_R, then for q+1≥2J every circle has ≥(q+1)²/(4J²) pairs with both points in one of the J sets, and every pair {x,y} is counted ≤JR times, so q(q²+1)(q+1)²/(4J²)≤JR·q²(q²+1)/2, that is q≤2J³R. False for large q. *Fix:* "The families of Theorem 16 can be used as 𝓜 in Theorems A, B, C and E. The results of A and E, and those of B and C whose members are unions of a bounded number of sets from one 𝒵_R, can be used again in Theorem 16."

**Issue 3 (cosmetic).** (F) is quoted as "Proposition 12 above"; that proposition is in constructor_B3.md and covers only (i). *Text:* "(F) Few frequencies (eighth paper, Proposition 3.1 and Lemma 3.2(a), (b); there A,B∈𝒵_R are disjoint subsets of a finite Λ that may be larger than A∪B)."

**Issue 4 (cosmetic).** Theorem 15: c(R) allows infinite spectra, κ(R) finite ones. *Add:* "Both infima are the same for finite and for arbitrary spectra, since truncations of α, β converge in L² and in L⁴."

**Issue 5 (cosmetic).** (T): give the source and the constant: [N93, Theorem 1.4], Σ|û(k)|≤(16e/(πμ(E')))^{n−1}sup_{E'}|u| for n frequencies, so B(J,m)=(2/m)(32e/(πm))^J; or the short proof in 2.2.

**Issue 6 (cosmetic).** Theorem 16': "Λ is a finite union of J sets" should be "Λ is a finite set and a union of J sets". Corollary 18: "for no infinite set 𝒩 of indices is {X_n: n∈𝒩} a uniform family". Example (1): two random sets, probability ≥1−2η, and R replaced by max{R,4}.

**Issue 7 (cosmetic).** Proposition 14, step (2): the edge condition is "h_c−h_{c'}∈r−D_{cc'} or h_{c'}−h_c∈r−D_{c'c}" (the text has "±r−D … in the suitable order"). The count 8p² is not changed.

**Issue 8 (to be corrected; evidence only, no theorem depends on it).** Section 5, Remark (4): the values for n=8, 10, 12 can be improved, and the trend "roughly 1/2+2.5/n" is misleading (4.1). *New text:* "Lower bounds found by search: n=4: 1.000, 5: 0.800, 6: 0.867, 8: 0.821, 10: 0.778, 12: 0.758, 16: 0.675, 20: 0.626 (not proved optimal). S does not tend to 1/2: there are disjoint B_2-sets with n→∞ and S→3/4 in 𝔽_p³×ℤ, and with S→31/54 in ℤ."

## 7. Meaning for the question of the sheet; novelty and credit
**(1) Meaning.** The question of the sheet (all Λ_1,Λ_2∈𝒵_R, all E with μ(E)>0, bound by R and μ(E)) is NOT answered; it stays open for μ(E)≤1/2, already for two B_2-sets. What is proved:
- Theorem 16 is a new sufficient condition. A pair may be written as (member of a known uniform family of unions) ∪ (boundedly many sets with property (i) or (ii)); then there is a bound for all E of positive measure. Theorem D is the case 𝓜=𝒵_R. For J≥3 this is also a new proof of Theorem D without the density proposition.
- For a counterexample: sets with property (i) or (ii) can be removed (Corollary 18), and in every bad family each such subset of the spectrum has mass →0, although each of the two spectra has mass →1/2. So Λ(q)-parts, q>6, are irrelevant for the question. Nothing is said about the range 4≤q≤6, where the difficulty is.
- Theorem 15 turns the smaller goal (some m_0<1/2 for all pairs) into κ(R)>0. This is a reformulation, not progress towards a proof: κ(1)>0 is as open as c(1)>0. By 4.1 the natural guess "at most half of the pair sums can be common for large sets" is false (3/4 in groups without elements of order 2, >0.574 in ℤ).
- Proposition 14 removes one candidate for a counterexample. It is a direct application of Corollary 6.1 of the eighth paper.
The status "partial" of the sheet does not change. For the sheet I would take over Theorem 16, the mass statement and item (xxiv) with κ(R); Corollary 17 only with the remark in 3.2.

**(2) Novelty and credit** (short search, 30 December 2026). For a fixed set E everything in Section 6 is contained in Mikheev's theorem, because unions of finitely many Λ(p)-sets, p>2, are Λ(p)-sets; the content is the uniformity in E. Closest classical statements: adding one point n to a set with a given constant on a fixed set S gives a constant that does not depend on n (K. E. Hare, Colloq. Math. 56 (1988), Lemma 2.2; she refers to Mikheev 1975, Theorem 6, for a similar result without a specific constant). In the project: adding ≤n points (sixth paper, Corollary 1.8(c)); the passage to S={a: a−k∈B} is the localization of the fifth paper and of Lemma 4.1 of the seventh paper; (F) is the main step of the eighth paper; the reduction (K1) and the Turán lemma for measurable sets are Nazarov's (1993). New, as far as I can see: the iterated selection with thresholds relative to the mass, and Theorems 16, 16'. In Theorem 15 the inequality min|α∓β|²≤|α²−β²| and the averaging over random phases are standard; the equivalence seems to be new. Pair sums: Selfridge–Straus, Pacific J. Math. 8 (1958); Gordon–Fraenkel–Straus, Pacific J. Math. 12 (1962). I found no work on near-equality of the pair sums of two B_2-sets. The forest argument in Proposition 14 is a standard union bound.

## Log
- 08:17 AM PT: md5 checked, briefs and audited text read, skeleton saved.
- 08:17–08:45 AM PT: sources read; Sections 1–5 and the list of issues written; no fatal error found.
- 08:49 AM PT: Section 4.1 (examples with a larger share of common pair sums) derived and checked; Sections 0 and 7 written.
- Checks by computer (own programs, in /tmp only): representation counts of Proposition 14 for p≤13 and the transfer to ℤ for p=11; S for n=4 (S=1, all sets in [0,12]) and n=5 (S=0.8, all sets in [0,16]); all properties of the pairs in 4.1 for p=11, 23, 31, 61, 101 and an independent recount of the three examples for n=8, 10, 12. They decide nothing in the proofs.
