Curated by Paata Ivanisvili

# STATUS: paper/reflectionless-higher-codimension

Status: draft 1, before the paper audits

- Title: "Ahlfors–David regular reflectionless measures in codimension at least two". 22 pages, `amsart`, 36 references. Draft of 22 December 2026, 05:34 PT.
- Problems N051 and N052(b); both stay partial. Target: `targets/reflectionless-higher-codimension` (parts 1–3) and the second part of `targets/constant-potential-flat` (`constructor_A2.md`: uniform measures, pinching, conical measures).
- The question (is every n-AD-regular reflectionless measure flat?) stays open for 2 ≤ n ≤ d−2. The paper says so in the abstract, in Section 1.1 and in Section 1.7.

| file | md5 |
|---|---|
| `main.tex` | 3b7e3393ba3e3d3abb1ca33a76d35c85 |
| `main.pdf` (22 pages) | 62157426b9e3880ed5bcd7814897fccc |

Build: three runs of `TZ=America/Los_Angeles nice -n 5 pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no errors, no warnings, no undefined references, no overfull or underfull boxes. Only `main.tex` and `main.pdf` were copied here. The md5 of the PDF changes with every build. No proof uses a computation; there is no code.

## Sources

| file | md5 |
|---|---|
| `targets/reflectionless-higher-codimension/constructor_A.md` (with errata) | f3e1193f4bb7ba8812ba954b2bc41eb6 |
| `…/constructor_A2.md`, `…/constructor_A3.md` (with errata) | 5a130abf40dcb313fb4053147b4c9cbf, bf7083f3473bd26e261346e047b244c6 |
| `…/blind_reconstruction_A.md`, `…/blind_reconstruction_A2.md` | 3b515c8de2fe4e03f2dd819b9acf6901, 336421e2729f75ee770f61780a81d327 |
| `…/audit_hostile_A.md`, `…/audit_hostile_A2.md`, `…/AUDIT.md` | aeda554aed9857c67d5e91bd66410f3a, ac9154d05a49ae8b9eb8226025a2ecde, 941f47c939d9cbc0d45bd8679e62f269 |
| `targets/constant-potential-flat/constructor_A2.md` (with errata) | 8a74776d2369ea1cc04f96e28458adc6 |
| `targets/constant-potential-flat/audit_hostile_A2.md`, `…/blind_reconstruction_A2.md` | 329f3cb996a7b3b2cf0a7c4105ca00f0, 407290e9a9331c3a0cd817faa7b60161 |
| cited final papers: `paper/flat-reflectionless-measures/main.tex`, `paper/riesz-square-function/main.tex` | 78e1248686ea3304008118bb7c45750e, b8ca2dae8913cc8caa06d9163398a2be |

Theorem numbers quoted from the two final papers were read from the `.aux` files of their final versions. If one of them is revised, the numbers (F1)–(F7), Proposition 5.1 and Sections 1.5, 5, 8 have to be compared again.

## Statements, sources, checks

In the last column "both" means: hostile audit and blind reconstruction, both VALID. [P1], [P2] are the two blind reconstructions, [C1]–[C3] the constructor's files, [D] is `targets/constant-potential-flat/constructor_A2.md`.

| Paper | Source of the statement | Proof in the paper | Checks before the paper audits |
|---|---|---|---|
| Theorem 1 (pinching, uniform measures; all pairs) | [D] Theorem B; sheet N051, Theorem 3(ii) | [D] Section 4; the regularization is that of [P2] 5.1 | both (target `constant-potential-flat`) |
| Theorem 2(i) (planes) | [C1] Theorem 1 | [P1] Section 2 | both |
| Theorem 2(ii), case H^n(Y∩Σ) = 0, and H^n(A) ≤ C H^n(Y) | [C2] Theorem 11; [C1] Theorem 2 | [P2] Section 5 | both |
| Theorem 2(ii) for all Y (one inequality that contains both cases) | [P2] 6.3; remark on the sheet N051 | [P2] Section 5, without the condition on Y | **one check** (blind reconstruction), read by the recorder; complete proof in Section 3.3 |
| Theorem 2(iii) (no compact pieces) | [D] Theorem C; [C1] Theorem 2(i) | Lemma 3.2 and Theorem 2(ii) with Y = 0 | both |
| Theorem 3(i) (affine minorant) | [D] Theorem D(b); [C1] Theorem 5 | [D] Sections 6, 7; identity as in [P1] 6.2 | both |
| Theorem 3(ii) (cones) | [D] Theorem D(a) | [D] Section 7; J = 0 as in [P1] 6.3 | both |
| Theorem 3(iii) (∂[Σ] of locally finite mass) | [C1] Theorem 6(b) | [P1] Section 7 | both |
| Theorem 3(iv) (small singular part of each level) | [D] Theorem D(d), first case | [P2] Lemma 9.1 | both |
| Theorem 4(i) | [C2] Theorem 8(a) | [P2] 2.1–2.3 | both |
| Theorem 4(ii) | [C2] Theorem 8(c), planes; sheet N051, Theorem 5(i) | [P2] 2.4, at every scale | both for the statement at infinity; the **uniform form** (every x ∈ S, every r) follows from the same count of points and is new in this form |
| Theorem 4(iii) (curves) | [P2] Proposition 4.2; for points instead of curves [C2] Theorem 10, [C1] Theorem 7(b) | [P2] 4.1, 4.2 | curves: **one check** (blind reconstruction), read by the recorder |
| Theorem 4(iv) (components) | [C1] Theorem 7 | [P1] Section 8(a); components of S from the curves | both |
| Theorem 4(v) | [C2] Theorem 9 | [P2] Section 3 | both |
| Theorem 4(vi) | [C3] Theorem 12(a) | [P2] 9.1–9.3 | both |
| Theorem 5(i)–(iii) | [C2] Theorem 10 | [P2] Section 4; λ₀ > 0 from Lemma 5.5 | both |
| Theorem 5(iv) | [C3] Theorem 12(b) (not on the sheets) | [P2] 9.4 | both |
| Proposition 2.1 (potential, all n) | [D] Lemma 2.1; [P1] 1.2–1.4 | new wording: formula (2.3) without the auxiliary vector A | both for the content; the wording is **new** |
| Lemmas 2.2, 2.3 (regular points) | [D] Lemma 2.2; [P1] Lemma 1.3 | after Lemma 5.1(a)–(e) of the paper on codimension one | both for the content |
| Lemma 2.4 | [P1] Proposition 7.2; [P2] 2.3, 6.4 | same | H^n(S) = 0 for all pairs: [P1], read by the recorder, on the sheet N051; (ii) for all pairs: [P2] 6.4 |
| Lemma 2.5, Lemmas 3.1–3.3 | [P1] (7.1), Lemma 3.1; [P2] Lemmas 1.1, 9.1 | same; Lemma 3.2 is one common form of the three cutting arguments | both for the content |
| Proposition 3.4, Proposition 3.5 | [C1] Theorems 3, 4 | [P1] Sections 4, 5 | both |
| Lemma 5.2, Lemma 5.3, Lemma 5.4 | [D] Lemmas 6.1, 6.2, 7.1, 7.2 | [D] and [P1] 6.2, 6.3 | both |
| Lemma 5.5 | [P1] Lemma 6.3 and Section 8(b) | same | both for the content |
| Section 8 (pairs that are not good) | [P1] 7.4, end | read off from the proofs | one check; remark on the sheet N051. That it also covers Theorem 5(i), (ii), (iv) was checked only by the writer |

Fixes demanded by the hostile audits and where they are: F1 (stronger form) Theorems 1 and 3; F2 (definition of the mass of ∂[Σ]) Sections 1.4 and 6.1; F3 (credits for subharmonicity) Section 1.5; F4 (half-space) sentence after Proposition 3.5; F5 (H^n(S) = 0 not new) Section 1.5; F7 (references on chains) Section 2.5; F8, G3 (hypotheses on Y) Theorem 2(ii); G1 (credits for the dimension argument) Section 1.5; G4 (no "equivalence") Theorem 5; H1, H3 (λ₀ defined only if a non-flat measure exists) Theorem 5. G2, G5, G6, H4, H6 concern proofs that are not used.

## Not in the paper
- Proposition 13 of part 3 (slopes of u on S at typical points): both checks, but auxiliary and of a known type.
- The robust form of Theorem 3(i) with an error ε|y−x| ([P1] 10.1), the integral-geometric measure ([`audit_hostile_A.md`] Section 8), the contact set ([P2] 6.2), products ([P2] 11.4), ξ = 0 for all pairs ([P2] 11.5): one check only.
- The larger range of pairs of `targets/riesz-null-forms-integer`: it uses another kernel, whose form at a single point x is not computed here (Section 8 of the paper).

## Points a referee should check first
1. Section 3.3, Step 2: the slices of the minimizing chain by the distance from the tangent plane, and the case that Y meets Σ (general form of (1.5)).
2. Proposition 2.1: independence of G in (2.3), the bound for V(δ), and the signs in (2.4), (2.5) and Lemma 5.2. (Scratch check by the writer, not used in the paper: for n = 2, d = 3, a flat measure and a base point off the plane, the identity in the proof of Lemma 5.2 holds up to 6·10⁻¹¹.)
3. Lemma 5.3: absolute convergence and the value J = 0.
4. Lemma 6.1: vanishing of the slices by u; Proposition 6.2: blow-ups at typical points of β.
5. Lemma 7.1(i) and Lemma 7.2: singular points of a limit are limits of singular points.
6. Theorem 4(ii) in the uniform form; Section 7.4: λ₀ > 0 and the limits of the polygons.
7. Citations used in proofs: Kirchheim–Preiss, Theorem 1.4; Fleming 1966, (7.4)–(7.6), (10.1); Federer 4.5.6, 4.5.11, 2.10.25; equality in the monotonicity formula of Alt, Caffarelli and Friedman; `riesz-square-function`, Corollary 1.3, Proposition 5.2, (5.10).

Bibliographic data: all journal articles were compared with Crossref on 22 December 2026; arXiv numbers as on the sheets N051, N052 and in the two final papers. The sentence on the maximum principle for 1 ≤ s < d−1 (Section 1.5, Eiderman–Nazarov 2018) follows the final paper `paper/riesz-max-principle`.
