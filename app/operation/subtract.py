from app.operation import Operation

class Subtract(Operation):
    """Performs subtraction."""
    def execute(self, a, b):
        return a - b