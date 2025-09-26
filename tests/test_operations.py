import pytest
from app.operation.add import Add
from app.operation.subtract import Subtract
from app.operation.multiply import Multiply
from app.operation.divide import Divide

@pytest.mark.parametrize("a, b, operation, expected", [
    (10, 5, Add, 15),
    (10, 5, Subtract, 5),
    (10, 5, Multiply, 50),
    (10, 2, Divide, 5),
    (-1, 1, Add, 0),
    (2.5, 0.5, Multiply, 1.25)
])
def test_operations(a, b, operation, expected):
    """Test calculation operations."""
    op_instance = operation()
    assert op_instance.execute(a, b) == expected

def test_divide_by_zero():
    """Test division by zero raises ZeroDivisionError."""
    divide_op = Divide()
    with pytest.raises(ZeroDivisionError, match="Error: Division by zero is not allowed."):
        divide_op.execute(10, 0)