# Revisions — paper/sqg-gradient-growth

## Revision 1 (2026-12-07, after paper audits 1 and 2; both PASS WITH MINOR REVISIONS)

Every required change of both audits is applied; no optional change that alters content was taken. Page count unchanged (15 pp.).

| Change | Location | New text (summary) |
|---|---|---|
| Audit 1 R1 = Audit 2 R1 | Proof of Lemma 4.1 | "With r = ℓt, \|ω′(r)\| r dr = ℓ⁻²\|4 − 3t\| t⁻⁴ dt, and" |
| Audit 2 R2 | Theorem 2.2 and the paragraph after it | Header now cites [CMT94] only; added: "Local existence and uniqueness for H^k data, k ≥ 3, are also stated in [Wu97, Prop. 2.1]; [Wu97, §2] attributes the continuation criterion to [CMT94]." |
| Audit 2 R3 | §1.5 | "… there is no explicit lower bound tending to infinity, lim_{M→∞} G_𝕋(M) = ∞ is proved only conditionally (Theorem D), and G_ℝ(M) → ∞ is not proved." |
| Audit 2 R4 | §1.4 | [DEJ, Theorem 3.10] is no longer listed as proved: "Drivas, Elgindi and Jeong [DEJ, Theorem 3.10] stated growth of the L¹ norm of the gradient, in the form 'blow-up or linear growth'; its published proof uses [DEJ, Theorem 2.5], to which the revision [DEJ, v3] gives a counterexample." |
| Audit 2 R5 | After Corollary E | "Equivalently" → "In particular" |
| Audit 1 R2 + Audit 2 R6 (merged) | §7, after Table 1 | "By the proof of Corollary 5.5, R(MΘ₀) → ∞ as M → ∞ whenever the inviscid solution from Θ₀ has unbounded Lipschitz norm; computations with two data and M ≤ 96 cannot decide this and say nothing about the limit of G. The numbers show …" (replaces the false "A fixed datum cannot give G → ∞") |
| Audit 1 R3 = Audit 2 R7 | Remark 8.5 | "transported by a steady divergence-free velocity field u with the same symmetries" |
| Audit 1 R4 | §1.3, after Theorem C | "Letting M → ∞ in the proof of Theorem C we obtain (Corollary 5.5)" |
| STATUS | `STATUS.md` | §1.5 now states the conditional status (as STATUS already claimed); the [Wu97] note updated; md5 values and audit record added. |

Build: three pdflatex passes, no warnings, no undefined references, no over- or underfull boxes; auxiliary files removed.
`main.tex` md5 789568179059fe732748b9a504e182c2; `main.pdf` md5 bfac5afdbcd44bb65dc91663e45a762c.
