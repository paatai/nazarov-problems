Curated by Paata Ivanisvili

# STATUS: `paper/lebesgue-definable-sparse-lines/` (problem N223, fourth paper of the series on Lebesgue constants, third one on Nazarov's conjecture)

Status: DRAFT, paper audit pending

**Version 0.9 (draft)**, 30 December 2026, 00:10 PT. "Lebesgue constants of definable sets, and of lattice sets with few points on short lines". 13 pages, 20 references, `amsart`. Target: `targets/lebesgue-constants-nonconvex-3/` (record of the checks: `AUDIT.md` there).

| File | md5 |
|---|---|
| `main.tex` | a2d2cbc834c02d2c6876a71b33a2d642 |
| `main.pdf` (contains a time stamp, changes with every build) | 4d5eb82bf60564b3bc4caa83260e8650 |

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`; no errors, no warnings, no undefined references, no overfull boxes; auxiliary files removed.

**Problem.** Partial: the conjecture (every bounded set that contains a ball) stays open, already for n = 2. The paper says so in the abstract and in Sections 1.1 and 1.6.

**Why a new paper.** `paper/lattice-lebesgue` (version 4) and `paper/lattice-lebesgue-general` are final. The paper quotes Theorems 1.5, 1.7(1), 1.7(2), 1.11 and Section 1.4 of the first one; the proofs of the second half are self-contained.

## Theorems, and where the proofs come from

| Paper | Claim | Readers before the paper audits | Proof |
|---|---|---|---|
| Theorem 1.1 (one curved boundary piece) | O | hostile audit, blind reconstruction | blind, Proposition 2 |
| Theorem 1.2 (definable sets) | O | hostile audit, blind reconstruction | blind, Lemma 1; quotations from [I]; Lemma 2.1 after the hostile auditor |
| Corollary 1.3 (no growth between lnⁿN and N^(1/2)) | – | **integrator only** | half a page after Lemma 2.2 |
| Theorem 1.4 | 4⁺ | blind reader, integrator | blind, Section 8 |
| Corollary 1.5 | L4 | hostile audit, blind reconstruction | from Theorem 1.4 |
| Theorem 1.6, example of ramps | L7 | hostile audit, blind reconstruction | blind, Section 4; example: constructor |
| Theorem 1.7 | L1 | hostile audit, blind reconstruction | blind, Section 5 |
| Corollaries 1.8, 1.9 | 5⁺, 6⁺ (contain L5, L6) | L5, L6: both; 5⁺, 6⁺: blind reader, integrator | blind, Sections 7, 8 |
| Corollary 1.10 | L2, L3 | hostile audit, blind reconstruction | blind, Section 6 |
| Theorem 7.1, Corollary 7.2 | extension of E2 of the hostile auditor | **integrator only** | integrator |

Section 7 can be deleted without any other change except two sentences: before Theorem 1.6 ("In Section 7 we allow …") and before Corollary 1.10 ("A stronger statement …").

Sources (md5): constructor_A.md ab1e1c279a567ac617a28ae350d840ee, constructor_A2.md a3bf2dd07cbfc352ef7041363809ed6f, audit d5195a3e8f5580c1485af5032219ca08, blind reconstruction 0a45e7ed49c04b7cee5b55fde33ca68d; ominimal_text.md 4f1f416bb4422f3d655cc9112e58f9e5, audit 22a4b625ba574f5f9d37e345226f2a37, blind reconstruction 2666837c9aa3a7981751d541cd9de66a.

## Points for a paper auditor

1. **Section 7** (Theorem 7.1, Corollary 7.2, last paragraph): read by nobody but the integrator. Constants: ρ = ⌈2¹²Λ²⌉, conditions (3.1), (3.2); hypothesis (7.1) only for M^(1−β) ≤ k ≤ M; the first block contains all rows of E above h_(k₁).
2. **Corollary 1.3** and the two remarks after it (Podkorytov's sets; cusps with lengths that tend to 0).
3. Theorem 1.4 and Corollaries 1.8, 1.9 in the quantitative form: the pairing with ‖F‖₂, the exponents X^(1−3α/8), X^(−1+α), and N^(2β) ≤ X^(ε/4).
4. Lemma 3.2: inequality (3.3) and the splitting of the double sum. This is where one truncation for all rows is used.
5. Lemma 3.4(a): only the L² bound of g in Lemma 3.3 is used.
6. Theorem 1.7: (5.1), (5.3), (5.4); rows outside E may lie between and above the blocks.
7. Theorem 1.1: the bound for the transform for small ξ_n; no dependence on b. Lemma 2.2: the segment that avoids Z.
8. The quoted theorems of [I], and [DM, 4.2, 4.4, 4.7]. Not opened by the integrator: Podkorytov, Wilkie, Stein, Liflyand 1986/89 (quoted from Liflyand's survey).
9. Credits in Section 1.5, above all the question of Gowers and the stronger question.
