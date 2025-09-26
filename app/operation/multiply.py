from app.operation import Operation

class Multiply(Operation):
    """Performs multiplication."""
    def execute(self, a, b):
        return a * b