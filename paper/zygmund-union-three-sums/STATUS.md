Curated by Paata Ivanisvili

# STATUS: paper/zygmund-union-three-sums

**Status: DRAFT, two paper audits pending**

"Zygmund's inequality for unions of spectra: sets with unique sums of three elements". Version 1.0, 30 December 2026, 03:31 PT. Problem N132 (stays PARTIAL). Target `targets/union-two-spectra-6`.

| | |
|---|---|
| Pages | 10, 12 references, `amsart` |
| `main.tex` | md5 `3c9b2269838e621ed5b0c1abb1c8dc8c` |
| `main.pdf` | md5 `faaf384ae8e7f1ad29398bf97e866260` (contains a time stamp, changes with every build) |

**What is new:** one B_3-set and one arbitrary set from Z_R (more generally, finitely many B_3-sets and one set from Z_R): a bound that depends only on mu(E), for ALL E of positive measure. **What stays open:** two sets that are both only in Z_R (already two B_2-sets), mu(E) <= 1/2.

## Sources
T1 = `n132_6B_audit_version.md` (md5 69b058e1b00b6295241e9277671cb207), T2 = `n132_B2new_audit_version.md` (f35d3f4a3950c35ae73df538a106e7ac), H1, H2 = hostile audits (ce8dfb65a15bfab328b55d4546a9d474, ae748cc5d0d521b602ceb4302c8ff736), B1, B2 = blind reconstructions, level 1 (a914a768a3b021542b162609df8728ce, 8ae78cd808cd15e83012764e468253d5), I = integrator (writer of this draft).
Quoted without proof: [Iv4, Lemma 2.2 with Lemma 2.1(b)], [Iv4, Theorem 8.1(a)], [Iv5, Theorem 1.2(b)] (only in Section 5), [Iv6, Proposition 5.1] (only for J >= 3), [Iv6, Corollary 1.4(a)] (one remark). [Iv2, Section 1.8] is quoted for an open question that Theorem 1.1 answers. All these papers are final.

## Who checked what
| Statement of the paper | Statement checked by | The proof that is printed | Printed proof read by |
|---|---|---|---|
| Theorem 1.1 | H2, B2 | B2, Section 3 (same plan as T2) | B2 (author), I |
| Prop. 3.1 | H2, B2 (T2 has 2N^{-1/2} in place of 2/N; H2 has 3/N) | B2 | B2 (author), I, small computer test |
| Lemma 4.1 and direct proof for J = 2 | H2 (own proof, H2 Section 3.2) | H2, written in full by I | H2 (author), I, small computer test |
| Prop. 5.1 (second route for J = 2) | H1 (own proof, Supplement S) | H1 | H1 (author, with computer tests), I |
| Theorem 1.2 | H1, B1 | B1, with the explicit threshold 1/2-c(R)^2/4 | B1 (author), I |
| Prop. 6.3 (known: Hare 1988, Theorem B) | H1, B1 | B1 | B1 (author), I |
| Prop. 1.3 | H1, B1 | B1 (avoids issue 2 of H1) | B1 (author), I |
| Theorem 1.4, Lemmas 7.1-7.3 | H1, B1 | B1 | B1 (author), I |
| Remark 7.4 | H1 | H1, written in full by I | H1 (author), I |
| Remark 8.1 | H2 (Section 5) | I | I |

So most printed proofs were read by two readers only (their author and I). **The two paper audits must check them line by line.**

## Points to attack first
1. Prop. 3.1: the list of hexagons (only two cyclic permutations), Case 2 (which five numbers determine a term), the lower bound of the eigenvalues of Z.
2. Section 4.1: order of the constants (eta_0 must not depend on L and R) and the use of S and -S.
3. Lemma 4.1: number of representations of r != 0, k; lower bound for the integral over E.
4. Section 5: the hypothesis of [Iv5, Theorem 1.2(b)] with D_0 = 0; the count of the quadruples in (c).
5. Prop. 6.3, Step 1 (the sum of |c(k)|) and Step 2; Section 6.3 (limit group).
6. Lemma 7.3 (one step of the descent) and the hereditary classes.
7. Credit: B_h-sets, cubes of Gram matrices, Hare, Mikheev. Only a short search was made.

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`: no errors, no warnings, no undefined references, no overfull boxes; all fonts Type 1.
