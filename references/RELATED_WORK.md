# Related work

## Path expansions and phase cycling

[Szigeti, Homa, Zimborás and Barankai](https://arxiv.org/abs/1905.03914v2) derive shortest-path amplitudes for continuous-time quantum walks and extend the expansion to time-dependent hopping. Their Sections II and III.4 supply the starting amplitude calculation and its use under diagonal rephasing. The [shortest-cycle theorem](../science/optimality.md) compares *pairs* of paths across two Hamiltonians and bounds an entire probability law uniformly over controls and adaptive reset shots.

[Bain](https://doi.org/10.1016/0022-2364(84)90305-6) and [Bodenhausen, Kogler and Ernst](https://doi.org/10.1016/0022-2364(84)90142-2) use Fourier phase cycling to select coherence-transfer pathways in NMR. The score here applies that mechanism to two designated site histories. The graph distance sets the target rate, while the first differing cycle fixes the score's signal order. Both orders enter the sharp shot count.

## Chiral walks and flux experiments

[Zimborás et al.](https://doi.org/10.1038/srep02361) describe loop phases and time-reversal breaking in transport. [Biamonte and Turner](https://arxiv.org/abs/1703.02542v2) classify time-asymmetry and gauge symmetries of unitary quantum processes. These works supply the free-walk symmetry underlying exact population blindness for opposite fluxes on an even ring. In the present model the site phase controls break the free symmetry without changing the preparation or detector interface.

[Bottarelli, Frigerio and Paris](https://arxiv.org/abs/2302.08472v2) analyze a specific chiral router and its estimation of a loop phase through quantum Fisher information. [Li et al.](https://doi.org/10.1038/s41377-021-00702-7) observe gauge-field effects using atom optics and site-population trajectories, including a coherent initial superposition. The present theorem uses basis-site preparation, a short forward time cap and a terminal site measurement. It determines the statistical cost in this interface across graphs.

[Luppi](https://arxiv.org/abs/2608.12519) derives closed-walk flux onsets for phase-sensitive measurement back-action in free quantum walks. The experiments studied there use sequential binary monitoring. Here an interleaved unitary phase control is followed by one terminal readout. [Gong et al.](https://arxiv.org/abs/2610.06709) study Hamiltonian learning from computational-basis input and readout for specified Pauli interactions. The graph cycle character here replaces a coordinate vector of local Pauli coefficients.

## Related operational models

[Quantum-Holonomy-Readout](https://github.com/GoGoKo699/Quantum-Holonomy-Readout/tree/5ba21bfdbfee8ddafea194ec5f7f1530f5c6fb4e) takes one-photon states with spatial block coherences and independent local frames. Its first differing closed-walk trace gives a copy threshold under local-frame twirling. Here the Hamiltonian advances the particle coherently through short propagation intervals on one copy. The resource is a fresh-shot time exponent, with a clean rare-click benefit and a detector-floor crossover.

[Quantum-Field-Chirality-Sensing](https://github.com/GoGoKo699/Quantum-Field-Chirality-Sensing/tree/a082cc2c04058f8568145604f61c12987f9ca1a1) establishes a cubic contrast, quadratic rare-event rate and a detector-floor crossover for simultaneous spin fields. The shared statistical mechanism is the ratio between a squared contrast and the rare-event rate. This work derives both powers from a graph loop and gives a uniform converse over all diagonal control schedules in the site-only architecture.

## Restricted drive and pulse depth

[Vidal, Mosseri and Douçot](https://doi.org/10.1103/PhysRevLett.81.5888) introduced Aharonov–Bohm caging. [Mukherjee et al.](https://doi.org/10.1103/PhysRevLett.121.075502) demonstrated caging in a photonic lattice. The [caged-ring theorem](../science/caged-rings.md) uses the cage basis to count how many control layers are needed before a distinct flux threaded around the whole ring can affect any site probability. The [bounded-drive analysis](../science/finite-strength.md) addresses a complementary restriction on the strength of applied site potentials.

The [bibliography](references.bib) records identifiers for these sources.
