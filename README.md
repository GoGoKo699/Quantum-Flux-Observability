# Quantum Flux Observability

**How much forward evolution does a site-resolved experiment need to distinguish two magnetic flux patterns?** In a finite hopping graph, the shortest cycle whose flux differs sets the optimal short-time shot count. A phase-cycling measurement attains it using one particle, site preparation and detection, and diagonal phase shifts on two sites at each control layer.

Let $`L`$ be the length of the shortest distinguishing cycle, $`a=\lfloor L/2\rfloor`$, and $`b=\lceil L/2\rceil`$. Each shot allows at most $`t`$ units of forward evolution. The graph, common hopping magnitudes, on-site energies and pair of flux assignments are fixed.

| Access or resource | Sharp short-time result at fixed error |
| --- | --- |
| Ideal site detector and instantaneous phase control | $`\Theta(t^{-2b})`$ shots |
| Detector replaces the true site uniformly with probability $`\eta`$ | $`\Theta\!\left((\eta+t^{2a})/((1-\eta)^2t^{2L})\right)`$ shots for $`0\leq\eta\lt 1`$ |
| Control layers used by the construction | $`b-1`$ layers with two phase-shifted sites per layer |
| Bounded-strength on-site control | Graphs with the same $`L`$ can have different clean exponents |

The experiment splits a shortest distinguishing cycle into two balanced paths. Random phase shifts mark them, and a Fourier-weighted count of clicks at their meeting site isolates their interference. The contrast is of order $`t^L`$. An ideal detector reports the meeting site with probability at most of order $`t^{2a}`$, which reduces the variance. A fixed positive detector floor raises the shot exponent to $`2L`$. The lower bound covers arbitrary diagonal phase kicks within each shot and classical adaptation across fresh shots.

## Read the science

| Question | Where to begin |
| --- | --- |
| What information and controls does a shot use? | [Model](science/model.md) |
| Why do the construction and converse agree? | [Shortest-cycle theorem](science/optimality.md) |
| How can all triangle fluxes agree while a longer cycle differs? | [Integral cycle lattice](science/cycle-lattice.md) |
| What changes with finite-strength drives or fewer control layers? | [Finite-strength control](science/finite-strength.md) · [Caged rings](science/caged-rings.md) |
| Where do path expansions and phase cycling enter? | [Related work](references/RELATED_WORK.md) |

## Relative axes on two triangles

The [driven SU(2) walk](science/relative-axis-drive.md) extends the site-only experiment to matrix-valued link transport. [Quantum-Holonomy-Readout](https://github.com/GoGoKo699/Quantum-Holonomy-Readout) supplies the fixed-spectrum axis parameter and the eight-hop mixed trace. The walk achieves the clean $`t^{-8}`$ shot law with a charged sitewise drive of rescaled peak $`\pi`$. The exact triangle-common threshold is $`4.398161553\ldots`$. The independent-site optimum is characterized by a convergent algebraic sequence and lies between $`2.6615`$ and $`\pi`$.

## Learn and reproduce

Start with the [short-time quantum-walk bridge](learning/SZIGETI_BRIDGE.md), then work through the [30 milestones](learning/MILESTONES.md). The [verification guide](verification/README.md) gives the commands and expected outputs for the matrix, scaling and integer-lattice checks. The [reading map](llms.txt) links the primary definitions and proofs.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
