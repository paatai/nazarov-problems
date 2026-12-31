Curated by Paata Ivanisvili

# AUDIT: target `riesz-near-planes` (problems N041, N045, N050, N052 in Parts 4, 6 and 7, N051 in Part 6; 30 December 2026, PT)

**Subject.** Let 1 < s < d, s not an integer, m = ⌊s⌋, k = ⌈s⌉. A measure ν ≥ 0 is *reflectionless* if its s-Riesz transform is constant on ν in the weak sense of Jaye and Nazarov, and *nice* if ν(B(x,r)) ≤ Λr^s for all balls. A nonzero nice reflectionless measure exists if N045 fails for (s,d); nobody knows whether there is one for the open pairs. This target describes such measures near planes and at places where they are light. (In Parts 4 to 8 the number s may be an integer. Part 8 is about all measures with a bounded transform, not only about reflectionless ones.)

**State of the labels: N041, N045, N050, N051, N052 stay PARTIAL. No new pair (s,d) or (n,d) is settled.** What stays open is said at the end of each part.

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
| 5 | the vectors c_j are bounded, they need not tend to 0 | Lemma 4.2 | Lemma 6.2 (the last sentence of the fix, on the vectors a_j, was missing in the draft; it is in the final version) |
| 6 | four small precisions | Lemmas 3.1, 4.3, Proposition 5.3, Theorem L | Lemmas 5.1, 6.3, Proposition 8.3, Theorem 1.2 |
The integrator compared version 2 with the audit line by line: all fixes are there; nothing else was changed in the proofs.

## What the paper adds to or changes in the audited text
1. *Exponent.* In K(b) and L the paper has t^{(k−s)/2}, as version 2 of the text. The blind reader proves (k−s)/4 by his own way; the statements given to him only ask for some exponent that depends on s and d. His Proposition E (level 2) gives every exponent below k−s.
2. *Theorem N* (energy at small distances; Part 4 of `riesz-all-dimensions-5`, both checks passed) is not in any other paper. The paper contains it with a complete proof (Theorem 2.1, Section 2), in the special case K = 1 of the constant in the proof, and in the form for reflectionless measures (Theorem 1.4).
3. *Theorem 1.5* (measures on planes) is stated for every reflectionless measure on an n-plane, without the condition that it is a limit of nice ones. The blind statements contain this form ("or simply: reflectionless in R^n"), and the blind reader proves it (remark after his Lemma 1). In the paper the reason is Remark 3.3, by the integrator: the energies of the rescaled measures are bounded, because one can iterate from the scale r up to the scale 1.
4. *Corollary 9.1* (random measures) contains the auditor's argument (Fix 4) with one addition by the integrator: the bound for the expected energy is derived from the two invariance properties directly, so the formulas (4.8), (4.9) of constructor C are not quoted.
5. *Remark 10.1*: the example against K(b) for measures without a density bound (layers of parallel m-planes) is from the list of the hostile auditor.
6. The blind reader's proofs are not in the paper. They are in `blind_reconstruction_L.md` in full.

**Integrator (third reader):** read the text, the audit and the blind report completely and derived every step again while writing the paper. No error found. Points 2, 3 and 4 above were then read by both paper auditors (30 December 2026), who found them correct. The paper is final (version 1.0, two paper audits, ACCEPT WITH FIXES, all fixes applied).

## What stays open
- *N041, N045:* the pairs with d ≥ 59, s > 14, d−s > 14 (a few of them are settled), as before. Part 1 restricts a possible counterexample: a nice reflectionless measure ν ≠ 0 with ∫₀¹D(z,t)² dt/t = ∞ almost everywhere is doubling with constants that depend on s and d only, D ≥ ε₀A at every point and scale, and it is nowhere close to an m-plane or a k-plane. This can happen only for these pairs: the s-Riesz transform is always bounded on L²(ν), and for the other pairs this implies, by `paper/square-function-riesz-all-odd-kernels`, Theorem 1.8(a), that the integral is finite almost everywhere (found by both paper auditors; Section 1.2 of the paper). If s ≤ 3, or s ≥ d−3, or d ≤ 11, the decay in Theorems K(b) and L is known at almost every point (`paper/reflectionless-cubic-identity`, Theorem 5). The random reflectionless measures of N041 that are recurrent have these properties, too. Such measures are not excluded: doubling is weaker than the comparability of all balls of the same radius, for which the answer is known (`paper/riesz-comparable-balls`).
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

## Verdict: Theorem A VERIFIED (true, but known in another notation, see the table). Theorem C is a correct implication, but its hypothesis (M\*) fails for many pairs (s,d) by a computation with large margins (not a rigorous proof; since then proved in a larger range, see Part 6), so it is no reduction of N045 or N050 there
| Statement of D6 | Hostile audit (09:08–10:36 PT) | Blind reconstruction (09:09–09:28 PT) | Where |
|---|---|---|---|
| **Theorem A** (exact formula for K(x)·K(x−y)+K(y)·K(y−x)+K(x)·K(y), every real s > 0) | VALID; 400 random triples, error below 2·10⁻⁷ | PROVED, level 1; own numerical test | paper note `riesz-symmetrization-formula` (final, version 1.1), sheet N041. **Known in another notation** (found by paper audit 2): Davydychev and Tausk, Phys. Rev. D 53 (1996), arXiv:hep-ph/9504431, (42), and Tarasov, Phys. Rev. D 54 (1996), arXiv:hep-th/9606018, (32) (numbers of the arXiv versions), for two-loop vacuum Feynman integrals in the dimensions 3−s and 1−s with the sides of the triangle as masses. Only the connection with the Riesz kernels is ours, as far as two searches show; what `audit_hostile_D6.md` says on the novelty of Theorem A is superseded |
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
Constructor's own additions (`constructor_D6_fixes.md`, F1 to F4): the picture behind Theorem A was found independently by constructor E (his log, 07:59 PT); the trace version of (M\*) is false (now Part 7).

## Integrator
Derived Theorem A, Lemma B1 and the implication C again; no error found. Found that Theorem B is contained in an earlier paper. The text of the note `riesz-symmetrization-formula` was written by the integrator; its Corollaries 1.2 (two-sided bounds for 0 < s < 1, after Prat) and 1.3 were derived again by both paper auditors (VALID).

(Added on 30 December 2026: version 2 of this text, with all these fixes and with Theorem C for reflectionless measures only, is `constructor_D6_v2.md`; see Part 5.)

## Files of Part 2
`constructor_D6_audited.md` (md5 1c4d26bd4dc14a410f0e2a6d8ba868f1), `constructor_D6_fixes.md` (md5 265b8c081fdc37dd281e103e96be1646), `blind_statements_D6.md` (md5 ea6be57bfde54a27629e95e0aaf6f0fe), `blind_reconstruction_D6.md`, `audit_hostile_D6.md` (md5 9bc3e3ee810508efe32da46c151fba04, final version), programs `code_D6/`, `code_audit_D6/` (with `outputs.txt`), `code_blind_D6/`, `code_integrator/`.

*Version of the hostile audit.* Until 31 December 2026 this folder had its state of 10:28 PT (md5 e44c01f9edcf0a3236422a811deb95e1); the final version is of 10:36 PT. All verdicts are the same. New are a direct simulation of the decisive sign, the outputs for non-integer s, and Section 5-10: no counterexample to (M\*) was found for d = 1 and 0 < θ < 1 (numerical minimization), for rotation invariant ν with s ≤ d−1 (there the trace is positive), to first order for s → d (formal), and in all tested families with s ≤ 18. So (M\*) fails in high dimension and is consistent in low dimension, as far as tested.

## Addendum (30 December 2026, 10:55 PT): singular densities fail, too
Constructor D (working text D7, Section 3; not audited) replaced the Gaussian density Θ by its averages A_δ(z,t) = δ∫₀¹v^{δ−1}Θ(z,vt)dv, whose profile behaves like |x|^{2δ−s} at the centre, and the test field x·e^{−|x|²/2} by x∫₁^∞c^{(s−2δ−1)/2}e^{−c|x|²/2}dc. For 0.8 ≤ δ < 1 this repairs the sign near planes, but products are counterexamples in high dimension: (s,d) = (200,400) with the auditor's product, and (30,90) with the 15-fold product of three coordinate planes in ℝ⁶ (program `code_D7/faces.py`). *Integrator:* repeated with an own program (`code_integrator/adelta_check.py`, output `outputs_adelta.txt`): (30,90), δ = 0.9. For a = 0.3 and a = 0.4 the maximum of A_δ over all points and scales is at the centre (260 local searches each); the trace of the matrix, relative to its positive and negative parts, is +0.95 for a = 0.3 and −0.035 for a = 0.4, at two resolutions. So it vanishes in between. Floating point arithmetic, not a rigorous proof. The measures are not reflectionless; this is no evidence against N045 or N050.

# Part 3: all points near a k-plane (text K* of constructor E)

## Verdict: VERIFIED (hostile audit VALID WITH FIXES, all five fixes cosmetic and carried out; blind reconstruction PROVED at level 1, by another proof)
Notation of Part 1; 1 < s < d, s not an integer, k = ⌈s⌉, α = k+1−s ∈ (1,2). *State* = normalized limit of measures ν^{z,r}; 𝒵 = the compact set of all limits of states of nice reflectionless measures; V = potential of a measure on ℝ^k, with the linear term for which ∇V = 0 on the measure in the weak sense.

| Statement (text K*, version 2) | Hostile audit (09:43–09:59 PT) | Blind reconstruction (09:49–10:47 PT) |
|---|---|---|
| **Theorem K\***: for every ω > 0 there is w > 0: if ν is nice, reflectionless and w-close to a k-plane at (z₀,r₀), then it is ω-close to a k-plane at (x,r) for all x ∈ supp ν ∩ B(z₀,r₀/2) and all r ≤ r₀/2 | VALID WITH FIXES (only through Theorem 2) | PROVED, level 1 |
| **Theorem 2** (Liouville): a measure λ ≠ 0 on ℝ^k with (λ,0) ∈ 𝒵 that is close to Lebesgue measure at all scales ≥ 2 about all points of its support is a multiple of Lebesgue measure | VALID WITH FIXES 1, 2 | PROVED, level 1 |
| **Corollary K1**: D(x,r) ≤ C(r/r₀)^{k−s−η}(D+A)(z₀,r₀) for all these x, r | VALID | PROVED, level 1 |
| **Lemma (pairs)**: V changes only across failing balls | VALID (the form (3.3) in the text) | PROVED, level 1, in the form of his Lemma 3.6; see the remark |
| Corollary K2: a random reflectionless measure with ∫₀^∞θ(0,r)² dr/r < ∞ is not close to an m-plane or a k-plane in B(0,R) for all large R | VALID | not in the statements |
| Lemmas 1.1, 1.3, 2.1, 2.2, 2.3, 4.1 | VALID (2.2 and 4.1 with Fixes 2 and 1) | not in the statements; he needs only his own lemmas |

**Remark on the Lemma (pairs), by the blind reader.** In the form given to him ("there are disjoint balls B(c_i,ρ_i), ρ_i ≤ 2, such that |V(x)−V(z)| is at most the sum of the oscillations of V on the balls B(c_i,5ρ_i) that meet [x,z]") the lemma is trivial: it holds for every function, with balls of radius 2. The version with content is his Lemma 3.6, and it is the one that the proof uses: the B(c_i,ρ_i) are the *failing balls*, that is, c_i ∈ supp λ and ρ_i ≤ 2 is the largest scale at which λ is not flat about c_i; every point outside the balls B(c_i,5ρ_i) belongs to supp λ, all scales are flat there, and V has the derivative 0; and the oscillation of V on B(c_i,5ρ_i) is at most Cρ_i^{1−s}m_{ρ_i}(c_i). V is the potential with the right linear term; with another linear term the statement is false, already for Lebesgue measure. The text K* proves this version as well, (3.2) and (3.3).

**Two different proofs of Theorem 2.** *Constructor:* the energy with the exponent α has the starting value 0 at small scales, because the typical dimension is k (maximum argument for ∫λ(B(z,r))²dλ); each failing ball costs a fixed amount of energy; the pairs of points are moved to random points of a measure with bounded densities; the energy at a large scale T is at most CT^{1−α} times the number of failing balls. *Blind reader:* the frequency function N(r) = r∫φD dλ/∫φH dλ, averaged over the centres with a weight φ, is almost non-decreasing, because the error term is antisymmetric; its limit at r = 0 is at least α by a blow-up and Theorem K(a); so the total defect of homogeneity over all scales is at most C∬|φ(x)−φ(z)||V(x)−V(z)||x−z|^{−k−α}dλdλ, and a count of the failing balls with the weights φ(c_i)θ_i³ρ_i^k shows that there are none. By-product of his proof: every measure λ on ℝ^k with (λ,0) ∈ 𝒵 has a density in L³_loc.
His proof that points of the support do not leave the plane is also different: at a light point Theorem N shows that the mass of small balls decreases faster than every power that can occur.

## The paper
`paper/reflectionless-near-planes-2` ("Reflectionless measures near planes II: a Liouville theorem", version 1.0, final, 16 pages; two paper audits, both ACCEPT WITH FIXES without a fatal or major point, all fixes applied). It contains the proof of the blind reader; both paper auditors derived it again completely (before, it had no hostile audit). It was chosen, because this proof needs only four facts from the first paper and gives a result on densities. The proof of the constructor, which has the hostile audit, is in `constructor_K_v2.md`.
| Statement | Number in the paper |
|---|---|
| Theorem K\*, Corollary K1 | Theorem 1.1, Corollary 1.2 |
| Theorem 2 (Liouville) | Theorem 1.3 |
| by-product of the blind proof: densities in L³_loc | Theorem 1.4, Proposition 5.2 |
| Corollary K2 | Corollary 1.5, in a stronger form: for all random measures of Section 9 of the first paper, without the hypothesis on the integral, and with a bound for the probability (proof by paper audit 2, checked by the integrator; paper audit 1 has read the weaker form) |
| Lemma (pairs), version with content | Lemma 6.1(a), (b), (c) |
The quantitative form of Theorem 1.4 (in the final version with the weight (1+|x|)^{−3s−3}) was written by the integrator; both paper auditors found it correct. Two steps of the blind proof that the integrator had shortened were incomplete in the draft: the change to other k-planes in the proof of Theorem 1.1, and the exponent β = 1 in Lemma 5.1. Both are complete in the final version.

## The fixes of the hostile audit
| Fix | Content | Version 2 of the text |
|---|---|---|
| 1 | T ≥ 60 in place of T ≥ 10 | Section 4 |
| 2 | remainder C(ρ^{2g+1/2}+ρ⁴) in the energy estimate | Lemma 2.2 |
| 3 | no bounds for the constants that are uniform as s tends to an integer (the text says "not bounded"; this is not proved, paper audit 1) | Section 0 |
| 4 | Theorem N is applied to measures on ℝ^k ⊂ ℝ^d; only tangential components matter | Lemma 2.1 |
| 5 (optional) | shorter end of the proof, without Helly's theorem | Lemma 2.2 |
Credits asked for by the auditor: the energy at the exponent α plays the role of the Pohozaev identity for the fractional Laplacian (Ros-Oton and Serra); energies of this type are known for the obstacle problem for the fractional Laplacian (Caffarelli, Salsa and Silvestre). The integrator compared version 2 with version 1: only these five places and the header were changed.

**Integrator (third reader):** derived all steps of Sections 1 to 5 of the text K* again, and read the blind reader's proof line by line with all powers. No error found in either.

## What stays open
- Points of the support near which ν is not close to a plane at any scale. Nothing is known about the size of the set of these points. If ∫₀¹D² dt/t = ∞ almost everywhere, then all points are of this kind, by Part 1.
- Random measures that are not recurrent: only Corollary K2, in the stronger form of the paper (Corollary 1.5). They are not excluded.
- The last part of Section 6.1 of the text K* (C^{1,γ} surfaces with a Hölder continuous density near k-planes) is a sketch, as the text says. It is not claimed.
- No new pair (s,d) for N041 and N045. Nothing for integers s (N050): α > 1 and the distance of s from the integers are used in many places, and the constants are not uniform.

## Files of Part 3
| File | Content |
|---|---|
| `constructor_K_v2.md` | version 2 with all fixes (md5 74cf972ea6e8743c723eb223777aca4f): **use this one** |
| `constructor_K_audited.md` | version 1, the audited text (md5 f46966753aa2de1f1540f34464afe2de) |
| `audit_hostile_K.md`, `code_audit_K/` | hostile audit (md5 9cbba442d3b647b8bfbc1f0b8ac81ccf), numerical test of identity (5.3) |
| `blind_statements_K.md` | statements for the blind reader (md5 8d52fe8d05abfdd0861dec0cd6f269ce) |
| `blind_reconstruction_K.md`, `code_blind_K/` | blind reconstruction, final version of 10:47 PT (md5 c05794bf148225ca67749339786b340e), numerical tests of the identities and of the averaged frequency |
| `code_K/` | tests of the identities (5.3) and (2.7) by the constructor |

Names in the texts: "EK", "constructor_E_K" = text K*; "[L]" = text L (Part 1); "[N]" = `../riesz-all-dimensions-5/constructor_N.md`; "[C]" = `../riesz-all-dimensions-3/constructor_C.md`; "constructor_E_M.md" = text X, see Part 7.

# Part 4: planes are isolated among reflectionless measures with a density maximum, uniformly for exponents near an integer (text Z of constructor E)

## Verdict: VERIFIED (hostile audit VALID with one small fix, a missing reference, carried out; blind reconstruction PROVED at level 1, by another proof)
Let 1 < s < d be real, d ≥ 3, and let ν be a reflectionless measure for the s-Riesz transform with ν(B(x,r)) ≤ Λr^s for all balls. Its Gaussian density is Θ(z,t) = t^{−s/2}∫e^{−|x−z|²/2t}dν(x). *Density maximum at (0,1)*: Θ(z,t) ≤ Θ(0,1) for all z ∈ ℝ^d and t > 0, Θ(0,1) > 0. Then μ = Θ(0,1)^{−1}e^{−|x|²/2}ν is a probability measure with mean 0, and its covariance matrix C satisfies 0 ≤ C ≤ 1, tr C = s. For an integer k let κ_k(ν) = min_W ∫dist(x,W)²dμ, W over the affine k-planes. *(Z\*)_{s,d}*: every such ν with a density maximum at (0,1) is c·ℋ^s on an s-dimensional linear subspace (for s not an integer: there is none).

| Statement (text Z) | Hostile audit (11:42–12:15 PT) | Blind reconstruction (11:42–12:26 PT) |
|---|---|---|
| **Theorem Z1.** Let 2 ≤ k ≤ d−1. There is ω = ω(k,d) > 0: if \|s−k\| ≤ ω, ν has a density maximum at (0,1) and κ_k(ν) ≤ ω, then s = k and ν = c·ℋ^k on a k-dimensional linear subspace | VALID (fix Z-1) | PROVED, level 1 |
| **Corollary Z2.** (a) If (Z\*)_{k,d} holds for an integer k, 2 ≤ k ≤ d−1, there is ε > 0 such that for 0 < \|s−k\| < ε the only reflectionless measure with growth s in ℝ^d is 0; so N045 holds for these s. (b) The set of all s ∈ (1,d) with (Z\*)_{s,d} is open. (c) A measure as above with s close to k that is not flat has κ_k(ν) ≥ ω | VALID | PROVED, level 1 ((a), (b)) |
| Lemma E (the equation holds for test fields with Gaussian decay) | proved in the audit (fix Z-1) | not in the statements; he uses his own class of test fields |

**Two different proofs of Theorem Z1.** Both are indirect: s_j → k, κ_k(ν_j) → 0. *Constructor:* let T be the scale up to which ν is close to the plane. The heights over the best plane decrease by the power 4/5 of the scale from T down to 1, so they are at most CT^{−4/5} at the scale 1. The equation is tested with the field x_tan e^{−|x|²/2}. After an exact splitting two terms remain, the loss of density at larger scales and the heights at larger scales. *Both have the same sign*, and their sum is at least c/T. All other terms are quadratic and at most CT^{−6/5}. *Blind reader:* one number, the defect, contains the loss of density and the heights at all scales ≥ 1. The normal part of the equation (Liouville theorem for (−Δ)^{1/2}) shows that the heights at bounded scales are o(defect); the tangential part is a sum of non-negative terms up to o(defect). So the defect is 0.
The density maximum is used for the signs, for C ≤ 1 and for the bound of the density from above at all places. For a measure near a plane without a density maximum nothing is claimed.

## The fixes of the hostile audit
| Fix | Content | Carried out |
|---|---|---|
| **Z-1** (needed) | (5.1) quotes a step of text D6 that is no longer in its version 2 | Lemma E with the auditor's proof in `constructor_Z_v2.md`, Section 5 |
| Z-2, Z-3 (cosmetic) | names; the cut-off in Lemma 2.2, (2) | Section 0, Lemma 2.2 |

## What it means for the problems
- **No new pair (s,d) of N041, N045 or N050 is settled.** (Z\*)_{k,d} is known for k = d−1 (sheet N052, Theorem 1′), where Corollary Z2(a) gives another proof of Theorem V there. For 2 ≤ k ≤ d−2 it is not known, also not for the pairs for which N045 and N050 are solved. For s slightly larger than k the conclusion of Corollary Z2(a) is known without the hypothesis for the pairs (k,d) of Theorem IV on the sheet N052 (for example for d ≤ 11); for s slightly smaller than k, 2 ≤ k ≤ d−2, it is not.
- *N045:* the problem for all non-integer s near an integer k follows from one statement for the integer k: every reflectionless measure with growth k and a density maximum is flat. Conversely, if reflectionless measures ν_j ≠ 0 exist for s_j → k, s_j ≠ k, then there is one for k with a density maximum that is not flat.
- *N050:* (Z\*)_{n,d} is enough for the pair (n,d) (`constructor_D6_v2.md`, Theorem C(b); the hostile audit has read this version; the blind reconstruction of D6 proved the version with (M\*) in place of (Z\*), by the same steps). By Theorem Z1 a counterexample to (Z\*)_{n,d} has its density maximum at a place that is far from every n-plane.
- *N052:* the hypothesis "every reflectionless measure with growth k is flat" is Tolsa's Question 4.10 for measures with polynomial growth, but without his assumption that the Riesz transform is bounded on L²(μ). The hostile auditor recommends this sheet for the theorem, because the statement is about reflectionless measures. It says for s near k what Theorems IV and V there say in other ranges: planes do not deform into measures for s ≠ k.
- *N041:* nothing follows (its constants have to be uniform over all measures).
- *Compared with Parts 1 and 3:* there closeness to a ⌈s⌉-plane at any place is enough, but s is not an integer and the constants are not uniform as s tends to an integer. Here integers are allowed and ω does not depend on s, but the place has to be a density maximum.

*Novelty (search of the auditor, 30 December 2026):* no result was found that needs closeness to a plane at one scale only. Known: flatness if the measure is flat outside of a compact set, or has finite orthogonal energy, with a lower mass bound at large scales (Chen, Liu and Liu, arXiv:2609.32179); for AD-regular measures Theorem B on the sheet N052. The decay of heights by the energy of the normal components is a known mechanism (preprint DOI 10.83295/x64v-efgw).

**Integrator (third reader):** read the text and the blind proof completely; derived Lemma E, (1.1), (5.3) to (5.6) and the lower bounds in Section 8 of the text again, and (2.3), (2.7), (2.8) and the end of the blind proof. No error found.

# Part 5: no pair of radial weights that is fixed in advance works in all dimensions (text D7 of constructor D); text D6, version 2

## Verdict: Theorem N and Lemma 6.1 of D7 VERIFIED (hostile audit VALID WITH FIXES, all carried out; blind reconstruction PROVED at level 1). The other sections of D7 are numerical and were not checked
After the failure of (M\*) (Part 2) constructor D looked for a better pair: a density D(z,t) = ∫r(l)Θ(z,te^l)dl with a weight r ≥ 0, and a test field X_{W,t}(x) = x∫W(l)(te^l)^{−(s+1)/2}e^{−|x|²/(2te^l)}dl with a weight W ≥ 0. For a reflectionless measure I(ν;X) = ½∬K(x−y)·(X(x)−X(y))dν dν = 0 (after centring). So I(ν;X_{W,t}) > 0 for all measures that are not flat and have a maximum of D at (0,t) would prove (Z\*). The case of Part 2 is r = W = unit mass at 0 (with the trace of the matrix).

| Statement (text D7) | Hostile audit | Blind reconstruction |
|---|---|---|
| **Theorem N** (not to be confused with Theorem N of `riesz-all-dimensions-5`). Let r, W ≥ 0 be bounded, integrable, not 0, continuous up to finitely many jumps, W(l) → 0 for l → ∞ and W(l) ≤ Ce^{δl} for l ≤ 0 with some δ > 1/2. There is s₀ = s₀(r,W) such that for all integers s ≥ s₀ and all d ≥ 3s there is a measure ν with growth s for which D attains its supremum, only at points (0,t\*), and I(ν;X_{W,t\*}) < 0 | VALID WITH FIXES N-1, N-2 | PROVED, level 1, with another measure |
| **Lemma 6.1** (Lemma P in the blind statements): for n−s > 1 and c ≥ n/(n−s−1) the function (∂_yU)² + c\|∇_zU\|² of the extended potential U of ν on ℝⁿ×(0,∞) is a subsolution of the extension equation | VALID; own numerical test | PROVED, level 1 |

**What Theorem N says and what it does not say.** One pair (r,W) that is chosen before the dimension cannot prove the inequality for all (s,d). It is a statement about a method. It says nothing about reflectionless measures, about pairs of weights that depend on s, about codimensions d−s < 2s, or about s < s₀; and s₀ is very large in both proofs. The measures consist of densities on three orthogonal s-planes.
**Lemma 6.1 decides nothing** (D7, 6.2): the supremum in the resulting maximum principle lies off the support of ν, where nothing is known.

## The fixes of the hostile audit
| Fix | Content | Carried out in `constructor_D7_v2.md` |
|---|---|---|
| **N-1, N-2** (small gaps) | maximum points z ≠ 0 outside the window of scales; the part of an integral with large τ | Section 5, (c) and (e) |
| N-3, N-4, N-5 (cosmetic) | size of an error; conditioning; the word "strict", range of (s,d) in the title | Section 5 |
| **D6-1** | status of (M\*) in text D6 | `constructor_D6_v2.md`, ledger; see also Parts 6 and 7 |
| D6-2 | compactness and Preiss' theorem with proofs; continuity of the profile in Remark 2 | `constructor_D6_v2.md`, after Theorem C (the proofs were inserted by the constructor from the audit of version 1) |
| Z-1 | (M\*) uses that the matrix 𝕀(ν) is 0 for reflectionless measures | reference to Lemma E in `constructor_D6_v2.md`, Section 5 |
Not used: the auditor's strengthening of Theorem N (the condition with δ > 1/2 can be dropped; his Section 4; read by nobody else).

**Text D6, version 2** (`constructor_D6_v2.md`) replaces the text of Part 2. New is the form of Theorem C: *(Z\*)_{s,d} (called property (Z) there) is equivalent to the non-existence of nonzero reflectionless measures with growth s, if s is not an integer; it implies N045 for (s,d), and for integers s = n it implies N050 for (n,d).* The auditor found this version VALID WITH FIXES. (M\*) is only an example of a stronger condition, and it is false for many pairs.

**Integrator:** read both proofs of Theorem N; derived the formula for the pairs in different planes, the inequality in (a) at the vertices, the blind reader's Lemma 4.1, and Lemma 6.1 again. No error found. The numerical sections of D7 were not repeated, except the computation in the addendum to Part 2.

## Files of Parts 4 and 5
| File | Content |
|---|---|
| `constructor_Z_v2.md` | text Z with all fixes (md5 6afabee5e28f8c1dd937a207f7071a40): **use this one** |
| `constructor_Z_audited.md` | the audited text (md5 3a2176cfeb44f4b5e8951b800dce9bf7) |
| `constructor_D7_v2.md` | text D7 with all fixes (md5 36be2ab77f6c0e38c577e2791b16015a): **use this one** |
| `constructor_D7_audited.md` | the audited text (md5 f04fc8effe7f9605a68de60688c19b88) |
| `constructor_D6_v2.md` | text D6, version 2, with all fixes (md5 9721a739bf70def986996d418f32c238; four pointers to Parts 6 and 7 were added): **use this one instead of `constructor_D6_audited.md`** |
| `constructor_D6_v2_audited.md` | the version that the second auditor has read (md5 e3da28be53fa7833fe71ba79a549a01c) |
| `audit_hostile_ZD7.md`, `code_audit_ZD7/` | hostile audit (md5 77e0b68ad929bf6161a01e5f5ee506ff), programs and outputs |
| `blind_statements_Z.md`, `blind_statements_D7.md` | statements for the blind reader (md5 bd0f1d5db8dcfaa99b342bed4534a419, 70e4d53ca7dc56c1501b17844e3b420f) |
| `blind_reconstruction_ZD7.md`, `code_blind_ZD7/` | blind reconstruction, final version of 12:26 PT (md5 a6bbbbcd6a078d1a40cad31c1e725b79), programs |
| `code_Z/`, `code_D7/` | programs of the constructors; those in `code_D7/` belong to the numerical sections (`dp3.c` has to be compiled first, see `count_c.py`) |

Names in the texts: "constructor_E_Z", "[Z]" = text Z; "[D6]" = text D6; "[D5]" = `../riesz-all-dimensions-5/constructor_D5.md`; "[C]" = `../riesz-all-dimensions-3/constructor_C.md`; "zero field" = reflectionless measure with growth; "constructor S1", "density-maximum-search" = the search for counterexamples to (M\*); "constructor_E_M.md" (trace version of (M\*)) = text X, see Part 7.

# Part 6: the condition (M\*) is false for large s and d−s; measures that contain a full plane (text S1 of constructor S1)

**Parts 6 and 7 in one sentence, for the reader of the sheets N045 and N050:** the natural maximum principle "at the point and the scale where the Gaussian density of a measure is largest, its Riesz field points outwards on the average" is false for s near every integer from 2 to d−1 (Part 7), and for large s and d−s even the first moment of the field can vanish there (this part; proved for integers s and for exponents slightly below them); still possible are proofs that use the equation of a *reflectionless* measure at further points of its support, because the examples are not reflectionless.

## Verdict: VERIFIED with the fixes of the hostile audit (VALID WITH FIXES, all carried out in `constructor_S1_v2.md`; blind reconstruction of four statements PROVED at level 1). **Number of readers:** S1-A to S1-D have both checks. Theorem A in its full range and Lemma F were proved only by the hostile auditor and have had ONE reader (the integrator); there is no blind reconstruction of them
| Statement (text S1) | Hostile audit (12:07–13:04 PT) | Blind reconstruction |
|---|---|---|
| **1.1, 1.2** (S1-A): exact formula for tr 𝕀(ν) for densities on orthogonal s-planes and for products | VALID | PROVED, level 1 |
| **1.3** (S1-B): a criterion for the density maximum at (0,1) | VALID; for even densities the condition follows from one inequality in one variable (Lemma E of the audit) | PROVED, level 1 |
| **2:** (M\*) is false | VALID; for s ≥ 18 upgraded from numerical to proved: **Theorem A** below (the auditor's proof; one reader) | not asked |
| 2, s = 14 and s = 13 (d = 71680, 33280) | numerical, confirmed by a second program; for s = 13 two errors, repaired | not asked |
| **6.1** (S1-C): an identity for a bounded hole in a k-plane | the identity is VALID; its interpretation in the text was wrong (the examples have no bounded holes) and is replaced by **Lemma F** (the auditor's; one reader): a density that jumps on a k-plane is impossible for a reflectionless measure of order k | PROVED, level 1 |
| **6.2** (S1-D): a reflectionless measure of integer order k with a positive density almost everywhere on a k-plane V is flat at infinity; a conservation law | VALID, with two quoted theorems (T1 for non-doubling measures; sums of measures) | PROVED, level 1, by another proof without these theorems, with more: f(x) + ∫_{ℝ^d∖V} P_{dist(y,V)}(x−y′) dν(y) = A for almost every x ∈ V, A ≤ C(k)Λ |
| 3 (d = 2, 3), 4 (codimension 1), 5 (other conditions) | numerical. 3: a local search, no evidence near s = d. 4: the trace is confirmed, but (M\*) is not refuted in codimension 1 (two missing steps). 5: only some rows were checked | not asked |

**Theorem A (hostile auditor).** (a) There is n₀ such that (M\*)_{s,d} is false for all integers s ≥ n₀, d−s ≥ n₀ (no computer). (b) (M\*)_{s,d} is false for all integers with s ≥ 28, d−s ≥ 28; s ≥ 24, d−s ≥ 48; s ≥ 20, d−s ≥ 140; s ≥ 18, d−s ≥ 18414; s ≥ 36, d−s ≥ 24; s ≥ 38, d−s ≥ 19; s ≥ 45, d−s ≥ 18; s ≥ 56, d−s ≥ 14 (computer-assisted). (c) For each of these (s,d) it is false also for (s′,d) with s−e₀ < s′ < s and some e₀ > 0 that is not computed. For other non-integer s there are only computations in floating point arithmetic (hostile audit of Part 2, F7): (35.75,72), (39.5,80), and d = 96 with s = 47, 47.25, …, 47.98.
*Proof in short* (`constructor_S1_v2.md`, Section 2A). ν = products of measures on coordinate planes with density θ on {a ≤ |x_i| ≤ b}, a e^{−a²/2} = b e^{−b²/2}. The maximum at (0,1) is proved by hand for orthogonal planes (Lemma E), and with one certified inequality in one variable for intersecting planes (Lemma O). A group that is transitive on the coordinates makes 𝕀(ν) a multiple of 1. Its trace is one integral in one variable; the sign is certified with ball arithmetic (library Arb). For |x|^{−(d−s)}dx the trace is positive; so 𝕀 = 0 for a convex combination, which is not flat. For (n,2n), n → ∞, the trace is −2k/(k₁²n)(1+o(1)) < 0 with explicit k, k₁ > 0. (The hostile audit of Part 2, Section 5-6, has an argument of the same kind for the sign, with another example, for which the maximum was verified by branch and bound.)

| (s,d) | certified by the auditor: tr 𝕀/c | integrator's program (floating point, other quadrature) |
|---|---|---|
| (18,18432) | −0.00025 ± 0.00001 | −0.000247 |
| (20,160) | −0.00067 ± 0.00001 | −0.000669 |
| (24,72) | −0.0050 ± 0.0001 | −0.004982 |
| (26,78) | −0.0040 ± 0.0001 | −0.004024 |
| (28,56) | −0.0003 ± 0.00005 | −0.000335 |
| (30,60) | −0.0115 ± 0.0001 | −0.011543 |
| (36,60) | −0.0019 ± 0.0001 | −0.001930 |
| (38,57) | −0.0022 ± 0.0001 | −0.002178 |
| (45,63) | −0.0033 ± 0.0001 | −0.003316 |
| (56,70) | −0.0015 ± 0.0001 | −0.001481 |

## What it means for the problems
- **No new pair of N045 or N050 is settled.** The older plan, "show that 𝕀(ν) ≠ 0 at a density maximum", cannot work for large integers s, large d−s, and the exponents slightly below. The weaker statement (Z\*) of Part 4 (every *reflectionless* measure with a density maximum is flat) is not affected: by Lemma F none of the examples with integer s is reflectionless, and for s′ slightly below s the same follows by compactness, if e₀ is small enough (weak limits of reflectionless measures for s′ → s are reflectionless).
- (M\*) is not refuted for the open pairs outside the ranges of Theorem A, for example for s = 15, 16, 17 with d−s < 71666, or 20 ≤ s ≤ 23 with d−s < 140, and not in codimension 1. For d = 2 and d = 3 a local search found no counterexample; this is no evidence that (M\*) is true there.
- *What a better condition has to use.* For the pairs of Theorem A no weight that depends on the covariance matrix helps (proved). Computations for s = 20, 24, 30 (one of them repeated by the auditor) indicate that the traces can vanish at several scales with the same centre. For fixed radial weights see Part 5. What the examples violate is the equation at the points of the support near the jumps of the density.

## Two consequences of 6.2 (added by the integrator; short deductions from verified theorems, read by nobody else)
1. **N052, N051.** *If ν is k-AD regular and reflectionless and its support contains a k-plane V, then ν = c·ℋ^k|_V.* Proof: an AD regular measure has a density ≥ c > 0 with respect to ℋ^k on its support, so 6.2 applies; the blow-downs of ν at the points of V are flat; Theorem 2 on the sheet N052 (one flat blow-down is enough) gives the claim.
2. **N050.** *Let 0 < ℋⁿ(E) < ∞ with R bounded on L²(ℋⁿ|_E). If for almost every x ∈ E one ν ∈ Tan(ℋⁿ|_E,x) has a positive density almost everywhere on one n-plane V, then E is n-rectifiable.* Proof: at almost every x all ν ∈ Tan(ℋⁿ|_E,x) are reflectionless with growth n. By 6.2, T^{−n}ν(z+T·) → A·ℋⁿ|_{V−z}, A > 0, for z ∈ V; the base point 0 gives the same limit, because z/T → 0. T^{−n}ν(T·) is in Tan(ℋⁿ|_E,x), and so is its limit (diagonal sequence). It has comparable balls; now use Theorem 17 of `targets/riesz-all-dimensions-5/AUDIT.md`, Part 6.

For measures without a lower bound it stays open whether a reflectionless measure with a positive density on a full k-plane is flat. Known under stronger hypotheses: L. Chen, H. Liu, H. Liu, arXiv:2609.32179, Theorem 1.3 (flat outside of a ball) and Theorem 1.1 (finite orthogonal energy), both with a bounded transform; 6.2 is not contained there.

## The fixes of the hostile audit
| Fix | Content | Carried out in `constructor_S1_v2.md` |
|---|---|---|
| 1 | status "proved", with Lemmas E, O and Theorem A | ledger, Sections 2, 2A |
| 2 | s = 13: the intervals are (0,.24), (.24,.671), (.671,2.295), (2.295,∞) | Section 2 |
| 3 | symmetry: s = 14 exact (Reed–Muller code); s = 13 has two entries, and the matrix vanishes in a family with two parameters | Section 2, *Symmetry*, *Repair* |
| 4 | the check of (1.3) for 15 values of t is not needed | Section 2 |
| 5 | d = 2, 3: the search is not converged near s = d | Section 3 |
| 6 | codimension 1: (M\*) is not refuted; two missing steps | Section 4 |
| 7 | several scales: the traces vanish up to 10⁻⁴, not 10⁻⁷ | Section 5 |
| 8 | 6.1: the interpretation is replaced by Lemma F | Section 6 |
| 9 | list of the refuted pairs | Sections 2A, 7 |
| cosmetic | sign of the face term; (30,60) with a = 0.307; A(r) in (6.3) may be infinite at first; 7.4 is heuristic | Sections 2, 2.1, 6.2, 7 |

**Integrator (third reader):** read the text, both checks and the auditor's additions completely. Derived again: 1.3, Lemma E, Lemma O, the inheritance (s,d) → (s,d+1), (s+1,d+1), the case (n,2n) for large n with all constants, the case of non-integer s, Lemma F, the repair for s = 13, and in the blind proof (3.1), Lemma 1, Lemma 3, Lemma 5, (4.6), (4.7). No error found. Own programs (`code_integrator_S1/`): the ten integrals and the suprema in Lemma O (0.866, 0.931, 0.816, 0.751 for (j,k) = (2,3), (4,5), (5,7), (3,5); the auditor's upper bounds are 0.868, 0.933, 0.819, 0.753). The auditor's programs with ball arithmetic were run again on another machine: the certified sign is the same for all ten pairs (for three of the four rows with intersecting planes with a neighbouring value of q), and so is the check of Lemma O. They were read by the integrator, too.

## Files of Part 6
| File | Content |
|---|---|
| `constructor_S1_v2.md` | text S1 with all fixes; Section 2A and the parts marked [HA] are the auditor's (md5 cc8a8440dae3d99688931e4a3827720b): **use this one** |
| `constructor_S1_audited.md` | the audited text (md5 13edf179d7de228dd58047defa73ff90) |
| `audit_hostile_S1.md`, `code_audit_S1/` | hostile audit, final version of 13:04 PT (md5 feac70bb95a43d43e1133a326ba60767), programs (called `n045_S1_audit_hostile_code/` in the text) and outputs (`out/`) |
| `blind_statements_S1.md` | statements for the blind reader (md5 ffa3b7ba462194d15ebc099af8219331) |
| `blind_reconstruction_S1.md`, `code_blind_S1/` | blind reconstruction (md5 840d7d67eef65a470d45afda90d1736b), test program for S1-A |
| `code_S1/` | programs of the constructor (`code_S/` in the texts), with the densities F for s = 13, 14 (`F_s13.npy`, `F_s14.npy`) |
| `code_integrator_S1/` | programs of the integrator |

Names in the texts: "(max)" = density maximum at (0,1); "zero field" = reflectionless measure with growth; "constructor_E_M.md" = text X, see Part 7; "MSTAR_BRIEF.md" and "log.md" are working files that are not part of this target.

# Part 7: the sign of the trace at a density maximum is wrong near every integer p, 2 ≤ p ≤ d−1 (text X of constructor E)

## Verdict: VERIFIED (hostile audit VALID WITH FIXES, all nine carried out in `constructor_X_v2.md`; blind reconstruction PROVED at level 1, with another example). The case s > p, only a sketch in the text, is proved twice: by the auditor and by the blind reader
Let ν ≥ 0, ν(B(x,r)) ≤ Cr^s, Θ(z,t) = (2πt)^{−s/2}∫e^{−|x−z|²/2t}dν(x), K(x) = x|x|^{−s−1}, and I(ν;z,t) = ∬K(x−y)·(x−z)e^{−|x−z|²/2t}dν(y)dν(x) (regularized as in Issue 1). After the translation and the dilation that move (z,t) to (0,1) this is tr 𝕀(ν) of Part 2, up to a positive factor. *Conjecture M* (text D6, first version): I(ν;z,t) ≥ 0 at every point where Θ has its maximum over all centres and scales.

**Theorem X.** Let 2 ≤ p ≤ d−1 be an integer. There is τ > 0 such that for every real s < d with |s−p| < τ there is ν with growth s for which Θ attains its maximum and I(ν;z,t) < 0 at **every** maximum point (z,t). (a) is the case s = p, (b) s < p, (c) s > p.

| Statement | Hostile audit (12:45–13:06 PT) | Blind reconstruction (12:55–13:07 PT) |
|---|---|---|
| (a) s = p | VALID WITH FIXES (Issues 1 to 5: completions of the proof, the statement does not change) | PROVED, level 1, with an explicit measure |
| (b) p−τ < s < p | VALID WITH FIXES (Issues 6, 7) | PROVED, level 1, one measure for all these s and for s = p |
| (c) p < s < p+τ | a sketch in the text; "the rest is the same" is not correct (Issue 8). **Complete proof by the auditor** (his Section 4), now Section 2 of `constructor_X_v2.md` | **PROVED**, although not asked (Proposition 5): one function f ∈ C_c^∞(ℝ^d), f ≥ 0, such that ν = f dx has the property for all \|s−p\| < τ |
| numbers for s = 2, d = 3 (Section 3 of the text) | reproduced with own programs | own numerical tests of his measure |
| Section 4 of the text (heuristic) | not audited | – |

**The two examples.** *Text:* a p-plane that is split into two sheets at the heights ±hη(x) over a spot, with the density ½(1+h²H) on each sheet. Then I = ¼|S^p|h∫η(x)[|x−z|²/t−(p−1)]e^{−|x−z|²/2t}dx+O(h²log(1/h)), of first order in h, because the repulsion at distances below h is weaker in the spot; but (Θ−1)/h² = P_tH−P_t(η²)/(2t)+O(h²). With H = λ(bump − wide ring) the maximum lies over the spot at a scale t ~ L², much larger than the spot, and there the bracket is negative, since p ≥ 2. *Blind reader:* a flat disc of radius δ^{−2} whose central part |x| < 1 is split into two sheets at the heights ±δ and is heavier by the factor 1+½(p−1)δ². The maximum points are (0,t) with 1/(p−1) < t ≤ T₀(p), and there I = −κ(t)δ+O(δ²log(1/δ)), κ ≥ κ₀(p) > 0. The two first order formulas agree: ¼|S^p|(p−1) = √π Γ(p/2)|S^{p−1}|/(2Γ((p−1)/2)).
**For s ≠ p.** s < p: multiply by (1+|x|²)^{−(p−s)/2} (text), or keep the compactly supported measure (blind reader). s > p: convolve in the normal direction e with ((s−p)/2)|w|^{s−p−1}dw on [−1,1] (auditor), or smooth the measure (blind reader). The maximum cannot escape, because it is larger than 1 by a fixed amount, while a plane changed in this way has density ≤ 1+O(|s−p|) at all centres and scales. τ is very small: in the auditor's example h = 0.05 it lies between 1.5·10⁻⁴ and 3·10⁻⁴ for s < 2.

## What it means for the problems
- **What is refuted:** the inequality tr 𝕀(ν) ≥ 0 for all measures with a density maximum. It cannot hold for all non-integer s ∈ (1,d), d ≥ 3 (N045), and it fails for every pair (n,d), 2 ≤ n ≤ d−1 (N050), also for n = d−1, where N050 is a theorem. The example for s = p is AD regular.
- **What is not refuted:** 𝕀(ν) ≠ 0 (to first order 𝕀 = c·h∫ηg[(x⊗x/t−1_p) ⊕ e⊗e]dx, and the entry in the direction e is positive); tr 𝕀 ≥ 0 for exponents away from the integers in small dimension (tests for d = 3, 1.3 ≤ s ≤ 1.7 and a local search for d = 2, 3 found nothing; this is no evidence); s near 1, where the first order term has the good sign.
- **Compared with Part 4:** the measures here are as close to a p-plane as one likes at their density maximum. For *reflectionless* measures this is impossible by Theorem Z1. So a proof of flatness near planes has to use more of the equation than tr 𝕀 = 0; the proof of Theorem Z1 does (the tangential part of 𝕀, and the normal part of the equation at all larger scales).
- **No new pair (s,d) or (n,d) is settled.** None of these measures is reflectionless, since the matrix 𝕀 is not 0.

## The fixes of the hostile audit
| Issue | Content | Carried out in `constructor_X_v2.md` |
|---|---|---|
| 1 | the principal value at infinity in the definition of I | Section 0 |
| 2 | the growth condition in the statement, with proof | Theorem X |
| 3 | uniformity of 1.1 in the centre and the scale | end of 1.1 |
| 4 (cosmetic) | one line for small t | 1.2 |
| 5 | the sign of q_L far out: proved | 1.3 |
| 6 (cosmetic), 7 | a constant; convergence of I near the diagonal, last step | Section 2 |
| 8 | s > p: the sketch is replaced by the auditor's proof | Section 2 |
| 9 | credit: the failure for s = 2, 4, 8 was first seen numerically by constructor D | Section 0 |

**Credit.** Conjecture M and its numerical failure for s = 2, 4, 8 (a smeared plane): constructor D (text D6). Proof, first order formula, all integers p: constructor E. For integers s the supremum of Θ over all centres and scales is the entropy of Colding and Minicozzi (Ann. of Math. 175 (2012), 755–833), introduced for the mean curvature flow. Eiderman and Nazarov (arXiv:1701.04500, Proposition 2.1) show for 0 < s < d−1 that the maximum principle fails for each single component of R^sμ, μ ≥ 0; this is another statement. The auditor found nothing like Theorem X in a short search.

**Integrator (third reader):** read the text, both reports, the auditor's proof of (c) and Sections 0 to 5 of the blind reconstruction completely. Derived again: 1.1 with both constants, 1.2, 1.3 with Issue 5, Section 2, every step of Theorem X (c), Lemma 2, the main term of Proposition 3, Sections 4 and 5 of the blind proof. No error found. Own program (`code_integrator_X/`): for p = 2, t = 2.127 the difference between the split and the flat plane, divided by δ, is −5.912, −6.441, −6.623, −6.716 for δ = 0.05, 0.02, 0.01, 0.005, with the limit −κ = −6.809. One program of the constructor was run again (I = −0.02494, as printed).

## Files of Part 7
| File | Content |
|---|---|
| `constructor_X_v2.md` | text X with all fixes and the auditor's proof of (c) (md5 5589d3e20ee3f5f44844597970c1f5aa): **use this one** |
| `constructor_X_audited.md` | the audited text, called constructor_E_M.md in other texts (md5 32ab3618646f0912bbac7e71fafc2655) |
| `audit_hostile_X.md`, `code_audit_X/` | hostile audit (md5 e68b309c14743f08b9e4d81811a70b4a), programs with outputs |
| `blind_statements_X.md` | statements for the blind reader (md5 bccb1d8d6440b917701fcf506dc47985) |
| `blind_reconstruction_X.md` | blind reconstruction (md5 208124f07a964a4f0c8f766d9984ec2b); its test programs were not saved |
| `code_X/` | programs of the constructor (in the second one the name of an imported module was corrected) |
| `code_integrator_X/` | program of the integrator |

# Part 8: measures near m-planes, m ≤ s+15, in every dimension d; sets on submanifolds of dimension ≤ n+15 (text of constructor P1; 30 December 2026)

## Verdict: VERIFIED (hostile audit: Theorem 1 VALID, Theorem 3 VALID WITH FIXES, Corollary 2 only with a new proof, all carried out; blind reconstruction: all three statements PROVED at level 1, by other proofs)
A finite measure μ on ℝ^d, θ(x,r) = μ(B(x,r))/r^s. A pair (x,r) is *ε-planar* if all but the part ε of the mass of B(x,r) lies within εr of an m-plane through x; N_ε is the set of the other pairs.

| Statement (`constructor_P1_manifolds_v2.md`) | Hostile audit (20:11–20:25 PT) | Blind reconstruction (20:12–20:40 PT) |
|---|---|---|
| **Theorem 1.** s ∉ ℤ, (s,m) positive (for example s < m ≤ s+15), d ≥ m: ∬θ²(dr/r)dμ ≤ C(liminf∫\|R^s_δμ\|²dμ + Λ²μ(ℝ^d) + ∬_{N_ε}θ²(dr/r)dμ), with ε, C depending only on s, m, d | VALID (F3–F5 cosmetic) | S1 PROVED: mollified form, projection, compactness |
| **Corollary 2(a).** R^s_μ bounded on L²(μ), ℋ^s(supp μ) < ∞: for μ-almost every x the integral of θ(x,r)²dr/r over the r < 1 with (x,r) ∈ N_{ε₁} is infinite | the first proof had a false step (density of a set in itself; counterexample in the report). **New proof by the auditor (F1)**, with a smaller number ε₁(s,m,d) in place of ε/2 | S2 PROVED, even with ε/2 for every ε that is admissible in Theorem 1: μ is smoothed at the scale of the distance to the exceptional set, and a lemma on jumps of μ(B(x,r)) |
| **Corollary 2(b).** Such a μ gives no mass to C¹ submanifolds of dimension ≤ s+15 and to m-dimensional Lipschitz graphs with constant < ε | VALID WITH FIXES: a direct proof (F1) | PROVED for C¹ submanifolds |
| **Theorem 3.** n ≥ 2 an integer, 0 < ℋⁿ(E) < ∞, Rⁿ bounded on L²(ℋⁿ\|_E), ℋⁿ-almost all of E on countably many C^{1,α} submanifolds of dimension ≤ n+15: E is n-rectifiable | VALID WITH FIXES (F2: the last step is quoted correctly now) | S3 PROVED, with the theorem of Mayboroda and Volberg as the last step |

**What it means.** *N045 (and N041), every d:* a counterexample is, at almost every point and at infinitely many small scales, not close to any plane of dimension ≤ s+15; it gives no mass to C¹ submanifolds of this dimension. *N050, every d:* the answer is yes for sets on C^{1,α} submanifolds of dimension ≤ n+15. **No new pair (s,d) or (n,d) is settled; the labels stay partial.**
**What it does not give.** For integers there is no version of Theorem 1: the energy of an n-plane is infinite, so errors cannot be absorbed; they are summed over the scales, and this needs a modulus of continuity ω of the tangent planes with ∫₀¹ω(r)²dr/r < ∞. C¹ submanifolds without such a condition stay open for integers.
**What is by hand and what is not.** The three theorems are proved by hand. They use that the pairs (s,m), m−s ≤ 15, are positive: `targets/riesz-null-forms-integer`, Parts 1 to 3, partly computer-assisted. The numbers m ≤ 62 and m ≤ 64 in the text come from `constructor_P1_fixed_d.md`, which has both checks now (`targets/riesz-null-forms-integer`, Part 4); the sheets use them. Readers: Theorem 1 and Corollary 2 are proved by both readers for every positive pair (s,m), so also for m ≤ 62. Theorem 3 for a dimension k with n+15 < k ≤ 64 rests on Lemma 5 of the text (stable kernels), which the hostile auditor checked. The blind reader proved Theorem 3 for k ≤ n+15; his proof uses only that the pair (n+3,k+3) is positive, so with Part 4 it works also for k ≤ 61 (remark of the integrator, read by nobody else).

## The fixes of the hostile audit
| Fix | Content | Carried out in `constructor_P1_manifolds_v2.md` |
|---|---|---|
| **F1** (essential) | Corollary 2: statement with ε₁, two new proofs | Sections 1 and 4 |
| F2a, F2b | last step of Theorem 3: Edelen, Naber and Valtorta for the lower density, then Theorem 1.1 of Azzam and Tolsa; list of the theorems used (with the Cotlar inequality of Nazarov, Treil and Volberg) | Section 5, head |
| F3, F4, F5a, F5b (cosmetic) | N_ε is a Borel set; "bad" for almost all r′; A′ ≥ 2; measurability in Step 4 | Sections 1 and 3 |

**Readers of F1:** the auditor's proof has been read by the integrator, step by step (growth of the smoothed measure, its Riesz transform, the scales that are not planar, absorption); no gap found. The blind reader's proof of the same statement is independent of it.

**Integrator (third reader):** read the text, both reports and all fixes. The two ways to Corollary 2(a) use the same idea, smoothing at the scale of the distance to a good set, with different treatments of the scales at which the ball masses jump.

**Credit.** Tools: the square functions and the last steps for integers are those of Jaye–Nazarov–Tolsa, Mayboroda–Volberg, Azzam–Tolsa and Edelen–Naber–Valtorta; the smoothing is standard for non-doubling measures (suppressed kernels of Nazarov, Treil and Volberg). The auditor found neither statement in a short search. Known: codimension one (Nazarov–Tolsa–Volberg; Jaye–Nazarov–Reguera–Tolsa for d−1 < s < d).

## Files of Part 8
| File | Content |
|---|---|
| `constructor_P1_manifolds_v2.md` | final version with all fixes and a dated note (md5 ce82af64a045c1aa477ddb65a11839ba): **use this one** |
| `constructor_P1_manifolds.md` | the audited text (md5 f99c95bb06ccc847d198442d82db072d) |
| `audit_hostile_manifolds.md` | hostile audit (md5 cf8615e35b1f1fa8626cd89236d201a1) |
| `blind_statements_manifolds.md`, `blind_reconstruction_manifolds.md` | statements (md5 41f04e13eec4a3aa84ae6c54ca8c49c1), blind reconstruction (md5 7fe85b1912473918de96f891264e2758) |

Names in the text: [P] = `../riesz-null-forms-integer/constructor_P1_order15_v2.md`; [A], [A4] = `constructor_A.md`, `constructor_A4.md` there; [I] = `../riesz-square-function/constructor_A.md`. There is no paper for this part.

# Recorded

- Part 1: published in commit 10264144f (30 December 2026, 10:39 PT), entered at 10:59 PT: `problems.yaml` (N041, N045), `catalog/openness/B_riesz.md` (P053-Q1, P075-Q1).
- Part 2: published in commit b1351a45e (10:46 PT), entered at 10:59 PT: `problems.yaml` (N041, one paper and one keyword), `catalog/openness/B_riesz.md` (P053-Q1, P075-Q1, P086-Q1). Corrected later: the formula of Theorem A is known in another notation (see the table of Part 2); the note is final, version 1.1.
- Part 3: published in commit eb11302e2 (11:09 PT), entered at 11:15 PT: `catalog/openness/B_riesz.md` (P075-Q1, P053-Q1); no change of `problems.yaml`.
- The second paper is final since commit b318a611e (12:14 PT), the first one is version 1.1; entered at 12:20 PT: `problems.yaml` (N045, one sentence), `catalog/openness/B_riesz.md` (P053-Q1).
- Parts 4 and 5: published in commit 9a627ee5e (13:28 PT), entered at 14:07 PT: `problems.yaml` (N045, N050, N052, one sentence each), `catalog/openness/B_riesz.md` (P075-Q1, P086-Q1, P092-Q2).
- Parts 6 and 7: published in commit 79cfd3340 (30 December 2026, 14:38 PT), entered at 14:47 PT: `problems.yaml` (N045, N050, N051, N052, one sentence or clause each), `catalog/openness/B_riesz.md` (P075-Q1, P086-Q1, P091-Q1, P092-Q2).
- Part 8: published at 21:10 PT in commit 6cc54e208, entered at 21:14 PT: `problems.yaml` (N041, N045, N050), `catalog/openness/B_riesz.md` (P053-Q1, P075-Q1, P086-Q1), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`. The three problems stay **partial**; no count changed.

Each part has its entry in `catalog/recheck/LOG.md` and `PROGRESS.md` and a clause in `STATE.md`. N041, N045, N050 stay **partial**, literature status STILL OPEN; N051 and N052 stay **partial**, their literature status is not changed; no count changed.
