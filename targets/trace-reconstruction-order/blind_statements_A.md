Curated by Paata Ivanisvili

# N203 — statements for a blind reconstruction (constructor A, trace-reconstruction-order)

Version of 22 December 2026. Definitions, hypotheses and conclusions only.

## Setting

Fix a deletion probability q in (0,1) and put p = 1 - q. For a word x = (x_0, ..., x_{n-1}) in {0,1}^n, the deletion channel
deletes every letter independently with probability q and concatenates the retained letters in their order; the result
is the trace. Let M be its length. The *padded trace* is Y = Y(x) = (Y_1, ..., Y_n) in {0, 1, ⊥}^n, where Y_s is the s-th
letter of the trace if s <= M and Y_s = ⊥ if s > M. (Padding by zeros, as in some papers, is a special case: every function
of the zero-padded trace is a function of Y depending on the same coordinates.)

A function f : {0,1,⊥}^n -> [-1,1] has *size at most k* if it depends on at most k coordinates, that is,
f(Y) = g(Y_{s_1}, ..., Y_{s_k}) for some positions 1 <= s_1 < ... < s_k <= n and some g : {0,1,⊥}^k -> [-1,1].

A *size-k statistical-query algorithm* for worst-case trace reconstruction with tolerance tau has access to the unknown word
x only through an oracle: it submits functions f of size at most k (adaptively), and for each it receives some number v
with |v - E f(Y(x))| <= tau. It must output x (with probability at least 2/3 if it is randomized) for every x in {0,1}^n and
every admissible oracle.

## Theorem 1 (size-k statistics cannot separate some pairs)

For every q in (0,1) there are n_0 = n_0(q) and an absolute constant c_0 > 0 with the following property. For all n >= n_0
and all integers k with 1 <= k <= c_0 log n / log log n there are two different words x, y in {0,1}^n such that

    |E f(Y(x)) - E f(Y(y))| <= exp(-n^{1/(7k)})

for every function f : {0,1,⊥}^n -> [-1,1] of size at most k.

(The words may depend on n and k.) Moreover, for k = 1 the bound can be taken as exp(-c_q n^{1/3} (log n)^{-2/3}) with
c_q > 0 depending only on q.

## Theorem 1' (bounded statistics of low degree)

Say that f : {0,1,⊥}^n -> R has *degree at most k* if f is a finite sum of functions each of which depends on at most k
coordinates of Y. With n_0(q), c_0 and the words x, y of Theorem 1 (for the same n and k; n_0 may have to be enlarged):

    |E f(Y(x)) - E f(Y(y))| <= exp(-n^{1/(8k)})

for every f : {0,1,⊥}^n -> [-1,1] of degree at most k. (Example: every polynomial of degree at most k in the letters of the
zero-padded trace whose values on {0,1}^n lie in [-1,1].)

## Corollary 2 (size of the queries against the tolerance)

Let q in (0,1) be fixed, n >= n_0(q) and 1 <= k <= c_0 log n / log log n. Every size-k statistical-query algorithm for
worst-case trace reconstruction on {0,1}^n must use tolerance tau < exp(-n^{1/(7k)}). In particular:
(a) for queries of size 2 (two arbitrary, not necessarily consecutive, positions of the trace) the tolerance must be at most
    exp(-n^{1/14}), which is smaller than every negative power of n;
(b) if an algorithm of this kind works with tolerance exp(-(log n)^A) for some A >= 1, then
    k > min( log n / (7 A log log n), c_0 log n / log log n );
(c) if a [-1,1]-valued function f of degree at most k of the padded trace satisfies |E f(Y(x)) - E f(Y(y))| >= exp(-(log n)^A)
    for every pair of different words x, y in {0,1}^n (f may depend on the pair), then
    k >= min( log n / (8 A log log n), c_0 log n / log log n ).

## Proposition 3 (pair statistics of two different 0/1 sequences)

Let f, g : Z -> {0,1} be finitely supported and f != g. Then there is an integer D such that

    ( Sum_a f(a) f(a+D),  Sum_a a f(a) f(a+D) )  !=  ( Sum_a g(a) g(a+D),  Sum_a a g(a) g(a+D) ).

That is, the pair products of two different finite 0/1 sequences cannot have, for every shift D, the same zeroth and the
same first moment.
