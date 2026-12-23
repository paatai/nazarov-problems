Curated by Paata Ivanisvili

# Hostile audit A of `singular-almost-intertwiners` (N013)

Audited file: `constructor_A.md`, md5 `3df0b55655405a8236ed15e35098aa13` (unchanged when the audit ended). Audit: 15:29–16:03 PT, 21 December 2026. The blind files of this target were not opened. Notation as in the report: i is an index, 𝗂 the imaginary unit, w=z(ω)/z(ω')=e^{𝗂t}, t=x(ω)−x(ω').

## 1. Verdicts

| Item | Verdict | Novelty |
|---|---|---|
| Theorem 1, rank 3 (limit −64/(15π) along N_i) and every rank r ≥ 3 | **VALID** | NEW AS FAR AS WE CAN TELL |
| Lemma 1 (Hilbert's inequality) | VALID | KNOWN (Hilbert; Montgomery–Vaughan) |
| Lemma 2 (one-scale pattern) | VALID | new |
| (4.0)–(4.6), Lemma 3 (boundedness of X, commutator) | VALID | new construction, standard tools |
| (5.1), the three regions, rank exactly 3 | VALID | the formula for D_N is KNOWN: Bessonov, arXiv:1106.5203, Lemmas 4 and 5 (credit missing, fix F1) |
| Corollary (i)–(iii), Remarks 5.1, 5.2 | VALID | (ii) answers a question of arXiv:1504.03820 for this μ |
| Theorem 2 (rank ≤ 4; one-sided existence), Lemma 4 | **VALID**; the rank is exactly 4 (Section 7, S1) | NEW AS FAR AS WE CAN TELL |
| Proposition 7 (rank one) | **VALID** | KNOWN: Kapustin 2005 (main theorem), Kapustin 2010 (Theorems 5.1, 6.1, 7.1) (fix F3) |

No mathematical fix is needed. The fixes F1–F5 in Section 9 concern credits and wording. **Recommended status: partial progress** (Section 10).

## 2. The conjecture: exact wording, topology, averages (sources opened)

* R. Bessonov, V. Kapustin, arXiv:1504.03820v1, p. 2 (TeX source read in full). Past and future wave operators are the limits of U_2^nXU_1^{−n} for n → +∞ and n → −∞; Cesàro means are (1/N)Σ_{n=0}^{N−1}x_n. "**Conjecture.** Assume that U_1, U_2 are unitary operators, whose spectral measures are singular with respect to the Lebesgue measure, and the commutator K=XU_1−U_2X has finite rank. Then the Cesàro means of the sequence U_2^nXU_1^{−n}−U_2^{−n}XU_1^n tend to the zero operator in the weak operator topology as n → +∞." Then: "In particular, the Conjecture contains the assertion that if one of the weak averaged wave operators of past or future exists, then the other exists as well, and they both coincide with their half-sum." And: "We formulate the Conjecture for finite-rank commutators, because the question is open for rank three and higher."
 The report quotes this correctly. Its sums run over 1 ≤ n ≤ N; the difference is at most 2‖X‖/N. Theorem 1 refutes the conjecture, Theorem 2 refutes the singled-out assertion.
* The source of the conjecture, which the constructor could not open: V. V. Kapustin, Zap. Nauchn. Sem. POMI 376 (2010), 48–63 (full text on Math-Net.Ru, paper znsl3618; J. Math. Sci. 172 (2011), 207–214). "Предположение 1.2": U is *one* unitary operator with singular spectrum, K=XU−UX has finite rank "(or is of trace class, etc.)"; then the *Abel* means of Σ_{m=−n}^{n−1}U^mKU^{−(m+1)} = U^{−n}XU^n−U^nXU^{−n} tend to 0 weakly. (The text layer of the formula is partly garbled; I read it with the help of the display that precedes it.) Theorem 1 has U_1=U_2=U, so it refutes this version too: for bounded sequences Abel and Cesàro convergence are equivalent (Hardy–Littlewood; also noted in Kapustin 2012); a direct computation is in S3.
* Kapustin 2005 (rank one) could not be opened (the publisher's site refuses automated access). Its main theorem was checked against Theorem 1 in the author's summary of his thesis (2013), which states it in full (angular boundary values ν-a.e. on {ψ≠0}; X−B commutes with multiplication by z; mutual singularity of the singular parts on {φ≠0}, {ψ≠0}), and against Kapustin 2010, Sections 3 and 7. Kapustin 2012 was read in Russian (introduction, main theorem, its proof).
* "Предположение 1.1" of Kapustin 2010 (the Abel means of U_2^nXU_1^{−n} converge for every finite rank) is a different conjecture. Kapustin 2012 disproved it in rank two. The sheet text must not mix the two.

## 3. Line-by-line check

**Lemma 1.** Re-derived; the constant is 2π+π²/3<10.

**Lemma 2.** (3.1), (3.2): expanded by hand and by computer. (a): 𝓗D_c−D_c𝓗+D_b(𝓗D_a−D_a𝓗) has the entries T_{jl} (column index = input); gaps ≥ π/M because ρ ≤ 1/π. (c): Σ_l min(R,4M²/(π²R(l−j)²)) ≤ 2M(1+8/π²)+R ≤ 5M; alternating sums are ≤ sup+Var=O(R); the Φ_1 term is summed over j first, Φ_2 and Φ_3 over l first; diagonal terms are 0 since k(p,p)=0; the Φ_0 term gives 2π∫s²ρ²=(1/2π)(128/15)=64/(15π). Correct.
(b), Step 1: near terms |l−j| ≤ n_1=⌊√M⌋ are paired (1/(s_{j+n}−s_j)+1/(s_{j−n}−s_j)=O(1), as the second differences of H are O(n²/M²)), contribution O(n_1/M); far terms by variation O(M/n_1)/M; the missing p.v. piece is g ρ log(d_+/d_−)+O(d_±)=O(1/n_1). The cells with |l−j|>n_1 leave exactly the t-interval t_j±(n_1+½)/M. Correct, uniformly on J_δ.
Step 2: (T^⊤𝟏)_j=Σ_lk(y_l,y_j)/(M(s_j−s_l)), so T^⊤𝟏=S_{g_1}+A_{g_2}−c(y_j)S_1−a(y_j)(S_{u²}−A_u)+S_{u⁴−u²}; signs confirmed. I recomputed L_1, L_2 from the *definition* of k (sign average over the summation variable, then Λ_g(s)=∫(g(u)−g(s))/(u−s)ρ−g(s)s/2 with Catalan moments), not from the report's intermediate formulas: both are identically 0 for both signs.
Step 3: at most 0.43·Mδ^{3/2}+2 indices lie outside J_δ; splitting at J_{2δ} gives |s_l−s_j| ≥ δ; limsup M^{−1}‖T𝟏‖² ≤ C(δ^{3/2}+δ^{3/2}log²(4/δ)). Correct.

**Parameters.** All M_i are fixed first (Lemma 2(b), plus the oscillation condition). (4.1)–(4.3) at index i are upper bounds on Λ_i and σ_i in terms of the M's and λ_1,…,λ_i; κ_i=λ_i/m_{i−1} depends on λ_i and earlier M's only and tends to 0 with λ_i; (4.4) follows from N_i ≥ 1/λ_i. So λ_2,λ_3,… can be chosen one after the other; no circularity. M=(40,40), λ=(1/16,10^{−8}) satisfies (4.0)–(4.4) for the truncated sequence (checked by program).
(4.5): λ_i|s_l−s_j|−4Λ_i ≥ (1−1/π)λ_i|s_l−s_j| ≥ λ_i/M_i. Measure: covering number 1/m_i, length 4Λ_i ≤ 4·2^{−i}m_i, hence singular; atoms ≤ m_i → 0. (4.6): the terms κ_i^{1/2}𝐛_i^−(a_i(ω)−a_i(ω')) from 𝐜 and from 𝐛𝐚 cancel; error ≤ (80+72+36)σ_i.

**Lemma 3 (direct summation, no Cotlar–Stein).** z(ω)−z(ω')=z(ω')(e^{𝗂t}−1), β=−½+(𝗂/2)(2/t−cot(t/2)), |β| ≤ 1. The part "first difference at i" of 𝐤/t is T_{jl}/m_i+O(2^{−i}); a kernel bounded by C2^{−i} on a set of measure ≤ 1 has Hilbert–Schmidt norm ≤ C2^{−i}. The factor 1/m_i turns the integral over {ω: first i digits (ω'_1,…,ω'_{i−1},l)} into the conditional expectation, so G_i=I⊗T on functions of the first i digits, and E_{i−1}=I⊗Q. ‖TQ‖=M^{−1/2}‖T𝟏‖, ‖QT‖=M^{−1/2}‖T^⊤𝟏‖. G_i=D_iG_iD_i+G_iE_{i−1}+E_{i−1}G_iD_i; the D_iG_iD_i are block diagonal for the orthogonal decomposition ⊕D_iL². So Y_n, X_n converge strongly. X_nU−UX_n has the kernel 𝐤χ → 𝐤 in L²(P⊗P). Correct.

**Formula (5.1).** Σ_{m=0}^{N−1}w^m−Σ_{m=1}^Nw^{−m}=(w^N−1)(1−w^{−N})/(w−1), (w−1)²=−4w sin²(t/2): the kernel of D_N is \bar z(ω)F_N(t)𝐤. The diagonal {ω=ω'} has P⊗P-measure 0 and 𝐤=0 there. For fixed N the passage n → ∞ is a finite combination of strong limits on the left and L² convergence of kernels on the right. C_N=−D_N+(1/N)(X−U^{−N}XU^N). Correct.

**Three regions.** i'>i: |𝐤| ≤ C_0κ_{i'}+C_1σ_{i'} ≤ Cσ_i and F_N ≤ N, so ≤ CN_iσ_i ≤ C2^{−i}. i'<i: |t| ≥ λ_{i'}/M_{i'}, F_N ≤ π²/(Nt²), then (4.4). i'=i: replacing 𝐤 costs N_iC_1σ_i, replacing t costs C_0N_i²·4Λ_i (|F_N'| ≤ N²/3); weight m_{i−1}M_i^{−2}, m_{i−1}κ_i=λ_i, λ_iF_N(λ_iv)=K_R(v)(1+O(λ_i²)), R=N_iλ_i∈[M_i^{1/2},M_i^{1/2}+1]; Lemma 2(c) applies since M_i → ∞. Limit e_0. Correct.

**Rank 3.** Independence of 1,𝐚,𝐜 and of 1,𝐛,𝐝: the comparison of values at two points that differ first at i, with |a_i(ω)−a_i(ω')| ≥ 3 and σ_i ≤ κ_i, gives γ=α𝐛 everywhere; 𝐛 and 𝐚 are not constant (3/4 against at most 12σ_1<1/10). Correct. For r>3 the direct sum has rank 3+(r−3), its spectral measure is μ plus atoms, hence singular.

**Corollary.** Part 1) of the theorem of arXiv:1504.03820 needs μ without atoms, X bounded and K∈𝔖_2 with property (3); used correctly (the report writes 1/γ for γ, which is equivalent). The answer to the spanning question is negative *for the measures constructed here*. Remark 5.1: the additional condition involves only later λ's; correct.

**Lemma 4.** Symbol 𝗂[s(θ+φ)−s(ϑ+φ)], sup ≤ 2π. (b): the missing terms are |n| ≥ min(j,M+1−j); Σ_αh(θα)² ≤ C/θ. (6.2) holds at every φ (at the jumps q=1). (c1) uniformly in N: for Nτ<π the points θ+Rτ, ϑ+Rτ stay in [θ,π+1], at distance ≥ θ from 2πℤ, and Rτ∉E because E∩(0,2π) lies in (2π−½,2π); for Nτ ≥ π by counting. (c2), (c3) correct; C_* is absolute.

**Theorem 2.** (6.3) consists of smallness conditions on later λ's (N'_i depends on λ_i, M_i only). Cancellation: |𝐟_i^−|²−|𝐠_i^−|²=−2Re 𝐩_i^− since Σκ_{i'}|f_{i'}|²=Σκ_{i'}|g_{i'}|². (6.4)–(6.6) re-derived; all phases of the digits before i cancel, the later digits give |η_i(R)|². *All pairs of vectors:* for zφ and ψ with φ,ψ depending on finitely many digits, limsup_N|(A_N^+zφ,ψ)| ≤ 2^{−m'}|(φ,ψ)| for every m' ≥ m; the limit N → ∞ is taken before m' → ∞, the compact operator L depends on m' only, and Wiener's theorem applies to the finite measures φ\bar uμ, ψ\bar vμ without atoms. These vectors are dense and ‖A_N^+‖ ≤ ‖X‖, so A_N^+ → 0 weakly. *Past:* for m'<i'<i, N_iτ_{i'} ≥ 8M_i^{3/4}>1; for i'>i, N_iτ_{i'} ≤ N'_iτ_{i'} ≤ θ_{i'}/2; so (c2) covers all i'≠i. The i-th term is −𝗂·(−2π𝗂)=−2π. Correct.

**Proposition 7.** (i) ‖(U_1−z_I)E_1(I)‖ ≤ |I|/2, so (μ_a(I)ν_b(I))^{1/2} ≤ ‖Z‖|I|; the infimum of the two measures is absolutely continuous and singular. (ii) immediate. (iii) compactness of balls in the weak topology (separable spaces) and Y=E_2(𝕋∖A)E_2(A)Y=0. The kernel formula: the form (F) ↦ Σc_{mn}(Tz^mf(U_1)a,\barξ^ng(U_2)b) is a distribution on 𝕋² supported in supp f×supp g, so it is legitimate to use F=(z−ξ)^{−1} near this set. Correct.

## 4. Attacks that did not succeed

1. Wrong sign or wrong variable in T^⊤𝟏: excluded by the independent symbolic computation and by numerics (both sums tend to 0).
2. Contribution of the edges ±2 to ‖T𝟏‖: controlled by Step 3; numerically M^{−1/2}(‖T𝟏‖+‖T^⊤𝟏‖)=0.31, 0.11, 0.043, 0.016, 0.007 for M=30, 100, 300, 1000, 3000.
3. Loss of boundedness when scales are added: ‖X‖=3.419 → 3.432 when the second scale is added to M=(40).
4. Contradiction with Bessonov's theorem: none, Section 6.
5. Non-uniformity of (c1) in N (this would destroy the convergence for all vectors): sup_N of the mean of |b(Rτ)|, times M^{1/4}, is 0.79, 1.15, 1.41, 1.59, 1.71 for M=16,…,4096; bounded.
6. A gap between "convergence on (z,1)" and "convergence in the weak operator topology": closed by density and ‖A_N^+‖ ≤ ‖X‖; (6.6) tested with random vectors.
7. Trivial counterexample or trivial obstruction with atoms: with atoms only, the averages converge, so singular continuous μ is needed; it is used through Wiener's theorem and m_i → 0.

## 5. Independent numerics (`code_audit_A/`, own programs; evidence only)

X is built entrywise from its definition; the commutator is computed from the matrix of X; Σw^n is computed by binary doubling, not by a closed formula, and only then compared with (5.1).

| Example, sizes, λ | ‖X‖ (first scale → all scales) | nonzero singular values of XU−UX (next one) | averages on (z,1) |
|---|---|---|---|
| Th. 1, M=(40), λ=1/16 | 3.414 | 0.146, 0.088, 0.058 (10^{−17}) | C_N=−0.908 at N_1=102 (−E_N=−0.902); −0.017 at N=12800 |
| Th. 1, M=(40,40), λ=(1/16,10^{−8}); an admissible truncated choice: (4.0)–(4.4) and the oscillation condition hold | 3.419 → 3.432 | three (10^{−16}) | C_N=−0.908 at N_1=102 and −0.898 at N_2=632455533; −0.017 at N=12800 and at N=8·10^{10} |
| Th. 1, M=(12,12,12) (M too small for (4.0)) | 2.870 → 3.116 | three (10^{−16}) | C_N=−0.562, −0.545, −0.545 at N_1, N_2, N_3; −0.007 in the gaps |
| Th. 2, M=(40,40), λ as above; (4.2) and (6.3) hold | 5.633 → 6.135 | 6.1·10^{−2}, 6.1·10^{−2}, 2.2·10^{−4}, 2.1·10^{−4} (10^{−16}) | past −2.89, −2.94 at N_1, N_2, and 0.005, −0.053 at 5N'_1, 5N'_2; future between 0.16 and 0.29 for all these N (ϑ−θ=0.24) |
| Th. 2, M=(12,12,12) | 2.563 → 3.620 | four | past −1.73, −1.69, −1.65 at N_1, N_2, N_3; future between 0.07 and 0.23 |

In Theorem 2 the condition C_*M_i^{−1/4} ≤ 2^{−i} needs values of M that are out of reach for full matrices; this is why the norm still grows in the last two rows and the future averages are not yet small. This condition enters through Lemma 4 only, which was tested separately up to M=4096.

The kernel formula for D_N agrees with the matrix computation to 10^{−16}, and to 10^{−8} at N~10^{9}, where rounding dominates. One scale of Lemma 2 with R=M^{3/4}: 1.098, 1.256, 1.314, 1.340, 1.351 → 1.3581. Lemma 4(c3): −1.97𝗂, −3.36𝗂, −4.31𝗂, −4.93𝗂, −5.35𝗂 for M=16,…,4096; the distance to −2π𝗂 times M^{1/4} decreases from 8.6 to 7.5. Abel means for Theorem 1, one scale: −0.926, −1.141, −1.245 for M=40, 160, 640.

## 6. Consistency with the theorems of Kapustin and Bessonov

* Bessonov (arXiv:1106.5203, Theorem 1; every s-regular summation method): W_+(α)−W_−(α) → 0 weakly if rank ≤ 2. In Theorem 1 the rank is exactly 3, in Theorem 2 exactly 4. No contradiction.
* The one-scale matrix of Theorem 2 alone has a commutator of rank 2 and a large difference of averages at *one* N (−3.48 for M=60, N=345). This is compatible with Bessonov: for a finite matrix the difference tends to 0 as N → ∞. In this construction a second scale requires the correction 𝐩(ω)+\bar{𝐩(ω')}, and the rank becomes 4. So the rank-two version breaks down exactly where the theorem says it must.
* Kapustin 2010, Theorem 6.1: for a trace class commutator Σu_kv_k=0 μ-a.e., i.e. 𝐤 vanishes on the diagonal. True in both examples (identity for Theorem 2 checked by hand and numerically, 10^{−20}).
* Kapustin 2010, Theorem 7.1 and Kapustin 2005 (rank one): consistent with Proposition 7.

## 7. Supplements (short proofs; optional for the sheet)

**S1. In Theorem 2 the rank is exactly 4.** One has to show that 1,𝐟,𝐠,𝐩 are linearly independent. Let α𝐟+β𝐠+γ𝐩+δ=0; by continuity this holds everywhere on Ω. Compare two points that differ first at i, with ω_i=l, ω'_i=j, and divide by κ_i^{1/2}. With A=α−γ\bar{𝐟_i^−}, B=β+γ\bar{𝐠_i^−} (these depend on the first i−1 digits only) and σ_i ≤ κ_i,
 |A(e^{𝗂θ_il}−e^{𝗂θ_ij})+B(e^{𝗂ϑ_il}−e^{𝗂ϑ_ij})| ≤ Cκ_i^{1/2} for all j,l.
The means over 1 ≤ j ≤ M_i of e^{𝗂θ_ij}, e^{𝗂ϑ_ij} and e^{𝗂(θ_i−ϑ_i)j} are O(1/(M_iθ_i))=O(M_i^{−1/2}). Averaging in j and then the square in l gives |A|²+|B|² ≤ C(κ_i+M_i^{−1/2}) → 0. So α=γ\bar{𝐟} on Ω. 𝐟 is not constant: its first term oscillates by more than κ_1^{1/2}=1/4 (θ_1M_1 ≥ 4>π), the rest by at most 2σ_1<1/100. Hence γ=0, then α=β=δ=0. Taking conjugates, 1,\bar{𝐟},\bar{𝐠},\bar{𝐩} are independent too. ∎ Consequently direct sums give one-sided examples for every rank r ≥ 4.

**S2. In Theorem 1, with the extra condition of Remark 5.1, neither averaged wave operator exists.** Since 𝐤 is real, (U^nXU^{−n}z,1)=∫∫𝐤w^{1−n}/(w−1), and its conjugate is −∫∫𝐤w^{n}/(w−1)=−(U^{−(n−1)}XU^{n−1}z,1) (limits of the truncated integrals). Hence (A_N^−z,1)=−\overline{(A_N^+z,1)}, and with (5.1) Re(A_N^+z,1)=E_N/2=−Re(A_N^−z,1). Along N_i these are ±e_0/2+o(1), along N'_i they tend to 0. ∎ (Numerically 0.4509 and −0.4509 for M=40.)

**S3. Abel means.** (1−r)Σ_{n≥0}r^n(U^{−n}XU^n−U^nXU^{−n}) has the kernel \bar z(ω')·(r/(1+r))(1+\bar w)P_r(t)𝐤, P_r(t)=(1−r²)/|1−re^{𝗂t}|². For r=1−1/N_i the bounds P_r ≤ 2N, P_r ≤ C/(Nt²), |P_r'| ≤ CN², ∫P_r=2π replace those of F_N, and the proof of Section 5 gives the same limit e_0 on the pair (z,1).

**S4. In Proposition 7 the operator T lives on the cyclic subspaces.** For f ⊥ {U_1^na} one has TU_1^{n+1}f=U_2TU_1^nf for all n, so T restricted to this reducing subspace is an exact intertwiner from the spectral subspace of A to that of 𝕋∖A, hence 0; the same for the component orthogonal to {U_2^nb}. So T is a Cauchy transform L²(μ_a) → L²(ν_b), as written in the sheet text.

## 8. Novelty and credits

Searches (15:32–15:50 PT): web searches in English and Russian (averaged wave operators on the singular spectrum; the conjecture; counterexample; rank three; finite rank; trace class; Nazarov–Volberg question); arXiv listing queries (averaged wave operators: 2 papers; wave operators + singular spectrum: 3; singular unitary + commutator: 1; almost intertwin* + unitary: 0; papers of Kapustin and Bessonov); OpenAlex lists of citing works for Kapustin 2005, 2010, 2012, 2013, 2015, Bessonov 2012, Bessonov–Kapustin 2015 (no citing work for the last one; the only citing works after 2015 are two papers of 2020, on quantum walks and on one-dimensional perturbations); Kapustin's thesis (2013), whose summary says that higher ranks were not pursued. Nothing on rank ≥ 3. Theorems 1 and 2 and the corollary: **NEW AS FAR AS WE CAN TELL**.

Credits that the sheet must give: the conjecture: Kapustin 2010, Conjecture 1.2, and Bessonov–Kapustin 2015 (Cesàro form, "open for rank three and higher", property (3), the spanning question); rank one: Kapustin 2005 and 2010; rank two: Kapustin 2012 (divergence), Bessonov 2012 (equality); **method**: the formula for W_+(N)U−UW_−(N) with averaged Dirichlet kernels is Bessonov's (Lemmas 4, 5); Hilbert's inequality and Wiener's theorem are standard. The sentence of the sheet "none was found that addresses it" is wrong and must go.

## 9. Fixes for `constructor_A.md` (wording and credits only)

* **F1.** Section 5, after the italic statement on D_N, insert: "This is a case of Lemmas 4 and 5 of Bessonov, arXiv:1106.5203, where W_+(α)U−UW_−(α) is computed for arbitrary averages: D_NU=W_+U−UW_−, and the Cesàro mean of the Dirichlet kernels is F_N."
* **F2.** First paragraph, replace "**Conjecture** (Kapustin; stated in Bessonov–Kapustin, arXiv:1504.03820, "open for rank three and higher")" by "**Conjecture** (Kapustin, Zap. Nauchn. Sem. POMI 376 (2010), Conjecture 1.2, for Abel means and one unitary operator; Bessonov–Kapustin, arXiv:1504.03820, for Cesàro means, "open for rank three and higher"; for bounded sequences the two kinds of means are equivalent)". In Section 9 delete "*Not accessible today:* … (Conjecture 1.2)."
* **F3.** Ledger C5, title of Section 7 and table of Section 9: replace "known in substance" by "known: Kapustin 2005, main theorem; Kapustin 2010, Theorems 5.1, 6.1 and 7.1; the block form for arbitrary multiplicity is an immediate consequence".
* **F4.** Corollary (ii), last sentence: replace "This answers in the negative the question" by "For the measures μ constructed here this answers in the negative the question".
* **F5.** Theorem 2 (optional): "rank(XU−UX) ≤ 4" may be replaced by "=4" with the proof S1; Remark 5.1 (optional): "at least one of the two averaged wave operators does not exist" may be replaced by "neither of the two averaged wave operators exists" with S2.
* The sheet text of Section 12 is replaced by `code_audit_A/n013_text.tex`.

## 10. Bearing on N013 and recommended status

The source asks "what can be said about Z if it almost intertwines two singular unitary operators?", even for rank one. This has no fixed target. What is now known: rank one — Z is an exact intertwiner (the common limit of the averages) plus a two-weight Cauchy transform (Kapustin; the boundedness is the solved two-weight problem); rank two — averages may diverge (Kapustin) but past and future agree asymptotically (Bessonov); rank ≥ 3 — this fails (Theorem 1), and one of the averaged wave operators may exist without the other for every rank ≥ 4 (Theorem 2).
**Recommendation: "partial", not "answered".** Reasons: (1) the results decide a precise later conjecture, not the question itself, which is open-ended; (2) they are negative, and nothing is said about the structure of Z for rank ≥ 2; (3) they are existence results for constructed measures, not for every singular continuous U. The literature status should change from UNCLEAR to PARTIALLY SOLVED because of Kapustin's rank-one theorem. The sentence that states the origin of the proofs, required by `targets/ROLES.md` for new versions of sheets, has to be added by the coordinator.
Not settled here: whether every singular continuous U admits such an X; whether both averaged wave operators can exist and differ; one-sided existence in rank three; Rajchman measures without averages.

## 11. Files

`code_audit_A/n013_text.tex` (sheet text in four pieces; compiled in a copy of the sheet under /tmp: 6 pages, no overfull boxes, no undefined references); `one_scale.py`, `toeplitz_scale.py`, `multi_scale.py`, `general_vectors.py`; `results.txt` (their output).
