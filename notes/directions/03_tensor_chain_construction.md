# Direction 03: tensorized three-node cyclotomic chains

Status: **proved and used in the main article; the later Construction-A and
stochastic obligations are discharged in Directions 04--05**.

## 1. A strictly feasible factor

Let \(b,p\) be odd primes with

\[
6b\le p\le 8b,
\]

and use the three conductors \(1,p,bp\).  Their rational degrees are

\[
c_0=1,\qquad c_1=p-1,\qquad
c_2=(b-1)(p-1),
\]

with total \(C=b(p-1)+1\).  The resultant graph is the path

\[
1\xleftrightarrow{\log p}p
\xleftrightarrow{(p-1)\log b}bp.
\]

Put \(I=\log p+(p-1)\log b\) and

\[
h(w)=\frac w2\log\frac Cw.
\]

For a nonempty proper node set \(S\), its unscaled large-rank support rate is

\[
A(S)=h(c_S)+\frac{c_S}{C}I-I_{\rm incident}(S).
\]

Define

\[
t=\frac14\left[
\log C+(C-1)\log\frac C{C-1}-2\log p
\right]
\]

and the additive potential

\[
z_0=A(\{0\})-t,\qquad
z_1=A(\{0,1\})-A(\{0\}),\qquad
z_2=-A(\{0,1\})+t.
\]

Then \(z_0+z_1+z_2=0\).  Direct substitution gives

\[
A(S)-z(S)=t
\]

for \(S=\{0\},\{0,1\},\{1,2\}\).  For the other three supports it gives

\[
\begin{aligned}
A(\{1\})-z_1
 &=h(p-1)-h(p)+h(1)-\log p,\\
[A(\{2\})-z_2]-t
 &=h(C-p)+h(p)-h(1)-h(C-1)\\
 &\quad+\log p-(p-1)\log b,\\
A(\{0,2\})-z_0-z_2
 &=h(C-p+1)+h(p)-h(1)-(p-1)\log b.
\end{aligned}
\]

For the last identity, the two pieces before cancellation are
\[
A(\{0,2\})=h(C-p+1)-\frac{p-1}{C}I
\]
and
\[
z_0+z_2=-z_1
=-h(p)+h(1)+\frac{C-p+1}{C}I-\log p.
\]
Subtracting and using \(I=\log p+(p-1)\log b\) gives the displayed
\(-h(1)\) term exactly.

All three are at most \(t\).  Here is a complete elementary verification.
The derivative \(h'(w)=\tfrac12(\log(C/w)-1)\), and
\[
\frac Cp=b-\frac{b-1}{p}\ge3-\frac2{18}>e.
\]
Thus \(h(p-1)\le h(p)\).  Moreover
\[
h(1)-\log p=\frac12\log C-\log p<h(C-1),
\]
because \(C<p^2\).  Since
\[
t=\frac12\bigl(h(1)+h(C-1)-\log p\bigr),
\]
the first displayed support rate is at most \(t\).

For the other two use, for \(x,w>0\),

\[
w\log(1+x/w)\le x-\frac{x^2}{2(w+x)}
\]

and
\[
\log(1+y)\ge y-\frac{y^2}{2}\qquad(y\ge0).
\]
They imply
\[
\begin{aligned}
h(C-p)&\le \frac p2-\frac{p^2}{4C},\\
h(C-1)&\ge\frac12-\frac1{4(C-1)},\\
h(p)&\le\frac p2\log b.
\end{aligned}
\]
Consequently the second difference is at most
\[
U_2(b,p):=\frac p2(1-\log b)+\log b+0.573-\frac p{4b}.
\]
Here we used \(C\le bp\), \(C\ge b(p-1)\), \(18\le p\le8b\), and hence
\[
\log p-\frac12\log C
\le\frac12\log\frac{144}{17}<1.069,\qquad
\frac1{4(C-1)}<0.005.
\]
For \(b=3\), the coefficient of \(p\) is
\((1-\log3)/2-1/12<0\), and \(U_2(3,18)<-0.7\).  For \(b\ge5\), the
coefficient of \(p\) is again negative, so \(p\ge6b\) gives
\[
U_2(b,p)\le G_2(b):=3b(1-\log b)+\log b-0.927.
\]
Since \(G_2'(b)=-3\log b+1/b<0\) for \(b\ge5\) and \(G_2(5)<-8\), the
second difference is negative throughout the full parameter range.

Similarly, discarding the negative term \(-h(1)\) gives
\[
\begin{aligned}
h(C-p+1)+h(p)-(p-1)\log b
&\le \frac p2(1-\log b)+\log b-\frac12\\
&\quad-\frac{(p-1)^2}{4C}.
\end{aligned}
\]
For \(b=3\), replacing \(C\) by the upper bound \(3p\) gives
\[
G_3(p)=\frac p2(1-\log3)+\log3-\frac12-\frac{(p-1)^2}{12p}.
\]
Here
\[
G_3'(p)=\frac{1-\log3}{2}-\frac1{12}(1-p^{-2})<0
\quad(p\ge18),
\]
and \(G_3(18)<-1.62\).  For \(b\ge5\), dropping the last negative term
leaves \(W_3(b,p)=p(1-\log b)/2+\log b-1/2\), with
\[
\partial_pW_3=(1-\log b)/2<0,
\qquad
\partial_bW_3=(1-p/2)/b<0.
\]
Thus \(W_3(b,p)\le W_3(5,30)<-8\).  On the other hand
\[
t>\frac14\log\frac C{p^2}
\ge\frac14\log\left(\frac18\frac{17}{18}\right)>-0.54.
\]
This proves the third inequality as well.

Finally,

\[
t<\frac14\log\frac{eC}{p^2}
\le\frac14\log\frac e6=-\delta_0,
\qquad
\delta_0:=\frac14\log\frac6e>0.
\]

Thus every nonempty proper support has scaled rate at most
\(-\delta_0\).  This is a symbolic estimate; the numerical search was used
only to discover the family.

The generic orbit-to-degree ratio is

\[
\frac{bp}{C}
=1+\frac{b-1}{b(p-1)+1}>1.
\]

## 2. Tensorization theorem

Take factors with pairwise disjoint primes and form every product conductor
obtained by choosing \(1,p_j,b_jp_j\) in coordinate \(j\).  Euler degrees
multiply, so the node measure is the product measure

\[
\mu(x)=\frac{c_x}{C},\qquad C=\prod_j C_j.
\]

Cyclotomic resultants give the weighted Cartesian product of the factor paths:
two nodes are joined exactly when they differ along one factor edge, with the
edge exponent multiplied by all other node degrees.

For an event \(S\) in the product node space, the one-sided entropy term is

\[
\frac C2\operatorname{Ent}_\mu(1_S)
=\frac C2\mu(S)\log\frac1{\mu(S)}.
\]

Entropy tensorization says

\[
\operatorname{Ent}_\mu(1_S)
\le\sum_j\mathbb E_{x_{-j}}
\operatorname{Ent}_{\mu_j}(1_{S_{x_{-j}}}).
\]

For clarity, define the factor deficit
\[
D_j(B)=E_j^{\rm inc}(B)-\mu_j(B)I_j+z_j(B)
-\frac{C_j}{2}\operatorname{Ent}_{\mu_j}(1_B).
\]
Section 1 says \(D_j(B)\ge\delta_0\) for nonempty proper \(B\), while it
vanishes for \(B=\varnothing,X_j\).  If \(y\) is a node in all coordinates
except \(j\), write \(c(y)\) for the product of its integer node weights.
The exact Cartesian identities are
\[
\begin{aligned}
E^{\rm inc}(S)&=\sum_j\sum_y c(y)E_j^{\rm inc}(S_y),\\
\mu(S)I&=\sum_j\sum_y c(y)\mu_j(S_y)I_j,\\
z(S)&=\sum_j\sum_y c(y)z_j(S_y).
\end{aligned}
\]
Multiplying entropy tensorization by \(C/2\) therefore gives
\[
D(S)\ge\sum_j\sum_y c(y)D_j(S_y).
\]
If \(S\) is nonempty and proper, the connected Cartesian product of the
factor paths has an edge crossing its boundary.  The corresponding fiber is
nonempty and proper, and \(c(y)\ge1\).  Hence \(D(S)\ge\delta_0\), or

\[
A(S)-z(S)\le-\delta_0
\]

for every nonempty proper product support, with a constant independent of the
number of factors.  This is the induction mechanism missing from the original
brief.

## 3. An unbounded arithmetic efficiency

For \(X_h=10^h\), take all primes \(b\in[X_h,5X_h/4]\).  The prime number
theorem supplies, for all large \(h\), enough distinct primes
\(p\in[15X_h/2,8X_h]\) to pair injectively with them.  Every such pair
satisfies
\[
6b\le p\le8b.
\]
Different blocks are disjoint.

For one pair,

\[
\log\frac{bp}{b(p-1)+1}\ge\frac1{32b}
\]

for all sufficiently large \(b\).  Also

\[
\sum_{\substack{X_h\le b\le5X_h/4\\b\ {\rm prime}}}\frac1b
\gg\frac1h.
\]

More explicitly, the prime number theorem gives
\[
\#\{p\in[15X/2,8X]\}\sim\frac{X}{2\log X}
>\frac{X}{4\log X}\sim\#\{b\in[X,5X/4]\},
\]
so the required injection exists for large \(X\).  Since
\[
\frac{b-1}{b(p-1)+1}\ge\frac1{16b}
\]
and \(\log(1+x)\ge x/2\) for \(0\le x\le1\), each pair contributes at least
\(1/(32b)\) to \(\log(M/C)\).  Mertens' theorem for prime reciprocals gives
\[
\sum_{\substack{X_h\le b\le5X_h/4\\b\ {\rm prime}}}\frac1b
\ge\frac{\log(5/4)}{2h\log10}
\]
for all large \(h\).  Summing the blocks gives
\[
\log(M_H/C_H)\ge
\frac{\log(5/4)}{64\log10}\log H-O(1).
\]
Writing
\[
\kappa=\frac{\log(5/4)}{128\log10}.
\]
the preceding estimate gives \(M_H/C_H\ge c_0H^{2\kappa}\) for a fixed
\(c_0>0\).

The total degree is a product across factors:
\[
C_H=\prod_jC_j,
\qquad
\log C_H=\sum_j\log C_j.
\]
Indeed, the sum of the degrees over all global product conductors factors as
\(\sum_x\prod_jc_j(x_j)=\prod_j\sum_{x_j}c_j(x_j)\).  Each factor in block
\(h\) has \(\log C_j=2\log X_h+O(1)\), and there are
\(\Theta(X_h/\log X_h)\) factors.  Thus there are constants \(A,B>0\) with
\[
A10^H\le\log C_H\le B10^H.
\]
Consequently \(\log\log C_H=H\log10+O(1)\), and

\[
\frac {M_H}{C_H}\gg(\log\log C_H)^{2\kappa}
\gg(\log\log C_H)^\kappa.
\]

## 4. Every exact dimension

Let \(A=\mathbb Z[x]/\prod_n\Phi_n(x)\) be the product-polynomial order of
degree \(C\).  For a target dimension \(d\), write

\[
d=CR+a,\qquad 0\le a<C.
\]

Use the integral module

\[
L=A^R\oplus\mathbb Z^a,
\]

where the last summand lies in the trivial conductor component.  Thus the
trivial multiplicity is \(R+a\), every nontrivial multiplicity is \(R\), and
every resultant edge has exactly \(R\) channels.  This is an actual module,
not the earlier heuristic minimum-rank channel model.

Fix the first retained block \(H_0\).  For all sufficiently large \(d\), it
satisfies the following inequality, while \(C_H\to\infty\); hence a largest
eligible \(H\) exists.  Choose that \(H\), so

\[
C^4\log d\le d.
\]

Maximality and \(A10^H\le\log C_H\le B10^H\) give
\[
\frac{\log d-\log\log d}{40B}<10^H\le\frac{\log d}{4A}.
\]
Thus \(H=(\log\log d)/\log10+O(1)\), \(\log C_H\asymp\log d\), and
\(C_H\ge d^\eta\) for a fixed \(\eta>0\).  Also
\[
R=\lfloor d/C\rfloor\ge\frac{d}{2C}\ge\frac12C^3\log d.
\]
The errors caused by the residue \(a\), number of support strata, and contact
shell are therefore \(o(R)\).  The strict support margin \(\delta_0R\)
survives uniformly, while

\[
M/C\gg H^{2\kappa}\gg(\log\log d)^\kappa.
\]

## 5. Finite averaging mechanism

For each simple cyclotomic component, reduce modulo a large prime ideal and
average over all linear codes of a fixed dimension.
[Loeliger's balanced-code identity](../../references/papers/loeliger_averaging_1997.pdf)
and [Campello's generalized-reduction theorem](../../references/papers/campello_1702.00608.pdf)
give the limiting mean. [Moustrou](../../references/papers/moustrou_1603.00743v2.pdf)
proves this mechanism explicitly for cyclotomic Construction A.

Split vectors according to exact rational support.  For support \(S\), the
base lattice has the exact covolume

\[
I_{\rm internal}(S)^R I_{\rm cross}(S)^R
\]

relative to the product maximal order.  Iterated balancedness therefore gives
the support-volume coefficient used in Sections 1--2.  Generic support has
orbit \(M\); singular supports retain their true lcm orbit.  Direction 05
proves that their total mean is \(e^{-\Omega(R)}\).

The supportwise semisimple Construction-A lemma is proved in Direction 04 and
in the main article; it is not assumed as an external black box.

## 6. Stochastic compatibility

In the real isotypic decomposition use

\[
\mathcal Q=
\mathbb R\,\mathrm{Id}_{R+a}
\oplus\bigoplus_{\sigma}\operatorname{Herm}(\mathbb C^R).
\]

It contains the identity, is closed under inversion on its positive cone, and
has

\[
q:=\dim\mathcal Q=1+\frac{C-1}{2}R^2
=\left(1+o(1)\right)\frac{dR}{2}.
\]

For any orthogonal projection \(\Pi\) onto a subspace of symmetric matrices
containing the identity and a uniform unit vector \(\omega\), rotational
invariance gives

\[
\mathbb E\|\Pi(\omega\otimes\omega)\|_{HS}^2
=\frac{2q+d}{d(d+2)}.
\]

Moreover
\(\omega\mapsto\|\Pi(\omega\otimes\omega)\|_{HS}\) is 2-Lipschitz.
Spherical concentration therefore supplies the AGZ angular moment bound with
effective rank \(q/d\asymp R\).  Their stochastic process is already stated
for a fixed inverse-closed invariant subspace; its dimension-loss lemma changes
verbatim by replacing the uniform orbit count with the exact sum of reciprocal
orbit sizes.

At stopping time \(T\asymp\log(Mq)/q\), generic contacts cost \(1/M\), while
the singular-support mean is exponentially small in \(R\).  The
determinant drift then gives a lattice-free ellipsoid of the predicted volume

\[
\gg Mq\,\operatorname{vol}(B_d)
\asymp d^2\frac MC\operatorname{vol}(B_d).
\]

Directions 04--05 and the main article carry out the Construction-A limit,
the uniform singular-shell estimate, and the orbit-weighted stopping-time
argument.
