Curated by Paata Ivanisvili

# STATUS — paper/large-nodal-components-lower

Status: draft 1, before the paper audits (22 December 2026, 08:46 PT)

- Title: "Lower bounds for large nodal components of random spherical harmonics". 14 pages, 27 references, `amsart`.
- Problem N091 (Nazarov–Sodin 2010, Question 6.2), partial: lower bounds. Theorem 6 belongs to N093(a) (Nazarov–Sodin 2016, Section 1.1.3), a sufficient condition only.
- Targets: `large-components-lower` (Theorems 1, 2, 4, Corollary 3, Propositions 5, 7), `nodal-whole-plane` (Theorem 6: its Theorems A, B and the first half of D).
- **What stays open** is said in the abstract and in Section 1.8: no lower bound that tends to infinity is known without a hypothesis for any α < 1; the hypotheses (circuits, four arcs) are not known for f_n or for the random plane wave.

| File | md5 |
|---|---|
| `main.tex` (621 lines) | ddb3d7dc4558f168a6412a1c1a456213 |
| `main.pdf` (14 pages) | 22b6c04d23d9fc4db0934cfc5d9c48df |

Build: three runs of `TZ=America/Los_Angeles nice -n 5 pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no errors, no warnings, no undefined references, no overfull or underfull boxes. The paper relies on no computation, so there is no `code/`.

## Sources

| Short name | File | md5 |
|---|---|---|
| C | `targets/large-components-lower/constructor_A.md` (with the errata of 08:20 PT at the end) | f658aad5baea5a6f0f261868e5907eee |
| H | `targets/large-components-lower/audit_hostile_A.md` | c5009289be52f4c46a1479df57687110 |
| B | `targets/large-components-lower/blind_reconstruction_A.md` | bcc64d8f24a4f2d9f89b6173f8a72302 |
|  | `targets/large-components-lower/AUDIT.md` | ea94a33131207b324f3760fbf4d14196 |
| CW | `targets/nodal-whole-plane/constructor_A.md` | dd1e48067bf8e69eabe7354a9b0089b2 |
| HW | `targets/nodal-whole-plane/audit_hostile_A.md` | df5093e60133d0a7d0beba738fc85c5e |
| BW | `targets/nodal-whole-plane/blind_reconstruction_A.md` | 84159172a86065d233cf1ec2e6718f83 |
|  | `targets/nodal-whole-plane/AUDIT.md` | 5690dbd121f7c02e5b1ab0af093cc39b |

The author of this draft wrote H and recorded N091 (third reader of B). The other reports are not by him.

## Map: statements, sources, checks

"Both" = hostile audit and blind reconstruction.

| Paper | Source | Checked before |
|---|---|---|
| Theorem 1 (circuits) | C Theorem 1; proof along B Section 6 | both. The form without the factor K in the lower end ηr/C and in the condition on nr: proof in B Section 6, and H, "Optional" |
| Theorem 2, inequality (1.1) | C Theorem 2 = CW Theorem B on the sphere; proof along B Section 7 | both |
| Theorem 2, second part (1/(30τ)) | C Theorem 2, last statement | both; constants computed anew |
| Corollary 3(a) | C Corollary 4(a) | both; **the hypothesis on four arcs is stated in a simpler form (1/(30τ), one τ ≤ n^ε); three lines of proof** |
| Corollary 3(b) | C Corollary 4(b); B Section 8 | both, in the form that follows from Theorem 1 without the factor K |
| Theorem 4 (no hypothesis) | C Theorem 3; proof along B Sections 4, 5 | both |
| Proposition 5 (barrier) | C Proposition 5; zeros by Sturm's theorem as in B Section 9, two circles by the Gaussian correlation inequality as in C Section 8 | both |
| **Remark 1.1 (exponential error terms), Lemma 9.1, (9.1)** | B Section 10 | **one author and one reader (no gap found); see below** |
| Theorem 6 (plane) | CW Theorems A, B, D (first two statements) | both |
| **Remark 1.2 (random plane wave)** | new here: Theorem 1 and Theorem 4(a) pass to the local limit | **not checked before** |
| Lemma 2.1 (duality), Section 2.2 | standard; proof written for the paper | the statement: both |
| Lemma 2.2 (few modes) | B Section 2; **the constants 3, 1/16, 20(m+1), 15nρ were computed anew** | method: both |
| Lemma 2.3 (crossings are stable) | C Lemma 3.4, B Section 3 | both |
| Lemma 3.1, Proposition 3.2 (averages) | C Lemma 3.5, B Sections 2, 3 | both |
| Lemmas 4.1, 4.2 | B Section 4 (another proof than C Section 4) | both for the consequence; the proof of B was read by the author of H |
| Lemma 7.1 (chain of annuli) | C Section 7, CW Section 3, B Section 7 | both |
| Proposition 7 (two places) | C Proposition 6(b), B Section 3a | both; **the form for events is derived here from the form for functionals of few modes.** Not used in the paper |

## Points that a referee should check first

1. **Remark 1.1 and Section 9.** This is the only quantitative statement that rests on one check. It is stated as a remark for this reason, and the abstract does not mention it. If both paper audits confirm the proof, it can become a theorem. If not, delete Sections 1.4 and 9, the words "by Remark 1.1 … is sufficient" in Section 1.8, the mention in Section 1.6 and the reference [Bar98]; nothing else depends on it.
2. **Remark 1.2.** Passage to the local limit: convergence with first derivatives, almost surely regular and transversal zero set; limit superior of events.
3. **Lemma 2.2**, bounds (2.2) for k ≥ 1 and k = 0. A numerical check (n ≤ 640, thirteen values of k, all R in the range; evidence only) gave 0.31 ≤ μ_k(R)/R ≤ 0.61, against the claimed 1/16 and 3.
4. **Proof of Theorem 1**: G(x) has size Cη^{-2}, so the truncation error must be compared with η; the order of the constants C₁ and C.
5. **Lemma 7.1**: winding number of the glued curve, and the inclusions of the annuli.
6. **Section 1.8**: the exponents 3x/(2+x) (Theorem 1, x < 1) and x/(2+x) (Remark 1.1). The second one is in `AUDIT.md`; the first one is new here (one line: r = n^{-β}, η = n^{-x(1-β)}, β > x/(2+x), α > β + x(1-β)).
7. **Credit**, Section 1.6: Beliaev–Wigman for fixed R in Proposition 5; Eremenko–Jakobson–Nadirashvili for the invariant component and the antipodal pairs; Gandolfi–Keane–Russo for the box lemma; Pisztora and Antal–Pisztora for gluing by uniqueness.

## Corrections from the checks

- H F1: the four-arc inequality has its own proof (Section 7), no reference to the sheet N093.
- H F2: hypothesis ρ₂ ≤ π/2 in Lemma 2.3 and in the definition of observables.
- H F3: "diameter between cηr and Cr" in the abstract, not "about r".
- H F4: not needed; Theorem 1 and Corollary 3 hold for all K > 1 in the form given here.
- H F5: credit to Beliaev–Wigman and Nazarov–Sodin for Proposition 5.
- H F6: the comparison with percolation is stated for large τ only.
- H F7: the example with spanning trees says "few interfaces", so it includes even n; nothing is said about a shifted level.
- H F8 concerns the sheet only.
- H "Optional": used (Theorem 1 and Corollary 3(b) without the factor K).
- Record of N091: antipodal pairs for even n credited to Eremenko–Jakobson–Nadirashvili.
- HW F1–F8: box lemma credited; "ergodic", not "mixing", in Theorem 6. HW F9–F14 concern results that are not in this paper.

## Deviations from the reports

- Notation: a_n, a and "four arcs" in place of a₄ and "four arms"; N_n[ρ,ρ′]; the letter m is used for the number of modes in Sections 2, 3, 9, 10 and for the number of annuli in Theorems 2, 6 and Section 7.
- Not in the paper: C Lemmas 3.2, 3.3 (replaced by Lemma 4.1); CW Theorems C, E, G and the densities in D; the simulations of H and B.
- The upper bound of N091 is only cited ([N091], [NDB]).
