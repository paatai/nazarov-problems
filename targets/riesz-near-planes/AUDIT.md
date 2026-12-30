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

## Verdict: Theorem A VERIFIED (true, but known in another notation, see the table). Theorem C is a correct implication, but its hypothesis (M\*) fails for many pairs (s,d) by a computation with large margins (not a rigorous proof), so it is no reduction of N045 or N050 there
| Statement of D6 | Hostile audit (09:08–10:28 PT) | Blind reconstruction (09:09–09:28 PT) | Where |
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
Constructor's own additions (`constructor_D6_fixes.md`, F1 to F4): the picture behind Theorem A was found independently by constructor E (his log, 07:59 PT); the trace version of (M\*) is false.

## Integrator
Derived Theorem A, Lemma B1 and the implication C again; no error found. Found that Theorem B is contained in an earlier paper. The text of the note `riesz-symmetrization-formula` was written by the integrator; its Corollaries 1.2 (two-sided bounds for 0 < s < 1, after Prat) and 1.3 were derived again by both paper auditors (VALID).

## Files of Part 2
`constructor_D6_audited.md` (md5 1c4d26bd4dc14a410f0e2a6d8ba868f1), `constructor_D6_fixes.md` (md5 265b8c081fdc37dd281e103e96be1646), `blind_statements_D6.md` (md5 ea6be57bfde54a27629e95e0aaf6f0fe), `blind_reconstruction_D6.md`, `audit_hostile_D6.md` (md5 e44c01f9edcf0a3236422a811deb95e1), programs `code_D6/`, `code_audit_D6/` (with `outputs.txt`), `code_blind_D6/`, `code_integrator/`.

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

Names in the texts: "EK", "constructor_E_K" = text K*; "[L]" = text L (Part 1); "[N]" = `../riesz-all-dimensions-5/constructor_N.md`; "[C]" = `../riesz-all-dimensions-3/constructor_C.md`; "constructor_E_M.md" is not part of this target (it was not checked).

# Recorded (all three parts)

- Part 1: published in commit 10264144f (30 December 2026, 10:39 PT), entered at 10:59 PT: `problems.yaml` (N041, N045), `catalog/openness/B_riesz.md` (P053-Q1, P075-Q1).
- Part 2: published in commit b1351a45e (10:46 PT), entered at 10:59 PT: `problems.yaml` (N041, one paper and one keyword), `catalog/openness/B_riesz.md` (P053-Q1, P075-Q1, P086-Q1). Corrected later: the formula of Theorem A is known in another notation (see the table of Part 2); the note is final, version 1.1.
- Part 3: published in commit eb11302e2 (11:09 PT), entered at 11:15 PT: `catalog/openness/B_riesz.md` (P075-Q1, P053-Q1); no change of `problems.yaml`.
- The second paper is final since commit b318a611e (12:14 PT), the first one is version 1.1; entered at 12:20 PT: `problems.yaml` (N045, one sentence), `catalog/openness/B_riesz.md` (P053-Q1).

Each part has its entry in `catalog/recheck/LOG.md` and `PROGRESS.md` and a clause in `STATE.md`. N041, N045, N050 stay **partial**, literature status STILL OPEN; no count changed.
