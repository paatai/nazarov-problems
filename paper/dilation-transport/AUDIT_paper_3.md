Curated by Paata Ivanisvili

# Hostile paper audit 3 (first auditor of version 3) — paper/dilation-transport, version 3 (N105)

Started 22 December 2026, 02:14 PT. **Preliminary version, 03:05 PT.** Code: `code_audit3/`.
Audited: `main.tex` md5 edcae6a4830b5f27ff35aaf742467f41 (31 pp.).

**Preliminary verdict: ACCEPT WITH FIXES (0 FATAL, 0 MAJOR).** Section 9 has been read line by line: Lemmas 9.1–9.5, Theorem 1.5 (i), (ii), Corollary 1.6 and
Proposition 9.6 are correct and completely proved. The old Sections 2–8 and 10 differ from version 2 only where `REVISIONS.md` says so (compared by program).
All quotations and the new reference [CGS] agree with the sources.
**Problem 11.3 is not open:** for every κ ≤ 1, every measure with a continuous positive density on an interval, and every s in [1−δ,1), condition (H_T) with μ(C) = s
gives nothing better than μ(A) ≥ μ(C). Complete proof: `code_audit3/optional_1.diff` (in preparation); exact example with two gaps: K = (0,1), δ = 1/2,
C = (0,2/5] ∪ [1/2,3/5], K∖A = (2/5,1/2) ∪ (3/5,33/50) ∪ (43/50,1): (H_T) holds and μ(A) = 7/10 < 3/4 = φ_{1,1/2}(1/2).
