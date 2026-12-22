Curated by Paata Ivanisvili

# Note for the author of the next version (22 December 2026, 00:24 PT)

A copy of `main.tex` in which only the status sentences are brought up to date with the sheet N068 (Theorems A–C; `targets/skeleton-topology-2/AUDIT.md`) is prepared, but **not applied**, because a full new version of this paper is being written:

- `/tmp/coord/prepared_old_papers/skeleton-topology/main.tex` (md5 f6c7f05b008ab6c939db1c9206263ec3) and `main.pdf` (34 pp., no warnings). It was made from version 2 (`main.tex` md5 dfc8bf41a9472a4df3626cd78c689622), which is the version in this folder.
- `diff paper/skeleton-topology/main.tex /tmp/coord/prepared_old_papers/skeleton-topology/main.tex` shows the changes. Use what you need; do not run `apply.py skeleton-topology`.
- Between 00:20 and 00:23 PT this folder contained the prepared copy as "version 2.1" by mistake. Version 2 is back (all files as committed). If you copied `main.tex`, `REVISIONS.md` or `STATUS.md` in these three minutes, please check the md5.

The places that it changes:

Reason: the second pass on N068 (`targets/skeleton-topology-2/`) proves that every pair in the class $\cD$ has the hot-spot property (H), so that almost surely no vertex of the skeleton has degree one, and that isthmuses and vertices of degree two occur with positive probability. Places of `main.tex` that differ from version 2:

1. Abstract.
   - Old: "This question remains open."
   - New: "(Since this paper was written the question has been answered in the affirmative, in the reading used here: almost surely no vertex of the skeleton has degree one, while isthmuses and vertices of degree two occur with positive probability; see the note in Section~\ref{sec:open}.)"
2. §1.1, last paragraph.
   - Old: "\emph{Question~12.5 remains open}: we neither find a non-trivial almost sure restriction nor show that there is none. Section~\ref{sec:open} lists what is missing."
   - New: "\emph{This paper does not answer Question~12.5}: we neither find a non-trivial almost sure restriction nor show that there is none. In the reading of Question~\ref{q:main} below, it has been answered since, in the affirmative (see the note in Section~\ref{sec:open})."
3. §1.3, after Theorem 1.6.
   - Old: "We do not know a robust example."
   - New: "We did not know a robust example when this paper was written (see the note in Section~\ref{sec:open})."
4. §1.4: added after "We prove the following partial results.": "(Question~\ref{q:isthmus} has been answered since, in the affirmative; see the note in Section~\ref{sec:open}.)"
5. §1.5, after Conjecture 1.10.
   - Old: "If Conjecture~\ref{conj:A} holds, then the absence of cut edges is the only non-trivial almost sure restriction"; "is consistent with Conjecture~\ref{conj:A}, which remains open,"
   - New: "(The second half of this conjecture has been disproved since; see the note in Section~\ref{sec:open}.) If Conjecture~\ref{conj:A} held, then the absence of cut edges would be the only non-trivial almost sure restriction"; "is consistent with Conjecture~\ref{conj:A}, whose first half is open,"
6. §7, remark on (H), item (iv): added "(It has been proved since that every pair in $\cD$ has (H); see the note in Section~\ref{sec:open}.)"
7. §10: new note "Note added in version 2.1" at the beginning (what is answered, and what is still open).
8. Bibliography: new entry [N068].
9. Acknowledgments: the sentence prescribed for new versions (`targets/ROLES.md`, lines 7–9) replaces the earlier one.

The other paper on the same subject, `paper/gef-basins`, has been updated (version 1.1); it cites Corollary 1.12 of this paper for the negative answer to its question on deg(m) − M(m). Please keep this statement, and tell the coordinator if its number changes.
This file can be deleted when the new version is finished.
