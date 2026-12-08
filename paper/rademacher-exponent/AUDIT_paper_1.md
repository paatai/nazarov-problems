# Paper audit 1 — paper/rademacher-exponent (main.tex / main.pdf)

**Status: IN PROGRESS** (audit started 2026-12-07 23:55 UTC).

Audited files: `main.tex` md5 75375672d5fe631c98704b7c693df767, `main.pdf` md5 cd1cfc0d919a9a687c49dddf1a798265 (both match `STATUS.md`).

## Notes taken while reading (to be consolidated)
- md5 values in `STATUS.md` match the files.
- First pass, line by line, all proofs: Lemmas 2.1, 2.2, 2.4, 2.8 (incl. Hoeffding for infinite sums), Lemma 3.1 (HW lower tail,
  constant c0 = min{1, c_HW/(16K1)}), Thm 1.3, Cor 3.2, Prop 3.3, Remarks 3.4, 3.5, Lemma 5.1 (N1)-(N4) (857 check), Lemma 5.2,
  Lemma 5.3 (eps-limit device, log L1 <= 6 B beta L^2), Lemma 5.4 (0.45 - 0.002 - 0.1 >= 1/3), Prop 5.5 (a), (b) (80B, 20B),
  proof of Thm 1.1 (3.6, (log 2)^{-3} <= 4), Cor 1.2 (a)-(c) (Gamma bound, (log u)^p bound), Prop 6.1, Remark 6.2, Lemma 7.1
  (beta', C9), Example 7.2, Lemma 7.3, Prop 7.5 (a)-(c), Remark 7.6 (i)-(iv): no mathematical error found so far.
- Candidate presentation/scope points so far:
  - Abstract: "the corresponding subspace in the original argument has dimension of order log^2" -- NNS only *bound* it by
    O(log^2); §1.2 states this correctly ("of order log^2 at best").
  - Abstract does not say explicitly that the optimal power is open / that 2 <= kappa* <= 4 (STATUS says it does).
  - Heuristic 7.7 uses "white intervals" (NNS App. C terminology) without definition.
  - Spreading statement after Problem 7.4: the constant "C" is not quantified.
