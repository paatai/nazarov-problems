# Square function of density differences vs. Wolff energy for non-integer \(s\) (question of Nazarov)

**Status: SOLVED (Chousionis–Prat–Tolsa 2016). The motivating problem (Wolff energy vs. \(s\)-Riesz transform) is OPEN for non-integer \(1<s<d-1\).**

## Citing work
V. Chousionis, L. Prat, X. Tolsa, *Square functions of fractional homogeneity and Wolff potentials*, Int. Math. Res. Not. IMRN 2016. arXiv:1410.5272.

## Attributing text (verbatim)
§1:
> "In fact, Theorem 1.1 answers a question of F. Nazarov (private communication), motivated by an open problem concerning the comparability between the Wolff energy of a measure \(\mu\) in \({\mathbb{R}}^{d}\) and the squared \(L^{2}(\mu)-\)norm of the \(s\)-Riesz transform with respect to \(\mu\), for non-integer \(0<s<d\)."

> "It is known that for the positive integers \(s\) this comparability is false, while for non-integer \(s\in(1,d)\) it is an open problem to prove (or disprove) it. There are some (very) partial results in this direction. In [ENV] it is shown that for \(s\in(0,d)\), the Wolff energy controls the \(L^{2}\)-norm of the \(s\)-Riesz transform; ..."

## Restatement
Write \(\Delta^s_\mu(x,r)=\frac{\mu(B(x,r))}{r^s}-\frac{\mu(B(x,2r))}{(2r)^s}\).

**Nazarov's question (answered):** for non-integer \(0<s<d\) and every Radon measure \(\mu\) on \(\mathbb R^d\),
\[
\iint_0^\infty\Delta^s_\mu(x,r)^2\,\frac{dr}{r}\,d\mu(x)\;\approx\;\int \dot W^\mu_{\frac23(d-s),\frac32}(x)\,d\mu(x).
\]
CPT Theorem 1.1 proves this. It fails for integer \(s\), e.g. for flat measures.

**Motivating open problem:** for non-integer \(s\in(1,d)\), is
\[
\int \dot W^\mu_{\frac23(d-s),\frac32}\,d\mu\;\approx\;\sup_{\varepsilon>0}\int|R^s_\varepsilon\mu|^2\,d\mu
\]
for measures with \(s\)-growth? The lower bound \(\gtrsim\) is known (Eiderman–Nazarov–Volberg). The comparability itself is known in two ranges:
- \(0<s<1\): Mateu–Prat–Verdera.
- \(d-1<s<d\): Jaye–Nazarov–Reguera–Tolsa, *The Riesz transform of codimension smaller than one and the Wolff energy*, Mem. AMS 2020. This came after CPT, which still called the problem open for all non-integer \(s\in(1,d)\).

So the remaining open range is non-integer \(s\in(1,d-1)\), which requires \(d\ge3\).

## Assessment
Nazarov's specific question is closed. The motivating problem (\(1<s<d-1\), non-integer) is precise and famous-hard. It is linked to the maximum-principle question in `eiderman-nazarov-riesz-maximum-principle.md`.
