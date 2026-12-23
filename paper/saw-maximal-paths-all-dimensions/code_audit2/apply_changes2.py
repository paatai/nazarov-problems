"""Applies the changes C1-C8 of audit 2.  usage: python3 apply_changes2.py IN OUT ; every old text must occur exactly once."""
import sys
CH=[
("C1","Section 1.4 (conventions)",
r"In the same way there are at most $(\mathrm e3^d)^v$ $*$-connected sets of $v$ sites that contain a given site.",
r"There are at most $\binom{3^dv}v\le(\mathrm e3^d)^v$ $*$-connected sets of $v$ sites that contain a given site, because their number is at most the number of the subtrees with $v$ vertices that contain the root of a tree in which every vertex has $3^d$ children."),
("C2","Section 7.1",
r"A piece $D$ has neighbours in exactly one site of $\cB$, which we denote by $u(D)$. Indeed, if it had neighbours in two sites of $\cB$, then $\cB$ together with a path through $D$ between these two sites would be a larger $2$-connected graph.",
r"For every piece $D$ there is exactly one site of $\cB$ with a neighbour in $D$, which we denote by $u(D)$. Indeed, if there were two such sites, then $\cB$ together with a path through $D$ between them would be a larger $2$-connected graph."),
("C3","proof of Lemma 10.2, (T2)",
r"By the local lemma of Lov\'asz \cite{EL} all these positions are regular with a probability of at least $(1-2\epsilon)^{I+1}$, if $4n_0\epsilon\le1$.",
r"If $4n_0\epsilon\le1$, then all these positions are regular with a probability of at least $(1-2\epsilon)^{I+1}$. This follows from the proof of the local lemma of Lov\'asz \cite{EL}: by induction on the size of a set $J$ of these positions, the conditional probability that a position $v_i\notin J$ is not regular, given that all positions in $J$ are regular, is at most $\epsilon/(1-2n_0\epsilon)\le2\epsilon$."),
("C4","Section 12, Remark (2)",
r"the isoperimetric inequality of Lemma~\ref{l:well}(2), and the translation invariance",
r"the two properties of well connected cubes in Lemma~\ref{l:well}, and the translation invariance"),
("C8","Section 6.2, after (g2)",
r"Otherwise $z$ is \emph{bad}. This depends only on the sites in $b_z^+$.",
r"There is at most one such cluster, because by (g2) it is itself a connected set as in (g1). If there is none, then $z$ is \emph{bad}. This depends only on the sites in $b_z^+$."),
("C5","abstract, last sentence",
r"This is impossible, because its area is finite.",
r"But an interface of finite area is almost flat near most of its points, a contradiction."),
("C6","before Lemma 6.11 (credit)",
r"If the state of one site is changed, then $F(P)$ changes by at most $1$.",
r"If the state of one site is changed, then $F(P)$ changes by at most $1$. For cubes with sides parallel to the axes a statement like the following lemma is \cite[Section~5(d)]{GM}; we need it for plates in every direction."),
("C7a","beginning of Section 9 (credit)",
r"The proof is an argument by contradiction with a limit $\ell\to\infty$.",
r"The proof is an argument by contradiction with a limit $\ell\to\infty$. That sets of finite perimeter describe the interfaces of large percolation clusters is known from the work on the Wulff crystal; see Cerf \cite{Ce}."),
("C7b","bibliography",
"\\bibitem[DKNPS]{DKNPS}\n",
"\\bibitem[Ce]{Ce}\nR.~Cerf, \\emph{Large deviations for three dimensional supercritical percolation}, Ast\\'erisque \\textbf{267} (2000), vi+177~pp.\n\n\\bibitem[DKNPS]{DKNPS}\n"),
]
if __name__=="__main__":
    s=open(sys.argv[1],encoding="utf-8").read()
    for k,w,a,b in CH:
        assert s.count(a)==1,(k,s.count(a)); s=s.replace(a,b)
    open(sys.argv[2],"w",encoding="utf-8").write(s); print("applied",len(CH),"replacements")
