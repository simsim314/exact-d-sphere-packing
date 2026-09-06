# A new state-of-the-art lattice sphere-packing lower bound in every large dimension

## The result in one sentence

For every sufficiently large integer dimension, the new construction improves
the best previous general lower bound for lattice sphere packing by a factor
that grows without limit.

More precisely, let $d$ be the dimension and let $\Delta_d^L$ denote the
maximum density of a lattice sphere packing in that dimension. The paper proves

$$
\Delta_d^L\ge
c d^2(\log\log d)^\kappa2^{-d}.
$$

Here $c$ is a fixed positive constant and

$$
\kappa=\frac{\log(5/4)}{128\log 10}
\approx0.000757109
\approx\frac1{1321}.
$$

The exponent is very small, so this is primarily a theoretical breakthrough,
not a practical finite-dimensional construction. What matters is that
$\kappa$ is positive. Therefore $(\log\log d)^\kappa$ eventually exceeds
every fixed constant.

Subject to independent verification, this is the new state of the art for a
single lower bound valid in every sufficiently large dimension. It is a new
research draft and has not yet been peer reviewed.

## What was known before

A lattice is a regular repeating arrangement of points. A lattice sphere
packing centers an equal ball at every point. The balls may touch at their
boundaries, but their interiors cannot overlap. The fraction of space they
cover is the packing density.

Two recent papers provide the starting point.

1. [Klartag](../references/papers/klartag_2504.05042v2.pdf) proved a lower bound of size
   $d^2 2^{-d}$ in every dimension.
2. [Abuya, Gargava, and Zhao](../references/papers/abuya_gargava_zhao_2606.05105v2.pdf), abbreviated
   AGZ, obtained the larger bound $d^2\log\log d 2^{-d}$, but only for an
   infinite sequence of specially structured dimensions.

The open gap was therefore clear: can one retain any part of the AGZ
improvement while covering every exact integer dimension?

## How the two papers are connected

Klartag provides the geometric and probabilistic engine. He starts with an
ellipsoid containing no nonzero lattice point and changes its shape through a
constrained random motion. Lattice points are allowed to touch its boundary,
but they never enter its interior. As long as enough shape-changing
directions remain, the ellipsoid grows.

AGZ add symmetry to this process. In a cyclically symmetric lattice, one
boundary contact usually brings an entire orbit of contacts. All points in
the orbit impose the same restriction on a symmetric ellipsoid. The process
therefore receives many contacts while paying for only one lost deformation
direction.

Their strongest symmetry comes from a cyclotomic field. If the cyclic
symmetry has order $m$, the relevant field has dimension
$\varphi(m)$, where $\varphi$ is Euler's totient function. The ratio
$m/\varphi(m)$ can grow like $\log\log m$, which creates the AGZ gain.
But the dimension must be a multiple of $\varphi(m)$, so arbitrary
dimensions are missed.

The new paper builds an arithmetic adapter between these two mechanisms:

- keep Klartag's stochastic ellipsoid process;
- keep AGZ's saving from cyclic orbits;
- replace one indivisible cyclotomic block by many carefully coupled
  cyclotomic components;
- put the leftover dimensions into a harmless fixed component.

This produces the exact requested dimension.

## The main obstacle

The flexible construction is reducible: a vector can live in only a few of
its components. Such a vector may have a much smaller symmetry orbit.
Consequently it would be incorrect to pretend that every lattice point
receives the full AGZ orbit saving.

The central new idea is to make every smaller-orbit class extremely rare.
The different cyclotomic components are joined by exact integer congruence
conditions measured by cyclotomic resultants. Carefully chosen length scales
turn these congruence costs into a strict penalty for every proper collection
of components.

The penalty survives when many gadgets are combined. This is proved by an
entropy tensorization argument, which plays the role of an induction over the
number of factors. At the large module rank used in the construction, the
expected number of all smaller-orbit vectors becomes exponentially small.

The stochastic process can then count every orbit honestly:

- generic vectors receive the large orbit saving;
- exceptional vectors use their actual smaller orbit size;
- all exceptional contributions together are negligible.

## Why the exponent has this particular value

The construction is assembled in prime-number blocks. In block $h$, the
smaller primes are near $10^h$, and each is paired with a larger prime of
comparable size.

One prime pair improves the logarithm of the orbit-to-dimension ratio by at
least roughly $1/(32b)$, where $b$ is the smaller prime. Mertens' theorem
for reciprocals of primes says that all pairs in block $h$ contribute at
least

$$
\frac{\log(5/4)}{64h\log 10}.
$$

Adding the first $H$ blocks produces a power of $H$. The total
construction degree grows so that $H$ is comparable to the double
logarithm of the final dimension. The direct calculation would give the
exponent

$$
\frac{\log(5/4)}{64\log10}.
$$

The detailed estimates first give a fixed constant times
$(\log\log d)^{2\kappa}$, because the block calculation yields
$2\kappa=\log(5/4)/(64\log10)$ and the exact-dimensional choice satisfies
$H=(\log\log d)/\log10+O(1)$. The theorem states the weaker exponent

$$
\kappa=\frac{\log(5/4)}{128\log10}
\approx0.000757109.
$$

The value is not expected to be optimal. The base $10$, the prime
intervals, and the exponent slack were chosen for a clean rigorous argument.

## The logical chain

1. A three-component cyclotomic gadget has slightly more orbit symmetry than
   dimension.
2. A strict inequality suppresses every vector supported on fewer than all
   components.
3. Entropy tensorization preserves that strict inequality over products.
4. Prime blocks make the accumulated orbit-to-dimension ratio unbounded.
5. The module $A^R\oplus\mathbb Z^a$ realizes every exact dimension without
   deleting an arithmetic coupling.
6. A finite Construction-A average produces a lattice with the predicted
   vector counts.
7. The orbit-weighted Klartag--AGZ process converts the arithmetic ratio into
   the new packing-density factor.

The complete candidate proof, including all estimates and stochastic error
terms, is in the [19-page article](Simkin_Lattice_Sphere_Packing_Preprint.pdf).
