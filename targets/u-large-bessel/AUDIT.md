# AUDIT — u-large-bessel (P014-Q1 / N139, is U(𝕋) large for Bessel systems with ∫|ψ_j| ≥ β?)

Curated by Paata Ivanisvili.

## First pass (constructor A, finished 2026-12-09 18:30 PT; `constructor_A.md`, 482 lines)
(Q) is NOT settled. Claims: Lemmas 1.1–1.5 (preliminaries: L²-closed U^∞-ball; L²-form of Kislyakov's correction theorem; ‖ψ‖_(U*) ≍ ‖ψ‖₁ up to a log and
the dual condition for U; κ-reduction: U large ⟺ κ-large for every unbounded κ; polynomial models) [proved]; Prop. 2.1 (the source's Bang + Kislyakov route
with optimal weights: loss log(1/a)(log log(1/a))^(1+η)) [proved; a re-weighting the source itself calls "hardly noticeable"]; Prop. 2.2 (that route never
reaches loss O(log 1/a)) [proved; about the route]; Lemma 3.1–Thm 3.3 (lifting ‖ΓF‖_∞ ≤ ‖F‖_U ≤ 2‖ΓF‖_∞ and the inf-projection machinery of the N140 paper)
[proved]; Cor. 3.4 [conditional on a moment hypothesis (M), numerically false]; Lemmas 4.1–4.2 (obstructions for the lifted route) [proved]; §5 [numerical];
Thm 6.1 (U large for orthonormal systems with sup‖ψ_j‖_p < ∞ for some p > 2, explicit constant) [proved; the constructor's own label: a routine extension of the
bounded case quoted in the source, probably folklore]; Thm 7.1 [conditional on (B_⊥), numerically false for the natural lifted functionals].

## Coordinator's decision (18:32 PT)
No substantive new result: the unconditional statements are preliminaries, a re-weighting anticipated by the source, statements about the limits of
the routes, and a subclass result that the constructor itself labels a routine extension (probably folklore); the conditional theorems rest on
hypotheses that fail numerically. No hostile audit or blind reconstruction is commissioned in the time remaining. **N139 stays 'no progress';** the
target is closed. Recorded open directions: a lifted functional whose minimizers do not saturate on light fibers ((B_⊥)); the exceptional indices for Bessel
systems. Theorem 6.1 could be revisited (literature check) if time permits.
