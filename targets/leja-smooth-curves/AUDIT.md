Curated by Paata Ivanisvili

# AUDIT — target `leja-smooth-curves` (problem N162; December 2026, PT)

**Subject.** Andrievskii and Nazarov (J. Approx. Theory 275 (2022), arXiv:2111.04607, Section 2) prove polynomial bounds for the Lebesgue constants Λ_n of Leja and τ-Leja sequences on uniformly perfect subsets of the real line and say that it is unclear how to generalize the technique to the complex setting. This target continues `targets/leja-complex` (circles), `targets/leja-complex-2` (discs for all τ, an explicit rate for general sets); parallel to it: `targets/leja-complex-3` (most of the Lagrange polynomials for general sets).

## Verdict (22 December 2026, 01:47 PT): VERIFIED — N162 stays PARTIAL
**Theorem 1.** Let K ⊂ ℂ be compact, and let its outer boundary Γ (the boundary of the unbounded component of ℂ∖K) be a finite union of pairwise disjoint C^∞ Jordan curves and C^∞ Jordan arcs. Let 0 < τ ≤ 1 and let (x_j) be a τ-Leja sequence of K with x_j ∈ Γ for j ≥ 1 (automatic for τ = 1) and any x_0 ∈ K. Then, with C = C(K,τ), for all n ≥ 1: ‖w_n‖_K ≤ Cn^C(cap K)^n, |w_n′(x_k)| ≥ C⁻¹n^{−C}(cap K)^n for k < n, and Λ_n ≤ Cn^C. **Theorem 1′.** max_{m≤n} log(‖w_m‖_K/(cap K)^m) ≤ C(K) log(e/τ) log(en).

## Files
| File | md5 | Content |
|---|---|---|
| `constructor_A.md` | 5e98f399862919f2932992b6e505db8c (audited); 672eefbedc28ee9f6e930332e97e9a07 (now) | theorem with proof. Since the audit only Section 14, "Errata after the audit", was added |
| `audit_hostile_A.md` | f5d57800275837b4c09b9893be73a871 | hostile audit, fixes F1–F4, accepted wording |
| `blind_statements_A.md`, `blind_hints_A.md` | 975df0f94b85a46e953cb77400ca98c1, fc8f53ce004798a231ceb7afc4147efc | statements for level 1 (both readers); statements of the intermediate lemmas (reader B only) |
| `blind_reconstruction_A.md` | eaf173e4d5df39382f62bab2b3ad20dc | reader A, level 1: complete own proof |
| `blind_reconstruction_B.md` | c9df8cb94cc1a144c515c28962886417 | reader B, level 2: complete proofs of all lemmas |

`code_A/`, `code_audit_A/`, `code_blind_A/`, `code_blind_B/`: numerical checks (evidence only).

## Checks
- **Hostile audit A** (21–22 December, finished 00:11 PT): VALID with fixes. One sentence of the proof of Lemma 3 was wrong (the density of a measure on an arc is not bounded near the end points) and was repaired in two lines; the other fixes are references and wording. Numerics on eight sets up to n = 8192: ellipse, segment and circle, arcs, several components, starting points inside.
- **Blind reconstruction, reader A** (level 1: from the statements only, with the source paper of Andrievskii and Nazarov; 22 December, 00:12–01:31 PT, version 4): all items VALID, complete own proof for all K and τ. Versions 1–3 had weaker bounds for general curves and the theorem for Γ on a line or a circle; the general proof was found without hints. It has the same three ideas as the constructor's proof (smooth statistics of the nodes are bounded by the excess; a Key Lemma on the curve with random references of mean zero; an energy argument at a fixed scale), with other details: a Lipschitz bound from the values at the nodes and concavity between the nodes, and a node x_0 inside Γ is treated by ΣL_{k,n} = 1.
- **Blind reconstruction, reader B** (level 2: statements of the intermediate lemmas without proofs; 22 December, 01:17–01:43 PT): all lemmas, Proposition 13 and Theorem 1 VALID, every proof written out; the constants in items 2 and 3 depend on τ through e^{Cℓ(ℓ+log n)}, ℓ = log(e/τ). Remarks: λ + 1 can be replaced by λ in Lemmas 6 and 7; Corollary 14 needs one application of Lemma 7 and no chain of points (used on the sheet).
- **Third reading** (the auditor, as recorder; 22 December, 01:30–01:42 PT): I read both reconstructions completely and found no error.

## Fixes of the audit
F1 (proof of Lemma 3), F2 (literature), F3 (the disc is settled for all τ), F4 (Lipschitz constant O(λ + 1 + L/r) in the proposed sheet text): listed in `constructor_A.md`, Section 14, and applied on the sheet.

## Known and new
- *Known.* Λ_n^{1/n} → 1 for all nonpolar K and all τ (Totik 2023; Taylor–Totik 2010 for τ = 1 and piecewise smooth outer boundary). Polynomial bounds for Leja sequences: subsets of the real line (Andrievskii–Nazarov 2022; Pouchol 2026); the disc for τ = 1 and a start on the circle (Calvi–Phung 2011; Chkifa 2013; Ounaïes 2017). Images of Leja points of the disc under exterior conformal maps (Irigoyen 2017 and others) are not Leja points of K.
- *From the literature in the proof.* The change of reference points and Elementary Inequality 1 (Andrievskii–Nazarov).
- *New as far as we can tell:* the theorem; the balanced references together with the control of the smooth part of the kernel by the excess itself; the energy argument that closes the estimate.

## What stays open
Polynomial growth of Λ_n for general uniformly perfect K ⊂ ℂ, already for outer boundaries with corners or cusps; τ-Leja sequences with points inside the outer boundary, except for discs.

**Added on 30 December 2026, 10:09 PT.** The general question for uniformly perfect K has the answer no (`targets/leja-general-2/constructor_A2_up.md`, Theorem 12). Record: `targets/leja-general-2/AUDIT_U.md`. For connected K it is open.
