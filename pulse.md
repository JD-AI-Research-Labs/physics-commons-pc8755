# A diagonal wall whose arithmetic mean gives the wrong trace

Use the [diagonal rectangles](diagonal.md) at $c=\sqrt2$, with $4\mid W$. Put zero heights at the sides and top. Choose a sufficiently large fixed integer $d$. On the even sites of the bottom wall prescribe
$$
      v_{2j}=2\ \text{if }0<j<W/2\ \text{and }d\mid j,
        \qquad v_{2j}=0\ \text{otherwise}.
$$
The weak-* limit of these wall values is the constant $2/d$. Nevertheless every subsequential harmonic trace $U(x)$ at the bottom, in the coordinates $0<x<1$ of [the mode tests](diagonal-modes.md), satisfies
$$
 \int_0^1 U(x)\sin(\pi x)\,dx
   = \frac{4}{\pi d}\,
        \frac{1+\sqrt2}{2(1+\sqrt2)-\pi}
          + O\!\left(\frac{\log d}{d^2}\right).                    \tag{D17}
$$
The constant in the error is uniform over the subsequences and large $d$. The trace is deterministic along each convergent subsequence by [the separated changes theorem](defect.md). The fraction multiplying $4/(\pi d)$ is strictly **larger than one**, since $1+\sqrt2<\pi<2(1+\sqrt2)$. In particular no such limit can have the arithmetic trace, in contrast with the [axis-aligned theorem](ends.md). The conclusion compares the two rules for reading the wall, without identifying microscopic wall data across different orientations.

## 1. Flat-end observations

Take the flat reference end and the plus comparison sign, enough by [(D13)](currents.md). Let $n=W/2$, $s_j=e_{2j-1}+e_{2j}$ and $b_j=e_{2j}-e_{2j-1}$, using standard basis vectors. For $\theta=\theta_k=(k-1/2)\pi/W$ put
$$
 \begin{aligned}
 z&=\tfrac12\operatorname{arctanh}(\sin\theta/c),\\
 A(\theta)&=\cosh z\cos(\theta/2)-\sinh z\sin(\theta/2),\\
 B(\theta)&=\cosh z\sin(\theta/2)+\sinh z\cos(\theta/2).
 \end{aligned}
$$
By [the wave formula](period.md) the two evaluations in row $k$ of $V^tD^{-1}$ are
$$
    s_j\mapsto 2\sqrt{2/W}\, A(\theta)\cos((2j-1)\theta),
 \qquad
    b_j\mapsto-2\sqrt{2/W}\, B(\theta)\sin((2j-1)\theta).
$$
On $0\le\theta\le\pi/2$ the function $A$ stays positive. Set $w=B/A$ there and $w_*=w(\pi/2)=1+c$.

Write $B_0=V_0^tD^{-1}E$ for the flat leading matrix, whose $j$th column is the evaluation of $s_j$. The inverse is
$$
             (B_0^{-1})_{jk}=\sqrt{2/W}\,
                      \frac{\cos((2j-1)\theta_k)}{A(\theta_k)}
$$
by cosine orthogonality on the $n$ pairs. The flat graph has just one nonzero entry on each trailing row, in the column with reflected angle $\theta$, where its value is $-A(\pi-\theta)/A(\theta)$. This follows by reflection of the displayed evaluations.

## 2. Response to isolated changes

Let $I$ be the set of indices $j$ carrying a pulse. At such a site the particle counts on pairs $j,j+1$ change from $(1,1)$ to $(2,0)$. Thus we may simply replace the column $s_{j+1}$ by $b_j$, retaining $s_j$. This is an invertible change of basis within the new end plane. In [(D9)](defect.md) the reduced inverse now uses the matrix indexed by $I$
$$
           R_{ij}=(H b_j)_{i+1},\qquad H=B_0^{-1}V_0^tD^{-1}.
$$
Indeed the update column is $b_j-s_{j+1}$ with $Hs_{j+1}=e_{j+1}$. On the diagonal this gives
$$
           R_{jj}=\frac2W\sum_{k=1}^n
                    \big(\sin(2\theta_k)-\sin(4j\theta_k)\big)w(\theta_k).
$$
The diagonal stays bounded away from zero in absolute value by (D6), since the single replacement determinant differs only by a fixed nonzero factor from the standard choice of end columns. By (D8), taking $L$ a small constant times $d$, the off-diagonal part has norm $O(\log d/d)$. Thus
$$
           R^{-1}=\operatorname{diag}(1/R_{jj})+O(\log d/d)
$$
in operator norm. We use $W$ sufficiently large at each fixed $d$.

As $j,n-j\to\infty$ the second sine sum in $R_{jj}$ vanishes after normalization, by summation by parts since $w$ has bounded variation and the geometric sum is bounded by $C W/\min(j,n-j)$. Hence the bulk diagonal limit is
$$
 C=\frac2\pi\int_0^{\pi/2}\sin(2\theta) w(\theta)\,d\theta
         =\frac{2(1+c)}{\pi}-1.
$$
Indeed $w=\tan((\theta+\arcsin(\sin\theta/c))/2)$, or equivalently
$$
           w(\theta)=(1+c)
              \frac{\sqrt{1+\cos^2\theta}-c\cos\theta}{\sin\theta}
$$
away from zero, by the addition formulas. Use
$\int_0^1\sqrt{2-u^2}\,du=1/2+\pi/4$ and $\int_0^{\pi/2}\cos^2\theta\,d\theta=\pi/4$.

## 3. First sine test

Take trailing row one and leading column $n$ in (D9), and let $\theta=\theta_n=\pi/2-\pi/(2W)$. The graph difference at that entry is $\xi^tR^{-1}\eta$ with
$$
 \begin{aligned}
 \xi_j&=-2\sqrt{2/W}\left(B(\pi-\theta)
           +\frac{A(\pi-\theta)}{A(\theta)}B(\theta)\right)
                   \sin((2j-1)\theta),\\
 \eta_j&=\sqrt{2/W}\cos((2j+1)\theta)/A(\theta).
 \end{aligned}
$$
For the first line subtract the leading evaluations times the flat graph from the trailing ones. This kills the subtracted old column and leaves the indicated expression for $b_j$. The second line is the corresponding row of $B_0^{-1}$.

Each vector has norm $O(d^{-1/2})$, and uniformly in $j$
$$
           \xi_j\eta_j=\frac{4w_*}{W}\sin(2\pi j/W)+O(W^{-2}).
$$
Here the two signs are opposite in $\sin((2j-1)\theta)$ and $\cos((2j+1)\theta)$, canceling the leading minus. Replacing the inverse by its diagonal approximation costs $O(\log d/d^2)$. In the resulting sum replacing $R_{jj}$ by $C$ costs $o(1)$ as $W\to\infty$ at fixed $d$ by the bulk diagonal limit and the uniform individual bounds. The Riemann sum over $I$ now gives
$$
            \xi^t R^{-1}\eta=
                   \frac{4w_*}{\pi C d}+ O(\log d/d^2)+o(1).
$$
In (D13) the flat contribution vanishes and the graph difference contributes with factor $1/2$. The limiting first sine integral is $2m_1(+)/\pi$, proving (D17).
