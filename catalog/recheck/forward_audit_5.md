Curated by Paata Ivanisvili

# Forward audit 5: N064, N067, N068, N076 (problems counted as "solved here")

22 December 2026, 15:37 PT. No own earlier work on these four. (I wrote a blind reconstruction for N069, the finite counterpart of N068.) Quotations were compared with arXiv:math/0510654v3 (PDF pp. 51–53) and arXiv:1003.4237v1 (pp. 8, 14): exact, omissions marked. No DOUBT.

| Problem | Verdict | Question fully answered? | Audit / blind files | Own attack, one line | Text changes |
|---|---|---|---|---|---|
| N064 | **KEEP, TEXT** | Yes. "Order of decay" in the sense of the source's own theorems (different constants in the two exponents) | Upper bound: `gradient-curve-tail-3/audit_hostile_A_sharp.md`, `audit_hostile_B_exact_order.md`, two cross-checks; **no blind reconstruction of the sharp bound**, but a second proof found independently. Lower bound: `gradient-curve-tail/audit_hostile_B.md`, `blind_reconstruction_B.md` (level 1) | Re-derived: balance of time and depth, spacing √log R of the turns, bound 2d−2 for attracting fixed points, 4(6+1/π), Eℓ = π/4. No conflict with known tails | 2 (say what replaces the blind reconstruction) |
| N067 | **KEEP** | Yes, both points: mean < 8 (refutes the expectation; exactly 8 with multiplicity), tail e^(−Θ(m)) | (a) `gef-basins/audit_hostile_A.md`, `_B.md`, `blind_reconstruction_A.md`, `_B.md`; (b) `basin-counts-chains` and `maxima-tail-exponential`, in each `audit_hostile_A.md` and `blind_reconstruction_A.md` (level 1) | ze^z has only two critical points, so its bridge can be seen by hand; M ≤ deg − 1 there because the skeleton is connected; cost of a tree of crests is linear in its area | none |
| N068 | **KEEP, TEXT** | Yes for finite sets of basins (restriction: no vertex of degree one), and no restriction for finite subgraphs. Induced subgraphs: open. All of this stands in sheet, `our_status` and `short_title` | `skeleton-topology-2/audit_hostile_A.md`, `blind_reconstruction_A.md` (level 1); Theorem D: `skeleton-configurations`, the same two files | Identity behind Theorem A derived by hand and by quadrature for 4000 domains; reduction of degree one to an empty bulb checked | 1 (false sentence about the paper) |
| N076 | **KEEP** | Existence of the limit: yes, all α in [1/2, 2]. Value: explicit except at α = 1, where it is a rate function without closed formula; said in all three texts | `jlm-constants/audit_hostile.md`, `blind_reconstruction.md`; `jlm-constants-2` and `jlm-critical-scale`, in each `audit_hostile_A.md` and `blind_reconstruction_A.md` (level 1) | Constant 2/3 derived independently (Jensen's formula and cost of small coefficients); excess cheaper than deficiency at α = 2; ranges join at α = 1 | optional: "first/second/third pass" in `our_status` |

Exact replacements: `/tmp/coord/forward/5.md`.

## N064
The label rests on more than one proof, but "passed … blind reconstruction" is not literally true for the main theorem. The second proof is complete and was found without the first, by a reader who knew the lower bound and so the order to expect; `AUDIT.md` says this, the sheet and `our_status` do not. Both proofs were audited and cross-checked. That meets the purpose of the rule; the text must say it.

## N067
Part (a) depends on "number of basins" meaning different basins. This is the literal reading, and the sheet gives the other count too. Part (b) has two proofs of the upper and three of the lower bound. In (a) a hostile reader could ask for the exact mean; the source does not.

## N068
The weakest of the four as an entry: the source defines neither "finite part" nor "non-trivial", and the answer changes with the reading. It stays, because the printed question is a yes/no question and is answered under the two main readings. In the final report it must never appear without its reading. The classification of all configurations is open and is not asked for the plane.
A random search for a loop saddle with an empty bulb (552 functions, 2779 saddles) met no loop saddle at all, so it is no evidence.

## N076
Who reads "find its value" as "find a formula" will call α = 1 partly answered. The source itself calls α = 1 "the classical large deviations principle", and that is what is proved. The final report should keep the words "no closed formula at α = 1". Statement (g) and the formula for all scales were checked by two readers without a blind reconstruction; they are not needed for the answer.
