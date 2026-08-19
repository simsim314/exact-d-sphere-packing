# Loeliger and Campello: balanced-code averaging

Sources:

- [H.-A. Loeliger, *Averaging bounds for lattices and linear
  codes*](../../references/papers/loeliger_averaging_1997.pdf), IEEE TIT 43
  (1997).
- [Antonio Campello, *Random ensembles of lattices from generalized
  reductions*](../../references/papers/campello_1702.00608.pdf), IEEE TIT 64
  (2018), arXiv:1702.00608v3.

## Balancedness

All \(k\)-dimensional subspaces of \(\mathbb F_q^r\) form a balanced family:
every nonzero vector belongs to the same number of codes.  Consequently, for
nonnegative \(g\),

\[
\mathbb E_C\sum_{0\ne c\in C}g(c)
=\frac{q^k-1}{q^r-1}\sum_{0\ne v\in\mathbb F_q^r}g(v).
\]

Loeliger turns this finite identity into the Minkowski--Hlawka mean by scaling
Construction-A lattices and letting \(q\to\infty\).

## Generalized reductions

Campello's Theorem 2 proves the corresponding limit for a surjective reduction
\(\phi_q:\Lambda\to\mathbb F_q^r\), provided the scaled kernel escapes every
fixed compact set.  Section IV verifies this nondegeneracy for reductions of
number-field lattices modulo prime ideals and arbitrary module rank.

## Use in this project

For a fixed tensor architecture and exact dimension, choose an independent
large prime-ideal reduction on each simple cyclotomic component.  Balanced
codes on the active components are independent.  Splitting vectors by exact
rational support and iterating the balanced identity gives a supportwise mean;
the coefficient is the reciprocal covolume of that support lattice.  Auxiliary
component scalings cancel the code indices.  Taking the residue norms to
infinity removes vectors in reduction kernels, as in Campello's proof.

This route avoids assuming an unproved Siegel formula for a reducible
semisimple order.
