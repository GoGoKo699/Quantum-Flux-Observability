# Detecting relative SU(2) axes with a driven quantum walk

## Result

Two unit-hopping triangles are connected by one bridge. Every shot starts at one site with internal state `I/2` and ends with ideal site readout. The two hypotheses have fixed noncentral loop angles and separated relative-axis dot products. The Hamiltonian is the hopping matrix plus a scalar on-site drive, and the hopping stays on while the drive runs. Write `m = t sup_{u,j}|D_j(u)|`, where `t` bounds the full shot duration.

| Controls | Least cap for the clean shot law |
| --- | --- |
| Common potential on each triangle | `4.39816155304185…`, the root of `2m³−3πm²+π³−6π=0` in `(π,3π/2)` |
| Arbitrary sitewise potential | A four-site cubic cancellation constant characterized by the exact algebraic sequence below. Its certified bounds are `2.6615 < m_site ≤ π`. The equality `m_site = π` remains unproved. |

In both models the optimal number of shots at a fixed error strictly below one half is of order `t⁻⁸` at or above the corresponding cap and of order `t⁻¹⁰` below it. The constants can depend on the cap and the two hypotheses.

## Gauge, paired walks and midpoint control

Choose opposite peripheral sites `s,v`, and put identity transports on the unique three-hop geodesic `s,L,R,v`, where `L,R` are the bridge endpoints. The two four-hop walks replace one peripheral edge with the other two edges of its triangle. Denote their matrix transports in the tree gauge by `A` for the left detour and `B` for the right. With these orientations the mixed invariant is

```math
q=\tfrac12\operatorname{tr}(A^\dagger B)
=\cos\alpha\cos\beta+\eta\sin\alpha\sin\beta .
```

Here `η` is the axis dot product. Every path coefficient is scalar times its matrix transport. This follows by removing the scalar potentials with an interaction picture or, equivalently, integrating the phase accumulated during each dwell. The site probability is `p(v|s)=tr(U_vs† U_vs)/2`.

An ideal midpoint flip multiplies the sites of one triangle by minus one. Up to a terminal scalar phase, a crossing at normalized time `x` has weight `g(x)=+1` before the midpoint and `−1` after it. The cubic coefficient becomes

```math
\int_0^1 x(1-x)g(x)\,dx=0 .
```

For the left and right detours the time volumes on either side of the bridge give

```math
C_L=\tfrac12\int_0^1 x^2(1-x)g(x)\,dx=-\tfrac1{64},
\qquad
C_R=\tfrac12\int_0^1 x(1-x)^2g(x)\,dx=\tfrac1{64}.
```

Thus the measured amplitude block is `t⁴(B−A)/64+O(t⁵)`, and the click probability is `t⁸(1−q)/2048+O(t⁹)`. Fourth order refers to the amplitude block and eighth order to the probability. Distinct fixed `η` give distinct leading probabilities, including when one leading coefficient vanishes.

Any paired path contributes a trace around the closed walk formed by reversing its partner. A trace can depend on both axes only if the walk goes around both triangles and traverses the bridge twice, using at least eight hops. All probability differences are consequently `O(t⁸)`, uniformly over scalar drives. For each endpoint pair, the Gram matrices of all transports up to three hops agree between hypotheses. An isometry between their spans aligns the amplitude expansions through degree three. The diagonal interaction picture bounds the remaining operator-norm tails uniformly, regardless of drive strength or switching rate. The resulting squared Hellinger distance is `O(t⁸)`. The midpoint click gives a matching lower bound on one-shot distance. Multiplication of conditional affinities extends the shot converse to classical adaptation.

## Sharp threshold for common triangle potentials

For one uniform potential on each triangle, the scalar phase of a path crossing the bridge once depends only on the crossing time. Write it as `e^{iφ(x)}`, up to a constant phase. The relative phase satisfies `|φ′(x)|≤2m`. In a shot that lasts less than the full cap, the effective rescaled drive is no larger.

Subtract `φ(1/2)`. Then

```math
\operatorname{Re}\int_0^1 x(1-x)e^{i\phi(x)}dx
\ge \int_0^1 x(1-x)\cos\bigl(\min(2m|x-1/2|,\pi)\bigr)dx.
```

The odd clipped ramp `φ(x)=sgn(x−1/2) min(2m|x−1/2|,π)` gives equality and its imaginary moment vanishes. It is implemented by opposite saturated drives on the two triangles in the central interval of length `π/m`, with both drives zero outside. The lower bound decreases to zero for the first time at the polynomial root in the table. For `m>π` the integral is `−1/6+π/(4m)+π(6−π²)/(12m³)`. At the root the two quartic moments sum to zero. Their opposite imaginary parts are nonzero because `sin φ(x)` has strict opposite signs on the two halves of the ramp.

Only opposite peripheral endpoints can be axis-sensitive under triangle-common potentials. Expand in bridge crossings while keeping each triangle's internal dynamics exact. A segment beginning and ending at that triangle's bridge site has scalar matrix transport after summing walks. The two reversed loop orientations have equal weights, and `W^k+W^(−k) = tr(W^k) I` for `W∈SU(2)`. The common potential multiplies this return block by a scalar phase. If both endpoints do not lie on opposite peripheries, one triangle enters exclusively through such returns and cannot reveal its axis. Below the root, every sensitive click therefore has a cubic coefficient bounded away from zero.

## Sitewise construction at π

On the four geodesic vertices in order `(s,L,R,v)`, use the following normalized drives `tD`, in units of `π`. The remaining left site has drive `+π` and the remaining right site has drive `−π` throughout.

| Time | s | L | R | v |
| --- | ---: | ---: | ---: | ---: |
| First third | −1 | +1 | +1 | +1 |
| Second third | −1 | −1 | +1 | +1 |
| Last third | −1 | −1 | −1 | +1 |

The three ordered hop times have the law of three sorted iid uniform samples. Let `N_x` count the samples up to `x` and let `G(x)=N_x/3−x`, extended periodically. The time spent in negative-drive sites is the length of `{x:G(x)<0}`. Rotating all three samples around the circle by an independent uniform shift `r` preserves their joint law. The new empirical bridge is `G(x+r)−G(r)`. Conditional on the original sample, the new negative-drive occupation is the rank of `G(r)` under Lebesgue measure on the circle. The rank is uniform because the piecewise-linear bridge has no atoms. Therefore the cubic coefficient is exactly `sin(m)/(6m)` when all the signs in the schedule are scaled by `m`.

At `m=π` the left quartic dwell coefficient is

```math
c=\frac{243+108\sqrt3\pi+198\pi^2+i(-32\pi^3-81\sqrt3+18\sqrt3\pi^2+108\pi)}{2592\pi^4}.
```

The right coefficient is its conjugate by time reversal and opposite drives. The coefficient of `q` in the leading target probability is `2 Re(c²)>0`. In particular, `c≈0.01102980249−0.00192289591i`. One way to reproduce the expression is to convolve the directed path propagators for the three constant segments. On a segment of length `1/3` with `a` positive stages and `b` negative stages, the dwell coefficient for `k=a+b−1` hops is

```math
\frac{3^{-k}e^{i\pi/3}}{(a-1)!(b-1)!}
\int_0^1 z^{a-1}(1-z)^{b-1}e^{-2i\pi z/3}\,dz
```

when both signs occur. When all stages have the same sign, the coefficient is `3^(−k) exp(∓iπ/3)/k!`.

## Why the unrestricted minimum reduces to the cubic problem

For peripheral endpoints on opposite triangles the cubic coefficient is

```math
\frac{1}{6}Z(d),\qquad
Z(d)=\mathbb E\exp\left(-i\int_0^1 d_{N_x}(x)\,dx\right),
```

where the four measurable geodesic profiles `d_0,…,d_3` are bounded by the same peak `m`. Call the least peak at which `Z(d)=0` the cubic cancellation constant. A minimizing control exists. The primitives of uniformly bounded profiles are equi-Lipschitz, converge uniformly along a subsequence, and determine the phase uniformly on the simplex of ordered times.

Every cubic null at a positive cap can be made quartic-informative without increasing the peak. Vary the constant drive `c` at the extra vertex in each detour independently. Its coefficient has the form `C(c)=∫_0^1 e^(−icℓ)F(ℓ)dℓ`, where `ℓ` is dwell time at that vertex. The remaining dwell times total `1−ℓ`, so the phase from the fixed profiles tends uniformly to zero as `ℓ→1` and `F` is nonzero there. The values of `C` on any real open interval span the complex plane over the reals. If they lay on a line, analytic continuation would equate its Fourier transform with a constant times the transform of a conjugate density supported on negative dwell lengths. Uniqueness of Fourier transforms contradicts the nonzero positive-dwell density. Consequently the two independent constants can give `Re(C_L* C_R)≠0`, producing the desired eighth-order click.

For other endpoints, a mixed trace formed by two walks each of length at most four is possible only from bridge site to bridge site. For same-side endpoints, one walk has to go to the opposite triangle, traverse its full loop and come back. It uses at least five hops. For opposite-side endpoints with exactly one bridge site, traversing the full loop at that endpoint takes at least five hops including the bridge and the other side's peripheral edge. These pairs have identical transport Gram matrices through degree four and squared Hellinger distance `O(t¹⁰)`. For bridge-to-bridge endpoints the linear coefficient has uniform crossing weight. When `m<π`, its modulus is at least `sin(m)/m>0` by the same midpoint-centered cosine bound. Those endpoints then give squared Hellinger distance at most `O(t¹⁴)`. Thus no alternative endpoints reduce the unrestricted minimum below the cubic cancellation constant, which is already at most `π`.

Below the corresponding cap, the peripheral click has probability bounded below by a constant times `t⁶`, while its probability contrast is at most `O(t⁸)`. Its Hellinger contribution is at most `O(t¹⁰)`. The drive-free walk attains that order. Its cubic coefficient is `iI/6`, the quartic coefficient is `(A+B)/24`, and the relevant fifth-order term is `−iBA/120`. The two contributions to the degree-eight axis coefficient sum to `sin α sin β (1/288+1/360)=sin α sin β/160`. Uniform converse estimates for protocols using shorter shot durations follow by applying the bounds with their actual durations and effective caps.

## Exact algebraic characterization and certified numerical bounds

For a positive integer `n`, divide normalized time into `n` cells. For an integer array `a_{j,k}`, with `j∈{0,1,2,3}` and `0≤k<n`, the quantized drive is `π a_{j,k}/n` on that cell. Let `J_1,J_2,J_3` be independent integers in `{0,…,n}` with weights `1/(2n)` at the endpoints and `1/n` otherwise. Put `N_k^J=#{i:J_i≤k}` and evaluate the algebraic number

```math
Z_n(a)=\mathbb E_J
\exp\left(-\frac{i\pi}{n^2}\sum_{k=0}^{n-1}a_{N_k^J,k}\right).
```

Let `K_n` be the least integer `0≤K≤n` for which some array with `|a_{j,k}|≤K` has `|Z_n(a)|≤13/n`. Then

```math
m_{\rm site}=\pi\lim_{n\to\infty}\frac{K_n}{n}
=\pi\sup_{n\ge1}\frac{K_n}{n}.
```

To see this, round each hop time to the nearest cell edge. Each hop moves at most `1/(2n)`, so changing the occupied path in this way changes the phase by at most `3π/n`. The snapped paths use exactly the cell-average drives. Rounding these cell averages toward zero in units of `π/n` changes the phase by at most another `π/n`. A continuum null thus yields a feasible array at no larger cap, since `4π<13`. In the other direction, for a feasible array the unsnapped characteristic function is within `3π/n` of the algebraic value. Compactness of the primitives of the array profiles forces every subsequential limiting cap to be at least the continuum minimum. This sequence is an exact characterization, with combinatorial cost that grows rapidly in `n`.

The threshold also admits convergent upper certificates with arbitrary slack. Write `a_j′=a_{j−1}−i d_j a_j` for the forward amplitudes on the directed geodesic and `b_j′=−b_{j+1}+i d_j b_j` for the backward amplitudes, with `a_0(0)=b_3(1)=1` and the other forward and backward initial data zero. Variation of the endpoint amplitude has kernel `−i a_j b_j` in site `j`. If the real derivative rank were less than two, the continuous products `a_j b_j` would lie on one line through zero. The derivative of the sum of these products over sites `j,…,3` is `a_{j−1}b_j`, which would lie on the same line. A backward amplitude cannot vanish on an interval, since its differential equation would then force the next one to vanish there and eventually force `b_3=0`. Consequently, wherever `a_{j−1}≠0`, the ratio `a_j/a_{j−1}` is real by continuity from the set where `b_j≠0`. Induct from the phase `a_0`. Then the real function `R_j=a_j/a_0` satisfies `R_j′=R_{j−1}` by taking real parts, so `R_j=x^j/j!`. This contradicts vanishing endpoint amplitude. Thus every null is regular. With any slack in the cap, approximate a null and two independent perturbation directions by rational step profiles. Continuity of the endpoint and its derivatives preserves a small two-dimensional root certificate. One may enumerate these upper certificates with interval bounds for the two-variable map, alongside the algebraic lower certificates. This gives an arbitrarily precise two-sided computation in principle.

For a practical certified lower bound, a vanishing `Z` implies a phase variance of at least `π²/4`. Indeed, if `X` is the centered phase, then `E cos X=0` and `X²+π cos X≥π²/4` pointwise. For `x≤y`, define `C(x,y)` as the maximum absolute covariance of two functions of `N_x,N_y` taking values in `[−1,1]`. Multilinearity reduces the maximum to sign functions. Up to complements there are seven nonconstant choices, corresponding to nonempty subsets of `{0,1,2}`. Thus

```math
C(x,y)=4\max_{A,B}
|\Pr(N_x\in A,N_y\in B)-\Pr(N_x\in A)\Pr(N_y\in B)|.
```

For `a≤b`, the joint probability of counts `a,b` is `3! x^a (y−x)^(b−a)(1−y)^(3−b)/(a!(b−a)!(3−b)!)`. Couple the counts at two nearby times using the same uniform samples. Each coordinate of `C` is 12-Lipschitz because a count changes with probability at most three times the time change, and the covariance of sign functions changes by at most four times that probability.

Away from the diagonal, each fixed signed covariance has second derivative in either coordinate of magnitude at most 48. In the joint expectation, differentiating the product probabilities of three independent trials twice gives a bound `3·2·2²=24`. The factor 2 in each differentiation is the ℓ¹ norm of the derivative of the three multinomial cell probabilities. The product of marginal expectations contributes at most 24 by the same argument because only one factor varies in a given coordinate. The bound also holds after reversing the covariance's sign. On each off-diagonal mesh square, linear interpolation in each variable then gives an upper bound on each candidate signed covariance from its bilinear interpolant plus `12/n²`. The interpolant of the pointwise maximum at the mesh vertices dominates each candidate's interpolant. On the diagonal squares the Lipschitz bound gives an upper error at most `24/n`. These squares have total area `1/n`. The total one-sided quadrature correction is therefore at most `36/n²`.

Exact rational trapezoid quadrature with `n=1024` gives a value below `0.34828`. Since `Var X ≤ m²∫∫ C`, the certified lower bound is `π/(2 sqrt(0.34828+36/1024²)) = 2.661547…`. The argument permits asymmetric profiles, arbitrarily many switches, and profiles that depend on the shot duration.

## Sources and scope

The path expansion and duration accounting use the approaches in [Quantum-Flux-Observability](https://github.com/GoGoKo699/Quantum-Flux-Observability/tree/fb353e9378af5a51004c9715ea506f2f59116413). The fixed-spectrum parameter and the eight-hop mixed transport come from [Quantum-Holonomy-Readout](https://github.com/GoGoKo699/Quantum-Holonomy-Readout/tree/5ba21bfdbfee8ddafea194ec5f7f1530f5c6fb4e), whose readout uses photons across a shared frame window. The present walk uses one reset walker per shot and time-dependent scalar diagonal control. Sections II and III.4 of [Szigeti, Homa, Zimborás and Barankai, arXiv:1905.03914v2](https://arxiv.org/html/1905.03914v2) cover the short-time path expansion and time-dependent hopping. The internal transport is taken from the holonomy source and the joint drive optimization is derived here.

The accompanying Python verifier checks the three protocols with full 12-by-12 propagators. The C++ verifier checks the rational comparison in the covariance certificate using integer arithmetic.
