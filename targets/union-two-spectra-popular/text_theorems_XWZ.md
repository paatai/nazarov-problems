Curated by Paata Ivanisvili

# N132 (Zygmund's theorem for the union of two spectra): Theorems X, W and Z. Complete text for the hostile check

Compiled 29 December 2026, 23:04 PT from the notes of the literature readers. **Source:** `catalog/recheck/sweep_2026_12_29_older/notes_I.md` (md5 59dc84e25a1689e26025bc112894cd03), lines 267–301 (Theorem U, which is used in the proof of Theorem Z (a)) and 338–518, and `report.md` (md5 b1b02e59c75fd362f850c2ab907cafeb), Section 1.9, lines 217–231. Every passage with a tag "[file, lines a–b]" is an unchanged copy; only the order was changed. Sentences without a tag are by the compiler. The corrections of the readers are already entered in the text of the notes (marks [V1]–[V4]); further additions of the readers stand behind the proofs.

**Credits given in the notes** (29 December 2026): Theorem U and Theorem Z: searcher A; Theorems X and W: searcher B. Tools from this project: Lemma P, (F1)–(F4) and Lemma J from `targets/union-two-spectra-3/constructor_A.md` ("T3", md5 bb04d89b0716c67e99ab6e51ac805822); the expansion argument from `paper/zygmund-union-large-sets` ("P2") and `paper/zygmund-union` ("P1"); it goes back to A. Zygmund and F. Nazarov.

**Contents.** 1 Definitions and statements. 2 Quoted tools with proofs (T3, P1, P2). 3 Theorem U with proof (needed for Z (a)). 4 Proof of Theorem X. 5 Proof of Theorem W. 6 Proof of Theorem Z. 7 Additions and remarks of the readers. 8 Example: Theorem W is not contained in Theorem Z. 9 What is left; state of the results.

## 1. Definitions and statements

*[problems/N132-*/problem.tex, lines 47–52]*

```tex
\noindent --- \cite[\S3.4, after Corollary~3.7]{N93}. Here, for $\Lambda=\{m_k\}\subset\Z$, condition (3.1) is
$\sup_{r\ne0}\operatorname{card}\{(k',k''):m_{k'}-m_{k''}=r\}=:R(\Lambda)<+\infty$, and $C(E,\Lambda)$ is the best constant in
\[
\|f\|_{L^2(\mathbb T)}^2\le C(E,\Lambda)\int_E|f|^2\,d\mu\qquad(f\in L^2(\mathbb T),\ \operatorname{spec}f\subset\Lambda)\tag{3.2}
\]
($\mu$ is normalized Lebesgue measure on $\mathbb T$ and $\operatorname{spec}f=\{k:\hat f(k)\ne0\}$).
```

### Theorem X

*[notes_I.md, line 344]*

"T3" is the project's target `targets/union-two-spectra-3/constructor_A.md` (version of 18:27 PT). Its Proposition B shows that the statement (S) of the first block on N132 is false in ℤ. T3 has: all E if the popular differences lie on one side of 0 (Theorem 1). Searcher A has: all E if the popular pairs form a sparse graph (Theorem U). The following contains both, and more.

*[notes_I.md, line 346]*

Notation: 𝕋 = ℝ/ℤ, μ, e_k(x) = e^{2πikx}, R(Λ) as in the sheet, ‖·‖ the norm of L²(𝕋), C(E,Λ) the best constant in ‖f‖² ≤ C∫_E|f|²dμ for spec f ⊂ Λ.

*[notes_I.md, lines 348–359]*

**Definition.** Let C, D ⊂ ℤ be disjoint, σ ∈ {+,−}. The pair (C,D) is *thin on the side σ* with constants K, Q if there is 𝒫 ⊂ C×D such that
 (T1) #(𝒫∩(C′×D′)) ≤ Q(#C′+#D′) for all finite C′ ⊂ C, D′ ⊂ D;
 (T2) every r ∈ ℤ with σr > 0 has at most K representations r = c−d with (c,d) ∈ (C×D)∖𝒫.
**Nothing is assumed about the differences c−d with the other sign.**

> **Theorem X.** Let A, B ⊂ ℤ be disjoint, R(A), R(B) ≤ R. Let A∪B = C_1∪…∪C_J be a partition such that every C_j lies in A or in B, and let D_j be the union of those C_i, i > j, that lie in the other one of the two sets. Suppose that for every j the pair (C_j,D_j) is thin on some side σ_j (which may depend on j) with constants K, Q. Then C(E,A∪B) ≤ F(μ(E)) for every measurable E with μ(E) > 0, where F depends only on R, K, Q, J.

**Corollaries.**
1. (J = 2, C_1 = A, C_2 = B, D_2 = ∅.) *It is enough that the pairs with a−b < 0 and popular a−b form a sparse graph in the sense of Theorem U*; the differences a−b > 0 are arbitrary. For 𝒫 on both sides this is Theorem U, for 𝒫 = ∅ it is Theorem 1(a) of T3. (Q exceptional integers k < 0 are allowed too: every a lies in at most Q pairs with such a difference.)
2. If A = A_1∪…∪A_J and every pair (A_i,B) is thin on one side, *the side depending on i*, the theorem holds (C_i = A_i, C_{J+1} = B).
3. *Clusters with bounded interleaving.* Let A∪B = ∪_yΛ_y (any number of clusters) such that every r has at most K representations r = a−b with a, b in different clusters, and such that every Λ_y consists of at most J consecutive blocks, alternately in A and in B. Then C(E,A∪B) ≤ F(R,K,J,μ(E)). **Inside the clusters the multiplicities are arbitrary, on both sides of 0.** For J = 2: A_y < B_y for some y and B_y < A_y for the others.
4. *Popular differences comparable with the cluster.* Let A∪B = ∪_yΛ_y and 0 < c < 1, and suppose that every r has at most K representations r = a−b other than those with a, b ∈ Λ_y (for one y) and |a−b| ≥ c·diam Λ_y. Then C(E,A∪B) ≤ F(R,K,c,μ(E)).

### Theorem W

*[notes_I.md, lines 403–406]*

> **Theorem W.** Let A, B ⊂ ℤ be disjoint, R(A), R(B) ≤ R. Suppose there are a set 𝒬 ⊂ A×B and functions p: A → ℤ, q: B → ℤ (not assumed bounded) such that
> (W1) every r ∈ ℤ has at most K representations r = a−b with (a,b) ∈ (A×B)∖𝒬;
> (W2) for (a,b) ∈ 𝒬: p(a)−q(b) = 1 if a > b, and p(a)−q(b) = 0 if a < b.
> Then C(E,A∪B) ≤ F(R,K,μ(E)) for every measurable E with μ(E) > 0.

*[notes_I.md, line 408]*

(W2) says that in the bipartite graph 𝒬 the function "a > b" is a difference of potentials, i.e. that in every cycle a_1,b_1,a_2,b_2,…,a_s,b_s of 𝒬 there are as many i with a_i > b_i as with a_{i+1} > b_i. It holds for every graph without cycles.

*[notes_I.md, line 410]*

**Corollary (chains).** *Let A∪B = ∪_yΛ_y (any number of clusters), let every Λ_y consist of consecutive blocks, alternately in A and in B, of any number and any lengths, and suppose that every r has at most K representations r = a−b other than those with a, b in **neighbouring** blocks of one Λ_y. Then C(E,A∪B) ≤ F(R,K,μ(E)).* Inside neighbouring blocks the multiplicities are arbitrary; every block in the middle may have popular partners on both sides, and the number of blocks does not enter. (Corollary 3 of Theorem X: boundedly many blocks, but all pairs of blocks may interact.) Proof: number the blocks of Λ_y upwards. If the i-th block lies in B, let q = q_i on it and p = q_i+1 on the next one (in A: there a > b); let q on the block after that be equal to this p (there a < b). ∎

### Theorem Z

*[notes_I.md, line 441]*

Notation: ν_r(C′,D′) = #{(c,d) ∈ C′×D′: c−d = r}; R(·), C(E,·), μ as before; ‖·‖ is the norm of L²(𝕋); T3 = `targets/union-two-spectra-3/constructor_A.md` (Lemma P, Lemma J), "B" = searcher B, block before.

*[notes_I.md, lines 443–450]*

**Energy condition.** Let C, D ⊂ ℤ be disjoint, 𝓡 ⊂ ℤ a set of labels, K ≥ 2 an integer, ε ≥ 0. (C,D) satisfies **E(𝓡,K,ε)** if
 Σ_{r∈𝓡, K ≤ ν_r(C′,D′) ≤ n/K} ν_r(C′,D′)² ≤ εn² for all finite C′ ⊂ C, D′ ⊂ D, n := max(#C′,#D′).
(The sum is empty for n < K². If R(C), R(D) ≤ R, then Σ_rν_r² ≤ #C′#D′+R·min(#C′,#D′)² ≤ (R+1)n·min(#C′,#D′) always. So the condition excludes pieces in which a positive proportion of the maximal order n² comes from labels of multiplicity between K and n/K, K → ∞: *grids*. The two sets of a grid have comparable sizes. E for K follows from E for the next smaller power of 2, with the same ε.)

> **Theorem Z.** Let A, B ⊂ ℤ be disjoint, R(A), R(B) ≤ R.
> (a) *Both sides, one K.* For 0 < m < 1 there are ε_0 = ε_0(R,m) > 0 and numbers F(R,m,K) < ∞ such that: if (A,B) satisfies E(ℤ,K,ε_0) for one K, then C(E,A∪B) ≤ F(R,m,K) for all E with μ(E) ≥ m.
> (b) *One side.* Let ε(K) → 0 for K → ∞ and D_0 ∈ ℕ∪{0}. Suppose that for every K there is a union 𝓘_K of at most D_0 dyadic intervals [2^s,2^{s+1}) such that (A,B) satisfies E(𝓡_K,K,ε(K)), 𝓡_K = {r < 0: |r| ∉ 𝓘_K}. Then C(E,A∪B) ≤ F(μ(E)) for all E of positive measure, F depending only on R, D_0, ε(·). The same with r > 0. *Nothing is assumed about the labels on the other side of 0.*
> (c) *Pieces.* Let A∪B = C_1∪…∪C_J be a partition, every C_j in A or in B, D_j the union of the C_i, i > j, in the other one of the two sets. If every (C_j,D_j) satisfies the hypothesis of (b) on one side σ_j of 0 (it may depend on j), then C(E,A∪B) ≤ F(μ(E)), F depending on R, D_0, ε(·), J.

The same three theorems as they are stated in the report:

*[report.md, lines 217–223]*

**N132, results of the evening of 29 December: what remains are grids (own results of searchers A and B; complete proofs in `notes_I.md`, blocks N132 and N233).** Let A, B ⊂ ℤ be disjoint, R(A), R(B) ≤ R, and let ν_r(A′,B′) be the number of representations r = a−b with a ∈ A′, b ∈ B′. In Theorem Z (a) the conclusion is C(E,A∪B) ≤ F for all E with μ(E) ≥ m; in all other theorems it is C(E,A∪B) ≤ F(μ(E)) (in Theorem V: C(E,Λ)) for **all** sets E of positive measure. F depends only on the constants, in Z (b), (c) also on the function ε(·), in the hypothesis.

**Theorem Z** (searcher A). *(a) There is ε₀(R,m) > 0 such that the estimate holds for μ(E) ≥ m if for one integer K ≥ 2 and all finite A′ ⊂ A, B′ ⊂ B, n = max(#A′,#B′),*
 Σ_{K ≤ ν_r ≤ n/K}ν_r(A′,B′)² ≤ ε₀n².
*(b) If this holds for every K with some ε(K) → 0 in place of ε₀, but only for the r < 0 (or only for the r > 0), and even only for |r| outside of D₀ dyadic intervals [2^s,2^{s+1}) that may depend on K, then the estimate holds for all E. Nothing is assumed about the r on the other side of 0. (c) The same for a partition of A∪B into J pieces, each of them in A or in B: the condition of (b) is required for each piece and the union of the later pieces in the other set, on a side that may depend on the piece.*
The sum over all r is never larger than (R+1)n². So a counterexample to N132 must contain, at unboundedly many dyadic scales and on both sides of 0, pieces A′, B′ in which a positive proportion of the differences of A′ are also differences of B′ and come from r of intermediate multiplicity ("grids"); the proportion may depend on the number of scales. Grids exist in ℤ (Proposition B of the project's target `targets/union-two-spectra-3`, verified at 20:15 PT; draft `paper/zygmund-union-few-scales`), and by the same proposition one purely arithmetic statement from which a positive answer would follow (small coefficients of g imply small ‖g‖) is false. This closes one method; it is no evidence for a negative answer.
*Special cases, found earlier in the evening (I checked the inclusions):* **Theorem U** (searcher A): the pairs with popular differences form a sparse graph, that is, outside of a set 𝒫 ⊂ A×B with #(𝒫∩(A′×B′)) ≤ Q(#A′+#B′) for all finite A′ ⊂ A, B′ ⊂ B every r has at most K representations. (Item (iii) of the sheet is Q = 1 with a condition on b alone; the pairs of item (x) have Q = 2.) **Theorem X** (searcher B): the same, required for the r < 0 only; and clusters of at most J blocks, alternately in A and in B, with arbitrary multiplicities inside the clusters. Also Theorem 1 of the project's target for two sets, and Theorem V below for A∪B if R(A), R(B) ≤ R.

*[report.md, line 225]*

**Theorem W** (searcher B). *Let A∪B consist of clusters, each of them a sequence of blocks, alternately in A and in B, of any number and any lengths, such that every r has at most K representations r = a−b by pairs (a,b) that do not lie in neighbouring blocks of one cluster. Then the estimate holds.* (More generally: if on the graph of the popular pairs the function "1 if a > b, 0 if a < b" has the form p(a)−q(b).) Theorem Z does not contain it: there are sets with R(A), R(B) ≤ 6 made of chains of blocks of all lengths, every inner block in grids with both neighbours; Theorem W applies to them with K = 4, but no part of Theorem Z does (part (a) with the ε₀ of its proof). (Example of the hostile reader of Theorem Z, from three surfaces in 𝔽_p⁴; derived again by searcher A, 20:26 PT; text in `notes_I.md`.)

## 2. Quoted tools

**From P1** (statements): Lemma 2.1 (a), (b); Lemma 2.2 (b); Lemma 2.3.

*[paper/zygmund-union/main.tex, lines 172–180]*

```tex
\begin{lemma}\label{lem:elem}
Let $\Lambda\subset\Z$ and $\mu(E)>0$.
\begin{enumerate}
\item[(a)] $C(E,\Lambda)$ is nonincreasing in $E$ and nondecreasing in $\Lambda$, and $R(\Lambda)$ is nondecreasing in $\Lambda$. For $m\in(0,1]$, $\sup\{C(E,\Lambda):\mu(E)\ge m\}=\sup\{C(E,\Lambda):\mu(E)=m\}$.
\item[(b)] $C(E,\Lambda)=\sup\{C(E,\Lambda'):\Lambda'\subset\Lambda\text{ finite}\}$.
\item[(c)] Let $D\in\N$, $c\in\Z$, $\Lambda'\subset\Z$, let $F\subset\T$ and $E=\{x\in\T:Dx\in F\}$. Then $\mu(E)=\mu(F)$, $C(E,D\Lambda'+c)=C(F,\Lambda')$ and $R(D\Lambda'+c)=R(\Lambda')$.
\item[(d)] If $\Lambda_1,\Lambda_2\in\cZ_R$, then $\Lambda_1\cup\Lambda_2=\Lambda_1\cup(\Lambda_2\setminus\Lambda_1)$, and $\Lambda_2\setminus\Lambda_1\in\cZ_R$ is disjoint from $\Lambda_1$.
\end{enumerate}
\end{lemma}
```

*[paper/zygmund-union/main.tex, lines 191–197]*

```tex
\begin{lemma}\label{lem:L4}
\textup{(a)} If $\Gamma\in\cZ_R$ and $g\in L^2_\Gamma$, then $\|g\|_4^4\le(1+R)\|g\|^4$.

\textup{(b)} If $\Lambda\subset\Gamma_1\cup\dots\cup\Gamma_J$ with $\Gamma_j\in\cZ_R$ and $f\in L^2_\Lambda$, then $\|f\|_4^2\le J(1+R)^{1/2}\|f\|^2$. Consequently, $|\int_\T u|f|^2\,d\mu|\le J(1+R)^{1/2}\|u\|\,\|f\|^2$ for $u\in L^2(\T)$, and $C(E,\Lambda)\le2$ if $\mu(\T\setminus E)\le1/(4J^2(1+R))$.

In particular, $\|f\|_4\le\sqrt2(1+R)^{1/4}\|f\|$ for $\Lambda\in\cU_R$ and $f\in L^2_\Lambda$, and $C(E,\Lambda)\le2$ whenever $\Lambda\in\cU_R$ and $\mu(E)\ge\mu_R:=1-1/(16(1+R))$.
\end{lemma}
```

*[paper/zygmund-union/main.tex, lines 204–211]*

```tex
\begin{lemma}\label{lem:bathtub}
Let $\mu(E)=m\in(0,1)$ and $\beta(m)=m-\sin(\pi m)/\pi$.
\begin{enumerate}
\item[(a)] $s(E)\le\min\{m,1-m\}$ and $s(E)\le\sin(\pi m)/\pi$.
\item[(b)] $\beta$ is increasing on $[0,1]$, and $\beta(m)\ge\pi^2m^3/12$.
\item[(c)] For $r\ne0$ and $a,b\in\C$, $\int_E|a+be_r|^2\,d\mu\ge(m-s(E))(|a|^2+|b|^2)\ge\beta(m)(|a|^2+|b|^2)$.
\end{enumerate}
\end{lemma}
```

**From P2, Section 2:** the parameters, Lemma 2.1 and Section 2.2 (Steps 1–3), to which Lemma P refers.

*[paper/zygmund-union-large-sets/main.tex, lines 204–208]*

```tex
In this section $J,R\in\N$, $1-\frac1J<m<1$, and $\Lambda\subset\Gamma_1\cup\dots\cup\Gamma_J$ with $R(\Gamma_j)\le R$. For $\mu(E)=1$ we have $C(E,\Lambda)=1$, so there is nothing to prove for $m=1$. We put
\begin{equation}\label{eq:param}
s=m-1+\tfrac1J\in(0,\tfrac1J),\qquad m'=m-\tfrac s2,\qquad c_0=\tfrac{Js}4,\qquad N=\Bigl\lfloor\frac{4JR}{s^2}\Bigr\rfloor,\qquad\kappa=\frac1{16J^2R}.
\end{equation}
Since $s<\frac1J$, we have $N\ge4J^3R$.
```

*[paper/zygmund-union-large-sets/main.tex, lines 220–224]*

```tex
\begin{lemma}\label{lem:two}
\textup{(a)} If $\mu(E)\ge1-\kappa$, then $\int_E|f|^2d\mu\ge\frac12\|f\|^2$ for all $f\in L^2_\Lambda$.

\textup{(b)} If $\mu(E')\ge m'$, then there is a subspace $W\subset L^2_\Lambda$ with $\dim W\le N$ such that $\int_{E'}|f|^2d\mu\ge c_0\|f-P_Wf\|^2$ for all $f\in L^2_\Lambda$, where $P_W$ is the orthogonal projection onto $W$.
\end{lemma}
```

*[paper/zygmund-union-large-sets/main.tex, lines 236–256]*

```tex
Let $c=\frac s{8N}$. For $t\in\T$ let $E-t=\{x:x+t\in E\}$. We note that $Nc<m-m'$, and that $c\le m'\kappa$, because $N\ge4J^3R$ and $m'\ge\frac s2$.

\emph{Step 1: choice of shifts.} Let $m\le\mu(E)\le1-\kappa$. There are $t_0=0$ and $t_1,\dots,t_N\in\T$ such that the sets $E_k=\bigcap_{i=0}^{k-1}(E-t_i)$ satisfy
\begin{equation}\label{eq:shifts}
\mu(E_k\setminus(E-t_k))=c\quad(1\le k\le N),\qquad\mu(E_k)=\mu(E)-(k-1)c\ge m'\quad(1\le k\le N+1).
\end{equation}
Indeed, if $t_0,\dots,t_{k-1}$ have been found, let $g(t)=\mu(E_k\setminus(E-t))$. This is a continuous function on $\T$ with $g(0)=0$, and by Fubini's theorem $\int_\T g\,d\mu=\mu(E_k)(1-\mu(E))\ge m'\kappa\ge c$. By the intermediate value theorem $g(t_k)=c$ for some $t_k$, and then $\mu(E_{k+1})=\mu(E_k)-c$.

\emph{Step 2: enlargement of $E$.} We show that there is a number $C_1\ge1$, which depends only on $N$ and $c_0$, such that the following holds. Let $m\le\mu(E)\le1-\kappa$, $f\in L^2_\Lambda$, $\|f\|=1$ and $\int_E|f|^2\le\theta$, where $0<\theta\le1$. Then there is a set $\widetilde E\supset E$ with
\begin{equation}\label{eq:enlarge}
\mu(\widetilde E)=\mu(E)+c,\qquad\int_{\widetilde E}|f|^2d\mu\le C_1\theta^{1/(N+1)} .
\end{equation}
Take the shifts of Step~1 and let $f_i(x)=f(x+t_i)$, $0\le i\le N$. Then $f_i\in L^2_\Lambda$, $\|f_i\|=1$ and $\int_{E-t_i}|f_i|^2\le\theta$. For $1\le k\le N$ the set $\widetilde E=E\cup(E_k+t_k)$ has measure $\mu(E)+c$ by \eqref{eq:shifts}, and $\int_{E_k+t_k}|f|^2=\int_{E_k}|f_k|^2$. So we have to find $k\ge1$ such that $f_k$ is small on $E_k$. Let $\rho=\theta^{1/(2(N+1))}$. Below, $C$ stands for numbers that depend only on $N$ and $c_0$. We may assume that $\rho$ is smaller than such a number, since otherwise $\int_{\widetilde E}|f|^2\le1\le C_1\rho^2=C_1\theta^{1/(N+1)}$ for every $k$.

The set $E_{N+1}$ is contained in $E-t_i$ for $0\le i\le N$, and $\mu(E_{N+1})\ge m'$. So by Lemma~\ref{lem:two}(b) with $E'=E_{N+1}$ we have $\|f_i-P_Wf_i\|\le(\theta/c_0)^{1/2}$ for all $i$, with one space $W$ of dimension at most $N$. The $N+1$ vectors $P_Wf_i$ are linearly dependent. Hence there is $a\in\C^{N+1}$ with $\sum_i|a_i|^2=1$ and $\|\sum_ia_if_i\|\le C\theta^{1/2}=C\rho^{N+1}$. Let $k$ be the largest index with $|a_k|\ge(N+1)^{-1/2}\rho^k$. It exists, because $\sum_i|a_i|^2=1$ and $\rho<1$. For $i>k$ we have $|a_i|\le\rho^{i-k}|a_k|$. With $b_i=a_i/a_k$ we obtain
\[
f_k=-\sum_{i<k}b_if_i+h,\qquad|b_i|\le C\rho^{-N},\qquad\|h\|\le C\rho .
\]
Here $h$ consists of the terms with $i>k$, whose norm is at most $\sum_{i>k}\rho^{i-k}$, and of $a_k^{-1}\sum_ia_if_i$, whose norm is at most $C\rho^{N+1-k}$. If $k=0$, then $1=\|f_0\|\le C\rho$, which is impossible for small $\rho$. So $k\ge1$. For $i<k$ we have $E_k\subset E-t_i$, so the norm of $f_i$ in $L^2(E_k)$ is at most $\theta^{1/2}=\rho^{N+1}$. Hence the norm of $f_k$ in $L^2(E_k)$ is at most $C\rho^{-N}\rho^{N+1}+C\rho\le C\rho$, and $\int_{\widetilde E}|f|^2\le\theta+C\rho^2\le C_1\theta^{1/(N+1)}$.

\emph{Step 3: conclusion.} Let $\mu(E)\ge m$, $f\in L^2_\Lambda$, $\|f\|=1$ and $\int_E|f|^2\le\theta$ with $0<\theta\le1$. We apply Step~2 to $E$, then to $\widetilde E$, and so on, as long as the measure of the set is at most $1-\kappa$. After at most $\lceil1/c\rceil$ applications we have a set of measure larger than $1-\kappa$ on which the integral of $|f|^2$ is at most $\Psi(\theta)$, where $\Psi$ is the $\lceil1/c\rceil$-fold iterate of the non-decreasing map $\theta\mapsto\min\{1,C_1\theta^{1/(N+1)}\}$ of $(0,1]$ into itself, whose values are at least $\theta$. By Lemma~\ref{lem:two}(a), $\Psi(\theta)\ge\frac12$. Now $\Psi$ depends only on $J$, $R$ and $m$, and $\Psi(\theta)\to0$ as $\theta\to0$. So $\theta\ge\theta_*$ for some $\theta_*=\theta_*(J,R,m)>0$, and therefore $\int_E|f|^2\ge\theta_*$ and $C(E,\Lambda)\le1/\theta_*$.\qed
```

**From T3, Section 3:** Lemma P, bad families and (F1)–(F4), Lemma J, with proofs. (T3 writes "P2, Section 2.2" for the passage copied above.)

*[targets/union-two-spectra-3/constructor_A.md, line 94]*

(Section 2.2, the self-contained proof of its Theorem 1.1, Steps 1–3), P3 = `paper/sidon-spectra-uniform` (only for comparison). The papers passed two independent audits. For finite Λ, T_E is the operator f ↦ P_Λ(χ_Ef) on L²_Λ, so ⟨T_Ef,f⟩ = ∫_E|f|²dμ.

*[targets/union-two-spectra-3/constructor_A.md, lines 97–103]*

**Lemma P (few bad directions ⟹ bound).** Let J, R, N∈ℕ, 0 < m' < m < 1 and 0 < c_0 ≤ 1. There is F_0 = F_0(J,R,N,m,m',c_0) < ∞ with the following property. Let Λ ⊂ ℤ be finite and contained in
a union of J sets with R ≤ R, and suppose that T_{E'} has at most N eigenvalues < c_0 (with multiplicity) for every E' with μ(E') = m'. Then C(E,Λ) ≤ F_0 for all E with μ(E) ≥ m.
*Proof.* If μ(E') ≥ m', choose E'' ⊂ E' with μ(E'') = m'; then T_{E'} ≥ T_{E''}, so by the min-max principle T_{E'} has at most N eigenvalues < c_0. Let W be its spectral subspace for
[0,c_0). Then dim W ≤ N and, since T_{E'} commutes with P_W, ∫_{E'}|f|²dμ = ⟨T_{E'}f,f⟩ ≥ c_0‖f−P_Wf‖² for f∈L²_Λ. By P1, Lemma 2.2(b), C(E,Λ) ≤ 2 if μ(E) ≥ 1−κ, κ = 1/(4J²(1+R)).
These are exactly the two facts about Λ used in Steps 1–3 of P2, Section 2.2 (there with special values of m', N, c_0, κ). Take c = min{(m−m')/(2N), m'κ} in Step 1; then
Nc < m−m' and c ≤ m'κ, as needed there, and Steps 2 and 3 apply without change. They give C(E,Λ) ≤ 1/θ_* with θ_* > 0 depending only on N, c_0, c and κ. ∎
*Infinite spectra.* The hypotheses of Theorems 1 and 2 pass to subsets. So by P1, Lemma 2.1(b) it is enough to prove these theorems for finite sets.

*[targets/union-two-spectra-3/constructor_A.md, lines 105–114]*

**Bad families.** Let Λ_1, Λ_2 ⊂ ℤ be finite and disjoint, R(Λ_1), R(Λ_2) ≤ R, Λ = Λ_1∪Λ_2, and let γ_1,…,γ_N∈L²_Λ be orthonormal. Put ρ(a,b) = N^{-1}Σ_iγ̂_i(a)·conj γ̂_i(b) (a,b∈Λ),
F_j = N^{-1}Σ_i|P_{Λ_j}γ_i|², F = N^{-1}Σ_i|γ_i|², g = N^{-1}Σ_iP_{Λ_1}γ_i·conj(P_{Λ_2}γ_i), X = F_1+F_2−1. The matrix (ρ(a,b)) is N^{-1} times a projection of rank N, so
Σ_{a,b}|ρ(a,b)|² = 1/N. We have F = 1+X+2Re g ≥ 0 and:
(F1) p_1+p_2 = 1 for p_j = ∫F_j dμ, and ‖F_j−p_j‖ ≤ (R/N)^{1/2}, so ‖X‖ ≤ 2(R/N)^{1/2};
(F2) |g| ≤ ½(1+X) and |g+½|² ≤ ½F+¼X² at every point;
(F3) if N^{-1}Σ_i∫_E|γ_i|²dμ ≤ ε, then ∫_E|g+½|²dμ ≤ ½ε+R/N;
(F4) for s ≥ 1, ∫g^s dμ = Σρ(a_1,b_1)⋯ρ(a_s,b_s), summed over all a_i∈Λ_1, b_i∈Λ_2 with a_1+…+a_s = b_1+…+b_s. In particular ∫g dμ = 0.
*Proof.* (F1) F̂_j(r) = Σ_{a,a'∈Λ_j,a−a'=r}ρ(a,a') has at most R terms if r ≠ 0, so ‖F_j−p_j‖² ≤ RΣ_{a≠a'}|ρ(a,a')|² ≤ R/N. (F2) By Cauchy–Schwarz |g| ≤ (F_1F_2)^{1/2} ≤ ½(F_1+F_2)
= ½(1+X). Hence |g+½|² = |g|²+Re g+¼ ≤ ¼(1+X)²+½(F−1−X)+¼ = ½F+¼X². (F3) ∫_EF dμ ≤ ε and ∫X²dμ ≤ 4R/N. (F4) g = Σ_{a∈Λ_1,b∈Λ_2}ρ(a,b)e_{a−b}, and
a_1−b_1+…+a_s−b_s = 0 means a_1+…+a_s = b_1+…+b_s; for s = 1 there is no such pair, since Λ_1∩Λ_2 = ∅. ∎

*[targets/union-two-spectra-3/constructor_A.md, lines 117–138]*

We call the intervals (−2^{s+1},−2^s], s = 0,1,2,…, the negative dyadic intervals, and write e(ζ) = e^{2πiζ} for ζ∈ℂ.
**Lemma J.** Let 0 < m' < 1, B ≥ 1 and D∈ℕ∪{0}. For n∈ℕ let H_n be a trigonometric polynomial with ‖H_n‖ ≤ B whose negative frequencies lie in at most D negative dyadic intervals (which may depend
on n), and let E_n ⊂ 𝕋 with μ(E_n) ≥ m'. If ∫_{E_n}|H_n|dμ → 0, then Ĥ_n(0) → 0.
*Proof.* Induction on D. Let D = 0. Then H_n(x) = P_n(e(x)) with a polynomial P_n, P_n(0) = Ĥ_n(0). Let τ_n = ∫_{E_n}|H_n|dμ and let n be so large that 2τ_n ≤ m'. By Chebyshev's inequality
|H_n| ≤ 2τ_n/m' on a part of E_n of measure ≥ m'/2. By Jensen's formula and log^+|H_n| ≤ |H_n| we get log|Ĥ_n(0)| ≤ ∫_𝕋log|H_n|dμ ≤ B+(m'/2)log(2τ_n/m') → −∞.
Let D ≥ 1, and let (−2W_n,−W_n], W_n = 2^{s_n}, be the lowest of the D intervals for H_n.
*Step 1: H_n is small above many points.* For Im z ≥ 0 let h_x(z) = Σ_kĤ_n(k)e(k(x+z/W_n)); so h_x(t) = H_n(x+t/W_n) for real t. All frequencies satisfy k/W_n > −2. Hence q_x(z) = e(2z)h_x(z) is a
finite linear combination of functions e(κz) with κ ≥ 0; it is analytic for Im z > 0, bounded and continuous for Im z ≥ 0. So, with p_y(t) = π^{-1}(1+(t−y)²)^{-1},
log|q_x(y+i)| ≤ ∫_ℝlog|q_x(t)|p_y(t)dt (y∈ℝ), and |q_x(t)| = |h_x(t)|, |q_x(y+i)| = e^{−4π}|h_x(y+i)|.
Let S_x = {t∈[−1,1]: x+t/W_n∈E_n}, η(x) = ∫_{S_x}|h_x(t)|dt and N(x) = ∫_ℝ|h_x(t)|(1+t²)^{-1}dt. By Fubini's theorem ∫_𝕋|S_x|dμ = 2μ(E_n) ≥ 2m', ∫_𝕋N dμ = π∫_𝕋|H_n|dμ ≤ πB and
∫_𝕋η dμ = 2∫_{E_n}|H_n|dμ =: η_n² → 0. Since |S_x| ≤ 2, we have |S_x| ≥ m'/2 on a set of measure ≥ 3m'/4. So by Chebyshev's inequality the set
E'_n = {x: |S_x| ≥ m'/2, N(x) ≤ 8πB/m', η(x) ≤ η_n} has measure ≥ 3m'/4−m'/8−η_n ≥ m'/2 for large n.
Let x∈E'_n, Y ≥ 1 and |y| ≤ Y. By Chebyshev's inequality |h_x| ≤ 4η_n/m' on a set S'_x ⊂ S_x with |S'_x| ≥ m'/4. For t∈[−1,1] we have p_y(t) ≥ c_Y := π^{-1}(1+(Y+1)²)^{-1}, and
p_y(t) ≤ 2(1+Y²)π^{-1}(1+t²)^{-1} for all t∈ℝ, because 1+t² ≤ 2(1+y²)(1+(t−y)²). Therefore, if 4η_n ≤ m',
log|q_x(y+i)| ≤ ∫_ℝ|h_x(t)|p_y(t)dt+∫_{S'_x}log|h_x(t)|p_y(t)dt ≤ 16(1+Y²)B/m'+c_Y(m'/4)log(4η_n/m').
The right side tends to −∞ as n → ∞. So δ_n(Y) := sup{|h_x(y+i)|: x∈E'_n, |y| ≤ Y} → 0 (n → ∞) for every fixed Y ≥ 1.
*Step 2: removal of the lowest interval.* Let χ ≥ 0 be a C^∞ function on ℝ with support in [−1,1] and ∫χ = 1, and χ̂(ξ) = ∫χ(t)e(−ξt)dt; so |χ̂| ≤ 1, χ̂(0) = 1 and χ̂(ξ) → 0 as |ξ| → ∞. Put
K_n(x) = ∫_ℝh_x(Yt+i)χ(t)dt = Σ_kĤ_n(k)e^{−2πk/W_n}χ̂(−kY/W_n)e_k(x).
By Step 1, |K_n| ≤ δ_n(Y) on E'_n. The constant term of K_n is Ĥ_n(0). The factor e^{−2πk/W_n} is ≤ 1 for k > 0 and ≤ e^{4π} for −2W_n < k < 0. Let H'_n be the part of K_n with the frequencies
k ∉ (−2W_n,−W_n]. Then ‖H'_n‖ ≤ e^{4π}B, the negative frequencies of H'_n lie in at most D−1 negative dyadic intervals, Ĥ'_n(0) = Ĥ_n(0), and
∫_{E'_n}|H'_n|dμ ≤ δ_n(Y)+‖K_n−H'_n‖ ≤ δ_n(Y)+e^{4π}B·sup_{|ξ|≥Y}|χ̂(ξ)|.
We can choose Y = Y_n → ∞ so slowly that δ_n(Y_n) → 0; then the right side tends to 0. By the induction hypothesis, for D−1, m'/2 and e^{4π}B, we get Ĥ_n(0) = Ĥ'_n(0) → 0. ∎

## 3. Theorem U with proof

*[notes_I.md, line 269]*

*Open item of the sheet:* A, B ⊂ ℤ with R(A), R(B) ≤ R (smallest case R = 1, two B₂-sets), E ⊂ 𝕋 measurable with μ(E) = m ≤ ½: is C(E,A∪B) ≤ F_R(m)? Here R(Λ) is the largest number of representations of a nonzero integer as a difference of two elements of Λ, and C(E,Λ) the best constant in ∫_𝕋|f|² ≤ C∫_E|f|², spec f ⊂ Λ.

*[notes_I.md, lines 271–274]*

**Theorem U.** Let A, B ⊂ ℤ be disjoint, R(A), R(B) ≤ R. Suppose there are K, Q and a set 𝒫 ⊂ A×B such that
(1) #(𝒫∩(A′×B′)) ≤ Q(#A′+#B′) for all finite A′ ⊂ A, B′ ⊂ B (for example: every b, or every a, occurs in at most Q pairs of 𝒫);
(2) every r ∈ ℤ has at most K representations r = a−b with (a,b) ∈ (A×B)∖𝒫.
Then C(E,A∪B) ≤ F(μ(E)) for all E with μ(E) > 0, F depending only on R, K, Q.

*[notes_I.md, line 276]*

*What is new.* Q = 1 with the condition on b is item (iii) of the sheet (anchored unions). The pairs of item (x) (A = {r_u+r_v: uv an edge of a graph without 4-cycles}, B = {r_v}) have Q = 2 with 𝒫 = {(r_u+r_v,r_v)}: every a has two partners, while b has as many as its vertex has neighbours. So (x) is covered for every set {r_v} for which the sums r_u+r_v−r_w, w ≠ u, v, have boundedly many representations and R(A), R(B) are bounded, for example every B₄-set {r_v}; no growth of the r_v is needed ((xv) needs r_{v+1} ≥ 3r_v, or moments of order q). Also: hypergraphs, A = {sums over the blocks of a system of d-sets}, B = {r_v}, Q = d.

*[notes_I.md, lines 278–288]*

*Step A (dimension bound).* Let κ(m) = m−sin(πm)/π > 0. **Claim:** if μ(E) ≥ m and V ⊂ L²_{A∪B} is a subspace with ∫_E|f|² ≤ ¼κ(m)‖f‖² for all f ∈ V, then dim V ≤ N_0 := C(R+K)Q²κ(m)^{−5}, C absolute.
Proof. Let f_1,…,f_N be an orthonormal basis of V, f_i = g_i−h_i, g_i = P_Af_i, h_i = −P_Bf_i, and ρ(λ,λ′) = N^{−1}Σ_i f̂_i(λ)conj f̂_i(λ′). So 0 ≤ ρ ≤ N^{−1}, tr ρ = 1, Σ|ρ(λ,λ′)|² = 1/N; write ρ(λ) = ρ(λ,λ) ≤ 1/N, α = Σ_Aρ(a), β = Σ_Bρ(b) = 1−α.
(a) u_A = N^{−1}Σ|g_i|² has the mean α and the other coefficients Σ_{a−a′=r}ρ(a,a′), at most R terms each; so ‖u_A−α‖₂² ≤ R/N, and the same for B. Let w = N^{−1}Σg_i·conj h_i. Then N^{−1}Σ|f_i|² = u_A+u_B−2Re w, hence
 (∗) ∫_E(1−2Re w) ≤ ¼κ+2(R/N)^{1/2}.
(b) ŵ(r) = −Σ_{a−b=r}ρ(a,b), and ŵ(0) = 0 as A∩B = ∅. The pairs outside 𝒫 contribute a function of norm ≤ (K/N)^{1/2}, by (2). Let 𝒫_r = {(a,b) ∈ 𝒫: a−b = r}, c_r = −Σ_{𝒫_r}ρ(a,b), x_r = Σ_{𝒫_r}ρ(a), y_r = Σ_{𝒫_r}ρ(b). As |ρ(a,b)|² ≤ ρ(a)ρ(b), |c_r| ≤ (x_ry_r)^{1/2}.
(c) *Few large r.* If a occurs in 𝒫_r and in 𝒫_{r′}, r ≠ r′, then a−r, a−r′ ∈ B have the difference r′−r; for given r, r′ this happens for at most R elements a. So for J different r we have Σx_r ≤ α+½J²R/N (use k ≤ 1+k(k−1)/2), and the same for y_r and β. Let η ∈ (0,1], J = ⌈2/η⌉, N ≥ J²R. Then fewer than J of the r have x_r ≥ η, and fewer than J have y_r ≥ η. Let 𝓕 be the set of all these r, #𝓕 ≤ 2J. With τ = 2J²R/N: Σ_𝓕|c_r| ≤ (Σ_𝓕x_r)^{1/2}(Σ_𝓕y_r)^{1/2} ≤ ½(α+β)+τ = ½+τ.
(d) *All other r together are small.* By (1) and a theorem of Hakimi (a graph in which every finite vertex set U spans at most Q#U edges can be oriented with out-degrees ≤ Q) 𝒫 = 𝒫′∪𝒫″, every a in at most Q pairs of 𝒫′, every b in at most Q pairs of 𝒫″. For r ∉ 𝓕 the part of c_r from 𝒫′ is at most (x′_ry_r)^{1/2} with y_r < η, Σ_rx′_r ≤ Q; the part from 𝒫″ is at most (x_ry″_r)^{1/2} with x_r < η, Σ_ry″_r ≤ Q. So Σ_{r∉𝓕}|c_r|² ≤ 4ηQ.
(e) So w = Σ_𝓕c_re_r+v, ‖v‖₂ ≤ (K/N)^{1/2}+2(ηQ)^{1/2}. Let s = 2Σ_𝓕|c_r| ≤ 1+2τ. For r ≠ 0 and every phase φ, ∫_E(1−cos(2πrx+φ))dμ ≥ κ(μ(E)). Hence
 ∫_E(1−2ReΣ_𝓕c_re_r) ≥ (1−s)μ(E)+sκ(μ(E)) ≥ κ(μ(E))−2τ ≥ κ(m)−2τ,
because κ ≤ μ(E) and κ increases. With (∗): ¼κ+2(R/N)^{1/2} ≥ κ−2τ−2(K/N)^{1/2}−4(ηQ)^{1/2}. Take η = κ²/(256Q): the last term is κ/4, and the inequality is false if N ≥ C(R+K)Q²κ^{−5}. ∎
*Step B.* Step A with m/2 in place of m is "Step 2: few exceptional directions" of the proof on the sheet (sets of measure > 1/2), now for all sets with μ(E′) ≥ m/2, with c_0 = κ(m/2)/4. Steps 1, 3, 4, 5 of that proof do not use μ(E) > ½ and give the theorem. ∎

*Additions of the third reader to Theorem U:*

*[notes_I.md, lines 297–301]*

*Checking status.* Found by searcher A (29 December, 17:37 PT). A second reader derived Theorem U again, Steps A and B, and compared Step B with the proof on the sheet (17:41 PT). A hostile check by a third reader found no gap; he also checked the claims on the items (iii) and (x), the reduction "(S) ⇒ N132", and tested all inequalities (a)–(e) numerically. His additions:
- *Q ≥ 1* is assumed (η = κ²/(256Q); for 𝒫 = ∅ take Q = 1). One can take N_0 = 10⁷(R+K)Q²κ(m)^{−5}.
- *Disjointness* of A and B is no restriction: replace B by B∖A; all hypotheses pass to subsets. This is needed for "every B₄-set {r_v}", where r_u+r_v = r_w can happen.
- *Example over F_q:* as written, A and B have the points (0,0,s_y) in common. Replace s_y by s_y+c in B with c > 2max|s_y−s_{y′}|. Then A∩B = ∅, R(A) = R(B) = 1, W is multiplied by a character that is the same for all y, and the conclusion is unchanged (computer check for q = 5, 7).
- *A handier form of the hypothesis* (his own argument). Suppose that for all finite A′ ⊂ A, B′ ⊂ B at most Q(#A′+#B′) pairs of A′×B′ have a difference with at least K representations *in A′×B′*. Then (1) and (2) hold for some 𝒫 with 2Q and K−1. Proof for finite A, B: the graph of these pairs has a vertex of degree ≤ 2Q; put its edges into 𝒫, remove the vertex, repeat with the smaller sets. Every edge of 𝒫 belongs to the end that was removed first; so (1) holds with 2Q. For fixed r, at the first step at which a pair ∉ 𝒫 with the difference r loses an end, all such pairs are still present and r has fewer than K representations; so there are at most K−1. Infinite sets: compactness. This justifies the sentence after (S) on a counterexample.

(The proof on the sheet to which Step B refers is the same expansion argument as in P2, Section 2.2, copied in Section 2.)

## 4. Proof of Theorem X

*[notes_I.md, line 361]*

*Proof of 3 and 4 from the theorem.* 3: Let C_{2j−1} (C_{2j}) be the union over y of the j-th block of Λ_y, if this block lies in A (in B). Let c ∈ C_{2j−1}, d ∈ D_{2j−1}, c−d > 0. If c and d were in the same Λ_y, then d would lie in the i-th block with i > j, and d > c. So c, d are in different clusters, and the pair is thin on the side + with 𝒫 = ∅; the same for C_{2j}. 4: Divide the convex hull of Λ_y into ⌈2/c⌉ intervals ("cells") of length ≤ (c/2)diam Λ_y, and let C_{2j−1} (C_{2j}) be the union over y of the elements of A (of B) in the j-th cell. If c−d > 0 for c ∈ C_{2j−1}, d ∈ D_{2j−1}, then c, d are in different clusters or in the same cell of one cluster; so r = c−d has at most K such representations. ∎

*[notes_I.md, lines 365–392]*

**Two tools from T3, Section 3.** *Lemma P:* if for all finite Λ of the class the operators T_{E′}: f ↦ P_Λ(χ_{E′}f), μ(E′) = m′, have at most N_1 eigenvalues < c_1, then C(E,Λ) ≤ F_0(R,N_1,m,m′,c_1) for μ(E) ≥ m > m′ and all Λ of the class. *Lemma J:* for 0 < m < 1, B ≥ 1, q ≥ 0 there is ω_{m,B,q} with ω(τ) → 0 (τ → 0) such that |d_0| ≤ ω(τ) for every trigonometric polynomial H with constant term d_0 and at most q negative frequencies with ∫_𝕋|H| ≤ B and ∫_E|H| ≤ τ, μ(E) = m. [V2: ω_{m,B,q} is increasing in τ; explicitly ω_{m,B,0}(τ) = e^B(τ/m)^m.] (q = 0: Jensen's formula. Induction: the coefficient d_1 of the lowest frequency −l is the constant term of e_lH; so |d_1| is small; subtract it.) We only need q ≤ 1.

The hypotheses pass to subsets of A∪B; so by Lemma P it is enough to show: *for 0 < m < 1 there are N_1, c_1, depending on R, K, Q, J, m only, such that T_E has fewer than N_1 eigenvalues < c_1 for all finite A∪B of the theorem and μ(E) = m.* Suppose that this is false. Then for every n there are such finite sets, a set E with μ(E) = m and orthonormal γ_1,…,γ_n ∈ L²_{A∪B} with ∫_E|γ_i|²dμ < 1/n (all depending on n). Let ρ(λ,λ′) = n^{−1}Σ_iγ̂_i(λ)·conj γ̂_i(λ′), ρ_λ = ρ(λ,λ), ρ(S) = Σ_{λ∈S}ρ_λ. The matrix ρ is 1/n times a projection of rank n, so
 (0) ρ(A∪B) = 1, |ρ(λ,λ′)| ≤ (ρ_λρ_{λ′})^{1/2} ≤ 1/n, Σ_{λ,λ′}|ρ(λ,λ′)|² = 1/n.
**We show by induction on j that ρ(C_j) → 0 as n → ∞.** For j = J this contradicts Σ_jρ(C_j) = 1.

Let ρ(C_i) → 0 for i < j. Write C = C_j, D = D_j, Λ_j = C_j∪…∪C_J. The substitution x → −x changes the sign of all differences; so we may assume σ_j = −, that is, the *negative* differences c−d are thin, and that 𝒫 contains only pairs with c < d. Let β_i = P_{Λ_j}γ_i. By Minkowski's inequality (n^{−1}Σ_i∫_E|β_i|²)^{1/2} ≤ τ_n := n^{−1/2}+Σ_{i<j}ρ(C_i)^{1/2} → 0.

**The localized products.** For S ⊂ C let G_S = n^{−1}Σ_i(P_Sγ_i)·conj β_i = Σ_{c∈S,λ∈Λ_j}ρ(c,λ)e_{c−λ}. *This is small on E for every S*, not only for S = C:
 (1) ∫_E|G_S|dμ ≤ ρ(S)^{1/2}τ_n ≤ τ_n, ∫_𝕋|G_S|dμ ≤ 1;
 (2) G_S = ρ(S)+Σ_{c∈S,d∈D}ρ(c,d)e_{c−d}+Z_S, ‖Z_S‖ ≤ (R/n)^{1/2},
where Z_S contains the λ ≠ c of Λ_j that lie in the same set A or B as C: every frequency has at most R such pairs.

**Classes.** For r < 0 let 𝒫_r = {(c,d) ∈ 𝒫: c−d = r}, x_r = Σ_{𝒫_r}ρ_c, y_r = Σ_{𝒫_r}ρ_d, and t_r^S = Σ_{(c,d)∈𝒫_r,c∈S}ρ(c,d). For given r every c and every d occurs at most once in 𝒫_r, so |t_r^S| ≤ (x_ry_r)^{1/2}.
 (3) *Let 0 < η ≤ 1, M = ⌈3/η⌉, n ≥ M²R. Fewer than M of the r have x_r ≥ η, fewer than M have y_r ≥ η, and Σ_{r: y_r≥η}y_r ≤ 3/2.* For M different r we have Σx_r = Σ_cρ_ck(c), k(c) the number of these r with c in 𝒫_r, and k ≤ 1+k(k−1)/2. If c occurs for r and r′, then c−r, c−r′ ∈ D have the difference r′−r; this happens for at most R elements c. So Σx_r ≤ 1+½M²R/n ≤ 3/2 < Mη. The same for y_r with d+r, d+r′ ∈ C.
 (4) *Let n ≥ M²R and Q′ = max(1,⌈Q⌉). For every S ⊂ C: Σ_{r<0, x_r<η}|t_r^S|² ≤ 6ηQ′.* By (T1) and Hall's theorem 𝒫 = 𝒫′∪𝒫″ (disjoint), every c in at most Q′ pairs of 𝒫′, every d in at most Q′ pairs of 𝒫″. Let x′_r be the sum of ρ_c over 𝒫′_r and y″_r the sum of ρ_d over 𝒫″_r; Σ_rx′_r ≤ Q′, Σ_ry″_r ≤ Q′. If x_r, y_r < η, then |t_r^S| ≤ (x′_ry_r)^{1/2}+(x_ry″_r)^{1/2}, so |t_r^S|² ≤ 2η(x′_r+y″_r); these r contribute ≤ 4ηQ′. If x_r < η ≤ y_r, then |t_r^S|² ≤ ηy_r; these contribute ≤ (3/2)η by (3).
 (5) The pairs with c < d outside of 𝒫 contribute to G_S a function of norm ≤ (K/n)^{1/2}, by (T2) and (0).

**Step 1: there are no large classes.** *For every η > 0 and all n ≥ n(η): x_r < η for all r < 0.* Suppose that for infinitely many n there is r_0 = r_0(n) with x_{r_0} ≥ η. Let S = {c: (c,c−r_0) ∈ 𝒫}; so **ρ(S) = x_{r_0} ≥ η**. Let 0 < η′ < η, M′ = ⌈3/η′⌉, n ≥ M′²R. Consider the negative frequencies r of G_S−Z_S:
 – r = r_0 gives t_{r_0}^Se_{r_0};
 – the r ≠ r_0 with x_r ≥ η′ are fewer than M′, and **at most R elements c of S occur in 𝒫_r** (c−r_0 and c−r in D); so |t_r^S| ≤ R/n for them, together ≤ M′R/n in the sup norm;
 – the r with x_r < η′ give a function of norm ≤ (6η′Q′)^{1/2}, by (4);
 – the pairs outside of 𝒫 give ≤ (K/n)^{1/2}.
So H := ρ(S)+t_{r_0}^Se_{r_0}+Σ_{c∈S,d∈D,c>d}ρ(c,d)e_{c−d}, a polynomial with **one** negative frequency, satisfies
 ∫_E|H| ≤ τ_n+ϵ_n(η′), ∫_𝕋|H| ≤ 1+ϵ_n(η′), ϵ_n(η′) = (R/n)^{1/2}+(6η′Q′)^{1/2}+M′R/n+(K/n)^{1/2}.
If η′ is small and n large, then ϵ_n ≤ 1, and Lemma J (q = 1, B = 2) gives η ≤ ρ(S) ≤ ω_{m,2,1}(τ_n+ϵ_n(η′)). Let n → ∞ and then η′ → 0: the right side tends to 0, a contradiction.

**Step 2: ρ(C) → 0.** Let η > 0 and n ≥ n(η). By Step 1 all x_r < η. Take S = C. By (2), (4), (5) H := ρ(C)+Σ_{c∈C,d∈D,c>d}ρ(c,d)e_{c−d} has no negative frequencies and ∫_E|H| ≤ τ_n+(R/n)^{1/2}+(6ηQ′)^{1/2}+(K/n)^{1/2}, ∫_𝕋|H| ≤ 2 (η small, n large). Lemma J (q = 0) gives ρ(C) ≤ ω_{m,2,0}(…). Let n → ∞, then η → 0. ∎

*[notes_I.md, line 394]*

**Where the difficulty of a direct combination was, and how it is avoided.** With S = C only, ½+g has about 1/η negative frequencies with large coefficients, and an L² error of order η^{1/2}; Lemma J loses a power in every step, so it cannot be used (and the bound Σ|c_r| ≤ ½ does not help: see "What is left", 1). Localization to the elements of *one* class leaves one negative frequency, whatever η′ is.

*[notes_I.md, line 396]*

**Remark (more than two sets).** Let Λ = A_1∪…∪A_p, disjoint, R(A_s) ≤ R, with pieces C_j as above, D_j = ∪{C_i: i > j, C_i not in the same A_s}, and (C_j,D_j∩A_{s′}) thin on the side σ_j for every s′. The theorem holds with F depending also on p. Only Step 1 changes: an element c can lie in one large class for each s′. Choose η = η_0 > η_1 > … > η_p with ω_{m,2,p}(2p(6Q′η_{i+1})^{1/2}) < η_i. Start with S_0 = the c's of a class with mass ≥ η_0. If S_i (mass ≥ η_i) is the intersection of classes of i+1 different types s′ and some class of an unused type meets S_i in mass ≥ η_{i+1}, let S_{i+1} be this intersection. For the last S_i the polynomial G_{S_i} has at most p negative frequencies up to an L² error ≤ (p−1)(6Q′η_{i+1})^{1/2}+o(1) [V1: the same r can occur for several types s′, so the norms are added] ((4) holds with x_r^{S} = Σ_{𝒫_r,c∈S}ρ_c in place of x_r), and Lemma J gives ρ(S_i) < η_i, a contradiction.

## 5. Proof of Theorem W

*[notes_I.md, line 401]*

Another method ("change of gauge"): multiply the coefficients at a ∈ A by unimodular u(a) and at b ∈ B by unimodular v(b). The sums |f|², |h|² stay flat, so |g| ≤ ½ stays true, but the terms of g get the factors u(a)·conj v(b).

*[notes_I.md, lines 412–422]*

*Proof of Theorem W.* As for Theorem X: otherwise there are for every n finite A, B as in the theorem, μ(E) = m, and orthonormal γ_1,…,γ_n ∈ L²_{A∪B} with ∫_E|γ_i|² < 1/n; ρ as there. Let α = ρ(A), and
 X = Σ_{(a,b)∈𝒬,a>b}ρ(a,b)e_{a−b}, Y = Σ_{(a,b)∈𝒬,a<b}ρ(a,b)e_{a−b}.
So X has only positive, Y only negative frequencies.
(1) *Gauge.* For real ε let u(a) = e^{iεp(a)}, v(b) = e^{iεq(b)}, f_i^ε = Σ_au(a)γ̂_i(a)e_a, h_i^ε = Σ_bv(b)γ̂_i(b)e_b. Then n^{−1}Σ|f_i^ε|² = α+(a function of norm ≤ (R/n)^{1/2}), because its r-th coefficient, r ≠ 0, is a sum of at most R terms ρ(a,a′)u(a)conj u(a′); the same for h^ε with 1−α. And n^{−1}Σf_i^ε·conj h_i^ε = e^{iε}X+Y+(a function of norm ≤ (K/n)^{1/2}), by (W2) and (W1). By the Cauchy–Schwarz inequality
 |e^{iε}X+Y| ≤ ½+𝓔_ε(x), ‖𝓔_ε‖ ≤ (R/n)^{1/2}+(K/n)^{1/2}.
Let L ≥ 2 and use this for ε = 2πk/L, 0 ≤ k < L. For every x one of these ε makes the angle between e^{iε}X and Y at most π/L, and then |e^{iε}X+Y| ≥ (|X|+|Y|)cos(π/2L). Hence
 **|X|+|Y| ≤ ½+𝓔(x) on 𝕋**, 𝓔 ≥ 0, ∫𝓔dμ ≤ CL^{−2}+CL((R+K)/n)^{1/2}.
(2) *On E.* For ε = 0: f_i+h_i = γ_i is small on E, so X+Y = −½+w on E with ∫_E|w|dμ ≤ C((1+R+K)/n)^{1/2} ((F3) of T3). Therefore on E
 (|X|+Re X)+(|Y|+Re Y) ≤ 𝓔+|w| =: κ(x), both brackets are ≥ 0, and (Im Y)² = (|Y|−Re Y)(|Y|+Re Y) ≤ (1+2𝓔)κ.
**So X and Y are almost real on E.**
(3) *Jensen.* Z := ½+X+Ȳ has only frequencies ≥ 0 and the constant term ½; ∫_𝕋|Z| ≤ 1+∫𝓔 ≤ 2. On E, Z = ½+X+Y−2i Im Y = w−2i Im Y, so ∫_E|Z| ≤ ∫_E|w|+2(1+2∫𝓔)^{1/2}(∫𝓔+∫_E|w|)^{1/2} ≤ C/L+o(1) (n → ∞). Lemma J (q = 0) gives ½ ≤ ω_{m,2,0}(C/L+o(1)). Let n → ∞ and then L → ∞: a contradiction. ∎

*[notes_I.md, line 424]*

**Together.** If a partition as in Theorem X is given for pieces C_1,…,C_J only, and the remaining sets A′ = A∖∪C_j, B′ = B∖∪C_j satisfy (W1), (W2), the theorem holds with F(R,K,Q,J,μ(E)) [V3: here D_j also contains the elements of A′ or B′ in the other set, and there is no condition of thinness on A′, B′]: by Theorem X ρ(C_j) → 0, and then the proof of Theorem W applies to P_{A′∪B′}γ_i (ρ restricted to A′∪B′ has trace → 1 and Σ|ρ|² ≤ 1/n).

## 6. Proof of Theorem Z

*[notes_I.md, lines 457–471]*

**Key Lemma.** Let C, D ⊂ ℤ be finite and disjoint, R(C), R(D) ≤ R, ρ ≥ 0 a matrix on C∪D, tr ρ ≤ 1, ρ ≤ 1/N; ρ_x := ρ(x,x), w_r := Σ_{c−d=r}(ρ_cρ_d)^{1/2}. Let (C,D) satisfy E(𝓡,k,ε). Then for all integers u, g ≥ 1 and all η > 0, with h := 8(2u+1)k,
 Σ_{r∈𝓡, w_r<η}(Σ_{c−d=r}|ρ(c,d)|)² ≤ 640R2^{−u}+16(4u+1)²4^uε+32(4u+1)k³R²η+8(g+1)h/N+72h²2^{−g}.
(So for every σ > 0 there is ε_0(σ,R) > 0, of the order σ³R^{−2}log^{−2}(R/σ), such that E(𝓡,k,ε_0) for *one* k gives ≤ σ for η ≤ η_0(σ,R,k), N ≥ N_0(σ,R,k).)
*Proof.* *Levels.* C_i = {c: 2^{−i−1} < ρ_c ≤ 2^{−i}}, D_j in the same way, p_i = Σ_{C_i}ρ_c, q_j = Σ_{D_j}ρ_d. So Σp_i+Σq_j ≤ 1, #C_i ≤ 2^{i+1}p_i, #D_j ≤ 2^{j+1}q_j; points with ρ_x = 0 play no role. A pair P = (c,d) ∈ C_i×D_j has the label r(P) = c−d, the *weight number* s(P) = i+j, the *offset* o(P) = i−j, and ω(P) := 2^{−(i+j)/2}. So |ρ(P)| ≤ (ρ_cρ_d)^{1/2} ≤ ω(P) < 2(ρ_cρ_d)^{1/2}. Let ν_r^{ij} = ν_r(C_i,D_j).
**(Q)** *For v ≥ 0 the sum of ω(P)ω(P′) over all ordered pairs P ≠ P′ with r(P) = r(P′) and |o(P)+o(P′)| ≥ 2v is at most 4R2^{−v}.* Let P = (c,d) ∈ C_i×D_j, P′ = (c′,d′) ∈ C_{i′}×D_{j′}. Then c−c′ = d−d′ ≠ 0. If i+i′ ≥ j+j′+2v, then ω(P)ω(P′) ≤ 2^{−v}2^{−j−j′} ≤ 4·2^{−v}ρ_dρ_{d′}, and for given d ≠ d′ there are at most R pairs c, c′. If j+j′ ≥ i+i′+2v, the same with ρ_cρ_{c′}. The sum is ≤ 4R2^{−v}((Σρ_c)²+(Σρ_d)²).
**(B)** In the same way Σ_rν_r^{ij}(ν_r^{ij}−1) ≤ R·min(#C_i,#D_j)².
Call a pair P ∈ C_i×D_j with the label r of *type I* if |i−j| ≤ 2u and ν_r^{ij} ≥ k, and of *type II* otherwise.
*Type I, ν_r^{ij} ≤ n/k,* n := max(#C_i,#D_j) ≤ 2^{i+1}p_i+2^{j+1}q_j. By E(𝓡,k,ε) and Minkowski's inequality in ℓ²(𝓡) the sum of 2^{−(i+j)/2}ν_r^{ij} over these blocks has the norm ≤ Σ_{|i−j|≤2u}2^{−(i+j)/2}ε^{1/2}n ≤ 2·2^uε^{1/2}Σ_{|i−j|≤2u}(p_i+q_j) ≤ 2(4u+1)2^uε^{1/2}.
*Type I, ν_r^{ij} > n/k.* For each block there are at most 4k³R² such r: let n = #C_i (the other case is the same). For 2k of them the sets {c ∈ C_i: c−r ∈ D_j} have more than n/k elements and pairwise intersections ≤ R, so 2n < n+2k²R. So there are fewer than 2k, or n < 2k²R and there are at most n²/k ≤ 4k³R². Moreover 2^{−(i+j)/2}ν_r^{ij} ≤ 2^{−(i+j)/2}(#C_i#D_j)^{1/2} ≤ 2(p_iq_j)^{1/2} ≤ p_i+q_j. Let α_r be the sum of these numbers over the blocks. Then Σ_rα_r ≤ 4k³R²(4u+1), and α_r ≤ 2w_r < 2η for the r of the lemma. So Σα_r² ≤ 8(4u+1)k³R²η.
*Type II.* Let T_r^s be the number of type II pairs with label r and weight number s, t_r^{s,o} the number of those with the offset o.
 – *The s with T_r^s < h.* Let s_r be the least of them with T_r^s ≥ 1. The pairs with s ≤ s_r+g are at most (g+1)h; the others have Σω(P) ≤ Σ_{s>s_r+g}h2^{−s/2} ≤ 3h2^{−(s_r+g)/2}. So the square of this part of the inner sum is ≤ 2(g+1)hΣ_{r(P)=r}|ρ(P)|²+18h²2^{−g}2^{−s_r}. Now Σ_P|ρ(P)|² ≤ tr ρ² ≤ 1/N, and Σ_r2^{−s_r} ≤ 4Σ_{c,d}ρ_cρ_d ≤ 1 (one pair for each r). Total ≤ 2(g+1)h/N+18h²2^{−g}.
 – *The s with T_r^s ≥ h.* Let S_r be their set, G_r = Σ_{s∈S_r}2^{−s/2}T_r^s. Then G_r² is the sum of ω(P)ω(P′) over all ordered pairs of type II pairs with the label r and s(P), s(P′) ∈ S_r. The terms with P ≠ P′, |o(P)+o(P′)| > 2u have a sum Z_r with Σ_rZ_r ≤ 4R2^{−u}, by (Q). The terms with P = P′, |o(P)| > u give at most Σ_{S_r}2^{−s}T_r^s ≤ G_r²/h ≤ ¼G_r². In the terms with |o(P)+o(P′)| ≤ 2u, for given s(P), s(P′), o(P) there are at most 2u+1 values of o(P′) (the parity is given), and vice versa; by Schur's test their sum is ≤ (2u+1)(Σ_{s∈S_r}2^{−s/2}(Σ_o(t_r^{s,o})²)^{1/2})². As t_r^{s,o} < k for |o| ≤ 2u, Σ_o(t_r^{s,o})² ≤ kT_r^s+Y_r^s with Y_r^s := Σ_{|o|>2u}t_r^{s,o}(t_r^{s,o}−1), and kT_r^s ≤ (k/h)(T_r^s)². So this sum is ≤ 2(2u+1)((k/h)G_r²+Y_r) = ¼G_r²+2(2u+1)Y_r, Y_r := (Σ_s2^{−s/2}(Y_r^s)^{1/2})². Hence G_r² ≤ 2Z_r+4(2u+1)Y_r. By Minkowski's inequality and (B)
 (Σ_rY_r)^{1/2} ≤ Σ_{|i−j|>2u}2^{−(i+j)/2}R^{1/2}min(#C_i,#D_j) ≤ 2R^{1/2}(Σ_ip_iΣ_{j>i+2u}2^{−(j−i)/2}+Σ_jq_jΣ_{i>j+2u}2^{−(i−j)/2}) ≤ 5R^{1/2}2^{−u}.
 So Σ_rG_r² ≤ 8R2^{−u}+100(2u+1)R4^{−u} ≤ 158R2^{−u}.
With (x+y)² ≤ 2x²+2y² (type I and type II, and again inside each type) the four estimates give the lemma. ∎

*[notes_I.md, line 473]*

**Popular labels** (as in Theorem U, (c)). **(P)** *Let 0 < θ ≤ 1, M = ⌈2/θ⌉, N ≥ M²R. Fewer than 2M labels r have w_r ≥ θ.* For w_r ≤ (x_ry_r)^{1/2}, x_r = Σ_{c−d=r}ρ_c, y_r = Σ_{c−d=r}ρ_d; so x_r ≥ θ or y_r ≥ θ. For M labels Σx_r ≤ 1+½M²R/N ≤ 3/2 < Mθ, since for r ≠ r′ at most R elements c have c−r, c−r′ ∈ D. The same for y_r.

*[notes_I.md, line 475]*

**Proof of (a).** Let κ = κ(m/2), σ = κ²/64 and ε_0 = ε_0(σ,R) from the Key Lemma. By Lemma P it is enough to bound dim V for finite A, B, μ(E′) ≥ m/2 and V ⊂ L²_{A∪B} with ∫_{E′}|f|² ≤ ¼κ‖f‖² on V. This is Step A of Theorem U with the same ρ, 𝓕, τ. A label r ∉ 𝓕 has w_r < η, so by the Key Lemma (𝓡 = ℤ) the labels outside 𝓕 contribute to w a function v with ‖v‖ ≤ σ^{1/2} = κ/8 (η small, N = dim V large, depending on R, m, K). Part (e) there gives ¼κ+2(R/N)^{1/2} ≥ κ−2τ−2‖v‖ ≥ ¾κ−2τ, τ = 2⌈2/η⌉²R/N; this is false for large N. ∎

*[notes_I.md, lines 477–483]*

**Proof of (b), (c).** (b) is (c) with C_1 = A, C_2 = B. The hypotheses pass to subsets. By Lemma P it is enough to show for 0 < m < 1: there are N_1, c_1, depending on the data of the theorem and on m only, such that T_E has fewer than N_1 eigenvalues < c_1 for all finite A∪B of the theorem and μ(E) = m. Suppose not. Then for every n there are such finite sets, E with μ(E) = m and orthonormal γ_1,…,γ_n ∈ L²_{A∪B} with ∫_E|γ_i|² < 1/n. Let ρ(λ,λ′) = n^{−1}Σγ̂_i(λ)conj γ̂_i(λ′) (so ρ ≥ 0, tr ρ = 1, ρ ≤ 1/n) and ρ(S) = Σ_Sρ_λ. *We show ρ(C_j) → 0 (n → ∞) by induction on j;* for j = J this contradicts Σρ(C_j) = 1.
Let ρ(C_i) → 0 for i < j, C = C_j, D = D_j, Λ_j = C_j∪…∪C_J, β_i = P_{Λ_j}γ_i. After x → −x we may assume that the side is r < 0. By Minkowski's inequality τ_n := (n^{−1}Σ∫_E|β_i|²)^{1/2} ≤ n^{−1/2}+Σ_{i<j}ρ(C_i)^{1/2} → 0. For S ⊂ C let G_S = n^{−1}Σ_i(P_Sγ_i)·conj β_i. Then for n ≥ R
 ∫_E|G_S| ≤ τ_n, ‖G_S‖ ≤ 4, G_S = ρ(S)+Σ_{c∈S,d∈D}ρ(c,d)e_{c−d}+Z_S, ‖Z_S‖ ≤ (R/n)^{1/2}
(Z_S: the λ ≠ c in the same set A or B as c; at most R pairs for each frequency). w_r and the Key Lemma refer to (C,D) and the restriction of ρ; the lemma bounds sums of |ρ(c,d)|, so it also holds for the sums over c ∈ S.
*Step 1: max_{r<0}w_r → 0.* Otherwise there are θ > 0 and, for infinitely many n, r_0 = r_0(n) < 0 with w_{r_0} ≥ θ. Let S = {c ∈ C: c−r_0 ∈ D}. By the Cauchy–Schwarz inequality ρ(S) ≥ w_{r_0}² ≥ θ². Let 0 < η < θ. The negative frequencies r of G_S−Z_S are: r_0; those with |r| ∈ 𝓘_k; the r ≠ r_0 with w_r ≥ η, fewer than 2⌈2/η⌉ by (P), and *each of them has at most R elements c ∈ S* (c−r_0, c−r ∈ D), so they contribute at most 2⌈2/η⌉R/n; all others, with norm ≤ Ψ^{1/2}, Ψ the right side of the Key Lemma with N = n, ε = ε(k). If n → ∞ and then g → ∞, η → 0, k → ∞, u → ∞, in this order, Ψ → 0. So u, k, η, g can be chosen as functions of n such that Ψ → 0 and ⌈2/η⌉²R/n → 0. Remove Z_S and the last two groups from G_S. The rest H_n has the constant term ρ(S), ∫_E|H_n| → 0, ‖H_n‖ ≤ 5, and its negative frequencies lie in at most D_0+1 dyadic intervals. By Lemma J of T3 ρ(S) → 0, a contradiction.
*Step 2.* Now η_n := 1/n+max_{r<0}w_r → 0. Take S = C, and let u, k, g → ∞ so slowly that Ψ → 0 for η = η_n, N = n. All negative frequencies with |r| ∉ 𝓘_k together have a norm ≤ Ψ^{1/2} → 0. Remove them and Z_C from G_C; Lemma J with D_0 intervals gives ρ(C) → 0. ∎
(For D_0 = 0 only Lemma J with at most one negative frequency is needed; this is Jensen's formula twice: |d_0| ≤ e^B(τ/m)^m if there is none. The localization to one popular label, Step 1, is also the idea of Theorem X of B, found independently. Lemma J with dyadic intervals is due to T3; I checked its proof.)

*Consequences of Theorem Z in the notes* (in number 1, e_K(A′,B′) is not defined in the notes; by Lemma 2 of the block on Theorem V, line 317 of `notes_I.md`, it is the number of the pairs in A′×B′ whose difference occurs at least K times in A′×B′):

*[notes_I.md, lines 452–455]*

**Consequences.** 1. *The question.* If e_K(A′,B′) ≤ Q(#A′+#B′)+δ(K)#A′#B′ and Σ2^jδ(2^j) < ∞, then for K = 2^i the sum in E(ℤ,K,·) is ≤ Σ_{j≥i, 2^j≤n/K}2^{j+1}e_{2^j}(A′,B′) ≤ (8Q/K+2Σ_{j≥i}2^jδ(2^j))n². So the answer is yes; and it is enough to have this for the pairs with a−b < 0.
2. *Contained:* Theorem U; Theorem V above for unions with R(A), R(B) ≤ R (by Lemma 2 there); Theorem X of B (thin pairs: ε(K) = 4Q/K for K ≥ 2K_0, because at least half of the pairs of a label with ν_r ≥ 2K_0 lie in 𝒫); Theorem 1 of T3 for two sets (ε(K) = 0 for K > R).
3. *What a counterexample to N132 needs.* Let R(A_l), R(B_l) ≤ R, μ(E_l) ≥ m, C(E_l,A_l∪B_l) → ∞. (i) For every K, if l is large, (A_l,B_l) contains pieces A′, B′ with Σ_{K≤ν_r≤n/K}ν_r² > ε_0(R,m)n². (ii) For every D_0 there is c > 0 such that for every K and for both signs, for infinitely many l, no union of D_0 dyadic intervals can be removed so that E(·,K,c) holds. (Proof of (ii): otherwise, for one sign, the least possible ε_l(K) satisfies sup_lε_l(K) → 0 (K → ∞), since A_l, B_l may be taken finite, and (b) applies.)
4. *Common differences.* If for all pieces with n ≥ n_0 at most ε_0n²/(2R²) numbers ≠ 0 are differences of A′ and of B′ at the same time, then C(E,A∪B) ≤ F(R,m,n_0) for μ(E) ≥ m. (Σν_r(ν_r−1) counts the (a,a′,b,b′) with a−a′ = b−b′ ≠ 0; take K ≥ 2, K² ≥ n_0.) So a counterexample needs pieces with a positive proportion of common differences, and these must come from labels of intermediate multiplicity.

## 7. Additions and remarks of the readers

*[notes_I.md, lines 485–486]*

*Tried to break it.* (1) Is E needed for pieces of very different sizes? No: if min(#C′,#D′) ≤ (ε/(R+1))n, the sum is ≤ εn² automatically. (2) The grids of Proposition B: ν_r ≈ p, n ≈ p², Σν_r² ≈ n²: E fails, for a fixed small ε, for all K ≤ cp (for K ≥ p the sum is empty), as it must, since (S) fails. (3) A = −B+const with a B₂-set A, all differences common: ν_r ≤ 2, E holds with ε = 0 for K = 3. (4) Program: (Q), (B), the count of the r with ν_r > n/k, and G_r² ≤ 2Z_r+4(2u+1)Y_r at grids for p = 7, 11, 13 with uniform, blockwise and random weights, at translates and reflections of B₂-sets, and at 1500 random arrays t: no violation.
*Points to attack:* (Q) and its use for different weight numbers s ≠ s′; Schur's test with the parity; the order of the limits in Step 1; that the Key Lemma is applied to a restriction of ρ and to subsets S; 𝓘_K may depend on K.

*[notes_I.md, lines 488–494]*

*Remarks of the second reader.*
- *‖G_S‖ ≤ 4.* By the Cauchy–Schwarz inequality |G_S|² ≤ (n^{−1}Σ|P_Sγ_i|²)(n^{−1}Σ|β_i|²). The first factor is ρ(S)+z_S, the second is at most 2(ρ(Λ_j)+z), where z_S, z have the mean 0 and the norms ≤ (R/n)^{1/2}, 2(R/n)^{1/2}. So ‖G_S‖² ≤ 2(1+2R/n) ≤ 6 for n ≥ R; the bound does not depend on R.
- *Part (a).* Here 𝓕 = {r: w_r ≥ η}, and x_r, y_r are taken over all pairs of A×B with the label r. By (P) #𝓕 < 2⌈2/η⌉, so Σ_𝓕x_r ≤ ρ(A)+τ, Σ_𝓕y_r ≤ ρ(B)+τ and Σ_𝓕|c_r| ≤ ½+τ, as in part (c) of Theorem U.
- *Theorem X is contained with all its corollaries.* If (C_j,D_j) is thin on the side σ_j with constants K_1, Q, then for K ≥ 2K_1 at least half of the pairs with a label r, σ_jr > 0, ν_r ≥ K, lie in 𝒫. So the sum in the energy condition is ≤ (n/K)·2Q(#C′+#D′) ≤ (4Q/K)n², for the same partition and D_0 = 0.
- *Theorem V for A∪B with R(A), R(B) ≤ R is contained,* because Lemma 2 there gives e_K(A′,B′) ≤ 8S·min(#A′,#B′)+4#A′#B′·2^{−c_βK}; use consequence 1.
- *Theorem W (chains) and Theorem Z.* Theorem Z does not contain Theorem W formally, because the number of blocks in a chain is not bounded. There are pairs to which Theorem W applies and Theorem Z does not (text at the end of this block): long chains in which the same elements belong to grids with both neighbours, built from the surfaces {(x,y,st,xyz): x+y+z = 0}, s, t two of the three names x, y, z, in 𝔽_p⁴; R(A), R(B) ≤ 6, K = 4.
- *Own program:* (Q), (B) and the count of the r with ν_r > n/k for 400 small pairs with several kinds of weights: no violation. In these pairs no label reaches the threshold h, so they do not test the inequality G_r² ≤ 2Z_r+4(2u+1)Y_r. That one was tested on 10,029 random arrays t: no violation.

*[notes_I.md, lines 496–500]*

*Additions of the hostile reader of Theorem Z (19:57 PT; own; derived again by searcher B, 20:29 PT, with their constants, no gap).*
- *(Z1) Finite unions.* Let D = D^1∪…∪D^q be disjoint, M ≥ 2, K ≥ 2qM. If all (C,D^i) satisfy E(𝓡,M,ε), then (C,D) satisfies E(𝓡,K,4q²(ε+4M³R²/K²)). So in (c) it is enough to require the condition for each piece and each single later piece in the other set.
- *(Z2) One K on one side.* For R, m, D_0, J, K there are δ > 0 and F < ∞: if every (C_j,D_j) satisfies E(𝓡_j,K,δ), 𝓡_j one side of 0 without D_0 dyadic intervals, then C(E,A∪B) ≤ F for μ(E) ≥ m.
- *(Z3) (c) and (a) together.* If pieces C_1,…,C_J as in (c) are given and the remaining sets A′, B′ satisfy E(ℤ,K,ε_0(R,m)) for one K, then C(E,A∪B) ≤ F for μ(E) ≥ m.
- In the Key Lemma R ≥ 1 is assumed.

## 8. Example: Theorem W is not contained in Theorem Z

*[notes_I.md, lines 502–518]*

*Example: Theorem W is not contained in Theorem Z (hostile reader of Theorem Z, 19:57 PT; every step derived again by searcher A with own programs, 20:26 PT, no gap; that (W1) and (W2) hold with K = 4, also for the glued pair, was checked by searcher B, 20:29 PT: the i-th block of a chain gets the potential ⌊(i−1)/2⌋).*
Let p > 3 be a prime. For two of the three names x, y, z, say s, t, let X_{st} = {(x,y,st,xyz): x+y+z = 0} ⊂ 𝔽_p⁴; "own values" of a point are the values of s and t. We use only points with own values ≠ 0.
- **(E1)** P ∈ X_{xy}, Q ∈ X_{xz} with the same x: with y of P, z′ of Q, u = x+y+z′, w = x(y−z′) we have P−Q = (0,u,w,−uw). For fixed x the map (y,z′) ↦ (u,w) is a bijection of 𝔽_p². So all these differences lie in *one* set of p² elements, and every x ≠ 0 gives each of them once if all y, z′ ∈ 𝔽_p are allowed, and at most once for a part of the y, z′: a grid.
- **(E2)** For every d ≠ 0 at most two pairs P, Q ∈ X_{xy} have P−Q = d, if pairs with Q = P* (own values exchanged) are not counted.
- **(E3)** For every d at most 4 pairs P ∈ X_{xy}, Q ∈ X_{xz} with *different* x have P−Q = d.

The other pairs of names follow by symmetry. *Proof.* Let (a,b) be the difference of the (x,y)-coordinates, (x,y) the point Q in (E2). The third coordinate fixes ay+bx = c. If a, b, a+b ≠ 0, the difference of xy(x+y) is on this line a polynomial of degree 2 with the leading coefficient −b(a+b)/a (variable x). If b = 0, then y ≠ 0 is fixed and the difference is y(2ax+a²+ay); the same for a = 0. If b = −a, then y = x+h and the difference is a(h−a)(2x+h): one x, unless h = a, and then P = Q*. (E3): now a ≠ 0, and (x,y) belongs to P. The third and fourth coordinates give x²+2xy+(linear) = const and bx²+2(a+b)xy+ay²+(linear) = const. A line in the first conic is x = const or x+2y = const; on it the second polynomial has the quadratic term ay² or −3ay² ≠ 0. The second one is no multiple of the first (term ay²). So Bézout's theorem gives ≤ 4 points. ∎

**The chain.** Names v_1,v_2,… = x,y,z,x,y,z,…; L ≥ 2; M = ⌊(p−1)/(L+1)⌋; Φ_1,…,Φ_{L+1} ⊂ 𝔽_p∖{0} disjoint with M elements. S_i (1 ≤ i ≤ L) = the points of X_{v_iv_{i+1}} with v_i ∈ Φ_i, v_{i+1} ∈ Φ_{i+1}; #S_i = M². As in Proposition B of `targets/union-two-spectra-3` take residues in {0,…,p−1}⁴, an injective linear ψ, |ψ| ≤ Λ on all differences, and N_i = 10^{i+1}Λ. A = the union of the N_i+ψ(S_i), i odd; B = the same for even i. So A∪B is a sequence of L consecutive blocks, alternately in A and in B.
*R(A), R(B) ≤ 6; every r has at most 4 representations r = a−b with a, b not in neighbouring blocks.* r determines the blocks (i,i′), or i = i′, and the class d mod p. If i = i′: at most 2 pairs for each of the three surfaces (no exchange pairs, because Φ_i∩Φ_{i+1} = ∅). If |i−i′| ≥ 2: on the same surface at most 2 (an exchange pair would need Φ_i∩Φ_{i′+1} ≠ ∅ ≠ Φ_{i+1}∩Φ_{i′}); on different surfaces the common name has values in Φ_i∪Φ_{i+1} and in Φ_{i′}∪Φ_{i′+1}, which are disjoint, so at most 4 by (E3). **So the corollary "chains" of Theorem W applies with R = 6, K = 4, for all p and L.**

**(c) of Theorem Z does not apply uniformly.** Let D_0, ε(·) → 0 and J be given, L = 2J(JD_0+1), c = 1/(1024J⁴(L+1)²), K ≥ 2 with ε(K) < c, and p large. *For every partition into J pieces there is a j such that (C_j,D_j) violates the condition of (b) for this K on both sides of 0.* Proof. For f ∈ Φ_1×…×Φ_{L+1} let P_i(f) be the point of the i-th block with the own values f_i, f_{i+1}, and γ_i the number of its piece. γ_i ≠ γ_{i+1}, as neighbours lie in different sets. A sequence without interior local minimum first increases, then decreases; so it has at most 2J−1 terms. Hence in every window of 2J indices each f has an interior i with γ_{i−1} > γ_i < γ_{i+1}. For some (i,j) this happens with γ_i = j for at least 1/(2J²) of all f. So at least M³/(2J²) pairs with a common value f_i lie in (C_j∩block i)×(D_j∩block i−1), and as many with a common value f_{i+1} in (C_j∩block i)×(D_j∩block i+1). In each case the labels are among ≤ 16p² integers (E1; at most 2⁴ lifts), and ν_r ≤ M. For these two finite sets C′, D′ and n = max(#C′,#D′) we have M²/(2J²) ≤ n ≤ M², so ν_r ≤ M ≤ n/K for large p; the labels with ν_r < K carry ≤ 16p²K ≤ M³/(4J²) pairs. By the Cauchy–Schwarz inequality Σ_{K≤ν_r≤n/K}ν_r² ≥ (M³/(4J²))²/(16p²) ≥ cn² (M ≥ p/(2(L+1))). The first labels are > 0, the second ones < 0. The labels of the neighbours i, i+1 have moduli in 9·10^{i+1}Λ+[−Λ,Λ]; a dyadic interval meets this for at most one i. The J exceptional sets 𝓘_K^{(j)} spoil at most JD_0 neighbour pairs, so one of the JD_0+1 disjoint windows is not touched. ∎

**One pair for all data.** Let Λ^{(1)}, Λ^{(2)}, … be these sets for all (p,L), and take the copies H_l+q_lΛ^{(l)}, q_l > 2T_{l−1}, H_l > 2q_l·max Λ^{(l)}+2T_{l−1}, T_{l−1} the largest element of the copies before. Then |r| tells whether r is a difference inside one copy, and of which one, or between two copies; in the last case r has one representation (r = H_l+q_lλ−t, 0 < t < q_l). So R ≤ 6 and K = 4 stay, and Theorem W applies. Parts (b) and (c) apply for no data. Part (a), with the ε_0 of its proof, does not apply either: for L = 2 and large p the sum is ≥ n²/1024 for every fixed K.

*Limits.* The example separates the statements, not necessarily the methods. The lower bound c for the energy decreases with the length L, and it has to: all differences inside the blocks lie among (2p)⁴ vectors, so at most 16R/θ²+1 blocks of one set can have ≥ θp² elements. For one long chain and all E with μ(E) ≥ m, m fixed, part (a) of Theorem Z may apply; this is a question on incidences of points and lines in 𝔽_p² for small pieces and is open. *Tests (both readers):* (E1)–(E3) by brute force for p ≤ 17, maxima 2 and 4; integer chains up to p = 131.
*Why two divisions into blocks are needed:* let X_y×Y_y → K and X_y×Y′_y → K′ (y ≤ N, all sets disjoint with M elements, #K = #K′ = M²) be bijective by (a,b) ↦ a−b, in any abelian group, and let R(∪X_y) ≤ R, R(∪(Y_y∪Y′_y)) ≤ R. Then N ≤ 20R. (Normalized sums g_y, h_y, h′_y; w = g_y·conj h_y and w′ = g_y·conj h′_y do not depend on y; so w·conj h′_y = w′·conj h_y. Multiply by h_y, by h′_y, and average: with V, V′ the means of |h_y|², |h′_y|² and P that of h′_y·conj h_y we get w·conj P = w′V, wV′ = w′P. ‖V−1‖, ‖V′−1‖, ‖P‖ ≤ (R/N)^{1/2}; so w = 0 outside of a set of measure ≤ 12R/N, while ‖w‖ = 1 and |w| ≤ ½(mean of |g_y|²+V).)

## 9. What is left; state of the results

*[notes_I.md, lines 429–432]*

1. **The bound Σ|c_r| ≤ ½ for the large coefficients, together with "all other negative coefficients are negligible", |g| ≤ ½ and ∫g = 0, does not exclude g = −½ on a set of positive measure** [own, complete]. Let f_0 = ½+Σ_{j≥1}(α_je_j+ᾱ_je_{−j}) be a trapezoid: 0 ≤ f_0 ≤ 1, f_0 = 0 on an arc I_0 of small length m_0 > 0, Σ_{j≥1}|α_j| < ½ (for the triangular wave |2x| the sum is ¼; a small flat part changes it little). Let E_1 be a set of small measure q_0 with |χ̂_{E_1}(r)| ≤ ϵ for r ≠ 0, ψ = χ_{E_1}−(q_0/(1−q_0))χ_{𝕋∖E_1}, K large, a(x) = Σα_je_{jK}(x), and
 g = ā+aψ (ψ replaced by a polynomial of degree < K).
 On E_1: g = 2Re a = f_0(Kx)−½ ∈ [−½,½]; outside |g| ≤ |a|/(1−q_0) ≤ ½ if q_0 is small. So |g| ≤ ½ and g = −½ on E_1∩{Kx ∈ I_0}, a set of measure ≈ q_0m_0. The negative frequencies are −jK with Σ|ĝ(−jK)| < ½; the positive ones are jK+r with |ĝ(jK+r)| = |α_jψ̂(r)| ≤ ϵ. So one needs the *localized* products G_S of Theorem X: for this g the classes r = −jK would give S_j with G_{S_j} small on E, and that is impossible.
2. **Necessary conditions for a counterexample** (from the proof of Theorem X; own, complete). For m, η > 0 and q ∈ ℕ there is δ = δ(m,η,q) > 0 such that for bad families γ_1,…,γ_n (n large) on E, μ(E) = m, and *every* S ⊂ A with ρ(S) ≥ η both functions Σ_{a∈S,b∈B,a<b}ρ(a,b)e_{a−b} and Σ_{a∈S,b∈B,a>b}ρ(a,b)e_{a−b} have L² distance ≥ δ from all polynomials with at most q terms [V4: P may be replaced by its part with frequencies of the same sign]; the same for S ⊂ B. (If the first one were δ-close to P with q terms, then ρ(S)+P+(positive frequencies) would be small on E, against Lemma J; for the second one take conjugates.) **So every part of A and of B with positive mass must be correlated with the other set on both sides of 0, and through very many differences r, each with small mass.** In particular the choice S = {a: most of the correlation of a is with b > a} must have small mass.

*[notes_I.md, line 433]*

**[SKETCH]** *(marked by the compiler: number 3 is called an observation in the notes, not a proof for other families)*

3. By 2, Theorem X (Corollaries 3, 4) and Theorem W the configurations that remain are: grids (many a, many b, all differences popular with small mass) in which A and B interleave unboundedly often **and** a block interacts with several other blocks on both sides, or at unboundedly many scales. The grids of Proposition B of T3 are of this kind (V_λ and U_λ interleave about p times); there the common product has a uniform phase. I have no construction with more than one partner set for the same block: for the quadratic families over 𝔽_p, φ+cΘ (φ, Θ quadratic forms in two variables, the multiplier e(Θ) with a uniform phase) has a sparse (one-dimensional) spectrum for at most two values of c, because det(φ+cΘ) is quadratic in c; a multiplier with values ±1 would need many c. [observation, not a proof for other families]

*[notes_I.md, line 340]*

*Status.* Found by searcher B (19:01 PT). The coordinator derived every step again (19:08 PT): Theorem X with (1)–(5) and both steps, its corollaries, Theorem W with (1)–(3) and its corollary: no gap. Lemma P and Lemma J are quoted from T3, Section 3.1 and 3.2 (read there, too). A hostile check by searcher A (19:33 PT), who derived every step again, Theorem W twice, and also Lemma P with Steps 1–3 of `paper/zygmund-union-large-sets`, found no gap. His four additions are entered in the text ([V1]–[V4]). In the text of the searcher Theorem X was called V; the name is changed here because of Theorem V in the block before.

*[notes_I.md, line 439]*

*Status.* Found by searcher A, as an answer to a question of the coordinator. The coordinator derived every step again (19:17 PT): the Key Lemma with all constants, (P), Lemma J of T3 in its version with dyadic intervals, the proofs of (a), (b), (c), and the consequences 1–4; no gap. Lemma P is quoted from T3 (it was derived again in the hostile check of the block before). A hostile check by a reader who had not seen the text before (19:57 PT), with all constants derived again and attacks by examples, found no gap; his corrections of wording are entered, his additions are at the end of this block. In the text of the searcher the theorem was called W; the name is changed because of Theorem W in the block before. T3 = `targets/union-two-spectra-3/constructor_A.md`.

*[report.md, line 229]*

*Ideas.* Take n orthonormal functions that are small on E, and let ρ be the averaged matrix of their coefficients. Up to small errors g = Σρ(a,b)e_{a−b} is −½ on E, and |g| ≤ ½. (Z) If two pairs have the same difference r, then a−a′ = b−b′ ≠ 0; by R(A), R(B) ≤ R this forces the weights ρ_a, ρ_b of popular pairs to be comparable, and there the hypothesis is used. So only r with a fixed mass can matter. For a set S ⊂ A the localized sum ρ(S)+Σ_{a∈S,b}ρ(a,b)e_{a−b} is small on E, too; if S belongs to one r₀ < 0 with a fixed mass, this sum has only one negative frequency, which Jensen's formula excludes. (W) Multiply the coefficients at a by e^{iεp(a)} and at b by e^{iεq(b)}: g = X+Y (X: frequencies > 0, Y: < 0) becomes e^{iε}X+Y and stays bounded by ½ for all ε; so |X|+|Y| ≤ ½, on E both are real, and ½+X+Ȳ, which has only frequencies ≥ 0, is small on E. (V) A graph on Y with c components whose edges have J different differences gives r(Y) ≤ c+J; so popular differences only join points to clusters of bounded size, and there Turán's lemma applies.

*[report.md, line 231]*

**Status.** *U:* searcher A; derived again by me (17:41 PT); hostile check done (17:56 PT). *V:* searcher A (18:38 PT); derived again by me; hostile check done (18:50 PT). *X, W:* searcher B (19:01 PT); derived again by me (19:08 PT); a hostile check by searcher A (19:33 PT), who derived every step again and Theorem W twice, found no gap. *Z:* searcher A; derived again by me (19:17 PT), with the project's Lemma J; no gap; a hostile check (19:57 PT) by a reader who had not seen it before found no gap, with all constants derived again.
