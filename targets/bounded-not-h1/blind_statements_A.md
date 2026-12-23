Curated by Paata Ivanisvili

# Statements for the blind reconstruction (level 1): hypotheses and conclusions only

Allowed reading: this file, `targets/ROLES.md` (role "Blind reconstructor"), and published literature (keep downloads in /tmp).
Forbidden: every other file of this folder, the folders `targets/backward-uniqueness*`, `targets/smooth-backward-uniqueness`, `targets/smooth-backward-nonuniqueness`, `targets/nonsmooth-decay`,
the folders `paper/backward-uniqueness`, `paper/smooth-backward-uniqueness`, `paper/nonsmooth-decay`, the sheets `problems/N180*`, `problems/N181*`, `problems/N182*`, git history, and keyword searches of the repository.

## Setting
H is a separable real Hilbert space, A a bounded self-adjoint operator on H, A_+ its positive part (the restriction of A to the spectral subspace H_+ = 1_{(0,∞)}(A)H). Consider

    (1.1)   d/dt (A x) = −x + G(x),   t > 0.

A weak solution is x ∈ L²_loc((0,∞); H) with A x ∈ H^1_loc((0,∞); H) that satisfies (1.1) almost everywhere. The motivating case is G(x) = B(x,x) with B: H × H → H bounded and bilinear.
Nazarov and Zumbrun (Kinet. Relat. Models 15 (2022), Section 5) write: "An interesting remaining open problem is to construct L^∞ decaying solutions of (1.1) that are not small in H^1, i.e., backward extensions of the
manifold of H^1 solutions constructed in [PZ1]." ([PZ1] = A. Pogan, K. Zumbrun, Kinet. Relat. Models 12 (2019), 1–36: the manifold of all solutions that are small in H^1(0,∞).)

## Claims
Let G be of class C² in a neighbourhood of 0, G(0) = 0, ‖DG(0)‖ < 1. (This covers G(x) = B(x,x), and every G in the class (1.2) of the source: G ∈ C^∞, G(0) = 0, sup‖DG‖ ≤ 1/4, all derivatives bounded.)

**Theorem 1.** Suppose that σ(A) ∩ (0,ε) ≠ ∅ for every ε > 0. Then for every δ > 0 there are a solution x ∈ C([0,∞); H) of (1.1) and c > 0 with ‖x(t)‖ ≤ δ e^{−ct} for all t ≥ 0 and ∫_0^1 ‖x′(t)‖² dt = ∞.
So x is bounded and exponentially decaying, x ∉ H^1((0,∞); H), while x(t_0 + ·) ∈ H^1((0,∞); H) for every t_0 > 0. (In particular this holds for every bounded bilinear B.)

**Theorem 2 (converse).** Suppose that σ(A) ∩ (0,ε) = ∅ for some ε > 0. Then there are δ > 0 and C such that every weak solution with ‖x‖_{L^∞(0,∞)} ≤ δ belongs to H^1((0,∞); H), with ‖x‖_{H^1(0,∞)} ≤ C‖x‖_{L^∞(0,∞)}.

So bounded small decaying solutions outside H^1 exist if and only if the range of A_+ is not closed.

**Theorem 3 (the manifold).** There is s_0 ∈ (1/2, 1), and s_0 = 1/2 is allowed if DG(0) = 0, such that for every s ∈ (s_0, 1) the set of all solutions of (1.1) that are small in H^s((0,∞); H) is a C^1 manifold, parametrized by a
neighbourhood of 0 in the Hilbert space K_s = Ran(A_+^{s−1/2}) with its graph norm, through the trace κ = (x − G(x))_+(0). Such a solution belongs to H^1((0,∞); H) if and only if κ ∈ Ran(A_+^{1/2}).

## What to deliver
Complete proofs or refutations of Theorems 1, 2, 3, in this order of priority (for Theorem 1 first the case G(x) = B(x,x)), a judgement whether Theorem 1 answers the quoted open problem, and a statement on the literature.
