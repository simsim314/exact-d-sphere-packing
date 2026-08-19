# Gaborit--Zemor: Construction A with prescribed automorphisms

Source: [Philippe Gaborit and Gilles Zemor, *On the construction of dense
lattices with a given automorphism
group*](../../references/papers/gaborit_zemor_math0605098.pdf), Ann. Inst.
Fourier 57 (2007), arXiv:math/0605098.

## Result used here

The paper averages over double-circulant codes, so every resulting
Construction-A lattice has a prescribed cyclic automorphism.  Its key
probabilistic identity counts orbit representatives with weight

\[
\frac{\Pr(x\in C)}{|Gx|}.
\]

The proof does not assume every nonzero vector has a full orbit.  It classifies
the exceptional short-orbit types and bounds their contributions separately
before applying the full orbit saving to generic vectors.

## Relevance here

This is the published precedent for the decomposition we need:

- generic vectors, whose support has lcm \(M\), receive the factor \(1/M\);
- singular rational supports receive their true smaller orbit;
- the latter are made negligible by an independent counting estimate.

Our resultant cut inequality is designed precisely for the last item.  The
stochastic proof must average the orbit-weighted contact functional support by
support, rather than divide the complete vector sum by the generic orbit size.
