Curated by Paata Ivanisvili

# Revisions of "Turán's lemma for measurable sets: clustered frequencies and blocks of a progression"

**Version 1.1**, 30 December 2026, 06:38 PT, 21 pages, `main.tex` md5 531ca24bf17b57d948941063ffac0848. Final after two independent paper audits (both: ACCEPT WITH FIXES, no fatal and no major issue). Base: version 1.0, md5 c70c4af82f50cb76f6729137de147c7a.

**No theorem, proof or constant changed.** The changes are in the abstract, the introduction, Section 10 and the references, and there are four small clarifications in proofs (Sections 4.2, 6.2, 7.3, 8.3). All numbers of statements and equations are the same.

## All changes, literal

**1.** abstract (audit 1, 1; audit 2, 1 (same text)).

Old:
```latex
Up to a factor $e^{o(n)}$ it is true if the frequencies are, with few exceptions, the union of
```
New:
```latex
Up to a factor $e^{o(n)}$ it is true if the frequencies lie in an interval of length $n^{O(1)}/|I|$ and are, with few exceptions, the union of
```

**2.** Section 1.1, first paragraph (audit 1, 5a).

Old:
```latex
It is not known whether $A=4$ is possible for all lists. In this paper we study
```
New:
```latex
Nazarov remarked in 1992 that the sharp constant is ``unknown even for the case of two intervals'' \cite[p.~196]{N1}. This case is settled, see below. For measurable sets it is not known whether $A=4$ is possible for all lists. In this paper we study
```

**3.** Section 1.1, first paragraph (audit 1, 4; audit 2, 4 (text of audit 2, shortened)).

Old:
```latex
By \cite[Theorem~1.4]{L3} one can take $A=21$. For polynomials
```
New:
```latex
By \cite[Theorem~1.4]{L3} one can take $A=21$. (In \cite{Na,L3} the frequencies are different; if $\Lambda$ has repetitions, then every $p\in\HL$ is a uniform limit on $I$ of sums with $n$ different frequencies.) For polynomials
```

**4.** Section 1.1, second paragraph (audit 1, 6; audit 2, 3 (text of audit 2)).

Old:
```latex
\eqref{eq:T4} is true if the gaps of $\Lambda$ that are longer than $2.19/|I|$ have the total length $o(n/|I|)$. So the open lists have many large gaps.
```
New:
```latex
\eqref{eq:T4} is true, uniformly for $|E|\ge\delta_0|I|$, if the gaps of $\Lambda$ that are longer than $2.19/|I|$ have the total length $o(n/|I|)$. So in the open lists the gaps that are longer than $2.19/|I|$ have a total length that is not $o(n/|I|)$; this can also be one very long gap.
```

**5.** Section 1.2, after Theorem 1.2 (audit 1, 7).

Old:
```latex
In particular \eqref{eq:bounded} holds if $\Lambda$ has at most $\kappa_0n$ different elements.
```
New:
```latex
In particular \eqref{eq:bounded} holds if the spread of $\Lambda$ is at most $s_0n/|I|$ and $\Lambda$ has at most $\kappa_0n$ different elements.
```

**6.** Section 1.3, (v) (audit 1, 8).

Old:
```latex
at most $\theta n$ elements lie in one interval of length $Kn/|I|$, where
```
New:
```latex
every interval of length $Kn/|I|$ contains at most $\theta n$ elements, where
```

**7.** Section 1.3 (audit 1, 9).

Old:
```latex
Simple examples with $|I|=1$ and $|E|=\frac12$ are
```
New:
```latex
Simple examples with $|I|=1$, $|E|=\frac12$ and even $n$ are
```

**8.** Section 1.4, Determinants (audit 1, 3; audit 2, 5 (text of audit 2; the sentence on [ALTZ] from audit 1)).

Old:
```latex
New here are the representation \eqref{eq:Wstar} of the determinant by an integral over the unitary group and the bound that follows from it.
```
New:
```latex
As far as we know, the representation \eqref{eq:Wstar} of the determinant by an integral over the unitary group, and the bound that follows from it, are new. For constant $P_j$ formula \eqref{eq:Wstar} is the integral of Harish-Chandra, Itzykson and Zuber \cite{HC,IZ}. In an appendix of \cite{ALTZ} integrals over complex matrices serve another purpose, a proof of the bilinear identity of the KP hierarchy.
```

**9.** Section 1.4, Determinants (audit 1, 10; audit 2, 8 (text of audit 2)).

Old:
```latex
then no element of the space has $k$ zeros on an interval without such zeros.
```
New:
```latex
then no element of the space except $0$ has $k$ zeros on an interval without such zeros.
```

**10.** Section 1.5, last paragraph (audit 2, 6).

Old:
```latex
The sections can be read independently, except that Sections~\ref{s:transition}--\ref{s:anyspread} use Theorem~\ref{thm:W}, Section~\ref{s:blocks} uses Proposition~\ref{prop:complex} and Lemma~\ref{lem:doubling}, and Section~\ref{s:symmetric} uses only \eqref{eq:interval}.
```
New:
```latex
Sections~\ref{s:transition}--\ref{s:anyspread} are based on Proposition~\ref{prop:formula} and build on each other; Section~\ref{s:anyspread} also uses \eqref{eq:Ad} and Proposition~\ref{prop:proportion}. The last two parts can be read independently: Section~\ref{s:blocks} uses only Proposition~\ref{prop:complex}, P\'olya's inequality from Section~\ref{s:good} and Lemma~\ref{lem:doubling}, and Section~\ref{s:symmetric} uses only \eqref{eq:interval} and one result of \cite{L3}.
```

**11.** proof of Lemma 4.2 (audit 1, 11).

Old:
```latex
and \eqref{eq:interval} gives $|q(x)|\le(8|x|)^{\nu-1}$. Let $\im z\ge0$
```
New:
```latex
and \eqref{eq:interval} gives $|q(x)|\le(8|x|)^{\nu-1}$; for $\nu=1$ this is trivial, because then $|q|$ is constant on $\R$. Let $\im z\ge0$
```

**12.** proof of Lemma 6.2 (audit 1, 14).

Old:
```latex
Then $(D-i\gamma)S_\gamma f=f$, and $|S_{\gamma_1}\cdots S_{\gamma_m}f(x)|\le\frac{|x|^m}{m!}\max_{[0,x]}|f|$.
```
New:
```latex
Then $(D-i\gamma)S_\gamma f=f$. For $x\in I$ we have $|S_{\gamma_1}\cdots S_{\gamma_m}f(x)|\le\frac{|x|^m}{m!}\max_{[0,x]}|f|$.
```

**13.** Section 7.3, second display (audit 1, 13).

Old:
```latex
k\log\frac{3eG}\varrho=k\log(6e\,GZ\log Z)\le Ck\Bigl(\log G+\log\frac{2k}{\delta_0}\Bigr)\le
```
New:
```latex
k\log\frac{3eG}\varrho=k\log(6e\,GZ\log Z)\le Ck\log\frac{2kG}{\delta_0}\le
```

**14.** Section 10, The constant (audit 2, 7).

Old:
```latex
In all theorems of this paper $4$ is best possible, because all lists with one element of multiplicity $n$ are admitted, or lists that converge to such a list, and for them the Chebyshev polynomials give the lower bound $4\cdot2^{-1/(n-1)}$ for the constant in \eqref{eq:nazarov}.
```
New:
```latex
In all theorems of this paper $4$ cannot be replaced by a smaller absolute constant, because all lists with one element of multiplicity $n$ are admitted, or lists that converge to such a list. For them the Chebyshev polynomials give the lower bound $4\cdot2^{-1/(n-1)}$ for the constant in \eqref{eq:nazarov}, in the limit $|E|/|I|\to0$. (In Theorems~\ref{thm:bounded} and~\ref{thm:anyspread} this is a statement on all $\delta_0$ together.)
```

**15.** reference [KP] (audit 1, 12).

Old:
```latex
preprint, arXiv:2309.04645v2 (2023).
```
New:
```latex
preprint, arXiv:2309.04645 (2023); we use the numbering of version~2 (2026).
```

**16.** bibliography, new reference [N1] (audit 1, 5b).

Old:
```latex
\bibitem[Na]{Na}
```
New:
```latex
\bibitem[N1]{N1}
F.~L.~Nazarov, \emph{On the theorems of Tur\'an, Amrein--Berthier, and Zygmund}, Zap. Nauchn. Sem. POMI \textbf{201} (1992), 117--123 (Russian); English transl., J. Math. Sci. (N.Y.) \textbf{78} (1996), no.~2, 195--198.

\bibitem[Na]{Na}
```

**17.** reference [Rep] (audit 1, 2; audit 2, 2 (text of audit 2)).

Old:
```latex
report, 2026; the complete proof is in the file \path{targets/turan-measurable-sharp/constructor_A.md} of the repository that contains this paper.
```
New:
```latex
report, 2026, in the folder \path{targets/turan-measurable-sharp} of the repository that contains this paper. The proof in the file \path{constructor_A.md} has a gap in Lemma~7(a), which is closed in Section~3 of \path{audit_hostile_A.md}; another complete proof is in \path{blind_reconstruction_A.md}.
```

**18.** Section 1.2, after Theorem 1.1 (audit 1, O2 (optional; the example is also in constructor_M2.md, Theorem M2)).

Old:
```latex
if $k=o(n)$, $k\log(2+s)=o(n)$ and $k\log(|I|/|E|)=o(n)$. If $|E|/|I|$ is bounded
```
New:
```latex
if $k=o(n)$, $k\log(2+s)=o(n)$ and $k\log(|I|/|E|)=o(n)$. For example, it holds uniformly for $|E|\ge\delta_0|I|$ if the spread is $O(n/|I|)$ and every element of $\Lambda$ has a multiplicity of at least $M_n$, where $M_n\to\infty$. If $|E|/|I|$ is bounded
```

**19.** Section 1.3 (audit 2, optional 1).

Old:
```latex
The large gaps have a total length of at least $cn/|I|$, and the list is not contained in few blocks of one progression.
```
New:
```latex
The large gaps have a total length of at least $cn/|I|$, the list is not contained in few blocks of one progression, and it is not of the kinds (iv) and (v).
```

**20.** Section 8.3, The points $w_l$ (audit 2, optional 3).

Old:
```latex
arcs of equal length; it is at most $\eps$ and at least $0.998\,\eps$.
```
New:
```latex
arcs of equal length; their length is at most $\eps$ and at least $0.998\,\eps$.
```

**Program** `code/constants.py`, last line (audit 1, 15): the test is made for Z = 816, the number in Section 7.2 (before: 1632).
