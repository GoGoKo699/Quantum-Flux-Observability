# The shortest-cycle theorem

Let $`L`$ be the shortest distinguishing cycle in the [model](model.md). Write $`a=\lfloor L/2\rfloor`$ and $`b=\lceil L/2\rceil`$. The optimal number of fresh shots under the time cap $`t`$, with error at most $`\delta`$ under each hypothesis, is

```math
N_\star(t,\eta,\delta)
=\Theta\!\left(
\frac{\eta+t^{2a}}{(1-\eta)^2 t^{2L}}\log\frac1\delta
\right).
```

This holds for sufficiently small $`t`$, uniformly in $`0\leq\eta\lt1`$ and $`0\lt\delta\leq1/8`$, with the graph and pair fixed. Any fixed error strictly between zero and one half gives the same powers of $`t`$. In particular, ideal readout gives $`t^{-2b}`$ and a fixed nonzero replacement rate strictly below one gives $`t^{-2L}`$.

## A phase-cycling measurement

Orient a shortest distinguishing cycle and choose source $`s`$ and target $`v`$ to split it into two internally disjoint paths from $`s`$ to $`v`$. Call them $`A`$ and $`B`$, with lengths $`a`$ and $`b`$ respectively. The distance from $`s`$ to $`v`$ is $`a`$. A shorter path combined with either arc would give two closed walks of length less than $`L`$. Their relative phases would both be trivial, forcing the relative cycle phase to be trivial too. The same argument for any split shows that a shortest distinguishing cycle is isometric in the graph metric.

Use $`b`$ forward intervals of length $`t/b`$. Index the vertices of the two paths by interval, repeating $`v`$ at the end of $`A`$ when $`a=b-1`$. At intermediate cut $`i`$, independently draw $`\theta_i`$ uniformly from the five angles $`2\pi k/5`$ and apply phases $`+\theta_i`$ at $`A_i`$ and $`-\theta_i`$ at $`B_i`$. All other sites are untouched. The two marked sites at any cut are distinct. Record the score

```math
Y=\mathbf 1\{\text{reported site}=v\}\exp\!\left(-2i\sum_{i=1}^{b-1}\theta_i\right).
```

For $`U_j=e^{-itH_j/b}`$, averaging over the angles gives the exact identity

```math
\mathbb E_jY=(1-\eta)
\prod_{i=1}^{b}(U_j)_{A_i,A_{i-1}}\,
\overline{(U_j)_{B_i,B_{i-1}}}.
```

To see this, insert a site resolution at each cut in the forward amplitude and its conjugate. The phase exponent at a cut is the difference of two site charges in $`\{-1,0,1\}`$. Its range is $`-2`$ through $`2`$. Averaging against $`e^{-2i\theta_i}`$ selects the exponent $`+2`$, so the forward and conjugate histories visit $`A_i`$ and $`B_i`$ respectively. Five residues are enough to exclude aliasing. The additive detector offset contributes zero since the Fourier character is nontrivial.

The leading term of the product is $`i^{b-a}(t/b)^L`$ times the oriented product of the weighted cycle edges. A length-one step contributes its hopping entry, and a repeated vertex contributes one at leading order. The two leading coefficients differ because the magnitudes are common and the fluxes differ. Thus the gap between the complex means has size $`\Theta((1-\eta)t^L)`$. Competing shortest paths can cancel in an unweighted amplitude. Here the intermediate charges select exactly one ordered pair, even when other paths have the same length.

The probability of any ideal target click is $`O(t^{2a})`$ uniformly in the angles. The amplitude expansion must use at least $`a`$ off-diagonal hops to reach the target. Consequently $`\mathbb E_j|Y|^2=O((1-\eta)t^{2a}+\eta)`$. Project the complex score onto the direction of the known difference of its means and use the midpoint as the testing threshold. Bernstein concentration with the bounded score gives the claimed upper bound. The linear gap term in the Bernstein denominator is also bounded by a constant times $`(1-\eta)t^{2a}+\eta`$ because $`L\geq2a`$. Each repetition consumes one fresh site state, $`b-1`$ control layers, one reported site and at most $`t`$ forward time.

## Uniform amplitude and probability bounds

Fix a source and a chosen control. Move all diagonal pulses into a frame in which the Hamiltonian alternates between diagonal conjugates of $`H_j`$. The terminal frame only changes site phases. For total hopping time $`\tau\leq t`$, the norm of the order-$`k`$ Dyson term is bounded by $`(Mt)^k/k!`$, with $`M`$ a common bound on the Hamiltonian norms. This bound is independent of the number and placement of pulses. Products of Hamiltonian entries in a Dyson term are walks. Diagonal entries are stays. Conjugation inserts known phases which cancel in the ratio between the two hypotheses.

For any target, two paths from the source with at most $`b-1`$ hops form, upon reversing the second one, a closed walk with fewer than $`L`$ hops. Their phases therefore change by the same endpoint-dependent factor between the two hypotheses. A diagonal rephasing at the output aligns every term of Dyson degree less than $`b`$. The remaining vector amplitude has norm difference $`O(t^b)`$. Taking modewise absolute values is contractive in Euclidean norm, so the squared Hellinger distance of the whole clean output distributions is $`O(t^{2b})`$.

Expand a site probability as a product of an amplitude and a conjugate amplitude. Any pair whose total Dyson degree is less than $`L`$ has fewer than $`L`$ hopping edges in its closed walk. Its contribution agrees across hypotheses. Uniform convergence of the paired expansion yields

```math
\max_v |p_0(v)-p_1(v)|=O(t^L).
```

An endpoint whose initial amplitude vanishes can have a much smaller clean probability. That fact is retained in the amplitude bound, which does not divide by a site probability.

## Detector floor and adaptive shots

Use the squared Hellinger convention $`h^2(p,q)=\tfrac12\sum_v(\sqrt{p(v)}-\sqrt{q(v)})^2`$. Its affinity is $`1-h^2`$. Joint convexity under detector replacement gives $`h^2(q_0,q_1)\leq (1-\eta)h^2(p_0,p_1)`$. For $`\eta\gt0`$ the common floor $`\eta/n`$ and the probability-gap bound give

```math
h^2(q_0,q_1)=O\!\left(\frac{(1-\eta)^2t^{2L}}{\eta}\right).
```

For replacement rate at most one half, combine the clean and floor bounds and use $`L=a+b`$. Above one half the floor bound alone has the correct scale. Together they give the uniform per-shot bound

```math
h^2(q_0,q_1)=O\!\left(
\frac{(1-\eta)^2t^{2L}}{\eta+t^{2a}}
\right).
```

Classical adaptation does not alter the uniform bound. Conditional on any shared transcript the policy supplies the same distribution of control settings under both hypotheses. Conditional affinities are therefore all at least $`1-C\kappa`$, where $`\kappa=(1-\eta)^2t^{2L}/(\eta+t^{2a})`$. Applying the affinity sum over one more report gives a full transcript affinity of at least $`(1-C\kappa)^N`$. A decision with both errors at most $`\delta`$ has affinity at most $`2\sqrt{\delta}`$, while passing from the transcript to that decision can only increase affinity. This proves the lower bound for $`\delta\leq1/8`$. At any fixed error below one half, the positive required total variation distance gives the same lower-bound power.

[Integral cycle lattice](cycle-lattice.md) gives a finite example in which triangle information leaves a discrete sector. [Finite-strength control](finite-strength.md) and [caged rings](caged-rings.md) give different resource limits when diagonal phases are restricted.
