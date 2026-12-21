# Blind reconstruction B — statements-only brief (target `nonsmooth-decay`, problem N180, the C^{1,α} threshold)

Curated by Paata Ivanisvili.

You are a BLIND RECONSTRUCTOR. Prove or refute the claims below independently, with your own complete proofs.

**Allowed reading:**
- this brief and `targets/ROLES.md`;
- the problem sheet `problems/N180-*/problem.tex`;
- the verified material on the same problem:
  - `paper/nonsmooth-decay/` (main.tex, main.pdf), including its Fourier-multiplier tools and Theorems 7 and 9 on the
    W^{1,p} scale;
  - in `targets/nonsmooth-decay/`: `NOTE.md`, `constructor_A.md`, `audit_hostile.md`, `blind_reconstruction.md`,
    `blind_reconstruction_2.md` and `AUDIT.md`;
- the literature, for example:
  - F. Nazarov, K. Zumbrun, Kinet. Relat. Models 15 (2022), arXiv:2203.14862 (NZ);
  - Pogan–Zumbrun;
  - Benedek–Calderón–Panzone (1962);
  - L. Weis, Math. Ann. 319 (2001);
  - Prüss–Schnaubelt (2001).

**Forbidden:**
- `targets/nonsmooth-decay/constructor_B.md`, `targets/nonsmooth-decay/code_B/`, and any audit file of constructor B;
- `targets/SIXTH_PASS_CANDIDATES.md`.

Write only `targets/nonsmooth-decay/blind_reconstruction_B.md` and code in `targets/nonsmooth-decay/code_blind_B/`.

## Setting
- H is a Hilbert space and A a bounded self-adjoint operator on H. No invertibility or closed range is assumed, and no
  commutation with anything.
- 𝒢: H → H with 𝒢(0) = 0.
- A solution is a weak L²_loc solution x ∈ L^∞((0,∞);H) of (Ax)′ = −x + 𝒢(x), in the sense of the sheet and of NZ.
- "𝒢 ∈ C¹" means Fréchet differentiable, with D𝒢 continuous in operator norm.
- The sheet's verified item (v) gives, for A = diag(2^{−n}) and every γ > 0, a 𝒢 ∈ C¹ with sup‖D𝒢‖ ≤ γ and a bounded
  decaying solution that is not Lipschitz near t = 1. The sheet lists "non-Lipschitz examples with 𝒢 ∈ C^{1,α}" as open.

## Claims
**D1 (H¹ regularity under a Lipschitz bound below 1).** If Lip(𝒢) ≤ γ < 1 (no differentiability), every solution is a.e.
equal to a continuous function and lies in H¹_loc((0,∞);H). Moreover ‖x′‖_{L²(t₀−h/2, t₀+h/2)} ≤ C(γ)h^{−1/2}‖x‖_∞
whenever (t₀ − h, t₀ + h) ⊂ (0,∞). For γ ≤ 1/4 this is NZ's steps 1–2; the claim is the full range γ < 1.

**D2 (a frozen-coefficient multiplier).** Let P₀ be a bounded operator on H with ‖P₀‖ ≤ γ < 1, and put
m(ω) = (iωA + I − P₀)^{−1} for ω ∈ ℝ. Then:
- m(ω) exists for every ω;
- ‖m(ω)‖ ≤ (1−γ)^{−1}, ‖ωm′(ω)‖ ≤ C(1−γ)^{−2} and ‖ω²m″(ω)‖ ≤ C(1−γ)^{−3};
- the Fourier multiplier with symbol m is bounded on L^p(ℝ;H) for every 1 < p < ∞, with norm at most C_p(1−γ)^{−3},
  uniformly in A and P₀.

**D3 (C¹ nonlinearities).** If 𝒢 ∈ C¹ with sup‖D𝒢‖ ≤ γ < 1, every solution has x′ ∈ L^p_loc((0,∞);H) for every p < ∞.

**D4 (C^{1,α} nonlinearities: the answer to the open item).** If, in addition to D3, D𝒢 is α-Hölder on bounded sets for some
α ∈ (0,1], then:
- every solution is (a.e. equal to) a function in C¹((0,∞);H);
- x′ is locally θ-Hölder for every θ < α;
- in particular x is locally Lipschitz.

Hence non-Lipschitz examples with 𝒢 ∈ C^{1,α} and sup‖D𝒢‖ < 1 do not exist, for any A, and item (v) is sharp in the Hölder
scale.

**D5 (the threshold γ < 1 is needed).** At γ = 1 the conclusions fail. Example: A = 0, 𝒢 = Id and x = v·1_{(0,1)} with
v ≠ 0.

## What to deliver
- For each claim: VALID (with your own complete proof), INVALID (with the failing step or a counterexample), or NOT
  RECONSTRUCTED (with the precise missing step).
- Constants are not to be chased.
- For every imported theorem (for instance a vector-valued multiplier or Calderón–Zygmund theorem), state it with its exact
  hypotheses and check them.
- Check in particular that D3 and D4 are consistent with the verified items (v) and (vi) of the sheet.
- Say whether D4 needs D𝒢 to be continuous in operator norm or only strongly continuous.
- A short literature check: is D3 or D4 in NZ (including its remarks) or elsewhere?
- Numerics in `code_blind_B/` are welcome as evidence, never as proof (at most 2 cores, `nice -n 10`).
