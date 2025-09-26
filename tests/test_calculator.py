import pytest
from app.calculator import Calculator, CalculationFactory

def test_calculator_history():
    """Test that the calculator correctly maintains a history of calculations."""
    calculator = Calculator()
    # History should be empty initially
    assert calculator.get_history() == []

    # Add a calculation and check history
    add_calc = CalculationFactory.create('add', 10, 5)
    calculator.add_calculation(add_calc)
    history = calculator.get_history()
    assert len(history) == 1
    assert history[0] == add_calc # Check if the correct object is in history

    # Add another calculation and check again
    subtract_calc = CalculationFactory.create('subtract', 20, 3)
    calculator.add_calculation(subtract_calc)
    assert len(calculator.get_history()) == 2