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

# Part 2: an exact symmetrization formula; a condition at a density maximum that fails (text D6 of constructor D)

## Verdict: Theorem A VERIFIED. Theorem C is a correct implication, but its hypothesis (M\*) fails for many pairs (s,d) by a computation with large margins (not a rigorous proof), so it is no reduction of N045 or N050 there
| Statement of D6 | Hostile audit (09:08–10:28 PT) | Blind reconstruction (09:09–09:28 PT) | Where |
|---|---|---|---|
| **Theorem A** (exact formula for K(x)·K(x−y)+K(y)·K(y−x)+K(x)·K(y), every real s > 0) | VALID; 400 random triples, error below 2·10⁻⁷ | PROVED, level 1; own numerical test | paper note `riesz-symmetrization-formula`, sheet N041 |
| Lemma B1 (moments at the density maximum) | VALID | PROVED, level 1 | – |
| Lemma B2 | VALID (not used) | not in the statements | – |
| **Theorem B** (dilation invariant reflectionless measures with the density maximum at the vertex are flat) | VALID (wording fixes F3, F4) | PROVED, level 1, other proof | **known in this project:** Theorem 1.6(a) of `paper/reflectionless-all-dimensions` (final). D6 has another proof |
| **Theorem C** ((M\*) implies N045, N050) | the implication is VALID WITH FIXES F1, F2, F5 | PROVED, level 1, with one quoted fact (`riesz-all-dimensions-5`, Theorem 17) | sheets N045, N050, as a condition that fails |
| **property (M\*)** | **FALSE** (computation of the auditor in floating point arithmetic, see below) for all integers s ≥ 30, d−s ≥ 30 and for all integers s ≥ 40, d−s ≥ 20, and for more pairs, also non-integer s (F7) | not asked | sheets N045, N050 |
| Theorem D (laws without light places, conditional on (L′)) | VALID, conditional | not asked (skipped by order of the coordinator) | not on the sheets |

**Property (M\*).** Let ν ≠ 0, ν(B(x,r)) ≤ Λr^s, and let the Gaussian density Θ(z,t) = t^{−s/2}∫e^{−|x−z|²/2t}dν(x) have its maximum over all z ∈ ℝ^d, t > 0 at (0,1). (M\*) says that the matrix 𝕀(ν) = ∬ x⊗K(x−y)e^{−|x|²/2}dν(x)dν(y) (suitably regularized) is not 0 unless ν is flat. For a reflectionless ν this matrix is 0, and by compactness a counterexample to N045 gives a reflectionless ν with such a maximum. So (M\*) would answer N045 and N050 for the pair (s,d).

**The counterexample (auditor, Section 5 of `audit_hostile_D6.md`).** (s,d) = (30,60): ν = ℋ³⁰ on the 15-fold product of E ⊂ ℝ⁴, where E is the union of Q×{0} and {0}×Q and Q = {a ≤ |x₁|, |x₂| ≤ b}, a e^{−a²/2} = b e^{−b²/2}. By symmetry 𝕀(ν) is a multiple of the identity. Its trace is negative for a = 0.3 and positive for a = 0.2, so it vanishes for some a in between, and the density maximum is at (0,1). Products with lines and larger d give all integers s ≥ 30, d−s ≥ 30. *Nature of the proof:* formulas, a branch and bound check of the maximum with explicit Lipschitz constants, and the sign of one integral of one variable, in floating point arithmetic without interval arithmetic; two programs of the auditor. *Integrator:* confirmed with own programs (`code_integrator/`): the trace has the sign − for a = 0.3 and 15 factors (and + for 14 factors), at two resolutions; the maximum is at (0,1) on a grid and in 400 local searches, with a negative definite second derivative. This is not a rigorous proof; the margins are much larger than the numerical errors.

**What this means.** The measure ν is not reflectionless; it is no counterexample to N045 or N050. It shows that the one matrix identity at the density maximum is not enough. A proof has to use more test fields. If (M\*) is required only for reflectionless measures, it is equivalent to the statement that a reflectionless measure with a density maximum is flat, so nothing is gained.

## Fixes of the audit
| Fix | Content | Carried out |
|---|---|---|
| F1, F2 | regularization of 𝕀(ν); test field in step (2) of Theorem C | the sheets say only "suitably regularized"; the complete text is in the audit, Sections 4-1 and 7 |
| F3, F4 | wording and one majorant in the proof of Theorem B | not needed: the published proof of Theorem 1.6(a) is another one |
| F5 | compactness, change of the base point in Theorem C | quoted from `riesz-comparable-balls` and from Preiss; complete text in the audit |
| F6 | measurability in Theorem D | Theorem D is not used |
| **F7** | status of (M\*): false | sheets N045, N050 and this file. **The words "a reduction of N045 and N050 to an inequality" in the title of D6 must not be used** |
| F8 | remarks after Theorem A | left out in the note |
Constructor's own additions (`constructor_D6_fixes.md`, F1 to F4): the picture behind Theorem A was found independently by constructor E (his log, 07:59 PT); the trace version of (M\*) is false.

## Integrator
Derived Theorem A, Lemma B1 and the implication C again; no error found. Found that Theorem B is contained in an earlier paper. The text of the note `riesz-symmetrization-formula` was written by the integrator; its Corollary 1.2 (two-sided bounds for 0 < s < 1, after Prat) uses the formula and has not been read by anybody else.

## Files of Part 2
`constructor_D6_audited.md` (md5 1c4d26bd4dc14a410f0e2a6d8ba868f1), `constructor_D6_fixes.md` (md5 265b8c081fdc37dd281e103e96be1646), `blind_statements_D6.md` (md5 ea6be57bfde54a27629e95e0aaf6f0fe), `blind_reconstruction_D6.md`, `audit_hostile_D6.md` (md5 e44c01f9edcf0a3236422a811deb95e1), programs `code_D6/`, `code_audit_D6/` (with `outputs.txt`), `code_blind_D6/`, `code_integrator/`.
