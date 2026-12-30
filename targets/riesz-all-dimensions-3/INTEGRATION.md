Curated by Paata Ivanisvili

# INTEGRATION — family N041, N045, N050, N055, N058, N060 (targets `riesz-all-dimensions-3` and `riesz-all-dimensions`)

Integrator's notes for the coordinator, 29 December 2026, 21:06 PT. Repository state used: 258eb59da. No git command that writes was run; `problems.yaml` and the catalogue were not edited.

**Result in one paragraph.** Five sheets have short new items, one new paper (29 pages, draft, paper audit pending) has the complete proofs. All six problems keep their status: N041, N045, N050, N055, N060 stay partial, N058 is not changed. No new pair (s,d) of N041, N045, N050 is settled. The largest step is in N055: for sequences of radii the exponent s/2 + ε now holds for all s > 2 in every dimension; only s = 2, d ≥ 4, remains there. The question as printed (all large R) stays open.

## 1. What each sheet got

| Sheet | New | Not answered |
|---|---|---|
| N041 | (from C) no reflectionless measure of finite Wolff energy; failure of the conjecture gives a random reflectionless measure. (from A2) two inequalities for all pairs with s ∉ ℤ: packing condition for dense balls with few light balls; force at one scale | the open pairs d ≥ 58, s > 14, d−s > 14 |
| N045 | (from C, A) restrictions on counterexamples; the growth bound is needed at small and at large scales. (from A2) light balls are frequent | the same pairs |
| N050 | (from A2) flatness at one scale, all 1 ≤ n ≤ d. This sheet was not in the first version | the open pairs d ≥ 60, … |
| N055 | (from C) growth along a sequence of radii, all s > 2; infinite Wolff energy. (from A2) one sentence on light balls | all large R; s = 2, d ≥ 4, for sequences |
| N060 | (from A) item (34), two orthogonal hyperplanes; (from C) item (35), infinite Wolff energy | the full description |
| N058 | nothing: none of the texts gives a direct proof of an implication between the operators | – |

A2 does not concern N060, because for d−1 < s < d there is no nonzero nice reflectionless measure.

## 2. Proposed fields for `problems.yaml` (complete new texts)

The fields that are not named stay as they are. `target`: no change (the new targets can be added if the field takes a list).

### N041

`our_status`:

> verified (passed hostile audit and blind reconstruction) — partial: the conjecture is proved in ℝ^d for all non-integer s ∈ (1, d) if d ≤ 57, and in every dimension if s ≤ 14 or d − s ≤ 14 (and for some further pairs). For these pairs the boundedness of the s-Riesz transform in L²(μ), μ non-atomic, implies the Wolff energy bound for every cube, and γ_(s,+)(E) ≤ C · C_(2(d−s)/3, 3/2)(E) for every compact set E; so all seven formulations on the sheet are answered. The proof is an exact identity that writes the L²(μ) norm of the s-Riesz transform of μ as a sum of non-negative square functions. The simplest form of the identity works for d ≤ 11 or min(s, d − s) ≤ 3; for the other pairs a kernel is added that does not change the triple integral (rational functions of the squared distances with positivity proved in exact arithmetic for some odd s, integration over additional variables, and a Fourier transform that exchanges s and d − s). New for 1 < s < d − 1 as far as we can tell; known before for s < 1 (Mateu–Prat–Verdera) and for d − 1 < s < d (Jaye–Nazarov–Reguera–Tolsa). Open: d ≥ 58, s > 14 and d − s > 14 (some of these pairs are also settled). The method cannot cover all pairs: if s ≥ 62 and d − s ≥ 36, or s ≥ 32 and d − s ≥ 60, the only positive semi-definite form of this kind is the trivial one (proved with exact certificates); adding a non-negative function of three points to the identity never helps; and for these pairs the symmetry, the positivity and the growth of the pair and triple correlations of a measure alone do not bound the oscillation of the density; this is no evidence against the conjecture. Facts for all pairs (29 December 2026; none of them settles a new pair): every nonzero reflectionless measure has infinite Wolff energy; if the bound of the Wolff energy ∫W^μdμ by the Riesz transform fails for a pair, then there is a random reflectionless measure whose law is invariant under dilations and under change of the base point, with the weight (density)²; for non-integer s the part of the Wolff energy that comes from dense balls with few light balls inside is bounded by the Riesz transform; and a finite measure with growth s at all scales r ≥ 1 has a force at the scale 1 if its dimension at this scale is at least s − δ. An earlier verified result stays on the sheet: for every 0 < s < d the bound holds for balanced measures on Cantor-type sets in which every cell has many well-separated children. If not only the Riesz transform but all operators with homogeneous odd kernels of degree −s (or suitable finitely many of them) are bounded, the Wolff energy bound holds for every d and every non-integer s ∈ (1, d) (N056); this does not decide the question about the Riesz transform alone

`short_title`: no change.

`solution_refs`/`status_refs`: no change.

`papers`: riesz-square-function, reflectionless-all-dimensions (the last one is new).

### N045

`our_status`:

> verified (passed hostile audit and blind reconstruction) — partial: proved in ℝ^d for all non-integer s ∈ (1, d − 1) if d ≤ 57, and in every dimension if s ≤ 14 or d − s ≤ 14 (and for some further pairs). For these pairs a finite measure μ with ℋ^s(supp μ) < ∞ is zero if it has growth μ(B(x, r)) ≤ Λr^s and a bounded s-Riesz transform on L²(μ), or if its s-Riesz transform is a bounded function; so both forms of the problem are answered. The proof is an exact identity that writes the L²(μ) norm of the s-Riesz transform of μ as a sum of non-negative square functions (sheet of N041); this gives finite Wolff energy, hence zero s-density almost everywhere. No maximum principle is used. New for 1 < s < d − 1 as far as we can tell. Open: d ≥ 58, s > 14 and d − s > 14 (some of these pairs are also settled). The method cannot cover all pairs: if s ≥ 62 and d − s ≥ 36, or s ≥ 32 and d − s ≥ 60, the only positive semi-definite form of this kind is the trivial one (proved with exact certificates); adding a non-negative function of three points to the identity never helps; and for these pairs the symmetry, the positivity and the growth of the pair and triple correlations of a measure alone do not bound the oscillation of the density. Restrictions on a counterexample, for all pairs (29 December 2026; no new pair is settled): it gives a nonzero reflectionless measure ν with ν(B(x, r)) ≤ r^s for all balls, and every such ν has infinite Wolff energy and, for s > 2, mass at least R^(s/2+ε) in B(0, R) for a sequence of radii R; and near small dense balls around almost every point of the given measure a positive proportion of the smaller balls is light, a quantitative form of the theorem of Vihtilä. An earlier verified result stays on the sheet: for every 0 < s < d the statement holds for balanced measures on Cantor-type sets in which every cell has many well-separated children, also when the lower density vanishes everywhere. If not only the Riesz transform but all operators with homogeneous odd kernels of degree −s (or suitable finitely many of them) are bounded, then μ = 0 for every d and every non-integer s ∈ (1, d) (N056); this does not decide the question about the Riesz transform alone

`short_title`: no change.

`status_refs`: there is none now; possible new entry

```yaml
  - label: M. Vihtilä, Proc. Amer. Math. Soc. 124 (1996); for non-integer s the lower density vanishes almost everywhere if the Riesz transform is bounded (used here)
    url: https://doi.org/10.1090/S0002-9939-96-03522-8
    locator: main theorem
```

`papers`: riesz-square-function, reflectionless-all-dimensions (the last one is new).

### N050

`our_status`:

> verified (passed hostile audit and blind reconstruction) — partial: the answer is yes for all integers 1 < n < d − 1 if d ≤ 59, and in every dimension if n ≤ 14 or d − n ≤ 14 (and for some further pairs). For these pairs every ℋⁿ-measurable set E ⊂ ℝ^d with 0 < ℋⁿ(E) < ∞ whose n-Riesz transform is bounded on L²(ℋⁿ|E) is n-rectifiable, without any assumption on the lower density. The proof bounds a square function by the Riesz transform through an exact identity (sheet of N041), and then uses theorems of Jaye–Nazarov–Tolsa, Edelen–Naber–Valtorta and Azzam–Tolsa. It does not use the solution of N046 (AD-regular measures, all pairs). New for 1 < n < d − 1 as far as we can tell. Open: d ≥ 60, n ≥ 15 and d − n ≥ 15 (some of these pairs are also settled; the first open ones are d = 60, n = 18, 20, …, 42), and there, by the solution of N046, only sets whose lower density vanishes almost everywhere. The method cannot cover all pairs: if n ≥ 62 and d − n ≥ 36, or n ≥ 32 and d − n ≥ 60, the only positive semi-definite form of this kind is the trivial one (proved with exact certificates); adding a non-negative function of three points to the identity never helps; and for these pairs the symmetry, the positivity and the growth of the pair and triple correlations of a measure alone do not bound the oscillation of the density. At a single scale flatness holds for all 1 ≤ n ≤ d (29 December 2026): let a random measure look the same from all its points and have growth n at all scales r ≥ 1; if it has no force at the scale 1 (∫y·exp(−|y|²/2)dν(y) = 0) and its mean density does not decrease there, then it is a multiple of ℋⁿ on an n-dimensional subspace. This does not settle a new pair (n, d)

`short_title`: no change.

`solution_refs`/`status_refs`: no change.

`papers`: riesz-square-function, reflectionless-all-dimensions (the last one is new).

### N055

`our_status`:

> verified (passed hostile audit and blind reconstruction) — partial: the answer to Question 10.4 of Jaye and Nazarov is yes for 1 < s < (1 + √97)/6 ≈ 1.808, for 2 < s < (1 + √17)/2 ≈ 2.561, and, if d ≤ 11, for 3 < s < (5 + √217)/6 ≈ 3.288: every nonzero measure μ on ℝᵈ with μ(B(x, r)) ≤ Λrˢ that is reflectionless for the s-Riesz transform satisfies μ(B(0, R)) ≥ R^{s/2+ε} for all large R, with some ε = ε(s) > 0. (For 1 < s < 4/3 + η_d there is no such measure, see N052.) More precisely, let s ∈ (1, d − 1) be not an integer, k = ⌈s⌉, and s ≤ 3, or s ≥ d − 3, or d ≤ 11. Then R^{−g}μ(B(0, R)) → ∞ for every g < 2k/(3s + 3 − 2k), and limsup R^{−g}μ(B(0, R)) = ∞ for every g ≤ 2k/3. Moreover, for every s ∈ (1, d − 1), integer or not, limsup R^{−g}μ(B(0, R)) = ∞ for every g < s − 1 if s ≤ 5, or s ≥ d − 3, or d ≤ 19; for every g < 4 + ε′ with some ε′ = ε′(d, s) > 0 if s > 5; and for every g < (s + 1)/2 if s ≥ 3 and s ≥ d − 7. In every dimension, for all s > 2, limsup R^{−g}μ(B(0, R)) = ∞ for every g < g_s with g_s = s − 1 (s ≤ 5), (s + 3)/2 (5 < s < 7), (3s − 1)/4 (s ≥ 7) (29 December 2026; for all g < min(4, s − 1), s < 7, and all g < (s + 1)/2, s ≥ 7, both checks are done; the larger exponents for s > 5 have passed the hostile audit only). So along a sequence of radii the exponent s/2 + ε is reached for all s > 1 except s = 2 (d ≥ 4). Every nonzero reflectionless measure, with or without a density bound, has infinite Wolff energy ∫∫(μ(B(x, r))/r^s)²(dr/r)dμ(x), for all 1 < s < d. The results on sequences of radii are proved by testing the equation with the fields |x − p|^{−κ}(x − p); in the limiting case κ = s − 1 the positivity of the quadratic form that results is a theorem of Eilertsen (2001) for s ≤ 5 and for s ≥ d − 3, and the way in which the form is diagonalized is his, too. New as far as we can tell: the results on reflectionless measures, and the ranges beyond Eilertsen’s. The results for all dimensions use a stronger fact: for κ = (s + 1)/2, s ≥ 7, the form is positive on positive measures in every dimension, although it is indefinite on signed measures. Earlier result for every s ∈ (1, d − 1), integer or not: μ(B(0, R)) ≥ cR^b for all large R, for every b < (s − 1)/(s + 3) if s ≤ 2 and for an explicit b(s) > 0 if s > 2, with a uniform constant if μ(B(0, 1)) ≥ 1; and a part of μ that is isolated by an empty annulus is light and nearly flat. Open: the exponent s/2 + ε for all large R for the other s, in particular for all integers s; the same along a sequence of radii for s = 2 (d ≥ 4); the strong form μ(B(0, R)) ≥ cRˢ

`short_title`:

> Nonzero reflectionless measures for the s-Riesz transform: mass at least R^(s/2+ε) in B(0,R) for 1 < s < 1.808 and 2 < s < 2.561, for a sequence of radii for all s > 2, and a power lower bound for every s > 1

`status_refs`: keep the present entry and add

```yaml
  - label: P. Balodis, A. Córdoba, Adv. Math. 214 (2007); a quadratic form with the Riesz transform and a radial weight that is positive on functions of constant sign and indefinite on all functions (related, another kernel)
    url: https://doi.org/10.1016/j.aim.2006.07.021
    locator: Introduction
```

`papers`: reflectionless-cubic-identity, reflectionless-growth, reflectionless-all-dimensions (the last one is new).

### N060

`our_status`:

> verified (passed hostile audit and blind reconstruction) — partial: the reflectionless measures for R^s, s ∈ (d−1, d), are much richer than the three examples of the source (Lebesgue measure, one hyperplane, equally spaced hyperplanes), which the source lists without conjecturing that the list is complete; the full description remains open. The measures invariant under all translations parallel to a hyperplane are the products m_{d−1} ⊗ ν, and for them the question is equivalent to a one-dimensional one for ν with the kernel sign(t)|t|^(−β), β = s − d + 1, in which an atom does not act on itself. (1) Locally finite families of parallel hyperplanes with a constant weight on each: for every sequence of positive weights w_0, w_1, … with infinite sum there are positions p_0 < p_1 < … → ∞ such that ν = Σ w_j δ_{p_j} is reflectionless; they are unique up to a translation and a dilation and depend continuously on the weights; if the sum is finite, there are none. For sequences infinite on both sides, with infinite sum on each side, such positions exist, and they are unique in the same sense if w_n/(w_0 + … + w_n) → 0 on both sides, for instance if the weights are bounded above and below; periodic weights force periodic positions. With equal weights there are, up to similarity, exactly three reflectionless locally finite families: one hyperplane, the equally spaced family, and one family that is infinite on one side only. (2) Arbitrary masses on a half-line: the ordered masses of ν (any family of atoms, which may accumulate, and a non-atomic part), with infinite total mass, can be prescribed arbitrarily, and behind two isolated atoms they determine ν up to a translation and a dilation. (3) Structure of every reflectionless ν: each atom is an isolated point of the support, the non-atomic part has a density, the interaction energy is locally finite, and every bounded gap of the support has an atom at an endpoint; full support forces ν = c dt, support [0, ∞) forces ν = c t^(β/2) dt; ν is characterized by a minimum property of the energy in windows and, unless it is a single atom, determined by its restriction to the complement of any compact set. The periodic ones are the minimizers of an interaction energy among monotone rearrangements, and their supports can be nowhere dense. (4) Growth on a half-line: mass o(R^(1+β/2)) in [0, R] forces a single atom; half-line sequences as in (1) with w_n/(w_0 + … + w_n) → 0 have mass that is regularly varying with index 1 + β/2. (5) Not product measures: for every λ > 1 there is exactly one exponent κ (in an explicit interval) for which Σ_j λ^(jκ) σ_{λ^j}, a sum of surface measures of concentric spheres, is reflectionless; the growth exponents of these measures fill (d, d + β). (6) Continuous fields, for all measures and not only products: if the field of a reflectionless μ ≠ 0 is continuous and bounded, then μ = c m_d; if it is continuous and satisfies a growth condition for the stable process of index d + 1 − s, or if it is continuous and μ is homogeneous, then μ is c m_d or the image of c (x_d)_+^(β/2) dm_d under a rigid motion. (7) Two orthogonal hyperplanes L_1, L_2: for exactly one s in (d − 1, d), s = d − 1 + 0.42505…, the measure dist(x, L_1 ∩ L_2)^(s−d+1)(ℋ^(d−1)|L_1 + ℋ^(d−1)|L_2) is reflectionless; it is homogeneous and not a product measure. (8) Every nonzero reflectionless measure has infinite Wolff energy. New as far as we can tell. Classical ingredients: t^σ is σ-harmonic on the half-line; the uniform boundary Harnack principle for α-harmonic functions (Bogdan, Kulczycki, Kwaśnicki 2008); one-dimensional energies are convex along monotone maps (McCann); comparison of forces at an extremal gap (Georgakopoulos–Kolountzakis 2017, for equal particles). Open: an explicit full description, also for product measures; uniqueness for two-sided sequences with dominating weights and for general masses on a half-line; whether full support forces Lebesgue measure for measures that are not product measures and have a discontinuous field; the structure of the measures that are not product measures: by (6) their field is discontinuous or violates the growth condition. Items (1) and (2) are not in the paper; items (7) and (8) are in the paper reflectionless-all-dimensions.

`short_title`: no change.

`solution_refs`/`status_refs`: no change.

`papers`: reflectionless-products, reflectionless-all-dimensions (the last one is new).

## 3. Lines for `catalog/openness/B_riesz.md`

One line at the end of each block; the time is that of this file, please replace it by the time of the merge.

**P053-Q1 / P083-Q1 / … (N041):**

- 2026-12-29, 21:06 PT: literature status unchanged (STILL OPEN). **Facts for all pairs, by this project; no new pair** (hostile audits and blind reconstructions VALID; `targets/riesz-all-dimensions-3/AUDIT.md`, `targets/riesz-all-dimensions/AUDIT.md`): a nonzero reflectionless measure has infinite Wolff energy; if the bound of \(\int W^\mu d\mu\) by the Riesz transform fails for \((s,d)\), there is a random reflectionless measure whose law is invariant under dilations and change of the base point with the weight (density)\(^2\). For \(s\notin\mathbb Z\): the dense balls with few light balls inside satisfy a packing condition with the constant \(C\int|R^s\mu|^2d\mu\) (this form: one audit and one more reader), and a finite measure with growth \(s\) at all scales \(\ge1\) has a force at the scale 1 if its dimension there is at least \(s-\delta\). Open pairs as before.

**P075-Q1 / P092-Q1 (N045):**

- 2026-12-29, 21:06 PT: literature status unchanged (STILL OPEN). **Restrictions on counterexamples, all pairs, by this project; no new pair** (hostile audits and blind reconstructions VALID; same records): the reflectionless measures that a counterexample gives (Jaye–Nazarov, arXiv:1309.6661) have infinite Wolff energy and, for \(s>2\), mass at least \(R^{s/2+\varepsilon}\) in \(B(0,R)\) for a sequence of radii; in the counterexample itself light balls have a positive frequency near small dense balls around almost every point (quantitative form of Vihtilä's theorem). Open pairs as before.

**P086-Q1 (N050):**

- 2026-12-29, 21:06 PT: status unchanged. **Flatness at one scale, all \(1\le n\le d\), by this project** (hostile audit and blind reconstruction VALID; `targets/riesz-all-dimensions/AUDIT.md`): a random measure that looks the same from all its points, has growth \(n\) at the scales \(\ge1\), no force at the scale 1 and a mean density that does not decrease there, is a multiple of \(\mathcal H^n\) on an \(n\)-plane. It says nothing on the Riesz transform of the open pairs.

**P104-Q3 (N055):**

- 2026-12-29, 21:06 PT: status unchanged (STILL OPEN). **All \(s>2\) in every dimension, for a sequence of radii, by this project** (hostile audit and blind reconstruction VALID; `targets/riesz-all-dimensions-3/AUDIT.md`; sheet N055): \(\limsup_{R\to\infty}R^{-g}\mu(B(0,R))=\infty\) for every nonzero nice reflectionless \(\mu\) and every \(g<g_s\), \(g_s=s-1\) (\(2<s\le5\)), \(\frac{s+3}2\) (\(5<s<7\)), \(\frac{3s-1}4\) (\(s\ge7\)); the exponents above \(\min\{4,s-1\}\) (\(s<7\)) and \(\frac{s+1}2\) (\(s\ge7\)) have passed the hostile audit only. Since \(g_s>\frac s2\), only \(s=2\), \(d\ge4\), remains for sequences of radii. Also: every nonzero reflectionless measure has infinite Wolff energy, all \(1<s<d\), no density bound assumed. Question 10.4 asks for all large \(R\) and is not affected.

**P111-Q2 (N060):**

- 2026-12-29, 21:06 PT: status unchanged (STILL OPEN). **Two additions by this project** (hostile audits and blind reconstructions VALID; sheet N060, items (34), (35)): for exactly one \(s\in(d-1,d)\), \(s=d-1+0.42505\dots\), the measure \(\operatorname{dist}(x,L_1\cap L_2)^{s-d+1}(\mathcal H^{d-1}|_{L_1}+\mathcal H^{d-1}|_{L_2})\) on two orthogonal hyperplanes is reflectionless (for \(d\ge3\) by a short product argument with one reader); every nonzero reflectionless measure has infinite Wolff energy.

**P092-Q2 / P104-Q1 (N052), only if you want a line there:**

- 2026-12-29, 21:06 PT: status unchanged (PARTIALLY SOLVED). **Properties of every nonzero nice reflectionless measure, all \(1<s<d\), by this project** (`targets/riesz-all-dimensions-3/AUDIT.md`, `targets/riesz-all-dimensions/AUDIT.md`): infinite Wolff energy; light parts lie near subspaces of dimension at most \(s+1\); if it is homogeneous with maximal density at its vertex, it is flat; for \(s\notin\mathbb Z\) near every dense ball, at every scale, a positive proportion of the smaller balls is light.

## 4. Files (all paths relative to `EX/integration/n041/` and to the repository)

| File | State |
|---|---|
| `problems/N041-mateu-prat-verdera-conjecture-for-non-integer-s/problem.tex`, `problem.pdf` | changed |
| `problems/N045-unboundedness-of-the-s-riesz-transform-of-s-dime/problem.tex`, `problem.pdf` | changed |
| `problems/N050-rectifiability-from-a-bounded-n-riesz-transform/problem.tex`, `problem.pdf` | changed |
| `problems/N055-growth-at-infinity-of-nonzero-reflectionless-mea/problem.tex`, `problem.pdf` | changed |
| `problems/N060-full-description-of-reflectionless-measures-for/problem.tex`, `problem.pdf` | changed |
| `paper/reflectionless-all-dimensions/main.tex`, `main.pdf`, `STATUS.md` | new |
| `targets/riesz-all-dimensions-3/AUDIT.md` | new |
| `targets/riesz-all-dimensions/AUDIT.md` | new |
| `INTEGRATION.md`, `SHEET_READY.txt` | new, for the coordinator |

To be copied by the coordinator into the two target folders (they do not exist in the repository yet): the constructor texts, the statements for the blind readers, the audits and the blind reconstructions, with the names given in the AUDIT.md files. Before copying, check the first lines and the names in them against the project's rules.

md5 of the sheets and of the paper:

| file | md5 |
|---|---|
| `problems/N041-mateu-prat-verdera-conjecture-for-non-integer-s/problem.tex` | fa5fb0606155dc6df5a54ef0e13d208d |
| `problems/N045-unboundedness-of-the-s-riesz-transform-of-s-dime/problem.tex` | 307464e063807f1ff6ae2f4bdaabd2c1 |
| `problems/N050-rectifiability-from-a-bounded-n-riesz-transform/problem.tex` | c54417b6b58156fe49542ca7efd0d0bc |
| `problems/N055-growth-at-infinity-of-nonzero-reflectionless-mea/problem.tex` | 422d593b55a52099c006b0ac629d55c1 |
| `problems/N060-full-description-of-reflectionless-measures-for/problem.tex` | ca4f938c29d8de625d6f087d7a1b84b1 |
| `paper/reflectionless-all-dimensions/main.tex` | cf87ff32ddaf8a6b7f750aca744bbc0c |

## 5. Notes for older papers (not carried out; each needs your decision)

1. **`paper/reflectionless-growth`, version 3 (final), Remark 14.22(b).** It says: "So for s > 8 and large d the fields X_p do not give an exponent above s/2." This is right for the method of that paper, which needs the form to be positive for signed measures. For positive measures it is no longer the last word. Proposed dated note after Remark 14.22: "*Note added on 29 December 2026.* The form Q_p with κ = (s+1)/2, s ≥ 7, is positive on positive measures in every dimension, although (14.2) fails. So the fields X_p do give exponents above s/2 for every s > 2 and every d, see the companion paper *Reflectionless measures for Riesz transforms in all dimensions*, Theorems 1.2 and 1.3. Along a sequence of radii only s = 2, d ≥ 4, remains open." The same note fits the sentences on the open range 8 < s < d−7 in Section 1.7 ("Scope") and in Problem 2 of Section 13.
2. **`paper/riesz-square-function`, note in Section 1.8, and the sheets of N041 and N045.** The note and Theorem 1.2(b) of `paper/square-function-riesz-all-odd-kernels` say "all pairs with d ≤ 58"; the sheets and `targets/riesz-null-forms-integer/AUDIT.md` say "d ≤ 57" for non-integer s. The new paper and the new sheet texts use d ≤ 57. If d ≤ 58 is on record, the sheets of N041 and N045 (range, "open: d ≥ 58") could be updated; this is not part of this integration.
3. **`paper/reflectionless-products` (N060).** A dated note could mention the measure on two orthogonal hyperplanes as a further example that is not a product measure (new paper, Theorem 1.6(b)).
4. **N052, proposed sentence for the sheet** (N052 was not in the task): "For all 1 < s < d a nonzero reflectionless measure, nice or not, has infinite Wolff energy. If it is nice, its light parts lie near subspaces of dimension at most s+1, and it is flat if it is homogeneous with maximal density at its vertex. For s not an integer near every dense ball, at every scale, a positive proportion of the smaller balls is light (problem N045). By compactness, in question (a) it is enough to exclude measures whose Gaussian density has a maximum over all points and scales."

## 6. Deviations from the audited texts

They are listed in the two AUDIT.md files and in the table "Map, and who checked what" of `paper/reflectionless-all-dimensions/STATUS.md`. The most important ones: Theorem 1.3(b) without computer (constant not explicit); Theorem 1.1 without "Λ-nice"; Theorem 1.7 in the packing form of the auditor; Theorem 1.8 through the common form of A2 and of constructor B; the products in Theorem 1.6(b); Remark 3.5 (larger range of κ, from the blind reader).

From the first list of the task: Theorems 2, 5 and 6 of text A are not in the paper (F10: (MD) is no new reduction). `CPLUS_AND_T_FALSE.md` is not mentioned in the sheets or in the paper.

## 7. Open points

1. **Paper audits.** The paper needs two readers who did not take part. The integrator was the hostile auditor of text C.
2. **Second check** of the exponents above min{4, s−1} (5 < s < 7) and above (s+1)/2 (s ≥ 7) in N055. The blind reader's Theorem D gives all g < κ, where κ is the exponent of the field in the virial inequality. The new step is a lower bound for the energy in large balls (Section 5.3 of the paper). A short task for a blind reader: "Let s > 2, let κ be as in Theorem 1, and let μ ≠ 0 be nice and reflectionless with μ(B(0,R)) ≤ CR^g for all R ≥ 1 and some g < (s−1+κ)/2. Show that for every ε > 0 the energy ∬|x−y|^{1−s}dμdμ, x in B(0,R), is at least c_ε R^{s−1−ε} for all large R. Theorem 1 may be used."
3. **Second check** (blind or hostile) of Theorem 1.7(a), (b), of Proposition 9.1 in the common form with Remarks 9.6 and 9.7, and of the products in Theorem 1.6(b). Each has been proved by one reader and checked by one more, except the products (one reader).
4. **All large R (N055).** Section 10 of the audit of C contains an addition of the auditor that was not audited: for nice reflectionless μ ≠ 0 the *lower* limit statement R^{−g}μ(B(0,R)) → ∞ for all g < G with G = s−2 (2 < s ≤ 3), (s−1)/2 (3 ≤ s ≤ 5), (s+3)/(2(s−3)) (5 < s ≤ 7), (3s−1)/(2(s+1)) (s ≥ 7). It does not reach s/2, but for integers s ≥ 3 the sheet has only exponents below 1/2 for all large R. It is in none of the files here. If it is wanted for N055, it needs a hostile audit and a blind reconstruction.
5. **Status decisions** are yours. The integrator proposes no change of status for any of the six problems.
