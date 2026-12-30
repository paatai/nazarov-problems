Curated by Paata Ivanisvili

# AUDIT — target `leja-complex-5` (problem N162; 22 December 2026, PT)

**Subject.** N162 asks for polynomial growth of the Lebesgue constants Λ_n of Leja and τ-Leja sequences on uniformly perfect compact sets K ⊂ ℂ (after Andrievskii–Nazarov, J. Approx. Theory 275 (2022), arXiv:2111.04607 = [AN]). Before this target the best bound for the boundary of a square was Λ_n ≤ exp(C√n log n) (`targets/leja-complex-2`). Earlier targets: `leja-complex`, `leja-complex-2`, `leja-complex-3`, `leja-smooth-curves`.

## Verdict (22 December 2026, 10:56 PT): VERIFIED for all n ≥ 3 — N162 stays PARTIAL
Γ is the outer boundary of K, μ the equilibrium measure of K, D(a,r) the open disc. Hypotheses, with constants c_0 ∈ (0,1) and B ≥ 1, for all a ∈ Γ and 0 < r ≤ diam Γ: **(U)** there is z ∈ Γ with c_0r ≤ |z−a| ≤ r; **(D)** μ(D(a,2r)) ≤ Bμ(D(a,r)). The sequence is τ-Leja, 0 < τ ≤ 1, with x_j ∈ Γ for all j ≥ 0 (automatic for τ = 1 and j ≥ 1).
- **Theorem A.** For every κ ≥ 1 there is C = C(K,τ,κ) such that for all n ≥ 3, with E_n = exp(C(log n)^C): (1) |w_n(z)| ≥ ‖w_n‖_K/E_n for z ∈ K at distance ≥ n^{−κ} from the nodes; (2) |w_n'(x_k)| ≥ ‖w_n‖_K/E_n for k < n; (3) Λ_n ≤ E_n; (4) for 0 ≤ s < t ≤ n, z ∈ ℂ, r ≥ n^{−κ}: at most (t−s)μ(D(z,3r)) + C(log n)^C of the nodes x_s, …, x_{t−1} lie in D(z,r), and at least (t−s)μ(D(z,r)) − C(log n)^C of them lie in D(z,3r).
- **Corollary B.** (U) and (D) hold if Γ is a Jordan polygon; so Λ_n ≤ exp(C(log n)^C), n ≥ 3, for Leja sequences of the boundary of a square and of the closed square that start at a boundary point.

**What this does not give.** No polynomial growth for any new set. Nothing for K whose equilibrium measure is not doubling, for example the letter T. Starting points and nodes inside Γ are not covered (but see "Additions").

## Files
| File | md5 | Content |
|---|---|---|
| `constructor_A.md` | cbc6178ba6d0391b00933fc99bc76837 (audited); 52440833d151eb5c0a5154232dd70a56 (now) | Theorem A, Corollary B with proof. Since the audit only the last section, "Errata after the audit", was added |
| `audit_hostile_A.md` | 86a8d4635c401212c5228bc0730e070d | hostile audit (final version, 10:44 PT). First version, 10:37 PT: 931017839a98ab466dc7b871b3bacc8d; its Section 9 lists the changes |
| `blind_statements_A.md` | 5200b134581061c3194ded44f1ce4edd | statements given to the blind reader (with n ≥ 2) |
| `blind_reconstruction_A.md` | 8f1184347c2ad219b904adcf7c668b16 | own complete proof, level 1, and the correction for n = 2 |
| `blind_hints_A.md` | 1a02df4189ae0d75f15ad700d28194a9 | hints for level 2; not used |

`code_A/`, `code_audit_A/`, `code_blind_A/`: numerical checks (evidence only; no proof depends on them).

## Checks
- **Hostile audit A** (10:09–10:44 PT): every step of the proof VALID. Theorem A and Corollary B: VALID WITH FIXES. The first version said VALID without a mathematical fix; the auditor had overlooked that the statement is false for n = 2.
- **Blind reconstruction A** (level 1; opened: the statements, the sheet N162, `paper/leja-plane`; 10:08–10:32 PT): VALID for all n ≥ 3, complete own proof; found the correction for n = 2.
- **The two proofs.** Common: the deficit h_m = log‖w_m‖_K + m·g − log|w_m| and its maximum H away from the nodes; the distribution of the nodes with an error O(H); reference points distributed by the harmonic measure of small discs about all later nodes; the bound O(log² n) for the sum of the squares of the costs, from the decrease of a Robin constant; an inequality H ≤ H/2 + (log n)^C(H+1)^{1/2} + C. Different: for the nodes far from the base point the constructor adds the far part of Γ to the reference set, at a price of H times an escape probability; the blind reader shows that the costs of a whole dyadic block of nodes, seen from any point away from the nodes, have a sum of at most 6H, by comparison with the neighbouring block of later nodes. The second way is shorter and is on the sheet.
- **Third reading** (recorder, between 10:44 and 10:55 PT, before the text for the sheet was final; the recorder is also the hostile auditor): Sections 2–8 of the blind reconstruction step by step; no error.

## Fixes
| Fix | Where | Applied |
|---|---|---|
| E0 (n ≥ 3; for n = 2, C(log 2)^C ≤ 1.004 for every C ≥ 1) | Theorem A, Corollary B, Section 6 | errata, sheet |
| E1–E4 (a constant, a reference, a radius, wording) | Sections 4, 7, 12 | errata; the sheet does not use these passages |

## By-products (in both reports or easy to see from them)
- The bound has the form exp(C_1(log n)^{C_2}), where C_2 depends only on c_0 and B. With two constants it holds for n = 2 as well.
- The first half of the proof does not use (D). It gives a second proof of Λ_n ≤ exp(C√n log n) for all K with a Hölder continuous Green function.

## Additions of the auditor: NOT verified by a second reader, not on the sheet
Proofs in `audit_hostile_A.md`, Section 5.
- **A1.** x_0 ∈ K may be arbitrary. So for τ = 1 the theorem would hold for all Leja sequences of K.
- **A2.** (U) and (D) hold if Γ is a finite union of pairwise disjoint quasicircles and polygonal Jordan arcs. This would include all bent segments [e^{iβ},0] ∪ [0,1], 0 < β ≤ π, and the von Koch snowflake.
- **A3.** A criterion for (D) at the vertices of a tree of segments. Only the remark on the letter T is on the sheet: near the junction the stem lies between two sectors of angle π/2, so the density of μ there is comparable to the distance from the junction, while on the bar it is bounded below.

## Known and new
- *Known.* Λ_n^{1/n} → 1: Taylor–Totik 2010 (τ = 1, piecewise C² outer boundary, in particular polygons), Andrievskii 2017 and Białas-Cież–Kosek–Stawiska 2018, Theorem 3.9 (finite unions of quasiconformal arcs), Totik 2023 (all K of positive capacity). None of these gives a rate. The change of reference points is from [AN], a random choice between them is in Pouchol, arXiv:2607.01836, Section 3.1.
- *A point settled by the recorder.* An automatic summary of a web search, reported by the blind reader, attributed a bound exp(C(log n)^α) for polygons to the paper of 2010. The dissertation of R. Taylor on the same subject (*Lagrange interpolation on Leja points*, University of South Florida, 2008, adviser V. Totik; full text) has only "subexponential" (Theorem 5.2.3, outer boundary a finite union of C¹ arcs). The full text of the papers of 2010 and 2023 was not accessible; all quotations of them that we saw say "subexponential".
- *New as far as we can tell:* Theorem A and Corollary B (searches of the auditor and of the blind reader on 22 December 2026: arXiv, Crossref, OpenCitations, a local collection of recent preprints, web).

## What stays open
Polynomial growth of Λ_n for general uniformly perfect K, already for the boundary of a square; a bound exp(C log^C n) for uniformly perfect K whose equilibrium measure is not doubling; τ-Leja sequences (τ < 1) with nodes inside Γ.

## Record
Sheet N162: new result (d) with proof. The older results (d)–(g) are now (e)–(h); (a)–(c) keep their letters. Texts written before 10:56 PT, among them `audit_hostile_A.md`, use the old letters. Also changed: head line, "Previous results" (two references), "Still open", "Audit records". Literature status PARTIALLY SOLVED and progress partial are unchanged. Openness file `catalog/openness/E2_approx_fourier.md` (P129-Q1), index entry N162.
Earlier papers, not changed: `paper/leja-plane/main.tex`, line 159 (open question (a) names the boundary of a square; still correct, since it asks for polynomial growth) and line 161 (open question (c), a bound exp(C log^C n) under (H): now answered if μ is doubling and the nodes lie on Γ); `paper/leja-complex/main.tex`, note added in version 3.5, item (2) (exp(C√n log n) is no longer the best bound for polygons).

**Added on 30 December 2026, 10:09 PT.** The general question for uniformly perfect K has the answer no (`targets/leja-general-2/constructor_A2_up.md`, Theorem 12). Record: `targets/leja-general-2/AUDIT_U.md`. For connected K it is open.
