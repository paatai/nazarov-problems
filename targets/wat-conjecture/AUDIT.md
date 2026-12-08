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

## Hostile audit (bc-4a2beaf7…, `audit_hostile.md`), finished 2026-12-07 18:31 PT — recorded by the coordinator
No fatal error. **Main Theorem VALID** (λ_0 ≪ m for every non-rotation; WAT and Shapiro's question hold); document VALID WITH FIXES. Main chain valid: §1 /
Theorem 1, Lemmas 2.1–2.4, Theorem 2, Lemmas 3.1–3.2, Theorem 3, the covering argument. Julia–Carathéodory gives angular limits of φ′ at every point with
β < ∞; Lusin–Privalov applies (most cleanly to the holomorphic zφ′ − φ); the Lemma 3.2 steps hold. Minor fixes (none touching the logic): Remark 3.3's
reasoning is a non sequitur (conclusion true); "locally bounded density" (Theorem 3 / NOTE C5) false if read on the target circle — only the per-arc bound
ψ_*(m|_{E∩K}) ≤ C_K m is proved; the §6 / NOTE N1 "bounded densities" are histogram averages; give Remark 2.5 its two-line proofs.
Counterexample attempts and numerics (evidence only): no step broken; exact densities match; the sharp local Löwner inequality holds (ratio ≤ 0.82, incl. a
non-inner case) and fails only in a negative control.
Literature: still open per Shapiro (2007, 2010, 2012), Shayya (2011), Abi-Khuzam (2019); none of the 21 works citing Nazarov–Shapiro claims a resolution — new
as far as we can tell.

## Coordinator's verdict (2026-12-07 18:31 PT)
**VERIFIED (passed hostile audit and blind reconstruction): the WAT conjecture holds — for every holomorphic φ: 𝔻 → 𝔻 that is not a rotation, λ_0 =
ψ_*(m|_E) ≪ m, so \widehat{φ^n}(n − k) → 0 for every k; in particular Shapiro's question [z^n]φ^n → 0 has a positive answer.** N166 = SOLVED in repo;
N228 = SOLVED in repo (case k = 0). Apply the wording fixes (per-arc bound, not "locally bounded density"; Remark 3.3; histogram averages; Remark 2.5
proofs) in the paper. Open: rates of decay for general φ. Paper next.

