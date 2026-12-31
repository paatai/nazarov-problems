Curated by Paata Ivanisvili

# AUDIT: target cauchy-transform-zero-9 (problem N054, embeddings of planar flat surfaces: Theorems B1, B2, B3)

**What is claimed** (exact statements: Section 0 of the three texts; definitions in target `cauchy-transform-zero-8`). *Theorem B1:* every connected planar flat surface with a half-turn has an embedding into the sphere. (This is Theorem 3 of target -8, with another proof: Dirichlet's principle on the surface.) *Theorem B2:* for a connected surface are equivalent: all embeddings are equal up to Möbius maps; Stokes' formula holds for all functions with a finite Dirichlet integral; every holomorphic function with a finite Dirichlet integral is constant; for one embedding the image has full area and all these functions come from the Sobolev space of the sphere. Otherwise there are uncountably many embeddings that do not differ by Möbius maps. *Theorem B3:* for typical solutions in the sense of Baire, with the distance ‖ν−ν′‖, the support is the whole plane, the surface is connected and the embedding is unique up to Möbius maps; first for measures without atoms and with ν(ℂ) = 0, then (B3e) for all measures that solve the equation off their atoms, and for all solutions without atoms. *Theorem B3+:* for typical positive solutions without atoms, in the topology of part (M) of the sheet, the folded comb determines ν up to z ↦ az+b; so P = Q for compact supports, which the sheet had left open.

On the sheet: Theorem 2 (e), and the second part of (f).

## Verdicts

| claim | hostile audit | independent reconstruction | second round |
|---|---|---|---|
| Theorem B1 | VALID WITH FIXES (version 1; one essential gap: exceptional crossings, Lemma 0) | PROVED, level 1 | OK; three sentences on the use of (S) adapted |
| Theorem B2 | VALID (small texts) | PROVED, level 1 | OK; one remark was too strong (FIX 1) |
| Theorem B3 | VALID | PROVED, level 1 | – |
| Theorem B3+ | VALID | PROVED, level 1, for the space S(B) of the sheet; for S one point, (10.1), is left open by the reader (see below) | – |
| Theorem B3e | VALID WITH FIXES (two clauses, references) | PROVED, level 1 | – |

No fatal error was found. *Level 1:* the reader had only the statement file. The reader of B1 also reconstructed Theorem 5(a) of target -8, the one of B2 Theorem 5(c), (d). The reader of B3 had reconstructed Theorem 1 of target -8 (1a) and Theorems B, B′ and U on the combs (targets -5 and -7); he used these reports.

**The statement files of B1 and B2** (note added on 31 December 2026, 15:33 PT). `blind_statements_B1.md` and `blind_statements_B2.md` belong to version 1. They print (P) with the words "for almost every choice of finitely many points … and every l > 0". Read literally, no surface satisfies this: at a crossing φ_s x = ψ_t y one of the two segments ends if l = max(|s|,|t|) (hostile audit of B1, Issue 4). The published form is: for every n, for almost every l > 0 and almost every choice of the points (Definition 4 of target -8). There are three more differences: the flux part of (S3) had an older, stronger form; the sentence "no exceptional crossings" in (S2) and the condition in (P) that almost all orbits are injective in X were not there. The two reconstructions prove the published theorems as well.

* *B1.* The reader uses (P) only for the finite number of the crossings and for the graph of the open segments with |s|, |t| < 1 (simple crossings, genus 0). It is enough that (P) holds for one l > 1 and all n, because this graph is a part of the graph for l; and there is such an l, because for every n almost every l has the property. He uses (S3) only to exclude exceptional crossings (his Proposition 1.2) and folds (his Lemma 1.3). In the published definitions the first is a part of (S2), and the second follows from the injectivity in (P). His convention that (P) is meant for the actual points of intersection (Section 7, (c)) is a part of Definition 1.
* *B2.* The reader uses (P) only through the existence of an embedding, which is Theorem B1, and from (S) only the first sentence of (S2).

The statement file of B3 has the published form of (P). This comparison was made by the integrator from the two reports; it has no second reader.

**The open point (10.1) in the reconstruction of B3+.** For the space S of all positive solutions without atoms the proof of the reader needs that the solutions on finitely many arcs are dense in S, for the topology of part (M) of the sheet. He did not have the wording of (M) and left this open; for S(B) it is true by definition. The editor compared it with the sheet: by (B) there are, for every d < 1/4, a positive elementary solution ν′ without atoms and a motion Ψ of size d with ‖Ψ_*ν′−ν‖ < d; then S = Ψ^(−1) is a motion of size at most d/(1−d), and ‖S_*ν−ν′‖ < d, which is the closeness in (M). His Section 9 is on motions of this kind. So the point follows from (B). The hostile audit of B3 has the same argument (table on Section 4, row 4.3), and the reader of the sheet compared it, too (`check_sheet_2.md` in target -8).

**What has only one or two readers.** The two readings of B1 and the two of B2 were made by the same auditor each. Lemma 0 in B1 was written by the auditor and read line by line by the constructor (`review_B_of_Lemma0.md`); the blind reader found the same point by himself (his step 1). The corrections of B3 in `CHANGES.md` are texts of its auditor; the editor read them. The reader of B3 has other proofs (a cut-off in the plane with a stopping rule, and Section 8, in which a comb with its second copy is a flat surface in the sense of (S)); nobody else has read them. The editor read the texts for the statements and the structure, not line by line.

## What it means for the problem

* *Existence.* No surface is lost: every connected surface has an embedding. So for solutions without atoms every connected surface with at most one end and with a branch of finite variation occurs.
* *Uniqueness.* The criterion in B2 mentions only the surface, but it is not a simple geometric condition, and the embeddings are not described if there are several.
* *Positive measures.* B2 is a criterion for the surface of e^{iθ}ν in the allowed directions θ, for every support. The comb of Theorem 1 of the sheet is the surface for θ = 0, which is always excluded for positive measures (the level lines are closed). It is not proved that the comb and the surface have the same embeddings; so a criterion for combs with non-compact support is still not known. B3+ is proved for the combs themselves.
* *Typical solutions* with atoms are not covered: B3e is on measures that solve the equation off their atoms.

## Corrections

`CHANGES.md` lists the changes against the frozen versions. Older lists: `errata_B2.md`, `errata_S3.md` (the form of (S3)), `note_Lemma8.md` (a gap in 3.9 of target -8 and its repair), `earlier_versions/repairs_constructor_B1.txt`, `repairs_constructor_B2.txt`.

## Files

| file | md5 | what |
|---|---|---|
| constructor_B1.md, constructor_B2.md, constructor_B3.md | 7e19e7e95764f2917a79cf3cad1e3c2d, 183e1bb1727cc85fd66bd5f67d6e10b6, 4d65e0d1e7067323bd23ec9fbabdf301 | proofs, published texts |
| earlier_versions/constructor_B1_v1.md, earlier_versions/constructor_B1_v2.md, earlier_versions/constructor_B1_v3.md | bf22a0248d32602b04af8d4d9ed71967, ba4a142f7adde5d9cc76bd6db2ceefd3, 3f4e40f1c47a3901c3da8845dc575f60 | B1: version 1 (hostile audit), 2 (second part of the same report), 3 (last reading) |
| earlier_versions/constructor_B2_v1.md, earlier_versions/constructor_B2_v2.md, earlier_versions/constructor_B3_v1.md | b1cb3115fb81cbd70a5406cdacf1de0d, b1ee45843e6141bf758cd3cc88bae54a, dcb972e4962d9abfa254787a28d25101 | B2: version 1 (hostile audit), 2 (last reading); B3: as audited |
| audit_hostile_B1.md, audit_hostile_B2.md, audit_hostile_B3.md | 079b71da496cf85ec2fc99ec8042fab3, 9c16da362236a4f8fbfec1dad57c42f9, 6e8d12e8ed3933d287c0ae9f15b9c9a4 | hostile audits: from 11:48 PT; 12:16 to 12:34 PT (program in code_audit_B2/); 14:01 to 14:16 PT |
| delta_check_B1.md, delta_check_B2.md | 5fb1546708ccb0b72cd5bf66fcce7424, 5c4a4ff7b7e4f909dc0b5007ab510fa2 | last readings of B1 (version 3) and B2 (version 2), 14:01 to 14:16 PT |
| blind_statements_B1.md, blind_statements_B2.md, blind_statements_B3.md | cb1049f6b847e58be49f629d8ad891e8, ebe6188debc6120b50a584b0350f6477, 50626c9baa51b460c5dd6a513c8a3d0a | input of the readers of the reconstructions |
| blind_reconstruction_B1.md, blind_reconstruction_B2.md, blind_reconstruction_B3.md | 65b95c5aae8b6b4b7a29051f06ac87a3, 48c387ce13847049e91b18e71d876d1f, 27396ca65a886dadb9374358cc38985e | reconstructions; finished at 12:29 (B1), 12:32 (B2), 14:46 PT (B3) |
| errata_B2.md, errata_S3.md, note_Lemma8.md, review_B_of_Lemma0.md | 742367514dd2e7b92f511492dce8316f, 65246fcc9e91d3ea133242974b49f118, 0aefd5cd0f4f6964b7ef3f0c3e6df40d, a9725246dfd30732cf826273a67a8e38 | notes of the constructor |

Names in the reports: `n054_B1_audit_hostile.md` is `audit_hostile_B1.md` here, `n054_v2_delta_B1.md` is `delta_check_B1.md`, and so on.

## Literature

B1: the way from a minimum problem for the real part to a conformal map is due to Hilbert and Courant (planar Riemann surfaces); radial slit maps: Koebe, Grötzsch. Metric surfaces without charts: Rajala (Invent. Math. 207, 2017), and later work. B2: for plane domains the equivalence is due to Ahlfors and Beurling (1950), see also Ahlfors and Sario, Riemann Surfaces, Chapter IV, and Vodopyanov and Goldstein (1977) for the Sobolev form; for conformal welding of Jordan curves the alternative "one Möbius class or continuum many" is in Hu and Liu, arXiv:2612.41680 (25 December 2026, abstract read); for surfaces folded from one polygon a sufficient condition is in de Carvalho and Hall, Proc. London Math. Soc. 108 (2014), 541–574. B3: no similar statement was found. For Jordan curves typical objects behave in the opposite way (flexible curves are residual for uniform convergence); the topology here is much finer. Short searches, no proof of novelty.

## Vote and record

Three readers voted 3 to 0 for “partial” (`catalog/recheck/panel_N054_v4_A.md`, `_B.md`, `_C.md`; about 75:25, 70:30 and 60:40; first opinions: partial 65:35, partial 60:40, solved 60:40). They read the statements and the record of the checks, not the proofs. *Common reason:* the problem on the sheet includes measures with atoms, and at every atom Theorem 2(d) of the sheet (Theorem 5(a), (0.2), in target -8) keeps the equation itself. For the measures without atoms all three call the theorem a characterization, and for this class alone they would vote “solved”. *What they miss:* a condition on the surface and the sign alone (for positive measures: on the comb) that holds if and only if some embedding satisfies the equation at all atoms, or a proof that there is no such condition in a precise sense.

*Which copy they read.* A copy of the sheet without a label, built at 14:27 PT (tex md5 981a7a03e1ede2577b229b7f2ec0aaea; two of them name it), between 14:36 and 14:46 PT on 30 December 2026. An independent reader compared Theorem 2 in the same copy with the proofs (`check_sheet.md` in target -8: 2 errors, 12 inexact places, 8 optional remarks). His corrections of the first two kinds were entered after the votes, and so were the wishes of the three voters for the sheet. The same reader then read the changed places again (`check_sheet_2.md`: 1 error, 4 inexact places); his texts for them were entered word for word, and after that only the editor has read them in their places. Two of the voters had found one of the errors themselves ("exactly the surfaces with at most one end occur" on page 1). The statement on the atoms, on which the votes rest, was only made more exact: at every atom the equation itself remains, as before.

2026-12-30 15:27 PT. Published in commit 79be4b4e5. Entered: `problems.yaml` (N054; its target is `cauchy-transform-zero-8`), `catalog/openness/B_riesz.md` (P097-Q2), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`. N054 stays **partial**; the literature status stays STILL OPEN; no count changed.

**Added on 2026-12-30, 19:47 PT.** For surfaces for which the embedding is unique up to Möbius maps (the criterion of this folder) the condition at the atoms is known: there is a balanced one if and only if one point is the balance point of all ends, except of an end that lies at this point, and the limits in the equations exist after this point has been sent to ∞. In general no Borel condition on the surface and the branch decides whether there is a balanced embedding (Theorem 3 of the sheet N054; `targets/cauchy-transform-zero-10/AUDIT.md`, `targets/cauchy-transform-zero-11/AUDIT.md`). For a given measure the equations are a Borel condition; the proofs use infinitely many atoms, for surfaces and combs some of them limits of others. Missing is a condition for connected surfaces whose ends are all isolated, and for combs with isolated atoms; the first case is two ends. For the label of N054 see the end of `targets/cauchy-transform-zero-10/AUDIT.md`.

**Added on 2026-12-30, 22:55 PT.** The condition for surfaces with isolated ends and for combs with isolated atoms, which the note of 19:47 PT calls missing, is given now: Theorem 4 of the sheet. N054 is solved since 30 December 2026, 22:17 PT, as an open-ended question, for all finite measures, positive or complex; the label with its limits and all votes are at the end of `targets/cauchy-transform-zero-12/AUDIT.md`. The statements on the label above describe the state at their time.

**Added on 2026-12-31, 06:30 PT.** N054 is partial again, see the end of `targets/cauchy-transform-zero-12/AUDIT.md`. No theorem has changed.
