Curated by Paata Ivanisvili

# AUDIT: target `riesz-near-planes` (problems N041, N045, N050; 30 December 2026, PT)

**Subject.** Let 1 < s < d, s not an integer, m = ⌊s⌋, k = ⌈s⌉. A measure ν ≥ 0 is *reflectionless* if its s-Riesz transform is constant on ν in the weak sense of Jaye and Nazarov, and *nice* if ν(B(x,r)) ≤ Λr^s for all balls. A nonzero nice reflectionless measure exists if N045 fails for (s,d); nobody knows whether there is one for the open pairs. This target describes such measures near planes and at places where they are light.

**State of the labels: N041, N045, N050 stay PARTIAL. No new pair (s,d) or (n,d) is settled.** What stays open is said at the end of each part.

# Part 1: planes and light places (text L of constructor E)

## Verdict: VERIFIED (hostile audit VALID WITH FIXES, all six fixes carried out; blind reconstruction PROVED)
D(x,r) = r^{−s}ν(B(x,r)), A(x,r) = r∫_{|y−x|>r}|y−x|^{−s−1}dν(y). All constants depend only on s and d, not on Λ.

| Statement (text L, version 2) | Hostile audit (07:34–07:53 PT) | Blind reconstruction (07:35–09:46 PT) | Paper `reflectionless-near-planes` |
|---|---|---|---|
| Proposition 2.1: a measure on an n-plane, n ∈ {m,k}, has flat blow-ups of dimension m or k near every point | VALID | PROVED, level 1 | Theorem 1.5, Proposition 4.2 |
| Theorem K(a): ν is nowhere close to an m-plane | VALID | PROVED, level 1 | Theorem 1.1(a) |
| Theorem K(b): near a k-plane D(z,t) ≤ C_z t^κ on a set of positive measure | VALID with Fixes 1, 2, 3 | PROVED; level: see below | Theorem 1.1(b), Proposition 7.1 |
| Theorem L: if D < ε₀A at a place, the same decay holds near it | VALID | PROVED; level: see below | Theorem 1.2 |
| Corollary L1: if ∫₀¹D² dt/t = ∞ almost everywhere, then ν is doubling | VALID (the three inequalities) | PROVED, level 1, from Theorem L (doubling) | Corollary 1.3 |
| Corollary L2: the same for recurrent random measures | proof by the auditor (Fix 4) | not in the statements | Corollary 9.1 |
| auxiliary lemmas of text L | VALID (Lemmas 4.2, 4.3 with small fixes) | own proofs by other methods; Corollary 2.2, Lemmas 3.1, 4.2, 4.3 and Proposition 4.4 of text L at level 2 | Sections 3–8 |

**Levels, in the words of the blind reader.** His own proofs of K(b) and L "were written at 09:17–09:26 PT, after the level 2 request (09:05) and before the level 2 file existed (09:30); they use none of its statements. In the second reading (09:41, after the level 2 file had been read) I found and repaired two gaps in the earlier sections", namely the balls in one definition and the uniformity of the constants for measures on planes, which K(b) and L need. He marks K(b) and L with level 2 and leaves the decision open. Here they are recorded in this way: *own complete proofs, written before the file with the level 2 statements was opened, final form after it was read.*

**Two different proofs of K(b) and L.** Constructor: at most points almost all scales are flat (entropy of a chain of cubes); light cells are rare, because near a k-plane there are few cells and each light step costs the factor ϱ^{s+1}; martingale bounds. Blind reader: a total defect of the energy identity over all scales is finite, and a functional with small powers of the height, of the density and of the local mass decreases from block to block. The paper follows the constructor's proof, which has the hostile audit.

## The six fixes of the hostile audit, compared with version 2 and with the paper
| Fix | Content | Version 2 of the text | Paper |
|---|---|---|---|
| 1 (needed) | the number of steps that are not flat depends on the point; measurable majorant, constant p | Proposition 4.4(e) | proof of Proposition 7.1(e) |
| 2 (needed) | "exceptional" defined by a measurable event | Proposition 4.4(f) | (f) |
| 3 | the set G lies in B(z₀,Cr₀) | Theorem K(b) | Theorem 1.1(b) |
| 4 (needed for random measures) | tame measures; the laws of `riesz-all-dimensions-3`, Theorem 4, live on them | Section 0, Corollary L2, 6.1 | Definition 3.1, Section 9, Remark 10.1 |
| 5 | the vectors c_j are bounded, they need not tend to 0 | Lemma 4.2 | Lemma 6.2 |
| 6 | four small precisions | Lemmas 3.1, 4.3, Proposition 5.3, Theorem L | Lemmas 5.1, 6.3, Proposition 8.3, Theorem 1.2 |
The integrator compared version 2 with the audit line by line: all fixes are there; nothing else was changed in the proofs.

## What the paper adds to or changes in the audited text
1. *Exponent.* In K(b) and L the paper has t^{(k−s)/2}, as version 2 of the text. The blind reader proves (k−s)/4 by his own way; the statements given to him only ask for some exponent that depends on s and d. His Proposition E (level 2) gives every exponent below k−s.
2. *Theorem N* (energy at small distances; Part 4 of `riesz-all-dimensions-5`, both checks passed) is not in any other paper. The paper contains it with a complete proof (Theorem 2.1, Section 2), in the special case K = 1 of the constant in the proof, and in the form for reflectionless measures (Theorem 1.4).
3. *Theorem 1.5* (measures on planes) is stated for every reflectionless measure on an n-plane, without the condition that it is a limit of nice ones. The blind statements contain this form ("or simply: reflectionless in R^n"), and the blind reader proves it (remark after his Lemma 1). In the paper the reason is Remark 3.3, by the integrator: the energies of the rescaled measures are bounded, because one can iterate from the scale r up to the scale 1.
4. *Corollary 9.1* (random measures) contains the auditor's argument (Fix 4) with one addition by the integrator: the bound for the expected energy is derived from the two invariance properties directly, so the formulas (4.8), (4.9) of constructor C are not quoted.
5. *Remark 10.1*: the example against K(b) for measures without a density bound (layers of parallel m-planes) is from the list of the hostile auditor.
6. The blind reader's proofs are not in the paper. They are in `blind_reconstruction_L.md` in full.

**Integrator (third reader):** read the text, the audit and the blind report completely and derived every step again while writing the paper. No error found. Points 2, 3 and 4 above have not been read by anybody else; the paper audits should look at them first.

## What stays open
- *N041, N045:* the pairs with d ≥ 59, s > 14, d−s > 14 (a few of them are settled), as before. Part 1 restricts a possible counterexample: a nice reflectionless measure ν ≠ 0 with ∫₀¹D(z,t)² dt/t = ∞ almost everywhere is doubling with constants that depend on s and d only, D ≥ ε₀A at every point and scale, and it is nowhere close to an m-plane or a k-plane. The random reflectionless measures of N041 that are recurrent have these properties, too. Such measures are not excluded: doubling is weaker than the comparability of all balls of the same radius, for which the answer is known (`paper/riesz-comparable-balls`).
- Nothing is said about random measures that are not recurrent, and about points with ∫₀¹D² dt/t < ∞ except that light places lie above pieces of dimension larger than s.
- *N050:* Part 1 gives nothing for integers n. Its proofs use in three places that s is not an integer.
- All constants come from compactness and are not explicit.

## Files of Part 1
| File | Content |
|---|---|
| `constructor_L_v2.md` | version 2 of the text, with all fixes (md5 9879e22183cf9c48600a5c1e7f0d22d0): **use this one** |
| `constructor_L_audited.md` | version 1, the audited text (md5 ce9a20ff10ecabf30641d02185ed16f2) |
| `constructor_L_fixes.md` | the fixes, accepted by the constructor (md5 6a545261e239dcfadb3a101d039eb9e1) |
| `audit_hostile_L.md`, `code_audit_L/` | hostile audit (md5 149d877951997b041689695937656b51), one numerical test of two identities |
| `blind_statements_L.md`, `blind_level2_L.md` | statements for the blind reader (md5 916cf12e45bcc10119221b927322fede), level 2 file (md5 9c0ad209b7e99b3298bbe578b806ed7a) |
| `blind_reconstruction_L.md` | blind reconstruction (md5 57373a09d13bcdb93b8803206e3c1c95) |

Names in the texts: "constructor_E_L", "[L]" = text L; "constructor_E_N", "[N]" = `../riesz-all-dimensions-5/constructor_N.md` and `theorem_N.md`; "[EN]" = `../riesz-all-dimensions-5/audit_hostile_N.md`; "[C]" = `../riesz-all-dimensions-3/constructor_C.md`; "riesz-all-dimensions-4" is the exchange folder of constructor E.
