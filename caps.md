# A diagonal polygon gives two decomposable end vectors

Let $D$ be a fixed bounded simple polygon with horizontal and vertical edges in the **diagonal** coordinates of [the transfer](diagonal.md). Round each distinct supporting line once to an even integer coordinate converging after rescaling to that line. Use the same rounding wherever the line occurs. The discrete sites are
$$
          (i,t)\in\overline{D_{\rm grid}},\qquad i\equiv t\pmod2 ,
$$
with steps changing each coordinate by one in absolute value. Prescribe arbitrary uniformly bounded admissible deterministic heights on all sites missing a neighbor. We use $a=b=1,c=\sqrt2$. The local interaction is the ordinary complete-square weight. The lattice boundary of a diagonal side consists of every second site along its coordinate line. The assumed even rounding allows all corners, including reflex ones, to be sites.

In the following fix a compact interval strictly inside a chosen side and orient the side at the bottom, with the polygon locally above it. For a fine enough grid there is a band
$$
                    0\le i\le W,\qquad 0\le t\le 2m              \tag{Cap1}
$$
after translation, with $W=2n$, both dimensions having positive finite rescaled limits. Its lateral sides are actual polygon walls. The selected interval lies in the interior of its bottom, but only part of that bottom need be a wall. We prove that, under suitable constant lateral data, the two ends of this band have nonnegative decomposable exterior vectors. This statement concerns the full weights summed over both caps, even if those caps reach around other bands.

## 1. The band and comparisons

For small heights strictly above the chosen edge, follow the connected interval of the horizontal slice reached from it. Its ends are on two vertical edges. It remains unchanged until the first higher horizontal supporting line of the polygon. Take the band up to an even coordinate tending in rescaled units to a fixed height strictly between those levels. These descriptions persist under the specified rounding. The selected true wall may extend to the left or right inside a longer cross section at a reflex corner. At each endpoint of the bottom of the band one of the two neighboring positions one row higher is outside the polygon, so that both endpoints are prescribed. The same holds at the upper corners and along the full two lateral columns. This construction works for a whole open edge by testing compact subintervals.

By a common height shift of at most one take the even sites to have even height. Let $K$ bound the adjusted boundary heights. To make both lateral columns equal to a constant choose an even $M>K+4$ and raise the data on them to $M$ for the upper comparison. On every other boundary site $v$ take
$$
        \max\{\zeta(v),\ M-\operatorname{dist}(v,\mathcal S)\},
$$
where $\mathcal S$ is the union of those lateral columns in (Cap1) and the distance is graph distance in the entire discrete polygon. Take the minimum with $-M+\operatorname{dist}(v,\mathcal S)$ for the lower comparison. These prescriptions extend by applying the same maximum or minimum to a single admissible field, since both arguments are 1-Lipschitz with the correct parity. The changes have bounded range from $\mathcal S$, so they miss every compact subinterval of the selected open edge for large grids. The comparisons are on the entire polygon.

With either common lateral value $H=M$ or $H=-M$, we can use the side factors from [diagonal §1](diagonal.md) **only** on even transfers inside the band. In an update of even vertices the multiplier is
$$
                      (c+e)^{X_1}(c-e)^{X_W},
                         \qquad e\in\{1,-1\}.
$$
The adjacent odd heights are $H+2X_1-1,H+1-2X_W$, respectively. The multiplier is therefore increasing in both for $e=1$ and decreasing in both for $e=-1$, since $(c+1)(c-1)=1$. By height association and monotonicity on the full domain the original field is bracketed by the lower prescription with $e=-1$ and the upper prescription with $e=1$. The extra fields are exponential one-site factors, so preserve the lattice condition. They do not change any cap weights. The unmodified model at the same constant lateral value also has the end vectors below.

## 2. A planar determinant representation

An elementary cell is a square of side two in the diagonal coordinates with even corners and contained in the closed polygon. Its center is an odd site. These cells tile the rounded polygon. All odd sites are centers with four neighbors. The even sites are cell corners, with a neighbor at the center of each incident cell. An even site is prescribed exactly when it is on the perimeter. The four edges from a center to its corners are the four spokes of a cell. An interior cell side corresponds to one complete square of the height graph, a diamond with that side as one diagonal and the segment joining the two centers as the other. Conversely every complete square is of this kind. This verifies the geometry also at a reflex vertex, where three cells meet. At a convex corner a spoke may occur in no complete square.

Place a vertex of a planar network on every cell side. Join the four side vertices of each cell cyclically inside that cell, one link for each spoke. At an interior side take the cyclically ordered four spokes of its diamond, traversed counterclockwise. Each incident bit is one for a height increase by one along that traversal, zero for a decrease by one. For an exposed side use just the two spokes of its incident triangle, traversed with the same orientation convention. Its third edge, along the side, has endpoints of prescribed heights. Thus the bits at opposite ends of each network link must be complementary. Use these local tensors.
- On four spokes require two ones. Their weight is one for adjacent ones and $\sqrt2$ for opposite ones. These are precisely the six square weights. In ordered coordinates the tensor is the list of two-column minors of
$$
       \begin{pmatrix}1&0&-1&-\sqrt2\\0&1&\sqrt2&1\end{pmatrix} .
$$
- On two spokes require the count of ones given by the prescribed net change along the two steps, namely one plus half that change. Assign unit weight to each choice with this count. These are maximal minors of the empty basis, the row $(1,1)$, or the identity, according as the count is zero, one or two.

Summation over complementary links gives exactly the height partition sum. Indeed the diamond equations force zero circulation, since these diamonds are the bounded faces of the spoke graph. To see the last statement subdivide every cell by its spokes into four triangles. Along an interior side the two triangles make a diamond. All exposed triangles meet the exterior, and there are no holes. Thus the prescribed increments integrate to heights up to a global constant. Every exposed side imposes the correct difference of its two boundary values, so setting a single boundary value fixes all others. This correspondence accounts also for the dangling spoke at a convex corner, which joins the two neighboring exposed-side tensors. It receives no extra interaction.

## 3. Planar contraction

We record the needed closure fact. Suppose each vertex has a tensor of nonnegative maximal minors of a matrix, in cyclic order. Its degree is the number of selected columns in every nonzero minor. All paired links impose complementary occupation. If the remaining legs are on the exterior in order, the summed tensor is again of this form, or it is zero.

For two tensors on separate ordered lists the tensor product on concatenated lists uses a block diagonal matrix. Cyclic shifts of a list preserve the assertion, since moving the first column to the last and multiplying it by $(-1)^{k-1}$ preserves the minors in degree $k$. Reversal changes all minor signs by one fixed factor, correctable in a row when necessary. In degree zero use the constant tensor, allowing an overall nonnegative scalar throughout.

To sum two adjacent legs with complementary bits, replace their columns by the sum and retain only minors containing this new column. Move it first by a cyclic shift. If nonzero, pivot on it by row operations and remove this first row and column. The remaining minors, up to a common scalar, are the required nonnegative sums. This realizes the contraction in degree one less, with no relative signs. A zero degree tensor contracted this way gives zero.

In a connected network first contract a spanning tree. At each join the two endpoint lists can be rotated so that the link being contracted is at their junction, with the remaining cyclic order inherited from the plane. On shrinking the tree neighborhood to a disk the remaining paired links are noncrossing arcs outside it. All loose legs can be extended to the exterior. Hence one can choose an innermost paired arc on the side without loose legs and contract two adjacent positions, repeating to exhaustion. For several components the loose legs of different components form a noncrossing partition of the boundary list. A consecutive block component can be inserted by a cyclic shift and block diagonal concatenation. Remove such blocks successively, including closed components as scalars. This proves the fact in full.

## 4. Opening the band

Draw the links as straight segments from one side midpoint of a cell to the next. Inside the strip take the transverse segment at $t=1/2$ from column zero to column $W$ and its counterpart at $t=2m-1/2$. Each cuts exactly $W$ links. These correspond, in order, to the successive spokes along the respective end zigzag, at times $0,1$ or $2m,2m-1$. Each segment is a simple crosscut of the polygon, with interior entirely in the polygon and endpoints on its two lateral walls. In particular a path in the exterior network cannot bypass a cut around a lateral endpoint. The two cuts leave the central network of the band and two cap networks, each with its loose legs on one cut, in the indicated linear order. This continues to hold if a remote part of a cap is above the level of the opposite cut. Separation follows from the crosscut in the polygon.

In each cap index the loose bits by height increases along its zigzag **from left to right**. On the lower cap the oriented spoke steps at the cut run right to left, so complement every bit in that entire cap when representing it this way. This keeps complementary matching and simply reverses the counts at the two-leg sites. The four-leg tensors are unchanged. On the upper cap the oriented steps already run left to right. The planar contraction of §3 now gives vectors $P_-,P_+$ of nonnegative maximal minors. They are nonzero since the boundary data are admissible. Each has a fixed degree by contraction. An admissible full field witnesses degree $W/2=n$ at each cut since the two endpoint heights coincide. Thus the vectors are decomposable $n$-vectors.

With the step occupations at each end fixed, the intervening links give exactly the transfer of [diagonal §1](diagonal.md). Indeed the first internal diamonds are those on vertical sides between the first-row centers, updating even vertices. The next diamonds on horizontal sides update odd vertices. At a lateral end each two-leg vertex joining steps to the same constant side imposes equality of the step occupations before and after the even update. Its optional factor is exactly the one in §1 here. The last diamonds again update even vertices. Thus using exterior powers in the occupation basis the partition sum with the chosen factors is
$$
          \left\langle P_+,\,
               \bigwedge\nolimits^n\!\big[B(AB)^{m-1}\big]\,P_-
          \right\rangle .                                      \tag{Cap2}
$$
This includes all interactions meeting the cuts, since each complete diamond belongs to exactly one network vertex. In particular the lower cap includes the update at a horizontal interior cell side at time zero whenever there is a cell below that side.

On a true exposed bottom subinterval, every exposed two-step cell gives an isolated two-leg tensor of $P_-$. Its prescribed heights are the original ones away from the bounded comparison neighborhoods. More explicitly, on the full support of $P_-$ the absolute heights reconstructed by starting at $H$ and adding the successive unit increments agree with the specified even vertices there. To see the absolute normalization, take any true perimeter vertex on the zigzag. The partial zigzag to it and the corresponding perimeter path from the left corner have identical net increments. Indeed every bounded face between them is an interior diamond on the cap side and has zero circulation. In this description replace each perimeter cell side by the two steps through its center, with exactly the same total increment by its two-leg tensor. Equivalently, before this replacement subdivide the closed region by the exposed triangles and the diamonds, using the given outer differences on the exposed sides. At a fixed contact earlier on the path take the pieces separately, with coincident edges canceled. This reasoning also applies on the upper end with the reflected geometry.

Finally choose any $W$ by $n$ column matrix $E_\pm$ with maximal row minors $P_\pm$. With $L=V_0^tD^{-1}$ the leading amplitudes $\det(LE_\pm)$ are nonzero by positivity of the leading minors in [subexp §1](subexp.md). Dividing a cap vector by its leading amplitude expresses it as a probability mixture of the similarly normalized full zigzag vectors, with weights proportional to its coefficients times the positive leading minors. In particular its graph
$$
              (V_1^t D^{-1} E_\pm)(LE_\pm)^{-1}
$$
is the same convex average of the graphs for the filled zigzags, by expanding a leading determinant with a single replaced spectral row. This averaging identity requires no independence between the positions on a cut.
