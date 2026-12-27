# Summable local changes away from the cuts

We use standard physical columns $E$ and the projection
$$
                  Q(P)=E(LE)^{-1}L,\qquad L=V_0^tD^{-1}
$$
for the plus transfer at $W=2n$. Translation in the common lateral height does not affect the matrix. Let $P$ have uniformly bounded even heights on the bottom even sites, indexed $0,\ldots,n$, and the same height on both lateral walls. At two pair indices $1\le l<r\le n$, consider the change that **adds two on all sites outside** $[l,r-1]$, including the two lateral walls. Assume it is admissible and denote the result by $\widehat P$. Thus pair $l$ loses one column and pair $r$ gains one. Put
$$
                       U=Q(\widehat P)-Q(P).
$$
We compare entries whose row and column lie near one another. Constants may depend on the bound for the heights.

## 1. Signs and size

At the left cut choose a basis retaining the new columns and having one additional column $d$ in slot $m$. Use the analogous convention at the right cut with extra column $f$ for the new wall. In particular for the nested pair spaces at counts one and two use a sum column and then a coordinate completing it. All other columns stay standard. Denote the old matrix in this basis still by $E$. By a one-column update,
$$
  U=u v,\quad u=(I-Q(P))f,\quad
  v=\frac{e_m^t(LE)^{-1}L}{((LE)^{-1}Lf)_m}.
$$
The denominator is nonzero since both leading determinants are nonzero.

Take $x,y$ in pairs $i,j$ distinct from the two cuts. The entry $U_{yx}$ vanishes if $i$ is full or $j$ is empty. Otherwise let $s_x$ be the insertion number at $x$ and $l_y$ the occupied slot at $y$, as in [the two-vector estimate](jensen.md). If $i,j$ both belong to the same one of the three intervals cut out by $l,r$, then
$$
         \operatorname{sign}(U_{yx})=
                 \begin{cases}
                   (-1)^{l_y-s_x},&l<i,j<r,\\
                  -(-1)^{l_y-s_x},& i,j<l\ \text{or}\ i,j>r.
                 \end{cases}                                    \tag{Ferm39}
$$
In fact let $t$ be the insertion number of $f$ with all old columns present. In $u_y$ we have minus the coefficient of $L f$ at $l_y$. By replacing slot $l_y$ and moving the replacement into physical order the coefficient has sign
$(-1)^{l_y-t+{\bf1}_{j<r}}$ times a fixed basis orientation at $r$. In the numerator of $v_x$ the analogous sign is $(-1)^{m-s_x+{\bf1}_{i>l}}$ times a fixed basis orientation at $l$. The denominator sign is $(-1)^{m-t+1}$ times both orientation factors. Here we used the common sign of all ordered leading minors. The one-coordinate restrictions that occur on changing a full pair to a single or an empty pair to a single have that same sign. The insertion number in a single pair puts the new coordinate left or right according to its actual position. Multiplication proves (Ferm39).

Away from the two cut pairs, the moduli of any two nonzero coordinates of $u$ within bounded distance are comparable, and likewise for $v$. Indeed for $u$ compare the determinants of the old profile with the added column at $r$ and one deleted at the varying pair. The two profiles differ on boundedly many sites with the same corners. The analogous determinants for $v$ have a common deletion at $l$ and a varying insertion. All resulting heights are uniformly bounded. Use the fixed-site repair of [flat windows §2](flat-windows.md), including the one-site restrictions as in [Jensen §1](jensen.md).

## 2. A signed test

Fix a nonnegative integer $M$ and a closed interval $I\subset (0,1)$ at distance at least $\delta>0$ from both cut locations $l/n,r/n$. Write $j(y)$ for the pair containing site $y$. Uniformly for sufficiently large widths,
$$
             \sum_{j(y)/n\in I}\ \sum_{|x-y|\le M}|U_{yx}|
                           \le C_{M,\delta,I}.                  \tag{Ferm40}
$$
Here intervals staying a fixed distance from both ends of $(0,1)$ can use a common constant. For the minus sign reverse the physical sites and send each height profile to the negative of its reversal. This reverses the order of pair counts, preserves the column spaces under reflection and interchanges the signs in the transfer. Interchanging old and new profiles restores the upward move, so the absolute estimate carries over.

Use the test of [Jensen §2](jensen.md) with the multiplier
$$
    w_s=w(X_s/W),\qquad
    w(x)=-\sin(\pi x)
         \big(\cos(\pi x)-\cos(\pi l/n)\big)
         \big(\cos(\pi x)-\cos(\pi r/n)\big).
$$
The scalar $\operatorname{Tr}(U D B w G D^{-1})$ is bounded. Indeed in spectral coordinates each projection has blocks $(I,0; Z,0)$ and $BwG$ has bandwidth at most three with bounded entries since $w$ is a bounded combination of the first three sines. Use (Ferm1) for the finitely many relevant graph entries. In physical coordinates the tested matrix can be replaced by $w(2c+J)G$ with pair grouping as in that proof. The total error is $O(1)$ by the entrywise bound $C W^{-1} e^{-\kappa|x-y|}$ times the subexponential control on both projections in [flat windows §3](flat-windows.md). Terms meeting a cut pair cost $O(1)$ as well.

On each of the three intervals every remaining internal and directed neighboring pair contribution is nonnegative. Indeed (Ferm39) gives exactly the signs of [Jensen §2](jensen.md) in the middle interval, and reverses them in the other two. The multiplier is positive in the middle and negative outside. Use $w((j-1/2)/n)$ for the internal term and $w(j/n)$ for the adjacent terms. As there, a directed term from nonempty pair $j+1$ to nonfull pair $j$ bounds $(2c-2)|v_{2j}u_{2j+1}|\,|w(j/n)|$ from below. Every pair in the sum of (Ferm40) is within bounded distance of such a link, since bounded heights have a weak local minimum nearby. The nearby multiplier modulus is bounded away from zero in terms of the indicated margins. By §1 each nonzero summand is bounded by a constant times this directed contribution. A link is used boundedly often, proving (Ferm40).

## 3. Dependence on the displacement

With [the polynomial bound (Poly1)](polynomial.md), the loss in §1 for comparing two nonzero coordinates at distance at most $M$ is at most $C(1+M)^p$ for a fixed $p$. Indeed the varying deletion or insertion changes the heights between the two positions by two, hence costs at most this much by (Poly1). The other cut operation is common to both determinants. The one-coordinate restrictions and basis choices cost only the bounded factors already described. Consequently (Ferm40) and [its block version (Ferm41)](packet.md) cost at most a polynomial in $1+M$ when the geometric margins are fixed. Each tested entry is controlled by one directed link within bounded distance of the row index, using the polynomial comparison to reach the column index. A link is charged at most $C(1+M)$ times. This applies when $M$ is smaller than a sufficiently small fixed fraction of the window size so that all involved pairs avoid the cuts. Otherwise the window has size $O(1+M)$ and the entry bound of (Poly1) itself gives a polynomial estimate.
