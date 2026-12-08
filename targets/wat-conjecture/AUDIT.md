# AUDIT — wat-conjecture (N166 = P044-Q1; N228 = W001-Q10)

## Constructor A (bc-f660713c…, `constructor_A.md`, finished 2026-12-07 17:43 PT) — claims under audit
Claims a complete proof of the WAT conjecture (and of Shapiro's question, k = 0): for every holomorphic φ: 𝔻 → 𝔻 that is not a rotation, λ_0 = ψ_*(m|_E)
(ψ = ζ̄φ on E = {|φ| = 1}) is absolutely continuous, hence Rajchman. Two pieces: (a) E_fin = {β < ∞}: Julia–Carathéodory + Lusin/Egorov give relative
differentiability of ψ on compact Lusin sets with |ψ′| = |β − 1|, the critical set {β = 1} is null by Lusin–Privalov (unless rotation), and a
lower-Lipschitz criterion gives ψ_*(m|_{E_fin}) ≪ m (Theorem 2); (b) O_> = {β > 1} (β = unrestricted lim inf of the Julia quotient; contains E ∖ E_fin):
|φ(z)| < |z| on a full box, so ψ = φ/z maps the box into 𝔻 and a local Löwner lemma gives a locally bounded density (Theorem 3). Also Theorem 1 (k = 0 ⇔
all k), Proposition 5.1 (rates for lacunary products), Proposition 5.2 (Clark-measure reformulation). Constructor's risk points: the exact Lusin–Privalov
statement, the reflection step in Lemma 3.2, the uniformity in Lemma 2.3. Coordinator's first reading: Lemma 3.1 is sound (β is the unrestricted lim inf).

## Launched (2026-12-07 17:43 PT)
- Hostile audit (maximally skeptical; every lemma + literature since 2007): bc-4a2beaf7… → `audit_hostile.md`.
- Blind reconstruction, level 1 (`blind_statements.md`: W1 = Main Theorem, W2 = Lemma 2.2, W3 = Theorem 2, W4 = Theorem 3): bc-8b9b69f3… →
  `blind_reconstruction.md`.

## Blind reconstruction, level 1 (bc-8b9b69f3…, `blind_reconstruction.md`), finished 2026-12-07 18:12 PT — recorded by the coordinator
From `blind_statements.md`, NOTE §§1–5 and the literature only, own proofs; no gap found.
- W2 VALID: Julia–Carathéodory gives φ′(ζ) = ζ̄φ(ζ)β(ζ) (angular limit) at every point of E_fin, so zφ′ − φ has angular limit 0 where β = 1; Lusin–Privalov
  forces φ = cz, |c| = 1.
- W3 VALID: on Egorov–Lusin compacta ψ is differentiable relative to the set with |derivative| = |β − 1|; off {β = 1} (null by W2) null sets pull back to null
  sets.
- W4 VALID WITH FIXES (wording): β is lower semicontinuous, so J > c > 1 on a lens where ψ maps into the disc, and Löwner's lemma applies; the bound
  ψ_*(m|_{E∩K}) ≤ C_K m holds for compact K ⊂ O_>; "locally bounded density" read in the target variable is false (an automorphism shows it) — reword.
- W1 VALID: E ⊂ E_fin ∪ O_>, so λ_0 ≪ m; the part off E is o(1); Rajchman's lemma gives WAT(k) ⟺ λ_k Rajchman.
Numerics (`code_blind/`, evidence only) agree, including an exact Laguerre closed form.
Status: blind passed; hostile audit (bc-4a2beaf7…) running.

