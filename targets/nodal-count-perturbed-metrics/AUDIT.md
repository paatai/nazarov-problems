Curated by Paata Ivanisvili

# AUDIT — target `nodal-count-perturbed-metrics` (N092, reading (ii) for metrics; 22 December 2026, PT)

## Verdict (22 December 2026, 05:13 PT): VERIFIED — Theorems 1, 2, 3 and 5
Both checks cover Theorems 1, 2, 3, 5. Theorem 4 (the technical criterion of the constructor) and Corollaries 6, 7 (short consequences) were checked by the hostile audit; the blind reconstruction has a criterion of its own.

Recorded on the sheet N092 at 05:13 PT: **disproved for individual eigenfunctions (reading (ii))**. The recorder was the hostile auditor A, so there was no separate third reader; for the record I read the complete blind reconstruction after my own verdict was final, checked its main steps again (averaging with the formula for ∫f dμ, Proposition 1, Lemma 2, Corollary 3, Lemma 5, the count in 7.3, Sections 8 and 9) and ran its two programs. I found no error.

**Result.** For every δ ∈ (0,1) there are an even polynomial f on ℝ³, a number ε₀ > 0 and an open set 𝒲 of smooth metrics on S² (open even in the C³⁷-topology) that contains g_ε = e^{2εf}g₀ for 0 < ε < ε₀, g₀ the round metric. Call an eigenvalue λ > 0 δ-poor if each of its real eigenfunctions has at most δλ nodal domains, and let 𝔭_δ(g;X) be the proportion of the δ-poor ones among the eigenvalues ≤ X. Then liminf 𝔭_δ(g_ε;X) ≥ 1 − δ for almost every ε ∈ (0,ε₀); the same holds for e^{2tf}g for every g ∈ 𝒲 and almost every small t; and limsup 𝔭_δ(g;X) ≥ 1 − δ for all g in a dense G_δ subset of 𝒲. So, for δ < a/2, N(φ_j) = (a + o(1))λ_j (area 4π) fails along every subsequence of density one for generic metrics in 𝒲, and the round metric has no neighbourhood in which it holds for generic metrics. Secondary: for f = d₁x₁² + d₂x₂² + d₃x₃² + sx₁⁴, d₁ < d₂ < d₃, small s ≠ 0, a positive portion of the eigenvalues is δ-poor for almost every small ε (Theorem 3); most eigenfunctions of g_ε live each on one pair T, −T of invariant tori (Theorem 5).

## Files
| File | md5 | Content |
|---|---|---|
| `constructor_A.md` | 047dcf55f565c494e24f02ceaf5fcb28 | statements and proofs; as audited (md5 cb55cab0305840545ac8634b094e274d, 04:15 PT), with the section "Errata after the audit" added at 05:13 PT |
| `SKETCH.md` | 2e4374dd121541cb58e174f609d048d2 | first sketch |
| `MAIN_READY.txt` | 8495fb77424d05493ad097936ba4764f | note of the constructor (the theorem number of Hitrik–Sjöstrand in it is wrong, see E1) |
| `blind_statements_A.md` | 8874dcb0e9b0b6bec55b9613664c3ae7 | statements for the blind reconstruction (level 1) |
| `blind_hints_A.md` | 59409f45d995a1136c1f75f0d64503f0 | hints of level 2, not opened by the blind reconstruction |
| `audit_hostile_A.md` | 8d9954f3bcba79ccb166ad579eb0c533 | hostile audit A; programs, outputs and the accepted text in `code_audit_A/` |
| `blind_reconstruction_A.md` | 801964876d0ee796274cfabb928de1a3 | blind reconstruction A; code in `code_blind_A/` |

## Hostile audit A (04:17–04:53 PT)
- Theorems 1–5, Corollaries 6, 7, Remarks 1, 2: VALID; every step derived again, no gap, no argument changed. All quoted theorems compared with their sources, also in the smooth case.
- Text: four fixes, F1–F4 below. None concerns a proof.
- Numerics with an independent program (metric without any symmetry, all eigenfunctions in a window): the mean of D(φ)/(λ Area/4π) is 0.0167 for √λ ≈ 40 and 0.0092 for √λ ≈ 64 (random spherical harmonics: 0.060). Most eigenvalues come in close pairs. A few eigenfunctions mix two pairs of tori, so Theorem 5 is a statement on most eigenfunctions, not on all.

## Blind reconstruction A (level 1; 05:05 PT)
- Theorems 1, 2 (a), 2 (b), 3 and 5: VALID, with complete own proofs from the statements alone. The hints were not opened, and the project's paper on potentials was not used.
- Own route, with a criterion of its own (Theorem A, the same bounds ν − 2κ₁ and 1 − 3κ₁ up to small constants). Differences from `constructor_A.md`: another polynomial for Theorem 1 (close to a saw-tooth function of the longitude, ratio of the two amplitudes ≥ 3); explicit formulas near the separatrix for Theorem 3; the mean of f over a torus from the ε-derivative of the normal form; tori labelled by the frequency of the averaged system, so that one index set serves all metrics e^{2tf}g; quasimodes with errors O(h²⁰) from the calculus of Lagrangian distributions, with a change of t of size O(h) treated as a subprincipal term; the nodal domains that avoid the good set are counted by the Faber–Krahn inequality; part (b) by the upper semicontinuity of the number of nodal domains.
- One step is stronger than in `constructor_A.md`: for almost every t all quasi-eigenvalues of high energy in the family are separated (by cλ^{−5}), not only most of them. The passage to eigenfunctions still gives most eigenfunctions, because of the part of the phase space without tori.
- Programs: checks of the formulas for Theorem 3 and of the polynomial; no eigenfunctions were computed. Its search of the literature was short; the novelty verdict is that of the hostile audit.
- An intermediate version of 04:57 PT had the table of verdicts before Sections 8, 9 were written. The version recorded here is complete (05:05 PT).
- *Reservation of the reader* (in his Section 10; added to this record on 22 December 2026, 21:29 PT). His step 6.1 quotes three facts (F1)–(F3) on Lagrangian distributions from Colin de Verdière (1977) and from Guillemin and Sternberg. That they hold uniformly for his family of tori is not stated in these sources; his reason is that every step uses finitely many derivatives. The other two proofs do not need this point: in `constructor_A.md` (Fact F) and in the paper (Proposition 5.1, with a complete proof) one operator is attached to one symplectic embedding, and all tori of a family lie in the image of this embedding.

## Fixes
| Fix | Where applied |
|---|---|
| F1 number of the quoted theorem of Hitrik–Sjöstrand: 2.4 (Propositions 2.1–2.3) | errata E1 |
| F2 credit: the counting argument is due to Asch and Knauf (1999); asymptotic multiplicity: Shnirelman (1975); quasimodes: Lazutkin (1993), Thomas–Wassell (1995) | errata E2–E4; sheet (Previous results, Proof in brief, Credit, references) |
| F3 ellipsoids: unrefereed manuscript of Z. He (1 December 2026) on Conjecture 42 of Eswarathasan–Kolokolnikov | sheet (Previous results) |
| F4 "explicit" | errata E5; sheet |

## Known and new
- Known: averaging (Weinstein, Guillemin, Colin de Verdière); KAM theorem for one torus (Moser, Salamon); quasimodes on tori (Lazutkin, Colin de Verdière, Popov); positive mass of eigenfunctions on almost every torus for almost every parameter (Gomes–Hassell 2022, Gomes 2023; idea of the parameter: Hassell 2010); the counting argument and the analogue of Theorem 5 for periodic Schrödinger operators at high energies (Asch–Knauf 1999); two waves with different amplitudes (Kurlberg–Wigman 2018).
- New as far as we can tell (searches of 22 December 2026): Theorems 1–4, Corollaries 6, 7; Theorem 5 for metrics on surfaces.

## Open
- Generic metrics outside 𝒲 (does the law fail for generic metrics in a full neighbourhood of g₀?), and all metrics of some open set.
- "At least some portion of them" (slides of 2020): for the metrics g_ε this portion is at most δ; whether it is positive is not decided.
- Lower bounds: limsup N(φ_j) = ∞ for generic metrics (Sodin 2016, Question 8).
- Reading (i) (random combinations): not affected; see the sheet.

## Statements elsewhere that are now outdated
- `paper/nodal-count-small-potentials/main.tex`, line 119 (item "Metrics": "We prove nothing about metrics", in the list of open points) and Remark 9.5 (line 688: "We do not know whether the results have an analogue for metrics close to the round one", and the sentence on resonances). Not changed at the time of recording (the paper is final). Changed at 05:52 PT: version 1.1 of that paper has dated notes at these places and in the abstract (`REVISIONS.md` there).

## Paper (22 December 2026, 06:05 PT)
`paper/nodal-count-near-round-metrics` (*Eigenfunctions with few nodal domains for generic metrics close to the round sphere*, 25 pages): draft 1 at the time of this entry; final since 22 December 2026, 07:00 PT, and the sheet names it. It proves Theorems 1–5 and Corollaries 6, 7 of `constructor_A.md` in full, mostly by the route of the blind reconstruction (map in its `STATUS.md`).
While it was written, two sentences of the sheet N092 and of `constructor_A.md`, Section 10, were found to be imprecise: the great circles need not meet the level set in four points for *almost all* x, but for all x outside a set of small area. The sheet was corrected at 05:53 PT (`problem.tex` md5 c8dc7ddba080720a74dea01d245b4605); no theorem and no proof is concerned.
