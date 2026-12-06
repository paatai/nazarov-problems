# Maximum principle for intermediate-dimensional Riesz potentials of non-negative densities (Eiderman–Nazarov)

**Status: OPEN.** Borderline attribution: the question comes from Nazarov's own joint paper and is restated by a coauthor.

## Origin
V. Eiderman, F. Nazarov, *On the maximum principle for the Riesz transform* (preprint / journal; cited as [EN] below).

## Citing work
B. Jaye (joint work with F. Nazarov), talk abstract *Reflectionless measures and the s-Riesz transform*, Oberwolfach Report 34/2017 (Workshop "Real Analysis, Harmonic Analysis and Applications", 2017). The same item is listed on an online open-problems index as OWR-15577-004.

## Attributing text (verbatim)
> "In the talk several open problems will be stated, the solutions to which would shed light on the description of reflectionless measures of the s-Riesz transform. One of the open problems, for which the reader can find much more information in [EN], is as follows:
> **Question.** Fix \(s\in(1,d-1)\), and set \(K(x)=\frac{x}{|x|^{s+1}}\) to be the s-Riesz kernel. Is there a constant \(C>0\) such that whenever \(f\) is a non-negative smooth function with compact support, \(\max_{\mathbb R^d}|K*f|\le C\max_{\text{Support of }f}|K*f|\).
> The answer to this question is 'yes' in the range \(s\in(0,1)\cup[d-1,d)\). The answer is 'no' in general if one drops the assumption that the function f is non-negative."

Context, same abstract:
> "The theory is particularly underdeveloped for the s-Riesz transform when \(s\in(1,d-1)\), where neither the Menger curvature formula ... nor the strong maximum principle (exploited in [ENV, HMM, JNRT, NToV]) are available."

## Restatement
Let \(d\ge3\), \(1<s<d-1\), and \(K(x)=x/|x|^{s+1}\). Is there \(C=C(d,s)\) such that for all \(0\le f\in C_c^\infty(\mathbb R^d)\)
\[
\sup_{\mathbb R^d}|K*f|\;\le\;C\sup_{\operatorname{supp}f}|K*f| \;?
\]
Known: true for \(s\in(0,1)\cup[d-1,d)\); false without \(f\ge0\).

## Status recheck (2026)
X. Tolsa's ICM 2026 survey (arXiv:2607.16457, §4) still treats the maximum principle as missing for intermediate dimensions. After stating the open David–Semmes question for integers \(1<n<d-1\):
> "The main obstacle to answer this question by the same techniques as in [NazarovTolsaVolberg1] is the absence of a suitable maximum principle for functions of the form \(\RR^n\eta\) for \(n<d-1\)."

The Eiderman–Nazarov paper (OpenAlex W4300538780) has no recorded citing works there, and an OpenAlex full-text search for 2024–2026 found no claimed solution.

## Assessment
Very precise, and natural for potential theory. Difficulty: hard. A positive answer would remove a key obstruction in the David–Semmes / Wolff-energy program for intermediate \(s\) (see `nazarov-density-square-function-wolff.md`). **Possibly tractable**: it is a concrete inequality, and a counterexample search (numerical, with radial or axisymmetric \(f\) in \(d=3\), \(s\in(1,2)\)) is feasible.
