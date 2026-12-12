# Sorting Algorithms Study Guide

A learning path for implementing sorting algorithms in Python (C++ optional later).
Work through them in order: each stage builds on ideas from the one before.

## How to use this guide

For each algorithm:

1. Read the idea, then close this file and implement it from memory in its own file (e.g. `01_bubble_sort.py`).
2. Write the signature as `def bubble_sort(arr: list) -> list` and decide up front: does it sort in place, or return a new list? Be consistent.
3. Test it against the shared edge cases below **and** the algorithm-specific ones.
4. Verify against `sorted()` on many random inputs (a tiny property test, see the end of this guide).
5. Before moving on, explain out loud why the complexity is what it is.

### Shared edge cases (test every algorithm against these)

- Empty list `[]`
- Single element `[5]`
- Two elements, sorted and reversed: `[1, 2]`, `[2, 1]`
- Already sorted input
- Reverse-sorted input
- All equal elements `[7, 7, 7, 7]`
- Many duplicates `[3, 1, 3, 2, 1, 3]`
- Negative numbers and zero `[-3, 0, 2, -1]`
- Large random input (e.g. 10,000 elements) compared with `sorted()`
- **Stability check**: sort tuples like `[(2, 'a'), (1, 'b'), (2, 'c')]` by the first field only; a stable sort must keep `'a'` before `'c'`

### Glossary

- **Stable**: equal keys keep their original relative order.
- **In-place**: uses O(1) extra memory (O(log n) recursion stack is usually still called "in-place").
- **Adaptive**: runs faster when the input is already partly sorted.
- **Comparison sort**: only compares elements; such sorts cannot beat Ω(n log n) in the worst case.

---

## Stage 1: Simple O(n²) sorts

Goal: get comfortable with loop invariants, swaps, and index boundaries.

### 1. Bubble Sort

**Idea:** Repeatedly walk the list and swap adjacent pairs that are out of order. After pass *i*, the largest *i* elements are in their final place at the end.

| Best | Average | Worst | Space | Stable | In-place |
|---|---|---|---|---|---|
| O(n)* | O(n²) | O(n²) | O(1) | Yes | Yes |

\* Only with the early-exit optimization.

**Practice:**
- Shrink the inner loop each pass (the tail is already sorted).
- Add an early exit flag: stop when a full pass makes no swaps.
- State the loop invariant in a comment.

**Edge cases:** already sorted input should take one pass with the early exit; reverse-sorted input is the worst case.

### 2. Selection Sort

**Idea:** Find the minimum of the unsorted part and swap it to the front. Repeat for the rest.

| Best | Average | Worst | Space | Stable | In-place |
|---|---|---|---|---|---|
| O(n²) | O(n²) | O(n²) | O(1) | No | Yes |

**Practice:**
- Count swaps: at most n − 1. Why is that useful when writes are expensive?
- Find a small input that shows it is **not stable** (hint: `[(2,'a'), (2,'b'), (1,'c')]`).
- Note it is not adaptive: sorted input still costs O(n²).

**Edge cases:** stability counterexample, all-equal input (no useless swaps if you check `min_idx != i`).

### 3. Insertion Sort

**Idea:** Grow a sorted prefix one element at a time, shifting larger elements right to insert the next one where it belongs.

| Best | Average | Worst | Space | Stable | In-place |
|---|---|---|---|---|---|
| O(n) | O(n²) | O(n²) | O(1) | Yes | Yes |

**Practice:**
- Shift instead of swap (hold the key, move elements, then place it once).
- Understand why it is great on small or nearly sorted inputs: this is why Timsort and introsort use it for small runs.
- Variant: binary insertion sort (binary search the position; fewer comparisons, same number of moves).

**Edge cases:** nearly sorted input (one element out of place), stability with `>` vs `>=` in the comparison (using `>=` breaks stability).

### 4. Shell Sort (optional bridge)

**Idea:** Insertion sort on elements that are `gap` apart, shrinking the gap until it is 1. Moves elements long distances early.

| Best | Average | Worst | Space | Stable | In-place |
|---|---|---|---|---|---|
| O(n log n) | depends on gaps | O(n²) with n/2 gaps, ~O(n^1.5) or better with good gaps | O(1) | No | Yes |

**Practice:**
- Implement with the simple `n // 2, n // 4, ..., 1` gaps, then try Knuth's `1, 4, 13, 40, ...` (`h = 3h + 1`) and compare timings.
- See how it generalizes insertion sort.

**Edge cases:** lists smaller than the first gap, gap sequence must end at 1.

---

## Stage 2: Divide and conquer, O(n log n)

Goal: recursion, the master theorem in practice, and partitioning.

### 5. Merge Sort

**Idea:** Split the list in half, sort each half recursively, then merge the two sorted halves.

| Best | Average | Worst | Space | Stable | In-place |
|---|---|---|---|---|---|
| O(n log n) | O(n log n) | O(n log n) | O(n) | Yes | No |

**Practice:**
- Write `merge(left, right)` as its own function first and test it alone.
- Use `<=` when taking from the left half to keep it stable.
- Derive T(n) = 2T(n/2) + O(n) → O(n log n).
- Variants: bottom-up (iterative) merge sort; merging with a single preallocated buffer instead of slicing.
- Related problem: count inversions in an array using merge sort.

**Edge cases:** odd lengths, one half exhausted before the other, stability check.

### 6. Quick Sort

**Idea:** Pick a pivot, partition so smaller elements are left and larger are right, then recurse on each side.

| Best | Average | Worst | Space | Stable | In-place |
|---|---|---|---|---|---|
| O(n log n) | O(n log n) | O(n²) | O(log n) avg stack, O(n) worst | No | Yes |

**Practice:**
- Implement **Lomuto** partition first (simpler), then **Hoare** partition (fewer swaps, trickier boundaries).
- Pivot choices: last element, random, median-of-three. Show why "last element" degrades to O(n²) on sorted input.
- **3-way partition** (Dutch National Flag) to handle many duplicates.
- Recurse on the smaller side first and loop on the larger to bound the stack at O(log n).
- Related problem: Quickselect (k-th smallest element in average O(n)).

**Edge cases:** already sorted and reverse-sorted input (pivot choice matters), all-equal input (2-way partition goes O(n²), 3-way fixes it), Python recursion limit on large adversarial inputs.

---

## Stage 3: Heap-based

Goal: the binary heap as an array, sift-down, and building a heap in O(n).

### 7. Heap Sort

**Idea:** Build a max-heap from the array, then repeatedly swap the root (max) to the end and sift down the new root on the shrunken heap.

| Best | Average | Worst | Space | Stable | In-place |
|---|---|---|---|---|---|
| O(n log n) | O(n log n) | O(n log n) | O(1) | No | Yes |

**Practice:**
- Index math: children of `i` are `2i + 1` and `2i + 2`; parent is `(i - 1) // 2`.
- Write `sift_down(arr, i, size)` yourself (don't use `heapq` for the sort itself).
- Build the heap bottom-up from `n // 2 - 1` down to 0, and understand why that is O(n), not O(n log n).
- Afterwards, compare with the `heapq` module and solve "k largest elements" with a heap.

**Edge cases:** nodes with only a left child, heap of size 1 or 2, duplicates.

---

## Stage 4: Non-comparison sorts, linear time

Goal: beat O(n log n) by using structure in the keys instead of comparisons.

### 8. Counting Sort

**Idea:** Count how many times each key appears, turn the counts into prefix sums (positions), then place each element in its final slot.

| Best | Average | Worst | Space | Stable | In-place |
|---|---|---|---|---|---|
| O(n + k) | O(n + k) | O(n + k) | O(n + k) | Yes (if done right) | No |

k = range of key values.

**Practice:**
- Make it stable: iterate the input **backwards** when placing into the output.
- Support negative numbers by offsetting by `min(arr)`.
- Support sorting records by a key function, not just ints (needed for radix sort).
- Think about when k ≫ n makes it a bad choice.

**Edge cases:** negatives, a huge range like `[0, 10**9]`, stability with records.

### 9. Radix Sort (LSD)

**Idea:** Sort integers digit by digit, from least significant to most, using a stable sort (counting sort) on each digit.

| Best | Average | Worst | Space | Stable | In-place |
|---|---|---|---|---|---|
| O(d·(n + b)) | O(d·(n + b)) | O(d·(n + b)) | O(n + b) | Yes | No |

d = number of digits, b = base (e.g. 10 or 256).

**Practice:**
- Reuse your stable counting sort as the per-digit pass.
- Understand why stability of each pass is required for correctness.
- Try different bases (10 vs 256) and compare.
- Handle negatives (e.g. split negatives and positives, or offset).
- Stretch: MSD radix sort for strings.

**Edge cases:** numbers with different digit counts, zeros, negatives.

### 10. Bucket Sort

**Idea:** Distribute values into buckets by range, sort each bucket (insertion sort), then concatenate.

| Best | Average | Worst | Space | Stable | In-place |
|---|---|---|---|---|---|
| O(n + k) | O(n + k) for uniform data | O(n²) | O(n + k) | Yes (if bucket sort is stable) | No |

**Practice:**
- Classic version: floats uniformly distributed in `[0, 1)`.
- Generalize to any range using `min` and `max`.
- Feed it skewed data (everything in one bucket) and watch it degrade.

**Edge cases:** all values equal (`max == min`, avoid division by zero), value exactly at the max, skewed distributions.

---

## Stage 5: Stretch, real-world hybrids

### 11. Timsort (Python's `sorted` and `list.sort`)

**Idea:** Find naturally ordered **runs** in the data (reversing descending ones), extend short runs to a minimum length (`minrun`, usually 32–64) with binary insertion sort, then merge runs using a stack with balancing rules. Uses "galloping" to speed up merges when one run keeps winning.

| Best | Average | Worst | Space | Stable | In-place |
|---|---|---|---|---|---|
| O(n) | O(n log n) | O(n log n) | O(n) | Yes | No |

**Practice (in order):**
1. Simplified Timsort: fixed run size (e.g. 32), insertion sort each run, then merge runs bottom-up.
2. Detect natural runs and reverse strictly descending ones (strictly, to keep stability).
3. Compute `minrun` the way CPython does.
4. Add the run stack and merge invariants.
5. Optional: galloping mode.
- Read CPython's `Objects/listsort.txt`; it is a very readable design document.
- Benchmark your version against `sorted()` and see why real data (partly sorted) favors it.

**Edge cases:** fully sorted (should be O(n)), fully reversed (one reversal, then O(n)), many short alternating runs, stability.

### 12. Introsort (optional, C++ `std::sort`)

**Idea:** Quick sort that switches to heap sort when recursion gets too deep (about 2·log₂ n) and to insertion sort for small partitions. Gets quick sort's speed with an O(n log n) worst case.

| Best | Average | Worst | Space | Stable | In-place |
|---|---|---|---|---|---|
| O(n log n) | O(n log n) | O(n log n) | O(log n) | No | Yes |

**Practice:** combine your quick sort, heap sort, and insertion sort. A good project if you move to C++.

**Edge cases:** adversarial inputs that would make plain quick sort O(n²).

---

## Summary table

| # | Algorithm | Best | Average | Worst | Space | Stable | In-place |
|---|---|---|---|---|---|---|---|
| 1 | Bubble | O(n) | O(n²) | O(n²) | O(1) | Yes | Yes |
| 2 | Selection | O(n²) | O(n²) | O(n²) | O(1) | No | Yes |
| 3 | Insertion | O(n) | O(n²) | O(n²) | O(1) | Yes | Yes |
| 4 | Shell | O(n log n) | gap-dependent | O(n²) | O(1) | No | Yes |
| 5 | Merge | O(n log n) | O(n log n) | O(n log n) | O(n) | Yes | No |
| 6 | Quick | O(n log n) | O(n log n) | O(n²) | O(log n) | No | Yes |
| 7 | Heap | O(n log n) | O(n log n) | O(n log n) | O(1) | No | Yes |
| 8 | Counting | O(n + k) | O(n + k) | O(n + k) | O(n + k) | Yes | No |
| 9 | Radix (LSD) | O(d(n + b)) | O(d(n + b)) | O(d(n + b)) | O(n + b) | Yes | No |
| 10 | Bucket | O(n + k) | O(n + k) | O(n²) | O(n + k) | Yes* | No |
| 11 | Timsort | O(n) | O(n log n) | O(n log n) | O(n) | Yes | No |
| 12 | Introsort | O(n log n) | O(n log n) | O(n log n) | O(log n) | No | Yes |

\* If each bucket is sorted with a stable sort.

## Suggested folder layout

```
sort_algorithms/
├── README.md              # this guide
├── 01_bubble_sort.py
├── 02_selection_sort.py
├── 03_insertion_sort.py
├── 04_shell_sort.py
├── 05_merge_sort.py
├── 06_quick_sort.py
├── 07_heap_sort.py
├── 08_counting_sort.py
├── 09_radix_sort.py
├── 10_bucket_sort.py
├── 11_timsort.py
├── 12_introsort.py
└── test_sorts.py          # one test file that runs every algorithm on the shared edge cases
```

## Testing tip: one property test for all of them

Write one test that loops over every sort function and, for a few hundred random lists (random lengths 0–50, values in a small range so duplicates appear), checks that the result equals `sorted(arr)` and that the input was not unexpectedly mutated (or was, if the function is in-place). Add the stability check for the algorithms marked stable. If you want to go further, `hypothesis` can generate the inputs for you.

## Progress checklist

- [ ] 1. Bubble sort
- [ ] 2. Selection sort
- [ ] 3. Insertion sort
- [ ] 4. Shell sort (optional)
- [ ] 5. Merge sort
- [ ] 6. Quick sort (Lomuto, Hoare, 3-way)
- [ ] 7. Heap sort
- [ ] 8. Counting sort
- [ ] 9. Radix sort
- [ ] 10. Bucket sort
- [ ] 11. Timsort (stretch)
- [ ] 12. Introsort (optional)
