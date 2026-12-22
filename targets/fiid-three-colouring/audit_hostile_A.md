Curated by Paata Ivanisvili

# Hostile audit of constructor_A.md (N193, factor-of-IID colourings of regular trees)

File audited: `constructor_A.md`, md5 9275f6de307c0b1a5c7dd49f7dcedb2b (checked), with `code_A/`. Audit: 21:57 PT to 22:55 PT, Monday 21 December 2026. No `blind_*` file was opened.

## 1. Verdict

| Claim | Verdict |
|---|---|
| Theorem 1: χ_IID(T_4) = χ^Γ_IID(T_4) = 3 (Thornton, Problem 4.1) | **VALID** |
| Theorem 3: χ_IID(T_6) = 4, χ_IID(T_5) ≤ 4 | **VALID** |
| Lemmas 1–4, Proposition 5, Lemma 6 | **VALID** |
| Proposition 7 | **VALID WITH FIXES** (one sentence is missing, F3) |
| Certificate for (H), (d,k) = (4,3), (5,4), (6,4) | **VALID** (confirmed by an independent program, and for (4,3) by a published closed form) |
| Theorem 2: k(1−1/k)^{d/2} ≥ 1, also for approximate colourings | **VALID**, but **not new in substance**; the credit must be corrected (F2) |
| Proposed sheet text | **VALID WITH FIXES**: "the asymptotic constant" is not open (F1); credit (F2) |

**Overall: VALID WITH FIXES.** I tried to find a fatal error in Lemma 4, Proposition 5 and Lemma 6, on paper and by brute force, and found none. All fixes are minor and specified in Section 2.

**Novelty.** Theorem 1 and the upper bounds in Theorem 3: new as far as I can tell. The lower bounds (Theorem 2, hence χ_IID(T_6) ≥ 4): known in substance, see F2.

## 2. Required fixes

**F1 (error in Section 11 and in the sheet text).** Section 11 gives (1+o(1))d/(2 log d) as the known lower bound, and the sheet text lists "the asymptotic constant" as open. This is false: Rahman–Virág (Ann. Probab. 45 (2017) 1543–1577) show that FIID independent sets of T_d have density at most (1+o(1))(log d)/d, so χ_IID(T_d) ≥ (1−o(1))d/log d, and with Bernshteyn's upper bound χ_IID(T_d) = (1+o(1))d/ln d. The sheet N193 already says so in Section 2. Delete "and the asymptotic constant" and correct Section 11.

**F2 (credit; Section 12, "New here", and the sheet text).**
- *The bound of Theorem 2.* It is exactly the first moment bound of Molloy and Reed for random d-regular graphs: "If k(1−1/k)^{d/2} < 1, then a random G ∈ G_{n,d} is a.a.s. not k-colourable" (Shi–Wormald, Combin. Probab. Comput. 16 (2007) 459–494, Theorem 1.3, with proof). The passage from random graphs to FIID processes is the emulation argument already used in Lyons–Nazarov, Section 5. For FIID 3-colourings and d = 6 (hence for all d ≥ 6) the obstruction is stated and proved in E. Aronesty, *Dependence range in invariant three-colourings of regular trees*, arXiv:2612.08173v1 (4 December 2026), Section 1, by the same edge–vertex entropy inequality. His two lines give the bound for every k (A2 below). So "the explicit bound of Theorem 2 for colourings" has to be removed from "New here". What remains is the formulation for all k, for approximate colourings and for all simply transitive groups.
- *The entropy inequality.* According to Backhausz–Gerencsér–Harangi themselves, inequality (1) is implicit in L. Bowen's work, was proved in a special setting by Rahman–Virág, and in full by Backhausz–Szegedy (Random Structures Algorithms 53 (2018) 389–416).
- *"The linearization (8.1)" is not new.* Shi and Wormald (Colouring random 4-regular graphs, (4.21)–(4.22)) reduce their equations to a linear system with the same time variable, for general d, k. Condition (H) corresponds to conditions (i), (ii) of Theorem 1.2 of their second paper. Their closed form for d = 4 (Section 11) is the solution in Section 9 of the constructor's file (checked, Section 3, point 8).
- Also name D. Achlioptas and C. Moore (J. Comput. System Sci. 67 (2003) 441–471), whose argument Thornton adapts.
- *New* and correctly claimed: the active vertices are treated one after the other in the order of time stamps, on the infinite tree this is well defined, it makes no errors and preserves the class 𝒮; hence exact colourings.

**F3 (Proposition 7(b),(c), one sentence missing).** The constant Λ is a bound and a Lipschitz constant on 𝒦 ⊂ [0,1]^𝒯, and it is applied to the solution z̄; so one needs z̄ ∈ [0,1]^𝒯. Add: *in each phase the entries of the matrix of (8.1) off the diagonal and outside the row of T_j are ≥ 0, and z_{T_j} > 0; so all coordinates stay ≥ 0. Moreover (Σ_t z_t)′ = −(2/k)Σ_a a z_{(a,2)} − h/a_{T_j} < 0, so Σ_t z_t ≤ 1.* (Both facts checked exactly in `certificate_audit.py`.)

**F4 (cosmetic).** In `certificate.out` the numbers after "B(end) <=" are rounded to nearest, so the last digit is not a bound (true value for (4,3): −0.0043975…, printed −0.004398). The table in Section 9 is correct.

## 3. The attack points

**1. Match.** The verbatim question on the sheet agrees with arXiv:0911.0092v3, Section 5, p. 14. Thornton's Problem 4.1 reads: "Does F2 have a measurable 3-coloring? It is unclear whether the present method is enough to answer this question." His introduction defines the question: the measurable chromatic number of the Bernoulli shift of F₂, equivalently the least k for which T_4 admits an F₂-fiid k-colouring, with labels in [0,1] and up to null sets. An Aut(T_4)-factor is an F₂-factor, so Theorem 1 answers it, for a stronger symmetry. The question for all free actions of F_n is separate (his Problem 4.2 is of this kind); Theorem 1 does not touch it. The lower bounds are proved for every simply transitive Γ, so the two versions of χ_IID agree for d = 4, 6.
*Useful addition:* Problem 1.1 of the list "Descriptive graph theory" (AIM) asks for the shift on 2^{F₂} with the coin-flip measure ("It is either 3 or 4"). By L. Bowen, *Weak isomorphisms between Bernoulli shifts* (Israel J. Math. 183 (2011) 93–102, arXiv:0812.2718), this shift factors onto the shift on [0,1]^{F₂}; if π is the factor map and c the 3-colouring, then c∘π is a measurable proper 3-colouring almost everywhere. So the answer to that problem is 3 as well.

**2. Lemma 2.** Correct. In one treatment the set of coloured vertices is connected at all times, so in a tree an uncoloured vertex has at most one neighbour in it and loses at most one colour. So no list becomes empty, a list of size ≥ 3 cannot force, and a list that shrinks to one colour is used at once. (ii)–(iv) hold because time stamps of different sources differ. *Brute force* (`structure_test.py`, written from the statements only): 274,000 random trees with random lists, active sets, time stamps and random orders of the forced colourings; (i)–(iii) were tested at every vertex and edge, (iv) at one random vertex per instance, without a failure.

**3. Lemma 3.** Correct. L_f(w) is a function of the family (f|T_{x|y}), (y,x) ∈ ∂Q∖W, so by Lemma 1(iii) it is independent of the fresh branches. Given that w′ is coloured, its colour is uniform because the conditional law of (branch, labels) is invariant under the colour permutations. The three cases exhaust the possibilities (one hit and |L| ≥ 3, or a colour outside L, leaves two colours). The induction is over sets Y_{w′} ⊂ T_{w′|w} with fewer vertices. ε+(1−γ)U+(d²/2)U² ≤ U for ε ≤ γ²/(2d²): recomputed.

**4. Lemma 4.** Correct.
- (1)–(3): I checked the classification of non-defects, the monotonicity (left-passed vertices form an initial segment, right-passed vertices a final segment, at most one closed vertex, only between them), and Q* ≤ P*+2. The brute-force program computes the classes from the times only and confirms all of this in 66,000 events in which one more vertex changes the outcome at o, at distances up to 17.
- (5), order of revelation: at each step one conditions on x_{j−1}, x_j ∈ R_f and on data outside T_{x_j|x_{j−1}}; by (S4) and the independence of the labels the next branch is fresh. For a block that is open from the outer end one first reveals only the sizes of the lists and the next vertices (factor ((k/2)g/(d−1))^ℓ). Given this the ℓ lists are independent and uniform, and reading them backwards gives (2/k)^ℓ. Correct. That x_j is a defect is decided by β_{x_j}, f and the labels outside T_{x_{j+1}|x_j} (given x_{j+1} ∈ R_f), so the branch behind x_{j+1} stays fresh.
- Count: ℓ free vertices and k² pairs of colours per interval, factor (d−1) for the free vertex, sum ≤ 2dWε: recomputed.
- The two-sided structure is not needed: every interval of non-defects among z_1,…,z_{m−1} is open from its outer end. This gives a shorter second proof (A1).

**5. Proposition 5.** Correct. The limit is taken along balls, which are canonical, so f′ is given by a strictly equivariant rule on an Aut(T)-invariant set of full measure; the uncountability of Aut(T) plays no role. (S1), (S2) at v depend on B(v,1) only and pass to the limit. (S4): the identity E[1φφ′]E[1] = E[1φ]E[1φ′] follows for Φ_{Y_n} from the product formula used for (φ,φ′), (φ,1), (1,φ′), (1,1), and it passes to the limit for functions of finitely many vertices; types near the edge are determined on each side because both ends are uncoloured.

**6. Lemma 6.** Correct. The main term uses mass transport for a signed kernel, with absolute convergence from (7.1); the expected number of reached vertices at distance n is a_s g^{n−1}, and the change of type at a reached vertex is as in the text. Steps 1–3 are deterministic implications: tested on 134,000 instances with N_𝒜 ≤ 1 and 𝓔 not occurring (35,000 of them with N_𝒜 = 1), without a failure. In (7.1) the three blocks b–o, x–b, x′–b are open from their outer ends for some colour, so the bound k³∏(g/(d−1))^{(n_i−1)^+} is right and E N(o)² < ∞. C₁ depends on (d,k,γ) only (p ≤ 1 is used). *Numerical test* (`step_test.cpp`, one step at g = 0.891 on 10⁶ vertices): Δz/ε tends to F (type (4,3): −0.263, −0.323, −0.373, −0.388, −0.400 for ε = 0.04, 0.02, 0.01, 0.005, 0.0025; F = −0.4015), and (Δz/ε−F)/ε stays bounded.

**7. Proposition 7.** Correct with F3. dt/ds = h/(a_Tz_T) turns F(·;e_T) into (8.1): recomputed. S and h are linear, so 𝒦 is convex. γ and s₀ come from the path, then C₁, ε₀, Λ, ϱ, and N is chosen last: no circularity. Mean offspring = 1+B/S. In the last step each vertex has a list of ≥ 2 colours, so one colour different from the parent's colour is always left.

**8. Certificate.** `certificate.py` read line by line: the Taylor tail (2x^{13}/13!), rounding (n·2^{−200} in the ℓ¹ norm), error propagation, and the lower bound between grid points (linear interpolation minus (δ²/8)sup|φ″|, sup‖z‖₁ ≤ 2‖z‖₁) are correct; the matrices agree with (E z), S, h, B. I reran it: same output. *Own verification* (`certificate_audit.py`, nothing imported from `code_A`): the generator is obtained by enumerating all lists and colours in one exposure; own integer interval arithmetic; positivity on whole steps from Taylor coefficients in the time.

| (d,k) | S ≥ | h ≥ | z_T ≥ | B at the end |
|---|---|---|---|---|
| (4,3) | 0.10713 | 0.04432 | 0.00688 | −0.004397503 |
| (5,4) | 0.28066 | 0.20108 | 0.00424 | −0.009982802 |
| (6,4) | 0.15439 | 0.09540 | 0.00480 | −0.006668916 |

*Signs and weights.* S(Mz) = −2S(z) holds exactly in every phase: every exposed edge removes two uncoloured half-edges. So S(z(s)) = d·e^{−2s}, and S > 0 is automatic. For (4,3) the eigenvector identities of the closed form were verified exactly in ℚ(√17), and the signs of S, h, z₃₂, B by interval evaluation. The solution also agrees to 10^{−14} with the closed form published by Shi and Wormald, including their values at v₀ = 2.1530 (`compare_shi_wormald.py`).
*Simulation* (`simulate.cpp`, own code, 10⁶ vertices, ε = 0.005): no conflict; densities agree with (8.1) within 0.0011; types at the two ends of uncoloured edges agree with the product law q×q within 2 standard errors; the completed colourings have 1, 0, 0 improper edges for (4,3), (5,4), (6,4), all inside uncoloured components that contain a cycle.

**9. Theorem 2.** Correct. A simply transitive group on T_d is a free product of copies of ℤ/2 and ℤ. The two counting formulas agree with complete enumeration for n = 4, 6, 8, including zero entries (`counting_check.py`). The coefficient of H(p) is 1−2b−a = 1−d. δ → 0: compactness and continuity suffice. Step 2: no violation for 40,000 random edge laws. The thresholds are sharp for this inequality: at d = 5, 9, 14 the value for k = 3, 4, 5 is still ≥ 1. Monotonicity in k and d: clear.

**10. Consistency.** T_3: (H) holds for (3,3) (there g ≤ 2/3 always; checked with `extension.py 3 3`), in agreement with χ_IID(T_3) = 3. (H) has to fail where Theorem 2 forbids a colouring, and it did in all trials. The classes have density about 1/k, below the known densities of FIID independent sets. The spectral bound for FIID processes (correlation of neighbours at most 2√(d−1)/d) allows correlation −1/(k−1). Shi–Wormald's results for random 4- and 6-regular graphs agree. Marks' theorem (Borel chromatic number 2n+1 for F_n) concerns colourings defined everywhere; no contradiction. For large d the bound of Theorem 2 is weaker by a factor 2 than Rahman–Virág.

**11. Novelty.** arXiv title/abstract search, all hits since February 2024 read by title: "factor of iid" (31 in all years), "factor of i.i.d." (30), FIID (9), "measurable chromatic" (21), "Borel chromatic" (29), "descriptive combinatorics" (18), "regular tree(s)" with colouring, "4-regular tree", "free group" with "chromatic number", Bernoulli shift with colouring; the listings of 15–21 December 2026 in math.LO, PR, CO, DS, cs.DM, cs.DC; web search in 10 phrasings; citing works of arXiv:2402.02575 (one citation index lists one paper, arXiv:2410.17483, not relevant; a second one counts two, but its list was not accessible). Opened (relevant parts): arXiv:2402.02575, 0911.0092, 1706.04937, 1402.0485, 1401.4197, 1406.4420, 2407.10006, 2601.19045, 2609.33890, 2612.08173, 2602.05185, both papers of Shi and Wormald, and the AIM list. In February and September 2026 (arXiv:2602.05185 and slides of a seminar talk on it) only the *approximate* value 3 is quoted. **No solution of Problem 4.1 and no FIID 4-colouring of T_5 or T_6 found.** Not read in full: Z. He, *An expanding graphing with arbitrarily accurate but no measurable three-coloring* (3 December 2026, DOI 10.5281/zenodo.24766262); the server refused automated access, and only the abstract and the main theorem were read, as quoted by a search engine. It gives a graphing of maximal degree 7 with approximate but no exact measurable 3-colourings. That is no contradiction, and it shows that the step from "approximate" to "exact" has content.

**12. Sheet text.** See F1, F2 and Section 5.

## 4. Optional improvements (mine; not needed for the validity)

**A1. A shorter proof of Lemma 4.** Let z ∈ 𝒜 and θ_Y(o) ≠ θ_{Y′}(o). For i < m let Y_i, Y_i′ be the components of Y∖{z_{i+1}}, Y′∖{z_{i+1}} containing z_i, and Y_m = Y, Y_m′ = Y′. By Lemma 2(ii), θ_{Y_i}(z_i) is determined by data that are the same for Y and Y′ and by θ_{Y_{i−1}}(z_{i−1}). So θ_{Y_i}(z_i) ≠ θ_{Y_i′}(z_i) for all 1 ≤ i ≤ m, and all z_i are in R_f. If z_i, i < m, is not a defect, the only possible event at z_i in these one-sided processes is the hit by z_{i−1}; so z_i is coloured if and only if |L_f(z_i)| = 2 and the colour of z_{i−1} is in L_f(z_i). Let z_α,…,z_β be a maximal interval of non-defects among z_1,…,z_{m−1}, and take the process in which z_β is coloured. Going back from β to α, all these vertices are coloured in it. So (z_α,…,z_β) is open from z_α for one colour. With the computation in (5) an interval of ℓ vertices has weight k·g^ℓ, so W can be replaced by 1+k/γ. No closed or free vertices occur, and Lemma 2(iv) is not needed. (Tested on 17,000 events in `structure_test.py`.)

**A2. Step 2 of Theorem 2 in two lines.** With I_u = 2H(p)−H(q^u), Ψ ≥ 0 says Σ_jI_{t_j}+½Σ_iI_{s_i} ≤ H(p) ≤ log k. If q^u has no mass on the diagonal, the log-sum inequality gives I_u ≥ −log(1−Σp_i²) ≥ log(k/(k−1)). So (d/2)log(k/(k−1)) ≤ log k.

**A3. χ_IID(T_{d+1}) ≤ χ_IID(T_d)+1 and χ_IID(T_d) ≤ χ_IID(T_{d+1}).** First: give a new colour to an FIID maximal independent set; the rest has degrees ≤ d; attach pendant branches with fresh labels to obtain copies of T_d, and colour them. Second: attach one pendant branch to each vertex. Consequences: χ_IID(T_5) ≤ 4 already follows from Theorem 1, without the certificate for (5,4); and χ_IID(T_7) ∈ {4,5}.

**A4. Further degrees (my addition; it needs its own audit before use).** (H) also holds for (9,5) and (13,6): `extension.py`, interval arithmetic, 89 and 114 phases; confirmed with the constructor's ball-arithmetic routine applied to the stored phases; on random 9- and 13-regular graphs the same rule produced no conflict (`simulate_greedy.cpp`). With Proposition 7, A3 and Theorem 2: **χ_IID(T_d) ∈ {4,5} for 7 ≤ d ≤ 9 and χ_IID(T_d) ∈ {5,6} for 10 ≤ d ≤ 13.** For d ≤ 10 this is the table of Shi and Wormald for random regular graphs. The heuristic choice of phases finds no solution for (5,3), (7,4), (10,5), so the exact values for d = 5, 7,…,13 need another idea.

## 5. Wording accepted for the sheet

```latex
\item[(1)] \emph{Exact values for $d=4$ and $d=6$.} $\chi_{\mathrm{IID}}(T_4)=3$. This answers \cite[Problem~4.1]{Th}: the Schreier
graph of the Bernoulli shift $F_2\curvearrowright[0,1]^{F_2}$ has a measurable proper $3$-colouring almost everywhere. Moreover
$\chi_{\mathrm{IID}}(T_6)=4$ and $\chi_{\mathrm{IID}}(T_5)\in\{3,4\}$. The colourings are factors with respect to the full group
$\mathrm{Aut}(T_d)$; the lower bounds hold for every group that acts simply transitively on the vertices.
\item[(2)] \emph{Lower bounds used.} If $T_d$ has FIID proper $k$-colourings, or only approximate ones, then $k(1-1/k)^{d/2}\ge1$. Hence
$\chi_{\mathrm{IID}}(T_d)\ge4$ for $d\ge6$, $\ge5$ for $d\ge10$ and $\ge6$ for $d\ge15$. This is the first moment bound of Molloy and Reed
for random $d$-regular graphs (\cite[Theorem~1.3]{SW2}) in the setting of factors; for $3$-colourings and $d\ge6$ it is noted in
\cite{Aro}.

\emph{Proof in brief.} (2): for an FIID process on $T_d$ the entropies satisfy $\frac d2H(\mathrm{edge})\ge(d-1)H(\mathrm{vertex})$, so the
mutual information of the colours at the ends of an edge is at most $\frac2d\log k$; for a proper colouring it is at least
$\log\frac k{k-1}$. (1): in the greedy list-colouring algorithm of Achlioptas--Moore, Shi--Wormald and Thornton a small random set of
uncoloured vertices is activated, coloured from its lists, and forced colours are propagated. We treat the active vertices one after the
other, in the order of i.i.d.\ time stamps. On a tree a single cascade never creates a conflict, so all partial colourings are proper and
all lists keep at least two colours. The cascades are subcritical, so each vertex is influenced by finitely many active vertices and the
rule defines a factor of the i.i.d.\ labels; the two sides of an edge with uncoloured ends stay conditionally independent. The densities of
the vertex types follow the differential equation of Shi--Wormald and Thornton, which is linear with rational coefficients in a suitable
time. A finite certificate in exact arithmetic shows that the uncoloured components become finite while the cascades are still
subcritical; finite trees with lists of size $\ge2$ can be coloured.

\emph{Still open:} whether $\chi_{\mathrm{IID}}(T_5)$ is $3$ or $4$, and the exact values for $d\ge7$. (Asymptotically
$\chi_{\mathrm{IID}}(T_d)=(1+o(1))\,d/\ln d$ is known, see Section~\ref{sec:prev}.)
```
Bibliography: `Aro` = E. Aronesty, *Dependence range in invariant three-colourings of regular trees*, arXiv:2612.08173 (2026); `SW2` = L. Shi, N. Wormald, *Colouring random regular graphs*, Combin. Probab. Comput. 16 (2007) 459–494. The literature status of the problem stays PARTIALLY SOLVED, since it asks for all d. In Section 2 of the sheet, "only χ_IID(T_4) ∈ {3,4} and χ_IID(T_6) ≤ 5 are known" has to be read as "in the literature".

## 6. Files and limits

`code_audit_A/`: `structure_test.py`, `certificate_audit.py`, `compare_shi_wormald.py`, `counting_check.py`, `step_test.cpp`, `simulate.cpp`, `simulate_greedy.cpp`, `extension.py`, with outputs `*.out` and `extension_phases.json`. Simulations are evidence, not proof. All runs used `nice -n 10`; three simulation runs of about one minute overlapped by mistake, everything else ran one process at a time. Not done: a formal verification; an audit of A4 by a second person.
