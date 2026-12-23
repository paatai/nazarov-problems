Curated by Paata Ivanisvili

# AUDIT — target `dini-threshold` (N180; twelfth-pass reserve R1)

Origin: `targets/TWELFTH_PASS_CANDIDATES.md`, reserve R1 (grade B, outside the nodal block): if DG is Dini continuous on bounded sets
and sup‖DG‖ ≤ γ < 1, every bounded weak solution of (Ax)′ = −x + G(x) is C¹ on (0, ∞), for every bounded self-adjoint A; stretch:
conjecture B6 of `targets/nonsmooth-decay/constructor_B.md` §8 (square-Dini suffices for Lipschitz solutions). Launched 11:08 PT
together with the thirteenth-pass planner.

## Constructor A (bc-e50a70df; delivered 12:11 PT)
`constructor_A.md` md5 80dc4590d85e83ff4c274a42dfb7fe25, 773 lines; code `code_A/` (7 scripts: `weighted_kernel*.py` (4),
`lemmaW_freq.py`, `lemmaW_growth.py`, `lemmaW_bipartite.py`).

**STATUS: PROVED** for Theorem D and Corollary D′; B6 NOT CLAIMED (reduced to Lemma W, which is proved false in general).

**Theorem D.** A bounded self-adjoint, γ < 1, G ∈ C¹ with G(0) = 0, sup‖DG‖ ≤ γ, DG Dini continuous on bounded sets (modulus ω_R
with ∫_0 ω_R(r)dr/r < ∞). Then every bounded weak solution is C¹ on (0, ∞), and on [a, b] ⊂ (0, ∞), for |t − s| small and every
θ < 1, ‖x′(t) − x′(s)‖ ≤ C∫_0^{L|t−s|^{1/2}} ω_R(r)dr/r + C|t − s|^{θ/2} (R = ‖x‖_∞, L a local bound for ‖x′‖; a sharper form in §1).
Only a Dini modulus along the trajectory is used (§4.2, remark (d)). No relation between A and DG is assumed.

**Ledger:** F∞ Mikhlin bounds of every order for m(ω) = (iωA + I − P_0)^{−1}, uniform in A [proved]; K kernel bounds ‖K(t)‖ ≤ C/|t|,
‖K′(t)‖ ≤ C/t², the identity K′(t)A = −K(t)(I − P_0) for t ≠ 0, off-support representation [proved]; I interior estimate for the
frozen homogeneous equation, uniform in A: sup_{W_{r/2}}‖v′‖ ≤ Cr^{−2} inf_q‖v − q‖_{L¹(W_r)} [proved]; P L² Campanato iteration for
(Ay)′ = −y + P(t)y with a Dini modulus of P in time [proved]; D Theorem D [proved]; D′ if DG is α-Hölder, 0 < α < 1, then x′ is
locally α-Hölder (the endpoint left open in item (vii)) [proved]; Cm if DG(x(t)) commutes with A, solutions are locally Lipschitz,
no modulus [proved]; B6-cond square-Dini + Lemma W ⇒ Lipschitz [conditional on Lemma W]; W0 Lemma W for P_0 = 0 (C_W = 1/4)
[proved]; WF Lemma W fails for every γ ∈ (0, 1) (A_ε = diag(ε^n)_{n<2N}, bipartite Hilbert-type P_0; constant ≥
(1/(4(1+γ)))[1 + (γ/π)²(log(2N+1) − 1)²] as ε → 0) [proved]; S example (v): no G realizing the curve has a Dini modulus along it,
and for the G of paper `cor:C1` the modulus at the singular point is of exact order (log 1/r)^{−1/2} (neither Dini nor square-Dini)
[proved]; S′ variable amplitudes: Lipschitz iff square-Dini at the singular point [conditional on a variable-amplitude chord bound];
RW link with McIntosh's abstract Kato counterexample [context only]; N numerics for Lemma W [numerical].

**Route:** freeze P(t) = DG(x(t)) on windows; the identity K′A = −K(I − P_0) moves A off the unknown and gives an interior estimate
that does not see ‖A‖; an L² Campanato iteration over windows κ^j r closes with the Dini sum. Only Plancherel is used (no L^p theory).

**Literature (constructor):** Theorem D and Corollary D′ NEW AS FAR AS WE CAN TELL ([NZ] has no citing works; [NZ, Remark 1.4] gives C¹
only for G ∈ C²; Dini-mean-oscillation C¹ theory (Dong–Kim 2017, Y. Y. Li 2017) is the same proof pattern for elliptic PDE, not
implied; the Hölder endpoint may be reachable from Bu 2015 with Arendt–Batty–Bu 2004 by localization, not checked); Cm elementary,
presumably folklore; WF no novelty claim (likely known in McIntosh's abstract Kato language); B6 OPEN AS FAR AS WE CAN TELL.

**Proposed sheet text (§11):** a new item after (vii) (Dini nonlinearities, any A: Theorem D, Corollary D′, Cm, Claim S), a mechanism
paragraph, a new "Also open" sentence (open window 1/2 < β ≤ 1 in the scale ω(r) = (log 1/r)^{−β}; the frozen square-function bound
that would give square-Dini by the method of (N) is false for non-commuting couplings), a novelty and credit paragraph, bibitems DK17,
Li17, ABB, Bu15.

**Launched 12:16 PT:** hostile audit A (bc-14742999, fresh auditor) → `audit_hostile_A.md`, `code_audit_A/`; blind reconstruction A,
level 1 (bc-2e832ca7, fresh), brief `blind_statements_A.md` (claims P1–P7, P7 optional: the conditional reduction B6-cond) →
`blind_reconstruction_A.md`, `code_blind_A/`. Both due about 13:45 PT.

## Hostile audit A (bc-14742999; delivered 12:47 PT)
`audit_hostile_A.md` md5 79dc62f0814791329a539e5c81a66ffc, 206 lines; `code_audit_A/` (4 scripts with outputs). **VALID WITH FIXES**, no
mathematical error. Every step on the attack list was re-derived: (K2) and its dyadic limit (also by a second proof through the pole
representation in finite dimensions), Lemma I with the order of the operators, the Campanato bookkeeping, both passes of Theorem D and its
local form, Claim S, Proposition WF, B6-cond, Cm. Fixes, all to the proposed sheet text: F1 (ω_R nondecreasing; quantifier in the
commuting case), F2 (the failure of the frozen bound does not show that a proof "would have to use" the trajectory), F3 and F4 (credits: the
Hölder statements follow from Arendt–Batty–Bu 2004, Theorem 5.3, by a contraction argument on short windows, and for A ≥ 0 injective,
α ≠ ½, they are contained in substance in Campanato 1975), F5 (bibliography, label, header).

## Blind reconstruction A (bc-2e832ca7; delivered 12:49 PT)
`blind_reconstruction_A.md` md5 39d376637a4cf0e5a074fa14ac3ff9b8, 443 lines; `code_blind_A/`. **P1–P7 VALID**, with its own complete proofs of
P1–P5 and P7 (L² Campanato iteration with a different key lemma: decay of the mean oscillation for the frozen homogeneous equation, uniform
in A). P6 (novelty) VALID AS STATED with two qualifications: Q1, for A ≥ 0 the qualitative Dini statement follows from the parabolic theory
with constant domain (Muramatu–Tojima 2001, Main Theorem; for Hölder moduli Tanabe 1960 and Acquistapace–Terreni 1985, Theorem 5.4), after the
substitution w = Ax′; Q2, for arbitrary A and 0 < α < 1 the endpoint D′ follows from item (vii) and Arendt–Batty–Bu 2004, Theorem 5.3.
It also improves the constant of Proposition WF from 1/(4(1+γ)) to 1/4 (not used).

## Coordinator verdict (12:52 PT): VERIFIED
Both checks pass and agree. Recorded on the N180 sheet as item (viii), with a mechanism paragraph, a new "Also open" paragraph (open window
½ < β ≤ 1 in the scale (log 1/r)^{−β}), a credit paragraph and nine bibliography entries. All fixes F1–F5 were applied. The credit
paragraph combines F3 with Q1 and Q2: for A ≥ 0 the result is essentially known, the Hölder statements are not new in substance, and what is new
as far as we can tell is the Dini case for indefinite A with constants uniform in A. The same credit sentence was added to the paragraph for
(vii) and to the paper (`paper/nonsmooth-decay/`, revision 2.2, credit only).

N180 stays half: the question of the source for the bilinear model is untouched. Not claimed: B6 (square-Dini suffices for Lipschitz
solutions). **Target closed.**
