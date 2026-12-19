# Name: Ayush Singh
# ERP / Roll No: 10356
# Section: J
# Unit: 2
# Question: 2.3

import math

class NegativeSqrtError(Exception):
    pass

def calculate(operation, a, b=None):
    if operation == "+":
        return a + b
    elif operation == "-":
        return a - b
    elif operation == "*":
        return a * b
    elif operation == "/":
        return a / b
    elif operation == "power":
        return math.pow(a, b)
    elif operation == "sqrt":
        if a < 0:
            raise NegativeSqrtError("Square root of a negative number.")
        return math.sqrt(a)
    elif operation == "log":
        return math.log(a)
    elif operation == "sin":
        return math.sin(math.radians(a))
    elif operation == "cos":
        return math.cos(math.radians(a))
    elif operation == "tan":
        if math.isclose(math.cos(math.radians(a)), 0, abs_tol=1e-12):
            raise ValueError("Tangent is undefined at this angle.")
        return math.tan(math.radians(a))
    raise ValueError("Unknown operation.")

history = []
while True:
    print("\nOperations: + - * / power sqrt log sin cos tan")
    operation = input("Enter operation, history or exit: ").lower().strip()
    if operation == "exit":
        break
    if operation == "history":
        for entry in history:
            print(entry)
        continue
    status = "Failed"
    try:
        a = float(input("Enter number: "))
        b = float(input("Enter second number: ")) if operation in ("+", "-", "*", "/", "power") else None
        if not math.isfinite(a) or (b is not None and not math.isfinite(b)):
            raise ValueError("Numbers must be finite.")
        result = calculate(operation, a, b)
        if not math.isfinite(result):
            raise OverflowError("Result is out of range.")
    except NegativeSqrtError as e:
        print("Square root error:", e)
    except ValueError as e:
        print("Value error:", e)
    except ZeroDivisionError:
        print("Cannot divide by zero.")
    except OverflowError as e:
        print("Overflow error:", e)
    else:
        print("Result:", result)
        history.append({"operation": operation, "a": a, "b": b, "result": result})
        status = "Success"
    finally:
        print("Audit status:", status)
