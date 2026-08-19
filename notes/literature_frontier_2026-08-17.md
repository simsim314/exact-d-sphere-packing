# Literature frontier checked on 2026-08-17

The purpose of this note is to separate published or publicly posted inputs
from the new argument in this repository. Searches were made by theorem
shape, exact-dimension language, cyclotomic/module-lattice terminology, and
citations to the two current stochastic-ellipsoid papers. An absence from a
search is not a proof of priority, but no stronger all-dimensional lattice
bound was located.

## Current asymptotic frontier

1. [Boaz Klartag, *Lattice packing of spheres in high dimensions using a
   stochastically evolving ellipsoid*](../references/papers/klartag_2504.05042v2.pdf),
   arXiv:2504.05042v2 (25 January 2026):
   for every dimension \(d\), \(\Delta_d^L\gg d^2 2^{-d}\).
   Primary record: <https://arxiv.org/abs/2504.05042>.
2. [Elisha B. Abuya, Nihar P. Gargava, and Yufei Zhao,
   *Stochastically evolving ellipsoids with
   symmetries*](../references/papers/abuya_gargava_zhao_2606.05105v2.pdf),
   arXiv:2606.05105v2 (4 June 2026): along an infinite sequence \(N\),
   \(\Delta_N^L\gg N^2\log\log N\,2^{-N}\).
   Primary record: <https://arxiv.org/abs/2606.05105>.

Thus the exact-dimension gap addressed here is real: the known unbounded
symmetry gain is tied to dimensions \(N=\varphi(m)r\).

## Literature used to replace a new reducible-space Siegel formula

- [H.-A. Loeliger, *Averaging bounds for lattices and linear
  codes*](../references/papers/loeliger_averaging_1997.pdf), IEEE Trans.
  Inform. Theory 43 (1997), 1767--1773.
- [P. Gaborit and G. Zemor, *On the construction of dense lattices with a
  given automorphism group*](../references/papers/gaborit_zemor_math0605098.pdf),
  Ann. Inst. Fourier 57 (2007), 1051--1062.
- [P. Moustrou, *On the density of cyclotomic lattices constructed from
  codes*](../references/papers/moustrou_1603.00743v2.pdf), Int. J. Number
  Theory 13 (2017), 1261--1274;
  <https://arxiv.org/abs/1603.00743>.
- [A. Campello, *Random Ensembles of Lattices from Generalized
  Reductions*](../references/papers/campello_1702.00608.pdf), IEEE Trans.
  Inform. Theory 64 (2018), 5231--5239;
  <https://arxiv.org/abs/1702.00608>.

These sources justify using finite balanced-code ensembles and
automorphism-preserving Construction A. The supportwise semisimple limit
needed here is proved directly in the article, because none of the sources
states that exact reducible-support formula verbatim.

## What is new in this repository

- the strict three-node resultant/entropy inequality for
  \(\{1,p,bp\}\);
- its tensorization with an unnormalized uniform margin;
- the exact-dimensional module \(A^R\oplus\mathbb Z^a\);
- the supportwise semisimple Construction-A mean;
- the exact-orbit-weighted splice into the Klartag--AGZ process.

The resulting claimed theorem is
\[
\Delta_d^L\gg
d^2(\log\log d)^{\log(5/4)/(128\log 10)}2^{-d}
\]
for every sufficiently large integer \(d\). It is a new research draft and
has not undergone external peer review.
