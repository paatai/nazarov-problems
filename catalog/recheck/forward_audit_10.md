Curated by Paata Ivanisvili

# Forward audit 10: N180, N181, N183, N235

22 December 2026, 15:26–15:36 PT (final). None of the four problems is own work. No file was changed except this one; the exact text changes are in `/tmp/coord/forward/10.md`.

| Problem | Verdict | Question fully answered? | Audit / blind files (all in `targets/`) | Own attack | Text changes |
|---|---|---|---|---|---|
| N180 | **KEEP** | Yes, in the stated range (solutions small in L^∞); said on the sheet, in `our_status` and in the README row | `bounded-not-h1/`: `audit_hostile_A.md` VALID; `blind_reconstruction_A.md` VALID, level 1, another proof | Theorems 1, 2, 4(a) and the example with large solutions derived again line by line: correct | none |
| N181 | **KEEP, TEXT** (answer "no", label "disproved") | Yes | `smooth-backward-nonuniqueness/`: `audit_hostile_A.md`, `blind_reconstruction_A.md` (level 1), `blind_reconstruction_A2.md`, `audit_explicit_example.md`, all VALID | explicit example derived again by hand and tested with 60 digits; passage to condition (1.2) checked | one sentence in `our_status` and README: "there is a criterion" claims too much |
| N183 | **KEEP, TEXT** | Existence: yes, for hard spheres (the equation of the source) at every Mach number. "Structure": only in part | `boltzmann-shock-profiles/`: audits A2, B2, A3, A4, A5 VALID; blind B2, A3, A4, A5 (level 1) VALID. `boltzmann-shock-profiles-2/`: audit A, blind A VALID | the printed existence proof (paper, Sections 3–8) read once completely with the aim of breaking it: no gap found | a few words in `our_status` and README: solved is the question of existence |
| N235 | **KEEP** | Yes for an absolute constant; the number 100 itself is open, and this is said everywhere | `energy-chain-2/`: `audit_hostile_A.md` VALID; `blind_reconstruction_A.md` VALID, level 1, another proof | optimised data and forcings (adjoint gradient): largest value 1.44; no counterexample | none |

All four quotations were compared with the source (arXiv:2203.14862, LaTeX file, Sections 4 and 5; archived problem page of 2008-08-28): correct and complete.

## N180
* The source asks to "construct" L^∞ decaying solutions that are not small in H¹. This is done for every A whose positive spectrum accumulates at 0 and every 𝒢 with (1.2), and for every bounded bilinear map. If the positive part of A has closed range, there are none (small ones), also proved.
* A stronger reading, solutions that are large in L^∞ (heteroclinic orbits), is not covered; all three texts say so.
* Weak point for a hostile reader: 𝒢 = 0 is trivial, and special B and hard spheres were known in substance. The sheet and `our_status` say this. New is the general indefinite case.
* Theorem 4(b), (c) and the examples with large solutions have no blind reconstruction. This is said; the question does not need them.

## N181
* Theorem 4 (scalar parabolic equation on the circle) and the passage to (Ax)′ = −x + 𝒢(x) give a complete answer on one page. I checked every step: the heat kernel at a complex point, the reflection, |E| ≤ e^{−π²/(3τ)}, the bound of P, the additional unknown e^{−t}. No gap.
* The by-product is stated correctly: Problem 3.4 of Lions and Malgrange (read in the original, p. 285) asks exactly about forms that are regular in t and only coercive.
* Text: for a fixed A the project has a sufficient condition for uniqueness and one for failure, with a gap (sheet, item (b) and open point (3)). "There is a criterion by the number of eigenvalues" suggests more, and one of the examples has no eigenvalues.
* The bilinear model with large solutions is open; said.

## N183
* *Which statement has no blind reconstruction?* The statement on every profile: Theorem 2 of the sheet, item (2) of `our_status`, Theorem 5 of the paper. It is said clearly in all places (sheet, `our_status`, README, STATUS.md of the paper). Note the numbers: Theorem 5 of the sheet is another statement (finite systems), and that one passed both checks.
* *Is the printed question answered without it?* Yes. Existence is Theorem 1 of the sheet (hard spheres). It has two hostile audits and two level 1 reconstructions, and its proof does not use the statement on every profile.
* My reading: retraction to the exit set and index argument; energy bound from the production of |ξ₁|; moments; entropy production of a dense gas; Dirac measure or density; choice of the piece from M₋ to M₊. I found no gap, and the constants do not depend on the truncation. I did not read the proofs of smoothness, of the rate and for the other kernels.
* Text: the source speaks of "existence and structure". Uniqueness, monotonicity and stability are open (said at the end of `our_status`); the first words should say that existence is meant. One web search: no earlier proof; a public problem list still has the question as open.

## N235
* "The value 100 is not proved" stands on the sheet (head and "What remains open"), in `our_status` and in the title of the README row. The source writes "100, say", so an absolute constant is the natural question.
* The two-sided chain was not part of the blind reconstruction (hostile audit and both paper audits only). It is a short limiting argument, given on the sheet; I agree with it. The answer does not need it.
* Experiments: with free forcing the largest value was 1.44. At fixed times 2, 4, 8, 16 the optimum was 1.31, 1.37, 1.40, 1.38. At 32 and 64 the optimisation had not converged (1.22, 1.01), so these say nothing about growth. Evidence only.
