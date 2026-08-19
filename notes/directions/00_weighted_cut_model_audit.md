# Direction 00: weighted-cut glue model audit

Status: **not yet a well-posed optimization problem**.

## Proposed heuristic

Represent cyclotomic components by weighted vertices and congruence glues by
edges of capacity \(c_e\). A support subset \(S\) of dimension \(s(S)\) is
declared safe when

\[
\sum_{e\in\partial S}c_e
\ge \frac{s(S)}2\log\frac{ed}{s(S)}.
\]

This is intended to make arithmetic suppression dominate the shell-volume
advantage of a lower-dimensional support stratum.

## Defects in the current formulation

1. **Unbounded glue is free.** Edge multiplicities \(x_{ij}\) have no upper
   bound and no objective cost, so every finite collection of cut inequalities
   can be satisfied by increasing all \(x_{ij}\). Such feasibility has no
   mathematical content.
2. **Cut symmetry is false.** The cut capacity is the same for \(S\) and its
   complement, but
   \(s\log(ed/s)\) is not invariant under \(s\mapsto d-s\). Checking only
   \(s\le d/2\) requires replacing the threshold by the maximum of the two
   support thresholds or proving that only one orientation is relevant.
3. **Capacities are approximate.** Pairwise resultant exponents do not by
   themselves prove that several congruence constraints are independent.
4. **Global normalization is missing.** Imposing a sublattice of index \(I\)
   changes covolume. Rescaling back to the packing normalization changes every
   support intensity and shell radius.
5. **No ensemble mean formula.** A graph of integral congruences is not
   automatically a homogeneous lattice space with a Siegel formula.
6. **The objective omits representation theory.** Integral glue does not
   create real cross-block quadratic forms between inequivalent isotypic
   components. The actual commutant dimension must be computed.
7. **Separation is not an ordinary min-cut.** The right side depends
   nonlinearly on the vertex weight of \(S\); a valid separator needs a
   cardinality/volume constraint, parametric reduction, or exact enumeration.

## Required repair

Start with an explicit congruence kernel

\[
\Lambda=\ker\left(\bigoplus_i L_i\longrightarrow C\right)
\]

over a specified finite module. Compute its exact index and, for every support
\(S\), the image rank of the restricted parity-check map. This supplies a
bounded number of independent checks and replaces the free variables
\(x_{ij}\). The optimization should maximize a **net** gain after the index
cost and actual quadratic-form dimension are included.

