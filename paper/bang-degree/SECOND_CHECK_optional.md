Curated by Paata Ivanisvili

# Second check of the optional additions, paper/bang-degree

Tuesday, 22 December 2026, from 04:02 PT. Checked text: `code_audit1/optional_1.diff` (md5 e076ef6a57182fad8346324a171df122), `optional_2.diff` (f645733fd2db90fde295ba48492e44e8), `optional_3.diff` (5f35e06c809c8a0238587ee8eafe26d6).
The numbering is that of draft 1 (`main.tex` md5 25cb1e3b4424744bcee4ff489ff06f37).

## 1. optional_1 (Theorem 1.2 with the exponent m = max(1, ⌈(1+η)𝔫_f⌉)): VALID

Every line was derived again.

- m−n ≥ 1 and m−n ≥ ηn (n = 0: m = 1; n ≥ 1: (1+η)n > n).
- Step 1 is unchanged.
- Claim 1: μ_q|I|^{q−k} ≤ e^{−σ(q−k)}μ_q^{k/q}, and μ_q^{k/q} ≤ e^{γ₁(q−k)}μ_k by regularity and t(1+log(1/t)) ≤ 1; so the factor is e^{−β(q−k)}.
- Claim 2: the Taylor polynomial has degree m = q−1 and the error μ_q(|I|/2)^q = 2^{−q}X. From (4.1), μ_k|I|^k ≤ 6Le^{n+1}((2m/e)^k/k!)(‖f‖_I+2^{−q}X). Then n+1+2m/e ≤ 1+2n+(m−n) ≤ 1+(2/η+1)(m−n), and q−k ≥ m−n because k ≤ n+1. With β = 2/η+2+log(24L) the factor is at most 6L·e^{−log(24L)} = ¼. As 2^{−q} ≤ ¼, X ≤ (4/15)‖f‖_I.
- (4.2): 2·(2e|I|/|E|)^m ≤ (4e|I|/|E|)^m since m ≥ 1. Step 3: q = m+1 ≤ 2m and 2e^σ ≥ 1. The constant is 16e^{2σ+1}.
- Proof of Theorem 1.5: m ≤ 2𝔫_f+1 for η = 1. Remark 5.5: the base C₀/ρ is at least 1, so the exponent can be enlarged to 2N_A(ν)+1. Both are right.
- So (1.8) of [NSV] holds for all f with 𝔫_f ≥ 1 in regular classes, with a constant that depends only on γ. The changed sentences in Sections 1.3–1.5 are correct.

Two wishes for the wording: in Step 1 the letter k is used twice (I use i for the second one); the exponent for η < 1 is new as far as I can see.

## 2. optional_3 (Theorem 1.4 for every compact G that contains the closed r-neighbourhood): VALID

The proof uses only that the closed disc of radius r about x ∈ [0,1] lies in G and that ‖f‖_G = 1.

## 3. optional_2 (products for all weights, quadratic bound)

Not needed if Section 4 is accepted, because Section 4 gives a linear bound with an absolute constant.

## 4. A Remez inequality on [0,1] for all weights (own statement; needs a reader)

**Theorem R.** Let A be any weight, f ∈ 𝒞_A, f ≢ 0, 𝔫_f < ∞, and let E ⊂ [0,1] be measurable, |E| > 0. Then

‖f‖ ≤ (128e/|E|)^{𝔫_f+1} ‖f‖_E.

Consequences: Theorem 1.5 holds for all weights with an absolute constant C, log(1/‖fg‖) ≤ C(𝔫_f+𝔫_g+1). This answers open question 1 of the draft. Remark 5.5 holds without regularity.

**Proof.** Let s = |E|, N = 𝔫_f+1, l = log(1/‖f‖), K = ⌊l⌋, τ = ‖f‖_E. By Lemma 2.1(1),(3), K < N and S_A(l,N) ≥ e. We may replace E by the closed set {x : |f(x)| ≤ τ}; this only increases |E|. Let |f(x_*)| = ‖f‖. If x_* ∈ E, then ‖f‖ ≤ τ. So let x_* ∉ E. By reflection we may assume that E₊ = E∩[x_*,1] has |E₊| ≥ s/2.

*Interpolation.* Let 1 ≤ i ≤ N. As in the proof of Lemma 4.1, applied to the points x ∈ E₊ with |E₊∩[x_*,x]| ≤ ½|E₊|, there are points x₁ < … < x_i in E₊ with x_{k+1}−x_k ≥ s/(4(i−1)) and x_i ≤ 1−s/4 (for i = 1 take x₁ = min E₊). Let P be the polynomial of degree at most i−1 with P(x_k) = f(x_k). As in that proof, ‖P‖ ≤ (8e/s)^{i−1}τ and ‖f−P‖ ≤ M_i/i!.

*Case 1: M_i ≤ ½·i!·‖f‖ for some i with 1 ≤ i < N.* Then ‖f‖ ≤ ‖P‖+½‖f‖, so ‖f‖ ≤ 2(8e/s)^{i−1}τ.

*Case 2: M_i > ½·i!·‖f‖ for all i with 1 ≤ i < N.* Take i = N and put δ = 16^{N−1}‖P‖. We show δ > (s/32)‖f‖. Then ‖f‖ < (32/s)(128e/s)^{N−1}τ, which proves the theorem.

By V. A. Markov's inequality and (6.1), ‖P^{(j)}‖ ≤ 2^jT_d^{(j)}(1)‖P‖ ≤ j!·4^j·C(d+j,2j)·‖P‖ ≤ j!·16^d·‖P‖ = j!δ for 0 ≤ j ≤ d := N−1 (for d = 0 this is trivial). Suppose that δ ≤ (s/32)‖f‖. Let g = f−P. Then

- |g| ≤ ‖f‖+δ on [0,1];
- for 1 ≤ j < N, |g^{(j)}| ≤ M_j+j!δ ≤ M_j+(s/32)·j!·‖f‖ < (1+s/16)M_j;
- for j ≥ N, g^{(j)} = f^{(j)}.

Let A′ = (1+s/16)²A.

- If ‖f‖ < ½, put G = (1+s/16)g. Then |G| ≤ (17/16)(½+1/64) < 1 and |G^{(j)}| ≤ (1+s/16)²M_j for j ≥ 1; so G ∈ 𝒞_{A′}. Moreover |G(x_*)| ≥ (1+s/16)(1−s/32)‖f‖ ≥ ‖f‖.
- If ‖f‖ ≥ ½, then K = 0. Put G = g/(1+δ); then G ∈ 𝒞_{A′} and |G(x_*)| ≥ (‖f‖−δ)/(1+δ) ≥ ½·(31/32)/(33/32) > e^{−1}.

In both cases G(x_*) ≠ 0 and k := ⌊log(1/|G(x_*)|)⌋ ≤ K. G vanishes at x₁,…,x_N, and these points lie in J = [x_*,x_N], |J| ≤ 1−s/4. The point x_* is an end-point of J. Lemma 3.4 for the weight A′ gives

(1+s/16)^{−2} S_A(l,N) ≤ Σ_{k<j≤N} 1/A′(j) < e|J| ≤ e(1−s/4).

So S_A(l,N) < e(1−s/4)(1+s/16)² ≤ e, because log(1−s/4)+2log(1+s/16) ≤ −s/8. This contradicts S_A(l,N) ≥ e. ∎

Test (evidence only): 20,640 pairs (f,E) with polynomials f and with minimal or irregular weights; no violation, and the logarithm of the left side was at most 0.26 of that of the right side.
