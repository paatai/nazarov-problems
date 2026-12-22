Curated by Paata Ivanisvili

# Hostile audit of `targets/centroid-circumcentre-2/IDEA_mean_width.md` (N121; mean width, every d ≥ 4; Theorem 2 on |g−o|/R)

File audited: md5 b52d1ad25996baeff5c0450c977064cd (11:27 PT). Base: `targets/centroid-circumcentre-3/blind_reconstruction_A2.md`, md5 3334b871830cb59d6b2289f762c14049, Sections 2 and 4 (read because the task names it as the base). Tuesday 22 December 2026, start 11:27 PT, FIRST VERSION 11:33 PT.

## 1. Verdicts (first version, after one complete reading line by line; own rigorous programs still to run)

| Claim | Verdict so far |
|---|---|
| Theorem 1, d ≥ 7 (base, Section 4; by hand) | VALID |
| Theorem 1, d = 4, 5, 6 (computer check) | VALID; all inequalities proved again with my own program in ball arithmetic (11:38 PT) |
| Theorem 2 (a) | VALID |
| Theorem 2 (b) | VALID WITH FIX: (3.2) was checked only in double precision; my program proves it rigorously (11:38 PT) |

Points found so far: (F1) (3.2) needs ball or interval arithmetic: done, `code_audit_mean_width/prove_poly.py`. (F2) Section 5, Case 1: for r = 1 equality also occurs at τ = −1; the case r = 1 has to be excluded by M(K) > 1.
