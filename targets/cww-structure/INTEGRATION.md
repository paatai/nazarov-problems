Curated by Paata Ivanisvili

# INTEGRATION: N034, complete description of B on (1, √3)

29 December 2026, 20:46 PT. Both checks have passed: hostile audit VALID WITH FIXES (all fixes are built into the paper), blind reconstruction (level 1) PROVED. Paper audits: both done, the paper is final (version 1.1, 23:02 PT); the texts below that call it a draft were written before. Whether the label is "solved" or "partial" is decided by the three new readers; both versions are given.

## (a) `problems.yaml`, entry N034: new fields

Unchanged: `id`, `slug`, `title`, `area`, `catalog_ids`, `source`, `source_short`, `year`, `literature_status: PARTIALLY SOLVED`, `solution_citation: ''`, `openness_file`, `status_refs`.

Version 1, "solved":

```yaml
  our_status: 'verified (passed hostile audit and blind reconstruction) — solved: complete description of 𝔹 on (1,√3) by its extremal splittings, computer-assisted; no closed formula. There are disjoint intervals (arcs) I_s, one for every dyadic rational s > 0, with dense union in (1,√3). Every point of an arc has exactly one extremal splitting (a,b), M(a,b) = x; its ends lie in the arcs of the two dyadic neighbours of s (for an integer s: a in I_{s−1}, with I_0 = {1}, and b > √3). The points outside the arcs have none; they form a set of positive measure. This gives a recursion of the type of the dyadic suspension bridge that computes 𝔹 with the error O(16^(−n)) after n dyadic levels, and the constant c of N033. 𝔹 is C¹ on (1,∞), real-analytic on every arc, with a corner at 1. The points a_i where Eriksson''s majorant is attained (26 December 2026) lie in the arcs with integer labels. Not known: a closed formula for 𝔹 or for the end points of the arcs, a proof without a computer. Paper: draft, paper audit pending. Earlier results (6 December 2026): 𝔹 is not of the form αΦ+β on any subinterval of (0,√3); certified lower bound for 𝔹 with error below 3.7·10⁻⁷'
  papers:
  - cww-structure
  - cww-constant
  target: cww-structure
  progress: full
  result: solved
  short_title: 'The Chang–Wilson–Wolff Bellman function on (1, √3): complete description by extremal splittings, a dyadic bridge between intervals'
  keywords:
  - Bellman function
  - Chang–Wilson–Wolff inequality
  - square function
  - dyadic martingales
  - extremal splittings
  - dyadic suspension bridge
  - four-point inequality
  - computer-assisted proof
  recorded: '2026-12-29 HH:MM PT'
  recorded_commit: '(commit)'
```

Version 2, "partial": the same text with "— partial: the extremal splittings of 𝔹 on (1,√3) are described completely (computer-assisted), but there is no closed formula for 𝔹." in place of "— solved: complete description of 𝔹 on (1,√3) by its extremal splittings, computer-assisted; no closed formula.", and with

```yaml
  progress: partial
  result: partial
  short_title: 'The Chang–Wilson–Wolff Bellman function on (1, √3): all extremal splittings, no closed formula'
```

(The field `papers` is used in other entries with several papers; if it is not wanted here, drop it. The old audit record `targets/cww-constant/AUDIT.md` is still named on the sheet.)

## (b) The sheet `problems/N034-what-is-b-on-1-3/problem.tex`

It has the version "solved" of the header (md5 f87e6c6c361218be12061872473a0cd9, 7 pages) and starts from the file of commit 820fdf87b. For "partial" replace the line that begins with `\textbf{Our progress:}` by the following one (also in `header_partial.tex`), and in the first sentence of Section 3 "solved" by "partial".

```latex
\textbf{Our progress:} verified (passed hostile audit and blind reconstruction) --- partial: the extremal splittings on $(1,\sqrt3)$ are described completely (computer-assisted), but there is no closed formula for $\mathbb B$. There are disjoint intervals (arcs) $I_s$, one for every dyadic rational $s>0$, with dense union in $(1,\sqrt3)$. Every point of an arc has exactly one extremal splitting. Its ends lie in the arcs of the two dyadic neighbours of $s$ (for an integer $s$: in $I_{s-1}$, with $I_0=\{1\}$, and beyond $\sqrt3$). The points outside the arcs have none. This gives a recursion of the type of the dyadic suspension bridge, which computes $\mathbb B$ with the error $O(16^{-n})$ after $n$ dyadic levels. The end points of the arcs are known only numerically. The paper is a draft, and its audit is pending. See Section~\ref{sec:own}.
```

When the paper audits are finished, change on the sheet: the end of the header line, the entry "Paper:" and the paragraph "State of the checks".

## (c) `catalog/openness/A2_weights.md`, block P135-Q2: one line at the end

- **Update 2026-12-29 (PT):** status in the literature unchanged (PARTIALLY SOLVED, L. Eriksson; he leaves \(\mathbb B\) between the contact points open; a short search of 29 December found no other work). The question is answered by this project in the second form of the statement ("say which splittings are extremal"): there are disjoint intervals \(I_s\), \(s>0\) dyadic, with dense union in \((1,\sqrt3)\); every point of \(I_s\) has exactly one extremal splitting, with ends in the intervals of the two dyadic neighbours of \(s\) (for integers: in \(I_{s-1}\) and beyond \(\sqrt3\)); the other points have none. Recursion with error \(O(16^{-n})\); computer-assisted; no closed formula. Hostile audit VALID WITH FIXES, blind reconstruction (level 1) PROVED (`targets/cww-structure/AUDIT.md`, `paper/cww-structure`, draft).

## (d) Pointer sentences for other files (text only, not inserted)

**Sheet N033** (`problems/N033-*/problem.tex`), at the end of the paragraph "Thus 1.286112477243 ≤ c ≤ …", after "A closed form of $c$ is not known.":

```latex
A second proof for the value of $c$ is part of the complete description of $\mathbb B$ on $(1,\sqrt3)$ (sheet N034, 29~December 2026): with $\psi(a,b)=\frac12(\Phi(a)+\Phi(b))-\Phi(M(a,b))$ one has $c=1/(2(\Phi(1)-V_0))$, $V_0=\sum_{j\ge0}2^{j+1}\psi(a_j,b_j)$, where $a_j,b_j$ are the points of \cite{Er26}; certified value $c=1.286112477438938997772\ldots$
```

**`paper/cww-constant/main.tex`** (version 1.2; the changes give version 1.3, results and proofs unchanged). Three places:
 1. Section "note" (`sec:note`), last paragraph: replace "Open remain a closed form of $c$ and a complete description of $\BB$ on $(1,\sqrt3)$." by

```latex
A complete description of $\BB$ on $(1,\sqrt3)$ by its extremal splittings is given in the companion paper \emph{The Bellman function of the Chang--Wilson--Wolff problem between $1$ and $\sqrt3$} (29~December 2026, computer-assisted). It confirms the picture suggested in Section~\ref{sec:numerics}: intervals with long jumps, and cascades between them. A closed form of $c$ or of $\BB$ is not known.
```

 2. Subsection "Numerical picture and open problems": replace "A closed form of $c$, and a description of $\BB$ on $(1,\sqrt3)$, remain open (see the note in Section~\ref{sec:note})." by "A closed form of $c$ remains open; for the description of $\BB$ on $(1,\sqrt3)$ see the note in Section~\ref{sec:note}."
 3. Introduction, "So two questions are left open: the value of $c$, and the behaviour of $\BB$ on $(1,\sqrt3)$.": no change of the text; it describes the source. If wanted, add "(See the note in Section~\ref{sec:note} for both.)"

The six long-jump intervals found numerically there are $I_1$, $I_{3/2}$, $I_2$, $I_{5/2}$, $I_3$, $I_4$.

## (e) Entry for the log in `PROGRESS.md` (section "Fourth run")

- 2026-12-29 HH:MM PT — **N034: partial → solved in this repository** (or: **stays partial**). What is the Bellman function of the Chang–Wilson–Wolff problem between 1 and √3? Nazarov, Vasyunin and Volberg wrote that they "do not have any clear idea" there. Now all extremal splittings are known: disjoint intervals I_s, one for every dyadic s > 0, with dense union; a point of I_s splits, in exactly one way, into points of the intervals of the two dyadic neighbours of s; the other points have no extremal splitting. This is a bridge as on [0, 1], with intervals in place of points, and it computes the function with the error 16^(−n). Computer-assisted, no closed formula. It builds on L. Eriksson's working paper of 26 December (the constant c and the points a_i). Hostile audit VALID WITH FIXES, blind reconstruction (level 1) PROVED. New paper `cww-structure` (26 pages), draft, paper audits pending. If "solved": counts, relative to the state of 18:47 PT: 101 solved here (84 solved, 17 disproved), 55 partial, 81 solved in the literature, 0 open. `targets/cww-structure/AUDIT.md`.

## (f) Files created or changed (relative paths of the repository)

- `paper/cww-structure/main.tex`, `main.pdf`, `STATUS.md` (new; 26 pages, md5 of main.tex 2c0ea903d9f54316f9d944028a51278a)
- `paper/cww-structure/code/`: `README.md`, `scaled.py`, `four_points.py`, `chain.py`, `zone_graph.py`, `zone_tree.py`, `zone_ends.py`, `zone_far.py`, `run_zones.py`, `global_g.py`, `left.py`, `identities.py`, `evaluate.py`, `run_eval.sh` and the outputs `*_output.txt` (new)
- `paper/cww-structure/code/second/`: programs and logs of the blind reader (copied from `n034_blind_code`, run again on 29 December: same output; `four_point_log.txt` is new)
- `problems/N034-what-is-b-on-1-3/problem.tex`, `problem.pdf` (changed)
- `targets/cww-structure/AUDIT.md`, `INTEGRATION.md` (new)
- To be copied by the coordinator into `targets/cww-structure/`: `constructor_A.md`, `blind_statements_A.md`, `code_A/`, `n034_audit_hostile_A.md` with `n034_audit_hostile_A_code/`, `n034_blind_reconstruction.md`. (Done; the programs of the hostile auditor were added only on 31 December 2026, with relative paths.)
- Not for the repository: `SHEET_READY.txt`, `header_partial.tex`, `header_solved.tex`.

## (g) Not done, open points

1. Paper audit (list of points in STATUS.md). The proof in the paper is a combination of three proofs; as a whole it has been read only by the integrator.
2. The label "solved" or "partial".
3. Not known, and said so in the paper and on the sheet: a closed formula, a direct characterization of the end points of the arcs, a proof without a computer, explicit constants in the error bound.
4. The entry of N033 in `problems.yaml` needs no change.
