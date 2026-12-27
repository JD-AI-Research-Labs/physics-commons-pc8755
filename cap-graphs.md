# Compactness for an entire cap

Use the [diagonal transfer](diagonal.md) at the free-fermion point with either comparison sign, $W=2n$. We show how to obtain [(Ferm1)](subexp.md) when the initial state is itself a sum over a fluctuating zigzag. The critical inputs are a rough height bound in a doubled domain and moments of **linear** height tests in a single domain. A bound on the height of every possible zigzag is unnecessary.

## 1. Hypotheses and first bound

Let $C$ be a nonzero decomposable $n$-vector on the $W$ physical coordinates. In the occupation basis it has nonnegative entries $c_P$ indexed by fully specified zigzags with end heights zero. Finite terminal weights already included in $C$ are allowed. The scalar $G(C)=\sum_P c_P G(P)$ is positive by [subexp §1](subexp.md), so its spectral column space is a graph $Z(C)$ over the vacuum. Use
$$
      Z_r=\Lambda_1^r Z(C)\Lambda_0^{-r},
      \qquad
      (Z_r)_{a,1-b}=e^{-r(\gamma_a+\gamma_b)} Z(C)_{a,1-b}
$$
in the indexing there. All norms of graphs below are Hilbert–Schmidt norms. Put $\pi(P)=c_P G(P)/G(C)$. The entire normalized exterior vector, hence each signed graph minor, is the $\pi$-average of its counterparts for $P$.

Take the following hypotheses. The assumptions apply uniformly over the cap family as $W$ tends to infinity.

* At every physical time $u=m-1/2>0$ consider two copies of $C$ connected by the transfer in (D1). With probability at least $1/2$ both joining zigzags have all heights bounded by $(\log W)^B$ for some fixed $B$.
* Attach a semi-infinite strip to $C$, meaning the limit at fixed $W$ of the actual modified transfer with a flat terminal end tending to infinity. At each integer row $r\ge1$ the heights $h_i$, $0\le i\le W$, of its zigzag satisfy
$$
 \left\|\frac1l\sum_{i\in I}w_i h_i\right\|_{L^p}
       \le C_0 p^{C_0}(1+\log(W/l))^{C_0},\quad p\ge2,             \tag{CG1}
$$
for intervals $I\subset\{1,\ldots,W-1\}$ of length $l$ and deterministic complex $|w_i|\le1$. It suffices to assume this for $l\ge W/(\log W)^A$ for every fixed $A$, allowing $C_0$ to depend on $A$.

Our conclusion for every fixed $\epsilon>0$ is
$$
              \sup_{r\ge\epsilon W}\|Z_r\|\le C_\epsilon .         \tag{CG2}
$$
By Cauchy–Binet this implies (Ferm1), with $C$ in place of the bounded deterministic end. Indeed the squared norm of the damped exterior vector is $\det(I+Z_r^*Z_r)\le\exp(\|Z_r\|^2)$ and $W G_{A,B}\le c_2 E(A,B)$ in [subexp §1](subexp.md). One can consequently use all of [the slice calculation](bosons.md), including positive limiting overlaps between two such states.

First we prove
$$
                 \log(2+\|Z_r\|)\le(1+W/r)(\log W)^{B_1}
                            \qquad(r\ge1).               \tag{CG3}
$$
By (Ferm2), at physical times the following sum is termwise nonnegative:
$$
 H_u(C,C)=\sum_{P,Q}\pi(P)\pi(Q)H_u(P,Q)
                             =\det(I+Z_{u/2}^*Z_{u/2}).
$$
Normalized by the left side, these weights give the actual pair law in the first hypothesis. For the retained $P$, [the growing-height estimate (Plate2)](plateau-ratio.md) gives $\log(2+\|Z(P)\|)\le(\log W)^{B_2}$. At such physical $u$ the logarithm of $H_u(P,P)$ is bounded by
$$
       \sum_{a=1}^n\log(1+\exp(2(\log W)^{B_2}-c a u/W))
                                     \le C(1+W/u)(\log W)^{2B_2}
$$
by the row form of Hadamard's inequality. Use Cauchy–Schwarz in (Ferm2) for the retained mixed pairs. Their contributions sum to at least half the total, so the same bound holds for $\log H_u(C,C)$ up to $\log 2$. Take $u$ just below $2r$, use monotonicity of the damped squared norm and retain the one-pair terms. This proves (CG3).

## 2. Analytic current tests

Write $K=(\log W)^A$, with a large fixed $A$ to be chosen using (CG3). Throughout §§2–4 impose the provisional condition at the integer row under study,
$$
            r\ge1,\qquad
            \log(2+\|Z_r\|)\le2\sqrt{\log W}.                    \tag{CG4}
$$
Let $\Psi$ be the signed exterior vector of the graph $Z_r$, vacuum coefficient one. We embed it in the infinite sea as in [bosons §§1–2](bosons.md). With $J_j$ defined there, let
$$
   J(z)=\sum_{j\ge1}z^{j-1}J_j,\qquad
   T(z_1,\ldots,z_m)=\langle\Omega|\prod_i J(z_i)|\Psi\rangle.
$$
This series for $T$ is finite since all moves decrease energy. Put $\delta(z)=1-|z|$. For any fixed $L$ and
$$
      2\le k\le K,\qquad m\le (1+\log K)^L,\qquad
                 \delta(z_i)\ge1/k
$$
we claim
$$
       |T(z_1,\ldots,z_m)|
           \le\prod_{i=1}^m
              \frac{C m^C(1+\log k)^C}{\delta(z_i)}.               \tag{CG5}
$$
Here and below thresholds in $W$ may depend on $L$, but the constants in (CG5) can be taken independently of $L$.

Let $C_j$ be the physical diagonal cosine matrix of [bosons §3](bosons.md). Use twice that normalization. For $1\le j\le M=\lceil K(\log W)^2\rceil$ set
$$
   B_j=2V^t C_j V,\qquad \widehat B_j=2V^t D^{-1} C_j D V .
$$
For a one-particle matrix $B$, write $d\Gamma_0(B)=d\Gamma(B)-\operatorname{Tr}_{0}B$ where the trace is over the leading $n$ coordinates. Let $X_j$ be twice the physical cosine sum of the occupations at this row minus $\operatorname{Tr}_{0}\widehat B_j$. Then
$$
     E\prod_i X_{j_i}
            =\langle\Omega|\prod_i d\Gamma_0(\widehat B_{j_i})|\Psi\rangle,
$$
by taking the terminal distance to infinity for fixed $W$ in the insertion formula of [bosons §3](bosons.md).

Here are uniform error details. On vectors with at most $q$ particle-hole pairs, $d\Gamma_0(B)$ maps into at most $q+1$ pairs and has norm at most
$$
        C(q+1)\big(\|B\|_{\rm op}+\|B_{01}\|_{\rm HS}
                                      +\|B_{10}\|_{\rm HS}\big).
$$
Indeed the two diagonal blocks act additively on at most $q$ particles and $q$ holes, using the negative transpose for holes after centering. A creation block wedges one particle and one hole. For an output with $j$ pairs there are $j^2$ choices for the last pair, so Cauchy–Schwarz and summation give norm at most $j$ times the block Hilbert–Schmidt norm. Annihilation follows by taking adjoints. These estimates also hold for the infinite shifts defining $J_j$ and $J_{-j}$, with block norms $\le\sqrt j$ and operator norm one on the one-particle space.

For $B_j$ the parenthesis is $O(1+\sqrt j)$ by the cosine shift with reflections in [diagonal-modes §2](diagonal-modes.md). For $\widehat B_j-B_j$ it is $O(j/\sqrt W)$ since the operator norm is $O(j/W)$ by the commutator estimate there. Each vacuum word of length $m$ needs only the components of $\Psi$ with at most $m$ pairs. Their norm is at most $(1+\|Z_r\|)^m$ by Cauchy–Binet, or by expanding elementary symmetric functions of squared singular values. Thus one may replace every $\widehat B_j$ by $B_j$ in the moment above with error at most $W^{-1/2+o(1)}$, uniformly for the indicated lengths. All polynomial factors in $m,M$ raised to powers $O(m)$ and even the norm bound under (CG4) are $W^{o(1)}$. From the vacuum a length-$m$ product for $B_j$ with $j\le M$ now agrees exactly with the corresponding product of $J_j+J_{-j}$. Its nontrivial moves stay within $mM$ of the Fermi index, so the reflected terms there are absent and the distant diagonal contributions have been subtracted.

By (Ferm8), moments of just the lowering operators are obtained from these last moments by summing over disjoint pairs, deleting each chosen pair $i,h$ with factor $-j_i{\bf1}_{j_i=j_h}$. Indeed moving the raising terms to the left gives Gaussian pair contributions with positive signs, inverted by this signed sum. Weight with $\prod z_i^{j_i-1}$ and sum. The accumulated replacement error is still $W^{-1/2+o(1)}$. In $T$ the omitted frequencies $j>M$ cost $o(W^{-1})$. To see this, use the same pair-sector bound for each $J_j$, and for one omitted factor use $|z|^{j-1}\le e^{-(M-1)/(2K)}e^{-(j-1)/(2K)}$. Each sum of $(1+\sqrt j)e^{-(j-1)/(2K)}$ is polynomial in $K$.

Each deleted pair now costs at most $C/(\delta(z_i)\delta(z_h))$ by the geometric series. It remains to estimate $X(z)=\sum_{j\le M}z^{j-1}X_j$. Write
$$
 f_i=2\sum_{j\le M} z^{j-1}\cos(j x_i),\qquad x_i=(i-1/2)\pi/W .
$$
The sum of the $f_i$ vanishes. The occupation part equals $\tfrac12\sum_{i<W}(f_i-f_{i+1})h_i$ by the unit-step encoding. Extending the geometric series to infinity changes every entry by $O(K e^{-M/K})$. The resulting rational functions have derivative in $x$ bounded by the sum of
$$
           \frac{C}{(\delta(z)+{\rm dist}(x\pm\arg z,2\pi\mathbb Z))^2}
$$
for the two signs. Partition the indices into blocks of lengths comparable to $W\delta(z)$, using the whole interval for $\delta$ near one. The sum over blocks of length times the maximum absolute difference is at most $C/\delta(z)$, by summing the inverse squares in units of $\delta(z)$. Thus (CG1) bounds the $L^p$ norm of the occupation part by $C p^C(1+\log k)^C/\delta(z)$.

The subtracted scalar is $O(1/\delta(z))$ as well. Without conjugation by $D$ each $\operatorname{Tr}_{0}B_j$ has modulus at most one by reflection. For $F=\operatorname{diag}(f_i)$ the trace norm of $[F,D]$ is bounded by $C\sum|f_i-f_{i+1}|$. This follows first for the nearest-neighbor $J=S-T$ of (D1) by summing absolute entries, then by the power series for $D$ with radius exceeding two and $\|J\|_{\rm op}\le2$. Hölder for the remaining factors and the bound $(C m)^m$ for the number of pair selections prove (CG5).


## 3. Principal minors

Use the analytic polynomial and its Cauchy correction
$$
      U(z,w)=\sum_{a,b=1}^n (Z_r)_{a,1-b}\, z^{a-1} w^{b-1},
      \qquad K_0(z,w)=\frac{1}{z-w}+U(z,w).
$$
For distinct $z_i$ let $M_{ij}=K_0(z_i,z_j)$ off the diagonal and $M_{ii}=U(z_i,z_i)$. For any index set $I$ define $C_I$ by the same rule with $U=0$. Then
$$
      \det M=\sum_{I\subseteq[1,m]}\det C_I\,
                          T((z_i)_{i\notin I}).                    \tag{CG6}
$$
In particular $U(z,z)=T(z)$.

To prove this fix distinct nonzero $z_i,w_j$ and put $R(x)=\prod_i(1-w_i x)/(1-z_i x)$. Initially take these arguments small. The vacuum coordinate of
$$
    \exp\left(\sum_{j\ge1}\frac{\sum_i(z_i^j-w_i^j)}{j}J_j\right)\Psi
$$
is the determinant of the leading block of $R(S)\binom{I}{Z_r}$, where $S$ shifts down one index on $[1-n,n]$, killing the first index. This follows by exponentiating the additive action as in [the four-point identity](quantized.md). Truncation here is exact since shifts only decrease indices and all sites to the left of the interval are filled.

The leading square block of $R(S)$ is unipotent. Multiplying its inverse into the leading rows gives the determinant of $I+L Z_r$ with
$$
 L_{1-b,a}=\sum_{j=0}^{b-1}[x^j]R(x)^{-1}\cdot [x^{a+b-1-j}]R(x).
$$
Extending the same coefficients to all $a,b\ge1$ gives the generating function
$$
  \sum L_{1-b,a} x^{b-1}y^{a-1}
            =\frac{R(y)/R(x)-1}{y-x}
            =\sum_{i,j}\frac{(C^{-1})_{ij}}{(1-w_i x)(1-z_j y)},
                    \qquad C_{ji}=\frac1{z_j-w_i}.
$$
For the last equality compare at $x=1/z_l$ for all $l$. After multiplication by $\prod_i(1-w_i x)$ both sides are polynomials of degree less than $m$ in $x$. Interchanging the order of the rectangular factors in $\det(I+L Z_r)$ thus gives
$$
                    \frac{\det[C_{ji}+U(z_j,w_i)]}{\det C}.
$$
All identities extend rationally. Multiply the vacuum expression by $\det C$ and then both sides by $\prod_i (z_i-w_i)$. Take the coefficient with degree one in each $\epsilon_i=z_i-w_i$ at zero. On the right absorb each $\epsilon_i$ into column $i$. Its degree-one coefficient is the corresponding column of $M$, giving $\det M$. On the left the poles from unchanged diagonal entries leave precisely the complementary subsystems in the expansion, while a derivative in the exponential supplies $J(z_i)$. This proves (CG6), also when one $z_i$ is zero by continuity.

We record two consequences under (CG4). First, whenever $\delta(z),\delta(w)\ge 1/k$,
$$
 \big|[1+(z-w)U(z,w)][1+(w-z)U(w,z)]-1\big|
           \le C(1+\log k)^C\frac{|z-w|^2}{\delta(z)\delta(w)}.   \tag{CG7}
$$
Indeed expand (CG6) at $m=2$ and use (CG5). Second, if the $z_i$ in (CG5) have mutual distances at least $k^{-B_3}$ for a fixed $B_3$, every principal determinant on $j$ indices has modulus at most $(C m^C k^C)^j$. This follows by expansion in (CG6). The constants in the second assertion may depend on $B_3$.

Here is an elementary directed-cycle consequence. If every principal determinant on $j$ indices of a complex $m$ by $m$ matrix is bounded by $D^j$, then every simple directed cycle of length $l$ has edge product in absolute value at most
$$
                         D^l\exp(C l^2\log(2m)).                  \tag{CG8}
$$
Divide by $D>0$, then take the maximum $H$ of the logarithm of the absolute product divided by squared length over cycles with nonzero product. Suppose $H>C\log(2m)$, and restrict to a maximizing cycle. Its length $l$ is at least two by the diagonal bounds. Diagonal similarity makes every cycle edge have modulus $e^{Hl}$. Any other entry on these indices closes a cycle of length $j<l$ using $j-1$ such edges, so its modulus is at most $e^{Hj^2-Hl(j-1)}\le e^{Hl-H(l-1)}$. This includes the diagonal. In the determinant of these indices the cycle term dominates the sum of all the others by a factor at least $e^{H(l-1)}/l!>2$ and itself has modulus greater than two. This contradicts the principal determinant bound and proves (CG8).

## 4. Control of one matrix entry by a return path

For $k\ge2$ write
$$
        N(k)=\log\left(2+\sup_{\delta(z),\delta(w)\ge1/k}|U(z,w)|\right).
$$
We prove, for $2\le k\le K/2$,
$$
            N(k)\le C(1+\log k)^C+\tfrac14 N(2k).                \tag{CG9}
$$
Only lengths polynomial in $1+\log k$ will occur in (CG8), so we can take $L$ in (CG5) sufficiently large once the exponents below are fixed.

By the two-variable estimate (CG7), with $2k$ there, for each $\delta(z)\ge1/k$ the function of $w$
$$
           1+(z-w)U(z,w)
$$
is zero-free on the closed disk $|w-z|\le R_z=\delta(z)/[C_1(1+\log k)^{C_1}]$, with $C_1$ a sufficiently large numerical constant depending on the moment bounds. This disk lies in $\delta(w)\ge1/(2k)$. Take the analytic logarithm vanishing at $z$. Its real part is at most $C+N(2k)$ and its first derivative at the center has modulus at most $C/R_z$ by (CG5). The Taylor coefficients beyond the first are bounded by $2(C+N(2k))R_z^{-j}$ at degree $j$, by Fourier expansion of the nonnegative harmonic function obtained by subtracting the real part from its upper bound. Hence if $|w-z|\le R_z/2$,
$$
       \log |1+(z-w)U(z,w)|
            \ge -C |w-z|/R_z
                   -C(1+N(2k))(|w-z|/R_z)^2.                   \tag{CG10}
$$

To bound $K_0(z,w)$ in the smaller disk, join $w$ back to $z$ along the straight chord. The length in the metric $|dx|/\delta(x)$ of this chord need not be logarithmic near the boundary. We therefore use the following polygonal path instead. If $|w-z|\le\delta(w)/2$, use the chord itself. Otherwise use radial segments from $w$ to zero and from zero to $z$. The total metric length is at most $C(1+\log k)$. Subdivide with steps at most
$$
           b\,\delta(x),\qquad b=[C_2(1+\log k)^{C_2}]^{-1}
$$
from each current point $x$, using steps of this exact size unless the end of a segment is closer. This uses at most $C(1+\log k)/b$ steps since $\delta$ is 1-Lipschitz. Choose $C_2$ large depending on $C_1$ and the constants in (CG10).

If the two endpoints have distance less than $b/(10k)$, (CG10) and the upper Taylor estimate bound the logarithm in modulus by $C |z-w|/R_z+C(1+N(2k))|z-w|^2/R_z^2$. By $|e^s-1|\le |s|e^{|s|}$ this bounds $|U(z,w)|$ by
$$
             \frac{C}{R_z}(1+N(2k))e^{C+N(2k)/16}.
$$
This suffices for (CG9), with the diagonal included by continuity.

Otherwise we can arrange the return path to have pairwise separations at least $b/(10k)$ and step lengths at most $2b\,\delta(x)$. Indeed keep the two endpoints, add in any order a maximal subset of the subdivision nodes separated from them and each other by that distance, and map every original node to a retained one within that tolerance. Consecutive images have distance at most $2b\,\delta(x)$ from their initial retained point. Delete self-steps and erase loops. The resulting simple path has no more steps than the original. The separations are at least $k^{-B_3}$ for a fixed $B_3$ by the choice of $b$.

Along this path sum (CG10). The number of steps times the squared bound on $|w-z|/R_z$ in each step is at most $C b(1+\log k)^{2C_1+1}$, with the constants here independent of $C_2$. Taking $C_2$ sufficiently large gives
$$
      \sum_{x\to y}\log|K_0(x,y)|
                      \ge -C(1+\log k)^C-\tfrac18 N(2k),
$$
since $|x-y|\le1$. Close the cycle with the desired entry $K_0(z,w)$. The upper bound from (CG8) has logarithm at most $C(1+\log k)^C$, by the second consequence of (CG6). This proves (CG9), since subtracting the pole costs at most $10k/b$ in absolute value.


## 5. Removing the provisional bound

We give details of the scales to obtain quantitative control. Fix an integer $D>2B_1+4$ for the exponent in (CG3), set $r_*=\lfloor W/(\log W)^D\rfloor$ and let
$$
      J_*=(\log W)^{2D+B_1+4}.
$$
Choose $A>2D+B_1+8$ in $K=(\log W)^A$. Consider first any integer $r\ge r_*$ obeying (CG4). For $2\le k\le 2J_*$ we may iterate (CG9) up to the last doubling below $K$. At the final argument $k'$ the trivial bound is $N(k')\le\log(2+K\|Z_r\|)$, by the two geometric series in Cauchy–Schwarz. This contribution is multiplied by at most $4(k/K)^2$, hence bounded by one for large $W$. Summing the other terms with the geometric weights gives
$$
               N(k)\le C(1+\log k)^C,\qquad 2\le k\le2J_* .
$$
Cauchy's coefficient bound on the two circles of radius $1-1/j$ therefore gives
$$
   \log(2+|(Z_r)_{a,1-b}|)\le C(1+\log j)^C,
                     \qquad j=a+b\le J_*.                        \tag{CG11}
$$
For $j>J_*$ use (CG3) at $r/2$ and the remaining exponential damping. The logarithm of the absolute value is at most
$$
            C(\log W)^{D+B_1}-c j/(\log W)^D
                         \le -c' j/(\log W)^D .
$$
Such entries contribute $o(1)$ to the squared norm after summing, since there are at most $j$ pairs at level $j$. Together these bounds imply
$$
                \log(2+\|Z_r\|)\le C(1+\log\log W)^C,
$$
strictly below $\sqrt{\log W}$ for large $W$. For each fixed $W$ the norm tends to zero as $r\to\infty$ and a single backward step increases the norm by at most a numerical factor. Thus (CG4) holds at **every** integer $r\ge r_*$, by backward induction. All constants here were uniform in those rows.

For any real $r\ge2r_*$ apply (CG11) at $r_*$ and keep the additional damping until $r$. For $j>J_*$ we may use the upper bound in (CG11) as well, by the just proved tail estimate. Hence
$$
      \log(2+\|Z_r\|)\le C(1+\log^+(W/r))^C .                    \tag{CG12}
$$
In fact the squared norm is bounded by the sum of $j\exp(C(1+\log j)^C-c rj/W)$. For $j\le C'(1+W/r)^2$ use the first term in the exponent alone. Above that cutoff the negative term dominates by at least $c'\sqrt j$ for sufficiently large $C'$. For $r_*\le r\le2r_*$ the estimate follows by monotonicity from the bound at $r_*$. This proves (CG2).

Finally take $r=W/\sqrt j$, $2\le j=a+b\le W$. If $r\ge r_*$ use (CG12), and otherwise (CG3), paying at most $C\sqrt j$ in the logarithm to remove the damping from this entry. In the latter case $\sqrt j>(\log W)^D$, so $(\log W)^{B_1}\le j^{1/4}$. This proves
$$
       \log(2+|Z(C)_{a,1-b}|)\le C (a+b)^{3/4} .                 \tag{CG13}
$$
Increasing $D$ proves the same statement with any fixed exponent exceeding $1/2$. In particular the physical projection $Q=E(LE)^{-1}L$ for a column matrix $E$ of $C$ and $L=V_0^tD^{-1}$ satisfies $\log(2+\|Q\|)\le C W^{3/5}$, by $Q=DV\binom{I}{Z(C)} V_0^tD^{-1}$.
