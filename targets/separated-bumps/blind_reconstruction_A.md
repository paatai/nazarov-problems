Curated by Paata Ivanisvili

# Separated bump theorem: blind reconstruction A (level 1)

Written from `blind_statements_A.md` alone. No other file of the repository was opened. No text that claims, or discusses a proof of, a separated bump theorem for general Young functions was opened. Started 21 December 2026, 21:47; finished 21 December 2026, 23:13 (Pacific time).

## 0. Verdicts

| Claim | Verdict | Proof |
|---|---|---|
| Theorem 1 (p = 2, two separated bumps imply the L² bound) | **VALID**, complete proof | Section 4.3 (with 2, 3, 4.1) |
| Theorem 2 (1 < p < ∞) | **VALID**, complete proof | Section 4.3 |
| Theorem 3 (weak type from one bump) | **VALID**, complete proof | Section 4.2 |
| Remark after Theorem 1 (relation to arXiv:1306.2653) | correct | Section 6 |
| Remark after Theorem 2 (equivalent form of K_2) | correct | Section 6 |

No correction of the statements is needed.

**Route.** (Imported: only the theorems (S), (L), (D) stated in Section 1.)
1. Sparse domination and the three lattice theorem reduce T to finitely many operators A_S g = Σ_{Q∈S}⟨g⟩_Q 1_Q with S sparse and dyadic. Two-weight testing (short proofs in Section 3) reduces A_S to one testing inequality for each of the two bump conditions *separately*: Proposition 1 in Section 2. This proposition is the heart of the matter.
2. In Proposition 1 let w be the bumped weight and σ the other one. Put κ(Q) = ‖w‖_{Φ,Q}/⟨w⟩_Q and a(Q) = ⟨σ⟩_Q⟨w⟩_Q^{ρ−1}. The hypothesis says a(Q) ≤ κ(Q)^{−(ρ−1)}, and ⟨w⟩_Q^ρ σ(Q) = a(Q)w(Q).
3. Lemma A: Σ_F κ(F)^{−(ρ−1)} w(F) ≤ C w(R) over the principal cubes F of w. This uses exactly the integrability (I_ρ).
4. Lemma B ("no return"): if κ drops from ≥ 2^{l+3} on a principal cube to < 2^{l+1} on a smaller cube Q, then at most half of the w-mass of Q can come back to principal cubes with κ ≥ 2^{l+3}. Hence for each level l all these "crossing cubes" together form a w-Carleson family with the absolute constant 2.
5. Split S by the level l of a(Q) ≈ 2^{−(ρ−1)l}. Levels close to κ(F) or beyond are paid by Lemma A. All other levels are crossings; they are paid by Lemma B with the factor 2^{−(ρ−1)l}, which is summable in l. Fixing l and summing over all F *first* is what avoids the loss of a logarithm.

## 1. Conventions and two elementary facts

For a weight w and a cube Q write w_Q = ⟨w⟩_Q, so w(Q) = w_Q|Q|. 𝒟 is a dyadic lattice in the sense of Lerner–Nazarov (Definition 2.1): half-open cubes, any two of them nested or disjoint. A family S ⊂ 𝒟 has *Carleson constant* Λ if Σ_{Q∈S, Q⊂P}|Q| ≤ Λ|P| for every P ∈ 𝒟. If there are pairwise disjoint E_Q ⊂ Q (Q ∈ S) with |E_Q| ≥ η|Q|, then Λ = 1/η works. Max 𝒞 denotes the set of maximal cubes (for inclusion) of a finite family 𝒞.

Let Φ be a Young function and φ(t) = Φ(t)/t for t > 0. By convexity and Φ(0) = 0, φ is **nondecreasing** and continuous on (0,∞). For 1 < ρ < ∞,

  Φ ∈ (I_ρ) ⟺ ∫_{t_0}^∞ φ(t)^{−(ρ−1)} dt/t < ∞ for some t_0 with φ(t_0) > 0. (1.1)

In particular φ(t) → ∞. Apart from Jensen's inequality in (1.4), the monotonicity of φ is the only property of Φ that is used. No doubling is used.

**Fact 1.** Let 0 < λ < ∞. (The function wφ(w/λ) is 0 where w = 0.)

  If ‖w‖_{Φ,Q} < λ, then ∫_Q w φ(w/λ) dx ≤ λ|Q|. (1.2)

  If ‖w‖_{Φ,Q} > λ, then ∫_Q w φ(w/λ) dx > λ|Q|. (1.3)

*Proof.* Φ(w/λ) = (w/λ)φ(w/λ). As Φ is nondecreasing, the set of λ with ⟨Φ(w/λ)⟩_Q ≤ 1 is a half-line with left end ‖w‖_{Φ,Q}. ∎

**Fact 2.** ‖w‖_{Φ,Q} ≥ c_Φ w_Q with c_Φ = 1/max{t : Φ(t) ≤ 1} > 0. (1.4)

*Proof.* For λ > ‖w‖_{Φ,Q}, Jensen gives Φ(w_Q/λ) ≤ ⟨Φ(w/λ)⟩_Q ≤ 1, so λ ≥ c_Φ w_Q. ∎

**Imported theorems** (statements checked in the sources).

- (S) *Sparse domination.* Lerner, arXiv:1512.07247, Theorem 3.1: let T be an ω-Calderón–Zygmund operator with ω satisfying the Dini condition; the definition there (Section 2.2) is the one of the statements file. For every compactly supported h ∈ L¹(R^n) there are a family S of cubes and pairwise disjoint sets E_Q ⊂ Q with |E_Q| ≥ η_n|Q|, such that |Th| ≤ c_nC_T Σ_{Q∈S}⟨|h|⟩_Q1_Q a.e. (The proof there gives η_n = 1/(2·3^n).)
- (L) *Lattices.* Lerner–Nazarov, arXiv:1508.05639, Theorem 3.1 and Remark 3.2 with m = 1: there are 3^n dyadic lattices 𝒟^{(1)}, …, 𝒟^{(3^n)} such that every cube Q is contained in a cube Q̃ of one of them with |Q̃| ≤ 3^n|Q|.
- (D) *Doob's inequality.* For a weight u, 1 < p < ∞ and M_uf(x) = sup{u(Q)^{−1}∫_Q|f|u dx : x ∈ Q ∈ 𝒟, u(Q) > 0} one has ‖M_uf‖_{L^p(u)} ≤ p′‖f‖_{L^p(u)}.

Two-weight testing for positive dyadic operators is also in the literature; Section 3 contains full proofs of what is needed.

## 2. The testing inequality

**Proposition 1.** Let 1 < ρ < ∞, Φ ∈ (I_ρ), Λ ≥ 1. Let S ⊂ 𝒟 be finite with Carleson constant Λ, and let σ, w be weights with

  σ_Q ‖w‖_{Φ,Q}^{ρ−1} ≤ 1 for all Q ∈ S. (2.1)

Then for every R ∈ 𝒟

  ∫_R ( Σ_{Q∈S, Q⊂R} w_Q 1_Q )^ρ σ dx ≤ C w(R), C = C(ρ, Λ, Φ). (2.2)

### 2.1 Notation

Fix R. Let S_R be the set of Q ∈ S with Q ⊂ R, σ(Q) > 0 and w(Q) > 0. The other cubes contribute nothing to (2.2): either w_Q = 0, or 1_Q = 0 σ-almost everywhere. For Q ∈ S_R the norm ‖w‖_{Φ,Q} is finite by (2.1), and we put

  κ(Q) = ‖w‖_{Φ,Q}/w_Q ∈ [c_Φ, ∞), a(Q) = σ_Q w_Q^{ρ−1}.

Then

  0 < a(Q) ≤ κ(Q)^{−(ρ−1)}, (2.3)

  w_Q^ρ σ(Q) = a(Q) w(Q). (2.4)

*Principal cubes.* Let 𝓕_0 = Max S_R. Given 𝓕_i, let 𝓕_{i+1} consist of all cubes F′ which, for some F ∈ 𝓕_i, are maximal among the cubes F′ ∈ S_R with F′ ⊊ F and w_{F′} > 2w_F. Let 𝓕 = ∪𝓕_i. The cubes of one generation 𝓕_i are pairwise disjoint, and each cube of 𝓕_{i+1} lies in exactly one cube of 𝓕_i. For Q ∈ S_R let π(Q) be the smallest cube of 𝓕 that contains Q, and let 𝒬(F) = {Q ∈ S_R : π(Q) = F}. Then

  w_Q ≤ 2 w_{π(Q)} for Q ∈ S_R, (2.5)

  w_{F′} > 2 w_F for F, F′ ∈ 𝓕 with F′ ⊊ F. (2.6)

(2.5): if w_Q > 2w_F with F = π(Q), then Q ⊊ F lies in one of the cubes selected inside F, which contradicts the minimality of F. (2.6): as generations consist of disjoint cubes, the cubes of 𝓕 strictly containing F′ are exactly its ancestors in the construction, and the average more than doubles at each step.

### 2.2 Lemma A

**Lemma A.** Σ_{F∈𝓕} κ(F)^{−(ρ−1)} w(F) ≤ A w(R), with A = A(ρ, Φ).

*Proof.* Let 𝓕^k = {F ∈ 𝓕 : 2^k ≤ κ(F) < 2^{k+1}}. By (1.4) it is empty unless k ≥ k_0, where k_0 is the least integer with 2^{k_0+1} > c_Φ. Let F ∈ 𝓕^k. Since ‖w‖_{Φ,F} < 2^{k+1}w_F, (1.2) gives ∫_F w φ(w/(2^{k+1}w_F)) ≤ 2^{k+1}w(F). By Chebyshev's inequality for the measure w dx, the part of F where φ(w/(2^{k+1}w_F)) > 2^{k+2} has w-measure at most w(F)/2. The part where w ≤ w_F/4 has w-measure at most w(F)/4. So the set

  G_F = {x ∈ F : w(x) > w_F/4 and φ(w(x)/(2^{k+1}w_F)) ≤ 2^{k+2}} satisfies w(G_F) ≥ w(F)/4.

Let T_k = sup{t > 0 : φ(t) ≤ 2^{k+2}} < ∞ (T_k > 0 if 𝓕^k ≠ ∅, since then G_F ≠ ∅). If x ∈ G_F, then w(x)/(2^{k+1}T_k) ≤ w_F < 4w(x). The cubes F ∈ 𝓕^k with x ∈ G_F are nested, and by (2.6) the numbers w_F more than double along this chain. So their number is at most N_k = 1 + log_2^+(2^{k+3}T_k). Therefore

  Σ_{F∈𝓕^k} w(F) ≤ 4 Σ_{F∈𝓕^k} w(G_F) = 4∫_R w(x) #{F ∈ 𝓕^k : x ∈ G_F} dx ≤ 4N_k w(R), (2.7)

and the sum in the lemma is at most 4 Σ_{k≥k_0} 2^{−(ρ−1)k} N_k · w(R). This series converges: N_k ≤ 1 + (k+3)^+ + log_2^+T_k, the first two terms are harmless, and since φ(t) ≤ 2^{k+2} for 1 ≤ t < T_k,

  Σ_{k≥k_0} 2^{−(ρ−1)k} ln^+T_k ≤ ∫_1^∞ Σ_{k≥k_0, 2^{k+2}≥φ(t)} 2^{−(ρ−1)k} dt/t ≤ C_ρ ∫_1^∞ min{2^{−(ρ−1)k_0}, (4/φ(t))^{ρ−1}} dt/t < ∞

by (1.1). ∎

### 2.3 Lemma B (no return)

**Lemma B.** Let l ∈ ℤ. For each F ∈ 𝓕 with κ(F) ≥ 2^{l+3} let ℋ(F) ⊂ 𝒬(F) be a (possibly empty) set of pairwise disjoint cubes Q with κ(Q) < 2^{l+1}. Then Σ_F Σ_{Q∈ℋ(F)} w(Q) ≤ 2 w(R).

*Proof.* Let 𝒢 be the union of all ℋ(F).

*Step 1.* Let Q ∈ ℋ(F), Q′ ∈ ℋ(F′) with Q′ ⊊ Q. *Then F′ ⊊ Q.* Indeed Q′ ⊂ Q ⊂ F and F′ = π(Q′), so F′ ⊂ F. As the cubes of ℋ(F) are disjoint, F′ ≠ F. Both F′ and Q contain Q′, so they are nested. If Q ⊂ F′, then F′ would be a cube of 𝓕 containing Q and strictly smaller than F = π(Q), which is impossible.

*Step 2.* Fix Q ∈ ℋ(F) and let ℳ be the set of maximal cubes F′ ∈ 𝓕 with F′ ⊊ Q and κ(F′) ≥ 2^{l+3}. *Then Σ_{F′∈ℳ} w(F′) ≤ w(Q)/2.* For F′ ∈ ℳ we have F′ ⊊ F, so by (2.6) and (2.5)

  w_{F′} > 2w_F ≥ w_Q. (2.8)

Since ‖w‖_{Φ,F′} ≥ 2^{l+3}w_{F′} > 2^{l+2}w_{F′}, (1.3), the bound (2.8) and the monotonicity of φ give

  2^{l+2} w(F′) = 2^{l+2}w_{F′}|F′| < ∫_{F′} w φ( w/(2^{l+2}w_{F′}) ) dx ≤ ∫_{F′} w φ( w/(2^{l+1}w_Q) ) dx.

The cubes F′ ∈ ℳ are disjoint and contained in Q, and ‖w‖_{Φ,Q} = κ(Q)w_Q < 2^{l+1}w_Q. So by (1.2)

  2^{l+2} Σ_{F′∈ℳ} w(F′) ≤ ∫_Q w φ( w/(2^{l+1}w_Q) ) dx ≤ 2^{l+1}w_Q|Q| = 2^{l+1}w(Q).

*Step 3.* By Step 1, every cube of 𝒢 strictly inside Q ∈ 𝒢 lies in a cube of ℳ = ℳ(Q). So the maximal cubes of 𝒢 strictly inside Q have total w-measure at most w(Q)/2. Let 𝒢_1 = Max 𝒢 and 𝒢_{i+1} = Max(𝒢 ∖ (𝒢_1 ∪ … ∪ 𝒢_i)). Then Σ_{𝒢_{i+1}} w(Q) ≤ ½Σ_{𝒢_i} w(Q), and Σ_{𝒢_1} w(Q) ≤ w(R). Summation over i gives the bound 2w(R). ∎

### 2.4 Lemma C (homogeneous classes)

**Lemma C.** Let 𝒞 ⊂ S_R and an integer j ≥ 0 be such that

 (i) 2^{−j}w_{π(Q)} < w_Q ≤ 2^{1−j}w_{π(Q)} for all Q ∈ 𝒞;
 (ii) σ_Q ≤ 4^{ρ−1}σ_{Q′} for all Q, Q′ ∈ 𝒞 with π(Q) = π(Q′).

Let 𝒞_F = 𝒞 ∩ 𝒬(F). Then with C_1 = C_1(ρ, Λ)

  ∫ ( Σ_{Q∈𝒞} w_Q 1_Q )^ρ σ dx ≤ C_1 Σ_{F∈𝓕} Σ_{Q∈Max 𝒞_F} w_Q^ρ σ(Q).

*Proof.* Let N_F = Σ_{Q∈𝒞_F} 1_Q. By (i), Σ_{Q∈𝒞} w_Q1_Q ≤ 2^{1−j} Σ_F w_F N_F.

(a) *Pointwise,* (Σ_F w_F N_F)^ρ ≤ C_ρ Σ_F w_F^ρ N_F^{2ρ}. Fix x and let F_0 ⊋ F_1 ⊋ … ⊋ F_K be the cubes F ∈ 𝓕 with N_F(x) ≥ 1. Write w_i = w_{F_i}, N_i = N_{F_i}(x), δ_i = 2^{−(K−i)/2}. By (2.6), w_i ≤ δ_i²w_K. If N_i ≤ 1/δ_i, then w_iN_i ≤ δ_iw_K. If N_i > 1/δ_i, then w_iN_i ≤ δ_iw_iN_i². So Σ_i w_iN_i ≤ Σ_i δ_i(w_K + w_iN_i²). As Σ_iδ_i ≤ 4, Hölder's inequality gives (Σ_i w_iN_i)^ρ ≤ C_ρ Σ_i δ_i(w_K^ρ + w_i^ρN_i^{2ρ}) ≤ C_ρ′(w_K^ρ + Σ_i w_i^ρN_i^{2ρ}), and w_K^ρ ≤ w_K^ρN_K^{2ρ}.

(b) *Exponential decay with respect to σ:* ∫N_F^{2ρ}σ dx ≤ C(ρ,Λ) Σ_{Q∈Max 𝒞_F} σ(Q). Let 𝒞_1 = Max 𝒞_F, 𝒞_{m+1} = Max(𝒞_F ∖ (𝒞_1 ∪ … ∪ 𝒞_m)) and U_m = ∪𝒞_m = {N_F ≥ m}. Let M = ⌈2Λ⌉. For Q ∈ 𝒞_i, M|U_{i+M} ∩ Q| ≤ Σ_{m=i+1}^{i+M}|U_m ∩ Q| ≤ Λ|Q|, so |U_{i+M} ∩ Q| ≤ |Q|/2. Hence |U_{1+rM} ∩ Q_0| ≤ 2^{−r}|Q_0| for Q_0 ∈ 𝒞_1 and r ≥ 0. By (ii), σ(U_m ∩ Q_0) = Σ_{Q∈𝒞_m, Q⊂Q_0} σ_Q|Q| ≤ 4^{ρ−1}σ_{Q_0}|U_m ∩ Q_0|. So σ(U_m ∩ Q_0) decays exponentially in m relative to σ(Q_0), and (b) follows by summation over m and Q_0.

(c) By (a), (b) and (i), the left side is at most C 2^{(1−j)ρ} Σ_F w_F^ρ Σ_{Q∈Max 𝒞_F} σ(Q) ≤ C 2^ρ Σ_F Σ_{Q∈Max 𝒞_F} w_Q^ρσ(Q). ∎

### 2.5 Proof of Proposition 1

For F ∈ 𝓕 let k(F) be the integer with 2^{k(F)} ≤ κ(F) < 2^{k(F)+1}. For Q ∈ S_R let j(Q) ≥ 0 and l(Q) be the integers with

  2^{−j(Q)}w_{π(Q)} < w_Q ≤ 2^{1−j(Q)}w_{π(Q)}, 2^{−(ρ−1)(l(Q)+1)} < a(Q) ≤ 2^{−(ρ−1)l(Q)}.

(j(Q) ≥ 0 by (2.5).) By (2.3), κ(Q)^{−(ρ−1)} ≥ a(Q), so

  κ(Q) < 2^{l(Q)+1}, (2.9)

and by (1.4) l(Q) ≥ k_0 with k_0 from Lemma A. Every Q ∈ S_R belongs to exactly one of the classes

 - *regular:* 𝓡_{s,j} = {Q : j(Q) = j, l(Q) − k(π(Q)) = s}, s ≥ −2, j ≥ 0;
 - *crossing:* 𝓧_{l,j} = {Q : j(Q) = j, l(Q) = l, k(π(Q)) ≥ l+3}, l ≥ k_0, j ≥ 0.

Each class satisfies the hypotheses of Lemma C. For (ii): if π(Q) = π(Q′) and Q, Q′ are in the same class, then l(Q) = l(Q′) and j(Q) = j(Q′); σ_Q = a(Q)w_Q^{−(ρ−1)}, both factors vary by a factor at most 2^{ρ−1}. By Lemma C and (2.4), for each class 𝒞

  ‖Σ_{Q∈𝒞} w_Q1_Q‖_{L^ρ(σ)}^ρ ≤ C_1 E(𝒞), E(𝒞) = Σ_{F∈𝓕} Σ_{Q∈Max 𝒞_F} w_Q^ρσ(Q) = Σ_{F∈𝓕} Σ_{Q∈Max 𝒞_F} a(Q)w(Q).

*Regular classes.* Here a(Q) ≤ 2^{−(ρ−1)(k(F)+s)} and Σ_{Q∈Max 𝒞_F} w(Q) ≤ 2^{1−j}w_F Σ|Q| ≤ 2^{1−j}w(F). Since 2^{−k(F)} ≤ 2κ(F)^{−1}, Lemma A gives

  E(𝓡_{s,j}) ≤ 2^{1−j} 2^{−(ρ−1)(s−1)} Σ_F κ(F)^{−(ρ−1)}w(F) ≤ 2^{1−j−(ρ−1)(s−1)} A w(R). (2.10)

*Crossing classes.* Two bounds hold. First, a(Q) ≤ 2^{−(ρ−1)l}, and Lemma B applies with ℋ(F) = Max (𝓧_{l,j})_F: only cubes F with κ(F) ≥ 2^{l+3} occur, and κ(Q) < 2^{l+1} by (2.9). So

  E(𝓧_{l,j}) ≤ 2 · 2^{−(ρ−1)l} w(R). (2.11)

Second, w_Q ≤ 2^{1−j}w_F and the cubes Q ∈ Max 𝒞_F are disjoint subsets of F. So by (2.4), (2.3) and Lemma A

  E(𝓧_{l,j}) ≤ 2^{(1−j)ρ} Σ_F w_F^ρσ(F) = 2^{(1−j)ρ} Σ_F a(F)w(F) ≤ 2^{(1−j)ρ} A w(R). (2.12)

Hence E(𝓧_{l,j}) ≤ C 2^{−(ρ−1)l/2} 2^{−jρ/2} w(R), the geometric mean of (2.11) and (2.12).

*Summation.* By Minkowski's inequality in L^ρ(σ),

  ‖Σ_{Q∈S_R} w_Q1_Q‖_{L^ρ(σ)} ≤ C w(R)^{1/ρ} [ Σ_{s≥−2, j≥0} 2^{−(j+(ρ−1)s)/ρ} + Σ_{l≥k_0, j≥0} 2^{−(ρ−1)l/(2ρ) − j/2} ].

Both series are geometric, and C, k_0 depend only on ρ, Λ and Φ. This is (2.2). ∎

## 3. Two-weight testing for finite positive dyadic sums

For a finite S ⊂ 𝒟 and g ≥ 0 let A_S g = Σ_{Q∈S}⟨g⟩_Q 1_Q. Let u, v be weights, 1 < p < ∞. Let 𝒯 and 𝒯′ be constants such that for all R ∈ S

  ∫_R (Σ_{Q∈S, Q⊂R} u_Q1_Q)^p v dx ≤ 𝒯^p u(R), (3.1)

  ∫_R (Σ_{Q∈S, Q⊂R} v_Q1_Q)^{p′} u dx ≤ (𝒯′)^{p′} v(R). (3.2)

**Proposition 2.** For 0 ≤ f ∈ L^p(u):

 (i) (3.1) and (3.2) imply ‖A_S(fu)‖_{L^p(v)} ≤ C_p(𝒯 + 𝒯′)‖f‖_{L^p(u)};
 (ii) (3.2) alone implies λ^p v({A_S(fu) > λ}) ≤ C_p(𝒯′)^p ∫f^pu dx for all λ > 0.

These are special cases of Lacey–Sawyer–Uriarte-Tuero, Theorem 1.11 (1.12) and Theorem 1.8 (1.9) with p = q, and (i) is also Treil's Theorem 2.1 (with α_Q = 1/|Q| for Q ∈ S). I checked the statements in the sources. For completeness here are short proofs in the present setting.

*Proof of (i).* By duality it suffices to show B := Σ_{Q∈S}⟨fu⟩_Q⟨gv⟩_Q|Q| = ∫A_S(fu) g v dx ≤ C_p(𝒯 + 𝒯′)‖f‖_{L^p(u)}‖g‖_{L^{p′}(v)} for 0 ≤ g ∈ L^{p′}(v). Only cubes with u(Q), v(Q) > 0 matter; let S consist of such cubes. Let f_Q = u(Q)^{−1}∫_Qfu and g_Q = v(Q)^{−1}∫_Qgv. Let 𝒜 ⊂ S be the principal cubes for f: Max S, and with each A the maximal A′ ∈ S, A′ ⊊ A, with f_{A′} > 2f_A. Let ℬ be the principal cubes for g. Let α(Q), β(Q) be the smallest cubes of 𝒜, ℬ containing Q. They are nested. Consider the part B_1 of the sum with β(Q) ⊂ α(Q); the other part is symmetric. For A ∈ 𝒜 let ℬ(A) = {D ∈ ℬ : α(D) = A} and g_A = sup_{D∈ℬ(A)} g_D1_D. If α(Q) = A and D = β(Q) ⊂ A, then Q ⊂ D ⊂ A gives α(D) = A, so D ∈ ℬ(A). Then ⟨fu⟩_Q = f_Qu_Q ≤ 2f_Au_Q and ∫_Qgv = g_Qv(Q) ≤ 2g_Dv(Q) ≤ 2∫_Qg_Av. So by (3.1) and Hölder

  B_1 ≤ 4 Σ_{A∈𝒜} f_A ∫_A (Σ_{Q∈S,Q⊂A}u_Q1_Q) g_A v dx ≤ 4𝒯 Σ_A f_A u(A)^{1/p} ‖g_A‖_{L^{p′}(v)} ≤ 4𝒯 (Σ_{A∈𝒜} f_A^pu(A))^{1/p} (Σ_{D∈ℬ} g_D^{p′}v(D))^{1/p′},

because ‖g_A‖_{L^{p′}(v)}^{p′} ≤ Σ_{D∈ℬ(A)} g_D^{p′}v(D) and the sets ℬ(A) are disjoint. For fixed x the numbers f_A, x ∈ A ∈ 𝒜, more than double from one cube to the next. So Σ_{A∋x} f_A^p ≤ 2(M_uf(x))^p with M_u from (D), and Σ_A f_A^pu(A) ≤ 2‖M_uf‖_{L^p(u)}^p ≤ C_p‖f‖_{L^p(u)}^p by (D). The same holds for g. So B_1 ≤ C_p𝒯‖f‖_{L^p(u)}‖g‖_{L^{p′}(v)}. The part with α(Q) ⊊ β(Q) is bounded in the same way by C_p𝒯′‖f‖‖g‖, using (3.2). ∎

*Proof of (ii).* Let Ω_λ = {A_S(fu) > λ}. For x ∈ Ω_λ let R(x) be the largest cube R ∈ S containing x such that Σ_{Q∈S, Q⊇R}⟨fu⟩_Q > λ. Then R(x) ⊂ Ω_λ, and the distinct cubes R(x) are pairwise disjoint, so Ω_λ is the disjoint union of the cubes R of a family 𝒫_λ ⊂ S. If x ∈ R ∩ Ω_{2λ}, then Σ_{Q⊋R}⟨fu⟩_Q ≤ λ, so Σ_{Q∈S,Q⊂R}⟨fu⟩_Q1_Q(x) > λ. Hence

  λ v(R ∩ Ω_{2λ}) ≤ ∫_R Σ_{Q∈S,Q⊂R}⟨fu⟩_Q1_Q v dx = ∫_R f (Σ_{Q∈S,Q⊂R}v_Q1_Q) u dx ≤ (∫_Rf^pu)^{1/p} 𝒯′ v(R)^{1/p′}.

Let ε = 2^{−p−1}. If v(R ∩ Ω_{2λ}) > εv(R), this gives v(R) ≤ (𝒯′/(ελ))^p∫_Rf^pu. Summing over R ∈ 𝒫_λ (note Ω_{2λ} ⊂ Ω_λ), v(Ω_{2λ}) ≤ εv(Ω_λ) + (𝒯′/(ελ))^p∫f^pu. Multiply by (2λ)^p: with X = sup_λ λ^pv(Ω_λ) we get X ≤ X/2 + C_p(𝒯′)^p∫f^pu. X is finite, since A_S(fu) is bounded and vanishes outside a finite union of cubes. ∎

## 4. Proofs of the theorems

### 4.1 From T to dyadic sparse operators

Let f be bounded with compact support and g = |f|u. Then g ∈ L¹ has compact support. Theorem (S), applied to h = fu, gives a family S of cubes and disjoint E_Q ⊂ Q, |E_Q| ≥ η_n|Q|, with |T(fu)| ≤ c_nC_T Σ_{Q∈S}⟨g⟩_Q1_Q a.e. For each Q ∈ S fix a cube Q̃ ∈ 𝒟^{(i)}, i = i(Q), as in (L). If m cubes Q ∈ S are assigned to the same P ∈ 𝒟^{(i)}, their sets E_Q are disjoint subsets of P of measure at least η_n3^{−n}|P|, so m ≤ 3^n/η_n. Let S_i ⊂ 𝒟^{(i)} be the set of all cubes P that occur. Choosing one E_Q for each P we see that S_i has Carleson constant Λ_n = 3^n/η_n. As ⟨g⟩_Q ≤ 3^n⟨g⟩_{Q̃},

  |T(fu)| ≤ C_n C_T Σ_{i=1}^{3^n} A_{S_i}(|f|u) almost everywhere (hence also v dx-almost everywhere). (4.1)

The families S_i depend on f, but Λ_n does not. S_i is an increasing union of finite families with the same Carleson constant. By monotone convergence, bounds for finite S which depend only on Λ_n pass to S_i, in the strong and in the weak form.

### 4.2 Proof of Theorem 3

If K_2 = ∞ there is nothing to prove. If K_2 = 0, then by (1.4) u(Q)v(Q) = 0 for every cube; letting Q increase to R^n we get u = 0 a.e. or v = 0 a.e., and the left side is 0. Let 0 < K_2 < ∞. Let S ⊂ 𝒟^{(i)} be finite with Carleson constant Λ_n. Proposition 1 with ρ = p′, Φ = Φ_2 ∈ (I_{p′}), w = v and σ = u/K_2 gives (3.2) with

  (𝒯′)^{p′} = C(n, p, Φ_2) K_2. (4.2)

By Proposition 2(ii), λ^pv({A_S(|f|u) > λ}) ≤ C K_2^{p/p′}∫|f|^pu dx, and p/p′ = p−1. By (4.1), {|T(fu)| > λ} is contained, up to a null set, in the union of the 3^n sets {A_{S_i}(|f|u) > λ/(3^nC_nC_T)}. This proves Theorem 3. ∎

### 4.3 Proof of Theorems 1 and 2

As before we may assume 0 < K_1, K_2 < ∞ (if K_1 = 0, again u = 0 a.e. or v = 0 a.e.). (3.2) holds with (4.2). Proposition 1 with ρ = p, Φ = Φ_1 ∈ (I_p), w = u and σ = v/K_1 — here (2.1) reads ⟨v⟩_Q‖u‖_{Φ_1,Q}^{p−1} ≤ K_1 — gives (3.1) with 𝒯^p = C(n, p, Φ_1)K_1. By Proposition 2(i), ‖A_S(|f|u)‖_{L^p(v)} ≤ C(K_1^{1/p} + K_2^{1/p′})‖f‖_{L^p(u)} for all finite S ⊂ 𝒟^{(i)} with Carleson constant Λ_n, and (4.1) gives Theorem 2. For p = 2 we have (I_p) = (I_{p′}) = (I_2), that is ∫^∞dt/Φ_i < ∞, and squaring gives Theorem 1. ∎

## 5. Checks

### 5.1 Degenerate cases

- *Zeros of the weights, infinite norms.* Cubes with u(Q) = 0 or v(Q) = 0 are removed before any division. If ‖w‖_{Φ,Q} = ∞, then (2.1) forces σ(Q) = 0 and the cube is removed.
- *Φ = 0 on [0,t_0].* Only (1.4) and sup{t : φ(t) ≤ s} < ∞ are used. Both hold.
- *Φ not doubling, φ with long plateaus and jumps.* The inverse of φ enters only through log T_k, and Σ_k2^{−(ρ−1)k}log T_k is controlled by the integral in (I_ρ) itself, by exchanging sum and integral. All dilations inside φ go in the direction allowed by monotonicity: see (2.8) and the line after it.
- *p ≠ 2.* The two testing conditions use different exponents, ρ = p for (u, Φ_1) and ρ = p′ for (v, Φ_2). They match (I_p) and (I_{p′}) exactly.

### 5.2 The hypothesis (I_{p′}) cannot be dropped, so the claims are not trivially true

Let n = 1, T = H the Hilbert transform with kernel 1/(π(x−y)), ρ = p′, Φ_2 any Young function and Φ_1 any Young function. For N ≥ 1 let Q_j = [0, 2^{−j}), v = 2^N1_{[0,2^{−N})}, β_j = ‖v‖_{Φ_2,Q_j}^{−(ρ−1)} (0 ≤ j ≤ N), and u = 2β_j − β_{j+1} on Q_j∖Q_{j+1} (j < N), u = β_N on Q_N, u = 0 elsewhere.

- With Φ_2^{−1}(s) = max{t : Φ_2(t) ≤ s} we have ‖v‖_{Φ_2,Q_j} = 2^N/Φ_2^{−1}(2^{N−j}). So β_j is nonincreasing in j, β_j ≤ u ≤ 2β_j on Q_j∖Q_{j+1}, and ⟨u⟩_{Q_j} = β_j.
- *K_1, K_2 ≤ C(p, Φ_1, Φ_2) uniformly in N.* Only intervals I with v(I) > 0 matter. If |I| ≥ 2^{−N}, take the largest j ≤ N with 2^{−j} ≥ min(1, 2|I|). Then I ∩ [0,1) ⊂ Q_j and 2^{−j} ≤ 4|I|. So u ≤ 2β_j on I, ‖v‖_{Φ_2,I} ≤ 4‖v‖_{Φ_2,Q_j} by convexity, and ⟨v⟩_I ≤ 4·2^j ≤ C‖v‖_{Φ_2,Q_j}. Both products are bounded because β_j‖v‖_{Φ_2,Q_j}^{ρ−1} = 1. If |I| < 2^{−N}, then u ≤ 2β_{N−1} on I, v ≤ 2^N, and Φ_2^{−1}(2) ≤ 2Φ_2^{−1}(1) gives the bound.
- For x ∈ Q_j∖Q_{j+1}, j < N, |Hv(x)| ≥ 1/(πx) ≥ 2^j/π. So

  ∫|Hv|^ρu dx ≥ c_ρ Σ_{j<N} 2^{jρ}2^{−j}β_j = c_ρ Σ_{i=1}^N (2^{−i}Φ_2^{−1}(2^i))^{ρ−1} ≥ c_ρ′ ∫_{t_1}^{t_{N+1}} (t/Φ_2(t))^{ρ−1} dt/t, t_i = Φ_2^{−1}(2^i),

  while ∫v dx = 1. (The last step uses t_{i+1} ≤ 2t_i and the monotonicity of t/Φ_2(t).)
- By antisymmetry of H, the bound of Theorem 1 or 2 with a constant C gives ‖Hv‖_{L^{p′}(u)} ≤ C. The weak type bound of Theorem 3 with constant C gives ∫|H(fu)|v dx ≤ p′C‖f‖_{L^p(u)} (as ∫v dx = 1), hence ‖Hv‖_{L^{p′}(u)} ≤ p′C.

So if Φ_2 ∉ (I_{p′}), then in none of the three theorems can the constant be bounded in terms of p, T, Φ_1, Φ_2, K_1, K_2 alone, whatever Φ_1 is: K_1 and K_2 stay bounded, but the best constants tend to ∞ as N → ∞. By symmetry the same holds for Φ_1 and (I_p) in Theorems 1 and 2.

### 5.3 Where the logarithm is saved

Let F be a principal cube with κ(F) ≈ 2^k and a(F) ≈ 2^{−(ρ−1)k}. Inside F there can be a chain of about k cubes on which w_Q stays comparable with w_F while σ_Q grows geometrically, until a(Q) ≈ 1. So a bound for each F *separately* loses a power of log κ(F), and one would need ∫^∞(log φ)^c φ^{−(ρ−1)}dt/t < ∞. The point is that such a chain forces a loss of w-mass: the cubes with a(Q) ≈ 2^{−(ρ−1)l} have κ(Q) ≲ 2^l, and by Lemma B most of their mass never returns to κ ≫ 2^l. This is invisible for a single F and becomes visible after summation over F for fixed l.

### 5.4 Numerical tests

The proof does not depend on them. Code in `code_blind_A/`, output in `code_blind_A/results.txt`.

- `check_lemmas.py`: random finite trees (n = 1, 2, depth up to 10), random sparse families, six Young functions (among them exp(t)−1, (t−1)_+² and a lacunary piecewise linear one), ρ ∈ {1.4, 2, 3.5}. For given w the weight σ is in most trials *extremal* (the optimum of a linear problem, computed exactly), otherwise a random admissible weight. Asserted with the explicit constants of the proof: (1.4), Lemma A, Lemma B, Lemma C, and that the classes of Section 2.5 are a partition. No violation in 720 trials.
- `long_chains.py`, Part 1: a dynamic programme over weights built from a long chain of principal cubes with the "excursions" of Section 5.3, up to 20000 generations. A lost logarithm would show up here. For all seven convergent φ (four lacunary types among them) and ρ = 1.5, 2, 3 the optimal value V stays within a bounded distance of S = Σφ^{−(ρ−1)}, while the bound for each F separately (SL) keeps growing. Example: ρ = 2, φ(4^h) = h(log h)^{1.1}, depth 100, 1000, 20000: V = 3.86, 4.14, 4.40; S = 2.23, 2.51, 2.77; SL = 15.8, 28.3, 48.2. If the forced loss of w-mass is left out of the recursion, it returns SL. (My first version had this mistake; it is kept as a control.)
- Part 2: explicit weights on squares with exact Luxemburg norms and the exact optimal σ, with many crossing cubes. The largest sum in Lemma B was 0.98 (bound: 2). For Φ = t log t (loglog t)^{1.5}, ρ = 2, the testing ratio saturates: 5.09, 5.65, 5.76, 5.79, 5.81 for N = 10, 40, 100, 160, 240.
- Part 3: the example of Section 5.2. ∫|Hv|^ρu grows with N for Φ ∉ (I_ρ) and saturates for Φ ∈ (I_ρ).

## 6. Comments on the statements

The statements are correct as they stand. Remarks:

1. *Relation to arXiv:1306.2653.* I checked the source. Its Section 1.2 states Theorem 1 with Φ_1 = Φ_2 = Φ and u, v > 0 a.e. as the one-sided bump conjecture (conditions (4), (5) and estimate (1) there, for f ∈ C_0^∞). The conclusion of its Theorem 3.1 therefore holds for every Young function Φ with ∫^∞dt/Φ < ∞. None of the extra hypotheses made there is needed: neither those on Φ_0 and ε nor the assumption that Φ is a "regular bump". Theorem 3.2 there (weak type for p = 2) is the case p = 2 of Theorem 3. The authors write (end of Section 1.2) that the conjecture for all such Φ "might be actually wrong". The proof above shows that it is true.
2. *Remark after Theorem 2.* K_2^{p−1} = sup_Q⟨u⟩_Q^{p−1}‖v‖_{Φ_2,Q}, because (p−1)(p′−1) = 1. Correct.
3. *Convexity is not needed.* Proposition 1 uses only that φ(t) = Φ(t)/t is nondecreasing and satisfies (1.1). Without convexity replace (1.4) by: if φ(t_1) ≥ 1 and λ > ‖w‖_{Φ,Q}, then w_Q|Q| ≤ t_1λ|Q| + ∫_Q wφ(w/λ)dx ≤ (t_1+1)λ|Q|.
4. *What is used about the bump.* The Orlicz norm enters the proof of Proposition 1 only through (1.4), Lemma A and Step 2 of Lemma B. Monotonicity of φ is what makes Step 2 work.
5. *Which cubes are used.* Only cubes of the 3^n lattices of Section 4.1. The constants have the form c(n, p, Φ_1, Φ_2)·C_T in Theorem 2 and c(n, p, Φ_2)·C_T^p in Theorem 3.

## 7. Literature

Consulted: the five papers named in the statements file, and the parts on separated bumps of arXiv:1112.0676 (Cruz-Uribe, Reznikov, Volberg), 1310.3507 (Lacey), 1408.0385 (Treil, Volberg), 1908.02867 (Kakaroumpas), 2008.05866 (Lerner). arXiv:2610.35949 was not opened.

- *The statements are known conjectures.* Theorem 1 is the one-sided (separated) bump conjecture of 1306.2653, Section 1.2, and Conjecture 1.2 of 1908.02867. Theorems 2 and 3 correspond to Conjectures 1 and 2 of 1112.0676 (Theorem 2 also to Conjecture 1.6 of 1310.3507) under the dictionary A(t) = Φ_2(t^p), B(t) = Φ_1(t^{p′}). There the integrability is stated as Ā ∈ B_{p′}, B̄ ∈ B_p; for doubling functions this is (I_{p′}) for Φ_2 and (I_p) for Φ_1. One difference: those conjectures allow A for which A(t^{1/p})/t is not comparable to a nondecreasing function. Such A are not covered by the claims.
- *Known partial results.* Log bumps for all p, and loglog bumps with a large exponent (1112.0676, Theorems 1.2–1.5 and Remark 4). For p = 2 the latter means Φ(t) = t log t (loglog t)^{1+δ} with δ > 1. The case p = 2 under an additional integrability of ε (1306.2653, Theorems 3.1, 3.2). All p with an additional factor ε_p(bump ratio) in the condition (1310.3507, Theorem 1.8), and variants surveyed in 2008.05866, Section 5. An entropy version for p = 2 with α² in place of α (1408.0385, (1.9)). In these results the extra factor (or the larger exponent) costs a power of the logarithm of the bump ratio. This is the loss described in Section 5.3.
- *Status.* 2008.05866, Section 6.3 (August 2020), says of the conjecture "This conjecture is still open". 2103.06821 (2021) calls the sharpest separated bump conditions "still an active area of research", and 2208.08400 (2022) cites 2008.05866 for "the optimal result to date". A search of arXiv titles and abstracts (separated bump, one-sided bump, bump conjecture, bump condition, entropy bump), restricted to submissions up to 30 September 2026, showed no later paper on the general conjecture.

**Literature verdict.** In the papers I read, Theorems 1–3 are not proved in the stated generality; already for p = 2 and Φ(t) = t log t (loglog t)^{1+δ}, 0 < δ ≤ 1, they go beyond the published results that I found. All tools used (sparse domination, testing, principal cubes) are standard. The step that I did not find in these papers is Lemma B together with the summation over levels in Section 2.5. I make no statement about the content of arXiv:2610.35949.

## 8. Files

- `blind_reconstruction_A.md` — this report.
- `code_blind_A/check_lemmas.py`, `code_blind_A/long_chains.py` — numerical tests; `code_blind_A/results.txt` — their output.
