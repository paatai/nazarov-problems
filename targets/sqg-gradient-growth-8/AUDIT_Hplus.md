Curated by Paata Ivanisvili

# AUDIT: Theorem H⁺ (target sqg-gradient-growth-8, N165): compression of a level line at the rate M^β‖∇θ₀‖_∞, for every β < 1

Written by the integrator, 30 December 2026, 11:23 PT. All checks were made by automated readers, not by human referees.

**Result.** No new bound for G(M). N165 stays partial. Theorem H⁺ contains Theorem H of `constructor_A.md` (β < 2/3) and replaces it on the sheet as Theorem E.

| file | md5 |
|---|---|
| constructor_Hplus_audited.md (the text that was audited, 30 December 2026) | 7eb803026bce4e23572ab599c08bf9e9 |
| constructor_Hplus.md (the same text with the fixes; every change is marked) | b13aa2448bd8aa9c08f482ccd7185c1e |
| audit_hostile_Hplus.md (08:53 to 09:22 PT) | 99f5cb6fd0cf36765c63a9382b662269 |
| blind_statements_Hplus.md | 1e5ec6049872a4dafcf96e9918e1813f |
| blind_reconstruction_Hplus.md | 631d1a20d5e7e1da7d1608488ab50d6a |

## Verdicts

| claim | hostile audit | blind reconstruction |
|---|---|---|
| Theorem H⁺ | VALID WITH FIXES (statement and interpretation; no proof changes) | PROVED at level 1 (complete 11:03 PT), with slightly better constants |
| Lemmas 2.1, 3.1, 4.1, 4.2, 5.1–5.3, 6.1, Propositions 6.2, 7.1, Theorem 6.3, Section 8 (a)–(d) | VALID | other lemmas; the main estimate has a different proof, see below |
| Quoted results (Q1)–(Q6) | quoted correctly; three slightly more general forms checked | see `AUDIT.md` (Lemmas 7.1, 7.2, 7.4, (7.6) of target 6; Theorems E, E′, E2; Theorem H, Steps 1, 2) |

**The blind reconstruction** (08:53 to 11:03 PT; `blind_reconstruction_Hplus.md`, one test program in `code_Hplus_blind/`). The reader had the statement in its first form (before F1) and four results as given: Lemma 7.1, Key lemma 1 with formula (7.6), and the statements 7 and 8 on the wall and on the corner. These are among the quoted results (Q1) to (Q6), which were checked in `AUDIT.md`; he did not prove them again. Everything else is his own.
- *The same as in the constructor's proof:* the steady flow, the front of height κ^ε, the compression at the saddle P, the transport to the wall, the corner at O, and the reduction to ‖∇Θ‖_∞ ≤ κ^(−2) (case (A) is exactly the case in which this fails, as in F3).
- *Different:* the main estimate, that the front at P has a deficit of at most κ^(1−o(1)). He compares the front with a linear reference solution that has the same tail, by a functional which is one half of the integral of the squared distance of the level lines (for fixed y a Wasserstein distance); the self-interaction of the deficit drops out by antisymmetry.
- *Form of case (B).* He noticed himself that the clause on the time is empty if ρ is not connected with the rate (his Section 9.5(a)), and his proof gives the corrected form F1: û₁(ρ,0,t) ≥ 0.01κ^ε and û₁(0,0,t) = 0 give the mean value ≥ r = 0.01κ^ε/ρ over the segment of length ρ ≤ κ^(1−2ε−ε/20), and |I'| ≥ 180·log(1/κ)·ρκ^(−ε) = 1.8·r^(−1)·log(1/κ).
- The integrator compared the final statement and Sections 2.3, 2.4, 8.3 and 8.4 with the sheet; he did not check the new estimate line by line.

## Fixes of the hostile audit, and where they are

| fix | content | constructor_Hplus.md | sheet |
|---|---|---|---|
| F1 | in case (B) ρ was not connected with the rate, so the clause on the time was empty; now: the mean of the compression over a segment of length ρ is ≥ r = 0.01κ^ε/ρ during a time ≥ r^(−1)·log(1/κ) | theorem, Section 9 | Theorem E, case (b) |
| F2 | (B) is neither the necessary condition for an exponent above 1 nor a sufficient one | header | "In plain words: what is missing", third open question |
| F3 | case (A) means that the gradient itself has grown by a factor ≥ κ^(−2+5ε) | theorem, last section | Theorem E, case (a) |
| C1 to C9 | small additions | at the places named in the audit | – |
| C10 | rename letters with several meanings | not done; for a paper | – |
| Section 7 | credits, among them Kiselev, Ryzhik, Yao, Zlatoš (2016) | end of the text | "Mechanism" of Theorem E |

## What the integrator did

He read the text and the audit once, applied the fixes, compared the statement on the sheet with the proved one (M = 1/κ, 11ε ≤ 1−β: case (a) M^(2−5ε) ≥ M^(1+β), case (b) r ≥ M^(1−11ε)‖∇θ₀‖_∞), and compared the blind report with the statement. This was not a second audit.
