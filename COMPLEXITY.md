# COMPLEXITY.md - Task 1: Algorithms and Complexity

This document explains the time and space complexity of each algorithm implemented in algorithms.py.

## 1. Binary Search
**Time Complexity:** O(log n)  
**Space Complexity:** O(1)

The binary search algorithm works on a sorted list. In each iteration, it halves the search space, so it takes logarithmic time relative to the input size. It uses only a constant amount of extra space (just a few variables).

**Java Analogy:** Similar to `Arrays.binarySearch()` on a sorted ArrayList.

## 2. Merge Sort
**Time Complexity:** O(n log n)  
**Space Complexity:** O(n)

Merge sort is a divide-and-conquer algorithm that recursively splits the list, sorts each half, and merges them. It always takes O(n log n) time regardless of input order. However, it requires O(n) auxiliary space for the merging process.

**Java Analogy:** Similar to `Collections.sort()` on an ArrayList, which uses a TimSort algorithm (a hybrid of merge sort and insertion sort).

## 3. Find Duplicates
**Time Complexity:** O(n)  
**Space Complexity:** O(n)

This algorithm iterates through all parcels once (O(n)) and uses a set (HashSet) to track seen parcel IDs. In the worst case, it stores all n parcel IDs in the set.

**Java Analogy:** Like iterating through an ArrayList and using a HashSet to detect duplicates.

## 4. Top K Heaviest Parcels
**Time Complexity:** O(n log k)  
**Space Complexity:** O(k)

This algorithm uses a min-heap of size k to keep track of the k heaviest parcels. For each of the n parcels, it performs a heap push (O(log k)), and when the heap exceeds size k, it performs a pop (O(log k)). The final extraction and sorting takes O(k log k), which is dominated by O(n log k).

**Java Analogy:** Similar to using a PriorityQueue of size k in Java, where you add each element and remove the smallest when size exceeds k.

## 5. Build Delivery Graph
**Time Complexity:** O(m)  
**Space Complexity:** O(m + n)

Where m is the number of road segments (edges) and n is the number of cities (nodes). We process each road once to build the adjacency list, which takes O(m) time. The space is O(m + n) to store the adjacency list and all city nodes.

**Java Analogy:** Like building an adjacency list using a HashMap<String, List<Edge>> in Java.

## 6. Dijkstra Shortest Route
**Time Complexity:** O(m log n)  
**Space Complexity:** O(n + m)

Dijkstra's algorithm uses a priority queue (min-heap) that can contain up to O(m) entries (one per edge). Each edge is processed once, and heap operations take O(log n) time (where n is the number of nodes). The space is O(n + m) for the distance map and the heap.

**Java Analogy:** Similar to using a PriorityQueue<Pair<Double, String>> in Java, where you store the current shortest distance to each node.

## Summary of Complexity

| Algorithm | Time Complexity | Space Complexity | Best Case | Worst Case |
|-----------|-----------------|------------------|-----------|------------|
| Binary Search | O(log n) | O(1) | O(1) | O(log n) |
| Merge Sort | O(n log n) | O(n) | O(n log n) | O(n log n) |
| Find Duplicates | O(n) | O(n) | O(n) | O(n) |
| Top K Heaviest | O(n log k) | O(k) | O(k log k) | O(n log k) |
| Build Graph | O(m) | O(m + n) | O(m) | O(m + n) |
| Dijkstra | O(m log n) | O(n + m) | O(m log n) | O(m log n) |

*Note: n = number of parcels or cities, m = number of roads/edges*

For very large datasets, algorithms with O(n log n) time (like merge sort) will be the bottleneck, while those with O(log n) (binary search) are very efficient.
"""