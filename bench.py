"""
bench.py - Task 1: Benchmark Experiment
Measures the performance of the algorithms in algorithms.py.

Java analogy: Like benchmark tests you write in JUnit for algorithmic
complexities (e.g., sorting N elements). Here we generate synthetic data
and measure elapsed time for different input sizes.

This script prints results so you can understand:
- how runtime grows with input size
- which algorithm is faster for small data
"""

import time
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import algorithms


def generate_parcels(n, start_id=1000):
    """Generate a list of n fake parcels with increasing IDs."""
    parcels = []
    for i in range(n):
        parcels.append({
            "parcel_id": f"VPS{start_id + i}",
            "sender": f"Sender{i}",
            "destination": f"City{i}",
            "weight_kg": round((i % 10) + 0.5, 1),
            "service": "standard"
        })
    return parcels


def run_bench():
    print("=== Algorithm Benchmark ===")
    print()

    # --- Binary search ---
    print("--- Binary search on sorted parcels ---")
    parcels = generate_parcels(1000)
    parcels = algorithms.merge_sort(parcels, key="parcel_id")
    target = parcels[500]["parcel_id"]
    n = 1000
    times = []
    for _ in range(5):
        t0 = time.perf_counter()
        algorithms.binary_search(parcels, target)
        t1 = time.perf_counter()
        times.append(t1 - t0)
    print(f"Input size: {n}")
    print(f"5 runs took {sum(times)*1000:.2f} ms total")

    # --- Merge sort ---
    print("\n--- Merge sort ---")
    times = []
    for n in [100, 200, 400, 800]:
        parcels = generate_parcels(n)
        t0 = time.perf_counter()
        algorithms.merge_sort(parcels, key="parcel_id")
        t1 = time.perf_counter()
        times.append((n, (t1 - t0) * 1000))
        print(f"n={n}: {times[-1][1]:.2f} ms")
    print("Merge sort runtime grows roughly linearly for small n,")

    # --- Top K heaviest ---
    print("\n--- Top K heaviest ---")
    parcels = generate_parcels(1000)
    for k in [5, 10, 50]:
        t0 = time.perf_counter()
        top = algorithms.top_k_heaviest(parcels, k)
        t1 = time.perf_counter()
        print(f"k={k}: {top} (took {(t1-t0)*1000:.2f} ms)")

    # --- Dijkstra ---
    print("\n--- Dijkstra (shortest route) ---")
    graph = algorithms.build_graph(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                                  "data", "roads.csv"))
    if graph:
        # Find shortest route between two known cities
        start, end = "Tiruchirappalli", "Kumbakonam"
        dist, path = algorithms.dijkstra(graph, start, end)
        print(f"Route {start} -> {end}: distance={dist:.1f} km, path={path}")


if __name__ == "__main__":
    run_bench()
