Curated by Paata Ivanisvili

# AUDIT — target `small-exceptional-sets` (problem N234; 29 December 2026, PT)

**Subject.** Problem 6 of Nazarov's web page: is there a function B with B(x) → 0 (x → 0) such that sup_{I∖E}|P| ≥ e^{−B(|E|)n−o(n)} sup_I|P| for all sums P of n exponentials with real frequencies and all measurable E ⊂ I = [0,1] of small measure?

## Verdict (29 December 2026, 17:56 PT): VERIFIED (hostile audit and blind reconstruction passed). Solved: yes.

There is such a function, for all real frequencies and all measurable E, and the term o(n) is not needed. One can take B(x) = C(log log(1/x))²/log(1/x) for x ≤ 1/10. The same holds for the L^q norms, 0 < q < ∞.

## Claims and verdicts

Audited text: `constructor_A.md`, md5 5f74b4980ed176cd2f65898b7b61f081.

| Claim | Hostile audit A | Blind reconstruction B (level 2) |
|---|---|---|
| Theorem 1: for every β ∈ (0,1) there are x(β) > 0, n(β) with sup_I\|P\| ≤ e^{5βn} sup_{I∖G}\|P\| for n ≥ n(β), \|G\| ≤ x(β) | VALID | PROVED, with e^{4βn} |
| Theorem 2: the question of the sheet, with an error ε_n n, ε_n → 0 | VALID | PROVED |
| Corollary 3: the L^q form, 0 < q < ∞ | VALID | PROVED, without the Nikolskii inequality |
| Remark: rate C(log log(1/x)/log(1/x))^{1/2} | VALID | PROVED in a stronger form: C(log log(1/x))²/log(1/x) |
| Lemmas 1–5, 7, Proposition 6, the constants (P3) | VALID, every step derived again | Lemmas A, B, C (level 2 statements): all three proved, true as written; two comments, see below |
| Auditor's additions, Section 5.4: all n ≥ 1 and no error term (Theorem 1⁺, Corollary 3⁺) | proof by the auditor | not in the statements; checked by the coordinator and by the integrator |
| Auditor's additions, Section 5.5: Lemma H′ (for the theorem of Halász), Lemma Ni′ (for the Nikolskii inequality) | proof by the auditor | not in the statements; checked by the coordinator and by the integrator |

The hostile audit found no gap and no wrong inequality and demanded no fix. The blind reconstruction corrected no statement. Level 2 means: the reader was given the statements of three key lemmas, without proofs. Blind reconstruction A was not finished and is not used.

## The two comments of the blind reconstruction (its Section 9)

Both concern the level 2 statements, which left out two details of the constructor's text. **Neither the constructor's text nor the paper has a gap here, and no repair was necessary.**

1. *The growth of f outside I; a floor M_j ≥ ne^{−j}.* From the kernel bound w_j|φ|exp(κM_j/16 − (M_jw_j|τ|/H)^{1/2}) alone the one-line proof of λ_0 ≤ C_1n is not possible, because f may grow like (1+|t|)^n outside I. The blind reader uses a floor for M_j; he also shows (9.1) that the bound holds without the floor, by an additional argument, so Lemma A is true as written. The constructor's kernels contain a further factor b_N(w_jτ), n ≤ N < 2n (P4), and (3.1) says that this factor beats the growth: |b_N(wτ)|(16A(2+|τ|))^n ≤ e^{−7n} for |τ| ≥ r, w ≥ Kn. The bound λ_0 ≤ C_1n follows from this in Lemma 3(i), (ii), for every M_j ≥ 1. The level 2 statement did not mention the factor. In the paper it is the factor b_n in Section 3.1, with (3.4) and Lemma 3.1(ii); Remark 3.2 explains its role and the alternative. The second use of the floor, n ≤ DM_je^j in the step lemma, is needed at critical steps only; there it is proved by the choice of the level (constructor: Lemma 5(iii), "poor" indices; paper: Lemma 5.1(iii); the blind reader describes the same way in 9.3).
2. *C_4 must depend on β.* The constructor has C_4 = max{4C_0, 8 log(8/σ_0)} with σ_0 = β/(32C_2) (P3), the paper Γ = max{4C_0, 2 log(2/κ)}, the value of the blind reconstruction. Both depend on β, and both are at least 2 log(2/κ), κ = σ_0/8. The level 2 statement called all C_i absolute.

## Cosmetic items of the hostile audit and where they were carried out (paper `paper/small-exceptional-sets`)

| Item | Carried out |
|---|---|
| K1 one letter with several meanings | New notation in the whole paper: excess of a peak X, constant of the kernels H, gaps g_j, sums Σ_j, sets S, Y_j, exceptional set E; the power of 2 called N is not needed any more. |
| K2 the case m = 0 in the L^q proof | Section 8: "If m = 0, then P = 0. Let m > 0." |
| K3 covering argument in Lemma 5(i), measurability | Lemma 2.6 is used for Lemma 5.1(i) and for the step lemma; "finite unions of intervals" is said in the proof of Lemma 5.1. |
| K4 n(β) ≥ 2 | n(β) does not occur any more (see I4). |
| K5 b < J for critical steps | Contained in the definition of "critical", Section 5. |
| K6 drop (H), (Ni), n(β), ε_n | Done: Lemma 2.1, Corollary 2.2, Proposition 8.1. Everything rests on Nazarov's Theorem 1.5 of 1993. |

## Where the paper differs from the audited text

- **I1. Filter kernel; better rate.** Lemma 2(i) of the constructor uses a logarithmic average with ‖φ‖₁ ≤ 1 + C/(q−3), which forces q ≍ 1/β. The paper uses a difference of two Fejér kernels (de la Vallée-Poussin): ‖φ‖₁ ≤ (Q+2)/(Q−3), so Q = e^q = 128/κ is enough. All constants except N ≍ β^{−1}log(e/β) are then bounded by powers of 1/β, log(1/x(β)) ≤ Cβ^{−1}log²(e/β), and the rate is C(log log(1/x))²/log(1/x). The blind reader found the same kernel and the same rate independently (his 2.2 and Section 8). So this point has two independent proofs.
- **I2. Step lemma.** Parts (c) and (d) of Lemma 4 are merged: l is the largest integer with 2^l·8DM ≤ X (l = −1 if there is none), R = 2^{−15}min{X/W, HX²/(Mw)}; the constant D_1 and inequality (5.4) are not needed. The blind proof of Lemma B treats all cases in the same way (his number m is l + 1, up to the choice of constants).
- **I3. Sizes of the steps.** The parameter M runs through all real numbers ≥ z_j, so M_j = max{z_j, λ_j − λ_{j+1}} exactly. The kernels with decay are b_m(v) = b(v/m)^m for one explicit product b of sinc functions.
- **I4. All n at once.** K is a little larger, so that the tails are ≤ (κ/32)^n; the main estimate, Proposition 7.2, holds for all n ≥ 1 with a factor 6C_*n^{5/2}. The auditor's argument with powers of P (5.4) removes the factor for n < Cβ^{−1}log(e/β), Proposition 8.1. With the new rate this step was read by the integrator and by both paper auditors.
- **I5. Partition of the frequency axis** with the Fejér kernel times b_n (L¹ norm at most 1) in place of the Dirichlet kernel (norm C log n); at most 3n pieces, as in the blind reconstruction (6.3).
- **I6. Lemma 2.1** contains Lemma H′ and Lemma Ni′ of the auditor in one statement: |f(0)| ≤ C_*n^{3/2}e^{C_*n√a}‖f‖_{L²[a,a+1]} for all a ≥ 0. The proof is the auditor's; it is a dual version of Zhang's argument (arXiv:2607.10501v2, Section 3), and the paper says so.
- **I7. Mean value lemma:** bounds k_R ≤ 1/R and k_R(v) ≤ R/v² for |v| ≥ 2R (the second one is in the audit); so the constants 32, 16, 48 become 8, 5, 10.
- **I8. L^q form** (Theorem 1.3): the shorter proof of the blind reconstruction (7.2) is used: the measure of E cancels the factor 1/|E| from Chebyshev's inequality, and the Nikolskii inequality is not needed. A second case, for small n, is added, so that there is no error term.
- **I9. Path from coarse to fine** (Proposition 6.1): the shorter bookkeeping of the blind reconstruction (6.1) is used. Every active step, critical or harmless, lowers the level by κM_j, so the level is μ − κΣ_j, and Lemma 5.1(i) gives μ − ℓ_j ≤ g_j/8 at once. The separate sum over the good steps in the constructor's Proposition 6 is not needed.

The integrator derived every step of the paper again. A program that is not needed for the proof tests all inequalities between the constants (928 tests with 60 digits, no failure): `paper/small-exceptional-sets/code/`.

## Files

| File | md5 | Content |
|---|---|---|
| `constructor_A.md` | 5f74b4980ed176cd2f65898b7b61f081 | the audited text (11:33 AM – 3:15 PM PT, 29 December 2026) |
| `blind_statements_A.md` | d5484e1c480b5ea652915e1aff1d7863 | statements, level 1 |
| `audit_hostile_A.md` | 81676f48bb105e12cd0cbe9e7d920c28 | hostile audit (3:17 – 4:04 PM PT); Sections 5.4 and 5.5 contain the auditor's additions |
| `n234_blind_statements_level2.md` (folder of the blind inputs) | 0d4cb7a1866bbd82a173bf639c174284 | statements for the blind reader, with the key lemmas (level 2) |
| `blind_reconstruction_B.md` | b27fa7216abdf415fd152d3690773bde | blind reconstruction, level 2 (5:27 – 5:52 PM PT) |

## Quoted theorem and sources

- **Nazarov 1993/94, Theorem 1.5** is the only quoted theorem of the paper: sup_𝒥|p| ≤ (A|𝒥|/|G|)^{n−1}sup_G|p|, A = 316, for real frequencies, complex coefficients and arbitrary measurable G ⊂ 𝒥. The hostile audit compared the statement with an earlier verbatim quotation of this project and with three other papers. The original is not reachable from the machines used; only the existence of some constant A is needed. A new complete proof is in Friedland, arXiv:2606.24823 (Corollary 1.3; opened by the integrator).
- Opened by the integrator on 29 December 2026: arXiv:2606.24823 (Friedland), arXiv:2607.10501v2 (Zhang, Theorem 1.1, Section 3, Theorem A.1), arXiv:2607.17505 (Yu–Huang, Theorem 1.2), arXiv:1602.02315 (Erdélyi, Theorem 2.3), arXiv:1107.0039 (abstract), Borwein–Erdélyi 2000 (Theorem 2.1, author's copy); bibliographic data of the published papers from Crossref. The Internet Archive refused access (error 429), so the two quotations from Nazarov's page and from his 1995 preprint were taken from the companion papers. Both paper auditors opened the archived files later on the same day: the quotations are verbatim, and the TeX source of the paper of 1993 has Theorem 1.5 with A = 316. Halász 1983 is quoted from the sheet (pages 259 and 260 were read earlier).
- New search on 29 December 2026 (web search; terms: Turán–Nazarov, small exceptional set, Remez, exponential sums): no earlier result with B(0+) = 0 for general measurable sets.

## Known and new

Known: the question, the theorem for measurable sets and the theorem on the circle (Nazarov); intervals E (Halász 1983; Lorch–Russell 1988; Zhang 2026); real exponents (Borwein–Erdélyi 2000); polynomials (Remez); special classes of pairs (P,E) in two papers of this project. Standard tools: Fejér and de la Vallée-Poussin kernels, products of sinc functions, area means of log|P|, covering lemma. New as far as we can tell: the inequality for all real frequencies and all measurable sets with B(0+) = 0, its L^q form, and the scheme of the proof (level sets persist at all but C(β) scales; filters whose decay is adapted to the jumps of the levels).

## What stays open

For all n at once, without an error term, the rate C(log log(1/x))²/log(1/x) is optimal up to the factor (log log(1/x))², because B(x) ≥ c/log(1/x) is necessary (found by both paper auditors; in essence the second concluding remark of Nazarov's preprint of 1995). Open: whether this factor is necessary; the best order for fixed x and n → ∞, between 2√x and the function above; a linear rate at the centre of the interval; complex exponents. The best constant A in Nazarov's theorem (N129) is not touched. Paper: final (two paper audits, merged on 29 December 2026).

All checks were made by automated readers.

Note of 30 December 2026, 12:14 PT: the rate has been improved in `targets/small-exceptional-sets-2` (see `AUDIT.md` there). For n → ∞ one can take B(x) = Cx^{1/21}(log(e/x))^{2/3}, and for all n at once B(x) = C/log(1/x), which is the right order. So the first two questions under "What stays open" are answered, except for the best power of x. The theorem and the proof recorded in this file do not change.
