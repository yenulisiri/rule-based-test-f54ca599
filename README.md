# Rule-Based Python Project

Pure rule-based Python project with comprehensive testing.

## Description
Rule-based testing: [
  {
    "functional_requirements": [
      "The system shall perform addition of two floating-point numbers (FR-001).",
      "The system shall perform subtraction of two floating-point numbers (FR-002).",
      "The system shall perform multiplication of two floating-point numbers (FR-003).",
      "The system shall perform division of two floating-point numbers (FR-004).",
      "The system shall maintain the current calculation result (FR-005).",
      "The system shall provide functionality to reset the calculator state (FR-006).",
      "The system shall display a menu with available operations (FR-007).",
      "The system shall handle user menu selection and number input (FR-008).",
      "The system shall execute selected operations and display results (FR-009).",
      "The system shall manage application startup and termination (FR-010)."
    ],
    "non_functional_requirements": [
      "Operations shall complete within 1 second (Performance).",
      "Application shall not exceed 50MB of RAM (Performance).",
      "Application shall start within 3 seconds (Performance).",
      "System shall handle all input errors gracefully without crashing (Reliability).",
      "Arithmetic operations shall maintain floating-point precision (Reliability).",
      "System shall continue operation after handling errors (Reliability).",
      "Menu options shall be clearly labeled and numbered (Usability).",
      "System shall provide immediate feedback for all user actions (Usability).",
      "Error messages shall be clear and informative (Usability).",
      "Users shall be able to return to main menu after each operation (Usability).",
      "Application shall follow object-oriented design principles (Maintainability).",
      "Business logic shall be separated from user interface (Maintainability).",
      "Code shall include appropriate comments and documentation (Maintainability)."
    ],
    "constraints": [
      "Application limited to basic arithmetic operations.",
      "No support for complex mathematical functions.",
      "Single-user application (no concurrent usage).",
      "No data persistence between application sessions.",
      "Limited to floating-point number precision."
    ],
    "uml_entities": [
      {
        "name": "Calculator",
        "attributes": [
          "result: float"
        ],
        "methods": [
          "__init__()",
          "add(a: float, b: float): float",
          "subtract(a: float, b: float): float",
          "multiply(a: float, b: float): float",
          "divide(a: float, b: float): float",
          "getResult(): float",
          "clear(): void"
        ]
      },
      {
        "name": "CalculatorUI",
        "attributes": [
          "calculator: Calculator"
        ],
        "methods": [
          "__init__()",
          "start(): void",
          "showMenu(): void",
          "getNumberInput(prompt: str): float",
          "performCalculation(choice: str): void"
        ]
      }
    ],
    "relationships": [
      {
        "from": "CalculatorUI",
        "to": "Calculator",
        "type": "association",
        "label": "uses"
      }
    ],
    "sequence_diagram": {
      "participants": [
        {
          "name": "User",
          "type": "actor"
        },
        {
          "name": "CalculatorUI",
          "type": "boundary"
        },
        {
          "name": "Calculator",
          "type": "entity"
        }
      ],
      "messages": [
        {
          "order": 1,
          "from": "User",
          "to": "CalculatorUI",
          "message": "start()"
        },
        {
          "order": 2,
          "from": "CalculatorUI",
          "to": "User",
          "message": "displayMenu() (showing current result)"
        },
        {
          "order": 3,
          "from": "User",
          "to": "CalculatorUI",
          "message": "selectOperation(choice: string)"
        },
        {
          "order": 4,
          "from": "CalculatorUI",
          "to": "User",
          "message": "promptForNumber(prompt: string)"
        },
        {
          "order": 5,
          "from": "User",
          "to": "CalculatorUI",
          "message": "enterNumber(num: float)"
        },
        {
          "order": 6,
          "from": "CalculatorUI",
          "to": "User",
          "message": "promptForNumber(prompt: string)"
        },
        {
          "order": 7,
          "from": "User",
          "to": "CalculatorUI",
          "message": "enterNumber(num: float)"
        },
        {
          "order": 8,
          "from": "CalculatorUI",
          "to": "Calculator",
          "message": "add(num1: float, num2: float)"
        },
        {
          "order": 9,
          "from": "Calculator",
          "to": "CalculatorUI",
          "message": "return sum: float"
        },
        {
          "order": 10,
          "from": "CalculatorUI",
          "to": "User",
          "message": "displayResult(num1, operator, num2, result)"
        },
        {
          "order": 11,
          "from": "CalculatorUI",
          "to": "User",
          "message": "displayMenu() (showing updated current result)"
        }
      ]
    },
    "use_case_diagram": {
      "actors": [
        {
          "name": "End User",
          "alias": "A1"
        }
      ],
      "system_boundary": {
        "name": "Calculator Application",
        "use_cases": [
          {
            "name": "Perform Addition",
            "alias": "UC1"
          },
          {
            "name": "Perform Subtraction",
            "alias": "UC2"
          },
          {
            "name": "Perform Multiplication",
            "alias": "UC3"
          },
          {
            "name": "Perform Division",
            "alias": "UC4"
          },
          {
            "name": "Clear Calculator State",
            "alias": "UC5"
          },
          {
            "name": "Exit Application",
            "alias": "UC6"
          }
        ]
      },
      "associations": [
        {
          "from": "A1",
          "to": "UC1"
        },
        {
          "from": "A1",
          "to": "UC2"
        },
        {
          "from": "A1",
          "to": "UC3"
        },
        {
          "from": "A1",
          "to": "UC4"
        },
        {
          "from": "A1",
          "to": "UC5"
        },
        {
          "from": "A1",
          "to": "UC6"
        }
      ]
    }
  }
]

## Files
- `main.py`: Main rule-based Python code (your original code)
- `test_main.py`: Unit tests for the rule-based code
- `.github/workflows/python-tests.yml`: GitHub Actions workflow for testing

## Project Structure
This repository contains:
1. Your original rule-based code in `main.py`
2. Unit tests specifically designed to test your rule-based code
3. Automated testing via GitHub Actions

## Running Tests Locally

```bash
# Run unit tests
python -m unittest test_main.py -v

# Run with coverage (if coverage installed)
python -m coverage run -m unittest test_main.py
python -m coverage report
```

## Test Status

![Python Tests](https://github.com/yenulisiri/rule-based-test-f54ca599/actions/workflows/python-tests.yml/badge.svg)

View test results: https://github.com/yenulisiri/rule-based-test-f54ca599/actions

## What This Tests
This project tests your rule-based code against the specified test cases to validate:
- Correctness of business logic
- Proper error handling
- Expected functionality
- Edge cases and boundary conditions
