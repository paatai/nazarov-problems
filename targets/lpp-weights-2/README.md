Curated by Paata Ivanisvili

# Many maximal paths for every law with an atom (problem N211)

**Result (31 December 2026).** Directed last-passage percolation on ℤ^d, d ≥ 2, i.i.d. weights ω with any non-degenerate law. There are exponentially many maximal paths, outside an event of exponentially small probability, for paths of length n and for paths to a point of a cone, if and only if the law has at least one atom and E e^{tω₀⁺} < ∞ for some t > 0.

**Without the rate (part C).** With a probability that tends to 1 there are exponentially many maximal paths for every law with at least one atom and ∫₀^∞ P(ω₀ > s)^{1/d} ds < ∞, for example if E(ω₀⁺)^q < ∞ for some q > d.

Before: only for purely atomic laws with E|ω₀| < ∞ (`paper/lpp-weights`, version 2). Example that was open: ½δ₀ + ½Unif[1,2].

| File | Content |
|---|---|
| `AUDIT.md` | record: statements, checks, fixes, what is new, what is open |
| `constructor_A.md` | part A, every law with an atom: complete proof |
| `blind_statements_A.md` | the statement as it was given to the blind reader |
| `audit_hostile_A.md` | hostile audit: valid with fixes (entered) |
| `blind_reconstruction_A.md` | blind reconstruction, level 1: proved |
| `constructor_B.md` | part B, no integrability: complete proof |
| `blind_statements_B.md`, `audit_hostile_B.md`, `blind_reconstruction_B.md` | the same for part B |
| `constructor_C.md` | part C, without the exponential rate: complete proof |
| `blind_statements_C.md`, `audit_hostile_C.md`, `blind_reconstruction_C.md` | the same for part C |
| `code/` | programs that test the contours of part B and the replacements of part C, and their output |

Sheet: `problems/N211-countable-value-sets-and-unbounded-weights/problem.pdf`, items (F), (G), (H) and the appendices.
