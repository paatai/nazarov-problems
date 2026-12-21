Curated by Paata Ivanisvili

# Scripts of hostile audit A (target `cauchy-pv-zero-density`, N054)

Numerics are evidence only. Every script was written for this audit, independently of `code_A/`. Python with numpy and scipy; run each
script from this folder with one thread (`OMP_NUM_THREADS=1 nice -n 10 python3 <script>`). Total time about four minutes.

| Script | Output | What it tests | Result |
|---|---|---|---|
| `check_lemma1.py` | `check_lemma1.out.txt` | Lemma 1 on 16 positive densities (sums of C^2 bumps, up to 13 minima and 12 saddles, up to 6 saddles inside the support): the identity (Claim A), index sum 1, n_M(t) - n_S(t) >= 1 (Claim C), the lower bound. Also 4 densities of variable sign. | Identity holds to 1e-5 or better. The bound holds for all positive densities. For densities of variable sign the identity persists and the bound fails. |
| `check_lemma1_degenerate.py` | `check_lemma1_degenerate.out.txt` | Degenerate cases: radial densities and rings (f = 0 on a whole disc), regular N-gons with a centre, rings with bumps in the hole, a pair of bumps whose critical point is degenerate, and its perturbations t_i -> 0 (Section 3.2). | Equality in all radial cases. The bound holds. The degenerate value is the limit of the perturbed values. |
| `check_lemma2.py` | `check_lemma2.out.txt` | Lemma 2 for atomic measures with strong concentration near W, W = zeros of C(mu), eta computed exactly, 160000 random pairs (z, s); also W = net of a disc in the hole of a ring. | Largest ratio (left side)/(bound): far part 0.52, near part 0.09, total 0.52. |
| `near_counterexample.py` | `near_counterexample.out.txt` | Corner Cantor set of dimension s > 1 plus the positive measure on a circle that produces a polynomial approximation of -C(mu). | The field on the set decreases slowly, the outer mass explodes; the bound of Lemma 1 holds throughout. |
| `adversary_nnls.py` | `adversary_nnls.out.txt` | Same set; the outer positive measure is optimized (non-negative least squares) to make the field small on the set. | Outer mass 2000 reduces the median field on a set of mass 1 only from about 1.6 to about 0.9. No sign of a counterexample. |
| `check_examples.py` | `check_examples.out.txt` | Theorems 2' and 3 on explicit solutions: equilibrium measure of the star {z^3 in [0,1]}, a complex solution on a segment and a circle; dx on [0,1] as a non-solution. | C_eps -> 0 linearly in eps on the supports; one-sided limits +- pi g n. |

`near_counterexample_tools.py` holds two shared helpers.

`n054_sheet.diff` is the sheet patch. Apply it from the repository root with
`patch -p1 < targets/cauchy-pv-zero-density/code_audit_A/n054_sheet.diff`. It was tested on a fresh copy of the current sheet. The patched sheet
compiles (three runs of pdflatex, 5 pages, no error, no undefined reference, no overfull box).
