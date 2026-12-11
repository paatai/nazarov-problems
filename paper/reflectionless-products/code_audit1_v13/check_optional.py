t = open("/workspace/paper/reflectionless-products/main.tex", encoding="utf-8").read()
strings = [
    r"The configurations $\rho$ and $\rho'$ of Step~2 of the proof above",
    r"Its required fixes concern a clause and the choice of a parameter in the write-up's proof that one side of each atom suffices, which the proof of Proposition~\ref{prop:onesided} given here avoids, and the uniqueness of the representation in the proof of Lemma~\ref{lem:semidiscrete}(c);",
    r"Then $X_\Omega^-(p)=Z_\Omega(p)$, $X_\Omega^+(p)=Z_\Omega(p+)$, $wL(p)=Z_\Omega(p)-X_\Omega(p)$ and $wR(p)=Z_\Omega(p+)-X_\Omega(p)$. In particular,",
    r"and whether it excludes any $k$-reflectionless measure is open (\S\ref{subsec:problems})",
    r"and, for every open interval $I'$ whose distance to $\R\setminus I$ is $d>0$,",
]
for s in strings:
    print(t.count(s), s[:72])
