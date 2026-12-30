Curated by Paata Ivanisvili

# Integration of N053 (the answer is no): texts for the common files

Nothing below has been entered by the integrator. State of the checks: `AUDIT.md`, Section 2 (two hostile audits VALID, blind reconstruction 1 PROVED at level 2, blind reconstruction 2 still running when this was written).

## (a) `problems.yaml`, entry N053: new values of the fields

- `literature_status`: unchanged (STILL OPEN).
- `progress`: `full`
- `result`: `solved` (answer NO; reasons for "solved" and not "disproved" are in `SHEET_READY.txt`)
- `target`: `ad-regular-zbar-4`
- `papers`: `ad-regular-zbar-rigidity`, `ad-regular-zbar-kernel` (in this order)
- `short_title`:

```yaml
  short_title: 'The kernel z̄/z² on AD-regular sets: the singular integral is bounded on L² if and only if the set is uniformly rectifiable, so there is no purely unrectifiable AD-regular example (question of Jaye and Nazarov)'
```

- `our_status`:

```yaml
  our_status: 'verified (passed hostile audit and blind reconstruction) — answer NO: let μ be an AD-regular measure of dimension 1 in the plane and T_K the singular integral operator with the kernel K(z) = z̄/z². If T_K is bounded on L²(μ), then μ is uniformly rectifiable; so the support of μ is not purely unrectifiable. The converse is a known theorem of David, so for AD-regular measures boundedness is equivalent to uniform rectifiability, as for the Cauchy kernel 1/z. The condition printed in the source (T_μ1 is bounded off the support) gives the same answer. The proof has three parts. (F) If T_K is bounded and μ is not uniformly rectifiable, then some blow-up limit ν of μ does not lie in a line and has constant densities of all orders: with C = (1/z)∗ν and u = K∗ν − λ, ∂̄(t u e^{tC}) + ∂e^{tC} = tγ(t) ∂̄e^{tC} as power series in t, with a scalar function γ. (G) γ is meromorphic in the plane, and if γ has a pole, then ν is a multiple of length on a line. (Y) γ is not entire; this is the new step: along suitable convex polygons ∂P the integrals ∫e^{tC}dz are evaluated by steepest descent, and the main terms cannot cancel, because P is cut out by a half-plane that separates the ends of the lines on which C moves in a fixed direction. Consequence: the only AD-regular measures with unbounded support and constant densities of all orders are the multiples of length on lines. Not claimed: the real kernel Re(z̄/z²) = 4k_{−3/4} and the other kernels k_t with −√2 ≤ t ≤ −t₀ stay open. Without the lower bound in the AD-regularity the statement is false (Jaye–Nazarov). Older results on the sheet: no self-similar set and no uniformly separated Moran set is an example, also for all other non-zero kernels in the span of z̄/z², z/z̄², 1/z, 1/z̄ (self-similar sets); the circles |z| = ((3−√5)/2)^i, i ≥ 0, carry an AD-regular measure for which the principal value of T_K1 vanishes almost everywhere. Paper final, passed two independent paper audits.'
```

- `keywords`: keep the present list; add `Besicovitch projections`, `steepest descent`, `Phragmén–Lindelöf`.
- `status_refs`: keep; add

```yaml
  - label: V. Chousionis, J. Mateu, L. Prat, X. Tolsa, Adv. Math. 231 (2012); for the kernel (Re z)³/|z|⁴ (k_0) boundedness on AD-regular measures is equivalent to uniform rectifiability
    url: https://arxiv.org/abs/1110.1302
    locator: Thm 1.2, Thm 1.3
  - label: X. Tolsa, survey for the ICM 2026; rectifiability and singular integrals, does not mention the question for z̄/z²
    url: https://arxiv.org/abs/2607.16457
```

- `recorded`, `recorded_commit`: to be set by the coordinator.

## (b) One line for `catalog/openness/B_riesz.md`, end of the block P094-Q1

```
- 2026-12-@DAY@, @TIME@ PT: literature status unchanged (STILL OPEN; searches of 29 December 2026 found nothing new). **SOLVED by this project: the answer is no** (two hostile audits, blind reconstruction; sheet N053, `targets/ad-regular-zbar-4/AUDIT.md`): if \(\mu\) is AD-regular of dimension 1 in \(\mathbb C\) and \(T_K\), \(K=\bar z/z^2\), is bounded on \(L^2(\mu)\), or if only \(T_\mu1\) is bounded off \(\operatorname{supp}\mu\), then \(\mu\) is uniformly rectifiable; with David's theorem this is an equivalence. Proof: a counterexample would have a blow-up limit \(\nu\) with constant densities of all orders and a function \(\gamma\) (line of 22 December, 13:38); \(\gamma\) is meromorphic, a pole forces a line, and \(\gamma\) is never entire. The candidates of the lines of 22 December do not exist. Open: the real kernel \(\Re(\bar z/z^2)=4k_{-3/4}\) and the other \(k_t\), \(-\sqrt2\le t\le-t_0\); measures without the lower density bound; AD-regular measures of dimension \(d-1\) for the kernels of Mateu and Prat.
```
In the table of counts at the top of that file nothing changes (literature status).

## (c) Notes for other sheets, papers and targets

1. **`paper/ad-regular-zbar-kernel` (version 2.1, final).** All theorems stay true and are independent of the new proof. Two places say that the question is open. Proposed version 2.2, with these changes only:
   - after "We do not answer Problem~\ref{prob:JN}." (Section 1.1) insert: "\emph{Note added on 30 December 2026.} The answer is no: if $\mu$ is AD-regular and $T_K$ is bounded on $L^2(\mu)$, then $\mu$ is uniformly rectifiable \cite{UR}. The proof there is different and does not use the present paper. For the kernel $K$ it contains the unboundedness in our results on sets with uniformly separated pieces; the results on the other kernels of $\cK$ and the statements on divergence almost everywhere are not contained in it."
   - in Section 15, item (1), before "This is the question itself.": "\emph{Answered on 30 December 2026, see the note in Section~\ref{sec:intro}.}"
   - bibliography, last entry: "\bibitem{UR} Curated by Paata Ivanisvili, \emph{Uniform rectifiability and the kernel $\bar z/z^2$}, 2026, \texttt{paper/ad-regular-zbar-rigidity/main.pdf}."
   - `\date{Version 2.2, 30 December 2026}`; entry in `REVISIONS.md` and `STATUS.md`. The abstract needs no change; it does not claim that the question is open.
2. **`targets/ad-regular-zbar-kernel-4/NOTE.md`** ("statement (Q′) not decided"). Add at the top: "**Superseded on 30 December 2026:** (Q′) is proved in `targets/ad-regular-zbar-4/constructor_Y.md`: no AD-regular ν with unbounded support has constant densities of all orders with an entire γ. The obstruction 3 of this note (cancellation of the dominant contributions for large t) is overcome by the choice of the contour: a half-plane that separates two ends. Facts (A) to (D) stay true; (C) is now empty." In the same way one line in `targets/ad-regular-zbar-kernel-3/AUDIT.md` and `targets/ad-regular-zbar-kernel-2/AUDIT.md`: "The question is answered (no) since 30 December 2026: `targets/ad-regular-zbar-4/AUDIT.md`."
3. **N052** (reflectionless measures for Riesz transforms). In Section "Previous results", item "Structure for all s", the words "(m_2|_D is reflectionless for the kernel z̄/z²)" are still correct. Optional addition: "For this kernel AD-regular reflectionless measures need not be flat (three concurrent lines, concentric circles), but those that satisfy the conservation laws of all orders are flat; see problem N053." No change of the status: the proof for N053 uses holomorphic functions and does not extend to Riesz transforms in higher dimensions as it stands.
4. **N060** (reflectionless measures for d−1 < s < d). No change. The sheet does not mention the kernel z̄/z², and the theorem says nothing about non-integer s.
5. **README, REPORT, OPEN_STATUS, STATE:** N053 moves from "partially solved here" to "solved here". One line for the list of results: "The singular integral with kernel z̄/z² is bounded on L² of an AD-regular measure if and only if the measure is uniformly rectifiable; so the purely unrectifiable AD-regular example that Jaye and Nazarov looked for does not exist. Open: the real part of the kernel."

## (d) Files in `EX/integration/n053/`

| File | Goes to |
|---|---|
| `paper/ad-regular-zbar-rigidity/main.tex`, `main.pdf`, `STATUS.md` | the same path |
| `problems/N053-an-ad-regular-purely-unrectifiable-measure-with/problem.tex`, `problem.pdf` | the same path; replaces the file with md5 0bee97112096d40750bf2f50c3c78ab6 |
| `targets/ad-regular-zbar-4/AUDIT.md`, `INTEGRATION.md` | the same path |
| `SHEET_READY.txt`, `PROGRESS_integrator.md`, `DONE.txt` | not for the repository |

For the target folder the coordinator adds: `constructor_Y.md`, `blind_statements_Y.md` (`EX/blind_inputs/n053_Y_blind_statements.md`), the two hostile audits with their code folders, and the two blind reconstructions.

## (e) What could not be done

- Two entries of the table in `AUDIT.md`, Section 2, were not final: the closing line of hostile audit 1, and level 2 of blind reconstruction 2. The same two lines are in the comment CHECKS in the header of the sheet.
- Paper audits: done on 29 December 2026 by two independent readers, both ACCEPT WITH FIXES; all fixes are applied in version 1.0. Both read Sections 9 and 10 of the paper (Theorems G and F) with the changes D3 to D6 against the audited texts (`STATUS.md` of the paper).
