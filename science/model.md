# Site-resolved flux discrimination

An unknown Hamiltonian is one of two supplied Hermitian matrices $`H_0,H_1`$ on the vertices of a finite simple undirected graph. For an edge $`\{u,v\}`$, write the entry in row $`v`$, column $`u`$ as $`(H_j)_{vu}=J_{uv}g_j(u,v)`$, where $`J_{uv}\gt0`$ is common to both hypotheses and $`g_j(v,u)=\overline{g_j(u,v)}`$. The real diagonal is also common, and nonedges have zero off-diagonal entries. Multiple connected components cause no change to the results.

For an oriented cycle $`C`$, the product $`W_j(C)=\prod_{(u,v)\in C}g_j(u,v)`$ is its Wilson loop. A site gauge is conjugation by a diagonal unitary. It multiplies the edge phases by an endpoint ratio, which cancels around every cycle. If all the Wilson loops agree, choose a spanning forest and match the relative phases along it by vertex phases. The cycle identities then match the remaining edges. Otherwise, $`L`$ denotes the least length of a simple cycle whose Wilson loop differs. A closed walk of fewer than $`L`$ hops gives the same phase under both hypotheses. Splitting at repeated vertices decomposes any closed walk into simple cycles and backtracks.

## One shot

Choose a source vertex $`s`$ and prepare its basis state. Alternate forward evolution under the same unknown Hamiltonian with known instantaneous diagonal unitaries. The sum of the forward durations is at most $`t`$. Measure once in the vertex basis. Subsequent shots can depend on earlier control settings and detector reports. No quantum register persists between shots. The converse permits any number of diagonal kicks within a shot.

The ideal detector reports the terminal site. In the noisy model it independently replaces this site with a uniformly random vertex with calibrated probability $`\eta`$. With $`n`$ vertices, the law of the reported site $`v`$ is

```math
q_j(v)=(1-\eta)p_j(v)+\eta/n.
```

Here $`p_j`$ is the ideal distribution for the chosen shot. Every shot counts, including shots with a report different from the designated target. Controls use neither a reverse Hamiltonian nor a prepared coherent superposition of sites. [Finite-strength control](finite-strength.md) charges the diagonal drive as part of the evolution instead of treating it as a kick.

## What the cost measures

The two candidate matrices are supplied to the experiment designer. The output chooses between them with error at most $`\delta`$ under either candidate. The [main theorem](optimality.md) gives the optimal number of fresh shots as $`t`$ tends to zero, with the graph and the two distinct loop phases fixed. Its constants can depend on their phase gap and edge magnitudes. Total forward evolution is at most the shot count times $`t`$.

If the matrices are site-gauge equivalent, every control commutes with the diagonal gauge and both preparation and measurement are site diagonal. All shot laws then agree for all durations. If $`\eta=1`$, the detector record is uniform under both hypotheses. The finite sharp cost applies when a differing loop exists and $`\eta\lt1`$.
