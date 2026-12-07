# Blind reconstruction B — statements only (target sphere-skeletons, problem N069, second pass: N = 3)

Allowed reading: `NOTE.md` §§1–3, the final paper `paper/sphere-skeletons/main.tex` (definitions: the potential U, the flow X = −∇_S U, skeletons,
Morse–Smale configurations, the list of six candidate maps for N = 3 and their numbering, Conjecture P (no persistent saddle connection), Conjecture C,
and the verified results), and published literature with precise references (download to /tmp only). Forbidden: `constructor_A.md`, `constructor_B.md`,
`code_A/`, `code_B/`, every audit or blind file other than this one, and `AUDIT.md`.

Notation. A = {a_1, …, a_N} ⊂ S² (Riemann sphere, chordal/round metric), U(x) = Σ log|x − a_i| (chordal distances), X = −∇_S U. In a chart with ∞ ∉ A,
p(z) = ∏(z − α_i), R = p′/(Np − zp′), f = conj∘R (critical points of U are the fixed points of f), and h(z) = z − N p(z)/p′(z) (the relaxed Newton map).
ω = e^{2πi/3}.

## Claims to reconstruct (prove or refute each, with your own proof)

**K1 (gradient formula; conjugacy for N = 3).** (a) For every N and x ∉ A not critical, X(x) = (N/2) cot(d(x, h(x))/2) · e(x → h(x)), where d is the
great-circle distance and e(x → y) the unit initial tangent of the shorter arc from x to y; in particular x is critical iff h(x) = −x (antipode), and h(x) = x
iff x ∈ A. (b) For N = 3 and every configuration of three distinct points, h = φ∘h_0∘φ^{−1} with h_0(w) = 1/w² and φ a Möbius map with φ(ω^{k−1}) = a_k
(k = 1, 2, 3).

**K2 (critical points as geodesics).** Identify the labelled configurations of three points modulo rotations with points c of hyperbolic 3-space H³ (via the
Möbius map φ of K1). Then w ∈ Ĉ ∖ {1, ω, ω²} corresponds to a critical point for the configuration c iff c lies on the hyperbolic geodesic γ_w from w to
h_0(w) (endpoints on the sphere at infinity); on γ_w there is an explicit fold point c*(w) separating the parameters for which w is a maximum from those for
which it is a saddle.

**K3 (weaker form of Conjecture C).** For almost every configuration of three points: if there is exactly one maximum, the skeleton is the figure-eight; and
the skeleton is never the "dumbbell" of the paper's list. Hence 𝒯₃ ⊆ {(1) figure-eight, (2) theta, (3) digon with a loop, (5), (6)} in the paper's numbering.

**K4 (Lemma P for N = 3).** Conjecture P of the paper holds for N = 3: there is no saddle connection that persists on a set of configurations of positive
measure; hence almost every configuration of three points is Morse–Smale.

**K5 (positions of the critical points).** In a fundamental chamber of the symmetry group (order 12) of the parameter space, off a null set, the critical points
lie in explicit regions bounded by the mirror circles of h_0 (state and prove a version), and the set Ω of parameters with two maxima is open and connected,
with all critical points nondegenerate on Ω.

## Output
Write `targets/sphere-skeletons/blind_reconstruction_B.md`: a status line, a verdict table (VALID / VALID WITH FIXES / INVALID / INCONCLUSIVE per claim, with
the key idea), then complete proofs or counterexamples. Code (if any) in `code_blindB/` (single-threaded, < 1 MB). Numerics are evidence only.
