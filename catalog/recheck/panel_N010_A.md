Curated by Paata Ivanisvili

# Panel member A: N010 (characterize the measures that embed analytic vector functions)

29 December 2026, PT. Started 20:02; own first opinion 20:06, before any panel report was opened; final 20:11. Reports of B and C not opened. No earlier panel voted on N010.

## Vote: STAYS HALF (about 75 to 25)

**Status sentence.** "Partial. With constants independent of dim H, μ embeds the analytic functions if and only if m_μ ≤ Ψ′*Ψ′ for some bounded analytic Ψ (antianalytic functions: antianalytic Ψ). This is an abstract characterization. A condition on μ of the kind of Carleson's is not known; symmetric conditions and tests on small fixed families lose a factor log² d."

**What the authors ask.** An open-ended question, item 4 of "Open questions" (final text, Treil's page, p. 6): "How can one characterize measures, which provide an embedding for analytic vector valued functions only?"

## Word by word

- *"only"*: item 3 asks for a measure that embeds analytic but not antianalytic functions; item 4 asks to describe such measures. The restatement on the sheet drops "only". This is harmless, since the antianalytic embedding of μ is the analytic one of its mirror image, but the sheet should say it.
- *"characterize"*: what the authors count as an answer stands in their introduction. Theorem A: bounded if and only if μ(Q_J) ≤ C|J|. Corollary B: if and only if bounded on the functions χ_J. So: a condition on μ, or a test on fixed functions.
- *"checkable"* is our word. I do not use it.

## Reasons

1. Theorem 1 is a true "if and only if" and shows how analytic and antianalytic functions differ. But it moves the question to the existence of Ψ or φ, and for discrete μ this existence is the embedding again (a Pick matrix; the sheet says so).
2. The authors had such a criterion in substance when they asked. Treil knew since 1989 that these embeddings are Hankel operators (he refers to it in arXiv:1201.0063, Section 3.1), and Page's theorem (1970) then gives the bounded function. So they wanted something else. (c) and (d) are new, but of the same kind.
3. Specialists who know this still call the question open: Rydhe 2018 ("It is of interest to characterize the class of measures μ …"), and for the bidisc, a special case, Chalmoukis and Dayan 2025 ("a complete characterization … has yet to emerge"). I checked both quotations.
4. Theorems 2–4 exclude some types of conditions, not all. Tests on functions that depend on μ remain possible.

## Comparison (read after my first opinion)

N013: a criterion "by an analytic matrix function" was not enough; missing were "testing conditions instead of the existence of an analytic function". N054: limit theorems with "if and only if" were not enough. (Two N054 readers cite N010 as partial. That is no evidence, since no panel had decided it.) N019 ("how one can bump …") is green, but there the answer is a condition on the measures themselves.

## Strongest objection against my vote

The source names no type of characterization, and Theorem 1 is one, in every dimension. Rydhe himself calls the descriptions of Nehari–Page type "characterizations … of an abstract nature". That something concrete is missing is our text (rule 2). My reply: reasons 2 and 3 are not our text.

## The smallest theorem that would change my vote

*For every scalar matrix b there is an explicit μ_b with c‖b‖² ≤ C(μ_b) ≤ C‖b‖², where ‖b‖ is the norm on ℓ² and c, C are absolute.*

A criterion for embedding measures would then decide by the entries which matrices are bounded, and nobody expects a simple rule for that. The question would be settled like a "wild" classification problem: abstractly yes, concretely no. With this on the sheet, checked, I would vote GREEN (about 65 to 35).

It seems to be true and short (my remark, checked by nobody else). Let b be strictly lower triangular; any finite matrix fits into a lower left corner, and infinite ones are treated by direct sums of finite sections. Put n_j = 16^j, ρ_l = exp(−16^(1/2−l)), W_l(ζ)x = Σ_{j<l} b_lj ζ^(−n_j) x_j, and μ_b = Σ_l W_l*W_l dm on the circles |z| = ρ_l. (For b_lj = 1/(l−j) this is in essence the measure of Theorem 3.) By Parseval C(μ_b) = sup_m ‖A_m‖², where A_m has the entries b_lj ρ_l^(m+n_j), and 0 if m+n_j < 0. Here ‖A_m‖ ≤ e^(1/4)‖A_0‖, and b − A_0 is a combination of the diagonals of b with coefficients of sum < 0.24. So 0.76‖b‖ ≤ ‖A_0‖ ≤ 1.24‖b‖. Numerically C(μ_b)/‖b‖² was between 0.74 and 1.02 for 300 matrices.

A positive alternative, probably much harder: a testing theorem with one explicit test function, built from μ, for each box and each vector.

## For the sheet

The open item there, "a condition on μ itself that can be tested", is not definite. The norm of the block matrix (∫ z^j z̄^k dμ)_{j,k} is computed from μ alone, and it equals C(μ). What is meant is a condition that is simpler than the norm of an infinite matrix, and by the remark above there is probably none. I noticed no error.
