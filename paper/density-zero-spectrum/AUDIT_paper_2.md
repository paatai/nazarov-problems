# Paper audit 2: `paper/density-zero-spectrum/main.tex` / `main.pdf`

"Spectra on separated skeletons and a question of Nazarov and Olevskii" (14 pp.)

**Status: PASS WITH FIXES.** I found no mathematical error in any theorem, proposition, lemma, corollary or proof. Five fixes
are required:
- three scope clarifications (S1–S3);
- one citation precision (C1);
- one wording correction in a remark (P1).

The scope is stated correctly as partial. The paper says that it does not answer the question of Nazarov and Olevskii, and it
does not answer it.

- **Audited files:**
  - `main.tex` (md5 d0f6e5b7af80fca38d7d7f438a80eac6);
  - `main.pdf` (md5 6989ddada2e666aec013191ccefb97c8, 14 pp.);
  - `STATUS.md`.
- **Auditor:** paper auditor 2. I did not open `AUDIT_paper_1.md`.
- **Order of work:**
  1. I read the paper alone as a referee and re-derived every proof (Section 2).
  2. I ran numerical spot checks (Section 8).
  3. Only after that did I read the project notes `targets/density-zero-spectrum/AUDIT.md`, `constructor_A.md`,
     `audit_hostile.md` and `blind_reconstruction.md` (Section 9).
- **Numbering:** as in the PDF, checked in the `.aux` file of a clean rebuild.
  - Lemmas 2.1–2.3.
  - Section 3: Lemma 3.1, Cor 3.2, Prop 3.3, Cor 3.4, Lemma 3.5, Cor 3.6, Remark 3.7.
  - Section 4: Lemma 4.1, Prop 4.2.
  - Section 5: Lemma 5.1, eq. (5.2), Cor 5.3–5.6, Remarks 5.7–5.9.
  - Section 6: Lemma 6.1, Cor 6.2–6.3, Remark 6.4.
  - Section 7: Props 7.1–7.5, eq. (7.6).
  - Problems 1–3.
  - Theorem 1 is `thm:B` and Theorem 2 is `thm:H`.

## 1. Required fixes

### 1.1 Mathematical

None. Every proof in the paper is complete and checks line by line (Section 2). The 16 statements that go beyond the verified
list are all correct or clearly labelled (Section 3).

### 1.2 Scope

| ID | Location | Problem | Exact replacement text |
|---|---|---|---|
| S1 | Abstract (`main.tex` line 50). Insert after the sentence that ends "…a set of finite measure and a set of uniform density zero." | The abstract says that the periodization argument excludes "skeletons of bounded degree and fast growth". It also excludes Riesz skeletons of fast growth (Cor 3.6(b)) and lattice skeletons (Cor 3.4(a)). The abstract omits two points made in §1.4: Theorem 1 gives new information only when the periodizations Λ+[−W,W]+cℤ have full measure for every c, and no Riesz skeleton satisfying (S1)–(S2) is known to have this property. A reader of the abstract alone would take the Riesz skeletons of fast growth as new territory for Theorem 1. | `Since the periodization argument also excludes Riesz skeletons of fast growth and skeletons contained in a lattice $p\Z$ with $p>2W$ (among them the skeletons for which we construct singular measures), our first result gives new information only for skeletons $\Lambda$ such that $\Lambda+[-W,W]+c\Z$ has full measure for every $c>0$, and we do not know whether any Riesz skeleton satisfying our growth conditions has this property.` |
| S2 | (a) End of the proof of Corollary 5.3 (line 346, before `\end{proof}`). (b) §1.3, the sentence `This is Corollary~\ref{cor:B1} below.` (line 114). | Property (iii) is proved only for skeletons in the lattice 4Wℤ. Proposition 4.2 assumes integer k_j and W < 1/2, and the proof of (iii) takes k_j = 4Wk′_j with integers k′_j. For these skeletons, Cor 3.4(a) (with c = 4W, b = W < c/2) already excludes every nonzero function vanishing off a set of finite measure, not only indicator functions. Section 3 does observe, after Cor 3.4, that Cor 3.4(a) excludes every Riesz skeleton with integer k_j and W < 1/2, which is exactly the setting of Prop 4.2. But Cor 5.3, Cor 1.1 and §1.4 do not draw the consequence for (iii). Corollary 1.1 reads as if the skeletons that carry singular measures were a case where Theorem 1 is decisive. | (a) Add: `The skeletons constructed for (iii) lie in $4W\Z$; by Corollary~\ref{cor:A3}(a) with $c=4W$ and $b=W$, no nonzero function vanishing off a set of finite measure has its spectrum in $\Lambda+[-W,W]$, so for these skeletons property (ii) also follows from the periodization argument.` (b) Replace with: `This is Corollary~\ref{cor:B1} below. The skeletons in its last statement lie in the lattice $4W\Z$, so for them Corollary~\ref{cor:A3}(a) shows that no nonzero function vanishing off a set of finite measure has its spectrum in $\Lambda+[-W,W]$.` |
| S3 | Problem 2 (lines 580–582). | The first question, for an arbitrary set Λ, appears to have a positive answer by a routine random greedy construction (sketch in Section 10). An open problem should not contain a part that can be settled in a paragraph. The paper needs only the Riesz case (§1.4 and Problem 1). The "we expect" sentence that follows remains correct after the change. | Replace the statement of Problem 2 with: `Is there a Riesz skeleton $\Lambda$ satisfying \textup{(S1)} and \textup{(S2)} such that $\Lambda+[-W,W]+c\Z$ has full measure for every $c>0$?` Alternative: prove the general case (Section 10), note in §1.4 that Theorem 1 then gives new information for some skeletons of uniform density zero, and keep the Riesz question as the open part. |

### 1.3 Citation

| ID | Location | Problem | Exact replacement text |
|---|---|---|---|
| C1 | Proposition 7.1, lead-in (line 453). | In the proof of Amit–Olevskii's Lemma 5, S_n is a union of 2d+1 short intervals that start at the points jN, −d ≤ j ≤ d. The periodic gap S_n ∩ ([0.4,0.6]+ℤ) = ∅ holds because these points are integers, so N must be an integer. Their Q_n is also indexed by j from −N²+1 to N²−1. For non-integer N the stated gap can fail. The paper uses N only along a sequence, so integers suffice. | Replace `For every $n\ge1$ and every sufficiently large $N=N(n)$` with `For every $n\ge1$ and every sufficiently large integer $N=N(n)$`. |

### 1.4 Presentation

| ID | Location | Problem | Exact replacement text |
|---|---|---|---|
| P1 | Remark after Proposition 7.5 (line 563). | (i) The sentence "The structure of the skeleton enters Proposition 7.5 only through the hypothesis M_J ≤ Cσ_J⁴" is inaccurate. The skeleton enters through k_J, C_J and W_J in (7.6) and through the standing assumption k_J ≥ 32(r_J+W). The inequality M_J ≤ Cσ_J⁴ is a condition on F. (ii) "This hypothesis fails for product-like amplitudes" is false as written for a fixed finite set L of levels: the hypothesis then holds with C = (35/18)^(#L). What fails is a bound that is uniform in the number of levels. The numbers 3/2, 35/8 and 35/18 are correct. | Replace `The structure of the skeleton enters Proposition~\ref{prop:L2} only through the hypothesis $M_J\le C\sigma_J^4$. This hypothesis fails for product-like amplitudes: if` with `Besides the measure of $S$, the function $F$ enters Proposition~\ref{prop:L2} only through the constant $C$ in the hypothesis $M_J\le C\sigma_J^4$, which appears in \eqref{eq:star}. For product-like amplitudes this hypothesis holds only with a constant $C$ that grows exponentially with the number of levels: if` |

### 1.5 Optional improvements (not required)

- **O1 ([Ka]).** Add the Russian pagination. After `Mat. Sb. (N.S.) \textbf{117(159)} (1982), no.~3`, insert `, 397--411`.
- **O2 ([Ki]).** Add the original publication. After the DOI, append
  `; Russian original: Zap. Nauchn. Sem. POMI \textbf{467} (2018), 108--115`.
- **O3 (Prop 7.1 lead-in).** The clause `a different normalization of the Fourier transform replaces the sets $Q_n$ by dilates, and`
  can be deleted.
  - Amit–Olevskii use the same normalization as the paper: the transform of P(Nt) puts mass at the points Nk.
  - The clause is harmless as it stands.
- **O4 (proof of Lemma 2.1).** Replace "is covered by an interval of radius R_1 and an interval of radius R_2" with "is covered,
  up to one point, by …". Two open intervals miss their common endpoint; this is a null set and changes nothing.

## 2. Referee reading and independent re-derivations (from the paper alone)

Every argument is complete and checkable from the paper and the cited standard facts.

### 2.1 Block equations (Lemma 5.1 and (5.2))

**Setup.**
- F = 1_S lies in L¹ ∩ L².
- Its transform is the orthogonal sum of the blocks (e_λ f_λ)^, with amplitudes f_λ ∈ PW_W and Σ‖f_λ‖² = ‖F‖².
- For μ ∈ Λ+Λ put h_μ = Σ_{λ+λ′=μ} f_λ f_λ′ ∈ PW_{2W}.

**Lemma 5.1, convergence.** The sum defining h_μ converges absolutely and uniformly:
- pointwise, by Cauchy–Schwarz, Σ|f_λ(x)||g_{μ−λ}(x)| ≤ (Σ|f_λ(x)|²)^{1/2}(Σ|g_λ(x)|²)^{1/2} ≤ 2W‖F‖‖G‖, using
  |f(x)|² ≤ 2W‖f‖² on PW_W;
- in L¹, since Σ‖f_λ‖‖g_{μ−λ}‖ ≤ ‖F‖‖G‖.

The truncations F_N converge to F in L². Hence F_N G_N → FG in L¹ and the transforms converge uniformly. Since Λ+Λ is
4W-separated, the supports μ+[−2W,2W] are pairwise disjoint, and the transform of FG is Σ_μ H_μ with at most one nonzero
term at each ξ. Part (d) follows: if the sum vanishes, every H_μ vanishes. Correct.

**Equation (5.2), Theorem 1 Step 1.**
- Take μ ∈ Λ+Λ and U = μ+(−2W,2W). Any ν ∈ Λ whose block ν+[−W,W] meets U satisfies |ν−μ| < 3W, so ν = μ by the
  4W-separation of Λ ∪ (Λ+Λ). Hence F̂ = (e_μ f_μ)^ on U, or F̂ = 0 on U if μ ∉ Λ.
- From F² = F, the transform of F² equals F̂, so H_μ = F̂ on U. Both vanish off the closure of U, and by continuity
  h_μ = f_μ (with f_μ := 0 for μ ∉ Λ).
- For γ ∈ Λ∖(Λ+Λ), every H_μ vanishes on γ+[−W,W], so f_γ = 0.

This gives f_μ = Σ_{λ+λ′=μ} f_λ f_λ′ on Λ ∪ (Λ+Λ). Correct.

### 2.2 Theorem 1 (compact-group lift; a Lipschitz path of indicators is constant)

- **Lift.** Φ_x = Σ_λ f_λ(x)⟨λ,·⟩ ∈ L²(K) on the compact dual K of Γ = ⟨Λ⟩, with Σ_λ|f_λ(x)|² ≤ 2W‖F‖² < ∞.
- **Idempotent.** Φ_x² ∈ L¹(K) has coefficients h_μ(x) (absolutely convergent convolution). By (5.2) these equal the coefficients
  of Φ_x. So Φ_x² = Φ_x a.e., and Φ_x is {0,1}-valued.
- **Lipschitz bound.** Since Φ_x − Φ_y takes values in {−1,0,1},
  ‖Φ_x−Φ_y‖_{L¹(K)} = ‖Φ_x−Φ_y‖²_{L²(K)} = Σ_λ|f_λ(x)−f_λ(y)|² ≤ (2πW)²(2W)‖F‖²|x−y|² = 8π²W³|S||x−y|².
  This uses |f′(x)|² ≤ (2πW)²·2W‖f‖² on PW_W, by Cauchy–Schwarz on the Fourier side, applied to each block before
  summing.
- **Constancy.** Subdivide [x,y] into n pieces. Then ‖Φ_x−Φ_y‖_1 ≤ n·C(|x−y|/n)² → 0, so Φ_x = Φ_y. Every f_λ is constant,
  and since f_λ ∈ L², every f_λ is 0. Then F = 0, so |S| = 0.

The constant 8π²W³ is checked, both analytically and numerically (Section 8, check C1). The key point, that a {0,1}-valued
path has its L¹ distance equal to its squared L² distance, is used correctly.

### 2.3 Lemma 4.1 (Lemma S)

- **(a) Separation and unique representation.** For d ≠ 0 with |d_j| ≤ 2nA_j and top index j₀:
  |ι(d)| ≥ k_{j₀} − Σ_{j<j₀}2nA_jk_j = k_{j₀} − 2n·r_{j₀}.
  For n = 2 and under (S1) this exceeds 4W. So ι is injective on Box_{2A} = Box_A + Box_A, and Λ ∪ (Λ+Λ) = ι(Box_{2A})
  (using 0 ∈ Box_A) is 4W-separated.
- **(b) Density.** Fix an interval I of length ℓ and J = max{j : k_j ≤ ℓ}.
  - The points h ∈ Λ_{≥J} relevant to I are spaced more than k_J/2 apart (by (a)), and they lie in an interval of length
    less than 3ℓ/2. So there are at most 3ℓ/k_J + 1 ≤ 4ℓ/k_J of them.
  - Each contributes at most 2W·C_J.
  - Hence the measure of (Λ+[−W,W]) ∩ I is at most 8W(C_J/k_J)ℓ.
  - Under (S2) this gives D* = 0, through Lemma 2.1 (Fekete).
- **(c) Recursion.** k_J = c(⌊4(r_J+W)/c⌋ + 1 + JC_J) gives k_J ∈ cℕ, k_J > 4(r_J+W) and C_J/k_J ≤ 1/(cJ).

All correct. Check C3 confirms (a)–(c) with independent parameters: A = (1,2,3,1,2), W = 0.37, c = 0.29.

### 2.4 Theorem 2 (no zero divisors), Corollaries 6.2–6.3, Remark 6.4

- **Lemma 6.1 (zero-one law).**
  - For every J, Z = {Φ = 0} equals 𝕋^J × N_J up to a null set, so Z is independent of every cylinder set.
  - By the π–λ theorem, Z is independent of itself, so m(Z) = m(Z)².
  - This is folklore, and the paper credits it as such.
- **Theorem 2.**
  - The coefficient of Φ_xΨ_x at n ∈ Box_{2A} is h_{ι(n)}(x). Here pairs (m, m′) with m+m′ = n correspond bijectively to pairs
    (λ, λ′) with λ+λ′ = ι(n), by injectivity of ι on Box_{2A}.
  - FG = 0 gives Φ_xΨ_x = 0 for every x.
  - By the zero-one law, for every x either all f_λ(x) = 0 or all g_λ(x) = 0.
  - The zeros of a nonzero entire amplitude f_{λ₀} are countable. So if F ≠ 0, every g_λ vanishes on a co-countable set, and
    each g_λ is 0 because it is entire.
  - Only (S1) is used; no ℚ-independence is needed (Remark 6.4(1)). Correct.
- **Cor 6.2.**
  - For translates, take G = F(·+s).
  - For reflections, take G = conj F(s−·). This works because Λ = −Λ, so spec(conj F(−·)) = −spec F lies in the same skeleton.
  - Correct.
- **Cor 6.3.**
  - (i) Dominated convergence.
  - (ii) The map τ(t,θ) = (t, θ+θ_t) preserves dt × m. Combined with Fubini and the countable exceptional set from the proof of
    Theorem 2, this gives the claim.
  - (iii) The set is closed by (i) and null by (ii).
  - Remark 6.4(3) follows from (ii) or (iii). Correct.

### 2.5 Periodization (Section 3; known results, credited to Benedicks)

- **Lemma 3.1 and Cor 3.2 (Zak fibres).**
  - The p-periodic fibre g_α has Fourier coefficients proportional to F̂(α + n/p).
  - For a.e. t, the sum over k in the fibre has finitely many nonzero terms, because |S| < ∞.
  - As a function of α, the fibre is e^{−2πiαt} times a finite trigonometric polynomial.
- **Prop 3.3 (A1).**
  - Suppose Q + cℤ misses a set B of positive measure.
  - Then all fibre coefficients vanish for α ∈ B, so the fibres vanish for α ∈ B.
  - A trigonometric polynomial vanishing on a set of positive measure is zero, so F = 0. Correct.
- **Prop 3.3 (A2).**
  - Suppose the coefficients vanish for n ≥ N for α in a set of positive measure.
  - Then u = e^{2πiNt/p}·conj(g_α) has no negative coefficients.
  - u vanishes on E = [0,p)∖(S+pℤ), which has measure at least p − |S| > 0.
  - By the F. and M. Riesz / Privalov uniqueness theorem, u = 0, and then F = 0 as in (A1).
  - The exceptional set B is a countable union of G_δ sets, hence Borel. Correct.
- **Cor 3.4.**
  - (a) follows from (A1).
  - (b), the case c|S| < 1 with an extra bounded set [−L, L], follows from (A2). Correct.
- **Lemma 3.5 (nested intervals).** The length condition k_{j+1}·(component length) ≥ 1 + 2η_{j+1} guarantees an integer n with
  the next component inside the current one. Correct.
- **Cor 3.6.**
  - (a) η = 1/(8d) and ratio ≥ 4d+1.
  - (b) η_j = 1/(16j²A_j). The arithmetic:
    - (1+η_j)·8j²A_j·… ≤ 9j²A_j, using (33/32)·8 ≤ 9;
    - Σ_j A_jη_j = Σ 1/(16j²) = π²/96 < 1/8;
    - PW ≤ 1/8.
  - Hence Λ+[−W,W] ⊂ P^{−1}(ℤ+[−1/4,1/4]), and Cor 3.4(a) applies. Correct.
- **Remark 3.7.** All items are correct; see Section 3, items 2–5.

### 2.6 Remaining results

- **Prop 4.2 (Riesz products).**
  - The measure is F₀ times the weak limit of Π(1+cos 2πk_jt).
  - Its transform lies in Λ₁+[−W,W] by unique representation.
  - It is singular because Σ a_j² = ∞ with all a_j = 1, and (S1) gives ratios k_{j+1}/k_j > 4 (Zygmund; Peyrière).
  - Correct, given integer k_j and W < 1/2.
- **Cor 5.3.**
  - The dilation s = 4W, W′ = 1/4 is correct.
  - (S1) and (S2) are invariant under k_j ↦ sk_j, W ↦ sW.
  - The image measure satisfies ν̂(ξ) = ν̂′(ξ/s).
  - Scope: see S2.
- **Cor 5.4.** Trivial inclusion. Correct.
- **Cor 5.5 (finitely many values).**
  - The Lagrange polynomial has no constant term because 0 ∈ V.
  - The spectra of F^i lie in iΛ + [−iW, iW].
  - The separation of ⋃_{i≤2d−2} iΛ gives the hypothesis of Theorem 1 for Λ′ = ⋃_{i≤d−1} iΛ with W′ = (d−1)W.
  - Correct.
- **Cor 5.6** and **Remark 5.7.** The inclusions ⋃_{i≤n} iΛ ⊂ ι(Box_{nA}) and ⋃ i(Λ−Λ) ⊂ ι(Box_{2nA}) give the stated conditions.
  Correct.
- **Remark 5.9 (ℝⁿ).** The sketch is correct: the Lipschitz bound holds along every line, so Φ_x is constant along every line. It
  is clearly a sketch inside a remark.
- **Prop 7.1 (Amit–Olevskii set).**
  - The density argument holds, including the enlargement of short pieces to length 2/N_n.
  - The supremum computation for κ is in Section 4.3.
  - The energy statement is the cited one.
  - Correct, given C1.
- **Prop 7.2 (Turán–Nazarov variant).** Every step is checked:
  - c_N = 4^N/binom(2N,N) ≤ 2√N;
  - cos^{2N}(πd) ≤ e^{−π²d²N};
  - ‖x−y‖ ≥ σ/3 on J′ = [σ/3, 2σ/3];
  - the threshold liminf n_N/N ≥ π²σ²/(9 log(3A/σ)) = 2ε_E(σ);
  - liminf over integers of the density of Q in [−N, N+1) is at most 2d_*(Q);
  - Fatou in α.

  The weak Turán form is discussed in Section 4.2. Correct.
- **Prop 7.3 (circle iteration).**
  - The spectral bookkeeping is right: k_n = 4nq_{n−1}+1 and q_n = k_n + 2q_{n−1}.
  - G_n ⟂ 1 and G_n ⟂ F_{n−1}, with ‖G_n‖² = ½∫F²(1−F)².
  - 0 ≤ F_n ≤ 1 and ∫F_n = 1/4.
  - Correct; numerically confirmed for n ≤ 3 (check C10).
  - The interpretation paragraph after it is logically correct as stated (Section 3, item 12).
- **Prop 7.4 (norm identity).**
  - The cross terms vanish because k_J > 4(Σ_{j<J}k_j + W′) separates all nonzero frequency combinations from [−2W′, 2W′].
  - The "Consequently" clause follows by monotone convergence, and F₀ ≠ 0 a.e. because it is entire.
  - Correct; check C7.
- **Prop 7.5 (fourth-moment criterion), Steps 1–7.** Checked:
  - Step 1: |ι(ν)| ≥ (7/8)k_J and W_J ≤ k_J/32.
  - Step 2: σ_J² ≤ 2WC_J‖F‖² and |Σ_J| ≤ 4WC_J².
  - Step 5: Taylor and Bernstein, the dichotomy, and 4δ₁+√δ₂ ≤ C₀W_JV_J‖F‖²/w with W_J/w ≤ 1/8.
  - Step 6: Nazarov's inequality with |E₀||Σ_J| ≤ 8CWC_J²|S|.
  - Step 7: the final constant 8CC₀C_NC_JW|S|W_J e^{8CC_NWC_J²|S|}/k_J, so (7.6) forces F = 0.
  - Correct.

## 3. The 16 statements beyond the verified list (`STATUS.md`)

| # | Statement | Verdict |
|---|---|---|
| 1 | Cor 3.6(b): k₁ ≥ 9W, k_{j+1} ≥ 9j²A_jk_j, η_j = 1/(16j²A_j) | Proved. Arithmetic checked; exact rational test at the minimal growth (check C4a). |
| 2 | Remark 3.7(1): tail inclusion with W′ = r_{j₀}+W | Proved. The variant of (a) with k₂ ≥ max{(8d+1)k₁, 9W} was also checked (C4b; the bound 1/8 is attained). |
| 3 | Remark 3.7(2): 2j+1 disjoint intervals in [k_{j+1}/2, 2k_{j+1}), so the dyadic condition fails | Proved. The points k_{j+1} ± k_i lie in Λ, and the intervals are disjoint by separation. The containment follows from k_j + W ≤ k_{j+1}/2, which holds under both growth hypotheses. |
| 4 | Remark 3.7(3): H-set | Proved. It is Rajchman's definition: the multiples k_jP avoid the fixed arc (η, 1−η) modulo 1. |
| 5 | Remark 3.7(4): the excluded skeletons satisfy (S1)–(S2) | Proved. All inequalities checked in exact arithmetic (C5). |
| 6 | Prop 3.3(A2) route; Borel measurability of B | Proved. I could not check the locator [Du, Theorem 2.2] against a copy. My recollection is that it is the statement that log of the boundary modulus of a nonzero H^p function is integrable, which is the needed uniqueness. |
| 7 | Lemma 4.1(c) recursion | Proved (C3a). |
| 8 | Cor 5.3 dilation | Proved. See S2 for scope. |
| 9 | Remark 5.7 conditions | Proved. |
| 10 | Remark 5.9 sketch for ℝⁿ | Correct. Labelled as a sketch inside a remark. |
| 11 | Prop 7.2 with the weak Turán form and ε_E(σ) = π²σ²/(18 log(3A/σ)) | Proved. All constants checked (C6). |
| 12 | Paragraph after Prop 7.3 | Correct. It is a logical consequence of Prop 7.3, not a heuristic claim. |
| 13 | Prop 7.4, "Consequently" | Proved. |
| 14 | Remark after Prop 7.5 (moment ratio (35/18)^(#L); truncated Riesz products) | The numbers and the identification of the amplitudes, B_n = 2^{−#supp n}F₀, are correct. The wording is wrong: fix P1. |
| 15 | Remark 6.4(3) | Proved, from Cor 6.3(ii)/(iii). |
| 16 | Problem 2 and "We expect …, but we have not proved this" | The expectation is clearly labelled. The numerical evidence is consistent with it (C11). The first question of Problem 2 appears to be easy: fix S3. |

## 4. Hostile fixes, the Turán-type lemma, the Amit–Olevskii sets

### 4.1 Fixes from the hostile audit

Checked in the paper after reading `audit_hostile.md`.

- **No "[open]" label on settled cases.**
  - The words "[open]", "heuristic", "conjecture", "we believe", "it seems" and "presumably" do not occur in `main.tex`.
  - Hadamard skeletons are treated as settled: §1.2(5) via Nazarov §3.5, and §8 first bullet.
- **The failed heuristic is dropped.**
  - The full-projection heuristic for fast-growing skeletons is gone.
  - Instead, §1.4 and the comment after Problem 2 state that the new content of Theorem 1 concerns skeletons whose
    periodizations have full measure.
  - The remaining expectation (Problem 2) concerns bounded ratios, which is the regime the hostile audit left open.
- **Known results are credited (§1.5).**
  - Lemma 3.1 and Prop 3.3: Benedicks.
  - Lemma 3.5: classical (Rajchman H-sets).
  - Cor 3.6: known in substance; the case d = 1 is in Nazarov §3.5.
  - Prop 4.2: Riesz products.
  - Prop 7.1: a direct check on Amit–Olevskii.
  - Prop 7.2: a minor variant of Amit–Olevskii Theorem 1.
  - Prop 7.3: adapts Nazarov–Olevskii.
  - Lemma 6.1: folklore.
  - The constructor's "Theorem L" and "Cor L_d" are not claimed as new; they appear as Cor 3.6 and Remark 3.7.
- **Problem 1 includes the full-measure hypothesis**, which is necessary by (A1).
- **Summary.** Every applicable hostile fix is applied: 1, 2, 3, 5, 6, 7, 8, 9, 11, 12, 13, 14, 15. Fix 4 is addressed to the
  note-keeper. Fix 10 (optional constants) concerns proofs that the paper no longer contains.

### 4.2 Weak form of Nazarov's Turán-type lemma

- The paper uses: sup over I of the exponential sum ≤ A·(A·length(I)/measure(E))^{n−1}·sup over E, with real frequencies and an
  absolute A ≥ 1.
- Nazarov's lemma for real frequencies gives the same bound without the leading factor A. Since A ≥ 1, the weak form follows.
- The extra factor only enters the threshold through log(3A/σ), and the proof of Prop 7.2 tracks it correctly. Correct.

### 4.3 Amit–Olevskii sets with κ = 6

- **Source.** I read the arXiv source of [AO] (v2, which differs from v1 only in author data).
  - Lemma 5 is stated with the bound length/n (κ = 1).
  - The sets in its proof are intervals of length 2/(nN) centred at (j+½)/N, for −N²+1 ≤ j ≤ N²−1.
  - Over long intervals these sets have density 2/n, so κ = 1 is not true for them. The paper notices this and uses κ = 6.
- **My computation.** Over intervals of length greater than 1/N, the extremal case covers two full pieces with length
  1/N + 2/(nN). The supremum of n·measure/length is 4n/(n+2) < 4.
- **Numerics (C9).** For n = 2, 3, 5, 10, 50 the supremum is 2.000, 2.400, 2.857, 3.333 and 3.846, exactly 4n/(n+2).
- So κ = 6 is valid, and κ = 4 would also do. The proof of Prop 7.1 needs only some absolute κ. Correct.

## 5. Scope

The paper is PARTIAL, and the question remains open.

- **Statements that the question is not answered:**
  - abstract: "We do not answer this question", and "The question remains open; our results are partial";
  - §1.1: "We do not answer Question 1";
  - §1.4;
  - §8.
- **No claim to answer Question 1 in either direction.**
- **Claimed new:** Theorem 1 and Theorem 2 and their corollaries in Sections 5–6, which is the verified list. Prop 7.5 is called
  new "but of minor interest".
- **Remaining scope imprecisions:** S1 (abstract), S2 (the singular-measure skeletons are lattice skeletons) and S3 (Problem 2).
  None of them is an overclaim of a result.
  - S1 and S2 make explicit what §1.4 says in general terms. The known periodization argument already excludes examples on
    the fast-growing skeletons and on the skeletons for which (iii) is proved.
  - This does not cover every skeleton the paper produces. Lemma 4.1(c) with a small step c ≤ 2W gives skeletons that the known
    exclusions do not obviously cover.
  - S3 is an understatement.

## 6. Citations

**How I checked them.**
- Bibliographic data: DOI registry records for all 12 DOIs, zbMATH for [KV], [Na], [Ki], [Ka] and [LS], and arXiv for [AO],
  [NO] and [KP].
- Cited statements: I read the sources of [NO], [AO] and [KP] (arXiv sources, downloaded to /tmp only).
- All 18 bibliography entries are cited in the text, and every citation key resolves.

| Key | Bibliographic data | Cited statement |
|---|---|---|
| AB | J. Funct. Anal. 24 (1977) 258–267; DOI matches | Amrein–Berthier theorem; standard. |
| AO | arXiv:1711.04131 (2017; no journal version found); matches | Theorems 1 and 2 match §1.2(4). Lemma 5 and the κ discussion match the source. Integer N: C1. |
| Be | J. Math. Anal. Appl. 106 (1985) 180–183; DOI matches | Periodization argument; standard. |
| Du | Book, 1970; standard data | Locator Theorem 2.2 not checked against a copy (Section 3, item 6). |
| HJ | Ergebnisse (3), 1994; DOI matches | Background only. |
| Ka | Math. USSR-Sb. 45 (1983) 397–410; DOI matches. Russian original pp. 397–411 (zbMATH) | Indicator whose transform vanishes on an interval; consistent with the descriptions in [NO] and [KV]. O1. |
| KV | Indiana Univ. Math. J. 41 (1992) 1143–1164; DOI matches; Zbl 0769.42005 | "Answering a question of Benedicks": confirmed by the zbMATH review and by [NO]. |
| Ki | J. Math. Sci. 243 (2019) 895–899; DOI matches; translated from Zap. POMI 467 (2018) 108–115 | Small-perturbation statement; confirmed through the introduction of [KP]. O2. |
| KP | J. Fourier Anal. Appl. 27 (2021) art. 33; DOI matches; arXiv:2006.02561 | Theorem 1 with w ≡ 1 and the pair (−⋃I_k, ⋃I_k): a set changed on small measure with spectrum in K ∪ ⋃(I_k ∪ −I_k). Matches §1.2(2). |
| Ko | Proc. AMS 129 (2001) 3037–3047; DOI matches | Bounded spectra; correctly said not to apply. |
| LS | Teor. Funkcii … 20 (1974) 102–111; Zbl 0312.46039 | Bounded spectra. |
| Na | Algebra i Analiz 5:4 (1993) 3–66; St. Petersburg Math. J. 5:4 (1994) 663–717 (zbMATH) | The full text was not reachable from this machine. The Turán-type lemma is the standard statement (Section 4.2). For §3.5 I rely on the hostile audit's reading of the Russian original, pp. 53–57: a bound with constant exp exp(B·measure(E)), with B depending on the dyadic bounds. The paper's hedged form ("C depending only on …") is consistent with it. |
| NO | Oper. Theory Adv. Appl. 261 (2018) 389–393; DOI matches; arXiv:1701.09114 | The quoted remark is verbatim (end of §2). The Q_n are convex hulls, i.e. intervals. Their frequency normalization differs by a dilation, which is harmless. |
| OU1 | C. R. Math. 349 (2011) 679–681; DOI matches | Uniqueness sets for unbounded spectra, used by [AO]. |
| OU2 | AMS Univ. Lecture Ser. 65 (2016); DOI matches | Same. |
| Pe | Ann. Inst. Fourier 25:2 (1975) 127–169; DOI matches | Riesz products. |
| Ru | Book, 1962 | Standard facts on compact dual groups. |
| Zy | 2nd ed., 1959 | Vol. I Ch. V §7 (Riesz products) and Ch. IX (H-sets). Standard locators, not checked against a copy. |

## 7. Hygiene

- **Author line.** `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` renders exactly "Curated by Paata Ivanisvili", without
  capitalization, on p. 1 and in the running heads.
- **PDF document properties.**
  - Author: "Curated by Paata Ivanisvili".
  - Title: the paper title.
  - Creator and Producer: empty.
  - Pages: 14.
- **Acknowledgment** (`main.tex` line 591): exactly the prescribed sentence.
- **No other company or AI-lab names.** I searched `main.tex`, the text of `main.pdf` and `STATUS.md`. The only match is the
  prescribed acknowledgment, plus one substring false positive inside an ordinary English word in `STATUS.md`.
- **Clean build.** I copied the source to `/tmp/dzs_build` and ran pdflatex three times.
  - Exit code 0.
  - No warnings, errors, overfull or underfull boxes, or undefined references.
  - 14 pages.
- **md5 values.** The values for `main.tex` and `main.pdf` match those recorded twice in `STATUS.md`, and were re-checked at the
  end of the audit.
- **Data hygiene.** Third-party downloads are in `/tmp` only. `code_audit2/` is 24 KB.

## 8. Numerical spot checks (evidence only)

- **Script:** `code_audit2/spot_checks.py`.
- **Run:** `OMP_NUM_THREADS=1 python3 -B spot_checks.py` (single-threaded; about 3 s).
- **Result:** all checks pass.

**C1. Theorem 1 Step 2 / Lemma 2.2 Lipschitz bound.**
- Setup: 25 random blocks with piecewise-constant transforms on [−W,W]; 600 pairs (x,y).
- Result: the maximum ratio of the left side to 8π²W³‖F‖²(x−y)² is 0.016.

**C3. Lemma 4.1 (a)–(c)** with A = (1,2,3,1,2), W = 0.37, c = 0.29.
- (S1) holds, C_J/k_J ≤ 1/(cJ), and k_J ∈ cℕ.
- ι is injective on Box_{2A}, and the minimal gap of Λ+Λ is 2.03 > 4W = 1.48.
- Density bound: the maximum ratio of measure to 8W(C_J/k_J)ℓ over 3000 random and adversarial intervals is 0.37.

**C4. Lemma 3.5 / Cor 3.6(b)** in exact rational arithmetic at the minimal growth k_{j+1} = 9j²A_jk_j (+ perturbation).
- The nested-interval point P exists.
- The maximum of ‖Pλ‖ over all 4725 points is 0.033 ≤ 1/8, and PW = 0.109 ≤ 1/8.
- The variant in Remark 3.7(1) attains exactly 1/8 over Λ^{[2]}.

**C5. Remark 3.7(4).** All inequalities hold in exact arithmetic.

**C6. Prop 7.2 constants.**
- c_N ≤ 2√N for every N < 2000 and for N = 10⁴, 10⁵, 10⁶, with equality at N = 1. The bound is also a standard
  analytic fact.
- cos^{2N}(πd) ≤ e^{−π²d²N}.
- ∫c_N cos^{2N}(πx) dx = 1.

**C7. Prop 7.4 norm identity** by quadrature (exact for band-limited integrands).
- The relative error is 0, with a non-trivial product factor of 2.46.
- Negative control: breaking the separation gives a 43% discrepancy.

**C8. Kurtosis remark.**
- E(1+cos)² = 3/2 and E(1+cos)⁴ = 35/8.
- For three levels the ratio is (35/18)³ = 7.3517.

**C9. Amit–Olevskii κ.** The supremum is 4n/(n+2) < 4 ≤ 6 (Section 4.3).

**C10. Prop 7.3 for n ≤ 3** by FFT: all identities hold, 0 ≤ F_n ≤ 1, the spectra are as stated, and ∫F_n = 1/4.

**C11. Evidence for the "we expect" sentence.**
- Setup: a truncated skeleton with A_j = 1, generic k_j, 10 levels and ratios in [4.92, 6.22].
- Result: Λ+[−W,W]+cℤ covers ℝ for all 1500 grid values c ∈ [2.05W, 40W].
- This is evidence only, and only for bounded c.

## 9. Comparison with the verified scope (done after Sections 2 and 8)

- **`AUDIT.md`.** It verifies Theorem B (= Theorem 1) and Theorem H with Corollaries H.1–H.2 (= Theorem 2 and Cor 6.2–6.3),
  without ℚ-independence. The question itself is PARTIAL.
  - The paper claims novelty for exactly these results.
  - It states Theorem 2 in the verified form without independence.
  - It treats the constructor's Theorem L and Cor L_d as known.
- **`constructor_A.md`.**
  - The paper's statements are the audited forms.
  - In two places the paper drops a hypothesis of the constructor, and in both it follows the audit and the blind
    reconstruction:
    - ℚ-independence in Theorem 2;
    - the extra growth of "Theorem L" in Cor 3.6(a).
  - The form of Cor 3.6(b) with growth 9j²A_jk_j is beyond the verified list (Section 3, item 1).
- **`blind_reconstruction.md` / `blind_statements.md`.** D1–D4 are all valid, and the paper's proofs follow the same routes.
- **Independent overlap.** My independent re-derivations agree with the verified verdicts.
- **Not in the earlier audits.** Fixes S1–S3, C1 and P1 are new findings of this audit:
  - S2: the lattice nature of the skeletons carrying singular measures;
  - S3: the general case of Problem 2;
  - C1: integer N in Amit–Olevskii;
  - P1: the wording of the remark after Prop 7.5.

## 10. Sketch for S3: the general case of Problem 2

**Claim (sketch; not written to publication standard).** For every W > 0 there is a set Λ ⊂ (0,∞) such that:
- Λ ∪ (Λ+Λ) is 4W-separated;
- D*(Λ+[−W,W]) = 0;
- Λ+[−W,W]+cℤ = ℝ for every c > 0.

**Construction.**
- Choose λ_j successively for j ≥ j₀, with j₀⁵ > 4W.
- Each λ_j is uniform on the allowed part of the window [j⁵, j⁵+j⁴].
- Let O = Λ_{<j} ∪ (Λ_{<j}+Λ_{<j}). "Allowed" means that λ_j avoids the following sets:
  - O ± 4W;
  - (O − λ_i) ± 4W for i < j;
  - O/2 ± 2W.

  These are O(j³) intervals of total length O(Wj³) = o(j⁴).
- The remaining new pairs are separated automatically, because Λ_{<j} is 4W-separated and every λ exceeds 4W:
  - λ_j+λ_i against λ_j+λ_i′;
  - λ_j+λ_i against 2λ_j;
  - λ_j against λ_j+λ_i and against 2λ_j.

**Density.** Consecutive gaps are at least (j+1)⁵ − j⁵ − j⁴ ≥ 4j⁴ → ∞, so D* = 0.

**Covering.**
- For c ≤ 2W, any single point suffices.
- Split (2W,∞) into countably many ranges [a, a+1], numbered m = 1, 2, …. Put ε = W/(a+1), and assign to each range its own
  block of K consecutive indices j. Every j in the block must satisfy j ≥ 80(a+1) and j⁴ ≥ 16(a+1)²/W.
- Conditionally on the past, λ_j/c mod 1 falls in a fixed arc of length ε/4 with probability at least ε/8.
  - The window edges cost at most c/j⁴.
  - The forbidden set costs at most about 5Wj³/j⁴, since it has at most about j³/2 intervals of length 8W.
  - Both costs are at most ε/16 under the two conditions above.
- Let X be the largest point of the block. Moving c by h moves λ/c by at most Xh/a². Use a grid of spacing εa²/(4X) and
  4/ε + 1 arcs.
- A union bound then shows that every arc is hit for every grid value with probability at least 1 − 2^{−m}, once
  K ≥ (8/ε)(log(grid size) + log(4/ε+1) + m). This is possible because X grows only polynomially in K.
- Between grid values the points move by at most ε/4. So {λ/c mod 1} is (3ε/4)-dense, hence W/c-dense, for every c in the
  range.
- With positive probability all ranges succeed.

**Consequence.**
- The dyadic condition of Nazarov §3.5 fails for this Λ: there are about 2^{k/5} points in [2^{k−1}, 2^k).
- By construction, periodization gives nothing.

If the sketch is right, Theorem 1 gives information beyond the known exclusions listed in the paper, for some skeletons of
uniform density zero. That would strengthen §1.4. The Riesz case of Problem 2 is not affected.

## Re-review of revision 1

**Verdict: PASS.** No required fix remains.

**What was audited.**

- Revision 1: `main.tex` md5 `12770e67d3cca47fa024aede222df18d`; `main.pdf` md5 `da3d1bc7ec8ff2dc6be91e27c85900c1`; 15 pages.
- Also read: `REVISIONS.md` and `STATUS.md`. `AUDIT_paper_1.md` was not opened.
- Method:
  - a word-level diff of revision 1 against my copy of revision 0;
  - every changed passage read in the source and in the rendered PDF;
  - label numbers compared through the `.aux` files of both builds.

### R1. My required fixes

- **S1 (abstract).** Applied and merged with the other audit's scope items. The added clauses are correct:
  - Nazarov's theorem excludes every spectrum in a set satisfying his partition condition.
  - Theorem 1 "needs no growth or arithmetic hypotheses beyond the separation condition": its only hypothesis is the
    4W-separation of Λ ∪ (Λ+Λ).
  - "Riesz skeletons satisfying our growth conditions violate it, but we do not know whether any of them has the first
    property." The violation is Remark 3.7(2), checked in R2.
  - The new-information condition is exactly the complement of the two exclusions. Condition (3.4) passes to subsets:
    restrict the partition, and both bounds can only decrease. So if Λ+[−W,W] violates (3.4), no superset satisfies it.
- **S2(a) (end of the proof of Corollary 5.3).** Applied verbatim. The new paragraph after the proof is also correct:
  - (3.4) fails for Riesz skeletons with (S1), so Nazarov's theorem does not apply to them.
  - Periodization gives (ii) unless every periodization has full measure.
  - No such Riesz skeleton is known.
- **S2(b) (§1.3).** Applied verbatim, with a pointer to §1.4. §1.4 now names the Corollary 5.3(iii) skeletons among the
  lattice skeletons excluded by Corollary 3.4(a). That is correct: they lie in 4Wℤ and 4W > 2W.
- **S3 (Problem 2).** Applied verbatim, restricted to Riesz skeletons. The comment "neither the periodization argument of
  Section 3 nor Nazarov's theorem gives information (Remark 3.7(2))" is correct for Riesz skeletons with full
  periodizations.
- **C1 (Amit and Olevskii's lemma, quoted in the paragraph before Proposition 7.1).** Applied: "every sufficiently
  large integer N = N(n)". The word "integer" is the only change in that paragraph.
- **P1 (remark after Proposition 7.5).** Applied verbatim.
- **Optional items.**
  - O1 ([Ka] Russian pages 397–411), O2 ([Ki] Russian original, Zap. POMI 467 (2018) 108–115) and O4 (Lemma 2.1 "up
    to one point") were taken correctly.
  - O3 was declined. That is acceptable, since O3 was cosmetic.

### R2. Other changes: checked, no error found

**§1.2(5), Nazarov's partition condition (3.4).**

- The statement matches the hostile audit's reading of Nazarov's §3.5 (Russian original). I did not have access to the
  original and rely on that reading for the exact form of (3.4). The statement has four parts:
  - Σ is a disjoint union of measurable Σ_j with sup_j |Σ_j| < ∞;
  - H(Σ) = sup_t |⋃_{j′≠j″} Σ_{j′} ∩ (Σ_{j″}+t)| < ∞;
  - the constant depends only on |E| and the two bounds;
  - the dyadic condition sup_k |Σ ∩ I_k| < ∞ implies (3.4), and every dyadic Σ has D*(Σ) = 0.
- The sufficient condition for Σ = Λ+[−W,W] with H(Σ) ≤ 2W is correct:
  - The hypothesis forces Λ to be more than 2W-separated. Take λ ≠ λ′. The differences λ−λ′ and λ′−λ of the pairs
    (λ, λ′) and (λ′, λ) are 2|λ−λ′| apart, so |λ−λ′| > 2W and the pieces λ+[−W,W] are disjoint.
  - Fix t. The piece λ+[−W,W] meets (λ′+[−W,W])+t only if |λ−λ′−t| ≤ 2W. Two such ordered pairs would have
    differences within 4W of each other, so at most one pair qualifies.
  - That one intersection has measure at most 2W.

**Remark 3.7(2), proof that (3.4) fails.** I re-derived it.

- Fix a partition into pieces Σ_ν with |Σ_ν| ≤ M. For 1 ≤ i < J put L_{J,0} = k_J+[−W,W] and L_{J,i} = k_J+k_i+[−W,W].
  Let t = k_i+ε with |ε| < 2W.
- The set in the definition of H(Σ) contains every y ∈ L_{J,i}, J > i, with y−t ∈ L_{J,0} in a different piece.
- Integrate over ε and substitute z = y−t. As ε runs over (−2W, 2W), z covers L_{J,0} up to its endpoints, for each
  y ∈ L_{J,i}.
  So the integral is at least Σ_{J>i} (4W² − Σ_ν |Σ_ν ∩ L_{J,0}| |Σ_ν ∩ L_{J,i}|), and it is at most 4W·H(Σ).
- Sum over i ≤ m. Use Σ_{i≤m} Σ_ν |Σ_ν ∩ L_{J,0}| |Σ_ν ∩ L_{J,i}| ≤ Σ_ν |Σ_ν ∩ L_{J,0}| · M = 2W·M, which holds
  because the L_{J,i} are disjoint.
- Each J > m then contributes at least 4W²m − 2WM. For m > M/(2W) there are infinitely many such J, so H(Σ) = ∞.
- The hypotheses used are satisfied in both cases the remark covers. Λ must be 2W-separated and contain k_J and the
  k_J+k_i as distinct points:
  - for Riesz skeletons with (S1), by Lemma 4.1(a) (unique representation, 4W-separation);
  - for Λ^{[d]} with d ≥ 2 under (a), by the growth assumption.

**Remark 5.9, norm balls.** Correct.

- If ‖μ−μ′‖ > 4W, the triangle inequality makes μ+B_{2W} and μ′+B_{2W} disjoint.
- Products of amplitudes have spectra in B_W+B_W = B_{2W}.
- The Lipschitz bound along a line holds with a constant depending on n, W and the norm.

**Quote description (§1.1).** I checked it against the source of Nazarov–Olevskii's remark. The remark says that the
measure of Q in (−R, R) "can not be bounded". It then says that this measure "may increase arbitrarily slowly", and
then comes the quoted question. The phrase "an earlier sentence of the same remark" is therefore accurate.

**§1.2(3), normalization.** Accurate. The source defines G_n = F_{n−1}(1−F_{n−1}) cos k_n t, with spectrum in
(±k_n + 2Q_{n−1}).

**Other passages, all correct and consistent with the statements they refer to:**

- the "density zero" definition (§1.1);
- the §1.3 sentence on finitely-valued functions (Corollaries 5.5–5.6 do need stronger separation);
- the merged §1.4 and the §1.5 sentence;
- the first item of §8;
- [HJ] vol. 28.

### R3. No other change

- The diff touches only the passages listed in `REVISIONS.md`:
  - the abstract;
  - §1.1–§1.5;
  - the proof of Lemma 2.1 ("up to one point");
  - Remark 3.7(2);
  - the end of the proof of Corollary 5.3, and the paragraph after it;
  - Remark 5.9;
  - the paragraph before Proposition 7.1 (fix C1 only);
  - the remark after Proposition 7.5;
  - §8;
  - [HJ], [Ka], [Ki].
- No statement of a theorem, proposition, lemma or corollary of the paper changed. Amit and Olevskii's quoted lemma
  changed only by fix C1. No proof step or constant changed outside these passages.
- All 52 labels have the same numbers in both revisions. Both have 18 bibliography entries.

### R4. Build, checksums, hygiene

- **Build.** In a /tmp copy, three pdflatex passes exit with 0.
  - The log has no warnings (the only match is a package name), no undefined references or citations, and no
    overfull or underfull boxes.
  - The output has 15 pages. Its pdftotext output is identical to that of the shipped `main.pdf`.
- **Checksums.** The revision 1 md5 values in `STATUS.md` (lines 42 and 242–243) match the files. The revision 0 values
  are labelled as such.
- **Hygiene.**
  - The author line and the PDF Author are "Curated by Paata Ivanisvili".
  - The acknowledgment is the prescribed sentence, unchanged.
  - No other company or AI-lab names appear in `main.tex` or in the PDF text.

### R5. Correction to Section 10 of this report

The "Consequence" paragraph of Section 10 is wrong.

- In the random construction, sums from distinct multisets are more than 4W apart:
  - the forbidden sets keep each new sum away from the old ones;
  - two new sums sharing λ_j differ by a difference of 4W-separated points.
- Hence differences of distinct ordered pairs are more than 4W apart, since |(λ₁−λ₁′) − (λ₂−λ₂′)| is the distance
  between the sums of the distinct multisets {λ₁, λ₂′} and {λ₂, λ₁′}.
- By the sufficient condition now in §1.2(5), Λ+[−W,W] satisfies (3.4) with H ≤ 2W. Nazarov's theorem therefore
  excludes every example on these sets, and Theorem 1 adds nothing for them.
- Revision 1 drops the general question from Problem 2 and keeps the Riesz case. That is the right resolution of S3.
- Fixes S1–S3 and the verdict above are not affected.
