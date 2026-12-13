# LEETCODE TOP INTERVIEW 150 — PYTHON DSA HACK SHEET
# Purpose: Recognise the pattern quickly, know the move, and avoid common traps.
# Format: Each topic has a one-line heading and a multiline explanation.
# Keep this file open while solving. First identify the pattern; then write code.

"""
HOW TO APPROACH ANY LEETCODE QUESTION
1. Read constraints first: n up to 10^5 usually needs O(n) or O(n log n).
2. Ask: Is it sorted? Is it asking for a range/window? Is it asking for pairs?
3. Identify the required output: existence, count, minimum/maximum, or actual sequence.
4. Start with the simplest brute force, then remove repeated work using a pattern.
5. Dry-run the smallest case, duplicates, empty input, and boundary cases.
6. State time and space complexity before finalising.

PYTHON QUICK REMINDERS
- Dictionary: seen[x], seen.get(x, 0), seen[x] = ...
- Set: x in seen, seen.add(x)
- Sort: arr.sort() changes list; sorted(arr) creates a new list.
- Queue: from collections import deque; q.popleft() is O(1).
- Heap: import heapq; heapq.heappush(h, x); heapq.heappop(h).
- Infinity: float('inf'); negative infinity: float('-inf').
- Integer division: // ; modulo: %.
- Strings are immutable; build with list then ''.join(parts).
- For recursion-heavy trees, watch recursion depth; iterative stack may be safer.
"""

# TOPIC: ARRAY / STRING
"""
HACK:
- One pass is enough when you only need a running answer.
- Use a frequency dictionary when counting or comparing occurrences.
- Use an output list when the question asks you to transform/filter in-place.
- If order does not matter, sorting or swapping may simplify the problem.
REMEMBER:
- Check empty input, one element, duplicates, and negative values.
- In-place means modify the given list; do not accidentally return a new one.
- Common patterns: Two Sum (hash map), product except self (prefix/suffix),
  majority element (Boyer-Moore), rotate array (reverse trick).
"""

# TOPIC: HASH MAP / HASH SET
"""
HACK:
- Need fast lookup, frequency, duplicate detection, or complement search? Use a hash.
- For Two Sum: at each x, check target-x BEFORE storing x.
- For grouping: map a canonical key to a list (e.g. sorted word or 26-letter count).
- For prefix-sum counts: store how many times each prefix sum has appeared.
REMEMBER:
- Dictionary/set average lookup is O(1).
- Use get(key, default) to avoid KeyError.
- Initialise prefix frequency with {0: 1} for subarray-sum counting.
- Do not confuse "seen before" with "how many times seen".
"""

# TOPIC: TWO POINTERS
"""
HACK:
- Sorted array + pair/triplet target? Put one pointer at each end.
- If sum is too small, move left forward; if too large, move right backward.
- For removing duplicates / moving zeroes, use slow pointer for the next write position.
- For palindrome, compare left and right while they move inward.
- For 3Sum: sort, fix one index, then use two pointers; skip duplicate values.
REMEMBER:
- The pointer movement must make progress toward the answer.
- This works especially well when sorted order tells you which side to discard.
- Be careful with duplicate skipping and loop condition left < right.
"""

# TOPIC: SLIDING WINDOW
"""
HACK:
- Contiguous subarray/substring + longest, shortest, or count? Think window.
- Expand right to include new items; shrink left while the window is invalid.
- Keep counts/sum inside the window instead of recalculating every time.
- For fixed-size window: add incoming item, remove outgoing item.
- For variable-size window: expand, then shrink until the condition is valid.
REMEMBER:
- Each pointer should move only forward: O(n), not O(n^2).
- "At most K" often helps solve "exactly K": exactly(K) = atMost(K)-atMost(K-1).
- Negative numbers can break the usual sum-based shrink logic; consider prefix sums/hash map.
"""

# TOPIC: PREFIX SUM
"""
HACK:
- Need sum of a range quickly? Build prefix where prefix[i] is sum before i.
- Range sum [l, r] = prefix[r+1] - prefix[l].
- Need count of subarrays with sum K? At running sum s, add frequency of s-K.
- Need equal 0s and 1s? Convert one value to -1, then look for equal prefix sums.
REMEMBER:
- Prefix sum turns a subarray into the difference of two prefixes.
- Initialise frequency with {0: 1} when a subarray may start at index 0.
- For range queries, use a leading zero in the prefix array to simplify indices.
"""

"""
HACK:
- Treat a matrix as rows and columns; always know dimensions m and n.
- Spiral traversal: maintain top, bottom, left, right boundaries.
- Rotate 90 degrees clockwise: transpose, then reverse each row.
- Set Matrix Zeroes: remember whether first row/column originally contain zero;
  use them as marker storage to achieve O(1) extra space.
- Search sorted matrix: start top-right; move left if too large, down if too small.
REMEMBER:
- Update boundaries after each traversal and check they have not crossed.
- Rectangular matrices are not necessarily square.
- Avoid modifying marker rows/columns before recording their original state.
"""

# TOPIC: INTERVALS
"""
HACK:
- Sort intervals by start time first.
- Merge: if current.start <= last.end, extend last.end; otherwise append.
- Overlap test: next.start <= current.end (for inclusive intervals).
- Meeting Rooms: sort starts/ends or use a min-heap of end times.
- Insert Interval: add intervals before, merge overlaps, then add remaining intervals.
REMEMBER:
- Clarify whether touching endpoints count as overlap.
- Sorting usually costs O(n log n); merging then costs O(n).
- Do not compare only starts; the previous merged end matters.
"""

# TOPIC: STACK
"""
HACK:
- Need matching brackets, undo/reverse order, or next greater/smaller? Think stack.
- Parentheses: push opening; closing must match the latest opening.
- Monotonic stack: pop while the current value makes the stack condition invalid.
- Store indices, not just values, when distance or answer positions are needed.
REMEMBER:
- Stack is LIFO: last in, first out.
- For next greater element, keep a decreasing stack and resolve popped indices.
- Every element is pushed/popped at most once: usually O(n).
"""

# TOPIC: MONOTONIC STACK
"""
HACK:
- Next greater: while stack top value < current, current is its answer.
- Next smaller: while stack top value > current, current is its answer.
- For histogram: when a bar is popped, calculate its width using the new stack top.
- For daily temperatures: store indices; answer is current_index - popped_index.
REMEMBER:
- Decide strictly < or <= based on how equal values should behave.
- Add a sentinel or flush the stack at the end if unresolved items remain.
- Indices give both value and distance.
"""

# TOPIC: LINKED LIST
"""
HACK:
- Use a dummy node when deleting/inserting near the head.
- Reverse: keep prev, curr, next; redirect curr.next, then advance.
- Find middle: slow moves 1, fast moves 2.
- Detect cycle: Floyd slow/fast pointers; if they meet, a cycle exists.
- Merge sorted lists: use a dummy node and attach the smaller current node.
REMEMBER:
- Save next before changing a pointer.
- Return dummy.next, not dummy.
- Draw nodes and arrows; most bugs are pointer-order bugs.
- Edge cases: empty list, one node, deleting head, odd/even length.
"""

# TOPIC: BINARY TREE — DFS
"""
HACK:
- DFS means go deep before returning; use recursion or an explicit stack.
- Preorder: node-left-right; inorder: left-node-right; postorder: left-right-node.
- Need height/depth? Return 1 + max(left, right).
- Need path information? Pass current path/sum down recursion.
- Need subtree answer? Return information upward from children.
REMEMBER:
- Base case is usually if node is None.
- Decide whether the answer is processed before, between, or after child calls.
- Global answer patterns: update answer at each node, return a useful value upward.
- Recursion space is O(height): O(log n) balanced, O(n) skewed.
"""

# TOPIC: BINARY SEARCH TREE (BST)
"""
HACK:
- BST rule: every left value is smaller; every right value is larger (per problem rules).
- Inorder traversal of a BST gives sorted order.
- Search: compare target; move only left or right.
- Validate BST using lower/upper bounds, not only parent-child comparisons.
- Kth smallest: inorder traversal and count visited nodes.
REMEMBER:
- Use bounds such as (-inf, inf); update bounds when moving down.
- Duplicates depend on the problem's BST definition.
- A node must satisfy every ancestor's constraint, not just its parent's.
"""

# TOPIC: GRAPH — DFS / CONNECTED COMPONENTS
"""
HACK:
- Model as adjacency list: graph[node] = neighbours.
- DFS/BFS from each unvisited node to count connected components.
- Grid islands: treat each cell as a graph node; explore 4 or 8 directions as specified.
- Clone graph: map original node -> cloned node to handle cycles.
REMEMBER:
- Track visited to prevent infinite loops.
- For undirected graphs, add both directions.
- Complexity with adjacency list: O(V+E).
- Check whether the graph is directed, undirected, connected, or weighted.
"""

# TOPIC: GRAPH — TOPOLOGICAL SORT
"""
HACK:
- Prerequisite/dependency ordering in a directed graph? Think topological sort.
- Kahn's algorithm: calculate indegree; queue all nodes with indegree 0.
- Remove a node, append it to order, reduce neighbours' indegrees.
- If processed count < V, a cycle exists.
REMEMBER:
- Only works for a Directed Acyclic Graph (DAG).
- DFS alternative: use 3 states (unvisited, visiting, done) to detect cycles.
- Course Schedule is cycle detection; Course Schedule II asks for an order.
"""

# TOPIC: GRAPH — SHORTEST PATH
"""
HACK:
- Unweighted graph: BFS.
- Non-negative weighted edges: Dijkstra with a min-heap.
- Negative edges: Bellman-Ford may be needed.
- Grid shortest path: BFS if every move has equal cost.
REMEMBER:
- Dijkstra is not correct with negative edge weights.
- Heap entries often contain (distance, node).
- Ignore stale heap entries if popped distance != dist[node].
- Relax an edge only when the new distance is smaller.
"""

# TOPIC: TRIE
"""
HACK:
- Many prefix searches or word dictionary operations? Use a Trie.
- Each node stores children; mark end-of-word separately.
- Insert/search one character at a time.
- Prefix search stops after the prefix; full-word search also checks end marker.
REMEMBER:
- Insert/search time is O(L), where L is word length.
- A prefix existing does not mean a complete word exists.
- Trie trades memory for fast prefix operations.
"""

# TOPIC: BACKTRACKING
"""
HACK:
- Need all combinations, permutations, subsets, or valid arrangements? Backtrack.
- Pattern: choose -> recurse -> undo choice.
- At each index, decide include/exclude for subsets.
- For permutations, use a used array/set or swap in-place.
- For combination sum, reuse or advance the start index according to the rules.
REMEMBER:
- Undo every change after recursion (pop, unmark, swap back).
- Sort first when it helps skip duplicates or prune.
- Prune as soon as a partial path cannot become valid.
- Output a copy of path: result.append(path[:]), not path.
"""

# TOPIC: DIVIDE AND CONQUER
"""
HACK:
- Split problem into smaller independent parts, solve them, combine results.
- Merge Sort: sort halves, then merge in O(n); total O(n log n).
- Quickselect: partition around pivot to find kth element without fully sorting.
- Binary tree recursion is also a divide-and-conquer style.
REMEMBER:
- Define the base case and the combine step clearly.
- Recurrence often looks like T(n)=aT(n/b)+combine_cost.
- Be careful with slicing: repeated list slicing can add memory/time overhead.
"""

# TOPIC: KADANE'S ALGORITHM
"""
HACK:
- Maximum sum contiguous subarray? At each value choose:
  start new subarray here OR extend the previous one.
- current = max(x, current + x); best = max(best, current).
- For circular maximum subarray, compare normal max with total_sum - minimum_subarray,
  but handle the all-negative case separately.
REMEMBER:
- Contiguous is the key word.
- Initialise with the first element or negative infinity; zero breaks all-negative cases.
- O(n) time and O(1) extra space.
"""

# TOPIC: BINARY SEARCH
"""
HACK:
- Sorted data or a monotonic yes/no condition? Think binary search.
- Standard search: while left <= right; discard half each iteration.
- First/last occurrence: use lower_bound / upper_bound style boundaries.
- Search on answer: if a candidate is feasible, decide which half can still contain optimum.
REMEMBER:
- Use mid = left + (right-left)//2.
- For lower bound, find first index with value >= target.
- For answer-space search, prove feasibility is monotonic.
- Infinite loops usually come from updating left/right incorrectly.
"""

# TOPIC: HEAP / PRIORITY QUEUE
"""
HACK:
- Repeatedly need the smallest/largest item? Use a heap.
- Python heapq is a min-heap; use negative values to simulate a max-heap.
- Kth largest: keep a min-heap of size k; pop when size exceeds k.
- Merge k sorted lists: heap stores (value, list/node identifier).
REMEMBER:
- Push/pop are O(log n); peek is O(1).
- A heap is not fully sorted; it only guarantees the root is smallest.
- For custom tie-breaking, store tuples such as (priority, tie_breaker, item).
"""

# TOPIC: GREEDY
"""
HACK:
- Make the locally best choice when you can prove it never blocks the global optimum.
- Sort by the quantity that controls the decision (end time, start time, cost, etc.).
- For interval scheduling, choosing the earliest finishing interval leaves most room.
- For jump/reach problems, track the farthest reachable position.
REMEMBER:
- A greedy idea needs a reason/proof, not just a convincing example.
- Test a counterexample where an early attractive choice may hurt later.
- Sorting plus one pass is a common greedy structure.
"""

# TOPIC: BIT MANIPULATION
"""
HACK:
- Odd/even: n & 1.
- Remove lowest set bit: n & (n-1).
- Is power of two: n > 0 and (n & (n-1)) == 0.
- XOR: a ^ a = 0 and a ^ 0 = a; useful for one unique number among pairs.
- Check bit i: (n >> i) & 1; set bit i: n | (1 << i).
REMEMBER:
- XOR is order-independent and cancels equal pairs.
- Python integers can be negative with unbounded signed representation; understand constraints.
- Mask with (1 << k) - 1 to keep the lowest k bits when required.
"""

# TOPIC: 2D DYNAMIC PROGRAMMING
"""
HACK:
- Two changing dimensions (two strings, two indices, grid rows/columns)? Think 2D DP.
- Longest Common Subsequence: equal chars -> 1 + diagonal; else max(top, left).
- Edit Distance: min(insert, delete, replace) using neighbouring cells.
- Grid paths: dp[r][c] from top and left, respecting obstacles.
- Initialise first row/column to represent empty prefixes or boundary paths.
REMEMBER:
- Write what dp[i][j] represents, including whether indices mean lengths or positions.
- Draw a tiny table and fill it by hand.
- Watch i-1/j-1 boundaries; a padded row and column often simplify code.
- Space can sometimes be reduced to one row.
"""

# TOPIC: SUBSEQUENCE / LIS
"""
HACK:
- Subsequence keeps relative order but need not be contiguous.
- LIS O(n log n): maintain tails; binary-search the first tail >= current value.
- LCS is 2D DP over two sequences.
- Increasing subsequence is not the same as a sorted contiguous subarray.
REMEMBER:
- The tails array is not necessarily an actual subsequence; its length gives LIS length.
- Use bisect_left for strictly increasing; bisect_right for non-decreasing.
- If the question asks for the actual sequence, store parent/predecessor information.
"""

# TOPIC: STOCK / STATE-MACHINE DP
"""
HACK:
- Buy/sell questions: define states such as holding, not holding, and completed transactions.
- Update states using previous-day values, not accidentally updated same-day values.
- One transaction: track minimum price so far and best profit.
- Unlimited transactions: sum every positive day-to-day increase (when rules allow).
REMEMBER:
- Read constraints: transaction limit, cooldown, and fee change the state transitions.
- State meaning first; transitions second; initial values third.
- Impossible states can start at negative infinity.
"""

# TOPIC: COMMON INTERVIEW TRAPS
"""
1. Off-by-one: distinguish inclusive [l, r] from half-open [l, r).
2. Duplicates: ask whether equal values should be skipped or counted separately.
3. Mutation: sorting/reversing may change the input; check if that is allowed.
4. Empty input: test before accessing nums[0] or head.val.
5. Integer boundaries: use the exact comparison (< vs <=) required by the statement.
6. Recursion: consider skewed trees and recursion depth.
7. Complexity: nested loops are not automatically O(n^2) if pointers only move forward.
8. Python: avoid list.pop(0); use deque for queues.
9. Return value: distinguish returning an index, value, count, boolean, or modified structure.
10. Explain why the pattern is correct, not only why it works on one example.
"""

# TOPIC: 30-SECOND PATTERN IDENTIFIER
"""
- Pair / triplet in sorted array                  -> Two Pointers
- Contiguous substring/subarray                   -> Sliding Window / Prefix Sum
- Fast lookup / duplicates / frequencies          -> Hash Map / Set
- Next greater/smaller element                    -> Monotonic Stack
- Matching brackets / undo                        -> Stack
- Merge overlapping ranges                        -> Intervals + Sorting
- Level order / shortest unweighted path          -> BFS
- Explore components / paths                      -> DFS
- Prerequisites / dependency order                -> Topological Sort
- Prefix dictionary / autocomplete               -> Trie
- All possible choices / arrangements             -> Backtracking
- Sorted input / monotonic feasibility            -> Binary Search
- Kth / repeatedly get min or max                 -> Heap
- Best contiguous sum                             -> Kadane
- Repeated choices with overlapping subproblems   -> Dynamic Programming
- Locally optimal choice with a proof             -> Greedy
- Pair cancellation / single unique value         -> XOR
- Tree height / subtree information               -> DFS recursion
"""

# TOPIC: FINAL RULE — HOW TO SOLVE, NOT MEMORISE
"""
For every problem, write these four lines before coding:
1. Pattern: Which topic does this match, and what clue tells me?
2. State: What does each pointer / map / stack / dp cell represent?
3. Move: Exactly when do I move a pointer, push/pop, or update a state?
4. Complexity: How many times can each element be processed?

Best practice: solve one problem, close the solution, and reproduce it from memory.
Do not memorise code blindly; memorise the decision that makes the code work.
"""
