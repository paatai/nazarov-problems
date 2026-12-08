# AUDIT — semi-one-sided (N134, P005-Q5)

## Constructor A (bc-8b7fe35c…, `constructor_A.md`, finished 2026-12-07 22:07 PT) — claims under audit
Q5 open. Claimed: Proposition 2.1 (any admissible C > π; Gaussian); Proposition 2.3 (Lemma 2.5 sharp for n = 1); Theorem A and Corollaries A.1–A.2 (log-free
when the far part of f̂ on ℝ_− is controlled by its actual L² tail; decreasing pointwise majorants; C > 48 log 2); Corollary B.1 (Theorem 2.4 with 64 + ε);
Theorem D, Corollaries D.1 (log log when Σ ⊂ [−b(ab)^K, 0)) and D.2 (boundedly many dyadic scales: log-free); Proposition 6.3 ((L*) ⇒ Q5); Lemma 2.5 with an
extra 1/n! false in general. Missing lemma (L*) open (first open case: lacunary head N − 2^j; numerics for n ≤ 9 find no violation).

## Launched (2026-12-07 22:07 PT)
- Hostile audit (every claim + literature): bc-60400643… → `audit_hostile.md`.
- Blind reconstruction, level 1 (`blind_statements.md`: P1 = Prop. 2.1, P2 = Thm A + Cor. A.1, P3 = Cor. B.1, P4 = Cor. D.1, P5 = Prop. 6.3): bc-787862ed… →
  `blind_reconstruction.md`.

## Hostile audit (bc-60400643…, `audit_hostile.md`), finished 2026-12-07 22:52 PT — recorded by the coordinator
No fatal error; every audited claim VALID or VALID WITH FIXES; nine minor, fully specified fixes. The only change of a statement: (L*) is false as written for
n = 0 (h ≡ 1 gives |c_N| = 1 > ρ^ϑ) — state it for n ≥ 1 (Proposition 3.0 covers the case without far points); nothing downstream changes. Constants, limits
and N93 quotes check out; the Proposition 6.2 / Theorem D / Corollaries D.1–D.2 bookkeeping holds (C₀ > 1600 safe; 1561.6 suffices). Other fixes: Lemma
4.0(ii)'s identity is for log(μ_N/2); Propositions 3.0, 4.2, 5.2 and Theorem D for every δ at or above the defining quantity; the 1/n! claim's limit needs the
factor C^{N−1}; wording. Numerics reproduce to 6 digits; dense heads force A > π in (L*_A). Auditor's own unverified sketch (NOT claimed): a half-plane
Jensen argument would give Theorem A and Corollaries A.1–A.2 for every C > π².
Literature: no earlier statement of Theorem A, Corollary A.1, the 64 of Corollary B.1, Theorems C, D or Corollaries D.1–D.2; pointwise one-sided analogues are
classical (Morgan, Dzhrbashyan, Demange), so Theorem A is new as stated but of low novelty; the genuinely new part is Lemma 5.1 onward.
Status: hostile passed; blind reconstruction (bc-787862ed…) running.

