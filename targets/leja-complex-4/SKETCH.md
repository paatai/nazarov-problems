Curated by Paata Ivanisvili

# N162, next step after `leja-complex-3`: closed curves with corners, and thin subsets of curves — sketch

Constructor A. Started 05:56 PT, Tuesday 22 December 2026; this file saved 06:05 PT.
Schedule: decision "theorem or paper" by 07:00 PT, first result 08:00 PT, final 10:30 PT.

**State before this attack.** Polynomial growth of Λ_n for Leja sequences is known (this project and [AN]) on: subsets of the line and of circles; discs; sets whose outer boundary is a finite union of disjoint C^∞ curves and arcs (energy method, `leja-smooth-curves`); uniformly perfect subsets of one convex arc of turning ≤ π/4 (deterministic Key Lemma, `leja-complex-3`, part A2). For general uniformly perfect K: Λ_n ≤ exp(C√n log n), ‖w_n‖_K ≤ c^n exp(C log² n), and most fundamental polynomials are polynomially bounded (part A).

**Main line (idea L: localization).** Two references near the base point x_0 give a gain ≥ c·ab/|x_j−x_0|² at every node x_j near x_0 (if K is locally a flat convex arc, or a short C^{1,1} arc), and a loss ≤ C·ab at every far node. So a block of nodes processed with the same references at distances a, b costs at most
 C·ab·#(far nodes) − c·ab·Σ_{near nodes} |x_j−x_0|^{−2}.
If the block has at least the expected number of nodes in one small disc D(x_0,r_1), up to the excess λ = max_{m≤n} log(‖w_m‖/c^m), and if μ(D(x_0,r_1)) ≥ C_1 r_1² with a large C_1, then the block costs at most C·λ·ab. The products ab decrease geometrically from block to block, so the far nodes cost O(λ) in total, for references that start at distance O(1). Consequences to be proved:
 1. |w_n'(x_k)| ≥ ‖w_n‖_K exp(−C(λ + log n)), hence Λ_n ≤ exp(C log² n) at once (λ ≤ C log² n is known for all these K);
 2. polynomial growth, if in addition λ ≤ C log n. For this, close a loop: comparison inequality with loss λ·(distance), then energy or averaging over windows, as in `leja-smooth-curves`, but without smoothness of the kernel.
Target class: compact subsets with Hölder continuous Green function of a finite union of disjoint piecewise C^{1,1} Jordan curves and arcs with corners of turning ≤ π/4 (or < π/4): regular polygons with at least 8 sides, Cantor subsets of an ellipse, C^{1,1} outer boundaries.

**Points to check first.**
 (i) The number of nodes of a block in D(x_0,r_1) against the expected number: which K have the bound |∫ψ dσ_m| ≤ C‖ψ‖_{C²} M_m for smooth ψ on the plane? It holds if the balayage of area measure onto K is ≤ C·(equilibrium measure).
 (ii) Curved sides at a corner: convexity fails to second order; is the first-order term still dominated by the second-order gain?
 (iii) The loop for λ on sets that are not curves (Cantor subsets).

**Outcome (06:40 PT): no theorem; decision for the paper.** Two obstructions found on paper:
- *The expected cost of the far nodes does not cancel.* For references at distances a, b the cost of a node y is Φ(y), with ∫Φ dμ = 0. So the far part has the expected cost −∫_{near}Φ dμ. On a line with uniform density this is a gain of order ab/r_1 per node. But if the density of μ at x_0 is only Hölder continuous of order γ < 1 (C^{1,1} curves; and at a corner it is a power of the distance), the error is of order a^{1+γ} ≫ ab. The smooth proof avoids this only because its parametrization makes μ uniform and its remainder kernel is smooth.
- *Equidistribution at small scales.* For blocks with small references one needs the counts of nodes in discs of radius ≈ a around x_0, up to a constant. The smooth statistics give an error of about λ/a, which is too large. This is again the local law of `leja-complex-3`, Section 7.1.
Also considered: a Key Lemma for short C^{1,1} arcs without convexity (|curvature|·length ≤ 1/4; numerically the two-reference inequality holds there, `leja-complex-3/code_A2/check_c11_*.py`; no proof written). This is only a small extension. For two concentric circles, the disc counterexample to the separated Key Lemma does not carry over: one block of roots of unity gives only polynomial I_τ.
Result of the first hour: the paper on the recorded results, `paper/leja-plane`.

**Other ideas kept in mind.**
 - Idea B (from the remark of the blind reader, `leja-complex-3`): references chosen by harmonic measure of small discs around the later nodes; the averaged cost of a node y is g_E(y,x_0) − g_E(∞,x_0). Good if the later nodes screen y from x_0. It could replace the two references for turning > π/4 (boundary of a square).
 - Opposite direction: a set for which the far nodes really cost more than the near nodes gain (Ω with a narrow opening at x_0, so that μ(D(x_0,r)) ≪ r²): inward corners of opening < π/2. Candidate for bad behaviour of the *method*, no candidate for a counterexample.
 - Fallback: the paper on the recorded results (parts 2 and 3).
