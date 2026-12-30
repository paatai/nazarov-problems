Curated by Paata Ivanisvili

# STATUS — paper/small-exceptional-sets

Status: DRAFT, paper audit pending. The target has passed both checks (hostile audit A and blind reconstruction B, 29 December 2026); problem N234 is solved: yes.

- **Title:** *Turán's lemma with a small exceptional set*. Version 1, 29 December 2026, 17:57 PT. 15 pages, 17 references, `amsart`.
- **Problem:** N234 (Nazarov's page of unsolved problems, problem 6). The answer is yes: Theorem 1.1, Corollary 1.2; L^q form for all 0 < q < ∞: Theorem 1.3.
- **Target:** `targets/small-exceptional-sets` (record: `AUDIT.md` there).

| File | md5 |
|---|---|
| `main.tex` | b05abce96bbc80cb1209eb3828df458e |
| `main.pdf` | 4828b443aedf1e15c85131d49089c45b (contains a time stamp, changes with every build) |

| Source | md5 |
|---|---|
| `targets/small-exceptional-sets/constructor_A.md` | 5f74b4980ed176cd2f65898b7b61f081 |
| `targets/small-exceptional-sets/audit_hostile_A.md` | 81676f48bb105e12cd0cbe9e7d920c28 |
| `targets/small-exceptional-sets/blind_reconstruction_B.md` (level 2) | b27fa7216abdf415fd152d3690773bde |
| sheet N234 (before this work) | f04faea43c1953c7dac013d637b8a0ae |

**Build:** three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`: no errors, no warnings, no undefined references, no overfull or underfull boxes; auxiliary files removed.
The paper relies on no computation. The folder `code/` contains three small programs with their output (all inequalities between the constants; the choice of the level and Section 6 on artificial sequences; the tools). They are evidence only and are not mentioned in the paper.

## 1. Main statements

- **Theorem 1.1.** sup_I|P| ≤ exp{C(log log(1/x))²/log(1/x)·n}·sup_{I∖E}|P| for all n ≥ 1, all sums P of n exponentials with real frequencies, all 0 < x ≤ 1/10 and all measurable E ⊂ I with |E| ≤ x. C is absolute.
- **Corollary 1.2.** One nondecreasing B on (0,1), B(0+) = 0, for all measurable E with 0 < |E| < 1; no term o(n).
- **Theorem 1.3.** The same for the L^q norms, with C_q.
- **Proposition 7.2.** For |E| ≤ x(β), log(1/x(β)) ≤ Cβ^{−1}log²(e/β): sup_I|P| ≤ 6C_*n^{5/2}e^{3βn}sup_{I∖E}|P|, for all n ≥ 1.
- The only quoted theorem is Nazarov's Theorem 1.5 of 1993.

## 2. Origin of every part, and who has checked it

H = hostile audit A; B = blind reconstruction B (own proof); I = the integrator (derived again while writing). The paper itself has been read by I only.

| Paper | Source | Checked by |
|---|---|---|
| (2.1) growth outside I | constructor (0.1) | H, B, I |
| Lemma 2.1, Corollary 2.2 | auditor's Lemmas H′ and Ni′ (audit, 5.5), joined | auditor, coordinator, I |
| Lemmas 2.3, 2.4 | constructor, Lemmas 1, 1′; better constants | H, I; B proves a version with circles in place of discs |
| Kernel φ, (2.6) | integrator; found independently by B (2.2) | B, I |
| Kernels b_m, b_M, Lemma 2.5 | constructor's Lemma 2(ii), other product, M real | I; B has the same construction with another product |
| Lemma 2.6 | standard | I |
| Constants, Section 2.5 | constructor P3, changed; Γ as in B | I; `code/check_constants.py` |
| Section 3, Lemma 3.1, Remark 3.2 | constructor P4, Lemma 3; the remark from B, Section 9 | H, B (with a floor for M_j in place of the factor b_n), I |
| Lemma 4.1 (step lemma) | constructor Lemma 4; cases (c), (d) merged | H (original form), B (Lemma B, also merged), I |
| Lemma 5.1 (level) | constructor Lemma 5, with 2^i in place of e^i | H, B (Lemma C), I |
| Proposition 6.1 | B, 6.1 (shorter than constructor's Proposition 6) | B, H (original form), I |
| Lemma 7.1, Proposition 7.2 | constructor Lemma 7, P8; partition with the Fejér kernel | H, B (6.2–6.4, other kernel), I |
| Proposition 8.1 (all n ≥ 1, no error term) | auditor 5.4 (Theorem 1⁺), with the new x(β) | auditor, coordinator for the original rate, I |
| Rate in Theorem 1.1 | integrator and B (Section 8), independently | B (n → ∞), I (all n) |
| Theorem 1.3 | B, 7.2; Case 1 (small n) by the integrator | B (with an error term), H (other proof), I |
| Section 1.2, Section 9 | integrator | I |

## 3. Points that a paper auditor should attack (hardest first)

1. **Lemma 4.1, Steps 2 and 3:** the choice of l, (4.6), the comparison (4.8) of P_{j+1} with P_{j−l}, the bound |t−s| + 8R ≤ C_βR when R = 2^{−15}X/W, the case l = j (second half of (4.1)), small X (l = −1, X ≥ (3/4)κM only).
2. **Lemma 4.1, Step 1:** the same number M = M_j in the decay of the filter, in the penalty p_M and in the loss κM. No constant may depend on n, J, P, the centre or ϱ.
3. **Proposition 8.1** for small n (powers of P), and the choice β = C_7(log y)²/y in the proof of Theorem 1.1. This is the only step to the final form of Theorem 1.1 (all n, no error term, new rate) that one reader alone has seen.
4. **The rate:** (2.6), and (2.9): every constant except N is bounded by a power of 1/β.
5. **Section 3.3:** continuity of Δ on [z_j, ∞), existence of the smallest zero, M_j = max{z_j, λ_j − λ_{j+1}}, ΣM_j ≤ C_2n.
6. **Lemma 5.1:** three exceptional sets of levels, each of measure ≤ βn/16; "poor" indices and the sum over i with the weights 2^{1−i}.
7. **Proposition 6.1:** the level μ − κΣ_j, (6.1), harmless steps (Γ ≥ 2 log(2/κ) depends on β), the hypotheses of Lemma 4.1 at critical steps, at most N + 1 of them.
8. **Lemma 3.1(iv):** a bound outside a set of measure 2ϱ gives a bound on all of [0,1], by Nazarov's theorem for z_j terms.
9. **(3.4)** and the parts of the integrals outside I; the choice of K; Remark 3.2.
10. **Lemma 2.1:** convolution identities, U∗V_a = δ_0 + g(y)dy with g = 0 on (0,a), Plancherel on the line Re ζ = −α/2, the cancellation of e^{αa/2}, the case a = 0.
11. **Theorem 1.3:** both cases, uniformity in n and x for fixed q; 1/20 < x ≤ 1/10.
12. **Section 1.2:** every sentence on the literature and on the companion papers; (1.4) for the L^q norms. **Section 9:** the definition of B_∞ and the two implications stated there without proof (bounded number of critical steps ⇒ power rate; (9.1) ⇒ B_∞(x) = O(x^{1/3})).

## 4. Relation to the older papers of the project on this problem

- `paper/turan-small-sets` (version 2.1, final) and `paper/turan-small-sets-2` (final). **Superseded:** the statement that Problem Q is open; as far as the existence of B with B(0+) = 0 is concerned, all positive answers for special classes (Theorems A, C, D, F, Propositions 10.1–10.3 of the first paper; Corollaries 1.3, 1.4, 1.6 of the second one); the necessary conditions for counterexamples (Section 12 of the first, Theorem 1.7 of the second paper).
- **Not superseded:** the better rates in these classes (powers of |E|); the sharp rate for small spread and the lower bound B(x) ≥ log((1+√x)/(1−√x)) (Theorem B); the equivalence with the L² form (Proposition E) and with the central version (Proposition 1.1 of the second paper); the local bound (Theorem 3.1); the vector form of the zero-counting lemma (Theorem 9.2); the lattice inequality with holes; the linear rate for E ⊂ [2/5, 3/5] (sheet, item (vii)).
- Suggested sentence for both papers: `targets/small-exceptional-sets/INTEGRATION.md`, Section 4.

## 5. Notes

- The two quotations from Nazarov's web page and from his preprint of 1995 were taken from the companion papers, where they had been compared with the archived files; the Internet Archive refused access on 29 December 2026.
- Not opened: the originals of Nazarov 1993 and 2000, Halász 1983, Lorch–Russell 1988, Remez 1936, Turán 1953 (statements from the sheet and from the companion papers, where they were compared with the originals or, for Halász, with pages 259 and 260).

## 6. Pending

- Two paper audits.
