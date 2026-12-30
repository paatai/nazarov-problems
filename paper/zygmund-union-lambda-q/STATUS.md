Curated by Paata Ivanisvili

# STATUS: paper/zygmund-union-lambda-q

**Status: DRAFT, two paper audits pending**

"Zygmund's inequality for unions of spectra: Λ(q)-sets and clusters". Version 1.0, 30 December 2026, 06:24 PT. Problem N132 (stays PARTIAL). Target `targets/union-two-spectra-7`.

| | |
|---|---|
| Pages | 9, 12 references, `amsart` |
| `main.tex` | md5 `32913abdc4b984f9ae57b7ac7c8b85f4` |
| `main.pdf` | md5 `859c03ca5ef07ea01b25aadc05482e9a` (contains a time stamp, changes with every build) |

**What is new:** for all E of positive measure, a bound for the union of one set from Z_R that is a Λ(q)-set, q > 6 (or a B_2-set with few proper relations), and one arbitrary set from Z_R. Theorem 1.4 joins clusters and special pairs for two spectra.
**What stays open:** two sets from Z_R, neither of which is a union of boundedly many such sets, and mu(E) <= 1/2; already two B_2-sets. In terms of Λ(q): the range 4 <= q <= 6.

**Why a separate paper:** the paper on B_3-sets (`zygmund-union-three-sums`) is final. The new theorem contains its main theorem, with a weaker rate in the main step, but not its other results.

## Sources
T3 = `constructor_B3.md` (md5 33014d78d5149ae507f9e0ba56c66251), H3 = its hostile audit (3ddcdb45eba6eeea85d3acd20d484463), B3 = blind reconstruction (e3c25bb9592a6d1e1dc8490d0f29fa28); TA = `constructor_A.md`, Section 8 (audited: 1d4207b103442ced3d9f48f25cb1a1a6), HA = its hostile audit (622141d1b6c7c22cc78aae1080e89da8), BA = blind reconstruction (b62c640d19e54695da458c79d5b77ab6); I = integrator (writer of this draft).
Quoted without proof, all from final papers: [Iv4, Lemmas 2.1(b), 2.2], [Iv6, Proposition 5.1], [Iv7, first part of Proposition 3.1, Lemma 4.1, formula (4.1)], [IvR, Section 9.1] (form of Bourgain's theorem). Bourgain's theorem is quoted.

## Who checked what
| Statement of the paper | Statement checked by | The proof that is printed | Printed proof read by |
|---|---|---|---|
| Theorem 1.1 with (i) | H3, B3 | kernel r^2 found by H3 (3.1) and B3 (2.4) independently; **written by I with one quantity Θ for (i) and (ii)** (H3, 3.3(b) suggests this) | I |
| Theorem 1.1 with (ii), J = 2 | H3, B3 (Corollary 11) | by I, through Θ (T3, H3, B3 use the older matrix with better powers of R) | I |
| Theorem 1.1 with (ii), J > 2, and sets of both kinds together | – | by I (immediate from Propositions 2.4, 3.1) | I |
| Prop. 2.4 | B3 (Prop. D) | B3 | B3, I |
| Prop. 3.1, Lemma 3.2(a) | H3 (3.1), B3 in another form | H3 | H3, I; computer tests by H3 and I |
| Lemma 3.2(b) | – (H3 names the case H = 0) | by I | I; computer test |
| Corollary 1.2 | H3 (remark, with one line missing) | by I (A_n in Z_4 with high probability) | I |
| Prop. 1.3 (q = 6) | H3 (3.2, own example) | H3; Step 4 (lift to Z) written out by I | H3, I; exact computer check by H3 (p <= 19) and I (p = 11, 13, 17) |
| Theorem 1.4 | HA (Theorem 15+, "needs its own check") | HA | HA, I |
| Corollary 1.5 with P empty, Corollary 6.1 | HA, BA | short, by I | I |
| Corollary 6.2, Section 7 | – | by I (immediate) | I |
| Remarks 4.1, 4.2 | H3; T3, H3, B3 (Theorem 7) | short, by I | I |

**So most printed proofs have one or two readers only. The two paper audits must check them line by line.**

## Points to attack first
1. Prop. 3.1, Step 3 (counting with R) and Step 4 (Cauchy-Schwarz with (3.4)); Lemma 3.2(b).
2. Order of the constants in Prop. 2.4: eta_0 must not depend on R and L.
3. Prop. 1.3: Step 1 (number of solutions), Step 3 (six solutions), Step 4 (lift).
4. Theorem 1.4: Hall's theorem, the use of Lemma 2.3(b) for both orders, choice of eps_1 and N.
5. Corollary 1.2: probability that a difference has five representations; form of Bourgain's theorem.
6. Section 7: exact statements on counterexamples. Credit: Bourgain, Rudin, Mikheev, Nazarov.

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`: no errors, no warnings, no undefined references, no overfull boxes.
