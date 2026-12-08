# Hostile audit — phi-symmetric-measures (P110-Q4 / N059)

Author: Curated by Paata Ivanisvili. Hostile auditor, first pass, 2026-12-08.
Audited version: `constructor_A.md` as of 2026-12-08 13:02 (file size 52297 bytes), with `NOTE.md` as of 13:03.
Source checked: `data/src/P110/main.tex` l. 828–842 (definition, example, expectation), 865–923 (commented passages),
880–1127 (JNT Lemmas 4.1–4.6 in the arXiv numbering), 1129–1162 (Prop. 4.7).
Scratch code: `code_hostile/`. Not read: `blind_reconstruction_A.md`, `blind_reconstruction_B.md`.

(Work in progress; sections are filled in incrementally.)

## 0. Verdict table (filled at the end)

## 1. Line-by-line checks

## 2. Numerics (evidence only)

## 3. Reading of the JNT expectation

## 4. Literature and novelty

### 4.1 Searches done (2026-12-08)
- Mattila, *Geometry of Sets and Measures*, Ch. 20 (full text located online; §20.5 and the chapter exercises read).
- Mattila, survey arXiv:2112.00540 (TeX source downloaded to `/tmp`; grep for "symmetric", "discrete", "lattice",
  "hexag").
- Villa, arXiv:1906.10866 (Rev. Mat. Iberoam. 37 (2021)); Villa, arXiv:1910.13747; Jaye–Merchán arXiv:1810.13272 and
  1810.13299; Jaye–Merchán, "The Huovinen transform and rectifiability of measures" (Adv. Math. 2022); a Kent State thesis
  on singular integrals and rectifiability (Ω-symmetric measures, types (A)–(F)); Jaye–Nazarov "Reflectionless measures
  I" (arXiv:1409.8556); Jaye–Nazarov P108 (`data/src/P108/main.tex`, smoothly reflectionless measures).
- Works citing JNT (OpenAlex W2595481468, `filter=cites:`; 9 records returned): Quantitative Reifenberg (1612.08052),
  two Dąbrowski–Tolsa papers on Riesz transforms and the Painlevé problem (2106.00680 and the 2026 memoir), Villa
  (1910.13747), the two Jaye–Merchán papers, Mattila's survey, two papers on parabolic / Heisenberg settings. All
  sources fetched were grepped for "discrete", "lattice", "hexag", "honeycomb", "triangular", "symmetric about each".
- Kirchheim–Preiss, "Uniformly distributed measures in Euclidean spaces", Math. Scand. 90 (2002) (text read: 1D
  classification, bounded planar classification; "A number of examples of such measures with unbounded support can be
  also constructed, but a general description has not been found yet" — no discrete planar example given).
- arXiv API full-text-abstract searches: "symmetric measures" AND discrete; "symmetric measure" AND lattice;
  "symmetric measures" in math.CA; honeycomb AND symmetric in math.CA; "uniformly distributed measures";
  reflectionless AND measures in math.CA; plus two 2026 preprints found this way (2609.32179, 2612.00068) — irrelevant.
- Web searches: "symmetric measures" discrete plane honeycomb; "discrete symmetric measures" characterization;
  honeycomb equilibrium for every radial pair potential; φ-symmetric measures follow-ups; Huovinen 1997 hexagonal net;
  energy minimization of periodic sets (Coulangeon–Schürmann); Gaussian core model and honeycomb.
- Not accessible: Mattila 1995 (Adv. Math. 115) original, Mattila–Preiss 1995 original, Huovinen 1997 thesis original,
  Hörmander ALPDO I (statement of Thm 4.3.3 checked from memory and secondary sources only, see §1.6).

### 4.2 Findings
- **Mattila's book, Ch. 20, Exercise 2** (verbatim from the text): "Let ν be a Radon measure on ℝ. Show that ν is
  symmetric if and only if either ν = cℒ¹ ..., or ν = cδ_x ..., or ν = Σ_{m∈ℤ}(aδ_{x+2my} + bδ_{x+(2m+1)y}) ...". So
  Theorem 1 for φ = χ (Mattila symmetry) is a textbook exercise (also Mattila 1995, Lemma 3.6, as recalled in the
  commented JNT passage TeX l. 914–921). **Exercise 3**: ν symmetric with 0 ∈ spt ν ⊂ {x_n ≥ 0} ⇒ spt ν ⊂ {x_n = 0}
  (the global half-space lemma, i.e. Lemma 2.6 with R = ∞, for Mattila symmetry). **Exercise 4**: a smooth curve Γ with
  H¹⌊Γ symmetric is a line.
- **Coulangeon–Schürmann, "Local energy optimality of periodic sets", Commun. Number Theory Phys. 15 (2021) 489–516,
  arXiv:1802.02072.** Theorem 4.3: a periodic set Λ is critical for all Gaussian potentials iff (1) "all non-empty shells
  Λ_x(r) for x ∈ Λ and r > 0 are balanced" and (2) a 2-design condition. Condition (1) is *exactly* Mattila symmetry
  (Corollary T.2(d)) of the counting measure of Λ. §6, Proposition 6.1: "Every non-empty shell Λ(r) and Λ_x(r) of
  Λ = D_n^+ forms a spherical 3-design" (hence is balanced), proved by the site-symmetry argument (the shells are fixed
  by the Weyl group W(D_n)); and "D_n^+ is a lattice if and only if n is even"; Remark 6.2: "For half-integral r the
  shells Λ_x(r) are not centrally symmetric". For odd n ≥ 3, D_n^+ = D_n ∪ (½𝟙 + D_n) is therefore a discrete
  Mattila-symmetric (counting) measure on ℝⁿ that is not point-symmetric about its points; for n = 3 it is the diamond
  structure. So **discrete symmetric measures outside 𝒥_n were already in the literature for every odd n ≥ 3** (in the
  energy-minimisation literature, without any reference to Mattila or JNT). Verified independently in §2 below.
- The planar honeycomb itself: no explicit statement found in the mathematical literature searched; it is the n = 2
  analogue of the diamond (site symmetry with no fixed vector), and its "force balance under every radial pair
  potential" is standard physics folklore (graphene). The weighted three-coset family μ_w: not found.
- No source found that connects such configurations to Mattila's symmetric measures, to the commented JNT question
  (TeX l. 865–871), or to the JNT expectation. Mattila's survey (2022) still says "up to discrete measures the symmetric
  measures were characterized" and gives no discrete example.
- The general-φ version of the 1D classification, Lemma T (Titchmarsh in log scale), Lemma 1.5 without growth, and
  Theorem P under Gaussian growth: not found.

## 5. Overall verdict
