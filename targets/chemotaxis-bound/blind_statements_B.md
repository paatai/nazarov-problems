# Blind reconstruction B — statements only (target chemotaxis-bound, problem N178, second pass)

Allowed reading: the final paper `paper/chemotaxis-bound/main.tex` (13 pp.; the radial model, the potential H, the radial diffusion with speed
measure m and scale function s, its transition density q_u(r, r′) with respect to m, the radii r_1 < 1 < r_0, Proposition C, Lemma `capture`, the
proof of Theorem A, Remark `rem:route`, Problems `prob:kernel` and `prob:delay`), `NOTE.md` §§1–3, and published literature (Dirichlet forms of
one-dimensional diffusions, the Göing-Jaeschke–Yor laws for squared Bessel processes, Girsanov). Forbidden: `constructor_A.md`, `constructor_B.md`,
`code_A/`, `code_B/`, every audit file, and their git history.

## Claims to reconstruct (prove or refute each, with your own proof)

**R1 (Theorem K: Problem `prob:kernel`).** For every γ > 0, every 0 < x ≤ r_1 and every u > 0:
e^{H(0)} q_u(x, x) ≤ 8x^{−2} + 4x^{−1} u^{−1/2}; in particular e^{H(0)} q_u(r_1, r_1) ≤ 16 + 4√2 u^{−1/2} (with the paper's normalisation of r_1).
(The constructor's route: the resistance inequality |f(x) − f(y)|² ≤ |s(x) − s(y)| E(f, f) for the Dirichlet form, and an on-diagonal bound
q_{2t}(x, x) ≤ max{4/m(B_s(x, ρ)), 2ρ/t} for the ball B_s(x, ρ) = {y : |s(y) − s(x)| < ρ} in the scale metric. Any proof is acceptable.)

**R2 (Theorem P: the plateau bound).** For γ ≥ 100, t ≥ 1 and every radial probability density ρ_0 on ℝ²: sup_{|x| ≤ r_1} P_t ρ_0(x) ≤ 320 + 34 γ^{1/4}
(an unconditional weaker form 320 + 2.6 γ^{1/2} is also claimed). This uses R1, the first-passage decomposition to the rim, and a bound
E_{r_0}[(t − τ_{r_1})^{−1/2}; τ_{r_1} < t] ≤ 25 γ^{1/4} (t ≥ 1, γ ≥ 100) for the hitting time τ_{r_1} of the rim (via the hitting density of the
rim and the arrival law at radius 1 from the squared Bessel representation).

**R3 (Corollary LB: exact order).** For suitable radial data, γ ≥ 4·10^{20} and 1 ≤ T ≤ 10^{−4} γ^{1/2}: sup_{|x| < r_1} P_T ρ_0 ≥ 2·10^{−3} γ^{1/4} T^{−1/2};
with R2, the plateau supremum has exact order γ^{1/4}.

Levels: Level 1 = R1; Level 2 = R1, R2 (constants of the same form suffice); Level 3 = R1–R3.
