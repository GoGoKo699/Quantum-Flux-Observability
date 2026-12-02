# Learning route for quantum flux observability

The first 12 milestones connect individual graph amplitudes to the experiment that generates the data. The following 18 build the matching test and converse, then trace what changes when the graph or the control changes. This allocation gives room to the steps that convert a short-time expansion into a statistical and control result.

The [Szigeti et al. bridge](SZIGETI_BRIDGE.md) maps the anchor's equations to the project and works through a triangle. The scientific pages give the exact assumptions and proofs.

## Background and preliminaries

### M01 Site states and graph support

**Central question.** What does an allowed one-particle hop mean in a matrix description?

**Understanding target.** Associate vertices with orthonormal site states and edges with nonzero hopping entries. Explain how Hermiticity relates the two orientations of an edge.

**Dependencies and connection.** Start from the matrix support that defines every possible path. [Model](../science/model.md)

### M02 The two hypotheses

**Central question.** Which microscopic quantities are shared by the two candidate Hamiltonians?

**Understanding target.** Identify equal edge magnitudes and real onsite terms, and isolate the unit-modulus relative edge phases as the unknown feature.

**Dependencies and connection.** M01 gives the entries. This identifies what can give a hypothesis-dependent contribution. [Model](../science/model.md)

### M03 Matrix products as walk weights

**Central question.** How does a matrix power sum over physical histories?

**Understanding target.** Expand a site-to-site matrix element of a product of generators, tracking each intermediate vertex and its ordered hopping factors. Recognize a diagonal entry as a wait at one site.

**Dependencies and connection.** M01 supplies the graph. This connects the propagator to paths carrying complex weights. [Anchor §II.1](SZIGETI_BRIDGE.md#focused-reading), [model](../science/model.md)

### M04 Distance and first arrival

**Central question.** Why do terms with fewer hops than the graph distance vanish?

**Understanding target.** Use support to locate the first possible amplitude order. Explain the factorial in a constant-generator time interval and why the coefficient still depends on coherent path sums.

**Dependencies and connection.** M03 exposes the individual terms. This supplies the arrival and variance bounds used later. [Anchor §II.1](SZIGETI_BRIDGE.md#focused-reading), [optimality](../science/optimality.md)

### M05 Time ordering and a uniform remainder

**Central question.** How can the short-time expansion control more than one fixed propagation schedule?

**Understanding target.** Explain the ordered integration simplex and use operator norm bounds to control the sum of terms beyond a given hop count.

**Dependencies and connection.** M03–M04 identify leading terms. A uniform remainder will cover alternative control choices. [Anchor §II.1](SZIGETI_BRIDGE.md#focused-reading), [optimality](../science/optimality.md)

### M06 Squaring an amplitude

**Central question.** What new information enters when two walks have a common start and finish?

**Understanding target.** Identify each contribution to a site probability as one path weight times the conjugate of another. Follow the triangle example through its first phase-dependent term.

**Dependencies and connection.** M02–M04 supply the amplitudes. The ordered pair closes into the walk that can carry relative flux. [Triangle example](SZIGETI_BRIDGE.md#two-paths-on-a-triangle), [optimality](../science/optimality.md)

### M07 Gauge and holonomy

**Central question.** Which combinations of edge phases survive a change of site phase conventions?

**Understanding target.** Show the cancellation of site phases around an oriented cycle. Explain how a spanning tree fixes a gauge and why backtracking contributes unit relative phase.

**Dependencies and connection.** M02 and M06 identify phase products. Cycle products supply the invariants tested by the experiment. [Anchor Appendix A](SZIGETI_BRIDGE.md#focused-reading), [cycle lattice](../science/cycle-lattice.md)

### M08 Diagonal control

**Central question.** What can a phase layer do at a chosen instant?

**Understanding target.** Describe its action on amplitudes and its absorption into a diagonal interaction frame. Explain why the hopping norm and graph support remain bounded uniformly over the phase settings.

**Dependencies and connection.** M03 and M05 give the walk expansion and its tail. The same expansion now describes controlled shots. [Anchor §III.4](SZIGETI_BRIDGE.md#focused-reading), [model](../science/model.md)

### M09 A complete fresh-shot record

**Central question.** What operations and observations does each round allow?

**Understanding target.** Account for fresh site preparation, forward hopping, diagonal layers and one final site label. Describe how a classical history may choose the next experiment.

**Dependencies and connection.** M01 and M08 define the apparatus. The record determines the access model of the converse. [Model](../science/model.md)

### M10 Root probabilities and affinity

**Central question.** Why compare square roots of probabilities when outcomes can be rare?

**Understanding target.** Express squared Hellinger distance through root differences and affinity. Relate a root difference to the original probability gap and its denominator.

**Dependencies and connection.** M06 and M09 give the two site laws. Root probabilities connect amplitude control and classical distinguishability. [Optimality](../science/optimality.md)

### M11 Replacement noise

**Central question.** Which two effects does independent uniform detector replacement have on a site law?

**Understanding target.** Write the observed law as a mixture of the clean law and the common uniform law. Track its minimum probability and the attenuation of the signal.

**Dependencies and connection.** M09–M10 specify the record and distance. The new floor competes with physically rare arrivals. [Model](../science/model.md), [optimality](../science/optimality.md)

### M12 The testing problem

**Central question.** How do the quantum dynamics and the classical decision combine into one resource question?

**Understanding target.** State what is supplied, which controls and observations are available, and how a total number of fresh shots is charged at a given time and error.

**Dependencies and connection.** M01–M11 combine to define the task. A sharp law requires both a realizable test and a guarantee covering every allowed strategy. [Model](../science/model.md), [optimality](../science/optimality.md)

## Narrative and innovation

### M13 The first distinguishing cycle

**Central question.** Why can every shorter closed walk be treated as phase matched?

**Understanding target.** Decompose a closed walk into simple cycles and backtracks. Use the minimum distinguishing cycle length to control the relative phase of each shorter walk.

**Dependencies and connection.** M06–M07 supply interference and holonomy. This statement governs the first hypothesis-dependent terms. [Optimality](../science/optimality.md)

### M14 Balanced arcs and distance

**Central question.** Why split a shortest distinguishing cycle near its midpoint?

**Understanding target.** Identify arcs of lengths $`a=\lfloor L/2\rfloor`$ and $`b=\lceil L/2\rceil`$ with common endpoints. Explain why a shorter path between those endpoints would imply a shorter distinguishing closed walk.

**Dependencies and connection.** M04 and M13 give arrival distance and the phase obstruction. The endpoints support both a visible interference term and a controlled arrival rate. [Optimality](../science/optimality.md)

### M15 Phase settings as path labels

**Central question.** How can two tagged sites distinguish one ordered pair of walk histories?

**Understanding target.** Assign charges $`+1`$ and $`-1`$ to the two arc sites at a cut. Identify the ordered pair that produces charge difference $`+2`$.

**Dependencies and connection.** M08 and M14 give phase layers and arc positions. The charge turns a vertex constraint into a Fourier frequency. [Optimality](../science/optimality.md)

### M16 Extracting the complex coefficient

**Central question.** Why are five phase values per layer enough?

**Understanding target.** Derive the discrete orthogonality relation for possible charge differences from $`-2`$ to $`2`$. Explain how independent phase choices at successive cuts retain exactly one product of segment amplitudes.

**Dependencies and connection.** M06 and M15 identify the bilinear term and its labels. The coefficient is measurable with a single final site readout per shot. [Optimality](../science/optimality.md)

### M17 Signal from the tagged arcs

**Central question.** Why does the selected coefficient see every nonzero holonomy difference on the chosen cycle?

**Understanding target.** Use one-hop amplitudes on the two arc histories and a leading stay amplitude in the odd case. Track the order $`t^L`$ and the complex direction of the hypothesis gap.

**Dependencies and connection.** M04, M14 and M16 fix the leading coefficient. A real projection chosen from the two supplied hypotheses retains its nonzero magnitude. [Optimality](../science/optimality.md)

### M18 Noise and variance of the score

**Central question.** How do arrival rarity and detector errors affect statistical cost?

**Understanding target.** Use the target indicator to bound the second moment by the observed target probability. Explain why the uniform replacement contributes to the variance while its Fourier mean vanishes.

**Dependencies and connection.** M04, M11 and M16 give the signal and background. Comparing variance with squared gap gives the construction's shot count. [Optimality](../science/optimality.md)

### M19 Endpoint alignment

**Central question.** How can two distinct Hamiltonians agree on all sufficiently short amplitudes?

**Understanding target.** For each endpoint, construct a common phase relating all short paths from the source by concatenating any two such paths. Apply the phase before comparing magnitudes.

**Dependencies and connection.** M05 and M13 relate path length to relative gauge. Endpoint alignment removes lower-order amplitude differences for every permitted phase schedule. [Optimality](../science/optimality.md)

### M20 Two complementary per-shot bounds

**Central question.** Why does the converse need both amplitude alignment and probability cancellation?

**Understanding target.** Use endpoint alignment to obtain the clean Hellinger bound of order $`t^{2b}`$. Use cancellation of short closed path pairs to bound each site gap by order $`t^L`$ before detector attenuation.

**Dependencies and connection.** M10, M13 and M19 supply the two comparisons. The replacement floor makes the second bound useful even where clean amplitudes are tiny. [Optimality](../science/optimality.md)

### M21 Adaptive histories and the sharp law

**Central question.** How does a bound for each shot constrain a policy that learns from earlier shots?

**Understanding target.** Condition on each realized history to combine affinity bounds. Relate the final binary error to affinity, then match the resulting lower bound with the behavior of the tagged score.

**Dependencies and connection.** M12, M18 and M20 connect resources, construction and converse. This gives the ideal power $`2\lceil L/2\rceil`$ and explains the fixed replacement-floor power $`2L`$. [Optimality](../science/optimality.md)

### M22 Integral cycles and residual phases

**Central question.** Why can a full-rank family of short cycles leave a discrete flux ambiguity?

**Understanding target.** Represent cycles by integer chord coordinates and interpret relative holonomies as characters of the integral cycle lattice. Explain how a finite-index proper subgroup can leave a nontrivial character invisible.

**Dependencies and connection.** M07 and M13 identify the cycle invariants. Integer index determines whether short-cycle data distinguish all sectors. [Cycle lattice](../science/cycle-lattice.md)

### M23 A projective-plane example

**Central question.** How can all triangle tests agree while a longer loop distinguishes the phases?

**Understanding target.** Follow the subdivision graph, the index-two triangle subgroup and the first negative loop of length six. Explain how the integral calculation and shortest-loop calculation answer different parts of the testing question.

**Dependencies and connection.** M21–M22 combine sample complexity and lattice index. The example makes the discrete ambiguity experimentally relevant. [Cycle lattice](../science/cycle-lattice.md)

### M24 Passive symmetry on an even ring

**Central question.** Why can opposite fluxes give equal probabilities throughout a free walk?

**Understanding target.** Combine bipartite sign conjugation with complex conjugation for an even ring with zero onsite terms. Relate passive blindness to the phase-controlled result.

**Dependencies and connection.** M06 and M17 identify accessible quadratures. This example isolates what diagonal control contributes. [Anchor §III.3](SZIGETI_BRIDGE.md#focused-reading), [finite-strength control](../science/finite-strength.md)

### M25 A bounded onsite drive

**Central question.** What extra short-time cost appears when phase cannot change instantaneously?

**Understanding target.** Identify the extra diagonal insertion required for opposite-flux contrast in the even-ring setting. Connect an upper bound on that contrast with a constant onsite perturbation that reaches its leading order.

**Dependencies and connection.** M08, M20 and M24 link control, statistics and symmetry. Finite drive strength imposes two extra inverse-time powers in the number of shots for this family. [Finite-strength control](../science/finite-strength.md)

### M26 Cage sectors of the free walk

**Central question.** What does it mean for free propagation on a diamond ring to stay in cages?

**Understanding target.** Follow how the arm combinations produced by the cell flux decompose the free Hamiltonian into invariant sectors.

**Dependencies and connection.** M03 and M07 explain hopping weights and flux. The invariant sectors supply the geometry for the kick-count bound. [Caged rings](../science/caged-rings.md)

### M27 Diagonal layers and cage crossings

**Central question.** How can pulse count prevent a signal at any free-evolution time?

**Understanding target.** Count how many cage boundaries a history can cross with a prescribed number of phase layers. Show why two histories can contribute at most $`2K+2`$ boundary crossings after combining their common endpoints, and why a winding needs at least $`r`$ crossings.

**Dependencies and connection.** M06, M08 and M26 identify interference, control and sectors. This controls an access constraint that extra free time cannot remove. [Caged rings](../science/caged-rings.md)

### M28 Testing the cage obstruction

**Central question.** How do suitable tagged arm paths convert sector motion into a flux signal?

**Understanding target.** Trace the tagged arm paths at depth $`K=\lceil(r-2)/2\rceil`$. Explain why their score attains the general short-time exponent at that depth.

**Dependencies and connection.** M15–M17 provide the selector, and M26–M27 provide the cage geometry. This relates the depth requirement to an explicit measurement scheme. [Caged rings](../science/caged-rings.md)

### M29 What the finite examples establish

**Central question.** What does a finite matrix or integer computation verify in each example?

**Understanding target.** Distinguish checking a Fourier coefficient, certifying an integer index, locating a negative loop, and observing a controlled short-time asymptotic. Identify the analytical arguments that supply the general statements.

**Dependencies and connection.** M16, M23, M25 and M28 give the separate examples. Each kind of evidence supports a specific part of the result. [Optimality](../science/optimality.md), [cycle lattice](../science/cycle-lattice.md), [finite-strength control](../science/finite-strength.md), [caged rings](../science/caged-rings.md)

### M30 What fixes observability and cost

**Central question.** How do cycle topology, detector noise, and control access jointly shape the test?

**Understanding target.** Explain the roles of the shortest distinguishing holonomy, the rise of a probability floor, and the different restrictions from finite drive strength and kick count. Trace each conclusion back to its experimental assumptions.

**Dependencies and connection.** M21, M23, M25, M27 and M29 bring the constructive test, the converse and its scope into one account. [Model](../science/model.md), [optimality](../science/optimality.md), [Szigeti et al. bridge](SZIGETI_BRIDGE.md)

## Extension to matrix-valued hopping

Revisit M19–M21 with Hilbert–Schmidt Gram alignment of short paths in place of scalar endpoint alignment. For M25, compare the one-variable clipped phase with the four-site occupation functional. Derive the tail bound and explain why the two quartic detours can retain a signal when the direct cubic path is dark. [Educational bridge](SZIGETI_BRIDGE.md#matrix-transport-on-two-triangles) · [Derivation](../science/relative-axis-drive.md)
