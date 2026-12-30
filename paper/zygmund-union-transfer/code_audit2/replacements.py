# Curated by Paata Ivanisvili
# Replacements proposed by paper auditor 2 (old text, new text); every old text must occur exactly once.
F=[]
F.append(('M1a',r"""On the other hand, our theorems with a family $\cM=\cZ_{R'}$ and fixed parameters do not contain the results in (v) and (vi) (Proposition~\ref{prop:notin}).""",
r"""On the other hand, Theorem~\ref{thm:main} with a family $\cM=\cZ_{R'}$ and fixed parameters does not contain the results in (v) and (vi) (Proposition~\ref{prop:notin}). Neither does Theorem~\ref{thm:clusters}: if the numbers $r_v$ in Corollary~\ref{cor:cases}(d) grow by factors of at least $10$, then these unions belong to the first class in (v) \cite[Example~5.2]{Iv4}, but for graphs of large average degree they have no decomposition into clusters as in Theorem~\ref{thm:clusters} with $\cM=\cZ_{R'}$ and fixed $R'$ and $K$ \cite[Theorem~3(a)]{Iv2}."""))
F.append(('M1b',r"""So Theorem~\ref{thm:main} with $\cM=\cZ_{R'}$ and fixed parameters does not contain the results in (v) and (vi) of Section~\ref{ss:known}.""",
r"""So Theorem~\ref{thm:main} with $\cM=\cZ_{R'}$ and fixed parameters does not contain the results in (v) and (vi) of Section~\ref{ss:known}. Theorem~\ref{thm:clusters}, however, applies to these pairs, with $\cM=\cZ_1$ and $K=2$. In the notation of the following proof the clusters are the sets $C_x=\{r_x+s_L:x\in L\}\cup\{r_x+t_H:x\in H\}$, $x\in V$. They lie in translates of the set $\{s_L:L\in\mathbf L\}\cup\{t_H:H\in\mathbf H\}$, which belongs to $\cZ_1$. Let $\lambda=r_x+u$ and $\lambda'=r_y+u'$ be in different clusters, so $x\ne y$. If $u\ne u'$, then $\lambda-\lambda'$ determines $x,y,u,u'$. If $u=u'$, then $\lambda-\lambda'=r_x-r_y$ determines $x$ and $y$, and $u$ is the number of a set in $\mathbf L$ or in $\mathbf H$ that contains $x$ and $y$; there is at most one of each kind. This gives another proof of (b)."""))
F.append(('m1',r"""There are also bounds for all unions of $J$ sets from $\cZ_R$ if $\mu(E)>1-\frac1J$ \cite[Theorem~1]{Iv2}. We know of no other uniform bounds for unions of spectra.""",
r"""There are also bounds that hold only for some of the sets $E$: for all unions of $J$ sets from $\cZ_R$ if $\mu(E)>1-\frac1J$ \cite[Theorem~1]{Iv2}, or if $E$ belongs to a fixed class of sets that are not too rough, for example if $E$ is a union of at most $n$ arcs \cite[Theorem~1.5]{Iv1}, \cite[Theorem~1.2(b)]{Iv3}; and, under conditions on the popular differences of two sets from $\cZ_R$, for $\mu(E)>\frac13$ \cite[Theorem~1.3]{Iv4} and for $\mu(E)\ge m$, where the condition depends on $m$ \cite[Theorem~1.2(a), Corollary~1.5]{Iv5}. We know of no other uniform bounds for unions of spectra."""))
F.append(('m2',r"""Theorem~\ref{thm:transfer}, in which $R(\Lambda^{(j)})=\infty$ is allowed, and Theorem~\ref{thm:clusters}. For example,""",
r"""Theorem~\ref{thm:transfer}, in which $R(\Lambda^{(j)})=\infty$ is allowed, and Theorem~\ref{thm:clusters} in this generality. The method of Theorem~\ref{thm:clusters}, an estimate in every cluster and a Hilbert--Schmidt bound for the pairs from different clusters, is known: Nazarov used it on the real line \cite[\S3.5]{N93}, and for sets of integers it is \cite[Lemma~5.1]{Iv1}, from which the results in (ii) were derived. New are the clusters from an arbitrary uniform family, and that $\Lambda$ need not be a union of boundedly many sets from $\cZ_R$. The functions $H_j$ and the order $j=J,\dots,1$ in the proof of Theorem~\ref{thm:transfer} are those in the proof of \cite[Proposition~5.1]{Iv4}. For example,"""))
F.append(('m3a',r"""The proof of Corollary~\ref{cor:naz} is also new as far as we can tell; it gives no explicit bound.""",
r"""The proof of Corollary~\ref{cor:naz} follows Nazarov's proof: it consists of his count (Lemma~\ref{lem:sparse}) and of his argument with translations, here in a version by compactness (Lemma~\ref{lem:red}). It is short, but it gives no explicit bound. The case $J=1$ of \cite[Theorem~1.1]{Iv4} contains such a proof, too."""))
F.append(('m3b',r"""The proofs are short and include a new proof of the theorem for one set, without an explicit bound.""",
r"""The proofs are short. For one set they give a version of Nazarov's proof by compactness, without an explicit bound."""))
F.append(('m4',r"""with popular differences only between neighbouring blocks \cite[Theorems~1.2, 1.6]{Iv5}.""",
r"""with popular differences only between neighbouring blocks \cite[Theorem~1.2(b),~(c), Corollary~1.7]{Iv5}."""))
F.append(('c1',r"""\item[(i)] $\cZ_R$, by Nazarov's theorem, which gives an explicit bound \cite[Theorem~3.6]{N93}.""",
r"""\item[(i)] $\cZ_R$, by Nazarov's theorem, which gives $C(E,\Lambda)\le\exp\{B\,\mu(E)^{-2-\eps}\}$ for every $\eps>0$, where $B$ depends only on $\eps$ and $R(\Lambda)$ \cite[Theorem~3.6]{N93}."""))
F.append(('c2',r"""for sums of a bounded number of terms of a lacunary sequence it is due to Bonami \cite[Chapter~IV, Theorem~5]{Bon}, without a condition on $R$.""",
r"""for the sums $\pm n_{i_1}\pm\dots\pm n_{i_k}$ of $k$ different terms of a sequence with $n_{i+1}\ge3n_i$ it is due to Bonami \cite[Chapter~IV, Theorem~5]{Bon}, without a condition on $R$."""))
F.append(('c3',r"""If $t_1,\dots,t_N$ are independent and uniformly distributed on $\T$, then so is $t_i-t_j$ for $i\ne j$.""",
r"""If $t_1,\dots,t_N$ are independent and uniformly distributed on $\T$, then $t_i-t_j$ is uniformly distributed for $i\ne j$."""))
if __name__=='__main__':
    s=open('main.tex').read()
    for n,o,w in F:
        c=s.count(o); line=s[:s.find(o)].count('\n')+1 if c else None
        print(n,'occurrences',c,'line',line); assert c==1
        s=s.replace(o,w)
    open('patched.tex','w').write(s)
