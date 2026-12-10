import sys
T = open("/workspace/paper/triangle-dissection/main.tex").read()
olds = [
 r"Theorems~\ref{thmA}(a)--(c) and~\ref{thmB} and Lemmas~\ref{lem:model} and~\ref{lem:colour} are therefore verified by both passes.",
 r"In the write-up and in the hostile audit, two different SAT encodings of the hypothesis of Lemma~\ref{lem:corner}(ii) with $r=7$ are unsatisfiable for the same $22$ heptiamonds;",
 r"it shares the cardinality encodings with the main encoding.",
 r"\texttt{certify.sh} and \texttt{recertify.sh} do this and compare md5 sums with Table~\ref{tab:main}.",
 r"Every satisfying assignment found in the project was converted into an explicit dissection and checked by an exact checker with arithmetic in $\Q(\sqrt3)$.",
 r"The proofs of the two runs have identical sizes, byte for byte.",
 r"Math.SE question 1838617 (2016)",
 r"\bibitem[QA21]{QA2} Math.SE question 2215781",
 r"MathOverflow question 267095 (2017)",
]
for o in olds:
    print(T.count(o), o[:90])
