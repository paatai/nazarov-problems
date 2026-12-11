"""Required fixes of paper audit 2 (version 11): exact old -> new replacements.

Usage: python3 apply_fixes.py SRC_MAIN_TEX OUT_MAIN_TEX
Checks that every old string occurs exactly once in SRC, applies the
replacements in order, checks that every new string then occurs exactly once,
and writes OUT.  Exits with status 1 on any count mismatch.
"""
import sys

FIXES = [
    # R1: proof of Lemma potential, the periodicity of V
    (r"\newinpaper\ The derivative of $\cV(\cdot+1)-\cV$ vanishes",
     r"The derivative of $\cV(\cdot+1)-\cV$ vanishes"),
    # R2: proof of Lemma periodiccrit, Step 2
    (r"\newinpaper\ If $|m|\ge N+R_1$, then",
     r"If $|m|\ge N+R_1$, then"),
    # R3: section 1.13, version 11, the audit of the thirteenth pass
    (r"it rechecked the two steps marked \newinpaper\ in the proofs of Lemmas~\ref{lem:potential} and~\ref{lem:periodiccrit}, and it tested",
     r"it checked the two steps of the proofs of Lemmas~\ref{lem:potential} and~\ref{lem:periodiccrit} that were added in writing the eighth version, and it tested"),
    # R4: section 1.13, version 11, the marker sentence
    (r"The two steps marked \newinpaper\ in the proofs of Lemmas~\ref{lem:potential} and~\ref{lem:periodiccrit} keep their markers, which record that the checks of the pass in which they were added did not see them; both checks of the thirteenth pass checked them.",
     r"The derivation of the periodicity of $\cV$ in Lemma~\ref{lem:potential} and the count of the terms in Step~2 of the proof of Lemma~\ref{lem:periodiccrit}, which carried the marker \newinpaper\ in versions 8 to 10, were checked by both checks of the thirteenth pass and no longer carry a marker."),
    # R5: section 1.13, Markers (legend)
    (r"which no proof uses. Statements that rest on marked statements carry the same qualification.",
     r"which no proof uses. Statements that rest on marked statements carry the same qualification. A marked statement or step that both checks of a later pass checked no longer carries a marker, and an addition marked \newinpaper\ that one check of a later pass checked carries the qualification \onepass\ instead, as listed above."),
    # R6: start of Section 16
    (r"none of these carries a marker, except one step in each of the proofs of Lemmas~\ref{lem:potential} and~\ref{lem:periodiccrit}, marked \newinpaper, and the consequence of Theorem~\ref{thm:IPs} in $\R^d$, also marked \newinpaper, which we do not use.",
     r"none of these carries a marker, except the consequence of Theorem~\ref{thm:IPs} in $\R^d$, marked \newinpaper, which we do not use."),
    # R7: start of Section 17
    (r"none of these carries a marker, but, as in Section~\ref{sec:LG}, the proofs of Lemma~\ref{lem:potential}, which gives the periodicity of $\cV$ used in Theorem~\ref{thm:stretch}, and of Lemma~\ref{lem:periodiccrit}, on which Proposition~\ref{prop:minrefl} rests, each contain one step marked \newinpaper.",
     r"none of these carries a marker."),
    # R8: start of Section 18
    (r"none of these carries a marker, but, as in Sections~\ref{sec:LG} and~\ref{sec:gaplaw}, the proofs of Lemma~\ref{lem:potential} and of Lemma~\ref{lem:periodiccrit}, on which Propositions~\ref{prop:minrefl} and~\ref{prop:straddlechar} rest, each contain one step marked \newinpaper; the audit and the blind reconstruction of the thirteenth pass both checked these two steps.",
     r"none of these carries a marker."),
    # R9: section 1.13, version 11, the files of the blind reconstruction
    (r"the blind reconstructions of the eleventh and twelfth passes, and the statements. It did not see",
     r"the blind reconstructions of the eleventh and twelfth passes, the statements and the description of its role. It did not see"),
]


def main():
    src, out = sys.argv[1], sys.argv[2]
    s = open(src, encoding="utf-8").read()
    ok = True
    for i, (old, new) in enumerate(FIXES, 1):
        c = s.count(old)
        print(f"R{i}: old occurs {c} time(s)")
        if c != 1:
            ok = False
    if not ok:
        sys.exit(1)
    for old, new in FIXES:
        s = s.replace(old, new, 1)
    for i, (old, new) in enumerate(FIXES, 1):
        c = s.count(new)
        if c != 1 and new != "none of these carries a marker.":
            print(f"R{i}: new occurs {c} time(s)")
            ok = False
    print("none of these carries a marker. ->", s.count("none of these carries a marker."))
    open(out, "w", encoding="utf-8").write(s)
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
