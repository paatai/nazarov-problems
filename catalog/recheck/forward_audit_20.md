Curated by Paata Ivanisvili

# Forward audit, group 20: N229, N231, N237, N147, N150

22 December 2026, first version 15:39 PT, final version 15:42 PT. No earlier work of this reader on any of the five problems. Sources compared: Nazarov's page (archived copy of 28 August 2008; N229, N231, N237), arXiv:math/0301217 (N147), the text of St. Petersburg Math. J. 17 (2006), pp. 728-730 (N150). All five questions are quoted correctly and completely. No DOUBT. Exact text changes: `/tmp/coord/forward/20.md` (12 items; three of them correct a wrong statement: N150 index, N231 short title, N231 sheet).

| Problem | Verdict | Question fully answered? | Audit / blind files (level 1, positive) | Own attack | Text changes |
|---|---|---|---|---|---|
| N229 | **KEEP** | yes (circle; also the line) | `targets/nazarov-q11/`: `audit_hostile.md` / `blind_reconstruction.md`, `blind_reconstruction_2.md` | counterexample recomputed by hand: correct | none |
| N231 | **KEEP, TEXT** | yes, in each reading: k >= 0 no, k in Z without a bound no, k in Z bounded yes | `targets/mini-observations/`: `audit_hostile.md`, `audit_hostile_N231.md` / `blind_reconstruction.md`, `blind_reconstruction_N231.md` | both counterexamples and the main steps of the positive part re-derived: correct | short title is false for one-sided sequences; one sentence on the sheet overstates the checks; two phrases in the index |
| N237 | **KEEP** | yes | `targets/nazarov-q9/`: `audit_hostile.md`, `audit_hostile_F1.md`, `audit_hostile_additions.md` / `blind_reconstruction.md`, `..._F1.md`, `..._additions.md` | own short proof of the negative answer, with a better constant | none (a shorter proof is possible) |
| N147 | **KEEP, TEXT** | yes; the source leaves the form of the question open | `targets/disc-capacity-2/`: `audit_hostile_A.md` / `blind_reconstruction_A.md` | printed proof and extremal family checked line by line: correct | say in the index that the precise form is ours; sheet: status of the additions |
| N150 | **KEEP, TEXT** | yes, as far as a request for an approach can be answered; this is a judgement | `targets/bm-common-approach/` and `targets/beurling-malliavin-common-method/`: `audit_hostile_A.md` / `blind_reconstruction_A.md` in each | printed proof of Theorem 1 checked line by line; Theorems 3, 6, 7 tested on examples: correct | one false phrase in the index; the caveat belongs at the beginning (index, sheet) |

## N229
1. With e^{it}Phi^2 = 1/(2 cos t) one gets f = 2 Phi and g = 2 cos t Phi on {cos t > 0} and f = 0 elsewhere. So f g-bar = 2 on {cos t > 0}, and the integral is 1. The spectra are disjoint, and f, g are in L^p for p < 2.
2. The open point on the sheet (which spectra force the identity) is not part of the question.

## N231
1. *Short title.* "True for uniformly bounded sequences of functions" is false for k >= 0: f_k(z) = z^k is bounded. The theorem is for k in Z. The index text also leaves out this simplest reading.
2. *Checks.* The sheet says that every item has passed the audit and the blind reconstruction. Three additions have the audit only: families of discrete measures in (2), almost periodicity in L^p and uniformly on discs in (3), the Besicovitch variant in (4). The same overstatement is in the verdict in `targets/mini-observations/AUDIT.md`. I re-derived all three; they are true. The first proof on the sheet uses the statement on measures, the blind proof of the answer uses none of them; so the answer itself has both checks.
3. "Sharp" (index) should be "sharp on the scale of Orlicz classes", as on the sheet.

## N237
1. *Own proof.* Let tau be uniform on {0,...,2^m-1} with binary digits b_1,...,b_m, let B_i be the dyadic block of length 2^{m-i} given by b_1,...,b_i, and let b_i be the digit number j_i of x, j_0 = 0, j_{i+1}-j_i = |B_i|/2. Put E_k = {tau = k}, lambda_k = 2^{-k}.
2. For t = 2^{-a} let u_i be the position of j_i-a in B_i, relative to its length. The digits between j_i and j_{i+1} contribute the length of [u_i,u_i+1/2] cap [0,1], and u_{i+1} = 2u_i+1-b_{i+1}. Let S be the sum of these contributions; then M(x) >= S/2. Choose a (depending on x) such that u_i = -sum_k (1-b_{i+k})2^{-k} up to the last steps; this is nearly uniform on [-1,0], and the mean contribution is 1/8.
3. So M >= (1/16-o(1)) m with probability tending to 1, while K = 2^m and the total mass is 1: C(K) >= (1/16-o(1)) log_2 K. The constant on the sheet is 1.9*10^{-8} (for ln K). Test with exact integers for this choice of a: mean contribution 0.1259 per step for m = 1024, against 1/8; M >= S/2 checked directly for m = 3 on all 128 cells.

## N147
1. The source asks to "estimate from below"; Theorems 1 and 2 give the exact order, so nothing is left in this form. The restriction to potentials (constant harmonic part) and to delta >= delta_0 is necessary; I checked both reasons.
2. "As Borichev, Nazarov and Sodin suggested for the interval" is correct (their Section 6.2 has |E|^{c+epsilon}).

## N150
1. *Is "solved" fair?* Yes, with the caveat in front. For: Theorem 1 contains both theorems with the sharp condition on sigma; its proof uses neither of them; there are three different complete proofs, and I checked the printed one. This is what the source asks for, "an approach to the admissibility problem suitable for the two classes of majorants".
2. Against: as a statement Theorem 1 was known (product of two functions), an abstract dual criterion for a majorant and zeros together exists (the sheet says both), and a request for an approach has no sharp criterion. *Recommendation for the final report:* count it, with a footnote "the source asks for an approach"; the same for N147 ("precise form ours").
3. *False phrase in the index:* "by products of majorants of the two classes". Theorem 6 has the factor prod |x-lambda|/l(x), not the indicator function; min(1,|x|) is admissible, but not bounded below by a product of the two classes. The sheet and the paper are correct; `catalog/recheck/LOG.md`, line 676, already notes the phrase, but it was never changed.
4. `REPORT.md` shows only the first 260 characters of the index text. So its row reads "solved: yes", without the sentence that this is a judgement. The new opening fits into the cut (tested with the function of the script); the same for N147 and N231, whose rows break off before the result.
5. Two papers that the sheet does not cite do not change anything: Baranov, Belov, Ulanovskii (arXiv:1509.01030) derive the gap theorem from the second theorem, not conversely; Belov and Havin (arXiv:1309.7130) still use the multiplier theorem for the hard half.

## Outside the group (index texts only, proofs not read)
1. `REPORT.md`, line 16: "A result counts as verified only if it passed both ...". According to their own index texts this is not true for a part of the main answer of N159 ((a) in every dimension; (b) for d >= 4, p >= 2(d+1)/(d+3)), N160 (d >= 4, p >= 2(d+1)/(d+3)) and N219 (d >= 4, p <= 2(d+1)/(d-1)): two readers, no blind reconstruction. The exception should be named in the first sentence of these entries and in line 16.
2. N019, N180 and N183 disclose the same gap, as far as I can see only for additions. The search was by keywords in the 100 entries, so it finds only gaps that an entry discloses itself.
