from app.operation import Operation

class Divide(Operation):
    """Performs division, with error handling for division by zero."""
    def execute(self, a, b):
        if b == 0:
            raise ZeroDivisionError("Error: Division by zero is not allowed.")
        return a / b