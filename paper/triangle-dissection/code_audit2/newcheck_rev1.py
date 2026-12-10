"""Paper audit 2, confirmation of revision 1: each New string of R1-R5 occurs exactly once, each Old string zero times."""
T = open("/workspace/paper/triangle-dissection/main.tex").read()
pairs = [
 (r"Theorems~\ref{thmA}(a)--(c) and~\ref{thmB} and Lemmas~\ref{lem:model} and~\ref{lem:colour} are therefore verified by both passes.",
  r"Theorems~\ref{thmA}(a)--(c) and~\ref{thmB} and Lemma~\ref{lem:colour} are therefore verified by both passes. Lemma~\ref{lem:model} was checked by the hostile audit; the blind reconstruction, which did not see the write-up, proved the same statement for its own encoding (\S\ref{sec:cert})."),
 (r"In the write-up and in the hostile audit, two different SAT encodings of the hypothesis of Lemma~\ref{lem:corner}(ii) with $r=7$ are unsatisfiable for the same $22$ heptiamonds;",
  r"As a cross-check, in the write-up and in the hostile audit two different SAT encodings of the hypothesis of Lemma~\ref{lem:corner}(ii) with $r=7$ are unsatisfiable for the same $22$ heptiamonds (solver only, without certificate);"),
 (r"it shares the cardinality encodings with the main encoding.",
  r"its cardinality constraints use other encodings (ladder and totalizer) from the same library as the main encoding."),
 (r"\texttt{certify.sh} and \texttt{recertify.sh} do this and compare md5 sums with Table~\ref{tab:main}.",
  r"\texttt{certify.sh} does this and records the md5 sums in \texttt{cert\_log.txt}, and \texttt{recertify.sh} also compares them with that log, whose values are those of Table~\ref{tab:main}; these scripts and \texttt{run.py} expect CaDiCaL, drat-trim and lrat-check (compiled from the drat-trim distribution) at the paths set at their top."),
 (r"Every satisfying assignment found in the project was converted into an explicit dissection and checked by an exact checker with arithmetic in $\Q(\sqrt3)$.",
  r"Every dissection reported in this paper (the calibrations below) was converted from a satisfying assignment into an explicit list of triangles and checked by an exact checker with arithmetic in $\Q(\sqrt3)$."),
]
for i, (o, n) in enumerate(pairs, 1):
    print("R%d: Old count %d, New count %d" % (i, T.count(o), T.count(n)))
