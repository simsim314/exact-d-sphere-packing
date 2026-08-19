# Moustrou: cyclotomic lattices constructed from codes

Source: [Philippe Moustrou, *On the density of cyclotomic lattices constructed
from codes*](../../references/papers/moustrou_1603.00743v2.pdf), IJNT 13
(2017), arXiv:1603.00743v2.

## Result used here

For \(K=\mathbb Q(\zeta_m)\), a prime ideal \(P\subset O_K\), and an
\(O_K\)-lattice \(\Lambda_0\subset K_\mathbb R^s\), Construction A lifts a
linear code

\[
C\subset \Lambda_0/P\Lambda_0
\]

to \(\Lambda_C=\pi^{-1}(C)\).  Its covolume is exactly

\[
\operatorname{covol}(\Lambda_C)
=|O_K/P|^{s-\dim C}\operatorname{covol}(\Lambda_0).
\]

For \(s=2\), averaging over all lines in the two-dimensional residue space
gives Moustrou's Lemma 4:

\[
\mathbb E_C\,|B(r)\cap(C\setminus\{0\})|
<\frac{|B(r)|}{|O_K/P|}.
\]

This is a finite counting argument: every nonzero residue vector belongs to
exactly one line.  It replaces the homogeneous number-field Siegel formula and
keeps the cyclotomic action because every \(O_K\)-linear code is stable under
roots of unity.

## Relevance here

The tensor-chain order is semisimple rather than a field.  We apply the same
balanced-code count independently on each simple cyclotomic component, then
split the lattice-vector sum by exact rational support.  The support lattice
covolume is supplied by the resultant-index formula from Direction 02.

Moustrou also proves the required fine/coarse lattice comparison using minimum
and covering-radius estimates for ideals.  Since our dimension is fixed before
the auxiliary residue primes tend to infinity, the same limiting argument is
available component by component.
