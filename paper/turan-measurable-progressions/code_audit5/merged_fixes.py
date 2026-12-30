# Curated by Paata Ivanisvili
# Changes of the merge of the two paper audits of version 2.1 (Section 12): (no., place, source, old, new).
# A5 = AUDIT_paper_5.md, A6 = AUDIT_paper_6.md. Every old text occurs exactly once in the draft (main.tex md5 c628ab76a238a2b7eb4cad11c8be0505).
# Usage: python3 merged_fixes.py draft.tex new.tex
M = [
('1', 'Abstract', 'A6-1a, A6-7, A5-1; last sentence: reader of the merge',
 r'''The constant $4$ is also sufficient for translates of a symmetric cluster of frequencies with a period of at most $2\pi/|I|$. The proofs of the inequalities with the constant $4$ are short and elementary.''',
 r'''The constant $4$ is also sufficient for consecutive translates of a symmetric cluster of frequencies if the step $D$ is at most $2\pi/|I|$ and the cluster is shorter than $D$; for this we count real zeros and use a theorem of a companion paper. For progressions without missing terms and for products the proofs of the inequalities with the constant $4$ are short and elementary.'''),
('2', 'Section 1.2, last paragraph', 'A6-1b, A5-2',
 r'''that consist of translates of one symmetric cluster of frequencies by the multiples of $D\le2\pi/|I|$, for example the pairs $Dj,\,Dj+\epsilon$.''',
 r'''that consist of consecutive translates of one symmetric cluster of frequencies. The cluster lies in an open interval of length $D\le2\pi/|I|$, and it is translated by multiples of $D$. An example is given by the pairs $Dj,\,Dj+\epsilon$, $0\le j<N$, with $0<\epsilon<D$.'''),
('3', 'Section 1.2, last paragraph', 'A5-3',
 r'''The proof counts real zeros. For pairs we also count complex zeros''',
 r'''The proof counts real zeros and uses a theorem from \cite{L3}. For pairs we also count complex zeros'''),
('4', 'Section 12, first sentence', 'the same word as in 1 and 2 (merger)',
 r'''In this section we consider translates of one symmetric cluster of frequencies.''',
 r'''In this section we consider consecutive translates of one symmetric cluster of frequencies.'''),
('5', 'Section 12.1, first sentence', 'A5-9',
 r'''be a finite set with $K=-K$. Let''', r'''be a finite non-empty set with $K=-K$. Let'''),
('6', 'Section 12.1, text after Theorem 12.1', 'A6-6, A5-8',
 r'''For $K_i=\{0\}$ the theorem is contained in \cite[Theorem~1.7]{L3}. That theorem says more:''',
 r'''For $K_i=\{0\}$ and $D_i<2\pi/|I|$ the theorem is contained in \cite[Theorem~1.7]{L3}, and also if the elements of $\Lambda$ are different and all gaps are smaller than $\pi/|I|$. That theorem says more:'''),
('7', 'Section 12.1, text after Theorem 12.1', 'A6-O1, A5 Section 8, no. 1 (a quotation, no new proof); reader of the merge',
 r'''Then the inequality of Theorem~\ref{thm:clusters} holds for $\Lambda$. So we have to count real zeros.''',
 r'''Then the inequality of Theorem~\ref{thm:clusters} holds for $\Lambda$, even with the smaller factor $c_n(|I|/|E|)$ that is defined in \cite{L3}. So we have to count real zeros.'''),
('8', 'Section 12.1, text after Proposition 12.2', 'A6-3, A5-4; last sentence: reader of the merge',
 r'''For $K_i=\{0\}$ and $N_i\ge2$ the number $2\pi/D_i$ is best possible. The known general bounds for the length of such intervals depend only on the largest modulus of the frequencies, see Troch \cite{Tr}; for large $N_i$ they are much smaller than $2\pi/D_i$.''',
 r'''For one list with $K=\{0\}$ and $N\ge2$ the number $2\pi/D$ is best possible, as the function $\sin^{N-1}\frac{Dx}2$ shows. We know two general bounds for the length of such intervals. One of them depends only on the largest modulus of the frequencies, see Troch \cite{Tr}; for large $N_i$ it is much smaller than $2\pi/D_i$. The other one is $\pi/h$ if the frequencies are different and all gaps are at most $h$; this is a theorem of Voorhoeve \cite[Corollary~3]{Vo}, and it is true also for complex coefficients. For pairs with $N\ge2$ and $\epsilon\ne\frac D2$ we have $h>\frac D2$, and Proposition~\ref{prop:chebyshev} gives longer intervals. For other clusters $\pi/h$ can be larger than $2\pi/D$, for example for $K=\{-\kappa,0,\kappa\}$ with $\frac D4<\kappa<\frac D2$; then all gaps are smaller than $\frac D2$.'''),
('9', 'Section 12.2, text after Theorem 12.4', 'A6-4, A5-6',
 r'''The bound for general lists is the number $n-1$ plus the quotient of the spread and $D$, so about $\frac32(n-1)$.''',
 r'''For general lists the best bound that we know is due to Voorhoeve \cite[Corollary~2]{Vo}; here it is about $(\frac32-\theta)(n-1)$ with $\theta=\min\{\frac\epsilon D,1-\frac\epsilon D\}$. A part of the theorem is classical. In the open strip $p$ is, up to a factor without zeros, of the form $A(u)+u^\sigma B(u)$ with $u=-e^{iD(x-\alpha)}$, $\sigma\in\{\frac\epsilon D,1-\frac\epsilon D\}$, polynomials $A$, $B$ and the principal branch of the power. If $A$ and $B$ are real, then the bound $n-1$ is known. Its proof uses residues as in Step~2 below; compare \cite[Theorem~2.1]{LL}, where Markov functions take the place of the power. We did not find the case of complex coefficients in the literature.'''),
('10', 'Proof of Theorem 12.4, Step 3(c)', 'A6-8, A5-11',
 r'''The exponent is largest if $\Lambda_h,\Lambda_{h-1},\dots,\Lambda_1$ are consecutive blocks in this order.''',
 r'''The exponent is largest if $\Lambda_h,\Lambda_{h-1},\dots,\Lambda_1$ are consecutive blocks in this order, so that $\Lambda_h$ contains the smallest frequencies.'''),
('11', 'Proof of Proposition 12.5, first sentence', 'A6-9, A5-10',
 r'''We may assume that $D=1$, $\Lambda=\Lambda_n(\epsilon)$, $n\ge2$, and that the numbers''',
 r'''If two of the $y_l$ are equal, then the right side is $0$. So we may assume that $D=1$, $\Lambda=\Lambda_n(\epsilon)$, $n\ge2$, and that the numbers'''),
('12', 'Remark 12.6, first sentence', 'A6-2',
 r'''For pairs and $D|I|>2\pi$ we do not know whether the constant $4$ is sufficient for all sets.''',
 r'''For pairs and $D|I|>2\pi$ we do not know in general whether the constant $4$ is sufficient for all sets. It is sufficient if $n$ and $D|I|$ are larger than an absolute constant. This follows from \cite[Theorem~1.3]{L5}, a theorem on lists without concentration, because an interval of length $\ell$ contains at most $\frac{2\ell}D+2$ elements of the list.'''),
('13', 'Remark 12.6, last sentences', 'A6-5, A5-5',
 r'''For other lists it would be sufficient that the argument of a certain quotient has a modulus of at most $\frac\pi2$. We know this only for lists of small spread,''',
 r'''For other lists the gaps can be closed in the same way, and one obtains \eqref{eq:nazarov} with $A=4$ and an additional factor $n$ on the right side, under two conditions on some open interval $J$ that contains the closure of $I$: no $p\not\equiv0$ in $H_\Lambda$ has $n$ zeros in $J$, and for all points in $J$ the argument of a certain quotient has a modulus of at most $\frac\pi2$. We do not prove this here. We know the second condition only for lists of small spread,'''),
('14', 'References', 'A6-ref-a (for 12)',
 r'''\bibitem[LA]{LA}
''',
 r'''\bibitem[L5]{L5}
Curated by Paata Ivanisvili, \emph{Tur\'an's lemma for measurable sets: dense sets and widely spread frequencies}, companion preprint, version~1.1, 2026.

\bibitem[LA]{LA}
'''),
('15', 'References', 'A6-ref-b, A5-7 (for 9); numbering: reader of the merge',
 r'''\bibitem[Na1]{N1}
''',
 r'''\bibitem[LL]{LL}
G.~L\'opez Lagomasino, \emph{An introduction to multiple orthogonal polynomials and Hermite--Pad\'e approximation}, in: Orthogonal Polynomials: Current Trends and Applications, SEMA SIMAI Springer Ser., vol.~22, Springer, Cham, 2021, pp.~237--271; arXiv:1910.08548. We use the numbering of the arXiv version.

\bibitem[Na1]{N1}
'''),
('16', 'References', 'A6-ref-c (for 8, 9)',
 r'''P.~Tur\'an, \emph{Eine neue Methode in der Analysis und deren Anwendungen}, Akad\'emiai Kiad\'o, Budapest, 1953.
''',
 r'''P.~Tur\'an, \emph{Eine neue Methode in der Analysis und deren Anwendungen}, Akad\'emiai Kiad\'o, Budapest, 1953.

\bibitem[Vo]{Vo}
M.~Voorhoeve, \emph{A generalization of Descartes' rule}, J. London Math. Soc. (2) \textbf{20} (1979), no.~3, 446--456. We use the numbering of the preprint ZW 115/78, Mathematisch Centrum, Amsterdam, 1978.
'''),
]


def apply(s):
    for no, place, src, old, new in M:
        assert s.count(old) == 1, (no, s.count(old))
        s = s.replace(old, new)
    return s


if __name__ == '__main__':
    import sys
    open(sys.argv[2], 'w').write(apply(open(sys.argv[1]).read()))
    print(len(M), 'changes applied')
