Curated by Paata Ivanisvili

# Audit 2: exact changes for main.tex

Base: md5 87e212088f2806bc0555cbfaa93e617a. Every OLD text occurs exactly once. The same changes are in `fixes.diff` (`patch -p1` inside the paper folder); together they compile without warnings and without overfull lines (19 pages).

## F1 (MINOR)
Abstract. As it stands the sentence is false: every ellipsoid is a solution.

OLD
```
The two together would be contradictory for a solution that is not a ball.
```
NEW
```
For a solution in isotropic position that is not a ball the two together would be contradictory.
```

## F2 (MINOR)
Section 3, credit (as in the companion paper for n = 3, 4).

OLD
```
We say in this case that \emph{$f-g$ changes sign at most once}.
```
NEW
```
We say in this case that \emph{$f-g$ changes sign at most once}. Bounds of the type (d) in the following lemma are classical, see Hensley \cite{Hen80} and Fradelizi \cite{Fra99}; the bounds in (b) are proved in the same way.
```

## F3 (MINOR)
Section 1.3, credit for the idea to remove the harmonics of degree 2 near the ball by a linear map.

OLD
```
this was used in \cite{ANRY21} for bodies near the ball.
```
NEW
```
this was used in \cite{ANRY21} for bodies near the ball. (That the harmonics of degree $2$ can be removed by a linear map, up to terms of higher order, was used before in \cite[Section~2]{FNRZ11}.)
```

## F2b (MINOR)
Bibliography, new entries for F2 and F3 (alphabetical order).

OLD
```
\bibitem[Gro96]{Gro96}
```
NEW
```
\bibitem[FNRZ11]{FNRZ11} A.~Fish, F.~Nazarov, D.~Ryabogin and A.~Zvavitch, \emph{The unit ball is an attractor of the intersection body operator}, Adv. Math. \textbf{226} (2011), no.~3, 2629--2642, \href{https://doi.org/10.1016/j.aim.2010.07.018}{doi:10.1016/j.aim.2010.07.018}; arXiv:1003.4056.

\bibitem[Fra99]{Fra99} M.~Fradelizi, \emph{Hyperplane sections of convex bodies in isotropic position}, Beitr\"age Algebra Geom. \textbf{40} (1999), no.~1, 163--183.

\bibitem[Gro96]{Gro96}
```

## F2c (MINOR)
Bibliography, new entry for F2.

OLD
```
\bibitem[Iv1]{Iv1}
```
NEW
```
\bibitem[Hen80]{Hen80} D.~Hensley, \emph{Slicing convex bodies---bounds for slice area in terms of the body's covariance}, Proc. Amer. Math. Soc. \textbf{79} (1980), no.~4, 619--625, \href{https://doi.org/10.1090/S0002-9939-1980-0572315-5}{doi:10.1090/S0002-9939-1980-0572315-5}.

\bibitem[Iv1]{Iv1}
```

## F4 (MINOR)
Table 1, rounding: the number in the file is 8.718347691...

OLD
```
$0.374$&$8.7184$&
```
NEW
```
$0.374$&$8.7183$&
```

## F5 (MINOR)
Section 7.1: in Proposition 5.1 the function P must be defined and nonincreasing on (0,infinity).

OLD
```
with $3000$ steps, $P=0$ on $[1,\infty)$.
```
NEW
```
with $3000$ steps, $P=P(\frac{r_0}{s_b})$ on $(0,\frac{r_0}{s_b})$ and $P=0$ on $[1,\infty)$.
```

## F6 (MINOR)
Section 5.1: the step from (A_p+l_p s)lambda^{p/2} to (A_p+l_p s_max)lambda_b^{p/2} needs a positive constant.

OLD
```
which may depend on the cell. By the definition of $\lambda$ and $N$
```
NEW
```
which may depend on the cell. (If $\mathcal C\ne\emptyset$, then $s_{\max}\ge1$, and $A_p+l_ps_{\max}>0$ for $p>2$, because $\Phi/\varphi_n$ takes the value $1$ on $[0,1]$ and $C_p>0$.) By the definition of $\lambda$ and $N$
```

## F7 (MINOR)
Section 7.5: Section 7.3 says that all files for the second proof are named here; the converter is missing.

OLD
```
The program \texttt{second\_n6.cpp} does the same in interval arithmetic, without common code and with other enclosures.
```
NEW
```
The program \texttt{second\_n6.cpp} does the same in interval arithmetic, without common code and with other enclosures; the script \texttt{convert\_second\_n6.py} writes the certificates in its input format.
```
