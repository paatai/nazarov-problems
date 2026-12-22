# Endpoint (ε = 0) local smoothing conjecture for the wave equation (Heo–Nazarov–Seeger)

**Status: PARTIALLY SOLVED** (updated 2026-12-22; see sheet N219). For \(d=2\) the conjecture holds for all \(4<p<\infty\), by a theorem of Lai (preprint of December 2026; proof checked twice by this project) and the method of Heo–Nazarov–Seeger. For \(d\ge4\) it was known for \(p>\frac{2(d-1)}{d-3}\) (Heo–Nazarov–Seeger 2011); this project has the whole range \(p>\frac{2d}{d-1}\) (for \(p\le\frac{2(d+1)}{d-1}\) on the basis of the manuscript of N158). Open for \(d=3\). Before Lai's preprint: Roos–Seeger (2025): "no such endpoint bound is currently available in dimensions two and three".

## Origin
Y. Heo, F. Nazarov, A. Seeger, *Radial Fourier multipliers in high dimensions*, Acta Math. 206 (2011). They refine Sogge's local smoothing conjecture to its endpoint form, and prove that form for \(p>\frac{2(d-1)}{d-3}\), \(d\ge4\).

## Citing works
- L. Guth, H. Wang, R. Zhang, *A sharp square function estimate for the cone in \(\mathbb R^3\)*, Ann. of Math. 192 (2020). arXiv:1909.10693. Independent authors.
- J. Roos, A. Seeger, *Problems on spherical maximal functions*, arXiv:2511.11283 (2025). Seeger is a coauthor of the conjecture.

## Attributing text (verbatim)
Guth–Wang–Zhang, §1, footnote:
> "To be more specific, Sogge originally made the conjecture for \(\alpha\) in the range \(\alpha > \frac{1}{2}-\frac{2}{p}\) and Wolff confirmed Sogge's conjecture for \(p\geq 74\) and \(\alpha\) in this range. Later in the work [HNS] of Heo, Nazarov and Seeger it was conjectured further that when \(p>4\) the conjecture should hold for \(\alpha \geq \frac{1}{2}-\frac{2}{p}\)."

Roos–Seeger, section on local smoothing:
> "Sogge's conjecture was refined by Heo, Nazarov and the second author [HeoNazarovSeeger-Acta] who conjectured [Sogge's inequality] with \(\varepsilon=0\) for \(p>\frac{2d}{d-1}\). This endpoint estimate was proved in [HeoNazarovSeeger-Acta] for \(p>\frac{2(d-1)}{d-3}\), and \(d\ge 4\) (no such endpoint bound is currently available in dimensions two and three)."

## Restatement
For \(d\ge2\) and \(p>\frac{2d}{d-1}\),
\[
\Big(\int_1^2\|e^{it\sqrt{-\Delta}}f\|_{L^p(\mathbb R^d)}^p\,dt\Big)^{1/p}\le C_p\,\|f\|_{L^p_{\sigma_p}(\mathbb R^d)},\qquad \sigma_p=\tfrac{d-1}2-\tfrac dp,
\]
with no \(\varepsilon\)-loss. In GWZ's normalisation for \(d=2\): the planar local smoothing estimate holds with \(\alpha=\frac12-\frac2p\) for all \(p>4\).

## Known
- **Endpoint (\(\varepsilon=0\)) form:** known for \(p>\frac{2(d-1)}{d-3}\), \(d\ge4\) (HNS, via Wolff-type \(\ell^p\) decoupling), and for all \(4<p<\infty\) if \(d=2\) (see above); by this project for all \(p>\frac{2d}{d-1}\) if \(d\ge4\). For general functions nothing is known for \(d=3\).
- **Sogge's \(\varepsilon\)-loss version:**
  - all \(p\) when \(d=2\) (Guth–Wang–Zhang 2020);
  - \(p\ge\frac{2(d+1)}{d-1}\) (Bourgain–Demeter decoupling);
  - further ranges by Gan–He–Li–Wu.
- **Radial and \(L^p_{\rm rad}(L^2_{\rm sph})\) versions:** proved (Müller–Seeger).

## Assessment
Precise, and famous-hard: it strengthens the local smoothing conjecture, which was open for \(d\ge3\) until October 2026 (see sheet N158). Not a near-term target. A modest but precise sub-goal would be any endpoint bound for \(d=3\), or extending the HNS range in high dimensions using modern decoupling.
