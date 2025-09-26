from app.operation import Operation

class Calculation:
    """Represents a single calculation event."""
    def __init__(self, a: float, b: float, operation: Operation):
        self.a = a
        self.b = b
        self.operation = operation

    def perform(self) -> float:
        """Performs the calculation and returns the result."""
        return self.operation.execute(self.a, self.b)

    def __repr__(self) -> str:
        """Provides a string representation for calculation history."""
        # Use .0f to ensure consistency for integers and floats in output
        op_name = self.operation.__class__.__name__.lower()
        return f"Calculation({self.a}, {self.b}, '{op_name}')"