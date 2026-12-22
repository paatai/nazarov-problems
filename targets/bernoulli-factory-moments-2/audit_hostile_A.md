Curated by Paata Ivanisvili

# Hostile audit A of `constructor_A.md` (N186, Bernoulli factories with a finite α-th moment)

22 December 2026. Started 04:10 PT; verdicts saved 04:52 PT; final version 04:58 PT.
Audited file: `targets/bernoulli-factory-moments-2/constructor_A.md`, md5 9119fd8d710ef3ae6e020f95f2bda513 (unchanged at the end). Code: `code_audit_A/`.

**Independence.** I wrote `catalog/recheck/deep_check_N186_A.md` (complete reading of Long's preprint) and the second paper audit of `paper/factory-moments`, version 2. So I knew the problem and the literature. Theorem 7.6, Proposition 7.9 and Remark 7.10 of that paper come from my audit; `constructor_A.md` quotes them for credit only, and no proof there uses them. I had never opened `deep_check_N186_B.md` (checked in my own log). I read its Section 5 only after my first line-by-line pass through `constructor_A.md`. I regard myself as independent of that section. I did not open any `blind_*` file before the verdicts were saved. After that I compared `blind_statements_A.md` with Section 1 of `constructor_A.md`: the statements are the same. The reconstruction itself did not exist yet.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Theorem 1: 1 ⟺ 2 ⟺ 3 ⟺ 4, for (U) and for (P), every α > 0, every q with q+1 > 2α, every c > 0 | **VALID** |
| Theorem 2: bounded atomic sums of order 2α, even with a factor ω(log log) of smaller order than (log log)^α, do not imply (P) | **VALID** |
| Corollary A, B, C, D, E, F | **VALID** |
| Section 9 (i)–(iv) and the test examples | **VALID WITH A FIX** (integers α, fix 2) |
| Does Theorem 1 answer the question of the source? | **Yes: N186 is solved**, for f:[0,1]→(0,1), all α > 0, both readings. The *form* that the authors suspected (a classical Besov condition) is not what comes out. Section 4 |
| Proposed text for the sheet | acceptable after fixes 1–4; wording in Section 7 |

I found no gap and no wrong statement in the proofs. The required fixes concern credits and wording.

## 2. What I checked, line by line

Every inequality below was derived again. "OK" means: correct as written, with the constants that are claimed.

| Place | Result |
|---|---|
| (2.1)–(2.3), 2.1(a)–(e) | OK |
| Lemma 2.1 | (a) K(t) ≤ tD + ½e t²ℓ²v and D ≥ tℓ²v/(2e) give K(t) ≤ (1+e²)tD. (b) the tilted mean is z, (1+h²/v)^{n/2} ≤ e^{nh²/(2v)}. OK |
| Lemma 2.2 | both cases Nv < 64, Nv ≥ 64; \|z\|/s stays within 3ϱ of p. OK, also at p = 0, 1 |
| 2.4, 2.5 | GT is a rule. The rounding to one fair toss per round: 2⌊x⌋+2⌊x'⌋ ≤ ⌊2x+2x'⌋, both outputs together never exceed the number of words, extra term 2^{1−n}. OK. So the model of the source is covered |
| Lemma 3.1 | OK for β = 0 and β > 0, up to the end points |
| Lemma 3.2 | (b): the iteration stops at n_k with n_k ≥ 1/v; the product of the factors 16^{γi} is bounded because Σ i 2^{−i} < ∞; the comparison with E = v^β(nv)^{−γ} uses only (nv)^{γθ} ≤ (16^k c_A)^{γ/2^k} ≤ C, so it is uniform as p → 0. (c): the use of γ+1 is needed and correct. OK |
| Lemma 3.4 | all three cases, p ≤ ½ without loss of generality. Case 1 (also p = 0): L ≤ 36D from the two integrals. Case 2: tnD ≥ nv/(2e) ≥ 1/(4e) if np ≥ 1, and \|p_t−p\| ≤ CΔ_k(p); the constant β₀ is chosen after the constant of (R2). Case 3: (R2) at time n. OK |
| Section 4 (1 ⟹ 2) | end points: \|f(x)−f(0)\| ≤ E_0[1−(1−x)^N]. Interior: P_x(N=m) ≤ P_x(N>m/2) ≤ 2M_{m/2}(x), then Lemma 2.2, (R2), (R1), and Σ_{m≤n}(m/n)^{(q+1)/2−γ} ≤ C. The sum of n^α μ_n over nv ≥ 1 is bounded because β = α in the case (U). OK |
| Lemma 5.1 | (5.3), (5.4) from (5.2) and (3.2) with the roles (k,n,y,p) → (j,k,y,x). Step 2: on a level K_l all i that occur satisfy i, 2i ∈ K_l, so Σδ_i ≤ log 2; the factor e^{−λk/(4i)} makes the double sum converge. The bound does not depend on the number of scales. (b): for s_k² ≤ ½kv(y) one has kD ≤ 18s_k². OK |
| 2 ⟹ 3, 3 ⟺ 4 | the shift by η; at most i₀ scales of the second kind; Σ_{k≥1}(4+k)^{−2} = 0.2213 < ¼; s² ≥ log(4k) ≥ ¼log(4+k). The rankings are defined by explicit rules, no choice is needed. OK |
| Lemma 6.2, 6.3 | the constant in 6.2(a) is uniform in B ≥ 2. 6.3 holds for every bounded h, measurable or not. OK |
| Theorem 6.1 | order of the parameters: B (structural), ε, λ, K, then κ (depends on A, C₀, B, (E)); no circularity. Step 2: the terms n ≤ λm cost 2^νA_iε, the others C A_i(e_i+t^{−ν}). Step 3: exponent of B for k ≤ 2k_*: (q'+1)/(2ν) − (q'+1)/(4γ) + ½ ≤ −(q'+1)/(8γ) + ½ ≤ −3/2; for k ≥ 4k_* the factor B^{−10}; no dyadic k lies between. κ cancels in the first range. c_* = 324 suffices. Points y ∉ 𝒫 may occur in the suprema, this is harmless. OK |
| 7.1, Lemma 7.1 | formulas for a, κ_e, (7.2), the lower bounds of a for α < 1 and α ≥ 1, the complex bounds, the order p₀, L, N₀. OK |
| Lemma 7.2 | (a) the three summands of (f−f(0))F. (b) Step 1: P_n^* from the overlapping intervals I_n(p_n), \|f−P_n^*\| ≤ C(nx)n^{−α} uses α > 1. Step 4: the logarithm and p^{−(q−α)_+} are absorbed by v^{q'+1}; p^{α−1} ≤ Cv^β. OK |
| Lemma 7.3 | (T2): events (α), (β), probability ≥ ½ for λ' ≥ λ'(c). (T3): the claim Ŵ_k(x) ≤ max{W_k(p), W_{k'}(p)} needs no monotonicity of the widths, only s ≥ (log 4)^{1/2}. (7.7) is used with α−β = min{1,α} in (U), and with finitely many terms in (P). OK |
| 7.4 | (E) holds; f(X)+Z ∈ [0,1]; the cost after a success is multiplied by a(p). OK |
| Section 8 | (8.2); at most ¼L^{1/2} narrow widths; the random path with weights 1/x (good edges carry at least half of the expected x); every path has charge ≥ r^{−2}, so Σx ≥ 1; the times on a path are different. One f serves for all systems of widths, only the point p depends on the system. OK |
| Section 9 | A–F. In F: the ranking is one-to-one; the claim n ≤ n_* in both cases m ≷ 16d_k^{−2}; near a bump (9.2) is bounded by 1 because n ≤ m ≤ 2^iN_k; Remez with an exceptional set of length ≤ ¾d_k. The three series for K_k^{2α} = k log k (log log k)^{1+α/2} behave as stated. OK |

*Remarks on the list of attack points.* (1) The proof uses neither the Nacu–Peres envelopes nor the theorem of Keane and O'Brien: it constructs a bounded unbiased estimator and tosses one coin with it. So there is no consistency condition to check. (2) Nothing is measured except events in 𝓕_n that depend on finitely many counts; g_i need not be measurable. (3) (∂) is necessary and sufficient in all three regimes: α < 1 is a Dini-type sum, α ≥ 1 is a Lipschitz condition; for α = 1 it does not follow from the interior condition (example x log(1/x)), for α > 1 in (U) it does. (4) In (P) all constants (regularity, C in b_n ≤ CM_n, C' in W_n ≤ C'M_n) are independent of p; only the sums depend on p.

## 3. Numerical controls (no part of the proof)

- `necessity_random_factories`: 8,500 random exact factories with up to 512 tosses; the largest b_n/M_n is 1.9 for β = 0 and 0.23 for β = 1, no growth with the number of scales.
- `undecided_mass`: smallest constant in (3.2) and quotient in (R2) for random rules, grid up to both end points: at most 20.2 and 10.5 for β = 0, at most 4.5 and 3.3 for β = 1, for 5, 7 and 9 scales; no growth.
- `lemma51_many_scales`: Σ_k e^{−λs_k²} for critical rules on 10, 20, 30 scales, with the constant 2 instead of C₂⁴: it saturates (at most 0.8 for λ = 1, 0.03 for λ = 4). A family that is not a survival function gives 7.3, 13.2, 18.8 for λ = 1. So (3.2) is what makes the lemma true.
- `stages_near_endpoint`: Theorem 6.1 near 0 for β = 0 and a function g₀ without limit at 0: sup|g_i| = 1, 4·10^{−4}, 4·10^{−7} with B = 4, the same size near 0 and in the middle (three sets of parameters; the small excess below 2^{−7} in the later stages is the error of the continuation of g_i below the grid).
- `full_construction_gauss`: the whole construction of Section 7.3 and Theorem 6.1 (funnels, T̂, T_*, height times, stages) for 3 to 6 bumps in the Gaussian model of the interior, five sets of parameters: b_n ≤ 2.8 M_n and |g_i| ≤ A_i in every stage.

## 4. The key question: is this a characterization in the sense of the source?

*The words of the source* (arXiv:0808.1936v3, p. 28; the number in my task has a misprint): "it is natural to ask **which functions f can be simulated with a finite α moment, i.e., when is there a simulation algorithm** for an f(p)-coin such that the number N of tosses of p-coins and fair coins it uses satisfies E_p(N^α) (= Σ n^α P_p(N>n)) < ∞. **We suspect that the precise criterion should involve the Besov smoothness of f, with proper attention to boundary effects**". The class of functions is f:[0,1]→(0,1) (abstract and first sentence). So there is a question, and there is a suspicion about the form of the answer.

**The question is answered.** Theorem 1 gives a necessary and sufficient condition for every α > 0, every f:[0,1]→(0,1), and both meanings of "< ∞" (at every p; uniformly in p). The identity in brackets is off by one power of n if the sum is over all n; since every α > 0 is covered, this does not matter. The condition speaks only about f: the errors b_n(f;p) of polynomial approximation with the step Δ_n of the source, and the moduli at 0 and 1. No coin, no algorithm, no probability occurs in it. It is not a reformulation of the definition: the hard part of the definition, that the output has bias exactly f(p), has disappeared; only the *sizes* of the b_n matter (Corollary A). It decides examples in both directions (cusps, sums of bumps with the exact threshold ΣK_k^{−2α} < ∞, the tree), and there is no gap between necessary and sufficient.

**The strictest objection** is the words "can be ranked": the criterion contains a choice, one order of the scales for each pair (m,y). One can say: this is a hidden stopping rule. This is true to some extent (3 ⟺ 2). If one reads the source as asking for an explicit norm, then the word would be "partial". I do not think that this reading is right, for four reasons.

1. The source asks "which functions"; the form is only suspected. Criteria with an existential quantifier are normal in this field (atomic decompositions, K-functionals, removable sets described by measures).
2. The choice only matters for an iterated logarithm. Without any choice, windows Hn^{−1/2} are necessary (Corollary C) and windows (n^{−1} log(5+log₂(m/n)))^{1/2} are sufficient (Corollary B). Theorem 2 and Corollary F prove that neither explicit condition is exact.
3. *For (U) the choice can be removed (my remark, proof below).* So for (U) the criterion is a formula in the numbers b_m(f;y), and the functions with (U) are exactly the functions with values in (0,1) of a quasi-normed space of Besov type.
4. By the same standard this project counts the Mézard–Parisi formula (an infimum over parameters) as a solution of N197.

> **Remark (auditor).** For a finite set F of pairs (m,y) let N_F(f) be the minimum, over the finitely many families of orders of the scales of the pairs in F (bijections onto {1,…,L_{m,y}}), of sup_p Σ_n n^α max{b_m(f;y)}, the maximum over the (m,y) ∈ F that are active at (n,p) as in (1.3). Then (U) holds if and only if (∂) holds and N(f) := sup_F N_F(f) < ∞. (One reader only; not needed for the verdict.) Moreover N(λφ) = |λ|N(φ), N is monotone in the numbers b_m(·;y), and N(φ₁+φ₂) ≤ 2(N(φ₁)+N(φ₂)).
> *Proof.* An order can be compressed to a bijection onto {1,…,L}; this makes the windows smaller. The set of all families of such orders is a product of finite sets, hence compact. For K ≥ N(f) and finite F the families that are good for F with the bound K form a nonempty set, which is open and closed, and these sets have the finite intersection property. A common element is good for every F, and U_n(p) is the supremum over F, so Σ_{n≤n₀}n^αU_n(p) ≤ K for all n₀ and p. For the sum take a good family for φ₁ and one for φ₂ and use for (m,y) the order of that φ_i for which b_m(φ_i;y) is larger; then U_n ≤ 2(U_n^{(1)}+U_n^{(2)}). ∎

**What must not be claimed.** (a) Not "the Besov criterion suspected by the authors is true": B^{2α}_{∞,1}, B^{2α}_{∞,∞} and F^{2α}_{∞,1} are all wrong. (b) Not "explicit": no recipe is given for the best order, and N(f) is a minimum over very many orders. (c) For (P) the choice is not removed.

**Conclusion.** N186: **solved** (`result: solved`, `progress: full`), if the blind reconstruction agrees. The words "free ranking of the scales" have to stand in the headline, not only in the theorem, and a criterion without a choice, or a simple formula for the best order, has to be named as open.

## 5. Required fixes (all minor)

1. **Credits for the construction in Section 6** (Section 11 of the file, and one line on the sheet or in a paper). The three ingredients are known tools and are not credited:
   - a coin from an unbiased estimator with values in [0,1]: K. Łatuszyński, I. Kosmidis, O. Papaspiliopoulos, G. O. Roberts, Random Structures Algorithms 38 (2011), 441–452, Lemma 2.1;
   - expansion into corrections, of which one is chosen at random with a probability proportional to its size: for Bernoulli factories in J. Taylor, arXiv:2610.38964, Proposition 3.3 (sizes E_{2^j}(f), number of tosses drawn in advance), and in J. Koskela, T. Karvonen, K. Łatuszyński, D. Spanò, arXiv:2510.01941 (f ∈ C^ρ, ρ > 3, number of tosses independent of the outcomes, no statement on moments); in general D. McLeish (2011), C.-H. Rhee, P. W. Glynn (2015);
   - Boolean sums I−(I−𝓑_N)^ν of Bernstein operators: classical (C. A. Micchelli, J. Approx. Theory 8 (1973), 1–18).
   New in report B and here is the combination with *adaptive* height times and the proof that what is left is smooth on the right scale.
   Also at Corollary C: it is, up to the form, Long's Theorem 2.1 (for (P)) and Proposition 2.4 (for (U)), because for m ≥ n the supremum in C is at most E_q(f; [p−H'Δ_n(p), p+H'Δ_n(p)]). Section 11 says this for the local condition; the credit has to stand at the statement too.
2. **Integers α.** In Section 9(i), Section 10 and the text for the sheet "the cusp" ½+c|x−½|^{2α} is a polynomial for α ∈ ℕ. Use ½+c(x−½)₊^{2α}; then n^αb_n(f;½) is bounded below for every α > 0, and Corollary C applies.
3. **Literature status.** "Open in the literature" does not fit the decision after the two readings of Long's preprint. Write: partially solved (unrefereed preprint): dual characterization, necessity in the interior, failure of the local condition in both directions.
4. **Headline.** Mention the free ranking; replace "the iterated logarithm is unavoidable" by "windows of constant size are not enough" (this is what Theorem 2 proves).

*Optional.* (a) Question 3 of Nacu and Peres (uniformly bounded k-th moment if and only if f has k continuous derivatives?) has the answer no: by Corollary D a uniformly bounded k-th moment forces f^{(2k−1)} to be locally Lipschitz in (0,1), so C^k is not sufficient. (The answer "no" is already contained in Long's Theorem 2.1: take ½+c|x−½|^β with k < β < 2k, β not an even integer.) (b) The remark in Section 4.
(c) The criterion with a stopping rule (2 of Theorem 1) explains the ranking to a probabilist; one sentence on the sheet would help.

*Outdated places in the paper `paper/factory-moments`* (not changed by me): last sentence of the abstract, "Scope" in Section 1, Section 7.5 ("What remains open is an answer in the form expected in [HNP]"), and the sentence after Theorem 7.6 that the case κ = 2α is not known.

## 6. Novelty and credit

- *Theorem 1:* **new as far as I can tell.** Searches on 22 December 2026, 04:20–04:50 PT: arXiv ("Bernoulli factory", "Bernoulli factories", "new coins from old", "dice enterprise", unknown bias, sequential unbiased estimation: 47 papers, all titles read), the server of Long's preprint (still version 1; his three other texts on factories treat other questions), the 17 works citing the source in one index and the 11 in another (all titles read). The papers on factories of Łatuszyński and others (2011), Mendo (2019), Morina, Łatuszyński, Nayar and Wendland (2022), Niazadeh, Paes Leme and Schneider (2021, 2022), Paes Leme and Schneider (2022, 2026), Paes Leme and Niazadeh (2026), Koskela and others (2025) contain no criterion for moments (full texts searched for smoothness and moments; Mendo computes E_pN for power series and proves E_pN ≥ f'(p)²p(1−p)/(f(p)(1−f(p))) for fast factories). Two manuscripts of 10 December 2026 (Z. He; removed from their repository) concern tosses fixed in advance and Conjecture 34 of the source; the second says that it does not settle "the separate finite-moment characterization problem".
- *Inside the project:* the first complete characterization (majorants) is Section 5 of `deep_check_N186_B.md`. Section 6 of `constructor_A.md` is that construction, correctly attributed. Section 7 is a different treatment of the end points. The conditions 3 and 4 without a stopping rule are new here.
- *Theorem 2:* in substance Long, Theorem 2.5 (not (U)) and Proposition 2.7 (not (P)); correctly attributed. New: disjoint bumps, the sharp factor for (P), a proof of one page.
- *C* is Long's Theorem 2.1 and Proposition 2.4 in another form (fix 1). *D* is an elementary consequence of it; for α = 1 differentiability is the theorem of Abraham quoted on the sheet.
- *E, F:* E for small total height is Proposition 7.9 of the project's paper. F is new.
- The mechanism of the ranking is the law of the iterated logarithm for one-sided tests (Farrell 1964), cited.

## 7. Wording that I accept for the sheet

> *Our progress:* solved: complete characterization, for every α > 0, of the functions f:[0,1]→(0,1) that have a factory with sup_p E_pN^α < ∞, and of those with E_pN^α < ∞ for every p. The criterion uses the errors of local polynomial approximation with the step Δ_n(p) of the source and the behaviour of f at 0 and 1; it contains a free ranking of the scales. It is not a condition of Besov or Triebel–Lizorkin type in the usual sense: B^{2α}_{∞,1} is sufficient and not necessary; B^{2α}_{∞,∞} and, inside (0,1), F^{2α}_{∞,1} are necessary and not sufficient.

> **Theorem.** (Statement (1), (2) as in Section 13 of `constructor_A.md`; correct as printed there.)

> *Explicit conditions.* With windows |ϑ(y)−ϑ(p)| ≤ Hn^{−1/2} (no ranking) condition (2) is necessary for every H, but not sufficient, not even for the pointwise property. With the natural ranking π_{m,y}(n) = 1+log₂(m/n) it is sufficient, but not necessary. So the choice of the ranking matters only within an iterated logarithm.

> *What remains open:* a criterion without a free choice, for example a simple formula for the best ranking.

## 8. The five weakest points, and why they hold

1. *Lemma 5.1, Step 2.* A possible early stop at time k must be paid by a loss of undecided mass at y between k/t_k and k, and on each level the total loss is at most log 2. Everything depends on (3.2). Numerics: Section 3.
2. *Theorem 6.1, Step 3.* The function that is left after i stages is smooth on the scale where M_n(p) crosses u_i, because all earlier stages have stopped long before (first range) or have stopped with overwhelming probability (second range). The gap between k_* and m comes from (R1) and from the factor B^{1/2}.
3. *Lemma 3.2 near the end points with β > 0.* The comparison function v^β(nv)^{−γ} is reproduced by the iteration because (nv)^{γ2^{−k}} is bounded.
4. *(T3) with arbitrary widths.* If x and p are far apart compared with the window at time k, one goes to the earlier time k' ~ k/ξ², where even the smallest width s₀ covers the distance. The price 4^{iα} is paid by the Gaussian factor.
5. *(U) near the end points for α > 1.* After the division by a(p) ~ p the function g has only the order β = α−1; the cost a(p)Σ_{n≤1/v}n^{α−β} is bounded because a(p) ≤ Cv^{α−β}.
