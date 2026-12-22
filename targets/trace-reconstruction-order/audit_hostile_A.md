Curated by Paata Ivanisvili

# Hostile audit A — target `trace-reconstruction-order` (N203, statistics of bounded size)

22 December 2026. Started 06:10 PT; first version 06:39 PT; final version 06:40 PT.

**Audited version:** `constructor_A.md`, md5 **53b751402e1bcd5a3c87364a9fe8fcd6** (frozen 06:12 PT, the md5 in `MAIN_READY.txt`), and `blind_statements_A.md`, md5 ba3a149f19596c614660fb56e1914933. The task named md5 91a15708…; the author edited the file after that. I read the version of 06:10 PT (md5 c76f456e…) completely and compared it with the frozen one: only Corollary 2(c), its three-line proof and parts of Sections 7 and 9 were added. The proofs of Theorem 1, Corollary 2(a),(b) and Proposition 3 are the same in both.
**Not opened:** `blind_hints_A.md` and any blind reconstruction. (`SKETCH.md` was read after the proof check.)

Notation as in the target: q ∈ (0,1) fixed, p = 1−q, Y(x) the padded trace. UB1, QLB, BVW are the three unrefereed texts of 2026 on the sheet.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Theorem 1 (functions of at most k letters of the trace, k ≤ log n/(50 log log n)) | **VALID WITH FIXES** (one missing hypothesis in the text of Lemma 4.9; the proof uses it and nothing else changes) |
| Theorem 1' (bounded functions of degree at most k) | **VALID** |
| Corollary 2 (a), (b), (c) | **VALID** |
| Remark 2' (the literal goal follows from QLB) | **VALID**, conditional on QLB |
| Proposition 3 | **VALID**, elementary |
| Sections 5.2, 5.3 | analysis and heuristics, marked as such; not for the sheet |
| Claim "settles the goal of Chen–De–Lee–Servedio" | **correct**; exact wording in Section 4 |
| Proposed sheet text | needs the wording fixes S1–S5 (Section 6) |

**Novelty:** Theorem 1 for k ≥ 2, Theorem 1' and Corollary 2 are new as far as I can tell. For k = 1 a stronger bound is known.

**Bearing on the sheet:** the result says nothing about T(n) for unrestricted estimators. It extends Theorem 2 of the source paper (Nazarov–Peres: one output bit) to k output bits. So "partial" is justified, if the first line says that only a restricted class of estimators is meant.

## 2. The proof of Theorem 1, checked line by line

- **Lemma 4.1.** The law of the retained places does not depend on x; the events E_h(a) partition the space. h = 0, h = k and s_h beyond the end of the trace are covered.
- **Lemma 4.2.** (a) The ratio l q/(l−m+1) is nonincreasing. (b) |φ|^{−2} = 1+4q sin²(θ/2)/p²; the constant c_p is right. (c) i pieces of size ≥ m/(2i), each unimodal; needs i ≤ m. (d) needs i ≤ m/2 and m ≥ 2; ⌊m/2⌋ ≥ m/3.
- **Lemma 4.3.** ΔΦ(a) = ν_c(n−1−a), also for n−1−a ≤ 1 (this is where c ≥ 2 enters).
- **Lemma 4.4.** log₂L ≤ 3.5 log₂(4s), so the exponent is ≤ s+3.5s²log₂(4s) < L. Correct for every s ≥ 1.
- **Lemma 4.5.** Newton's formula with remainder and the summation identity are right.
- **Lemma 4.6, (4.1).** Correct; t² = 1 makes every F_I affine in t.
- **Lemma 4.7.** An odd vertex that is not a singleton has at least two active children, and active children are odd. So fewer than 2^b letters force a singleton. The offsets of inactive children do not occur in the term: this is what makes the shift harmless.
- **Lemma 4.8.** At most k steps shorter than m_0; independence after the place r_{s} of the first point of C; Chernoff with Dp ≥ 3.5km_0.
- **Lemma 4.9.** Correct for configurations with offset c_V ∈ [0,L). The statement omits this (fix E1). The others contribute 0, because σ(c_V) = 0; the text says so only later. S_b+D_0 ≤ n/3+n/24.
- **Lemma 4.10.** The points of C stay within D_0 ≤ KS²/4 of V, so in I. Positive weight before and after the shift keeps the distance ≥ m_0 ≥ 2S to the neighbours, so no word of length S is shared. All levels are covered: above j nothing changes, below j the group moves by whole words.
- **Lemma 4.11.** Tuple and offset are determined by a. The evaluation points are different letters of U_b shifted by a constant, so their sum is at most a full ℓ¹ norm. In (R1) the sum over a_+ comes before the sum over w; the remaining weights sum to ≤ 1. In (R2) one factor is taken in ℓ^∞. All orders are ≤ s ≤ m_0/2.
- **Section 4.7.** 2^b−1 ≤ 2k; K ≥ (log n)^{25}/18; L ≤ K; S_b ≤ n/3; (P1)–(P3); E ≤ Le^{−s} with base exactly 1/e; at most 12^{kb} pairs (shape, term). The final step with N = n^{1/(42k)} is right.

**Theorem 1'.** The expansion in products of indicators 1[Y_s = 1], 1[Y_s = ⊥] is unique, the coefficients are at most 2^{|U|}, and they vanish for |U| > k. The sum of their moduli is ≤ (8n)^k. Correct. It needs |f| ≤ 1 on all of {0,1,⊥}^n, not only on possible traces. This holds for the zero-padded polynomials and for the test T(U) of UB1.

**Corollary 2, Remark 2', Proposition 3.** Correct. In Remark 2' Hoeffding's inequality and the union bound over (3n)^r indicators give error probability ≤ 2e^{−6}.

## 3. The attack points

| Point | Result |
|---|---|
| Uniformity in k | n_0(q) does not depend on k: k enters through pK/k ≥ p(log n)^{24}/18 and the loss exp(Ck log(2k+2)) ≤ exp(O(log n)). n_0(q) is astronomically large (with the constants of the proof, for q = 1/2 and k near the maximum, about log n > 3·10⁵); for fixed k the precise form is useful much earlier |
| Places arbitrary, not consecutive | yes: clusters are defined by s_{i+1}−s_i < m_0 only; every pattern of distances is treated |
| Blank symbol | the only new factor is the binomial tail Φ_h; if it lies in the cluster, the weight is ≤ exp(−pn/10). Zero padding is a special case |
| Existence argument | pigeonhole for sums of powers; no complex analysis. The words are explicit up to the sign sequence |
| Words depend on k and n | yes; stated correctly |
| f of size exactly k, less than k, k = 1, equal words | fine; dummy coordinates; for k = 1 one gets exp(−c n^{1/3}(log n)^{−2/3}), consistent with the known upper bound exp(O(n^{1/3})) for such estimators |
| Conflict with known algorithms | none: single-letter statistics work with accuracy exp(−Cn^{1/3}); BVW and UB1 use polylogarithmically many letters, where the theorem gives nothing |

## 4. The goal of Chen–De–Lee–Servedio

arXiv:2407.11177v1, Section 1.3, and the published version (LIPIcs 317, 52:1–52:24), both opened. After general SQ lower bounds are called "quite challenging" to prove, the text says: "As a concrete first goal along these lines, … A size-s SQ is an SQ which asks for the expected value of some s-junta function … of a random trace y, but unlike an ℓ-local SQ the input bits of the junta do not need to form a consecutive block of positions in y. … Even the following goal appears to be quite challenging: Show that any SQ algorithm for the worst-case trace reconstruction problem that makes only size-2 queries must have tolerance τ = 1/n^{ω(1)}." Traces are padded with zeros there (footnote 1), and the deletion rate is an arbitrary constant.

Corollary 2(a) proves this with exp(−n^{1/14}), for every fixed q. The definitions agree. QLB already implies the literal goal (Remark 2'), but nobody seems to have said so.

## 5. Is it known?

- **Nazarov–Peres, Theorem 2** (Theorem 1.2 of arXiv v1, opened): for every single place j, the laws of T copies of the j-th output bit differ by at most T·exp(−cn^{1/3}). **De–O'Donnell–Servedio, Theorem 1.2:** the same for mean-based algorithms. This is k = 1.
- **Chen–De–Lee–Servedio; Cheng–Grigorescu–Li–Sudan–Zhu** (arXiv:2308.14993): *consecutive* letters, bound exp(−Ω̃(n^{1/5})) for blocks of length up to about n^{1/5}. For consecutive letters this is stronger than Theorem 1; for arbitrary places they prove nothing (their Claim 24 concerns random words and gives only O(ℓ/√n)).
- **Holden–Lyons; Chase; QLB:** lower bounds for all estimators, n^{3/2} and n^{c log log n}. They give accuracy n^{−c log log n} at best, not exp(−n^{c}).
- **BVW** (Section 1.2, opened): recalls the local bound and says that its own queries "could be anywhere, and not consecutive"; no lower bound for them. **QLB** (Section 1.1, opened): cites the local bound; nothing on k letters. **UB1:** nothing.
- **Searches** (22 December 2026): 22 arXiv queries (trace reconstruction, deletion channel, statistical queries, k-mers, decks, low-degree tests, separating words), the works citing Chen–De–Lee–Servedio in OpenAlex (5) and Semantic Scholar (4), and those citing BVW. No bound for statistics of k letters at arbitrary places.

Proposition 3 is the usual phase argument for homometric sets with one extra moment; no novelty is claimed, rightly.

The mechanism (tree of scales, sign patterns with vanishing moments, forced binary tree) is that of QLB. New are the reduction to a random walk independent of x, the groups of places that are shifted together, and that the channel itself supplies the hidden shifts.

## 6. Required fixes

**In `constructor_A.md` (as errata):**
- **E1.** Lemma 4.9, first sentence: "If a is in the class **with c_V(a) ∈ [0,L)**, a not in B, then 0 is not in C."

**In the sheet text:**
- **S1.** For k = 1 say that a stronger bound, exp(−cn^{1/3}), is known. "This is the known bound" is wrong for the displayed exponent 1/7.
- **S2.** First line: a restricted class of estimators; nothing new on T(n).
- **S3.** In (c) say that the statistic may depend on the pair, and that the values of f are bounded by 1 on all of {0,1,⊥}^n.
- **S4.** State the consequence for numbers of traces, which is what the sheet asks for, and compare with Theorem 2 of the source.
- **S5.** Remove project language ("junta", "hiding gadgets", "not yet audited", file names in running text). Do not put Proposition 3 or Sections 5.2–5.3 on the sheet.

## 7. Accepted wording

Head of the sheet:

```latex
\textbf{Our progress:} verified (passed hostile audit and blind reconstruction) --- partial result for a restricted class of estimators; nothing
new on the order of $T(n)$ itself. For fixed $q$ and $1\le k\le\log n/(50\log\log n)$ there are two different words of length $n$ such that no
function of $k$ letters of the trace, at arbitrary places, has expectations that differ by more than $\exp(-n^{1/(7k)})$. This extends the lower
bound of \cite{NP} for single letters, and for $k=2$ it proves, in a strong form, a statement that was posed as a goal in \cite{CDLS}.
```

New first subsection of "Our progress":

```latex
\subsection*{A restricted class: statistics of few letters of the trace}
Let $Y(x)=(Y_1,\dots,Y_n)$ be the trace of $x\in\{0,1\}^n$, continued by a blank symbol $\perp$ up to the length $n$. By \cite[Theorem~2]{NP}
there are, for every $n$, two words that cannot be told apart by means of a single letter $Y_s$, unless one has $\exp(cn^{1/3})$ traces.

\begin{theorem*}
For every $q\in(0,1)$ there is $n_0(q)$ such that for all $n\ge n_0(q)$ and $1\le k\le\frac{\log n}{50\log\log n}$ there are words $x\ne y$ in
$\{0,1\}^n$ with the following properties.
\begin{enumerate}
\item[(1)] $|\E f(Y(x))-\E f(Y(y))|\le\exp(-n^{1/(7k)})$ for every $f\colon\{0,1,\perp\}^n\to[-1,1]$ that depends on at most $k$ coordinates.
\item[(2)] $|\E f(Y(x))-\E f(Y(y))|\le\exp(-n^{1/(8k)})$ for every $f\colon\{0,1,\perp\}^n\to[-1,1]$ that is a sum of functions each of which
depends on at most $k$ coordinates.
\end{enumerate}
\end{theorem*}

\noindent The coordinates are arbitrary; they need not be consecutive. \emph{Consequences.}
\begin{itemize}
\item[(a)] For all $s_1<\dots<s_k$ the laws of $T$ independent copies of $(Y_{s_1},\dots,Y_{s_k})$ for $x$ and for $y$ have total variation
distance at most $T\exp(-n^{1/(7k)})$. So an estimator that uses only $k$ fixed places of the traces needs at least $(1-2\delta)\exp(n^{1/(7k)})$
traces.
\item[(b)] An algorithm that learns about $x$ only through approximate values of $\E f(Y(x))$, for functions $f$ of at most $k$ coordinates
(\emph{statistical queries of size $k$}), must use an accuracy below $\exp(-n^{1/(7k)})$; for $k=2$ below $\exp(-n^{1/14})$. Chen, De, Lee
and Servedio \cite[Section~1.3]{CDLS} had posed as a goal to show that for $k=2$ the accuracy must be $n^{-\omega(1)}$.
\item[(c)] Let $n\ge n_0(q)$, and suppose that for some $A\ge1$ and for every pair $x\ne y$ in $\{0,1\}^n$ there is a function $f$ as in (2), which may depend on the pair, with
$|\E f(Y(x))-\E f(Y(y))|\ge\exp(-(\log n)^A)$. Then $k\ge\min\bigl\{\frac{\log n}{8A\log\log n},\frac{\log n}{50\log\log n}\bigr\}$. The upper
bound of \cite{UB1} rests on such functions with $k=O((\log n)^3)$ for fixed $q$.
\end{itemize}

\noindent\emph{Main ideas of the proof.} The $s$-th letter of the trace is the letter of $x$ at the place $r_s$, and $r_1<r_2<\dots$ is a random
walk whose steps have a geometric law; it does not depend on $x$. So $\E f(Y(x))$ is a sum over places $a_1<\dots<a_k$ of the values of $f$ at
$x_{a_1},\dots,x_{a_k}$, with weights $\prod_i\nu_{s_i-s_{i-1}}(a_i-a_{i-1})$, where $\nu_m$ is the law of the sum of $m$ steps. (If a place lies
beyond the end of $x$, a binomial probability appears instead.)
\begin{itemize}
\item \emph{Words.} Let $b=\lceil\log_2(k+1)\rceil$. By the pigeonhole principle there is $\sigma\in\{-1,0,1\}^L$, $\sigma\ne0$,
$L=O(s^2\log s)$, that is orthogonal to all polynomials of degree less than $s$. Put $U_0^+=0$ and $U_0^-=1$, and let $S_{j-1}$ be the length
of $U_{j-1}^\pm$. The word $U_j^\pm$ consists of $KS_{j-1}$ copies of $U_{j-1}^+$, of the words $U_{j-1}^{\pm\sigma_c}$, $0\le c<L$ (with
$U_{j-1}^+$ if $\sigma_c=0$), and again of $KS_{j-1}$ copies of $U_{j-1}^+$. The words $x$ and $y$ are $U_b^+$ and $U_b^-$, filled up with
zeros. Here $K$ is about $n^{1/(2^b-1)}$, and $s$ is about $(K/k)^{1/3}(\log n)^{-2/3}$.
\item \emph{Expansion.} Expand the difference of $x_{a_1}\cdots x_{a_h}$ and $y_{a_1}\cdots y_{a_h}$ along the tree of the words that contain
these places. As in \cite{QLB}, only terms with an odd number of signs at the root remain. If at every vertex with an odd number of signs at
least two subwords entered with an odd number, then there would be at least $2^b>k$ letters. So every term has a vertex at which only one
subword $V$ enters in this way, and it enters through a single factor $\sigma_c$, where $c$ is the number of $V$ in the middle part.
\item \emph{Cancellation.} Let $S$ be the length of $V$. Take the places in $V$ together with all places that are connected with them by
steps with $s_{i+1}-s_i<m_0$, where $m_0$ is about $pKS^2/(16k)$, and move this group by multiples of $S$. Outside an event of probability
$e^{-km_0/2}$ this changes only $c$. As a function of the position of the group, the weight is a product of two laws $\nu_m$ with
$m\ge m_0$ (at the end of the walk: of one such law and, possibly, a binomial tail). Its differences of order $s$ with step $S$ are smaller by a factor
$(CS\sqrt{s/m_0})^s$. So the sum over $c$ is at most $n(CLS/\sqrt{sm_0})^s\le n\,e^{-s}$. This gives (1). For (2) one expands $f$ in products
of at most $k$ indicator functions; the coefficients are at most $2^k$.
\end{itemize}

\noindent\emph{Credits.} For $k=1$ a stronger bound, $\exp(-cn^{1/3})$, is known \cite{NP,DOS}. For $k$ \emph{consecutive} letters, up to
$k=n^{1/5-o(1)}$, the bound $\exp(-n^{1/5-o(1)})$ is known \cite{CDLS}. For arbitrary places and $k\ge2$ the theorem is new as far as we can
tell. The lower bound of \cite{QLB} implies, for fixed $k$, an accuracy of $n^{-c\log\log n}$ in (b). The cancellation along a tree of scales is
modelled on \cite{QLB}; here the deletions themselves produce the random shifts, and \cite{QLB} is not used.

\noindent\emph{What remains open here.} The right order for fixed $k\ge2$; single letters suffice with the accuracy $\exp(-Cn^{1/3})$
\cite{NP}. The least $k$ for which statistics of $k$ letters suffice with a quasipolynomial accuracy: it lies between $c\log n/\log\log n$ and
$O((\log n)^3)$, the latter by \cite{UB1}.
```

Bullet "Restricted models" in Section "Previous results": "Chen–De–Lee–Servedio \cite{CDLS}: statistical queries on blocks of about n^{1/5} consecutive letters need accuracy exp(−Ω̃(n^{1/5})), and this is sharp." Reference: RANDOM 2024, LIPIcs 317, 52:1–52:24, DOI 10.4230/LIPIcs.APPROX/RANDOM.2024.52; arXiv:2407.11177.

Do not write "progress on T(n)", "all estimators", or "lower bound for trace reconstruction" without the restriction.

## 8. Improvement (mine; not checked by anybody else): the length and k letters of each trace

**Proposition A.** Let q be fixed, n ≥ n_1(q), 1 ≤ k ≤ log n/(50 log log n), and let x, y be the words of Theorem 1. Let f be a function of the trace with values in [−1,1] that can be evaluated by reading first the length M of the trace and then at most k of its letters. The places may be counted from the beginning or from the end, and each may depend on what was read before. Then |E f(trace of x) − E f(trace of y)| ≤ exp(−n^{1/(7k)}).

**Corollary B.** Suppose that an estimator uses the lengths of all T traces and reads at most k letters of each trace, chosen adaptively and in any order. If it recovers every x ∈ {0,1}^n with probability at least 1−δ, then T ≥ (1−2δ)·exp(n^{1/(7k)}).

*Proof of B from A.* Replace the traces of x by traces of y one after another. Fix the random bits of the estimator and all traces except the t-th one. Then the indicator of the output "x" is, as a function of the t-th trace, of the kind considered in A. So each replacement changes the probability of this output by at most ε = exp(−n^{1/(7k)}), and 1−2δ ≤ Tε. ∎

*Proof of A.* (1) *Reduction.* On {M = m} the function f is given by a decision tree of depth ≤ k in the letters at the places 1,…,m. It has at most 2^k leaves, and each leaf is a product of at most k factors Y_s or 1−Y_s. So f = Σ_U c_U Π_{s∈U} Y_s on {M = m}, with |U| ≤ k and Σ|c_U| ≤ 4^k. The term U = ∅ cancels, because M has the same law for x and y. It remains to bound, for U = {s_1 < … < s_h} ⊂ {1,…,m}, 1 ≤ h ≤ k, the difference D_m(U) of E[1{M = m}Y_{s_1}⋯Y_{s_h}] for x and y.

(2) *Weights.* With β_N the law of Bin(N,p), P(r_{s_i} = a_i for i ≤ h, M = m) = Π_i ν_{s_i−s_{i−1}}(a_i−a_{i−1}) · β_{n−1−a_h}(m−s_h). So D_m(U) is as in Section 4.5 with T = {1,…,h}, but with the factor β in place of Φ_h.

(3) *Changes in Section 4.6.* The clusters are formed in {0,…,h}; there is no virtual end. Lemmas 4.8, 4.10 and the first part of 4.9 stay the same. In Lemma 4.11, case (R1), β ≤ 1 belongs to W_3. If the cluster contains h, then R(w) = β_{n−1−w}(r) with r = m−s_h, and one needs

> (★) |Δ_S^i R(w)| ≤ (4C_pS√(i/n))^i for 1 ≤ i ≤ s, whenever w, w+S, …, w+iS lie in [0,S_b).

This is enough, because in the lemma all places of a_h that occur lie in the block I. For (★) put N = n−1−w. Since β_{N−tS} = β_{N−iS} * β_S^{*(i−t)}, the difference Δ_S^i R(w) is the value at r of β_{N−iS} * (δ_0−β_S)^{*i}. Here N−iS ≥ n−1−S_b ≥ n/2; split it into i integers N_l ≥ n/(4i). As β_{N_l} is unimodal, ‖β_{N_l} * (δ_0−β_S)‖_1 ≤ Σ_r β_S(r)·2r·max β_{N_l} = 2pS·max β_{N_l}. From |q+pe^{iθ}|² = 1−4pq sin²(θ/2) ≤ exp(−4pqθ²/π²) we get max β_N ≤ ½(π/(2pqN))^{1/2}. So each of the i factors is at most S(2πpi/(qn))^{1/2}. This is at most 4C_pS√(i/n), because 16C_p² = 2π(p²+4q)/q and p²+4q−p = q(4−p) ≥ 0. Hence the words, the parameters and the bound of Lemma 4.11 do not change.

(4) *End.* As in Section 4.7, |D_m(U)| ≤ 4·12^{kb} n e^{−s}. With the factor 4^k and the sum over the at most n+1 values of m the loss is exp(Ck log(2k+2) + 3 log n + C) instead of exp(Ck log(2k+2) + 2 log n + 1). The last lines of Section 4.7 still give exp(−n^{1/(7k)}), since (log n)^7 is larger than this exponent. ∎

So an estimator with T = exp((log n)^A) traces must read more than about log n/(7A log log n) letters of some trace, even if the lengths are given. After a second check this should replace consequence (a) on the sheet:

```latex
\item[(a)] An estimator that uses the lengths of all $T$ traces and reads at most $k$ letters of each trace (at places that may be chosen
adaptively, and counted from either end) needs $T\ge(1-2\delta)\exp(n^{1/(7k)})$ traces. So with $T\le\exp((\log n)^A)$ traces, $A\ge1$, at least
$\min\bigl\{\frac{\log n}{7A\log\log n},\frac{\log n}{50\log\log n}\bigr\}$ letters of some trace must be read, up to a factor $1+o(1)$.
```

and this sentence should be added at the end of the item "Cancellation":

```latex
For~(a), let the length $m$ of the trace be given. Then the last factor of the weight is the probability that exactly $m-s_k$ of the letters
of $x$ after the place $a_k$ are kept. It is as smooth in $a_k$ as the laws $\nu_{m'}$ with $m'\ge m_0$, so the bound stays true. A function that
is computed by reading at most $k$ letters one after another is a combination of products of at most $k$ letters, with coefficients whose moduli
have the sum at most $4^k$. Finally one replaces the $T$ traces of $x$ by traces of $y$, one at a time.
```

## 9. Numerics (evidence only)

- `check_core.cpp`: two-scale words, k = 3, all configurations, for the weights of Theorem 1 and for those of Proposition A. 1.0·10⁸ configurations with positive weight, 4.9·10⁸ odd terms, 2.4·10⁸ shifts. No violation of Lemmas 4.6, 4.7, 4.9 (with E1), 4.10, 4.11. The identity (4.2) holds up to 2·10^{−16}. The class sums are at most 1.2 % of the bound in Lemma 4.11; in (★) the largest ratio is 0.21.
- `check_estimates.py`: Lemmas 4.2, 4.3, 4.5 for many p, m, S, i (largest ratios 0.63, 0.44, 0.36, 0.16, 0.5); the counting in Lemma 4.4 for s ≤ 3000; the parameters of Section 4.7 for log n up to 10^{12}.
- `check_threshold.py`: largest differences of statistics of 1, 2, 3 and 4 letters over a grid of places, p = 1/2. For one-scale words 2 letters already see a difference of order n^{−1/2}. For two-scale words with two vanishing moments and K = 8, 16, 32, 64 (n up to 2.2 million), the ratio to 4 letters falls from 8.3 to 2.6 for 2 letters and from 1.3 to 0.14 for 3 letters. This fits the threshold 2^b. With four vanishing moments the asymptotic range K ≫ L² is out of reach, and the rows allow no conclusion.
- `check_prop3.py`: Proposition 3 by exhaustion for all sequences of length ≤ 12; decision trees of depth k have degree ≤ k.
