# Klartag: stable local summary

Primary file: [Klartag, *Lattice packing of spheres in high dimensions using
a stochastically evolving ellipsoid*](../../references/papers/klartag_2504.05042v2.pdf).

## Result

For every integer \(n\ge2\),

\[
\Delta_n^L\ge c n^2 2^{-n}.
\]

Equivalently, after a suitable normalization there is a lattice-free
origin-symmetric ellipsoid of volume \(\gg n^2\).

## Proof skeleton

1. Select a random lattice whose slightly shrunken unit ball is lattice-free
   and whose integrated contact functional is small.
2. Starting from the corresponding scalar quadratic form, run Brownian motion
   in the space of symmetric matrices.
3. Whenever the ellipsoid reaches a lattice point, project future Brownian
   increments onto the subspace preserving all existing contacts.
4. Ito's formula for \(\log\det A_t\) produces negative drift proportional to
   the number of active quadratic-form directions.
5. A fixed-vector Gaussian hitting estimate and Siegel averaging bound the
   expected number of contacts accumulated before the stopping time.
6. There are \(n(n+1)/2\) initial quadratic directions; the process therefore
   runs long enough to obtain determinant \(O(n^{-4})\), hence ellipsoid volume
   \(\gg n^2\).

## Reusable interfaces

An extension must provide analogues of:

- a finite-dimensional Euclidean space \(\mathcal Q\) of permitted quadratic
  forms containing the identity;
- a contact-preserving projected Brownian process in \(\mathcal Q\);
- a lower bound on remaining active dimension after contacts;
- a pointwise bound on
  \(\|\Pi_{\mathcal Q}(x\otimes x)\|_{HS}\);
- an averaged contact functional over a lattice ensemble;
- a stopping time for which contact loss is bounded and determinant drift is
  large.

The exact-dimensional project changes principally the fourth and fifth
interfaces: reducible arithmetic representations make both direction- and
support-dependent.
