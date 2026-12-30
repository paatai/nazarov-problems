Curated by Paata Ivanisvili

Status: DRAFT, paper audit pending

# STATUS — paper/leja-planar-sets

- Title: *Lebesgue constants of Leja points in the plane: sets with corners and uniformly perfect sets*. Problem N162 (after V. Andrievskii, F. Nazarov, J. Approx. Theory 275 (2022), arXiv:2111.04607, Section 2).
- Version: draft 2 (after a first reading), 29 December 2026, 19:12 PT. 23 pages, 14 references.
- Target: `targets/leja-general-2` (`AUDIT.md`: verified; N162 stays partial until independent readers decide). Sheet N162, results (a) and (b).
- Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`; no undefined references, no overfull boxes. No git command that writes was run.

| File | md5 |
|---|---|
| `main.tex` | 34faaf8dda9f57f854094d9a16e6ccd1 |
| `main.pdf` | 8923fdf8f7d93af6f2d3d2da151766ba (changes with every build) |

## Statements, proofs and checks

| Paper | Target | Proof in the paper | Who has read this proof |
|---|---|---|---|
| Theorem 1 | Theorems 1, 3, 6 | constructor's proof, written once for curved sides and F ⊂ Γ (Sections 4–6); the far references (Section 3) are constructed in a new way | hostile auditor: the constructor's version. **Lemmas 3.3–3.5: written by the integrator, not in the audited texts** |
| Corollary 2 | Corollary 2 and examples of Theorems 3, 6 | from Theorem 1 | same |
| Proposition 6.3 (bound in the form of [AN, Theorem 1] for all regular K with F ⊂ Γ) | **not in the target** | by-product of the integrator: the proof of Theorem 1 with other parameters | only the first reader (see below); the sheet mentions it as not audited |
| Theorem 3 | Theorem 1′ | constructor's Section 7′, shortened with the new far references (Lemma 7.1 is new) | hostile auditor: the constructor's version |
| Remark 7.4 (Theorem 3 for F contained in a union of polygons and polygonal arcs) | **not in the target** | observation of the first reader | only the first reader and the integrator; not on the sheet |
| Theorem 4 (i)–(iii) | Theorem 4 | **blind reconstruction, Part I (exponent 4)** | **the hostile auditor has not read this proof**; he read the constructor's proof with the exponent 8. Re-derived line by line by the integrator |
| Theorem 4 (iv) | constructor, Section 9, Step 1 and Remark 1 | constructor's argument, with the bound of (i)–(iii) | hostile auditor (step (9.2)); not among the statements for the blind reader |
| Corollary 5 | Corollary 5 | from Theorem 4 | same as Theorem 4 |
| Section 9.1 (re-entrant corners) | constructor, 10.1, in a stronger form | constructor's idea (mean over the equilibrium measure), complete proof by the first reader | first reader and integrator |

Every statement of Theorems 1, 3, 4 (i)–(iii) and of the corollaries was proved twice, by the constructor and by the blind reader, with different proofs (Theorem 4 and Corollary 5 with the exponent 8 by the constructor and 4 by the blind reader). Theorem 1 (i) is the form of the target's Theorem 6 (linear in the distance to the nodes, for all z ∈ K). For Theorem 3 (i) the target has the weaker form of Theorem 1′ for z ∈ Γ; the form in the paper, for all z ∈ K, also inside the polygons, follows from the bound for H_n in the same way as in Theorem 1 and is written only here.

## Reading before the audit

A first reader (a helper of the integrator, who saw only the text of the paper) re-derived every estimate in Sections 2–8 and in Proposition 6.3. Result: no fatal error, no gap that breaks a proof; 8 points to be fixed and 23 cosmetic points. All 8 and, except for two, all cosmetic points are carried out in this version (not changed: the sentence in the Acknowledgments, which is prescribed, and point 1-D, because [AN] defines G with the distance 2δ, as we do). The changed places were read once more by the same reader ("Check of version 3" in the report); the few half sentences that were still missing are in the text, too. Report: `READING_0.md`. This reading is not one of the paper audits. **The auditors of the paper should write their own reports before they open it.**

## What is new in this text compared with the target
1. Lemma 3.3: near a corner v a part of the harmonic measure of y + hν is replaced: ω at v − ρe/2 instead of ω at v − ρe. This replaces the constructor's Lemmas 3–5, 7 and Section 8.4 (Hahn–Banach, minimum principle, limiting cone, perturbation of the cone) and the explicit conformal map in the auditor's second proof. Lemmas 3.4 and 3.5 are sums over dyadic scales as in the auditor's second proof.
2. The far measure is not discretized; the initial value ∫h_m dπ is estimated with the bound λ(D(x,s)) ≤ C(s/ρ)^{1/2} (Lemma 5.1).
3. The gap has the factor 4/5 in place of e^{−1/5}, so that the same inequality (Lemma 4.1) serves for nodes on the side and for nodes inside a polygon close to the side.
4. Proposition 6.3 (Section 6.5): Λ_n ≤ n[diam(K)/d · e^{nG(d)}]^C for every regular K with F ⊂ Γ and every d. New statement, not in the target. Also new: Remark 7.4.
5. One descent lemma (Lemma 2.3) for both parts of the paper, with the moved mass θ_j in place of the number of switches.

## Points that a paper auditor should attack
1. Lemma 3.1 (e) and Lemma 3.3: Harnack constants that do not depend on ρ(y); the lower bound for B(x) for all x ∈ Γ, near and far from v; the order κ, r_*, ρ_*, c_0, c_1.
2. Lemma 3.2 on Γ: the limit of circular means.
3. Lemma 4.2: order of the constants M, k_0, c_3; the range t ≥ 2c_0ρ, where the near references have positive cost.
4. Lemma 4.3 at end points (a = ∞) and for curved sides, (4.6).
5. Lemma 5.1: h_m ≤ H_m only at good points; the part of λ close to the nodes.
6. Proposition 6.2, Cases 2 and 3: base points and references in Γ∖F; the use of (5.3).
7. Proposition 6.3: is (1.2) used anywhere in Sections 5 and 6.1–6.3 except for the facts that its proof names?
8. Lemma 7.1: (7.3) in both cases; Lemma 7.2, Case 5, where both references move; Lemma 7.3, (7.5).
9. Lemma 8.3: the second moment; the strong Markov property; the classes M_k. Then T < ∞ and T ≤ C(l²(T+1)^{1/2} + l³).
10. Section 1.3: is every known result named? The theorem on smooth outer boundaries (`targets/leja-smooth-curves`) is on the sheet N162 and in the note added to `paper/leja-complex` (version 3.5), but its proof is in no paper; Section 1.3 says so.

## Sources
| Source | md5 |
|---|---|
| `targets/leja-general-2/constructor_A.md` | 68dcd414f313483fe4bb28aafc45578a |
| `targets/leja-general-2/audit_hostile_A.md` | 7616c76472c67f5f564e8b222a219c31 |
| `targets/leja-general-2/blind_reconstruction_A.md` | d8389e455380c002ce6e8310528c0463 |
| `targets/leja-general-2/blind_statements_A.md` | 11e45ccb3faabb8f7eacb646219ddc6e |

`constructor_A2.md` (unfinished) was not used.

## References
Checked on 29 December 2026: Andrievskii–Nazarov (full arXiv text; the quotation is exact), Totik 2023 (publisher's page with the abstract, Theorem 1 and excerpts), Taylor–Totik 2010 (abstract page), Pouchol (arXiv v2, abstract and Theorems 1.1, 1.2), Andrievskii 2017, Białas-Cież–Kosek–Stawiska 2018, Ounaïes 2017 (arXiv and Crossref data), Białas-Cież–Calvi 2012, Pommerenke 1979, Garnett–Marshall 2005 (Crossref data). Theorem III.9.2 and Corollary III.9.3 of Garnett–Marshall: the numbers and the content were confirmed from lecture notes and papers that quote them; the book was not opened. Carleson–Totik 2004, pp. 562–563: quoted as in Andrievskii–Nazarov; Section 2.2 contains a proof.
