# maximal-lower-bound — literature check (Constructor B)

Question: is the sharpness of Lerner's one-dimensional lower bound known? The bound is
$\|Mf\|_{L^p(\mathbb R)}\ge(p/(p-1))^{1/p}\|f\|_p$ for $0\le f$, $M$ uncentered. Sharpness means $c_1(p)=p/(p-1)$, equivalently Lerner's lower operator norm $\|M\|^l_{L^p(\mathbb R)}=(p/(p-1))^{1/p}$.
Secondary items checked: non-attainment (n = 1), the diagonal-stripe reduction (n = 2), and the value of $c_2(p)$.

Evidence tags for literature statements:
- [read] means the full text, or the relevant section, was read by me.
- [abstract] means only the title and abstract were screened.
- [failed] means the source was not accessible or not located.

Mathematical claims carry the ROLES tags, as in constructor_B.md.

## Verdict

- **(V1) $c_1(p)=p/(p-1)$ (Theorem A of constructor_B.md): NEW AS FAR AS WE CAN TELL.**
  - The two primary sources state the bound without sharpness. Lerner 2010 §4 proves the bound and gives no sharpness statement [read].
  - Ivanisvili–Jaye–Nazarov 2017 explicitly ask whether $(p/(p-1))^{1/p}$ is best possible in their Corollary 1 [read]. Their Corollary 1 includes the case $n=1$.
  - No citing work (OpenAlex: 5 citing IJN, 35 citing Lerner 2010) and no other search result resolves it.
  - Automated search-result summaries asserted sharpness. They cited IJN, which does not contain any such statement (see the log).
- (V2) Non-attainment of $c_1(p)$ (constructor_B Prop 4.1): not found in the literature; NEW AS FAR AS WE CAN TELL.
  - It is close in spirit to the remark, quoted in Lerner 2010 §4, that the uncentered $M$ has no fixed points in rearrangement-invariant spaces (Martín–Soria). That remark is a different and weaker statement [read].
- (V3) Diagonal-stripe reduction $M_S[g(x+y)]=(M_Tg)(x+y)$ (constructor_B Prop 6.3): elementary; not found as such. NEW AS FAR AS WE CAN TELL, but likely folklore-level.
- (V4) The value of $c_2(p)$ (Q-b): OPEN in the literature as far as we can tell. The only results found are the bounds $p/(p-1)\le c_n(p)\le(p/(p-1))^n$. The lower bound is IJN Corollary 1 [read]; the upper bound is tensorization [proved, elementary].

## Sources checked

1. A. K. Lerner, *Some remarks on the Fefferman–Stein inequality*, J. Anal. Math. 112 (2010), 329–349, doi:10.1007/s11854-010-0032-1. [read]
   - §4, "On the lower operator norm of M", p. 9, defines $\|M\|^l_X=\inf_{\|f\|_X=1}\|Mf\|_X$.
   - From Riesz's sunrise lemma, $|\{Mf>\alpha\}|\ge\frac1\alpha\int_{\{|f|>\alpha\}}|f|$, it derives $\|M\|^l_{L^p(\mathbb R)}\ge(p/(p-1))^{1/p}>1$.
   - No sharpness claim or question. The rest of §4 concerns Banach function spaces with $\|M\|^l_X=1$.
2. P. Ivanisvili, B. Jaye, F. Nazarov, *Lower bounds for uncentered maximal functions in any dimension*, IMRN 2017, no. 8, 2464–2479, arXiv:1602.05895. [read: full TeX, data/src/P107/main.tex]
   - Theorem 1 (Besicovitch constant), Theorem 2 ($\lambda$-dense families), Corollary 1 (parallelepipeds, constant $(p/(p-1))^{1/p}$), Remark 1 (Lerner's sunrise argument).
   - Explicit question: "We wonder if the constant $(p/(p-1))^{1/p}$ is the best possible in Corollary 1".
3. P. Ivanisvili, B. Jaye, F. Nazarov, *Lerner's inequality in arbitrary dimension*, poster, 2013. [failed: the host returns a bot-protection page] According to NOTE §1, it asks the same question for the real line and then for parallelepipeds.
4. P. Ivanisvili, S. Zbarsky, *Centered Hardy–Littlewood maximal operator on the real line: lower bounds*, C. R. Math. Acad. Sci. Paris 357 (2019), no. 4, 339–344, arXiv:1807.04399. [read: source] Centered operator, a different constant; no statement on the uncentered sharpness.
5. S. Zbarsky, *Lower bounds and fixed points for the centered Hardy–Littlewood maximal operator*, J. Geom. Anal. 31 (2021) 817–824, arXiv:1908.08487. [read: source] Centered operator only.
6. F. J. Pérez Lázaro, *Lower bounds for the centered Hardy–Littlewood maximal operator on the real line*, J. Math. Anal. Appl. 486 (2020) 123928, arXiv:1908.08425. [read: source] Centered operator only.
7. W.-Y. Pan, X.-H. Dong, *Lower bounds for uncentered maximal functions on metric measure space*, arXiv:2210.00526 (2022). [read: source] Extends Lerner/IJN-type lower bounds to metric measure spaces; no sharpness on $\mathbb R$.
8. W.-Y. Pan, *Fixed points of the uncentered Hardy–Littlewood maximal operator*, arXiv:2211.15147 (2022). [read: source] Fixed points, i.e. ratio 1; not the sharp constant.
9. A. K. Lerner, *On an improved restricted reverse weak-type bound for the maximal operator*, Bull. London Math. Soc. 58 (2026), no. 6, doi:10.1112/blms.70419, arXiv:2601.19272. [read: source]
   - Studies a restricted reverse weak-type ("lower Tauberian") constant $C_n(\lambda)$ for sets in a cube.
   - This is a different quantity; it does not give the $L^p$ sharpness.
10. A. D. Melas, E. N. Nikolidakis, Th. Stavropoulos, *Sharp local lower $L^p$-bounds for dyadic-like maximal operators*, Proc. Amer. Math. Soc. 141 (2013), no. 9, 3171–3181, doi:10.1090/s0002-9939-2013-11789-2. [abstract]
    - Sharp lower bounds for the localized dyadic or tree maximal operator, given local $L^1$ and $L^p$ norms.
    - Dyadic families, not all intervals. IJN §1.2 presents this Bellman approach.
11. A. D. Melas, E. N. Nikolidakis, *Local lower norm estimates for dyadic maximal operators and related Bellman functions*, J. Geom. Anal. (2017), doi:10.1007/s12220-016-9746-3. [abstract: title only] Dyadic setting.
12. A. D. Melas, *The best constant for the centered Hardy–Littlewood maximal inequality*, Ann. of Math. 157 (2003). [abstract] Weak (1,1) constant of the centered operator; not relevant.
13. Bernal (one-dimensional maximal function, 1989). [failed: not located in OpenAlex or arXiv searches; content not verified]
14. Aldaz (and Aldaz–Pérez Lázaro) papers found: regularity and variation of the 1D maximal function, and the centered constant for radial decreasing functions (Math. Inequal. Appl. 2011). [abstract] None concerns lower $L^p$ bounds for the uncentered operator.
15. S.-Y. Liao, J. Madrid, E. Palsson, J. Weigt, *Sharp higher order regularity of discrete maximal functions*, arXiv:2607.10753 (2026, unrefereed). [read: Theorem on $C_{0,p}$]
    - For indicators on $\mathbb Z$ the UPPER constant is $\sup\|M\chi_S\|_p/\|\chi_S\|_p=((p+1)/(p-1))^{1/p}$, extremized by intervals.
    - Not the lower constant. It is consistent with constructor_B §5: a single interval gives $(p+1)/(p-1)$.
16. J. Madrid, *The norm of the centered Hardy–Littlewood maximal operator*, arXiv:2609.12440 (2026, unrefereed), and *On $L^p$ norms of maximal operators* (2026, unrefereed). [abstract and introduction] Exact UPPER norms equal to $p/(p-1)$ for centered and semigroup maximal operators; not lower bounds.

## Query log

- **OpenAlex citing works.**
  - `filter=cites:W2277224243` (IJN): count 5, namely [4], [5], [6], [9], and an Orlicz/grand-Lebesgue preprint (2017, abstract screened, irrelevant).
  - `filter=cites:W1970506216` (Lerner 2010): count 35, all titles screened. The lower-bound line is [2], [4], [5], [6], [7]. The rest concern Fefferman–Stein/$C_p$, Banach function spaces, Morrey spaces and weights. Abstracts screened for 5 possibly related ones (2017 Ostrovsky–Sirota; 2022 Domínguez–Tikhonov; 2025 and 2026 Lerner; 2026 Kovač): none relevant.
- **OpenAlex keyword searches** (`search=`): "sharp lower bound uncentered maximal function"; "lower L^p bound Hardy-Littlewood maximal operator real line sharp"; "reverse inequality maximal function L^p sharp constant"; "lower bounds strong maximal function"; "lower operator norm maximal operator"; "Bernal note one-dimensional maximal function"; "Aldaz remarks Hardy-Littlewood maximal function"; "Melas best constant centered..."; "Grafakos Montgomery-Smith best constants uncentred maximal functions". Only [2], [7], [10], [11] are on-topic, and none gives sharpness.
- **arXiv API.**
  - `abs:"maximal" AND abs:"lower bound" AND abs:"uncentered"` gave 2611.15377 (sharp variation/$L^p$ inequalities on finite graphs, centered and fractional) and 2607.10753 = [15].
  - `abs:"Lerner" AND abs:"maximal" AND abs:"lower"` gave 2611.39524 (matrix-weighted Christ–Goldberg operator).
  - `abs:"lower operator norm"` gave no results.
  - `abs:"strong maximal" AND abs:"lower bound"` gave 2612.04645 (weights, iterates of $M_S$) and 2104.03497 (weak $L\log L$ constants of $M_S$).
  - All abstracts were read; none is relevant to $c_1$ or $c_2$.
- **Semantic Scholar citation lists** for IJN and Lerner 2010, earlier in the session: same set as OpenAlex, nothing new.
- **Web searches.** Verbatim queries from the later part of the session:
  - `"Lerner's inequality" maximal function "arbitrary dimension" Ivanisvili Jaye Nazarov poster sharp constant real line`
  - `mathoverflow lower bound "maximal function" "L^p" norm "from below" uncentered "p/(p-1)" extremal Cantor set indicator`
  - Earlier searches on the sharpness of Lerner's inequality and lower bounds for maximal functions were also run; their exact strings were not retained after a context reset.
  - Results: [2] (arXiv and IMRN pages), the 2013 poster [3], a talk listing (Ohio River Analysis Meeting 2015, title only), a dyadic-maximal thesis page, and unrelated items.
  - **Unsupported automated summaries** [failed as evidence]: three search-result summaries claimed that the constant is "best possible", once in the garbled form "(p/(p−1))^{1/n}", and once that "an extremal example is an indicator of a suitable Cantor-type set".
  - Each cited [2] as its source. I read [2] in full: it poses sharpness as an open question and contains no extremal example. The Cantor-set phrase echoes my own query terms. These summaries are disregarded.
- **Not accessible:** the 2013 poster PDF [3] (bot wall). Bernal 1989 [13] was not located.

## Bottom line
No source found proves or claims $c_1(p)=p/(p-1)$. The question appears explicitly open in IJN (2016/2017) and implicitly in the 2013 poster, and nothing among the 40 citing works resolves it. **Verdict for the n = 1 sharpness: NEW AS FAR AS WE CAN TELL.** The n = 2 value remains open; constructor_B §6 gives a reduction and numerical evidence for $c_2(p)=p/(p-1)$.
