# Abuya--Gargava--Zhao: stable local summary

Primary file: [Abuya--Gargava--Zhao, *Stochastically evolving ellipsoids with
symmetries*](../../references/papers/abuya_gargava_zhao_2606.05105v2.pdf).

## Result

There is an infinite sequence of dimensions \(N\) for which

\[
\Delta_N^L\ge cN^2\log\log N\,2^{-N}.
\]

They take \(K=\mathbb Q(\zeta_m)\), degree \(D=\varphi(m)\), module rank
\(r=\lceil(\log D)^4\rceil\), and ambient dimension \(N=Dr\). For the final
subsequence, \(m\) is primorial.

## Mechanism

1. The arithmetic ensemble is
   \(g\mathcal O_K^r\), with
   \(g\in\operatorname{SL}_r(K_\infty)/\operatorname{SL}_r(\mathcal O_K)\).
   It has the required first-moment Siegel formula.
2. Multiplication by \(\mu_m\) acts freely away from zero, so all nonzero
   contact orbits have exactly \(m\) points.
3. The stochastic ellipsoid is restricted to
   \[
   \mathcal Q_K\cong\bigoplus_{j=1}^{D/2}\operatorname{Herm}(\mathbb C^r),
   \qquad \dim_{\mathbb R}\mathcal Q_K=Nr/2.
   \]
4. One contact orbit removes at most one active Brownian direction. Thus the
   determinant drift sees the number of orbits rather than the number of
   vectors.
5. For a direction \(x=(x_j)\), the projected rank-one variance is
   \[
   \|\Pi_K(x\otimes x)\|_{HS}^2=\frac12\sum_j\|x_j\|^4.
   \]
   Growing \(r\) concentrates the block masses well enough to control the
   angular exponential moment.
6. The averaged orbit-contact functional obeys
   \[
   \mathbb E K_t(\Lambda)\le \frac C m\exp(Nrt/8).
   \]
7. Stopping at
   \[
   T=\frac8{Nr}\log\frac{mNr}{800C}
   \]
   gives a lattice-free ellipsoid of relative volume \(\gg mNr\).
8. Since \(N=Dr\), this is \(\gg N^2(m/D)\). Primorial \(m\) gives
   \(m/D\asymp\log\log N\).

## Exact dependencies relevant to this project

- **Dimension:** the faithful rational cyclotomic component forces
  \(D=\varphi(m)\mid N\).
- **Mean formula:** the proof uses a homogeneous module-lattice ensemble with
  a full-dimensional first moment and no proper rational support strata.
- **Orbit uniformity:** every nonzero vector has the same orbit size \(m\).
- **Quadratic forms:** the \(Nr/2\) deformation space comes from equal
  multiplicity \(r\) across all archimedean components.
- **Rank growth:** fixed rank loses a power of \(mNr\); growing rank is an
  analytic requirement, not cosmetic bookkeeping.

## What does not automatically generalize

A reducible semisimple representation introduces vectors supported on proper
rational summands. Their orbit sizes, mean intensities, and angular variances
differ. The ordinary number-field Siegel identity cannot simply be applied to
the resulting union of strata. Integral congruence glue may suppress such
vectors, but its index cost and the normalized mean formula must be derived.
