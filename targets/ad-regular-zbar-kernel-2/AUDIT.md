Curated by Paata Ivanisvili

# AUDIT — target `ad-regular-zbar-kernel-2` (N053, fourth pass; 22 December 2026, PT)

**Dated note, 29 December 2026, 23:08 PT:** the question of problem N053 is answered; the answer is no: see `targets/ad-regular-zbar-4/AUDIT.md`. The results recorded here stay true.

Problem N053 (P094-Q1; B. Jaye, F. Nazarov, IMRN 2018, §1): is there a one-dimensional AD-regular measure μ in the plane with purely unrectifiable support for which the singular integral T_K with kernel K(z) = z̄/z² is bounded on L²(μ)?
Earlier passes (self-similar sets, Moran sets): `targets/ad-regular-zbar-kernel/AUDIT.md`, paper `paper/ad-regular-zbar-kernel/` (version 2, final).

## Verdict (22 December 2026, 03:36 PT): VERIFIED — N053 stays PARTIAL (stronger)

Notation: C_ν = (1/z)∗ν, u = K∗ν − λ (normalized at infinity). ν (AD-regular, unbounded support) is *reflectionless* if ∂̄(uC_ν) + ½∂(C_ν²) = 0 for some number λ. A *blow-up limit* of μ is a weak limit of s_i^{−1}μ(x_i + s_i·), x_i ∈ supp μ, s_i/diam → 0; the centres may move.

- **Theorem A.** The circles |z| = x^i, i ≥ 0, x = (3−√5)/2, with arc length form a compactly supported AD-regular measure with T_K bounded and p.v. K∗μ = 0 almost everywhere. General criterion for radii r_i ↓ 0 and masses m_i: ½m_ir_i² = Σ_{j>i}m_j(r_i²−2r_j²) for all i.
- **Theorem B.** If ν is reflectionless, then ∂̄(uC_ν²) + ⅓∂(C_ν³) = −(2π³/3)hν with a bounded function h; h = θ²e^{−4iα} on C¹ arcs (θ density, α angle of the tangent); for a 1-periodic ν in a horizontal strip with mass D per period, ∫h dν = D³ over a period.
- **Theorem C.** If T_K is bounded on L²(μ), μ AD-regular and not uniformly rectifiable, then some blow-up limit of μ is reflectionless with constant h, and its support is not contained in a line. There is no other hypothesis on μ.
- **Theorem D.** A reflectionless ν with constant h whose support is locally a C¹ arc off a closed discrete set is a constant multiple of length on a line.
- **Corollary E.** If all blow-up limits of an AD-regular μ are of the form in Theorem D and T_K is bounded on L²(μ), then μ is uniformly rectifiable. So T_K is unbounded on Huovinen's AD-regular purely unrectifiable set (Proc. Amer. Math. Soc. 129 (2001)).

## Checks

| Statement | Hostile audit A | Blind reconstruction A (level 1) |
|---|---|---|
| A | VALID (constant exact in ℚ(√5); numerics) | VALID, own proof |
| B (a), (b), (c) | VALID | VALID, own proof ((a) through Λ₂(u, C−a) and L³ means; (b) also for rectifiable supports) |
| C | VALID WITH FIXES (F1, F2: two constants) | VALID, other proof (mollified fields; h_Q is a covariance; bilateral weak geometric lemma) |
| D | VALID WITH FIXES (F3: one word, one sentence) | VALID, own proof (cones) |
| E, conditional statement | VALID | VALID |
| E, rows of N_k → ∞ perpendicular segments | VALID (Proposition R of the audit is more general) | VALID (Section 8 there) |
| E, Huovinen's set | VALID (Section 4.4; numerics `aud5_huovinen.py`) | VALID (Section 8 of its final version) |
| E, "General form" (all patterns of piecewise C¹ curves) | withdrawn (F4) | not in the blind statements |

**Description of Huovinen's set.** The first versions of the constructor's text and of the blind statements described Huovinen's set wrongly, as the rows of perpendicular segments. The blind reconstruction read that version of the statements (md5 `b208c6ef8d27370248403f9b9bc85c1d`), proved the claim for the rows, noticed the error when it looked up the paper after its proofs were written, and treats both constructions in its final version (03:26 PT). The description in `constructor_A.md` was corrected at 02:47 PT (two parallel copies in odd steps, cutting into m_n pieces with equal gaps in even steps); the hostile audit checked this form.
In addition the sheet contains a direct proof that does not use Theorem C: every doubling step changes the means of T_K1 by ∓iπ/2 + o(1). It is the constructor's Remark after Corollary E, written out with this record; the increments were also computed (−1.53i for the second doubling with m = 8, 64, 512; limit −1.571i).

**Additions made with the record** (last section of `constructor_A.md`):
- D+: Theorem D and Corollary E for supports that are, near every point off a closed discrete set, finite unions of C¹ arcs which may touch or cross. Short proof; its first step is also in the blind reconstruction (end of Section 4(b)). Read line by line by a second reader (the coordinator) on 22 December 2026, 19:48 PT: correct. The last sentence of Theorem B(b) covers rectifiable supports, so the tangent direction of every arc takes discrete values and each arc is a segment; the computation at a vertex in the proof of Theorem D is local and leaves two opposite segments. There is no blind reconstruction of D+, and the sheet says so.
- H: the direct proof for Huovinen's set.
- L: a reflectionless ν with support in a line is a constant multiple of length on this line. This is Lemma 6 of the blind reconstruction; its proof was read for the record: correct.

The auditor and the recorder are the same. The audit report was finished (03:22 PT) before any blind file was read. All proofs of the blind reconstruction were then read for the record (version of 03:18 PT completely, the changes of 03:26 PT separately); no error was found.

## Files (md5)

- `constructor_A.md`: audited version `2c344b9200e69bedc8f4c5529153802a` (02:48 PT; the version named in the order, `29e21d12b73678a072a67aa19a655b36`, was compared line by line, no claim changed). With the section "Errata after the audit": `cdf0f05844f390c49dba6694591eed77`; the audited text is unchanged.
- `audit_hostile_A.md`: `aa96a4eae3a2e734e035917fc692af23` (03:22 PT); code `code_audit_A/`.
- `blind_statements_A.md`: `374717b6f3651006380fa11ac4c18138` (corrected description of Huovinen's set); version read by the blind reconstruction `b208c6ef8d27370248403f9b9bc85c1d`.
- `blind_reconstruction_A.md`: `e8d87014510dd0e4b600b7610e279f55` (proofs 03:18 PT, version of 03:26 PT with Huovinen's set in the right form and a section on literature); now `e8c877419cfa1cef353c563c1b75ffc1` (03:54 PT; only the paragraph on the course of the work changed); code `code_blind_A/`.
- `code_A/`: numerical evidence of the constructor, not used in a proof.

## Fixes

F1 (n_1 so large that atoms are small compared with c_5 s_l), F2 (ρ > 4r_0 + 8A), F3 (open arcs; end points), F4 ("General form" replaced by Proposition R), F5 (credit to Jaye–Nazarov II, Proposition 3.1), F6 (proof for the family of perturbed circles). All are written out in the section "Errata after the audit" of `constructor_A.md`. On the sheet: wording with F3, F4, F5.

## Known, and new

- Known: the passage from bounded operators to reflectionless limits (Jaye–Nazarov, J. Eur. Math. Soc. 21 (2019), Proposition 3.1: if the only AD-regular reflectionless measures are multiples of length on lines, then boundedness implies uniform rectifiability); that K has other reflectionless measures (three concurrent lines at 60°, the "spike measures" of Jaye–Merchán); the permutation method (Melnikov, Verdera); ∂̄(C_ν²) = 2πC_νν for the Cauchy transform; the theorems of David and Semmes.
- New as far as we can tell: Theorems A–D and Corollary E. Searches of 21 and 22 December 2026: complete arXiv listings of November and December 2026 in five sections by title, abstract searches, the survey arXiv:2607.16457 (the kernel is not mentioned). No AD-regular example, no rectifiability theorem for K, no form of Theorem B(a).

## What stays open

1. The question. An example μ (more generally, every AD-regular μ with T_K bounded that is not uniformly rectifiable) has a blow-up limit ν which is reflectionless with constant h, with T_K bounded on L²(ν), whose support is not contained in a line and not piecewise C¹ (also in the sense of D+). Whether such a ν exists is not known. If there is none, the answer to N053 is no, and boundedness of T_K on an AD-regular measure is equivalent to uniform rectifiability.
2. Not excluded are exactly the AD-regular sets that have such a limit and are not covered by the earlier passes. Undecided are, for example, Cantor-type sets with boundedly many pieces per step whose pattern changes from piece to piece or is taken from an infinite family, and Moran sets with touching pieces without the uniform strong open set condition.
3. The other kernels of span{z̄/z², z/z̄², 1/z, 1/z̄} on aperiodic Moran sets.

## Recorded

Sheet N053 (head, previous results, new first part of "Our progress", "What remains open", five new references; 9 pages, 0 overfull, 0 undefined), `catalog/openness/B_riesz.md` (P094-Q1), index entry, log and progress entries. Literature status unchanged: STILL OPEN.
Sentence of an earlier paper that is out of date: `paper/ad-regular-zbar-kernel/main.tex`, Section "What remains open", item 1 (line 1238), calls Huovinen's set "the natural test case"; it is now settled for K (unbounded). Lines 196 and 202 (not covered by the theorems of that paper) stay correct. Not changed.
