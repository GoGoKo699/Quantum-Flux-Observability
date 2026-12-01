# Short cycles and the integral cycle lattice

Choose one orientation for each edge. Integral edge chains with zero boundary form the cycle lattice $`\Lambda`$. A flux assignment on the graph defines a character $`W:\Lambda\to U(1)`$ by multiplying edge phases with their signed integer powers. Conversely, gauge-fix a spanning tree. Every chord completes one fundamental cycle and can carry its assigned phase independently. This identifies the full group of characters with site-gauge classes of flux.

Let $`\Lambda_\ell`$ be generated over the integers by simple cycles of length at most $`\ell`$. After these cycles are calibrated, allowed relative characters are exactly the characters of $`\Lambda/\Lambda_\ell`$. A real spanning set controls infinitesimal flux changes. If its integer span is a proper finite-index subgroup, the resulting discrete ambiguities still require longer loops to distinguish.

## A 31-site example

Start with six labels and the ten triangular faces

```text
123 124 135 146 156 236 245 256 345 346
```

The vertex set of the hopping graph is the set of nonempty faces, including vertices and edges. Connect two faces whenever one strictly contains the other. This is the graph of the barycentric subdivision of the six-vertex triangulation of the real projective plane. There are 31 sites and 90 edges. Every graph triangle is a strictly nested triple.

One flux assignment sets every hopping to $`+1`$. For the other, first place a sign on each original edge, negative exactly on $`25,26,34,36,45`$. For an edge between comparable faces $`A,B`$, use the sign joining their minimum labels, with $`+1`$ for coincident minima. In a nested triple all representatives belong to its largest face. Each original triangle has an even number of negative signs, so the flux of every graph triangle is $`+1`$ for both assignments.

The triangle generators have rank 60 and index two in $`\Lambda`$. To compute the index, use a spanning tree of the 31-site graph and retain the 60 chord coordinates of every triangle boundary. The 60-by-60 integer matrix has Smith diagonal with 59 ones and one two. The [verification script](../verification/README.md) computes this with exact integer arithmetic. Thus the triangle data determine every continuous flux degree of freedom locally and leave a two-element global ambiguity.

The shortest distinguishing cycle has length six. One such cycle is

```text
{1} → {1,2} → {2} → {2,5} → {5} → {1,5} → {1}.
```

Only the edge from $`\{5\}`$ to $`\{2,5\}`$ uses a negative sign. To see why a shorter cycle cannot work, split any cycle with a chord into two smaller cycles. A chordless four-cycle has alternating low and high faces in the containment order. The union of the two low faces is contained in both high faces. It is distinct from all four sites, since equality would force a chord. Joining all four sites to this union splits the cycle into triangles. A five-cycle necessarily has two successive containments in the same direction and hence a chord. Alternatively a breadth-first search on the signed double cover finds the same least length six.

At fixed error the [shortest-cycle theorem](optimality.md) gives $`\Theta(t^{-6})`$ clean shots to separate these two sectors and $`\Theta(t^{-12})`$ with a fixed positive replacement floor. For a comparable fixed gap visible on a triangle, the respective powers are four and six. Short-cycle calibration can therefore establish local identifiability while missing the distinction that is most expensive to test.
