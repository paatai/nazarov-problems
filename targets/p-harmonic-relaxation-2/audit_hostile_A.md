Curated by Paata Ivanisvili

# Hostile audit A — asynchronous ℓ^p-relaxation with boundary values (problem N218)

Audited files: `constructor_A.md`, md5 004eafcdafd86902dcff04953c4d1043 (Theorems 1–6), and `constructor_A2.md`, md5 71ae8a512cd76dc30a86b489b926ca4d (Theorems 7, 8). The statements were also compared with `blind_statements_A.md`. No reconstruction file and no `code_blind_*` folder was opened. Code: `code_audit_A/`. Early versions of this report were saved at 21:51 and 22:31 PT, 21 December 2026; this is the final version.

---

## 1. Verdicts

| claim | verdict | remark |
|---|---|---|
| Lemma 1 (counting; p ≠ 3 and p = 3) | VALID | re-derived with all exponents and constants |
| Lemma 2 (sup-norm stability, p ≥ 2; the core) | VALID | re-derived; every inequality in it also tested numerically |
| Lemma 3 (stability, 1 < p < 2) | VALID | re-derived |
| Lemmas 4, 5, 6, Proposition 7 | VALID | re-derived; the order of the constants is correct |
| **Theorems 1, 1′** (p ≥ 2; the conjecture) | **VALID** | no fix in statement or proof |
| **Theorem 2** (1 < p < 2, upper bound) | **VALID** | no fix |
| **Theorem 3** (joint lower bound, p ≥ 2, every ε ∈ (0,1)) | **VALID** | one constant for all ε, n ≥ n_p |
| **Theorem 4(a)** (p = 2, C n(t_B log(1/ε) + log n)) | **VALID** | no other check so far; derived twice, Section 4.1 |
| **Theorem 4(b)** | **VALID** | every graph, also when t_B = 1 |
| **Theorem 5** (arbitrary order) | **VALID WITH FIXES** | proof correct; the range 0 < ε ≤ 1/2 is missing in the statement (fix 1) |
| **Theorem 6** (consensus without log n) | **VALID** | no fix |
| **Theorem 7** (`constructor_A2.md`; 1 < p < 2, every order) | **VALID** | no fix; Section 4.3 |
| **Theorem 8** (`constructor_A2.md`; zero data, every order) | **VALID** | no fix; Section 4.2 |
| Section 15 (match with the question) | VALID WITH FIXES | fixes 2, 5 |
| Section 18 (sheet text) | VALID WITH FIXES | fixes 3–6; accepted text in Section 8 |
| Novelty | new as far as I can tell: Theorems 1, 1′, 3, 4(a), 5, 6 (p ≠ 2), 8. Theorem 2: new only in the count of vertices. Theorem 7: known in form, new proof | Section 7 |
| **Status of N218** | **SOLVED** (own result, not refereed), once the blind reconstruction agrees | Section 8 |

I found no error in any proof. The fixes concern one missing range, one incorrect remark about the source, and the wording for the sheet.

---

## 2. Required fixes (all minor and fully specified; none concerns a proof)

1. **Theorem 5, statement (Section 1 of `constructor_A.md`).** Add "0 < ε ≤ 1/2" (it is present in the blind statement file). For p ≥ 2 the statement is false for ε near 1: on the path of Section 12(b) with f₀ = 1_I the single sweep v_n, v_{n−1}, …, v_1 leaves the value 1 at v_n, while C_pn²D^{θ_p}log(1/ε) ≤ 1 for ε close to 1. (For 1 < p < 2 the range (0,1) is harmless.)
2. **Section 15, first row of the table.** "0 < ε ≤ 1/2, the range used in all theorems of the source" is not correct. Theorems 1.2(b) and 1.9(b) of the source use (0,1/2]; Theorem 1.3(a) (p = ∞) is stated for 0 < ε < 1 with log(2/ε), and Theorem 1.7 gives no range. Write "the range used in the source for 1 < p < ∞ (Theorems 1.2(b), 1.9(b))".
3. **Sheet text, hypotheses.** Write "finite connected *simple* graph". The source fixes this in a footnote for all its graphs; the sheet does not say it, and without it the statement is false (a path with edge multiplicities 2^j has exponentially large hitting times already for p = 2). Multiple edges to B would be harmless.
4. **Sheet text, "The upper bounds also hold for updates in an arbitrary order".** False as written: an arbitrary order may omit a vertex, and the bound counts sweeps, not updates. Replace by the sentence in Section 8 below.
5. **Sheet text and Sections 1, 15 of `constructor_A.md`, sharpness for 1 < p < 2.** Cite Theorem 7 of `constructor_A2.md` and credit the earlier lower bound of the same form (Gan–Peres–Zuo, arXiv:2512.05424v2, Theorem 4.8, unrefereed; with N = |V|+|B|). The words "Not claimed: … a lower bound for 1 < p < 2" are obsolete.
6. **Sheet text, consensus.** Say that for p = 2 the bound without log n was known (Elboim–Peres–Peretz, Theorem 2.1(b)).
7. **"C_p blows up as p ↓ 2, p → 3, p ↑ 2 and p ↓ 1".** Say "the constants produced by this proof blow up …", and add p → ∞ (c_φ → 0, C_φ = p−1, and the sum over j in 4.7 is ≈ (p−1)/log 4). Nothing is known about the best constants.

Optional: the reference to the second preprint should mention that its version 2 has a new title in the file ("Sharp polynomial convergence rates for ℓ^p-relaxation on graphs with boundary").

---

## 3. Match with the question; what was known

**The question.** The source has one version only (arXiv:2508.19411v1, 26 August 2025; no v2 on 21 December 2026). The quotation in Section 15 agrees with p. 41 word for word. It consists of (i) the open-ended question "Given 1 < p < ∞, what can be said about the asymptotics of τ*_p(ε)?", (ii) one precise conjecture for p > 2 (n = |V| = number of *inner* vertices, every connected graph, every profile, constants depending on p, factor log(1/ε), exponent β_p), (iii) the example with |V| = |B| = 2 for 1 < p < 2.
Theorem 1 is exactly (ii), with n = number of inner vertices, no log n and no dependence on |B|, for 0 < ε ≤ 1/2. The words "every ε > 0" cannot be meant literally: for ε ≥ 1 the right side is ≤ 0, and for ε ↑ 1 it tends to 0 while the left side can be ≥ nH_n. With log(2/ε) the bound holds for all ε ∈ (0,1). So the restriction is a matter of reading, not a gap.

**Gan–Peres–Zuo, version 1 (5 December 2025).** n = |V ∪ B| counts *all* vertices. Upper bounds C_pn^{β_p}ε^{−(2−p)/(p−1)} (p < 2), C_pn^{β_p}log(n/ε) (p ≥ 2, p ≠ 3), an additional (log n)^{1/2} at p = 3; lower bounds at ε = 1/2 and, separately, the ε-dependence on K₄. The abstract says that this "answers Question 6.2".
**Version 2 (3 November 2026; the latest).** Same bounds without the extra factor at p = 3 (Theorem 1.2), refinement by the average degree (Theorem 1.3), a joint lower bound for 1 < p < 2 (Theorem 4.8), p = 2: 4t_B|I|log(n/ε) from above, max{(1−ε)t_B|I|/2, |I|H_{|I|}} from below (Proposition 1.6). The claim of version 1 is replaced by: "We do not claim an |I|-only bound when the boundary can be arbitrarily larger than the interior", and Remark 5.6 says that it is not settled whether the logarithm in Theorem 1.3(b) can be removed.
So before this work the conjecture was open for every p > 2, in two respects: log(n/ε) instead of log(1/ε), and |V ∪ B| instead of |V|. Theorem 1 removes both; Theorem 1′ also answers the point left open in their Remark 5.6. (The second respect had been removed in the project's earlier paper; the first had not, except for p = 2 and for interior degrees ≤ 2.)

**What else does Question 6.2 ask?** Only (i), which has no definite end. Its worst-case form is now answered for every p ∈ (1,∞) by matching bounds (Theorems 1, 3; 2, 7). A description for each given graph is not asked in the source; it is Question 6.2 of Gan–Peres–Zuo. Theorem 4 answers that for p = 2 and fixed ε; for p ≠ 2 it is open.

---

## 4. The two parts without another check

### 4.1 Theorem 4(a) (Section 11(a)), derived again

p = 2, P(u,v) = 1/d_u, ψ(u) = E_uH_B, 1 ≤ ψ ≤ t_B on I, ψ = 0 on B, ψ = 1+Pψ on I. χ = 1+ψ/t_B satisfies χ = 1 on B, 1 ≤ χ ≤ 2, Pχ = χ−1/t_B on I (the first-step equation at u ∈ I includes the neighbours in B, where χ = 1).
- *One update.* g = |f−h| becomes ≤ Pg(u) at u, since h(u) = Ph(u). Write Pg(u) = Pχ(u)·Σ_vw_va_v with a_v = g(v)/χ(v), w_v = P(u,v)χ(v)/Pχ(u), Σw_v = 1 (Pχ(u) ≥ 1 > 0). Convexity of x ↦ x^r, r ≥ 1 real, gives (Pg(u)/χ(u))^r ≤ (Pχ(u)/χ(u))^{r−1}Σ_vP(u,v)(χ(v)/χ(u))a_v^r. Here χ(v)/χ(u) ≤ 2, and 0 ≤ Pχ(u)/χ(u) = 1−1/(t_Bχ(u)) ≤ 1−1/(2t_B). With r−1 = 4t_B the factor in front is ≤ 2e^{−2} = 0.2707. ✓
- *Weights.* ν_u = min{d_u,n}. For v ∈ I: Σ_{u∈I,u~v}ν_u/d_u ≤ d_v^I ≤ min{d_v,n−1} ≤ ν_v. This is where huge degrees and huge |B| could enter, and they do not: Σν_u ≤ n². ✓
- *Recursion.* The updated vertex loses its old term (probability 1/n each), so E[S_{t+1}|f_t] ≤ (1−1/n)S_t+(0.2707…/n)Σ_vν_v(g(v)/χ(v))^r. S₀ ≤ n², because g ≤ 1 ≤ χ. ✓
- *From moments to time.* max g is non-increasing, so {τ > t} = {max g_t > ε} ⊂ {S_t > (ε/2)^r}. Hence P(τ > t) ≤ min{1, n²(2/ε)^re^{−0.72t/n}}, and summation over t gives t₀+1+(1−e^{−0.72/n})^{−1} ≤ t₀+Cn with t₀ = (n/0.72)(2log n+r log(2/ε)). As r ≤ 5t_B, log(2/ε) ≤ 2log(1/ε) for ε ≤ 1/2, and n ≤ C n t_B log(1/ε), the bound follows with an absolute constant. ✓
No limit is interchanged; r need not be an integer; n = 1 and t_B = 1 are included. log n appears once, additively, through Σν_u. For the star with centre in B (t_B = 1) it cannot be omitted.
*Numerics:* hill climbing over graphs (n ≤ 16, boundary multiplicities up to 10⁶, t_B up to 700) and over g found the one-step factor at most 0.132 (allowed: 0.2707). Simulated times: Section 6.

### 4.2 Theorem 8

- *Lemma 11.* All neighbours of w ∈ K′ are in K. At a minimum point w of f on K′, q_w ≥ 0 reads φ(Y−f(v₀)) ≥ Σ_{v∈K′}(f(v)−Y)^{p−1}; so Y ≥ f(v₀). Σ_{K′}q_u = Σ_{K′}(f(u)−f(v₀))^{p−1} ≥ m′(Y−f(v₀))^{p−1}, and it equals Q−q_{v₀} ≤ Q. So Σ_{K′}(f(v)−Y)^{p−1} ≤ Q/m′, and Chebyshev's inequality at the level μ^{p−1} = 10Q/m′² gives fewer than m′/10 exceptions; if Q = 0 there are none. ✓ (Valid for all p > 1.)
- *Lemma 12.* At most ℬ ≤ m′/5 distinct vertices change in ℬ steps; 4/5+9/10 > 1; f_t is non-increasing for every order. ✓
- *(2.1).* q_{x_j} = φ(d_{j+1})−φ(d_j) ≥ 0, so the increments are non-decreasing and d₁ is at most their mean. ✓
- *Conclusion.* Q = φ(d₁) ≤ (Y/L)^{p−1}, μ ≤ κY, κ = C_pn^{−1−2/(p−1)}; Y(kℬ) ≥ (1+κ)^{−k} ≥ e^{−κk}; k ≥ κ^{−1}log(1/ε) ≥ 2 for ε ≤ 1/2, n ≥ n_p; t > (k−1)ℬ ≥ kℬ/2; 1+(p+1)/(p−1) = 2p/(p−1). ✓ The constant and n_p do not depend on ε or on the order.

### 4.3 Theorem 7

- h = ½+j/(2L) on the arms and ½ on K is p-harmonic: at every inner vertex the values ½±x of the neighbours are balanced. ✓
- f₀ = 1_I (with the data 0, 1) is superharmonic, f_t ≥ h, so f_t(v₀) ≥ ½ and Y ≥ ½. ✓
- Flux: φ increasing and (2.1) on both arms give Q ≤ L^{−(p−1)}[(½+s)^{p−1}−(½−s)^{p−1}], 0 ≤ s ≤ ½. The bracket is ≤ C_ps: mean value theorem on [¼,¾] for s ≤ ¼, and ≤ 1 ≤ 4s for s ≥ ¼. s = f(v₀)−½ ≤ y. ✓ This is the only place where p < 2 matters: the flux is linear in y, the exchange in the clique is of power p−1.
- μ ≤ κy^{1/(p−1)} = κy^{1+ϱ}, hence y(t) ≤ y(t+ℬ)(1+κy(t+ℬ)^ϱ); so y > 0 at all block times; (1+x)^{−ϱ} ≥ 1−ϱx for x ≥ 0; y(kℬ)^{−ϱ} ≤ 2^ϱ+ϱκk. ✓
- ε ≤ ¼: 2^ϱ ≤ 2^{−ϱ}ε^{−ϱ}, k ≥ (1−2^{−ϱ})ε^{−ϱ}/(ϱκ) ≥ 2 for n ≥ n_p, uniformly in ε. ε ∈ (¼,½]: Theorem 8. ✓
- The bound is for every sequence, so it holds with probability one for the random order, and E τ satisfies it. For ε ≤ ¼ one graph and one profile serve all ε. |I| = n exactly, so "n inner vertices" is met.
I also read the proof of Theorem 4.8 of Gan–Peres–Zuo (Claim 4.6, Lemma 4.5) line by line and found it correct; so the sharpness for 1 < p < 2 now has two independent proofs.

---

## 5. The main file, line by line

**Section 2.** (F1)–(F8) are correct. (F0) survives the deletion of edges inside B and is all that is used; I may be disconnected. In (F4) the quotient extends continuously to z = 0, and at b+sz = 0 the integrand is locally integrable for p > 1; so 0 < c_φ ≤ C_φ < ∞ (computed: p = 1.3: 0.30, 2.34; p = 2.5: 0.57, 1.50; p = 3: 0.32, 2.00; p = 5: 0.036, 4.00). (F5b): difference of the sides = ½(|x|^{p−2}−|y|^{p−2})(x²−y²). (F5a), (F5c) are attained at x = s/2 and at y = −x. (F6) uses the strict part of (F2) correctly.

**Lemma 1.** p ≠ 3: N_γ ≤ min(Qγ^{−(p−1)}, V_γ²), N_γ ≤ geometric mean; exponents ½+(p−3)/(2(p−1)) = ϑ, 1−2ϑ = θ_p, ½−(3−p)/(2(p−1)) = ϑ. Simple graph is used in N_γ ≤ V_γ², and D ≥ 2|E_I|/n in (3.3). p = 3: a(s) exists for every s, (α) holds with 4Q/a²+4Q/a², the selection by smallest g is the usual covering argument, g_u ≤ 2a follows from [F(u)−4a,F(u)+4a] ⊃ [s−2a,s+2a], and ∫min{4g^{−2},100x^{−2}}dx = 40/g+40/g. No logarithm is hidden: a vertex is charged once, at the scale a(F(u)).

**Lemma 2.** The delicate points:
- (4.5) needs q_u ≥ 0 at *every* u ∈ I; true because s_u ≥ 0.
- 4.3: R_u ≤ (Σ_{v∈B}a_{uv})^{−1} cancels both w_u^B (first part of (4.3)) and d_u^Bs_u^{p−2} (second part, with s_u ≤ g(u) = |∇g_{uv}|). So edges to B cost O(λ) per inner vertex, for any |B|. In (4.7) only d_u^{−ϑ} ≤ (d_u^I)^{−ϑ} is used, so large d_u^B helps.
- 4.4: the chain is well defined on I*∪B, strictly decreasing in F, absorbed in B; θ_e is a unit flow (no edge is used in both directions).
- 4.5: the induction along decreasing F is correct; paths of type (ii) start in B but never return to B before absorption.
- (4.14), upper ends: for a path that crosses s through (x→z) one has x = X_k with k ≥ 0 (type (i)), k ≥ 1 (type (ii), since x ∈ I), and ρ_y(X_k) ≤ M_k. Doob's L² inequality for the closed martingale M gives 4𝐏(X visits y). It is *not* claimed that "uses e" and "visits y" are independent; that is why Doob is needed here and the Markov property for the lower ends. ✓
- 4.7: ρ_e ∈ (0,1], the level sets 𝓔_j cover all relevant edges, Lemma 1 is applied to F|_I with |I| = n vertices; Σ_j4^{−j(1−ϑ)} < ∞ since ϑ < 1. 4.6: Hölder, then (nD)^{1/(p−1)} ≤ nD^{θ_p} by D ≤ n.
- Zero gradients: for p > 2 such edges have w = 0 and carry no flow; for p = 2 they are counted in d_u^I. If all ι_u = 0 then q ≡ 0 and g ≡ 0.

**Lemma 3.** a_e ≥ c₀ needs |∇h_e|, |∇g_e| ≤ 1, i.e. 0 ≤ h ≤ 1 and F ≤ h+1; both hypotheses are verified where the lemma is used (δ ≤ 1). Absorption of the boundary edges: right side ≤ 2λ^{p−1}Σd_u^Bg̃(u) ≤ ½·(c₀δ/2)Σd_u^Bg̃(u). The path in 5.2 is simple, so its edges are distinct terms of S. In 5.3 the two cases (b_i ≥ t_i, b_i < t_i) are exhaustive on {t_i > 0}; Hölder with exponent 2−p < 1.

**Sections 6–9.** Lemma 4: the monotone iteration converges, and the a-priori bound δ/4 < δ removes the truncation. Lemma 5: the weights k_v depend on F and λ̂ only, *not* on c; this is essential, because ν must not depend on t. C₅ does not depend on r, δ, F, c or the degree. Lemma 6: correct; the truncation of the ratios at n gives the range n^{n−1}. Proposition 7: (9.2) holds in both cases; κ is chosen after C₅, and C₅ does not depend on κ; A enters R only. (9.4) and the iteration are correct (e^{−9r/4} ≤ 8^{−r}).
*Where the logarithm disappears.* The price for passing from the weighted sum S_t to the maximum is 𝒩 ≤ n^n; it is paid by 2^{−r} with r ≥ 16n². One scale costs O(nr) steps, and nr ≥ 16n³ is far above n log n; so the coupon-collector time plays no role, for any ε ≤ 1/2, also when log(1/ε) ≪ log n. The blocks have deterministic length, each succeeds with conditional probability ≥ ½, and max|f−h| never increases; so the expected number of blocks per scale is ≤ 2. Arbitrary f₀ is sandwiched between h±δ1_I with the same update vertices; the lower side is the upper side for 1−f, 1−h ∈ [0,1]. ✓

**Section 10.** The induction f ≤ H_j is correct (δ−jλ > 0 for j ≤ k−1 is what makes f ≤ F+δ−jλ on B). Statement: see fix 1.

**Section 11(b).** W_t+t/n is a submartingale, W_τ ≤ εt_B, τ < ∞ a.s. by (a). nH_n is the coupon-collector time. For t_B = 1 (all neighbours in B, any number of them) the second bound dominates: nothing is lost. ✓

**Section 12.** (a) Flux through the path ≥ q_K; Hölder uses p−1 ≥ 1; (12.4) holds for all t with one n_p, because s_{u*}/M ≤ C n^{−1−1/(p−1)}; (12.5): 2+2/(p−1) = 2p/(p−1). ε enters only in X_τ ≤ εX₀ at the end; so the bound holds for every ε ∈ (0,1) with one constant. (b) Correct (weights ω = degrees, sin((n−1)θ) = cos θ). E log(X₀/X_{τ∧t}) ↑ by monotone convergence. ✓

**Section 13.** Lemma 9, Proposition 10: Σq_u = 0, flux ≤ Q, ℰ ≤ Q·osc; m = 1+θ_p for p > 2 and m ≥ 2/(p−1) always; 2−ϑ = p/(p−1). Jensen for x^{1+a}, then the recursion for y^{−a} is independent of y₀; this is what removes log n. n = 2: one edge, T_p = 1. For p ↓ 1 the constants blow up, but p is fixed. ✓

**Attacks that failed.** n = 1; E_I = ∅ (D := 1); inner vertices without inner or without boundary neighbours; boundary multiplicities up to 10⁹; equal values (∇F = 0, ∇h = 0, ∇g = 0) for p > 2 and p < 2; p = 2 and p = 3 as limits of the formulas; q ≡ 0; boundary data at several scales; ε = 1/2 and ε → 1; comparison of Theorem 1′ with the known lower bound n³D^{θ_p} (same exponents of n and D, so no contradiction); comparison of Theorem 8 for p > 3 with Theorem 1 (2p/(p−1) < 3, no contradiction).

---

## 6. Numerics (evidence only; own code in `code_audit_A/`, one process)

| file | what was tested | result |
|---|---|---|
| `a1_elementary.py` | (F4), (F5), monotonicity of ψ(b,·), Lemma 6 | no violation in 2·10⁶ multi-scale samples per exponent, with zeros and near-extremal pairs; Lemma 6: ratio ≤ 1.40 (allowed 2) for 4000 kernels with values spread over a factor up to e^{240} |
| `a2_lemma5.py` | sup of y^rΣk_v/Σk_vc(v)^r (real multiplicities) | 5.3 (p = 1.1), 1.98 (1.3), 1.14 (1.7), 1.00 (2), 1.20 (2.5), 1.55 (3), 7.1 (5), 24 (6); no growth from r = 16 to r = 10⁴ |
| `a3_stability_search.cpp` | best constant in Lemmas 2 and 3 (the extremal case is s_u ≡ λ, by comparison); hill climbing over graphs, boundary data at several scales, multiplicities up to 10⁹, λ | in units n²D^{θ_p}λ: 0.60 (p = 2), 0.69 (2.2), 0.87 (2.5), 1.006 (3), 1.00 (5), no growth for n from 4 to 48; extremal are the path and the path with a triangle at its end (p = 3, n = 16: 1.0055, checked by hand). In units n^pDλ^{p−1}: ≤ 0.32 (p = 1.3), 0.42 (1.5), 0.46 (1.7), n ≤ 20 |
| `a5_chain.cpp` | every inequality inside the proof of Lemma 2, p ∈ {2, 2.3, 2.5, 3, 4, 6}, 8560 random multi-scale instances, n ≤ 24 | all hold. Fraction of the allowed bound used: (4.10) ≤ 0.68; (4.12) attained; (4.14): left side ≤ 1.30ι_y (upper ends ≤ 1.25, lower ends ≤ 1; allowed 5). A_y ≤ 1.5 and D_y ≤ 1.0 in units nD^{θ_p}ι_y^ϑ, decreasing with n. Masses in 4.5 exact to 10^{−15} |
| `a7_onestep.cpp` | one-step factor in Proposition 7, κ = 12, p ∈ {1.5, 2.5, 3, 5}, n = 3, 6, r from 48 to 6·10⁶ | sup between 2.9·10^{−6} and 9.7·10^{−6}, i.e. (0.5–1.6)e^{−κ}; no growth in r |
| `a8_thm4a.cpp` | one-step factor in Section 11(a), n ≤ 16, t_B ≤ 706 | ≤ 0.132 (allowed 0.2707) |
| `a9_anyorder.cpp` | Lemmas 11, 12 at every time, Theorems 7, 8; random, cyclic, decreasing and greedy orders | no violation. p = 2, 𝖦₁, τ/(n⁴log(1/ε)): 0.13 (random), 0.065 (cyclic), 0.05 (greedy), the same for n = 22, 32, 44 and for all ε from 1/2 to 10^{−4}. p = 1.7, 𝖦₂, τ/(n^{2p/(p−1)}ε^{−ϱ}): 0.018–0.022 (random), 0.010–0.014 (cyclic, decreasing), 0.007 (greedy) for ε ≤ 10^{−2}, n = 22, 30. 𝖦₁, τ/(n^{2p/(p−1)}log(1/ε)), n = 22, 32, 44, cyclic: 0.18, 0.17, 0.16 (p = 2.5), 0.33, 0.31, 0.30 (p = 3); p = 1.5, n = 22: 0.0089 for every ε from 1/2 to 10^{−2} |
| `a11_singlescale_search.cpp` | direct attack on one scale: number of cyclic sweeps from h+δ to h+δ/2 in units n²D^{θ_p}, hill climbing over graphs, data, multiplicities, δ; p = 2.5 | 0.41, 0.36, 0.34 for n = 5, 9, 14, attained by the path |

**Exact dynamics** (`a4_simulate.cpp`; f₀ = 1 and f₀ = 0 on I, the larger mean is listed; up to 400 runs; h computed to 10^{−16}).

| p, family | n | 𝐄τ(1/2)/(n^{β_p}log 2) | 𝐄τ(10^{−4})/(n^{β_p}log 10⁴) |
|---|---|---|---|
| 2, clique+path | 8, 16, 32, 64 | 0.182, 0.148, 0.135, 0.130 | 0.157, 0.139, 0.131, 0.128 |
| 2.5, clique+path | 8, 16, 32, 64 | 0.565, 0.455, 0.392, 0.349 | 0.464, 0.398, 0.351, 0.319 |
| 3, path | 16, 32, 64 | 1.093, 1.093, 1.093 | 0.832, 0.832, 0.832 |
| 3, clique+path | 16, 32, 64 | 0.882, 0.794, 0.743 | 0.740, 0.677, 0.635 |
| 5, path | 8, 16, 32, 64 | 1.094, 1.091, 1.093, 1.094 | (ε = 10^{−2}) 0.853 for all four n |

For 1 < p < 2 (path with data 0, 1 and a clique in the middle), 𝐄τ(ε)/(n^{2p/(p−1)}ε^{−ϱ}): p = 1.7, n = 6, 9, 12, 18: 0.042, 0.027, 0.030, 0.028 at ε = 10^{−2} and 0.047, 0.031, 0.035, 0.034 at ε = 10^{−4}; p = 1.3, n = 4, 6: 4.1·10^{−4}, 3.8·10^{−4} at ε = 0.1 and 3.8·10^{−4}, 4.1·10^{−4} at ε = 0.05 (n = 8 was too slow). So the exponents of n and ε are the claimed ones, and no factor log n is visible.
With zero data (clique+path, p = 1.7, n ≤ 18) the same quantity is at most 0.041, attained at ε = 0.1, and it tends to 0 as ε → 0: there the ε-dependence is logarithmic, as in Theorem 8 and Section 9B.
The other families (paths with data 0/1 at both ends, complete graphs with 1, n, 2n or 2·10⁶n boundary neighbours, unbalanced multiplicities 1 : 10⁶, layered graphs, stars) give smaller ratios, none of which grows with n; a large |B| only accelerates the dynamics.
*Theorem 4.* Eight families, n ≤ 64, t_B from 1 to 33856, ε from 1/2 to 10^{−4}: 𝐄τ_2(ε)/(n(t_B log(1/ε)+log n)) lies between 0.25 and 1.09 (0 if f₀ is already ε-close), and 𝐄τ_2(1/2)/(n(t_B+log n)) ≥ 0.69 for f₀ = 1_I (claimed: ≥ 1/4).
*Theorem 5.* Cyclic order: ratios about one half of those for the random order (p = 2: 0.064, p = 2.5: 0.148, p = 5: 0.415, p = 1.7: 0.018 at n = 64, 64, 64, 18).
*Theorem 6* (`a6_consensus.cpp`; two cliques joined by a path, cycle, star, complete graph; p ∈ {1.3, 1.7, 2, 2.5, 3, 5}; n = 2, 3, 6, 12, 24): 𝐄T_p(1/2)/(n^{β_p}log 2) for two cliques joined by a path, n = 6, 12, 24: 0.0071, 0.0046, 0.0049 (p = 1.7), 0.033, 0.024, 0.021 (p = 2), 0.109, 0.095, 0.077 (p = 2.5), 0.198, 0.194, 0.163 (p = 3); cycle, p = 5: 0.087, 0.076, 0.070. The other graphs give less. n = 2 gives T_p = 1.
*Four-vertex example of the source:* 𝐄τ_p(ε)·ε^{ϱ} → 0.93 (p = 1.3), 1.00 (p = 1.5) as ε → 0; so the exponent of ε is right.

---

## 7. Literature and novelty

*Opened and read (21 December 2026).* G. Amir, F. Nazarov, Y. Peres, arXiv:2508.19411v1 (only version). C. Gan, Y. Peres, J. Zuo, arXiv:2512.05424, v1 and v2 (all versions; the proofs of Theorems 4.2, 4.8 and Propositions 5.1, 5.4 included). C. Gan, arXiv:2609.03856v1 (consensus on boxes, trees, expanders; every upper bound for p ≠ 2 contains a factor log(en) or log(en/ε); no boundary values; its open questions 9.1, 9.2 are about other points). D. Elboim, Y. Peres, R. Peretz, arXiv:2209.05764v3 (Theorem 2.1(b): p = 2, consensus, no log n). E. Mossel, arXiv:2609.04468 (Boolean rules on the complete graph; unrelated). arXiv:2605.08783 and the preprint doi:10.5281/zenodo.25038539 (edge averaging, p = 2, random data; unrelated).
*Searches.* arXiv interface, 18 queries (p-harmonic, graph p-Laplacian, asynchronous relaxation, coordinate descent, Gauss–Seidel, DeGroot, stubborn agents and hitting times, Lipschitz learning, averaging dynamics, p-energy; all recent papers of four of the authors above; up to 21 December 2026); web search, 10 queries; Zenodo, 12 queries; one further preprint server, 7 queries. Citing works: one index lists two papers citing the source (the second preprint above and arXiv:2605.08783, which mentions the dynamics only as a future direction); two other indexes list none; the lists for the second preprint and a fourth index were not accessible (request limits). Nothing contains Theorems 1, 1′, 3, 4(a), 5, 6 (p ≠ 2) or 8.
*Warning.* Automatic summaries on the web state that the second preprint "proved the conjecture". This repeats the abstract of its version 1; version 2 withdraws it (Section 3 above).

| claim | novelty verdict |
|---|---|
| Theorems 1, 1′ | NEW AS FAR AS I CAN TELL (p > 2: no log n; before: C_pN^{β_p}log(N/ε), and the project's earlier C_pn^{β_p}log(2n/ε)) |
| Theorem 2 | known with N = \|V ∪ B\|; new: inner vertices only, uniformly in B |
| Theorem 3 | fixed ε: known. Joint in n and ε: new for 2 ≤ p < 3; for p ≥ 3 it removes the restriction on ε in the project's earlier paper |
| Theorem 4 | (a) new (before: 4t_Bn log(N/ε)); (b) is Proposition 5.1(b) of Gan–Peres–Zuo, with a better factor and another proof. New consequence: exact order n(t_B+log n) for every graph at fixed ε |
| Theorem 5 | new for 1 < p < ∞ (for p = ∞ the source treats arbitrary and cyclic orders; Gan–Peres–Zuo treat synchronous updates with log n) |
| Theorem 6 | p = 2 known; p ≠ 2 new (removes log n from Theorem 1.2(b) of the source) |
| Theorem 7 | the statement is known in the form with N (Gan–Peres–Zuo, Theorem 4.8, unrefereed, also with the average degree); the proof is new and much shorter |
| Theorem 8 | fixed ε, every order: known (Gan–Peres–Zuo, Theorem 4.2). Joint in n and ε: new |

The results are not trivial consequences of the known ones: the energy method alone gives log(n/ε), because the passage from the energy to the sup norm costs a power of n; Lemma 2, the barrier and the large exponent r ≥ 16n² are needed to avoid it.

---

## 8. Status and wording that I accept

**Status.** SOLVED (own result, not refereed), once the blind reconstruction agrees. Precisely: *the conjecture stated after Question 6.2 is true for every p > 2 (for 0 < ε ≤ 1/2), and the worst-case order of 𝐄τ*_p(ε) over all graphs with n inner vertices is determined for every 1 < p < ∞.* "Literature status" stays PARTIALLY SOLVED (Gan–Peres–Zuo). "PARTIAL" would be too weak for the sheet, because the only precise statement in the question is settled completely; the open-ended first sentence of the question cannot be exhausted, and what remains is to be listed as "still open".

**Text for the sheet.**

```latex
\textbf{Answer: the conjecture is true} (own result, not refereed). All graphs are finite, connected, undirected and simple, as in the source; $n=|V|$ is the number of inner vertices, $B\neq\emptyset$ is arbitrary, $f_0$ has values in $[0,1]$, $\beta_p=\max\{3,\frac{2p}{p-1}\}$, and $C_p,c_p>0$ depend only on $p$.
\begin{itemize}
\item[(1)] For every $p\ge2$, every graph, every $f_0$ and every $\epsilon\in(0,\frac12]$
\[ \E[\tau_p^*(\epsilon)]\le C_p\,n^{\beta_p}\log\tfrac1\epsilon . \]
For $p>2$ this is the conjecture, with $\beta_p^*=\beta_p$. (The range $\epsilon\le\frac12$ is the one used in the source for $1<p<\infty$. As $\epsilon\uparrow1$ the printed inequality fails for a trivial reason; with $\log\frac2\epsilon$ in place of $\log\frac1\epsilon$ it holds for all $\epsilon\in(0,1)$.) More precisely, $n^{\beta_p}$ can be replaced by $n^3D^{\theta_p}$, $\theta_p=\max\{\frac{3-p}{p-1},0\}$, where $D$ is the maximum of $1$ and the average degree of the graph induced on $V$.
\item[(2)] For $1<p<2$ and $\epsilon\in(0,\frac12]$
\[ \E[\tau_p^*(\epsilon)]\le C_p\,n^{\frac{2p}{p-1}}\,\epsilon^{-\frac{2-p}{p-1}} . \]
With $|V\cup B|$ in place of $n$ this is due to Gan, Peres and Zuo.
\item[(3)] Both bounds have the right order. For $p\ge2$ and $n\ge n_p$ there are a graph with $n$ inner vertices and one boundary vertex and an $f_0$ with $\E[\tau_p^*(\epsilon)]\ge c_pn^{\beta_p}\log\frac1\epsilon$ for all $\epsilon\in(0,1)$. For $1<p<2$, $n\ge n_p$ and $\epsilon\in(0,\frac12]$ there are a graph with $n$ inner vertices, $|B|\le2$, and an $f_0$ with $\tau_p^*(\epsilon)\ge c_pn^{2p/(p-1)}\epsilon^{-(2-p)/(p-1)}$ for every order of the updates; a lower bound of this form was first given by Gan, Peres and Zuo.
\item[(4)] For $p=2$, every graph and $\epsilon\in(0,\frac12]$, $\E[\tau_2^*(\epsilon)]\le Cn\bigl(t_B\log\frac1\epsilon+\log n\bigr)$ with an absolute constant $C$, where $t_B$ is the maximal expected hitting time of $B$ by simple random walk. For each fixed $\epsilon\in(0,\frac12]$ the maximum over $f_0$ is of the exact order $n(t_B+\log n)$.
\item[(5)] Let the inner vertices be updated in any order. After $k$ consecutive blocks of updates, each containing every inner vertex at least once, $\|f-h_p\|_\infty\le\epsilon$ (and this persists), provided that $k\ge C_pn^2D^{\theta_p}\log\frac1\epsilon$ if $p\ge2$, and $k\ge C_pn^{\frac{p+1}{p-1}}\epsilon^{-\frac{2-p}{p-1}}$ if $1<p<2$ $(0<\epsilon\le\frac12)$. So cyclic relaxation satisfies the bounds in (1) and (2).
\item[(6)] Without boundary, the factor $\log n$ in Theorem~1.2(b) of the source can be removed for every $1<p<\infty$: the expected time to reach oscillation $\epsilon\in(0,\frac12]$ is at most $C_pn^{\beta_p}\log\frac1\epsilon$. For $p=2$ this was known (Elboim, Peres and Peretz).
\end{itemize}
\emph{Still open:} bounds in terms of the given graph for $p\neq2$ (Question~6.2 of Gan, Peres and Zuo), and for $p=2$ the joint dependence on the graph and $\epsilon$; the dependence of the constants on $p$.
```

The "Proof in brief" of Section 18 may be kept, with two additions: in (1), for p < 2, the hypotheses 0 ≤ h ≤ 1, F ≤ h+1; in (3), "decreases by a factor 1−c/n per step in expectation, *up to an additive term of the size (δ/8)^r*". On the present sheet, items (1), (3), (4), (5) of "Our progress" and the paragraph "Open" are superseded; item (2) (interior degrees ≤ 2, every p) is not superseded for 1 < p < 2 and should stay.

---

## 9. Optional additions (by the auditor; not needed for any verdict; each needs a reader before use)

**A. The missing case of every order for p ≥ 3** ("Not claimed" in Section 1 of `constructor_A2.md`). *Let n ≥ 7, let G be the path b = v₀, …, v_n, B = {b}, f₀ = 1 on I, f₀(b) = 0. For every p > 1, every order of the updates and every ε ∈ (0,1/2]: τ_p(ε) ≥ c n³log(1/ε), c absolute.* Together with Theorem 8 the bound C_pn^{β_p}log(1/ε) is then sharp for every order of the updates and every p ≥ 2.
*Proof.* Degrees are ≤ 2, so the update P_w at w is linear and the same for all p. By (12.0) f_t is concave and non-decreasing along the path, so M_t := max f_t = f_t(v_n) and f_t ≥ M_tG₀, G₀(v_j) = j/n. Let s := ⌊n³/256⌋ ≥ 1. By monotonicity f_{t+s} ≥ M_tG_s, where G_s arises from G₀ by the updates u_{t+1}, …, u_{t+s}. Read these updates backwards: G_s(v_n) = Σ_jμ(v_j)j/n, where μ arises from δ_{v_n} by s steps "the mass at w is divided equally among the neighbours of w". Unfold the path at v_n: the sites ±i of ℤ correspond to v_{n−i}, each with half of its mass. One step becomes at most two elementary steps on ℤ (all mass h at a site i goes in equal parts to i±1), never at ±n. An elementary step increases 𝒬 = Σi²ν(i) by h and ℋ = Σ|i−j|ν(i)ν(j) by h². After T ≤ 2s elementary steps Cauchy–Schwarz gives 𝒬² ≤ Tℋ ≤ 2T𝒬^{1/2}, so 𝒬^{1/2} ≤ (2T)^{1/3} ≤ (4s)^{1/3} ≤ n/4. Therefore G_s(v_n) = 1−n^{−1}Σ|i|ν(i) ≥ 1−𝒬^{1/2}/n ≥ ¾, i.e. M_{t+s} ≥ ¾M_t. If M_t ≤ ε ≤ ½ and k = ⌈t/s⌉, then (3/4)^k ≤ ε, so k ≥ log(1/ε)/log(4/3) > 2, k ≥ 3, t > (k−1)s ≥ ⅔ks. ∎ (The energy argument is that of the source, Proposition 5.2; new is only the concavity, which makes it iterate.) *Numerics* (`a10_path_any_order.cpp`)*:* random, three cyclic and three greedy orders, n = 16, 32, 64 (one inefficient greedy order only n ≤ 32): M_{t+s}/M_t ≥ 0.96; for the six efficient orders τ/(n³log(1/ε)) lies between 0.34 and 1.1 and does not depend on n.

**B. Constant boundary data, 1 < p < 2.** *If f₀|_B is constant, then 𝐄τ_p(ε) ≤ C_pn^{(2p−1)/(p−1)}D^{1/(p−1)}log(1/ε) ≤ C_pn^{2p/(p−1)}log(1/ε), 0 < ε ≤ ½.* Proof: h ≡ c, and (f−c)/δ follows the same dynamics with zero data by (F3); so the claim in Section 9 with δ = 1, h = 0 halves max|f−c| at every scale in T(1) steps with probability ≥ ½. By Theorem 8 the order n^{2p/(p−1)}log(1/ε) is exact. (Corollary 1.4 of Gan–Peres–Zuo, with inner vertices only.)

**C. Theorem 6 with the average degree.** In Proposition 10 use Σd_u ≤ nD instead of n². With W := (nD)^{1/(p−1)} (p ≤ 2), W := nD^{θ_p} (p > 2; note (nD)^{1/(p−1)} ≤ nD^{θ_p}) the drops sum to ≥ cW^{−1}ℰ^{p/(p−1)}, and the proof gives 𝐄T_p(ε) ≤ C_pn²W log(1/ε). This is Theorem 1.9(b) of the source without log n, for every 1 < p < ∞.
