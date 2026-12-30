# Curated by Paata Ivanisvili
# The fixes of the first paper audit of cauchy-combs, version 1 (md5 of main.tex 65763f46494e2c04dd938d8aff08fa38).
# Usage: python3 fixes.py old_main.tex new_main.tex ; every old text must occur exactly once.
import sys
FIX = [
("m1", r"every measurable way to pair the points of a circle without crossings is realized almost everywhere by the outside of a compact connected set.",
 r"every measurable way to pair the points of a circle that preserves length and has no crossings is realized almost everywhere by the outside of a compact connected set."),
("m2", r"We characterize the combs that occur by rules for sets that do not cross and by one condition at almost every line that does not end at an atom. For measures on a line this is the known condition for the comb-like domains of Melnikov, Poltoratski and Volberg.",
 r"The combs satisfy rules for sets that do not cross and one condition at almost every line that does not end at an atom, and every such comb without atoms occurs. For measures on a line the combs are the comb-like domains of Melnikov, Poltoratski and Volberg, and the condition extends the one that they found for rectifiable domains."),
("m3", r"consists of $2N$ points $q_1,\dots,q_{2N}$ of $\Sm$ in the positive order, an involution",
 r"consists of $2N$ points $0\le q_1<\dots<q_{2N}<2\pi m$ of $\Sm=\R/2\pi m\Z$, an involution"),
("m4", r"They have lines, by the symmetry $z\mapsto\overline z$; here $A=\Sm$, and the conditions (iii) and (iv) are empty.",
 r"They have lines: a primitive $U+iV$ of $F$ maps the upper half-plane conformally onto a domain $\{u+iv:0<v<\pi m,\ u>h(v)\}$, the inverse map together with its reflection $z\mapsto\overline z$ is a system of lines (compare Section~\ref{s:line}), and $h=-\infty$ almost everywhere, because almost every line ends on the support. So $A=\Sm$, and the conditions (iii) and (iv) are empty."),
("m5", r"and the complement of the image can be any full continuum.",
 r"and the complement of the image can contain an arbitrary full continuum \cite[Theorem~1.3]{Glue}."),
("c1", r"converges in $L^1(B(0,K))$ to $\pm\pi g(x)n$ on the two sides of $\R l$,",
 r"converges in $L^1(B(0,K))$ to $\pi g(x)n$ on the two sides of $\R l$,"),
("c2", r"\iint_{A}\varphi(Z)|Z_u|^2du\,dv=\int_{Z(A)}\varphi\,dA\qquad\text{for measurable $A\subset\Omega^*$ and Borel functions $\varphi\ge0$.}",
 r"\iint_{E}\varphi(Z)|Z_u|^2du\,dv=\int_{Z(E)}\varphi\,dA\qquad\text{for measurable $E\subset\Omega^*$ and Borel functions $\varphi\ge0$.}"),
("c3", r"We consider levels $u$ for which $\{U=u\}$ has area $0$, Proposition",
 r"We consider levels $u$ for which $\{U=u\}$ has area $0$, $\{H=u\}$ has length $0$, Proposition"),
("c4", r"By (i) and (ii) $a(v)$ is unique; so the map $a$ is measurable.",
 r"By (i) and (ii) $a(v)$ is unique. So the graph of $a$ is a measurable set, and $a$ is measurable."),
("c5", r"By \eqref{eq:most}, (c) and Fatou's lemma there is a set of positive measure of $v\in V'$ for which",
 r"Since $V'\cap A=\varnothing$, by \eqref{eq:atomsets} the part of $V'$ in the sets $\{e_n=x_j\}$, $j\le j_k$, has a measure that tends to $0$. So by \eqref{eq:most}, (c) and Fatou's lemma there is a set of positive measure of $v\in V'$ for which"),
("c6", r"are at most the integral of $|F\cdot\mathbf n|$, where $F\cdot\mathbf n$ is the component of $\nabla U$ in the direction normal to the segments.",
 r"are at most the integral of $|\nabla U\cdot\mathbf n|$, where $\mathbf n$ is the unit normal of the segments."),
("c7", r"By (a) the classes of $v_0$ and $v_0'$ of the level $H_0+1$ are the same class $C^*$; by (C2) $\tau$ maps it to itself.",
 r"By (C2) the classes of $v_0$ and $v_0'$ of the level $H_0+1$ are the same class $C^*$, and $\tau$ maps it to itself."),
("c8", r"in Proposition~\ref{prop:balance} are determined by the comb up to a common factor.",
 r"in Proposition~\ref{prop:balance} are determined by the comb and by the zeros of the functions $l$ on the atoms up to a common factor."),
("c9", r"For an atom $x_j$ the integral of $|w-x_j|^{-1}d\nu(w)$ over $\C\setminus\{x_j\}$ is finite",
 r"Let $x_j$ be an atom. The integral of $|w-x_j|^{-1}d\nu(w)$ over $\C\setminus\{x_j\}$ is finite"),
("c10a", r"\emph{Positive measures on finite unions of arcs with vanishing Cauchy transform}, companion preprint, version~2, 2026.",
 r"\emph{Positive measures on finite unions of arcs with vanishing Cauchy transform}, companion preprint, version~2.1, 2026."),
("c10b", r"gluing data, hidden continua and typical solutions}, companion preprint, 2026.",
 r"gluing data, hidden continua and typical solutions}, companion preprint, version~1.1, 2026."),
("c11", r"The folded comb was suggested by an anonymous reader of an earlier version of \cite{N054}.",
 r"The folded comb was suggested in a review of an earlier version of \cite{N054} within the same project."),
]
if __name__ == "__main__":
    s = open(sys.argv[1]).read()
    for name, old, new in FIX:
        n = s.count(old); print(name, "found", n); assert n == 1, name
        s = s.replace(old, new)
    open(sys.argv[2], "w").write(s)
