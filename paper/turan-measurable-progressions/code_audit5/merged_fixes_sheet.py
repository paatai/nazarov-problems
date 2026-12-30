# Curated by Paata Ivanisvili
# Changes of the sheet problems/N129-sharp-constant-in-tur-n-s-lemma/problem.tex for version 2.1 of paper/turan-measurable-progressions: (place, reason, old, new).
# Usage: python3 merged_fixes_sheet.py old.tex new.tex
S = [
('Section 3.3, table of the records, row (j) for clusters and pairs', 'Section 12 is in a final paper now',
 r'''(j) for clusters and pairs; complex zeros for pairs & \texttt{-C4} & both checks; for unions with different $D_i$ hostile audit\\''',
 r'''(j) for clusters and pairs; complex zeros for pairs & third paper, Section~12 & both checks (\texttt{-C4}), paper audits\\'''),
('Proofs in brief, "Complex zeros for pairs"', 'credit (A5-6, A6-4)',
 r'''has more than $n-1$ zeros in a closed vertical strip of width $2\pi/D$. Moreover''',
 r'''has more than $n-1$ zeros in a closed vertical strip of width $2\pi/D$. (For the open strip and for functions that are real on the line in its middle this is a classical fact on Markov functions.) Moreover'''),
('Papers and records, third paper', 'version 2.1',
 r'''version~2, 19~pp., final; its Section~10 was added after the first two paper audits and is verified by a blind reconstruction, and its Section~11, on (f), has passed two paper audits of its own. Audit records: \texttt{targets/turan-measurable-sharp/AUDIT.md}, \texttt{targets/turan-constant-four-M6/AUDIT.md} for (f).''',
 r'''version~2.1, 23~pp., final; its Section~10 was added after the first two paper audits and is verified by a blind reconstruction; its Sections~11, on (f), and~12, on (j) for clusters and pairs, have passed two paper audits each. Audit records: \texttt{targets/turan-measurable-sharp/AUDIT.md}, \texttt{targets/turan-constant-four-M6/AUDIT.md} for (f), \texttt{targets/turan-constant-four-C4/AUDIT.md} for (j).'''),
('Papers and records, "Not yet in a final paper"', 'the first item is in version 2.1 now',
 r'''Not yet in a final paper: (j) for clusters with more than one point, and the complex zeros for pairs (\texttt{targets/turan-constant-four-C4}); the theorem on the capacity,''',
 r'''Not yet in a final paper: the theorem on the capacity,'''),
]


def apply(s):
    for place, why, old, new in S:
        assert s.count(old) == 1, (place, s.count(old))
        s = s.replace(old, new)
    return s


if __name__ == '__main__':
    import sys
    open(sys.argv[2], 'w').write(apply(open(sys.argv[1]).read()))
    print(len(S), 'changes applied')
