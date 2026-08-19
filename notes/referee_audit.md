# Internal referee audit

Updated: 2026-08-17

This checklist records proof-level checks of the new theorem. It is not a
substitute for external peer review.

## Follow-up review corrections

A separate model-based review located one omitted term in the exact
three-node calculation.  The display for the support \(\{0,2\}\) must contain
\(-h(1)\).  This does not change the inequality used afterward: the proof
obtains an upper bound by discarding that negative term.  The article now
states both the exact equality and the conservative step explicitly.

The same review requested two useful expansions that are now included in the
article: multiplication by \(X\) acts as multiplication by \(\zeta_n\) on
the \(n\)-th cyclotomic summand, so the cyclic order is
\(\operatorname{lcm}(n)\); and the singular-support calculation now displays
the shell loss \(\delta_0R/12\) and support-counting loss
\(\delta_0R/3\) that leave the final exponent \(-\delta_0R/3\).

A later logical-scaffolding review found no contradiction but correctly
identified compressed uniformity and parameter-budget arguments.  The article
now includes the missing derivative signs in the three-node lemma, the exact
product-degree identity, a quantified (2\kappa\)-to-\(\kappa\) exponent
transfer, existence and consequences of the maximal block choice, and the
full support-counting calculation.  See
`notes/logical_scaffolding_audit_2026-08-17.md`.

A subsequent proposed counterexample to Lemma 4.1 omitted the degree exponent
in [Apostol's resultant formula](../references/papers/apostol_resultants_1970.pdf).
The actual global edge in a fiber (y) has
the local weight multiplied by (c(y)), exactly as required by the
tensorization proof. The full calculation, including the suggested two-factor
cylinder support, is recorded in
`notes/tensorization_counterexample_audit_2026-08-17.md`.

## Arithmetic construction

- **Support index:** checked from the integral Chinese-remainder determinant.
  For support \(S\), the index is exactly the product of internal and crossing
  cyclotomic resultants.
- **Resultant graph:** checked with Apostol's formula. Pairwise-disjoint
  factor primes make the global graph the weighted Cartesian product of the
  three-node paths.
- **One-factor inequality:** all six proper supports are evaluated
  symbolically. The interval estimates use only \(6b\le p\le8b\), \(b\ge3\),
  and elementary logarithm bounds.
- **Tensorization:** checked coefficient-by-coefficient. Multiplying
  conditional entropy by \(C/2\) gives exactly the integer fiber weight
  \(c(y)\); no probability or degree factor is missing.
- **Prime blocks:** corrected intervals are
  \(b\in[X,5X/4]\) and \(p\in[15X/2,8X]\). PNT supplies the injection and
  Mertens' prime-reciprocal theorem supplies the harmonic block gain.

## Exact dimension and averaging

- **Residue dimension:** \(d=CR+a\) is realized by
  \(A^R\oplus\mathbb Z^a\). The extra summand increases only the trivial
  multiplicity; every resultant edge retains exactly \(R\) channels.
- **Component determinant:** the correction
  \(\widetilde y_x=y_x-a y_0/d\) makes the exact weighted sum of log length
  scales zero.
- **Construction A:** distinct rational characteristics and avoidance of all
  support indices imply joint surjectivity by tensoring and CRT. Code index
  and anisotropic determinant cancel exactly.
- **Kernel terms:** a nonzero coordinate in a prime ideal has Euclidean norm
  at least a constant times \(Q^{1/[K:\mathbb Q]}\); after scaling it escapes
  every compact set because \(\ell<r\).
- **Uniformity:** the limit is used only after fixing \(d\). There are
  finitely many supports and finitely many compactly supported test
  functions, so no unproved uniform-in-\(d\) Construction-A error is needed.

## Singular supports

- **Exact finite mean:** the unit-ball logarithmic intensity includes the
  full-index rescaling term \((s/d)RI\), the incident support index, and the
  exact residue-scale correction.
- **Error budget:** Stirling, residue, index, and scale errors total
  \(O(C\log d)\), whereas the strict margin is \(\delta_0R\) and
  \(R\ge C^3\log d/2\).
- **Shell and support count:** the outer contact shell costs \(o(R)\), and
  \(2^{3^k}=\exp(o(R))\) because every retained factor has degree at least
  \(3^{10}\).

## Stochastic splice

- **Quadratic-form space:** it contains the identity, is cyclically
  invariant, and its positive cone is inverse-closed. Its dimension is
  \(q=1+(C-1)R^2/2\).
- **Angular mean:** the identity
  \(\mathbb E B[\omega]^2=(2\operatorname{Tr}B^2+
  (\operatorname{Tr}B)^2)/(d(d+2))\) gives the exact projected moment.
  Spherical concentration has effective rank
  \(r_{\rm eff}=(2q+d)/d\asymp R\).
- **Orbit size:** exact support \(S\) has orbit
  \(\operatorname{lcm}\{n:n\in S\}\). Weight \(1/o(x)\) counts each contact
  orbit once.
- **Determinant errors:** at the selected time,
  \(qT=O(\log d)\), \(dT=O(\log d/R)\), and
  \(qT\sqrt{dT}=o(1)\).
- **Final exponent:** \(q/(4\gamma)=1-O(1/R)\), so the volume gain is
  \(\gg Mq\), and \(Mq\gg d^2(M/C)\).

## Remaining validation risk

No unresolved logical dependency is currently known. The principal
remaining risk is the normal one for a new proof: an unnoticed mistake in a
compressed transfer from the publicly posted Klartag--AGZ stochastic process.
The article now states the modified dimension, fixed-vector, localization,
and Itô estimates explicitly enough for line-by-line external checking.
