"""
vps.py - Task 3: Command-Line Application
Vaigai Parcel Service (VPS) - Parcel Management System

Three required commands:
  1. summary  <data/bookings.csv>     - show booking statistics
  2. export   <data/bookings.csv> <out.json>   - export valid parcels to JSON
  3. route    <data/roads.csv> <FROM> <TO>     - find shortest delivery route

Java analogy: argparse works like parsing String[] args in Java's main(),
but with automatic help, subcommands, and type conversion built in.
"""

import argparse
import csv
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import algorithms
import models


# ---------------------------------------------------------------------------
# CSV PARSING
# ---------------------------------------------------------------------------

def parse_bookings(csv_path):
    """
    Parse a bookings CSV file and return valid parcels plus error info.

    Validation rules:
    - Each row must have all 5 fields (parcel_id, sender, destination,
      weight_kg, service)
    - weight_kg must be a positive number
    - service must be one of: standard, express, fragile (case-insensitive)
    - parcel_id must not be empty

    Returns:
        (valid_parcels, invalid_rows)
        valid_parcels: list of dict
        invalid_rows: list of (row_number, reason)
    """
    valid = []
    invalid = []

    try:
        with open(csv_path, newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            row_num = 1  # header is row 1

            for row in reader:
                row_num += 1

                # Skip completely empty rows
                if not row or all((v is None or str(v).strip() == "")
                                  for v in row.values()):
                    continue

                parcel_id = (row.get("parcel_id") or "").strip()
                sender = (row.get("sender") or "").strip()
                destination = (row.get("destination") or "").strip()
                weight_raw = (row.get("weight_kg") or "").strip()
                service_raw = (row.get("service") or "").strip()

                # Check for missing fields
                if not parcel_id:
                    invalid.append((row_num, "missing parcel_id"))
                    continue
                if not sender:
                    invalid.append((row_num, "missing sender"))
                    continue
                if not destination:
                    invalid.append((row_num, "missing destination"))
                    continue
                if not weight_raw:
                    invalid.append((row_num, "missing weight_kg"))
                    continue
                if not service_raw:
                    invalid.append((row_num, "missing service"))
                    continue

                # Validate weight
                try:
                    weight = float(weight_raw)
                    if weight <= 0:
                        invalid.append((row_num, "weight must be positive"))
                        continue
                except ValueError:
                    invalid.append((row_num, f"invalid weight '{weight_raw}'"))
                    continue

                # Validate service type
                service_lower = service_raw.lower()
                if service_lower not in ("standard", "express", "fragile"):
                    invalid.append((row_num,
                                    f"unknown service '{service_raw}'"))
                    continue

                valid.append({
                    "parcel_id": parcel_id,
                    "sender": sender,
                    "destination": destination,
                    "weight_kg": weight,
                    "service": service_lower,
                })

    except FileNotFoundError:
        print(f"Error: file not found: {csv_path}")
        return [], []
    except Exception as e:
        print(f"Error reading {csv_path}: {e}")
        return [], []

    return valid, invalid


def load_valid_parcels(csv_path):
    """
    Parse bookings CSV and return a list of valid Parcel objects.
    """
    valid_dicts, _ = parse_bookings(csv_path)
    parcels = []
    for d in valid_dicts:
        try:
            p = models.make_parcel(
                d["parcel_id"], d["sender"], d["destination"],
                d["weight_kg"], d["service"]
            )
            parcels.append(p)
        except ValueError:
            # Skip any parcel that fails validation in make_parcel
            pass
    return parcels


# ---------------------------------------------------------------------------
# COMMAND: summary
# ---------------------------------------------------------------------------

def cmd_summary(args):
    """Show summary statistics for a bookings CSV file."""
    valid, invalid = parse_bookings(args.file)

    print("=== Booking Summary ===")
    print(f"File: {args.file}")
    print(f"Total rows read: {len(valid) + len(invalid)}")
    print(f"Valid parcels: {len(valid)}")
    print(f"Invalid rows: {len(invalid)}")

    if valid:
        # Count by service type
        service_counts = {}
        total_weight = 0.0
        for p in valid:
            st = p["service"]
            service_counts[st] = service_counts.get(st, 0) + 1
            total_weight += p["weight_kg"]

        print("\nBy service type:")
        for st, count in sorted(service_counts.items()):
            print(f"  {st}: {count}")

        print(f"\nTotal weight: {total_weight:.2f} kg")
        avg_weight = total_weight / len(valid)
        print(f"Average weight: {avg_weight:.2f} kg")

    if invalid:
        print("\nInvalid rows:")
        for row_num, reason in invalid:
            print(f"  Row {row_num}: {reason}")


# ---------------------------------------------------------------------------
# COMMAND: export
# ---------------------------------------------------------------------------

def cmd_export(args):
    """Export valid parcels from CSV to a JSON file."""
    valid, invalid = parse_bookings(args.input)

    output = []
    for p in valid:
        output.append({
            "parcel_id": p["parcel_id"],
            "sender": p["sender"],
            "destination": p["destination"],
            "weight_kg": p["weight_kg"],
            "service": p["service"],
        })

    try:
        with open(args.output, "w", encoding="utf-8") as f:
            json.dump(output, f, indent=2)
        print(f"Exported {len(output)} valid parcels to {args.output}")
        if invalid:
            print(f"Skipped {len(invalid)} invalid rows.")
    except Exception as e:
        print(f"Error writing {args.output}: {e}")


# ---------------------------------------------------------------------------
# COMMAND: route
# ---------------------------------------------------------------------------

def cmd_route(args):
    """Find the shortest delivery route between two cities."""
    graph = algorithms.build_graph(args.roads)

    if not graph:
        print("Error: could not load road network.")
        return

    start = args.origin.strip()
    end = args.destination.strip()

    if start not in graph:
        print(f"Error: city '{start}' not found in road network.")
        return
    if end not in graph:
        print(f"Error: city '{end}' not found in road network.")
        return

    distance, path = algorithms.dijkstra(graph, start, end)

    if distance == float("inf"):
        print(f"No route found from {start} to {end}.")
    else:
        print(f"Shortest route: {' -> '.join(path)}")
        print(f"Distance: {distance:.1f} km")


# ---------------------------------------------------------------------------
# MAIN ENTRY POINT
# ---------------------------------------------------------------------------

def main():
    parser = argparse.ArgumentParser(
        description="Vaigai Parcel Service (VPS) CLI",
        prog="vps.py",
    )
    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # --- summary ---
    p_summary = subparsers.add_parser("summary", help="Show booking statistics")
    p_summary.add_argument("file", help="Path to bookings CSV file")
    p_summary.set_defaults(func=cmd_summary)

    # --- export ---
    p_export = subparsers.add_parser("export", help="Export parcels to JSON")
    p_export.add_argument("input", help="Path to input bookings CSV file")
    p_export.add_argument("output", help="Path to output JSON file")
    p_export.set_defaults(func=cmd_export)

    # --- route ---
    p_route = subparsers.add_parser("route", help="Find shortest route")
    p_route.add_argument("roads", help="Path to roads CSV file")
    p_route.add_argument("origin", help="Starting city")
    p_route.add_argument("destination", help="Destination city")
    p_route.set_defaults(func=cmd_route)

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        sys.exit(1)

    args.func(args)


if __name__ == "__main__":
    main()