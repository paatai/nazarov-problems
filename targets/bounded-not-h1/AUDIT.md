Curated by Paata Ivanisvili

# AUDIT — target `bounded-not-h1` (N180; eighteenth pass; 21 December 2026, PT)

**Question.** F. Nazarov, K. Zumbrun, Kinet. Relat. Models 15 (2022), Section 5: construct L^∞ decaying solutions of (Ax)′ = −x + 𝒢(x) that are not small in H¹, "i.e., backward extensions of the manifold of H¹ solutions" of Pogan and Zumbrun.

## Verdict (21 December 2026, 21:16 PT): VERIFIED — N180 is solved, for the bilinear model in the range of solutions that are small in L^∞
Both checks have passed. Final form of the result (sheet N180, Theorems 1–4): under (1.2) every bounded weak solution is in H¹(0,∞) if and only if the positive part A₊ of A has closed range; if not, there are arbitrarily small, continuous, exponentially decaying solutions
with ∫₀¹|x′|² = ∞. For 𝒢(x) = B(x,x), any bounded bilinear B, the same holds for solutions that are small in L^∞ (sup|x| < 1/(2‖B‖) suffices).

## Files
| File | md5 | Remark |
|---|---|---|
| `constructor_A.md` | 21235cf4efe2132f431a23182a8852a2 (audited, 20:03 PT); 0701c17e42739d67c46c524f852d80b6 (now) | since the audit only the last section, "Errata after the audit", was added |
| `constructor_A2.md` | 5effa470f14d8eee198656310fed2c15 (audited, 20:07 PT); c58908897e488317fefcdf3f217928ff (now) | same |
| `blind_statements_A.md` | 144f5bd868a6927ff40205c384133a6a | statements given to the blind reconstruction (Theorems 1–3) |
| `blind_reconstruction_A.md` | be1db32532848c2f501961faab00d14d | |
| `audit_hostile_A.md` | b03cfb2384d4547793b1f9f6598c2a98 | |

`code_A/`, `code_blind_A/`, `code_audit_A/` are numerical evidence and are not used in any proof.

## Checks
- **Hostile audit A** (20:16–20:54 PT). `constructor_A.md`: Theorems 1, 2, 3, 3⁺ and Corollary 4 VALID (4(b) given hypotheses (H1), (H3)–(H5) of [PZ1], which that paper asserts for hard spheres and nonzero characteristic speeds); no error in a proof. Wording: Section 13.3 and the proposed sheet text VALID WITH FIXES;
  the first sentence of the proposed text was false for the bilinear model without the word "small" (F1). `constructor_A2.md`: Theorems A, B, C and the Corollary VALID; its sheet text VALID WITH FIXES (G1, G2). A strengthening was found: Theorem 2 needs no smallness under (1.2) (3.5 of the audit).
- **Blind reconstruction A** (level 1, from the statements only; 19:16–19:46 PT). Theorems 1, 2, 3 VALID with own complete proofs; no correction. Its proof of Theorem 1 is different: contraction in the space of all x ∈ L² with t^α x′ ∈ L², 0 < α < 1/2, instead of H^s. It covers all 𝒢 with ‖D𝒢(0)‖ < 1 directly.
  It also proves, unasked: the manifold for every s ∈ (1/2, 1) (§9, item 4), the application to the Boltzmann equation (§6, item 8), and an example without a full stable manifold (§6, item 7: A = diag(2^{−i}; −2^{−j}), B = coordinate times discrete Hilbert transform).
- **Third reading** (21:16–21:30 PT) by the recorder, who is the author of the hostile audit and had not seen the blind reconstruction before: its Lemmas 1–7, Proposition 3 and the items of §6 and §9 named above were checked line by line; no gap. The proof of Theorem 1 on the sheet is this second proof, shortened.

## What was checked twice and what once
| Statement (numbers of the sheet) | Checks |
|---|---|
| Theorem 1 | two independent proofs |
| Theorem 2, also in the form without smallness under (1.2) | two independent proofs. The form without smallness was formulated in the audit; both proofs give it word for word, because they use only the Lipschitz constant on the range of x |
| Theorem 3 (all s ∈ (1/2, 1); chart by the trace for s > s₀; H¹ criterion; density) | two independent proofs |
| Corollary (Boltzmann, hard spheres) | two independent proofs, given the hypotheses of [PZ1] |
| Theorem 4(a) | two independent proofs that such h exist for this A and B; the explicit h: A2 with the estimate G1 of the audit |
| Theorem 4(b), (c) (A2: Theorem B, Theorem A, Corollary) | **one check** (hostile audit) |
| Examples in "What remains open" (audit, 3.1: E1, E2), sharpness of 1/(2‖B‖) | **one check** (found in the audit, with complete proofs; E2 also confirmed numerically in two ways) |
| Remark that examples with finite, large H¹ norm are easy (audit, Observation T) | **one check** (found in the audit, with proof) |
| A2, Theorem C (data in ℓ¹ over the dyadic scales); A ≥ 0 gives s₀ = 1/2 | one check; not on the sheet |

The sheet says which parts have been checked only once.

## Fixes
F1–F8 and G1, G2 of `audit_hostile_A.md` (Section 9): all applied on the sheet; listed as errata at the end of `constructor_A.md` and `constructor_A2.md`. F6 (statements that the question is open): changed on the sheet and in `paper/nonsmooth-decay/main.tex` (l. 44, 78, 943; revision 2.3, 25 pages).

## Known and new
- Known in substance: 𝒢 = 0; A ≥ 0 (classical stability theorem for fully nonlinear parabolic equations, Da Prato–Lunardi 1988); bilinear maps for which the reverse norm space of Pogan–Zumbrun (J. Math. Anal. Appl. 475 (2019), Theorem 1.5) is invariant; hard spheres (boundary layers for bounded incoming data: Ukai–Yang–Yu, Golse, Bernhoff–Golse).
- New as far as we can tell: Theorem 1 when the spectrum of A accumulates at 0 from both sides and B is a general bounded map; Theorems 2, 3, 4. The proof of Theorem 1 is short: the scheme of [PZ1] in a space between H¹ and L^∞. [PZ1, Section 1.4.2] mentions H^s, s ≥ 1, and asks for the weakest possible space.
- Citation indexes, Dec 21, 2026: no work cites the source.

## Open
(1) Solutions of the bilinear model that are large in L^∞; for them the range of A₊ is not the right criterion (E1, E2). (2) The exact set of traces x₊(0) of small bounded solutions when the spectrum of A accumulates at 0 from both sides; a full stable manifold for the collision operator. (3) Whether s₀ = 1/2 is allowed in Theorem 3 when D𝒢(0) ≠ 0.

## Recorded
Sheet N180 (solved), 21 December 2026, 21:30 PT. The older results on this sheet, items (i)–(viii), belong to the targets `nonsmooth-decay` and `dini-threshold` and are unchanged.
