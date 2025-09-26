from app.operation import Operation

class Add(Operation):
    """Performs addition."""
    def execute(self, a, b):
        return a + b