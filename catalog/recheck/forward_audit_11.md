Curated by Paata Ivanisvili

# Forward audit 11: N186, N188, N196

FINAL VERSION, 15:48 PT, 22 December 2026 (started 15:26 PT, first version 15:39 PT). Hostile reading of entries that are counted as "solved here". None of the three problems is own earlier work of this reader.

| Problem | Verdict | Question fully answered? | Audit / blind files | Own attack, one line | Text changes |
|---|---|---|---|---|---|
| N186 | **KEEP, TEXT** | Yes, "if and only if", in both readings (sup over p; every p), for every α > 0 and all f:[0,1]→(0,1). The condition contains a free choice (rankings); sheet head, `our_status` and README row say so | `audit_hostile_A.md` (VALID); `blind_reconstruction_B.md` (Theorem 1 complete: necessity level 1, sufficiency level 2); `blind_reconstruction_A.md` (all the rest). Theorem not changed since. Corollary F(b): one check only, and the sheet says so; second proof in the annex below | Polynomials, x^β at 0, cusps, kinks, B^{2α}_{∞,1}, one sequence of bumps (direct proof, annex): no contradiction | Credit to C. D. Long is incomplete on the sheet and in the paper (T1, T4); T2, T3, T5 small; T6, T7 optional |
| N188 | **KEEP** | Yes, "no", for the two literal readings (N1), (N2) of "without resonance". Open for (N3); sheet head, `our_status` and README row say so | `audit_hostile_A.md` (VALID); `blind_reconstruction_A.md` (level 1, Theorems 1–3); `blind_reconstruction_A2.md` (level 1, second part). Not changed since | All constants recomputed; in example (3) an exact count of coincidences gives the drop already at level n = 16 | none |
| N196 | **KEEP** | Yes, "if and only if", for every infinite finitely generated group and every generating set; both questions (only exception? every one-ended Cayley graph?) | `audit_hostile_A.md` (VALID); `blind_reconstruction_A.md` (level 1, own complete proof). Not changed since | Parity argument for ℤ⋉Δ (also by listing all matchings of small cyclic quotients), dihedral and even cases, d-cliques with boundary d, main steps of Theorem 2: no gap | none |

## N186

1. *Source.* arXiv:0808.1936 v3, p. 28: quotation exact and complete. *Label:* read literally, "which functions f" is also answered by Long's Theorem 1.1 (12 December, dual to the definition). The sheet says this, and he writes himself that it is no "characterization by intrinsic smoothness". So "solved" can stay, with the ranking in the headline. His preprint is still version 1; no new submission on moments.
2. *Is anything claimed that is Long's?* No theorem: the list of his results on the sheet is exact. One sentence is too much: "New are the disjoint bumps". In his Theorem 2.5 the supports are already disjoint; only his Proposition 2.7, for (P), has overlapping trees.
3. *Parts of the proof come from him, and neither the sheet nor the paper says so.* (a) Lemma "Polynomials with nonnegative Bernstein coefficients" of the paper has the proof of his Proposition 2.4, with the same constants (disc of radius 4Δ, cases below and above 64). (b) The main point of (2) ⇒ (3), "undecided mass cannot disappear unnoticed", was "suggested" by his Lemma 2.6 (our own words, `deep_check_N186_B.md`, end of Section 5.9; `AUDIT_paper_1.md` of the paper calls his lemma an averaged form of ours). (c) |f(x)−f(0)| ≤ E₀min{1,xN} is in the proof of his Proposition 1.2.
4. *Weak points of the record, now removed.* `blind_reconstruction_B.md` had been read only by its author. I read Sections 2–6 completely (15:41–15:46 PT) and found no error beyond the slip that `AUDIT.md` repairs. Corollary F(b) had no second proof; the annex gives one that does not use Theorem 1.
5. *Outdated:* the table of `OPEN_STATUS.md` still says UNCLEAR for P047-Q2 (T3); the first paper still says that the characterization is open (T5).

## N188

1. *Source.* arXiv:0905.3850, pp. 18–19: quotation exact. It names no condition for several ratios. "Disproved" holds for the condition that is used for sets in the sentence before the question, and for the stronger condition on all pairs.
2. *Strongest objection:* every example contains an exact relation between the ratios, so (N3) is untouched. This is said at every place where the label stands.
3. *Prior art:* arXiv:2611.00962 (still version 1) has no example in which the L^q identity fails, and calls a bound for slices under (N3) alone "plausible"; the sheet describes it correctly.

## N196

1. *Sources.* arXiv:0911.0092 v3, p. 2, and arXiv:2106.01988 v2, Section 1 and Question 1.5: quotations exact.
2. *Dependence:* non-amenable groups (refereed) and bipartite graphs (preprint of 2021, no journal version found today; the case that is used is proved completely in our paper). Both are named on the sheet and in `our_status`.
3. Borel matchings at every point are a different question, and the texts separate it clearly.

## Text changes (exact old and new text in `/tmp/coord/forward/11.md`; every old text occurs exactly once)

- **T1** sheet N186, "Credit". Old: "New are the disjoint bumps, the size of the factor ω in the statement on (P), and a short proof." New: these two items only for (P), then five lines that name what the proof of necessity takes from Long (item 3).
- **T4** `paper/factory-moments-characterization/main.tex`, Sections 1.6 and 2.3: the same credit, three places.
- **T2** sheet N186, item on the preprint. Old: "written in response to our manuscript of 8 December 2026". New: "its Section 1 treats the question of [HNP], its Section 2 the conjecture and the questions of our manuscript of 8 December 2026".
- **T3** `catalog/openness/G_prob_comb.md`, P047-Q2: status line UNCLEAR → PARTIALLY SOLVED (preprint), then rebuild `OPEN_STATUS.md`.
- **T5** `paper/factory-moments/main.tex`, "What remains open": add that the second paper has the characterization.
- **T6, T7** (optional) status remark on F(b), after one more reader has read the annex; line on `blind_reconstruction_B.md` in `AUDIT.md`.

## Annex: a direct proof of Corollary F(b) of N186

*Status: complete proof, written for this audit, read only by its author. He knew the statement and the one-line idea on the sheet, not the proof in `constructor_A.md`.*

**Statement.** Let y_k = ½+d_k, d_k = 2^{−r_k} with integers 2 ≤ r_0 < r_1 < …, w_k = d_k/K_k, K_k ≥ 8, ψ_k(x) = ψ((x−y_k)/w_k), 0 < ε ≤ ¼, f = ½+εΣ_k w_k^{2α}ψ_k. If Σ_k K_k^{−2α} < ∞, then f has a factory with sup_p E_pN^α < ∞. Constants C depend only on α and ψ.

**Step 1 (one bump).** Let 0 < c ≤ ⅛, w = w_k, d = d_k, y = y_k, δ = max{|p−y|, w}. *Claim:* ½+cψ_k has a factory with
E_pN^α ≤ C·min{ w^{−2α}, δ^{−2α}(log(4+|log₂(δ/d)|))^α } for all p ∈ [0,1].

Let n_i = 4^i, let i_* be the least i with n_i ≥ w^{−2}, and λ_i = 4(log(4+|i−r_k|))^{1/2}; note 4^{r_k} = d^{−2}. For i = 0, …, i_* let X be the frequency of heads in the first n_i tosses; if |X−y| > λ_i n_i^{−1/2}, stop and output a fair coin. Let P(x) be the probability, for bias x, that this never happens.
- (a) If |x−y| ≤ w, then |x−y| ≤ 2n_i^{−1/2} for i ≤ i_*. By Hoeffding's inequality 1−P(x) ≤ Σ_i 2exp(−2(λ_i−2)²) ≤ Σ_i 2(4+|i−r_k|)^{−8} < ½.
- (b) P is a polynomial of degree n_{i_*} < 4w^{−2} with Bernstein coefficients in [0,1], so |P^{(j)}| ≤ C_jw^{−j} on [½, 25/32] ⊃ [y−w, y+w]. By (a), φ = ψ_k/P is smooth, 0 ≤ φ ≤ 2, supported in [y−w, y+w], and |φ^{(j)}| ≤ C_jw^{−j}.
- (c) If the test never stops, use fresh tosses and a factory for g = ½+cφ. The output is 1 with probability (1−P)/2+P·(½+cψ_k/P) = ½+cψ_k. For g there is a factory with sup_p E_pN^α ≤ Cw^{−2α}: by Jackson's theorem E_m(g) ≤ C_s(mw)^{−s} for every s. Fix s > s' > 2α, let Q_j be best approximations of g of degree 2^j, and let 2^{j_0} be of the order A/w. A polynomial Q of degree m has, in degree N ≥ C(η)m², Bernstein coefficients that differ from its values by at most η‖Q‖; so it has an unbiased estimator with such values from N tosses. Estimate Q_{j_0} from C4^{j_0} tosses, and one difference Q_{j_0+l}−Q_{j_0+l−1} from C4^{j_0+l} tosses, where l ≥ 1 is chosen with a probability π_l of the order 2^{−s'l}; divide the second estimate by π_l and add. For large A the sum lies in [¼, ⅞], its expectation is g(p), and the α-th moment of the number of tosses is at most CΣ_lπ_l4^{(j_0+l)α} ≤ Cw^{−2α}.
- (d) *Cost.* E_pN^α ≤ C(1+Σ_{1≤i≤i_*}n_i^α·P_p(no stop at n_{i−1})+P(p)w^{−2α}) ≤ Cw^{−2α}. Let |p−y| = δ ≥ w. If n_i ≥ 4λ_i²δ^{−2}, then P_p(no stop at n_i) ≤ P_p(|X−p| ≥ δ/2) ≤ 2exp(−n_iδ²/2). Since i−r_k = log₄(n_iδ²)+log₂(d/δ), this holds for all n_i ≥ n^♯ := Cδ^{−2}log(4+|log₂(δ/d)|). If n_{i_*} < n^♯, then w^{−2} < n^♯ and we are done. Otherwise E_pN^α ≤ C((n^♯)^α+Σ_in_i^αexp(−n_iδ²/2)+w^{−2α}exp(−δ²/(2w²))) ≤ C(n^♯)^α, because the last two terms are at most Cδ^{−2α}. ∎

**Step 2 (mixture).** Let H_j = Σ_{k≥j}w_k^{2α}. As w_k ≤ 2^{−r_k−3}, H_j → 0; fix j with c := 2εH_j ≤ ⅛. Then f = ½g_1+½g_2 with g_1 = ½+2εΣ_{k<j}w_k^{2α}ψ_k, which is smooth with values in [½, 1) and so has a factory with bounded moments (Holtz–Nazarov–Peres, Theorem 8), and g_2 = Σ_{k≥j}(w_k^{2α}/H_j)(½+cψ_k). Choose g_1 or g_2 with a fair coin; for g_2 choose k with probability w_k^{2α}/H_j and use Step 1. This gives E_pN^α ≤ C_f(1+Σ_{k≥j}A_k(p)), where A_k(p) is w_k^{2α} times the bound of Step 1.
- If |p−y_k| ≥ d_k/4, then with t = |p−y_k|/d_k ≥ ¼ we have A_k(p) ≤ CK_k^{−2α}t^{−2α}(log(4+|log₂t|))^α ≤ CK_k^{−2α}.
- |p−y_k| < d_k/4 holds for at most one k, because d_{k+1} ≤ d_k/2, and then A_k(p) ≤ C.

So sup_p E_pN^α ≤ C_f(1+Σ_kK_k^{−2α}) < ∞. ∎

*Remark.* The centre i = r_k of the test is the ranking of the sheet: the scale at which p = ½ is reached comes first. *Numerical control, not used in the proof* (α = 1, exact distribution of the test, d = 1/4, 1/8, 1/16, K = 8 to 128): the cost at p = ½ times d² does not depend on K and d (63.8), and the largest ratio of the cost and the bound with C = 1 stays at 46.0 to 46.2.
