"""
algorithms.py - Task 1: Algorithms and Complexity
Vaigai Parcel Service (VPS) - Parcel Management System

Six required algorithms:
1. binary_search - Search for a parcel by ID in a sorted list
2. merge_sort - Sort parcels (by weight, ID, etc.)
3. find_duplicates - Identify duplicate parcel IDs
4. top_k_heaviest - Find the K heaviest parcels
5. build_graph - Build delivery graph from road data
6. dijkstra - Find shortest delivery route between two cities

Python concepts explained with Java analogies (for a Java developer):
- Python list  = Java ArrayList
- Python dict  = Java HashMap
- Python set   = Java HashSet
- heapq module = Java PriorityQueue
- range(len()) = standard for-loop over indices
"""

import heapq
import csv


# =====================================================================
# 1. BINARY SEARCH
# =====================================================================
# Java analogy: Arrays.binarySearch() on a sorted ArrayList
# We sort parcels by parcel_id, then binary search for a target ID.
# Returns the index of the parcel, or -1 if not found.
def binary_search(parcels, target_id):
    """
    Search for a parcel with the given parcel_id in a sorted list of parcels.

    Parameters:
        parcels : list of dict - sorted by parcel_id ascending
        target_id : str - the parcel_id to find

    Returns:
        int - index of the parcel if found, else -1
    """
    left = 0
    right = len(parcels) - 1

    while left <= right:
        mid = (left + right) // 2
        mid_id = parcels[mid]["parcel_id"]

        if mid_id == target_id:
            return mid
        elif mid_id < target_id:
            left = mid + 1
        else:
            right = mid - 1

    return -1


# =====================================================================
# 2. MERGE SORT
# =====================================================================
# Java analogy: Recursive merge sort on an ArrayList, using a Comparator
# We implement top-down merge sort. Default sort key is parcel_id.
def merge_sort(parcels, key="parcel_id"):
    """
    Sort parcels using merge sort.

    Parameters:
        parcels : list of dict - parcels to sort
        key : str - field name to sort by (default "parcel_id")

    Returns:
        list of dict - sorted parcels (new list, original not modified)
    """
    if len(parcels) <= 1:
        return parcels[:]

    mid = len(parcels) // 2
    left = merge_sort(parcels[:mid], key)
    right = merge_sort(parcels[mid:], key)

    return _merge(left, right, key)


def _merge(left, right, key):
    """Merge two sorted lists into one sorted list."""
    result = []
    i = j = 0

    while i < len(left) and j < len(right):
        if left[i][key] <= right[j][key]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    # Append any remaining elements
    while i < len(left):
        result.append(left[i])
        i += 1
    while j < len(right):
        result.append(right[j])
        j += 1

    return result


# =====================================================================
# 3. FIND DUPLICATES
# =====================================================================
# Java analogy: Iterate through ArrayList, add to HashSet; if add returns
# false, the element is a duplicate. Here we use a Python set (HashSet).
def find_duplicates(parcels):
    """
    Identify parcels with duplicate parcel_ids.

    Parameters:
        parcels : list of dict - parcels to check

    Returns:
        list of dict - parcels that have duplicate IDs (all occurrences
                       after the first one)
    """
    seen = set()          # like Java HashSet<String>
    duplicates = []       # like Java ArrayList<Parcel>

    for parcel in parcels:
        pid = parcel["parcel_id"]
        if pid in seen:
            duplicates.append(parcel)
        else:
            seen.add(pid)

    return duplicates


# =====================================================================
# 4. TOP K HEAVIEST PARCELS
# =====================================================================
# Java analogy: Use PriorityQueue (min-heap) of size K. For each parcel,
# add to heap; if heap size > K, poll the smallest. At end, heap holds
# the K heaviest. Python heapq is a min-heap.
def top_k_heaviest(parcels, k):
    """
    Find the K heaviest parcels by weight_kg.

    Parameters:
        parcels : list of dict - parcels with weight_kg field
        k : int - number of heaviest parcels to return

    Returns:
        list of dict - K heaviest parcels, sorted descending by weight
    """
    if k <= 0:
        return []

    # Min-heap of (weight, tiebreaker_index, parcel). The index breaks ties
    # when two parcels have the same weight so Python never compares dicts.
    heap = []
    counter = 0

    for parcel in parcels:
        try:
            weight = float(parcel["weight_kg"])
        except (ValueError, TypeError):
            continue  # skip parcels with missing/invalid weight

        heapq.heappush(heap, (weight, counter, parcel))
        counter += 1
        if len(heap) > k:
            heapq.heappop(heap)  # remove the lightest in the heap

    # Extract parcels from heap and sort descending by weight
    result = [item[2] for item in heap]
    result.sort(key=lambda p: float(p.get("weight_kg", 0) or 0), reverse=True)
    return result


# =====================================================================
# 5. BUILD DELIVERY GRAPH
# =====================================================================
# Java analogy: HashMap<String, List<Edge>> adjacency list.
# Python dict mapping city name -> list of (neighbor, distance) tuples.
def build_graph(roads_csv_path):
    """
    Build an undirected weighted graph from a roads CSV file.

    CSV columns: from,to,km

    Parameters:
        roads_csv_path : str - path to roads.csv

    Returns:
        dict - adjacency list: {city: [(neighbor, distance_km), ...]}
    """
    graph = {}  # like Java HashMap<String, List<Edge>>

    try:
        with open(roads_csv_path, newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                city_a = row["from"].strip()
                city_b = row["to"].strip()
                distance = float(row["km"])

                # Undirected graph: add edge both ways
                if city_a not in graph:
                    graph[city_a] = []
                if city_b not in graph:
                    graph[city_b] = []

                graph[city_a].append((city_b, distance))
                graph[city_b].append((city_a, distance))
    except FileNotFoundError:
        print(f"Error: roads file not found: {roads_csv_path}")
        return {}
    except (KeyError, ValueError) as e:
        print(f"Error reading roads file: {e}")
        return {}

    return graph


# =====================================================================
# 6. DIJKSTRA SHORTEST ROUTE
# =====================================================================
# Java analogy: Dijkstra with PriorityQueue<Pair<distance, city>>.
# Python heapq is a min-heap; we push (distance, city) tuples.
# Returns (shortest_distance, path_as_list_of_cities).
def dijkstra(graph, start, end):
    """
    Find the shortest route from start to end using Dijkstra's algorithm.

    Parameters:
        graph : dict - adjacency list from build_graph()
        start : str - starting city
        end : str - destination city

    Returns:
        tuple - (distance_km, [city1, city2, ..., cityN])
                If no route exists, returns (float('inf'), [])
    """
    if start not in graph or end not in graph:
        return (float("inf"), [])

    # Min-heap of (distance_so_far, city, path_so_far)
    heap = [(0, start, [start])]
    # Best known distance to each city (like Java HashMap<String, Double>)
    best_dist = {start: 0}

    while heap:
        dist, city, path = heapq.heappop(heap)

        # If we popped a stale entry (already found a better path), skip
        if dist > best_dist.get(city, float("inf")):
            continue

        if city == end:
            return (dist, path)

        for neighbor, weight in graph.get(city, []):
            new_dist = dist + weight
            if new_dist < best_dist.get(neighbor, float("inf")):
                best_dist[neighbor] = new_dist
                heapq.heappush(heap, (new_dist, neighbor, path + [neighbor]))

    return (float("inf"), [])