from app.calculation import Calculation
from app.operation.add import Add
from app.operation.subtract import Subtract
from app.operation.multiply import Multiply
from app.operation.divide import Divide

class CalculationFactory:
    """Factory for creating calculation instances."""
    _operations = {
        'add': Add,
        'subtract': Subtract,
        'multiply': Multiply,
        'divide': Divide
    }

    @staticmethod
    def create(op_name: str, a: float, b: float) -> Calculation:
        """Creates a Calculation object based on the operation name."""
        op_class = CalculationFactory._operations.get(op_name)
        if not op_class:
            raise ValueError(f"Unknown operation: {op_name}")
        return Calculation(a, b, op_class())

class Calculator:
    """Manages the history of calculations."""
    def __init__(self):
        self._history = []

    def add_calculation(self, calculation: Calculation):
        """Adds a calculation to the history."""
        self._history.append(calculation)

    def get_history(self):
        """Returns the list of calculation history."""
        return self._history