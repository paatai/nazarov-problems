Curated by Paata Ivanisvili

# N051: the reflectionless scheme of Jaye and Nazarov proves the David-Semmes theorem in all dimensions 1 ≤ n < d

Constructor S. Started Tuesday 29 December 2026, 8:27 PM PT.

**Status line.** PROVED (complete derivation below, given two results of the final paper `paper/flat-reflectionless-measures`, quoted with their numbers). *The theorem is not new:* n = 1 is Mattila-Melnikov-Verdera (1996), n = d−1 is Nazarov-Tolsa-Volberg (2014), and for all n it is in the unrefereed preprint UR26 (DOI 10.83295/x64v-efgw), checked twice on sheet N046. *What is new* is the route that N051 asks for: the proof of Jaye and Nazarov (arXiv:1307.1156) carried out for every n < d, with a weaker characterization of reflectionless measures in place of their Proposition 8.5. The full classification of the AD-regular reflectionless measures for 2 ≤ n ≤ d−2 is NOT proved and not needed.

## 0. The printed sentence, and what is proved

Jaye and Nazarov, Section 1: "The scheme employed to prove Theorem 1.1 in these notes [...] relies upon a characterization of reflectionless measures. [...] Subsequently, Mattila's theorem was generalized to the case of singular integrals in higher dimensions by Mattila and Preiss in [MP]. To find the analogous generalization of the proof we carry out here would answer a longstanding problem of David and Semmes [DS]."

Their scheme: (1) the set of the cells on which R_μ1 oscillates is a Carleson family; (2) if a geometrically bad cell has small oscillation, a limiting argument gives an AD-regular *reflectionless* measure that is bad at the unit scale; (3) reflectionless AD-regular measures are characterized (Proposition 8.5: they are flat), so there are no such cells; (4) a geometric criterion gives uniform rectifiability.

**Setting.** 1 ≤ n < d are integers, K(x) = x|x|^{−n−1}. Let μ be a Radon measure on ℝᵈ, E = supp μ, D_E = diam E ∈ (0,∞]. μ is *n-AD-regular* with constants c₀, C₀ if c₀rⁿ ≤ μ(B(x,r)) ≤ C₀rⁿ for all x ∈ E and 0 < r < D_E (for unbounded E: all r > 0). R_{μ,ε}f(x) = ∫_{|x−y|>ε}K(x−y)f(y)dμ(y). μ is *uniformly n-rectifiable* (UR) if there are θ, M > 0 such that for all x ∈ E, 0 < r < D_E there is an M-Lipschitz map g: B^n(0,r) → ℝᵈ with μ(B(x,r)∩g(B^n(0,r))) ≥ θrⁿ.

> **Theorem A (David-Semmes problem; known).** Let μ be n-AD-regular and ‖R_{μ,ε}f‖_{L²(μ)} ≤ C_R‖f‖_{L²(μ)} for all f ∈ L²(μ), ε > 0. Then μ is uniformly n-rectifiable, with θ, M depending only on n, d, c₀, C₀, C_R.

**Reflectionless measures.** For a Lipschitz function φ with bounded support and ∫φdμ = 0, and a ball B = B(a,ϱ) with φ = 0 off B(a,ϱ/2), let
  ⟨φ⟩_μ = ½∬_{B×B}K(x−y)(φ(y)−φ(x))dμ(x)dμ(y) + ∫_{ℝᵈ∖B}∫K(x−y)φ(y)dμ(y)dμ(x).  (0.1)
Both integrals converge absolutely and the sum does not depend on B (paper Flat, (2.2), (2.3)). Formally ⟨φ⟩_μ = −∫φR_μ1dμ. Let 𝓡 = 𝓡(d,n,c₀,C₀) be the set of all measures μ ≠ 0 with c₀rⁿ ≤ μ(B(x,r)) ≤ C₀rⁿ for all x ∈ supp μ and ALL r > 0, and ⟨φ⟩_μ = 0 for all such φ. *Flat* means μ = cℋⁿ|_L, L an affine n-plane, c > 0.

**The characterization that replaces Proposition 8.5.** For x ∈ E, r > 0 let
  b_μ(x,r) = r^{−1} inf_P [ sup_{y∈E∩B(x,r)} dist(y,P) + sup_{p∈P∩B(x,r)} dist(p,E) ] (P affine n-planes; open balls).

> **Theorem B.** Let 1 ≤ n < d and 0 < c₀ ≤ C₀. (F1) For every ε > 0 there is λ ∈ (0,¼) such that for all μ ∈ 𝓡, x ∈ supp μ, r > 0 there are z ∈ supp μ∩B(x,r/2) and s ∈ [λr,r/4] with b_μ(z,s) < ε. (F2) There is ε₀ > 0 such that every μ ∈ 𝓡 with b_μ(x₀,R) ≤ 2ε₀ for one x₀ ∈ supp μ and all R ≥ 1 is flat.

(F1): a reflectionless measure is almost flat somewhere in every ball. (F2): if it is almost flat at all large scales around one point, it is flat. If all measures in 𝓡 are flat (known for n = 1 and, by Theorem 1 of the paper Flat, for n = d−1), (F1) and (F2) are trivial.

*Quoted results.* [Flat] = Curated by Paata Ivanisvili, *Ahlfors-David regular reflectionless measures of codimension one are flat* (`paper/flat-reflectionless-measures/main.pdf`, final, two paper audits). For all 1 ≤ n < d it contains with complete proofs: Lemma 2.1 (𝓡 is compact), Lemma 2.3 (touching balls), Lemma 2.5 (a measure in 𝓡 whose support lies in an n-plane is flat), Theorem 3 (there is ε_B = ε_B(d,n,c₀,C₀) > 0 such that μ ∈ 𝓡 is flat if liminf_{R→∞}inf_P(R^{−n−2}∫_{B(x₀,R)}dist(y,P)²dμ)^{1/2} < ε_B for one x₀ ∈ supp μ). From the literature: dyadic cells (David; Christ), and the theorem of David and Semmes that the bilateral weak geometric lemma implies uniform rectifiability (*Analysis of and on uniformly rectifiable sets*, Part I, Definition 2.2 and Theorem 2.4). The monograph itself was not at hand: place and statement are taken from the check of N046 (`catalog/recheck/deep_check_N046_A.md`, Section 5), which compared them in five other sources, among them Tolsa, J. London Math. Soc. 92 (2015), Theorem 2.5. UR26 is not used.

C, c > 0 are constants that depend only on n, d, c₀, C₀ (in Section 2 also on C_R).

## 1. Limits, and the proof of Theorem B

If μ is n-AD-regular, then μ(B(x,r)) ≤ Crⁿ for all x ∈ ℝᵈ, r > 0 (cover E by C balls of radius D_E/2 if r ≥ D_E). Hence, as in [Flat, (2.1)], ∫_{B(x,r)}|x−y|^{1−n}dμ(y) ≤ Cr and ∫_{|x−y|≥r}|x−y|^{−n−1}dμ(y) ≤ C/r.

**1.1. Limits.** Let μ_j be n-AD-regular with constants c₀, C₀, E_j = supp μ_j ∋ 0, diam E_j → ∞, and let ε_j → 0 be such that
  |⟨φ⟩_{μ_j}| ≤ ε_j for all Lipschitz φ with Lip φ ≤ 1, φ = 0 off B(0,1/ε_j), ∫φdμ_j = 0.
*Then a subsequence of (μ_j) converges weakly to a measure μ ∈ 𝓡 with 0 ∈ supp μ. If x_j ∈ E_j and x_j → x, then x ∈ supp μ; every x ∈ supp μ is a limit of points x_j ∈ E_j.*
This is [Flat, Lemma 2.1], where ⟨φ⟩_{μ_j} = 0 is assumed. Its proof applies: the statements on the supports and c₀rⁿ ≤ μ(B(x,r)) ≤ C₀rⁿ for x ∈ supp μ and every r > 0 use only the regularity of μ_j at radii below diam E_j. If f is Lipschitz with compact support and ∫fdμ = 0, one takes a fixed Lipschitz ψ ≥ 0 with compact support and ∫ψdμ = 1 and f_j = f−κ_jψ with κ_j = ∫fdμ_j/∫ψdμ_j → 0; the proof there shows ⟨f_j⟩_{μ_j} → ⟨f⟩_μ (the part |x−y| < τ of the double integral is O(τ), the second integral in (0.1) is O(1/ϱ), both uniformly in j, and the rest converges). By homogeneity |⟨f_j⟩_{μ_j}| ≤ Lip(f_j)ε_j → 0. So ⟨f⟩_μ = 0.

**1.2. Semicontinuity of b.** Let μ_j → μ as in 1.1, x_j ∈ E_j, x_j → x ∈ E = supp μ.
(a) *If b_μ(x,r) < t, then there is r₁ < r such that for every r′ ∈ (r₁,r) and all large j, b_{μ_j}(x_j,r′) < t.* Let P be a plane for which the sum σ of the two suprema for (x,r) is < tr. If y_j ∈ E_j∩B(x_j,r′), then every limit point of (y_j) lies in E∩B(x,r); so sup_{E_j∩B(x_j,r′)}dist(·,P) ≤ sup_{E∩B(x,r)}dist(·,P)+o(1). If p_j ∈ P∩B(x_j,r′) and p_j → p along a subsequence, then p ∈ P∩B(x,r), and dist(p_j,E_j) ≤ dist(p,E)+o(1), since points of E are limits of points of E_j. So r′b_{μ_j}(x_j,r′) ≤ σ+o(1), and this is < tr′ if r′ is close to r and j is large.
(b) *If b_{μ_j}(x_j,r) ≤ t for infinitely many j, then b_μ(x,r′) ≤ (r/r′)t for all r′ < r.* Take P_j with sum ≤ (t+1/j)r. These planes meet a bounded set; let P_j → P along a subsequence. For y ∈ E∩B(x,r′) and p ∈ P∩B(x,r′) choose y_j ∈ E_j, p_j ∈ P_j with y_j → y, p_j → p. Then dist(y,P)+dist(p,E) ≤ liminf(dist(y_j,P_j)+dist(p_j,E_j)) ≤ tr.

**1.3. Proof of (F2).** For μ ∈ 𝓡 and every plane P, R^{−n−2}∫_{B(x₀,R)}dist(y,P)²dμ ≤ C₀R^{−2}sup_{E∩B(x₀,R)}dist(·,P)². So the numbers in [Flat, Theorem 3] are at most C₀^{1/2}b_μ(x₀,R). Take ε₀ = min(⅛, ¼C₀^{−1/2}ε_B).

**1.4. The class 𝒳_ε is empty.** For ε > 0 let 𝒳_ε be the set of all ν ∈ 𝓡 with 0 ∈ supp ν and b_ν(z,s) ≥ ε for all z ∈ supp ν and all s > 0. By 1.2(a) the blow-ups of ν ∈ 𝒳_ε (weak limits of A ↦ r_j^{−n}ν(a+r_jA), a ∈ supp ν, r_j → 0) belong to 𝒳_ε; they exist and lie in 𝓡 by [Flat, Lemma 2.1]. Suppose that 𝒳_ε ≠ ∅, and choose ν ∈ 𝒳_ε and a linear space W ⊇ supp ν whose dimension k is as small as possible. By regularity k ≥ n. If k = n, then ν is flat by [Flat, Lemma 2.5], and b_ν = 0, a contradiction. So k > n; as ν(B(0,R)) ≤ C₀Rⁿ and ν(B(z,s)) ≥ c₀sⁿ, supp ν ≠ W. Let p ∈ W∖supp ν, let a be a point of supp ν nearest to p, ϱ = |p−a|, e = (p−a)/ϱ ∈ W. By [Flat, Lemma 2.3], ∫_{B(a,ϱ)}|(y−a)·e||y−a|^{−n−1}dν(y) < ∞. The integrals over B(a,Rr_j) tend to 0 as r_j → 0 for every R; they are invariant under dilations about a, so a blow-up ν′ of ν at a satisfies ∫_{B(0,R)}|y·e||y|^{−n−1}dν′ = 0 for all R. Hence supp ν′ ⊆ W∩e^⊥, and ν′ ∈ 𝒳_ε, a contradiction to the choice of k. So 𝒳_ε = ∅. (This is the argument of Vihtilä and of Nazarov-Tolsa-Volberg, Section 10; see also [UR26, Lemma 2.4].)

**1.5. Proof of (F1).** It is the case ⟨φ⟩_μ = 0 of Lemma 2 below.

## 2. Large oscillation is rare (Theorem A, step 1)

From now on μ is as in Theorem A.

**2.1. Cells.** Let 𝒟 = ⋃_k𝒟_k be a system of dyadic cells (David; Christ): there is a Borel set E′ ⊆ E with μ(E∖E′) = 0 (so E′ is dense in E) such that for each k with 2^{−k} ≤ D_E (all k ∈ ℤ if D_E = ∞) 𝒟_k is a countable partition of E′ into Borel sets; the partitions are nested; and each Q ∈ 𝒟_k has a centre z_Q ∈ E with E′∩B(z_Q,c₁2^{−k}) ⊆ Q ⊆ B(z_Q,C₁2^{−k}), 0 < c₁ ≤ 1 ≤ C₁. ℓ(Q) = 2^{−k}, gen(Q) = k. So C^{−1}ℓ(Q)ⁿ ≤ μ(Q) ≤ Cℓ(Q)ⁿ. The same set can belong to several generations; therefore a *cell* is a pair (set, generation), and for cells Q ⊆ P means inclusion of the sets and gen(Q) ≥ gen(P), and Q ⊊ P means in addition gen(Q) > gen(P). Two cells with a common point are comparable. A family 𝒞 ⊆ 𝒟 is a *Carleson family* if Σ_{Q∈𝒞,Q⊆P}μ(Q) ≤ C(𝒞)μ(P) for all P ∈ 𝒟.

**2.2. Oscillation.** For x ∈ E, r > 0 and A ≥ 1 let
  W_A(x,r) = r^{−n}sup{|⟨φ⟩_μ| : Lip φ ≤ 1/r, φ = 0 off B(x,Ar), ∫φdμ = 0}.
If B(x,Ar) ⊆ B(x′,A′r′), then W_A(x,r) ≤ max{1,(r′/r)^{n+1}}W_{A′}(x′,r′), because min{1,r/r′}φ is admissible for (x′,r′).  (2.1)

**Lemma 1.** For all A ≥ 1 and v > 0 the family 𝒪(A,v) = {Q ∈ 𝒟 : W_A(z_Q,ℓ(Q)) > v} is a Carleson family, with a constant that depends only on A, v, n, d, c₀, C₀, C_R.

*Proof.* For Q ∈ 𝒪(A,v) choose φ_Q with Lip φ_Q ≤ 1/ℓ(Q), φ_Q = 0 off B(z_Q,Aℓ(Q)), ∫φ_Qdμ = 0 and |⟨φ_Q⟩_μ| > vℓ(Q)ⁿ. Then |φ_Q| ≤ 2A. Constants C_A may depend on A.

*(a) Almost orthogonality.* If ℓ(P) ≤ ℓ(Q), then |∫φ_Qφ_Pdμ| = |∫(φ_Q−φ_Q(z_P))φ_Pdμ| ≤ C_A(ℓ(P)/ℓ(Q))ℓ(P)ⁿ, and the integral is 0 if |z_P−z_Q| > A(ℓ(P)+ℓ(Q)). For ψ_Q = ℓ(Q)^{−n/2}φ_Q this gives |⟨ψ_Q,ψ_P⟩| ≤ C_A(ℓ(P)/ℓ(Q))^{n/2+1}. For fixed Q there are at most C_A(ℓ(Q)/ℓ)ⁿ cells P of size ℓ ≤ ℓ(Q) with ⟨ψ_Q,ψ_P⟩ ≠ 0, and for fixed P at most C_A cells Q of a given size ≥ ℓ(P). So Σ_P|⟨ψ_Q,ψ_P⟩|ℓ(P)^{n/2} ≤ C_Aℓ(Q)^{n/2}, and by Schur's test Σ_Q|⟨u,ψ_Q⟩|² ≤ C_A‖u‖²_{L²(μ)} for all u ∈ L²(μ).

*(b) Localization.* Let P ∈ 𝒟, S = B(z_P,4(A+C₁)ℓ(P)), Q ∈ 𝒪(A,v), Q ⊆ P. In (0.1) we may take B = S for φ = φ_Q. Since K is odd, the first term is lim_{ε→0}(−∫φ_QR_{μ,ε}1_Sdμ). In the second we subtract K(x−z_Q) from the kernel (∫φ_Q = 0); it is at most C_Aℓ(Q)ⁿ·ℓ(Q)∫_{S^c}|x−z_Q|^{−n−1}dμ(x) ≤ C_Aℓ(Q)ⁿ·ℓ(Q)/ℓ(P). For a finite subfamily 𝒪′ of {Q ∈ 𝒪(A,v) : Q ⊆ P}
  v²Σ_{Q∈𝒪′}ℓ(Q)ⁿ ≤ Σ_{𝒪′}ℓ(Q)^{−n}|⟨φ_Q⟩_μ|² ≤ 2lim_{ε→0}Σ_{𝒪′}|⟨R_{μ,ε}1_S,ψ_Q⟩|²+C_AΣ_{Q⊆P}ℓ(Q)ⁿ(ℓ(Q)/ℓ(P))² ≤ C_A(C_R²μ(S)+μ(P)) ≤ C_{A,R}μ(P).
Since ℓ(Q)ⁿ ≥ C^{−1}μ(Q), the lemma follows. ∎

## 3. Small oscillation (steps 2 and 3)

**Lemma 2 (flat balls everywhere).** For every ε > 0 there are λ ∈ (0,¼), A ≥ 1 and η > 0, depending only on ε, n, d, c₀, C₀, such that for every n-AD-regular μ with constants c₀, C₀: if x ∈ E, 0 < r < D_E/A and W_A(x,r) ≤ η, then there are z ∈ E∩B(x,r/2) and s ∈ [λr,r/4] with b_μ(z,s) < ε.

*Proof.* Otherwise, after translations and dilations, there are such measures μ_j with 0 ∈ E_j, D_{E_j} ≥ j, W_j(0,1) ≤ 1/j (for μ_j), and b_{μ_j}(z,s) ≥ ε for all z ∈ E_j∩B(0,½), s ∈ [1/j,¼]. By 1.1 a subsequence converges to μ ∈ 𝓡, 0 ∈ supp μ. By 1.2(a), b_μ(z,s) ≥ ε for all z ∈ supp μ∩B(0,½) and 0 < s ≤ ¼. A blow-up of μ at 0 is in 𝓡, and by 1.2(a) again it belongs to 𝒳_ε. This contradicts 1.4. ∎

For μ ∈ 𝓡 we have W_A ≡ 0; so Lemma 2 contains (F1).

**Lemma 3 (flatness persists).** Let ε₀ be the number in (F2). For every ε > 0 there are A₀ and η > 0, depending only on ε, n, d, c₀, C₀, such that for every n-AD-regular μ with constants c₀, C₀ and all A ≥ A₀, A a power of 2: if x ∈ E, 0 < r < D_E/A, W_A(x,r) ≤ η and b_μ(x,2^ir) ≤ ε₀ for all integers 0 ≤ i ≤ log₂A, then b_μ(x,r) < ε.

*Proof.* Otherwise there are μ_j with 0 ∈ E_j, D_{E_j} ≥ A_j → ∞, W_{A_j}(0,1) ≤ 1/j, b_{μ_j}(0,2^i) ≤ ε₀ for 0 ≤ i ≤ log₂A_j and b_{μ_j}(0,1) ≥ ε. By 1.1 a subsequence converges to μ ∈ 𝓡, 0 ∈ supp μ. Let R ≥ 1 and 2^{i−1} ≤ R < 2^i. By 1.2(b), b_μ(0,R) ≤ (2^i/R)ε₀ ≤ 2ε₀. So μ is flat by (F2), and b_μ(0,2) = 0. By 1.2(a) there is r′ ∈ (1,2) with b_{μ_j}(0,r′) < ε/2 for all large j, and therefore b_{μ_j}(0,1) ≤ r′b_{μ_j}(0,r′) < ε, a contradiction. ∎

(We used b(x,r) ≤ (r′/r)b(x,r′) for r ≤ r′, and more generally b(x,r) ≤ (r′/r)b(x′,r′) if B(x,r) ⊆ B(x′,r′).)

## 4. Counting (step 4)

Let H = C₁+2 ≥ 3, so that B(x,r) ⊆ B(z_Q,Hℓ(Q)) if x ∈ Q and r ≤ ℓ(Q).

**Proposition 4.** For every ε ∈ (0,ε₀/2] the family 𝒩_ε = {Q ∈ 𝒟 : b_μ(z_Q,Hℓ(Q)) ≥ 3ε} is a Carleson family, with a constant that depends only on ε, n, d, c₀, C₀, C_R.

*Proof.* **Choice of the constants.** Let A₀, η₁ be the numbers of Lemma 3 for ε, and let A₁ ≥ max(A₀,16C₁) be a power of 2. Let ε′ = ε₀/(4A₁), and let λ, A₂, η₂ be the numbers of Lemma 2 for ε′. By (2.1) there are A* ≥ 1 and η* > 0, depending only on these numbers, such that for every Q ∈ 𝒟 with W_{A*}(z_Q,ℓ(Q)) ≤ η*
  W_{A₂}(z_Q,c₁ℓ(Q)) ≤ η₂ and W_{A₁}(a,r) ≤ η₁ for all a ∈ Q, ℓ(Q)/2 < r ≤ ℓ(Q).  (4.1)
(It is enough that A* ≥ A₁+A₂+C₁ and η* ≤ min(c₁^{n+1}η₂,2^{−n−1}η₁).) Let 𝒪 = 𝒪(A*,η*), a Carleson family by Lemma 1. The cells with ℓ(Q) ≥ D_E/A* belong to at most C_{A*} generations, so they form a Carleson family 𝓛 (empty if D_E = ∞).

**Seeds.** Let Q ∈ 𝒟∖(𝒪∪𝓛). By Lemma 2 with x = z_Q, r = c₁ℓ(Q), there are z ∈ E∩B(z_Q,c₁ℓ(Q)/2) and s = s_Q with λc₁ℓ(Q) ≤ s ≤ c₁ℓ(Q)/4 and b_μ(z,s) < ε′. If we move z and decrease s a little, this remains true, and we may assume that z ∈ E′. Let S(Q) be the cell with z ∈ S(Q) and s/(32C₁) < ℓ(S(Q)) ≤ s/(16C₁). After the move we still have λc₁ℓ(Q)/2 ≤ s ≤ c₁ℓ(Q)/4 and z ∈ B(z_Q,c₁ℓ(Q)/2). Then S(Q) ⊆ B(z,s/8) ⊆ B(z_Q,c₁ℓ(Q)) and ℓ(S(Q)) < ℓ(Q), so S(Q) ⊊ Q, and gen(S(Q)) ≤ gen(Q)+N with N = N(λ,c₁,C₁). Hence μ(Q) ≤ C_Nμ(S(Q)).

**Between a seed and a non-flat cell there is a cell of 𝒪.** *There is N′, depending on A₁, C₁, H, such that: if Q ∈ 𝒟∖(𝒪∪𝓛), Q′ ⊆ S(Q), gen(Q′) ≥ gen(S(Q))+N′ and Q′ ∈ 𝒩_ε, then there is T ∈ 𝒪 with Q′ ⊆ T ⊆ S(Q).*
Choose a ∈ Q′ with |a−z_{Q′}| < ℓ(Q′), and let ϱ_i = 2^{−i}s/(4A₁), i ≥ 0. Suppose that there is no such T. We show by induction for all i ≥ 0 with ϱ_i ≥ Hℓ(Q′)/2:
  (P_i) b_μ(a,2^mϱ_i) ≤ ε₀ for 0 ≤ m ≤ log₂A₁, and b_μ(a,ϱ_i) < ε.
For i = 0 and 0 ≤ m ≤ log₂A₁ we have 2^mϱ₀ ≤ s/4 and |a−z| < s/8, so B(a,2^mϱ₀) ⊆ B(z,s) and b_μ(a,2^mϱ₀) ≤ (s/(2^mϱ₀))b_μ(z,s) ≤ 4A₁ε′ = ε₀. If the first part of (P_i) holds, let T be the cell with a ∈ T and ϱ_i ≤ ℓ(T) < 2ϱ_i. Then ℓ(T) ≥ Hℓ(Q′)/2 ≥ ℓ(Q′), so Q′ ⊆ T; and ℓ(T) < s/(2A₁) ≤ s/(32C₁) < ℓ(S(Q)), so T ⊆ S(Q). By assumption T ∉ 𝒪, and (4.1) gives W_{A₁}(a,ϱ_i) ≤ η₁. Moreover ϱ_i ≤ ℓ(Q) < D_E/A* ≤ D_E/A₁. So Lemma 3 gives b_μ(a,ϱ_i) < ε. This is the second part of (P_i). Finally b_μ(a,ϱ_{i+1}) ≤ 2b_μ(a,ϱ_i) < 2ε ≤ ε₀, and for m ≥ 1 the radii 2^mϱ_{i+1} = 2^{m−1}ϱ_i occur in (P_i); this is the first part of (P_{i+1}).
If N′ is large enough, then (H+1)ℓ(Q′) ≤ ϱ₀, and there is i with ϱ_{i+1} < (H+1)ℓ(Q′) ≤ ϱ_i. Then B(z_{Q′},Hℓ(Q′)) ⊆ B(a,ϱ_i), and b_μ(z_{Q′},Hℓ(Q′)) ≤ (ϱ_i/(Hℓ(Q′)))b_μ(a,ϱ_i) < 2((H+1)/H)ε < 3ε, that is, Q′ ∉ 𝒩_ε, a contradiction.

**Counting.** Fix P ∈ 𝒟 and let 𝒩′ = {Q ∈ 𝒩_ε∖(𝒪∪𝓛) : Q ⊆ P}. Let x ∈ P, and let Q₁ ⊋ Q₂ ⊋ … be the cells Q ∈ 𝒩′ with x ∈ S(Q) (they all contain x). Put i₁ = 1, and let i_{k+1} be the first index i > i_k with gen(Q_i) ≥ gen(S(Q_{i_k}))+N′, as long as there is one. There are at most N+N′+1 indices i with i_k ≤ i < i_{k+1} (and at most so many after the last i_k), because gen(Q_i) increases strictly and gen(S(Q_{i_k})) ≤ gen(Q_{i_k})+N. The cells Q_{i_{k+1}} and S(Q_{i_k}) contain x, so Q_{i_{k+1}} ⊆ S(Q_{i_k}), and by the last step there is T_k ∈ 𝒪 with Q_{i_{k+1}} ⊆ T_k ⊆ S(Q_{i_k}). The T_k contain x, lie in P and are different cells: T_{k+1} ⊆ S(Q_{i_{k+1}}) ⊊ Q_{i_{k+1}} ⊆ T_k, so gen(T_{k+1}) > gen(T_k). Therefore
  Σ_{Q∈𝒩′}1_{S(Q)}(x) ≤ (N+N′+1)(1+Σ_{T∈𝒪,T⊆P}1_T(x)), x ∈ P.
Integrate with respect to μ and use μ(Q) ≤ C_Nμ(S(Q)) and Lemma 1: Σ_{Q∈𝒩′}μ(Q) ≤ C_N(N+N′+1)(μ(P)+Σ_{T∈𝒪,T⊆P}μ(T)) ≤ C_εμ(P). Together with the Carleson families 𝒪 and 𝓛 this proves the proposition. ∎

**Proof of Theorem A.** Let ε ∈ (0,ε₀/2]. If x ∈ Q ∈ 𝒟 and ℓ(Q)/2 < r ≤ ℓ(Q), then b_μ(x,r) ≤ (Hℓ(Q)/r)b_μ(z_Q,Hℓ(Q)) ≤ 2Hb_μ(z_Q,Hℓ(Q)). So {(x,r) : x ∈ E′, 0 < r < D_E, b_μ(x,r) ≥ 6Hε} is contained, up to radii r > D_E/2, in ⋃_{Q∈𝒩_ε}Q×(ℓ(Q)/2,ℓ(Q)], and by Proposition 4 for all x₀ ∈ E, 0 < R < D_E
  ∫_{E∩B(x₀,R)}∫₀^R 1{b_μ(x,r) ≥ 6Hε} dr/r dμ(x) ≤ C_εRⁿ.
(Cover E∩B(x₀,R) by at most C cells P of size comparable to R.) As μ is comparable to ℋⁿ|_E and ε is arbitrary, E satisfies the bilateral weak geometric lemma. By the theorem of David and Semmes E, and hence μ, is uniformly rectifiable, with constants that depend only on the constants C_ε, that is, on n, d, c₀, C₀, C_R. ∎

## 5. What is new, what is known, and what it means for N051

*Known.* Theorem A: n = 1 Mattila, Melnikov, Verdera (Ann. of Math. 1996); n = d−1 Nazarov, Tolsa, Volberg (Acta Math. 2014); all n: UR26 (24 September 2026, unrefereed, no human author named, automated assistance disclosed; proof read by two readers of this project, sheet N046); d ≤ 59 or min(n,d−n) ≤ 14: a different proof of this project (N046). The plan "abundance of flat cells, persistence, counting, BWGL" is that of Nazarov-Tolsa-Volberg (Sections 10-15), of Tolsa's theorem on uniform measures and of UR26, and 1.4 is their argument. JN19, Proposition 3.1: if all AD-regular reflectionless measures are flat, then Theorem A holds.

*New as far as we can tell.* (i) The statement that the classification can be replaced in the scheme of Jaye and Nazarov by the two properties (F1), (F2), which hold for all 1 ≤ n < d. (ii) The proof of Theorem A in which the persistence of flatness is a soft consequence of a theorem on reflectionless measures ([Flat, Theorem 3]) instead of a quantitative estimate for measures with small oscillation (UR26, Theorem 6.4, with the excess δ and the oscillation δ³). The analytic core is the same in both: the heights over a plane, divided by the flatness, converge to a solution of (−Δ)^{1/2}h = const.

*Comparison with the notes of Jaye and Nazarov.* Step (1): their Riesz system of Lipschitz functions, here Lemma 1. Step (2): blow-up of a bad cell with small oscillation to a reflectionless measure, here Lemmas 2 and 3. Step (3): the characterization, their Proposition 8.5; here (F1)+(F2). Step (4): their criterion for sets in the plane; here the bilateral weak geometric lemma. The one new element is the counting argument, needed because (F2) assumes flatness at larger scales.

*What it means for the printed sentence.* The sentence says that the analogous generalization of the proof, for singular integrals in higher dimensions, "would answer a longstanding problem of David and Semmes". Such a generalization is given here for every n < d, and it does answer that problem. For n = d−1 even the characterization itself has the form of Proposition 8.5 (Theorem 1 of [Flat]).

*Strongest objections.* (1) In JN14 the characterization is the full classification; for 2 ≤ n ≤ d−2 this is open. It is asked as a question in JN19, Question 1.2(b), and by Tolsa (ICM 2026, Question 4.10); in this collection it is N052(b), and it must stay open there. (2) The theorem of David and Semmes for all n was known before (UR26), by a proof that is close to the present one; so a panel may prefer the label "solved in the literature" for the sentence on N051.

## 6. Claim ledger

| Claim | Status | Where | Rests on |
|---|---|---|---|
| Limits of measures with small oscillation lie in 𝓡 | proved | 1.1 | [Flat, Lemma 2.1] and its proof |
| Semicontinuity of b_μ | proved | 1.2 | 1.1 |
| (F2) | proved | 1.3 | [Flat, Theorem 3] |
| (F1) | proved | 1.4, Lemma 2 | [Flat, Lemmas 2.1, 2.3, 2.5] |
| Large oscillation is a Carleson family | proved | Lemma 1 | L²-bound of R_μ, dyadic cells |
| Non-flat cells are a Carleson family | proved | Proposition 4 | Lemmas 1, 2, 3 |
| Theorem A for all 1 ≤ n < d | proved here; KNOWN before | end of Section 4 | Proposition 4, theorem of David and Semmes |
| All measures in 𝓡 are flat, 2 ≤ n ≤ d−2 | OPEN, not claimed | – | – |

Nothing in the proof is heuristic or numerical.

## 7. Where an auditor should attack

1. Order of the constants in Proposition 4: ε → (A₀,η₁) → A₁ → ε′ = ε₀/(4A₁) → (λ,A₂,η₂) → (A*,η*) → N, N′. No constant may depend on a later one.
2. Lemma 3: η must not depend on A ≥ A₀. It is proved by contradiction with A_j → ∞ arbitrary, not with A fixed.
3. 1.2(a) gives smallness only at radii r′ < r. It is used in Lemma 2 (all small radii are available) and in Lemma 3 (from radius 2 down to r′ ∈ (1,2)).
4. 1.1 for bounded E_j: regularity only below diam E_j → ∞, and ⟨φ⟩ small instead of 0.
5. Lemma 1: S depends on P, not on Q; the tail is summed over all Q ⊆ P.
6. The induction (P_i): the cell T must lie between Q′ and S(Q). This uses A₁ ≥ 16C₁ and ϱ_i ≥ Hℓ(Q′)/2.
7. Bounded E: the top generations are in 𝓛; all applications of Lemmas 2 and 3 are below D_E/A*.

## 8. Proposed text for the sheet N051 (LaTeX; the status is for the panel to decide)

```latex
\paragraph{The scheme without the classification.} Let $1\le n<d$. In the scheme of \cite{JN14} the classification of the $n$-AD-regular reflectionless measures can be replaced by two weaker properties, which hold for all $1\le n<d$ (this project, December 2026). For $x\in\operatorname{supp}\mu$ let $b_\mu(x,r)$ be the bilateral distance between $\operatorname{supp}\mu$ and the best affine $n$-plane in $B(x,r)$, divided by~$r$. \textup{(F1)} For every $\varepsilon>0$ there is $\lambda>0$, depending only on $\varepsilon,n,d$ and the regularity constants, such that every ball $B(x,r)$, $x\in\operatorname{supp}\mu$, contains a point $z\in\operatorname{supp}\mu$ with $b_\mu(z,s)<\varepsilon$ for some $s\in[\lambda r,r/4]$. \textup{(F2)} There is $\varepsilon_0>0$ such that $\mu$ is flat if $b_\mu(x_0,R)\le2\varepsilon_0$ for one $x_0\in\operatorname{supp}\mu$ and all $R\ge1$. By compactness both properties pass to measures on which the Riesz transform oscillates little, and a counting argument gives the bilateral weak geometric lemma, hence the theorem of David and Semmes. That theorem is not new: see \cite{NToV14} for $n=d-1$ and the preprint \cite{UR26} for $2\le n\le d-2$. Whether every $n$-AD-regular reflectionless measure is flat remains open for $2\le n\le d-2$.
```

## 9. Changes after the first announcement

The version announced at 8:31 PM PT (md5 ef01c34965889edf57f448a9a6680f31, kept as `constructor_S_v1.md`) was sent before the author had re-read the complete final text. The complete re-read of Tuesday 29 December 2026, 8:41 PM PT found no error in the argument. Changed: (a) 2.1, cells are pairs (set, generation), needed for "⊊" and for "different cells" in the counting; (b) Section 4, seeds: after the small move of z only s ≥ λc₁ℓ(Q)/2; (c) Section 0: the monograph of David and Semmes was not at hand, source of the statement named; (d) Sections 6 to 9 added. No claim and no constant in a statement changed.
