# Blind reconstruction B, LEVEL 2 — key lemmas given (target sphere-skeletons, N069, second pass: N = 3)

Level 1 (`blind_reconstruction_B.md`, which you MAY read) found K1, K5 VALID, K2 VALID WITH FIXES (w = 0, ∞ are maxima along the whole axis, no fold),
and K3, K4 INCONCLUSIVE. At level 2 you are given the statements of the key lemmas of the constructor's argument (no proofs). Reconstruct each step with
your own proof, or show where it fails, and decide K3 and K4.

Allowed reading: this file, `blind_statements_B.md`, `blind_reconstruction_B.md` (and its `code_blindB/`), `NOTE.md` §§1–3, the final paper
`paper/sphere-skeletons/main.tex`, published literature (download to /tmp only). Forbidden: `constructor_A.md`, `constructor_B.md`, `code_A/`, `code_B/`,
`audit_hostile*.md`, `AUDIT.md`, any other blind file.

Notation as in level 1 (w-coordinates, h_0(w) = 1/w², fixed points 1, ω, ω² = the zeros a_1, a_2, a_3; the parameter c ∈ H³; the chamber Ch0 of the order-12
symmetry group; the mirror circle C_0 = unit circle in the w-plane). Use your own level-1 Theorem (K5): for c ∈ Ch0 off a null set, one maximum m0, two
saddles s2, s5 in fixed regions, and on the region Ω (two maxima; open, connected, all critical points nondegenerate) an extra pair m′, s′.

## Key lemmas (statements only)

**L1 (Tube Lemma).** Let D be a down-set of U, D′ the disc obtained by attaching small trapping discs at the zeros, and suppose cl(D) contains exactly two
zeros a ≠ b and D contains exactly one critical point, a nondegenerate saddle s. Then one descending separatrix of s ends at a and the other at b.

**L2 (fixed separatrices).** For c ∈ Ch0 off the null set: δ(s2) joins ω and ω², and δ(s5) joins 1 and ω² (apply L1 to suitable unions of the regions of
K5 that contain no other critical point). If M = 1 there is no saddle connection, the configuration is Morse–Smale and the skeleton is the figure-eight.

**L3 (trapping of δ(s′)).** If M = 2, the only possible saddle connections are descending separatrices of s′ converging to s2 or s5. If there is none,
δ(s′) lies in the closure of the region T0 of the unit disc bounded by δ(s5), δ(s2) and the arc of C_0 from 1 to ω through e^{iπ/3} (the flow crosses C_0
only inwards for c ∈ Ch0 off the walls, and trajectories cannot cross δ(s2), δ(s5)); the skeleton type is then determined by the endpoints of δ(s′):
{1, ω} → theta; {1, ω²} or {ω, ω²} → digon with a loop (3); {ω², ω²} → map (5); {1, 1} or {ω, ω} → map (6). A loop δ(s′) ∪ {a} lies in cl(T0) and meets ∂T0
only at a, so its interior contains no zero; in the dumbbell (4) the zero-graph loop separates the two leaves; hence the dumbbell never occurs.

**L4 (Lemma P, steps).** Let E = {c ∈ Ω : some descending separatrix of s′(c) converges to s2(c) or s5(c)}.
 (1) Reduction: if saddle connections persisted on a nonempty open set W of configurations, then (submersion onto H³, walls nowhere dense, symmetry group)
     E has nonempty interior.
 (2) E is closed in Ω (trapping discs at the zeros; hyperbolicity of s2, s5 and L2: a separatrix passing near s_j either converges to s_j or follows a
     descending separatrix of s_j to a zero).
 (3) Locally near each c ∈ E, E is the union of at most two zero sets of real-analytic functions Δ (transversal arc, analytic dependence of the local
     unstable manifold of s′ and the stable manifold of s_k on c).
 (4) V := int E is open and closed in Ω; Ω is connected, so V = ∅ or V = Ω.
 (5) A point of Ω ∖ E: on the vertical axis above the plane Π_C (the dipole-type configuration), the reflection w ↦ e^{2πi/3} w̄ is a symmetry of the flow
     fixing the ray at angle 60°; the saddle on that ray has its descending separatrices exchanged by the reflection, so they end at {1, ω} (both ending at
     ω² is excluded by the rotation w ↦ ωw and the connectedness of the zero graph); by continuity nearby c ∈ Ω are not in E. Hence V = ∅, contradicting (1).

## Tasks
1. Prove or refute L1–L4, step by step. In particular address the issue you raised at level 1 (double connections a → x → b in the two-maxima case) and
   check whether L4(2) handles it.
2. Decide K3 (the dumbbell never occurs for a.e. configuration; 𝒯₃ ⊆ {(1), (2), (3), (5), (6)}; M = 1 ⇒ figure-eight) and K4 (Conjecture P for N = 3).
3. Confirm or correct your K2 fix.

## Output
Write `targets/sphere-skeletons/blind_reconstruction_B2.md`: a status line, a verdict table (VALID / VALID WITH FIXES / INVALID / INCONCLUSIVE for L1–L4,
K3, K4, K2), then complete proofs or the exact failure. Code (if any) in `code_blindB2/` (single-threaded, < 1 MB). Numerics are evidence only.
