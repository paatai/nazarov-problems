# Expected number of neighbouring basins in gravitational allocation to Gaussian entire function zeros (Nazarov–Sodin–Volberg Q. 12.3; Nazarov–Sodin ICM §2.2.3)

**Status: PARTIAL. Conditional answers exist (Abreu 2022). Rigorous answers are OPEN.**

## Origin
- F. Nazarov, M. Sodin, A. Volberg, *Transportation to random zeroes by the gradient flow*, GAFA 17 (2007), Question 12.3.
- F. Nazarov, M. Sodin, *Random complex zeroes and random nodal lines*, Proc. ICM 2010, §2.2.3.

## Citing work
L. D. Abreu, *Local maxima of white noise spectrograms and Gaussian entire functions*, J. Fourier Anal. Appl. (2022). arXiv:2210.06721.

## Attributing text (verbatim)
Abreu, §1:
> "Also related to the above results are two questions of Nazarov, Sodin and Volberg in [53, 12.3] and [54, 2.2.3], where it is also suggested that the techniques used in [23] should also work here."

Abreu, after Theorem 2:
> "define two basins as neighbors if they have a common gradient curve on their boundary. Then \(N_{z}\) is the number of basins neighbors of \(B(a_{z})\), which equals the number of saddle points of \(U(z)\) connected by gradient curves to \(a_{z}\)."

> "By Theorem 1, \(R^{sadd/zeros}=\frac{8}{3}\). ... By Theorem 1, \(R^{sadd/local\max}=8\)."

> "**Remark 6.** To provide an answer for the questions in [53] it is necessary to show the identities (1) and (2)."

## Restatement
Let \(f\) be the Gaussian entire function and \(U=\log|f|-|z|^2/2\). Each zero \(a\) has a basin \(B(a)\) under the gradient flow of \(U\), and two basins are neighbours if they share a boundary gradient curve.

Questions:
1. What is the expected number of neighbours of the basin containing a typical point?
2. What is the expected number of basins meeting at a typical local maximum of \(U\)?

## Partial results
Abreu proves, via white-noise spectrograms, that per zero there are on average 5/3 critical points of \(|f|e^{-|z|^2/2}\): 1/3 local maxima and 4/3 saddles.

He then argues that the answers are \(2\cdot\frac{4/3}{1}=\frac83\) neighbours and \(2\cdot\frac{4/3}{1/3}=8\) basins per maximum. Both are conditional on two identities: (1) each saddle is connected to exactly two zeros and the averaging is legitimate; (2) the analogous statement for maxima. These are flagged as unproved in Remark 6.

## Status recheck (December 2026)
OpenAlex lists 11 works citing Abreu (2022). Ten are time-frequency or signal-processing papers. The eleventh is Abreu–Shirai, arXiv:2605.17296 (2026), whose source has no basin or gravitational-allocation identity. None proves identities (1) or (2).

## Assessment
Precise once phrased as "prove \(\mathbb E N=8/3\)" (with suitable sampling, e.g. Palm or area-weighted). Difficulty: medium. It looks like an ergodic/mass-transport bookkeeping problem combined with genericity of the Morse–Smale structure of \(U\). **Possibly tractable.**
