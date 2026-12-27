# A linear height exponent by a positive integral and an orthogonal polynomial comparison

Use the zigzag and either comparison sign from [the mixed end calculation §1](mixed.md) at the free-fermion point. Choose an even integer $A$ exceeding all absolute heights by at least ten, including lateral heights. Uniformly for every width $W=2n$, any admissible change by two of the heights at all marks in an interior interval of $d$ consecutive sites, and the associated physical projection, we have
$$
   \frac{G(P')}{G(P)}\le e^{K A^2}(1+d)^{4A-1},\qquad
   |Q_{xy}|\le e^{K A^2}(1+|x-y|)^{4A-1} .                    \tag{Plate1}
$$
This strengthens the exponent in [(Poly1)](polynomial.md) and tracks the constants for growing heights. In particular with equal lateral heights the graph of [the end plane](subexp.md) satisfies
$$
               \log(1+\|Z(P)\|)
                     \le K A^2+K A\log(2W)                     \tag{Plate2}
$$
also for completely pinned zigzags. Indeed $Z=V_1^tD^{-1}QD V_0$, the outer factors are uniformly bounded and $\|Q\|\le W\max|Q_{xy}|$. All constants $K$ are numerical.

## 1. A hyperbolic integral

Let $c=\sqrt2$, $T=2\operatorname{arsinh}1$. Write $v(t)=\sinh^2(t/2)$ and define on $[0,T]$
$$
                d\rho(t)=\frac{1+c}{\pi}
                    \sqrt{\frac{1-v(t)}{1+v(t)}}\,dt .
$$
For $h_k=n^{-1}\sum_{l=1}^n w_0(y_l)\sin(k y_l)$ with $y_l=(l-1/2)\pi/n$ as in [the flat calculation](plateaux.md), we have the exact identity
$$
        h_k=\int_0^T \frac{\cosh((n-k)t)}{\cosh(nt)}\,d\rho(t),
                      \qquad 1\le k\le 2n-1 .                  \tag{Plate3}
$$

In fact set $u=\sin^2(y/2)$ for $0<y<\pi$. The expression in [pulse §2](pulse.md) for $w_0(y)=w((\pi-y)/2)$ gives
$$
 \frac{w_0(y)}{\sin y}
   =\frac{1+c}{2}\frac{\sqrt{1+1/u}-c}{1-u}
   =\int_0^T\frac{d\rho(t)}{\cosh t-\cos y}.
$$
To check the last equality start with
$$
       \frac1\pi\int_0^1\frac{\sqrt{(1-v)/v}}{u+v}\,dv
                                =\sqrt{1+1/u}-1
$$
by $v=z^2/(1+z^2)$ and partial fractions. Subtract the value at $u=1$, divide by $1-u$, then set $v=v(t)$. For $t>0$ the sine expansion of $\sin y/(\cosh t-\cos y)$ is $2\sum_{j\ge1}e^{-jt}\sin(jy)$ by geometric summation. Its normalized sample against $\sin(ky)$ retains frequencies $k+2nl$ with sign $(-1)^l$ and $-k+2nl$ with the opposite sign, only for positive frequencies. This follows by the cosine difference formula and includes both contributions when $k=n$. Summing gives $(e^{-kt}+e^{-(2n-k)t})/(1+e^{-2nt})$. Integrating this finite-grid identity proves (Plate3).

In a plateau with the two consecutive jump groups separated, let $i$ index positions in the left group and $j$ in the right, in units of pairs. Up to row and column signs and transposition, [the reduced matrix](flat-windows.md) has entries $h_{j-i}\pm h_{j+i-1}$, with a common choice of sign determined by the order of full and empty pairs and the transfer sign. For the plus sign let $F=\cosh$ and for the minus sign $F=\sinh$. In either case the entries equal
$$
     2\int_0^T F((i-1/2)t)\,F((n-j+1/2)t)
                                   \frac{d\rho(t)}{\cosh(nt)} .  \tag{Plate4}
$$
In particular removing the leftmost and rightmost jumps keeps this same choice.

## 2. Inserting a variable in a determinant

For distinct $0<t_j<T$, integer $q\ge0$, let
$$
    D_m(q;t_1,\ldots,t_m)=
      \left|\det[F((q+i-1/2)t_j)]_{i,j=1}^m\right|,\qquad D_0=1 .
$$
Put $y_j=2\cosh t_j$. For either $F$,
$$
  \frac{D_m(q;t_1,\ldots,t_m)}{D_{m-1}(q+1;t_2,\ldots,t_m)}
        \ \ge\ F((q+1/2)t_1)
                     \prod_{j=2}^m\frac{|y_j-y_1|}{y_j+2}.     \tag{Plate5}
$$
All these determinants before taking absolute values are positive for increasing $t_j$.

Here are the details. There are monic polynomials $P_k$ of degree $k$ with
$$
       F((k+1/2)t)=F(t/2)P_k(2\cosh t).
$$
Indeed $P_0=1$, $P_1(y)=y-1$ for $\cosh$ and $y+1$ for $\sinh$, and $P_{k+1}=yP_k-P_{k-1}$. These are orthogonal on $[-2,2]$ for the image measure $\xi$ under $2\cos\theta$ of $\cos^2(\theta/2)\,d\theta$ or $\sin^2(\theta/2)\,d\theta$ on $[0,\pi]$, respectively. This follows by the corresponding trigonometric identities and half-integer orthogonality.

For a positive measure $\eta$ with full support on $[-2,2]$ let $H_q(\eta)$ be the Gram determinant of the first $q$ monomials, including $H_0=1$. It is the product of the squared norms of the monic orthogonal polynomials through degree $q-1$. Write $\eta_S(dx)=\prod_{y\in S}(y-x)\eta(dx)$ for a list of points above 2. We have
$$
    \det[P_{q+i-1}(y_j)]_{i,j=1}^m
       =\prod_{i<j}(y_j-y_i)\,\frac{H_q(\xi_{\{y_1,\ldots,y_m\}})}{H_q(\xi)}.
                                                                    \tag{Plate6}
$$
Indeed integrate the Vandermonde on the concatenated list $(x_1,\ldots,x_q,y_1,\ldots,y_m)$ times the Vandermonde on the $x$'s alone against $\prod_{i=1}^q \xi(dx_i)/q!$. Factoring the combined Vandermonde gives the numerator on the right times the indicated product, by expanding the two determinants under the integral. Using the monic orthogonal polynomials in both determinants instead and expanding along the $x$ columns, orthogonality retains only the first $q$ rows in these columns, giving the left side times $H_q(\xi)$. The same identity holds for any such $\eta$ with its own monic polynomials.

Put $S=\{y_2,\ldots,y_m\}$, write $P_q^S$ for the monic polynomial of $\xi_S$ and $h_q^S=H_{q+1}(\xi_S)/H_q(\xi_S)$ for its squared norm. By (Plate6), including its one-point version, the ratio of Gram factors in (Plate5) is precisely
$$
                  P_q^S(y_1)\frac{h_q^\varnothing}{h_q^S}.
$$
Testing the norm minimum against $P_q$ shows $h_q^S\le h_q^\varnothing\prod_{j=2}^m(y_j+2)$.

We also have $P_q^S(y_1)\ge P_q(y_1)>0$. For a single additional factor $v-x$, denote the current monic polynomials by $p_k$. The new monic polynomial of degree $q$ is
$$
    \frac{p_{q+1}(x)-p_q(x)p_{q+1}(v)/p_q(v)}{x-v}
$$
by orthogonality. Above 2 the ratio $R_k=p_{k+1}/p_k$ has derivative at least one. Indeed all $p_k$ are positive there by (Plate6) with one point. The monic recurrence gives $R_0=x-a_0$ and $R_k=x-a_k-b_k/R_{k-1}$ with $b_k>0$, so induction suffices. The recurrence follows by expanding $xp_k$ in the monic basis, whose terms below $k-1$ vanish by orthogonality and whose coefficient at $k-1$ is the ratio of consecutive squared norms. The new polynomial at $y_1$ is thus at least $p_q(y_1)$ by the difference quotient of $R_q$. Iterate over $S$. Together with the Vandermonde ratio and $F(t_1/2)$ this proves (Plate5).

## 3. Comparing consecutive plateaux

Let $q+1$ be the first left index in (Plate4) and $n-p$ the last right index. Put $D=n-p-q$, the number of pair positions spanned inclusively. Use the $m$ consecutive indices on each side inside this span, so $D\ge2m$. Let $B_m(p,q)$ denote the absolute reduced determinant. Expanding the determinant of (Plate4) and symmetrizing the integration variables gives
$$
     B_m(p,q)=\frac{2^m}{m!}
        \int_{[0,T]^m} D_m(p;\mathbf t)D_m(q;\mathbf t)
                            \prod_j\frac{d\rho(t_j)}{\cosh(nt_j)}.
$$
Here the right indices have been reversed, and both determinants have identical sign by §2. Use $B_0=1$.

Apply (Plate5) to both $D_m$ and integrate in $t_1=t$ first. Restrict $1/(2D)\le t\le 1/D$. The density of $\rho$ is bounded below there, and for either choice of $F$
$$
    \frac{F((q+1/2)t)F((p+1/2)t)}{\cosh(nt)}
                        \ge c_1 t^2 e^{-Dt}\ge c_2 D^{-2}.
$$
For $\sinh$ use $1-e^{-(2q+1)t}\ge 1-e^{-t}\ge c_3 t$, and similarly for $p$. Also
$$
   \frac{|2\cosh t_j-2\cosh t|}{2\cosh t_j+2}
                    \ge c_4 D^{-2}|Dt_j-Dt|
$$
by $|2\cosh t_j-2\cosh t|\ge |t_j^2-t^2|$. The integral of the product of the squared factors $|Dt_j-u|$ for $2\le j\le m$ over $1/2\le u\le1$ is at least $e^{-Km}$. Indeed apply Jensen's inequality for the logarithm under uniform probability on that interval, using a uniform lower bound on the mean of $\log|v-u|$ for every $v$ by integrability of its negative part. Integrating the remaining variables therefore gives
$$
      B_m(p,q)\ge e^{-K m}\,D^{1-4m}\,
                           B_{m-1}(p+1,q+1).                    \tag{Plate7}
$$
This includes the permutation factor $2/m$. It holds uniformly in $n$ and in the distances of either group to the edge of the strip.

## 4. Reduction of arbitrary inputs

We track the constants in [the reduction for (Pin1)](mixed.md) and [the repair for (D6)](defect.md). A change in one or two intervals of lengths $O(A)$, with the same lateral heights and all data of size $O(A)$, has logarithmic cost $O(A^2)$ in either direction. Here are details including changes of marks. Enlarge the intervals by a bounded amount to common unchanged marked endpoints when needed. Resolve all intermediate heights inside these intervals. There are at most $2^{O(A)}$ such patterns. Each is admissible by the unit-step condition and an arbitrarily distant opposite end, so it suffices to compare any two fully resolved patterns there. The maximum of the two allows two ordered comparisons.

For one ordered comparison the reference height for the layer event in (D6) has size $O(A)$ and the layer sits at distance $O(A)$. The repair neighborhoods of both intervals and their layers contain only $O(A^2)$ sites on the diagonal grid. Thus both the reciprocal probability of the favorable layer and the local weight loss are bounded by $e^{K A^2}$ as in (Pin1). The multiplicity satisfies the same bound. In fact one can include entire grid balls of the repair radius around the changed sites. Each component of this union touches the specified zigzag. Along a spanning tree from one such site there are at most two choices per edge by the unit-step rule. This controls the number of original fillings at fixed output, since the field outside the union is unchanged. Passing to leading amplitudes at each fixed width gives the stated repair cost.

For $d\le C_1 A$ use the repair alone. For larger $d$ use the two cuts, exterior elevation and common interior lowering in (Pin1), choosing the numerical $C_1$ sufficiently large. The edits near the cuts have just the cost above and both comparisons have no numerical loss. After translation to a flat exterior the denominator has $m=A$ consecutive jumps on each side of its plateau. In the numerator exactly the two outermost jumps disappear. Indeed the common interior descends from $A-2$ at the first even cut to $-A$ in unit steps and rises symmetrically at the end. Outside the cut the denominator uses $A$ and the translated numerator uses $A-2$ at even indices. Thus the absolute reduced determinants are $B_m(p,q)$ and $B_{m-1}(p+1,q+1)$ respectively, with $D\le d+O(A)$. The order of full and empty pairs stays the same. In the ratio of amplitudes the normalization $2^{-m}$ from [flat windows §1](flat-windows.md) introduces an additional factor two. Applying (Plate7) gives the first assertion of (Plate1). For a downward move use reflection in height. The second assertion follows by the one-column replacement of (Pin1), dropping any resulting local restrictions in the positive sum of leading minors. The fixed margin in $A$ allows the changed end values and intermediate pins.
