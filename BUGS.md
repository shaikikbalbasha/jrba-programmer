# BUGS.md - Task 4: Bug Documentation

This document describes the six intentional bugs found in billing.py,
how each was identified (failing test first), and how each was fixed.

**Method followed:** For every bug, a failing test was written FIRST,
then the bug was fixed, then the test was re-run to confirm the fix.
One bug was fixed at a time, with a separate Git commit beginning with `Fix:`.

---

## Bug #1: Base charge uses wrong rate constant
- **Function:** `calculate_base_charge(weight_kg)`
- **Symptom (failing test):** `test_billing_base_charge` failed:
  `calculate_base_charge(2.5)` returned `250.0`, expected `125.0`
- **Root cause:** The function multiplied the weight by the literal `100.0`
  instead of using the `BASE_RATE_PER_KG` constant (`50.0`).
- **Fix:** Changed `weight_kg * 100.0` to `BASE_RATE_PER_KG * weight_kg`.
- **Commit:** `Fix: base charge now uses BASE_RATE_PER_KG constant`

## Bug #2: Express surcharge subtracted instead of added
- **Function:** `apply_express_surcharge(base_charge)`
- **Symptom (failing test):** `test_billing_express_surcharge` failed:
  `apply_express_surcharge(100.0)` returned `80.0`, expected `120.0`
- **Root cause:** The function used `-` instead of `+` when applying the
  surcharge, so express parcels were being charged LESS than standard.
- **Fix:** Changed `base_charge - (base_charge * EXPRESS_SURCHARGE_RATE)` to
  `base_charge + (base_charge * EXPRESS_SURCHARGE_RATE)`.
- **Commit:** `Fix: express surcharge is now added, not subtracted`

## Bug #3: Fragile handling fee multiplied instead of added
- **Function:** `apply_fragile_fee(base_charge)`
- **Symptom (failing test):** `test_billing_fragile_fee` failed:
  `apply_fragile_fee(500.0)` returned `50000.0`, expected `600.0`
- **Root cause:** The function multiplied by `FRAGILE_HANDLING_FEE` instead
  of adding it as a flat fee, causing astronomically large charges.
- **Fix:** Changed `base_charge * FRAGILE_HANDLING_FEE` to
  `base_charge + FRAGILE_HANDLING_FEE`.
- **Commit:** `Fix: fragile handling fee is now added as flat fee`

## Bug #4: Tax calculated on wrong value
- **Function:** `calculate_tax(subtotal)`
- **Symptom (failing test):** `test_billing_tax` failed:
  `calculate_tax(1000.0)` returned `0.9`, expected `180.0`
- **Root cause:** The function multiplied `TAX_RATE` by the literal `5.0`
  instead of the `subtotal` parameter, so tax was always the same tiny amount.
- **Fix:** Changed `TAX_RATE * 5.0` to `subtotal * TAX_RATE`.
- **Commit:** `Fix: tax is now calculated on the subtotal`

## Bug #5: Discount never applied
- **Function:** `apply_discount(total)`
- **Symptom (failing test):** `test_billing_discount` failed:
  `apply_discount(5000.0)` returned `5000.0`, expected `4500.0`
- **Root cause:** Inside the `if total > DISCOUNT_THRESHOLD` block, the
  function returned `total` unchanged instead of subtracting the discount.
- **Fix:** Changed to `return total - (total * DISCOUNT_RATE)`.
- **Commit:** `Fix: discount is now subtracted when total exceeds threshold`

## Bug #6: Wrong rounding precision
- **Function:** `round_amount(amount)`
- **Symptom (failing test):** `test_billing_rounding` failed:
  `round_amount(123.456)` returned `123.0`, expected `123.46`
- **Root cause:** The function rounded to 0 decimal places instead of 2,
  losing the paise/cents part of the amount.
- **Fix:** Changed `round(amount, 0)` to `round(amount, 2)`.
- **Commit:** `Fix: amounts are now rounded to 2 decimal places`

---

## Verification

After each fix, the corresponding test was run and passed:

```
tests/test_vps.py::test_billing_base_charge PASSED
tests/test_vps.py::test_billing_express_surcharge PASSED
tests/test_vps.py::test_billing_fragile_fee PASSED
tests/test_vps.py::test_billing_tax PASSED
tests/test_vps.py::test_billing_discount PASSED
tests/test_vps.py::test_billing_rounding PASSED
tests/test_vps.py::test_billing_total_standard PASSED
tests/test_vps.py::test_billing_total_express PASSED
```

All original function names and constants were preserved. No billing
rules were changed — only the identified defects were corrected.
