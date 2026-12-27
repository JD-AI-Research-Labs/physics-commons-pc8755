# Locating the mean trace of a two-level diagonal wall

Keep the notation of [the entrance law](entrance.md). On the bottom even sites $2j$ write $v_j\in\{0,2\}$, with $v_0=v_n=0$. No restrictions beyond admissibility and a uniform bound are needed on the opposite end. Suppose
$$
      \frac1n\sum_{j=1}^{n-1}{\bf1}_{v_j=2}\delta_{j/n}
                   \longrightarrow \rho(x)\,dx,\qquad 0\le \rho\le1.
$$
This can always be arranged by subsequence extraction. Let $U$ be the entrance profile of this end, for either comparison sign. We prove
$$
    0\le U\le 2,\qquad U=0\text{ on }\{\rho=0\},\qquad
                  U=2\text{ on }\{\rho=1\}
             \quad\text{a.e., almost surely}.                    \tag{Ferm16}
$$
In particular this covers vanishing-density sets of pulses with no bound at all on the length of their runs. The proof uses the first moment only and works without a uniform operator bound for the end graph.

The bounds $0\le U\le2$ follow by comparing the distant-end law with the two flat laws of global height zero and two, as in [entrance §1](entrance.md), using the same sign and a flat zero distant end for the given data. The same argument gives stochastic order for profiles in ordered comparisons. More precisely couple ordered discrete fields, pass to a joint limit of sine averages, then let the macroscopic row approach the end. Order on all nonnegative sine polynomials implies order almost everywhere by the measure argument of that section. We use this procedure also with other uniform height bounds.

## 1. Cost of a single plateau

Let $G_e(P)$ denote the ground amplitude of [subexp §1](subexp.md), using the columns of [diagonal §1](diagonal.md). For $1\le i<j\le n$, changing the flat wall $O$ on the even sites $2i,\ldots,2(j-1)$ by an increment of $2$ replaces the column $s_j$ by $b_i$, with the notation of [pulse §1](pulse.md). For an increment of $-2$ interchange $i,j$. These are choices of basis. The absolute determinant of the basis change from the standard columns is two, from the pair $(s_i,b_i)$ in a full cell or its counterpart. Put
$$
  H=(V_0^tD^{-1}E_O)^{-1}V_0^tD^{-1},\qquad
  h_k=\frac1n\sum_{\ell=1}^n w_0(y_\ell)\sin(k y_\ell)
$$
as in [the six-site estimate](six.md). With $d=j-i$ and $l=i+j-1$, either order of the replacement has
$$
  2G_e(\text{changed wall})/G_e(O)=|(H b_i)_j|
            \ \text{or}\ |(H b_j)_i|
            = |h_d\pm h_l|
$$
in the sense that the two matrix elements in absolute value are the two choices on the right. Indeed these are the two products of a sine and a cosine in [(D19)](exact.md) and its sign-reversed counterpart. Height reversal swaps the comparison signs up to a common normalization, since $c+e$ and $c-e$ are reciprocal.

We claim uniformly for both signs
$$
       \frac{G_e(\text{changed wall})}{G_e(O)}
                           \ \ge\ c_0(1+d)^{-3}.               \tag{Ferm17}
$$
For bounded $d$ this follows from [(D6)](defect.md). The finite-height comparison in that proof for a change on a fixed-size arc needs only bounded data, and the final passage to ground amplitudes uses nonvanishing as proved in [subexp §1](subexp.md), also for odd $n$. For large $d$ put $l'=\min(l,2n-l)$, so $d<l'\le n$ and $h_l=h_{l'}$. For $1\le k\le n$ we have
$$
 h_k=w_* K_n(k)+O(k^{-3}),
       \qquad K_n(k)=(2n\sin(k\pi/(2n)))^{-1}.
$$
Indeed subtract $w_*(1-y/\pi)$ from $w_0(y)$. The removed contribution is exactly $w_*K_n(k)$ by [exact §1](exact.md). The remainder $g$ vanishes at both ends. Its sine coefficients, with integral normalization $1/\pi$, are
$$
                -\frac{g''(0)}{\pi m^3}+O(|m|^{-5})\qquad(m\ne0).
$$
This follows by integration by parts since $g''(\pi)=0$ by oddness of $w$ at zero. The smoothness here and through order five follows from the original trigonometric formula in [pulse §1](pulse.md). Summing the coefficients at $m=k+2nb$ with signs $(-1)^b$ gives the midpoint coefficient by absolute Fourier convergence. In particular for $n/2\le k<n$ the remainder in $h_k-w_*K_n(k)$ changes by only $O(n^{-4})$ in one step.

If $d<n/2$ then $K_n(d)-K_n(d+1)\ge c d^{-2}$ for large $d$, directly by differentiating. Thus $h_d-h_{l'}\ge c' d^{-2}$. If $d\ge n/2$, every successive difference $K_n(k)-K_n(k+1)$ for $d\le k<n$ is at least $c n^{-3}$, since the derivative vanishes linearly at $n$ in the scaled variable. The improved remainder difference gives $h_d-h_{l'}\ge c'n^{-3}$. Both $h_d,h_{l'}$ are positive for large $d$ by their leading terms. This proves (Ferm17).

## 2. Arbitrary wall and local flat pieces

For the given end $P$ put
$$
                Q=E_P(V_0^tD^{-1}E_P)^{-1}V_0^tD^{-1}.
$$
Write $Q^0$ for the flat-wall version. We prove two estimates for physical site indices $a,b$.
$$
 \begin{split}
   |Q_{ab}|&\le C(1+|a-b|)^3,\\
   Q_{ab}-(Q^0)_{ab}&=o(1)\quad\text{if } |a-b|\text{ is bounded and}\\
   &\hspace{9mm}\text{the distances from }a\text{ to both ends and every 2 tend to infinity}.
 \end{split}                                                     \tag{Ferm18}
$$
Here a 2 at even site $2j$ means $v_j=2$.

First consider an interval $I$ of $d$ consecutive interior even indices on which raising by two is admissible. Then
$$
              G_e(P+2{\bf1}_I)/G_e(P)\le C(1+d)^3 .
$$
To see it use the partition functions of finite rectangles with a distant flat end. For the ratio with and without the raise, increase every exterior datum to two, including the sides, corners and distant end. The ratio increases by log-supermodularity as in [subexp §1](subexp.md). Indeed the meet and join of the old raised and new unraised boundary give the old unraised and new raised boundary. All data are feasible, since the original values in $I$ are zero or two and both they and their raises are within two of the new exterior value. The same one-site fields up to constants apply with changed lateral constants, by [entrance §1](entrance.md).

Now translate the numerator down by two globally. It has the original heights of $I$ and exterior zero, versus exterior two in the denominator. This last quotient increases as the heights in $I$ are decreased to zero, again by log-supermodularity. The quotient then compares a flat zero law with a globally shifted copy of the law having just one negative plateau. All global shifts preserve the weights exactly. Let the rectangle length tend to infinity at fixed width and apply (Ferm17). This proves the claimed bound. For a lower move by two use reflection of heights about one and change the sign. Equivalently first decrease every exterior height to zero, shift the numerator up by two and increase the interior to two.

For the first line of (Ferm18), each nonzero row of $E_P$ contains a single one. Thus $Q_{ab}$ is a determinant ratio for replacing the corresponding column by the coordinate at $b$. For sites in distinct pairs this reduces one pair count by one and increases another by one, changing even heights by two on the intervening interval. If the destination pair was full the new determinant vanishes. Otherwise the new end columns give the standard ones up to order and possibly a restriction to one of the two allowed intermediate heights in a pair of count one. Indeed removing a coordinate in a full pair leaves just one coordinate, and adding a coordinate next to a sum column gives a full pair of basis determinant of absolute value one. Hence the absolute numerator is at most the amplitude of the unrestricted new profile, by positivity of the leading minors. For sites in the same pair it is at most the original amplitude. This proves the first line.

For the second line take a window of radius $L$ pairs around the pair containing $a$, flat throughout, at least $2L$ pairs from both corners and with $L\to\infty$. To bound local ratios compare the exterior of the window first with all zero, then with all two. For both comparisons include lateral and distant ends as above. If $a,b$ lie in different pairs of this window, moving the column changes a count-one pair to empty and another to full. By the same determinant calculation the absolute ratio is now exactly the unrestricted new amplitude divided by the old one. Its sign is fixed by the local column order. This ratio lies between the corresponding two exterior comparisons by log-supermodularity, with direction according to whether the move raises or lowers. In a single pair the ratio is a probability of one of the two intermediate heights, so it too is bracketed by the exterior comparisons by monotonicity. Take the distant-end limit.

The lower exterior gives $Q^0$. The high exterior after global translation is flat with a single negative plateau of length $2L+O(1)$. Write $i,j$ for the two affected pair positions, where $s_j$ is replaced by $b_i$ in the basis used above. By the single-column inverse formula the projection changes from $Q^0=E_OH$ by
$$
                  \frac{(I-Q^0)b_i\, e_j^t H}{(H b_i)_j}.
$$
Here $e_j$ is the $j$th pair coordinate. For indices in the middle of the window each factor of the numerator is $O(1/L)$. Indeed $Hs_k=e_k$ and the entries of $Hb_k$ are signed sums of the two sine coefficients used in §1, with both frequencies at distance at least $cL$ from $2n\mathbb Z$. The denominator has magnitude at least $c/L$, since the difference frequency is $2L+O(1)$ and the sum frequency is at distance at least $4L-O(1)$ from $2n\mathbb Z$. This follows from the leading $K_n$ terms in §1, taking $L=o(n)$ if necessary. Thus the local entries differ by $O(1/L)$, proving (Ferm18).


## 3. Recovering the mean on the pure-density sets

For fixed $k>0$, any bounded end data and either sign,
$$
  E\int_0^1 U(x)\sin(k\pi x)\,dx
     =\frac{2}{k\pi}\lim_W
         \operatorname{Tr}(Q D C_k D^{-1}) .                    \tag{Ferm19}
$$
Indeed, the linear coefficient in $s_k$ of (Ferm12) equals the sum of the limiting graph entries $Z_{a,1-b}$ with $a+b-1=k$, since the sign from moving the particle back cancels the sign in (Ferm9). In spectral coordinates $Q$ is conjugate by $DV$ to the projection with blocks $(I,0; Z,0)$. The cross block of $V^t C_k V$ uses just these entries with coefficient $1/2$, and the pure leading trace is $(e/2){\bf1}_{k\ {\rm odd}}$ by [diagonal-modes §2](diagonal-modes.md). This proves (Ferm19) by comparing linear coefficients. All limits here and below refer to subsequences with fixed graph entries converging.

Now use $v_j\in\{0,2\}$ again. Define $K=\Delta+[D,X]D^{-1}$ and $X_a=a-1/2$, $\Delta_a=(-1)^a/2$ as in [the local formula](local.md), in the finite interval. In the Taylor expansion (D26) with $\eta=k\pi/W$ the remainder in entry $(a,b)$ is at most $C\eta^2 e^{-c|a-b|}$. In fact $D^{\pm1}$ have uniform exponential decay by the power series, and each summand in the commutator remainder gains at most the square of the index distance, absorbed by weakening the decay. This gives a trace error $O_k(W^{-1})$ in (Ferm19) by the first line of (Ferm18). Likewise moving the sine test through $K$ and evaluating at $2j$ within each pair after the prefactor $\eta$ costs $O_k(W^{-1})$. The trace of the pair-constant part is just its trace on the end space. Thus (D26) gives as in [local §3](local.md)
$$
 E\int_0^1 U(x)\sin(k\pi x)\,dx
  =\lim_W\frac1n\sum_{j=1}^n
     \left[v_j-\sum_{a=2j-1}^{2j}\big((Q-Q^0)K\big)_{aa}\right]
                      \sin(k\pi j/n).
$$
Here we have subtracted the flat formula, whose limit is zero by [entrance §1](entrance.md).

The quantities in square brackets are bounded by the polynomial bound and exponential decay. By truncating the exponential tails and then using the second line of (Ferm18), they are uniformly as small as desired outside a sufficiently large fixed neighborhood of the 2's and corners. In particular any subsequential weak limit of their empirical signed measures is $EU(x)\,dx$, by boundedness and the sine tests. For any $\epsilon>0$ its total variation is dominated by
$$
                      (\epsilon+C_\epsilon\rho(x))\,dx .
$$
Indeed indices within a fixed neighborhood of the 2's are bounded in counting measure by a finite sum of translates of the pulse counting measure, each having the same normalized weak limit. The bounded corner sets vanish in the limit. Taking $\epsilon\downarrow0$ proves $EU=0$ on $\{\rho=0\}$. By nonnegativity this holds for $U$ itself almost surely.

For $\rho=1$ use symmetry in the local calculation. Translate the given model globally by $-2$ and reverse height. Its even end has lateral heights two, interior values $2-v_j$ and opposite comparison sign. The estimates in §2 continue to hold for this choice of corners. In the global bound, the exterior comparison up to two or down to zero is still valid. At a local flat-zero window, both exterior comparison levels are still valid, since this window stays far from the corners. The projection formula for this new end uses physical increments relative to its common lateral height two. Thus in (Ferm19) add the sine integral of the constant two to the right, and use $v_j^{\rm new}-2$ in the pair-constant part of (D26). These changes cancel in the displayed empirical formula, which holds with $v_j^{\rm new}=2-v_j$. The new entrance profile is $2-U$ by the same height transformation, with the distant flat level correspondingly transformed. In particular $2-U\ge0$. This gives the other pure-density assertion in (Ferm16).
