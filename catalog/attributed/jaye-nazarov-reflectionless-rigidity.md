# Rigidity of reflectionless measures for the s-Riesz transform (Jaye–Nazarov question)

**Status: OPEN.** Part (a) is known only for \(s\in(d-1,d)\). Part (b) is known for \(n=1\); for \(2\le n\le d-1\) only special cases are known (Chen–Liu–Liu 2026).

## Origin
B. Jaye, F. Nazarov, *Reflectionless measures for Calderón–Zygmund operators II: Wolff potentials and rectifiability*, J. Eur. Math. Soc. 21 (2019). arXiv:1507.08329, Question 1.2 (label `reflconj`).

> "As such, we pose the following question regarding the rigidity of the \(s\)-Riesz transform.
> **Question.** Is the \(s\)-Riesz transform sufficiently rigid? In other words, suppose that \(\mu\) is a reflectionless measure for the \(s\)-Riesz transform satisfying (growth).
> (a). If \(s\notin\mathbb Z\), then is \(\mu\) necessarily the zero measure?
> (b). If \(s\in\mathbb Z\), and \(\mu\) is \(s\)-AD regular, then does \(\mu\) coincide with a constant multiple of the \(s\)-dimensional Hausdorff measure restricted to an \(s\)-plane?"

The authors add: "Out of the two parts of this question, we are more confident that part (a) ... should be correct as stated", and "We are a long way from answering Question 1.2 either positively or negatively".

## Citing works (attribution)
- L. Chen, H. Liu, H. Liu, *Rigidity of reflectionless Riesz measures and Sobolev estimates for Riesz transforms on Lipschitz graphs*, arXiv:2609.32179 (2026), Introduction:
  > "For integer-dimensional Riesz transforms, Jaye--Nazarov [Question 1.2(b)] ask whether every AD-regular reflectionless measure is flat. At ICM 2026, Tolsa [Question 4.10] formulates the following corresponding classification question for measures with polynomial growth."
  >
  > "That survey records the classification for \(n=1\) and lists the case \(2\le n\le d-1\) as open, including the AD-regular codimension-one case."
- X. Tolsa, ICM 2026 survey, arXiv:2607.16457, Question 4.10 (as quoted by Chen–Liu–Liu): "Let \(n\) be an integer such that \(2\le n\le d-1\). If \(\mu\) is a reflectionless measure with polynomial \(n\)-growth (or even \(n\)-Ahlfors regular) for the \(n\)-Riesz transform, then is \(\mu\) \(n\)-flat?"

## Restatement
Let \(K_s(x)=x/|x|^{s+1}\) on \(\mathbb R^d\), with \(0<s<d\). A non-atomic measure \(\mu\) with \(\mu(B(x,r))\le Cr^s\), whose truncated \(s\)-Riesz transforms are uniformly bounded on \(L^2(\mu)\), is *reflectionless* if \(\langle R_s(f\mu),1\rangle_\mu=0\) for every Lipschitz, compactly supported \(f\) with \(\int f\,d\mu=0\). In words, \(R_s\mu\) is "constant" on \(\operatorname{supp}\mu\) in a weak sense.

- **(a)** For non-integer \(s\), the only reflectionless measure is \(\mu=0\).
- **(b)** For integer \(s=n\) and \(n\)-AD-regular \(\mu\), \(\mu=c\,\mathcal H^n|_L\) for an affine \(n\)-plane \(L\).

## Why it matters
Jaye–Nazarov show that rigidity of this kind implies the big qualitative and quantitative results:
- (a) gives the Mateu–Prat–Verdera Wolff-potential characterisation for non-integer \(s\) (compare `nazarov-density-square-function-wolff`).
- (b) gives the David–Semmes uniform rectifiability conjecture in codimension \(>1\).

## Known
- **(a)** Proved for \(s\in(d-1,d)\) in the same paper (Proposition `onlytrivmeas`), giving a new proof of Eiderman–Nazarov–Volberg. It is open for \(1<s<d-1\), \(s\notin\mathbb Z\). The authors state that even the qualitative consequence "remains an open problem" there.
- **(b)** Known for \(n=1\), via Menger curvature. Chen–Liu–Liu (2026) prove flatness under extra assumptions at infinity:
  - Lipschitz-graph measures with finite \(\dot H^{1/2}\) energy and density deviations in \(L^2\);
  - measures that agree with a flat measure outside a compact set.

  The general case \(2\le n\le d-1\) is open, including codimension one, where David–Semmes is already known (Nazarov–Tolsa–Volberg) but the reflectionless classification is not.

## Second question in the same paper
Jaye–Nazarov, §10:
> "Suppose that \(\mu\) is a \(\Lambda\)-nice reflectionless measure for the \(s\)-Riesz transform with \(s\in(1,d-1)\). If \(\mu\ne0\), does there exist \(\varepsilon>0\) such that \(\mu(B(0,R))\ge R^{s/2+\varepsilon}\) for all sufficiently large \(R>0\)? We would be especially interested if one could answer this question with \(\varepsilon=s/2\)."

Its status was not checked.

## Assessment
- **(a)**, intermediate \(s\): famous-hard. It is the core obstacle in non-integer Riesz-transform theory.
- **(b)**, \(2\le n\le d-1\): hard.
- **Growth sub-question:** precise and medium–hard; the most approachable piece.
- **Precision:** high.
