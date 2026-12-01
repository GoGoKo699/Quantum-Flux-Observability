# Bounded diagonal drive changes the shot cost

An instantaneous phase kick can apply a fixed angle in an arbitrarily short hopping window. A bounded onsite drive can accumulate only an angle of order $`t`$ in that window. For two fluxes whose free site probabilities agree, this can change the optimal shot exponent. The graph alone does not determine that change. A square and a six-site graph both have shortest distinguishing cycle length four, but their optimal ideal-detector shot counts are of orders $`t^{-6}`$ and $`t^{-8}`$, respectively.

## Access model

Each shot prepares a basis site $`s`$, evolves for at most $`t`$ under an unknown hopping Hamiltonian plus a known real diagonal drive $`D(u)`$, then measures the output site. The drive satisfies $`\sup_u\|D(u)\|\leq M`$ for a fixed $`M\gt 0`$ and can vary with time. The method may choose the source, duration and drive adaptively between reset shots. Let $`\eta`$ be the probability that the detector replaces its output by an independently uniform site label. We take $`t\to0`$ for the fixed graph, hopping Hamiltonians, drive bound and separated hypotheses. All three examples below use a constant onsite drive within a shot.

First consider zero-diagonal hopping hypotheses $`H`$ and $`-\overline H`$, where the bar denotes entrywise conjugation. A fixed site-diagonal unitary conjugation of either hypothesis leaves the entire site-only experiment unchanged. In particular, on a bipartite graph the pair $`H,\overline H`$ is in this same class: multiplying one sublattice by $`-1`$ converts $`\overline H`$ to $`-\overline H`$. A shared known bounded onsite potential can be included in the total drive when applying the converse.

We use squared Hellinger distance $`h^2(p,q)=\tfrac12\sum_v(\sqrt{p_v}-\sqrt{q_v})^2`$. If the largest possible one-shot distance is of order $`\kappa(t,\eta)`$, the optimal constant-error shot count is of order $`1/\kappa(t,\eta)`$. The lower bound follows from multiplication of conditional affinity bounds along an adaptive transcript. For the examples below a single output click has squared Hellinger distance of this order, so independent repetitions and a likelihood-ratio test attain the rate.

## General bounds in the conjugation class

Complex conjugation of the driven Schrödinger equation gives

```math
p_{-\overline H,D}(v\mid s)=p_{H,-D}(v\mid s).
```

Thus the free probability is identical in the two hypotheses, and the driven difference contains only terms with an odd total number of drive factors in the two interfering amplitudes. If the shortest distinguishing cycle has length $`L`$, a phase difference requires a closed walk with at least $`L`$ hops, obtained by concatenating the two walks in the probability. It follows that the probability contrast at any output is uniformly $`O(t^{L+1})`$. One power comes from the drive insertion. These are uniform Dyson estimates for bounded, measurable drives. For example, products of two Dyson terms with total degree at least $`k`$ are bounded in sum by the exponential tail with argument $`2t(\|H\|+M)`$ starting in degree $`k`$.

Two bounds control the ideal-detector distance. Write $`d`$ for the distance from source to output and ignore an unreachable output. Rephase one hypothesis by the relative path phase of a fixed shortest path to that output. Every walk with fewer than $`L-d`$ hops then agrees, since combining it with the reversed shortest path produces a closed walk of length below $`L`$. Hence the absolute amplitude difference after rephasing is $`O(t^{L-d})`$. Independently, the driven amplitude differs from its own free amplitude by $`O(t^{d+1})`$, since a contributing term requires both $`d`$ hops and a drive insertion. The two free magnitudes are equal. The triangle inequality bounds the difference of driven magnitudes by $`O(t^{d+1})`$ as well.

For even $`L=2m`$, use the first bound if $`d\lt m`$ and the second if $`d\ge m`$. The squared Hellinger distance is $`O(t^{2m+2})`$. For odd $`L=2m+1`$, the same reasoning gives $`O(t^{2m+4})`$ when $`d\lt m`$ or $`d\ge m+1`$. At $`d=m`$, it gives $`O(t^{2m+2})`$. When the leading free amplitude at a distance-$`m`$ output is nonzero, the ideal click probability has order $`t^{2m}`$ uniformly over bounded drives. The squared contrast divided by that probability then gives the stronger $`O(t^{2m+4})`$ also at that output. The odd example below shows why the leading-amplitude assumption matters.

For a detector floor, writing $`p_0,p_1`$ for the ideal laws and $`q_j=(1-\eta)p_j+\eta/|V|`$, the squared distance obeys both

```math
h^2(q_0,q_1)\le (1-\eta)h^2(p_0,p_1),\qquad
h^2(q_0,q_1)\le \frac{|V|(1-\eta)^2}{8\eta}\sum_v(p_0(v)-p_1(v))^2\quad(\eta\gt 0).
```

The first inequality follows by joint convexity. The second follows by rationalizing the difference of square roots and using the floor in both denominators. In particular, any fixed $`0\lt \eta\lt 1`$ gives a squared-distance bound of order $`t^{2L+2}`$ for this class. Stronger graph-specific cancellations can increase the power further.

## An even ring attains the general bound

Take an isolated cycle of length $`2m\ge4`$ and fixed hoppings with flux $`\Phi`$ and $`-\Phi`$, where $`\sin\Phi\ne0`$. The two shortest paths from one site to its antipode have hopping products $`P_A,P_B`$. Apply a constant drive $`\lambda`$ on one interior site of the first arm. In the first hypothesis, the target amplitude starts as

```math
A_D(t)=\frac{(-it)^m}{m!}(P_A+P_B)
+\frac{(-it)^{m+1}}{(m+1)!}\lambda P_A+O(t^{m+2}).
```

The first term is nonzero because $`\operatorname{Im}(\overline{P_B}P_A)\ne0`$. The second term contains the unique drive insertion along that shortest arm. There is no length-$`m+1`$ hop-only path by bipartiteness. The other hypothesis has the same probability as the first with $`\lambda`$ reversed. Their ideal click probabilities are $`\Theta(t^{2m})`$ and their difference has magnitude

```math
\frac{4|\lambda\operatorname{Im}(\overline{P_B}P_A)|}{m!(m+1)!}\,t^{2m+1}+O(t^{2m+2}).
```

The lower bound on Hellinger distance follows by keeping just this output in the sum. The denominator after rationalization is at most a constant times $`\eta+t^{2m}`$. Combining it with the general converse gives the optimal one-shot order

```math
\kappa_{\rm ring}(t,\eta)
=\frac{(1-\eta)^2 t^{4m+2}}{\eta+t^{2m}}.
```

For the upper bound, use the ideal-detector bound at small $`\eta`$ and the contrast bound when the floor is larger than the ideal click rate. This gives the displayed order uniformly for $`0\le\eta\lt 1`$. The ideal-detector shot exponent is $`2m+2`$, two powers above the instantaneous-kick exponent. At fixed positive $`\eta`$ the bounded-drive shot exponent is $`4m+2`$.

## A six-site graph with a stronger obstruction

Let the graph be $`K_{3,3}`$ with sublattices $`x_0,x_1,x_2`$ and $`y_0,y_1,y_2`$. Put $`\omega=e^{2\pi i/3}`$ and set $`H_{x_j,y_k}=\omega^{jk}`$, with conjugate reverse hoppings. The off-diagonal block is the unnormalized Fourier matrix, so $`H^2=3I`$. The square through $`x_0,y_1,x_1,y_2`$ has nonreal holonomy, so the shortest distinguishing length for $`H`$ and $`-\overline H`$ is four.

The free propagator has the form $`U_0(u)=c_uI-is_uH`$, with $`c_u,s_u`$ real. The term with exactly one drive insertion is

```math
A_1(t)=-i\int_0^t U_0(t-u)D(u)U_0(u)\,du.
```

For a return output, the free amplitude is real, while the one-insertion amplitude is imaginary because the only relevant matrix elements are diagonal entries of $`D`$ and $`HDH`$. For adjacent sites, the free amplitude is imaginary times $`H_{vs}`$, and the one-insertion term is real times $`H_{vs}`$. Between distinct sites in the same sublattice, the free amplitude is zero. In all three cases the contribution with a single drive factor to the probability difference vanishes exactly. The next odd drive count is three. At least four hops are still required, so $`|p_0(v)-p_1(v)|=O(t^7)`$ uniformly.

Between distinct sites in the same sublattice, the amplitude even in the drive is $`O(t^4)`$: its free term vanishes and its remaining terms use at least two hops and two drive insertions. Replacing $`D`$ by $`-D`$ changes the sign of the odd part. For complex $`E,O`$, the difference of $`|E+O|`$ and $`|E-O|`$ has absolute value at most $`2|E|`$, by comparing $`E+O`$ and $`O-E`$. Thus these outputs contribute $`O(t^8)`$ to ideal-detector Hellinger distance. Adjacent and return outputs have probabilities of order $`t^2`$ and one, respectively. The contrast bound gives $`O(t^{12})`$ and $`O(t^{14})`$ for their contributions.

For matching achievability, start at $`x_0`$, detect $`x_1`$ and set the constant drive on $`(y_0,y_1,y_2)`$ to $`(0,\lambda,2\lambda)`$ with $`0\lt \lambda\le M/2`$. Write $`O`$ and $`E`$ for the odd and even parts of the target amplitude in the drive. Their leading terms are

```math
O(t)=\frac{i\lambda(\omega+2\omega^2)}6 t^3+O(t^4),\qquad
E(t)=\frac{\lambda^2(\omega+4\omega^2)}{24}t^4+O(t^5).
```

The first coefficient comes from $`HDH`$ and the second from $`HD^2H`$. The click probability is of order $`t^6`$. The contrast $`4\operatorname{Re}(\overline O E)`$ has leading coefficient $`\sqrt3\lambda^3/36`$ at order $`t^7`$. The noisy and noiseless bounds therefore match, giving

```math
\kappa_{K_{3,3}}(t,\eta)
=\frac{(1-\eta)^2 t^{14}}{\eta+t^6}.
```

Compared with a square, the shortest distinguishing cycle is unchanged, but exact cancellation in the free dynamics increases the bounded-drive shot exponent from six to eight for ideal detection and from ten to fourteen at a fixed positive detector floor.

The argument extends to a square complex Hadamard block of any order $`n`$ as long as one rectangle has nonreal holonomy. Here the block has unit-modulus entries and satisfies $`BB^\dagger=nI`$, so the free relation $`H^2=nI`$ gives the same converse. For achievability, choose the two intermediate vertices of a nonreal rectangle and drive them at $`\lambda`$ and $`2\lambda`$. If the two hopping products are $`Q_1,Q_2`$, the contrast coefficient at order seven is $`\lambda^3\operatorname{Im}(\overline{Q_1}Q_2)/18`$, which is nonzero by the rectangle condition.

## An odd graph can retain the instantaneous-kick exponent

Join two endpoints with three internally disjoint paths of lengths two, two and three. Take real signed unit hoppings, with path products $`+1,-1,+1`$ respectively, and compare $`H`$ with $`-H`$. The only shorter cycle is the length-four cycle from the two short paths, so the shortest distinguishing cycle has length five. The two shortest path amplitudes cancel. Apply a constant drive $`0\lt \lambda\lt \min(M,1)`$ at the interior of the positive length-two path. The target amplitude has first term $`it^3(1+\lambda)/6`$ in the first hypothesis and $`it^3(-1+\lambda)/6`$ in the second. The two ideal click probabilities have order $`t^6`$ and their difference has leading term $`\lambda t^6/9`$.

The ideal instantaneous-kick converse bounds the clean squared distance by $`O(t^6)`$. The bounded-drive contrast bound gives the floor-dependent converse at order $`t^{12}`$. The target readout matches both and gives

```math
\kappa_{\rm theta}(t,\eta)
=\frac{(1-\eta)^2 t^{12}}{\eta+t^6}.
```

The ideal-detector shot exponent remains six even though the population contrast starts one order later than in the instantaneous-kick model. The cancellation suppresses the click background by two orders. A fixed positive detector floor removes that benefit.

The [finite verifier](../verification/verify_finite_strength.py) checks the leading coefficients, the free cancellation and the detector regimes in these examples. The uniform bounds for arbitrary bounded drives follow from the analytic arguments above.
