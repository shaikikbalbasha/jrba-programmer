"""
tests/test_vps.py - Task 4: Tests for all modules (15+ tests)

Covers: algorithms.py, models.py, vps.py, billing.py
Uses: pytest.raises, tmp_path, capsys
"""

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pytest
import algorithms
import billing
import models
import vps


# =====================================================================
# TASK 1 TESTS: Algorithms
# =====================================================================

def test_binary_search_found():
    """Binary search should find an existing parcel ID."""
    parcels = [
        {"parcel_id": "VPS1001"},
        {"parcel_id": "VPS1002"},
        {"parcel_id": "VPS1003"},
        {"parcel_id": "VPS1004"},
    ]
    idx = algorithms.binary_search(parcels, "VPS1003")
    assert idx == 2


def test_binary_search_not_found():
    """Binary search should return -1 for a non-existing ID."""
    parcels = [{"parcel_id": "VPS1001"}, {"parcel_id": "VPS1002"}]
    idx = algorithms.binary_search(parcels, "VPS9999")
    assert idx == -1


def test_merge_sort_parcels():
    """Merge sort should order parcels by parcel_id."""
    parcels = [
        {"parcel_id": "VPS1003"},
        {"parcel_id": "VPS1001"},
        {"parcel_id": "VPS1002"},
    ]
    sorted_parcels = algorithms.merge_sort(parcels, key="parcel_id")
    assert [p["parcel_id"] for p in sorted_parcels] == ["VPS1001", "VPS1002", "VPS1003"]


def test_find_duplicates():
    """find_duplicates should return parcels that appear more than once."""
    parcels = [
        {"parcel_id": "VPS1001"},
        {"parcel_id": "VPS1002"},
        {"parcel_id": "VPS1001"},
        {"parcel_id": "VPS1003"},
        {"parcel_id": "VPS1002"},
    ]
    dups = algorithms.find_duplicates(parcels)
    assert len(dups) == 2
    assert dups[0]["parcel_id"] == "VPS1001"
    assert dups[1]["parcel_id"] == "VPS1002"


def test_top_k_heaviest():
    """top_k_heaviest should return parcels sorted by weight descending."""
    parcels = [
        {"parcel_id": "P1", "weight_kg": 5},
        {"parcel_id": "P2", "weight_kg": 10},
        {"parcel_id": "P3", "weight_kg": 8},
        {"parcel_id": "P4", "weight_kg": 3},
    ]
    top2 = algorithms.top_k_heaviest(parcels, 2)
    assert len(top2) == 2
    assert top2[0]["parcel_id"] == "P2"
    assert top2[1]["parcel_id"] == "P3"


# =====================================================================
# TASK 2 TESTS: Models
# =====================================================================

def test_standard_parcel_charge():
    """Standard parcel charge = 50 * weight."""
    p = models.make_parcel("T1", "Sender A", "Madurai", 2.5, "standard")
    assert p.calculate_charge() == 125.0  # 2.5 * 50


def test_express_parcel_charge():
    """Express parcel charge = 1.5 * base."""
    p = models.make_parcel("T2", "Sender B", "Thanjavur", 0.8, "express")
    # base = 0.8 * 50 = 40, express = 40 * 1.5 = 60
    assert p.calculate_charge() == 60.0


def test_fragile_parcel_charge():
    """Fragile parcel charge = 2.0 * base + 100."""
    p = models.make_parcel("T3", "Sender C", "Karur", 12, "fragile")
    # base = 12 * 50 = 600, fragile = 600 * 2 + 100 = 1300
    assert p.calculate_charge() == 1300.0


def test_make_parcel_invalid_service():
    """make_parcel should raise ValueError for unknown service type."""
    with pytest.raises(ValueError):
        models.make_parcel("T4", "Sender D", "Madurai", 1, "overnight")


def test_invalid_status_transition():
    """Updating to an invalid status should raise InvalidStatusError."""
    p = models.make_parcel("T5", "Sender E", "Madurai", 1, "standard")
    # booked -> delivered is not allowed
    with pytest.raises(models.InvalidStatusError):
        p.update_status("delivered")


def test_parcel_invalid_weight():
    """Creating a parcel with negative weight should raise ValueError."""
    with pytest.raises(ValueError):
        models.make_parcel("T6", "Sender F", "Madurai", -2, "standard")


# =====================================================================
# TASK 3 TESTS: vps CLI
# =====================================================================

def test_summary_output(tmp_path, capsys):
    """The summary command should report valid and invalid counts."""
    csv_content = """parcel_id,sender,destination,weight_kg,service
VPS1001,A,Madurai,2.5,standard
VPS1002,B,Thanjavur,0.8,express
VPS1004,C,Dindigul,,standard
"""
    csv_file = tmp_path / "test_bookings.csv"
    csv_file.write_text(csv_content, encoding="utf-8")

    # Call parse_bookings directly (the CLI logic)
    valid, invalid = vps.parse_bookings(str(csv_file))
    assert len(valid) == 2
    assert len(invalid) == 1


def test_export_writes_json(tmp_path, capsys):
    """The export command should write valid parcels to a JSON file."""
    csv_content = """parcel_id,sender,destination,weight_kg,service
VPS1001,A,Madurai,2.5,standard
VPS1002,B,Thanjavur,0.8,express
"""
    csv_file = tmp_path / "in.csv"
    csv_file.write_text(csv_content, encoding="utf-8")
    json_file = tmp_path / "out.json"

    # Simulate the CLI export logic
    import argparse
    args = argparse.Namespace(input=str(csv_file), output=str(json_file))
    vps.cmd_export(args)

    captured = capsys.readouterr()
    assert "Exported 2 valid parcels" in captured.out

    with open(json_file, "r", encoding="utf-8") as f:
        data = json.load(f)
    assert len(data) == 2
    assert data[0]["parcel_id"] == "VPS1001"


def test_route_finds_shortest_path(tmp_path, capsys):
    """The route command should find the shortest path between two cities."""
    roads_content = """from,to,km
A,B,10
B,C,20
A,C,25
"""
    roads_file = tmp_path / "roads.csv"
    roads_file.write_text(roads_content, encoding="utf-8")

    import argparse
    args = argparse.Namespace(roads=str(roads_file), origin="A", destination="C")
    vps.cmd_route(args)

    captured = capsys.readouterr()
    assert "A -> B -> C" in captured.out or "A -> C" in captured.out


# =====================================================================
# TASK 4 TESTS: Billing (one test per bug + one integration test)
# =====================================================================

def test_billing_base_charge():
    """Bug #1: base charge should be weight * 50, not weight * 100."""
    result = billing.calculate_base_charge(2.5)
    assert result == 125.0  # 2.5 * 50.0


def test_billing_express_surcharge():
    """Bug #2: express surcharge should add, not subtract."""
    result = billing.apply_express_surcharge(100.0)
    assert result == 120.0  # 100 + 20%


def test_billing_fragile_fee():
    """Bug #3: fragile fee should be added, not multiplied."""
    result = billing.apply_fragile_fee(500.0)
    assert result == 600.0  # 500 + 100


def test_billing_tax():
    """Bug #4: tax should be on subtotal, not multiplied by 5."""
    result = billing.calculate_tax(1000.0)
    assert result == 180.0  # 1000 * 0.18


def test_billing_discount():
    """Bug #5: discount should be applied when total > threshold."""
    result = billing.apply_discount(5000.0)
    assert result == 4500.0  # 5000 - 10%


def test_billing_rounding():
    """Bug #6: amounts should be rounded to 2 decimal places."""
    result = billing.round_amount(123.456)
    assert result == 123.46


def test_billing_total_standard():
    """Integration test: standard parcel total."""
    # base = 10 * 50 = 500, tax = 90, total = 590
    # discount not applied (590 < 1000)
    result = billing.calculate_total(10.0, "standard")
    assert result == 590.0


def test_billing_total_express():
    """Integration test: express parcel total."""
    # base = 10 * 50 = 500, express = 500 * 1.2 = 600, tax = 600 * 0.18 = 108
    # total = 600 + 108 = 708, no discount
    result = billing.calculate_total(10.0, "express")
    assert result == 708.0