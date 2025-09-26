import pytest
from app.app import App

def test_app_start_exit(monkeypatch):
    """Test that the app starts and exits cleanly on 'exit' command."""
    # Simulate user typing 'exit'
    monkeypatch.setattr('builtins.input', lambda _: 'exit')
    app = App()
    app.start() # Should exit cleanly without error

def test_app_unknown_command(monkeypatch, capsys):
    """Test how the app handles an unknown command."""
    # Simulate user typing 'unknown' then 'exit'
    inputs = iter(['unknown', 'exit'])
    monkeypatch.setattr('builtins.input', lambda _: next(inputs))
    app = App()
    app.start()
    
    captured = capsys.readouterr()
    assert "Unknown command" in captured.out

def test_addition_command(monkeypatch, capsys):
    """Test the full addition command flow."""
    # Simulate user typing 'add', '10', '5', then 'exit'
    inputs = iter(['add', '10', '5', 'exit'])
    monkeypatch.setattr('builtins.input', lambda _: next(inputs))
    app = App()
    app.start()

    captured = capsys.readouterr()
    assert "Result: 15.0" in captured.out

def test_app_history_command(monkeypatch, capsys):
    """Test that the history command works correctly."""
    inputs = iter(['add', '2', '3', 'history', 'exit'])
    monkeypatch.setattr('builtins.input', lambda _: next(inputs))
    app = App()
    app.start()
    captured = capsys.readouterr()
    assert "Calculation(2.0, 3.0, 'add')" in captured.out

def test_app_history_empty(monkeypatch, capsys):
    """Test that the history command shows a message when history is empty."""
    inputs = iter(['history', 'exit'])
    monkeypatch.setattr('builtins.input', lambda _: next(inputs))
    app = App()
    app.start()
    captured = capsys.readouterr()
    assert "No history yet." in captured.out

def test_app_help_command(monkeypatch, capsys):
    """Test that the help command displays the help message."""
    inputs = iter(['help', 'exit'])
    monkeypatch.setattr('builtins.input', lambda _: next(inputs))
    app = App()
    app.start()
    captured = capsys.readouterr()
    assert "Available Commands:" in captured.out

def test_app_invalid_number_input(monkeypatch, capsys):
    """Test the app's response to invalid number input."""
    inputs = iter(['add', 'ten', '5', 'exit'])
    monkeypatch.setattr('builtins.input', lambda _: next(inputs))
    app = App()
    app.start()
    captured = capsys.readouterr()
    assert "Invalid input. Please enter valid numbers." in captured.out

def test_app_division_by_zero(monkeypatch, capsys):
    """Test the app's response to division by zero."""
    inputs = iter(['divide', '10', '0', 'exit'])
    monkeypatch.setattr('builtins.input', lambda _: next(inputs))
    app = App()
    app.start()
    captured = capsys.readouterr()
    assert "Error: Division by zero is not allowed." in captured.out

def test_app_unexpected_error(monkeypatch, capsys):
    """Test the app's generic exception handler."""
    # This test simulates an unexpected error during calculation
    inputs = iter(['add', '1', '2', 'exit'])
    
    def mock_create(*args):
        # This nested function will be used to simulate an error
        raise Exception("A wild error appears!")

    monkeypatch.setattr('builtins.input', lambda _: next(inputs))
    monkeypatch.setattr('app.calculator.CalculationFactory.create', mock_create)

    app = App()
    app.start()
    
    captured = capsys.readouterr()
    assert "An unexpected error occurred: A wild error appears!" in captured.out