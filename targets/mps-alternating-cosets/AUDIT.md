Curated by Paata Ivanisvili

# AUDIT — target `mps-alternating-cosets` (N138; 22 December 2026; first result 12:27 PT, second result 13:43 PT)

Problem N138 (P007-Q1): is Δ = 1 allowed in Nazarov's extension of the McGehee–Pigno–Smith inequality to 1-separated real frequencies? Earlier results of the project: `targets/mps-critical-length/AUDIT.md` (Theorems A–D of the sheet), `targets/mps-inequality/AUDIT.md`.

## Verdict: VERIFIED — Theorems E and F of the sheet; N138 stays PARTIAL (stronger)

e(x) = e^{2πix}, I = [−½,½]. A *lattice run* of a finite set Λ is a non-empty set of consecutive elements of Λ that lies in one coset of ℤ.

| Statement | Hostile audit | Blind reconstruction (level 1) | Sheet |
|---|---|---|---|
| **Theorem 1.** For all Q ≥ 1, 0 < κ ≤ 1 there is c(Q,κ) > 0: if λ_1 < … < λ_N are 1-separated, λ_j − λ_1 ≤ Qj, and {λ_j} is the disjoint union of lattice runs Γ_1, …, Γ_s, in increasing order and in arbitrary cosets of ℤ, with ranks r_i of min Γ_i such that r_{i+1} ≥ (1+κ)r_i for 2 ≤ i < s, then ∫_I\|Σa_je(λ_jt)\|dt ≥ c(Q,κ)Σ\|a_j\|/j for all a ∈ ℂ^N | VALID | VALID, own proof | Theorem E |
| **Corollary 2.** Absolute constant for ⋃_{i≤m}(θ_i + {2^i,…,2^{i+1}−2}), all m, all θ_i ∈ [0,1) | VALID | VALID (Q = 2, κ = 1) | text after Theorem E |
| **Theorem 2.** For all 0 ≤ η < ½ and Q ≥ 1 there is c(η,Q) > 0: if λ_1 < … < λ_N are 1-separated, λ_j − λ_1 ≤ Qj, and the residues of the λ_j modulo 1 lie in one arc of ℝ/ℤ of length η, then ∫_I\|Σa_je(λ_jt)\|dt ≥ c(η,Q)Σ\|a_j\|/j for all a ∈ ℂ^N | VALID | VALID, own proof | Theorem F |
| **Corollary 3.** The same with c(θ,Q) for all such subsets of ℤ ∪ (θ+ℤ), θ ≠ ½ | VALID | VALID | text after Theorem F |

*What the first result answers:* Question 9.2 ("dyadic twists") of `paper/mps-inequality`, the last question of `paper/mps-critical-length`, and the case that the sheet called the simplest undecided one (dyadic blocks alternately in ℤ and ½+ℤ).

*What the second result answers:* Question 9.4(a) of `paper/mps-inequality` (all finite 1-separated Λ ⊂ ℤ ∪ (θ+ℤ)) for every θ ≠ ½, for sets with λ_j − λ_1 ≤ Qj; the question is asked without this condition. In Question 9.4(b) (all gaps ≤ G) the condition holds with Q = G, so all sets with residues in an arc of length < ½ are covered.

*What they do not answer:* Nazarov's question for all 1-separated sets; Question 9.4(a) for θ = ½.

## Files

| File | md5 | Role |
|---|---|---|
| `constructor_A.md` | 9ac9fb24d2abaa06c857befd21e2b698 (audited version, unchanged) | constructor |
| `constructor_A_errata.md` | c2b810ed7e545dbc67a3d3cd7a5e23ef (12:22 PT) | corrections and additions of the constructor |
| `blind_statements_A.md` | 96c1f1f88c7281dbef6b6f6762251876 | statements for the blind reader |
| `blind_hints_A.md` | 030a35c4346d17f968023e5ee9483f49 | hints; not opened by the blind reader |
| `audit_hostile_A.md` | 7380ff3886089f6ab0b9d6a423d4608a (final 12:11 PT) | hostile audit |
| `blind_reconstruction_A.md` | cb28ff64d8485578fb874b97ac68cba1 (state of 12:54 PT, with tests and literature; its proofs, Sections 0–5: md5 bf8774e97a11e701d55b8bb751c9f52f) | blind reconstruction, level 1. The recorder read the version of 12:14 PT (md5 5e423a3cedbed68e31b8d7ba9e8c6561); in the present version the proofs are the same except for one corrected section number |
| `constructor_A2.md` | 6ac338d2b422dcf9c6450d59d3e015a9 (audited version, unchanged) | constructor, second result |
| `constructor_A2_errata.md` | d3af0fc8e366d0ecddb9ca6450998f15 | corrections of side remarks, written by the recorder |
| `blind_statements_A2.md` | ce022b9128e148d1cb57e13d1417af56 | statements for the blind reader, second result |
| `blind_hints_A2.md` | 137d211c2a8756ad9d08f035c42da8c7 | hints; not opened by the blind reader |
| `audit_hostile_A2.md` | c1d6be7a6f70e444308510f30c620f04 (final 13:07 PT) | hostile audit, second result; Section 7 is a separate theorem of the auditor, see "Not on the sheet" |
| `blind_reconstruction_A2.md` | 90dc508c26c9818b65b8311acd3ea8b0 (12:54 PT) | blind reconstruction, second result, level 1 |

`code_A/`, `code_audit_A/`, `code_audit_A2/`, `code_blind_A/`, `code_record_A2/`: numerical evidence only.

## Checks, first result

- **Hostile audit.** Every step derived again: the generating function (Lemmas 3–5), the functions T_k (Proposition 6), the damping factors, the end of the proof. No gap, no required fix. Numerical attacks: the quotient in Lemma 5 for up to 15 junctions, interpolation, support and norms of T_k, the complete dual function for up to 8 blocks. For 11 frequencies the minimum of ∫_I|f| / Σ|a_j|/j over real coefficients is 0.561 for the alternating chain and 0.596 for consecutive integers; for 502 frequencies a local search finds 0.465 and 0.419.
- **Blind reconstruction (level 1).** Complete own proofs from the statements. The common idea: only bounded data have to be interpolated, so the exponent at a change of the coset may be chosen in [−¼,¾). The rest is different: for every dyadic block of frequencies there is a separate entire function, a polynomial divided by two Gamma functions, estimated only with the logarithmic convexity of Γ. For the block [N,2N) it depends only on the at most n₀(κ) changes of the coset in the window [2^{−16}N, 2^{16}N]. Outside of the window the pairings are not zero but small: below it by a zero of high order at 0, above it by additional changes of the coset with exponent −¼ at points of [−4N,−2N]. So no compensation of powers over all runs is needed.
- **Recorder.** He is the hostile auditor. He opened the blind reconstruction after his report was final and read it line by line; no error. He also read the errata file of the constructor.

## Checks, second result

- **Hostile audit.** Every step derived again: Kadec's theorem with its constant, the factor V_k, the completed sequence, Proposition 4, the end of the proof. No gap, no required fix. The number ½ enters only through Kadec's theorem. Numerical attacks: Proposition 4 for θ up to ½ and k ≤ 8, random sets with gaps, the complete dual function for up to 7 blocks; the smallest values found for ∫_I|f| / Σ|a_j|/j with up to 256 frequencies do not collapse near θ = ½ or for long runs.
- **Blind reconstruction (level 1).** Complete own proof from the statements. Common to both proofs: the frequencies are completed to a sequence with |μ_n − n| ≤ η/2 < ¼; Kadec's theorem interpolates exactly on the interval of length 1; the decay above a dyadic block comes from the half-axis below λ_1, where there are no frequencies. Different: the blocks are taken by position and not by rank, the missing decay comes from a quotient of eight pairs of Gamma functions, and a pointwise bound on the negative half-axis is derived from Kadec's theorem. The density condition is used only to compare 1/j with 1/λ_j.
- **Recorder.** He is the hostile auditor. He opened the blind reconstruction after his report was final and read it line by line, with the parts of `blind_reconstruction_A.md` that it uses; no error.
- **The proof on the sheet** is complete (about one page). It is the constructor's proof with two changes: blocks by position, as in the blind reconstruction, and a simpler multiplier V_k, a product of two finite sums of simple fractions with triangular weights, in place of an infinite product. This multiplier is new and was checked by the recorder only; the test in `code_record_A2/` confirms its bounds (k ≤ 11) and those of the functions T_k (k ≤ 6, |μ_n − n| ≤ 0.24). *(Added on 31 December 2026: both auditors of version 2 of `paper/mps-critical-length` have checked the multiplier, too: correct.)* The theorem itself does not depend on it. The constant c₀(½−η)²/(1+Q) on the sheet comes from this proof. The blind proof gives the same constant if one follows its constants (C₁ ≤ C/(½−η) in its Lemma 2, final factor C₁², and Q enters only through 1/j ≤ (Q+2)/λ_j; followed by the recorder). The constructor's proof gives c₀(½−η)²(1+Q)^{−4}.

## Fixes

First result: none required. The errata file makes one step explicit (the exponential type of E, by the maximum principle; correct) and marks three passages as heuristic or as a plan: the last paragraph of Section 1, the remark on periodic patterns and "Idea C" in Section 7. Nothing of these passages is on the sheet.

Second result: none required in the statements and proofs. `constructor_A2_errata.md` corrects side remarks. The most important one: the file says that the cases still open need jumps near ½; this does not follow, see "Open".

## Known and new

Known: the dual function of McGehee, Pigno and Smith in Nazarov's form; interpolation by entire functions that behave like powers |y−p|^α (Lyubarskii–Seip 1997, and earlier work on Riesz bases of exponentials); Ingham's L² example at the jump ½. New as far as we can tell (searches of 22 December 2026 in the audit; the survey of Jaming and Saba, 2024, calls the length 1 open): Theorem 1 and Corollary 2; the observation that bounded data admit all exponents −½ < α < 1, so that no jump is critical for the L¹ inequality of these sets.

Second result. Known: Kadec's theorem (1964; Young, *An Introduction to Nonharmonic Fourier Series*, Chapter 1, Theorem 14), the dual function of McGehee, Pigno and Smith. New as far as we can tell (searches of 22 December 2026 in both reports; arXiv:2311.17714, 2303.10919 and 2409.07093 call the length 1 open): Theorem 2 and Corollary 3; the use of Kadec's theorem at the critical length together with decay from the free half-axis. The combination is short, and a specialist could find it.

## Not on the sheet

*Weights 1/λ without a density condition* (blind reconstruction, Theorem 1′; one proof, read by the recorder): if λ_1 = 1 and the first elements α_i = min Γ_i satisfy α_{i+1} ≥ (1+κ)α_i for i ≥ 2, then Σ_λ|a_λ|/λ ≤ C(κ)∫_I|f|, without the hypothesis λ_j − λ_1 ≤ Qj.

*Theorem 2 without 1-separation* (blind reconstruction A2, Section 5, remark 4; read by the recorder; the proof on the sheet shows it, too): it is enough that λ_j = β+n_j+δ_j with different integers n_j and |δ_j| ≤ η/2; the weights are then 1/(1+λ_j−λ_1). Since [−s/2,s/2] contains [−½,½] for s ≥ 1, the same follows for λ_j = β+s(n_j+δ_j), s ≥ 1, with a constant that depends on s, too (remark of the recorder). Example: long runs in the cosets 0, ⅓, ⅔, 0, … in this order, with all gaps between runs equal to 4/3.

*Theorem G* (`audit_hostile_A2.md`, Section 7; one author, **not audited, not to be used**): a lower L² bound for the exponentials on an interval implies the L¹ inequality with the weights 1/j on the same interval. It would contain Theorem F without the condition λ_j − λ_1 ≤ Qj, Theorem B, and Theorem D for K′ = 0.

## Open

Nazarov's question for arbitrary complex coefficients and all 1-separated sets. Theorem 1 does not apply if changes of the coset are closer together than a fixed part of their rank. The simplest case that we cannot decide is now a 1-separated union of n runs of L consecutive elements, alternately in ℤ and in ½+ℤ, n → ∞ and L → ∞. Theorem 2 does not change this. Jumps by ½ are not the only obstacle: for n such runs with all gaps between consecutive runs equal to 5/3 (cosets 0, ⅔, ⅓, 0, …) we cannot decide the question either; there the L² bound seems to degenerate even faster (`code_audit_A2/gram_cycles.txt`).

## Papers (note of the merger, 22 December 2026, 14:05 PT)

Both results are in `paper/mps-critical-length`, version 2 (final, 22 pages): Theorem 1 = Theorem 1.9, Corollary 2 = Corollary 1.10, Theorem 2 = Theorem 1.11, Corollary 3 = Corollary 1.12. Section 9 there has complete proofs. They are shorter than the proofs in this folder, and two readers checked them line by line. Version 5 of `paper/mps-inequality` (final) quotes these results.

- *Weights 1/λ without a density condition* ("Not on the sheet"): Propositions 9.2 and 9.7 of that paper, with complete proofs.
- The multiplier in the proof of Theorem F on the sheet, bound (11): checked by the same two readers, correct.

## Sentences in papers that were no longer up to date (settled)

All passages in this list are corrected in the two versions named above. The line numbers are those of version 4 of `paper/mps-inequality` and version 1 of `paper/mps-critical-length`.


- `paper/mps-inequality/main.tex`: Question 9.2 (l. 928–930) and the text after it (l. 932: "This seems to be the first open case; we cannot decide it even if θ_i alternates between 0 and ½"); references to it in l. 916, 926, 941.
- `paper/mps-critical-length/main.tex`: l. 168 (last sentence), l. 591–597 (question), l. 601 (last sentence), l. 603–607 (remark with a plan).
- Second result: `paper/mps-inequality/main.tex`, Question 9.4(a) (l. 947) and the text after it (l. 952: "So the open case is that of sets with unboundedly many long runs in both cosets"): for θ ≠ ½ this is now true only for sets that do not satisfy λ_j − λ_1 ≤ Qj with a fixed Q. L. 943 (heuristic: an L² correction works for jumps outside ½+ℤ) is right for one junction, and for many junctions if the residues stay in an arc of length < ½, but not in general (gaps 5/3). In `paper/mps-critical-length` nothing changes because of the second result.
