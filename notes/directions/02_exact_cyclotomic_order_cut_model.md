# Direction 02: exact cut model for cyclotomic polynomial orders

Status: **implemented and tested; the initially conjectured conservation
barrier is false, and a tensorizable three-component family is now the active
construction**.

Code:

- `src/cyclotomic_cuts.py`
- `experiments/audit_cyclotomic_orders.py`
- `experiments/search_conductor_subsets.py`
- `tests/test_cyclotomic_cuts.py`

## Exact index formulas

Let

\[
F(x)=\prod_{i=1}^t\Phi_{n_i}(x),\qquad
R=\mathbb Z[x]/(F),\qquad
O=\bigoplus_i\mathbb Z[\zeta_{n_i}].
\]

The canonical embedding \(R\hookrightarrow O\) has index

\[
I_{\rm all}
=\prod_{i<j}|\operatorname{Res}(\Phi_{n_i},\Phi_{n_j})|.
\]

For a support \(S\subset\{1,\ldots,t\}\), let \(V_S\) be the corresponding
rational summand. Multiplication by the complementary polynomial shows

\[
[O_S:R\cap V_S]
=I_{\rm internal}(S)I_{\rm cross}(S),
\]

where the two factors are products of resultants on edges internal to \(S\)
and crossing from \(S\) to its complement. For \(R^r\), every index is raised
to the power \(r\).

## Global covolume normalization

After rescaling \(R^r\) to total covolume \(v_d=\operatorname{vol}(B_d)\),
the logarithm of the volume/covolume proxy for support \(S\), of dimension
\(s\), is

\[
\log v_s-\frac{s}{d}\log v_d
+r\left(
\frac{s}{d}\log I_{\rm all}
-\log I_{\rm internal}(S)
-\log I_{\rm cross}(S)
\right).
\]

The original weighted-cut heuristic retained only the negative crossing term.
The positive \((s/d)\log I_{\rm all}\) term is the cost of rescaling the
globally sparser glued order back to fixed covolume.

The support orbit size is exactly

\[
\operatorname{lcm}\{n_i:i\in S\}.
\]

The implementation therefore reports both expected vector and expected orbit
proxies.

## Large-rank limit

Write \(C=\sum_i\varphi(n_i)\) and
\(c_S=\sum_{i\in S}\varphi(n_i)\). The leading log intensity per module rank
is

\[
A_S=
\frac{c_S}{2}\log\frac{C}{c_S}
+\frac{c_S}{C}\log I_{\rm all}
-\log I_{\rm internal}(S)
-\log I_{\rm cross}(S).
\]

Finite orbit sizes contribute only \(O(1/r)\) here. Componentwise Euclidean
scalings change \(A_S\) by a linear potential. They are optimized exactly by
a linear program.

For complementary supports, scaling corrections cancel. Consequently every
choice of relative scales satisfies

\[
\max(A_S^{\rm scaled},A_{S^c}^{\rm scaled})
\ge
\frac12\left[
\frac{c_S}{2}\log\frac{C}{c_S}
+\frac{C-c_S}{2}\log\frac{C}{C-c_S}
-\log I_{\rm cross}(S)
\right].
\]

Thus the correct necessary symmetric cut inequality is

\[
\log I_{\rm cross}(S)
\ge
\frac{c_S}{2}\log\frac{C}{c_S}
+\frac{C-c_S}{2}\log\frac{C}{C-c_S}.
\]

This replaces the asymmetric condition in the original brief.

## Computational findings

All tests pass under `python3 -m pytest -q`.

For conductor \(30\), every divisor subset containing \(1\) and \(30\) was
searched. After optimal component scaling:

- the full divisor set has symmetry efficiency \(30/C=1\) and optimal worst
  asymptotic rate \(0\);
- every subset with efficiency \(30/C>1\) has strictly positive worst rate;
- the best efficiency above one already has an exponentially growing proper
  support contribution as rank grows.

For conductor \(210\), a later exhaustive symmetric-cut search found the
14-component set

\[
\{1,2,3,5,6,7,10,14,21,35,42,70,105,210\},
\]

which has total degree \(194<210\) and satisfies the cut constraints.  This is
a counterexample to the tentative conservation statement below.

More importantly, the three-component family

\[
\{1,p,bp\},\qquad 6b\le p\le 8b,
\]

has degree \(C=b(p-1)+1<bp\), admits an explicit strictly feasible scale
potential, and tensorizes.  Its symbolic proof and exact-dimension use are in
Direction 03.

## Rejected conjecture

> For a squarefree conductor \(M\), every cyclotomic-factor set containing
> \(1\) and \(M\) whose resultant graph satisfies all symmetric entropy cuts
> has total degree \(C\ge M\).

This conjecture is false.  The useful lesson is that the endpoint edge
\((1,p)\) can pay the entropy cost of the trivial component while the much
larger edge \((p,bp)\) suppresses the remaining supports.
