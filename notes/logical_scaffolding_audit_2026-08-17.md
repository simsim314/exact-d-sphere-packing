# Logical scaffolding follow-up audit

Updated: 2026-08-17

This note records the response to a model-based review that judged the proof
architecture coherent but found several steps too compressed to certify.  The
review did not produce a contradiction.  Each identified obligation is now
expanded in the article and in the relevant direction note.

## Uniformity in the three-node lemma

The review correctly observed that phrases such as "decreases with either
parameter" should not replace a uniform proof.  The revised proof introduces
the explicit upper bounds (U_2(b,p)), (G_2(b)), (G_3(p)), and
(W_3(b,p)), and displays every derivative.  Their signs are strict on the
full regions (b=3,p\ge18) and (b\ge5,p\ge6b).  The endpoint estimates
therefore establish the same universal margin
(delta_0=\frac14\log(6/e)>0) without numerical sampling.

## Product degree and the exponent transfer

The global conductor set is the Cartesian product of the three-node factor
sets.  Euler degrees multiply because all factor primes are disjoint.  Hence

\[
C_H=\sum_x\prod_jc_j(x_j)
   =\prod_j\sum_{x_j}c_j(x_j)
   =\prod_jC_j.
\]

The prime-reciprocal calculation gives

\[
\log(M_H/C_H)\ge2\kappa\log H-O(1),
\qquad
\kappa=\frac{\log(5/4)}{128\log10},
\]

so (M_H/C_H\ge c_0H^{2\kappa}).  Constants (A,B>0) satisfy

\[
A10^H\le\log C_H\le B10^H.
\]

Thus (log\log C_H=H\log10+O(1)).  The manuscript no longer says merely
that the exponent is halved "to absorb" errors; it derives the stronger
(2\kappa) power first and then weakens it to (kappa).

## Existence and consequences of the maximal block

For the first retained block (H_0), (C_{H_0}^4\log d\le d) once (d)
is large.  Since (C_H\to\infty), a largest eligible (H) exists.  Its
maximality gives

\[
\frac{\log d-\log\log d}{40B}<10^H
\le\frac{\log d}{4A}.
\]

Consequently

\[
H=\frac{\log\log d}{\log10}+O(1),
\qquad
\log C_H\asymp\log d,
\qquad
C_H\ge d^\eta
\]

for a fixed (eta>0).  These estimates simultaneously justify the transfer
of the arithmetic gain and the stochastic condition
(log d=o(\sqrt R)).

## Error and support-counting budgets

From (R\ge C^3\log d/2),

\[
\frac{C\log d}{R}\le\frac2{C^2}\to0,
\qquad
C\sqrt{\frac{\log d}{R}}\le\frac{\sqrt2}{\sqrt C}\to0.
\]

If (k) is the number of retained factors, their degrees satisfy
(C_j\ge3^{10}), and therefore

\[
C=\prod_{j=1}^kC_j\ge3^{10k},
\qquad
3^k\le C^{1/10}.
\]

There are at most (2^{3^k}) supports, whose logarithm is
(O(C^{1/10})=o(R)).  The union bound therefore preserves a negative
exponent of size (delta_0R/3).

## Outcome

All objections in this review were fillable compression gaps.  The revised
article contains the missing calculations.  This remains an internally
audited research draft rather than an externally peer-reviewed theorem.
