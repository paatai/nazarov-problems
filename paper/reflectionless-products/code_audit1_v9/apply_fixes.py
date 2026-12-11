"""Paper audit 1 (v9): apply the required replacements R1-R4 to a copy of main.tex (each old string must occur once)."""
import sys

FIXES = [
    (r"The ratios of the gaps between two particles of weight $2^{-n}$ are at least $1.008$.",
     r"The ratios of the gaps between two of the particles $T_n(x_{n,i})$ are at least $1.008$."),
    (r"over all gaps and over the gaps between two particles of weight $2^{-n}$, the one-sided",
     r"over all gaps and over the gaps between two of the particles $T_n(x_{n,i})$, the one-sided"),
    (r"For identical particles with a repelling force that depends only on the distance, Georgakopoulos and Kolountzakis",
     r"For identical particles with a repelling force that is a strictly decreasing function of the distance, Georgakopoulos and Kolountzakis"),
    (r"and the proofs of Lemma~\ref{lem:periodiccrit} and Theorem~\ref{thm:ND}, none of which carries a marker.",
     r"and the proofs of Lemma~\ref{lem:periodiccrit} and Theorem~\ref{thm:ND}, none of which carries a marker in the parts that we use, except the sentence marked \newinpaper\ in Step~2 of the proof of Lemma~\ref{lem:periodiccrit}."),
    (r"and found no violation of Lemma~\ref{lem:DMP} in $60$ random and $96$ adversarial configurations with integer weights, in none of which the smallest ratio was at a gap between two particles of the smallest weight;",
     r"and found no violation of Lemma~\ref{lem:DMP} in $60$ random and $96$ adversarial configurations with integer weights; in the adversarial ones, the smallest ratio was never at a gap between two particles of the smallest weight;"),
    (r"The output files \texttt{dg\_refine\_atom.txt} and \texttt{dg\_refine\_random.txt} also contain a floating-point warning.",
     r"Nine of the output files, all except those of \texttt{k8\_test.py}, \texttt{check\_medium.py}, \texttt{dgmin\_test.py} and \texttt{k9p\_check.py}, also contain one floating-point warning of \texttt{qmin.py}."),
]

if __name__ == "__main__":
    src, dst = sys.argv[1], sys.argv[2]
    s = open(src, encoding="utf-8").read()
    for old, new in FIXES:
        n = s.count(old)
        assert n == 1, (n, old)
        s = s.replace(old, new)
    open(dst, "w", encoding="utf-8").write(s)
    print("applied", len(FIXES), "replacements")
