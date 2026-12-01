# Exact kick depth on a caged diamond ring

On a ring of $`r\ge 3`$ diamonds, two hopping Hamiltonians can have different global fluxes while sharing the same $`\pi`$ flux on every diamond. Their site-to-site probabilities agree for every choice of evolution times if each shot uses fewer than $`\lceil(r-2)/2\rceil`$ diagonal kick layers. At that depth, the global flux can be distinguished with the optimal short-time sample exponent. A layer may apply arbitrary diagonal phases simultaneously.

## The ring

Write $`p_j`$ for port $`j`$ and $`a_j,b_j`$ for the two arms between $`p_j`$ and $`p_{j+1}`$, with indices taken modulo $`r`$. Set the hopping magnitude to one. The hopping Hamiltonian with phases $`\alpha=(\alpha_0,\ldots,\alpha_{r-1})`$ is the sum of

```math
\sum_{j=0}^{r-1}
\left[(|a_j\rangle+|b_j\rangle)\langle p_j|
+e^{i\alpha_j}|p_{j+1}\rangle(\langle a_j|-\langle b_j|)\right]
```

and its adjoint. The onsite energies are zero. Each diamond has flux $`\pi`$. The oriented ring through the $`a`$ arms has flux $`\Phi=\sum_j\alpha_j\pmod{2\pi}`$. Any simple cycle either goes around one diamond or follows the whole ring using one arm per diamond. This follows by deleting the degree-two arm vertices to get a ring with two parallel edges between successive ports. Thus two assignments with different $`e^{i\Phi}`$ have shortest distinguishing cycle length $`2r`$.

## Why fewer layers are blind

In the arm basis

```math
|L_j\rangle=(|a_j\rangle+|b_j\rangle)/\sqrt{2},
\qquad
|R_j\rangle=(|a_j\rangle-|b_j\rangle)/\sqrt{2},
```

each free interval is block diagonal. Block $`j`$ has basis $`(p_j,L_j,R_{j-1})`$. Conjugate the experiment by the unitary $`W_\alpha`$ that takes $`|R_j\rangle`$ to $`e^{-i\alpha_j}|R_j\rangle`$ and fixes the other basis vectors. In the transformed coordinates the free Hamiltonian $`W_\alpha^\dagger H_\alpha W_\alpha`$ has the same real couplings for all assignments.

A physical diagonal kick is a scalar on each port and a two-by-two matrix on each pair $`(L_j,R_j)`$. Its diagonal entries are unchanged by the basis rephasing. Its $`L_j\to R_j`$ matrix element acquires $`e^{i\alpha_j}`$ and the reverse acquires $`e^{-i\alpha_j}`$. Those transitions cross between blocks $`j`$ and $`j+1`$. An input arm is a sum of one component in each adjacent block. Assign it the home block $`j`$ of $`L_j`$. Its $`R_j`$ component acquires $`e^{i\alpha_j}`$ and can be counted as one crossing from its home block. An output arm uses the conjugate factors, giving a final crossing back to its home block if the last component is $`R_j`$. Ports belong to a single block.

Expand a site-to-site amplitude in histories of the block index. A history with $`K`$ kick layers crosses at most $`K+2`$ block boundaries, including the two possible endpoint crossings. When two histories interfere in a probability, concatenate the first with the reverse of the second. At each endpoint at most one boundary crossing survives. If both histories cross there, the crossings cancel because they use the same edge in opposite directions. After cancellation the pair gives a closed walk on the block ring of length at most $`2K+2`$. The only phase sensitivity is the product of the oriented $`e^{i\alpha_j}`$ factors on this walk. If $`2K+2\lt r`$, every such walk has winding number zero, so that product is one. Every site-to-site probability is then constant in $`\alpha`$.

The argument permits any nonnegative durations for the free intervals, even if total time is unrestricted. It applies separately to each shot setting, so selecting settings adaptively from earlier site readouts preserves equality of the full classical record. An independent common readout channel also preserves that equality.

## A matching protocol

Set $`K=\lceil(r-2)/2\rceil`$. Select endpoints and two ordered paths through the $`a`$ arms.

| Ring size | Source and target | Interior diamonds on each path |
| --- | --- | --- |
| $`r=2m`$ | $`a_0`$ and $`a_m`$ | $`m-1`$ |
| $`r=2m+1`$ | $`p_0`$ and $`a_m`$ | $`m`$ |

The paths follow opposite directions around the ring, with the clockwise path tagged positively. Both have $`r`$ hops, the graph distance between the chosen endpoints. At the $`j`$th cut mark the arm of the $`j`$th interior diamond of each path. Run $`K+1`$ hopping intervals of length $`\tau=t/(K+1)`$. At each cut choose an independent angle $`\theta_j`$ uniformly among the five multiples of $`2\pi/5`$. Kick the two marked sites by $`+\theta_j`$ and $`-\theta_j`$ respectively. Multiply the target detection indicator by $`\exp(-2i\sum_j\theta_j)`$.

The mean of this score is a single ordered product of transition amplitudes. At every cut each history has a phase charge in $`\{-1,0,1\}`$. The two charges can differ by $`+2`$ only when the first history visits the positive mark and the second visits the negative mark. Reduction modulo five distinguishes all five possible differences, so the Fourier average selects precisely that ordered pair of marked histories. Each selected one-interval amplitude starts with the unique shortest path between successive marks. This path takes two hops between adjacent arms via their common port, or one hop from the initial port in the odd case.

Consequently the mean score is

```math
\mathbb E_\alpha[Y]
=
\frac{e^{i\Phi}\tau^{2r}}{2^{2\lfloor r/2\rfloor}}
+O(t^{2r+2}).
```

Both selected paths have the same total number of hops, so the factors from the exponential series cancel in phase. Every correction within an interval adds at least two hops because the physical graph is bipartite with zero onsite energies. A target detection has probability $`O(t^{2r})`$ under every mask because the source and target are distance $`r`$ apart. Thus the mean gap is $`\Theta(t^{2r})`$ for any fixed pair of distinct fluxes, and the second moment of the score is $`O(t^{2r})`$. Testing an appropriate real component gives a constant-error shot count $`O(t^{-2r})`$, matching the general shortest-cycle lower bound. Under uniform replacement noise at rate $`\eta`$, the mean gap gains a factor $`1-\eta`$ and the second moment is $`O(t^{2r}+\eta)`$, giving the same crossover as the general result with $`L=2r`$.

This depth threshold uses instantaneous diagonal kicks separated by free evolution. It concerns diagonal layer count and site detection on the specified equal-magnitude lattice. The shot exponent takes $`t\to0`$ at fixed $`r`$ and fixed distinct fluxes. The displayed leading coefficient records the ring-size dependence of this particular protocol.

## Prior work and finite checks

The decomposition into finite blocks is Aharonov–Bohm caging. Vidal, Mosseri and Douçot introduced magnetic caging, and Mukherjee et al. observed it in a rhombic photonic lattice. Gligorić, Leykam and Maluckov studied how static and time-dependent disorder affect the localization. The result here uses the cage decomposition to count control layers needed to discriminate a global winding flux and pairs that obstruction with a layer-optimal readout. [Vidal et al.](https://doi.org/10.1103/PhysRevLett.81.5888) · [Mukherjee et al.](https://doi.org/10.1103/PhysRevLett.121.075502) · [Gligorić et al.](https://doi.org/10.1103/PhysRevA.101.023839)

The [finite verifier](../verification/verify_caged_rings.py) checks the block rephasing, subthreshold schedules, and the Fourier coefficient and its leading scale on rings of three through nine diamonds. The path argument establishes the exact result for all ring sizes and all subthreshold schedules.
