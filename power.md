# A stretched exponential version of (Flat2)

There is an $\alpha<1$, depending only on the common bound on the heights, such that in (Flat2) of [flat-windows §2](flat-windows.md) one can use
$$
          G(P+2{\bf1}_I)/G(P)\le C\exp(C d^\alpha).               \tag{Ferm32}
$$
This includes its unequal-side version and both directions of the change. Thus $p_i/p_j$ and $q_i/q_j$ of (Ferm25), used also on general bounded profiles through the corresponding determinants, satisfy $C\exp(C |i-j|^\alpha)$ upper bounds on their nonzero supports.

Use the same exterior comparisons and repair as in that proof, with its fixed even $A$. In the final denominator move the $A$ downward and $A$ upward jumps to the first and last $L=\lfloor d^{1-\eta}\rfloor$ sites of the shortened interval, respectively. Take all jumps at mutual and edge distances at least $c_A L$ and with the two groups separated by at least $d/2$. Here
$$
                  \eta=\frac1{2A^2+3}.
$$
The repair costs at most $\exp(C_A L)$, so it suffices to give a polynomial lower bound for the determinant after moving the jumps.

Write $\theta_j=(j-1/2)\pi/(2n)$, $t_j=\sin^2\theta_j$, with $a,b$ ranging over full and empty pair positions. The reduced matrix in [flat-windows §1](flat-windows.md) has, up to row and column signs, leading term
$$
             M_{ba}=\frac{w_*}{n}
                    \frac{\sin\theta_b\cos\theta_a}{t_b-t_a}
$$
for the plus choice. The other choice interchanges sine and cosine in the numerator. In either case the error in each entry is $O_A(L^{-3})$, by [plateaux §1](plateaux.md), and the leading entries are $O_A(1/d)$, by the original reciprocal sines as the cross-group separations are at least $d/2$.

Let $S$ and $C_0$ be the maxima of $\sin\theta_j$ and $\cos\theta_j$, respectively, over the $2A$ positions. Put $r=L/d$, $B=(d/n)S C_0$. Each sine is at least $c_A r S$ and each cosine at least $c_A r C_0$. Indeed all positions are at least $c_A L$ from either end of the chain and the total span is at most $d+O_A(1)$, so the ratios of the distances to either end are bounded below by $c'_A r$. Also for any distinct positions $i,j$,
$$
                     c_A r^2 B\le |t_i-t_j|\le C_A B .
$$
For the lower bound use $\sin|\theta_i-\theta_j|\ge c_A L/n$ and $\sin(\theta_i+\theta_j)\ge c_A r S C_0$. The latter follows since $\sin(\theta_i+\theta_j)$ is comparable to $\min(\theta_i+\theta_j,\pi-\theta_i-\theta_j)$, while both individual sines and cosines satisfy the preceding bounds. The upper bound follows from the span and the addition formula.

The Cauchy determinant now gives
$$
  |\det M|\ge c_A
         \left(\frac{r^2 S C_0}{n}\right)^A
         \frac{(r^2 B)^{A(A-1)}}{B^{A^2}}
       = c_A d^{-A} r^{2A^2}.
$$
Indeed the two Vandermonde products have $A(A-1)$ differences altogether, and the denominator uses $A^2$ cross differences. The determinant error is $O_A(d^{-(A-1)}L^{-3})$, smaller by a factor $O_A(d^{-1})$ by our choice of $\eta$. This supplies the polynomial lower bound uniformly even near either end. Absorbing the polynomial and bounded lengths in the constants proves (Ferm32) with $\alpha=1-\eta$.
