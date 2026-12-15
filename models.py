"""
models.py - Task 2: Object-Oriented Design
Vaigai Parcel Service (VPS) - Parcel Management System

Classes:
- InvalidStatusError: custom exception for invalid parcel status changes
- Parcel: base class for all parcels
- StandardParcel: standard delivery parcels
- ExpressParcel: express delivery parcels
- FragileParcel: fragile/handled-with-care parcels
- Hub: manages multiple parcels

Functions:
- make_parcel(): factory function to create parcels

Java concept mapping (for Java developers):
- Python class     = Java class
- class Child(Parent) = class Child extends Parent
- self             = this
- __init__         = constructor
- raise Exception  = throw new Exception
- try/except       = try/catch
- @property        = getter method annotation
"""


class InvalidStatusError(Exception):
    """
    Raised when a parcel status change is not allowed.

    Java analogy: A custom Exception class extending Exception,
    like class InvalidStatusException extends Exception.
    """

    def __init__(self, parcel_id, current_status, new_status):
        self.parcel_id = parcel_id
        self.current_status = current_status
        self.new_status = new_status
        message = (
            f"Parcel {parcel_id}: cannot change status from "
            f"'{current_status}' to '{new_status}'"
        )
        super().__init__(message)


class Parcel:
    """
    Base class representing a parcel.

    Attributes:
        parcel_id : str
        sender : str
        destination : str
        weight_kg : float
        service_type : str  (standard / express / fragile)
        status : str  (booked / in_transit / delivered / cancelled)
        status_history : list of (status, timestamp) tuples

    Java analogy: Abstract base class like an abstract Parcel class
    in Java with common fields and methods.
    """

    VALID_STATUSES = ["booked", "in_transit", "delivered", "cancelled"]
    # Allowed status transitions: current -> set of allowed next statuses
    ALLOWED_TRANSITIONS = {
        "booked": {"in_transit", "cancelled"},
        "in_transit": {"delivered", "cancelled"},
        "delivered": set(),  # terminal state
        "cancelled": set(),  # terminal state
    }

    def __init__(self, parcel_id, sender, destination, weight_kg, service_type):
        """
        Initialize a parcel with validation.

        Parameters:
            parcel_id : str - unique parcel identifier
            sender : str - sender name
            destination : str - destination city
            weight_kg : float - weight in kilograms (must be > 0)
            service_type : str - type of service
        """
        self.parcel_id = parcel_id.strip()
        self.sender = sender.strip()
        self.destination = destination.strip()
        self.weight_kg = self._validate_weight(weight_kg)
        self.service_type = service_type.strip().lower()
        self.status = "booked"
        self.status_history = [("booked", None)]

    def _validate_weight(self, weight):
        """Validate that weight is a positive number. Java: private helper method."""
        try:
            weight = float(weight)
        except (ValueError, TypeError):
            raise ValueError(f"Invalid weight '{weight}': must be a number")
        if weight <= 0:
            raise ValueError(f"Weight must be positive, got {weight}")
        return weight

    def _validate_status_transition(self, new_status):
        """Check if changing to new_status is allowed."""
        current = self.status
        allowed = self.ALLOWED_TRANSITIONS.get(current, set())
        if new_status not in allowed:
            raise InvalidStatusError(self.parcel_id, current, new_status)

    def update_status(self, new_status):
        """
        Change the parcel status and record it in history.

        Parameters:
            new_status : str - the new status

        Raises:
            InvalidStatusError: if the transition is not allowed
        """
        self._validate_status_transition(new_status)
        self.status = new_status
        self.status_history.append((new_status, None))

    def calculate_charge(self):
        """
        Calculate the delivery charge for this parcel.

        Returns:
            float - delivery charge in currency units

        Java analogy: A method that subclasses override
        (like overriding calculateCharge() in Java).
        """
        base_rate = 50.0
        return base_rate * self.weight_kg

    def __str__(self):
        """String representation of the parcel."""
        return (
            f"Parcel({self.parcel_id}, {self.sender} -> {self.destination}, "
            f"{self.weight_kg}kg, {self.service_type}, status={self.status})"
        )

    def __repr__(self):
        return self.__str__()


class StandardParcel(Parcel):
    """
    Standard delivery parcel. Uses base charge calculation.
    No surcharge, no special handling.
    """

    SERVICE_TYPE = "standard"

    def calculate_charge(self):
        """Standard charge = base_rate * weight."""
        return super().calculate_charge()


class ExpressParcel(Parcel):
    """
    Express delivery parcel. Charges a premium (1.5x base rate)
    for faster delivery.
    """

    SERVICE_TYPE = "express"

    def calculate_charge(self):
        """
        Express charge = 1.5 * base_rate * weight.
        Java analogy: overriding calculateCharge() with a surcharge factor.
        """
        base_charge = super().calculate_charge()
        return base_charge * 1.5


class FragileParcel(Parcel):
    """
    Fragile delivery parcel. Charges extra for careful handling
    (2.0x base rate) plus a flat handling fee.
    """

    SERVICE_TYPE = "fragile"
    HANDLING_FEE = 100.0

    def calculate_charge(self):
        """
        Fragile charge = 2.0 * base_rate * weight + handling_fee.
        """
        base_charge = super().calculate_charge()
        return base_charge * 2.0 + self.HANDLING_FEE


class Hub:
    """
    A delivery hub that manages a collection of parcels.

    Java analogy: Like a ParcelManager class that holds a
    HashMap<String, Parcel> to look up parcels by ID.
    """

    def __init__(self, name):
        self.name = name.strip()
        self.parcels = {}   # Java HashMap<String, Parcel>
        self.next_id = 1

    def add_parcel(self, parcel):
        """Add a parcel to the hub's registry."""
        self.parcels[parcel.parcel_id] = parcel

    def get_parcel(self, parcel_id):
        """Retrieve a parcel by its ID. Returns None if not found."""
        return self.parcels.get(parcel_id)

    def list_parcels(self):
        """Return all parcels managed by this hub."""
        return list(self.parcels.values())

    def count_by_service(self, service_type):
        """Count parcels of a given service type."""
        service_type = service_type.strip().lower()
        return sum(
            1 for p in self.parcels.values()
            if p.service_type == service_type
        )

    def __str__(self):
        return f"Hub({self.name}, {len(self.parcels)} parcels)"


# =====================================================================
# FACTORY FUNCTION
# =====================================================================
def make_parcel(parcel_id, sender, destination, weight_kg, service_type):
    """
    Factory function to create the appropriate parcel subclass
    based on the service type.

    Parameters:
        parcel_id : str
        sender : str
        destination : str
        weight_kg : float
        service_type : str - 'standard', 'express', or 'fragile'

    Returns:
        Parcel - an instance of the appropriate subclass

    Raises:
        ValueError: if service_type is not recognized

    Java analogy: Like a static factory method
    Parcel.createParcel(...) that returns different subclasses.
    """
    service_type = service_type.strip().lower()

    if service_type == "standard":
        return StandardParcel(parcel_id, sender, destination, weight_kg, service_type)
    elif service_type == "express":
        return ExpressParcel(parcel_id, sender, destination, weight_kg, service_type)
    elif service_type == "fragile":
        return FragileParcel(parcel_id, sender, destination, weight_kg, service_type)
    else:
        raise ValueError(
            f"Unknown service type '{service_type}'. "
            "Must be 'standard', 'express', or 'fragile'."
        )