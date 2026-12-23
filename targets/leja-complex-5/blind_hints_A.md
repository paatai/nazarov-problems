Curated by Paata Ivanisvili

# Hints, level 2 (target `leja-complex-5`, problem N162): plan of the proof, no details

Use only after an attempt at level 1. Statements: `blind_statements_A.md`. Notation there; g is the Green function with pole at ∞, cap K = 1, L = log n.

1. *One number controls everything.* Let h_t = log‖w_t‖_K + t g − log|w_t| ≥ 0 (t ≤ n), and let H be the supremum over t ≤ n and over all centres of the mean of h_t over circles of radius n^{−C}. By subharmonicity away from the nodes, H bounds log(‖w_n‖/|w_n′(x_k)|) and all the quantities in claims 1–3.
2. *Window law.* The potential of Σ_{s≤i<t}δ_{x_i} − (t−s)μ is a difference of two h's plus a constant. So, after smoothing, it is O(H), and claim 4 holds with the error O(H).
3. *Lower bound for |w_m(y)|: go down in the index* j = m−1, …, 0, as Andrievskii and Nazarov do. The reference is not a point but a probability measure: the harmonic measure seen from y on the union of tiny discs around all later nodes x_l, j < l ≤ m. When the disc of x_j is added, mass moves only to a place where |w_j| is almost maximal.
4. *Cost of the node x_j:* the Green function of the complement of these discs, with pole y, at x_j. Nodes that are screened from y by the later nodes cost almost nothing.
5. *The squares of the costs have the sum O(L²), for every sequence:* follow the Robin constant at y of the complement of the discs. It decreases at each step by about cost²/L, and it can decrease only by O(L) in total.
6. *Screening.* By the window law and doubling, the last q nodes contain a net at every scale well above ℓ_q, where qμ(D(y,ℓ_q)) ≈ H + L. A union of tiny discs around such a net has capacity comparable to the scale, so Brownian motion from y passes each scale with probability at most 1 − c.
7. *Far part.* For each dyadic block of indices add the part of Γ beyond the distance (log n)^C ℓ_q to the reference set. The price is H times a small escape probability. Then only H(log n)^C nodes have a cost.
8. *Close the loop:* by 5 and the Cauchy–Schwarz inequality, H ≤ H/16 + (log n)^C (H + L)^{1/2} + C, hence H ≤ (log n)^C.
9. *Polygons:* the exterior Schwarz–Christoffel map shows that μ has a density comparable to a product of powers of the distances to the vertices; so μ is doubling.
