# CMPS 2200 Assignment 6
## Answers

**Name:**Lily Goldman


Place all written answers from `assignment-06.md` here for easier grading.


**1. Shortest shortest paths**

- **1b. (2 pts)** Work and span of `shortest_shortest_path`

  This is Dijkstra's algorithm with a priority of (weight, number of edges) instead of just weight. Comparing two tuples is still $O(1)$, so the cost is the same as Dijkstra. Each edge pushes at most one item onto the heap, and each push or pop costs $O(\log |E|) = O(\log |V|)$.

  **Work:** $O(|E| \log |V|)$

  **Span:** $O(|E| \log |V|)$. Each step must pop the current minimum before deciding what comes next, so the algorithm is sequential and the span equals the work.


**3. Improving Dijkstra**

- **3a. (4 pts)** What is the maximum
depth of a $d$-ary heap?

  Each level holds $d$ times as many nodes as the level above: $1, d, d^2, \dots$. With $n$ elements, the depth is the smallest $h$ with $1 + d + \dots + d^h \ge n$. So the maximum depth is $O(\log_d n)$, more precisely about $\lceil \log_d((d-1)n + 1) \rceil - 1$.

- **3b. (4 pts)** What is the work done by
`delete-min` and `insert` operations in a $d$-ary heap?

  **insert:** The new element swaps upward. Each step compares it with only its one parent, which is $O(1)$, and there are at most $O(\log_d n)$ levels. **Work: $O(\log_d n)$.**

  **delete-min:** The element moved to the root swaps downward. At each level we must find the smallest of the $d$ children, which takes $O(d)$ comparisons, over $O(\log_d n)$ levels. **Work: $O(d \log_d n)$.**

- **3c. (5 pts)** What is the work done by Dijkstra's algorithm using a $d$-ary heap?

  Dijkstra does one `delete-min` per vertex ($|V|$ total) and at most one `insert` per edge ($|E|$ total):

  $$O(|V| \cdot d \log_d |V| \;+\; |E| \log_d |V|) = O\big((|V| \cdot d + |E|)\log_d |V|\big)$$

- **3d. (6 pts)** What value of $d$ yields an overall running time of $O(|E|)$?

  Choose $d = |V|^{\epsilon}$.

  Then $\log_d |V| = \frac{\log |V|}{\log |V|^{\epsilon}} = \frac{1}{\epsilon}$, which is a constant. Plugging into 3c:

  - delete-min part: $|V| \cdot |V|^{\epsilon} \cdot \frac{1}{\epsilon} = \frac{|V|^{1+\epsilon}}{\epsilon} = O(|E|)$
  - insert part: $|E| \cdot \frac{1}{\epsilon} = O(|E|)$

  Total: $O(|E|)$.


**4. Spanning trees**

- **4a. (3 pts)** Is a solution to MST guaranteed to be a solution to MMET?

  **Yes.** Let $T$ be an MST and let $e$ be its heaviest edge, with weight $w$. Suppose some spanning tree $T'$ had every edge lighter than $w$. Removing $e$ from $T$ splits the vertices into two groups. $T'$ is connected, so it has some edge $e'$ that crosses between those groups, and $w(e') < w$. Adding $e'$ to $T$ in place of $e$ gives a spanning tree lighter than $T$, which is impossible because $T$ is an MST. So no tree has a smaller maximum edge, and $T$ is an MMET.

  (The reverse is not true: an MMET does not have to be an MST.)

- **4b. (3 pts)** Describe algorithm for next best MST.

  The next best tree differs from the MST $T$ by at least one edge, so it must leave out at least one edge of $T$. Try leaving out each edge of $T$ one at a time:

  1. Find the MST $T$ of $G$ (with Prim's or Kruskal's).
  2. For each edge $e$ in $T$ (there are $|V| - 1$ of them):
     - Remove $e$ from $G$.
     - Find the MST of $G - e$. If $G - e$ is disconnected, skip this edge.
     - Record this tree and its total weight.
     - Put $e$ back into $G$.
  3. Return the recorded tree with the smallest total weight.

- **4c. (2 pts)** What is the work of your algorithm?

  We run an MST algorithm once, then once more for each of the $|V| - 1$ edges in $T$. Each run costs $O(|E| \log |V|)$, so the total work is

  $$O(|V| \cdot |E| \log |V|)$$