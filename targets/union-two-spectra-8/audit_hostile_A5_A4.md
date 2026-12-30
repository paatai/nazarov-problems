Curated by Paata Ivanisvili

# Hostile audit of constructor_A5.md and constructor_A4.md (N132, constructor A, rounds 5 and 4)
Started Wednesday 30 December 2026, 12:46 PM PT. Audited files: EX/n132_A5_audit_version/constructor_A5.md (md5 d067f6d807cabe5c9a5da37faa02e81d), constructor_A4.md (md5 d6fc858e894c5d2a274bd1eb1da7d2aa); both checked.
**File name.** The task names EX/n132_A5_audit_hostile.md. That file exists already: it is the finished report of another auditor on another text (folder 5, constructor_A.md; md5 3e16f72aaf346f8225dfc549e5619904). It was not touched; this report has its own name.

## 0. Verdicts
| statement | verdict |
|---|---|
| A5, Theorem 1 | **VALID** |
| A5, Proposition 2 | **VALID** (two half-sentences to be added: the case s=2a'', and why the sets are infinite) |
| A5, Proposition 3 | **VALID WITH FIXES**: false as stated (A=B), true for disjoint A, B |
| A5, Proposition 4 | **VALID**, C=48; the error count and the last step have to be written out |
| A5, "What this means" | (b), (c), "what is left" correct up to wording; in (a) the conjecture "S≤1/2+o(1) in ℤ" is **FALSE** (S→31/54), and the numerical claim before it has a proof with r(d)≤1 |
| A4, Proposition 1 | **VALID** |
| A4, Proposition 2 | **VALID WITH FIXES**: 0 lies in both spectra and must be removed from U_c; (a) holds with 1/p |
| A4, Proposition 3 (not in the task) | the inequality is correct; "bounded number of dimensions" is not proved (issue 10) |

No fatal error. Answers to the points of the task:
- *Normalization of R:* ordered pairs; R≤1 ⟺ unique sums in every abelian group. For A=−A the pairs (a,a'), (−a',−a) are both in the count (p−1)/2.
- *Small p:* p=3, ν=2, x=y=1; own program for p=3, 5, 7, 11, 13.
- *Dependent pairs:* sums of rank ≤1 only, ≤2n of them, coefficients ≤(p+1)/(4n); at 0 both coefficients agree.
- *Greedy step:* no coincidence is an identity in z (checked symbolically in 26 steps).
- *Counting in Proposition 3:* correct for d≠0; d=0 is the gap.
- *Proposition 4:* centring at the mean of A only is enough; the last inequality is a count of Σr(d)², not Cauchy–Schwarz.
- *A4, Proposition 1:* uniform in r≠0 and for all signs. *Proposition 2:* y_3=0 is excluded from E, so the peaks do no harm.

New on the sheet: Theorem 1, Proposition 4 and A4, Proposition 2 (texts T1–T3 in Section 8). T1 also corrects a sentence of the sheet on 𝔽_2^n. Own addition (6.3, one proof): in ℤ the level (1−ϑ)m is reached for small m.

## 1. A5, Theorem 1
Normalization: R(Λ) = max over r≠0 of the number of ORDERED pairs (λ,λ')∈Λ×Λ with λ−λ'=r, as on the sheet. In every abelian group R(Λ)≤1 ⟺ all sums λ+λ' are unique up to the order, 2λ included: a+b=c+d with {a,b}≠{c,d} gives two different ordered pairs (a,c), (d,b) with the same difference ≠0, and conversely. So "B_2" may be used in groups with p-torsion, p odd.
| step | what I checked | result |
|---|---|---|
| A∩B=∅ | u⊗u=ν w⊗w forces u=λw, λ²=ν | ok |
| x²+y²=1/ν | {x²} and {1/ν−y²} have (p+1)/2 elements each, so they meet; p=3, ν=2: x=y=1 | ok |
| the map (u,v)↦(w,w') | ν(w⊗w+w'⊗w')=ν(x²+y²)(u⊗u+v⊗v); determinant x²+y²≠0; so it is a bijection of the ordered independent pairs with the sum M and those for B | ok |
| classes of 8 | u,v independent, so u⊗u≠v⊗v and ±u, ±v, order give exactly 8 | ok |
| R(A), independent u,v | M has rank 2, every representation spans the same plane; the isometries of s²−t² are 2(p−1), the 4 signs give the same ordered pair of points: exactly (p−1)/2 | ok |
| R(A), dependent u,v | M=λz⊗z≠0 has rank 1; a representation with independent u',v' would have rank 2, so all are s²−t²=λ, st≠0: ≤(p−1)/4 | ok |
| r(d) | s²−νt² is anisotropic, 2(p+1) isometries: exactly (p+1)/2 for independent u,w; dependent: ≤(p+1)/4; r(0)=0 | ok |
| A=−A (p≡1 mod 4) | the pairs (a,a') and (−a',−a) are both in the count (p−1)/2 (p=5: these are the 2). Coefficient of α² and of β² at 0: both 1; for p≡3 mod 4 both 0 | ok |
| the norm | the sums λz⊗z≠0 are ≤2n elements, the coefficients there are ≤(p+1)/(4n)≤p/n | ok; better: ‖α²−β²‖²≤(p+1)²/(8n) |
| p=2 | B=A+v works, but with R=2: in 𝔽_2^k every difference has the two representations (a,a'), (a',a) | ok, add "R=2" |
Own program (p=3: D≤4; p=5: D≤3; p=7,11,13: D=2): R(A)=R(B)=(p−1)/2, max r(d)=(p+1)/2, A∩B=∅, representation numbers differ only at rank-one sums; common pairs 6/6, 78/78, 780/780 (p=3), 66/66, 1891/1891 (p=5), 252/276 (p=7), 1770/1770 (p=11), 3486/3486 (p=13).
"κ=0 for groups of exponent p" has to be read as: for the infinite group ⊕ℤ/p (or as an infimum over all D); for one finite D the infimum is not shown to be 0.
**Verdict: VALID.** The mechanism is classical: the binary forms ⟨1,1⟩ and ⟨ν,ν⟩ are equivalent over 𝔽_p.

## 2. A5, Proposition 2
All conditions are tested for one step; the step does one thing only (a sum OR a difference), and what is achieved stays true later, so "both requirements at once" is no difficulty.
- *Sum step* s=a+a', a≠a', s∉B+B, new elements z, s−z. The new sums b+z, b+s−z, 2z, 2s−2z have the coefficients 1,−1,2,−2 in z; two different ones, or a new and an old one, agree for at most one z (coefficients of the differences: ±1, ±2, ±3, 4). Sums without z: only s, and s∉B+B. So B stays a B_2-set for all but finitely many z.
- *Difference step* δ=a−a'∉B−B, new elements z, z−δ: b+z=b'+z−δ would give δ∈B−B; 2z, 2z−δ, 2z−2δ are different because δ≠0; all other equations have a coefficient ≠0.
- *Disjointness and the invariant:* z∉A, s−z∉A, z≠s−z, 2z≠a+a'', 2(s−z)≠a+a'', b+z≠2a'', … exclude finitely many z. **One case is not covered by the text:** z+(s−z)=s=2a''. This has no z in it and does not contradict "the assumption on s"; it is excluded because A is a B_2-set (issue 3).
- *Infinite:* the text does not say why the procedure does not end. It can end in principle: {0,3,7,8}, {1,2,6,9} is a finite exact pair. Take |z| larger than all numbers used before (allowed) and B≠∅ before the step; then b+z∉A+A, so a new pair has to be treated (issue 3).
Own program: 26 steps, every coincidence equation solved exactly: no identity in z ever occurs; 12276 forbidden z in the last step.
**Verdict: VALID (two half-sentences to be added).** Credit: this is the greedy method for unique representation bases (Nathanson), see Section 8.

## 3. A5, Proposition 3
**False as stated, true for disjoint A, B.** Disjointness is assumed neither in the statement nor in the header. For A=B (any B_2-set, any group) all pair sums are common with a−b=0, r(0)=n, so the share is 1 and not ≤1/2+2η+o(1). The gap in the proof: for d=0 the bound r(d)r(−d)=r(0)² counts each pair {a,a'} twice, and {d,−d} is one difference and not two. With A∩B=∅ we have r(0)=0, and then:
- #(A_d∩A_{d'})≤1 for d≠d' (B is B_2). If ⌈2/η⌉ differences were popular, Bonferroni gives n≥2n−½⌈2/η⌉², false for large n. So fewer than ⌈2/η⌉ are popular, and Σr(d)≤n+2/η² over them.
- A common sum with a−b=±d has one of a,a' in A_d and the other in A_{−d}; so ≤r(d)r(−d) unordered pairs for each {d,−d}, d≠−d (no 2-torsion).
- Both popular: Σ¼(r(d)+r(−d))²≤¼(n+2/η²)². One popular: ≤ηnΣr(d)≤ηn(n+2/η²). Divide by n(n−1)/2: share ≤1/2+2η+o(1), n→∞ for fixed η. Sums with b=b' are included.
**Verdict: VALID WITH FIXES** (issue 1). The bound 1/2 is attained by B=(A'−k)∪(A''+k).

## 4. A5, Proposition 4
The statement is correct; the constant can be taken C=48. The text leaves out the count of the errors and names a wrong reason in the last step. Complete proof: let 𝒬={(a,a',b,b'): a+a'=b+b'}, Q=#𝒬=Σ_dr(d)r(−d), Δ=2εn²+4n. Every (a,a') has ≤2 partners (b,b'), and the defects 2−#partners add up to ≤Δ (no common sum: ≤εn² pairs; b=b': ≤2n; a=a': n). So 2n²−Δ≤Q≤2n², and the same defect belongs to the pairs (b,b'). Centre x at the mean of A; then |x|≤2X on A∪B. Let V, V_B be the means of x_a², x_b².
(1) A sum over 𝒬 counts each (a,a') twice, up to its defect. So Σ_𝒬x_a²=2n²V−e_1, Σ_𝒬x_ax_{a'}=2(Σ_ax_a)²−e_2=−e_2, and in the same way Σ_𝒬x_b²=2n²V_B−e_3, where 0≤e_1,e_3≤4X²Δ, |e_2|≤4X²Δ. Sum x_a(x_a+x_{a'})=x_a(x_b+x_{b'}) over 𝒬; by the symmetry b↔b' the right side is 2Σ_𝒬x_ax_b. So Σ_𝒬x_ax_b=n²V−½(e_1+e_2).
(2) Let W be the mean of x_b. Σ_𝒬(x_a+x_{a'})²=4n²V−e_4 and Σ_𝒬(x_b+x_{b'})²=4n²(V_B+W²)−e_5 are equal, 0≤e_4,e_5≤16X²Δ. So V_B−V≤4X²Δ/n².
(3) By (1) Σ_𝒬(x_a−x_b)²=2n²V_B+e_2−e_3, and Σ_{a,b}(x_a−x_b)²=n²(V+V_B), because Σ_ax_a=0. For given (a,b) there are r(b−a) pairs (a',b') with (a,a',b,b')∈𝒬. So Σ_dr(d)(r(−d)−1)d²=n²(V_B−V)+e_2−e_3≤8X²Δ.
(4) Σ_dr(d)²=#{a−a'=b−b'}≤n²+n(n−1), because B is a B_2-set. With Q≥2n²−Δ: Σ_d(r(d)−r(−d))²≤2Δ. This is a count and not the Cauchy–Schwarz inequality.
(5) Σ_dr(d)(r(d)−r(−d))d²=½Σ_d(r(d)−r(−d))²d²≤4X²Δ (symmetry d↔−d, |d|≤2X).
Sum of (3) and (5): Σ_dr(d)(r(d)−1)d²≤12X²Δ≤48(ε+1/n)n²X². ∎
Disjointness is not needed. The same proof works for a homomorphism x:G→ℝ of any abelian group, with x(d)² in place of d². Meaning: the mean of d² over the n² pairs (a,b) with r(a−b)≥2 (other pairs count 0) is ≤48(ε+1/n)X². Own program: 1079 pairs; the inequalities (3), (4) and the result hold, the largest value of the left side divided by (ε+1/n)n²X² is 2.8.
**Verdict: VALID (with the completion above, issue 4).**

## 5. A5, "What this means"
| claim | what I checked | result |
|---|---|---|
| (b), reason 1 | p=3: B_2-sets, all sums of two different elements common, r(d)≤2 | correct |
| (b), reason 2 | Proposition 2: every finite system of relations forced by "all sums (and differences) are common" has a model in ℤ | correct as a remark on methods |
| (b), reason 3 | "no p-torsion for every prime p≤2R+1" is NECESSARY for κ(R)>0 in a group: p odd, Theorem 1 with (p−1)/2≤R; p=2: S×{0}, S×{1} in ℤ×ℤ/2 has R=1. That it is sufficient, or that only finite averages with a homomorphism to ℝ can work, is not shown | "must" is too strong (issue 7) |
| (a), first sentence | Proposition 3 for disjoint sets | correct |
| (a), "not o(n²) in ℤ [numerical]" | true, and there is a proof with r(d)≤1 for ALL d: P={(x,x²,x³)}, Q={(y,y²+c,y³+3cy)} in 𝔽_p³ (p>3, c≠0), read in ℤ with the base 2p. P−P and Q−Q have only 0 in common, so all differences p−q are different, and S→½·(2/3)³=4/27, exactly the heuristic limit of the text. Own program, p=31, 61, 101, 151 and c=1,…,5: max r(d)=1, S between 0.12 and 0.17 (p=11: 0.09 to 0.18) | better than claimed (issue 6) |
| **(a), conjecture "S≤1/2+o(1) in ℤ"** | **FALSE.** A=P×{0}∪Q×{1}, B=Q×{0}∪P×{1}, read in ℤ, are disjoint B_2-sets with S→31/54>1/2 (audit of constructor_B4.md, 4.1; now in item (xxiv) of the sheet). I derived the equidistribution step again: on the conic d²−e²=4c a combination of the 12 digits is constant in σ=x+x' only for the three trivial relations, so Weyl's criterion and Weil's bound apply | to be removed (issue 6) |
| (c) | r(d)/n≤(p+1)/(2n)→0, coefficients n^{−1/2} | correct |
| "what is left in ℤ" | follows from Proposition 4 | correct |

**A consequence that the text misses.** In ℤ the phenomenon of Theorem 1 is impossible: if r(d)≤T for all d, then A∪B∈𝒵_{2R+2T}, and Nazarov's theorem for ONE spectrum gives ‖α²−β²‖≥c(R,T)>0. (With w=1 where |α−β|≤|α+β| and w=−1 elsewhere, one of α±β has the norm √2 and is small on a set of measure ≥1/2.) So for a sequence of pairs of disjoint B_2-sets in ℤ with n→∞ and S→1 one has max r(d)→∞. More precisely, by Theorem A of the sheet: for every T, every uniform family 𝓜 and all large n the set {d: r(d)>T} is not contained in a member of 𝓜. (It is not shown that some r(d) is ≥ηn.) This is the place where ℤ enters.

## 6. A4, Propositions 1 and 2
### 6.1 Proposition 1
| step | what I checked | result |
|---|---|---|
| moments | for M>2q a relation Σε_iM^{j_i}=0 with ≤2q terms is trivial, so the moments up to 2q are those of independent phases; only M(n)→∞ is needed | ok |
| ‖1_E−P(X)‖<2δ | polynomials are dense in L² of a Gaussian law; E[1_{X>0}P(X)]→E[1_{G>0}P(G)] because P(G=0)=0 and the moments are bounded | ok |
| coefficients of X^q, uniform in r≠0 | for M>2q the digits c_j (|c_j|≤q) of r=Σc_jM^j are determined by r and not all 0; so at least one position is fixed and the free positions cancel in pairs: ≤C_qn^{(q−1)/2} sequences, coefficient ≤C_qn^{−1/2} for every r≠0 | ok, uniform in r |
| all signs | α̂(n_j)=n^{−1/2}ε_{−n_j} removes the sign of each term, because ε²=1; no symmetry ε_{−r}=ε_r is needed; ‖α‖=‖β‖=1 | ok |
| value | ∫_EX→E G^+=½E\|G\|=1/(2√π), variance ½ | ok; simulation n=50, 200: 0.2829, 0.2837 (±0.001) |
| use for Statement (2) | Λ_1={M^j}∈𝒵_1 (M≥3), Λ_2={0}, disjoint; for given η all r≠0 have \|Ê(r)\|<η if n is large, so φ_η=1_E−μ(E) | ok |
**Verdict: VALID.** It is one dimension only (as the text says).

### 6.2 Proposition 2
| step | what I checked | result |
|---|---|---|
| Gauss sums | y_3≠0: α_c=p^{−1/2}G(cy_3)ω(−(y_1+cy_2)²/(4cy_3)), β_c the same with (cy_2−y_1)²; \|G\|²=p, so α_cβ̄_c=ω(−y_1y_2/y_3) for every c | ok (p odd) |
| y_3=0 | α_c=p^{1/2}1{y_1+cy_2=0} there; E excludes it, so the peaks do no harm | ok |
| μ(E) | v≠0: (p−1)² points, v=0: (2p−1)(p−1) points; sum (p−1)p² | ok |
| (b) | p^{−3}[(p−1)²Σ_{v∈J∖0}ω(v)+(2p−1)(p−1)]=sin(πm)/π+O(1/p), m=\|J\|/p | ok; own program p=3,…,61: equal for all c |
| (a) | coefficient formula for j≠0 | ok; the term j=0, F̂(0)1_{y_3≠0}, is missing; it gives ≤1/p (issue 5) |
| (a), sharper | for ξ_3=0, ξ_1ξ_2=0 all j contribute, and Σ_{j≠0}F̂(j)=1_J(0)−\|J\|/p. So **\|Ê(ξ)\|≤1/p for all ξ≠0**, without log p (0∈J) | own; program: p·max\|Ê\|≤1 |
| R=1 with χ_c | c≠c' is read off from χ_c−χ_{c'} if {χ_c} is a B_2-set, then (s−s',cs−c's') is injective; c=c': (x,cx,cx(s+s')) gives c, s, s' | ok |
| **disjointness** | **V_c∩U_c={0}: the point (0,χ_c) lies in both spectra for every c, but Statement (2) is about disjoint spectra** | to be fixed (issue 2): t≠0 in U_c; changes (b) by O(1/p) |
**Verdict: VALID WITH FIXES** (issues 2, 5).

### 6.3 Addition: in ℤ the level can be (1−ϑ)m (own; ONE proof, no second reader yet)
A4 says that in ℤ only the level min{m,1−m}/150 is known. The same pairs give much more.
**Proposition.** For every ϑ∈(0,1) there is m_ϑ>0 such that for all m∈(0,m_ϑ] and M∈ℕ there are E⊂𝕋 with μ(E)=m and |1̂_E(k)|≤1/M for all k≠0, and disjoint finite Λ_1,Λ_2∈𝒵_1 such that P_{Λ_2}1_E|L²_{Λ_1} has at least M singular values ≥(1−ϑ)m.
*Proof.* (1) p prime, [·]∈{0,…,p−1} representatives. On 𝕋³ let α_c=p^{−1/2}Σ_{a∈V_c}e([a]·x), β_c=p^{−1/2}Σ_{b∈U_c}e([b]·x), g=(p−1)^{−1}Σ_cα_cβ̄_c. Every k=(k_1,k_2,k_1k_2) is a−b for one pair in V_c×U_c, a=(s,cs,cs²), 2s=k_1+k_2/c; and [a_i]−[b_i]=[k_i] if [a_i]≥[k_i], otherwise [k_i]−p. For all but O_H(p) of the k the sums Σ_cω(n·a(c)), 0<|n|≤H, are Kloosterman sums, ≤2√p, or equal to −1. So a(c)/p is equidistributed, and ‖g−g_0‖_2→0 for the function g_0 with the coefficients p^{−1}Π_i(1−|d_i|/p), d∈(−p,p)³, d≡k.
(2) For x=(y+θ)/p, |θ_i|≤½: g_0(x)=Σ_jΠ_iP(θ_i−j_i)W(y+j), j∈(ℤ/p)³, P(v)=(sin πv/(p sin(πv/p)))², Σ_jP(θ−j)=1, W(z)=ω(−z_1z_2/z_3) if z_3≠0, W(0)=p, otherwise W=0.
(3) Let L∈ℕ, ρ>0 and for |l|≤L: A_l=−y_1y_2/(y_3+l), B_l=−y_2/(y_3+l), C_l=−y_1/(y_3+l), D_l=−1/(y_3+l). Then W(y+(j_1,j_2,l))=ω(A_l+j_1B_l+j_2C_l+j_1j_2D_l). Let Y be the set of y for which these 4(2L+1) residues exist and lie in (−ρp,ρp), and E={(y+θ)/p: y∈Y, |θ_i|<½}. As P(v)≤1/(4v²), the j with |j|_∞>L have the total weight ≤3/(2L). So ∫_ERe g_0≥μ(E)(1−2πρ(1+L)²−3/L)−p^{−2}; the last term comes from W(0).
(4) p^{−3}Σ_yω(ξ·y+Σ_l(n_lA_l+n'_lB_l+n''_lC_l+n'''_lD_l))=O(p^{−1/2}) for fixed integers and uniformly in ξ∈𝔽_p³, unless ξ=0 and all integers are 0: if some n_l≠0, the sum over y_1,y_2 has the modulus p for all but 2L values of y_3; if not, it vanishes for all but 2L+1 values of y_3, or only ξ_3 and the n'''_l are left, and Weil's bound applies. So μ(Y)→m:=(2ρ)^{4(2L+1)} and max_{ξ≠0}|Ŷ(ξ)|→0. As Ê(k)=Ŷ(k mod p)Π_i sin(πk_i/p)/(πk_i/p), we have Ê(k)=0 for 0≠k∈pℤ³, and E is light.
(5) Take ρ(1+L)² and 1/L small in terms of ϑ. Then the mean over c of Re∫_Eα_cβ̄_c is ≥(1−ϑ/2)m−o(1). The sets V_c×{2^c}, (U_c∖{0})×{2^c} in ℤ⁴ give disjoint spectra with R=1 (as in 6.2). By Ky Fan's inequality Σ_{i<p}s_i≥(p−1)((1−ϑ/2)m−o(1)); as s_i≤1, at least (p−1)(ϑm/2−o(1)) singular values are ≥(1−ϑ)m.
(6) Go to ℤ by x↦(x,Tx,T²x,T³x), T→∞ (E is Jordan measurable), and change E on a small set to get μ(E)=m. All m≤m_ϑ occur by the choice of ρ. ∎
*Numerical:* choosing for each θ the best m-share of the y gives for every m∈(0,1) a level λ(m); Monte Carlo for the limit law (±0.012): λ(m)/m≈0.31, 0.47, 0.58, 0.64, 0.72, 0.79 for m=0.5, 0.25, 0.1, 0.05, 0.01, 0.001. (1/150=0.0067.) Exact computation with p=101, 151 agrees in tendency.
This is no counterexample: ϑ depends on m, and for each m the distance to the critical level m stays positive.

## 7. Issues with the text of each fix
**Fatal: none.**

**Issue 1 (to be fixed; A5, Proposition 3 is false without it).** *New first sentence:* "Let A, B be disjoint B_2-sets with n elements in a group without 2-torsion, 0<η<1." *In the proof, after "The sums that use ±d number":* "at most r(d)r(−d) (one of a, a' is in A_d, the other in A_{−d}; d≠−d, and r(0)=0)". Counterexample without "disjoint": A=B, share 1.

**Issue 2 (to be fixed; A4, Proposition 2).** 0∈V_c∩U_c, so the spectra are not disjoint. *New text:* "Λ_1=∪_cV_c×{χ_c}, Λ_2=∪_c(U_c∖{0})×{χ_c}, where {χ_c} is a B_2-set of characters of a further factor. These sets are disjoint and R(Λ_1)=R(Λ_2)=1. With β'_c=(p−1)^{−1/2}(p^{1/2}β_c−1) in place of β_c the value in (b) changes by O(1/p), because p^{−1/2}⟨1_Eα_c,1⟩=p^{−1}Σ_sÊ(−(s,cs,cs²))=O(1/p)."

**Issue 3 (small addition; A5, Proposition 2).** *After "or it contradicts the assumption on s, δ":* "or it is z+(s−z)=s=2a'', which is impossible because A is a B_2-set." *At the end:* "We begin with A={0,1}, B={5} and choose |z| larger than 3 times the modulus of every number used before. Then b+z∉A+A for the old b∈B (and the same with A, B exchanged), so after every step a new pair has to be treated: the procedure does not end, and both sets are infinite."

**Issue 4 (to be completed; A5, Proposition 4).** Replace the proof by the one in Section 4 (C=48). The last step is the count Σr(d)²≤2n², Σr(d)r(−d)≥2n²−2εn²−4n, and the symmetry d↔−d, not the Cauchy–Schwarz inequality.

**Issue 5 (cosmetic; A4, Proposition 2(a)).** *New text:* "(a) |Ê(ξ)|≤1/p for all ξ≠0. *Proof.* 1_E=1_{y_3≠0}Σ_jF̂(j)ω(−jy_1y_2/y_3) with F=1_J, F̂(0)=|J|/p, |F̂(j)|≤1/2 for j≠0, Σ_jF̂(j)=F(0)=1. At ξ≠0 the coefficient of 1_{y_3≠0} is −1/p if ξ_1=ξ_2=0 and 0 otherwise; for j≠0 that of 1_{y_3≠0}ω(−jy_1y_2/y_3) is p^{−1}1{ξ_1ξ_2=jξ_3}−p^{−2}. So Ê(ξ)=−p^{−1}F̂(0)1{ξ_1=ξ_2=0}+p^{−1}Σ_{j≠0, jξ_3=ξ_1ξ_2}F̂(j)−p^{−2}(1−F̂(0)). If ξ_3≠0, the sum has at most one term, and no term if ξ_1=ξ_2=0. If ξ_3=0 and ξ_1ξ_2=0, then (ξ_1,ξ_2)≠0 and Ê(ξ)=(1−F̂(0))(p^{−1}−p^{−2}). If ξ_3=0 and ξ_1ξ_2≠0, there is no term. In all cases |Ê(ξ)|≤1/p."

**Issue 6 (to be fixed; A5, "(a)").** *Replace the last three sentences by:* "Without popular differences the number of common sums is not o(n²) in ℤ: the lifts of P={(x,x²,x³)} and Q={(y,y²+c,y³+3cy)} have r(d)≤1 for all d and S→4/27. S≤1/2+o(1) is false in ℤ: there are disjoint B_2-sets with S→31/54. No examples in ℤ with n→∞ and S→1 are known."

**Issue 7 (wording; A5, "(b)", reason 3).** *New text:* "So a proof must use a property that 𝔽_p-spaces with p≤2R+1 do not have, for example a homomorphism to ℝ, and it must use that the sets are finite. In ℤ, S→1 and n→∞ is possible only with max r(d)→∞, by Nazarov's theorem for A∪B."

**Issue 8 (cosmetic; A5, Theorem 1).** "κ=0 for the group ⊕ℤ/p, R=(p−1)/2"; and "(p=2: B=A+v, R=2)".

**Issue 9 (to be updated; A4).** "in ℤ only the level min{m,1−m}/150 is known": see 6.3. "Dense classes are open": for random placements and N≤p^{1/2−δ} they are settled (item (xxix) of the sheet).

**Issue 10 (outside the task, seen in passing; A4, Proposition 3).** The inequality is correct, but the last sentence and the title are not proved: with σ⁴=η/log D the number I=⌈2m/σ²⌉≈2m(log D/η)^{1/2} is not bounded. *Correct:* "for every ϑ>0 the form is ≤ϑ up to O(mϑ^{−2}log D) dimensions, if η log D≤c(ϑ,m,R)". The conclusion on Proposition 2 (coherent signs) survives, because there are p−1≫log p classes.

## 8. Comparison with the sheet; proposed sheet text; novelty
Compared with the sheet of commit feecf0353 (problem.tex md5 3c1fb1e2…), which already contains κ(R), the share 31/54 and item (xxix).
| statement | relation to the sheet | on the sheet? |
|---|---|---|
| A5 Theorem 1 | new; the sheet has only 𝔽_2^n | **yes**, in (xxiv): text T1 |
| A5 Proposition 2 | new there; the method is Nathanson's | half a sentence in T2 |
| A5 Proposition 3 | new, elementary | optional, not needed |
| A5 Proposition 4 | new; the first restriction that uses ℤ→ℝ | **yes**, one sentence in T2 |
| A5 (a), conjecture 1/2 | refuted by the sheet | no |
| A4 Proposition 1 | one dimension only, so harmless; (xix) and Proposition 8.3 have M dimensions. New only: all signs | no |
| A4 Proposition 2 | the pairs and "all Ê(r) small" are in (xix), Proposition 8.3. New: the level sin(πm)/π instead of min{m,1−m}/150, and \|Ê\|≤1/p | **yes**, in (xix): text T3 |
| 6.3 (own) | new; stronger than Proposition 8.3 in ℤ for small m | T4, only after a second reader |

**An error on the sheet, (xxiv):** "In the group 𝔽_2^n the answer is yes, by the sets A and A+v." The question there is about B_2-sets, and in 𝔽_2^n no set with two elements has R≤1, because a−a'=a'−a. T1 replaces the sentence. (The sentence comes from constructor_B4.md, Section 5; I did not notice this in my audit of that text. In Section 4.1 of that audit the share 3/4 in groups without elements of order 2 is superseded by A5, Theorem 1, which has the share 1 for p=3. The share 31/54 in ℤ is not affected.)

**T1** (replaces that sentence):
```latex
In other groups the answer can be yes. A simple example is $\Z\times\Z/2$ with $A\times\{0\}$ and $A\times\{1\}$, where $A\subset\Z$ is a $B_2$-set. But it is not enough to exclude elements of order $2$. Let $p$ be an odd prime, $\nu\in\mathbb F_p$ a non-square, $D\ge2$, $A=\{u\otimes u\}$ and $B=\{\nu\,u\otimes u\}$, where $u$ runs through $\mathbb F_p^D\setminus\{0\}$. These sets are disjoint, have $n=\frac12(p^D-1)$ elements each, and $R(A)=R(B)=\frac{p-1}2$; so they are $B_2$-sets for $p=3$. If $x^2+y^2=\nu^{-1}$, then $u\otimes u+v\otimes v=\nu(w\otimes w+w'\otimes w')$ for $w=xu+yv$, $w'=-yu+xv$. So for linearly independent $u,v$ this element has as many representations as a sum of two elements of $A$ as it has as a sum of two elements of $B$, and $\|\alpha^2-\beta^2\|\to0$ as $D\to\infty$ for the normalized sums $\alpha,\beta$ of the characters in $A$ and in $B$. For $p=3$ all sums of two different elements are common, although every difference $a-b$ occurs at most twice. Hence a proof of $\kappa(R)>0$ has to use that $\Z$ has no elements of order $p$, for every prime $p\le2R+1$.
```
**T2** (directly after T1):
```latex
In $\Z$ we know two restrictions. Let $A,B\subset\Z$ be disjoint $B_2$-sets with $n$ elements each, let $r(d)$ be the number of representations $d=a-b$, and let all but a share $\varepsilon$ of the sums of two different elements of $A$ be sums of two elements of $B$. Then the differences that occur at least twice are small on average: $\sum_dr(d)(r(d)-1)d^2\le12(\varepsilon+\frac1n)\,n^2\operatorname{diam}(A\cup B)^2$. And if $\varepsilon\to0$ and $n\to\infty$, then $\max_dr(d)\to\infty$; otherwise Nazarov's theorem would apply to the single spectrum $A\cup B$. The sets have to be finite here: there are infinite disjoint $B_2$-sets $A,B\subset\Z$ for which all sums of two different elements and all differences are common (by a greedy choice as in \cite{Nat}).
```

**T3** (in (xix); replaces "The singular values found here are far below the level $\mu(E)$ that matters. Moreover, the pairs can be chosen such that"; the rest of the sentence stays):
```latex
These singular values are far below the level $\mu(E)$ that matters. In the finite group the same structure comes closer to it. Let $m\in(0,1)$, let $p$ be odd, and let $E$ be the set of all $y\in\mathbb F_p^3$ with $y_3\ne0$ for which $-y_1y_2/y_3$ lies in an interval of about $mp$ residues with the centre $0$. Then $\mu(E)=m+O(\frac1p)$ and $|\hat\chi_E(r)|\le\frac1p$ for all $r\ne0$. By Gauss sums the normalized sums $\alpha_\lambda,\beta_\lambda$ of the characters in $V_\lambda$, $U_\lambda$ satisfy $\alpha_\lambda\overline{\beta_\lambda}=e^{2\pi iv/p}$, $v=-y_1y_2/y_3$, for $y_3\ne0$ and \emph{every} $\lambda$. So on $\mathbb F_p^3\times\mathbb T$, for the set $E\times\mathbb T$ and the disjoint spectra $\bigcup_\lambda V_\lambda\times\{2^\lambda\}$ and $\bigcup_\lambda(U_\lambda\setminus\{0\})\times\{2^\lambda\}$ with $R=1$, the cross compression has at least $p-1$ singular values $\ge\frac1\pi\sin\pi m-O(\frac1p)$. For small $m$ this is close to $m$, but it is smaller than $m$. So the part of $\chi_E$ with small Fourier coefficients is not an error term. In $\Z$ the pairs can be chosen such that
```
**T4** (only after a second reader has checked 6.3; insert in T3 before the last, incomplete sentence):
```latex
In $\Z$, too, the level can be close to $m$: for every $\vartheta>0$ there is $m_\vartheta>0$ such that for $0<m\le m_\vartheta$ the number $\frac1{150}\min\{m,1-m\}$ above can be replaced by $(1-\vartheta)m$.
```
**State of the checks** (add to the paragraphs after (xix) and (xxix)):
```latex
The statements on groups of exponent $p$, on small differences and on the set $E\subset\mathbb F_p^3$ (30~December 2026; not in a paper) have one proof and passed a hostile audit, which added that $0$ has to be removed from $U_\lambda$, the bound $\frac1p$, the constant $12$ and the statement on $\max_dr(d)$.
```
**Reference:**
```latex
\bibitem{Nat} M.~B.~Nathanson, \emph{Unique representation bases for the integers}, Acta Arith.\ \textbf{108} (2003), no.~1, 1--8, DOI 10.4064/aa108-1-1.
```

**(1) Meaning for the question of the sheet.** Nothing here answers it. It stays open for μ(E)≤1/2, already for two B_2-sets, and so does the smaller goal κ(1)>0. A5 shows which methods cannot prove κ(1)>0 (arguments that are valid in every group without elements of order 2; finite systems of relations), and gives one restriction in ℤ. A4 shows that the light part of 1_E matters. Both are statements on methods and no evidence for a negative answer.

**(2) Novelty and credit** (short search, 30 December 2026). Theorem 1: the equivalence of the forms ⟨1,1⟩ and ⟨ν,ν⟩ over 𝔽_p is classical. As a statement on sums of pairs I found no earlier source: Selfridge–Straus (1958) work in characteristic 0, Gordon–Fraenkel–Straus (1962) in torsion-free groups, where n has to be a power of 2; Ciprietti–Glaudo and Glaudo–Kravitz (2023) treat all subset sums in groups with torsion, not sums of pairs. In Theorem 1 with p=3 we have n=4, 13, 40, …. Proposition 2: greedy method of Nathanson (2003); compare the perfect difference sets of Cilleruelo–Nathanson (Combinatorica 28 (2008)). Propositions 3, 4: elementary; no source found. A4, Proposition 2: Gauss sums; the pairs are those of the fourth paper, Theorem 8.1.

## Log
- 12:46 PM PT: md5 checked, both texts read, skeleton saved.
- 12:50–1:25 PM PT: Sections 1–8 written; own programs in /tmp only (Theorem 1, greedy step, Proposition 4, A4 Propositions 1 and 2, singular values, limit law in 6.3).
- The sheet was read in the version of commit feecf0353 (read-only fetch; the checkout was not changed). No other report on this target was opened.
