# Exact-dimension lattice sphere packing

This repository records Michael Simkin's initial AI-assisted research on lattice
sphere packing in every sufficiently large dimension. Starting from the initial
candidate proof preserved here, collaboration with **Nihar Gargava** and
**Matthias Gröbner** developed the work into the revised and strengthened
research preprint:

**A cyclotomic gluing construction for lattice sphere packings**

Nihar Gargava, Matthias Gröbner, and Michael Simkin

- [Read the paper (PDF)](article/Gargava_Groebner_Simkin_2610.12619v1.pdf)
- [arXiv abstract and latest version](https://arxiv.org/abs/2610.12619)
- [Version included in this repository: arXiv:2610.12619v1](https://arxiv.org/pdf/2610.12619v1), submitted October 8, 2026

## Result

The preprint proves that there are an absolute constant $c>0$ and an integer
$d_0$ such that, for every integer $d\ge d_0$,

$$
\Delta_d^L \ge c\,d^2\log\log d\,2^{-d},
$$

where $\Delta_d^L$ is the supremum of the densities of lattice sphere packings
in $\mathbb R^d$.

The construction extends the logarithmic gain of Abuya–Gargava–Zhao from a
sparse sequence of dimensions to every sufficiently large dimension, using
multi-cyclotomic gluing together with the stochastic ellipsoid method.
It also strengthens the earlier candidate bound in this repository, whose
logarithmic factor was $(\log\log d)^\kappa$ with $\kappa\approx0.000757109$.

The collaborative paper is a public preprint; Nihar Gargava's
[publication list](https://nihargargava.com/) currently lists it as under review.

## Earlier work preserved here

The original [README_old.md](README_old.md) describes the August 2026 candidate
proof and its review status at that time. The original manuscript, audits,
experiments, and supporting code remain available as a record of the work that
preceded the collaborative paper.

- [Original candidate manuscript (PDF)](article/Simkin_Lattice_Sphere_Packing_Preprint.pdf)
- [Original plain-language summary](article/plain_language_summary.md)
- [August 2026 proof status and validation record](STATUS.md)
- [Research notes and audits](notes/)
- [Experiments](experiments/) and [supporting code](src/)
- [Reference library](references/)

These earlier materials describe the initial draft. For the current theorem
and proof, read the collaborative paper linked above.
