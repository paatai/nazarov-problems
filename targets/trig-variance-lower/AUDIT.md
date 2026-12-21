Curated by Paata Ivanisvili

# Audit record — target `trig-variance-lower` (N094: lower bound for the trigonometric ensembles on 𝕋^m)

## Constructor A (bc-89a2f881; eighth pass, rank 1; final 2026-12-21 06:25 PT)
`constructor_A.md` (md5 5527513a…, 916 lines) and `code_A/` (two_jet.py, bumps.py, README.md). STATUS: PROVED.

**Claims:**
- Theorem A: Var N(f_L) ≥ c_mL^m for L ≥ L_0(m), every m ≥ 2, cube and ball cutoffs; the constants come from compactness and are
  not effective.
- A′: with the verified item (3), L^m ≲ Var N ≲ L^m(log L)^m for the cube, and L^m ≲ Var N ≲ L^{(3m−1)/2} for the ball.
- Corollary B: almost surely N ≤ V ≤ N + 1 on 𝕋^m, where V counts the nodal domains; hence Var V ≥ c′_mL^m.
- B′: V − N takes both values 0 and 1, so the planner's bound |V − N| ≤ m − 1 is not sharp.

**Theorem C (one-bump theorem):** for finite-dimensional Gaussian ensembles on closed manifolds, Var N ≳ vol, under (H0)–(H5).
The hypotheses are uniform non-degeneracy of the 1-jet, of the 2-jet given the 1-jet, and of two points at any fixed distance, plus
≍ vol separated localized elements of the reproducing-kernel space. No decay of correlations is assumed.

**Route:** the blind route of `kostlan-variance-lower`. A Gershgorin decomposition and a Hoeffding projection reduce the variance to
one bump at a time. A non-degenerate local minimum of the background with value in a δ-window has probability ≍ δ (Lemma D), and
moving the bump there creates or removes exactly one oval (the index-0 Lemma 3.5). Every other event costs O(δ²) (Lemma 3.8).

**New on the torus:**
- band-limited Schwartz bumps by exact Poisson summation (Lemma 4.3);
- 2-jet non-degeneracy uniform in L (Lemma 4.1);
- two-point non-degeneracy at every fixed distance (Lemma 4.2, from the verified `trig-variance` lemmas);
- Lemma 5.1 (cup products).

**Other claims:**
- §6.2: the route fails for arithmetic random waves.
- The case m = 1 is a sanity check only and is conditional.

**Literature, by the constructor:**
- Theorem A: NEW AS FAR AS WE CAN TELL.
- Theorem C: new in this form; the method is known.
- Corollary B: known for m = 2 (a remark in Buckley–Wigman 2016); the sharp form for m ≥ 3 is probably folklore.

**Checks launched 06:40 PT:**
- hostile audit A (bc-06e3eeac), writing `audit_hostile_A.md` and `code_audit_A/`;
- blind reconstruction A (bc-a902751e), level 1, from `blind_statements_A.md` (claims V1–V3).
