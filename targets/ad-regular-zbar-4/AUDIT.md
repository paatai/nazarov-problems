Curated by Paata Ivanisvili

# Record of the checks: `targets/ad-regular-zbar-4` (N053: the answer is no)

Kernel K(z) = z̄/z², T_K the singular integral operator. All times are Pacific times, 29 December 2026.

**Object of the checks:** `constructor_Y.md`, version 3, md5 `8c2708ec56c2238512e74e7e1c41529c` (296 lines).

## 1. What was claimed

| Name | Claim |
|---|---|
| **Main theorem** | μ AD-regular of dimension 1 in ℂ and T_K bounded on L²(μ) ⇒ μ is uniformly rectifiable. With the known converse (David; David and Semmes) this is an equivalence |
| **Corollary K** (sheet), answer to N053: **no** | There is no AD-regular μ with purely unrectifiable support for which T_K is bounded on L²(μ). The same if only T_μ(1) is bounded off the support, which is the condition printed in the source |
| **Theorem Y** | If ν is AD-regular with unbounded support and has constant densities of all orders, then the function γ of these densities is not entire |
| **Theorem Z** (classification) | The AD-regular measures with unbounded support and constant densities of all orders are exactly the multiples of length on lines |

The Main theorem uses Theorems F and G of the sheet, which were checked on 22 December 2026 (`targets/ad-regular-zbar-kernel-3/AUDIT.md`). Theorem Y itself needs neither F nor G.

## 2. Verdicts

| Check | File, md5 | Theorem Y | Main theorem, Corollary K | Theorem Z |
|---|---|---|---|---|
| Hostile audit 1 | `audit_hostile_1.md` (`n053_Y_audit_hostile_1.md`), md5 `d7c0227227983a0fd3fffe3618268e22` (state of 22:45; the file had no closing line yet) | **VALID**, both endings; no fix required | **VALID**, given F and G; the auditor read their proofs again: no error | **VALID**, given G |
| Hostile audit 2 | `audit_hostile_2.md` (`n053_Y_audit_hostile_2.md`), md5 `5082d6eb4a72f66b9289e67aa3e51259`, final 22:16 | **VALID**, both endings; no fix required | **VALID**; F and G derived again | **VALID** |
| Blind reconstruction 1 | `blind_reconstruction_1.md` (`n053_Y_blind_reconstruction_1.md`), md5 `eacb9c64ed4a09323ff7b0418e267fb6`, final 22:54 | level 1: not proved; **level 2: PROVED**, complete | **PROVED**, given F | **PROVED**, given G |
| Blind reconstruction 2 | `blind_reconstruction_2.md` (`n053_Y_blind_reconstruction_2.md`), md5 `81ce3bc128753f9c7bfa9321ea7830f8`, final 23:04 | level 1: not proved; **level 2: PROVED**, complete | **PROVED**, given F | **PROVED**, given G |
| Third reader (integrator) | this file, Section 5 | no gap | no gap | no gap |

**So Theorem Y has passed two hostile audits and two blind reconstructions (level 2).** Level 1 means: definitions, older results and the theorem only. Level 2 means: in addition the statements L1 to L9 of the key steps, without proofs (`n053_Y_level2_for_reader_1.md`). The two auditors did not see each other's reports. The blind readers saw only these statements and the older results.

**What the first blind reconstruction does differently.** It confirms L1 to L9, with own proofs: (a) p is unbounded near every point of the support, by the analytic capacity 0 of purely unrectifiable sets (the source uses Radó's theorem); (b) a critical point with ends on both sides of ∂H exists, because the sets of the points of the path from which lines go to the inside and to the outside are closed and cover the path; (c) the contour is pushed down explicitly along descending lines, and the integers are found by counting crossings (the source uses a compact set Y and a cycle around it); (d) in the expansions at w_0 only exponents that are not integers occur, because Σ_i n_j^i = 0, so the special cases in Section 8(b) of the source do not arise; (e) averages over intervals of length 1 in place of [X, 2X]. Level 1 stopped at the possible cancellation between several critical points with the same critical value; this is the point that the half-plane settles.

## 3. Remarks of the auditors, and where they are carried out

No auditor asks for a fix in a proof. The recommended and editorial remarks:

| Remark | Content | Carried out |
|---|---|---|
| Audit 2, I1 (recommended) | The source assumes that T_μ(1) is bounded off the support, not that T_K is bounded on L²(μ). For AD-regular μ this is enough: compare the truncated integrals of 1 with area means of T_μ(1) and use the T(1) theorem | sheet: Corollary K with proof; paper: Corollary 1.2 with proof |
| Audit 2, I2 (cosmetic) | The constant of AD-regularity does not change in limits | paper: Lemma 2.3(a) |
| Audit 2, I3 (cosmetic) | In the area argument the m lines from a critical point must be numbered | paper: Lemma 8.1; the lines are numbered by their direction θ at the critical point |
| Audit 2, I4 (cosmetic) | The points z_i lie in the interior of D_i | paper: Lemma 4.5 (D_i is an open Jordan domain) |
| Audit 1, E1 (please enter) | The words of the source: the same point as I1; also "unrectifiable" in the source may mean "not rectifiable" | sheet: Corollary K; paper: Corollary 1.2 and the sentence after it |
| Audit 1, E2 (optional) | State the equivalence with uniform rectifiability | sheet: Main theorem; paper: Theorem 1.1 |
| Audit 1, E3 | Pure unrectifiability of the support should be proved directly, without Theorem G | paper: Lemma 3.1 |
| Audit 1, E4 | The series in Watson's lemma converges on [0, 2ε) | paper: Lemma 7.3 and Lemma 8.2 (a smaller interval is used; both are correct) |
| Audit 1, E5 | A more precise end of the proof that u is bounded | paper: Lemma 2.2 (a slightly different proof, for every point at once) |

`constructor_Y.md` itself is not changed; it stays the audited text.

## 4. Consistency tests by the auditors (evidence, not part of the proofs)

- Numerical test of the main formula (steepest descent with the integers n_j^i): audit 1 with multiple precision, including two critical points with the same critical value and a critical point of order 3; audit 2 with other programs, up to 160 digits. In all cases the integers, their signs and the leading terms agree. The sign of ⟨η, Σ n_j^i e_j^i⟩ was negative in all random configurations with a pass of positive height (142 in audit 1).
- Seven models (audit 2, Section 3): a line, several lines, a disc, one atom in an external field, atoms on lattices and rows, a formal pair on a Cantor set, signed measures. In each case the proof stops exactly at a step that uses a property which the model does not have.

## 5. Third reading (integrator)

I read `constructor_Y.md` completely and derived the steps again before I opened any of the four reports: Part I (support, Lemma 0, law for curves, Steps 1(a), 2(a1), 2(a2)), Part II, Sections 0 to 8 with the first ending. No gap. The starred passages (Brownian motion) were only read, not checked in detail; they are not used in the paper. Points that I looked at with special care:

1. *The order of the choices.* The constants ρ, a of Section 2 depend only on ν and φ; P̃ is chosen first, then the point z, then the ends e_1, e_2, and the half-plane last. The passes in 𝒵 are found afterwards; their ends lie in P̃, because their height is above max p on ∂P̃. So "ω(e) = 1 if and only if e ∈ H" is true for them.
2. *No circle.* Theorem Y uses only that blow-ups satisfy the laws with the same γ. This does not need F, G or I.
3. *Real coefficients.* The complex conjugate in the final equation comes from z̄ in dg. The argument needs that the n_j^i are real; they are integers.

While writing the paper I also checked the proofs of Theorems F and G line by line (Sections 9 and 10 of the paper). No gap. The changes against the older texts are listed in `paper/ad-regular-zbar-rigidity/STATUS.md` (D1 to D8). Two of them concern proofs of Theorems F and G: the end of the proof of G is now elementary and does not use Theorem D of the sheet, and the end of the proof of F uses the T(1) theorem and the theorem of Mattila, Melnikov and Verdera.

**Finding.** Theorems F and G were not proved in any paper of this collection, only in the target files. The new paper contains complete proofs.

## 6. Novelty and credit

Searches on 29 December 2026 (arXiv, web, works on the Huovinen kernels; also by audit 2) found no earlier theorem and no AD-regular example. New as far as we can tell: the Main theorem, Theorems Y and Z. To be credited, and credited on the sheet and in the paper: the question and the example without AD-regularity, and the method of reflectionless limit measures (Jaye, Nazarov); principal values for these kernels (Huovinen; Jaye, Merchán); the kernels k_t (Chousionis, Mateu, Prat, Tolsa; Chunaev; Chunaev, Mateu, Tolsa); the converse (David; David, Semmes); the curvature method (Melnikov; Mattila, Melnikov, Verdera).

## 7. What is not claimed

Nothing is claimed for the real part 4k_{−3/4} of K or for other k_t, for measures without the lower density bound (there the answer is different), for higher dimensions, or about explicit constants. [31 December 2026: for measures whose lower density is positive almost everywhere see Section 9.]

## 8. Paper audits

Two independent paper audits of version 0.9 of `paper/ad-regular-zbar-rigidity`, 29 December 2026: both ACCEPT WITH FIXES, no fatal and no major problem. Every statement was derived again by both readers, also Theorems F and G (Sections 9 and 10) with the changes D3 to D6. The only sentence that did not prove what it says was in the new end of the proof of Theorem G (between two parallel lines C and u are constant); both reports found it and gave a proof. Version 1.0 has all fixes: `paper/ad-regular-zbar-rigidity/STATUS.md`, `AUDIT_paper_1.md`, `AUDIT_paper_2.md`.

Written by the integrator, 29 December 2026, 22:42 PT.

## 9. Measures with positive lower density (added on 31 December 2026, 21:10 PT; a remark, not audited)

The sheet, the label and the paper (Section 11, item 3) named it as an open question whether a positive lower density at almost every point is enough, in place of the lower bound in the AD-regularity. A reader of the sheet remarked on 31 December 2026, 05:20 PT, that the answer should be yes, by a lemma in the literature (`catalog/recheck/strict_1231_1.md`, last section). The remark was overlooked; at 05:50 PT the label even got the sentence that the question is open. Now the sheet and the paper have the remark, and the label names it.

**Remark.** Let μ be a finite Borel measure with compact support in ℂ, let μ(B(z,r)) ≤ Cr for all z and r, let liminf_{r→0} μ(B(z,r))/r > 0 for μ-almost every z, and let T_K be bounded on L²(μ). Then μ is carried by countably many rectifiable curves. So supp μ is not purely unrectifiable, unless μ = 0.

*Proof.* F. Nazarov, X. Tolsa, A. Volberg, Publ. Mat. 58 (2014), 517–532 (arXiv:1212.5431v2), Main Lemma 2.1, after Pajot: let μ be a finite measure with compact support in ℝ^d and growth of degree n, whose lower n-dimensional density is positive μ-almost everywhere, and let the n-dimensional Riesz transform be bounded on L²(μ); then there are AD-regular measures μ_k with μ ≤ Σ_k μ_k such that the Riesz transform is bounded on every L²(μ_k). (The source calls the μ_k finite; but in its proof they contain length on a whole line, so they are only locally finite. This does not matter here.) With n = 1, d = 2 the proof works for T_K without change (table below). Every μ_k is AD-regular for all radii, with unbounded support; the Main theorem covers this case. So supp μ_k lies in an AD-regular curve, that is, in a countable union of rectifiable curves, and μ is carried by the union over k. If supp μ is purely unrectifiable, then each of these curves Γ meets it in a set of length 0, and μ(Γ) ≤ C′ℋ¹(Γ ∩ supp μ) = 0; so μ = 0. ∎ If μ is locally finite and its support is not compact, one applies this to the restrictions of μ to discs: at almost every point of a disc the restricted measure has the same lower density.

| Place in the proof of the lemma (Section 3 of the source) | What it uses of the kernel | For K(z) = z̄/z² = z̄³/\|z\|⁴ |
|---|---|---|
| Proposition 3.1 (boundedness for μ and for σ gives boundedness for μ+σ) | Theorems 9.1 and 10.1 of Nazarov, Treil and Volberg (Internat. Math. Res. Notices 1998, no. 9, 463–487) for Calderón–Zygmund operators; the authors say after the proof that it remains valid for more general Calderón–Zygmund operators | \|K(z)\| = 1/\|z\|, \|∇K(z)\| ≤ C/\|z\|², K(−z) = −K(z) |
| regularized operators | a continuous kernel K_ε with \|∇K_ε(z)\| ≤ C/\|z\|², which differs from the truncated one by at most C/ε, and only for \|z\| ≤ ε | K_ε(z) = z̄³/max(\|z\|,ε)⁴ |
| the measures μ_{p,s} = (μ on a compact set F_{p,s}) + (length on a line) + (length on countably many segments), and their AD-regularity | nothing | |
| boundedness, the part inside one ball | the operator is bounded on L² for length on lines and segments, uniformly | K(te^{iα}) = e^{−3iα}/t, a multiple of the kernel of the Hilbert transform |
| boundedness, the part between different balls | the bound for ∇K_ε; antisymmetry, for the duality | as above; for complex kernels with the bilinear pairing |

*Consequences.* (1) The answer to the question of the source is no also if “AD-regularity” is read as in its parenthesis (“liminf μ(B(z,r))/r ∈ (0,∞) μ-a.e. (essentially the AD-regularity of μ)”). (2) If μ has all properties of the remark except the one on the lower density, then its restriction to the set where the lower density is positive is carried by countably many rectifiable curves, because the restricted measure has the same lower density at almost every point of this set. So for the measure μ of the source (Theorem 1.1 there: purely unrectifiable support, T_μ1 bounded off the support; this implies that T_K is bounded on L²(μ)) the lower density must be 0 almost everywhere. This agrees with the construction: at the scales √(r_n r_{n+1}) the quotient μ(B(z,r))/r is comparable to √(r_{n+1}/r_n), which tends to 0 (`targets/ad-regular-zbar-kernel/NOTE.md`, Section 3). The condition on the lower density cannot be dropped.

*Checks.* The reader and, for this section, the integrator read the proof of the lemma with the kernel K, one after the other; no step was found that needs more than the table says. Not opened: the paper of Nazarov, Treil and Volberg of 1998. No hostile audit, no blind reconstruction. No theorem of the sheet and no label rests on the remark. Nothing changes for the real part of K and for the other k_t: for them the AD-regular case itself is open.
