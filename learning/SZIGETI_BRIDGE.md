# From short-time quantum walks to flux discrimination

A single excitation starts at a chosen site, evolves on a graph, and is detected at one site. Complex hopping phases alter interference between alternative routes. The experiment compares two supplied Hamiltonians with identical hopping magnitudes and onsite terms. Its aim is to determine how many fresh preparations are needed to tell their phase assignments apart.

The educational anchor is Balázs Endre Szigeti, Gábor Homa, Zoltán Zimborás, and Norbert Barankai, *Short-time behavior of continuous-time quantum walks on graphs*, Phys. Rev. A **100**, 062320 (2019). The readings use [arXiv:1905.03914v2, revised 13 June 2019](https://arxiv.org/abs/1905.03914v2). The [30-milestone map](MILESTONES.md) brings those readings into the [experiment and its resource model](../science/model.md).

## Focused reading

| Reading in the pinned version | Use in this project |
| --- | --- |
| [§II.1, Eqs. (6) and (12)–(15)](https://arxiv.org/html/1905.03914v2#S2.SS1) | Expand one amplitude into time-ordered path contributions. Graph distance rules out early terms, and the operator norm controls the tail. See M03–M05. |
| [§III.3, Eqs. (37)–(39)](https://arxiv.org/html/1905.03914v2#S3.SS3) | Interpret the phases as complex hopping factors. The example shows how cancellation can suppress a shortest-path amplitude. See M06 and M24. |
| [§III.4, Eqs. (40)–(41)](https://arxiv.org/html/1905.03914v2#S3.SS4) | Conjugation by a time-dependent diagonal unitary preserves the hopping norm. This motivates the frame that handles sequences of phase layers. See M08 and M25. |
| [Appendix A](https://arxiv.org/html/1905.03914v2#A1) | Site rephasing changes edge phases while preserving cycle products. See M07 and M22. |

## Translate the notation

The source labels the initial and final vertices by $`\lvert n\rangle`$ and $`\langle m\rvert`$. Here write $`\lvert s\rangle`$ and $`\langle v\rvert`$. Its matrix generator $`M(t)`$ becomes $`-iH_j`$ for a free segment under hypothesis $`j`$, or $`-iH_j(u)`$ in the diagonal interaction frame at time $`u`$. Its shortest-path term $`\Phi_p[M(t)]`$ is a complex amplitude contribution. In a static segment with $`d`$ hops, the ordered integration supplies $`t^d/d!`$. Time-dependent schedules retain the ordered integral.

Write $`d(s,v)`$ for the distance of one destination from the source and $`L`$ for the minimum length of a cycle whose holonomies differ. The first controls the earliest possible one-path arrival. The second controls the earliest possible hypothesis-dependent term in a site probability, because that term compares two paths with common endpoints. A shot records the final site and the control settings. The setup charges each fresh preparation and bounds the total forward evolution time within a shot by $`t`$.

## Two paths on a triangle

Choose vertices $`0,1,2`$, unit edge magnitudes, zero diagonal and the oriented entries $`H_{20}=H_{10}=1`$, $`H_{21}=e^{i\phi}`$. Hermiticity fixes the reverse entries. From $`0`$ to $`2`$ the first free amplitudes come from the edge $`0\to2`$ and the path $`0\to1\to2`$:

```math
\langle 2|e^{-itH}|0\rangle=-it-\frac{t^2}{2}e^{i\phi}+O(t^3),
\qquad
p(2|0)=t^2+t^3\sin\phi+O(t^4).
```

The leading arrival probability has order $`t^2`$. The first phase-dependent term has order $`t^3`$ and counts the three edges in the loop. Two phase hypotheses with different sines therefore give a probability gap of order $`t^3`$. For the target-hit indicator the variance has order $`t^2`$, so a fixed-confidence estimate needs order $`t^{-4}`$ shots. This example uses the sine quadrature. Phase settings can select a complex path-pair coefficient and test every pair of distinct holonomies.

## From an amplitude expansion to a testing theorem

Szigeti et al. give the path expansion and remainder bound for one amplitude. The [optimality account](../science/optimality.md) applies the expansion twice, once to the amplitude and once to its conjugate. Each surviving pair closes to a walk. Equal short holonomies force all terms with fewer than $`L`$ combined hops to agree. A second argument aligns the short one-path amplitudes by an endpoint rephasing. That alignment controls the squared Hellinger distance between the two site laws, even when destructive interference makes particular outcomes very rare.

The attaining experiment selects the two arcs of a shortest distinguishing cycle. Opposite phase shifts at the two tagged sites of each layer let a discrete Fourier average select that ordered pair. The complex mean retains both quadratures, and projecting onto the known direction of the difference gives a real statistic. The variance follows from the chance of hitting the tagged destination. A calibrated uniform detector replacement adds a common probability floor and scales the mean gap by the survival factor. At fixed error, the ideal experiment uses order $`t^{-2\lceil L/2\rceil}`$ shots. Any fixed positive replacement rate below one changes the power to $`t^{-2L}`$.

The [cycle lattice](../science/cycle-lattice.md) identifies what short cycles can reveal when their integral span has finite index. The [finite-strength control](../science/finite-strength.md) and [caged-ring](../science/caged-rings.md) accounts separate two control resources. One limits the phase that can accumulate in a fixed time. The other limits how often a diagonal layer can connect sectors of the free dynamics.

## Matrix transport on two triangles

Apply [§II.1](https://arxiv.org/html/1905.03914v2#S2.SS1) to each internal matrix block. The hopping support still fixes the first possible Dyson order. For a maximally mixed internal qubit, the site probability pairs two amplitudes through the normalized trace. The resulting trace can depend on the two axes only when the combined path goes around both triangles and crosses the bridge twice.

In [§III.4](https://arxiv.org/html/1905.03914v2#S3.SS4), time-dependent diagonal rephasing preserves the norm that bounds the Dyson tail. Here the scalar drive also reweights the bridge crossing throughout a charged shot. Work through the midpoint and clipped-ramp calculations in [driven relative-axis readout](../science/relative-axis-drive.md), then compare the two four-hop amplitudes with the [optical mixed trace](https://github.com/GoGoKo699/Quantum-Holonomy-Readout). This connects milestones M19–M21 and M25 to matrix transport.
