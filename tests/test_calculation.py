import pytest
from app.calculation import Calculation
from app.calculator import CalculationFactory
from app.operation.add import Add

def test_calculation_perform():
    """Test that a Calculation object correctly performs its operation."""
    add_op = Add()
    calc = Calculation(10, 5, add_op)
    assert calc.perform() == 15

def test_calculation_repr():
    """Test the __repr__ method for accurate history logging."""
    add_op = Add()
    calc = Calculation(10, 5, add_op)
    assert repr(calc) == "Calculation(10, 5, 'add')"

def test_calculation_factory():
    """Test the CalculationFactory for creating calculations."""
    calc = CalculationFactory.create('add', 20, 10)
    assert isinstance(calc, Calculation)
    assert calc.perform() == 30

def test_factory_unknown_operation():
    """Test that the factory raises an error for unknown operations."""
    with pytest.raises(ValueError, match="Unknown operation: unknown"):
        CalculationFactory.create('unknown', 10, 5)