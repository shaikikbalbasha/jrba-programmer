"""
billing.py - Task 4: Debugging and Testing
Vaigai Parcel Service (VPS) - Billing Module

This module contains SIX intentional bugs (BUGS #1-#6).
They must be fixed one at a time, with a failing test written before each fix.

Function names and constants must be preserved exactly.
"""

# =====================================================================
# CONSTANTS (preserve these names and values)
# =====================================================================

BASE_RATE_PER_KG = 50.0
EXPRESS_SURCHARGE_RATE = 0.20   # 20% surcharge for express service
FRAGILE_HANDLING_FEE = 100.0    # flat fee for fragile items
TAX_RATE = 0.18                 # 18% tax
DISCOUNT_THRESHOLD = 1000.0     # discount applies above this amount
DISCOUNT_RATE = 0.10            # 10% discount


# =====================================================================
# BUG #1: Base charge calculation
# =====================================================================
def calculate_base_charge(weight_kg):
    """
    Calculate the base delivery charge for a parcel.

    Expected: base_rate * weight
    FIXED: Uses BASE_RATE_PER_KG * weight_kg
    """
    return BASE_RATE_PER_KG * weight_kg


# =====================================================================
# BUG #2: Express surcharge
# =====================================================================
def apply_express_surcharge(base_charge):
    """
    Apply express service surcharge.

    Expected: base_charge * (1 + EXPRESS_SURCHARGE_RATE)
    FIXED: Applies surcharge as addition
    """
    return base_charge + (base_charge * EXPRESS_SURCHARGE_RATE)


# =====================================================================
# BUG #3: Fragile handling fee
# =====================================================================
def apply_fragile_fee(base_charge):
    """
    Add fragile handling fee.

    Expected: base_charge + FRAGILE_HANDLING_FEE
    FIXED: Adds the flat handling fee
    """
    return base_charge + FRAGILE_HANDLING_FEE


# =====================================================================
# BUG #4: Tax calculation
# =====================================================================
def calculate_tax(subtotal):
    """
    Calculate tax on the subtotal.

    Expected: subtotal * TAX_RATE
    FIXED: Calculates tax on the subtotal amount
    """
    return subtotal * TAX_RATE


# =====================================================================
# BUG #5: Discount application
# =====================================================================
def apply_discount(total):
    """
    Apply discount if total exceeds threshold.

    Expected: total - (total * DISCOUNT_RATE) when total > threshold
    FIXED: Applies the discount when total exceeds threshold
    """
    if total > DISCOUNT_THRESHOLD:
        return total - (total * DISCOUNT_RATE)
    return total


# =====================================================================
# BUG #6: Rounding
# =====================================================================
def round_amount(amount):
    """
    Round an amount to 2 decimal places.

    FIXED: Rounds to 2 decimal places
    """
    return round(amount, 2)


# =====================================================================
# BILLING TOTAL
# =====================================================================
def calculate_total(weight_kg, service_type="standard"):
    """
    Calculate the final billing total for a parcel.

    Steps:
      1. Base charge = weight * base rate
      2. Apply express surcharge if express
      3. Apply fragile fee if fragile
      4. Calculate tax on subtotal
      5. Apply discount if eligible
      6. Round to 2 decimal places
    """
    base = calculate_base_charge(weight_kg)

    if service_type == "express":
        base = apply_express_surcharge(base)
    elif service_type == "fragile":
        base = apply_fragile_fee(base)

    subtotal = base
    tax = calculate_tax(subtotal)
    total = subtotal + tax
    total = apply_discount(total)
    total = round_amount(total)

    return total