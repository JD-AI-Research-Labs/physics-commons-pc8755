# A finite formula for every periodic wall

Use the [mixed model](mixed-final.md) at $c=\sqrt2$. Take any periodic pattern of marks and bounded heights on the doubly infinite zigzag, with gaps one or two and compatible steps. The [local rule](mixed-rule.md) gives a constant effective height $H$ for its stationary orbit, or for a side made of repeats with bounded corner repairs. We give an exact formula using just the period, without a reflection assumption. Both the marked sites and their values can be asymmetric.

## 1. The formula

Choose a period $p$ divisible by four, repeating a smaller period if needed. Put $d=p/2$. Start at a mark $s_0$ of height $h_0$, number the following $p$ steps by $j=1,\ldots,p$, and put $x_j=j-1/2$. Form the $p$ by $d$ matrix $E$ of the cells as in [mixed input §1](mixed-input.md). For $0\le\beta\le2\pi$ form the $d$ by $p$ matrix $L(\beta)$ of rows in increasing order of the frequencies
$$
 \omega=(2\pi l+\beta)/p,\qquad -p/4\le l<p/4.
$$
Its row at $\omega$ has entries
$$
 L_{\omega,j}=\frac{e^{-i x_j\omega}}{\sqrt p}
   \left(\cosh z-i(-1)^{s_0+j}\sinh z\right),\qquad
 z=\tfrac12\operatorname{arctanh}(\sin\omega/c).
$$
Then $g(\beta)=\det(L(\beta)E)$ never vanishes on this closed interval, and
$$
       H=h_0+d+\frac1\pi\Delta_{[0,2\pi]}\arg g,\qquad
       e^{i\pi(H-h_0)}=\frac{g(2\pi)}{g(0)}.                   \tag{Pin7}
$$
The first formula takes a continuous argument. Section 5 gives a finite branch choice using just endpoint determinants. Their entries are algebraic since the frequencies there are rational multiples of $\pi$ and the half-angle factors use radicals.

## 2. A periodic projection

First work on the infinite line of steps. As in [periodic interpolation §1](period.md), split into waves having multiplier $e^{i\beta}$ under translation by $p$. In each such space the bulk matrices $S,T$ are the alternating nearest swaps, with $S$ pairing odd steps with their right neighbors in the **original** numbering. The displayed $L$ consists of the normalized conjugate wave rows multiplied on the right by $D^{-1}$. This follows from the formula for $J$ on waves in [periodic interpolation §2](period.md). A shift of origin only changes the parity convention and scalar phases. For $0<\beta<2\pi$ these rows are exactly the leading left eigenvectors of $AB$.

The independence proof in that section applies to these cells. For clarity, a vanishing real evaluation word has zero at each observed individual coordinate and opposite entries at every observed sum, so its maximum sign variation has lower density at least $d/p=1/2$. The disjoint sums need not start on the same parity. This bound persists under any fixed number of inverse transfer steps by the alternating-sign argument there. The asymptotic upper bound given there for combinations of waves is the largest absolute frequency divided by $\pi$. Thus no dependence is possible in the open interval. At either endpoint the coefficient of the single critical wave would have to be nonzero. A vanishing combination and its conjugate are independent because they use opposite critical waves. The two real solutions are periodic, so one nonzero real combination can be made zero at one additional unobserved coordinate or at a coordinate of a sum. In the latter case the whole sum pair vanishes. This gives one extra sign charge per period, again impossible. This proves nonvanishing.

Define
$$
       Y(\beta)=(L(\beta)E)^{-1}L(\beta),\qquad Q(\beta)=EY(\beta).
$$
On the infinite chain these define bounded operators from sites to slots and sites to sites, respectively. Their kernels are obtained by Fourier inversion over periods. For example the block of $Y$ between a row in period $a$ and a column in period $b$ equals
$$
       \int_0^{2\pi} e^{i(a-b)\beta} Y(\beta)\,\frac{d\beta}{2\pi}.
$$
The jump $Y(2\pi)-Y(0)$ has rank exactly one. Indeed the two row spaces of $L$ have $d-1$ common independent rows and their remaining rows are independent modulo that span by invertibility of $D$. Right multiplying by $E$ identifies each row space with the same slot space. The two inverse maps coincide on a hyperplane but are different. As all symbols are smooth on the closed interval, the above block for $a\ne b$ equals
$$
         \frac{Y(2\pi)-Y(0)}{2\pi i(a-b)}
                           +O_p((a-b)^{-2})                    \tag{Pin8}
$$
by two integrations by parts. Constants can depend on the fixed pattern.

## 3. Why the periodic projection gives the physical trace

We will identify the local projection used in (Mix7) far inside a long run of the period. We first specify the comparison geometry, then compare to the finite-word construction of [the local rule](mixed-rule.md).

### A finite cylinder

Take an integer number $N$ of copies of the period around a cylinder, with no winding in height. Require the bottom word and leave the top free. In the sector with $Np/2$ particles use the swaps with a minus across the seam, in both directions. The many-particle matrix for each half step has the correct nonnegative weights. In fact the pair meeting the seam can be moved to the front by a cyclic permutation. In a one-particle crossing the sign of moving past the other $Np/2-1$ particles cancels the seam minus, and in the two-particle sector the determinant remains $c^2-1=1$. The update of either parity determines the actual heights uniquely from the previous zigzag and the new occupations, including the vertex on the seam. One uses no side fields. Thus the usual sum of minors applies on the cylinder.

At fixed circumference let its height tend to infinity through full updates. For every bottom constraint the leading amplitude, up to a common factor, is the determinant against the leading left rows. Indeed the allowed one-particle twists are $\beta=(2k+1)\pi/N$ modulo $2\pi$, so there is no critical wave, and the leading exterior eigenvalue is simple. The many-particle transfer is primitive since an individual nearest particle-hole interchange and the identity have positive weight, and these interchanges connect the states. The free final state sums all occupations. Thus every ordered coordinate determinant has a common phase and positive modulus, including for changes of the bottom data. The ordinary meet and join comparisons of [mixed §4](mixed.md) apply before taking the limit, since they only use the local weights, the absolute ordering of the boundary data and parity. There are finitely many height assignments at each finite length even with a free top.

One can put the seam at any mark common to the inputs under comparison, away from tested cells. Equivalently a seam change conjugates the one-particle formulas by signs on the intervening arc. Determinant ratios for the same absolute constraints are unchanged. Use local entries in a common untwisted neighborhood of the test. For the unaltered repeated input the projection and the slot matrix on the cylinder use the finite Fourier sums for $Q,Y$ above. Thus their local entries converge to the indicated integrals as $N\to\infty$ at fixed displacements, also for any fixed finite list of sites. We will take this circumference limit before enlarging a local window.

### Upper and lower comparisons

Fix a window of radius $R$ in steps around the test, with $R$ large compared to the period. We allow a second input that coincides there with the periodic pattern and is bounded by a fixed constant elsewhere. In this application it will equal the flat even wall outside a finite interval. Form an upper comparison from the unaltered periodic pattern by raising its exterior by $2k$, for fixed sufficiently large $k$, using $k$ distinct left cuts and $k$ distinct right cuts. Take all cuts within the common window, at distances between $R/3$ and $2R/3$ from the test, mutually separated by at least $c_k R$. Each left cut loses one particle and each right cut gains one. This produces the required successively higher plateaux toward the exterior, with identical heights in the center. For the lower comparison exchange left and right. The cuts can be chosen as follows.

Choose a nonzero entry of the jump in (Pin8), in slot $m$ and step $j$ of a period. Use this same slot for every loss and this same step for every gain, in the respective copies. The gain is possible since if the coordinate were already in the cell space then $Y(\beta)$ applied to it would be constant. The loss is always possible by deleting the corresponding column. Keep all unaltered columns, inserting the new coordinate columns at the lost slots. If a full cell loses one coordinate it retains the other as a prescribed single step. If a coordinate joins a sum column, their determinant is of modulus one in the full cell. A gain in an empty two-step cell fixes a single step as well. These are allowable additional marks. At each upper cut the two adjacent marked heights do not decrease, and at least one increases by two. Every extra intermediate pin lies above or equal to all possible old values there. In a cell between two cuts with unchanged count and raised by at least two, even the smallest new completion dominates the largest old one. For instance on losing from a full cell the old intermediate was forced, and on gaining into an empty cell it was also forced. If a sum becomes full or empty the new intermediate is at least the old maximum. The lower cuts have the reversed property. Thus these data order the second input as required, by taking $2k$ large enough to dominate **all completions** outside the common window.

For either comparison let $F$ consist of the $k$ added columns and let $P$ select the lost slots. The replacement matrix is $PYF$. In the circumference limit it has entries from (Pin8) between the respective cuts. It is invertible with inverse $O(R)$ for all sufficiently large $R$. Indeed after multiplication by $R$ all its limiting matrices as $R\to\infty$ are nonzero scalar multiples of Cauchy matrices with separated real arguments, hence invertible by the Cauchy determinant. The projection update is
$$
               (I-Q)F(PYF)^{-1}PY .
$$
This follows by solving for the new slot coefficients or by the inverse update formula. At any fixed offsets about the center both outer factors are $O(1/R)$ by (Pin8). Consequently the local entries of the upper and lower projections differ from the original periodic ones by $O(1/R)$ after the circumference limit.

### Local ratios

Here are details on passing these entry estimates through the order comparison. Put the seam at a common mark in the central third, outside the bounded test. For matrix estimates on the window one may gauge the minus to the remote side of the cylinder. This only multiplies selected rows and columns by signs. In particular the matrix in the Cauchy argument can acquire separate row and column signs, which have no effect on its inverse bound. The local ratios can be read entirely on the original common side of the seam.

For a fixed entry near the center, the single replacement interpretation in [mixed §4](mixed.md) gives, up to a common local sign, a ratio for shifting the heights of a local interval of marks by two followed by at most two restrictions of free sites. This includes the identity interval. A zero by a missing source or dependent destination is the same in all three walls. For each comparison wall let $r$ be the unrestricted ratio, and for an additional prescribed pattern $D_0$ let $r p(D_0)$ include that restriction. These quantities are absolute local determinants in the original projection. Indeed only finitely many columns change in the common local cells. After matching their order, take the determinant on just the changed slots of the old slot matrix applied to the new columns. Each required slot row is an entry row of the projection since original columns have disjoint supports with entries one there. This works also for a restriction to a single higher choice at a newly free site.

For the comparison walls these quantities consequently differ by $O(1/R)$ in the circumference limit, since their local entries are bounded. The unrestricted ratio for the second input lies between those for the two comparisons by the meet and join sum inequality, with direction according to the interval shift. After this common local shift the conditional laws on free sites there are stochastically ordered. Thus the difference in probabilities of a prescribed pattern is bounded by the sum of the differences of upper-choice probabilities on the individual sites in the pattern, by an ordered coupling. This estimate passes from finite height to the leading law. It does not require dividing by small limiting ratios. If $r_*$ is the lesser of the two comparison ratios and $p_i^\pm$ are the respective one-site probabilities, then
$$
     r_*|p_i^+-p_i^-|
        \le |r^+p_i^+-r^-p_i^-|+|r^+-r^-|.
$$
Together with the unrestricted bound this controls the full restricted-ratio discrepancy by $O(1/R)$. Thus the second input has the same local entry estimates, in limsup as the circumference grows.

### The flat auxiliary wall

At fixed $R$ use as second input the finite window with ramps to a flat even wall in [the local rule](mixed-rule.md). On the cylinder its local projection limit is exactly the one used there. We justify this identification.

For the ordinary flat wall the normalized sum columns have range projection $(I+S)/2$. For both the finite strip and the twisted cylinder let $\Pi$ denote the positive spectral projection of $C=S+T$. From $SC+CS=C^2$ it follows that $\Pi S\Pi\ge0$ (on positive eigenvectors the compressed matrix is $C/2$). Hence the least singular value of the leading wave rows on the normalized columns is at least $1/\sqrt2$. Right multiplication of the wave rows by $D^{-1}$ costs at most
$$
         \exp(\tfrac12\operatorname{arctanh}(1/c))-1<1/\sqrt2
$$
in operator norm. The resulting projections have the same bulk limit on both geometries. Indeed center at the test, with the cylinder seam remote at an even mark on the flat part, so only a $T$-edge carries the seam sign. The finite $C,S,T$ converge strongly after zero padding to their doubly infinite versions. The positive spectral projections do so too by continuous approximation at zero, since there is no atom there for the whole-line adjacency operator. For a fixed vector the squared cutoff error is bounded by its spectral mass near zero, controlled using a continuous majorant. The projection formula for normalized flat columns $E_0$ is
$$
        E_0(E_0^*D^{-1}\Pi D^{-1}E_0)^{-1}E_0^*D^{-1}\Pi D^{-1}.
$$
The compressed inverses converge strongly by the uniform lower bound, extending the compressed operators by the identity off their finite intervals. This proves the assertion. The same holds for any fixed modification with bounded ramps to zero. The finite determinant update from flat has nonzero limiting denominator by the strip repair bound of [mixed §1](mixed.md), with constants allowed to depend on the fixed window. The two updates thus converge identically.

We may now take the growing windows in the triangular averages of [the local rule](mixed-rule.md). At each tested point the distance to the ends of the common window is at least a constant times its size. Use a smaller centered comparison window there. At fixed offsets the errors just obtained tend to zero uniformly over those points, since the phase within the period has only finitely many possibilities. The exponentially decaying tails of $K$ cost uniformly little by (Pin1) in the auxiliary strip limit and boundedness of the periodic projection. The whole-line commutator is the same in both calculations by the uniform exponential decay of $D^{\pm1}$. Thus the effective height is precisely the period mean of (Mix7) with the infinite periodic projection. Equivalently, writing $h_j$ for the interpolated heights as in (Mix4),
$$
      H=\frac1p\sum_{j=1}^p h_j
             -\frac2p\int_0^{2\pi}\operatorname{Tr}(Q(\beta)K(\beta))
                                      \frac{d\beta}{2\pi}.       \tag{Pin9}
$$
This uses only bounded local offsets before removing their cutoff. The shifted pair grouping in (Mix7) gives the same period mean when $s_0$ is odd.

## 4. A logarithmic derivative

Use $X_0=\operatorname{diag}(x_j)$ within the period and $X$ on the whole line, with the same origin. On transforming the period coordinate by the Fourier convention of §2, $X$ acts as $X_0+ip\partial_\beta$. Thus
$$
       K=\Delta+[D,X_0]D^{-1}-ipD'D^{-1}.
$$
Here primes are derivatives in $\beta$ and $\Delta$ is the displacement from the actual cell midpoint in [mixed final §1](mixed-final.md). The formula follows first on finitely supported sequences, or by differentiating the absolutely convergent kernel series. Writing $L=V_0^*D^{-1}$ for the wave rows in the definition of $L$, one has $ip(V_0^*)'=V_0^*X_0$. Hence
$$
    LK=L(\Delta-X_0)+ipL',\qquad
    \operatorname{Tr}(QK)=-\sum_b m_b+ip\,g'/g ,
$$
where $m_b$ is the midpoint of the cell supplying column $b$, repeated for both columns of a full pair. Indeed $(X_0-\Delta)E=E\operatorname{diag}(m_b)$. Interpolation gives
$$
      p^{-1}\sum_{j=1}^p h_j
                  =h_0+p/2-(2/p)\sum_b m_b,
$$
by summing the increments with each cell count spread uniformly over that cell. The two endpoint wave lists are conjugate after reversal. Therefore $|g(0)|=|g(2\pi)|$. Substitution in (Pin9) proves (Pin7), since $d$ is even.

## 5. Selecting the height and examples

The following procedure needs only the algebraic endpoint values in (Pin7).

1. Resolve all missing vertices to the lower allowed values. Begin with the completely prescribed alternating $0,1$ zigzag, or translate to the required parity. Its value is $3/4$ when even vertices have height zero. This also follows directly below.
2. Reach the prescribed completion by raising or lowering one residue at a time by two. One can first go to the pointwise minimum of the two words, then up to the target, working on the period circle. To raise toward an ordered upper word take a minimal-height pending vertex. A lower neighbor would also be pending, so both neighbors are higher and the rise is allowed. Reverse for lowering. Each rise increases the trace **strictly** by less than two. The strict lower bound follows by [the stationary ordered comparison](mixed-rule.md). For the upper bound compare the new word with the old one translated up by two. It is still strictly lower at another residue. Every comparison uses the uniform shift of the paired letters along the orbit, preserving the common markings.
3. Remove the additional pins one residue at a time. This does not decrease the trace since the removed choice was the lower allowed one. The resulting trace is at most that for prescribing the upper choice, by the same meet and join comparisons as for (Pin6). The two prescribed alternatives either coincide or have trace difference strictly less than two by step 2 applied with the current common markings. Missing vertices are isolated, so the neighbors remain prescribed throughout. In each step the new phase determines the unique value in the indicated half-open interval of length two.

For the comparisons in this procedure one may repeat the period between common marked cuts and attach bounded ordered ramps at the two ends before taking the limit. The strict comparison also follows directly using these repeats in (Pin3), since a periodic strict inequality has positive density. Translation by two adds two to the absolute trace by height translation. The procedure can track just the branch of the argument of the algebraic phase. Equality of phases and cyclic order are decided by equality and sign tests on algebraic numbers.

Take $s_0=0$ and $p=4$, with even heights zero and both odd heights one. Then $E=(e_1,e_3)$. In the ratio in (Pin7) the common zero frequency passes the critical wave in the ordering. Substituting $\tanh z(\pi/2)=\sqrt2-1$ gives $e^{3\pi i/4}$. The trace lies in $[0,1]$ by the two one-layer comparisons of [the alternating example](checker.md), so it equals $3/4$. If the first odd height is instead unmarked, $E=(e_1+e_2,e_3)$. Up to a positive real factor the determinant at $2\pi$ is
$$
      -(\cosh z+\sinh z)+2i(\cosh z-\sinh z),
                        \qquad z=z(\pi/2).
$$
The determinant at zero is its negative conjugate. Using the same interval for the trace gives the exact value
$$
             H=1-\frac2\pi\arctan\big(2(\sqrt2-1)\big).
$$
