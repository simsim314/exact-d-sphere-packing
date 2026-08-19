# Direction 04: a supportwise semisimple Construction-A mean

Status: **proved for each fixed architecture and dimension**.

This lemma replaces the unproved reducible homogeneous-space Siegel formula.
It is an iteration of the balanced-code arguments of
[Loeliger](../../references/papers/loeliger_averaging_1997.pdf) and
[Campello](../../references/papers/campello_1702.00608.pdf), with the
cyclotomic specialization used by
[Moustrou](../../references/papers/moustrou_1603.00743v2.pdf).

## Setup

Let

\[
V=\bigoplus_{i=0}^{m}V_i,\qquad
V_i=(K_i\otimes_{\mathbb Q}\mathbb R)^{r_i},
\]

where \(K_0=\mathbb Q\), the other \(K_i\) are number fields, and
\(r_i\ge2\).  Let \(L\subset\bigoplus_i O_{K_i}^{r_i}\) be a full lattice.
For \(S\subset\{0,\ldots,m\}\), put

\[
V_S=\bigoplus_{i\in S}V_i,\qquad L_S=L\cap V_S.
\]

Fix positive component scales and a Euclidean structure.  They are absorbed
into the notation \(L\).

For each \(i\), choose a prime ideal \(P_i\subset O_{K_i}\) such that:

1. its residue field has cardinality \(Q_i\);
2. \(Q_i\) is coprime to every finite index
   \([\bigoplus_{j\in S}O_{K_j}^{r_j}:L_S]\);
3. \(Q_i\to\infty\).

Chebotarev supplies infinitely many completely split rational primes for each
fixed \(K_i\), so these choices exist.  The coprimality condition implies that
the component reductions

\[
\phi_i:L\longrightarrow\mathbb F_{Q_i}^{r_i}
\]

and their restrictions to every \(L_S\) with \(i\in S\) are jointly
surjective.

Choose \(1\le\ell_i<r_i\), and independently choose a uniformly random
subspace

\[
C_i\subset\mathbb F_{Q_i}^{r_i},\qquad
\operatorname{codim}C_i=\ell_i.
\]

Let

\[
\Lambda_{\boldsymbol C}
=\{v\in L:\phi_i(v)\in C_i\ \text{for every }i\}.
\]

Multiply lengths on \(V_i\) by

\[
\alpha_i=Q_i^{-\ell_i/\dim_{\mathbb R}V_i}.
\]

The code preimage has index \(\prod_iQ_i^{\ell_i}\), while the determinant
of \(D_{\boldsymbol Q}=\bigoplus_i\alpha_i\operatorname{Id}_{V_i}\) is its
reciprocal.  Thus every
\(D_{\boldsymbol Q}\Lambda_{\boldsymbol C}\) has the same covolume as \(L\).

## The supportwise mean lemma

Let \(S\ne\varnothing\), and let \(L_S^\circ\) denote the elements of \(L_S\)
whose projection to every \(V_i\), \(i\in S\), is nonzero.  If
\(f:V_S\to[0,\infty)\) is bounded, compactly supported, and Riemann
integrable, then

\[
\lim_{\min_iQ_i\to\infty}
\mathbb E_{\boldsymbol C}
\sum_{v\in\Lambda_{\boldsymbol C}\cap L_S^\circ}
f(D_{\boldsymbol Q}v)
=\frac1{\operatorname{covol}(L_S)}
\int_{V_S}f(x)\,dx.
\]

Here all fixed component scales are included in
\(\operatorname{covol}(L_S)\).

## Proof

A nonzero vector of \(\mathbb F_Q^r\) belongs to a uniformly random
codimension-\(\ell\) subspace with probability

\[
\theta(Q,r,\ell)
=\frac{Q^{r-\ell}-1}{Q^r-1},
\qquad
Q^\ell\theta(Q,r,\ell)\longrightarrow1.
\]

For \(v\in L_S^\circ\), independence gives

\[
\Pr(v\in\Lambda_{\boldsymbol C})
=\prod_{i\in S}
\left[
\theta_i+(1-\theta_i)
\mathbf 1_{\{\phi_i(v)=0\}}
\right].
\]

Expand this product over subsets \(J\subset S\).  The term \(J=\varnothing\)
is

\[
\left(\prod_{i\in S}\theta_i\right)
\sum_{v\in L_S^\circ}f(D_{\boldsymbol Q}v).
\]

Removing the finitely many proper coordinate subspaces does not affect a
Riemann-sum limit.  Since

\[
\det(D_{\boldsymbol Q}|_{V_S})
=\prod_{i\in S}Q_i^{-\ell_i},
\]

the ordinary lattice Riemann-sum theorem gives

\[
\det(D_{\boldsymbol Q}|_{V_S})
\sum_{v\in L_S^\circ}f(D_{\boldsymbol Q}v)
\longrightarrow
\frac1{\operatorname{covol}(L_S)}\int_{V_S}f.
\]

The relation \(Q_i^{\ell_i}\theta_i\to1\) proves the claimed limit for the
main term.

It remains to discard \(J\ne\varnothing\).  If
\(\phi_i(v_i)=0\) and \(v_i\ne0\), at least one coordinate lies in
\(P_i\setminus\{0\}\).  The algebraic norm and AM--GM give

\[
\|v_i\|\ge c_i Q_i^{1/[K_i:\mathbb Q]}.
\]

After applying \(D_{\boldsymbol Q}\),

\[
\|D_{\boldsymbol Q}v_i\|
\ge c_i Q_i^{
\frac{r_i-\ell_i}{[K_i:\mathbb Q]r_i}}
\longrightarrow\infty.
\]

Because \(f\) has bounded support, every term with a nonempty \(J\) is
eventually zero.  This proves the lemma.

## Cyclotomic invariance

For \(K_i=\mathbb Q(\zeta_{n_i})\), the cyclic generator acts on the residue
space by multiplication by the scalar \(\zeta_{n_i}\bmod P_i\).  Every
\(\mathbb F_{Q_i}\)-linear code \(C_i\) is stable under this scalar.
Consequently every lattice in the ensemble is invariant under the same
cyclic action as \(L\).

## Application to the tensor order

For

\[
L=A^R\oplus\mathbb Z^a
\]

from Direction 03, every support lattice has, relative to the product maximal
order,

\[
\operatorname{covol}(L_S)
=I_{\rm internal}(S)^R I_{\rm cross}(S)^R.
\]

After the fixed component and global covolume scalings, the mean number of
vectors from support \(S\) in the unit ball is therefore exactly the
volume/covolume expression in the cut model.  There are only finitely many
supports for each fixed \(d\).  Hence the auxiliary prime ideals may be chosen
large enough that the finite ensemble simultaneously approximates the
initial-ball indicator and the integrated contact test function on every
support.
