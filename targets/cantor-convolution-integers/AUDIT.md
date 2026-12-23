Curated by Paata Ivanisvili

# AUDIT — target `cantor-convolution-integers` (problems N189 and N190)

## Verdict (2026-12-22 01:11 PT): VERIFIED (valid with fixes, all applied). Status words unchanged: N189 partial, N190 partial

**Statement.** Let (p,q) be (3,4), (3,5) or (3,6), and let 0 < λ_0 < λ_1 be rational. There is an algorithm that computes a number λ* ∈ [λ_0, λ_1] and a rational number M such that μ_{1/p} ∗ (μ_{1/q} ∘ S_{λ*}^{−1}) has a density in L² whose squared norm is at most M. So Leb(C_{1/p} + λ*C_{1/q}) ≥ 1/M > 0. This is Theorem C of `constructor_A.md` and Theorem B on the sheet of N189.

**Why "partial".** N189 asks whether μ_a ∗ μ_b is absolutely continuous *whenever* d_a + d_b > 1 and log b/log a ∉ ℚ, that is for all pairs and for λ = 1. The theorem concerns three pairs and gives no information about λ = 1. N190(a) is a question about λ = 1 too. The main aim of the target, absolute continuity of μ_{1/3} ∗ μ_{1/4}, is **not** proved; the constructor's report says so.

## Files

| File | md5 | Time (PT) |
|---|---|---|
| `constructor_A.md` (audited version) | 6a96f7fe1bf3f1175b075513d102c55a | 22 Dec 00:06 |
| `constructor_A.md` (now, with "Errata after the audit") | 63e1ef05530ffdfec68c262737a222b5 | 22 Dec 01:09 |
| `audit_hostile_A.md` | bcab50f5e97d4a5b378a335d995334dd | 22 Dec 00:27 |
| `blind_reconstruction_A.md` | ebf83f25ec92d60a48c7a61b210cb359 | 22 Dec 00:41 |
| `blind_statements_A.md` | 0cb72856c2aea1b3aa650ff51f88300c | 21 Dec 23:25 |
| `code_A/l2_blocks.py` | e389a0464769a57c77d3f116ca7de91c | |
| `code_A/l2_blocks_lambda.py` | af8926cef3bf531e6da6ae0b33b2b546 | |
| `code_A/sparse_search.py` | 845056c4c1342575cb8fc53f21776f5d | |

## Checks

1. **Hostile audit A (final 00:27 PT):** Theorem C and Propositions 1, 2, 2′, 3, 4 VALID; the document VALID WITH FIXES. No fix touches a proof. Main fixes: Proposition 4 is known; the interpretation of Proposition 2 in words was wrong; credits for Theorem C. Own programs: digit count of Lemma C1 by brute force, digit bounds, the series up to 2^24, simulation of the algorithm.
2. **Blind reconstruction A (level 1, statements only; final 00:41 PT):** Theorem C and Propositions 1, 2, 2′, 4 VALID, no correction of the statements. Proposition 3 was not among the statements. Its proof of Theorem C is different and shorter: the mean over λ of the squared L² norm, then nested intervals. Proposition 2′ is proved with and without the quoted theorems. Disclosure by its author: an earlier search for other problems had printed three truncated lines about N189 and N190 and some file names; they contain none of the statements or proofs.
3. **Third reading (recorder, 01:02 PT):** the blind proof of Theorem C was read line by line, and its inequalities were tested numerically for the three pairs; no error. This proof is the one on the sheet. The auditor and the recorder are the same reader.
4. **Citations (recorder, 01:05–01:09 PT):** read again in the sources: Shmerkin 2014, Lemma 2.1 and Theorem 3.2; Shmerkin–Solomyak, Theorem D; Theorems 3.5 and 3.7 of the web article on Erdős problem 125. The page address of this article in the two reports did not open (error 404). The sheets cite the address of its text, https://mrly.net/raw/research/papers/erdos-125-upper-density.md (md5 of the text read: 881794a902923dccffb27ffa98549158). We found no archived copy.

## Corrections

| Correction | From | Applied |
|---|---|---|
| Proposition 4 is known (web article of September 2026, Theorem 3.7(ii)) | audit, blind | errata 1; sheet N190, "Previous results" |
| Meaning of Proposition 2: the decay would follow from a positive proportion of non-trivial digits, but it is weaker | audit | errata 2; sheet N189, part C |
| p ≥ 3 is necessary in Proposition 2 | blind | errata 3; the sheet has only the three pairs |
| Better digit bound for 3^n in base 6 | audit | errata 4; the sheet says "in general" |
| Exactly three pairs; credits to Shmerkin–Solomyak (Theorem D) and Nazarov–Peres–Shmerkin (Theorem 4.1); "computable", not "explicit" | audit, blind | errata 5; both sheets |
| Remark on λ = 1; step (4) of §9; Propositions 1 and 3; remark after Proposition 4; §6(a) | audit | errata 6, 7, 9–12; not on the sheets |
| Shorter proof of Theorem C | blind | errata 8; sheet N189, Theorem B |
| The web article also has an explicit mean bound for (3,4), but no computable scaling | audit, blind | errata 1; credit on both sheets |

## On the sheets

- **N189:** Theorem B with a complete proof; part C on λ = 1 (Propositions 2 and 2′); the exact form of the theorem of Shmerkin and Solomyak in "Previous results".
- **N190:** the identity of Proposition 4 as a known result in "Previous results"; subsection C (the consequence for Lebesgue measure, with a reference to N189).
- **Only here:** Propositions 1 and 3, and §§6–8 (comparison with the method for equal bases, missing lemmas, numerics). §§6–7 were read but not verified.

## Known, new, open

- **Known:** L² density for all λ outside a set of Hausdorff dimension 0 (Shmerkin–Solomyak 2016); singularity for a dense G_δ set of λ (Nazarov–Peres–Shmerkin 2012); the passage from an effective null set to a computable point (Schnorr); the splitting method behind Propositions 2 and 2′ (Shmerkin 2014); Proposition 4.
- **New as far as we can tell:** for the three pairs a good λ can be computed. The necessary condition of Proposition 2 was not found elsewhere; its device (testing at powers of the base) is standard.
- **Open:** λ = 1 for these pairs, and every λ in closed form; the decay of μ̂_{1/q} along p^n/(1 − 1/p); whether Leb(C_3 + C_4) > 0 (a case of a question of Hochman); whether A + B has positive upper density (a case of Question 5.1 of Glasscock, Moreira and Richter).
- **Checked by one reader only:** λ* can be chosen transcendental (Remark 3 in Section 2 of the blind reconstruction, read by the recorder). *Update (22 December 2026, 23:18 PT):* checked since then. It is Remark 6.2 of `paper/cantor-sums`; both paper audits found the proof complete and correct.
- **Not computed:** digits of λ*. The algorithms of the two proofs may give different numbers.

## Recorded

Sheets N189 and N190, index entries for both, openness file, progress log: 2026-12-22 01:11 PT.
