STATUS: IN PROGRESS (2026-12-07 14:50 UTC) — cited statements checked (Hanson); literature partly done; line-by-line audit in progress.

# N223 lattice-lebesgue — hostile audit (with literature check) of `constructor_A.md`

Author: Curated by Paata Ivanisvili. Hostile auditor, version audited: `constructor_A.md` "version 2 (annealing results and Example O
numerics added in §8)", 2026-12-07.

## Interim notes (to be expanded)

* Hanson arXiv:2003.01561v2 (downloaded to /tmp/ll_host): Thm 1.1 (MPS with complex coefficients, increasing order, absolute
  $C_{\rm MPS}$) and Thm 1.2 (fibre inequality in the first coordinate) read exactly as (F3)/(F4) of constructor A.
* Literature leads found so far:
  - Travaglini, Colloq. Math. 65 (1993) 103–116, Thm 1: two-sided $\log^nN$ for "summability polyhedral sets" (finite unions of
    non-overlapping convex polyhedra with integer vertices, origin inside; convexity and connectedness not used); lower bound
    by localisation at a vertex plus Yudin's argument; also "partially polygonal sets" in the plane (coinciding with an angle
    near one point): Lebesgue constants "range from $\log^2N$ to $N^{1/2}$".
  - Nazarov–Podkorytov 1995, §0 item 1): every (closed, bounded, possibly non-convex, non-connected) polygon has
    $c(W)\log^2\lambda\le L_\lambda$ (recalled as known).
  - Ash–De Carli, TAMS 361 (2009), §1.3: sentence "When $p=1$, the expected lower bound estimate of $\gamma\log^m(1+N)$ is valid"
    for bounded $B$ with non-empty interior — no proof, no reference (they cite only Yudin 1975, the upper bound); a loose remark,
    does not settle (C).
  - Kolomoitsev–Lomako, TAMS 370 (2018), Thm 4.2: lower bound via the polydisc Hardy inequality, constant $c(d)$; the proof works
    for every set inside an orthant containing a corner box (one-sided case).
