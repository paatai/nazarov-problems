Curated by Paata Ivanisvili

# N129, the constant 4 in the lemma of Turán for measurable sets, line P, third text (Theorems T, S, Q): record of the checks

**Theorem T.** There is an absolute δ₀ > 0 such that sup_I|p| ≤ (4|I|/|E|)^{n−1} sup_E|p| for all n, all lists of n real frequencies, all bounded intervals I and all measurable E ⊂ I with 0 < |E| ≤ δ₀|I|. **Theorem S.** The same for all measurable E if the spread is at most κ₁(n−1)/|I|. **Theorem Q.** A sum with m+1 terms and frequencies of modulus at most σ (complex numbers are allowed) has at most m zeros in every disc of radius κ₀m/σ. **The question for general lists and |E| > δ₀|I| stays open.** Label of N129: partial.

| File | md5 | Time (30 December 2026, PT) |
|---|---|---|
| `constructor_T.md` (audited text) | c2bcf7696c804e48b136ef9eaa021cdb | finished 05:50, given to the readers 06:03 |
| `blind_statements_T.md`, `blind_level2_T.md` | 3659842a9ef0c190833d9e539ba96931, 59d505b44c06848105b43bf492f8a697 | 06:05 |
| `audit_hostile_T.md` | 0fb503ef9ad86ecf46340aa402bbe245 | 06:06–06:35 |
| `blind_reconstruction_T.md` | 11ee80637657f49628db5e1e436256da | 07:07–07:51 |
| `consequence.md` (integrator) | 05c4358f4bfe5293260a6b0c9b2e87ab | see the file |

## Claims and verdicts

| Claim | Hostile audit | Blind reconstruction |
|---|---|---|
| Theorem Q | VALID | PROVED, level 1, by another proof (induction on the number of terms, clusters of frequencies) |
| Lemmas 3.2–3.6, Theorem S (i), (ii), (iii) | VALID | (i), (ii) PROVED, level 1, by another proof (expansion of the logarithm of the Harish-Chandra–Itzykson–Zuber function); (iii) is contained in the proof of (i) |
| Section 4, Proposition 5.1 (dichotomy) | VALID | not needed in the blind proof |
| Lemmas 6.1–6.3, Proposition 6.5, **Theorem T** | VALID | Theorem T: PROVED, level 1, by another proof (no dichotomy of this kind; comparison of p with a polynomial near a cluster of zeros) |

No step had to be changed. The blind reader took two facts from the sheet without a new proof: the key lemma for the canonical measure and the removal of an extreme frequency. Both have their own two checks (`../turan-constant-four-Z`, `../turan-constant-four-C2`). The integrator read the text as a third reader and derived all steps again (Theorem Q with the Borel transform, the winding numbers and the Reinhardt hull; the six cases of a moving zero; the dichotomy; the induction for the functional W): no error found.

## Issues of the hostile audit (all cosmetic) and where they are carried out

`constructor_T.md` is not changed. The corrections are here:

1. Section 2.2: "there are absolute constants K (large) and κ₀ > 0" in place of K ≥ 10⁶; K must also be so large that e^{−m((1/8)log K−2)} is small for m = 1.
2. Lemma 6.2: L+4 in place of L+3. Nothing else changes.
3. Section 2.3: "for 0 < η < 1/(m+1)"; η may depend on m, κ₀ does not.
4. Relation to Theorem Z: for |E| ≤ δ₀|I| Theorem T contains Corollary Z1 with ε = 0. Only the gain e^{−(n−1−m_*)/200} is not in T.

## Credits added by the integrator

*Theorem Q.* **Corrected on 30 December 2026 after the paper audits:** Theorem Q answers the question that `paper/exponential-polynomial-zeros` (Section 4.1) and the sheet N125 called open (hypothesis (H), see `../hciz-stable-nonvanishing/NOTE.md`). By the formula of Harish-Chandra, Itzykson and Zuber it is equivalent to the non-vanishing of ∫_{U(N)} exp(zN tr(AUBU*)) dU for |z| ≤ ε, all N and all A, B with eigenvalues of modulus at most 1. This is Theorem 1.2 in a preprint of J. Novak, arXiv:2203.10746 (2022), which supersedes arXiv:2006.04304 (Corollary 4.5 there, for large N). The bounds that his proof needs are proved there for the Taylor coefficients of order at most N (Theorem 4.9); for larger orders a mechanism is described (Section 4.7), and we could not complete this step. The two proofs in this folder do not use it. For discs of radius c/σ "at most m zeros" is classical: Tijdeman (Indag. Math. 33 (1971), 1–7, Theorem 2), Hayman (Pacific J. Math. 44 (1973), 117–137, Theorem 7: radius 0.025/σ; read in the original), Voorhoeve (1/(8σ), as quoted by van der Poorten, L'Enseignement Math. 23 (1977)). The sheet names Novak, Hayman and Tijdeman.
*Theorems S and T.* The proof of Theorem S follows constructor C's proof for small gaps (`../turan-constant-four-C2/constructor_C2b.md`, Section C) with the disc of Theorem Q in place of a strip. The canonical measure is from the same line. We found neither theorem in the literature.

## What is left: `consequence.md`

The integrator's theorem on the open range (Theorem R). It corrects the first formulation of this consequence in two points: K in place of 3, and the canonical mean, or blocks, in place of the supremum. It was not part of the two checks. It is Theorem 1.4 of `paper/turan-canonical-mean`; both paper auditors have derived it.

## The sheet

N129, Section 3.2, item (a) for small sets; Section 3.3, item (d); Section 3.4 (what is still open; its last two sentences use `consequence.md`); short proofs in Section 3.5. Paper: `paper/turan-canonical-mean`, version 1.0, final (Theorem Q: Section 4; Theorem S: Section 5; Theorem T: Section 6, by a third proof; Theorem R: Section 9). `code_constructor/`, `code_audit/`, `code_integration/`: programs, no part of a proof.

## Recorded

30 December 2026, 08:48 PT. This folder was published in commit e40882a0c (08:42 PT). Entered: `problems.yaml` (N129; its target stays `turan-exact-l2`), `catalog/openness/E1_uncertainty.md` (P004-Q5), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`. N129 stays **partial**, literature status STILL OPEN; no count changed.
