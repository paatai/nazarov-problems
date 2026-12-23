Curated by Paata Ivanisvili

# Blind reconstruction B — statements-only brief (target `cauchy-pv-zero-density`, problem N054; extension to complex measures)

You are a BLIND RECONSTRUCTOR at level 1: you get the hypotheses and the claimed conclusions only. Prove or refute the claims below independently, with your own complete proofs.

**Allowed reading:**
- this brief, `targets/ROLES.md`, `/tmp/work/RULES_BLIND.md` (common rules; the due time is replaced by the one below);
- the problem sheet `problems/N054-*/problem.tex`. Its items (1)–(5) in the section "Our progress" are verified and may be used as known results, in particular item (1): for a finite POSITIVE measure μ and h holomorphic in an open set Ω,
  the points z ∈ Ω of zero linear density with C(μ)(z) = h(z) form a μ-null set;
- the constructor's report `targets/cauchy-pv-zero-density/constructor_A.md` (verified; it does not contain the claims below);
- the literature (keep third-party papers in /tmp).

**Forbidden:** `targets/cauchy-pv-zero-density/blind_reconstruction_A.md`, `code_blind_A/`, `audit_hostile_*.md`, `code_audit_*/`, `AUDIT.md`; the folder `paper/cauchy-pv-zero-density/`; `STATE.md`, `PROGRESS.md`; every planning note and brief in `targets/`; the git history.

**Write only** `targets/cauchy-pv-zero-density/blind_reconstruction_B.md` and code in `targets/cauchy-pv-zero-density/code_blind_B/`.

## Setting
All measures are Borel measures on ℂ. For a finite complex measure ν, C_ε(ν)(z) = ∫_{|z−w|>ε} dν(w)/(z−w), and C(ν)(z) = lim_{ε→0} C_ε(ν)(z) where the limit exists (principal value). ν has zero linear density at z if |ν|(B(z,r))/r → 0 as r → 0.

## Claims
**R (localized Radó theorem).** Let Ω ⊂ ℂ be open, let f be continuous in Ω, and suppose that ∂̄f, in the sense of distributions, is a complex measure with locally finite variation. Then |∂̄f|({f = 0}) = 0. More generally ∂̄f does not charge {f = h} for h holomorphic in Ω.

**A (uniqueness at points of zero density, all complex measures).** Let ν be a finite complex measure, U open and h holomorphic in U. The set of the points z ∈ U at which ν has zero linear density, C(ν)(z) exists and C(ν)(z) = h(z) is |ν|-null.
In particular, if |ν| has zero linear density |ν|-a.e. and C(ν) = 0 |ν|-a.e. (or C(ν) takes only countably many values |ν|-a.e.), then ν = 0.

**B (structure).** Let ν be a finite complex measure without atoms such that C(ν) exists |ν|-a.e. and takes only countably many values |ν|-a.e. (for example, C(ν) = 0 |ν|-a.e.), and suppose limsup_{r→0} |ν|(B(z,r))/r < ∞ for |ν|-a.e. z. Then |ν| is absolutely continuous with respect to ℋ¹ restricted to a countable union of rectifiable curves.

**N (novelty).** R, A and B are not in print. Search with care: Radó's theorem and its variants (Král; Harvey–Polking on removable singularities), fine properties of functions whose ∂̄ or divergence is a measure (Ambrosio–Fusco–Pallara for BV; Alberti–Bianchini–Crippa for the divergence, where the analogous statement fails), Tolsa–Verdera,
Melnikov–Poltoratski–Volberg, Jaye–Nazarov, Tolsa's surveys, Verdera, Mattila–Verdera on convergence of singular integrals with general measures.

## What to deliver
For each claim: VALID (with your own complete proof), INVALID (with the failing step or a counterexample), or NOT RECONSTRUCTED (with the precise missing step). Order of priority: R, A, B, N. Try seriously to refute R first: for real-valued or vector-valued analogues of ∂̄ such statements can fail.
Finish as soon as you are done, at the latest at **17:05 PT**.
