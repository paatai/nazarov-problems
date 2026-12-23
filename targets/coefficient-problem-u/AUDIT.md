Curated by Paata Ivanisvili

# AUDIT — target `coefficient-problem-u` (problem N139; December 2026, PT)

**Subject.** F. L. Nazarov (The Bang solution of the coefficient problem, 1997, Part 3 "How about U(𝕋)?" and Part 5) asks whether U(𝕋), the space of functions with uniformly convergent Fourier series, is large with respect to every real system with (B) ‖Σc_jψ_j‖_2 ≤ (Σc_j²)^{1/2} and (N_β) ∫|ψ_j| ≥ β > 0.

## Verdict (22 December 2026, 01:25 PT): VERIFIED — N139 is SOLVED (affirmative)
1. **Theorem 1.** For every finite or countable real system with (B) and (N_β) and all a_j ≥ 0 with Σa_j² ≤ 1 there is a real F ∈ U(𝕋) with |(F,ψ_j)| ≥ a_j for all j and ‖F‖_U ≤ C_0β^{−3}log(2/β), C_0 absolute. **Corollary.** Under (B), U(𝕋) is large if and only if inf_j∫|ψ_j| > 0. The same for complex-valued systems.
2. **Theorem 2.** Let X ⊂ L²(μ) be a Banach space, ‖f‖_2 ≤ ‖f‖_X, μ a probability measure, such that every f with ‖f‖_∞ ≤ 1 can be approximated in L² with any error δ ≤ 1/2 by some g ∈ X with ‖g‖_X ≤ Aδ^{−θ}. Then X is large with respect to all systems with (B) and (N_β). Claimed and checked twice for θ < 1; true for every θ > 0, and for the cost A·exp(bδ^{−α}), α < 2/3 (addition of the second proof, see below).

## Files
| File | md5 | Content |
|---|---|---|
| `constructor_A.md` | 618c398a63025bb3033657e63d37c143 (audited); 8e4c0abd8b24e3183ee506b82a629e8e (now) | Theorems 1, 2 and the Corollary with proofs. Since the audit only Section 13, "Errata after the audit", was added |
| `audit_hostile_A.md` | 27c52a4ce9bc188ffbfcb8e79099c63b | hostile audit, fixes F1–F4 (wording), accepted text, list of outdated sentences elsewhere |
| `blind_statements_A.md` | 9111085b7c80be41265f61f663bcbe73 | statements given to the blind reader |
| `blind_reconstruction_A.md` | f8ff6c5a06bdf626d9f3ea7c7ad2aca6 | own complete proofs of all claims (level 1), and two additions |

`code_A/`, `code_audit_A/`, `code_blind_A/`: numerical checks (evidence only; no proof depends on them).

## Checks
- **Hostile audit A** (22 December, 00:29–01:05 PT): Theorem 1, Corollary, Theorem 2, complex version VALID; every line recomputed, constants also by computer algebra and in exact arithmetic; Kislyakov's Theorem 4 compared with the printed page; Theorem 2 tested against spaces that are known not to be large.
- **Blind reconstruction A** (level 1, from the statements only; 22 December, version 3 of 01:03 PT): all claims VALID, complete own proofs, no correction of the statements. The proof is a different implementation of the same idea (a new maximization in a smaller L^∞ box around the old maximum point, with a small quadratic penalty): the approximation errors are put into the functional as a shift; the boxes are nested; the two maximality conditions are added, so that all quadratic terms cancel and ‖h_k‖² ≤ 2ε_k/κ_k. This version is on the sheet.
- **Third reading** (the auditor, as recorder; 22 December, 01:03–01:20 PT): I read the reconstruction line by line, recomputed all constants and found no error: Proposition A, Sections 3–6, and the two additions, Theorem 2⁺ (Section 7) and Theorem 3 (Section 8). `code_audit_A/second_order_scheme.py` simulates the scheme of Section 7 (240 random systems, adversarial errors): no violation.

**Level of verification of the additions.** Theorem 2⁺ (every θ > 0 and the cost A·exp(bδ^{−α}), α < 2/3) and Theorem 3 (an arbitrary finite cost function; then the problem is solvable for all (a_j) with Σa_j^p ≤ 1, for every p < 2) were found in the second proof. They have one proof and one independent line-by-line check; there is no blind reconstruction of them. The sheet says so.

## Fixes of the audit
F1 (meaning of "uniformly convergent"), F2 ("a variant of Nazarov's argument"), F3 (what remains open), F4 (a remark that is not for a public text): listed in `constructor_A.md`, Section 13, and applied on the sheet. F3 is superseded in one point: the restriction θ < 1 is not needed.
Optional remarks of the audit: S1 (spaces with Kislyakov's properties A1, A2) is also in the reconstruction (Section 7, Remark 1) and is on the sheet. S2 (for a measurable set E ⊂ 𝕋 with ∫_E|ψ_j| ≥ β the function F can be taken with bounded partial sums and F = 0 outside E, because |G| ≤ |F| in Kislyakov's theorem) is not on the sheet.

## Known and new
- *Known.* L^p, 2 ≤ p ≤ ∞, and C(T) (Nazarov 1997); U(𝕋) with a loss of a power of |log a_j| (Nazarov 1997); U(𝕋) for orthonormal systems bounded in L^s, s > 2 (Kislyakov 1988; for bounded systems by the method of de Leeuw, Kahane and Katznelson); the correction theorem (Kislyakov 1995). Bang's method in the form of Nazarov is the first step of both proofs. Quadratic penalties at earlier maximum points: Ekeland 1974, Borwein–Preiss 1987.
- *New as far as we can tell:* Theorems 1 and 2, the Corollary, the consequences for N141 and N142 for spaces that approximate the bounded functions, and the additions. The searches are listed in Section 6 of the audit and Section 12 of the reconstruction. After the audit the recorder also searched Zenodo (12 queries, and 10 through DataCite), HAL, OSF, figshare, the preprints in Crossref, GitHub and one further preprint server (9 queries): no earlier answer. Not seen: S. V. Kislyakov, Banach spaces and classical harmonic analysis, Handbook of the Geometry of Banach Spaces, Vol. 1 (2001), 871–898; it should be looked at before a publication.

## Consequences
For X = U(𝕋), and for every X as in Theorem 2 with ‖f‖_X ≥ c_0‖f‖_p for some p > 2, and every system with (B): largeness, Nazarov's dual condition (N141), uniform solvability of the finite subsystems (N142) and inf_j∫|ψ_j| > 0 are equivalent. The general questions N141 and N142 stay open.
The earlier verified results on N139 (`targets/u-large-bang`; the reduction to finite systems in `targets/large-spaces-2`) are special cases or no longer needed.

## What stays open
The best power of β (for real F between β^{−2} and β^{−3}log(2/β)); Theorem 2 with an arbitrary finite cost function for all (a_j) ∈ ℓ²; N141 and N142 in general.

**Note (22 December 2026, 15:52 PT), priority.** The chapter of S. V. Kislyakov, Banach spaces and classical harmonic analysis (Handbook of the Geometry of Banach Spaces, Vol. 1, 2001, 871–898), marked above as not seen, was searched in the author's preprint version (Erwin Schrödinger Institute, Vienna, Preprint ESI 711, June 1999, 23 pages, https://www.esi.ac.at/preprints/esi711.pdf). It does not mention the coefficient problem, majorants of Fourier coefficients or [N97]; U(𝕋) occurs only in Section 24, with the weak sequential completeness of its dual. The printed version was not seen.
