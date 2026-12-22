Curated by Paata Ivanisvili

# Hostile audit A — zygmund-exponent-3 (problem N133, the exponent β* in the quantitative Zygmund theorem)

Tuesday 22 December 2026. First version: 06:45 PT, md5 `1f8a520e5ab945861429c50e597fee99` (its header said 07:05 PT, which was wrong). Final version: see the last line. Sections 1–7 are unchanged since the first version, except for this paragraph; corrections to them are collected in Section 11. A second reader works with the text of Sections 3–5 of the first version.

Audited file: `constructor_A.md`, md5 `f2ae08215dd116bb0e21ab52291aaee9` (this is the md5 in `MAIN_READY.txt`, 06:18 PT; the order of this audit named the earlier md5 `349401d7b67ba886fe673ddf8fb2ceb6`). Read before: sheet N133, `paper/zygmund-exponent` (Sections 5, 7, 8), `targets/hadamard-log-power/audit_hostile_A.md` (Section 7). I did not open any `blind_*` file of this folder. Notation of the target: 𝕋 = ℝ/ℤ, C(E,Λ), R(Λ), arc-set, θ-thin gap, cl_θ, M_θ.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Lemma 1 (growth of arc-sets without θ-thin gaps) | **VALID.** Every step recomputed (Section 2). This is the content of the pass. |
| Theorem 2 (β* = optimal exponent in THL) | **VALID as a formal equivalence, but TRIVIAL as stated.** THL for *all* arc-sets contains the original inequality at once, with the same constant: add to F a set of arcs of arbitrarily small measure whose θ-closure is 𝕋 (Section 3). Lemma 1 is not needed, and nothing is said about thin gaps. |
| Proposition 4 (dense form) | **VALID, with the same defect.** THL^ε_β is the inequality for *all* pairs F ⊂ H with \|H∖F\| ≤ ε\|F\|, no gap condition (Section 3). |
| Corollary 3 | **VALID WITH FIXES** (the hypotheses of the cited theorem have to be named, F4). |
| Interpretation: "the exponent is decided by thin gaps alone", "thin gaps are the only obstruction", "THL is necessary *and* sufficient" as progress (Status (2), (3); §4.6, items 2–4; MAIN_READY items 2, 3; proposed sheet text, (b), (c), "Consequence") | **NOT SUPPORTED** by Theorem 2 and Proposition 4 as stated. Repaired in Section 4 (**Proposition B, mine**): a version in which the filled holes really are deep inside a set of high density; its proof needs the growth step of Lemma 1. |
| "THL is open even for periodic positions when L ≫ n" (ledger 8; §7, third bullet and instance (a); last sentence of the proposed sheet text) | **INVALID.** For L ≤ n^{2−c} the bound printed in the paper already gives an exponent below 2, and for any number of levels the exponent is 1 up to a logarithm (**Proposition A, mine**, Section 5). |
| §5 (heuristics), §6 (numerics) | Labelled as evidence; correct as such, one omission (F6). |

**Overall: VALID WITH FIXES for Lemma 1; Theorem 2, Proposition 4 and the "Consequence" must not go on the sheet in the present form.** The status of N133 stays *partial*. Propositions A and B are the auditor's and need a second reader before they are recorded.

## 2. Line-by-line check

**Facts (F1)–(F3).** They are Steps 4 and 1 and the bathtub argument on the sheet; hypotheses as stated there. In (F1) the subspace depends on E′, hence on the tuple of shifts; (F2) asks for a unit vector for each tuple separately, so this is allowed. In (F3) a trigonometric polynomial with non-constant |f|² has finite level sets, so F exists; correct.

**§4.1.** (a) Every component is counted at two gaps (also for one component), so 1 − |G| > 2θ|G|: correct. (b) Correct. (4.0): if g ⊄ G′, then G′ (closed) misses an open part of g, c̃ ends in g̅, the gap of G′ that starts there ends at or before the left end of c′ because c′ ⊂ G′; so g̃ ⊂ g. Case g̃ = g̃′: neighbours are c̃, c̃′ and |g̃| ≤ θ(ℓ_c + ℓ_{c′}) ≤ θ(ℓ_{c̃} + ℓ_{c̃′}). Case g̃ ≠ g̃′: disjoint in g, so |g̃| ≤ θℓ_c or |g̃′| ≤ θℓ_{c′}. One component (c = c′) and c̃ = c̃′ (G′ with one component, then g̃ = g̃′ and |g̃| ≤ 2θℓ_{c̃}): correct. (c), (d) follow; also tested by machine, 6000 random integer configurations (`code_audit_A/combinatorics.py`).

**§4.2 (Lemma 1).**
- φ is a finite sum of indicator functions of {δ ≤ ℓ_c/8}, so it is left-continuous, and δ* exists; both halves of (4.1) hold (components of length exactly 8δ* are counted in both).
- E′ ⊃ [a_c, b_c − 4δ*] for ℓ_c ≥ 8δ* and every tuple in [0,4δ*]; |E′| ≥ |G|/4; dim V ≤ 16R/|G|, an integer, so ≤ n < n + 1.
- κ² = 8(n+1)²I/|G| is correct (one factor n + 1 could be saved); κ² ≤ (n+1)³I/2 from 1/|G| ≤ (n+1)/16.
- The arcs J_c^±: 2h_c ≤ θδ* ≤ δ*; at least half in G; pairwise disjoint, because a gap g between c and c′ satisfies |g| > θ(ℓ_c + ℓ_{c′}) ≥ 2(h_c + h_{c′}). With one component the two arcs meet only if |g| ≤ 2h_c ≤ θℓ_c, excluded. Correct on the circle.
- Gain: Σ_c 2h_c = θΣ_c min(ℓ_c, δ*) ≥ θΣ_{ℓ_c ≤ 8δ*}ℓ_c/8 ≥ θ|G|/16. Machine check: smallest gain 0.097·θ|G|, smallest |E′|/|G| = 0.2502.
- Passage to all f ∈ L²_Λ: both sides are L²-continuous and G₁ does not depend on f. Correct.

**§4.3.** (i) ⇒ (ii) trivial. Chain, stopping (|G_i| ≤ 1/(1+2θ)), geometric sum Σq^{−i} = (16+θ)/θ ≤ 17/θ, A_R ≥ 0, B_R ≥ 1: correct. **§4.4**: correct, see F4. **§4.5**: one filling adds at most 2θ|H| ≤ (ε/4)|H|, one stage at most (ε/2 + ε/4 + ε²/8)|H_j| ≤ (7/8)ε|H_j|, sum ≤ 3/ε: correct (machine check: 0.58·ε|H_j|).

## 3. Theorem 2 and Proposition 4 are tautologies

**Observation.** *For 0 < θ ≤ 1/16 and η > 0 there is an arc-set D with |D| ≤ η and cl_θ(D) = 𝕋.* Take 𝕋 minus an open arc g with |g| = 2θ(1 − |g|). Remove from every arc its open middle part of relative length θ/(1+θ), and repeat this L times. Every gap made in the last generation has length θ times the sum of its two neighbours, so it is θ-thin; filling the last generation gives the set of generation L − 1, and so on (monotonicity, §4.1(c)); at the end g is θ-thin. And |D| = (1+θ)^{−L}(1+2θ)^{−1}.

**THL_β ⇒ (i) in three lines, with B_R = A_R and without Lemma 1.** Let f be a trigonometric polynomial in L²_Λ, E measurable with |E| = μ > 0. Take a compact K ⊂ E and an arc-set F ⊃ K with |E∖K| ≤ η, |F∖K| ≤ η, and D as above. Then cl_θ(F ∪ D) = 𝕋 by monotonicity, and THL_β for F ∪ D gives
‖f‖² ≤ exp(A_R|F ∪ D|^{−β})∫_{F∪D}|f|² ≤ exp(A_R(μ − η)^{−β})(∫_E|f|² + 2η‖f‖²_∞).
Let η → 0, then use density of the polynomials. ∎

**The same for the dense form.** Let F ⊂ H be *any* arc-sets with |H∖F| ≤ ε|F|. Let D ⊂ H be the union of the sets above built in the components of H (or in 𝕋), |D| ≤ η. For F′ = F ∪ D we have F′ ⊂ H ⊂ cl_θ(D) ⊂ cl_θ(F′) and |H∖F′| ≤ ε|F′|. So THL^ε_β applies to (F′,H), and η → 0 gives ∫_H|f|² ≤ exp(A′_R|F|^{−β})∫_F|f|². Hence THL^ε_β says: *one may enlarge any F to any H with |H| ≤ (1+ε)|F| at this cost.* Iterating over any chain F = H₀ ⊂ H₁ ⊂ … with |H_{j+1}| = min(1, (1+ε)|H_j|) gives (i) with B_R = (1 + 1/ε)A′_R. This is the scheme of Nazarov's proof (enlarge the set step by step), and it does not mention gaps.

So the statements are true, but "β* is the optimal exponent in the thin-gap inequality" is not a reduction: the class of all arc-sets, with the closure iterated through arbitrarily many scales, contains every set up to arbitrarily small measure. In particular the conclusions "all other multi-scale structure costs at most the exponent 1" and "the whole question lives on arc-sets with a small proportion of thin holes" do not follow. (Exact check with rational arithmetic: `code_audit_A/dust.py`, 300 random F ⊂ H.)

The same remark explains §4.6, item 3: "the factor log 2K can be dropped iff THL_1" is the statement "iff it can be dropped".

## 4. Repair: a reduction that is not a tautology (auditor's; second reader needed)

For an arc-set F and 0 < η < 1 let
D_ηF = {x ∈ 𝕋 : there is s ∈ (0, ½] with |[x−s,x]∖F| ≤ ηs and |[x,x+s]∖F| ≤ ηs}:
the points at which F has density at least 1 − η *on both sides at a common scale*. It is a finite union of intervals and contains the interior of F. For η < ½ a covering by arcs [x−s,x+s] of multiplicity at most 2 gives |D_ηF∖F| ≤ (2η/(1−2η))|F|. Sets of small measure do not help here: for fixed F and arc-sets D with |D| → 0, |D_η(F∪D) ∖ D_ηF| stays small outside an O(|D|/η)-neighbourhood of D and of the end points of F up to replacing η by 2η; for an arc F of length less than ½, D_ηF is the arc F itself.

**Proposition B.** Let 0 < η < 1 and β ≥ 1. The following are equivalent.
(i) For every R there is B_R with log C(E,Λ) ≤ B_R|E|^{−β} for all Λ with R(Λ) ≤ R and all measurable E, |E| > 0.
(iii) For every R there is A_R with ∫_{D_ηF}|f|² ≤ exp(A_R|F|^{−β})∫_F|f|² for all Λ with R(Λ) ≤ R, f ∈ L²_Λ and all arc-sets F.
Moreover (iii) implies (i) with B_R = (C/η)(A_R + R), C absolute. So β* is the optimal exponent for filling holes around which the set has density ≥ 1 − η on both sides at a common scale, for every fixed η.

*Proof.* (i) ⇒ (iii) is trivial. Assume (iii); we may take A_R ≥ 0. Put γ = η/288. As in Section 3 it suffices to bound ‖f‖² by ∫_F|f|² for arc-sets F ≠ 𝕋.

*Growth step.* We construct an arc-set F₁ ⊃ F with F₁ = 𝕋 or |F₁| ≥ (1+γ)|F| and ∫_{F₁}|f|² ≤ exp(A_R|F|^{−β} + C₁R/|F|)∫_F|f|², C₁ absolute. Let H be the closure of the interior of F ∪ D_ηF; it contains F and differs from F ∪ D_ηF by a finite set. By (iii), ∫_H|f|² ≤ 2exp(A_R|F|^{−β})∫_F|f|² (the factor 2 is absorbed by C₁).
- If |F| ≥ 1 − η/2, then x ∈ D_ηF for every x (take s = ½), so H = 𝕋. Put F₁ = H.
- If |H| ≥ (1+γ)|F|, put F₁ = H.
- Otherwise |F| < 1 − η/2, |H∖F| < γ|F| and |H| < (1+γ)(1−η/2) < 1. Let c = [a_c,b_c] be the components of H, ℓ_c their lengths, and δ* the median scale of H as in (4.1): the components with ℓ_c ≥ 8δ*, and those with ℓ_c ≤ 8δ* ("short"), have total length ≥ |H|/2. The paragraph "Relations between shifts" of the target does not use thickness; so with n = ⌊16R/|H|⌋ and every tuple s₀,…,s_n ∈ [0,4δ*] there is a unit vector a with ‖Σa_kv_{s_k}‖² ≤ 8(n+1)²|H|^{−1}∫_H|f|². For short c put h_c = ℓ_c/16 ≤ δ*/2, J_c⁻ = [a_c−h_c, a_c+h_c], J_c⁺ = [b_c−h_c, b_c+h_c]. These arcs have length at most δ* and at least one half of each lies in H. Let U be their union. A subfamily has the same union and multiplicity at most 2. So (F2) gives ∫_U|f|² ≤ C^n∫_H|f|² for polynomials, hence for all f ∈ L²_Λ. Put F₁ = H ∪ U.
 *Claim: |U∖H| ≥ γ|H|.* Suppose not. Let ĉ = [a_c−h_c, b_c+h_c] for short c. If |ĉ| ≥ 1 for one c, then H ∪ U = 𝕋 and |U∖H| = 1 − |H| ≥ η/2 − γ ≥ γ. Otherwise choose a subfamily 𝒮 of the arcs ĉ with the same union and multiplicity at most 2. The union lies in H ∪ U and has measure at least |H|/2. So Σ_𝒮|ĉ| ≥ |H|/2 and Σ_𝒮|ĉ∖F| ≤ 2(|U∖H| + |H∖F|) < 4γ|H|. Hence |ĉ∖F| ≤ 8γ|ĉ| = 9γℓ_c for some c ∈ 𝒮. Let g be the gap of H to the right of c, s = h_c/2 = ℓ_c/32 and x ∈ g with x ≤ b_c + s. Then [x−s,x+s] ⊂ ĉ, and |[x−s,x]∖F|, |[x,x+s]∖F| ≤ 9γℓ_c = 288γs = ηs. So x ∈ D_ηF for all x in an interval of positive length in g, and this interval belongs to H: a contradiction.
 So |F₁| ≥ (1+γ)|H| ≥ (1+γ)|F|.

*Iteration.* F = F₀ ⊂ F₁ ⊂ … with |F_i| ≥ (1+γ)^i|F|. As |F_i| ≤ 1, the process ends, and it ends with 𝕋. The exponents add up to at most (A_R + C₁R)|F|^{−β}Σ_i(1+γ)^{−i} ≤ (289/η)(A_R + C₁R)|F|^{−β}. ∎

*Remarks.* (1) Here the growth step is needed: for an arc F the inequality (iii) is empty. (2) The step uses the median scale and (F2) of Lemma 1; Lemma 1 itself (thick sets) is the case in which no short component has a crowded neighbourhood. (3) For small η the filled part is at most 3η|F|, so this is an honest dense form. (4) In words for the sheet: *what is missing for β* < 2 is to fill holes in regions where the set has density close to one on both sides; everything else costs only the exponent 1.*

## 5. The periodic case with any number of levels (auditor's; second reader needed)

The report calls it open "even for periodic positions when L ≫ n (for example n² levels with ρ_j = n^{−2})". First, Remark 5.10(1) of `paper/zygmund-exponent` prints, for every L, log C ≤ O((R/μ)log(2R/μ)) + L log(3n²). So for L = n^γ, 1 < γ < 2, the exponent γ < 2 is known, and "open with every exponent below 2 at L ≫ n levels" is false already for this reason. Second:

**Proposition A.** There are absolute constants c₀, C > 0 with the following property. Let 1/d₁ ∈ ℕ, M ≥ 1, Md₁ ≤ 1, Q ≥ 2, L ≥ 1, d_j = d₁Q^{1−j}, I = [0,Md₁). For 1 ≤ j ≤ L let P_j be 𝕋 without a hole in every d_j-cell; the hole consists of r_j ≥ 1 consecutive d_{j+1}-cells and has the same place in every d_j-cell (the place may depend on j). Let ρ_j = r_j/Q, E = I ∩ P₁ ∩ … ∩ P_L, μ = |E|, R(Λ) ≤ R, n = ⌊8R/μ⌋. Assume
Σ_jρ_j ≤ 1, max_jρ_j ≤ c₀/n, d₁ ≤ c₀μ, and n·#{g ≤ n : g divides Q} ≤ c₀Q.
Then log C(E,Λ) ≤ C(R/μ)log(2R/μ), whatever the number L of levels.
(The last condition holds if Q ≥ n²/c₀, in particular if ρ_j ≤ c₀/n² for one j, since ρ_j ≥ 1/Q; it also holds if Q ≥ C_εn^{1+ε}.)

*Proof.* Take c₁ = 1/64, c₀ = 2^{−13}. We have |I|∏(1−ρ_j) = μ, so |I| ≤ e²μ. Note n ≥ 8, Q ≥ n/c₀. Write P_{>s} = ∩_{j>s}P_j (𝕋 for s = L).

*Batches.* Divide 1,…,L into consecutive batches B = {p+1,…,s}, each chosen as long as possible with Σ_{j∈B}ρ_j ≤ c₁/n. As ρ_j ≤ c₁/(2n), every batch but the last has sum ≥ c₁/(2n); so there are q ≤ 1 + 2n/c₁ batches. For one batch let D = d_{p+1}, λ = d_{s+1}, b = s − p, so D = Q^bλ; let N = ⌊c₁Q^b/n⌋ (so N ≥ c₁Q^b/(2n) ≥ 1) and t = lλ with N/2 ≤ l ≤ N. Then nt ≤ c₁D.

*(1) One relation, taken from E itself.* P_{>s} is λ-periodic, so the finer levels do not see the shifts kt. If x ∈ E and x + kt ∉ E for some 1 ≤ k ≤ n, then either x lies within c₁D of the right end of a component of W = I ∩ P₁ ∩ … ∩ P_p, or x + kt ∈ W ∩ P_{>s} lies in a hole of a level j ∈ B. W is a union of D-cells and has at most 1 + Σ_{j≤p}|I|/d_j components, so the first set has measure ≤ c₁(D + 2|I|/Q) ≤ c₁μ. The second has measure ≤ Σ_{k≤n}Σ_{j∈B}ρ_j|W|·|P_{>s}| ≤ c₁|W||P_{>s}| ≤ 2c₁μ. So |∩_{k≤n}(E−kt)| ≥ μ/2, and by (F1), as in the target, there is a unit vector a = a^{(t)} ∈ ℂ^{n+1} such that g_t = Σ_ka_kf(·+kt) satisfies ‖g_t‖² ≤ κ² = 4(n+1)μ^{−1}∫_E|f|². Let k₁ = k₁(t) be an index with |a_{k₁}| maximal; |a_{k₁}|² ≥ 1/(n+1). Hence, almost everywhere,
(5.1) |f(x)|² ≤ (n+1)[(n+1)|g_t(x−k₁t)|² + Σ_{0<|m|≤n}|f(x+mt)|²].

*(2) Most steps jump out of all holes of the batch.* Let J ⊂ I be an interval that is a union of D-cells, J′ the interval J without its first and last D-cell, and x ∈ J′ ∩ P_{>s} a point in a hole of the batch. *Claim: for at least half of the integers l ∈ [N/2,N], x + mlλ ∈ J ∩ P_B ∩ P_{>s} for all 0 < |m| ≤ n*, where P_B = ∩_{j∈B}P_j. Membership in J and in P_{>s} is clear. Fix j ∈ B, let w_j = ρ_jQ^{s+1−j} and D_j = Q^{s+1−j} be the length and the period of the level-j holes in the unit λ, and count the pairs (m,l), 1 ≤ m ≤ n, with x + mlλ in a level-j hole (m < 0 is the same).
 – *The hole that contains x, and the first hole to the right.* Since w_j ≤ ρ_jQ^b ≤ N/16 (ρ_j ≤ c₁/(32n)), ml ≥ N/2 leaves the hole that contains x. If the first hole to the right begins at distance y (unit λ), it is met only for y/N ≤ m < 2(y+w_j)/N; for y < w_j there is no such m ≥ 1, and for y ≥ w_j these m lie in [y/N, 4y/N), where Σ1/m ≤ 1 + log 4. For each m at most w_j/m + 1 values of l are bad. Together at most 2.4w_j + n pairs; none if b = 1 and x lies in a level-j hole, because then the other holes are farther away than c₁D.
 – *Further holes, j < s.* For given m there are at most mN/D_j of them, each with at most w_j/m + 1 bad l: at most nρ_jN + n²N/D_j pairs, and D_j ≥ Q².
 – *Further holes, j = s, b ≥ 2.* Use all holes of level s at once: x + mlλ is in one of them iff ml lies in a set of r_s consecutive residues modulo Q (up to a shift by x), which happens for at most r_s + gcd(m,Q) values of l in every period of length Q; since N ≥ 4Q, at most (N/Q)(r_s + gcd(m,Q)) values of l in [N/2,N]. And Σ_{m≤n}gcd(m,Q) ≤ n·#{g ≤ n : g | Q} ≤ c₀Q. So at most nρ_sN + c₀N pairs.
 Sum over j ∈ B and both signs of m, and divide by N/2, a lower bound for the number of l: the bad proportion is at most
 4c₁ + 4c₀ + 8n²/Q² + 10·max_jρ_j·Q^b/(N/2) + 4nb/N·1_{b≥2} ≤ 4c₁ + 4c₀ + 8c₀² + 40c₀/c₁ + 8c₀²/c₁ < 0.38 < ½
 (Σ_jw_j ≤ 2max ρ_j·Q^b; for b ≥ 2, 4nb/N ≤ 8n²b/(c₁Q^b) ≤ 16c₀²/c₁). For b = 1, x lies in a hole of the only level and there are no bad l at all.

*(3) Filling one batch.* Suppose A ⊃ J ∩ P_{>p}. Let G = (J′ ∩ P_{>s})∖P_B. For x ∈ G average (5.1) over the good l, for which all points x + mt lie in J ∩ P_{>p} ⊂ A, and integrate over G:
∫_G|f|² ≤ 2(n+1)²κ² + 4n(n+1)∫_A|f|².
And A ∪ G ⊃ J′ ∩ P_{>s}, which is the hypothesis for the next batch (J′ is a union of λ-cells).

*(4) All batches.* Start with A = E, J = I. After q batches, with X = 1 + 4n(n+1), the set contains J_q ⊃ I′ = [2d₁, Md₁ − 2d₁) and
∫_{I′}|f|² ≤ X^q(1 + 8(n+1)³/μ)∫_E|f|² ≤ exp(Cn log 2n)∫_E|f|².
|I′| ≥ μ − 4c₀μ ≥ μ/2, and log C(I′,Λ) ≤ CR/μ for one arc by the sheet. As n ≤ 8R/μ, this proves the proposition. ∎

*Remarks.* (1) The relation comes from E for every batch, and (5.1) has only polynomial losses; so the filling of one batch costs a power of n, not e^{Cn}, and thinner holes at more levels are not worse. (2) There are at most n/c₀ levels with ρ_j > c₀/n; for them the step of Theorem 5.8 of the paper (ρ ≤ 1/(n+1), 4 | ρQ) also costs a power of n. So I expect the bound for all periodic sets of this kind with ρ_j ≤ 1/(n+1), Σρ_j ≤ 1; I have not written this out. (3) The example "n² levels, ρ_j = n^{−2}": Q ≥ n², and the last hypothesis holds for large n if Q = n², since the number of divisors is n^{o(1)}. (4) Machine check of the counting step (2) with exact integers: `code_audit_A/periodic_batches.py`; with the hypotheses the worst proportion of good steps was 0.93, for Q = n², ρ = n^{−2} (n = 128, 256) it was 0.93 as well.

So the simplest instances that remain are those with *irregular* positions (instance (b) of §7, Problem 8.4 of the paper).

## 6. Required fixes

- **F1.** Theorem 2, Proposition 4: say that THL and THL^ε for all arc-sets contain the original inequality trivially (Section 3), and withdraw the interpretation (list in Section 1). Either replace them by Proposition B after a second check, or record only Lemma 1.
- **F2.** Withdraw "open even for periodic positions" at all places: ledger row 8, §7 third bullet and instance (a), "Evidence for THL_1 … the periodic case with L ≤ n levels" (true, but now any L), last sentence of the sheet text.
- **F3.** Status (1): "a set-by-set form of the doubling lemma (ML1) … for all such sets". Precisely: the relative form of (ML1) (Remark 7.2 of the paper), without the logarithm, for the sets without θ-thin gaps. (ML1) itself is a statement about D_R(μ), the supremum over all sets.
- **F4.** Corollary 3, periodic sets: name the hypotheses of Theorem 5.8 and Corollary 5.9 of the paper (one relative size ρ ≤ 1/(n+1) at all levels, 4 | ρQ, (1−ρ)Q even, d₁ < μ/2, M ≥ 8, L ≤ n). The set there is a union of half-open intervals; add the end points.
- **F5.** §4.6, item 1 is right, but it should say where thickness is used: only for the disjointness of the arcs J_c^±, that is, for the gain.
- **F6.** §6: `run_0.05.txt` also shows that all three Cantor sets *beat* the arc for the Erdős–Turán set S₂₃ at μ = 0.05 (3.91, 4.14, 4.22 against 3.39 for −log λ_min). The report mentions the Cantor sets only for the Mian–Chowla set, where they lose. Add this (it is the same finite-size effect as in the second bullet).

## 7. Novelty

- Lemma 1: new as far as I can tell (search of 22 December 2026, Section 8). It is a short consequence of Steps 1 and 4 of the proof on the sheet and of the growth at the median component length; the median choice is credited correctly.
- Theorem 2 and Proposition 4: no novelty; formal equivalences.
- Propositions A and B: not found in the literature; A extends Corollary 5.9 of `paper/zygmund-exponent` (L ≤ n levels) to any number of levels under other side conditions.
- β* itself: no paper improves 1 ≤ β* ≤ 2.

## 8. Literature search

22 December 2026, 06:44–06:50 PT. Eight web searches (quantitative Zygmund theorem and B₂ spectra; Remez and Turán type inequalities and thin gaps; Λ(p)-sets; spreading lemmas; propagation of smallness on porous sets); nine queries to the arXiv interface, sorted by date (metadata only; three of them gave no hits); OpenAlex: the eight works that it lists as citing Kovrizhkin (2003), and four searches from 2023 on; Crossref: two searches from 2024 on. I read the lists and the abstracts or excerpts, and searched the text of the four papers marked * for the relevant statements; I did not read any of them completely.

Nearest results:
- Kovrizhkin, J. Math. Anal. Appl. 288 (2003): exponent 2 with a logarithm; already on the sheet.
- *Saucedo and Tikhonov, arXiv:2603.21950: quotes Nazarov's theorem with an unspecified constant C(|E|,N); already on the sheet.
- *Nazarov, Nishry and Sodin, arXiv:1301.0529, Lemma 2.3 ("spreading lemma", after Nazarov 1993): the set grows by ½|(E+nτ)∖E| at the cost (Cn³/|(E+nτ)∖E|²)^{2n+1}. This is the nearest relative of Lemma 1. There the gain is the measure of the part of a translate outside E, and a logarithm of the gain enters the cost; Lemma 1 gains a fixed proportion at the cost e^{Cn}, for unions of arcs without thin gaps.
- *arXiv:2606.24823 (June 2026; a proof of the Turán–Nazarov inequality for measurable sets) and *arXiv:2607.17505 (July 2026; Turán–Nazarov inequality for sets of fractional dimension): a fixed number of frequencies, not B₂ spectra; no statement on gaps.
- Borichev, Nazarov and Sodin, arXiv:math/0301217 ("polynomial spreading lemma"): algebraic polynomials.

I found no improvement of 1 ≤ β* ≤ 2, no growth lemma in terms of the lengths of gaps and components, and nothing on periodic holes for these spectra.

## 9. Wording accepted for the sheet

**(W1) Growth lemma.** "There is an absolute constant C with the following property. Let 0 < θ ≤ 1/16, and let G ≠ 𝕋 be a finite union of closed arcs such that every component g of 𝕋∖G satisfies |g| > θ(|c| + |c′|), where c and c′ are the components of G next to g (c = c′ if G is one arc). Then there is a finite union of closed arcs G₁ ⊃ G, depending only on G and θ, with |G₁| ≥ (1 + θ/16)|G| and ∫_{G₁}|f|² ≤ e^{CR(Λ)/|G|}∫_G|f|² for every Λ with 1 ≤ R(Λ) < ∞ and every f ∈ L²_Λ." New as far as we can tell; a short consequence of Steps 1 and 4 of the proof of the power 2 on the sheet and of growth at the median length of the components.

**(W2) Thin gaps, known cases.** "Let cl_θ(F) be the set that is obtained from a finite union of closed arcs F by filling all gaps with |g| ≤ θ(|c| + |c′|) and repeating this until no such gap is left. Then ∫_{cl_θ(F)}|f|² ≤ e^A∫_F|f|² with A = CR²/|F|²; with A = C(R/|F|)log(2K) if F has at most K components; and with A = C(R/|F|)log(2R/|F|) if F is the closure of a periodic Swiss-cheese set that satisfies: central holes of one relative size ρ ≤ 1/(n+1) at every level, n = ⌊8R/|F|⌋; ρQ ∈ 4ℕ and (1−ρ)Q even, where Q is the ratio of consecutive scales; d₁ < |F|/2 for the coarsest scale d₁; an arc of M ≥ 8 cells of length d₁; at most n levels." These are not new: ∫_{cl_θ(F)}|f|² ≤ ‖f‖², so they repeat the bounds for C(F,Λ) that are already on the sheet.

**(W3) The equivalence, only as a remark.** "The inequality of (W2) with e^{A_R|F|^{−β}} for *all* finite unions of arcs F is only another form of log C(E,Λ) ≤ A_R μ(E)^{−β}: to every F one can add a finite union of arcs of arbitrarily small measure whose θ-closure is 𝕋." No statement that β* "is reduced to" or "is decided by" thin gaps.

**(W4) What is open.** "By the lemma, growth by a fixed proportion at the cost e^{CR/|G|} is in question only for sets with thin gaps. We do not know how to fill thin gaps at many scales with an exponent below 2." No statement that the periodic case is open for L ≫ n levels.

**(W5) Only after a positive second reading:** Propositions A and B as stated in Sections 5 and 4 with the corrections of Section 11, marked "checked by a second reader, not reconstructed independently".

## 10. Code

All in `code_audit_A/`, evidence only; no verdict depends on it. `combinatorics.py/.out`: closure, Lemma 1, stages of §4.5 (exact integers). `dust.py/.out`: Section 3 (exact rationals). `periodic_batches.py/.out`: the counting step (2) of Section 5 (exact integers, random sampling of points and steps). `growth_general.cpp/.out`: the claim |U∖H| ≥ γ|H| in the growth step of Section 4, for sets of cells on a circle with 4096 cells, 1500 random sets for each of η = 1/2, 1/4, 1/16; no violation, smallest value of max(|H∖F|/|F|, |U∖H|/|H|) equal to 34.9γ. (A run with 16384 cells was stopped by a time limit after η = 1/2; smallest value 36.7γ.)

## 11. Corrections to the first version

None of them changes a verdict or a proof.
- **Section 4, second paragraph, "Sets of small measure do not help here …".** Replace the sentence by the following precise statement. *For all arc-sets F and D, |D_η(F∪D) ∖ D_{2η}F| ≤ (4/η)|D|.* Proof: let x ∈ D_η(F∪D) with the scale s. If |D∩[x−s,x]| ≤ ηs and |D∩[x,x+s]| ≤ ηs, then x ∈ D_{2η}F. Otherwise |D∩[x−s,x+s]| > ηs, half of η times the length of this arc; cover a compact part of the set of these x by such arcs with multiplicity at most 2. So adding a set of small measure, which makes the θ-closure equal to 𝕋 in Section 3, changes D_η only on a set of small measure.
- **Same paragraph, last sentence.** "For an arc F of length less than ½, D_ηF is the arc F itself" is false for η close to 1. Correct: for an arc F with |F| < 1 − η, D_ηF is the interior of F. (If x lies in the gap or is an end point of F, the two conditions give |𝕋∖F| ≤ 2ηs ≤ η.)
- **Section 4, remark (3):** "for small η" means η ≤ 1/6. **Remark (2):** delete the second half ("Lemma 1 itself … neighbourhood"); it is only a way of speaking.
- **Section 5, step (2), last display:** the last term of the middle expression is 16c₀²/c₁ (as in the explanation below it), not 8c₀²/c₁. The sum is still < 0.38.
- **Section 5, remark (4):** the proportion for Q = n², ρ = n^{−2} was 0.97 at worst for n = 128 and 0.93 for n = 256. These two runs are outside the hypotheses with the constant c₀ = 2^{−13}.
- **Section 6, F4:** add that the holes are central (Definition 5.1 of the paper) and that Theorem 5.8 itself needs only M ≥ 3 and any L; M ≥ 8 and L ≤ n are the hypotheses of Corollary 5.9.

Final version: 07:09 PT.
