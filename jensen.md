# A uniform strict increase for arbitrary bounded ends

Take the plus transfer at $W=2n$, with lateral heights zero. On the bottom allow any uniformly bounded admissible deterministic heights $P=(v_0,\dots,v_n)$ with $v_0=v_n=0$. Use $z(P)=Z(P)_{1,0}$ in the shifted indexing of [subexp](subexp.md). Call $1\le j<n$ eligible when increasing $v_j$ by two is admissible, and write $P^{+j}$ for the result. For every $\epsilon>0$ we have, uniformly for large $n$,
$$
  z(P^{+j})>z(P) \text{ at every eligible }j,\qquad
  z(P^{+j})-z(P)\ge c_\epsilon/n
        \text{ apart from at most }\epsilon n\text{ eligible sites}.   \tag{Ferm33}
$$
All constants may depend on the bound for the heights.

The main ingredients are a positive nearest-neighbor test after conjugation by the transfer matrix, and Jensen's inequality for two polynomials supported on opposite halves of the frequencies. The signs in the original coordinates matter.

## 1. Two vectors

Write $E$ for the **standard** end columns of [diagonal §1](diagonal.md), $L=V_0^tD^{-1}$ for the first $n$ spectral rows, and $\ell$ for row $n+1$ of $V^tD^{-1}$. Use the unchanged cosine signs in $V$. Put
$$
          u=E(LE)^{-1}e_n,\qquad v=\ell(I-E(LE)^{-1}L).
$$
Here $u$ is a column and $v$ is a row, distinct from the original heights. A pair has count zero, one or two according to its empty, single or full status. On a nonempty pair every coordinate of $u$ is nonzero, and on a nonfull pair every coordinate of $v$ is nonzero. Their other coordinates vanish.

Indeed let $l_y$ be the column number involving a coordinate $y$ in a nonempty pair. Let $s_x$ be the insertion number of the coordinate vector at $x$ in a nonfull pair, in physical order. Thus in an empty pair the insertion follows all preceding pairs. In a single pair append at the left or right of its sum column according as $x$ is left or right. By the cofactor and appended-column formulas of [weights §2](weights.md),
$$
       \operatorname{sign}(v_x u_y)=(-1)^{l_y-s_x}
       \quad\text{on these supports}.
$$
In detail the two signs are $(-1)^{n+l_y}\varepsilon_{n-1}/\varepsilon_n$ and $(-1)^{n+1-s_x}\varepsilon_{n+1}/\varepsilon_n$, where $\varepsilon_r$ are the common leading minor signs at rank $r$. Their relation $\varepsilon_{n-1}\varepsilon_{n+1}=-1$ was obtained from the two flat computations in that section. Deleting a coordinate from a full pair leaves a restricted single, and inserting a coordinate in an empty pair gives a restricted single. The corresponding determinants retain the same sign by expansion in ordered coordinates.

For each pair $j$ choose the nearest nonempty pair and put $p_j=\sqrt n$ times the modulus of $u$ at its left coordinate. Likewise define $q_j$ using $v$ at the nearest nonfull pair. Fix either tie choice. Both distances are bounded because runs of full or of empty pairs have bounded length. By [the ratio estimate](power.md) for some $\alpha<1$,
$$
      p_i/p_j,\ q_i/q_j\le C\exp(C |i-j|^\alpha).
                                                               \tag{Ferm34}
$$
Also $\sqrt n |u_y|\asymp p_j$ and $\sqrt n|v_x|\asymp q_j$ at all nonzero coordinates within bounded distance of pair $j$. For clarity, the cofactor moduli are $G_{n-1}(P-i)/G_n(P)$ at a deletion and $G_{n+1}(P+i)/G_n(P)$ at an insertion, up to bounded positive factors. The standard-column calculations of (Ferm25) apply at every bounded height. In a single formed by restriction, either choice of intermediate odd height has probability bounded below. Indeed either value is admissible given the two equal adjacent even heights, by the distance criterion. For a further bottom point, use the adjacent even height in its direction and bound changes by the horizontal coordinate difference. For each lateral side use the adjacent even height towards that side and compare to the corresponding corner. The distant end is arbitrarily far. Imposing this one-site lower or upper value costs a bounded factor by the same layer and maximum or minimum repair of [defect §1](defect.md), using that site as the source. This justifies the bounded factors also for restricted coordinates.

At an eligible site the pair $j$ is nonfull and $j+1$ is nonempty. Insert one column in $j$, deleting one in $j+1$. As in [weights §3](weights.md), use the sum column as the first column whenever retaining a single from a full pair, with the other column a coordinate completing its basis. In a formerly empty pair the inserted column is the sum. Let $f$ be the inserted column and let $l$ be the old position of the deleted column, taken last in its pair. With $E$ now denoting this basis for the old end, the change of $z$ equals
$$
        \frac{(v f)((LE)^{-1}e_n)_l}{((LE)^{-1}L f)_l}.
$$
The determinant ratio in the denominator has modulus comparable to one by the fixed-site repair. The two numerator factors have moduli comparable to $q_j/\sqrt n$ and $p_{j+1}/\sqrt n$ respectively, by the same minors, now with unrestricted single pairs. For the sign, the old and new basis orientation factors cancel between the numerator and denominator. In ordered standard orientations the sign is $-\varepsilon_{n-1}\varepsilon_{n+1}$ because the addition is earlier than the deletion, exactly as in the final calculation of [weights §3](weights.md). This uses only the two local counts. Consequently
$$
                z(P^{+j})-z(P)\asymp p_j q_j/n>0 .
$$
In particular $p_j q_j\le C n$ everywhere by (Ferm1) and (Ferm34). Every position is a bounded distance from an eligible site. Indeed start a sufficiently large fixed distance from the ends, moving the test index that far inward if needed, and follow a strictly descending neighbor to a weak local minimum. This takes boundedly many steps by the height bound.

## 2. A positive test of the product

We show
$$
             \sum_{j=1}^n \sin((j-1/2)\pi/n)\,p_j q_j
                         \le C n .                              \tag{Ferm35}
$$

Use the extension of a physical vector $f$ that is even about the left endpoint and antiperiodic under shift by $2W$. The coordinate of site $s$ is $X_s=s-1/2$, so this extension is odd at the right endpoint. Define on the extension
$$
    (G f)_s=f_{s+1}-f_{s-1},\qquad (P_0 f)_s=(-1)^{s-1}f_s,\qquad
    w_s=\sin(\pi X_s/W).
$$
Here $w$ also denotes multiplication by these numbers. The operator $G$ exchanges the two reflection sectors, as does $w$. The matrix $J=S-T$ of [diagonal §2](diagonal.md) acts by $P_0G$, so $JG=-GJ$ on the extension. Write
$$
             B=(4c^2-J^2)^{1/2},\qquad c=\sqrt2 .
$$
By the definition of $D$ and anticommutation,
$$
                D B G D^{-1}=B D^2 G=(2c+J)G .
$$
We use the scalar
$$
                     vD B wG D^{-1}u .
$$
It is bounded uniformly. Indeed $vDV$ vanishes after index $n+1$ and $V^tD^{-1}u$ before $n$. The surviving coefficients at bounded offsets from $n$ are bounded by (Ferm1), being fixed graph entries up to sign or unit coordinates. In this basis $B$ is diagonal since $J^2=4I-(S+T)^2$. Also $wG$ has bandwidth one by the product of the sine from the cosine difference with $\sin(\pi X_s/W)$, reflecting the outer frequencies at the two ends of the list. Thus only boundedly many terms occur.

In physical coordinates the tested matrix is
$$
      D B w G D^{-1} = w(2c+J)G + E_1,\qquad
        |(E_1)_{xy}|\le C W^{-1} e^{-\kappa|x-y|}.
$$
Indeed $DB$ and $D^{-1}$ have exponential decay by their convergent power series on the extension, using cyclic distance. The commutator $[DB,w]$ gains the factor $W^{-1}$ by Lipschitz variation after slightly reducing the decay exponent. Folding back preserves the estimate since reflected distances are at least the direct distance. On the first and last two rows the main term uses reflected coordinates, with coefficient $O(W^{-1})$. We may drop any contributions from beyond the ends with the same error bound.

Group the main term by pairs. Use a common multiplier $w_j^\circ=\sin((j-1/2)\pi/n)$ on terms within pair $j$ and $\widetilde w_j=\sin(j\pi/n)$ for both directions between pairs $j,j+1$. The adjustment again has the error bound just displayed. For one pair write $u=(a,b)^t$, $v=(r,s)$ locally. Its internal term before the multiplier is zero unless single. When single $a=b$, $s=-r$ and the two rows of $2cG+P_0G^2$ give $4(c-1)ra>0$.

For neighboring pairs use primes for the right pair. Their two directed terms before the multiplier are
$$
         2c s a'+r a'-s b',\qquad
         -2c r' b+r'a-s'b .
$$
The first vanishes unless the left pair is nonfull and the right nonempty. In that case $s a'>0$ by the sign rule, $r/s\ge-1$ (empty gives a positive ratio and single gives $-1$), and $b'/a'\le1$ (full gives a negative ratio and single gives one). Thus the first term is at least $(2c-2)s a'$. The second vanishes unless the right pair is nonfull and the left nonempty. Then $r'b<0$, $a/b\le1$ and $s'/r'\ge-1$, giving at least $(2c-2)|r'b|$. Every multiplier is nonnegative. At every eligible site the first directed term gives at least $c_*p_jq_j/n$ for a fixed $c_*>0$ by (Ferm34) and the coordinate bounds.

The total error in the scalar is at most
$$
              \frac C{Wn}\sum_j p_j q_j ,
$$
by summing the exponential kernel against (Ferm34). Every pair is within bounded distance of an eligible site, and $w_j^\circ$ is at most a constant times $\widetilde w_i$ at such a nearby eligible $i$. Hence the main contribution bounds $c_{**}\sum w_j^\circ p_jq_j/n$ from below with a fixed positive constant. Away from the first and last $M$ pairs the error is absorbed by taking $M$ a sufficiently large constant, since $W w_j^\circ\ge c M$ there. On the remaining pairs $p_j q_j\le Cn$ already suffices. This proves (Ferm35).

## 3. Analytic polynomials and the low tail

We prove
$$
                      \sum_{j=1}^n \log(p_j q_j)\ge -C n.          \tag{Ferm36}
$$
Consider the two sequences
$$
          \sqrt n\,D^{-1}u,\qquad \sqrt n\, (vD)^t
$$
with the same extension. The first is a combination of cosines with frequencies $\theta_k=(k-1/2)\pi/W$ for $n\le k\le W$, with coefficient one at $k=n$ by the normalization of $V$. The second uses $1\le k\le n+1$, with coefficient one at $k=n+1$. Multiply the first sequence by $\exp(-i\theta_n X_s)$, the second by $\exp(i\theta_{n+1}X_s)$. Both become samples of analytic polynomials on the $2W$ points
$$
                 z_s=\exp(i\pi X_s/W),\qquad 1\le s\le 2W .
$$
Each polynomial has degree at most $W+1$ and constant term $1/2$. Indeed for the first sequence the positive wave yields exponents $k-n$, and the negative wave yields $-(k+n-1)$ which can be increased by $2W$ at a sign cost since $z_s^{2W}=-1$. For the second sequence the exponents are $n+1-k$ and $n+k$.

By (Ferm34) and exponential decay of $D^{\pm1}$, the two sample moduli are at most $C p_{j(s)}$ and $C q_{j(s)}$ respectively. Here $j(s)$ is the physical pair after reflecting into the original interval. We claim the same bounds, with changed constants, on the whole circular cell of each sample.

For this claim take $\alpha<\beta<1$. Begin with the indicator of the integer interval
$[-\lfloor W/4\rfloor,W+\lfloor W/4\rfloor]$, and convolve on the integers with the uniform probability measures on $[-m_r,m_r]$ where
$$
               m_r=\lfloor c_0 W r^{-1/\beta}\rfloor,\quad r\ge1 .
$$
Only finitely many have $m_r>0$. Choose $c_0>0$ with $\sum m_r\le W/16$. The result $\chi$ is one on $[0,W+1]$ for large $W$, and zero on every nonzero $2W$-translate of that interval. Thus either polynomial $F$ satisfies
$$
    F(e^{i\theta})=\sum_{s=1}^{2W} F(z_s)\,
       K(\theta-\arg z_s),\qquad
    K(\phi)=\frac1{2W}\sum_{l\in\mathbb Z}\chi(l)e^{il\phi}.
$$
This follows by checking monomials. The kernel satisfies $|K(\phi)|\le C\exp(-c_2 d^\beta)$ for $d=W|\phi|/\pi$, $|\phi|\le\pi$. Indeed after taking the Fourier transform each averaging factor has modulus at most one and at most $1/((2m_r+1)|\sin(\phi/2)|)$. Since $|\sin(\phi/2)|\ge d/W$, the factors with $r\le(c_0d/4)^\beta$ each have modulus at most $1/2$. The starting factor is bounded after normalization. In the reconstruction, (Ferm34) now proves the claim by summability, since the reflected pair distances are bounded by the circular sample distances plus one.

The mean logarithmic modulus of each polynomial on the circle is at least $\log(1/2)$ by Jensen's formula, with the same conclusion for boundary zeros by integrability of their logarithms. Each physical pair occurs in four sample cells. Adding the two bounds proves (Ferm36).

By (Ferm35) and $\log^+ a\le a$ for $a>0$,
$$
        \sum_j\log^+(p_jq_j)\le Cn+\sum_j|\log w_j^\circ|\le C'n .
$$
The last estimate follows from the linear lower bound for sine near either endpoint and integrability of $|\log x|$. Thus the negative logarithms have sum $O(n)$ in absolute value by (Ferm36). This proves (Ferm33) by counting the sites below a sufficiently small fixed product threshold.

## 4. Ordered comparisons

If $P\le P'$ are admissible with the same lateral heights zero and $\sum_j(v'_j-v_j)\ge \lambda n$ for fixed $\lambda>0$, then
$$
                    z(P')-z(P)\ge c(\lambda)>0
$$
for large $n$. As long as half the original gain is still required, at least $c_\lambda n$ sites still need an increase by the uniform height bound. A pending site with a strictly lower neighbor has that neighbor pending as well, since $P'$ is admissible. Following decreasing neighbors reaches an eligible pending site in boundedly many steps. Thus a fixed positive fraction of all sites are eligible and pending. By (Ferm33) one can make an increase with gain at least $c'_\lambda/n$ at each such step, and all later increases are positive. As in (Ferm31) of [strict](strict.md), the first sine integrals of the mean entrance profiles therefore differ by at least $c(\lambda)/\pi$ in the ordered direction along every common limiting subsequence.
