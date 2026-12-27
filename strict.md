# Strict comparison at a positive density of changes

Let $P\le P'$ be two sequences of binary ends with heights in $\{0,2\}$, lateral heights zero and the same widths. Extract joint subsequences as in [the binary theorem](two-level.md). Denote the limiting densities of twos by $\rho,\rho'$ and deterministic end traces by $u,u'$, respectively. Then
$$
          u\le u'\ \text{ a.e.},\qquad
          u<u'\ \text{ a.e. on }\{\rho<\rho'\}.                \tag{Ferm28}
$$
This is a local statement even for limits of highly inhomogeneous data. In particular no positive lower bound on the density difference is required uniformly over that set.

## 1. An analytic estimate

Use the notation of [the two weights](weights.md), including the **plus** sign. We prove that, given $\epsilon>0$, all but at most $\epsilon n$ sites eligible for an increase have $p_{j+1}q_j\ge c_\epsilon>0$, uniformly over the wall. Consider
$$
   F(z)=1-\frac{w_*}{n}\sum_{a\in A}\frac{y_a u_a}{z-t_a},
       \qquad
   G(z)=1+\frac{w_*}{n}\sum_{b\in B}\frac{x_b v_b}{z-t_b}.
$$
By positivity in [weights §2](weights.md) and (Ferm26), the pole masses in each sum are nonnegative and total at most an absolute constant, including the factor $w_*/n$. In the upper half-plane $F$ has positive imaginary part and $G$ negative imaginary part, except for the empty sums where they are one.

Fix $0<\delta<1/4$ and consider $\delta n\le j\le(1-\delta)n$. For each of these indices put $z_j=t_j+i/n$, with $i$ the imaginary unit. Then for either function $H=F,G$ and $0<h<1$,
$$
            \#\{j\text{ in this range}: |H(z_j)|<h\}
                              \ \le C_\delta n\sqrt h .         \tag{Ferm29}
$$
In fact take $H^{-1/4}$ in the principal branch. Its real part is positive harmonic and at least $|H|^{-1/4}/\sqrt2$. For the stated square-root bound one can instead rotate $H^{-1/2}$ by $e^{i\pi/4}$ for $F$, and by $e^{-i\pi/4}$ for $G$. Then the real part $V$ is positive harmonic and at least $|H|^{-1/2}/\sqrt2$ throughout the upper half-plane. At a fixed point $iY$, $Y>2$ sufficiently large, $|H(iY)-1|\le1/2$ by the mass bound. The Poisson formula above the line of height $1/n$ thus gives
$$
                         \int_{-1}^2 V(x+i/n)\,dx\le C .
$$
For each finite system the rotated function is bounded on and above this line, tending to a constant at infinity, so this application of the formula needs no boundary limit at a pole. The $t_j$ under consideration have spacing at least $c_\delta/n$. Integrate on disjoint intervals about them of length $c'_\delta/n$ using Harnack's inequality in disks of radius $1/(2n)$ to lower bound the integrand by a constant times $V(z_j)$. This proves (Ferm29).

For bulk $k$, say $\delta n/2\le k\le(1-\delta/2)n$, (Ferm23) and the coefficient bound of [plateaux §1](plateaux.md) give
$$
 R_{ka}= \frac{w_*}{n}\frac{x_k y_a}{t_k-t_a}
                       +O_\delta\big(|k-a|^{-3}\big)
                         \quad(a\ne k).                        \tag{Ferm30}
$$
Indeed the two leading sine terms use denominators $2n\sin(\phi_k-\phi_a)$ and $2n\sin(\phi_k+\phi_a)$, whose reciprocal sum is $x_k y_a/[n(t_k-t_a)]$. The sum index stays a distance at least $c_\delta n$ from both endpoints. The same formula and error hold for $R_{bk}$ with $b\ne k$, using numerator $x_b y_k$ and denominator $t_b-t_k$.

For an eligible bulk $j$ the pair $j+1$ is nonempty and pair $j$ nonfull. Pick a nonfull $k$ within one of $j+1$, possible since a binary wall cannot have adjacent full pairs. Then (Ferm24) bounds
$$
         \left| x_k-\sum_{a\in A} R_{ka}u_a\right|
                       \le C p_{j+1}.
$$
For an empty $k$ the expression vanishes by the system, for a single $k$ use (Ferm27). Replace the matrix by (Ferm30), divide by $x_k$ and change $t_k$ to $z_j$ in the denominator to obtain $F(z_j)$ up to errors. The last change costs at most
$$
           C_\delta\sum_{a\in A}\frac{y_a u_a}{(1+|k-a|)^2},
$$
since $|z_j-t_k|\le C/n$, $|t_k-t_a|\ge c_\delta |k-a|/n$ and $|z_j-t_a|\ge c_\delta(1+|k-a|)/n$. For the error of (Ferm30) use $y_a\ge c_\delta$ within $\delta n/4$ of $k$ and $\sum u_a\le C n^2$ elsewhere by (Ferm26) and $\min_a y_a\ge c/n$. Thus it is bounded by the same sum up to constants and an additional $C_\delta/n$. For any fixed integer $L\ge4$, use (Ferm27) to absorb terms with $|a-j|\le L$ into the local weight. This gives
$$
     |F(z_j)|\le C_{\delta,L}p_{j+1}
                   + C_\delta/n
                   + C_\delta\sum_{\substack{a\in A\\|a-j|>L}}
                                    \frac{y_a u_a}{|a-j|^2}.
$$
The identical argument for $G$ picks a nonempty pair within one of $j$, using the transposed system in (Ferm24) and the second form of (Ferm30). It gives
$$
     |G(z_j)|\le C_{\delta,L}q_j
                   + C_\delta/n
                   + C_\delta\sum_{\substack{b\in B\\|b-j|>L}}
                                    \frac{x_b v_b}{|b-j|^2}.
$$
Each last sum has average $O(1/L)$ over the full chain by (Ferm26). Choose first $\delta$ small compared with $\epsilon$, then $h$ so that the exceptions of (Ferm29) use at most $\epsilon n/4$ in total, then $L$ so large that by Markov's inequality both tails are below $h/4$ including their constants except on at most $\epsilon n/4$ sites. Taking $n$ sufficiently large proves the exceptional-set estimate.

## 2. A global increase

For every $\lambda>0$ there is $c(\lambda)>0$ such that if $P\le P'$ differ at at least $\lambda n$ interior sites, then
$$
                  z(P')-z(P)\ge c(\lambda)
$$
for all sufficiently large $n$. Raise the required sites one by one. While at least $\lambda n/2$ remain, apply §1 with $\epsilon=\lambda/4$ to the **current** wall to find one required site with $p_{j+1}q_j\ge c_\epsilon$. Every binary word is admissible. By (Ferm22) the cost at each such step is at least $c_1 c_\epsilon/n$, and all subsequent increases are nonnegative.

The order of the limiting traces follows by boundary comparison. By (Ferm19) at $k=1$ the global increase gives
$$
          \int_0^1 (u'-u)\sin(\pi x)\,dx\ \ge\ c(\lambda)/\pi     \tag{Ferm31}
$$
when the same density threshold holds along the sequence.

## 3. Localizing to an interval of agreement

Suppose the two words agree on an open interval $J\subset(0,1)$, in the sense that they agree at every index with $j/n\in J$ for all large widths. We prove $u=u'$ there almost everywhere. It suffices to work on a smaller closed subinterval of positive length contained in $J$.

Choose an interval of consecutive interior indices $I$ covering this smaller interval, with the two ends of $I$ tending in scaled coordinates to interior points of $J$ strictly outside the smaller interval. Arrange that retaining the original $P$ on $I$ and adding two everywhere else, including both lateral walls, is admissible. At the left endpoint $l$ we need $v_{l-1}\le v_l$ and at the right endpoint $r$ we need $v_{r+1}\le v_r$. Either condition can be obtained by moving that endpoint by at most one pair, since two strict rises or drops in a row are impossible. Denote the new profile by $\widehat P$. It dominates $P'$, and after subtracting two its end space shares $n-1$ column directions with $P$ since only one pair count falls by one and one rises by one.

Extract a limiting entrance profile $\widehat U$ for this modified end with its absolute heights restored. It may a priori be random. Comparison with $P'$ gives $\widehat U\ge u'$ a.e. Use flat distant ends at the respective lateral levels for these comparisons. The shared columns and [two-level §2](two-level.md) give $\widehat U-u\in2\mathbb Z$ almost everywhere. Also $\widehat U\le 2$ on the smaller interval by comparison with the wall at two on $I$ and four outside $I$, with sides and distant end at four. Indeed the latter is a translated binary end, with pure density at two throughout the smaller interval, so (Ferm16) applies. Thus where $u>0$ we have $u=u'$ a.e. on the smaller interval. Where $u=0$ the common density vanishes by (Ferm16) and (Ferm20), hence $u'=0$ there as well. This proves locality by a countable exhaustion.

## 4. Local strictness

If the set $B=\{\rho'>\rho,\ u'=u\}$ had positive measure, its density gain $\int_B(\rho'-\rho)$ would exceed some $2\lambda>0$. Choose a finite union of open intervals $J\subset(0,1)$ with symmetric difference from $B$ of measure less than $\lambda$ and so small that $2|J\setminus B|<c(\lambda)/\pi$. Form an intermediate word by changing only the sites in $J$ from $P$ to $P'$. After further extraction this gives a deterministic intermediate trace between $u$ and $u'$. There are at least $\lambda n$ changes for large $n$ by weak convergence and the finite boundary of $J$. By §3 the intermediate trace agrees with $u$ outside $J$ a.e., and order gives equality on $B$ a.e. Since all three traces lie between zero and two, (Ferm31) is violated. This proves (Ferm28).
