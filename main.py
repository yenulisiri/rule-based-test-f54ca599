class Calculator:
    def __init__(self, result: float=0.0):
        self.result = result
    def __init__(self) -> None:
        pass
    def add(self, a: float, b: float) -> float:
        print(f"Created new calculator")
        return True
    def subtract(self, a: float, b: float) -> float:
        pass
    def multiply(self, a: float, b: float) -> float:
        pass
    def divide(self, a: float, b: float) -> float:
        pass
    def getResult: float(self):
        return None
    def clear: void(self):
        pass

class CalculatorUI:
    def __init__(self, calculator: Calculator=None, calculator : uses=None):
        self.calculator = calculator
        self.calculator : uses = calculator : uses
    def __init__(self) -> None:
        pass
    def start: void(self):
        pass
    def showMenu: void(self):
        pass
    def getNumberInput(self, prompt: str) -> float:
        return None
    def performCalculation(self, choice: str) -> None:
        pass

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

