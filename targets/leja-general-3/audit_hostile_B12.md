Curated by Paata Ivanisvili

# N162, B12 (with Lemmas 1–3 of B11), B13 and errata B9–B11: hostile audit

Texts in `n162_B1113_audit_version/`: constructor_B12.md (md5 a650c05d…), constructor_B11.md (ca866c13…), constructor_B13.md (a39d03cf…), errata_B9_B10_B11.md (84b7c028…).
Started Wednesday 30 December 2026, 14:44 PT. STATUS: COMPLETE (15:11 PT).

## 0. Verdicts

| Statement | Verdict |
|---|---|
| **B12, Theorem** (one full continuum K, one x_0, *every* Leja sequence from x_0: min_k\|w_n′(x_k)\| ≤ exp(−c(log n)^{5/4}(log log n)^{−1/2})‖w_n‖ infinitely often) | **VALID WITH FIXES** (statement unchanged; fixes 1 and 2 of Section 2) |
| B12, formulas (1.1), (1.2), (2.3), *upper* bounds for 1 < \|z\| ≤ R_out | false as written; true after fix 1 (one definition), all uses checked |
| B12, Propositions 5′, 6′, Lemma A | VALID after fixes 1, 2 |
| B11, Lemma 1 (logarithmic sinks) | VALID |
| B11, Lemma 2 (V^+ ≥ 0) | VALID |
| B11, Lemma 3 (number of unvisited tips) | VALID WITH FIXES (citation of B9, Lemma 11 outside its range; fix 2, complete text) |
| **B13, Theorem** (bounded turning C_b ≤ A²/c, every Leja sequence from x_0 ≤ n^{−A} infinitely often) | **VALID** |
| Errata E1–E5 | correct; two items to be added (= fixes 1, 2) |

No fatal error. All verdicts are relative to B9 and B10 (audited by me before, VALID), including the inequality (F2) of B10, which I certified with ball arithmetic. Both fixes are local, need no new idea and change no constant in the theorems.

## 1. Table: step, what I checked, result

First pass by hand, line by line. B9 and B10 were audited by me before (same md5).

**B11, Lemmas 1–3 (and Corollary 4, which is Lemma A of B12)**

| Step | What I checked | Result |
|---|---|---|
| Lemma 1, Step 1 | s/(4δ_*) ≥ Θ^{13/16}/4 ≥ Θ^{1/2}; component R leaves B(z,8s) by the maximum principle; E Y(W_T) ≤ Y(z)+E_0; 2p_1−4ε_1 ≥ p_1 | ok |
| Lemma 1, Step 2 | Doob: (¼p_1ε_1)/(½ε_1) = p_1/2 | ok |
| Lemma 1, Step 3 | 2t_j+8s ≤ 18t_j; both cases of s; t_J ≥ ηΘ^{−1/16} ≫ ηΘ^{−1/8}; product over ~J/a_0 stages gives Θ^{−2c_1} | ok; only B(ζ,34η) is used |
| Ψ_1, μ_Ψ | density p²/(2πq_0\|z\|²), mass p/2−2p/q_0 on \|z\| = r_0, D_∞ = p(M+½)−2p/q_0 ≥ pM+p/3 as q_0 ≥ 12; slope at r_0 positive | ok |
| Lemma 2 | formula for E_zΨ_1(W_{T_h}); sign of (D_∞−#𝒱)𝔤_h; clock: E ≤ π²−θ² for a full slit, bounded for [−3,0]; regularised value ≥ 0 | ok, D_3 = D_2+C_ap²+C_a |
| Lemma 3 | chain in log φ, (2.4) | ok |
| Lemma 3, number of tips | uses Lemma 11 of B9 at the scale e = N^{−ε′/32}, but that lemma is stated for e ≥ 1/M | citation gap, repair in Section 2 |
| Corollary 4 / Lemma A | Koebe: ¼·Re Z·\|dz/dZ\| ≤ dist ≤ 2·Re Z·\|dz/dZ\|; Θ ≥ c_am in (i) and (ii); value log(δ_*/δ_l) ≥ log 2 | ok |

**B12**

| Step | What I checked | Result |
|---|---|---|
| 1.1 (a)–(d) | sums 2p²/P_0, π²p²/(3q_0); \|x−μ\| ≲ p·log p·X^{−μ}; (q_0/2)(Im L)² ≤ π²p²/(2q_0) | ok |
| (1.1), (1.2), (2.3), upper bounds | for 1 < \|z\| ≤ R_out a term q_0k^+(μ(z)−M) is missing | FALSE as written there; repair in Section 2, conclusion unchanged |
| 1.2–1.4 | C_{**} ≲ p², log(1/ρ_0) ≲ p², log(1/γ_0) ≲ P_0M/√p+p² ≲ 𝔓, N^{−ε′/4} ≤ γ_0, log N ≤ M/16 | ok |
| Step 1, Case II; Steps 2–4; (3.1) | number of steps absolute; K_1 chosen afterwards; p³ against 𝔓: oscillation C log²p/p | ok |
| Step 1, Case I | uses the false upper bound if \|z_0\| > 1 | ok after repair |
| Prop. 6′, Theorem | 2M−M/20−4K_1𝔓−p−4 ≥ M; M ≥ c𝓛^{5/4}(log 𝓛)^{−1/2}; stages as in B10 | ok |

**B13**

| Step | What I checked | Result |
|---|---|---|
| 1.1 (i)–(v) | near 𝒪: \|z\| ≥ 2, \|arg z\| ≥ π/3, so H is analytic and no site is near; interior of 𝒪 ⊂ {g_0 = 0} ⊂ K^a; bisector direction in a sector with angle θ ≥ π/2: the distance grows with speed ≥ sin(π/4) > 0.7; points with u = 0 are never interior points (maximum principle for w_t) | ok |
| Lemma 1 | V^+−Σ𝔤_*(·,c′) is subharmonic and bounded above in D_* (log-poles at c′ cancelled, −∞ at the tips); 𝔤_*(z,c′) ≤ log(4R_out/\|z−c′\|); Jensen in B(ζ,128η); \|z−c′\| ≥ (½−0.128)\|ζ\| ≥ \|ζ\|/3 | ok |
| Lemma 2 | as Lemma A; η ≥ δ_* ≥ N^{−2} | ok |
| Prop. 3 | order C, then G_*, then M_0; \|c′\| ≤ R_σ/8; (2.1) for the new state; ratio of loss and log n → c√p | ok |
| Lemma 4 | complementary angles ≥ π/2, so different sectors of the set are separated; exponents θ/π−1 ∈ [−½,1]; iteration t → t/2 | ok |
| Lemma 5 (iii) | r ≥ 8/ε: C_G(r+4)+4 ≤ ((1+ε)C_G+ε)r; r < 8/ε: \|b+3\| < 24/ε, Lemma 4(1) for G; (α), (β), (γ); (1+ε)((1+ε)C_G+ε)+ε ≤ (1+3ε)C_G+3ε | ok |
| Theorem | C_{j+1}+1 ≤ max((1+ε_j)(C_j+1), C_ap+1); limits of the E_j; hull adds ≤ 2 | ok |

**Errata:** E1, E2 (with the addition), E3, E4, E5 are correct (details in Section 2, last item).

## 2. Issues (fatal / to be fixed / cosmetic) with the exact text of every fix

**Fatal: none.**

**To be fixed 1 (B12, formulas (1.1), (1.2), (2.3): the upper bounds are false for 1 < |z| ≤ R_out).** B12 uses the index k(z) = λ(z)−λ of B9, B10, where λ(z) = min(M, μ(z)) is truncated, and claims upper bounds with an *absolute* coefficient of k^+. For |z| > 1 the function Ψ−Π−y grows further; since f is quadratic,
 f(μ−λ) = f(M−λ)+q_0(M−λ+½)(μ−M)+(q_0/2)(μ−M)²,
so the term q_0(M−λ+½)(μ(z)−M) ≈ p·k^+·log|z| is missing. For λ = 0 it is ≈ pM·log|z| ≈ p^{3/2}𝔓·log|z|, much larger than 𝔓+k^+ ≤ 2√p·𝔓. (Own computation, Section 5: at |z| = 3 in the state (0,∅) the deviation is 1.05p·k^+ to 1.10p·k^+ for p = 32, …, 512; predicted: p·log 3 = 1.099p.) The lower bounds are true. In B9, B11, B13 nothing is wrong, because there the coefficient of k^+ may depend on p and 𝒪.
 *Exact text (insert in B12 at the end of "Notation" in Section 0, and delete "k(z) = λ(z)−λ" in Section 2):*
> In this text k(z) := μ(z)−λ with μ(z) := log(ϱ(z)/r_0)/log X, *without truncation at M*. The truncated index min(M,μ(z)) of [B9] is used only in statements about the index of tips; the conditions k ≥ ¼, k ≥ ½, k ≥ 0 mean the same for both, since λ ≤ M−1. With this k, (1.1) and (1.2) hold for all z ∈ V, because Σ_{λ″<λ}(μ−λ″) = (μ²+μ)/2−((μ−λ)²+(μ−λ))/2 for all μ ≥ λ. For Ψ_1 and 1 ≤ |z| ≤ R_out we have Ψ_1(z) = g(μ)−(q_0/2)(μ−M)², and 0 ≤ (q_0/2)(μ−M)² ≤ (P_0/2)(log R_out/log X)² ≤ C(𝒪)p² ≤ 𝔓 for p ≥ p_0(𝒪); so (2.3) holds too.

 *Check of all uses (nothing else has to be changed):* Step 1, Case I: on |z| = 3|z_0|/2 now k = k_0+κ_1 exactly, so h(z_0) ≤ f(k_0+κ_1)−f(k_0)+C_a(𝔓+k_0) ≤ C_a(pk_0+𝔓), also for |z_0| > 1. Case II (b): k = k_0 on |z| = |z_0|. Case II (c): |ζ| < |z_0|, so 0 ≤ k(ζ) ≤ k_0. Step 2: k ≤ k_0+3·log p/log X on ∂B^*. Step 3: the same with R′. Step 4 uses (2.5) of [B10] (lower bounds) and the value ℓ(c_*), Proposition 6′ values at c_* and near 0; no upper bound for |z| > 1 occurs there. (Without the new definition the proof also survives: in Case I one gets f(k_0) ≤ C(𝒪)(pk_0+𝔓), hence k_0 ≲ p·log p for p ≥ p_0(𝒪), and in Case II (c) and Step 2 the missing term is ≤ C(𝒪)p²·log p ≤ 𝔓. But then the displayed formulas are false.)

**To be fixed 2 (B11, Lemma 3, second statement; it enters B12 through Lemma A).** For the number of unvisited tips the proof uses Lemma 11 of B9 at the scale r_c = N^{−ε′/32}ϱ. That lemma is stated (and proved) only for M^{−1} ≤ e ≤ e_1, with a tube 𝒯 of relative width M^{−8} and the bound h ≤ e^{M²}. So the citation does not cover the use. The lemma could be adapted, but Lemma 1 of B13 gives a complete and shorter proof. *Exact text (replace, in the proof of Lemma 3 of B11, everything from "Let x ∈ σ, r_c := N^{−ε′/32}ϱ(x)" to the end; in the statement replace "for all ζ, η with |ζ| ≤ R_out, η ≤ |ζ|/1000" by "if |ζ| ≤ R_out, N^{−2} ≤ η ≤ |ζ|/1000, ζ ∉ ⋃_{l∈σ}D_l(1) and B(ζ,|ζ|/2) contains no point c′"):*
> Let D_* := {Ng_0 < (1+c_a)m} (g_0 := 0 on K_0), a bounded simply connected domain which contains K_h by (2.4) of [B10], and let 𝔤_* be its Green function. (2.4) holds also for |z| ≤ 2R_out, with the same proof. By Lemma 2(b) the function V^+−Σ_{c∈𝒱}𝔤_*(·,c′) is subharmonic in D_* and bounded above, and its boundary values are those of V^+, ≤ N^{C_aε′}. So V^+ ≤ N^{C_aε′}+Σ_{c∈𝒱}𝔤_*(·,c′) in D_*; and 𝔤_*(z,c′) ≤ log(4R_out/|z−c′|). Hence V^+(z) ≤ N^{C_aε′}+Σ_{c∈𝒱}log(4R_out/|z−c′|) for |z| ≤ 2R_out. By Lemma 2(a) V^+(ζ) ≥ 0. The disc B(ζ,128η) contains no c′, so by Jensen's formula log2·#(σ∩B(ζ,64η)) is at most the mean of V^+ over |z−ζ| = 128η. On this circle |z−c′| ≥ |ζ|/3 ≥ N^{−2} and #𝒱 ≤ pM, so the mean is ≤ N^{C_aε′}+pM(log(4R_out)+2·log N) ≤ 2N^{C_aε′}. ∎

 *The new hypotheses hold in Lemma A of B12:* there are no c′ in B(ζ,|ζ|/2) by assumption. (i) ζ = z_0 has 𝓏-distance > m/1000 from all unvisited tips, so ζ ∉ ⋃D_l(1); and η ≥ c_am|dz/d𝓏|(z_0) ≥ c_am²N^{−2} ≥ N^{−2} [|dz/d𝓏| ≥ c_am/N² by the proof of Lemma 8(e) of B9]. (ii) η ≥ |ζ|/4000, while D_l(1) ⊂ B(x_{(l)},2δ_l) with 2δ_l ≤ 16|x_{(l)}|/m, so ζ ∉ ⋃D_l(1); and |x_{(l)}| ≥ dist(x_{(l)},K_0) ≥ c_amδ_l ≥ c_amN^{−2} for the nearest unvisited tip gives η ≥ N^{−2}. For B12, B13 it is simplest to cite Lemma 1 of B13 directly; for B12 its constants C are ≤ C_ap² (potential of μ_Ψ), which is harmless since log N ≥ K_1𝔓.

**Cosmetic.**
1. *B12, Step 1, Case II (a).* The circle |w| = |z_0| is covered by ≈ 2π·4000 ≈ 25 000 steps, each with a Harnack constant. So K_1 ≥ C_a^{25 000}: absolute, as claimed, but the constant c of the theorem, c ≈ K_1^{−5/4}, is astronomically small. One sentence should say this.
2. *B12, Case II (a), and B13, the same place.* Say why |dz/d𝓏|(z_0) makes sense: by the maximum principle for w_t all points of K_h with u = 0 lie in ∂K^a∪⋃𝒵_l, so −a ≤ Re 𝓏(z_0) ≤ 0; and the 𝓏-disc of radius m/10 about z_0 does not meet K_0 ∋ 0, because |q| ≤ e^{−m/5} on K_0.
3. *B13, Section 0, citation "Näkki and Väisälä — from memory".* For continua the statement is Theorem 5.9 of M. Ghamsari, R. Näkki, J. Väisälä, John disks and extension of maps, Monatsh. Math. 117 (1994): a non-degenerate continuum is of bounded turning if and only if each component of its complement is a John disk, quantitatively. The basic case of simply connected domains is Theorem 4.5 of R. Näkki, J. Väisälä, John disks, Expo. Math. 9 (1991), 3–43. (Checked in the survey part of J. Väisälä, Math. Scand. 80 (1997), 249–288, Remark 3.12.)
4. *B13, Lemma 4 (1).* The set may have a cusp at b_0 (complementary angle 2π, two boundary arcs with a common tangent). This is the case "ray" of the proof; it does not occur in the construction. One word would help.
5. *B12, header, "A numerical test".* The numbers are confirmed (Section 5). But the test covers |z| ≤ 1 only, where (1.1) is true, and it divides by 1+k^+/p, a factor that is not in (1.1) and would hide a term p·k^+. Both should be said. (My test without this division confirms (1.1) for |z| ≤ 1.)

**Errata E1–E5, details.** E1: correct; (1+s_1)r_λ < X^{−1/2}R_σ follows from (3.1) of B10, R_σ > X^{3/4}r_λ. E2: correct and needed. E3: correct; my report on B9 has the same remark, and I missed the same slip in B10, Lemma 4, Case D; the repair (B(z_0,8r−1)) is right, since every D_l(1) of an unvisited tip has its centre at a 𝓏-distance ≥ 8r from z_0, and the chain to ±2r stays in {|x| > r}∪B(z_0,8r−1). E4: correct (heuristic). E5: correct; in Step 1 of Lemma 1 only B(z,8s) ⊂ B(ζ,18η+16η) is used, in Steps 2, 3 only B(ζ,18η) and discs B(w,8s). *To be added:* E6 := "To be fixed 1", E7 := "To be fixed 2".

## 3. The points that decide the validity, own derivations

**3.1 The two prices, with explicit constants.** *(a) Corridor.* In the coordinate log z the labyrinth is the strip |θ| < π with slits at the distance h = log X ≤ P_0/p, open for |θ| < α = 2p^{−1/2}. It contains the straight channel |θ| < α. By domain monotonicity of harmonic measure the value of a positive harmonic function at the inner end of the corridor is at least c_a·exp(−πMh/(2α)) times its value at the outer end. So the price of a layer is
 κ(p) ≤ πh/(2α) ≤ (π/4)·P_0/√p.
The numerical values of κ(p) confirm this; they indicate κ√p/P_0 → π/4 (Section 5). *(b) Rings.* From the corridor to the far end of a ring (width h, length π): at least the factor p^{−C_a}exp(−π²/h), i.e. a loss ≲ p in the exponent. *(c) Walls.* All complementary angles are ≥ π/2, so g_0 decreases at most like dist² towards the walls: ≤ 2·log(16/ρ_0)+C_a ≲ p². Together
 log(1/γ_0) ≤ (π/4)P_0M/√p+C_ap² for p ≥ p_0(𝒪).
This is 1.3 of B12, by a different route than the chain of discs. With M = √p·𝔓 the condition N^{−ε′/4} ≤ γ_0 becomes K_1𝔓 ≥ (4/ε′)((π/4)P_0+1)𝔓: satisfied for large absolute K_1.

**3.2 Error budget (gain against all losses).** Errors do *not* accumulate over the N+pM−1 steps. At every time v is exactly the potential of the unvisited tips plus the constant y_t; no approximate recursion is used. The only quantity that adds up is the displacement of the ≤ pM second nodes (the function τ).

| Quantity | Size | Relative to M = √p·𝔓 |
|---|---|---|
| gain: 2 per layer | 2M | 2 |
| drift τ of all second nodes | ≤ C_ap^{C_a}s_1(1+M) ≤ (1+M)/20; in fact s_1 = e^{−C_ap²} | 1/20 (really e^{−cp²}) |
| spacing of the tips at 0: 2·log N | ≤ 4K_1𝔓 | 4K_1/√p |
| last layer: \|y+2λ\| ≤ p+1, constants | p+4 | ≤ p^{−3/2} |
| ripple of v over the active layer (decides the order of the visits) | ≤ C_a𝔓p^{−3} = C_a(log p)²/p | must be ≤ 1/10 absolutely: ok for p ≥ p_0 |

So the net loss is ≥ (1.95−4K_1/√p)M−p−4 ≥ M for √p ≥ 4.5K_1. No power of log n is hidden: all other constants (≤ C_a𝔓, and e^{C_ap²}) enter only through the choice of N, i.e. through K_1.

**3.3 Why the choice of K_1 is not circular.** In Step 1, Case II (a), put A_0 := 2D_3 and A_{j+1} := C_a(A_j+p²). By induction V^+ ≤ A_j in the j-th disc: if there were an unvisited tip at a distance ≤ |z_0|/1000 from its centre, Lemma A would give (c_1/2)·log N−C_ap² ≤ A_j. The numbers A_0, …, A_J (J = 25 133 steps for the whole circle) are ≤ C_a^J𝔓 and are defined without N. So K_1 > (2/c_1)(C_a^J+C_a) is sufficient, and K_1 is chosen after them. The later uses (II (c), Step 2) need only constants computed from A_J and from k_0 ≲ p·log p, which also do not contain K_1: k_0 comes from (3.2), (2.3) and Harnack's inequality.

**3.4 Why p³ and (log p)²; the exponent.** At k = 3·log p/log X we have f(k) ≈ (9/(2P_0))(p·log p)², so Step 2 works with constants of size p²(log p)² = 𝔓. The landscape itself has the same size: at the end points r_0e^{±iα} of A_0, where |1−z/r_0| ≈ 2p^{−1/2}, one computes Ψ−C_2 ≈ p²(log²(p/4)−π²)/(8P_0) (Section 5). So 𝔓 in 1.1(d) is sharp and cannot be replaced by p². Hence log n ≍ 𝔓, loss ≍ √p·𝔓, which is (log n)^{5/4}(log log n)^{−1/2} up to absolute factors. I agree with the heuristic Remark 1 of the text: with this construction nothing better than 5/4 can be expected.

**3.5 The sinks lemma (B11, Lemma 1).** I checked all three steps, in particular: in Step 3 the first alternative needs Y(w)+E_0 ≤ ε_1·log Θ, which holds because Y(w) ≤ ½ε_1·log Θ and E_0 ≤ ¼p_1ε_1·log Θ [Y(ζ) ≥ 0]; in the second alternative the probability is exactly ≥ (1/16)/(1/8) = ½, and x′ ≠ x because |w−x| ≥ 2ηΘ^{−1/16} > ηΘ^{−3/16}. *Is the hypothesis #σ ≤ Θ^{c_1} really needed?* Yes. Take ζ = 0, η = 1, the n-th roots of unity as sinks and Y := log|z^n−1|+log(Θ/n)+n/Θ, n ≤ Θ/10. The regularised values at the sinks are ≥ 0, Y ≥ 0 outside the discs of radius 1/Θ, and Y(0) = log Θ−log n+n/Θ. So the lemma is false for n > Θ^{1−c_1} (up to a constant factor), and the bound for the number of unvisited tips ("To be fixed 2") is an essential part of the proof, not decoration.

**3.6 Passing to the limit set.** The statement for the stage j, "every Leja sequence of G_j from x_0^{(j)} has the loss at the time n_j", is a statement about the first n_j+1 points only. It is stable under all perturbations ≤ 2η_{j+1} of the compact set and of the first point: otherwise a limit of counterexamples would be a Leja sequence of G_j without the loss [the maxima converge, and they are positive because G_j is infinite; every limit of maximum points is a maximum point, so ties do no harm]. η_{j+1} is chosen after n_j, all later sets stay in this neighbourhood, and the stage j+1 starts again from t = 0: the points of the old set are ordinary tips of the new set. So nothing about the order of visits on the old scale is used on the new one, and nothing can be destroyed.

## 4. The attack points of the task

1. *All Leja sequences from x_0, ties.* ✓. In the induction z_0 = x_t is an arbitrary maximum point. It is shown that it is an unvisited tip, or lies in B(c,s_1|c|) for a site c ∈ Λ_λ∖S; no choice among several maximum points is made, and no order of the visits is assumed. The number n = N+pM−1 is the same for all sequences. All statements hold for arbitrary c′ ∈ B(c,s_1|c|) on ∂K^a or on a tooth. Points already visited have w_t = 0 and cannot be maximum points.
2. *Gadgets at different scales.* ✓. (i) Inside one stage: (3.1), R_σ ≥ p²r_λ, is reproduced with a reserve (p³X^{−1} ≥ p²). While the layer λ is filled, tips on outer layers and on the old set 𝒪 may still be unvisited; their effect on the active layer is the ripple C_a(log p)²/p. (ii) Between stages: see 3.6. The old set enters only through C(𝒪), which p ≥ p_0(𝒪) absorbs; ϱ is chosen before p, and M/4 ≥ log(1/ϱ).
3. *Connected and full limit set.* ✓. Limits of continua in the Hausdorff metric are continua. The hull has a connected complement; a non-constant polynomial attains its maximum over the hull only on its boundary, which lies in the limit set. So the Leja sequences from x_0 and all norms are the same. (For B13: the hull adds at most 2 to the turning constant.)
4. *Size of the errors over all steps.* ✓, see 3.2. The upper bounds (1.1), (1.2), (2.3) were false for |z| > 1 (To be fixed 1); after the repair all constants are ≲ 𝔓.
5. *Numerical claims.* B12 and B13 use no numerical claim in the proof. The test in the header of B12 is confirmed by an own program, and (1.1) for |z| ≤ 1 also by a sharper test (Section 5). The computer-assisted inequality (F2) of B10 was certified by me with ball arithmetic in the audit of B10. "Between 0.55 and 6" in the header of B11 is consistent with 1−log 60/log 10⁴ = 0.555 for 60 equally spaced sinks.
6. *The author's own list.* B12: (i)–(vi) ✓ [(i) after repair 1; (iv): in the state (0,∅) with ζ near 0, μ_Ψ has no mass in |z| < r_0, and 0 ∈ K_0 gives δ_l ≤ 8|x_{(l)}|/m, so Θ ≥ c_am in both cases]. B13: (i)–(vi) ✓. For (vi) the true size of the turning constant is ≈ 2p/P_0 (two points at the same angle on neighbouring arcs near the corridor), so C_b ≍ p and the relation A ≍ C_b^{1/2} cannot be improved by a better estimate of T, only by another construction.
7. *Consistency.* 5/4 < 2, the upper bound of B8. B13: p is fixed over all stages, and M ≈ √p·log n_j up to constants; so the example itself shows only polynomial growth, and there is no contradiction with possible positive theorems with constants that depend on the set. B12 contains Theorem 2 of B10.

## 5. Numerical tests

Own programs and outputs in `code_n162_B12_hostile/`. Everything here is evidence, not proof.

- *Landscape constants of B12, header test repeated* (`scaling.py`; P_0 = 24, p = 32, 64, 128, 256, 512, M = 3p, states (λ,∅), points of the skeleton with |z| ≤ 1, exact formula for |P_λ|, deviation divided by 1+k^+/p as in the header): the deviation lies between −0.222p² and 0.074p²; (D_max−D_min)/p² = 0.249, 0.233, 0.227, 0.250, 0.284. This confirms the header (−0.23 … 0.08; 0.21 … 0.28).
- *The inequality (1.1) itself* (`scaling_raw.py`). The division by 1+k^+/p would hide a term of size p·k^+. So I repeated the test without it, with growing M, and also for partially filled layers (S random half; S all sites but one). Table: extreme values of (Ψ−C_2−Π−y−f(k^+)−2k^−)/(p²+k^+).

| p | M | \|z\| ≤ 1 | 1 < \|z\| ≤ 3, truncated index (text): max | 1 < \|z\| ≤ 3, not truncated (repair): max |
|---|---|---|---|---|
| 32 | 96 | [−1.84, 0.03] | 2.9 | 0.00 |
| 32 | 1536 | [−11.7, 0.03] | 19.9 | 0.00 |
| 64 | 192 | [−1.18, 0.02] | 3.1 | 0.00 |
| 64 | 3072 | [−9.57, 0.02] | 29.3 | 0.00 |
| 128 | 384 | [−0.74, 0.02] | 3.2 | 0.00 |
| 128 | 6144 | [−6.64, 0.02] | 37.8 | 0.00 |

 For |z| ≤ 1 (1.1) is confirmed: the negative values come from the term q_0k^+ of u_S and from −2k^+; by 1.1 (c) this coefficient of k^+ is at most P_0+2 for all p, M, so it is absolute, as the text says. For |z| > 1 with the truncated index the ratio grows with M (limit p·log 3 for M → ∞): the upper bound is false. (At |z| = 3 in the state (0,∅), M = 3p, the deviation is 1.05p·k^+, 1.08p·k^+, 1.09p·k^+, 1.10p·k^+, 1.10p·k^+ for p = 32, …, 512; `scaling.py`.) With the untruncated index it holds.
- *Are the header numbers bounded in p?* No (`small_checks.py`). For p ≥ 256 the maximum of the deviation is attained at the end points of A_0; there (Ψ−C_2)/p² = 0.041, 0.074, 0.153, 0.252, 0.512 for p = 256, 512, 2048, 8192, 131072, in agreement with (log²(p/4)−π²)/(8P_0). So the test for p ≤ 512 must not be read as "O(p²)"; the claim ≲ 𝔓 of the text is right.
- *Price of a layer* (`corridor_rate.py`: Bloch eigenvalue problem for one period of the labyrinth in the coordinate log z, variational, relative error ≈ 10^{−4}):

| p | 32 | 128 | 512 | 2048 | 8192 | 131072 |
|---|---|---|---|---|---|---|
| κ(p)·√p/P_0 | 0.434 | 0.593 | 0.689 | 0.738 | 0.762 | 0.780 |

 The values increase towards π/4 = 0.785 and stay below it, as derived in 3.1.
- *Sinks lemma* (`sinks_lp.py`: linear programme for the boundary measure, 360 boundary points, disc of radius 64η; random search over the positions of n = 1, …, 40 sinks, Θ = 10⁴, 10⁸, 10^{16}). Smallest Y(ζ)/log Θ found by the random search: 0.825, 0.922, 0.957. Equally spaced sinks are worse and give exactly 1−log n/log Θ: 0.599 (n = 40), 0.456 (n = 150) for Θ = 10⁴; 0.800, 0.728 for Θ = 10⁸. No configuration below 1−log n/log Θ was found. *Limit of the test:* the random search is weak (it did not find the ring).
- *Small analogue for B13 and for the influence of the old set* (`lab_setup_B13.py`, `lab_run.cpp`, `dsum.cpp`, `check_levels.py`, `corridor.py`): 𝒪 := closed disc with its interior, spine, M = 2 arcs with p = 8 sites, X = 4, α = 1, wells of depth 4.8 and 5.4, prescribed drop 1 per layer, N = 92 041. The zeros of w lie on ∂K_0 at the quantiles of a computed charge; so this is the skeleton itself, not the thin set with teeth, and the rule is that of B9 with τ = e^{−5}. First visits at random, and first visits at the lowest admissible value: in both runs the 16 second visits come layer by layer, at distances ≤ 0.005|c| from the sites, the loss at c′ is ≤ 0.02, no violation of the rule, and at the end all zeros on the disc and on the skeleton are visited. While no zero is unvisited, the level is y(λ,S)−0.68, −0.55, −0.56 (the prediction is −log 2 = −0.69, up to the rounding error 0.1 to 0.5 of this small model). So the drop per layer is there also when the old set has interior. The stronger claim of the propositions (all zeros with index ≤ λ+7/4 are visited before a second visit in the layer λ) holds at 9 of the 16 second visits only; at the others the lowest unvisited index is between λ+1 and λ+7/4. This is no contradiction: the claim needs log N ≥ K_1𝔓, here log N = 11.4. *Limit of the test:* log N = 11.4 is far too small to see the loss itself (|w_n′(x_k)| is still larger than ‖w_n‖), and M = 2 says nothing about asymptotics.
- *Not simulated:* the true sets of B12 (p must be ≥ (4.5K_1)², hopeless), exact Leja sequences with teeth in the labyrinth (thin comb with teeth: see my audit of B10).

## 6. Does it answer the question; novelty and credit

(1) *The question.* The question was whether the Lebesgue constants of Leja sequences grow polynomially for connected (more generally uniformly perfect) plane sets. B10 gave the answer no; B12 makes it quantitative for genuine Leja sequences: there is one full continuum K and one point x_0 such that *every* Leja sequence from x_0 has Λ_n ≥ exp(c(log n)^{5/4}(log log n)^{−1/2})/diam K for infinitely many n. Together with B8 the largest possible growth for continua lies between this and exp(C(log n)²(log log n)^7). B13 shows that for continua of bounded turning (John complements) a polynomial bound, if true, cannot have an exponent independent of the John constant: it is at least of the order C_b^{1/2}. *Open:* the gap between the exponents 5/4 and 2; other first points x_0 of the same set (nothing is claimed); whether each single quasidisc or each single continuum with a John complement has polynomial growth (B13 is consistent with yes).

(2) *Novelty and credit.* Three short web searches today (superpolynomial growth of Lebesgue constants, Leja sequences, continua; John domains and quasidiscs; bounded turning). Nothing comparable was found. Relevant and to be cited: V. Andrievskii, F. Nazarov, arXiv:2111.04607 (polynomial bounds on the real line; they state that their key lemma fails for complex points); R. Taylor, V. Totik, IMA J. Numer. Anal. 30 (2010), and V. Totik, J. Approx. Theory (2023) (subexponential growth); C. Pouchol, arXiv:2607.01836 (lower bound of order √n for all K with bounded Widom factors, better exponents on the real line). New as far as I can tell. Inside the project: labyrinth and wave from A2 and B9, teeth and local lemma from B10; new here are the sinks lemma, the use of the unvisited tips as the only obstacles, the bound for the number of unvisited tips by the maximum principle in D_* (B13), and the choice of M and N.

## 7. Not checked, log

*Not checked:* Sections 3 and 4 of B11 (replaced by B12, as the task says); the proofs of B9 and B10 again (audited by me before; I reread only B9, Sections 2, 3, Lemma 11, and B10, Sections 2–5, as far as they are used); numerical values of the absolute constants C_a, c_1, ε′, K_1. The blind reports and other reports on this target were not opened.

*Log (Pacific time, 30 December 2026):* 14:44 start, skeleton of this report; 14:44–14:53 first pass B11 (Lemmas 1–3), B12, B13, errata by hand; 14:54 scaling test and linear programme; 14:55–14:58 small analogue with a disc; 14:59–15:03 second reading of B12, B11 Sections 1, 2, B13, errata, and of B10 Sections 2, 3; 15:03 price of a layer; 15:04 literature; 15:05–15:08 Sections 2–6; 15:10 test of (1.1) without the factor 1+k^+/p; 15:11 proofread, this version.
