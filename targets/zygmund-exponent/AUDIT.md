# AUDIT — zygmund-exponent (N133, P005-Q4)

## Constructor A (bc-f7e157c2…, `constructor_A.md`, finished 2026-12-07 19:26 PT) — claims (unaudited)
No β* < 2 for general E. [proved]: Nazarov's exponent 2 = 1 + 1 (Turán exponent n ≍ R/μ; the union bound caps each step's gain at μ/(4n), so a
doubling takes ~n steps); β* ≥ 1 already for Sidon spectra on arcs; the N080-style dimension improvement fails (bad-subspace dimension n ≍ 1/μ is sharp);
Proposition 6.1 (a doubling lemma ⇒ β* = 1; a gain μ^{1+α} per step ⇒ β* ≤ 1 + α). [conditional on (N93-P), a statement inside N93's proof of the
periodic Corollary 3.5 in the case Mτ > 1]: Theorem A (one-step bound depending on the finest scale τ of E) ⇒ exponent 1 up to log K / log N for unions
of K arcs and for every E when Λ ⊂ [a, a + N] (Corollaries A1–A4). Open: the gain per step for multi-scale (Swiss-cheese) sets.

## Constructor B launched (2026-12-07 19:26 PT)
bc-d43afc56… → `constructor_B.md`: (1) a self-contained proof of (N93-P) in the needed case, making Theorem A and Corollaries A1–A4 unconditional;
(2) the gain per step for Swiss-cheese sets. Audits after constructor B.
