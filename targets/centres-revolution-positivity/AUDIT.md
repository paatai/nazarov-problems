Curated by Paata Ivanisvili

# AUDIT — target `centres-revolution-positivity` (problems N121, N100, N084(b); 29 December 2026, PT)

**Subject.** Three independent results that the literature search of this project found on 29 December 2026: **A** sharp constants for the distance between the Steiner point and the centroid or the circumcentre of a convex body (N121), **B** Lin's boundary uniqueness conjecture for domains of revolution (N100), **C** a better exponent for the volume of the positivity set of an eigenfunction on a smooth manifold (N084(b)).

## Verdict (29 December 2026, 14:32 PT): all six claims VERIFIED (hostile audit and blind reconstruction passed)

The hostile audit found no fatal error; every fix is written out in it. The blind reader had only the statements, proved all six claims at level 1 (no hint), and corrected no statement.

| Claim | Statement | Hostile audit | Blind reconstruction |
|---|---|---|---|
| A1 | \|s(K)−c(K)\| < C_d·w̄(K), C_d = (d−1)/(2(d+1)γ_d), every d ≥ 2; C_d is best possible | VALID (explanatory lines (a)–(c); side remark A-3) | PROVED, another and much shorter proof for all d at once |
| A2 | d = 2: \|s(K)−o\| ≤ C·w̄(K), C = 0.194512…, equality exactly for the bodies similar to K₀ | VALID WITH FIXES (A2-1) | PROVED, another proof (extreme points of the set of minimizers) |
| A3 | d = 2: \|s(K)−c(K)\| < diam K/6 and < R/3, both best possible | VALID WITH FIXES (A3-1; A3-2 optional) | PROVED, another reduction and another certificate (14123 boxes) |
| B1 | Lin's conjecture holds in Lipschitz domains of revolution, any Lipschitz constant, h not necessarily symmetric | VALID WITH FIXES (B-1 to B-5) | PROVED, partly another route (barrier and comparison function instead of Rellich's identity) |
| C1 | smooth closed (Mⁿ,g), n ≥ 3: Vol({f_λ>0}∩D) ≥ aλ^{−(3n−4)/8}Vol(D) | VALID WITH FIXES (C1-1, C1-2) | PROVED, same idea, Sogge's theorem only for the round sphere |
| C2 | the same with a(log λ)^{−C}λ^{−(n−2)/4} | VALID WITH FIXES (C2-1 to C2-6; C-R) | PROVED, another double counting; the exponent of the logarithm can be taken as n |

## Files

| File | md5 | Content |
|---|---|---|
| `constructor_A.md` | 882c62336eaed83d30e9d772f83049b4 | the audited text, parts A, B, C (ready 11:43 PT) |
| `blind_statements_A.md` | 36d724ed8aa2c4657582bd6a81f46eea | the six statements given to the blind reader |
| `audit_hostile_A.md` | 3378248c3d31871b71c82857998549cb | hostile audit, final 12:43 PT; programs in `code_audit_A/` |
| `blind_reconstruction_A.md` | 26692b0cc9def2f04ecd77b3defe7fd9 | blind reconstruction, 11:45 AM to 2:32 PM PT; programs in `code_blind_A/` |
| `catalog/recheck/sweep_2026_12_29_older/notes_F.md`, Result 1c | – | the hand computations of the last step of A3, checked line by line in the hostile audit |
| `catalog/recheck/sweep_2026_12_29_older/cert_N121_diam.py` | 90141556e2b5695b9046878c17f521ca | interval program for the last step of A3 |
| `code_audit_A/check_A3_laststep.cpp` | 948257e413cbc95e26646f08c6fc677f | independent interval program for the same step |

## Which proof is used

* **A1: the proof of the blind reconstruction.** It is complete and valid for all d ≥ 2 at once: the Minkowski–Radon inequality for all directions, and the inequality d∫w_K(θ)|⟨θ,e⟩|dσ < w̄(K)/γ_d. The constructor's proof has three cases (d = 2; d = 3, 4 with numerical constants; d ≥ 5) and is not used. So the explanatory lines (a)–(c) of the audit are not needed.
* **A2: the constructor's proof with fix A2-1.** It is about one page; the proof of the blind reconstruction has five steps and is longer. No number has to be computed except q(0.3) > q(0); see "Third reading".
* **A3: the constructor's proof with fixes A3-1 and A3-2**, with both interval programs. The blind reconstruction has a different reduction with its own certificate (`code_blind_A/certify_A3.py`, `certify_A3_iv.py`); it confirms the result, but it is not used and not mentioned in the paper.
* **B1: the proof of the blind reconstruction**, shortened in one place (see "Third reading"). It needs neither Rellich's identity nor estimates of the nontangential maximal function; quoted are only classical facts. The idea is the constructor's: the boundary values of ∇h are real-analytic along almost every orbit.
* **C1, C2: no paper now** (order of the coordinator). A stronger result is being written in `targets/positivity-volume-smooth/`. The sheet N084 has C2 with an outline.

## Fixes required by the hostile audit

| Fix | Content | Where carried out |
|---|---|---|
| A1, lines (a)–(c) | explanations for the case d = 3, 4 | not needed: another proof is used |
| A-3 | the remark on a modified boundary centroid holds for d ≥ 6, not d ≥ 3 | the remark is not used |
| A2-1 | "exactly" in the equality case, and Q < 0 between the zeros | paper `centres-of-convex-bodies` (version 2), Section 9.3, Step 1 and "Equality" |
| A3-1 | the hand computations of the last step belong into the proof; the program belongs to the text | same paper, Section 9.5; both programs with their outputs are in `code/` |
| A3-2 | D ≥ 3 without quotation | same paper, Section 9.4, in a shorter form (see below) |
| B-1 | explicit positive solution φ = ρ^k | paper `lin-conjecture-revolution`, end of Section 6 (v = ρ^{−k}f) |
| B-2 | nontangential limits of ∇f_j | same paper, Proposition 5.2, by uniform exponential decay of the coefficients |
| B-3 | Privalov's theorem in a rectifiable Jordan domain; connectedness of G | same paper, Proposition 6.1, with a sawtooth domain |
| B-4 | d₁, d₂ ≥ 2 in the variant with two axes | same paper, Theorem 2(a) |
| B-5 | unproved remark on cylinders | deleted |
| C1-1, C1-2 | uniform constants; 𝒩(r) ≤ CN on [0,2] | the outline on the sheet N084 follows the blind proof, where Sogge's theorem is used for the round sphere only and the bound of the frequency is proved; to be written out if C2 gets a paper |
| C2-1 to C2-6 | omitted lines | not needed for the outline; to be used if C2 gets a paper |
| C-R | the remark on the mean growth is wrong as written | not used on any sheet |

## Third reading (integrator, 29 December 2026, 2:46 to 3:03 PM PT)

I derived A1 (blind proof), A2, A3 and B1 again line by line and ran both programs for A3 again: `cert_N121_diam.py` 24669 + 7 + 10994 + 313 boxes, all proved; `check_A3_laststep.cpp` 7 + 53 + 2803 + 5967 boxes, all proved, γ(1.2) ≥ 1.006009, γ(3) = 0.355768…. I found no error. Three places where the text of the papers is shorter than the audited texts:

1. **A2.** The facts sin(α₀/2) < C < sin α₀ follow from the equation ∫_{α₀/2}^{α₀}sin(α₀−t)(sin t−C)dt = 0, because the weight is positive. Together with C ≤ 1/(2+2√2) they give a < π/2 and c > 0. So the proof needs no numerical value of α₀ or C.
2. **A3, D ≥ 3.** If the length ℓ of the sections has its maximum at the height T, then c_u ≥ T/2 (ℓ increases on [0,T], and the part above T has its centroid above T). With s_u ≤ ½+T/2 this gives s_u−c_u < ½. The sharper bound T²/(1+T) of fix A3-2 is not needed.
3. **B1.** In the step "analyticity on the orbits" a limit of functions with coefficients |a_{kj}| ≤ CN_k^{1/2}e^{−ck} is the restriction to the sphere of a function that is harmonic in a ball of radius greater than 1, hence real-analytic. This replaces the estimates of polynomials in complex directions and Montel's theorem.

For Part C I checked the blind proofs of C1 and C2 step by step (4:05 to 4:20 PM PT): the frequency identity, Lemma 2 of C1 (comparison of the Dirichlet-to-Neumann operator with the square root of the Laplacian by the semigroup identity), Hölder's inequality and the exponent (3n−4)/8; then the choice of the scale, the two-sided bound of the growth about all centres near the given point, β = N^{−(3n−4)/4} on one sphere, Lemma 4 (volume of the hull, thickening of the piece of the sphere, Blaschke–Santaló inequality), the double counting and the count of the dyadic values. β²N^{n−1} = N^{−(n−2)/2} and the power n of the logarithm are correct. I found no error.

## Corrections of statements

None is necessary. Additions: A2, α₀ is the only maximum point of q; B1, the proof is local, so only Γ has to be a Lipschitz arc and G may be any domain; C2, the exponent C of the logarithm can be n (blind reconstruction, and read again in the third reading; the hostile audit, which was finished before, treats an unspecified exponent). (3n−4)/8 > (n−2)/4 for all n, so C1 is only a step to C2.

## Credits to be added

* N121 and the paper on the five centres: P. McMullen, *The Hausdorff distance between compact convex sets*, Mathematika 31 (1984), 76–82 (review Zbl 0556.52006 read again: K ⊂ B if the Steiner point is 0 and the first intrinsic volume is 2). This is Theorem C(b) of the sheet and Theorem 5(b) of the paper without the strict sign.
* N100: L. Baratchart, J. Leblond, S. Rigat, E. Russ, *Hardy spaces of the conjugate Beltrami equation*, J. Funct. Anal. 259 (2010), 384–427, Remark 4.3.2 (text checked): traces that vanish on a set of positive measure, for the same kind of planar equation. C. Jeznach, X. Tolsa, arXiv:2612.42592 (quotation checked): the case of large Lipschitz constants "remains open".
* N084: C. D. Sogge, S. Zelditch, *Lower bounds on the Hausdorff measure of nodal sets*, Math. Res. Lett. 18 (2011), 25–37, Proposition 2 (text checked): the same L^p bound and Hölder's inequality give a lower bound for the L¹ norm.

## What is settled, and what is not

* **N121.** Row s(K), c(K): mean width for every d ≥ 2; diameter and circumradius for d = 2. Row s(K), o: mean width for d = 2. All other open entries of the table stay open here. (Further results on the rows with c(∂K) for d = 2 are in `notes_F.md`, Results 1d to 1g; they are not part of this target and have had no audit.)
* **N100.** Lin's conjecture for domains of revolution whose zero set U is invariant under the rotations. The conjecture for general Lipschitz domains, d ≥ 3, stays open.
* **N084(b).** For smooth metrics the power λ^{−(n−1)/2} is improved to (log λ)^{−n}λ^{−(n−2)/4}. The optimal order for smooth metrics stays open.

All checks were made by automated readers. The status of the three problems is decided later by independent readers and not by this record.
