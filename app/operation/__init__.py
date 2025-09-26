from abc import ABC, abstractmethod

class Operation(ABC):
    """Abstract base class for all operations."""
    @abstractmethod
    def execute(self, a, b):
        """Executes the operation with two operands and returns the result."""
        pass # pragma: no cover