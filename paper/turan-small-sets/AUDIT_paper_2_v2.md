# Paper audit 2, version 2: `paper/turan-small-sets/` (problem N234)

Paper auditor 2 for version 2, working independently of auditor 1.

- **Audited.** The source and code of commit 54e61e30, and the version-2 `main.pdf` in the working tree. The commit holds the source only; the PDF at HEAD (7748ddb8) is still that of version 1, and nothing else in `paper/turan-small-sets/` changed after 54e61e30.
  - `main.tex`: md5 e1e799cdcf317d4b2079708b686521e1, 1284 lines;
  - `main.pdf`: md5 4008968a6e30b06b775f20b8798b9121, 30 pages.
  - The changes from version 1 (0d2701a3) were read from the text diff `git diff 0d2701a3 54e61e30 -- paper/turan-small-sets/main.tex` only.
- **Read.** `targets/ROLES.md`, `STATUS.md`, `targets/turan-small-sets/AUDIT.md`, `constructor_B.md`, `audit_hostile_B.md`, `blind_reconstruction_B.md` (with `blind_statements_B.md`) and `NOTE.md` §1.
- **Scratch.** `code_audit2_v2/` contains:
  - `rerun.sh`, the reruns of `code/`;
  - `constants_v2_check.py` and `constants_v2_check.txt`, an independent check of every numerical constant of §9;
  - `rerun_outputs/`, the rerun outputs.

## Verdict: **PASS WITH FIXES**

Every new statement of version 2 is proved correctly and completely as written. This covers:
- Lemma 9.1 (G) with the sharp constant 100/101;
- Lemmas 9.3 (VP), 9.4 (AP) and 9.8 (MV);
- Theorem 9.2 (VW) and Remark 9.5;
- Theorem 9.6 (P);
- Corollary 9.7 and Theorem F;
- Theorem 9.9 (G);
- Corollary 9.10 and Remark 9.11.

I found no gap and no wrong constant. Further results:
- The flagged mathematical items all hold. The flagged descriptive passages in §1.5 and §12 need the fixes below.
- The build is clean, and with the date pinned it is bit-identical to the version-2 `main.pdf`.
- The reruns reproduce the committed outputs. The version-1 `worst_case.py` reaches the 600 s limit, and the 16 lines it prints by then agree (§4).
- The writing rules are met.

There are six required fixes, all wording. Four sentences that summarize coverage claim more than the theorems give (R1, R2, R5, R6), one connective asserts an implication that does not hold (R4), and one sentence misdescribes the numerical data it quotes (R3). No statement, proof or constant has to change. I applied all six fixes to a copy in `/tmp`, and it builds cleanly (three passes, no warnings, 30 pages).

## Required fixes (exact; line numbers of `main.tex` at md5 e1e799cd…)

**R1. §1.5 "What remains open", l. 197.**
- Old:
  `Neither the $L^2$ concentration inequality~\eqref{eq:missing} for the slow parts nor a complete Tur\'an lemma with loss $e^{o(k)}$ is needed when the clusters have size $o(n)$.`
- New:
  `Neither the $L^2$ concentration inequality~\eqref{eq:missing} for the slow parts nor a complete Tur\'an lemma with loss $e^{o(k)}$ is needed for the configurations of Theorem~F and Corollary~\ref{cor:G}.`
- Reason: As written, the sentence covers every configuration of clusters of size o(n). That includes the sparse clusters listed as open two sentences later. For those, §12 shows that the slow vector is a genuine obstruction: when every h_j is a multiple of e^{iΛt}−1, every period is irregular. It also includes the normalization of Remark 9.11(a), which the methods do not cover. What is proved is that neither ingredient is used for the classes of Theorem F and Corollary 9.10.

**R2. End of §8, l. 828** (sentence new in version 2).
- Old:
  `Section~\ref{sec:prog} removes the bound on the cluster size.`
- New:
  `Section~\ref{sec:prog} allows clusters of size $o(n)$ along progressions (Corollary~\ref{cor:Qprog}) and, when the largest gap is at most a constant times the smallest one, at arbitrary positions (Corollary~\ref{cor:G}(b)), in both cases under a density condition; it does not cover the normalization of Proposition~\ref{prop:P10} when the cluster size is unbounded (Remark~\ref{rem:G}(a)).`
- Reason: The sentence follows directly after the class of Proposition 8.7, which is normalized by ω_k−ω_1 ≤ κ′(n−1)γ. Remark 9.11(a) says explicitly that §9 does *not* extend that class to unbounded s. The size must also remain o(n), and Corollaries 9.7 and 9.10(b) need n ≥ c·ms and n ≥ c·ks respectively.

**R3. §11.1, N6, l. 1148.**
- Old:
  `and it does not grow with $m$; for instance,`
- New:
  `and it levels off as $m$ grows; for instance,`
- Reason: The values quoted next, 9.1, 22.6, 24.7 and 25.0 for m = 4, 16, 64, 256 (and 0 for m = 1), grow by a factor of 2.7 before levelling off near 0.61(s+Λ). For s = 1 and Λ = 10 they are 0, 3.97, 5.88, 5.86, 5.94. The data support a bound uniform in m, not "does not grow".

**R4. §12, item (5), l. 1162.**
- Old:
  `is not of the form considered in Theorem~F or in Corollary~\ref{cor:G}(b); in particular, there is no $\gamma$ with`
- New:
  `is not of the form considered in Theorem~F or in Corollary~\ref{cor:G}(b); moreover, there is no $\gamma$ with`
- Reason: The second clause is the content of Corollary 9.10(a). That class is not contained in those of Theorem F and Corollary 9.10(b): groups may be wide (w ≫ s), there is no density condition, and the spread is normalized by (n−1)γ. So "in particular" asserts an implication that does not hold.

**R5. §12 "Configurations covered and not covered", l. 1171.**
- Old:
  `and hierarchical configurations, in which groups of size $o(n)$, each made of arbitrarily many small clusters, are separated by gaps much larger than their widths, by Corollary~\ref{cor:G}(a).`
- New:
  `and hierarchical configurations, in which groups of size $o(n)$ and width $w$, each made of arbitrarily many small clusters, are separated by gaps $\gamma\ge\gamma_1(s,w)$ with $\Lambda(P)\le\kappa''(n-1)\gamma$, by Corollary~\ref{cor:G}(a).`
- Reason: Corollary 9.10(a) needs γ ≥ γ_1(s,w) = 3840πC_V(s+w+1), so the gaps must be large compared with the group sizes as well as the widths. It also needs the spread condition Λ(P) ≤ κ″(n−1)γ. Neither follows from "gaps much larger than their widths": groups with w ≪ s, or very unequal gaps, are excluded. The new text is the precise version already in Remark 9.11(b).

**R6. §12 "The missing ingredients", l. 1183, two sentences.**
- Old (a):
  `It is not needed when $s=o(n)$: Theorem~\ref{thm:P} uses`
- New (a):
  `It is not needed for dense progressions with $s=o(n)$, that is, with the frequencies of each $h_j$ in an interval of length $O(s)$ and $n\ge c\,ms$: Theorem~\ref{thm:P} uses`
- Old (b):
  `So the behaviour of the slow vector is not the obstruction for progressions of clusters of size $o(n)$.`
- New (b):
  `So the behaviour of the slow vector is not the obstruction for dense progressions of clusters of size $o(n)$; for the sparse clusters above it is an obstruction to this argument.`
- Reason: As written, both sentences contradict the "Sparse clusters" item a few lines earlier (l. 1175: "The obstruction is real: … every period of length 2π/D is irregular"). That item concerns progressions of clusters of size s = o(n), for example s = 2. Theorem 9.6 and Corollary 9.7 need cluster frequencies in [0, κs] (or D ≥ D_1) and n ≥ c·ms.

## 1. Own check of the new proofs

**Lemma 9.1 (G) and its sharp constant.**
- *Reduction.* With c = 1/10 and a ≠ 0, the event |Y| < (K/10)|X| implies |Y′| < c|X′|, because ‖b‖ ≥ K‖a‖. Take X′ = G_1 and Y′ = αG_1 + βG_2, where G_1, G_2 are independent standard complex Gaussians coming from an orthonormal pair e_1, e_2.
- *Quadratic form.* |Y′|² − c²|X′|² = G\*MG. Expanding |αG_1+βG_2|² confirms the entries of M. Its trace is 1 − c² and its determinant is −c²|β|², so it has eigenvalues λ > 0 > −μ with λ − μ = 1 − c² and λμ = c²|β|².
- *Probability.* P(λ|G̃_1|² < μ|G̃_2|²) = ∫e^{−y}(1−e^{−μy/λ})dy = μ/(λ+μ) = μ/(2μ+1−c²). This increases in μ, and μ increases in |β|. At |β| = 1 we get (μ+1)(μ−c²) = 0, so μ = c², and the bound is c²/(1+c²) = 1/101.
- *Sharpness.* Equality holds for a ⊥ b and ‖b‖ = K‖a‖ when a ≠ 0. (For a = 0 the probability is 1; see the optional suggestions.)
- *Numerics.* `constants_v2_check.py` confirms monotonicity on a grid of |β|, checks trace, determinant and μ/(λ+μ) for 200 random (α, β) to 1e−15, and runs a 4·10⁶-sample Monte Carlo at a ⊥ b (0.00999 against 0.00990, within 2σ).

**Lemma 9.3 (VP): the random Gaussian reduction and measurability.**
- f_u = Σ ū_j q_j is a polynomial of degree ≤ d, and f_u ≢ 0 almost surely because f_u(t_0) is a nondegenerate Gaussian.
- Lemma G with a = q(τ_k), b = q′(τ_k) and K = L gives P(τ_k ∈ Z_u) ≥ 100/101.
- **Measurability.** The witnesses τ_k are fixed before the randomization, one per period, and each event {τ_k ∈ Z_u} = {|f_u′(τ_k)| ≥ (L/10)|f_u(τ_k)|} is closed in u. So the count is a finite sum of indicators of closed sets. No measurability of a random set of periods is needed.
- **Lemma W only on polynomials.** Lemma 7.1 is applied to f_u, a polynomial of degree N ≤ d, with K = L/10. It gives at most N ≤ d compact intervals of total length ≤ 10C_W d/L, and a compact interval of length ℓ meets at most ℓ/T + 2 periods.
- Since the i_k are distinct, the count is ≤ 10C_W d/(LT) + 2d almost surely, and comparing with the expectation gives the stated bound.

**Constants and Lemma 9.4 (AP).** I re-derived every number:
- **Degree bound.** d ≤ 4.33K_a + 13 + N_a ≤ 31(s+Λ+1). The coefficients are 30.10 and 24.71 against 31; on a grid with s ≤ 400 and Λ ≤ 2000, max d/(s+Λ+1) = 29.97.
- **Factorization step.** Lemma 2.5 with m = s−1 and W = 2:
  - (i) gives deg Q ≤ N_a;
  - (iv), with the identity π(s−1+N_a)Σ_a = (π/2)(s−1+Λ/π)(s−1+4Λ/π), gives |Re β| ≤ 1.2534(s−1)+1.5958Λ;
  - (v) gives |Im β| ≤ (3π/2+1/4)(s−1) + (2+1/π)Λ ≤ 4.9625(s−1)+2.3184Λ;
  - hence |g′/g| ≤ 6.7159(s−1)+5.5508Λ ≤ K_a.
  - The n(f) = 1 case uses μ ≤ Λ ≤ K_a.
- **Cauchy and tail estimates.** Cauchy's estimate gives |a_k| ≤ e^{K_a}. The tails are Σ_{k>ℓ}2^{−k} = 2^{−ℓ} and Σ_{k>ℓ}k2^{1−k} = 2(ℓ+2)2^{−ℓ}. Also e^{3K_a/2}2^{−ℓ} ≤ 2^{−ℓ/2−6}, and max_{y≥0}(y+2)2^{−y/2} = 2.1230 < 2.13, so 2.13/32 < 1/10.
- **Final estimates.** f − f̃ = g(0)(e^ψ−S)Q gives |f − f̃| ≤ |f|/10. Using gQ′ = f′ − (g′/g)f gives |f′ − f̃′| ≤ |f′|/10 + (K_a+1)|f|/10.

**Theorem 9.2 (VW).**
- *Constant.* C_V = 31·1.01·(20C_W+½) ≥ 3950 ≥ 7. For K < K_a+1 the trivial count 1/T = K/θ < 7(s+Λ+1)/θ suffices.
- *Perturbation.* For K ≥ K_a+1, Minkowski's inequality transfers the bounds of Lemma 9.4 to the vectors.
- *Witnesses.* At a witness τ with h(τ) ≠ 0: ‖h̃′‖ > (1−2ε)K‖h‖ ≥ ((1−2ε)/(1+ε))K‖h̃‖ = (8/11)K‖h̃‖ ≥ (K/2)‖h̃‖. If h(τ) = 0, then h̃(τ) = 0 and the inequality is trivial.
- *Count.* Lemma 9.3 with L = K/2 gives 1.01(20C_W/θ+2)d ≤ C_V(s+Λ+1)/θ, using 2 ≤ 1/(2θ).
- **Independence of m.** m enters only through the ℓ² norm in Lemma G, and Lemma W sees the single scalar polynomial f_u.
- The paper uses the polynomial-approximation route, which is complete. The Jensen and Harnack route is only sketched in Remark 9.5(c) and labelled "we do not give the details". Its key m-independent step is the ℓ² sum: on a disc around I, ‖h(z)‖² ≤ e^{O(s+Λ+1)}Σ_j sup_I|h_j|² ≤ e^{O(s+Λ+1)}C_2∫_I‖h‖², with C_2 = 2(2A_N)^{2(s−1)}, via Lemma 2.5 and the first part of Lemma 8.4 summed over j. That step is correct, and the hostile audit checked the full version.

**Remark 9.5.**
- (a) Corollary 2.6 applied to f_u, with λ′ + 3.81Λ(f_u) ≤ 3.81Λ. If K ≥ 20K_c, then K/10 − K_c ≥ K/20 and Lemma W is applied to Q_u. The count (s−1+Λ/π)·1.01(20C_W/θ+2) is correct.
- (b) Lemma 9.3 with L = K and d = s−1 gives 1.01(10C_W/θ+2)(s−1).
- (c) The sharpness example h_0 = e^{iΛt}−1 has about Λ/(2π) zeros, each producing about 2/θ irregular periods, for about Λ/(πθ) in total.
- The Edelman–Kostlan intensity (1/2π)Δlog‖h‖ is stated correctly.

**Theorem 9.6 (P).**
- *Setup.* T = 2π/D ≤ 1/(64C_V(s+Λ+1)) ≤ 1/64, K = D/(8π), θ = ¼.
- *Measure of the excluded periods.* Bad periods have measure < 1/8. Irregular periods number ≤ 4C_V(s+Λ+1) and have measure ≤ 8πC_V(s+Λ+1)/D_1 = 1/16. The end piece has measure < 1/16. So |I∖G| < ¼.
- **Choice of a good regular period.** Let F = {|h_{j*}| < λM_*} with λ = (2A_N)^{−(s−1)}. Lemma 2.2 gives |F| ≤ ½: otherwise M_* ≤ (A_N/|F|)^{n(h_{j*})−1}λM_* < M_*, and the case n(h_{j*}) = 1 is separate. So |G∖F| > ¼, and pigeonholing over at most 1/T periods gives ∫_W‖h‖² ≥ (T/4)λ²M_*².
- **Lemma 8.5 on W.** 1 − 2TK = ½, so ∫_W|P|² ≥ (T/8)λ²M_*² and sup_W|P| ≥ λM_*/√8.
- **Rescaling.** n(P_W) = n and |E_W| ≤ 8x. The spread satisfies T((m−1)D+Λ) ≤ 2πκ′(n−1) + 1/64, and 8x/(64(n−1)) ≤ x/8, so Theorem A's parameter is ≤ u_1 ≤ ½.
- **Factor.** sup_I|P| ≤ mM_* ≤ √8·m·(2A_N)^{s−1}·sup_W|P|.
- Part (b) is immediate.

**Corollary 9.7, Theorem F, and κ′ = 2/c.**
- *Density.* m − 1 < m ≤ n/(cs) ≤ (2/c)(n−1), so κ′ = 2/c. This is the hostile audit's fix, and it is incorporated.
- *Threshold.* D_1 ≤ 128πC_V(2+κ)s.
- *Case D ≥ D_1.* 16πκ′ + 1/8 = 32π/c + 1/8 ≤ K_1, so u_1 ≤ B(x)/7.2 < ½. Then √8·m(2A_N)^{s−1} ≤ e^{ε_n}, using m ≤ n/c and s ≤ φ(n).
- *Case D < D_1.* Λ(P) ≤ (m−1)D_1 + κs ≤ 128πC_V(2+κ)ms ≤ K_1(n−1), and Theorem A applies with u ≤ max{√x, (K_1x)^{1/3}}.
- **Exact form of Problem Q.** x_0 ∈ (0,1] and B: (0,x_0) → [0,∞) with B(x) = O(x^{1/3}) → 0. Also ε_n ≥ 0, ε_n is nondecreasing, and ε_n = O(log n) + O(φ(n)) = o(n). The bound for n(P) passes to every n ≥ n(P) by monotonicity, and n(P) = 1 is trivial. This is the definition at l. 74–81. Theorem F's class and ε_n coincide with those of Corollary 9.7.

**Lemma 9.8 (MV).**
- *Growth of ‖h‖².* |(‖h‖²)′| ≤ 2K‖h‖² gives ‖h(t)‖² ≤ e^{2θ}‖h(a)‖².
- *Main term.* With 3π/γ = T/5 for T = 15π/γ, Lemma 2.9(c) gives ∫|F|² ≥ 0.8T‖h(a)‖².
- *Error term.* The diagonal part is T³β²/3. The off-diagonal part, after integration by parts, is a boundary term plus an integral, each at most (3π/(2γ))T²β² by Lemma 2.9(b). In total ∫|Δ|² ≤ (8/15)T³β².
- *Constants.* √0.8 − √(8/15)·(1/16)e^{1/16} = 0.84584, 0.8458² = 0.71538, and 0.7153e^{−1/8} = 0.63125.
- *Sanity check.* For random γ-separated sets, the smallest eigenvalue of the Gram matrix was ≥ 0.913, above the 0.8 used.

**Theorem 9.9 (G).**
- *Disjoint bands.* γ ≥ γ_1 > w, so the bands are disjoint and k ≤ n.
- *Excluded periods.* T = 15π/γ ≤ 1/512 and θ = 1/16. Irregular periods number ≤ 16C_V(s+w+1) and have measure ≤ 240/3840 = 1/16. Bad periods have measure < 1/8, and 1/8 + 1/16 + 1/256 < ¼.
- *Good period and bound.* The same period argument as in Theorem 9.6, followed by Lemma 9.8, gives sup_W|P|² ≥ 0.1575λ²M_*², and √0.1575 = 0.3969 ≥ 0.39.
- *Rescaling.* The rescaled spread is ≤ 15πκ″(n−1), and 15π·8 = 120π gives u_3.
- *Factor.* kM_* ≤ nM_*, and 1/0.39 < 2.6.

**Corollary 9.10 and Remark 9.11.**
- (a) x < 1/(960πκ″) gives (120πκ″x)^{1/3} < ½.
- (b) If γ ≥ γ_1, then κs < γ ≤ (n−1)γ, so Λ(P) ≤ (κ′+1)(n−1)γ and (a) applies. If γ < γ_1, then κ′(k−1)γ_1 + κs ≤ (3840πC_Vκ′(2+κ)+κ)ks ≤ K_G(n−1), using ks ≤ (2/c)(n−1), and Theorem A applies. x_0, B and ε_n are as stated.
- Remark 9.11(a)–(c) is correct, and (a) correctly records the class that the methods do not cover.

## 2. Flagged items

1. **Lemmas 9.3, 9.4 and 9.8:** VALID (§1 above).
2. **Constants in Corollary 9.7 (K_1, x_0, κ′ = 2/c) and Corollary 9.10(b) (γ_1(s,κs), κ″ = κ′+1, K_G, x_0, B):** VALID. They are re-derived above, and `constants_v2_check.py` checks them on parameter grids, taking C_V = 1 as the worst case for each inequality (all 46 checks OK).
3. **Remark 9.5(b),(c):** VALID. Part (c) is a sketch and is labelled as one; its m-independent growth step is correct.
4. **"For bounded s the class of Theorem F contains that of Theorem D" (l. 177): VALID.** Given s_0, Λ_0 and κ, take κ_F = max{Λ_0/s_0, 1}, c = 1/(s_0·max{κ,1}) and φ ≡ s_0. Then frequencies in [0,Λ_0] ⊂ [0,κ_F s_0], and m ≤ κ(n−1)+1 ≤ max{κ,1}·n gives n ≥ c·m·s_0. Here x_0 and ε_n change (ε_n = O(log n) in both); see the optional suggestions.
5. **§1.5 and §12 open configurations.**
   - The arguments for the quadratic set, the Cantor-type set and sparse clusters are correct:
     - Quadratic set: a split needs γ ≥ n/(2κ″), and consecutive gaps j+1 < γ/2 force one group with about γ/2 frequencies.
     - Cantor-type set: gaps (3^i+1)/2 against widths (3^i−1)/2, and the minimal gap 1 < γ_1.
     - Sparse clusters: when every h_j is a multiple of e^{iΛt}−1, ‖h′‖/‖h‖ ≥ Λ/2 > D/(8π) for D < 4πΛ.
   - Overclaims: R1, R2, R5, R6. Connective: R4.
6. **§1.7 verification account: VALID.** It matches `AUDIT.md`:
   - both checks of the second pass confirmed Lemma G, VW, P, Corollary Q-prog (with κ′ = 2/c), Theorem G, and Corollary G in its restricted form;
   - the proofs of Lemma G and VW follow the reconstruction;
   - the audit checked the Jensen and Harnack proof;
   - the reconstruction flagged the wider class.

   An optional nuance is listed below.
7. **[NSV] page numbers: correct.** Algebra i Analiz 14 (2002), no. 2, 214–234; St. Petersburg Math. J. 14 (2003), no. 2, 351–366. This agrees with the journal's archive at mathnet.ru (MR1925887) and with arXiv math/0108212. The other new items match their Crossref records:
   - [EK]: Bull. AMS 32 (1995), no. 1, 1–37;
   - [Of]: Proc. LMS (3) 14A (1965), 199–238;
   - [So]: Math. Res. Lett. 7 (2000), no. 4, 371–381.

## 3. Consistency

- **Abstract and introduction.** The abstract, §1.4 (Theorem F and the paragraph after it), §1.5, §1.6 and §1.7 agree with §9: same classes, same ε_n, same B. The exceptions are R1 and optional O4 and O5.
- **Numbering.** From the fresh `.aux`:
  - Lemma 9.1 (G), Theorem 9.2 (VW), Lemmas 9.3 and 9.4, Remark 9.5, Theorem 9.6, Corollary 9.7;
  - Lemma 9.8, Theorem 9.9, Corollary 9.10, Remark 9.11;
  - §11.1, eq. (12.1), Remark 7.3, Remark 8.6.
  
  These are the numbers used in the version-2 part of `STATUS.md` and in the brief.
- **Cross-references.** All references resolve (the log is clean). The new references in §1.4–§1.7, Remark 7.3(b), Remark 8.6, the end of §8, §11.1 and §12 point to the intended items.
- **§sec:open and the eq:missing discussion.** Consistent with §9 except for R1 and R6. The new "Configurations covered and not covered" subsection is correct except for R5.

## 4. Scripts rerun

The scripts were copied to `/tmp/rerun_v2/code`, because `constants.py` and `worst_case.py` write next to themselves; `code/` was not touched. Each was run under `nice -n 10 timeout 600` with single-threaded BLAS, in two chains. The conic solver starts extra threads, so while both chains ran my total briefly exceeded two cores. From the m = s = 8 run on, the solver chain was pinned to two CPUs. Comparisons are text diffs of the outputs.

| script (arguments) | time | result |
|---|---|---|
| `lemma_g_mc.py` | 5 s | identical to `lemma_g_mc.txt` |
| `r1_gauss.py` | 6 s | identical to `r1_gauss.txt` |
| `vw_count.py poly` / `exp` / `lat` | 32 / 84 / 75 s | identical to `vw_poly.txt`, `vw_exp.txt`, `vw_lat.txt` |
| `vw_adversarial.py 3000` | 167 s | identical to `vw_adv.txt` |
| `zeros_expect.py` | 14 s | identical to `zeros_expect.txt` |
| `theorem_p_check.py 4 4 0.05 20 80 320 1280` | 49 s | identical to `thp_44.txt` |
| `theorem_p_check.py 6 6 0.05 30 120 480 1920` | 464 s | result lines identical to `thp_66.txt` (solver warnings differ only in the file path) |
| `theorem_p_check.py 8 8 0.05 40 160 640` | 476 s | result lines identical to `thp_88.txt` (solver warnings differ only in the file path) |
| `verify_ratio.py 4 4 0.05 320`, `6 6 0.05 30`, `6 6 0.05 480` | 9 / 58 / 67 s | result lines identical to `ver_44_320.txt`, `ver_66_30.txt`, `ver_66_480.txt`; my capture also contains stderr solver warnings |
| `constants.py` (version 1) | 2 s | `constants.txt` identical |
| `worst_case.py` (version 1) | 600 s (timeout) | the first 16 of the 50 non-empty lines of `worst_case.txt` reproduced exactly; the full search takes longer than 600 s, and the script and its output are unchanged since version 1 |
| `search.py 0.02` (demo; no committed output) | 4 s | R/T_{n−1} = 1.00005–1.00021 for n = 3–6 |

The §11.1 numbers agree with these outputs:
- **N1:** 0.0099 at B = 1 and ρ = 0; exact 1/101.
- **N2:**
  - polynomials with near-common zeros: 25–27, 58–63 and 125–135, i.e. 5.00–7.94 times s+Λ+1;
  - polynomials with independent zeros: the count decreases to 0;
  - random sums: at most 5 irregular periods;
  - lattice model: 1.35–1.41 times s+Λ+1.
- **N3:** 9, 9, 9; 19, 19, 19; 43, 41, 34, with at most s components in every case.
- **N4:** the R values match. log R/(n−1) ∈ [0.0461, 0.0645] for D > s/x. L(0.05) = 0.4549. D_1 ≥ 1.588·10⁶(s+Λ+1).
- **N5:** the three 40-digit values match.
- **N6:** the range 0.125–0.61 is right, but the description "does not grow with m" is wrong (R3).

## 5. Writing rules

- **Author.** l. 50 is `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, rendered on page 1 as "Curated by Paata Ivanisvili". `pdfauthor={Curated by Paata Ivanisvili}`, and `pdfinfo` reports Author "Curated by Paata Ivanisvili" with Creator and Producer empty.
- **Acknowledgment.** l. 1203 matches the required sentence exactly (exact string comparison) and occurs once.
- **No other names, addresses or affiliations.** `main.tex` and `code/` contain no e-mail address, no `\thanks`, `\address` or `\email`, and no affiliation. The only other company-like strings are in an archived URL of Nazarov's former university web page, which is a source citation. No company names appear in this report or in `code_audit2_v2/`.

## 6. Build

- **Fresh build.** `main.tex` was copied to `/tmp/build_v2`, and three `pdflatex` passes all exited 0. The log has no warnings, no overfull or underfull boxes, and no undefined references or citations; the only match for "warning" is the package name `infwarerr`. The result has 30 pages, letter size.
- **Date-pinned rebuild.** With `SOURCE_DATE_EPOCH` set to the creation date of the version-2 `main.pdf` (2026-12-09 08:25:39 UTC) and `FORCE_SOURCE_DATE=1`, the rebuild has md5 4008968a6e30b06b775f20b8798b9121, bit-identical to that file (compared by md5 only).

## 7. Optional suggestions

- **O1, l. 852.** "If $a\perp b$ and …" → "If $a\ne0$, $a\perp b$ and …". For a = 0 the probability is 1.
- **O2, l. 960 and l. 796.**
  - What the text says: "No Nikolskii or Markov constant of a single cluster enters" (l. 960) and "Theorem 9.6 avoids $C_2$ and $M_0$" (l. 796).
  - Why it is imprecise: the factor λ^{−1} = (2A_N)^{s−1} = (C_2/2)^{1/2} comes from the same application of Lemma 2.2 that produces C_2 in Lemma 8.4.
  - Suggested wording: "No Markov constant enters, and the Nikolskii-type bound of Lemma 2.2 enters only through the factor $(2A_N)^{s-1}$, not through the conditions on $x$ and $D$" (and similarly at l. 796).
- **O3, l. 1183.** "a single regular period that carries a fixed proportion of the mass of the largest cluster": the proof gives ∫_W‖h‖² ≥ (T/4)(2A_N)^{−2(s−1)}M_*², which is not a fixed proportion. Suggested wording: "a single regular period on which the mean of $\|h\|^2$ is at least $\frac14(2A_N)^{-2(s-1)}M_*^2$".
- **O4, l. 197.** γ_1(s,w) is used before its definition, while §1.4 writes C(s+w+1). Suggested wording: "$\gamma\ge\gamma_1(s,w)=C(s+w+1)$ (Theorem~\ref{thm:G})".
- **O5, l. 177.** "and for clusters at arbitrary positions whose gaps are comparable" → "and for dense clusters of size $o(n)$ at arbitrary positions whose gaps are comparable (largest gap at most a constant times the smallest)". The density n ≥ c·ks of Corollary 9.10(b) is essential (Remark 9.11(a)).
- **O6, l. 177.** After "contains that of Theorem D", add the parameters κ_F = max{Λ_0/s_0, 1}, c = 1/(s_0 max{κ,1}) and φ ≡ s_0, and note that x_0 and ε_n change.
- **O7, l. 205.** The adversarial audit also found that Corollary G's coverage needs ω_k−ω_1 ≤ κ′(k−1)γ rather than the (n−1)γ form (`AUDIT.md`). One could write "Both checks found that the wider class discussed in Remark 9.11(a) is not covered".
- **O8, l. 1031.** "It does not extend to the normalization" → "Our proof of part (b) does not extend to the normalization". This is a limit of the method, not a counterexample.
- **O9, [NSV].** The journal archive gives the translation's title as "… dimension-free estimates for volumes of sublevel sets of polynomials, and distribution of zeros of random analytic functions". The title used in the paper also appears in indexes, so either form is acceptable.
- **O10, `code/`.**
  - `thp_66.txt` and `thp_88.txt` contain solver warnings that quote a path in `targets/…/code_B/../code_A/` (harmless).
  - `theorem_p_check.py` still inserts `../code_A` into `sys.path`, which is a dead path from `code/`.
  - Both could be cleaned in a later version.

## Confirmation round (version 2, revision 1)

- **Audited.** Source commit da449156:
  - `main.tex`: md5 5494e4f70837d406d4e685deed562db7, 1284 lines;
  - `main.pdf` (working tree, not committed): md5 b8f7bdd5304e0afbe248123f92ee0376, 30 pages.
- **Method.** I read the changes from the text diff `git diff 54e61e30 da449156 -- paper/turan-small-sets/main.tex` only, and checked them against `REVISIONS.md`, "Version 2, revision 1".

### Verdict: **PASS**

R1–R6 are resolved. The merged texts, the nine further changes, audit 1's F4 and the optional suggestions that were applied are all correct, and none of them introduces an error or an overclaim. Nothing else changed, and the build is clean. There are no required fixes.

### What changed
- 18 lines changed, each in place: ll. 167, 177, 197, 205, 690, 796, 828, 852, 960, 978, 1031, 1148, 1162, 1164, 1171, 1175, 1183 and 1185. The file still has 1284 lines.
- A word-level comparison of these lines gives 75 changed segments, and each belongs to an item of `REVISIONS.md`.
- ll. 1–60, which contain `pdfauthor` and `\author`, are identical, and so are ll. 1195–1284, which contain the acknowledgment and the bibliography.
- No theorem, proof, constant or quoted number changed, and `code/` is unchanged since 54e61e30. The theorem numbers in the fresh `.aux` are unchanged.

### R1–R6
- **R1 (l. 197): resolved.** The sentence now ends "…is needed for the classes of Theorem~F and Corollary~\ref{cor:G}." Audit 1's word "classes" replaces my "configurations"; the meaning is the same.
- **R2 (l. 828): resolved** by the merged text checked below.
- **R3 (l. 1148): resolved verbatim.** The quoted values are unchanged.
- **R4 (l. 1162): resolved verbatim** ("moreover").
- **R5 (l. 1171): resolved.** The new text is mine followed by "(Remark~\ref{rem:G}(b))", which is the right reference.
- **R6 (l. 1183): resolved.** Part (a) is merged with F5 and O3. Part (b) is my text with "in intervals of length $O(s)$" added.

### Merged texts
- **l. 828 (R2 with F6).** Each claim matches a stated result:
  - "does not remove the bound on the cluster size in general" is Remark 9.11(a);
  - the progressions with s = o(n), intervals of length O(s) and n ≥ c·ms are Corollary 9.7;
  - "arbitrary positions with ω_k−ω_1 ≤ κ′(k−1)γ" with n ≥ c·ks are the hypotheses of Corollary 9.10(b). A largest gap at most a constant times the smallest implies this normalization, so "for instance" is right;
  - under ω_k−ω_1 ≤ κ′(n−1)γ with γ ≥ γ_1(s,w), we have w < γ, so Λ(P) ≤ κ′(n−1)γ + w ≤ (κ′+1)(n−1)γ, and Corollary 9.10(a) applies with κ″ = κ′+1;
  - "for γ < γ_1(s,w) it does not cover this normalization when the cluster size is unbounded" is Remark 9.11(a). As a statement about the class it is accurate; members that also satisfy the hypotheses of Corollary 9.10(b) are covered by the preceding sentence.
- **l. 177 (F7 with O5).** "$k$ clusters of at most $s=o(n)$ frequencies in intervals of length $O(s)$ … whose gaps are comparable (for instance, …), provided that $n\ge c\,ks$" is the class of Corollary 9.10(b). The words "for instance" are right for the reason given under l. 828.
- **l. 197 (R1 with F3, and O4).** "γ_1(s,w) is a constant multiple of s+w+1" is right, since γ_1 = 3840πC_V(s+w+1).
- **l. 1162 (R4 with F1) and l. 1171 (R5 with F2):** as above.
- **l. 1183 (R6 with F5 and O3).**
  - "the mean of ‖h‖² is at least ¼(2A_N)^{−2(s−1)}M_*²" is what the proof of Theorem 9.6 gives. There |G∖F| > ¼ and |h_{j*}| ≥ λM_* off F, with λ = (2A_N)^{−(s−1)}. So ∫_{G∖F}‖h‖² > ¼λ²M_*². Since G is a union of at most 1/T periods, one of them, W, has (1/T)∫_W‖h‖² ≥ ¼λ²M_*².
  - "the progressions of Theorem F, that is, dense progressions (n ≥ c·ms) of clusters of s = o(n) frequencies in intervals of length O(s)" is the class of Theorem F.

### The nine further changes
All nine are correct. Each adds exactly the hypotheses of the result it cites, and none claims more.
1. **l. 167.** "dense progressions of clusters of any size $s=o(n)$ whose frequencies lie in intervals of length $O(s)$" describes Theorem F: frequencies in [0,κs], n ≥ c·ms and s ≤ φ(n). The theorem that follows states the density condition exactly.
2. **l. 177.** "with frequencies in $[0,\kappa s]$" is the hypothesis of Theorem F. With m, s ≤ a√n one takes c = a^{−2} and φ(n) = a√n, as after Corollary 9.7.
3. **l. 197.** "in intervals of length $O(s)$". With m ≍ s ≍ √n the density condition holds.
4. **l. 690, Remark 7.3(b).** γ ≥ γ_1(s,w) and Λ(P) ≤ κ″(n−1)γ are the hypotheses of Theorem 9.9.
5. **l. 978.** "with frequencies in $[0,\kappa s]$" is a hypothesis of the class 𝒦 of Corollary 9.7.
6. **l. 1031, Remark 9.11(a).** "in intervals of length $O(s)$" is a hypothesis of Corollary 9.10(b). Here k ≍ s ≍ √n gives n ≥ c·ks.
7. **l. 1164.** "groups of $s=o(n_\nu)$ frequencies and width $w$ with $s+w$ small compared with $\gamma$" matches γ ≥ 3840πC_V(s+w+1), that is, w ≤ γ/C − s − 1 in item (5). The sentence is qualified by "roughly".
8. **l. 1171.** "in intervals of length $O(s)$" is a hypothesis of Corollary 9.10(b).
9. **l. 1185.** "with $\Lambda(P)\le\kappa''(n-1)\gamma$" is a hypothesis of Theorem 9.9.

After these changes, every mention of clusters or groups of size o(n) or ≍ √n states the hypotheses of the result it cites. This covers the unchanged abstract and Remark 9.11(b), and ll. 167, 177, 197, 690, 796, 828, 978, 1031, 1164, 1171, 1183 and 1185.

### Other changes
- **l. 1175, audit 1's F4.** The new claim is correct: the example h_j = a_j(e^{iΛt}−1) with all a_j ≠ 0 and Λ < D < CΛ is covered.
  - *Setup.* The frequencies are jD and jD+Λ for 0 ≤ j < m. They are distinct, so n = 2m, and the gaps alternate between Λ and D−Λ. Let c = 1/(2·3840πC_V).
  - *Case D−Λ ≥ cΛ.* Use Proposition 8.7, which holds for every γ > 0, with s_0 = 1 and Λ_0 = 0. Here γ = min{Λ, D−Λ} ≥ cΛ, and the spread is (m−1)D+Λ < mCΛ ≤ (C/c)(n−1)γ.
  - *Case D−Λ < cΛ and Λ ≥ 6·3840πC_V.* Take the groups {0}, {jD+Λ, (j+1)D} for 0 ≤ j ≤ m−2, and {(m−1)D+Λ}. Then s = 2 and w = D−Λ. Consecutive left ends differ by Λ or D, so γ = Λ, and Λ ≥ 3·3840πC_V + Λ/2 > γ_1(2,w). Every h_g ≢ 0. Also Λ(P) < (2m−1)Λ = (n−1)γ, so Corollary 9.10(a) applies with κ″ = 1 and φ ≡ 2.
  - *Case D−Λ < cΛ and Λ < 6·3840πC_V.* Λ(P) < 2mΛ ≤ 12·3840πC_V(n−1), and Corollary 3.2 (Theorem A) applies.
  - *Consistency.* The phrases "The obstruction to the argument of Theorem~\ref{thm:P} is real" and "Sparse clusters in general are not covered" keep the item consistent with §1.5 and with R6(b).
- **Optional suggestions applied.**
  - *l. 177 (S5/O6).* The parameters are right. Since m ≤ κ_D(n−1)+1 ≤ (κ_D+1)n, we get n ≥ c·m·s_0 with c = 1/((κ_D+1)s_0) ∈ (0,1]. Also κs_0 ≥ Λ_0 and φ ≡ s_0. Then ε_n = log(√8n/c) + s_0 log(2A_N) = log n + O(1), against ½log n + O(1) for Theorem D (Remark 8.6).
  - *l. 205 (S4/O7).* "Both checks identified the wider class" is accurate. The reconstruction reports Corollary G as "not established" for the class Λ(P) ≤ κ″(n−1)γ with s+w unbounded. The adversarial audit's finding M2 says that the coverage argument does not hold under the normalization of Proposition 8.7 when the clusters are large.
  - *ll. 796, 852, 960 and 1031 (S6/O2, O1, O2, S2/O8).* All correct. At l. 796, (2A_N)^{s−1} = √(C_2/2) with s = s_0 holds for C_2 = 2(2A_N)^{2(s_0−1)} as defined at l. 743.

### Build and writing rules
- **Fresh build** in `/tmp/build_v2r1`: three pdflatex passes, all exiting 0.
  - The log has no warnings; the only match for "warning" is the package name `infwarerr`.
  - There are no overfull or underfull boxes and no undefined references or citations.
  - 30 pages, letter size. The PDF Author is "Curated by Paata Ivanisvili", and Creator and Producer are empty.
- **Date-pinned rebuild.** `SOURCE_DATE_EPOCH` was set to the creation date of the working-tree `main.pdf` (2026-12-09 09:27:42 UTC), with `FORCE_SOURCE_DATE=1`. The rebuild has md5 b8f7bdd5304e0afbe248123f92ee0376, bit-identical (compared by md5 only).
- **Writing rules.** The author line, `pdfauthor` and the acknowledgment (the required sentence) are unchanged. The added text contains no company name, e-mail address or affiliation.
- **Scripts.** None was rerun, because `code/` is unchanged and no quoted number changed.

### Optional (not required)
- **l. 796.** The preceding sentence gives an alternative value C_2 = (πs_0/2)², for which (2A_N)^{s−1} = √(C_2/2) fails. Writing "$\sqrt{C_2/2}$ for $C_2=2(2A_N)^{2(s_0-1)}$" would remove the ambiguity.
- **l. 1175.** "a suitable absolute constant $c>0$" reuses the letter c, which item (5) and Theorem F use for the density constant. Writing $c_0$ would avoid the clash.
