from app.calculator import Calculator, CalculationFactory

class App:
    """The main application class for the command-line calculator."""
    def __init__(self):
        self.calculator = Calculator()

    def start(self):
        """Starts the Read-Eval-Print Loop (REPL)."""
        print("Welcome to the Modular Calculator!")
        print("Available commands: add, subtract, multiply, divide, help, history, exit")

        while True:
            command = input(">>> ").strip().lower()

            if command == 'exit':
                print("Goodbye!")
                break
            elif command == 'help':
                self._show_help()
                continue
            elif command == 'history':
                self._show_history()
                continue

            if command not in CalculationFactory._operations:
                print(f"Unknown command: '{command}'. Type 'help' for a list of commands.")
                continue

            try:
                num1_str = input("Enter the first number: ").strip()
                num1 = float(num1_str)

                num2_str = input("Enter the second number: ").strip()
                num2 = float(num2_str)

                calculation = CalculationFactory.create(command, num1, num2)
                result = calculation.perform()
                self.calculator.add_calculation(calculation)
                print(f"Result: {result}")

            except ValueError:
                print("Invalid input. Please enter valid numbers.")
            except ZeroDivisionError as e:
                print(e)
            except Exception as e:
                print(f"An unexpected error occurred: {e}")

    def _show_help(self):
        """Displays help information."""
        print("\nAvailable Commands:")
        print("  add, subtract, multiply, divide - Perform a calculation.")
        print("  history - View past calculations.")
        print("  help - Show this help message.")
        print("  exit - Exit the application.\n")

    def _show_history(self):
        """Displays the calculation history."""
        history = self.calculator.get_history()
        if not history:
            print("No history yet.")
        else:
            print("\nCalculation History:")
            for calc in history:
                print(calc)
        print()