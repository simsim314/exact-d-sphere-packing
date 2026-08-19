# Direction 01: descend from a nearby cyclotomic dimension

Status: **failed at the required scale**.

## Motivation

If AGZ works in a dimension \(N\) just above the target \(d\), one might use
Mordell's inequality for Hermite constants to descend from \(N\) to \(d\).
Allowing the cyclotomic rank to vary makes it plausible to choose
\(N=\varphi(m)r\in[d,d+\varphi(m))\).

## Calculation

Let \(\gamma_n\) be the Hermite constant and \(v_n\) the volume of the unit
ball. Then

\[
\Delta_n^L=\frac{v_n}{2^n}\gamma_n^{n/2}.
\]

Mordell's inequality is

\[
\gamma_n\le \gamma_{n-1}^{(n-1)/(n-2)},
\]

so iteration from \(N\) down to \(d\) gives

\[
\gamma_d\ge\gamma_N^{(d-1)/(N-1)}.
\]

If

\[
\Delta_N^L\ge cN^2h(N)2^{-N},
\]

then, with

\[
a=\frac{d(d-1)}{N(N-1)},
\]

we obtain only

\[
\Delta_d^L
\ge
2^{-d}v_d
\left(\frac{cN^2h(N)}{v_N}\right)^a.
\]

For the most favorable nontrivial case \(N=d+1\), this can be written more
transparently as

\[
\Delta_d^L
\ge
2\Delta_{d+1}^L\,rac{v_d}{v_{d+1}}\,rac1{\gamma_{d+1}}.
\]

In the high-dimensional packing scale, \(v_d/v_{d+1}\asymp\sqrt d\) while
\(\gamma_{d+1}\asymp d\). Thus even one descending step costs
\(\asymp d^{-1/2}\). More generally, codimension \(q=o(d)\) costs
approximately \(d^{-q/2}\), up to subexponential corrections.

## Consequence

AGZ supplies only \(h(N)\asymp\log\log N\). The loss \(d^{-1/2}\) from a
single missing dimension already dominates this gain. Mordell descent cannot
produce any unbounded all-dimensional factor from the AGZ subsequence.

## Reusable lesson

A successful exact-d transfer must avoid the unit-ball-volume penalty per
added or removed independent dimension. Merely proving that special
dimensions occur within \(d^{o(1)}\) of every \(d\) is far too weak; even
distance one is fatal for a logarithmic gain under standard product/section
inequalities.

