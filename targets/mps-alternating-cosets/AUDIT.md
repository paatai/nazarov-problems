Curated by Paata Ivanisvili

# AUDIT — target `mps-alternating-cosets` (N138; 22 December 2026, 12:27 PT)

Problem N138 (P007-Q1): is Δ = 1 allowed in Nazarov's extension of the McGehee–Pigno–Smith inequality to 1-separated real frequencies? Earlier results of the project: `targets/mps-critical-length/AUDIT.md` (Theorems A–D of the sheet), `targets/mps-inequality/AUDIT.md`.

## Verdict: VERIFIED — Theorem E of the sheet; N138 stays PARTIAL (stronger)

e(x) = e^{2πix}, I = [−½,½]. A *lattice run* of a finite set Λ is a non-empty set of consecutive elements of Λ that lies in one coset of ℤ.

| Statement | Hostile audit | Blind reconstruction (level 1) | Sheet |
|---|---|---|---|
| **Theorem 1.** For all Q ≥ 1, 0 < κ ≤ 1 there is c(Q,κ) > 0: if λ_1 < … < λ_N are 1-separated, λ_j − λ_1 ≤ Qj, and {λ_j} is the disjoint union of lattice runs Γ_1, …, Γ_s, in increasing order and in arbitrary cosets of ℤ, with ranks r_i of min Γ_i such that r_{i+1} ≥ (1+κ)r_i for 2 ≤ i < s, then ∫_I\|Σa_je(λ_jt)\|dt ≥ c(Q,κ)Σ\|a_j\|/j for all a ∈ ℂ^N | VALID | VALID, own proof | Theorem E |
| **Corollary 2.** Absolute constant for ⋃_{i≤m}(θ_i + {2^i,…,2^{i+1}−2}), all m, all θ_i ∈ [0,1) | VALID | VALID (Q = 2, κ = 1) | text after Theorem E |

*What it answers:* Question 9.2 ("dyadic twists") of `paper/mps-inequality`, the last question of `paper/mps-critical-length`, and the case that the sheet called the simplest undecided one (dyadic blocks alternately in ℤ and ½+ℤ). *What it does not answer:* Nazarov's question for all 1-separated sets.

## Files

| File | md5 | Role |
|---|---|---|
| `constructor_A.md` | 9ac9fb24d2abaa06c857befd21e2b698 (audited version, unchanged) | constructor |
| `constructor_A_errata.md` | c2b810ed7e545dbc67a3d3cd7a5e23ef (12:22 PT) | corrections and additions of the constructor |
| `blind_statements_A.md` | 96c1f1f88c7281dbef6b6f6762251876 | statements for the blind reader |
| `blind_hints_A.md` | 030a35c4346d17f968023e5ee9483f49 | hints; not opened by the blind reader |
| `audit_hostile_A.md` | 7380ff3886089f6ab0b9d6a423d4608a (final 12:11 PT) | hostile audit |
| `blind_reconstruction_A.md` | cb28ff64d8485578fb874b97ac68cba1 (state of 12:54 PT, with tests and literature; its proofs, Sections 0–5: md5 bf8774e97a11e701d55b8bb751c9f52f) | blind reconstruction, level 1. The recorder read the version of 12:14 PT (md5 5e423a3cedbed68e31b8d7ba9e8c6561); in the present version the proofs are the same except for one corrected section number |

`code_A/`, `code_audit_A/`, `code_blind_A/`: numerical evidence only.

## Checks

- **Hostile audit.** Every step derived again: the generating function (Lemmas 3–5), the functions T_k (Proposition 6), the damping factors, the end of the proof. No gap, no required fix. Numerical attacks: the quotient in Lemma 5 for up to 15 junctions, interpolation, support and norms of T_k, the complete dual function for up to 8 blocks. For 11 frequencies the minimum of ∫_I|f| / Σ|a_j|/j over real coefficients is 0.561 for the alternating chain and 0.596 for consecutive integers; for 502 frequencies a local search finds 0.465 and 0.419.
- **Blind reconstruction (level 1).** Complete own proofs from the statements. The common idea: only bounded data have to be interpolated, so the exponent at a change of the coset may be chosen in [−¼,¾). The rest is different: for every dyadic block of frequencies there is a separate entire function, a polynomial divided by two Gamma functions, estimated only with the logarithmic convexity of Γ. For the block [N,2N) it depends only on the at most n₀(κ) changes of the coset in the window [2^{−16}N, 2^{16}N]. Outside of the window the pairings are not zero but small: below it by a zero of high order at 0, above it by additional changes of the coset with exponent −¼ at points of [−4N,−2N]. So no compensation of powers over all runs is needed.
- **Recorder.** He is the hostile auditor. He opened the blind reconstruction after his report was final and read it line by line; no error. He also read the errata file of the constructor.

## Fixes

None required. The errata file makes one step explicit (the exponential type of E, by the maximum principle; correct) and marks three passages as heuristic or as a plan: the last paragraph of Section 1, the remark on periodic patterns and "Idea C" in Section 7. Nothing of these passages is on the sheet. It mentions a second theorem in the file `constructor_A2.md` (placed at 12:28 PT). That theorem is not audited yet and not part of this record.

## Known and new

Known: the dual function of McGehee, Pigno and Smith in Nazarov's form; interpolation by entire functions that behave like powers |y−p|^α (Lyubarskii–Seip 1997, and earlier work on Riesz bases of exponentials); Ingham's L² example at the jump ½. New as far as we can tell (searches of 22 December 2026 in the audit; the survey of Jaming and Saba, 2024, calls the length 1 open): Theorem 1 and Corollary 2; the observation that bounded data admit all exponents −½ < α < 1, so that no jump is critical for the L¹ inequality of these sets.

## Not on the sheet

*Weights 1/λ without a density condition* (blind reconstruction, Theorem 1′; one proof, read by the recorder): if λ_1 = 1 and the first elements α_i = min Γ_i satisfy α_{i+1} ≥ (1+κ)α_i for i ≥ 2, then Σ_λ|a_λ|/λ ≤ C(κ)∫_I|f|, without the hypothesis λ_j − λ_1 ≤ Qj.

## Open

Nazarov's question for arbitrary complex coefficients and all 1-separated sets. Theorem 1 does not apply if changes of the coset are closer together than a fixed part of their rank. The simplest case that we cannot decide is now a 1-separated union of n runs of L consecutive elements, alternately in ℤ and in ½+ℤ, n → ∞ and L → ∞.

## Sentences in papers that are no longer up to date (not changed)

- `paper/mps-inequality/main.tex`: Question 9.2 (l. 928–930) and the text after it (l. 932: "This seems to be the first open case; we cannot decide it even if θ_i alternates between 0 and ½"); references to it in l. 916, 926, 941.
- `paper/mps-critical-length/main.tex`: l. 168 (last sentence), l. 591–597 (question), l. 601 (last sentence), l. 603–607 (remark with a plan).
