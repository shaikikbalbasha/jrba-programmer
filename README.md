# Vaigai Parcel Service (VPS) - JRBA Section 2

A Python-based parcel management system developed as a practical assessment for a B.Tech AI/ML program. The application handles parcel booking validation, searching and sorting, duplicate identification, charge calculation, and shortest route finding.

## Project Structure

```
jrba-programmer-URK23CS7117/
├── algorithms.py                     # Task 1: Six core algorithms
├── models.py                         # Task 2: Parcel classes (OOP)
├── vps.py                            # Task 3: CLI application
├── billing.py                        # Task 4: Billing module with bugs (fixed)
├── bench.py                          # Task 1: Benchmark script
├── COMPLEXITY.md                     # Task 1: Complexity documentation
├── BUGS.md                           # Task 4: Bug analysis & fixes
├── requirements.txt
├── .gitignore
├── README.md
├── .github/workflows/tests.yml       # GitHub Actions CI
├── data/
│   ├── bookings.csv                  # Parcel booking data
│   └── roads.csv                     # Delivery route data
└── tests/
    └── test_vps.py                   # 22 pytest tests
```

## Tasks

### Task 1: Algorithms and Complexity (20 Marks)
Implemented six algorithms in `algorithms.py`:
1. `binary_search(parcels, target_id)` - O(log n) binary search
2. `merge_sort(parcels, key="parcel_id")` - O(n log n) merge sort
3. `find_duplicates(parcels)` - O(n) duplicate detection
4. `top_k_heaviest(parcels, k)` - O(n log k) top K heaviest using heap
5. `build_graph(roads_csv_path)` - Build delivery graph from roads.csv
6. `dijkstra(graph, start, end)` - O(m log n) shortest route

See `COMPLEXITY.md` for time/space complexity analysis and `bench.py` for performance benchmarks.

### Task 2: Object-Oriented Design (20 Marks)
Implemented parcel classes in `models.py`:
- `Parcel` - base class with validation and status tracking
- `StandardParcel` - standard delivery
- `ExpressParcel` - 1.5x surcharge for express
- `FragileParcel` - 2.0x + handling fee for fragile items
- `Hub` - manages multiple parcels
- `InvalidStatusError` - raised on invalid status transitions
- `make_parcel()` - factory function creating appropriate subclass

Class diagram: See repository files (draw.io diagram included)

### Task 3: Command-Line Application (15 Marks)
CLI in `vps.py` with three commands:
- `summary <bookings.csv>` - Show booking statistics
- `export <bookings.csv> <out.json>` - Export valid parcels to JSON
- `route <roads.csv> <FROM> <TO>` - Find shortest delivery route

### Task 4: Debugging and Testing (20 Marks)
- Fixed six intentional bugs in `billing.py` (one commit per fix, message starts with `Fix:`)
- Created 22 tests in `tests/test_vps.py` covering all modules
- Tests use `pytest.raises`, `tmp_path`, and `capsys` fixtures
- All tests pass locally and in GitHub Actions

### Task 5: Responsible AI Usage (15 Marks)
AI Usage Log documenting 6+ entries covering Tasks 1-4 with prompt, response summary, verification method, and correctness assessment.

## Setup & Running

### Installation
```bash
pip install -r requirements.txt
```

### Run Tests
```bash
python -m pytest tests/test_vps.py -v
```

### Use the CLI
```bash
# Show summary of bookings
python vps.py summary data/bookings.csv

# Export valid parcels to JSON
python vps.py export data/bookings.csv exported.json

# Find shortest route
python vps.py route data/roads.csv Tiruchirappalli Kumbakonam
```

### Run Benchmark (Task 1)
```bash
python bench.py
```

## Data Files

- **data/bookings.csv**: 17 parcel records with various data quality issues (missing weight, negative weight, duplicate IDs, unknown service types, extra whitespace) - used for validation testing
- **data/roads.csv**: 16 road segments between 11 Tamil Nadu cities - delivery network graph

## Developer Notes

Developed by a B.Tech AI/ML student with Java background, using Python 3.10+ and pytest. Python concepts are explained with Java equivalents throughout the code (e.g., `list` ~ `ArrayList`, `dict` ~ `HashMap`, `set` ~ `HashSet`).
