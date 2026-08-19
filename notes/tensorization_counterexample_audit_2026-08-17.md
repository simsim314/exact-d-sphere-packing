# Audit of the proposed counterexample to tensorization

## Verdict

The proposed counterexample does not disprove Lemma 4.1. It drops the degree
exponent in [Apostol's cyclotomic resultant
formula](../references/papers/apostol_resultants_1970.pdf). The product resultant
graph has \(3^{k-1}\) copies of each factor edge, but those copies do not have
the same weight: the edge in a fiber \(y\) is multiplied by the cyclotomic
degree \(c(y)\). This is precisely the weight used in the tensorization proof.

There is also a smaller parameter error in the numerical example: the local
construction requires \(p\) to be an odd prime, while the example takes
\(p=18\). Evaluating a monotone real-variable upper bound at 18 in Lemma 3.1
is legitimate, but 18 is not a conductor parameter of a factor.
Moreover, taking the same pair \(b_1=b_2\), \(p_1=p_2\) violates the
requirement that the prime sets of different factors be disjoint. Without
that disjointness, product tuples can even represent the same conductor, so
the product construction being criticized has not been instantiated.

## The missing exponent

For distinct positive integers \(m,n\), when \(n/m\) is a positive power of a
prime \(\ell\), Apostol's formula is

\[
 \left|\operatorname{Res}(\Phi_m,\Phi_n)\right|
 =\ell^{\varphi(m)}.
\]

Fix all product coordinates except coordinate \(j\). Write their common
conductor product as \(n_{-j}(y)\), and suppose that the local conductors
\(n_j(u),n_j(v)\) form an \(\ell\)-edge. Since all prime sets belonging to
different factors are disjoint,

\[
 \varphi\bigl(n_{-j}(y)n_j(u)\bigr)
 =\varphi(n_{-j}(y))\varphi(n_j(u)).
\]

Consequently the logarithmic weight of the corresponding global edge is

\[
 \begin{aligned}
 &\log\left|\operatorname{Res}\left(
 \Phi_{n_{-j}(y)n_j(u)},\Phi_{n_{-j}(y)n_j(v)}
 \right)\right|\\
 &\qquad
 =\varphi(n_{-j}(y))\varphi(n_j(u))\log\ell
 =c(y)w_j(u,v).
 \end{aligned}
\]

It follows exactly that

\[
 I=\sum_j\sum_y c(y)I_j
   =\sum_j\frac{C}{C_j}I_j,
\]

not \(3^{k-1}\sum_j I_j\). The latter expression counts the edges but
incorrectly assigns every edge its unamplified local weight.

The same calculation proves the incident-edge identity used in Lemma 4.1:

\[
 E^{\mathrm{inc}}(S)
 =\sum_j\sum_y c(y)E_j^{\mathrm{inc}}(S_y).
\]

## The two-factor cylinder calculation

Take two admissible factors with disjoint prime sets. Write their degrees and
local total indices as \(C_1,C_2\) and \(I_1,I_2\). Let

\[
 S=\{0\}\times X_2.
\]

The correct quantities are

\[
 c_S=C_2,\qquad C=C_1C_2,\qquad I=C_2I_1+C_1I_2,
\]

and

\[
 I_{\mathrm{inc}}(S)=C_2\log p_1+I_2,
 \qquad
 \sum_{x\in S}c(x)y(x)=C_2z_{1,0}.
\]

Substitution into the left side of Lemma 4.1 gives

\[
 \begin{aligned}
 &\frac{C_2}{2}\log C_1
 \frac{1}{C_1}(C_2I_1+C_1I_2)
 -(C_2\log p_1+I_2)-C_2z_{1,0}\\
 &\qquad
 =C_2\left(\frac12\log C_1+\frac{I_1}{C_1}
              -\log p_1-z_{1,0}\right)
 =C_2\bigl(A_1(\{0\})-z_{1,0}\bigr)
 =C_2t_1
 \le -C_2\delta_0.
 \end{aligned}
\]

Thus this support satisfies a stronger negative bound than Lemma 4.1 asks
for. The reported positive value comes from using the incorrect global index
and the incorrect incident-edge weight.

## What this audit establishes

This audit answers only the stated objection. It shows that the weighted
Cartesian-product identities in Lemma 4.1 are the actual identities for the
cyclotomic order, so the proposed counterexample is invalid. It does not turn
internal checking into external peer review; the complete manuscript should
still be presented as an unverified research draft until independently read by
experts.
