Curated by Paata Ivanisvili

# Hostile audit S — Theorem S (problem N013)

21 December 2026, 17:23–17:42 PT (first version 17:39).

- Audited: `paper/almost-intertwiners-singular/AUDIT_paper_2.md`, Section 7, md5 f6eab42ccb2b1db9131bc0acdbc97e77.
- It uses Theorem 4 (gluing) of `paper/almost-intertwiners-singular/main.tex`; audited version md5 d0117cdd08a26747b1792b7209e00f81 (saved before the revision of this hour). In the revision (md5 72b216ed9ad0fabdbb5cc153e78f6cc8) Sections 2 and 3 are unchanged, character by character.
- `blind_reconstruction_S.md` was not opened (it did not exist when I started).

## 1. Verdict

**VALID.** No mathematical fix is needed. Four clarifications (Section 4) are included in the self-contained write-up `supplement_S.md`. They do not change any estimate.

| Step | Verdict |
|---|---|
| A. Theorem 4 for almost balanced blocks | correct; balance is used in three places only, all repaired (Section 2) |
| A, limits (c) and (d) | correct |
| B. Residues, F = 0 on [0,∞), means at ρ = 1 and ρ = 4 | correct (by hand and symbolically) |
| C. Five properties for one set of n points | correct, including the uniformity up to exp(√n) |
| D. Norm, defect, diagonal terms, supremum over N and ℓ | correct |
| E. Growth of N_j, choice of n_0 | correct; numerically the two growth conditions hold already for n_0 = 10⁴ |
| E. Future, past | correct |
| E. Rank exactly 3, ranks r > 3 | correct; I add a direct proof that does not need Bessonov's theorem |
| E. Rajchman property (all n, both signs), singular, no atoms | correct |
| Answers to the open items (c), (d) of the sheet | yes, both |
| `option_theoremS.diff` | correct; needs a rebase (Section 7) |

## 2. The suspicious places

**Step A.** I went through the proof of Theorem 4 and marked every use of (2.2). There are three:
1. e_j(0) = 0 in (3.2). Now |e_j(0)| = |(M_j1,1)| ≤ d_j ≤ 2^{−j}. This changes the first bound in (3.17), and then only the sum over k > j(N) in (3.19): each term is at most 2^{−k}+2L_k²T_kℓ_k = 2^{1−k}, the sum is at most 2·2^{−j(N)}, and the total is (j(N)+1)2^{−j(N)} → 0.
2. X_jE_{j−1} = 0 in Step 4. In fact ‖X_jE_{j−1}‖ = ‖M_j1‖: for f depending on the first j−1 digits, X_jf is the product of a unimodular factor, f, and (M_j1)(ω′_j), which is independent of the first two.
3. E_{j−1}X_j = 0 in Step 4. In the same way ‖E_{j−1}X_j‖ = ‖M_j^*1‖.

With X_j = E_jX_jE_j one gets X_j = X_jE_{j−1}+E_{j−1}X_jΠ_j+Π_jX_jΠ_j, as claimed; ΣZ_j converges in norm. The rest does not use (2.2): the two-point formulas (3.9), (3.10), the remainder (3.11), the commutator (Step 5 needs only the strong convergence of ΣX_j), the exact formula (3.15), and the second bound in (3.17), whose proof needs only that M_j vanishes on the diagonal. *Limit (c):* the interchange of the average with the infinite sum needs only strong convergence for fixed N; the main term is not changed. *Limit (d):* the proof uses T_j ≤ N < T_{j+1}, |e_j′| ≤ 2L_j² and s_j ≤ ℓ_j². No balance.

**Step B.** (b²e^{ixb})‴ at b = −i is i(x³+6x²+6x)e^x; with −2πi/6 and 2/π this gives the stated F. H is the derivative of (π/2)(1+|x|)e^{−|x|} up to the factor. The primitive of (x⁴−6x³+6x²)e^{−2x} is ½x³(4−x)e^{−2x}. So the means are −ie^{−2} and 0, and −i·(−ie^{−2}) = −e^{−2}. The direction is right: the kernel of U^{−n}XUⁿ carries e^{in(θ(ω)−θ(ω′))}, so the future belongs to x ≥ 0, where F = 0.

**Step C.** The complement of (1) has probability O(1/n). In (2) the second moment of w² is infinite, but the weak law needs only the first one. In (3) Hoeffding's inequality gives 4exp(−n^{3/4}/32) for one t, against O(n³exp(√n)) points of the net; between the points (1) gives the Lipschitz constant n². In (4) and (5) the statement "ε_n → 0" is obtained from "for every fixed ε" by a diagonal choice. Each of the five events has probability tending to 1, so they hold together for one sample.

**Step D.** M = (·,v)w − n^{−1}T with Tf = v̄wf. The diagonal term has norm at most n^{−1}max|w| ≤ 1; this is not small, but it is bounded, and applied to 1 or to φ_x it is O(1/n), because ‖w‖ ≤ √2. So the defect and the profile are as stated. The bound for the mean of |F_ν(kℓ)|² was re-derived; it needs ℓ·max|a| ≤ 1/2, which holds since L_jℓ_j ≤ 1/40.

**Step E.** (3.3) is equivalent to N_j ≥ 1600·4^jn_j^{12}n_1⋯n_{j−1}N_{j−1}², which is an integer; so N_j is equal to it. The recursion gives log N_j ≤ C(1+log n_0)2^j, while √n_j = 10^j√n_0. *Fourier coefficients:* the intervals [jN_j,(j+1)N_{j+1}) cover [N_1,∞) without gaps; on each of them the single factor of the j-th digit is at most je^{−j}+n_j^{−1/8}, and all other factors have modulus at most 1. Negative n: complex conjugation. *Singular, no atoms:* Theorem 4(a), no balance needed.

**A trap that I checked.** In every single block κ(a,b) = (a−b)v̄(a)/b has rank *two*, and Bessonov's theorem forbids the effect in rank two. There is no contradiction. For rank two the kernel is antisymmetric up to a multiplier φ on the whole space. Here the multiplier of the block, b ↦ −v(b)/b, oscillates on every scale, and no measurable function on Ω does that. The third dimension comes from the correction term in δ.

## 3. Direct proof that the rank is exactly three

XU−UX has the kernel −(βγ+δ)(ω)·1+β(ω)γ(ω′)+1·δ(ω′), with δ = −Σ_{i<k}η_iη_kB_i(ω_i)G_k(ω_k) and βγ+δ = Σ_{i≥k}η_iη_kB_i(ω_i)G_k(ω_k). In δ only the term −η_1η_2B_1(ω_1)G_2(ω_2) depends on both of the first two digits, in βγ+δ only η_1η_2G_1(ω_1)B_2(ω_2). The functions B_j and G_j are not constant. So a mixed difference in the first two digits shows that δ is not in the span of 1, γ, and βγ+δ is not in the span of 1, β. Hence both triples are linearly independent and the rank is 3. This also covers blocks that change with j, for which Lemma 3.2 of the paper is not stated.

## 4. Clarifications (all in `supplement_S.md`)

- **C1.** Step E, "Future": say that ℓ_j·max_{D_j}|a| ≤ L_jℓ_j ≤ 1/40, so that the estimate of Step D applies.
- **C2.** Step C: say how ε_n is chosen (diagonal choice from "for every fixed ε").
- **C3.** Step E, "Rank": the direct proof of Section 3 can replace Theorem A.
- **C4.** The constant term of the profile is −n^{−1}∫v̄w dν; the bound 2/n uses ∫|w|dν ≤ √2.

## 5. What it answers

- **Item (c) of the sheet** (one averaged wave operator without the other in rank three): yes. Sharp by Bessonov's Theorem 1, which I read in the source (two singular unitary operators, rank ≤ 2, every s-regular summation method, in particular Cesàro).
- **Item (d)** (Rajchman measures without averaging). Exact wording, arXiv:1504.03820v1, p. 4: "The last assertion of the Theorem about Rajchman measures leads us to a stronger version of the above Conjecture. Namely, if the spectral measure of U_1 is absolutely continuous with respect to a certain Rajchman measure on the circle, then one can expect that the sequence (1) weakly tends to zero, that is, that we can get the convergence even without averaging." Sequence (1) is U_2ⁿXU_1^{−n}−U_2^{−n}XU_1ⁿ; the assumptions of the Conjecture (p. 2) are that both spectral measures are singular and that K has finite rank. Theorem S satisfies all assumptions with U_1 = U_2 = U, and the Cesàro means of (1) have the limit −e^{−2}U^{−1} ≠ 0 along N_j. So the stronger version is false for every rank r ≥ 3, with and without averaging.
- *Not answered:* items (a), (b), (e) of the sheet. Nothing is claimed for every Rajchman measure, or for measures with fast decay.
- *Remark (not needed, not checked by anybody else, not in the sheet text).* In the model case rank three is also the first rank where the stronger version can fail. Let μ be a singular Rajchman measure and rank(XU−UX) ≤ 2 on L²(μ). Then D_n = UⁿXU^{−n}−U^{−n}XUⁿ → 0 weakly. *Proof.* For compact K, UⁿKU^{−n} → 0 strongly as |n| → ∞; so all weak limit points of UⁿXU^{−n} (n → ∞ or n → −∞) commute with U and are multiplication operators. The kernel of XU−UX is u_1(ξ)v_1(z)−u_2(ξ)v_2(z), with u_1v_1 = u_2v_2 almost everywhere (Kapustin 2010, Theorem 6.1). Divide 𝕋 into at most 16 Borel sets S on each of which each of the four functions is zero a.e. or non-zero a.e. If all four are non-zero on S, then 1_SD_n1_S → 0 by the source (p. 5, and the sentence on Rajchman measures after its Theorem, applied to 1_Sμ). Otherwise the kernel vanishes on S×S, 1_SX1_S commutes with U, and 1_SD_n1_S = 0. So a limit point of D_n is a multiplication operator that vanishes on every S. ∎

## 6. Novelty and credits

**New as far as we can tell.** Searches: all works that cite the five papers of Kapustin and Bessonov (OpenAlex; the 2015 paper has no citing work there), arXiv and OpenAlex searches for averaged wave operators, singular spectrum, Rajchman measures and commutators. Two recent titles with "Rajchman" (arXiv:2508.18599 on half-line Schrödinger operators, arXiv:2612.04078) do not treat the question; I read both abstracts.

Credits that are due: the conjecture and the results in ranks one and two (Kapustin, Bessonov), the version for Rajchman measures (Bessonov–Kapustin). Singular Rajchman measures are classical (Menshov 1916), and random digits are the standard tool (Salem); no novelty is claimed for this part.

## 7. The patch `option_theoremS.diff` (md5 bf4e6b57060347466ab7452343259bdb)

**Correct.** I read every changed sentence and checked every formula. It applies to the audited version plus `code_audit2/fixes.diff` and compiles there (16 pages, no warnings). No sentence with "r ≥ 4" or "we do not know" about rank three is left.

It does **not** apply to the current `main.tex` (md5 72b216ed9ad0fabdbb5cc153e78f6cc8): two of nine hunks fail, because question (4) and one sentence of Section 5 were edited. A rebased version is `code_audit_S/option_theoremS_rebased.diff` (`patch -p1` in the paper folder; compiles, 16 pages, no warnings). It keeps the edited sentence ("Since ℓ ≤ ℓ^{(n)}, we have …") and is otherwise the same.

Optional addition, so that the paper does not depend on Bessonov's theorem here. In the paragraph *The rank*:
- Old: `So it is equal to three. For $r>3$ we replace`
- New: `So it is equal to three. This can also be seen directly from \eqref{eq:expand}: the term $-\eta_1\eta_2B_{1,1}(\omega_1)G_{2,1}(\omega_2)$ of $\delta$ and the term $\eta_1\eta_2G_{1,1}(\omega_1)B_{2,1}(\omega_2)$ of $\beta_1\gamma_1+\delta$ are the only ones that depend on both of the first two digits; so $1,\gamma_1,\delta$ are linearly independent, and so are $1,\beta_1,\beta_1\gamma_1+\delta$. For $r>3$ we replace`

## 8. Computer checks (own programs, `code_audit_S/`)

- `sym.py`: Step B symbolically.
- `block.py`: one block, n = 60, 240, 960 (quantiles) and 240, 960 (random). Norm at most 0.95; defect 0.028, 0.008, 0.002 and 0.076, 0.037; largest average of the future, over a grid of N up to 10⁶ and two values of ℓ, 0.0016, 0.0003, <0.0001 and 0.012, 0.003; past at ρ = 1: −0.1357i, −0.1354i, −0.1353i and 0.011−0.132i for the random points with n = 960.
- `glued.py`: glued models computed from the definitions with 230–400 digits (4·50, 4·4·14 and 4·80 points). ‖X‖ ≤ 0.84. For ρ = 0.25, 0.5, 1, 2, 4, 8, 30 the ratio of the past average to U^{−1} follows −ρ²(4−ρ)e^{−2ρ}/3 for four pairs f, g; for 4·50 points it is −0.1346 at ρ = 1 (limit −0.1353) and −0.0007 at ρ = 4, and the future is at most 0.0021.
- `stepE.py`: (j+1)N_{j+1} ≤ exp(√n_j) and 6n_j^{−1/3} ≤ 2^{−j} hold for all j < 60 if n_0 = 10⁴ (not for n_0 = 10³); in a small model (300, 3000, 30000 points) the factors |∫e^{inℓ_ja}dν_j| at 40 random integers n between 10^{34} and 10^{296} are of order (log 40/n_j)^{1/2}.
- `rank.py`: two scales with 4 and 5 points, 300 digits: 3×3 minors of κ(ω,ω′) up to 4·10^{−31}, 4×4 minors 10^{−338}, so the rank is 3; the matrix κ_1 of one block has rank 2.

Numerics are evidence only; the proof does not use them.

## 9. Text for the sheet

`code_audit_S/n013_text_S.tex`: six replacements with exact old and new text (header line; the version for Rajchman measures in "Previous results"; second theorem; one sentence of "What this says"; outline of the second example; list "Open", where (c) and (d) are removed and (e) becomes (c)). Base: `problem.tex` md5 6a305bfc5427bf3fe241a11ad2268b33. The patched sheet compiles (6 pages, no overfull boxes). To be used only if the blind reconstruction also succeeds.
