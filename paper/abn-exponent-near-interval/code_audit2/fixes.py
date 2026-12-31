# Curated by Paata Ivanisvili
# The proposed changes (old text, new text). The program tests that every old text occurs exactly once in main.tex
# and writes main_fixed.tex. Usage: python3 fixes.py main.tex
import sys
F=[
("1a",r"""then the components of $S$ and of $T$ that have distances $\ge\varrho$ from $K$ and contents $>\alpha c$ are contained in the union of at most $\nu_0$ intervals of length $18c$.""",
r"""then there are integers $\nu_S,\nu_T\ge0$ with $\nu_S+\nu_T\le\nu_0$ such that the components of $S$ that have distances $\ge\varrho$ from $K$ and contents $>\alpha c$ are contained in the union of $\nu_S$ intervals of length $18c$, and the components of $T$ with these two properties are contained in the union of $\nu_T$ intervals of length $18c$."""),
("1b",r"""Every component as in the lemma has its midpoint at a distance $<8c$ from the midpoint of a selected component of type~2 with a content $>\alpha c$, and its length is at most $2c$. So we can take""",
r"""Every component as in the lemma has its midpoint at a distance $<8c$ from the midpoint of a selected component of type~2 of the same set with a content $>\alpha c$, and its length is at most $2c$. As $N_2$ counts the selected components of both sets, we can take"""),
("1c",r"""By Lemma~\ref{l:heavy} the components of $S^h$ and $T^h$ at a distance $\ge\varrho$ from $K$ lie in at most $\nu_0$ intervals of length $18c$. We take only intervals that contain such a component.""",
r"""By Lemma~\ref{l:heavy} the components of $S^h$ at a distance $\ge\varrho$ from $K$ lie in $\nu_S$ intervals of length $18c$, and those of $T^h$ lie in $\nu_T$ intervals of this length, where $\nu_S+\nu_T\le\nu_0$. We take only intervals that contain such a component; an interval that is used for both sets is counted twice."""),
("2",r"""A first test case are two sets that consist of three intervals of comparable lengths at comparable distances.""",
r"""A first test case are two sets that consist of three intervals of comparable lengths at comparable distances, where in each set one interval is shorter than a quarter of the set. (If all components of one of the sets have at least a quarter of its measure, then the answer is yes; see \cite{PS}.)"""),
("3",r"""The problem sheet \cite{PS} lists further cases.""",
r"""The problem sheet \cite{PS} lists further cases. (Theorem~\ref{t:main}, Corollary~\ref{c:meas} and a weaker form of Theorem~\ref{t:diff} are also listed there, with sketches of proofs.)"""),
("4",r"""of linear functions of $\im z$ in the half-planes, and of harmonic functions whose boundary values are step functions.""",
r"""of a real multiple of $\im z$, and of harmonic functions whose boundary values are sums of a continuous function and of a step function."""),
("5a",r"""$I$ is a finite union of open intervals with $\overline I\subset(z_0-R,z_0+R)$.""",
r"""$I$ is a finite union of open intervals with disjoint closures and with $\overline I\subset(z_0-R,z_0+R)$."""),
("5b",r"""whose boundaries $\partial V_l$ in $\Omega$ consist of finitely many analytic arcs, and let""",
r"""whose boundaries $\partial V_l$ in $\Omega$ consist of finitely many arcs that are analytic up to their end points, and let"""),
("5c",r"""and $V_i=\{\abs z\ge\varrho_i\}$, $0\le i\le i_1$.""",
r"""and $V_i=\{z\in\Omega:\abs z\ge\varrho_i\}$, $0\le i\le i_1$."""),
("6",r"""The proof is the one of \cite[Theorem~1.3(c)]{SI}, with Theorem~\ref{t:main} in the place of the assumption there.""",
r"""We follow the proof of \cite[Theorem~1.3(c)]{SI}, with Theorem~\ref{t:main} in the place of the assumption there. Since $\Sigma$ is fixed, the compactness argument is replaced by a finite family of sets."""),
("7",r"""The bound \eqref{pi} is known if $\Sigma$ is an interval (\cite{AS}, \cite{SI}; for the stability""",
r"""The bound \eqref{pi} is known if $\Sigma$ is an interval (\cite{AS}, \cite{Iv}, \cite{SI}; for the stability"""),
("8a",r"""In the main estimate the measure of $T_n\setminus K$ comes in only through the inequality""",
r"""In the main term of the main estimate the measure of $T_n\setminus K$ comes in only through the inequality"""),
("8b",r"""this is smaller than $\abs S\abs T$.""",
r"""this is at most $\abs S\abs T$, with equality only for two intervals."""),
("9",r"""\item[3.] $K_1\ge2$ with""",
r"""\item[3.] A number $K_1\ge2$ (not the interval $K_1$ of Section~\ref{s:max}) with"""),
("10a",r"""Let $q=40\,\delta\log\frac1\delta$.""",
r"""Let $q=40\,\delta\log\frac1\delta$; so $q\ge200\,G$."""),
("10b",r"""Let $q=20\,C_5G\log\frac1G$.""",
r"""Let $q=20\,C_5G\log\frac1G$; so $q\ge200\,G$, because $C_5\ge10$."""),
]
if __name__=="__main__":
    s=open(sys.argv[1],encoding="utf-8").read(); ok=True
    for k,o,n in F:
        c=s.count(o); print(k,c); ok&=(c==1)
        s=s.replace(o,n)
    open("main_fixed.tex","w",encoding="utf-8").write(s); print("all old texts occur exactly once:",ok)
