# Examples forcing a linear height exponent

The dependence on the height in the power of the distance in [(Plate1)](plateau-ratio.md) has the correct leading slope. In the following $m$ may grow with the half-width $n$. For each integer $1\le m\le n/2$, use common lateral height $m$ and the even-site end profile
$$
          v_{2j}=m-2\min(j,n-j,m),\qquad 0\le j\le n .
$$
For odd $m$ this uses the opposite height parity, or one may translate all heights by one. Raise the interior even sites $2,\ldots,2n-2$ by two to form $P'$ from $P$. The changed profile also stays in $[-m,m]$. For the comparison sign giving the $\sinh$ kernel of (Plate4), we have with numerical $K$
$$
    e^{-K m}\left(\frac n m\right)^{4m-1}
       \ \le\ \frac{G(P')}{G(P)}\
       \le\ e^{K m}\left(\frac n m\right)^{4m-1}.             \tag{Plate8}
$$
This sign is available by the two sine-cosine product choices in [plateaux §1](plateaux.md). For fixed $m$ the power is exact.

In the notation of [the integral comparison §§2–3](plateau-ratio.md) the ratio is $2B_{m-1}(1,1)/B_m(0,0)$. For the upper bound repeat (Plate7) with the integration range $m/(2D)\le t\le m/D$, $D=n$. Here $m/D\le1/2$. The measure in $t$ gives length of order $m/D$, the two hyperbolic factors divided by $\cosh(nt)$ give at least $e^{-Km}(m/D)^2$, and each Vandermonde ratio gives at least $c(m/D)^2|Dt_j/m-Dt/m|$. The Jensen bound in the variable $Dt/m$ is unchanged. The factor $2/m$ is absorbed by the exponential. This proves the upper bound.

For the other direction let $\eta$ be the image under $y=2\cosh t$ of
$$
        \frac{\sinh^2(t/2)}{\cosh(nt)}\,d\rho(t)
$$
with $\rho$ from (Plate3). Since the polynomials in (Plate6) are monic, we have $B_m(0,0)=2^m H_m(\eta)$ directly by the Gram determinant in (Plate4). For $B_{m-1}(1,1)$ the two determinants under the integral have first index shifted by one. By (Plate6) with $q=1$, after taking out the $\sinh(t_j/2)$ and Vandermonde factors, the remaining factor in each determinant is
$$
        \frac{\int_{-2}^2\prod_{j=1}^{m-1}(y_j-x)\,\xi(dx)}
             {\int_{-2}^2\xi(dx)}\ \ge\ c\,2^{m-1}
$$
by restriction to $x\le0$. Consequently $B_{m-1}(1,1)\ge 2^{m-1}c^2 4^{m-1}H_{m-1}(\eta)$. The norm minimum for the next monic polynomial gives
$$
 \frac{H_m(\eta)}{H_{m-1}(\eta)}
 \le \int (y-2)^{2m-2}\,\eta(dy)
 \le C^m\int_0^\infty t^{4m-2}e^{-nt}\,dt
 \le e^{K m}(m/n)^{4m-1}.
$$
We used $2\cosh t-2\le C t^2$ on the fixed support and the elementary factorial integral. This proves (Plate8).

The first pair is empty in $P$ and the last is full. Moving one occupied coordinate of the last pair to one coordinate of the first gives the new single counts with both intermediate heights specified. Summing the four positive amplitudes recovers $G(P')$. By [the replacement calculation](plateaux.md) this gives
$$
   \sum_{x\in\{2n-1,2n\}}\sum_{y\in\{1,2\}} |Q_{xy}(P)|
                        =G(P')/G(P).
$$
Thus a single long-range entry has at least one quarter of the lower bound. This lower estimate holds also on some fully specified completion of $P$ with heights bounded by $m+1$. Indeed the corresponding entry is an average over completions with weights proportional to their positive leading amplitudes, by multilinearity in the untouched sum columns.

For equal lateral heights $Q=D(V_0+V_1Z)V_0^tD^{-1}$ by spectral decomposition. Thus either family also has $\log(1+\|Z\|)\ge (4m-1)\log(n/m)-K'm$. In particular no exponent sublinear in the height can suffice even with an arbitrary finite prefactor depending on that height.
