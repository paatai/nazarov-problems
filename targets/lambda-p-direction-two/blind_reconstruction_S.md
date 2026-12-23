Curated by Paata Ivanisvili

# Blind reconstruction S, level 1: one Λ for all q > 4 (target `lambda-p-direction-two`, problem N127)

Monday 21 December 2026. Started 17:23 PT. Level 1 first version 17:42 PT. Level 2 requested 17:49 PT; first level-2 version 17:53 PT, final version 17:57 PT.

**Which level gave which verdict.**
* **Level 1** (statements only), §§1–7: S1 **NOT RECONSTRUCTED**; the missing step is (U) (§3). This verdict stands.
* **Level 2** (in addition, the statement of Lemma F, no proof), §8: Lemma F (ii), (iii) and the consequence for q > 4 are proved here. Lemma F (i) is imported from a published theorem (Demeter–Jung–Ryou, Theorem 5.2(b) with Remark 5.10), whose statement I read; its proof was not re-checked. Given Lemma F, S1 (a), (b), (c) are **VALID** with complete proofs. Without (B1), (b) gets a new proof.
Read: the rules file, `blind_statements_S.md`, `targets/ROLES.md`, the sheet `problems/N127-*/problem.tex`, and `constructor_A.md`
(md5 e1aec1e07ada287697f533c7310b0286; its statements are used as allowed). Nothing else in the target folder and no git history was opened.
References "A§5.3", "A-Lemma 7" etc. mean the sections and lemmas of `constructor_A.md`.

## Verdict

| claim | verdict | what is established here |
|---|---|---|
| **S1** | **NOT RECONSTRUCTED** | An explicit candidate Λ* satisfies (b) and (c) [proved, §2–3]. For Λ*, (a) follows from one missing lemma (U) about its finite blocks: a power small-ball estimate that does not degenerate as the alphabet size n → ∞ [conditional, §3]. The weaker lemma (U′), sup_j K_p(E_j) < ∞ for every p > 2, already gives K_p(Λ*) < ∞ for every p > 2 [conditional, §3]. The method of A-Theorem 2 cannot give (U): its bound is trivial at every level ε ≥ e^{−(n−1)}, and its one-variable step is sharp there (§4). |
| **S2** | not found in print | searches in §6. As S1 is not established here, S2 has no consequence for the sheet yet. |

(b) and (c) alone are classical (Rudin's Theorem 4.8 gives a set with R = 1 that is not Λ(q) for any q > 4). So the whole content of S1 is (a), and the difficulty is in (a).

## 1. Where A-Theorem 1 depends on q

A-Theorem 1 uses finite sets F_r ⊂ {0,…,n−1}^r with n = n(q) and κ = 1/4 − 1/q. As q → 4, n(q) → ∞ (n^{κ/2} ≥ 2^{5/2} is required) and κ → 0.
Uniform log-integrability comes from A-Theorem 2, P(|f| ≤ ε) ≤ 8λ_4(F)⁴ε^γ with γ = κ/(4(n−1)log 3). So γ → 0 along any sequence of blocks that covers all q > 4.
If one Λ contains blocks with parameters (n_j, κ_j) and γ_j → 0, the available bound for f supported on block j alone is 16ε^{γ_j}, and
sup_j ∫₀^∞ su^{s−1}·min(1,16e^{−γ_j u})du = ∞ for every s > 0. So the sets of A-Theorem 1 cannot simply be put together.

§2 removes the dependence on κ. The dependence on n remains, and it is the missing step.

## 2. Finite sets with fixed κ = 1/8 [proved]

**Lemma A.** Let n ≥ 17 be prime, l ≥ 1, r = 2l, and 𝔽 = 𝔽_{n^l}. Fix a basis of 𝔽 over ℤ/nℤ and identify 𝔽 with {0,…,n−1}^l through the coordinates. Let S = {(x, x²) : x ∈ 𝔽} ⊂ {0,…,n−1}^{2l}.
There is F ⊂ S such that
(i) m₁+m₂ = m₃+m₄ with m_i ∈ F implies {m₁,m₂} = {m₃,m₄}; so λ_4(F)⁴ ≤ 2;
(ii) distinct points of F have Hamming distance ≥ r/8;
(iii) |F| ≥ n^l/2, and λ_q(F) ≥ 2^{−1/2}(n^{1/2−2/q}/4)^l for every q > 2.

*Proof.* (i) holds for S, hence for every subset (A-Lemma 5(i); for the L⁴ bound see A§4).
For v ∈ 𝔽 let wt(v) be the number of nonzero coordinates. The Hamming distance of (x,x²) and (y,y²) is wt(x−y)+wt(x²−y²).
Put d = x−y and s = x+y. Then x²−y² = ds, and (x,y) ↦ (d,s) is a bijection of 𝔽² because n is odd.
Let V = #{v ∈ 𝔽 : wt(v) < l/4}. If the pair (x,y), x ≠ y, has distance < r/8 = l/4, then d ≠ 0, wt(d) < l/4 and wt(ds) < l/4.
For fixed d ≠ 0, s ↦ ds is a bijection of 𝔽. So there are at most V² such ordered pairs, i.e. at most V²/2 unordered pairs.
Delete one point of each of these pairs from S. The remaining set F satisfies (ii), and |F| ≥ n^l − V²/2.
Now V = Σ_{0≤i<l/4}C(l,i)(n−1)^i ≤ 2^l n^{l/4}, so V²/2 ≤ 4^l n^{l/2}/2 ≤ n^l/2, because n^{1/2} ≥ 4. This proves |F| ≥ n^l/2.
A-Lemma 4 gives λ_q(F) ≥ |F|^{1/2}(2n^{1/q})^{−2l} ≥ 2^{−1/2}n^{l/2}4^{−l}n^{−2l/q}. ∎

(The maximal-subset argument of A-Lemma 5 loses a factor (2n^κ)^r. The deletion argument loses only a factor 2, so κ need not depend on q.)

**Candidate.** Fix primes 17 ≤ n_1 < n_2 < … and integers l_j ≥ j (any such choice), put r_j = 2l_j, and let E_j be the set F of Lemma A for (n_j, l_j).
For every q > 4, n_j^{1/2−2/q} → ∞, so λ_q(E_j) ≥ 2^{−1/2}2^{l_j} for all large j. A-Theorem 2 with κ = 1/8 gives, for each j,

 P(|f| ≤ ε) ≤ 16ε^{γ_j} (f ∈ L²_{E_j}, ‖f‖₂ = 1, 0 < ε ≤ 1), γ_j = 1/(32(n_j−1)log 3) → 0. (2.1)

## 3. Reduction of S1 to a statement about finite sets [proved]

**Proposition B.** Let n_j ≥ 2, r_j ≥ 1 and finite sets E_j ⊂ {0,…,n_j−1}^{r_j} (j ≥ 1) be such that
(B1) m₁+m₂ = m₃+m₄ with m_i ∈ E_j implies {m₁,m₂} = {m₃,m₄};
(B2) sup_j λ_q(E_j) = ∞ for every q > 4.
Let Λ be the set of A§5.1 built from the E_j, with q_l ≥ 2n_j for l in block j and with n replaced by n_i in condition (α).
1. Λ satisfies (b) with R(Λ) = 1 and λ_4(Λ) ≤ 2^{1/4}, and it satisfies (c).
2. If in addition
 (U) there are A ≥ 1 and γ ∈ (0,1] with P(|f| ≤ ε) ≤ Aε^γ for all j, all f ∈ L²_{E_j} with ‖f‖₂ = 1 and all 0 < ε ≤ 1,
 then Λ satisfies (a) in the form μ{|f| ≤ e^{−u}} ≤ Ce^{−c√u}, with C, c > 0 depending only on A and γ.
3. If instead of (U) only
 (U′) sup_j K_p(E_j) < ∞ for every p > 2
 holds, then K_p(Λ) < ∞ for every p > 2.

*Proof of 1.* We follow A§5 and check each place where n is used.
In A§5.1, elements of Λ_j have digits ≤ n_j−1 in block j (the digit at L_j is 1) and digits 0 elsewhere. Sums of two elements have digits ≤ 2n_j−2 < q_l at the positions l of block j. So the mixed-radix representation is unique, and (5.1) and A§5.2 hold verbatim; (B1) is used inside a block.
The coupling claim of A§5.3 does not involve n. In the error estimate, a monomial of block i has exponents ≤ n_i−1 in the y-variables, so it changes by at most n_iΣ_{l∈block i}2π/q_l; with (α) for n_i we get |f(x)−f_<(x̂)−f_≥(ẑ)| ≤ δ_j as in (5.2).
For (c), fix q > 4 and M. Choose j with λ_q(E_j) > M and g ∈ L²_{E_j}, ‖g‖₂ = 1, ‖g‖_q > M. Let f(x) = w_jg(y^{(j)}) with the variables of block j. Then ‖f‖_2 = 1, and (5.2) for this j (f_< = 0) gives
‖f‖_{L^q(μ)} ≥ ‖ŵ_jg(ŷ^{(j)})‖_{L^q}−δ_j = ‖g‖_{L^q(𝕋^{r_j})}−δ_j > M−1/2.

*Proof of 2.* A-Lemma 6 does not involve n. In the proof of A-Lemma 7, replace (4.1) by (U). Then E(b_i/σ_i)^{−γ/2} ≤ 1+∫₁^∞Av^{−2}dv = 1+A, and the lemma holds with constants depending only on A and γ. The proof of (a) in A§5.6 uses A-Lemma 7 (Case I), the Turán–Nazarov inequality for the fewer than √u frequencies of the blocks before j (Case II), and the numbers δ_j; none of these depends on the n_i. The passage to general f (partial sums, Fatou) is unchanged.

*Proof of 3.* For s > 0 put Ψ_s = sup_j K_{2s+2}(E_j) < ∞. By Markov's inequality, P(|g| ≤ e^{−u}) ≤ Ψ_su^{−s} for u > 0, all j and all g ∈ L²_{E_j}, ‖g‖₂ = 1.
*Replacement of A-Lemma 7.* Let X = Σ_{i≥j}ŵ_if_i(ŷ^{(i)}) be a finite sum with σ² = Σ‖f_i‖₂² = 1, drop the zero f_i, and put σ_i = ‖f_i‖₂ and b_i = |f_i(ŷ^{(i)})|. Let G² = Σb_i² = Σσ_i²(b_i/σ_i)².
For s ≥ 2 the function Φ(t) = (log₊(1/t))^s is convex and nonincreasing on (0,∞) (it is y^s composed with the convex function y = log(1/t) on t < 1, and it is 0 for t ≥ 1, where its left derivative is 0 at t = 1).
Since Σσ_i² = 1, EΦ(G²) ≤ Σσ_i²EΦ((b_i/σ_i)²) ≤ sup_gE(2log₊(1/|g|))^s ≤ 2^sΨ_s, where g runs over the normalized elements of all L²_{E_j}. So P(G ≤ e^{−v}) = P(Φ(G²) ≥ (2v)^s) ≤ Ψ_sv^{−s} for v > 0.
Conditionally on ŷ, A-Lemma 6 gives P(|ω+X| ≤ ε | ŷ) ≤ C₂(ε/G)^{1/2} for ε ≤ G. With ε = e^{−v} and the cut G ≥ e^{−v/2}: P(|ω+X| ≤ e^{−v}) ≤ Ψ_s(v/2)^{−s}+C₂e^{−v/4} for all ω ∈ ℂ, v > 0.
Now follow A§5.6. In Case I, σ ≥ e^{−u/2}. After scaling by σ, the event |ω+f_≥(ẑ)| ≤ 2e^{−u} is contained in |ω/σ+f_≥/σ| ≤ 2e^{−u/2}, so its probability is ≤ C_s(1+u)^{−s} for every s. Case II is unchanged and gives e^{−u/2}+21e^{−√u/4}.
So μ{|f| ≤ e^{−u}} ≤ C_s(1+u)^{−s} for every s ≥ 2, uniformly in f ∈ L²_Λ with ‖f‖₂ = 1 (finite spectrum first, then Fatou as in A§5.6). For p > 2 and σ' = (p−2)/2, take s > σ'+1: ∫₀^∞σ'u^{σ'−1}μ{|f| < e^{−u}}du < ∞ uniformly, and log(1+1/t) ≤ log 2+log₊(1/t). ∎

**Corollary (candidate).** By Lemma A and Proposition B.1, the candidate Λ* of §2 satisfies (b) and (c): R(Λ*) = 1, and λ_q(Λ*) = ∞ for every q > 4. By Proposition B.2–3, S1 holds for Λ* if the E_j of §2 satisfy (U), and S1 in the weaker form accepted by the brief holds if they satisfy (U′).

**The precise missing step.** *(U) for finite sets with growing alphabet:* find sets E_j ⊂ {0,…,n_j−1}^{r_j} with (B1), (B2) and a small-ball estimate P(|f| ≤ ε) ≤ Aε^γ with A, γ independent of j. In the weak form, find such sets with sup_jK_p(E_j) < ∞ for every p > 2.
For the sets of §2 this means that A-Theorem 2 should hold with an exponent independent of n, at least for F of Lemma A with l ≥ l(n), where l(n) may grow as fast as we like (the choice l_j ≥ max(j, l(n_j)) is allowed).

*Equivalent finite form of the weak S1.* "There is Λ ⊂ ℤ with K_p(Λ) < ∞ for every p > 2, λ_4(Λ) < ∞ and λ_q(Λ) = ∞ for every q > 4" holds if and only if
there are finite sets F_j ⊂ ℤ with sup_jK_p(F_j) < ∞ for every p > 2, sup_jλ_4(F_j) < ∞ and sup_jλ_q(F_j) = ∞ for every q > 4.
"Only if": take F_j = Λ∩[−j,j]; then K_p(F_j) ≤ K_p(Λ), λ_4(F_j) ≤ λ_4(Λ), and sup_jλ_q(F_j) = λ_q(Λ), because every trigonometric polynomial with spectrum in Λ has spectrum in some F_j.
"If": the gluing of item (1) of the sheet (Λ = ⋃_j(m_j+n_jF_j), with K_p(Λ) ≤ C_p(1+sup_jK_p(F_j)) and λ_p(Λ) ≤ C_p sup_jλ_p(F_j) for all p > 2 at once; recorded there as verified, not re-proved here), and λ_q(Λ) ≥ λ_q(m_j+n_jF_j) = λ_q(F_j).
So S1 in its weak form is a uniform statement about finite sets, and (U′) is that statement for the blocks of §2 (with Proposition B.3 in place of the gluing of the sheet).

## 4. Why the proof of A-Theorem 2 does not give (U) [proved]

(1) *Trivial range.* The bound (3.2) of A-Theorem 2 is 2λ⁴e^{−κk}+2·3^kε^β with β = 1/(2(n−1)). For ε ≥ e^{−(n−1)}, ε^β ≥ e^{−1/2}, so the second term is ≥ 2e^{−1/2} > 1 for every k. The theorem says nothing at levels ε ≥ e^{−(n−1)}. So for a sequence with n_j → ∞, no choice of k and no optimization inside (3.2) can give a bound that is uniform in j, or even one that tends to 0 for fixed ε.
Beyond that range the decay is e^{−γu} with 1/γ = 32(n−1)log 3, so the resulting bound for ∫log^s(1+1/|f|) is of order n^s (A-Corollary 2.1). So the gap is not only the range u ≤ n−1: an n-independent rate is needed at all scales u ≲ n.
(2) *The one-variable step is sharp in this range.* Let P(z) = (z−1)^{n−1}/‖(z−1)^{n−1}‖₂. By C(2m,m) ≥ 4^m/(2m+1) and |z−1| = 2|sin(θ/2)|, |P(e^{iθ})| ≤ (2n−1)^{1/2}|sin(θ/2)|^{n−1}. With θ = π+φ and cos(φ/2) ≤ 1−φ²/π² for |φ| ≤ π, |P| > e^{−u} forces φ² < π²(u+½log(2n−1))/(n−1). Hence

 P(|P| > e^{−u}) ≤ ((u+½log(2n−1))/(n−1))^{1/2}, (4.1)

 so for fixed u, |P| ≤ e^{−u} with probability → 1 as n → ∞. For fixed z_{J^c}, the slices of f in A-Theorem 2 are arbitrary polynomials with exponents in {0,…,n−1}^J, so they may look like this. Only the normalization V_J ≈ 1 is used there, and it does not exclude such slices.
(3) *Consequence for a proof of (U).* A proof must use the structure of F inside the slices, for example show that slices close to (4.1) occur only for a small set of z_{J^c}. This is an anticoncentration statement for the coefficient vector (A_a(z_{J^c}))_{a∈{0,…,n−1}^J} of the slice. For the sets of §2 the first l coordinates are x and the last l are x², so for fixed w (the x²-variables) the slice in the x-variables is Σ_xc_xw^{x²}z^x: its coefficients have fixed moduli |c_x| and only their phases w^{x²} depend on w. I did not find such an estimate.
(4) *Compatibility with the necessary conditions of the sheet.* The sets of §2 do not violate them. By (B1) there is no Hilbert cube of dimension 2 in S. Every line in ℤ^{2l} meets S in at most 2 points: modulo n, a line {a+tv}, v ≠ 0, meets {(x,x²)} where a₂+tv₂ = (a₁+tv₁)², a nonzero polynomial of degree ≤ 2 in t ∈ ℤ/nℤ (if v₁ = 0, then v₂ ≠ 0 and it has degree 1), and points of S are distinct modulo n. So the known necessary conditions neither prove nor disprove (U).

## 5. Second direction: what was tried for (U)

* *Other alphabets.* Digits d_a ≡ a (mod n) that grow fast (a lacunary alphabet) keep (B1). But a one-variable slice with N terms still has small-ball exponent only ~1/(N−1) (Turán–Nazarov), again ~1/n, and the lower bound of A-Lemma 4 is lost, because a lacunary alphabet D is a Sidon set: a test function φ with φ̂ = 1 on D has ‖φ‖_{q'} ≥ |D|/‖Σ_{d∈D}z^d‖_q ≥ c_q|D|^{1/2}.
* *Binary digits* [sketch, not used]. Over 𝔽_{2^l} the set {(x,x³)} ⊂ {0,1}^{2l} satisfies (B1) in ℤ^{2l}: reduce mod 2; if x₁+x₂ = x₃+x₄ = σ ≠ 0, then x₁³+x₂³ = σ(σ²+x₁x₂) gives x₁x₂ = x₃x₄; if σ = 0, then m₁ = m₂, m₃ = m₄ and 2m₁ = 2m₃ in ℤ^{2l}. With n = 2 fixed, A-Theorem 2 gives (U) once the Hamming distance is ≥ κr; a deletion as in Lemma A should give this for a small absolute κ (for fixed x+y ≠ 0 the map x ↦ x³+y³ is 2-to-1). But A-Lemma 4 gives nothing for n = 2, and I have no other lower bound for λ_q. Whether some sets with a bounded alphabet satisfy (B2) is open here.
* *Fixed n.* For F ⊂ S ⊂ {0,…,n−1}^{2l} every test of the form of A-Lemma 4 (ψ = ⊗φ with φ̂ = 1 on {0,…,n−1}) gives at most |F|^{1/2}/‖ψ‖_{q'} ≤ (n^{1/2}‖D_n‖_q²/n²)^l, D_n = Σ_{a<n}z^a, because n = ⟨D_n,φ⟩ ≤ ‖D_n‖_q‖φ‖_{q'} and |F| ≤ n^l. At q = 4, ‖D_n‖_4⁴ = (2n³+n)/3 (count of a+b = c+d in {0,…,n−1}), so the base is ((2+n^{−2})/3)^{1/2} < 1, and by continuity it stays < 1 for q ∈ (4, q(n)). So for subsets of S (B_2 sets, |F| ≤ n^{r/2}) with a fixed alphabet these tests cannot show (B2), and with such sets the construction needs n_j → ∞; that is where the exponent of A-Theorem 2 degenerates. *(Added at level 2: denser sets in {0,1}^r with bounded λ_4 but without (B1), |F| ≈ (4/√6)^r > 2^{r/2}, avoid this obstruction; see §8.)*

## 6. S2: literature

Searched on 21 December 2026 (web search): "Λ(p)-set uniform log-integrability log(1/|f|) all powers not Λ(q) for any q>4 Kislyakov Nazarov conjecture counterexample"; "Λ(4)-set not Λ(q) for every q>4 small ball estimate trigonometric polynomials spectrum Sidon-type set high-dimensional box log-integrability 2024 2025 2026".
Found: Bourgain (Acta Math. 162 (1989)), for every p > 2 a Λ(p)-set that is not Λ(q) for any q > p; Rudin (1960) for even p; the expository article arXiv:2504.18533; Astashkin (J. Funct. Anal. 266 (2014)); Fournier on uniformizable Λ(2)-sets (Colloq. Math. 51); a 1999 paper on Λ(4)-sets (Studia Math. 133). None of them concerns log-integrability or small values of functions with spectrum in a Λ(p)-set that is not Λ(q) for all q > 4.
Verdict S2: not in print as far as we can tell. S1 itself is not proved here, so S2 does not yet support a claim.

## 7. Summary for the coordinator

* Proved here: Lemma A (thinning with fixed κ = 1/8 and loss at most a factor 2), Proposition B (S1 follows from (U), its weak form from (U′)), and (b), (c) for the explicit candidate Λ*.
* Not proved: (a) for Λ* or for any other set as in S1. The missing step is (U) or (U′) for sets with n_j → ∞. §4 shows that the argument of A-Theorem 2 cannot provide it.
* No counterexample to S1 was found.

## 8. Level 2 (given: the statement of Lemma F, no proof)

Lemma F, as given: there are absolute K_0, r_0 such that for every r ≥ r_0 there is F_r ⊂ {0,1}^r with (i) λ_4(F_r) ≤ K_0; (ii) pairwise Hamming distance ≥ r/25;
(iii) |F_r| ≥ ¼(4/√6)^r. Consequence: for q > 4, ‖f_{F_r}‖_q/|F_r|^{1/2} ≥ ½ρ_q^r with ρ_q = ‖1+z‖_q/‖1+z‖_4 > 1, where f_F = Σ_{m∈F}z^m.

### 8.1 Verdict table (level 2)

| item | verdict | basis |
|---|---|---|
| F(i) λ_4(F_r) ≤ K_0 | VALID by import | random subset at density ½(2/3)^{r/2}: Demeter–Jung–Ryou, arXiv:2411.04248 (Mathematika 71 (2025), e70026), Theorem 5.2(b) and Remark 5.10, statements read in the source; hypotheses checked in 8.3; proof of the imported theorem not re-checked |
| F(ii) Hamming distance ≥ r/25 | VALID | deletion, 8.3; uses H(1/25) = 0.2423 < ½log₂(3/2) = 0.2925 |
| F(iii) size | VALID WITH FIX | my proof gives |F_r| ≥ ⅛(4/√6)^r (not ¼); the constant plays no role below |
| consequence for q > 4 | VALID, for every F ⊂ {0,1}^r | ‖f_F‖_q ≥ |F|2^{−r}‖1+z‖_q^r (8.2), so ‖f_F‖_q/|F|^{1/2} ≥ c^{1/2}ρ_q^r whenever |F| ≥ c(4/√6)^r |
| S1 (a) | VALID (given F) | (U) from A-Theorem 2 with n = 2, κ = 1/25; then Proposition B.2 |
| S1 (b) | VALID (given F(i)) | λ_4(Λ) ≤ (K_0⁴+2)^{1/4}+½ by the coupling of A§5.3 with j = 1 (8.4); (B1) is not used |
| S1 (c) | VALID (given F(iii)) | λ_q(F_{r_j}) ≥ 8^{−1/2}ρ_q^{r_j} → ∞ for every q > 4, then the proof of (c) in Proposition B.1 |

### 8.2 The large values (consequence), for every F ⊂ {0,1}^r [proved]

Let q > 2, g(z) = Π_{j≤r}(1+z_j) and ψ = |g|^{q−2}g = Π_jφ(z_j) with φ(z) = |1+z|^{q−2}(1+z).
For z = e^{iθ}, |θ| < π: 1+z = 2cos(θ/2)e^{iθ/2} with cos(θ/2) > 0. So φ̂(0) = E|1+z|^{q−1}e^{iθ/2} = E|1+z|^{q−1}cos(θ/2) = ½E|1+z|^q (the sine part is odd in θ, and cos(θ/2) = |1+z|/2).
Also φ̂(1) = E|1+z|^{q−2}(1+z)z̄ = E|1+z|^{q−2}(1+z̄), which is the complex conjugate of φ̂(0), so φ̂(1) = φ̂(0) = ½‖1+z‖_q^q.
Hence ψ̂(m) = 2^{−r}‖1+z‖_q^{qr} for **every** m ∈ {0,1}^r, and for every F ⊂ {0,1}^r, E f_Fψ̄ = Σ_{m∈F}ψ̂(m) = |F|2^{−r}‖g‖_q^q, since ‖g‖_q = ‖1+z‖_q^r.
By Hölder, with (q−1)q' = q, |E f_Fψ̄| ≤ ‖f_F‖_q‖ψ‖_{q'} = ‖f_F‖_q‖g‖_q^{q−1}. So

 ‖f_F‖_q ≥ |F|2^{−r}‖1+z‖_q^r, and ‖f_F‖_q/|F|^{1/2} ≥ |F|^{1/2}2^{−r}‖1+z‖_q^r. (8.1)

If |F| ≥ c(4/√6)^r, then, since (4/√6)^{1/2}/2 = 6^{−1/4} = 1/‖1+z‖_4 (E|1+z|⁴ = E(2+2cosθ)² = 6), (8.1) gives ‖f_F‖_q/|F|^{1/2} ≥ c^{1/2}ρ_q^r.
For q > 4, ρ_q > 1, because |1+z| is not a.e. constant, so its L^q norms increase strictly in q (numerically ρ_{4.5} = 1.0158, ρ_5 = 1.0296, ρ_6 = 1.0527).
The set F does not depend on q. (The kernel of A-Lemma 4 loses a constant factor per coordinate. The product kernel ψ, the dual function of g, has constant Fourier coefficients on {0,1}^r and loses nothing.)

### 8.3 Proof of Lemma F [(ii), (iii) proved; (i) imported]

*The imported theorem* (arXiv:2411.04248, §5; read in the source). Section 5 works with real-valued systems and constants K_p defined with real coefficients.
**Theorem 5.2(b)** (p = q): let Φ = {φ_1,…,φ_N} be a uniformly bounded orthonormal system of real-valued functions and 2 ≤ q < ∞. Let δ_i be i.i.d. {0,1}-valued with P(δ_i = 1) = K_q(Φ)^{−2}, and let Ψ(ω) = {φ_i : δ_i(ω) = 1}.
If |Φ|^κ ≤ K_q(Φ)² for some κ > 0, then P(K_q(Ψ(ω)) ≥ u) ≲_{q,κ} exp(−C_qu²), with constants that do not depend on Φ.
**Remark 5.10**: for complex exponentials e(s_n·x), the normalized systems Φ_1 = {cos 2πs_n·x}, Φ_2 = {sin 2πs_n·x} are real orthonormal systems. A random selection works for both with probability close to 1, and K_p^ℂ(Φ(ω)) ∼ K_p^ℝ(Φ_1(ω))+K_p^ℝ(Φ_2(ω)).

*Setting.* Write 𝕋^r = [0,1)^r, e(t) = e^{2πit}, and identify z^m with e(m·x). Let Φ_1 = {1} ∪ {√2cos 2πm·x : 0 ≠ m ∈ {0,1}^r} and Φ_2 = {√2 sin 2πm·x : 0 ≠ m ∈ {0,1}^r}.
These are real orthonormal systems, because m ≠ ±m' for distinct m, m' ∈ {0,1}^r. Their elements are bounded by √2; Remark 5.10 applies the theorem to exactly these normalized systems.
Let λ := λ_4({0,1}^r) = (3/2)^{r/4}. The upper bound follows by applying Minkowski's inequality one coordinate at a time, since λ_4({0,1}) = (3/2)^{1/4}: E|a+bz|⁴ = |a|⁴+|b|⁴+4|a|²|b|² ≤ (3/2)(|a|²+|b|²)². The lower bound comes from g: E|g|⁴ = 6^r and ‖g‖₂² = 2^r.

*Hypotheses of Theorem 5.2(b) for Φ_1, Φ_2, with q = 4 and κ = ¼* [checked].
1. Upper bound. A real combination Σa_m(√2cos 2πm·x) (a_0 for the element 1) is the real part of Σc_me(m·x) with ‖c‖₂ ≤ √2‖a‖₂. So K^ℝ_4(Φ_i) ≤ √2λ, and K^ℝ_4(Φ_i)^{−2} ≥ ½(2/3)^{r/2}.
2. Lower bound. Re g = 1+Σ_{m≠0}2^{−1/2}(√2cos 2πm·x) has a coefficient vector with ℓ²-norm² = (2^r+1)/2 ≤ 2^r.
 E(Re g)⁴ = (1/16)E(g+ḡ)⁴ = (1/16)(2Eg⁴+8Eg³ḡ+6E|g|⁴) = (1/16)(2+8·4^r+6·6^r) ≥ (3/8)6^r. Here Eg⁴ = 1 and Eg³ḡ = 4^r: the constant terms of (1+z)⁴ and (1+z)³(1+z^{−1}) are 1 and 4.
 So K^ℝ_4(Φ_1)⁴ ≥ (3/8)(3/2)^r. Likewise E(Im g)⁴ = (1/16)(2−8·4^r+6·6^r) ≥ ¼6^r for r ≥ 4, so K^ℝ_4(Φ_2)⁴ ≥ ¼(3/2)^r.
 Hence |Φ_i|^{1/4} = 2^{r/4} ≤ K^ℝ_4(Φ_i)² for r ≥ 24, since (3/2)^{1/2}/2^{1/4} = 1.0298 and 1.0298^{24} > 2.
3. Density. Let δ' = ½(2/3)^{r/2}. By 1, δ' ≤ K^ℝ_4(Φ_i)^{−2} =: δ_i. Couple selectors: if η_m are i.i.d. uniform on [0,1], then {η_m < δ'} ⊂ {η_m < δ_i}, and K_4 is monotone under passing to subsets.
 So, with the same random set F' = {m : η_m < δ'} for both systems, P(K^ℝ_4(Φ_i|F') ≥ u) ≤ C exp(−cu²) for i = 1, 2, with absolute C, c (q = 4, κ = ¼).
 Fix an absolute u_0 with C exp(−cu_0²) ≤ 1/8.
4. Back to complex coefficients. For c_m = a_m+ib_m (m ∈ F'), Σc_me(m·x) = (Σa_mcos−Σb_msin)+i(Σa_msin+Σb_mcos), and each real sum is a real combination of Φ_i|F' with ℓ²-norm ≤ ‖a‖₂ or ‖b‖₂.
 So λ_4(F') ≤ 2(K^ℝ_4(Φ_1|F')+K^ℝ_4(Φ_2|F')) ≤ 4u_0 on the event of 3.

*Size and distance.* E|F'| = δ'2^r = ½(4/√6)^r and Var|F'| ≤ E|F'|, so P(|F'| < ½E|F'|) ≤ 4/E|F'| ≤ 1/8 for large r.
A pair {m, m'} ⊂ {0,1}^r at Hamming distance < r/25 is *bad*. There are ≤ 2^{r−1}2^{Hr} bad pairs in the cube, with H = H(1/25) ≤ 0.2423 (binary entropy; Σ_{i≤αr}C(r,i) ≤ 2^{H(α)r} for α ≤ ½).
Each bad pair lies in F' with probability δ'². So E#{bad pairs in F'} ≤ 2^{r−1}2^{Hr}δ'², and by Markov's inequality, P(# ≥ 4E#) ≤ ¼.
On the intersection of the three good events (probability ≥ 1−¼−⅛−¼ > 0), delete one point of each bad pair from F' and call the result F_r. Then:
* (ii) holds by construction;
* (i): λ_4(F_r) ≤ λ_4(F') ≤ 4u_0 =: K_0;
* (iii): |F_r| ≥ ½δ'2^r − 2·2^r2^{Hr}δ'² = δ'2^r(½ − (2/3)^{r/2}2^{Hr}) ≥ ¼δ'2^r = ⅛(4/√6)^r, because (2/3)^{r/2}2^{Hr} ≤ 2^{(0.2423−0.2925)r} ≤ ¼ for r ≥ 40.
So Lemma F holds with ⅛ in place of ¼ in (iii) and with an absolute r_0. ∎

*Points for the auditor in the import.* (1) Theorem 2.1 of the source (complex exponentials on [0,1]^d) lists d among the parameters of its constants. Theorems 5.1 and 5.2 state constants "not depending on Φ". Their proofs use [0,1]^d only as the measure space of X = L^{p_1}, whose dual is 2-convex by Hanner's inequality "on any probability measure space", plus the Chernoff bound. So I read the constants as independent of the dimension r; this is the one hypothesis of the import that matters most here. (2) Sup norm √2 instead of 1 (Remark 5.10 says "appropriately normalized"). (3) The proofs of (32), (33) are in Talagrand's book (Theorems 19.3.1, 19.3.3) and were not checked.

### 8.4 S1 from Lemma F [proved, given Lemma F]

Fix r_j = r_0+j and E_j = F_{r_j} ⊂ {0,1}^{r_j} (so n_j = 2 for all j). Build Λ as in A§5.1 with n = 2. Elements of Λ have digits in {0,1}, so different (j,h) give different integers and (5.1) holds. The coupling and the error bound (5.2) of A§5.3 hold verbatim (n = 2); they do not use (B1).
* **(a).** By Lemma F(i), (ii), A-Theorem 2 with n = 2 and κ = 1/25 gives P(|f| ≤ ε) ≤ 8K_0⁴ε^γ with γ = 1/(100 log 3), for all j and all f ∈ L²_{E_j} with ‖f‖₂ = 1. This is (U) with A = 8K_0⁴.
 Proposition B.2 (that is, A-Lemma 7 and A§5.6, which use (4.1)/(U), the coupling and the Turán–Nazarov inequality, but not (B1)) gives μ{|f| ≤ e^{−u}} ≤ Ce^{−c√u} for all u ≥ 0 and all f ∈ L²_Λ with ‖f‖₂ = 1. Hence K_p(Λ) < ∞ for every p > 2.
* **(b) without (B1).** Let f ∈ L²_Λ have finite spectrum and ‖f‖₂ = 1. Apply A§5.3 with j = 1: f_< = 0, and |f(x)−X| ≤ δ_1 ≤ ½ surely, where X = Σ_iŵ_if_i(ŷ^{(i)}), all ŵ_i, ŷ_{i,t} are independent and uniform, and Σ‖f_i‖₂² = 1.
 Average first over the phases: Eŵ_iŵ̄_{i'}ŵ_kŵ̄_{k'} = 1 if {i,k} = {i',k'} as multisets and 0 otherwise. So E|X|⁴ = Σ_iE|f_i|⁴+2Σ_{i≠k}E|f_i|²E|f_k|², using the independence of ŷ^{(i)} and ŷ^{(k)}.
 Then E|X|⁴ ≤ K_0⁴Σ_i‖f_i‖₂⁴+2(Σ_i‖f_i‖₂²)² ≤ K_0⁴+2. Since x is uniform, ‖f‖_{L⁴(μ)} ≤ ‖X‖_4+½ ≤ (K_0⁴+2)^{1/4}+½.
 For general f ∈ L²_Λ use partial Fourier sums and Fatou's lemma. So Λ is a Λ(4)-set. (R(Λ) = 1 is not claimed: (B1) fails for random sets.)
* **(c).** For q > 4, by 8.2 and Lemma F(iii), λ_q(E_j) ≥ ‖f_{E_j}‖_q/|E_j|^{1/2} ≥ 8^{−1/2}ρ_q^{r_j} → ∞. The proof of (c) in Proposition B.1 (one block, (5.2) with f_< = 0) gives sup{‖f‖_q : f ∈ L²_Λ, ‖f‖₂ = 1} = ∞, for every q > 4 with the same Λ. ∎

*Numerical checks (evidence only).* `code_blind_S/checks_level2.py`, output in `checks_level2_out.txt`:
* (8.1) for q = 6 and random F ⊂ {0,1}^6. The grid of 7 points per variable is exact for |f|^6. Every case satisfies the bound, e.g. ‖f_F‖_6 = 10.36 ≥ 10.00.
* The formulas for E(Re g)⁴ and E(Im g)⁴ for r = 1, 2, 3, exact on a grid of 9 points per variable.
* H(1/25) = 0.2423 < 0.2925.

**Level 2 verdict.** S1 is VALID given Lemma F. Lemma F(ii), (iii) (with ⅛) and the consequence are proved here; F(i) rests on the published endpoint theorem of Demeter–Jung–Ryou (statement read, hypotheses checked in 8.3, proof not re-checked; the dimension-independence of its constant is point (1) above).
Novelty (S2): the searches of §6 found no statement of S1. Credit: the random subsets of the cube at the critical density and Lemma F come from the level-2 brief. The endpoint theorem is due to Demeter–Jung–Ryou, building on Bourgain (1989) and Talagrand (1995). The small-ball theorem and the gluing are those of `constructor_A.md`. The dual-function bound (8.1) is elementary.
