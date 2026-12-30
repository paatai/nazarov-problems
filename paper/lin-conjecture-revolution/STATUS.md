Curated by Paata Ivanisvili

Status: DRAFT, paper audit pending

# STATUS: Boundary unique continuation in Lipschitz domains of revolution (problem N100)

Version 1, 29 December 2026, 15:47 PT. 8 pages, `amsart`, 15 references. Problem N100 (P132-Q2), Lin's boundary uniqueness conjecture as recalled by Logunov, Malinnikova, Nadirashvili and Nazarov, GAFA 31 (2021), Section 2.1. The paper proves one class of domains; the conjecture for general Lipschitz domains stays open.

`main.tex` md5 1af47c3f1c448adf4fc3ef41ef5cfbef; `main.pdf` md5 557ef69aadfa6f970e11a0a48699ab71 (changes with every build). Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`; no errors, no warnings, no undefined references, no overfull or underfull boxes.

**Why a new paper.** The papers `boundary-doubling-c1-domains`, `boundary-doubling-cones` and `boundary-sign-changes` treat the doubling index and the sign changes at the boundary (N099), not the set where the gradient vanishes.

## Contents

* **Theorem 1.** Ω a domain of revolution in ℝ^d, d ≥ 3, over a planar domain G whose boundary is Lipschitz near Γ (any constant); h bounded and harmonic, h = 0 on U (all orbits over Γ), ∇h has the nontangential limit 0 on E ⊂ U with σ(E) > 0. Then h = 0. The function h need not be symmetric.
* **Theorem 2.** (a) Domains invariant under the rotations in two subspaces of dimensions d₁, d₂ ≥ 2. (b) Cylinders G × ℝ^m, h periodic in ℝ^m.
* An example of a domain whose boundary is nowhere flat (Section 1.2), so that no earlier theorem applies.

## Sources (md5)

| File in `targets/centres-revolution-positivity/` | md5 |
|---|---|
| `constructor_A.md`, Part B | 882c62336eaed83d30e9d772f83049b4 |
| `audit_hostile_A.md`, Part B (VALID WITH FIXES, B-1 to B-5) | 3378248c3d31871b71c82857998549cb |
| `blind_reconstruction_A.md`, B1 (PROVED, level 1) | 26692b0cc9def2f04ecd77b3defe7fd9 |

| Part of the paper | Origin |
|---|---|
| Lemma 2.1, Lemma 3.1, Lemma 4.1, Lemma 5.1, Proposition 6.1 | blind reconstruction, Steps 0, 1, 2, 3, 5 |
| Proposition 5.2 | blind reconstruction, Step 4, with a shorter proof that the limit function is real-analytic (restriction of a function that is harmonic in a larger ball) |
| idea of the whole proof, Theorem 2 | constructor, Part B; fix B-4 of the audit |

Fixes of the audit: B-1: the explicit factor ρ^k in Section 6. B-2: Proposition 5.2 (uniform exponential decay in place of dominated convergence). B-3: sawtooth domain with rectifiable boundary and connectedness of Ω in Section 6. B-4: d₁, d₂ ≥ 2 in Theorem 2(a). B-5: the unproved remark on cylinders is not in the paper.

## Not in the audited texts (please check)

1. Theorem 1 is stated for every planar domain G with a Lipschitz part Γ of the boundary, not only for Lipschitz domains G. The proofs are local near Γ; only the connectedness of G is used at the end. The hostile audit says that the proof is local.
2. The details of Theorem 2 (Section 7). The audit checked the statement (with B-4) and the two identities for the planar equations; the text of Section 7 is new.
3. The example in Section 1.2 and the sentence that in all earlier classes the boundary is nearly flat near almost every point of U (for quasiconvex domains this is `targets/lin-boundary-uniqueness`, items (ii), (iii)).

## What a paper auditor should attack first

1. Lemma 4.1: Riesz decomposition, the point x*, Harnack's inequality, the use of the differentiation theorem with balls whose radius depends on y.
2. Lemma 3.1: the maximum principle on the set D(4r₀), which need not be connected and whose boundary has points on the circle.
3. Proposition 5.2: uniform convergence, connectedness of the sphere for d = 3.
4. Proposition 6.1: that the domain D_X is contained in D and that F is continuous up to X.
5. Section 7.2: the harmonic measure in the planar set and Lemma 4.1 in ℝ^{m+2}.
6. The credits in Section 1.1.

## References

Checked on 29 December 2026: Crossref records of [AE], [AEK], [BLRR], [BW], [Cai], [Dah], [KN], [Lin], [LMNN], [Tol]; arXiv texts of [BLRR] (Remark 4.3.2), [CJPP], [JT], [QZ] (introductions), [Tol] (introduction); theorem numbers in [Mat] and [Pom] from texts that quote them or from the book. The page number of [Cai] (article 021502) is from the page of the journal.

No computation is used.
