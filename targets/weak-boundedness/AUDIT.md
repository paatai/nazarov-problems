# AUDIT — weak-boundedness (N036 / P030-Q2)

## Hostile auditor 1 — constructor_A.md v4, §0–§4 and §7–§8 (full report: `audit_hostile_1.md`)
Verdicts: F1 VALID; F2 VALID; Lemma P1 VALID; Proposition P2 VALID; Corollary P3 VALID; Example E1 VALID; Example S VALID;
§0 coverage of the 12 ordered pairs VALID as logic (E1 and S settle 7 pairs; (W1)⇏(W3), (W2)_a⇏(W3), (W2)_a⇏(W4)_a,
(W2)_a⇏(W1), (W4)_a⇏(W3) rest on S′, R, R′, audited by auditor 2); §7 numerics reproduced (evidence only); §8 VALID WITH FIX.
Overall for §0–§4, §7–§8: VALID WITH FIXES. No fatal error found.
Required fixes: (a) §2, after P3, replace "Consequence: every counterexample needs N ≥ 2 and d ≤ N−1." by "every
counterexample to (W1)⇔(W2)_a or (W3)⇔(W4)_a needs N ≥ 2 and d ≤ N−1; every counterexample to any of the twelve implications
needs N ≥ 2." (P2 does not link cubes with balls.) (b) §8: "N−1 < d < N" → "N−1 < d ≤ N".
Recommended: say in §0 that cubes are axis-parallel (S′ fails for 45°-rotated squares; E1 and S are insensitive). Optional:
"at most 2 values of j" in §3.1; explicit block-separation conditions for AB_k, aB_k in §3.5.
Established (N = 2, d = 1, every a > 1): (W1)⇏(W2)_a, (W1)⇏(W4)_a, (W3)⇏(W2)_a, (W3)⇏(W4)_a [E1]; (W3)⇏(W1), (W4)_a⇏(W1),
(W4)_a⇏(W2)_a [S]; and (W1)⇔(W2)_a, (W3)⇔(W4)_a for d > N−1, all four equivalent for N = 1 [P2, P3].
Novelty: non-equivalence with explicit counterexamples NEW AS FAR AS WE CAN TELL (OpenAlex scan of the 364 retrievable works
citing NTV 2003, OpenAlex full-text and arXiv searches, Tolsa, Hytönen–Martikainen, Martikainen, Volberg–Eiderman texts; NTV
themselves had no counterexamples; Tolsa's 2014 book and Volberg's CBMS notes not readable in full). P2/P3: NEW AS FAR AS WE
CAN TELL but elementary; present as an observation.
