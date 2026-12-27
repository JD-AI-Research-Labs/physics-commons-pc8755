# Two positive weights for a wall change

Keep the [binary wall](two-level.md) at the bottom, with interior even heights $v_i\in\{0,2\}$, $v_0=v_n=0$. We work here at the **plus** comparison sign. The [localized strict comparison](strict.md) uses the following finite-width result.

Let
$$
     z(P)=Z(P)_{1,0}
$$
in the indexing of [the subexponential bound](subexp.md), that is, the first trailing row and last leading column. There are nonnegative weights $p_i,q_i$ on the $n$ pairs. When an interior $v_j=0$ is raised to two to give $P'$, there is an absolute constant $c_1>0$ with
$$
             z(P')-z(P)\ \ge\ c_1 p_{j+1}q_j/n.              \tag{Ferm22}
$$
The weights on the right use only $P$. For every $\epsilon>0$ there is $c_\epsilon>0$ such that at most $\epsilon n$ of these eligible sites have $p_{j+1}q_j<c_\epsilon$, for all sufficiently large $n$. We prove (Ferm22) and the formulas here and the exceptional-set estimate in [the analytic estimate](strict.md).

## 1. Orientation and flat coordinates

Call the sets of full and empty pairs $A$ and $B$. Each full pair is a rise from zero to two and each empty pair a drop back to zero. Set
$$
 \phi_i=(i-\tfrac12)\pi/(2n),\quad t_i=\sin^2\phi_i,\quad
 x_i=\sin\phi_i,\quad y_i=\cos\phi_i .
$$
Use the signed columns
$$
        S_i=(-1)^{i-1}s_i,\qquad T_i=(-1)^i b_i
$$
of [the pulse calculation](pulse.md), with $s_i=e_{2i-1}+e_{2i}$ and $b_i=e_{2i}-e_{2i-1}$. These capital letters refer to columns only in these two notes. Represent a full pair by $S_i,T_i$ in that order, a single pair by $S_i$ and an empty pair by no column, always in order of pairs. Denote the matrix by $E$. Use
$$
           L=V_0^tD^{-1},\qquad \ell=(V^tD^{-1})_{n+1,\cdot}.
$$
Choose the spectral rows as in [diagonal §2](diagonal.md) without extra signs. Put $B_0=L[S_1,\ldots,S_n]$, $R_{ki}=(B_0^{-1}L T_i)_k$. Let $A_0=A(\theta_n),B_* = B(\theta_n)$ and $A',B'$ denote the same wave functions at $\pi-\theta_n$ in [pulse §1](pulse.md). Then
$$
 \begin{split}
 R_{ki}&=h_{k-i}+h_{k+i-1},\\
 (B_0^{-1}e_n)_i&=x_i/(A_0\sqrt n),\\
 \ell\left(T_i-\sum_k S_k R_{ki}\right)&=\beta_n y_i/\sqrt n,
                  \qquad \beta_n=2(B'+A' B_*/A_0).
 \end{split}                                                     \tag{Ferm23}
$$
Here $h$ is the signed sine coefficient in [plateaux §1](plateaux.md). Indeed the leading evaluations of $S_i,T_i$ at $\theta$ are respectively $2A(\theta)/\sqrt n$ times $\sin((i-1/2)(\pi-2\theta))$ and $2B(\theta)/\sqrt n$ times the corresponding cosine. Orthogonality gives the first two formulas, and at the reflected angle the sine changes sign and the cosine does not. Both $A_0$ and $\beta_n$ have finite strictly positive limits.

## 2. Two adjacent particle sectors

Solve the two systems
$$
       R_{B,A} u=x_B,\qquad R_{B,A}^t v=y_A.
$$
This square submatrix is invertible, since it is obtained by replacing the missing columns of $B_0$ with $L T_a$ for $a\in A$ and eliminating all retained columns, and $LE$ is invertible by [subexp §1](subexp.md). Empty systems are allowed. Define
$$
  p_i=\begin{cases}
       |u_i|,&i\in A,\\
       0,&i\in B,\\
       |x_i-\sum_{a\in A}R_{ia}u_a|,&\text{otherwise},
      \end{cases}
  \qquad
  q_i=\begin{cases}
       0,&i\in A,\\
       |v_i|,&i\in B,\\
       |y_i-\sum_{b\in B}R_{bi}v_b|,&\text{otherwise}.
      \end{cases}                                                \tag{Ferm24}
$$
We record the signs and normalizations.

* In a nonempty pair $i$ call its last column $d_i$ and its index in $E$ the number $l_i$. Then $p_i=A_0\sqrt n\, |((LE)^{-1}e_n)_{l_i}|$. Indeed expansion in the flat columns first prescribes the coefficients at $T_a$ by the missing rows $B$, then the remaining coefficients in the retained rows.
* For a nonfull pair $i$ let $f_i$ be the column that would next be added there, $S_i$ at an empty pair, $T_i$ at a single pair. Then $q_i=\sqrt n\,|\ell(I-E(LE)^{-1}L)f_i|/\beta_n$. To see this, starting from the last line of (Ferm23) one must subtract a linear combination of the missing flat row coordinates in $B$ so the functional annihilates each $T_a$. The necessary coefficients after scaling are $v_b$. Thus its value after scaling at $S_b$ is $-v_b$ and at $T_i$ it is $y_i-\sum R_{bi}v_b$.

For $r=n,n\pm1$ write $G_r$ for the absolute determinant with the **standard** end columns and the first $r$ rows of $V^tD^{-1}$ in that particle sector, always at width $2n$. For a deletion from a nonempty pair write $P-i$ and for an addition to a nonfull pair write $P+i$. These denote the count change at pair $i$. They change the even heights from $2i$ onward by minus two and plus two respectively, including the right side.

Each leading minor at fixed $r$ with ordered coordinate columns has the same nonzero sign by Perron–Frobenius as in [subexp §1](subexp.md). Denote it by $\varepsilon_r$. The same holds for the standard end matrices by expansion in those coordinate columns. Cofactors and the appended-column determinant thus give
$$
       p_i\asymp \sqrt n\, G_{n-1}(P-i)/G_n(P),\qquad
       q_i\asymp \sqrt n\, G_{n+1}(P+i)/G_n(P)                    \tag{Ferm25}
$$
on the respective nonzero supports. All basis factors in modulus are one or two for each changed pair, since $S_i\wedge T_i$ has coefficient $-2$ in ordered coordinates.

In fact every $u_a$ and every $v_b$ is positive. For deletion from a flat pair $i$ of the completely flat end, the sign of the inverse coefficient is $(-1)^{n+i}(-1)^{i-1}\varepsilon_{n-1}/\varepsilon_n$, positive by (Ferm23). For a full pair $a$ of $P$, there are exactly $a-1$ preceding columns, so removing $T_a$ has sign $(-1)^{n+a+1}(-1)^a\varepsilon_{n-1}/\varepsilon_n$, the same. For appending $T_i$ to the completely flat end the sign of the residual is $(-1)^{n-i}(-1)^i\varepsilon_{n+1}/\varepsilon_n$, positive by (Ferm23). At an empty pair $b$ there are $b$ preceding columns, and appending $S_b$ gives sign $(-1)^{n-b}(-1)^{b-1}\varepsilon_{n+1}/\varepsilon_n$, the opposite sign. Its residual is proportional to $-v_b$, proving the claim.

The two systems and (Ferm23) now give
$$
        0\le \sum_{a\in A} y_a u_a=\sum_{b\in B}x_b v_b
              =\frac{nA_0}{\beta_n}\big(z(P)-z(O)\big)
              \le C n .                                         \tag{Ferm26}
$$
Indeed $z(P)=\ell E(LE)^{-1}e_n$, and the change from the flat expansion is the sum of residuals at $T_a$ times the new coefficients there. Boundedness follows from (Ferm1), uniformly over all binary words.

## 3. Local comparison and the increment

For every fixed integer $M$,
$$
       p_i\asymp_M p_j\quad(i,j\notin B,\ |i-j|\le M),\qquad
       q_i\asymp_M q_j\quad(i,j\notin A,\ |i-j|\le M).           \tag{Ferm27}
$$
Indeed the two profiles in either numerator in (Ferm25) are admissible with the same lateral heights and differ on an arc of at most $M$ pairs. The proof of (D6) in [defect §1](defect.md) applies with $n\pm1$ particles. In detail the left and right sides now have heights zero and $\pm2$. Keep any one common bounded distant end with those same corners, for instance the change made on a flat profile at the last pair. In the modified law the odd sites next to the sides are within one of these heights. Thus flat true laws at $-8$ and $8$ bracket all fields involved by conditioning on these sites as in (D6). The same fixed-layer maximum or minimum construction changes only boundedly many sites with probability bounded below and has bounded multiplicity and cost. The transfer still uses the same $A,B$ of (D1) on the one-particle space, taking exterior power $n\pm1$, since the two endpoint multipliers are unchanged functions of the increment bits. Letting the distant end tend to infinity proves the ratio comparison. The same proof in sector $n$ gives uniform upper and lower bounds on $G_n(P')/G_n(P)$.

Raising $v_j=0$ to two adds $f_j$ and deletes $d_{j+1}$. In the slot $l=l_{j+1}$ replace $d_{j+1}$ by $f_j$. The absolute determinant ratio
$$
                 |((LE)^{-1}L f_j)_l|
$$
is bounded above and below by fixed positive constants by the preceding comparison and the basis factors. By the one-column update formula,
$$
  z(P')-z(P)=
        \frac{\ell(I-E(LE)^{-1}L) f_j\ \cdot\ ((LE)^{-1}e_n)_l}
             {((LE)^{-1}L f_j)_l}.
$$
This proves the size in (Ferm22). For the sign keep the standard columns before and after the change, apart from the displayed basis factors. Equivalently, start with the common $n-1$ columns and extend once at the old slot or once at the new slot. If $s$ denotes the slot of the added column in the ordered new matrix, the sign of the denominator is $(-1)^{l-s}$ times the ratio of oriented basis signs. The inverse coefficient in the numerator has sign $(-1)^{n+l}\varepsilon_{n-1}/\varepsilon_n$ times the deletion basis sign ratio. The appended residual has sign $(-1)^{n+1-s'}\varepsilon_{n+1}/\varepsilon_n$ times the addition basis sign ratio, where $s'$ is its position with the old column still present. Since the addition is earlier than the deletion, $s'=s$. The two basis ratios multiply to the denominator basis ratio, as the pairs are distinct. Hence the final sign is $-\varepsilon_{n-1}\varepsilon_{n+1}$, positive by the two flat sign calculations in §2. This proves (Ferm22).
