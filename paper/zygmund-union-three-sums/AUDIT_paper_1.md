Curated by Paata Ivanisvili

# N132, paper `paper/zygmund-union-three-sums`: paper audit 1

**Verdict: ACCEPT WITH FIXES.** Fatal: 0. Major: 0. Minor: 3 (N1–N3). Cosmetic: 3 (C1–C3). Optional: O1–O3; O1 is a real strengthening of Theorem 1.1. All proofs are complete, and all statements are true (Theorem 1.2 with the reading in N1).
Read: `main.tex`, md5 3c9b2269838e621ed5b0c1abb1c8dc8c (452 lines, 10 pages). Started: Wednesday 30 December 2026, 04:07 PT. Finished: 04:19 PT. I have not opened the report of auditor 2.

## 1. Statements
Every step was derived by hand; quotations and numerics follow below.

| Statement | What was derived | Result |
|---|---|---|
| (2.1), Lemma 2.1 | projection matrix Nρ; at most R pairs per difference | VALID |
| Prop. 3.1 | #S_τ (inclusion–exclusion 2−½ > 1); eigenvalues of Z ≥ −1/N; tr Z³ ≥ y³−R/N; the fixed-point-free permutations of 3 letters are the two cyclic ones, also if some p_i coincide; Case 1 ≤ Rτ; Case 2: a_1,a_2,a_3,b_2,b_3 determine the term, ≤ R/N | VALID |
| Theorem 1.1 (4.1) | order η_0(J,m) → τ, L → N; #S ≤ J(J−1)⌈2/τ⌉ ≤ L; norm ≤ ½η_0 | VALID, given Prop. 2.3 |
| Lemma 4.1 | at most 2R pairs for r ≠ 0,k; 4∫_0^{m/4} sin 2πt dt = (4/π) sin²(πm/4) ≥ 2m²/π | VALID |
| second proof for J = 2, (4.2) | τ_N → 0, S_{τ_N} empty | VALID |
| Prop. 5.1 | (a) a_2 = c_2 by the B_3-property; (c) quadruples ≤ 2nS/ℓ and ≥ Σt(t−1)(ℓ−1); S ≤ n+4n²/ℓ²; sum 4+16 = 20 | VALID |
| Theorem 1.2 | all three implications; threshold ½−¼c² | VALID |
| Prop. 6.3 | facts (1)–(4), both steps | VALID |
| Prop. 1.3 | limit group (also if it is trivial), convergence of the squares, conclusion | VALID |
| Lemmas 7.1–7.3, Theorem 1.4 | ‖G_0‖ ≤ 1+3; descent step; Jensen; D ≥ δ_0²κ²/8 | VALID |
| Remark 7.4 | \|u+u'\| ≤ 2cos(π/q) for (j−j')r ≢ 0 | VALID |
| Remarks 6.1, 6.2, 8.1, 8.2 | derived; c(1) < 0.18 recomputed (N3); in 8.1 the share of S_τ is at most ⌈2/τ⌉/M² | VALID |
| the text after Theorems 1.1, 1.2, 1.4 | growth a_{k+1} > 3a_k; lacunary sequences; Z(q,{r}) = 1 for r prime to q; the case n = 0 follows from [Iv4, Theorem 1.1] with J = 2, D = 0 and max(R,T) in place of R | VALID |

## 2. Corrections (necessary / optional, old and new text)
No fatal and no major issue. Every old text occurs exactly once in `main.tex` (checked by a program); with all changes, O1 included, the paper compiles without warnings.

### Necessary (all minor)
**N1. Theorem 1.2 (i), (ii), lines 73, 74.** For every single triple C(E,Λ_1∪Λ_2) is finite (Mikheev). So "is bounded for all …" can be read as a statement that is always true, and then the equivalence with c(R) > 0 would be false. A common bound is meant.
```latex
OLD \item[(i)] $C(E,\Lambda_1\cup\Lambda_2)$ is bounded for all $\Lambda_1,\Lambda_2\in\cZ_R$ and all $E$ with $\mu(E)\ge\frac12$.
NEW \item[(i)] The numbers $C(E,\Lambda_1\cup\Lambda_2)$ have a common bound for all $\Lambda_1,\Lambda_2\in\cZ_R$ and all $E$ with $\mu(E)\ge\frac12$.
OLD \item[(ii)] There is $m_0<\frac12$ such that $C(E,\Lambda_1\cup\Lambda_2)$ is bounded for all $\Lambda_1,\Lambda_2\in\cZ_R$ and all $E$ with $\mu(E)\ge m_0$.
NEW \item[(ii)] There is $m_0<\frac12$ such that the numbers $C(E,\Lambda_1\cup\Lambda_2)$ have a common bound for all $\Lambda_1,\Lambda_2\in\cZ_R$ and all $E$ with $\mu(E)\ge m_0$.
```
**N2. Section 8, first sentence, line 399.** It can be read as if nothing were known for any such pair; but there are bounds for many of them (\cite{L4,L5,L6}, Theorem 1.4).
```latex
OLD The question of Nazarov remains open for two sets from $\cZ_R$ if none of them is a union of a bounded number of $B_3$-sets and the measure of $E$ is at most $\frac12$.
NEW Without further hypotheses the question of Nazarov remains open for two sets from $\cZ_R$ if neither of them is a union of a bounded number of $B_3$-sets and the measure of $E$ is at most $\frac12$.
```
**N3. Remark 6.2 (c(1) < 0.18), line 290.** The paper gives neither coefficients nor a program, so no reader can check the number. I found the same value independently (0.1750). With the coefficients below the claim is a finite computation: midpoint rule with 2^22 nodes for ∫|Re αβ̄|, error at most 5·10^{-5} by the Lipschitz constant 2π·51·Σ|a|Σ|b|; result ‖α−wβ‖ ≤ 0.1754.
```latex
OLD For $\Lambda_1=\{-22,-12,-4,0,2,28\}\in\cZ_1$ and $\Lambda_2=\Lambda_1+1$ a computer search found $\alpha,\beta,w$ with $\|\alpha-w\beta\|<0.18$; this is numerical evidence only.
NEW We have $c(1)<0.18$: let $\Lambda_1=\{-22,-12,-4,0,2,28\}\in\cZ_1$ and $\Lambda_2=\Lambda_1+1$, and let $\alpha$ and $\beta$ be the normalized polynomials with the coefficients proportional to $-35,60,141,440,884,-30$ and to $-25,47,117,879,459,-26$, in this order. Then $\int|\re\alpha\overline\beta|\,d\mu>0.984$, so $\|\alpha-w\beta\|^2=2-2\int|\re\alpha\overline\beta|\,d\mu<0.18^2$ if $w$ is the sign of $\re\alpha\overline\beta$. (The integral was computed numerically, with an explicit bound for the error; the coefficients come from a computer search.)
```

### Cosmetic (necessary for exactness of the credits)
**C1. Section 1.3, line 100.** "this is a theorem of Mikheev" seems to refer to the Λ(4)-property.
```latex
OLD For a single set $E$ the number $C(E,\Lambda)$ is finite for all $\Lambda$ in Theorem~\ref{thm:main}, because a union of finitely many sets from $\cZ_R$ is a $\Lambda(4)$-set; this is a theorem of Mikheev \cite{Mi}. For compact abelian groups see Hare \cite{Ha}.
NEW For a single set $E$ the number $C(E,\Lambda)$ is finite for all $\Lambda$ in Theorem~\ref{thm:main}, by a theorem of Mikheev \cite{Mi} on $\Lambda(p)$-sets, $p>2$; indeed, a union of finitely many sets from $\cZ_R$ is a $\Lambda(4)$-set. For compact abelian groups see Hare \cite{Ha}.
```
**C2. Section 6.2, line 300.** Hare's Theorem B is about uniformizable Λ(2)-sets; that Λ(p)-sets, p > 2, are of this kind is due to Blei, as she says.
```latex
OLD Hare \cite[Theorem~B]{Ha} proved the statement for $\Lambda(p)$-sets, $p>2$, on all compact abelian groups,
NEW Hare \cite[Theorem~B]{Ha} proved the statement for uniformizable $\Lambda(2)$-sets, which include all $\Lambda(p)$-sets with $p>2$, on all compact abelian groups,
```
**C3. Section 1.1, line 49.** Give the place.
```latex
OLD This is known if $\mu(E)>\frac12$ \cite{L2}.
NEW This is known if $\mu(E)>\frac12$ \cite[Theorem~1]{L2}.
```

### Optional
**O1 (a real strengthening, complete proof; it needs a second reader). One of the two spectra may be any set with bounded Sidon constant.** Not on the sheet: item (xiii) needs bounded Sidon constants for *all* sets. Insert at the end of Section 4 (new numbers only 4.2 and 4.3; I compiled it, 11 pages); add `\newtheorem{corollary}[theorem]{Corollary}`, the references \cite{B83} (Bourgain, Bull. Soc. Math. France 111 (1983), no. 4, 421–428) and \cite{Ru} (Rudin, J. Math. Mech. 9 (1960), no. 2, 203–227), and after "left open in \cite[Section~1.8]{L2}." the sentence `More generally, one of the two sets can be any set with a bounded Sidon constant, in the sense of harmonic analysis (Corollary~\ref{cor:sidon}).` The proof in words is in Section 3.3.
```latex
\subsection{Sidon sets}\label{ss:sidon}
The \emph{Sidon constant} of a set $\Lambda\subset\Z$ is the least $S$ with $\sum_\lambda|\hat f(\lambda)|\le S\|f\|_\infty$ for all trigonometric polynomials $f$ with $\spec f\subset\Lambda$; sets with a finite Sidon constant are the Sidon sets of harmonic analysis. Lacunary sequences are examples. The next lemma is due to Bourgain \cite[Propositions~3.1 and~3.2]{B83} for relations with the coefficients $-1,0,1$. We need larger coefficients; the proof is his.

\begin{lemma}\label{lem:sidon}
For all $h\ge2$ and $S\ge1$ there is $K=K(h,S)$ such that every finite set $\Lambda\subset\Z\setminus\{0\}$ with Sidon constant at most $S$ is a union of $K$ $B_h$-sets.
\end{lemma}
\begin{proof}
For finite $A\subset\Z$ and $\ell\in\N$ let $\Sigma_\ell(A)$ be the set of all sums $\sum_{\alpha\in A}\xi_\alpha\alpha$ with $\xi_\alpha\in\Z$ and $\sum_\alpha|\xi_\alpha|\le\ell$.

\emph{Counting.} Let $A\ne\emptyset$, $n=\#A$ and $j\in\N$. We claim that at most $C_\ell S^2n$ elements $v\in\Lambda$ satisfy $jv\in\Sigma_\ell(A)$. Let $N$ be their number and $f$ the sum of the characters $e_{jv}$ over these $v$. Let $U$ be the set of all $x$ with $|e_\alpha(x)-1|\le\frac1{2\ell}$ for all $\alpha\in A$. On $U$ we have $|e_{jv}-1|\le\frac12$, so $|f|\ge\frac N2$. Divide the unit circle into $c_\ell$ arcs that are shorter than $\frac1{2\ell}$. By the pigeonhole principle there is a set $U'$ with $\mu(U')\ge c_\ell^{-n}$ on which every $e_\alpha$, $\alpha\in A$, has its values in one of these arcs. If $x_0\in U'$, then $U'-x_0\subset U$; so $\mu(U)\ge c_\ell^{-n}$. Let $q\in\{n,n+1\}$ be even. The map $x\mapsto jx$ preserves $\mu$. So Rudin's inequality $\|g\|_{L^q}\le Sq^{1/2}\|g\|$, $\spec g\subset\Lambda$ \cite{Ru}, gives $\frac N2c_\ell^{-1}\le\|f\|_{L^q}\le S(2n)^{1/2}N^{1/2}$, that is, $N\le8c_\ell^2S^2n$.

\emph{Decomposition.} Let $\ell=2h-1$, $C=8hc_\ell^2S^2$, $\vartheta=\frac1{4C}$ and $K=\lceil\vartheta^{-\ell}\rceil$. Suppose that the lemma is false for this $K$, and let $\Lambda_0\subset\Lambda$ have the least number of elements among the subsets that are not unions of $K$ $B_h$-sets. Let $v\in\Lambda_0$. Then $\Lambda_0\setminus\{v\}$ is a union of disjoint $B_h$-sets $B_1,\dots,B_K$, some of which may be empty. Since $B_s\cup\{v\}$ is not a $B_h$-set, there are two different families of $h$ elements of this set with the same sum. We cancel common elements and get two nonempty families $P,Q$ without common elements, with the same number $p\le h$ of elements and the same sum. One of them contains $v$; otherwise we could add $h-p$ copies of an element of $P$ to both, and $B_s$ would not be a $B_h$-set. If $v$ occurs $j$ times, then $jv\in\Sigma_\ell(X_s)$ for a set $X_s\subset B_s$ with at most $2p-j\le\ell$ elements, and $1\le j\le h$. Now let $A$ be a random subset of $\Lambda_0$ that contains every element with probability $\vartheta$, independently of the others. The sets $X_1,\dots,X_K$ are disjoint. So the probability that $A$ contains none of them is at most $(1-\vartheta^\ell)^K\le e^{-1}$. Hence the expected number of the $v\in\Lambda_0$ with $jv\in\Sigma_\ell(A)$ for some $j\le h$ is at least $(1-e^{-1})\#\Lambda_0$. By the first part it is at most $C\vartheta\,\#\Lambda_0=\frac14\#\Lambda_0$; note that no $v$ is counted if $A=\emptyset$, since $0\notin\Lambda_0$. This is a contradiction.
\end{proof}

\begin{corollary}\label{cor:sidon}
For all $k,R\in\N$ and $S\ge1$ there is a function $F\colon(0,1]\to[1,\infty)$ with $C(E,\Lambda_1\cup\Lambda_2)\le F(\mu(E))$ for all $E$ of positive measure, all unions $\Lambda_1$ of $k$ sets with Sidon constants at most $S$, and all $\Lambda_2\in\cZ_R$.
\end{corollary}
\begin{proof}
By \cite[Lemma~2.1(a)]{L4} it is enough to consider finite sets. By Lemma~\ref{lem:sidon} with $h=3$ the set $\Lambda_1$ is a union of $k(K+1)$ $B_3$-sets, some of which consist of $0$ only. So the claim follows from Theorem~\ref{thm:main}.
\end{proof}
```
**O2.** Abstract, if O1 is accepted: "one of the two sets can be any lacunary sequence, or any set with a bounded Sidon constant in the sense of harmonic analysis".
**O3.** Section 1.2, after Theorem 1.4: say how n = 0 follows from \cite[Theorem~1.1]{L4}: J = 2, D = 0, max{R,T} in place of R, and exchange of Λ_1, Λ_2 for the other sign.

## 3. Own derivations and tests
**3.1 The decisive step (Prop. 3.1).** Write Z(b_i,b_{i+1}) = Y(b_i,k_i)·conj Y(b_{i+1},k_i), p_i = b_i+k_i, q_i = b_{i+1}+k_i. Σp_i = Σq_i and the B_3-property give {q_i} = {p_i} as multisets; q_i−p_i = b_{i+1}−b_i ≠ 0 excludes fixed points for every permutation π with q_i = p_{π(i)}, also if some of the p_i coincide. π(i) = i+1 gives k_1 = k_2 = k_3 and the bound τR. π(i) = i+2 gives a_2−a_1 = b_2−b_3 ≠ 0, at most R pairs (b_2,b_3), and Σ_{a_3}|Y(b_2,a_3−b_2)||Y(b_3,a_3−b_3)| ≤ 1/N. Since κ_j ≥ −1/N, κ_j³ ≥ −κ_j²/N for the negative eigenvalues, so tr Z³ ≥ y³−R/N. Only here the B_3-property is used.
**3.2 Tests (own programs, evidence only).** (i) Prop. 3.1 in its internal form, 2000 cases with popular differences built in: tr Z³ ≤ 0.06·R(τ+1/N), tr Z² ≤ 0.41·R, y³−R/N ≤ tr Z³ always; Lemma 4.1: s_k ≤ 0.13 of the bound, with E the set where the density is smallest. (ii) Prop. 5.1 for 60 pairs, K = 2,…,7: largest K·Σν²/n² = 0.071 (bound 20); property (a) without exception. (iii) c(1): 0.1750 from 32,000 random starts, N3. (iv) Z(5,{1,2}) = 2, Z(7,{1,2,4}) = 3, Z(4,{2}) = 2, Z(6,{2,4}) = 4. (v) Lemma 7.3: 200 random functions with (A), (B), n = 2: the share of zeros is never above θ. (vi) Remark 7.4: 20,000 cases, no violation.
**3.3 A strengthening (optional item O1): one spectrum may be any set with bounded Sidon constant.** The Sidon constant (harmonic analysis) of Λ ⊂ ℤ is the least S with Σ|c_λ| ≤ S‖Σc_λe_λ‖_∞. *Claim: for h ≥ 2 and S ≥ 1 there is K = K(h,S) such that every finite Λ ⊂ ℤ∖{0} with Sidon constant ≤ S is a union of K B_h-sets.* With h = 3 and Theorem 1.1: if Λ_1 is a union of k sets with Sidon constant ≤ S and Λ_2 ∈ 𝒵_R, then C(E,Λ_1∪Λ_2) ≤ F_{k,S,R}(μ(E)) for all E of positive measure ({0} is a B_3-set; finite sets suffice by [Iv4, Lemma 2.1(a)]). This contains the lacunary sequences.
The proof is that of Bourgain (Bull. SMF 111 (1983), Prop. 3.1, 3.2), who treats relations with coefficients −1, 0, 1; for B_h-sets one needs coefficients up to h.
*Counting.* For a finite nonempty A ⊂ ℤ let Σ_ℓ(A) be the set of all Σ_{α∈A}ξ_αα with ξ_α ∈ ℤ, Σ|ξ_α| ≤ ℓ. For every j ≥ 1 the number N of all v ∈ Λ with jv ∈ Σ_ℓ(A) is at most C_ℓS²#A. Indeed, let f = Σe_{jv} over these v and U = {x: |e_α(x)−1| ≤ 1/(2ℓ) for α ∈ A}. On U |e_{jv}−1| ≤ ½, so |f| ≥ N/2. Cut the circle into k_ℓ arcs shorter than 1/(2ℓ); by the pigeonhole principle and translation μ(U) ≥ k_ℓ^{−n}, n = #A. Let q ∈ {n,n+1} be even, q ≤ 2n. Since x ↦ jx preserves μ, ‖f‖_q = ‖Σe_v‖_q ≤ S(2n)^{1/2}N^{1/2} by Rudin's inequality. So (N/2)k_ℓ^{−1} ≤ S(2n)^{1/2}N^{1/2}, that is N ≤ 8k_ℓ²S²n.
*Decomposition.* Let ℓ = 2h−1, C = 8hk_ℓ²S², ϑ = 1/(4C), K = ⌈ϑ^{−ℓ}⌉. Suppose that Λ_0 ⊂ Λ has the least number of elements among the subsets that are not unions of K B_h-sets. For v ∈ Λ_0 let Λ_0∖{v} = B_1∪…∪B_K with disjoint B_h-sets. B_s∪{v} is no B_h-set. So there are disjoint nonempty multisets P, Q in it with the same number p ≤ h of elements and the same sum. One of them contains v, because otherwise h−p further copies of an element of P would contradict the B_h-property of B_s. If v has the multiplicity j ≤ h, then jv ∈ Σ_ℓ(X_s) with a nonempty X_s ⊂ B_s, #X_s ≤ 2p−j ≤ ℓ. Let A ⊂ Λ_0 be random, every element with probability ϑ, independently. The X_s are disjoint, so with probability at least 1−(1−ϑ^ℓ)^K ≥ 1−e^{−1} some X_s lies in A. Hence the mean number of the v ∈ Λ_0 with jv ∈ Σ_ℓ(A) for some j ≤ h is at least (1−e^{−1})#Λ_0. By the counting step (and since 0 ∉ Λ_0, if A = ∅) it is at most C·E#A = ¼#Λ_0. This is a contradiction. ∎

## 4. Quotations from `zygmund-union-transfer` and credits
| Quotation | Compared with | Result |
|---|---|---|
| [Iv6, Prop. 5.1] | `zygmund-union-transfer`, md5 e9db6c18… | number and hypotheses agree; there η_0 = cm/128 with c = c_{𝒵_{J²}}(m/2), so it depends on J, m only |
| [Iv6, Cor. 1.4(a)] | same | agrees: 𝒦_T without 0 in a member of a uniform family; the family of Theorem 1.1 is uniform by Theorem 1.1 |
| [Iv6, Lemma 2.1] | same | agrees (for m_0 = 0 it needs no hypothesis for sets of large measure) |
| [Iv4, Lemma 2.2, Lemma 2.1(b)] | `zygmund-union-few-scales` | agree; (i) holds with C_1 = 2 for μ(𝕋∖E) ≤ 1/(4J²(1+R)) |
| [Iv4, Theorems 1.1, 8.1(a)] | same | agree (N ≥ M, \|ĝ\| ≤ 1/M, ‖g‖² ≥ 1/32) |
| [Iv5, Theorem 1.2(b)] | `zygmund-union-popular-differences` | agrees: D_0 = 0, ε(K) = 20/K → 0, K ≥ 2, only r < 0 is needed |
| [Iv2], Section 1.8 | `zygmund-union-large-sets` | agrees: "all unions of a lacunary sequence and a Sidon set", where Sidon sets are the sets with R ≤ 1 (Section 1.3 there); μ(E) > ½ is Theorem 1 there (C3) |
| Hare 1988, Theorem B | opened | right; exact class in C2. She also says that the condition on subgroups is empty for connected groups |
| Mikheev 1975 | not opened | as quoted by Hare, p. 367: Λ(p)-sets, p > 2, on the circle |
| Bourgain 1983 | opened (abstract, Prop. 3.1, 3.2) | not cited in the paper; needed only for O1. On the sheet he is cited for item (xiii), correctly |
| Zygmund, Nazarov (§3.4, Theorem 3.6), Bose–Chowla, Stevenhagen–Lenstra, Frenkel | not opened | same wording as in the final companion papers; Nazarov's sentence agrees with the verbatim text on the sheet; DOI data of [BC], [Ha], [SL], [Mi] agree |
I found no earlier statement of Theorems 1.1, 1.2, 1.4 (one web search).

## 5. The sheet N132, items (xxiv) to (xxvii), Theorem D
Theorem D = Theorem 1.1; (xxiv) = Theorem 1.2; (xxv) = Prop. 1.3; (xxvi) = Theorem 1.4; (xxvii) = Lemma 4.1 with Remark 8.1. Hypotheses, constants, the outlines of the proofs and the list of what is open agree with the paper. Corrections (each old text occurs once):
```latex
S1 (as N1) OLD (a) $C(E,\Lambda_1\cup\Lambda_2)$ is bounded for all $\Lambda_1,\Lambda_2\in\mathcal Z_R$ and all $E$ with $\mu(E)\ge\frac12$;
           NEW (a) the numbers $C(E,\Lambda_1\cup\Lambda_2)$ have a common bound for all $\Lambda_1,\Lambda_2\in\mathcal Z_R$ and all $E$ with $\mu(E)\ge\frac12$;
S2 (as N3) OLD and a computer search gave $c(1)<0.18$ (numerical evidence, not a proof) with $\Lambda_1=\{-22,-12,-4,0,2,28\}$, $\Lambda_2=\Lambda_1+1$.
           NEW and $c(1)<0.18$ (numerical integration with a bound for the error; coefficients in the paper), with $\Lambda_1=\{-22,-12,-4,0,2,28\}$, $\Lambda_2=\Lambda_1+1$.
S3 (cosmetic; (xix) gives $\|g\|\ge\frac16$, so "both properties" is right for m at most 1/3 only)
           OLD By (xix) there are pairs from $\mathcal Z_1$ and orthonormal functions with both properties; we do not know
           NEW By (xix) there are pairs from $\mathcal Z_1$ and orthonormal functions with $\max_k|\hat g(k)|\to0$ and $\|g\|\ge\frac16$; we do not know
```
If O1 is accepted: add to Theorem D and to the second item of the list "What is known" that one spectrum may be a union of boundedly many sets with bounded Sidon constant.

## 6. Formal points, programs
First page, pdfauthor, acknowledgment sentence: right. No names of companies or products, no e-mail addresses. Three runs: no warnings, 10 pages, same text as the committed PDF. The paper has no program; N3 replaces the only numerical claim by checkable data (`n132_AUDIT_paper_3s_1_code/c1_bound.py`; the tests of Section 3.2 are in `tests.py` there).

## 7. Not checked
The proofs in the quoted companion papers (final, two audits each); Mikheev, Zygmund, Nazarov, Bose–Chowla, Frenkel, Stevenhagen–Lenstra not opened. The target folder and the audits of the theorem: not read.
