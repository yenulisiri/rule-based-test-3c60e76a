class Calculator:
    def __init__(self, result: float=0.0):
        self.result = result
    def __init__(self) -> None:
        self.result = 0.0
    def add(self, a: float, b: float) -> float:
        self.result = a + b
        return self.result
    def subtract(self, a: float, b: float) -> float:
        self.result = a - b
        return self.result
    def multiply(self, a: float, b: float) -> float:
        self.result = a * b
        return self.result
    def divide(self, a: float, b: float) -> float:
        if b == 0:
            print("Error: Cannot divide by zero!")
            return float('nan') # Represents Not a Number for invalid operation
        self.result = a / b
        return self.result
    def getResult(self) -> float:
        return self.result
    def clear(self) -> None:
        self.result = 0.0

class CalculatorUI:
    def __init__(self, calculator: Calculator=None, uses 1=None):
        self.calculator = calculator
        self.uses 1 = uses 1
    def __init__(self) -> None:
        self.calculator = Calculator()
    def start(self) -> None:
        print("Welcome to the Command-Line Calculator!")
        while True:
            self.showMenu()
            choice = input("Enter your choice: ").strip()
            if choice == '0':
                print("Exiting calculator. Goodbye!")
                break
            elif choice == '5':
                self.calculator.clear()
                print("Calculator state reset to 0.0.")
            elif choice in ['1', '2', '3', '4']:
                self.performCalculation(choice)
            else:
                print("Invalid choice. Please select a valid option from the menu (0-5).")
            print("-----------------------------------")
            if choice != '0':
                input("Press Enter to return to the main menu...")
    def showMenu(self) -> None:
        print("\n--- Calculator Menu ---")
        print(f"Current Result: {self.calculator.getResult():.2f}")
        print("1. Add")
        print("2. Subtract")
        print("3. Multiply")
        print("4. Divide")
        print("5. Clear Result")
        print("0. Exit")
        print("-----------------------")
    def getNumberInput(self, prompt: str) -> float:
        while True:
            try:
                value = float(input(prompt))
                return value
            except ValueError:
                print("Invalid input. Please enter a valid floating-point number.")
    def performCalculation(self, choice: str) -> None:
        num1 = self.getNumberInput("Enter the first number: ")
        num2 = self.getNumberInput("Enter the second number: ")
        operation_symbol = ""
        result_val = None
        if choice == '1':
            operation_symbol = "+"
            result_val = self.calculator.add(num1, num2)
        elif choice == '2':
            operation_symbol = "-"
            result_val = self.calculator.subtract(num1, num2)
        elif choice == '3':
            operation_symbol = "*"
            result_val = self.calculator.multiply(num1, num2)
        elif choice == '4':
            operation_symbol = "/"
            result_val = self.calculator.divide(num1, num2)
        if result_val == float('nan'): # Explicitly check for NaN from division by zero
            print(f"Calculation failed: {num1} {operation_symbol} {num2} resulted in an error.")
        elif result_val is not None: # It's a valid number
            print(f"Result: {num1} {operation_symbol} {num2} = {result_val:.2f}")
        else: # Should not happen if all choices are handled
            print(f"Calculation for {num1} {operation_symbol} {num2} could not be completed due to an unknown error.")

if __name__ == "__main__":
    calculator = Calculator()
    try:
        calculator_ui = CalculatorUI(calculator)
    except TypeError:
        calculator_ui = CalculatorUI()
    if hasattr(calculator_ui, 'calculator') and getattr(calculator_ui, 'calculator', None) is None:
        setattr(calculator_ui, 'calculator', calculator)
    if hasattr(calculator_ui, 'start') and callable(getattr(calculator_ui, 'start')):
        calculator_ui.start()

